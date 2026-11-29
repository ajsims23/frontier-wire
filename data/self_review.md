## Newsroom self-review, 2026-11-29

Looked at 29 runs over the last 3 days (68 stories written).
Tick the suggestions you want applied; nothing changes until a person approves it.

- [ ] **remove source** · `mistral-news`: Remove mistral-news from sources as it is consistently returning nothing.  
  _Why:_ Failed to return content in 25 out of 29 runs.
- [ ] **remove source** · `gdelt-india`: Remove gdelt-india from sources due to high failure rate.  
  _Why:_ Failed to return content in 22 out of 29 runs.
- [ ] **tune** · `min_score_to_publish_1_to_10`: Lower min_score_to_publish_1_to_10 from 5 to 4.  
  _Why:_ 100 stories were dropped with a score of 4, while only 25 met the current publish threshold of 5. Lowering the minimum score threshold to 4 will help increase story volume and alleviate under-coverage for tracked labs.
- [ ] **coverage gap** · `xAI, DeepSeek, Alibaba (Qwen)`: Add dedicated query terms or sources for xAI, DeepSeek, and Alibaba (Qwen) to capture missing coverage.  
  _Why:_ xAI, DeepSeek, and Alibaba (Qwen) had no stories this week despite being tracked labs.

<details><summary>Statistics the agent reviewed</summary>

```json
{
 "runs": 29,
 "stories_written": 68,
 "source_failures": {},
 "sources_returning_nothing": {
  "mistral-news": "25/29 runs",
  "gdelt-india": "22/29 runs"
 },
 "drop_reasons": {
  "not AI": 179,
  "score 4": 100,
  "score 3": 62,
  "could not verify yet": 28,
  "score 5": 25,
  "duplicate of 5fc55f8b966b": 21,
  "duplicate of 9794db2730fe": 16,
  "duplicate of 5d94a8a52956": 15
 },
 "tracked_labs_without_stories_this_week": [
  "xAI",
  "DeepSeek",
  "Alibaba (Qwen)"
 ],
 "provider_notes": [
  "gemini: unreachable or too slow (ReadTimeout); resting it for 2 minutes",
  "groq: 429 after retry (rate_limit_exceeded tokens Rate limit reached for model `openai/gpt-oss-120b` in); moving to next provider for this run",
  "nvidia/nvidia/nemotron-3-ultra-550b-a55b: answer cut off; retrying with more room",
  "gemini/gemini-3.5-flash-lite: per-minute limit hit; trying next model",
  "gemini/gemini-3.5-flash-lite: 503 (server busy); trying next model",
  "gemini/gemini-3.6-flash: answer cut off; retrying with more room",
  "gemini/gemini-3.6-flash: answer cut off; retrying with more room",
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
