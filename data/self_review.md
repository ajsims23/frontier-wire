## Newsroom self-review, 2026-12-24

Looked at 32 runs over the last 3 days (84 stories written).
Tick the suggestions you want applied; nothing changes until a person approves it.

- [ ] **remove source** · `gdelt`: Remove the gdelt source.  
  _Why:_ gdelt returns no data in 17 out of 32 runs, consuming API calls without results.
- [ ] **remove source** · `gdelt-india`: Remove the gdelt-india source.  
  _Why:_ gdelt-india returns no data in 22 out of 32 runs, wasting resources.
- [ ] **add source** · `deepseek`: Add a source to monitor DeepSeek lab announcements and releases.  
  _Why:_ DeepSeek lab is tracked but produces no stories; a dedicated source would close this gap.
- [ ] **add source** · `xai-blog`: Add a source for xAI blog or press releases.  
  _Why:_ xAI lab is tracked without stories; a specific blog or press‑release source would improve coverage.
- [ ] **tune** · `min_score_to_publish_1_to_10`: Set min_score_to_publish_1_to_10 to 4.  
  _Why:_ 152 stories were dropped for score 4; lowering the threshold can increase useful output.

<details><summary>Statistics the agent reviewed</summary>

```json
{
 "runs": 32,
 "stories_written": 84,
 "source_failures": {},
 "sources_returning_nothing": {
  "gdelt-india": "22/32 runs",
  "gdelt": "17/32 runs"
 },
 "drop_reasons": {
  "not AI": 210,
  "score 4": 152,
  "score 3": 89,
  "could not verify yet": 82,
  "score 5": 62,
  "could not verify yet after a second try": 31,
  "score 2": 14,
  "variety": 13
 },
 "tracked_labs_without_stories_this_week": [
  "xAI",
  "DeepSeek"
 ],
 "provider_notes": [
  "groq/openai/gpt-oss-120b: garbled tool call",
  "groq/openai/gpt-oss-120b: garbled tool call",
  "groq/qwen/qwen3.8-27b: request over its 7,000-token limit; retrying with a 2,122-token answer",
  "groq/qwen/qwen3.8-27b: request too large for this model; trying next model",
  "gemini/gemini-3.5-flash-lite: 503 (server busy); trying next model",
  "gemini/gemini-3.6-flash: answer cut off; retrying with more room",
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
