## Newsroom self-review, 2026-12-17

Looked at 57 runs over the last 3 days (102 stories written).
Tick the suggestions you want applied; nothing changes until a person approves it.

- [ ] **tune** · `min_score_to_publish_1_to_10`: Lower min_score_to_publish_1_to_10 from 5 to 4.  
  _Why:_ A high volume of stories (166 scored 4, 103 scored 3) are being dropped just below the publishing threshold of 5, indicating a quality or scoring calibration bottleneck. Lowering min_score_to_publish_1_to_10 from 5 to 4 will allow more borderline-good stories through without overwhelming the site.
- [ ] **coverage gap** · `sources`: Add specific RSS or news sources for Alibaba (Qwen) and Microsoft to address tracked labs without stories.  
  _Why:_ xAI, Alibaba (Qwen), and Microsoft produced zero stories this week, indicating a lack of coverage or working sources for these key labs.
- [ ] **tune** · `ai_providers_configured`: Reorder ai_providers_configured to prioritize more stable free providers like cerebras or groq ahead of gemini.  
  _Why:_ Gemini is frequently returning 503 server busy errors and 429 quota/rate limit errors, which may cause run bottlenecks or unnecessary fallbacks.

<details><summary>Statistics the agent reviewed</summary>

```json
{
 "runs": 57,
 "stories_written": 102,
 "source_failures": {},
 "sources_returning_nothing": {},
 "drop_reasons": {
  "not AI": 239,
  "score 4": 166,
  "score 3": 103,
  "score 5": 86,
  "could not verify yet": 77,
  "could not verify yet after a second try": 20,
  "variety": 10,
  "duplicate of 250fe17bbcbb": 9
 },
 "tracked_labs_without_stories_this_week": [
  "xAI",
  "Alibaba (Qwen)",
  "Microsoft"
 ],
 "provider_notes": [
  "nvidia/nvidia/nemotron-3-ultra-550b-a55b: answer cut off; retrying with more room",
  "nvidia/nvidia/nemotron-3-ultra-550b-a55b: answer cut off; retrying with more room",
  "gemini/gemini-3.5-flash-lite: 503 (server busy); trying next model",
  "gemini/gemini-3.5-flash-lite: 503 (server busy); trying next model",
  "gemini/gemini-3.5-flash-lite: 503 (server busy); trying next model",
  "gemini: 429 after retry (429  You exceeded your current quota, please check your plan and billing details); moving to next provider for this run",
  "groq: 429 after retry (rate_limit_exceeded tokens Rate limit reached for model `openai/gpt-oss-120b` in); moving to next provider for this run",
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
