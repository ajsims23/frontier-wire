## Newsroom self-review, 2026-12-03

Looked at 72 runs over the last 3 days (129 stories written).
Tick the suggestions you want applied; nothing changes until a person approves it.

- [ ] **fix source** · `arxiv`: Add a custom User-Agent header to the arXiv request to prevent 403 Forbidden errors. https://export.arxiv.org/api/query?search_query=cat%3Acs.AI+OR+cat%3Acs.CL+OR  
  _Why:_ arXiv is returning 403 Forbidden errors (5/72 runs), likely due to missing or blocked User-Agent headers.
- [ ] **fix source** · `crunchbase-news`: Update the User-Agent header or request headers for Crunchbase News feed requests to avoid being blocked. https://news.crunchbase.com/feed/  
  _Why:_ Crunchbase News is returning 403 Forbidden errors (3/72 runs).
- [ ] **coverage gap** · `xAI / Alibaba (Qwen)`: Add dedicated sources or RSS feeds for xAI and Alibaba Qwen announcements to capture their latest developments.  
  _Why:_ Tracked labs xAI and Alibaba (Qwen) have produced no stories this week, indicating a potential gap in source coverage.
- [ ] **tune** · `min_score_to_publish_1_to_10`: Consider lowering min_score_to_publish_1_to_10 from 5 to 4 to increase published story volume given the high filtering rate.  
  _Why:_ A high volume of stories (160) are being dropped with score 4 while the publishing threshold is set to 5, and 196 are dropped for not being AI.

<details><summary>Statistics the agent reviewed</summary>

```json
{
 "runs": 72,
 "stories_written": 129,
 "source_failures": {
  "arxiv": "5/72 runs; last error: failed: HTTPStatusError: Client error '403 Forbidden' for url 'https://export.arxiv.org/api/query?search_query=cat%3Acs.AI+OR+cat%3Acs.CL+OR",
  "crunchbase-news": "3/72 runs; last error: failed: HTTPStatusError: Client error '403 Forbidden' for url 'https://news.crunchbase.com/feed/'\nFor more information check: https://develo"
 },
 "sources_returning_nothing": {},
 "drop_reasons": {
  "not AI": 196,
  "score 4": 160,
  "score 5": 79,
  "score 3": 77,
  "could not verify yet": 43,
  "duplicate of bb44245f7f58": 16,
  "variety": 15,
  "score 2": 11
 },
 "tracked_labs_without_stories_this_week": [
  "xAI",
  "Alibaba (Qwen)"
 ],
 "provider_notes": [
  "groq/openai/gpt-oss-120b: garbled tool call",
  "groq/openai/gpt-oss-120b: garbled tool call",
  "gemini/gemini-3.5-flash-lite: answer cut off; retrying with more room",
  "gemini/gemini-3.5-flash-lite: answer cut off; retrying with more room",
  "gemini/gemini-3.5-flash-lite: 503 (server busy); trying next model",
  "gemini: unreachable or too slow (ConnectTimeout); resting it for 2 minutes",
  "groq/openai/gpt-oss-120b: couldn't force a tool call; retrying without forcing",
  "groq/openai/gpt-oss-120b: per-minute limit hit; trying next model"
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
