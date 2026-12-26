## Newsroom self-review, 2026-12-26

Looked at 24 runs over the last 3 days (71 stories written).
Tick the suggestions you want applied; nothing changes until a person approves it.

- [ ] **remove source** · `gdelt-india`: Remove gdelt-india source since it is consistently failing to return data.  
  _Why:_ gdelt-india is returning nothing in 20 out of 24 runs.
- [ ] **remove source** · `gdelt`: Remove gdelt source due to high failure rate.  
  _Why:_ gdelt is returning nothing in 17 out of 24 runs.
- [ ] **coverage gap** · `xAI, DeepSeek`: Review or add dedicated RSS/blog sources for xAI and DeepSeek to improve coverage of these labs.  
  _Why:_ xAI and DeepSeek have tracked labs without stories this week despite being major AI entities.
- [ ] **tune** · `min_score_to_publish_1_to_10`: Lower min_score_to_publish_1_to_10 from 5 to 4 to capture more borderline high-quality stories.  
  _Why:_ 177 stories were dropped with a score of 4, while the minimum score to publish is 5.

<details><summary>Statistics the agent reviewed</summary>

```json
{
 "runs": 24,
 "stories_written": 71,
 "source_failures": {},
 "sources_returning_nothing": {
  "gdelt": "17/24 runs",
  "gdelt-india": "20/24 runs"
 },
 "drop_reasons": {
  "not AI": 186,
  "score 4": 177,
  "score 3": 77,
  "score 5": 61,
  "could not verify yet": 54,
  "could not verify yet after a second try": 20,
  "variety": 15,
  "score 2": 8
 },
 "tracked_labs_without_stories_this_week": [
  "xAI",
  "DeepSeek"
 ],
 "provider_notes": [
  "gemini/gemini-3.6-flash: answer cut off; retrying with more room",
  "gemini/gemini-3.5-flash-lite: per-minute limit hit; trying next model",
  "gemini/gemini-3.6-flash: answer cut off; retrying with more room",
  "gemini/gemini-3.6-flash: 503 (server busy); trying next model",
  "gemini/gemini-3.5-flash: answer cut off; retrying with more room",
  "gemini/gemini-3.5-flash-lite: 503 (server busy); trying next model",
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
