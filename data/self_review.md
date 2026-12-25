## Newsroom self-review, 2026-12-25

Looked at 29 runs over the last 3 days (86 stories written).
Tick the suggestions you want applied; nothing changes until a person approves it.

- [ ] **remove source** · `gdelt`: Remove the gdelt source since it is consistently failing or returning no results.  
  _Why:_ Returning nothing in 19 out of 29 runs.
- [ ] **remove source** · `gdelt-india`: Remove the gdelt-india source due to high failure/empty response rate.  
  _Why:_ Returning nothing in 22 out of 29 runs.
- [ ] **coverage gap** · `xAI, DeepSeek`: Add or check targeted RSS/news feeds for xAI and DeepSeek to improve coverage of these tracked labs.  
  _Why:_ xAI and DeepSeek are tracked labs with zero stories produced this week.
- [ ] **tune** · `min_score_to_publish_1_to_10`: Lower min_score_to_publish_1_to_10 from 5 to 4 to capture more borderline relevant stories and increase story volume.  
  _Why:_ High number of drops due to scores 3 and 4 (175 + 102 drops) while current minimum score is 5.

<details><summary>Statistics the agent reviewed</summary>

```json
{
 "runs": 29,
 "stories_written": 86,
 "source_failures": {},
 "sources_returning_nothing": {
  "gdelt": "19/29 runs",
  "gdelt-india": "22/29 runs"
 },
 "drop_reasons": {
  "not AI": 235,
  "score 4": 175,
  "score 3": 102,
  "could not verify yet": 81,
  "score 5": 67,
  "could not verify yet after a second try": 34,
  "variety": 20,
  "score 2": 15
 },
 "tracked_labs_without_stories_this_week": [
  "xAI",
  "DeepSeek"
 ],
 "provider_notes": [
  "groq/openai/gpt-oss-120b: couldn't force a tool call; retrying without forcing",
  "groq/openai/gpt-oss-120b: couldn't force a tool call; retrying without forcing",
  "groq/openai/gpt-oss-120b: per-minute limit hit; trying next model",
  "groq/qwen/qwen3.8-27b: per-minute limit hit; trying next model",
  "groq/openai/gpt-oss-20b: couldn't force a tool call; retrying without forcing",
  "groq/openai/gpt-oss-120b: per-minute limit hit; trying next model",
  "gemini/gemini-3.5-flash-lite: per-minute limit hit; trying next model",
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
