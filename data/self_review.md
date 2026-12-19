## Newsroom self-review, 2026-12-19

Looked at 61 runs over the last 3 days (101 stories written).
Tick the suggestions you want applied; nothing changes until a person approves it.

- [ ] **tune** · `min_score_to_publish_1_to_10`: Lower min_score_to_publish_1_to_10 from 5 to 4 to capture viable stories currently being filtered out.  
  _Why:_ A significant number of stories (125 stories with score 3 and 191 with score 4) are being dropped just below the publication threshold of 5, indicating that lowering the threshold slightly could increase coverage without sacrificing quality.
- [ ] **coverage gap** · `sources`: Add or verify specific news feeds and RSS endpoints for xAI, Alibaba (Qwen), and Microsoft to address the tracked labs coverage gap.  
  _Why:_ Major labs xAI, Alibaba (Qwen), and Microsoft produced zero stories this week, despite xAI and microsoft-ai being listed as sources.
- [ ] **tune** · `ai_providers_configured`: Adjust provider priorities or add backoff delays to reduce frequency of Groq per-minute limit hits.  
  _Why:_ Groq provider is frequently hitting per-minute rate limits and failing tool calls, causing fallback delays.

<details><summary>Statistics the agent reviewed</summary>

```json
{
 "runs": 61,
 "stories_written": 101,
 "source_failures": {},
 "sources_returning_nothing": {},
 "drop_reasons": {
  "not AI": 256,
  "score 4": 191,
  "score 3": 125,
  "score 5": 99,
  "could not verify yet": 71,
  "could not verify yet after a second try": 23,
  "variety": 21,
  "score 6": 12
 },
 "tracked_labs_without_stories_this_week": [
  "xAI",
  "Alibaba (Qwen)",
  "Microsoft"
 ],
 "provider_notes": [
  "groq/openai/gpt-oss-120b: couldn't force a tool call; retrying without forcing",
  "groq/openai/gpt-oss-120b: per-minute limit hit; trying next model",
  "groq/openai/gpt-oss-120b: couldn't force a tool call; retrying without forcing",
  "gemini/gemini-3.5-flash-lite: 503 (server busy); trying next model",
  "gemini: unreachable or too slow (ReadTimeout); resting it for 2 minutes",
  "groq/openai/gpt-oss-120b: per-minute limit hit; trying next model",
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
