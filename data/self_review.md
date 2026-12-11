## Newsroom self-review, 2026-12-11

Looked at 28 runs over the last 3 days (118 stories written).
Tick the suggestions you want applied; nothing changes until a person approves it.

- [ ] **fix source** · `arxiv`: Add request throttling or increase polling intervals for the arXiv source to prevent rate limiting (429 errors). https://export.arxiv.org/api/query?search_query=cat%3Acs.AI+OR+cat%3Acs.C  
  _Why:_ arXiv API is hitting HTTP 429 Rate Limit errors due to too frequent requests.
- [ ] **remove source** · `mistral-news, gdelt, gdelt-india`: Remove or replace inactive or failing news aggregation sources that consistently return no items.  
  _Why:_ Mistral-news, GDELT, and GDELT-india are returning nothing in the vast majority of runs (22/28, 19/28, and 21/28 runs respectively).
- [ ] **coverage gap** · `xAI, Alibaba (Qwen)`: Add dedicated RSS or blog feeds for xAI and Alibaba (Qwen) to ensure adequate coverage of these tracked labs.  
  _Why:_ xAI and Alibaba (Qwen) are tracked labs that have produced zero stories this week.
- [ ] **tune** · `min_score_to_publish_1_to_10`: Review and refine the initial keyword filters and scoring prompt to reduce wasted API calls on non-AI stories and slightly lower the publishing threshold or improve filtering.  
  _Why:_ A very high number of stories are being dropped due to low scores (187 scored 4, 132 scored 3, 91 scored 5) or filtered out as 'not AI' (251).

<details><summary>Statistics the agent reviewed</summary>

```json
{
 "runs": 28,
 "stories_written": 118,
 "source_failures": {
  "arxiv": "2/28 runs; last error: failed: HTTPStatusError: Client error '429 Unknown Error' for url 'https://export.arxiv.org/api/query?search_query=cat%3Acs.AI+OR+cat%3Acs.C"
 },
 "sources_returning_nothing": {
  "mistral-news": "22/28 runs",
  "gdelt": "19/28 runs",
  "gdelt-india": "21/28 runs"
 },
 "drop_reasons": {
  "not AI": 251,
  "score 4": 187,
  "score 3": 132,
  "score 5": 91,
  "could not verify yet": 51,
  "variety": 20,
  "could not verify yet after a second try": 14,
  "duplicate of 64b9c3782f53": 13
 },
 "tracked_labs_without_stories_this_week": [
  "xAI",
  "Alibaba (Qwen)"
 ],
 "provider_notes": [
  "groq/openai/gpt-oss-120b: couldn't force a tool call; retrying without forcing",
  "groq/openai/gpt-oss-120b: garbled tool call",
  "groq/openai/gpt-oss-120b: per-minute limit hit; trying next model",
  "groq/openai/gpt-oss-120b: per-minute limit hit; trying next model",
  "gemini/gemini-3.5-flash-lite: 503 (server busy); trying next model",
  "gemini/gemini-3.6-flash: 503 (server busy); trying next model",
  "gemini/gemini-3.5-flash: 503 (server busy); trying next model",
  "gemini: 503 (server busy) on several tries; resting it for 2 minutes"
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
