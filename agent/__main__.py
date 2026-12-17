"""Command line.

  python -m agent run           full newsroom run (writes to data/)
  python -m agent watch         quick check of the labs' own channels; runs a breaking-news edition if there's news
  python -m agent sources       fetch every source and report what came back (no AI calls)
  python -m agent check-models  send one tiny request to each configured provider/model
  python -m agent preview-desks plan a run and write the Builders and Top Voices desks now (set DATA_DIR to a copy of
                                data/ to try changes without touching the live site)
  python -m agent dpa           the DPA lens: assess stories for DPA, update the AI Radar and its takeaways, brief, fact-check audit
  python -m agent bench         the DPA Task Bench: test every configured free model on DPA-style document tasks
  python -m agent recap draft   pick today's top five and write data/recaps/<date>.json for the editor to fill
  python -m agent recap render --out DIR   check the filled script and render the recap bulletin recap.mp4, poster.jpg, teaser.gif
  python -m agent recap footage|voice --out DIR   (workflow) stock clips from Pexels / AI narration via the worker
  python -m agent recap voice-gemini --out DIR   (workflow) the anchor's read from Gemini TTS (the main voice)
  python -m agent recap shortlist-request         (editor) send today's footage searches to GitHub Actions
  python -m agent recap shortlist --out DIR       (workflow) candidate clips + filmstrip sheets per story
  python -m agent recap shortlist-get --out DIR   (editor) wait for and download the sheets and candidates
  python -m agent recap pick --story N --choice B (editor) use candidate B as story N's B-roll ("none" for none)
  python -m agent recap check --out DIR    re-check a rendered video (length, size, codec, decodes cleanly)
  python -m agent recap upload --out DIR   push the files to recap-upload/<date>; the Recap release workflow publishes them
  python -m agent recap stamp --out DIR    (workflow) check the files and mark the recap published
"""
from __future__ import annotations

import argparse
import os
import sys

