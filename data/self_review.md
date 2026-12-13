## Newsroom self-review, 2026-12-13

Looked at 25 runs over the last 3 days (108 stories written).
Tick the suggestions you want applied; nothing changes until a person approves it.

- [ ] **remove source** · `mistral-news`: Remove mistral-news as a source since it is consistently returning nothing.  
  _Why:_ Failed in 23 out of 25 runs, providing virtually no content.
- [ ] **remove source** · `gdelt-india`: Remove gdelt-india due to high failure rate.  
  _Why:_ Failed in 22 out of 25 runs and provides little coverage for Indian AI news.
- [ ] **remove source** · `gdelt`: Remove gdelt due to poor reliability across runs.  
  _Why:_ Failed in 16 out of 25 runs.
- [ ] **coverage gap** · `xAI / Alibaba (Qwen)`: Add dedicated RSS feeds or primary blog sources for xAI and Alibaba (Qwen) to improve coverage of these labs.  
  _Why:_ xAI and Alibaba (Qwen) have tracked labs without any stories this week.

<details><summary>Statistics the agent reviewed</summary>

```json
{
 "runs": 25,
 "stories_written": 108,
 "source_failures": {},
 "sources_returning_nothing": {
  "mistral-news": "23/25 runs",
  "gdelt": "16/25 runs",
  "gdelt-india": "22/25 runs"
 },
 "drop_reasons": {
  "not AI": 192,
  "score 4": 136,
  "score 3": 101,
  "score 5": 62,
  "could not verify yet": 31,
  "variety": 16,
  "could not verify yet after a second try": 13,
  "duplicate of dc78a3e837b5": 6
 },
 "tracked_labs_without_stories_this_week": [
  "xAI",
  "Alibaba (Qwen)"
 ],
 "provider_notes": [
  "gemini/gemini-3.5-flash-lite: 503 (server busy); trying next model",
  "gemini: unreachable or too slow (ReadTimeout); resting it for 2 minutes",
  "groq/openai/gpt-oss-120b: couldn't force a tool call; retrying without forcing",
  "groq/openai/gpt-oss-120b: couldn't force a tool call; retrying without forcing",
  "groq/openai/gpt-oss-120b: garbled tool call",
  "groq/openai/gpt-oss-120b: garbled tool call",
  "groq/qwen/qwen3.8-27b: couldn't force a tool call; retrying without forcing",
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
