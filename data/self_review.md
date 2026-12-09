## Newsroom self-review, 2026-12-09

Looked at 28 runs over the last 3 days (101 stories written).
Tick the suggestions you want applied; nothing changes until a person approves it.

- [ ] **remove source** · `gdelt-india`: Remove gdelt-india source to save check time.  
  _Why:_ Returning nothing in over 60% of runs (20/28).
- [ ] **remove source** · `gdelt`: Remove gdelt source.  
  _Why:_ Returning nothing in over 60% of runs (17/28).
- [ ] **remove source** · `mistral-news`: Remove mistral-news source.  
  _Why:_ Returning nothing in over 57% of runs (16/28).
- [ ] **tune** · `min_score_to_publish_1_to_10`: Raise min_score_to_publish_1_to_10 from 5 to 6 to reduce low-quality published outputs.  
  _Why:_ High volume of rejected stories scored 4 (101 drops) vs 53 published (score 5). Raising the publishing threshold or filtering non-AI content earlier will save generation cycles.

<details><summary>Statistics the agent reviewed</summary>

```json
{
 "runs": 28,
 "stories_written": 101,
 "source_failures": {
  "arxiv": "2/28 runs; last error: failed: ReadTimeout: The read operation timed out"
 },
 "sources_returning_nothing": {
  "gdelt": "17/28 runs",
  "gdelt-india": "20/28 runs",
  "mistral-news": "16/28 runs"
 },
 "drop_reasons": {
  "not AI": 175,
  "score 4": 101,
  "score 3": 59,
  "score 5": 53,
  "could not verify yet": 48,
  "variety": 11,
  "could not verify yet after a second try": 10,
  "score 2": 9
 },
 "tracked_labs_without_stories_this_week": [
  "Google DeepMind",
  "xAI"
 ],
 "provider_notes": [
  "groq/openai/gpt-oss-120b: couldn't force a tool call; retrying without forcing",
  "groq: 429 after retry (rate_limit_exceeded tokens Rate limit reached for model `openai/gpt-oss-120b` in); moving to next provider for this run",
  "gemini/gemini-3.5-flash-lite: 503 (server busy); trying next model",
  "gemini/gemini-3.6-flash: 503 (server busy); trying next model",
  "gemini: unreachable or too slow (ReadTimeout); resting it for 2 minutes",
  "nvidia: unreachable or too slow (ReadTimeout); resting it for 2 minutes",
  "cerebras: payment required (402) \u2014 free quota used up or billing needed; skipping provider",
  "every provider is resting; waiting 0s for the first to come back"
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
