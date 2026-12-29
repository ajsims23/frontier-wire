## Newsroom self-review, 2026-12-29

Looked at 26 runs over the last 3 days (64 stories written).
Tick the suggestions you want applied; nothing changes until a person approves it.

- [ ] **remove source** · `gdelt-india`: Remove gdelt-india from the sources list.  
  _Why:_ Returned nothing in 20 out of 26 runs, indicating it is defunct or non-functional.
- [ ] **remove source** · `gdelt`: Remove gdelt from the sources list.  
  _Why:_ Returned nothing in 16 out of 26 runs, showing low reliability.
- [ ] **tune** · `min_score_to_publish_1_to_10`: Lower min_score_to_publish_1_to_10 from 5 to 4.  
  _Why:_ A high volume of stories (62) are being dropped with a score of 4, just below the publishing threshold of 5. Lowering min_score_to_publish_1_to_10 to 4 would help capture more relevant content.
- [ ] **coverage gap** · `Alibaba (Qwen)`: Add a reliable RSS feed or source specifically tracking Alibaba / Qwen updates.  
  _Why:_ Alibaba (Qwen) produced no stories this week, indicating an under-covered lab or source gap.

<details><summary>Statistics the agent reviewed</summary>

```json
{
 "runs": 26,
 "stories_written": 64,
 "source_failures": {},
 "sources_returning_nothing": {
  "gdelt-india": "20/26 runs",
  "gdelt": "16/26 runs"
 },
 "drop_reasons": {
  "not AI": 87,
  "score 4": 62,
  "score 3": 31,
  "could not verify yet": 29,
  "score 5": 14,
  "could not verify yet after a second try": 9,
  "duplicate of 1089b3a476c4": 9,
  "duplicate of 7a01de78c53b": 6
 },
 "tracked_labs_without_stories_this_week": [
  "Alibaba (Qwen)"
 ],
 "provider_notes": [
  "gemini/gemini-3.6-flash: answer cut off; retrying with more room",
  "gemini/gemini-3.5-flash-lite: 503 (server busy); trying next model",
  "gemini/gemini-3.5-flash-lite: 503 (server busy); trying next model",
  "gemini: unreachable or too slow (ReadTimeout); resting it for 2 minutes",
  "groq/openai/gpt-oss-120b: per-minute limit hit; trying next model",
  "gemini/gemini-3.5-flash-lite: 503 (server busy); trying next model",
  "gemini/gemini-3.6-flash: 503 (server busy); trying next model",
  "gemini/gemini-3.5-flash: answer cut off; retrying with more room"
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
