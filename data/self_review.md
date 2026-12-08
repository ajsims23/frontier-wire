## Newsroom self-review, 2026-12-08

Looked at 27 runs over the last 3 days (89 stories written).
Tick the suggestions you want applied; nothing changes until a person approves it.

- [ ] **remove source** · `gdelt-india`: Remove gdelt-india from the active sources list.  
  _Why:_ Failing frequently (21 out of 27 runs returning nothing) and redundant with other regional sources.
- [ ] **remove source** · `gdelt`: Remove gdelt from the active sources list.  
  _Why:_ Failing frequently, returning nothing in 17 out of 27 runs.
- [ ] **coverage gap** · `xAI`: Add a dedicated direct news or blog RSS source for xAI to improve coverage.  
  _Why:_ xAI had no stories written this week despite being a tracked lab.
- [ ] **tune** · `min_score_to_publish_1_to_10`: Lower min_score_to_publish_1_to_10 from 5 to 4.  
  _Why:_ A high volume of stories (41) are dropping out at score 5, which matches the current minimum threshold. Lowering the threshold to 4 would capture these near-miss stories and increase output.

<details><summary>Statistics the agent reviewed</summary>

```json
{
 "runs": 27,
 "stories_written": 89,
 "source_failures": {},
 "sources_returning_nothing": {
  "gdelt": "17/27 runs",
  "gdelt-india": "21/27 runs"
 },
 "drop_reasons": {
  "not AI": 139,
  "score 4": 74,
  "could not verify yet": 43,
  "score 5": 41,
  "score 3": 30,
  "duplicate of 819f28e69b8a": 16,
  "could not verify yet after a second try": 9,
  "score 6": 9
 },
 "tracked_labs_without_stories_this_week": [
  "xAI"
 ],
 "provider_notes": [
  "groq/openai/gpt-oss-120b: couldn't force a tool call; retrying without forcing",
  "groq/openai/gpt-oss-120b: per-minute limit hit; trying next model",
  "groq/openai/gpt-oss-120b: couldn't force a tool call; retrying without forcing",
  "gemini/gemini-3.5-flash-lite: 503 (server busy); trying next model",
  "gemini/gemini-3.6-flash: 503 (server busy); trying next model",
  "gemini/gemini-3.5-flash: 503 (server busy); trying next model",
  "gemini: 503 (server busy) on several tries; resting it for 2 minutes",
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
