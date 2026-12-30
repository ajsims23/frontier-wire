## Newsroom self-review, 2026-12-30

Looked at 28 runs over the last 3 days (78 stories written).
Tick the suggestions you want applied; nothing changes until a person approves it.

- [ ] **fix source** · `gdelt`: Check and update the GDELT API endpoint or authentication; ensure the query parameters match the current API spec.  
  _Why:_ gdelt returned nothing in 16 of 28 runs, likely due to API change or endpoint issue.
- [ ] **remove source** · `gdelt-india`: Temporarily remove gdelt-india from the source list until a reliable feed is restored.  
  _Why:_ gdelt‑india returned nothing in 21 of 28 runs, providing no value and wasting run slots.
- [ ] **add source** · `Alibaba (Qwen)`: Add a dedicated source for Qwen/Alibaba AI news (e.g., monitor their blog or RSS feed).  
  _Why:_ The Alibaba (Qwen) lab produced no stories this week, indicating a coverage gap for major Chinese AI research.
- [ ] **coverage gap** · `Alibaba (Qwen)`: Create a custom scraper or RSS monitor for Alibaba’s AI announcements and feed it into the pipeline.  
  _Why:_ No stories were generated from the tracked lab "Alibaba (Qwen)" despite being listed, suggesting under‑coverage.
- [ ] **tune** · `min_score_to_publish_1_to_10`: Lower min_score_to_publish from 5 to 4 to capture more borderline‑quality stories while still filtering low‑score content.  
  _Why:_ 108 stories were dropped for score 4 and 67 for score 3; the current min_score_to_publish is 5, which may be too strict.

<details><summary>Statistics the agent reviewed</summary>

```json
{
 "runs": 28,
 "stories_written": 78,
 "source_failures": {},
 "sources_returning_nothing": {
  "gdelt": "16/28 runs",
  "gdelt-india": "21/28 runs"
 },
 "drop_reasons": {
  "not AI": 117,
  "score 4": 108,
  "score 3": 67,
  "could not verify yet": 39,
  "score 5": 33,
  "duplicate of a11cfe078dc6": 11,
  "variety": 10,
  "could not verify yet after a second try": 9
 },
 "tracked_labs_without_stories_this_week": [
  "Alibaba (Qwen)"
 ],
 "provider_notes": [
  "gemini/gemini-3.5-flash-lite: 503 (server busy); trying next model",
  "gemini/gemini-3.6-flash: answer cut off; retrying with more room",
  "gemini: unreachable or too slow (ReadTimeout); resting it for 2 minutes",
  "groq/openai/gpt-oss-120b: couldn't force a tool call; retrying without forcing",
  "groq/openai/gpt-oss-120b: per-minute limit hit; trying next model",
  "groq/qwen/qwen3.8-27b: couldn't force a tool call; retrying without forcing",
  "groq/openai/gpt-oss-120b: per-minute limit hit; trying next model",
  "groq/openai/gpt-oss-120b: per-minute limit hit; trying next model"
 ],
 "current_settings": {
  "min_score_to_publish_1_to_10": 5,
  "max_stories_per_run": 10,
  "ai_providers_configured": [
   "gemini",
   "groq",
   "nvidia",
   "cerebras"
  ],
  "sources": [
   "openai",
   "deepmind",
   "google-ai",
   "huggingface",
   "nvidia",
   "anthropic",
   "meta-ai",
   "xai",
   "microsoft-ai",
   "mistral",
   "mistral-news",
   "hf-models",
   "arxiv",
   "hf-papers",
   "gdelt",
   "hn",
   "techcrunch-ai",
   "verge-ai",
   "mit-tr-ai",
   "ars-ai",
   "aim",
   "inc42",
   "medianama",
   "mint-tech",
   "et-tech",
   "yourstory",
   "gdelt-india",
   "crunchbase-news",
   "import-ai",
   "simon-willison",
   "sam-altman",
   "bluesky"
  ]
 }
}
```

</details>
