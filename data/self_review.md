## Newsroom self-review, 2026-12-16

Looked at 38 runs over the last 3 days (93 stories written).
Tick the suggestions you want applied; nothing changes until a person approves it.

- [ ] **remove source** · `mistral-news`: Remove the 'mistral-news' source from the source list, or fix its fetcher if it's a temporary outage.  
  _Why:_ mistral-news returned nothing in 24 of 38 runs (~63% failure rate). It's a dead/broken source wasting run time.
- [ ] **remove source** · `gdelt-india`: Remove the 'gdelt-india' source, or fix its query/endpoint if the GDELT India filter is broken.  
  _Why:_ gdelt-india returned nothing in 24 of 38 runs (~63% failure rate). Consistently dead.
- [ ] **coverage gap** · `Mistral AI`: Verify the 'mistral' source is actually returning Mistral AI announcements; if it only covers models, add a dedicated Mistral AI news/blog feed so the lab is covered.  
  _Why:_ Mistral AI is a tracked lab with zero stories this week, and its dedicated news source (mistral-news) is broken. The generic 'mistral' source may not be catching their releases.
- [ ] **tune** · `min_score_to_publish_1_to_10`: Clarify the score threshold: either lower min_score_to_publish to 4 (to capture the 53 score-4 stories too) or confirm 5 is inclusive and fix the off-by-one in the drop logic so score-5 stories publish.  
  _Why:_ 52 stories were dropped at score 5, which equals the current min_score_to_publish threshold of 5. This is ambiguous — if the intent is 'publish 5 and above', these 52 should have published; if the intent is 'strictly above 5', the threshold should be 6. Either way, 52 stories are being lost at the boundary.
- [ ] **tune** · `groq provider config`: Add a small delay between groq requests to stay under the per-minute limit, and/or reduce the prompt size sent to groq models (e.g., truncate source text) to avoid the 7k-8k token limit. Consider prioritizing gemini/cerebras for large-context tasks.  
  _Why:_ Multiple provider notes show groq models hitting per-minute rate limits and token limits (8000/7000 tokens), causing retries and fallbacks. This wastes time and may cause stories to be dropped or delayed.

<details><summary>Statistics the agent reviewed</summary>

```json
{
 "runs": 38,
 "stories_written": 93,
 "source_failures": {},
 "sources_returning_nothing": {
  "mistral-news": "24/38 runs",
  "gdelt-india": "24/38 runs"
 },
 "drop_reasons": {
  "not AI": 173,
  "score 4": 117,
  "could not verify yet": 58,
  "score 3": 53,
  "score 5": 52,
  "could not verify yet after a second try": 17,
  "duplicate of 250fe17bbcbb": 6,
  "duplicate of 8176e92ea46f": 5
 },
 "tracked_labs_without_stories_this_week": [
  "xAI",
  "Mistral AI",
  "Alibaba (Qwen)"
 ],
 "provider_notes": [
  "groq/openai/gpt-oss-120b: per-minute limit hit; trying next model",
  "groq/openai/gpt-oss-120b: per-minute limit hit; trying next model",
  "groq/qwen/qwen3.8-27b: couldn't force a tool call; retrying without forcing",
  "groq/openai/gpt-oss-120b: request over its 8,000-token limit; retrying with a 1,538-token answer",
  "groq/openai/gpt-oss-120b: request too large for this model; trying next model",
  "groq/qwen/qwen3.8-27b: request over its 7,000-token limit; retrying with a 1,288-token answer",
  "groq/qwen/qwen3.8-27b: request too large for this model; trying next model",
  "groq/openai/gpt-oss-20b: request too large for this model; trying next model"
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
