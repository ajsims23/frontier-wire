## Newsroom self-review, 2026-12-05

Looked at 110 runs over the last 3 days (104 stories written).
Tick the suggestions you want applied; nothing changes until a person approves it.

- [ ] **fix source** · `crunchbase-news`: Check and update the feed URL or add required headers (e.g., User-Agent) to avoid the 403. https://news.crunchbase.com/feed/  
  _Why:_ crunchbase-news returns 403 Forbidden on most runs, causing many missed stories.
- [ ] **remove source** · `arxiv`: Remove arxiv from the source list and consider a more reliable free API if needed.  
  _Why:_ arxiv times out in 7 of 110 runs, slowing the pipeline without yielding results.
- [ ] **coverage gap** · `xAI`: Add a dedicated source for xAI announcements (e.g., their blog or news feed).  
  _Why:_ The lab xAI was tracked but produced no stories this week, indicating a coverage gap.
- [ ] **tune** · `min_score_to_publish_1_to_10`: Raise min_score_to_publish_1_to_10 from 5 to 6 to improve overall story quality.  
  _Why:_ 178 stories were dropped for score 4, suggesting the current min_score_to_publish=5 lets many low‑quality items through.
- [ ] **fix source** · `microsoft-ai`: Update the Microsoft AI source URL to the current feed location or handle redirects properly.  
  _Why:_ microsoft-ai fails with TooManyRedirects, indicating an outdated or incorrect endpoint.

<details><summary>Statistics the agent reviewed</summary>

```json
{
 "runs": 110,
 "stories_written": 104,
 "source_failures": {
  "arxiv": "7/110 runs; last error: failed: ReadTimeout: The read operation timed out",
  "crunchbase-news": "18/110 runs; last error: failed: HTTPStatusError: Client error '403 Forbidden' for url 'https://news.crunchbase.com/feed/'\nFor more information check: https://develo",
  "microsoft-ai": "3/110 runs; last error: failed: TooManyRedirects: Exceeded maximum allowed redirects."
 },
 "sources_returning_nothing": {},
 "drop_reasons": {
  "not AI": 250,
  "score 4": 178,
  "score 3": 116,
  "score 5": 87,
  "could not verify yet": 49,
  "score 6": 19,
  "score 2": 17,
  "duplicate of dc4a81864d8b": 13
 },
 "tracked_labs_without_stories_this_week": [
  "xAI"
 ],
 "provider_notes": [
  "gemini: 503 (server busy) on several tries; resting it for 2 minutes",
  "groq/openai/gpt-oss-120b: couldn't force a tool call; retrying without forcing",
  "groq/openai/gpt-oss-120b: couldn't force a tool call; retrying without forcing",
  "groq/openai/gpt-oss-120b: per-minute limit hit; trying next model",
  "groq/openai/gpt-oss-120b: per-minute limit hit; trying next model",
  "groq/openai/gpt-oss-120b: couldn't force a tool call; retrying without forcing",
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
