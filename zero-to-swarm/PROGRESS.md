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
| 0 | 0.1 Big picture | 🟡 | ✅ done | ⏳ pending | – |
| 0 | 0.2 Environment | – | – | – | – |
| 0 | 0.3 First calls | – | – | – | – |

---

## 🔁 Weak spots (revisit)

| Topic | From | Status |
|---|---|---|
| Problems of agents without a harness (L-C-D-V-O: Loops, Cost, Danger, Visibility, Output) | 0.1 quick check | 🔁 revisit |
| Swarm downsides: cost, duplicates, coordination, false positives | 0.1 quick check | 🔁 revisit |
| Name the specific design pattern (orchestrator-workers, parallelization, evaluator-optimizer) | 0.1 reading | 🔁 revisit |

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

**Interview round:** ⏳ pending
