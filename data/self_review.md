## Newsroom self-review, 2026-12-23

Looked at 33 runs over the last 3 days (77 stories written).
Tick the suggestions you want applied; nothing changes until a person approves it.

- [ ] **remove source** · `gdelt-india`: Remove gdelt-india source due to persistent unreliability.  
  _Why:_ Returning nothing in 23 out of 33 runs, causing high failure rates.
- [ ] **remove source** · `gdelt`: Remove gdelt source due to frequent empty responses.  
  _Why:_ Returning nothing in 16 out of 33 runs.
- [ ] **coverage gap** · `xAI, DeepSeek`: Add focused search queries or RSS feeds for xAI and DeepSeek to capture missing lab updates.  
  _Why:_ Tracked labs xAI and DeepSeek generated zero stories this week.
- [ ] **tune** · `groq`: Adjust model fallback priority or decrease request frequency on Groq providers to avoid rate limits.  
  _Why:_ Frequent per-minute rate limits and tool call errors encountered on Groq models.

<details><summary>Statistics the agent reviewed</summary>

```json
{
 "runs": 33,
 "stories_written": 77,
 "source_failures": {},
 "sources_returning_nothing": {
  "gdelt-india": "23/33 runs",
  "gdelt": "16/33 runs"
 },
 "drop_reasons": {
  "not AI": 153,
  "score 4": 86,
  "could not verify yet": 70,
  "score 3": 67,
  "score 5": 33,
  "could not verify yet after a second try": 31,
  "score 2": 9,
  "duplicate of 49717b944fa2": 7
 },
 "tracked_labs_without_stories_this_week": [
  "xAI",
  "DeepSeek"
 ],
 "provider_notes": [
  "groq/openai/gpt-oss-120b: couldn't force a tool call; retrying without forcing",
  "groq/openai/gpt-oss-120b: garbled tool call",
  "groq/openai/gpt-oss-120b: per-minute limit hit; trying next model",
  "groq/qwen/qwen3.8-27b: couldn't force a tool call; retrying without forcing",
  "groq/qwen/qwen3.8-27b: garbled tool call",
  "groq/qwen/qwen3.8-27b: garbled tool call",
  "groq/openai/gpt-oss-20b: couldn't force a tool call; retrying without forcing",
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