from .config import load_config
from .llm import LLM, Limits
from .pipeline import Newsroom, summary_markdown
from .sources import Gdelt, HttpFetcher, gather
from .store import Store, utcnow


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="python -m agent", description="Frontier Wire newsroom agent")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("run")
    sub.add_parser("watch")
    sub.add_parser("sources")
    sub.add_parser("check-models")
    sub.add_parser("preview-desks")
    sub.add_parser("dpa")
    sub.add_parser("bench")
    sub.add_parser("lab")
    rc = sub.add_parser("recap")
    rc.add_argument("action", choices=["draft", "render", "check", "upload", "stamp", "images", "footage", "voice", "voice-gemini", "voice-backup", "frames", "shortlist", "shortlist-request", "shortlist-get", "pick"])
    rc.add_argument("--story", type=int, default=0, help="pick: the story number")
    rc.add_argument("--choice", default="", help="pick: the candidate letter (A, B, ...) or none")
    rc.add_argument("--date", default="", help="YYYY-MM-DD in IST (default: today)")
    rc.add_argument("--out", default="", help="folder for the rendered files")
    rc.add_argument("--force", action="store_true", help="draft: replace a script the editor already filled")
    args = ap.parse_args(argv)
    if args.cmd == "recap":
        return _recap(args)

    cfg = load_config()
    fetcher = HttpFetcher()
    now = utcnow()

    if args.cmd == "sources":
        items, status = gather(cfg.sources, fetcher, now=now, lookback_hours=cfg.run["lookback_hours"],
                               gdelt=Gdelt(fetcher), gdelt_settings=cfg.gdelt, lab_domains=cfg.lab_domains)
        for sid, st in status.items():
            print(f"{sid:16} {st}")
        print(f"\n{len(items)} items total")
        return 0

    if args.cmd in ("dpa", "bench", "lab"):
        return _lens(args.cmd, cfg, fetcher, now)

    lim = dict(cfg.limits)
    if args.cmd == "watch":  # the breaking-news job has a 15-minute timeout
        lim["max_ai_minutes_per_run"] = min(float(lim.get("max_ai_minutes_per_run") or 9), 9)
    limits = Limits(lim, cfg.data_dir / "usage.json")

    if args.cmd == "check-models":
        schema = {"type": "object", "properties": {"ok": {"type": "boolean"}}, "required": ["ok"]}
        any_ok = False
        for p in cfg.providers:
            if not os.environ.get(p["key_env"]):
                print(f"{p['name']:11} skipped ({p['key_env']} not set)")
                continue
            for model in p["models"]:
                llm = LLM([dict(p, models=[model])], limits)
                try:
                    llm.ask(system="Reply by calling the tool.", prompt="Say ok.", schema_name="submit", schema=schema, max_tokens=50)
                    print(f"{p['name']:11} {model:45} OK")
                    any_ok = True
                except Exception as e:  # noqa: BLE001
                    print(f"{p['name']:11} {model:45} FAILED  {(llm.log or [str(e)])[-1][:100]}")
        return 0 if any_ok else 1

    llm = LLM(cfg.providers, limits)
    if not llm.configured:
        print("No AI provider key is set. Add CEREBRAS_API_KEY or GROQ_API_KEY (see README).", file=sys.stderr)
        return 2

    store = Store(cfg.data_dir)
    if args.cmd == "preview-desks":
        import json as _json
        from . import builders, top_voices
        room = Newsroom(cfg, llm, fetcher, store, now)
        fresh = room.collect()
        extra = room.make_plan(fresh)
        builders.update_builders(room, force=True)
        top_voices.update_top_voices(room, force=True)
        store.save(now, room.build_site(), room.report)
        lines = ["## Desk preview", "", f"Fresh items: {len(fresh)} · editor's searches found {len(extra)}",
                 "", "```json", _json.dumps({k: room.report.get(k) for k in (
                     "plan", "builders", "builders_sources", "top_voices", "top_voices_sources", "notes")}, indent=2), "```"]
        print("\n".join(lines))
        if os.environ.get("GITHUB_STEP_SUMMARY"):
            with open(os.environ["GITHUB_STEP_SUMMARY"], "a") as fh:
                fh.write("\n".join(lines) + "\n")
        return 0
    mode = "full"
    if args.cmd == "watch":
        from .pipeline import breaking_sources
        items, _ = gather(breaking_sources(cfg.sources), fetcher, now=now, lookback_hours=12,
                          gdelt=Gdelt(fetcher), gdelt_settings=cfg.gdelt, lab_domains=cfg.lab_domains)
        from datetime import timedelta
        from .pipeline import _parse_time
        cutoff = now - timedelta(hours=12)
        # same test the breaking run uses: not seen before, and published in the last 12 hours (or undated)
        new = [it for it in items if not store.is_seen(it.url) and not ((_parse_time(it.published) or now) < cutoff)]
        if os.environ.get("GITHUB_OUTPUT"):
            with open(os.environ["GITHUB_OUTPUT"], "a") as fh:
                fh.write(f"new_items={len(new)}\n")
        if not new:
            print("No new announcements from the labs.")
            return 0
        print(f"{len(new)} new item(s) from the labs: " + "; ".join(it.title[:60] for it in new[:5]))
        mode = "breaking"
    report = Newsroom(cfg, llm, fetcher, store, now, mode=mode).run()
    md = summary_markdown(report)
    print(md)
    (cfg.data_dir / "last_run.md").write_text(md)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a") as fh:
            fh.write(md)
    if os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a") as fh:
            fh.write(f"stories_written={len(report['written'])}\n")
            fh.write(f"self_review={'1' if report.get('self_review') else '0'}\n")
    return 0


