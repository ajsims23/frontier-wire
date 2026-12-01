## Newsroom self-review, 2026-12-01

Looked at 32 runs over the last 3 days (85 stories written).
Tick the suggestions you want applied; nothing changes until a person approves it.

- [ ] **remove source** · `mistral-news`: Remove mistral-news from sources.  
  _Why:_ Returning nothing in 20 out of 32 runs, indicating it is likely inactive or broken.
- [ ] **remove source** · `gdelt-india`: Remove gdelt-india from sources.  
  _Why:_ Returning nothing in 20 out of 32 runs, indicating it is likely dead or inactive.
- [ ] **coverage gap** · `xAI, Alibaba (Qwen)`: Add dedicated RSS feeds or search queries for xAI and Alibaba (Qwen) to improve lab coverage.  
  _Why:_ xAI and Alibaba (Qwen) have no stories this week, indicating an under-coverage gap for these tracked labs.
- [ ] **tune** · `min_score_to_publish_1_to_10`: Lower min_score_to_publish_1_to_10 from 5 to 4 to capture more borderline relevant AI news stories.  
  _Why:_ A large volume of stories (74 scored 4) are just below the publication threshold of 5, causing high rejection rates.
- [ ] **tune** · `ai_providers_configured`: Reorder or diversify the ai_providers_configured list to lean more heavily on available free tiers like groq and cerebras when gemini hits rate limits.  
  _Why:_ Frequent 503 server busy errors and rate limit hits on Gemini free tier models.

<details><summary>Statistics the agent reviewed</summary>

```json
{
 "runs": 32,
 "stories_written": 85,
 "source_failures": {},
 "sources_returning_nothing": {
  "mistral-news": "20/32 runs",
  "gdelt-india": "20/32 runs"
 },
 "drop_reasons": {
  "not AI": 114,
  "score 4": 74,
  "score 3": 58,
  "could not verify yet": 33,
  "score 5": 28,
  "duplicate of 5fc55f8b966b": 21,
  "duplicate of bb44245f7f58": 9,
  "score 2": 8
 },
 "tracked_labs_without_stories_this_week": [
  "xAI",
  "Alibaba (Qwen)"
 ],
 "provider_notes": [
  "gemini/gemini-3.5-flash-lite: 503 (server busy); trying next model",
  "gemini/gemini-3.5-flash-lite: answer cut off; retrying with more room",
  "gemini/gemini-3.5-flash-lite: per-minute limit hit; trying next model",
  "gemini/gemini-3.5-flash-lite: 503 (server busy); trying next model",
  "gemini/gemini-3.6-flash: 503 (server busy); trying next model",
  "gemini/gemini-3.5-flash: 503 (server busy); trying next model",
  "gemini/gemini-3.5-flash-lite: per-minute limit hit; trying next model",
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
