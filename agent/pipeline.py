"""The newsroom run: gather → group → judge → verify → write → check → curate → publish."""
from __future__ import annotations

import re
from datetime import datetime, timedelta, timezone
from typing import Any

from . import prompts as P
from . import quotes as quotes_mod
from .config import Config
from .llm import LLM, AllProvidersFailed, LimitReached, RequestTooLarge
from . import alerts, audit, builders, chief, claims, top_voices, editorial, photos, models_tracker, newsletter, stock, tagging, trackers, videos, weekly
from .research import Researcher
from .sources import Fetcher, Gdelt, Item, gather, is_adjacent, slate_key
from .store import Store
from .text import arxiv_id, canonical_url, domain, duplicate_ids, extract_image, extract_text, near_duplicate, paper_figure, quote_in_text, similar, stable_id, unsuitable

ROLE_RANK = {"lab": 0, "paper": 1, "voice": 2, "news": 3}
STOP = set("""a an and are as at be by for from has have how in into is it its new of on or our that the their
this to was what when which who why will with after over says say said just more than about up out""".split())


def _parse_time(s: str | None) -> datetime | None:
    if not s:
        return None
    try:
        dt = datetime.fromisoformat(s.replace("Z", "+00:00"))
    except ValueError:
        return None
    return dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)


def _esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def _item_xml(it: Item, why: str | None = None) -> str:
    who = f' person="{_esc(it.person)}"' if it.person else ""
    who += f' desk="{it.desk}"' if it.desk else ""
    who += f' priority="editor" why="{_esc(why[:160])}"' if why is not None else ""
    return (f'<item id="{it.id}" source="{_esc(it.source_name)}" role="{it.role}"{who} '
            f'published="{it.published or "unknown"}"><title>{_esc(it.title)}</title>'
            f"<snippet>{_esc(it.snippet[:300])}</snippet></item>")


def variety_key(lead: Item, aggregators: set[str]) -> str:
    """Who a story counts against for the per-run variety cap. Aggregators like Techmeme carry many outlets'
    stories, so they count against the outlet named in the headline ("… (Author/The Information)"), not the
    aggregator; with no outlet named, each one stands alone."""
    d = domain(lead.url).lower()
    if lead.lab or d not in aggregators:
        return (lead.lab or d).lower()
    m = re.search(r"\(([^()]*)\)\s*$", lead.title)
    if m:
        return m.group(1).split("/")[-1].strip().lower() or f"{d}:{lead.id}"
    return f"{d}:{lead.id}"


def keywords(title: str, n: int = 5) -> list[str]:
    words = re.findall(r"[A-Za-z0-9][A-Za-z0-9.\-]+", title)
    picked = [w for w in words if w.lower() not in STOP and len(w) > 2]
    # prefer names and numbers (capitalised words, versions) first
    picked.sort(key=lambda w: 0 if (w[0].isupper() or any(c.isdigit() for c in w)) else 1)
    return picked[:n]


def desk_fits(members: list[Item], decision: dict) -> bool:
    """False when the editor says an India-desk item isn't about India (e.g. an Indian outlet reporting US news).
    A missing answer keeps the desk, so older or partial replies behave as before."""
    if not any(m.desk == "india" for m in members):
        return True
    return decision.get("about_india") is not False


# Steps that only add extras (older stories' explainers, the daily desks, the self-review): skipped when the day's
# AI budget runs low, and picked up by a later run or the next day.
OPTIONAL_STEPS = ("explainers", "builders", "top voices", "self-review")


