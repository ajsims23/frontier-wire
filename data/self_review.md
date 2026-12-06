## Newsroom self-review, 2026-12-06

Looked at 88 runs over the last 3 days (89 stories written).
Tick the suggestions you want applied; nothing changes until a person approves it.

- [ ] **remove source** · `crunchbase-news`: Remove crunchbase-news from the sources list until the feed access issue is resolved. https://news.crunchbase.com/feed/  
  _Why:_ Crunchbase news is failing frequently with HTTP 403 Forbidden errors across multiple runs.
- [ ] **coverage gap** · `xAI`: Investigate or add an alternative RSS/news source for xAI to ensure coverage.  
  _Why:_ xAI has produced zero stories this week despite being tracked.
- [ ] **tune** · `min_score_to_publish_1_to_10`: Lower min_score_to_publish_1_to_10 from 5 to 4.  
  _Why:_ There is a high volume of articles dropped due to scoring 4 (151 drops) just below the publication threshold of 5, while scores of 5 only yielded 63 published stories. Lowering the minimum publication score from 5 to 4 could significantly increase story output without relying on paid APIs.

<details><summary>Statistics the agent reviewed</summary>

```json
{
 "runs": 88,
 "stories_written": 89,
 "source_failures": {
  "crunchbase-news": "16/88 runs; last error: failed: HTTPStatusError: Client error '403 Forbidden' for url 'https://news.crunchbase.com/feed/'\nFor more information check: https://develo",
  "microsoft-ai": "2/88 runs; last error: failed: TooManyRedirects: Exceeded maximum allowed redirects.",
  "arxiv": "2/88 runs; last error: failed: ReadTimeout: The read operation timed out"
 },
 "sources_returning_nothing": {},
 "drop_reasons": {
  "not AI": 203,
  "score 4": 151,
  "score 3": 107,
  "score 5": 63,
  "could not verify yet": 44,
  "score 6": 22,
  "score 2": 15,
  "duplicate of dc4a81864d8b": 13
 },
 "tracked_labs_without_stories_this_week": [
  "xAI"
 ],
 "provider_notes": [
  "groq/openai/gpt-oss-120b: couldn't force a tool call; retrying without forcing",
  "groq/openai/gpt-oss-120b: per-minute limit hit; trying next model",
  "groq/openai/gpt-oss-120b: couldn't force a tool call; retrying without forcing",
  "groq/openai/gpt-oss-120b: answer cut off; retrying with more room",
  "groq/openai/gpt-oss-120b: per-minute limit hit; trying next model",
  "groq/openai/gpt-oss-120b: couldn't force a tool call; retrying without forcing",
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
