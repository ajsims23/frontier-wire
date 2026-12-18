"""The Lab: Frontier Wire tests new free AI models itself, instead of repeating what the vendor says.

Every day it asks each AI provider FW has a key for which models it now offers (their /models lists). A chat model
that wasn't there before is a candidate; one the AI Radar is already tracking goes first. Up to a few candidates a
day run through the DPA Task Bench (agent/bench.py: synthetic DPA-style documents, scored against known answers,
no AI judging AI). Every attempt is saved as an experiment record, including "not reachable on a free tier", so the
site can say plainly what FW tested, what it couldn't test, and why.

The first run only records what each provider already offers (a baseline), except radar models: otherwise a provider
listing a hundred older models would look like a hundred new ones.

    python -m agent lab          # daily (.github/workflows/lab.yml); its own request caps, never the newsroom's
"""
from __future__ import annotations

import json
import re
import time
from datetime import datetime, timedelta
from pathlib import Path
from typing import Any, Callable

import httpx

from . import bench
from .config import Config
from .llm import LLM, Limits

# Models that aren't general chat models: embeddings, speech, images, safety classifiers, rerankers and the like.
NOT_CHAT = re.compile(
    r"embed|rerank|retriev|\btts\b|-tts|speech|audio|whisper|transcri|\basr\b|riva|guard|safety|reward|moderation|"
    r"imagen|image|\bveo\b|vision|\bvlm\b|vila|neva|kosmos|fuyu|paligemma|deplot|\bclip\b|ocr|parse|aqa|"
    r"native|robot|cosmos|\bbge\b|\be5\b|translate|playai|orpheus|lyria|computer-use|deep-research|-exp\b|learnlm|"
    r"\blive\b|nano-banana|gemma-3n|tiny|compound", re.I)
MIN_PARAMS_B = 7          # smaller models aren't worth a day's test quota for DPA-style work
MAX_ATTEMPTS = 3          # a model a free tier won't serve is retried weekly, three times at most
RETRY_DAYS = 7
STOP = {"model", "models", "ai", "the", "by", "and", "api", "new", "open", "series", "family"}


def tokens(text: str) -> list[str]:
    return [t for t in re.findall(r"[a-z]+|\d+(?:\.\d+)?", (text or "").lower()) if t not in STOP]


def is_chat_model(model_id: str) -> bool:
    if NOT_CHAT.search(model_id):
        return False
    sizes = [float(n) for n in re.findall(r"(?<![\d.])(\d+(?:\.\d+)?)b(?![a-z])", model_id.lower())]
    return not sizes or max(sizes) >= MIN_PARAMS_B


def radar_match(model_id: str, radar: list[dict]) -> dict | None:
    """The radar model entry this model id is (every word and number of the entry's name appears in the id).
    One-word names ("Gemini", "Claude") and bare family names ("Nvidia Nemotron") are too broad to count."""
    have = set(tokens(model_id))
    best = None
    for e in radar:
        if e.get("quadrant") != "models":
            continue
        want = tokens(e.get("name", ""))
        specific = any(any(c.isdigit() for c in t) for t in want) or len(want) >= 3  # "Nvidia Nemotron" is a family, not a model
        if len(want) >= 2 and specific and set(want) <= have and (best is None or len(want) > len(tokens(best["name"]))):
            best = e
    return best


def list_models(p: dict, key: str, http: httpx.Client) -> list[str]:
    r = http.get(p["base_url"].rstrip("/") + "/models", headers={"Authorization": f"Bearer {key}"})
    r.raise_for_status()
    ids = [str(m.get("id", "")) for m in (r.json().get("data") or []) if isinstance(m, dict)]
    ids = [i.removeprefix("models/") for i in ids if i]
    if p["name"] == "openrouter":  # only OpenRouter's free models cost nothing
        ids = [i for i in ids if i.endswith(":free")]
    return ids


def _read(path: Path, default: Any) -> Any:
    try:
        return json.loads(path.read_text())
    except (OSError, json.JSONDecodeError):
        return default


