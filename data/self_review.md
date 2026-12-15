## Newsroom self-review, 2026-12-15

Looked at 30 runs over the last 3 days (90 stories written).
Tick the suggestions you want applied; nothing changes until a person approves it.

- [ ] **remove source** · `mistral-news`: Remove mistral-news from sources  
  _Why:_ Mistral-news has returned nothing in 24 out of 30 runs, indicating it is likely broken or inactive.
- [ ] **remove source** · `gdelt-india`: Remove gdelt-india from sources  
  _Why:_ Gdelt-india has returned nothing in 24 out of 30 runs, indicating it is likely broken or inactive.
- [ ] **tune** · `min_score_to_publish_1_to_10`: Lower min_score_to_publish_1_to_10 from 5 to 4 to increase story output.  
  _Why:_ A high number of stories (59) scored 4, just below the publishing threshold of 5, which may be overly restrictive given the volume of drops.

<details><summary>Statistics the agent reviewed</summary>

```json
{
 "runs": 30,
 "stories_written": 90,
 "source_failures": {},
 "sources_returning_nothing": {
  "mistral-news": "24/30 runs",
  "gdelt-india": "24/30 runs"
 },
 "drop_reasons": {
  "not AI": 132,
  "score 4": 59,
  "could not verify yet": 32,
  "score 5": 22,
  "score 3": 14,
  "duplicate of 8176e92ea46f": 7,
  "duplicate of e4330ac52ef7": 6,
  "could not verify yet after a second try": 5
 },
 "tracked_labs_without_stories_this_week": [
  "xAI",
  "Alibaba (Qwen)"
 ],
 "provider_notes": [
  "gemini/gemini-3.6-flash: 503 (server busy); trying next model",
  "gemini: 503 (server busy) on several tries; resting it for 2 minutes",
  "groq/openai/gpt-oss-120b: per-minute limit hit; trying next model",
  "groq/openai/gpt-oss-120b: per-minute limit hit; trying next model",
  "groq/openai/gpt-oss-120b: per-minute limit hit; trying next model",
  "gemini/gemini-3.5-flash-lite: 503 (server busy); trying next model",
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