class Newsroom:
    def __init__(self, cfg: Config, llm: LLM, fetcher: Fetcher, store: Store, now: datetime, gdelt: Gdelt | None = None,
                 mode: str = "full"):
        self.cfg, self.llm, self.fetcher, self.store, self.now = cfg, llm, fetcher, store, now
        self.mode = mode  # "full" (every 3 hours) or "breaking" (labs' own announcements, checked every 15 minutes)
        self.gdelt = gdelt or Gdelt(fetcher)
        self.report: dict[str, Any] = {
            "started_at": now.isoformat(), "review_mode": cfg.review_mode,
            "providers": llm.configured, "sources": {}, "dropped": [], "written": [], "notes": [], "mode": mode,
        }
        self._page_cache: dict[str, str] = {}
        self._images: dict[str, str | None] = {}
        self._new_claims: list[dict[str, Any]] = []
        self._research_meta: dict[str, dict[str, Any]] = {}
        self._enriched = 0
        self._texts: dict[str, str] = {}
        self.plan: dict[str, Any] = {}  # the editor-in-chief's plan for this run (empty = run as usual)
        self._priority: set[str] = set()
        self._dig: set[str] = set()

    # ------------------------------------------------------------ 1. gather
    def run_sources(self) -> list[dict[str, Any]]:
        if self.mode == "breaking":
            return breaking_sources(self.cfg.sources)
        return self.cfg.sources + audit.auto_sources(self.store.audit)  # plus outlets the daily audit added

    def collect(self) -> list[Item]:
        lookback = 12 if self.mode == "breaking" else self.cfg.run["lookback_hours"]
        items, status = gather(self.run_sources(), self.fetcher, now=self.now, lookback_hours=lookback,
                               gdelt=self.gdelt, gdelt_settings=self.cfg.gdelt, lab_domains=self.cfg.lab_domains)
        self.report["sources"] = status
        # Everything fetched in the last 3 days (seen or not) can corroborate a story.
        pool_cutoff = self.now - timedelta(hours=72)
        self._pool = [it for it in items if (_parse_time(it.published) or self.now) >= pool_cutoff]
        cutoff = self.now - timedelta(hours=lookback)
        fresh = []
        for it in items:
            pub = _parse_time(it.published)
            if self.store.is_seen(it.url) or (pub and pub < cutoff):
                continue
            if it.text:
                self._texts[it.url] = it.text
            fresh.append(it)
        self.report["fetched"], self.report["fresh"] = len(items), len(fresh)
        return fresh

    # ------------------------------------------------------------ 2. group duplicates
    @staticmethod
    def group(items: list[Item]) -> dict[str, list[Item]]:
        """Merge identical URLs and near-identical titles into one cluster per event."""
        clusters: dict[str, list[Item]] = {}
        urls: set[str] = set()
        for it in items:
            if it.url in urls:
                continue
            urls.add(it.url)
            home = next((cid for cid, m in clusters.items() if similar(m[0].title, it.title) > 0.85), None)
            if home:
                clusters[home].append(it)
            else:
                clusters[it.id] = [it]
        return clusters

    # ------------------------------------------------------------ 3. judge
    def judge(self, clusters: dict[str, list[Item]]) -> list[tuple[int, str, list[Item]]]:
        cap = self.cfg.run["max_candidates_to_judge"]
        quota = int(self.cfg.run.get("desk_judge_quota", 25))
        newest = lambda kv: kv[1][0].published or ""  # noqa: E731
        desk = sorted((kv for kv in clusters.items() if kv[1][0].desk), key=newest, reverse=True)[:quota]
        desk_ids = {cid for cid, _ in desk}
        pri = self._priority_clusters(clusters)
        rest = sorted((kv for kv in clusters.items() if kv[0] not in desk_ids),
                      key=lambda kv: (kv[0] not in pri, ROLE_RANK.get(kv[1][0].role, 9)))  # editor's priorities first
        ordered = rest[: max(0, cap - len(desk))] + desk  # desks get their own slots, so they're never crowded out
        judged_ids = {cid for cid, _ in ordered}
        # Clusters beyond the cap are left unjudged (and unseen) for the next run.
        for cid in list(clusters):
            if cid not in judged_ids:
                clusters.pop(cid)

        # Duplicates almost always come from the last few days; a shorter list keeps each request inside
        # free-tier per-request limits. Ids from the full week stay valid for the made-up-id check below.
        recent_ids = {r["id"] for r in self.store.recent_headlines(self.now)}
        recent = self.store.recent_headlines(self.now, days=int(self.cfg.run.get("duplicate_check_days", 3)))
        decisions: dict[str, dict] = {}
        batch = int(self.cfg.run.get("judge_batch", 10))
        system = P.JUDGE_SYSTEM + audit.lessons_text(self.store.audit)
        published = "\n".join(f'- [{r["id"]}] {r["headline"]}' for r in recent) or "- none"

        titles = {cid: m[0].title for cid, m in ordered}

        def judge(chunk: list) -> None:
            # Candidates kept from earlier batches this run, so same_event_as still works across batches.
            earlier = [(cid, titles[cid]) for cid, d in decisions.items() if d.get("keep") and cid in titles][-25:]
            prompt = ("Already published (for duplicate checks):\n" + published
                      + ("\n\nEarlier candidates kept this run (use their id in same_event_as if a candidate covers the same event):\n"
                         + "\n".join(f"- [{cid}] {t}" for cid, t in earlier) if earlier else "")
                      + "\n\nCandidates:\n" + "\n".join(_item_xml(m[0], self._why(m) if cid in pri else None) for cid, m in chunk)
                      + "\n\nReturn one decision per candidate id.")
            try:
                # room for ~90 tokens per decision plus a reasoning model's thinking
                answer = self.llm.ask(system=system, prompt=prompt, schema_name="submit_decisions",
                                      schema=P.JUDGE_SCHEMA, max_tokens=min(6000, 1500 + 110 * len(chunk)))
            except RequestTooLarge:
                if len(chunk) <= 3:
                    raise
                half = len(chunk) // 2
                self.report["notes"].append(f"judging batch of {len(chunk)} too large for the available model; splitting")
                judge(chunk[:half])
                judge(chunk[half:])
                return
            decisions.update({d["id"]: d for d in answer.get("decisions", []) if isinstance(d, dict) and "id" in d})

        for i in range(0, len(ordered), batch):
            try:
                judge(ordered[i:i + batch])
            except (LimitReached, AllProvidersFailed) as e:
                if not decisions:
                    raise
                # keep what was judged; the rest stay unseen so the next run picks them up
                self.report["notes"].append(f"judging stopped after {len(decisions)} decisions: {e}")
                for cid, _ in ordered[i:]:
                    if cid not in decisions:
                        clusters.pop(cid, None)
                break

        def _score(x: dict | None) -> int:
            try:
                return int((x or {}).get("score", 0))
            except (TypeError, ValueError):
                return 0

        for cid, d in list(decisions.items()):
            other = d.get("same_event_as") or ""
            if other and other != cid and other in clusters and cid in clusters and cid in decisions:
                # the version the editor rated higher leads (links can point either way across judging batches)
                lead, follow = (cid, other) if _score(d) > _score(decisions.get(other)) else (other, cid)
                clusters[lead].extend(clusters.pop(follow))
                decisions.pop(follow, None)

        kept = []
        for cid, members in clusters.items():
            d = decisions.get(cid)
            if d is None:
                continue
            title = members[0].title
            try:
                score = int(d.get("score", 0))
            except (TypeError, ValueError):
                score = 0
            rel = d.get("ai_relevance") if d.get("ai_relevance") in ("core", "adjacent", "none") else "core"
            if rel == "adjacent":  # loosely AI: eligible, but capped so it can't outrank real AI news
                score = min(score, int(self.cfg.run.get("adjacent_max_score", 6)))
            if d.get("duplicate_of_story") and d["duplicate_of_story"] not in recent_ids:
                self.report["notes"].append(f"ignored made-up duplicate id {d['duplicate_of_story']} for '{title[:50]}'")
                d["duplicate_of_story"] = ""
            if unsuitable(title):
                self.report["dropped"].append({"title": title, "reason": "not suitable: sexual abuse or sexual imagery"})
            elif d.get("duplicate_of_story"):
                self.report["dropped"].append({"title": title, "reason": f"duplicate of {d['duplicate_of_story']}"})
            elif rel == "none":
                self.report["dropped"].append({"title": title, "reason": f"not AI: {d.get('reason', '')}"})
            elif not d.get("keep") or score < self.cfg.run["min_score"]:
                self.report["dropped"].append({"title": title, "reason": f"score {score}: {d.get('reason', '')}"})
            else:
                members.sort(key=lambda m: ROLE_RANK.get(m.role, 9))
                if not desk_fits(members, d):
                    for m in members:
                        m.desk = ""  # global news from an Indian outlet: no India slot, no India label
                    self.report["notes"].append(f"not India desk: '{title[:50]}'")
                category = d.get("category") if d.get("category") in P.CATEGORIES else "industry"
                for m in members:
                    m.ai_relevance = rel
                if cid in pri and rel == "core":  # the editor-in-chief flagged it and the judge agreed it's worth a story
                    score = min(10, score + 1)
                kept.append((score, category, members))
        kept.sort(key=slate_key)  # core AI stories always ahead of loosely-AI ones
        self.report["judged"], self.report["kept"] = len(ordered), len(kept)
        return kept

    def _why(self, members: list[Item]) -> str:
        """The editor-in-chief's reason for flagging this cluster, for the judge."""
        reasons = {p["id"]: p.get("why", "") for p in self.plan.get("priorities", [])}
        return next((reasons[m.id] for m in members if m.id in reasons), "")

    def _priority_clusters(self, clusters: dict[str, list[Item]]) -> set[str]:
        return {cid for cid, ms in clusters.items() if any(m.id in self._priority for m in ms)}

    def _editor_note(self, members: list[Item]) -> dict[str, Any] | None:
        """What the editor-in-chief did for this story, for the story page."""
        if not self.plan:
            return None
        why = self._why(members)
        searched = next((getattr(self, "_searched", {}).get(m.url) for m in members if m.url in getattr(self, "_searched", {})), "")
        note = {k: v for k, v in {
            "priority": bool(any(m.id in self._priority for m in members)),
            "why": why,
            "search": searched,
            "dig": bool(any(m.id in self._dig for m in members)),
        }.items() if v}
        return note or None

    def make_plan(self, fresh: list[Item]) -> list[Item]:
        """Ask the editor-in-chief for this run's plan, run its searches, and return the extra items found."""
        extra: list[Item] = []
        use_loop = self.cfg.settings.get("chief", {}).get("loop", True)
        try:
            if use_loop:
                try:
                    self.plan, extra = chief.plan_loop(self, fresh)
                except (LimitReached, AllProvidersFailed):
                    raise
                except Exception as e:  # noqa: BLE001
                    # the loop didn't finish: fall back to the one-shot plan so the run still has an editor
                    self.report["notes"].append(f"editor-in-chief loop fell back to a single plan: {type(e).__name__}: {str(e)[:80]}")
                    use_loop = False
            if not use_loop:
                self.plan = chief.plan_run(self, fresh)
        except (LimitReached, AllProvidersFailed) as e:
            self.report["notes"].append(f"editor-in-chief skipped: {e}")
            return []
        except Exception as e:  # noqa: BLE001
            self.report["notes"].append(f"editor-in-chief failed: {type(e).__name__}: {e}")
            return []
        if not self.plan:
            return []
        self._priority = {p["id"] for p in self.plan.get("priorities", [])}
        self._dig = set(self.plan.get("dig_deeper", []))
        if not use_loop:
            extra = chief.run_searches(self, self.plan, {it.url for it in fresh})
        self._searched = {it.url: it.snippet.split(": ", 1)[-1] for it in extra}
        self._pool = getattr(self, "_pool", []) + extra  # can corroborate other stories too
        titles = {it.id: it.title for it in fresh + extra}
        self.report["plan"] = {
            "focus": self.plan.get("focus", ""),
            "priorities": [f'{titles.get(p["id"], p["id"])[:70]} ({p["why"]})' if p.get("why") else titles.get(p["id"], p["id"])[:70]
                           for p in self.plan.get("priorities", [])],
            "thin_areas": self.plan.get("thin_areas", []),
            "searches": [f'{s["query"]}: {s.get("found", 0)} new' for s in self.plan.get("searches", [])],
            "dig_deeper": [titles.get(i, i)[:70] for i in self.plan.get("dig_deeper", [])],
            "mode": self.plan.get("mode", "single"),
            "steps": self.plan.get("steps", 1),
            "research_budget": self.plan.get("research_budget", 0),
            "reasoning": self.plan.get("reasoning", ""),
        }
        self.store.plan = {**self.plan, "written_at": self.now.isoformat()}
        return extra

    # ------------------------------------------------------------ 4. verify
    def research(self, members: list[Item], sources: list[dict[str, str]], domains: set[str], why: str = "") -> dict[str, Any]:
        """Let the research agent investigate; add the independent sources it confirmed."""
        cfg = self.cfg.settings.get("research", {})
        r = Researcher(self.llm, self.fetcher, self.gdelt, getattr(self, "_pool", []),
                       max_steps=int(cfg.get("max_steps", 5)), page_chars=int(cfg.get("page_chars", 2500)))
        r.web_off, r.web_fail = getattr(self, "_web_off", False), getattr(self, "_web_fail", 0)
        result = r.investigate(members[0].title, members[0].snippet, sources)
        if r.web_off and not getattr(self, "_web_off", False):
            self.report["notes"].append(f"web news search unavailable this run ({r.web_note})")
        self._web_off, self._web_fail = r.web_off, r.web_fail
        for src in result["sources"]:
            if domain(src["url"]) not in domains:
                sources.append(src)
                domains.add(domain(src["url"]))
        self._texts.update(result["texts"])  # the writer gets the pages the agent read
        self._images.update(result["images"])
        stats = self.report.setdefault("research", {"investigated": 0, "confirmed": 0, "tool_calls": 0})
        stats["investigated"] += 1
        stats["tool_calls"] += result["steps"]
        stats["confirmed"] += result["decision"] == "confirmed"
        self.report.setdefault("research_log", []).append(
            f"{members[0].title[:70]}: {result['decision']} ({'; '.join(result['trail']) or 'no tool use'})")
        self._research_meta[members[0].url] = {"steps": result["steps"], "read": len(result["texts"]),
                                               "decision": result["decision"], "why": why,
                                               "trail": result.get("actions", [])[:8], "note": result.get("note", "")[:200],
                                               "added": [src["publisher"] for src in result["sources"]][:4]}
        return result

    def verify(self, members: list[Item], score: int = 0) -> list[dict[str, str]] | None:
        """Return the story's sources, or None if it can't be confirmed."""
        sources = [{"url": m.url, "publisher": m.source_name, "title": m.title} for m in members]
        official = any(m.role in ("lab", "paper", "voice") for m in members)
        domains = {domain(s["url"]) for s in sources}
        need = self.cfg.guardrails["min_independent_sources"]
        rcfg = self.cfg.settings.get("research", {})
        confirmed_enough = official or len(domains) >= need
        investigated = (self.report.get("research") or {}).get("investigated", 0)
        # the editor-in-chief sets this run's research budget; the config value is the default and the hard cap
        budget = int(rcfg.get("max_stories", 5))
        if self.plan.get("research_budget"):
            budget = min(int(self.plan["research_budget"]), int(rcfg.get("max_budget", 6)))
        if rcfg.get("enabled", True) and investigated < budget:
            dig = any(m.id in self._dig for m in members)  # the editor-in-chief asked for more reporting
            enrich = confirmed_enough and (dig or (score >= int(rcfg.get("enrich_min_score", 8))
                                                   and self._enriched < int(rcfg.get("enrich_top", 2))))
            if not confirmed_enough or enrich:
                if enrich and not dig:
                    self._enriched += 1
                why = "editor" if dig else ("top" if enrich else "unconfirmed")
                self.research(members, sources, domains, why)
                return sources if (confirmed_enough or len(domains) >= need) else None
        if confirmed_enough:
            return sources

        words = keywords(members[0].title)
        if len(words) < 2:
            return None

        # 1) Free check first: other outlets among everything fetched this run.
        key = {w.lower() for w in keywords(members[0].title, 8)}
        scored = []
        for it in getattr(self, "_pool", []):
            if domain(it.url) in domains:
                continue
            overlap = len(key & {w.lower() for w in keywords(it.title, 8)})
            if overlap >= 2:  # loose on purpose: the fact-checker model confirms the real matches
                scored.append((overlap, it))
        scored.sort(key=lambda x: -x[0])
        results: list[dict[str, str]] = []
        seen_urls: set[str] = set()
        for _, it in scored[:10]:
            if it.url not in seen_urls:
                results.append({"url": it.url, "title": it.title, "domain": it.source_name or domain(it.url)})
                seen_urls.add(it.url)

        # 2) Then GDELT news search, if it's available this run.
        try:
            # broad first (3 key terms), then broader (2) if that finds nothing new
            for n in (3, 2):
                before = len(results)
                for r in self.gdelt.search(" ".join(words[:n]) + " sourcelang:english", timespan="3d", max_records=25):
                    cu = canonical_url(r["url"])
                    if domain(cu) not in domains and cu not in seen_urls:
                        results.append(r)
                        seen_urls.add(cu)
                if len(results) > before or len(words) <= 2:
                    break
        except Exception as e:  # noqa: BLE001
            note = f"GDELT unavailable: {str(e)[:80]}"
            if note not in self.report["notes"]:
                self.report["notes"].append(note)
        results = results[:15]
        if not results:
            return None
        listing = "\n".join(f'<result n="{i}">{_esc(r["title"])} ({r["domain"]})</result>' for i, r in enumerate(results))
        answer = self.llm.ask(
            system=P.VERIFY_SYSTEM, schema_name="submit_matches", schema=P.VERIFY_SCHEMA, max_tokens=800,
            prompt=f"Claim:\n<item>{_esc(members[0].title)} — {_esc(members[0].snippet[:400])}</item>\n\nSearch results:\n{listing}",
        )
        for n in answer.get("matches", []):
            if isinstance(n, int) and 0 <= n < len(results):  # only results we actually got back
                r = results[n]
                if domain(r["url"]) not in domains:
                    sources.append({"url": canonical_url(r["url"]), "publisher": r["domain"], "title": r["title"]})
                    domains.add(domain(r["url"]))
        return sources if len(domains) >= need else None

    # ------------------------------------------------------------ 5. write + quote check
    def _text(self, url: str, fallback: str) -> str:
        if url in self._texts:
            return self._texts[url]
        if url not in self._page_cache:
            try:
                html = self.fetcher.get(url)
                self._page_cache[url] = extract_text(html)
                self._images[url] = extract_image(html, url)
            except Exception:  # noqa: BLE001
                self._page_cache[url] = fallback
        return self._page_cache[url]

    def write(self, score: int, category: str, members: list[Item], sources: list[dict[str, str]],
              context: str = "") -> dict[str, Any]:
        lead = members[0]
        snippets = {m.url: m.snippet for m in members}
        limit = self.cfg.run.get("source_text_chars", 3000)
        texts = {s["url"]: self._text(s["url"], snippets.get(s["url"]) or s.get("title", "")) for s in sources[:4]}
        pubs = {s["url"]: s["publisher"] for s in sources}
        who = f"\nPerson (author of the post): {lead.person}" if lead.person else ""
        blocks = "\n\n".join(f'<source url="{u}" publisher="{_esc(pubs[u])}">\n{_esc(t[:limit])}\n</source>' for u, t in texts.items())
        answer = self.llm.ask(
            system=P.WRITE_SYSTEM, schema_name="submit_story", schema=P.WRITE_SCHEMA, max_tokens=2400,
            prompt=f"Suggested category: {category}\nItem: {lead.title}{who}{context}\n\n{blocks}",
        )

        quotes = []
        for q in answer.get("quotes") or []:
            if not isinstance(q, dict) or not q.get("text"):
                continue
            src_url = canonical_url(q.get("source_url", ""))
            if not quotes_mod.is_real_quote(q["text"], q.get("speaker", ""), q.get("speaker_role", "")):
                self.report["notes"].append(f"dropped non-quote ({q.get('speaker')}): {q['text'][:60]}…")
            elif not self.cfg.guardrails["require_verbatim_quotes"] or quote_in_text(q["text"], texts.get(src_url, "")):
                quotes.append({"text": q["text"].strip().strip('"“”'), "speaker": q.get("speaker", ""),
                               "speaker_role": q.get("speaker_role", ""), "source_url": src_url})
            else:
                self.report["notes"].append(f"dropped unverifiable quote ({q.get('speaker')}): {q['text'][:60]}…")

        pub = _parse_time(lead.published) or self.now
        cat = answer.get("category") if answer.get("category") in P.CATEGORIES else category
        all_text = " ".join(texts.values())
        explainer, benchmarks = editorial.check_explainer(answer.get("explainer"), all_text), []
        for b in answer.get("benchmarks") or []:
            if not isinstance(b, dict) or not (b.get("model") and b.get("benchmark") and b.get("score")):
                continue
            if editorial.figure_in(b["score"], all_text) and b["benchmark"].lower()[:6] in all_text.lower():
                benchmarks.append({k: str(b[k]).strip()[:60] for k in ("model", "benchmark", "score")})
            else:
                self.report["notes"].append(f"dropped unverifiable benchmark: {b.get('model')} {b.get('benchmark')} {b.get('score')}")
        audiences = editorial.check_audiences(answer.get("audiences"), all_text)
        extra = {k: v for k, v in (("explainer", explainer), ("benchmarks", benchmarks[:6]), ("audiences", audiences)) if v}
        story = {
            **extra,
            "id": stable_id(lead.url),
            "headline": answer["headline"].strip()[:140],
            "summary": answer["summary"].strip(),
            "why_it_matters": answer["why_it_matters"].strip(),
            "category": cat,
            "lab": self.cfg.canon_lab(answer.get("lab") or lead.lab or ""),
            "model_name": answer.get("model_name") or "",
            "model_type": answer.get("model_type") or "",
            "tags": [t for t in answer.get("tags") or [] if isinstance(t, str)][:5],
            "quotes": quotes,
            "score": score,
            "url": lead.url,
            "source_id": lead.source_id,
            "desk": next((m.desk for m in members if m.desk), ""),
            "ai_relevance": "adjacent" if is_adjacent(members) else "core",
            "image": next((self._images[s["url"]] for s in sources[:4] if self._images.get(s["url"])), None),
            "sources": sources,
            "research": self._research_meta.get(lead.url),
            "editor": self._editor_note(members),
            "published_at": min(pub, self.now).isoformat(),
            "created_at": self.now.isoformat(),
        }
        self._new_claims.extend(claims.extract(answer.get("claims"), texts, story))
        return story

    # ------------------------------------------------------------ 6. curate
    def update_labs(self, story: dict[str, Any]) -> None:
        if story["category"] != "models" or not story.get("lab"):
            return
        model = story.get("model_name") or story["headline"]  # fall back to the headline if the writer left it blank
        cur = self.store.labs.get(story["lab"])
        if cur and cur["date"] > story["published_at"]:
            return
        self.store.labs[story["lab"]] = {"model": model[:80], "type": story.get("model_type") or "Other",
                                         "date": story["published_at"], "story_id": story["id"], "url": story["url"]}

    def add_paper_figure(self, story: dict[str, Any]) -> None:
        """Research papers rarely have a preview photo; use the paper's own first figure instead."""
        if story.get("figure_checked") or (story.get("image") and story.get("image_kind") != "figure"):
            return
        pid = next((arxiv_id(u) for u in [story.get("url", "")] + [s["url"] for s in story.get("sources", [])] if arxiv_id(u)), None)
        if not pid:
            return
        story["figure_checked"] = True
        try:
            fig = paper_figure(self.fetcher, pid)
        except Exception:  # noqa: BLE001
            fig = None
        if fig:
            story["image"], story["image_kind"] = fig, "figure"

    def add_missing_images(self, limit: int = 12) -> None:
        """Look up preview images for recent stories that don't have one yet (no AI calls)."""
        cutoff = (self.now - timedelta(days=self.cfg.run["front_page_days"])).isoformat()
        for story in [s for s in self.store.stories if not s.get("figure_checked") and not s.get("image")
                      and s["published_at"] >= cutoff][:limit]:
            self.add_paper_figure(story)
        todo = [s for s in self.store.stories if "image" not in s and s["published_at"] >= cutoff][:limit]
        for story in todo:
            image = None
            for src in story.get("sources", [])[:2]:
                if src["url"] not in self._images:
                    try:
                        self._images[src["url"]] = extract_image(self.fetcher.get(src["url"]), src["url"])
                    except Exception:  # noqa: BLE001
                        self._images[src["url"]] = None
                image = self._images[src["url"]]
                if image:
                    break
            story["image"] = image  # None means "looked, none found" so we don't retry every run

    def build_site(self) -> dict[str, Any]:
        cutoff = self.now - timedelta(days=self.cfg.run["front_page_days"])
        dups = duplicate_ids(self.store.stories)  # reworded repeats of a story already on the page stay off it
        live = sorted((s for s in self.store.stories if datetime.fromisoformat(s["published_at"]) >= cutoff and s["id"] not in dups),
                      key=lambda s: s["published_at"], reverse=True)
        window = [s for s in live if datetime.fromisoformat(s["published_at"]) >= self.now - timedelta(hours=36)]
        pool = window or live[:20]
        # the lead is always a core AI story when there is one
        lead = max(pool, key=lambda s: (s.get("ai_relevance") != "adjacent", s["score"], s["published_at"])) if pool else None

        voices = quotes_mod.pick_voices(live, self.now)
        labs = sorted(({"lab": n, **i} for n, i in self.store.labs.items()), key=lambda l: l["date"], reverse=True)
        have = {l["lab"] for l in labs}
        labs += [{"lab": n, "model": None, "type": None, "date": None} for n in self.cfg.tracked_labs if n not in have]
        month = self.now.strftime("%Y-%m")
        return {
            "updated_at": self.now.isoformat(),
            "lead": lead,
            "stories": live[:60],  # the site filters by category client-side
            "voices": voices,
            "videos": [{k: v.get(k) for k in ("id", "title", "channel", "lab", "published", "blurb", "story_id")}
                       for v in (self.store.videos.get("videos") or []) if v.get("kind") != "podcast"][:9],
            "podcasts": [{k: v.get(k) for k in ("id", "title", "channel", "published", "blurb", "guest")}
                         for v in videos.featured_podcasts(self.store.videos.get("videos") or [], self.now)],
            "briefing": self.store.briefing or None,
            "plan": chief.site_plan(self.store.plan, self.store.plan.get("written_at", "")),
            "builders": builders.site_builders(self.store.builders),
            "top_voices": top_voices.site_top_voices(self.store.top_voices),
            "weekly": next(({"key": w["key"], "title": w["title"], "intro": w["intro"], "range": w["range"]}
                            for w in reversed(list((self.store.weekly.get("issues") or {}).values()))), None),
            "threads": editorial.site_threads(self),
            "labs": labs,
            "stats": {
                "stories_this_month": sum(1 for s in self.store.stories if s["published_at"].startswith(month)),
                "model_releases_this_month": sum(1 for s in self.store.stories
                                                 if s["category"] == "models" and s["published_at"].startswith(month)),
                "labs_tracked": len(labs),
            },
        }

    # ------------------------------------------------------------ run
    def run(self) -> dict[str, Any]:
        import time as _time
        t0 = _time.monotonic()
        timings: dict[str, float] = {}
        self.report["timings"] = timings
        tokens: dict[str, int] = {}  # AI tokens by stage, so the daily cap's biggest users can be seen and trimmed
        self.report["ai_tokens_by_stage"] = tokens

        def mark(name: str) -> None:
            timings[name] = round(_time.monotonic() - t0 - sum(timings.values()), 1)
            spent = self.llm.limits.run_tokens - sum(tokens.values())
            if spent:
                tokens[name] = tokens.get(name, 0) + spent
        for st in self.store.stories:  # keep lab names consistent, including older stories
            st["lab"] = self.cfg.canon_lab(st.get("lab"))
        self.store.labs = {self.cfg.canon_lab(k): v for k, v in sorted(self.store.labs.items(), key=lambda kv: kv[1].get("date") or "")}
        fresh = self.collect()
        mark("gather")
        if self.mode == "full":
            try:  # once a day: what did the wider press cover that we didn't? Missed stories join this run.
                fresh += audit.run_audit(self, fresh)
            except (LimitReached, AllProvidersFailed) as e:
                self.report["notes"].append(f"audit skipped: {e}")
            except Exception as e:  # noqa: BLE001
                self.report["notes"].append(f"audit failed: {type(e).__name__}: {e}")
            mark("audit")
            fresh += self.make_plan(fresh)
            mark("plan")
        clusters = self.group(fresh)
        kept: list[tuple[int, str, list[Item]]] = []
        if clusters:
            try:
                kept = self.judge(clusters)
            except (LimitReached, AllProvidersFailed) as e:
                self.report["notes"].append(f"judging skipped: {e}")
                clusters = {}  # nothing judged → nothing marked seen; retried next run

        # Variety: at most N stories per lab/publisher per run (keeps one company's blog from flooding the page).
        cap = int(self.cfg.run.get("max_per_lab_per_run", 2))
        aggregators = set(self.cfg.run.get("aggregator_domains", []))
        per: dict[str, int] = {}
        selected = []
        for item in kept:
            lead = item[2][0]
            if lead.source_id == "audit":  # catch-ups from the daily self-check aren't one outlet flooding the page
                selected.append(item)
                continue
            who = variety_key(lead, aggregators)
            per[who] = per.get(who, 0) + 1
            if per[who] > cap:
                self.report["dropped"].append({"title": lead.title, "reason": f"variety: already {cap} stories from {lead.lab or who} this run"})
            else:
                selected.append(item)
        # Loosely-AI stories only fill slots the day's AI news leaves free, and only a few of them per run.
        adj_cap = int(self.cfg.run.get("max_adjacent_per_run", 1))
        adjacent = [k for k in selected if is_adjacent(k[2])]
        for k in adjacent[adj_cap:]:
            self.report["dropped"].append({"title": k[2][0].title, "reason": "loosely AI: lower priority than this run's AI stories"})
        selected = [k for k in selected if not is_adjacent(k[2])] + adjacent[:adj_cap]
        # Reserve a few writing slots for desk stories (e.g. India) so global news can't crowd them out.
        reserve = int(self.cfg.run.get("desk_write_slots", 3))
        n = self.cfg.run["max_stories_per_run"]
        desk_kept = [k for k in selected if any(m.desk for m in k[2]) and not is_adjacent(k[2])][:reserve]
        others = [k for k in selected if k not in desk_kept]
        head = sorted(others[: max(0, n - len(desk_kept))] + desk_kept, key=slate_key)
        if self.plan.get("thin_areas"):  # hold a slot for each area the editor-in-chief says we've under-covered
            protected = {ms[0].url for _, _, ms in selected if any(m.id in self._priority for m in ms)}
            protected |= {ms[0].url for _, _, ms in desk_kept}
            head = chief.apply_thin_areas(selected, head, self.plan["thin_areas"], protected)
        kept = head + [k for k in selected if k not in head]

        mark("judge")
        links: dict[str, dict[str, str]] = {}
        try:
            links = editorial.link_followups(self, kept[: self.cfg.run["max_stories_per_run"]])
        except (LimitReached, AllProvidersFailed) as e:
            self.report["notes"].append(f"follow-up linking skipped: {e}")

        # Kept stories not reached this run (per-run cap, limits) stay unseen so the next run picks them up.
        not_reached = {m.url for _, _, ms in kept for m in ms}
        budget_s = float(self.cfg.run.get("write_time_budget_min", 14)) * 60
        max_age = int(self.cfg.run.get("max_story_age_hours", 72))
        started_writing = _time.monotonic()
        for score, category, members in kept[: self.cfg.run["max_stories_per_run"]]:
            if _time.monotonic() - started_writing > budget_s:
                self.report["notes"].append("time budget reached; remaining stories carried over")
                break
            not_reached -= {m.url for m in members}
            pub = _parse_time(members[0].published)
            if pub and pub < self.now - timedelta(hours=max_age):  # last line of defence against old news
                self.report["dropped"].append({"title": members[0].title, "reason": f"stale: published {pub:%d %b %Y}"})
                continue
            link = links.get(members[0].url) or {}
            if link.get("repeat"):  # same news we already published, from another outlet
                self.report["dropped"].append({"title": members[0].title, "reason": f"already covered (story {link['follows']})"})
                continue
            try:
                sources = self.verify(members, score)
                if sources is None:
                    tries = self.store.retries.get(members[0].url, 0) + 1
                    if tries < 2:  # coverage often appears later, so give it one more chance next run
                        self.store.retries[members[0].url] = tries
                        not_reached |= {m.url for m in members}
                        reason = "could not verify yet; will retry next run"
                    else:
                        reason = "could not verify yet after a second try; dropped"
                    self.report["dropped"].append({"title": members[0].title, "reason": reason})
                    continue
                story = self.write(score, category, members, sources,
                                   context=editorial.earlier_context(self, links.get(members[0].url)))
            except (LimitReached, AllProvidersFailed) as e:
                self.report["notes"].append(f"stopped writing: {e}")
                not_reached |= {m.url for m in members}
                break
            except Exception as e:  # noqa: BLE001
                self.report["dropped"].append({"title": members[0].title, "reason": f"error: {type(e).__name__}: {e}"})
                continue
            # last check before publishing: the same news, reworded, already on the site (e.g. two outlets' takes)
            recent_cut = (self.now - timedelta(hours=72)).isoformat()
            twin = next((o for o in self.store.stories if o["published_at"] >= recent_cut and o["id"] != story["id"]
                         and near_duplicate(o, story)), None)
            if twin:
                self.report["dropped"].append({"title": members[0].title, "reason": f"duplicate of {twin['id']} (same news, reworded)"})
                continue
            if unsuitable(story):
                self.report["dropped"].append({"title": members[0].title, "reason": "not suitable: sexual abuse or sexual imagery"})
                continue
            if not story.get("image"):
                self.add_paper_figure(story)
            if self.mode == "breaking":
                story["breaking"] = True
            self.store.add_story(story)
            editorial.attach_thread(self, story, links.get(members[0].url))
            self.update_labs(story)
            self.report["written"].append({"id": story["id"], "headline": story["headline"], "category": story["category"],
                                           "summary": story["summary"], "url": story["url"],
                                           "sources": len(story["sources"]), "quotes": len(story["quotes"])})

        mark("verify and write")
        if not_reached:
            self.report["notes"].append(f"{len(not_reached)} kept item(s) carried over to the next run")
        self.store.mark_seen([m.url for ms in clusters.values() for m in ms if m.url not in not_reached], self.now)
        steps = (
            ("videos", lambda r: videos.update_videos(r, r.cfg.extra.get("video_channels", []))),
            ("tagging", tagging.tag_stories),
            ("explainers", editorial.backfill_explainers),
            ("trackers", trackers.update_trackers),
            ("claims", lambda r: (claims.add_claims(r, r._new_claims), claims.resolve(r, [w["id"] for w in r.report["written"]]))),
            ("model tracker", models_tracker.update_tracker),
            ("weekly", weekly.maybe_write_weekly),
            ("builders", builders.update_builders),
            ("top voices", top_voices.update_top_voices),
            ("briefing", editorial.write_briefing),
            ("self-review", editorial.self_review),
            ("photos", photos.update_photos),
            ("stock photos", stock.add_stock_photos),
            ("daily email", newsletter.maybe_send),
            ("alerts", alerts.dispatch),
        )
        if self.mode == "breaking":  # keep breaking runs quick: only what readers need right away
            steps = tuple(s for s in steps if s[0] in ("tagging", "trackers", "photos", "stock photos", "alerts"))
        # Extras that can wait a run: once most of the day's AI budget is gone, they step aside so the later runs
        # still have tokens to judge and write the news (the cap was hit on 14 of the 30 days to 16 Dec 2026).
        reserve = float(self.cfg.limits.get("reserve_for_news_pct", 25)) / 100
        limits = self.llm.limits
        low = limits.max_tokens_day and limits.day["tokens"] >= (1 - reserve) * limits.max_tokens_day
        for step, fn in steps:
            if low and step in OPTIONAL_STEPS:
                self.report["notes"].append(f"{step} skipped: saving the rest of today's AI budget for news")
                continue
            try:
                fn(self)
            except (LimitReached, AllProvidersFailed) as e:
                self.report["notes"].append(f"{step} skipped: {e}")
            except Exception as e:  # noqa: BLE001
                self.report["notes"].append(f"{step} failed: {type(e).__name__}: {e}")
            mark(step)
        self.report["ai_requests_run"] = self.llm.limits.run_requests
        self.report["ai_tokens_run"] = self.llm.limits.run_tokens
        self.report["ai_requests_today"] = self.llm.limits.day["requests"]
        self.report["provider_log"] = self.llm.log[-20:]
        self.llm.limits.save()
        self.add_missing_images()
        # Rebuild the lab tracker from every model-release story (oldest first, so the newest wins).
        for st in sorted(self.store.stories, key=lambda x: x["published_at"]):
            self.update_labs(st)
        self.store.save(self.now, self.build_site(), self.report)
        return self.report