def _lens(cmd: str, cfg, fetcher, now) -> int:
    """The DPA lens, the task bench and the Lab: their own request caps and files, so they never eat the newsroom's budget."""
    import json
    env = dict(os.environ)
    if not any(env.get(p["key_env"]) for p in cfg.providers):
        print("No AI provider key is set.", file=sys.stderr)
        return 2
    if cmd == "dpa":
        from . import dpa
        report = dpa.run(cfg, fetcher, now, env=env)
        lines = ["## DPA lens run", "", "```json", json.dumps({k: v for k, v in report.items() if k != "provider_log"}, indent=1), "```"]
    elif cmd == "lab":
        from . import lab
        rep = lab.run(cfg, now, env)
        lines = ["## Lab: new models tested", "", f"Models listed: {rep['listed']} · new today: {len(rep['new'])} · waiting: {rep.get('queued', 0)}", ""]
        lines += [f"- {t['provider']}/{t['model']} ({t['trigger']}): " + (f"{t['score']}%" if t["available"] else f"not completed ({t['stopped']})")
                  for t in rep["tested"]] or ["- Nothing new to test today."]
        lines += [f"- note: {n}" for n in rep["notes"]]
    else:
        from . import bench
        rec = bench.run(cfg, now, env)
        lines = ["## DPA Task Bench", "", "| Model | Provider | Score | Extraction | Quality | Research | Routing |", "|---|---|---|---|---|---|---|"]
        for m in rec["models"]:
            t = m.get("by_type") or {}
            lines.append(f"| {m['model']} | {m['provider']} | {m.get('score', 'n/a')} | {t.get('extraction', '')} | {t.get('quality', '')} | "
                         f"{t.get('research', '')} | {t.get('routing', '')} |" if m.get("available") else f"| {m['model']} | {m['provider']} | unavailable | | | | |")
    md = "\n".join(lines) + "\n"
    print(md)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a") as fh:
            fh.write(md)
    return 0


