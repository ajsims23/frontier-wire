## Newsroom self-review, 2026-12-28

Looked at 26 runs over the last 3 days (61 stories written).
Tick the suggestions you want applied; nothing changes until a person approves it.

- [ ] **remove source** · `gdelt`: Remove gdelt source  
  _Why:_ gdelt is failing frequently (15/26 runs) and returning no useful data.
- [ ] **remove source** · `gdelt-india`: Remove gdelt-india source  
  _Why:_ gdelt-india is failing in 18/26 runs, indicating it is unreliable.
- [ ] **coverage gap** · `DeepSeek, Alibaba (Qwen)`: Add search queries or specialized feeds for DeepSeek and Alibaba (Qwen) to capture their releases.  
  _Why:_ DeepSeek and Alibaba (Qwen) have no stories this week, despite being major tracked labs.
- [ ] **tune** · `min_score_to_publish_1_to_10`: Lower min_score_to_publish_1_to_10 from 5 to 4 to capture more borderline high-interest stories.  
  _Why:_ A large number of candidate stories (91) are scoring 4, just below the publishing threshold of 5.

<details><summary>Statistics the agent reviewed</summary>

```json
{
 "runs": 26,
 "stories_written": 61,
 "source_failures": {},
 "sources_returning_nothing": {
  "gdelt": "15/26 runs",
  "gdelt-india": "18/26 runs"
 },
 "drop_reasons": {
  "score 4": 91,
  "not AI": 88,
  "score 3": 44,
  "could not verify yet": 29,
  "score 5": 17,
  "duplicate of 6379234452a7": 5,
  "could not verify yet after a second try": 5,
  "duplicate of 628f71eeab1d": 4
 },
 "tracked_labs_without_stories_this_week": [
  "DeepSeek",
  "Alibaba (Qwen)"
 ],
 "provider_notes": [
  "gemini/gemini-3.5-flash-lite: 503 (server busy); trying next model",
  "gemini/gemini-3.6-flash: 503 (server busy); trying next model",
  "gemini/gemini-3.5-flash: answer cut off; retrying with more room",
  "gemini/gemini-3.5-flash: 503 (server busy); trying next model",
  "gemini/gemini-3.5-flash-lite: per-minute limit hit; trying next model",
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
