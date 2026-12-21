## Newsroom self-review, 2026-12-21

Looked at 30 runs over the last 3 days (77 stories written).
Tick the suggestions you want applied; nothing changes until a person approves it.

- [ ] **remove source** · `gdelt-india`: Remove the gdelt-india source.  
  _Why:_ Source gdelt-india is returning nothing in 19 out of 30 runs, indicating it is likely broken or inactive.
- [ ] **coverage gap** · `xAI`: Add or verify specific news sources covering xAI to improve coverage.  
  _Why:_ xAI has no stories written this week, despite being a tracked lab.
- [ ] **tune** · `min_score_to_publish_1_to_10`: Lower min_score_to_publish_1_to_10 from 5 to 4.  
  _Why:_ A large number of stories (83) are being dropped with a score of 4, just below the publication threshold of 5. Lowering the minimum publication score might capture more good content.
- [ ] **fix source** · `groq`: Adjust the usage or fallback order for the Groq provider to avoid per-minute rate limits.  
  _Why:_ Provider notes show frequent rate limit hits (per-minute limit hit) on groq/openai/gpt-oss-120b.

<details><summary>Statistics the agent reviewed</summary>

```json
{
 "runs": 30,
 "stories_written": 77,
 "source_failures": {},
 "sources_returning_nothing": {
  "gdelt-india": "19/30 runs"
 },
 "drop_reasons": {
  "not AI": 146,
  "score 4": 83,
  "score 3": 58,
  "could not verify yet": 55,
  "score 5": 35,
  "could not verify yet after a second try": 27,
  "score 6": 11,
  "duplicate of 64dacc568130": 9
 },
 "tracked_labs_without_stories_this_week": [
  "xAI"
 ],
 "provider_notes": [
  "groq/openai/gpt-oss-120b: per-minute limit hit; trying next model",
  "groq/openai/gpt-oss-120b: per-minute limit hit; trying next model",
  "groq/openai/gpt-oss-120b: per-minute limit hit; trying next model",
  "groq/openai/gpt-oss-120b: couldn't force a tool call; retrying without forcing",
  "groq/openai/gpt-oss-120b: couldn't force a tool call; retrying without forcing",
  "groq/openai/gpt-oss-120b: answer cut off; retrying with more room",
  "groq/openai/gpt-oss-120b: per-minute limit hit; trying next model",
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