def _recap(args: argparse.Namespace) -> int:
    import json
    from pathlib import Path

    from . import recap

    cfg = load_config()
    now = utcnow()
    date = args.date or recap.today(now)
    path = cfg.data_dir / "recaps" / f"{date}.json"
    if args.action == "draft":
        if path.exists() and json.loads(path.read_text()).get("hook") and not args.force:
            print(f"{path} is already filled; use --force to start again", file=sys.stderr)
            return 4
        stories = json.loads((cfg.data_dir / "stories.json").read_text())
        script = recap.draft(stories, now)
        print(json.dumps(script, indent=2, ensure_ascii=False))
        if len(script["stories"]) < 3:
            print(f"only {len(script['stories'])} stories in the last 24 hours; skipping today's recap", file=sys.stderr)
            return 3
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(script, indent=2, ensure_ascii=False) + "\n")
        print(f"wrote {path}", file=sys.stderr)
        return 0
    out = Path(args.out or f"_recap/{date}")
    if args.action == "shortlist-request":
        script = json.loads(path.read_text())
        branch = recap.upload(script, out, Path(__file__).resolve().parent.parent, prefix="recap-footage")
        import tempfile
        (Path(tempfile.gettempdir()) / f"recap-footage-{date}.requested").touch()
        print(f"pushed {branch}; the Footage shortlist workflow makes the sheets (about 3 minutes)")
        return 0
    if args.action == "shortlist":
        script = json.loads((out / "script.json").read_text())
        notes = recap.shortlist(script, out / "shortlist", os.environ.get("PEXELS_API_KEY", ""), os.environ.get("PIXABAY_API_KEY", ""))
        for n in notes:
            print(f"::warning::{n}")
        return 0
    if args.action == "shortlist-get":
        files = recap.get_shortlist(date, out / "shortlist")
        if not files:
            print("no shortlist yet (the workflow may still be running, or it failed)", file=sys.stderr)
            return 1
        print("\n".join(str(f) for f in files))
        return 0
    if args.action == "pick":
        script = json.loads(path.read_text())
        try:
            msg = recap.pick_clip(script, args.story, args.choice, out / "shortlist" / "candidates.json")
        except Exception as exc:  # noqa: BLE001
            print(f"pick failed: {exc}", file=sys.stderr)
            return 1
        path.write_text(json.dumps(script, indent=2, ensure_ascii=False) + "\n")
        print(msg)
        return 0
    if args.action == "render":  # in Actions the uploaded script sits next to the output; locally it's in data/recaps
        script = json.loads(((out / "script.json") if (out / "script.json").exists() else path).read_text())
        try:
            info = recap.render(script, out, images=out / "img", voice=out / "voice", clips=out / "clips")
        except ValueError as exc:
            print(exc, file=sys.stderr)
            return 2
    elif args.action == "images":
        script = json.loads((out / "script.json").read_text())
        notes = recap.fetch_images(script, out / "img", os.environ.get("RECAP_API", ""), os.environ.get("RECAP_SECRET", ""))
        for n in notes:
            print(f"::warning::{n}")
        print(f"{len(script['stories']) - len(notes)} of {len(script['stories'])} AI illustrations")
        return 0
    elif args.action == "frames":  # stills of each story (both cuts) from the broadcast renderer, for a layout check
        from . import motion
        script = json.loads((Path("data/recaps") / f"{date}.json").read_text()) if (Path("data/recaps") / f"{date}.json").exists() else json.loads((out / "script.json").read_text())
        why = motion.available()
        if why:
            print(f"broadcast renderer unavailable here ({why}); run: cd video && npm ci", file=sys.stderr)
            return 1
        files = motion.stills(script, out / "frames")
        print("\n".join(str(f) for f in files))
        return 0
    elif args.action == "voice-gemini":
        script = json.loads((out / "script.json").read_text())
        notes = recap.fetch_voice_gemini(script, out / "voice", os.environ.get("GEMINI_API_KEY", ""))
        for n in notes:
            print(f"::warning::{n}")
        if not notes:
            print("anchor narration ready (Gemini TTS): " + (out / "voice" / "provider.json").read_text())
        return 0
    elif args.action == "voice-backup":
        script = json.loads((out / "script.json").read_text())
        notes = recap.fetch_voice_backup(script, out / "voice", Path(os.environ.get("KOKORO_DIR", "~/.kokoro")).expanduser())
        print("backup narration ready (Kokoro)" if not notes else "no backup narration; the video renders silent")
        for n in notes:
            print(f"::warning::{n}")
        return 0
    elif args.action in ("footage", "voice"):
        script = json.loads((out / "script.json").read_text())
        if args.action == "footage":
            notes = recap.fetch_footage(script, out / "clips", os.environ.get("PEXELS_API_KEY", ""), os.environ.get("PIXABAY_API_KEY", ""))
            print(f"{len(script['stories']) - len(notes)} of {len(script['stories'])} stock clips")
        else:
            notes = recap.fetch_voice(script, out / "voice", os.environ.get("RECAP_API", ""), os.environ.get("RECAP_SECRET", ""))
            print("narration ready" if not notes else "no narration today; the video renders silent")
        for n in notes:
            print(f"::warning::{n}")
        return 0
    elif args.action == "upload":
        script = json.loads(path.read_text())
        try:
            branch = recap.upload(script, out, Path(__file__).resolve().parent.parent)
        except Exception as exc:  # noqa: BLE001
            print(f"upload failed: {exc}", file=sys.stderr)
            return 1
        print(f"pushed {branch}; the Recap release workflow publishes it")
        return 0
    elif args.action == "stamp":
        script = json.loads((out / "script.json").read_text())
        try:
            script = recap.stamp(script, out, now)
        except Exception as exc:  # noqa: BLE001
            print(f"not publishing: {exc}", file=sys.stderr)
            return 1
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(script, indent=2, ensure_ascii=False) + "\n")
        print(f"stamped {path}")
        return 0
    else:
        info = recap.check(out)
    print(json.dumps(info, indent=2))
    return 0 if info["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
