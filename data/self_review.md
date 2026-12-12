## Newsroom self-review, 2026-12-12

Looked at 25 runs over the last 3 days (113 stories written).
Tick the suggestions you want applied; nothing changes until a person approves it.

- [ ] **remove source** · `mistral-news`: Remove mistral-news from sources.  
  _Why:_ Returning nothing in 22 out of 25 runs.
- [ ] **remove source** · `gdelt-india`: Remove gdelt-india from sources.  
  _Why:_ Returning nothing in 21 out of 25 runs.
- [ ] **remove source** · `gdelt`: Remove gdelt from sources.  
  _Why:_ Returning nothing in 19 out of 25 runs.
- [ ] **tune** · `min_score_to_publish_1_to_10`: Lower min_score_to_publish_1_to_10 from 5 to 4.  
  _Why:_ Large volume of stories dropped for score 4 (173) while min score is 5. Lowering min score to 4 would capture more valid stories without paid models.

<details><summary>Statistics the agent reviewed</summary>

```json
{
 "runs": 25,
 "stories_written": 113,
 "source_failures": {},
 "sources_returning_nothing": {
  "mistral-news": "22/25 runs",
  "gdelt-india": "21/25 runs",
  "gdelt": "19/25 runs"
 },
 "drop_reasons": {
  "not AI": 238,
  "score 4": 173,
  "score 3": 131,
  "score 5": 85,
  "could not verify yet": 42,
  "variety": 22,
  "could not verify yet after a second try": 16,
  "duplicate of 75868dfac9d3": 8
 },
 "tracked_labs_without_stories_this_week": [
  "xAI",
  "Alibaba (Qwen)"
 ],
 "provider_notes": [
  "groq/openai/gpt-oss-120b: couldn't force a tool call; retrying without forcing",
  "groq/openai/gpt-oss-120b: garbled tool call",
  "groq/openai/gpt-oss-120b: garbled tool call",
  "groq/qwen/qwen3.8-27b: couldn't force a tool call; retrying without forcing",
  "gemini/gemini-3.5-flash-lite: 503 (server busy); trying next model",
  "gemini/gemini-3.6-flash: answer cut off; retrying with more room",
  "gemini/gemini-3.5-flash-lite: 503 (server busy); trying next model",
  "gemini: unreachable or too slow (ReadTimeout); resting it for 2 minutes"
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