def breaking_sources(sources: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """The labs' own announcement channels: the fastest, primary signal for breaking news."""
    return [s for s in sources if s.get("role") == "lab" and s.get("kind") in ("rss", "page")]


def summary_markdown(report: dict[str, Any]) -> str:
    lines = [f"## Frontier Wire {'breaking-news check' if report.get('mode') == 'breaking' else 'newsroom run'} — {report['started_at']}", ""]
    lines.append(f"Fetched {report.get('fetched', 0)} items · fresh {report.get('fresh', 0)} · judged {report.get('judged', 0)} · "
                 f"kept {report.get('kept', 0)} · **written {len(report['written'])}**")
    lines.append(f"AI: {report.get('ai_requests_run', 0)} requests, {report.get('ai_tokens_run', 0):,} tokens this run · "
                 f"{report.get('ai_requests_today', 0)} requests today · providers: {', '.join(report['providers']) or 'none'}")
    if report.get("ai_tokens_by_stage"):
        lines.append("AI tokens by stage: " + ", ".join(f"{k} {v:,}" for k, v in sorted(report["ai_tokens_by_stage"].items(), key=lambda kv: -kv[1])))
    if report.get("plan"):
        p = report["plan"]
        lines.append(f"Editor-in-chief: {p['focus']}")
        if p.get("priorities"):
            lines.append("  Priorities: " + "; ".join(p["priorities"]))
        if p.get("thin_areas"):
            lines.append("  Thin areas: " + ", ".join(p["thin_areas"]))
        if p.get("searches"):
            lines.append("  Searches: " + "; ".join(p["searches"]))
        if p.get("dig_deeper"):
            lines.append("  Dig deeper: " + "; ".join(p["dig_deeper"]))
    if report.get("research"):
        r = report["research"]
        lines.append(f"Research agent: investigated {r['investigated']} stories with {r['tool_calls']} tool calls, "
                     f"confirmed {r['confirmed']}")
    if report.get("briefing"):
        lines.append(f"Daily briefing: {report['briefing']}")
    if report.get("threads"):
        lines.append("Threads updated: " + "; ".join(report["threads"]))
    if report.get("videos"):
        lines.append("Videos: " + (report.get("videos_kept", "no new videos") + " · " + ", ".join(f"{k} {v}" for k, v in report["videos"].items())))
    if report.get("builders"):
        lines.append(f"Builders desk: {report['builders']}")
    if report.get("top_voices"):
        lines.append(f"Top Voices: {report['top_voices']}")
    if report.get("audit"):
        lines.append(f"Daily self-check: {report['audit']}")
    if report.get("photos"):
        lines.append(f"Photos: {report['photos']}")
    if report.get("alerts"):
        lines.append(f"Alerts: {report['alerts']}")
    if report.get("claims"):
        lines.append(f"Claims: {report['claims']}")
    if report.get("trackers"):
        lines.append(f"Trackers: {report['trackers']}")
    if report.get("weekly"):
        lines.append(f"Weekly deep dive: {report['weekly']}")
    if report.get("model_tracker"):
        lines.append(f"Model tracker: {report['model_tracker']}")
    if report.get("explainers"):
        lines.append(f"Explainers: {report['explainers']}")
    if report.get("tagged"):
        lines.append(f"Tagged {report['tagged']} stories by sector, region and deal")
    if report.get("india_briefing"):
        lines.append(f"India briefing: {report['india_briefing']}")
    if report.get("newsletter"):
        lines.append(f"Daily email {report['newsletter']}")
    if report.get("self_review"):
        lines.append("Self-review written (see the newsroom issue)")
    if report.get("timings"):
        lines.append("Time: " + ", ".join(f"{k} {v:.0f}s" for k, v in report["timings"].items() if v >= 1))
    lines += ["", "### New stories"]
    lines += [f"- **{w['category']}** — [{w['headline']}]({w['url']})  \n  {w['summary']}  \n"
              f"  _{w['sources']} source(s), {w['quotes']} verified quote(s)_" for w in report["written"]] or ["- none"]
    if report["dropped"]:
        lines += ["", "<details><summary>Dropped</summary>", ""]
        lines += [f"- {d['title']} — {d['reason']}" for d in report["dropped"][:60]] + ["", "</details>"]
    failed = {k: v for k, v in report["sources"].items() if not v.startswith("ok") or "failed" in v}
    for extra in ("builders_sources", "top_voices_sources"):  # the desks' own sources, checked once a day
        failed.update({k: v for k, v in (report.get(extra) or {}).items() if not v.startswith("ok")})
    if failed:
        lines += ["", "### Sources with problems"] + [f"- `{k}`: {v}" for k, v in failed.items()]
    if report.get("research_log"):
        lines += ["", "<details><summary>Research agent's work</summary>", ""]
        lines += [f"- {l}" for l in report["research_log"]] + ["", "</details>"]
    if report["notes"] or report.get("provider_log"):
        lines += ["", "### Notes"] + [f"- {n}" for n in report["notes"] + report.get("provider_log", [])]
    return "\n".join(lines) + "\n"
