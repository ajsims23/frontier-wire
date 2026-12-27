## Newsroom self-review, 2026-12-27

Looked at 25 runs over the last 3 days (61 stories written).
Tick the suggestions you want applied; nothing changes until a person approves it.

- [ ] **remove source** · `gdelt-india`: Remove gdelt-india source to save execution time.  
  _Why:_ Returns nothing in 20/25 runs, indicating it is broken or unyielding.
- [ ] **remove source** · `gdelt`: Remove gdelt source due to high failure rate.  
  _Why:_ Returns nothing in 16/25 runs.
- [ ] **tune** · `min_score_to_publish_1_to_10`: Lower min_score_to_publish_1_to_10 from 5 to 4 to capture more stories.  
  _Why:_ 117 stories were dropped with a score of 4 while the threshold is 5, missing potential good content.
- [ ] **coverage gap** · `xAI, DeepSeek, Alibaba (Qwen)`: Add specific RSS feeds or sources for xAI, DeepSeek, and Alibaba (Qwen) to improve coverage.  
  _Why:_ xAI, DeepSeek, and Alibaba (Qwen) have no stories this week despite being tracked labs.

<details><summary>Statistics the agent reviewed</summary>

```json
{
 "runs": 25,
 "stories_written": 61,
 "source_failures": {},
 "sources_returning_nothing": {
  "gdelt-india": "20/25 runs",
  "gdelt": "16/25 runs"
 },
 "drop_reasons": {
  "not AI": 133,
  "score 4": 117,
  "score 3": 59,
  "could not verify yet": 35,
  "score 5": 34,
  "could not verify yet after a second try": 14,
  "variety": 7,
  "duplicate of 49561f72143d": 7
 },
 "tracked_labs_without_stories_this_week": [
  "xAI",
  "DeepSeek",
  "Alibaba (Qwen)"
 ],
 "provider_notes": [
  "gemini/gemini-3.6-flash: answer cut off; retrying with more room",
  "gemini/gemini-3.6-flash: 503 (server busy); trying next model",
  "gemini/gemini-3.5-flash: answer cut off; retrying with more room",
  "gemini/gemini-3.5-flash-lite: 503 (server busy); trying next model",
  "gemini/gemini-3.5-flash-lite: per-minute limit hit; trying next model",
  "gemini/gemini-3.6-flash: answer cut off; retrying with more room",
  "gemini/gemini-3.5-flash-lite: per-minute limit hit; trying next model",
  "gemini/gemini-3.5-flash-lite: 503 (server busy); trying next model"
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
