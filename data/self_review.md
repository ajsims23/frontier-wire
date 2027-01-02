## Newsroom self-review, 2027-01-02

Looked at 26 runs over the last 3 days (75 stories written).
Tick the suggestions you want applied; nothing changes until a person approves it.

- [ ] **remove source** · `gdelt-india`: Remove gdelt-india from the sources list.  
  _Why:_ Failed to return content in 21 out of 26 runs.
- [ ] **remove source** · `mistral-news`: Remove mistral-news from the sources list.  
  _Why:_ Failed to return content in 20 out of 26 runs.
- [ ] **tune** · `min_score_to_publish_1_to_10`: Lower min_score_to_publish_1_to_10 from 5 to 4 to increase published story volume without adding paid models.  
  _Why:_ A large number of stories (203) are being dropped at score 4 just below the publication threshold of 5.

<details><summary>Statistics the agent reviewed</summary>

```json
{
 "runs": 26,
 "stories_written": 75,
 "source_failures": {},
 "sources_returning_nothing": {
  "mistral-news": "20/26 runs",
  "gdelt-india": "21/26 runs"
 },
 "drop_reasons": {
  "score 4": 203,
  "not AI": 167,
  "score 3": 140,
  "score 5": 51,
  "could not verify yet": 34,
  "duplicate of be491138b01d": 16,
  "score 2": 15,
  "could not verify yet after a second try": 13
 },
 "tracked_labs_without_stories_this_week": [],
 "provider_notes": [
  "groq/qwen/qwen3.8-27b: request over its 7,000-token limit; retrying with a 1,844-token answer",
  "groq/qwen/qwen3.8-27b: request over its 7,000-token limit; retrying with a 1,266-token answer",
  "groq/qwen/qwen3.8-27b: request too large for this model; trying next model",
  "groq/openai/gpt-oss-20b: couldn't force a tool call; retrying without forcing",
  "groq/openai/gpt-oss-20b: per-minute limit hit; trying next model",
  "nvidia/nvidia/nemotron-3-ultra-550b-a55b: answer cut off; retrying with more room",
  "gemini/gemini-3.5-flash-lite: 503 (server busy); trying next model",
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
