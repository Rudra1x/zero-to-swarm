# 🏆 Capstone: CalibCache

> **An LLM response cache that proves when its cached answers are safe to reuse.**
> Built LAST (Module 13), from bricks made at the end of each DSA module. Don't build it early.

---

## The problem (why a company would use it)

- LLM apps (support bots, FAQ assistants) pay full price for questions that **mean the same thing but use different words**. *Semantic caching* reuses earlier answers and can cut costs a lot. One analysis of 100k production queries found 18% exact and 47% near-duplicate questions, and a semantic cache cut the bill from $47K to $12.7K/month ([VentureBeat](https://venturebeat.com/orchestration/why-your-llm-bill-is-exploding-and-how-semantic-caching-can-cut-it-by-73)).
- The catch: **wrong reuse**. One global similarity threshold (often 0.85) matched *"cancel my subscription"* to *"cancel my order"*. A banking FAQ test saw up to 99% false positives at default settings ([InfoQ](https://www.infoq.com/articles/reducing-false-positives-retrieval-augmented-generation)). Correct and wrong hits have overlapping similarity scores, so a fixed threshold gives no guarantee ([vCache paper](https://arxiv.org/abs/2502.03771)).
- Existing tools ([GPTCache](https://github.com/zilliztech/GPTCache), [Redis LangCache](https://redis.io/docs/latest/develop/ai/langcache/concepts/), [LiteLLM](https://docs.litellm.ai/docs/proxy/caching_semantic)) mostly use one fixed threshold and don't measure their own false-hit rate.

## The contract (the headline)

```python
cache = CalibCache(max_false_hit_rate=0.01)   # "at most 1% wrong cache hits"
cache.calibrate(labelled_pairs)                # picks one threshold per question family
report = cache.evaluate(held_out)              # proves whether the target was met
```

**Resume line (numbers from your own tests, labelled offline/simulated):**
*"Built CalibCache, a from-scratch LLM response cache: cut LLM calls by X% at < 1% false-hit rate (vs Y% with a global 0.85 threshold); LSH lookup Z× faster than brute force at 100k entries with R% recall@1."*

---

## Architecture

```
 query ─► normalize ─► [1 EXACT]    hash map: sha256(prompt + system-prompt hash + model + params)   O(1)
                   miss─► [2 PREFIX]   token trie: shared system prompts / templates
                   miss─► [3 SEMANTIC] embed ─► LSH buckets ─► top-k heap ─► per-family threshold
                   miss─► call LLM (OpenAI-compatible /chat/completions, raw httpx) ─► store

 memory     : LRU (doubly linked list + hash map) · TTL expiry (lazy min-heap, TTL per content type)
 calibration: union-find groups paraphrase families · split train/test BY FAMILY · sort + binary search threshold
 online     : sample ~5% of hits for an LLM-judge check · deque sliding-window false-hit estimate · tighten if over target
 eval       : hit rate · false-hit rate (global 0.85 vs calibrated) · $ saved / 10k req (simulated) · p50/p99 latency · recall@k
```

## 🧱 Bricks (one per module; tested against an oracle)

| Module | Brick | DSA | Oracle (the trusted reference it's tested against) |
|---|---|---|---|
| 1 | package skeleton + `normalize_prompt()` | functions, modules, pytest | hand-written cases |
| 2 | `Cache` abstract interface + dict reference | classes, ABCs, dunders | – |
| 3 | exact tier + sliding-window counters | hashing, sliding window | `dict` |
| 4 | LRU eviction | doubly linked list + hash map | `collections.OrderedDict` |
| 5 | threshold calibration | sorting + binary search | brute-force scan of all thresholds |
| 6 | prefix tier | trie | brute-force `startswith` scan |
| 7 | TTL expiry + top-k | min-heap | `heapq` / `sorted` |
| 8 | paraphrase families + split by family | union-find, graphs | BFS connected components |
| 11 | semantic index | random-hyperplane LSH | NumPy brute-force cosine |
| 12 | embeddings + metrics | vectors, precision/recall | scikit-learn metrics |

## ✅ Must-haves (agreed by the panel)
- `max_false_hit_rate` API that reports whether the target was met **on held-out data**
- Headline comparison: global 0.85 threshold vs calibrated per-family thresholds
- Train/test split **by paraphrase family** (no near-duplicates on both sides)
- Every core structure hand-built and tested against an oracle
- Honest LSH numbers: recall@1/@10 and p50/p99 latency vs brute force at 10k and 100k entries
- Replay benchmark: public data (Quora Question Pairs or banking77-style intents) + your own logged queries
- Error analysis of the worst false hits + a "when NOT to cache" section
- Modular package (one module per tier/structure), pytest suite, README with charts, credits to vCache, GPTCache, Redis, LiteLLM, SGLang

## ⛔ Avoid
- Wrapping FAISS / GPTCache / Redis / datasketch for the core logic (baselines only)
- Claiming production or vendor savings; every number is measured and labelled offline/simulated
- Tuning thresholds on the test set
- Multi-turn / agent-traffic caching (stale replays)
- Scope creep: HTTP gateway, rate limiter, UI, distributed storage, request-router simulator, Bloom gate
- Grouping paraphrases by shared words (MinHash on raw text); group by meaning (embeddings)
- Overlap with the Testing-Agents capstone (no agent-trace or agent-testing features)
- One giant file

**Stretch goals (only after the eval harness is done):** from-scratch HNSW benchmarked against your LSH and brute force.

---

## How it was chosen (2026-12-29)

A sandboxed 9-agent workflow (agents limited to web search + web reading only):
1. **3 researchers**, each with one lens: company pain points in AI/ML · what big-tech DS/AI/ML hiring teams value · systems where DSA is the core + open-source gaps → 9 candidates.
2. **Debate round 1:** hiring manager, staff engineer and DSA tutor scored all 9 on real problem, DSA depth, resume impact, feasibility and originality.
3. **Debate round 2:** each answered the others by name and voted. **Result: 3/3 for CalibCache.**

**Runner-up: LeakScope**, a dataset dedup + train/eval contamination auditor (rolling hash, MinHash, LSH, union-find, Bloom filter). It lost because it's not used on every request, so it carries less weight for AI-engineer roles. Good second project for a data-scientist resume.

**Decisions made in the debate:** evaluation is the headline (not "another cache") · LSH core, HNSW stretch · group by meaning, not words · online check = sampled LLM judge · trie tier kept in the core (tutor's call, so the project has a tree structure) · Bloom gate and router simulator dropped.

## Sources
- [VentureBeat: semantic caching cut costs 73%](https://venturebeat.com/orchestration/why-your-llm-bill-is-exploding-and-how-semantic-caching-can-cut-it-by-73)
- [InfoQ: reducing false positives in semantic caching](https://www.infoq.com/articles/reducing-false-positives-retrieval-augmented-generation)
- [vCache: verified semantic prompt caching (arXiv 2502.03771)](https://arxiv.org/abs/2502.03771)
- [OpenRouter: semantic caching tutorial](https://openrouter.ai/blog/tutorials/semantic-caching/)
- [AWS ElastiCache semantic caching benchmarks](https://docs.aws.amazon.com/de_de/AmazonElastiCache/latest/dg/semantic-caching-benchmarks.html)
- [LiteLLM semantic caching docs](https://docs.litellm.ai/docs/proxy/caching_semantic)
- [Redis LangCache concepts](https://redis.io/docs/latest/develop/ai/langcache/concepts/)
- [GPTCache](https://github.com/zilliztech/GPTCache) · [GPTCache paper (NLP-OSS 2023)](https://aclanthology.org/2023.nlposs-1.24.pdf)
- [SGLang RadixAttention (prefix caching)](https://www.lmsys.org/blog/2024-01-17-sglang)
- [OpenAI prompt caching guide](https://developers.openai.com/api/docs/guides/prompt-caching)
- [dev.to: the 95% hit-rate myth](https://dev.to/gauravdagde/llm-semantic-caching-the-95-hit-rate-myth-and-what-production-data-actually-shows-8ga)
