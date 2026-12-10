# 📊 Zero to Swarm: Progress & Evaluation Log

Detailed record of every quiz, interview round and checkpoint.
Summary tracker lives in [LEARNING_PLAN.md](LEARNING_PLAN.md#-progress-tracker).

---

## 🎯 How evaluation works

Every phase ends with an **Interview Round**: questions styled like real AI-engineering interviews.

| Type | Tests | Example |
|---|---|---|
| **Concept** | Do you know it? | "What is an AI agent?" |
| **Trade-off** | Do you know when *not* to use it? | "When would you avoid agents?" |
| **Scenario** | Can you apply it? | "Ticket triage: agent or workflow?" |
| **Design** | Can you sketch a system? | "Design a code-review system" |
| **Debug / Production** | Do you think about real failures? | "Agent burned $2,000 overnight: why?" |

**Score per question (/10):** Correctness 4 · Depth 2 · Trade-offs 2 · Clarity 2

**Ratings:** ✅ ≥ 7.5 · 🟡 5–7.4 · 🔴 < 5
🟡/🔴 topics are added to **Weak spots** and come back in later quizzes (spaced repetition).

---

## 📈 Scoreboard

| Module | Phase | Quick check | Resource | Interview round | Rating |
|---|---|---|---|---|---|
| 0 | 0.1 Big picture | 🟡 | ✅ done | 🟡 32/60 (5.3) | 🟡 |
| 0 | 0.2 Environment | – | – | – | – |
| 0 | 0.3 First calls | – | – | – | – |

---

## 🔁 Weak spots (revisit)

| Topic | From | Status |
|---|---|---|
| Problems of agents without a harness (L-C-D-V-O: Loops, Cost, Danger, Visibility, Output) | 0.1 quick check | 🔁 revisit |
| Swarm downsides: cost, duplicates, coordination, false positives | 0.1 quick check | 🔁 revisit |
| Name the specific design pattern (orchestrator-workers, parallelization, evaluator-optimizer) | 0.1 reading | 🔁 revisit |
| 🔴 Components of an agent: LLM brain + Planning + Memory + Tool use (not the swarm architecture!) | 0.1 interview Q1 | 🔁 revisit |
| Routing pattern = classify, then send to a specialized handler (ticket triage) | 0.1 interview Q3 | 🔁 revisit |
| Terms: FAISS = library, HNSW = index algorithm, vector DBs = Pinecone/Weaviate/Qdrant/Chroma/pgvector; MIPS = Maximum Inner Product Search | 0.1 interview Q5 | 🔁 revisit |
| Why not agents: predictability, debuggability, compounding errors (not just cost) | 0.1 interview Q2 | 🔁 revisit |
| Agent cost grows faster than steps (history resent each step) | 0.1 interview Q6 | 🔁 revisit |

---

## 🗒️ Session log

### Module 0 · Phase 0.1: Big picture
**Date:** 2026-12-10

**Quick check: 🟡**
| Q | Topic | Result |
|---|---|---|
| 1 | Classify chatbot / workflow / agent | ✅ all correct |
| 2 | Workflow vs. agent in one sentence | ✅ |
| 3 | Problems without a harness | 🟡 named 1 of 5 |
| 4 | Swarm benefits + downside | 🟡 benefits partly, downside missed |

**Resources completed:** ✅ Anthropic *Building Effective Agents* · ✅ Lilian Weng *LLM Powered Autonomous Agents*

**Reflection:**
- *Surprised by:* agent memory types (sensory / short-term = context window / long-term = vector DB), ANN search (FAISS) and the speed vs. accuracy trade-off.
- *Pattern for our swarm:* agents for open-ended testing; noted cost + duplication trade-offs. Didn't name a specific pattern at first → orchestrator-workers + parallelization + evaluator-optimizer.

**Key insight learned:** real systems mix both: a fixed workflow pipeline on the outside, agents inside each step.

**Interview round: 🟡 32/60 (5.3)**
| Q | Type | Question | Score | Main gap |
|---|---|---|---|---|
| 1 | Concept | Components of an autonomous agent | 2/10 🔴 | Described swarm architecture instead of Brain + Planning + Memory + Tools |
| 2 | Trade-off | When not to use agents | 6/10 🟡 | Missing predictability, debuggability, compounding errors |
| 3 | Scenario | 10k tickets/day triage | 5/10 🟡 | Workflow ✅, but pattern is **Routing**, not orchestrator; missed scale/cost |
| 4 | Design | Code-review system | 7/10 🟡 | Parallelization ✅; missing aggregator + evaluator |
| 5 | Memory | Short- vs. long-term memory | 7/10 🟡 | Term mix-ups (FAISS/HNSW aren't DBs; MIPS = search) |
| 6 | Production | $2,000 overnight bill | 5/10 🟡 | Missing step limit, cost budget, alerts (L-C-D-V-O) |

**Top lessons:** 1) Agent = Brain + P-M-T. 2) Name the exact pattern. 3) Cover the full set (L-C-D-V-O).

**Extra concept learned:** ANN trades a small loss in recall for big latency gains; tuning knobs `nprobe` (FAISS IVF) / `efSearch` (HNSW); accuracy measured as recall@k.