def run(cfg: Config, now: datetime, env: dict[str, str], http: httpx.Client | None = None,
        llm_for: Callable[[dict, str], Any] | None = None, sleep: Callable[[float], None] = time.sleep,
        max_models: int = 3, budget_s: float = 25 * 60, model_budget_s: float = 5 * 60) -> dict[str, Any]:
    out = cfg.data_dir / "lab"
    out.mkdir(parents=True, exist_ok=True)
    today = now.date().isoformat()
    catalog_path, exp_path = out / "catalog.json", out / "experiments.json"
    first_run = not catalog_path.exists()
    catalog: dict[str, dict[str, dict]] = _read(catalog_path, {})
    experiments: list[dict] = _read(exp_path, {}).get("experiments", [])
    radar = list((_read(cfg.data_dir / "dpa" / "radar.json", {}).get("entries") or {}).values())
    report: dict[str, Any] = {"date": today, "listed": {}, "new": [], "tested": [], "notes": []}

    http = http or httpx.Client(timeout=httpx.Timeout(30.0, connect=10.0))
    in_bench = {(p["name"], m) for p in cfg.providers for m in p["models"]}  # tested every week by the bench already
    for p in cfg.providers:
        key = env.get(p["key_env"])
        if not key:
            continue
        try:
            ids = list_models(p, key, http)
        except Exception as e:  # noqa: BLE001  (one provider's list being down doesn't stop the others)
            report["notes"].append(f"{p['name']}: couldn't list models ({type(e).__name__})")
            continue
        report["listed"][p["name"]] = len(ids)
        known = catalog.setdefault(p["name"], {})
        for mid in ids:
            if mid not in known:
                known[mid] = {"first_seen": today, "baseline": first_run}
                if not first_run:
                    report["new"].append(f"{p['name']}/{mid}")

    def due(prov: str, mid: str, info: dict) -> dict | None:
        """Why this model should be tested today (the radar entry, or 'new'), or None."""
        if (prov, mid) in in_bench or not is_chat_model(mid):
            return None
        if info.get("score") is not None or info.get("attempts", 0) >= MAX_ATTEMPTS:
            return None
        if info.get("last_try") and info["last_try"] > (now - timedelta(days=RETRY_DAYS)).date().isoformat():
            return None
        entry = radar_match(mid, radar)
        if entry:
            return {"kind": "radar", "key": entry.get("key", ""), "name": entry.get("name", "")}
        if info.get("baseline"):
            return None
        return {"kind": "new", "name": "New on the provider's model list"}

    order = {p["name"]: i for i, p in enumerate(cfg.providers)}
    queue = sorted(((prov, mid, info, why) for prov, models in catalog.items() for mid, info in models.items()
                    if (why := due(prov, mid, info))),
                   key=lambda q: (q[3]["kind"] != "radar", q[2].get("first_seen", ""), order.get(q[0], 99), q[1]))
    queue = [q for q in queue if q[0] in order and env.get(next(p for p in cfg.providers if p["name"] == q[0])["key_env"])]
    report["queued"] = len(queue)

    spec = bench.load_tasks(cfg.data_dir / "bench" / "tasks.json" if (cfg.data_dir / "bench" / "tasks.json").exists() else None)
    limits = Limits({"max_requests_per_run": 120, "max_requests_per_day": 150, "max_tokens_per_day": 300000},
                    out / "usage.json", today=today)
    best = _best_in_bench(cfg.data_dir)
    started = time.monotonic()
    for prov, mid, info, why in queue[:max_models]:
        if time.monotonic() - started > budget_s:
            report["notes"].append("time budget reached; the rest wait for tomorrow")
            break
        p = next(x for x in cfg.providers if x["name"] == prov)
        llm = llm_for(p, mid) if llm_for else LLM([dict(p, models=[mid])], limits, env=env)
        rec = bench.test_model(spec, p, mid, llm, limits, sleep, model_budget_s)
        exp = {"id": f"{today}-{prov}-{re.sub(r'[^a-z0-9]+', '-', mid.lower()).strip('-')}", "date": today, "at": now.isoformat(),
               "provider": prov, "model": mid, "trigger": why, "test": "DPA Task Bench", "tasks_version": spec["version"],
               "tasks": len(spec["tasks"]), "available": rec["available"], "score": rec.get("score"), "by_type": rec.get("by_type"),
               "median_latency_s": rec.get("median_latency_s"), "tokens": rec.get("tokens", 0), "stopped": rec.get("stopped", ""),
               "task_scores": {k: v.get("score") for k, v in rec["tasks"].items()},
               # what the provider actually said, when the test didn't complete (e.g. a quota of 0 for a preview model)
               "detail": _detail(getattr(llm, "log", None)) if not rec["available"] else "",
               "best_in_bench": best}
        experiments.append(exp)
        info["attempts"] = info.get("attempts", 0) + 1
        info["last_try"] = today
        if rec["available"]:
            info["score"] = rec.get("score")
        info["experiment"] = exp["id"]
        report["tested"].append({k: exp[k] for k in ("model", "provider", "available", "score", "stopped")} | {"trigger": why["kind"]})

    catalog_path.write_text(json.dumps(catalog, indent=1, sort_keys=True) + "\n")
    exp_path.write_text(json.dumps({"experiments": experiments[-300:]}, indent=1) + "\n")
    limits.save()
    return report


