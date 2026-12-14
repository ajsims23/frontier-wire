## Newsroom self-review, 2026-12-14

Looked at 24 runs over the last 3 days (82 stories written).
Tick the suggestions you want applied; nothing changes until a person approves it.

- [ ] **remove source** · `gdelt-india`: Remove gdelt-india from the sources list.  
  _Why:_ Failed to return data in 23 out of 24 runs.
- [ ] **remove source** · `mistral-news`: Remove mistral-news from the sources list.  
  _Why:_ Failed to return data in 22 out of 24 runs.
- [ ] **remove source** · `gdelt`: Remove gdelt from the sources list.  
  _Why:_ Failed to return data in 13 out of 24 runs.
- [ ] **coverage gap** · `xAI and Alibaba (Qwen)`: Add specific RSS feeds or monitoring queries for xAI and Alibaba (Qwen) to capture their announcements.  
  _Why:_ Tracked labs xAI and Alibaba (Qwen) have produced no stories this week.
- [ ] **tune** · `min_score_to_publish_1_to_10`: Lower min_score_to_publish_1_to_10 from 5 to 4 to increase published story volume.  
  _Why:_ A large number of candidate stories (121 total across score 3 and 4) are just below the publish threshold of 5.

<details><summary>Statistics the agent reviewed</summary>

```json
{
 "runs": 24,
 "stories_written": 82,
 "source_failures": {},
 "sources_returning_nothing": {
  "mistral-news": "22/24 runs",
  "gdelt": "13/24 runs",
  "gdelt-india": "23/24 runs"
 },
 "drop_reasons": {
  "not AI": 120,
  "score 4": 73,
  "score 3": 48,
  "score 5": 32,
  "could not verify yet": 19,
  "could not verify yet after a second try": 9,
  "variety": 8,
  "duplicate of 8176e92ea46f": 7
 },
 "tracked_labs_without_stories_this_week": [
  "xAI",
  "Alibaba (Qwen)"
 ],
 "provider_notes": [
  "groq/openai/gpt-oss-120b: couldn't force a tool call; retrying without forcing",
  "groq/openai/gpt-oss-120b: couldn't force a tool call; retrying without forcing",
  "gemini/gemini-3.5-flash-lite: 503 (server busy); trying next model",
  "gemini/gemini-3.6-flash: answer cut off; retrying with more room",
  "gemini: unreachable or too slow (ReadTimeout); resting it for 2 minutes",
  "gemini/gemini-3.5-flash-lite: 503 (server busy); trying next model",
  "gemini/gemini-3.6-flash: answer cut off; retrying with more room",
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
