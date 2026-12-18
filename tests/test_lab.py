"""The Lab: finding new models on the providers' lists and testing them on the bench (offline, with stand-ins)."""
import json
from datetime import timedelta

from agent import bench, lab
from agent.config import load_config
from agent.llm import AllProvidersFailed

from .fakes import NOW


class Lists:
    """Stands in for the providers' /models endpoints."""

    def __init__(self, models):
        self.models = models  # provider base_url fragment -> ids

    def get(self, url, headers=None):
        ids = next((v for k, v in self.models.items() if k in url), [])

        class R:
            def raise_for_status(self):
                pass

            def json(self):
                return {"data": [{"id": i} for i in ids]}
        return R()


class Answers:
    """A model that answers every bench task with its known answer, or one that the free tier won't serve."""

    def __init__(self, spec, dead=False):
        self.spec, self.dead, self.i = spec, dead, 0

    def ask(self, *, system, prompt, schema_name, schema, max_tokens=1500):
        if self.dead:
            raise AllProvidersFailed("x/y: model unavailable (404); trying next model")
        task = next(t for t in self.spec["tasks"] if t["document"] in prompt)
        return {f["key"]: f.get("expect") if f["kind"] != "empty" else [] for f in task["fields"]}


def setup(tmp_path, radar=None):
    data = tmp_path / "data"
    (data / "dpa").mkdir(parents=True)
    (data / "stories.json").write_text("[]")
    (data / "dpa" / "radar.json").write_text(json.dumps({"entries": radar or {}}))
    return load_config(data_dir=data)


def test_only_real_chat_models_are_candidates():
    assert lab.is_chat_model("qwen/qwen4-35b-a3b") and lab.is_chat_model("gemini-4-flash") and lab.is_chat_model("openai/gpt-oss-120b")
    for not_chat in ("text-embedding-005", "nvidia/nv-embedqa-e5-v5", "gemini-2.5-flash-preview-tts", "whisper-large-v3",
                     "meta/llama-guard-4-12b", "imagen-4.0-generate", "google/gemma-3-1b-it", "nvidia/nemoretriever-parse"):
        assert not lab.is_chat_model(not_chat), not_chat


def test_radar_match_needs_the_whole_name():
    radar = [{"key": "nemotron-3-5-decision", "name": "Nemotron 3.5 Decision", "quadrant": "models"},
             {"key": "gemini", "name": "Gemini", "quadrant": "models"},
             {"key": "liteLLM", "name": "Nemotron 3.5 Decision", "quadrant": "tools"}]
    assert lab.radar_match("nvidia/nemotron-3.5-decision-30b", radar)["key"] == "nemotron-3-5-decision"
    assert lab.radar_match("gemini-4-flash", radar) is None  # one-word names are too broad
    assert lab.radar_match("nvidia/nemotron-3-ultra", radar) is None
    assert lab.radar_match("nvidia/nemotron-4-mini", [{"key": "n", "name": "Nvidia Nemotron", "quadrant": "models"}]) is None


def test_first_run_is_a_baseline_then_new_models_get_tested(tmp_path):
    radar = {"qwen4-35b-a3b": {"key": "qwen4-35b-a3b", "name": "Qwen4-35B-A3B", "quadrant": "models", "ring": "assess"}}
    cfg = setup(tmp_path, radar)
    spec = bench.load_tasks()
    env = {p["key_env"]: "k" for p in cfg.providers if p["name"] in ("groq", "nvidia")}
    old = ["meta/llama-3.1-70b-instruct", "nvidia/nv-embedqa-e5-v5", "qwen/qwen4-35b-a3b"]
    lists = Lists({"groq": ["openai/gpt-oss-120b"], "nvidia": old})
    dead = {"nvidia/brand-new-70b"}
    llm_for = lambda p, m: Answers(spec, dead=m in dead)  # noqa: E731
    rep = lab.run(cfg, NOW, env, http=lists, llm_for=llm_for, sleep=lambda s: None)
    # day one: the existing list is the baseline; only the model the radar tracks is tested
    assert rep["new"] == [] and [t["model"] for t in rep["tested"]] == ["qwen/qwen4-35b-a3b"]
    assert rep["tested"][0]["available"] and rep["tested"][0]["score"] > 90 and rep["tested"][0]["trigger"] == "radar"

    # day two: two new models appear; the one the free tier serves gets a score, the other is recorded as not completed
    lists.models["nvidia"] = old + ["nvidia/brand-new-70b", "nvidia/shiny-model-49b"]
    rep = lab.run(cfg, NOW + timedelta(days=1), env, http=lists, llm_for=llm_for, sleep=lambda s: None)
    assert sorted(rep["new"]) == ["nvidia/nvidia/brand-new-70b", "nvidia/nvidia/shiny-model-49b"]
    got = {t["model"]: t for t in rep["tested"]}
    assert got["nvidia/shiny-model-49b"]["available"] and not got["nvidia/brand-new-70b"]["available"]
    assert "gpt-oss-120b" not in str(rep["tested"])  # on the weekly bench already

    # day three: nothing is re-tested (the unreachable one waits a week before trying again)
    rep = lab.run(cfg, NOW + timedelta(days=2), env, http=lists, llm_for=llm_for, sleep=lambda s: None)
    assert rep["tested"] == []
    rep = lab.run(cfg, NOW + timedelta(days=9), env, http=lists, llm_for=llm_for, sleep=lambda s: None)
    assert [t["model"] for t in rep["tested"]] == ["nvidia/brand-new-70b"]

    view = lab.site_view(cfg.data_dir)
    assert view["count"] == 4 and view["tested"] == 2 and view["rows"][0]["model"] == "nvidia/brand-new-70b"
    assert view["rows"][-1]["result"].startswith("FW tested it: ")
    on_radar = lab.for_radar(cfg.data_dir, list(radar.values()))
    assert on_radar["qwen4-35b-a3b"]["result"].startswith("FW tested it")
    assert not (cfg.data_dir / "usage.json").exists()  # never the newsroom's budget
    assert (cfg.data_dir / "lab" / "usage.json").exists()


def test_a_provider_list_that_fails_doesnt_stop_the_others(tmp_path):
    cfg = setup(tmp_path)
    env = {p["key_env"]: "k" for p in cfg.providers if p["name"] in ("groq", "nvidia")}

    class Flaky(Lists):
        def get(self, url, headers=None):
            if "groq" in url:
                raise OSError("down")
            return super().get(url, headers)
    rep = lab.run(cfg, NOW, env, http=Flaky({"nvidia": ["meta/llama-3.1-70b-instruct"]}), llm_for=lambda p, m: None, sleep=lambda s: None)
    assert rep["listed"] == {"nvidia": 1} and "groq: couldn't list models" in rep["notes"][0]


def test_hard_tasks_match_their_generator_and_score_known_answers():
    from agent import bench_hard
    spec = bench.load_tasks()
    hard = [t for t in spec["tasks"] if t["type"] == "hard"]
    assert hard == bench_hard.build()  # answers come from code, never typed by hand
    assert spec["types"]["hard"] == "Hard cases" and len(hard) == 6
    for t in hard:
        perfect = {f["key"]: f["expect"] for f in t["fields"]}
        assert bench.score_task(t, perfect)[0] == 1.0, t["id"]
        assert bench.score_task(t, {})[0] == 0.0