def _detail(log: list[str] | None) -> str:
    """The provider's own reason (a status code or quota message), if the log has one; internal waiting notes are left out."""
    line = next((x for x in reversed(log or []) if re.search(r"\b[45]\d\d\b|quota|limit|not found|unavailable", x, re.I)
                 and "resting" not in x), "")
    line = re.sub(r"(key|token)=\S+", r"\1=…", line)  # never keep anything that looks like a credential
    return re.sub(r"^[^:]+/[^:]+:\s*", "", line)[:160]


def _best_in_bench(data_dir: Path) -> dict | None:
    """The best complete score in the latest weekly bench run: the bar a new model is compared against."""
    runs = _read(data_dir / "bench" / "results.json", {}).get("runs") or []
    for r in reversed(runs):
        ok = [m for m in r.get("models", []) if m.get("available") and m.get("score") is not None]
        if ok:
            top = max(ok, key=lambda m: m["score"])
            return {"model": top["model"], "score": top["score"], "date": r["date"], "tasks_version": r.get("tasks_version")}
    return None


# ---------------------------------------------------------------------------------------------- for the website
def site_view(data_dir: Path, limit: int = 12) -> dict[str, Any]:
    exps = _read(data_dir / "lab" / "experiments.json", {}).get("experiments") or []
    rows = []
    for e in reversed(exps):
        rows.append({**e, "name": bench.MODEL_NAMES.get(e["model"], e["model"].split("/")[-1]),
                     "provider_name": bench.PROVIDER_NAMES.get(e["provider"], e["provider"]),
                     "result": result_line(e)})
    return {"rows": rows[:limit], "count": len(exps), "tested": sum(1 for e in exps if e.get("available")),
            "unreachable": sum(1 for e in exps if not e.get("available"))}


def result_line(e: dict) -> str:
    if e.get("available") and e.get("score") is not None:
        b = e.get("best_in_bench")
        vs = f" (best free model on the bench: {b['score']:g}%)" if b and b.get("tasks_version") == e.get("tasks_version") else ""
        return f"FW tested it: {e['score']:g}% on the DPA Task Bench{vs}"
    why = e.get("stopped") or "it didn't complete the tasks"
    when = datetime.strptime(e["date"], "%Y-%m-%d").strftime("%-d %b %Y") if re.fullmatch(r"\d{4}-\d\d-\d\d", e.get("date", "")) else e.get("date", "")
    return f"FW tried to test it on {when}: not completed ({why})"


def for_radar(data_dir: Path, entries: list[dict]) -> dict[str, dict]:
    """Radar key -> the Lab's latest experiment on that model, matched by the trigger or by name."""
    exps = _read(data_dir / "lab" / "experiments.json", {}).get("experiments") or []
    out: dict[str, dict] = {}
    for e in exps:  # oldest first, so the newest wins
        key = (e.get("trigger") or {}).get("key") or ""
        if not key:
            m = radar_match(e["model"], entries)
            key = m.get("key", "") if m else ""
        if key:
            out[key] = {**e, "result": result_line(e)}
    return out
