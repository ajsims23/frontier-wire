## Newsroom self-review, 2026-12-10

Looked at 28 runs over the last 3 days (113 stories written).
Tick the suggestions you want applied; nothing changes until a person approves it.

- [ ] **remove source** · `mistral-news`: Remove mistral-news from sources  
  _Why:_ Returned nothing in 20 out of 28 runs, indicating it is an unreliable or dead feed.
- [ ] **remove source** · `gdelt`: Remove gdelt from sources  
  _Why:_ Returned nothing in 17/28 runs, contributing little value.
- [ ] **remove source** · `gdelt-india`: Remove gdelt-india from sources  
  _Why:_ Returned nothing in 19/28 runs, providing poor regional coverage.
- [ ] **coverage gap** · `Google DeepMind, xAI, DeepSeek`: Investigate and fix parsing or query parameters for Google DeepMind, xAI, and DeepSeek to ensure lab coverage.  
  _Why:_ Google DeepMind, xAI, and DeepSeek had zero stories written this week, indicating a lack of coverage or successful extraction for major labs.
- [ ] **tune** · `min_score_to_publish_1_to_10`: Lower min_score_to_publish_1_to_10 from 5 to 4 to capture more viable stories that currently miss the cutoff.  
  _Why:_ A high number of items (142 scored 4 and 92 scored 3) are rejected just below the threshold of 5, while 75 score 5 items passed. Lowering the minimum score threshold to 4 could increase quality story volume without dropping too low.

<details><summary>Statistics the agent reviewed</summary>

```json
{
 "runs": 28,
 "stories_written": 113,
 "source_failures": {
  "arxiv": "2/28 runs; last error: failed: ReadTimeout: The read operation timed out"
 },
 "sources_returning_nothing": {
  "mistral-news": "20/28 runs",
  "gdelt": "17/28 runs",
  "gdelt-india": "19/28 runs"
 },
 "drop_reasons": {
  "not AI": 237,
  "score 4": 142,
  "score 3": 92,
  "score 5": 75,
  "could not verify yet": 56,
  "variety": 22,
  "could not verify yet after a second try": 13,
  "score 2": 12
 },
 "tracked_labs_without_stories_this_week": [
  "Google DeepMind",
  "xAI",
  "DeepSeek"
 ],
 "provider_notes": [
  "gemini/gemini-3.5-flash-lite: 503 (server busy); trying next model",
  "gemini/gemini-3.5-flash-lite: 503 (server busy); trying next model",
  "gemini/gemini-3.6-flash: answer cut off; retrying with more room",
  "gemini/gemini-3.6-flash: answer cut off; retrying with more room",
  "gemini/gemini-3.5-flash-lite: 503 (server busy); trying next model",
  "gemini/gemini-3.6-flash: answer cut off; retrying with more room",
  "gemini/gemini-3.5-flash-lite: 503 (server busy); trying next model",
  "gemini/gemini-3.6-flash: answer cut off; retrying with more room"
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
