## Newsroom self-review, 2026-12-18

Looked at 66 runs over the last 3 days (98 stories written).
Tick the suggestions you want applied; nothing changes until a person approves it.

- [ ] **tune** · `min_score_to_publish_1_to_10`: Lower min_score_to_publish_1_to_10 from 5 to 4  
  _Why:_ A large number of stories are dropped because they score 4 (206 drops) or 3 (130 drops), while only score 6+ are published given the min score threshold of 5. Lowering min_score_to_publish_1_to_10 to 4 will capture more valid stories without flooding the site.
- [ ] **coverage gap** · `sources`: Add Alibaba (Qwen) source feed to improve coverage for major AI labs  
  _Why:_ xAI, Alibaba (Qwen), and Microsoft have no stories this week, despite xAI and Microsoft being tracked in the sources list. Adding Qwen/Alibaba as a specific source or adjusting feeds will help cover these labs.
- [ ] **tune** · `ai_providers_configured`: Adjust AI provider fallback order to prioritize more stable free providers over Gemini  
  _Why:_ Gemini experiences frequent 503 server busy errors and ReadTimeouts, causing failovers and resting periods. Prioritizing more stable free providers like groq, cerebras, or nvidia in the provider order can reduce run latency.

<details><summary>Statistics the agent reviewed</summary>

```json
{
 "runs": 66,
 "stories_written": 98,
 "source_failures": {},
 "sources_returning_nothing": {},
 "drop_reasons": {
  "not AI": 252,
  "score 4": 206,
  "score 3": 130,
  "score 5": 111,
  "could not verify yet": 80,
  "could not verify yet after a second try": 26,
  "variety": 18,
  "score 2": 8
 },
 "tracked_labs_without_stories_this_week": [
  "xAI",
  "Alibaba (Qwen)",
  "Microsoft"
 ],
 "provider_notes": [
  "gemini/gemini-3.5-flash-lite: 503 (server busy); trying next model",
  "gemini/gemini-3.6-flash: answer cut off; retrying with more room",
  "gemini: unreachable or too slow (ReadTimeout); resting it for 2 minutes",
  "gemini/gemini-3.5-flash-lite: 503 (server busy); trying next model",
  "gemini/gemini-3.6-flash: answer cut off; retrying with more room",
  "gemini: unreachable or too slow (ReadTimeout); resting it for 2 minutes",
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
