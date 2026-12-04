## Newsroom self-review, 2026-12-04

Looked at 95 runs over the last 3 days (126 stories written).
Tick the suggestions you want applied; nothing changes until a person approves it.

- [ ] **fix source** · `arxiv`: Implement exponential backoff and cache recent queries; if 429 persists, switch to the alternative export.arxiv.org endpoint (e.g., https://arxiv.org/api/query). _(contains an address suggested by the agent; check it before using)_  
  _Why:_ arxiv hits HTTP 429 rate limits in 6/95 runs, causing missed papers.
- [ ] **remove source** · `crunchbase-news`: Remove crunchbase-news from the source list until a reliable free alternative is found.  
  _Why:_ crunchbase-news returns HTTP 403 in 11/95 runs, indicating permanent blocking.
- [ ] **add source** · `xAI`: Add a dedicated free RSS or blog feed for xAI announcements.  
  _Why:_ Tracked lab xAI produced no stories this week.
- [ ] **add source** · `Alibaba (Qwen)`: Add a free source (e.g., Alibaba AI blog or news RSS) to capture Qwen updates.  
  _Why:_ Tracked lab Alibaba (Qwen) produced no stories this week.
- [ ] **tune** · `min_score_to_publish`: Lower min_score_to_publish from 5 to 4 to increase usable story volume while still maintaining quality.  
  _Why:_ 191 stories were dropped due to score 4 (below the current min_score_to_publish of 5).

<details><summary>Statistics the agent reviewed</summary>

```json
{
 "runs": 95,
 "stories_written": 126,
 "source_failures": {
  "arxiv": "6/95 runs; last error: failed: HTTPStatusError: Client error '429 Unknown Error' for url 'https://export.arxiv.org/api/query?search_query=cat%3Acs.AI+OR+cat%3Acs.C",
  "crunchbase-news": "11/95 runs; last error: failed: HTTPStatusError: Client error '403 Forbidden' for url 'https://news.crunchbase.com/feed/'\nFor more information check: https://develo",
  "microsoft-ai": "3/95 runs; last error: failed: TooManyRedirects: Exceeded maximum allowed redirects."
 },
 "sources_returning_nothing": {},
 "drop_reasons": {
  "not AI": 244,
  "score 4": 191,
  "score 3": 97,
  "score 5": 85,
  "could not verify yet": 45,
  "variety": 19,
  "score 6": 19,
  "score 2": 14
 },
 "tracked_labs_without_stories_this_week": [
  "xAI",
  "Alibaba (Qwen)"
 ],
 "provider_notes": [
  "gemini/gemini-3.6-flash: 503 (server busy); trying next model",
  "gemini/gemini-3.5-flash: 503 (server busy); trying next model",
  "gemini/gemini-3.5-flash-lite: 503 (server busy); trying next model",
  "gemini/gemini-3.6-flash: 503 (server busy); trying next model",
  "gemini: 429 after retry (429  You exceeded your current quota, please check your plan and billing details); moving to next provider for this run",
  "gemini/gemini-3.5-flash-lite: 503 (server busy); trying next model",
  "gemini: 429 after retry (429  You exceeded your current quota, please check your plan and billing details); moving to next provider for this run",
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
