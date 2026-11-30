## Newsroom self-review, 2026-11-30

Looked at 26 runs over the last 3 days (66 stories written).
Tick the suggestions you want applied; nothing changes until a person approves it.

- [ ] **remove source** · `mistral-news`: Remove mistral-news source as it is consistently returning nothing.  
  _Why:_ mistral-news failed to return content in 25 out of 26 runs.
- [ ] **remove source** · `gdelt-india`: Remove gdelt-india source due to high failure rate.  
  _Why:_ gdelt-india failed to return content in 23 out of 26 runs.
- [ ] **remove source** · `gdelt`: Remove gdelt source due to frequent empty returns.  
  _Why:_ gdelt failed to return content in 14 out of 26 runs.
- [ ] **coverage gap** · `xAI`: Add or adjust tracking/sources for xAI and Alibaba (Qwen) to address the coverage gap.  
  _Why:_ xAI and Alibaba (Qwen) have tracked labs without stories this week.

<details><summary>Statistics the agent reviewed</summary>

```json
{
 "runs": 26,
 "stories_written": 66,
 "source_failures": {},
 "sources_returning_nothing": {
  "mistral-news": "25/26 runs",
  "gdelt": "14/26 runs",
  "gdelt-india": "23/26 runs"
 },
 "drop_reasons": {
  "not AI": 128,
  "score 4": 66,
  "score 3": 46,
  "duplicate of 5fc55f8b966b": 28,
  "could not verify yet": 22,
  "score 5": 21,
  "duplicate of 9794db2730fe": 16,
  "duplicate of 8e7a06808520": 8
 },
 "tracked_labs_without_stories_this_week": [
  "xAI",
  "Alibaba (Qwen)"
 ],
 "provider_notes": [
  "gemini/gemini-3.6-flash: answer cut off; retrying with more room",
  "gemini/gemini-3.5-flash-lite: per-minute limit hit; trying next model",
  "gemini/gemini-3.5-flash-lite: 503 (server busy); trying next model",
  "gemini/gemini-3.5-flash-lite: 503 (server busy); trying next model",
  "gemini/gemini-3.6-flash: answer cut off; retrying with more room",
  "gemini/gemini-3.5-flash-lite: per-minute limit hit; trying next model",
  "gemini/gemini-3.5-flash-lite: 503 (server busy); trying next model",
  "gemini/gemini-3.5-flash-lite: answer cut off; retrying with more room"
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
