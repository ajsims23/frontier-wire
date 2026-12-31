## Newsroom self-review, 2026-12-31

Looked at 28 runs over the last 3 days (81 stories written).
Tick the suggestions you want applied; nothing changes until a person approves it.

- [ ] **remove source** · `gdelt-india`: Remove gdelt-india source due to poor reliability.  
  _Why:_ gdelt-india failed to return results in 22 out of 28 runs.
- [ ] **remove source** · `gdelt`: Remove gdelt source to avoid wasted runs.  
  _Why:_ gdelt returned nothing in 14 out of 28 runs, indicating high unreliability.
- [ ] **tune** · `min_score_to_publish_1_to_10`: Lower min_score_to_publish_1_to_10 from 5 to 4.  
  _Why:_ A large volume of stories (176 with score 4) are being dropped just below the publication threshold of 5, while 48 stories of score 5 were published. Lowering the minimum publication score slightly could increase coverage without sacrificing quality.

<details><summary>Statistics the agent reviewed</summary>

```json
{
 "runs": 28,
 "stories_written": 81,
 "source_failures": {},
 "sources_returning_nothing": {
  "gdelt": "14/28 runs",
  "gdelt-india": "22/28 runs"
 },
 "drop_reasons": {
  "score 4": 176,
  "not AI": 163,
  "score 3": 109,
  "score 5": 48,
  "could not verify yet": 42,
  "duplicate of be491138b01d": 24,
  "score 2": 14,
  "could not verify yet after a second try": 13
 },
 "tracked_labs_without_stories_this_week": [],
 "provider_notes": [
  "groq/openai/gpt-oss-120b: per-minute limit hit; trying next model",
  "groq/openai/gpt-oss-120b: per-minute limit hit; trying next model",
  "gemini/gemini-3.5-flash-lite: 503 (server busy); trying next model",
  "gemini: unreachable or too slow (ReadTimeout); resting it for 2 minutes",
  "groq/openai/gpt-oss-120b: couldn't force a tool call; retrying without forcing",
  "groq/openai/gpt-oss-120b: garbled tool call",
  "gemini/gemini-3.5-flash-lite: 503 (server busy); trying next model",
  "gemini/gemini-3.5-flash-lite: 503 (server busy); trying next model"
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
