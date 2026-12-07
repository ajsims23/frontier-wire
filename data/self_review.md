## Newsroom self-review, 2026-12-07

Looked at 59 runs over the last 3 days (69 stories written).
Tick the suggestions you want applied; nothing changes until a person approves it.

- [ ] **fix source** · `crunchbase-news`: Fix or replace the Crunchbase News RSS feed URL. https://news.crunchbase.com/feed/  
  _Why:_ Crunchbase News feed is returning 403 Forbidden errors in multiple runs.
- [ ] **coverage gap** · `xAI`: Add more direct tracking or sources for xAI announcements.  
  _Why:_ xAI had no stories written this week despite being a tracked lab.
- [ ] **tune** · `min_score_to_publish_1_to_10`: Lower the min_score_to_publish_1_to_10 threshold from 5 to 4 to capture borderline relevant stories.  
  _Why:_ A significant number of stories (97) scored 4, just below the publishing threshold of 5, leading to potential missed content.

<details><summary>Statistics the agent reviewed</summary>

```json
{
 "runs": 59,
 "stories_written": 69,
 "source_failures": {
  "crunchbase-news": "8/59 runs; last error: failed: HTTPStatusError: Client error '403 Forbidden' for url 'https://news.crunchbase.com/feed/'\nFor more information check: https://develo"
 },
 "sources_returning_nothing": {},
 "drop_reasons": {
  "not AI": 127,
  "score 4": 97,
  "score 3": 68,
  "score 5": 50,
  "could not verify yet": 37,
  "duplicate of 819f28e69b8a": 14,
  "score 6": 11,
  "could not verify yet after a second try": 9
 },
 "tracked_labs_without_stories_this_week": [
  "xAI"
 ],
 "provider_notes": [
  "groq/openai/gpt-oss-120b: per-minute limit hit; trying next model",
  "groq/openai/gpt-oss-120b: couldn't force a tool call; retrying without forcing",
  "gemini/gemini-3.5-flash-lite: per-minute limit hit; trying next model",
  "gemini/gemini-3.5-flash-lite: 503 (server busy); trying next model",
  "gemini/gemini-3.5-flash-lite: per-minute limit hit; trying next model",
  "gemini/gemini-3.5-flash-lite: 503 (server busy); trying next model",
  "gemini/gemini-3.5-flash-lite: 503 (server busy); trying next model",
  "gemini/gemini-3.5-flash-lite: per-minute limit hit; trying next model"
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
