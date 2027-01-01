## Newsroom self-review, 2027-01-01

Looked at 27 runs over the last 3 days (78 stories written).
Tick the suggestions you want applied; nothing changes until a person approves it.

- [ ] **remove source** · `gdelt-india`: Remove gdelt-india source  
  _Why:_ Returns nothing in 22 out of 27 runs, indicating a dead or unproductive feed.
- [ ] **remove source** · `mistral-news`: Remove mistral-news source  
  _Why:_ Returns nothing in 13 out of 27 runs.
- [ ] **tune** · `min_score_to_publish_1_to_10`: Lower min_score_to_publish_1_to_10 from 5 to 4 to increase published stories.  
  _Why:_ 186 candidate stories were dropped with a score of 4, just below the current publish threshold of 5, indicating potential high-quality content being missed.

<details><summary>Statistics the agent reviewed</summary>

```json
{
 "runs": 27,
 "stories_written": 78,
 "source_failures": {},
 "sources_returning_nothing": {
  "gdelt-india": "22/27 runs",
  "mistral-news": "13/27 runs"
 },
 "drop_reasons": {
  "score 4": 186,
  "not AI": 174,
  "score 3": 145,
  "score 5": 56,
  "could not verify yet": 40,
  "duplicate of be491138b01d": 25,
  "score 2": 15,
  "duplicate of e973a400d1c7": 14
 },
 "tracked_labs_without_stories_this_week": [],
 "provider_notes": [
  "groq/openai/gpt-oss-120b: per-minute limit hit; trying next model",
  "groq/qwen/qwen3.8-27b: request over its 7,000-token limit; retrying with a 2,422-token answer",
  "groq/qwen/qwen3.8-27b: request over its 7,000-token limit; retrying with a 1,844-token answer",
  "groq/qwen/qwen3.8-27b: request over its 7,000-token limit; retrying with a 1,266-token answer",
  "groq/qwen/qwen3.8-27b: request too large for this model; trying next model",
  "groq/openai/gpt-oss-20b: couldn't force a tool call; retrying without forcing",
  "groq/openai/gpt-oss-20b: per-minute limit hit; trying next model",
  "nvidia/nvidia/nemotron-3-ultra-550b-a55b: answer cut off; retrying with more room"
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
