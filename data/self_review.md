## Newsroom self-review, 2026-12-02

Looked at 49 runs over the last 3 days (118 stories written).
Tick the suggestions you want applied; nothing changes until a person approves it.

- [ ] **tune** · `min_score_to_publish_1_to_10`: Lower min_score_to_publish_1_to_10 from 5 to 4 to capture more borderline-scoring stories.  
  _Why:_ A large volume of candidate stories (131 score 4 and 78 score 3) are falling just below the publish threshold of 5, indicating good quality material is being left out. Lowering the threshold to 4 will increase coverage without resorting to paid APIs.
- [ ] **add source** · `sources`: Add dedicated RSS or blog feeds for xAI and Alibaba Qwen to ensure these tracked labs get coverage.  
  _Why:_ xAI and Alibaba (Qwen) have tracked labs without stories this week, indicating a lack of coverage or active feeds for these specific organizations.

<details><summary>Statistics the agent reviewed</summary>

```json
{
 "runs": 49,
 "stories_written": 118,
 "source_failures": {},
 "sources_returning_nothing": {},
 "drop_reasons": {
  "not AI": 157,
  "score 4": 131,
  "score 3": 78,
  "score 5": 54,
  "could not verify yet": 40,
  "duplicate of bb44245f7f58": 13,
  "score 2": 10,
  "variety": 10
 },
 "tracked_labs_without_stories_this_week": [
  "xAI",
  "Alibaba (Qwen)"
 ],
 "provider_notes": [
  "gemini/gemini-3.5-flash-lite: 503 (server busy); trying next model",
  "gemini/gemini-3.6-flash: 503 (server busy); trying next model",
  "gemini/gemini-3.5-flash: 503 (server busy); trying next model",
  "gemini/gemini-3.5-flash-lite: per-minute limit hit; trying next model",
  "gemini: unreachable or too slow (ReadTimeout); resting it for 2 minutes",
  "gemini/gemini-3.5-flash-lite: per-minute limit hit; trying next model",
  "gemini/gemini-3.6-flash: 503 (server busy); trying next model",
  "gemini/gemini-3.5-flash: 503 (server busy); trying next model"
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
