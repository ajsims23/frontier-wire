## Newsroom self-review, 2026-12-20

Looked at 44 runs over the last 3 days (95 stories written).
Tick the suggestions you want applied; nothing changes until a person approves it.

- [ ] **tune** · `xAI`: Review the xAI source configuration or check if recent xAI announcements are being incorrectly dropped as 'not AI' or low score.  
  _Why:_ xAI has no stories this week, indicating potential under-coverage or filtering issues.
- [ ] **tune** · `min_score_to_publish_1_to_10`: Lower the minimum score to publish from 5 to 4 to increase output quality and capture more borderline stories.  
  _Why:_ A high volume of stories (151 for score 4, 86 for score 3) are being dropped just below the publishing threshold of 5.
- [ ] **tune** · `verification`: Increase the verification timeout or retry delay to reduce verification drop rates on free services.  
  _Why:_ A significant number of items (66 + 26) are failing verification checks ('could not verify yet').

<details><summary>Statistics the agent reviewed</summary>

```json
{
 "runs": 44,
 "stories_written": 95,
 "source_failures": {},
 "sources_returning_nothing": {},
 "drop_reasons": {
  "not AI": 214,
  "score 4": 151,
  "score 3": 86,
  "score 5": 68,
  "could not verify yet": 66,
  "could not verify yet after a second try": 26,
  "variety": 19,
  "score 6": 12
 },
 "tracked_labs_without_stories_this_week": [
  "xAI"
 ],
 "provider_notes": [
  "groq/openai/gpt-oss-20b: request too large for this model; trying next model",
  "nvidia/nvidia/nemotron-3-ultra-550b-a55b: answer cut off; retrying with more room",
  "gemini/gemini-3.5-flash-lite: 503 (server busy); trying next model",
  "gemini: unreachable or too slow (ReadTimeout); resting it for 2 minutes",
  "groq/openai/gpt-oss-120b: per-minute limit hit; trying next model",
  "groq/qwen/qwen3.8-27b: per-minute limit hit; trying next model",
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
