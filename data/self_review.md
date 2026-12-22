## Newsroom self-review, 2026-12-22

Looked at 30 runs over the last 3 days (66 stories written).
Tick the suggestions you want applied; nothing changes until a person approves it.

- [ ] **remove source** · `gdelt-india`: Remove the gdelt‑india source from the source list.  
  _Why:_ gdelt‑india returned no data in 21 of 30 runs, wasting cycles.
- [ ] **coverage gap** · `DeepSeek`: Add a dedicated news source for DeepSeek (e.g., DeepSeek press releases) and ensure the existing xAI source is active.  
  _Why:_ The labs xAI and DeepSeek produced no stories this week, indicating under‑coverage of emerging AI labs.
- [ ] **tune** · `min_score_to_publish_1_to_10`: Lower min_score_to_publish_1_to_10 from 5 to 4 to capture more viable stories.  
  _Why:_ Most dropped stories are due to low scores (score 3 and 4), yet the threshold is 5.
- [ ] **tune** · `max_stories_per_run`: Raise max_stories_per_run from 10 to 15 to allow more stories when the score threshold is lowered.  
  _Why:_ Average stories per run (~2) are far below the max of 10, limiting throughput after lowering the score threshold.

<details><summary>Statistics the agent reviewed</summary>

```json
{
 "runs": 30,
 "stories_written": 66,
 "source_failures": {},
 "sources_returning_nothing": {
  "gdelt-india": "21/30 runs"
 },
 "drop_reasons": {
  "not AI": 107,
  "could not verify yet": 54,
  "score 4": 47,
  "score 3": 27,
  "could not verify yet after a second try": 26,
  "score 5": 24,
  "duplicate of 64dacc568130": 9,
  "duplicate of 49717b944fa2": 7
 },
 "tracked_labs_without_stories_this_week": [
  "xAI",
  "DeepSeek"
 ],
 "provider_notes": [
  "gemini: 429 after retry (429  You exceeded your current quota, please check your plan and billing details); moving to next provider for this run",
  "groq/openai/gpt-oss-120b: couldn't force a tool call; retrying without forcing",
  "groq/openai/gpt-oss-120b: answer cut off; retrying with more room",
  "gemini/gemini-3.5-flash-lite: 503 (server busy); trying next model",
  "gemini/gemini-3.6-flash: answer cut off; retrying with more room",
  "gemini/gemini-3.5-flash-lite: 503 (server busy); trying next model",
  "gemini: 429 after retry (429  You exceeded your current quota, please check your plan and billing details); moving to next provider for this run",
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
