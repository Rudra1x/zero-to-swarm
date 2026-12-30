# 📊 Python DSA → Big Tech: Progress & Evaluation Log

Detailed record of every quiz, problem set, timed round and interview round.
Summary tracker lives in [LEARNING_PLAN.md](LEARNING_PLAN.md#-progress-tracker).

---

## 🎯 How evaluation works

Every phase ends with a **quick check** + a **🎤 template drill**; every module ends with a **timed round**, an **interview round** and a **practical round** (the capstone brick, reviewed from disk).

| Type | Tests | Example |
|---|---|---|
| **Concept** | Do you know it? | "What is a hash collision?" |
| **Trade-off** | Do you know when *not* to use it? | "When is a linked list worse than an array?" |
| **Complexity** | Can you prove the cost? | "Why is building a heap O(n), not O(n log n)?" |
| **Problem** | Can you solve it under time? | LeetCode medium in 25 min, talking out loud |
| **Debug** | Can you find the bug? | "This binary search loops forever: why?" |
| **Design** | Can you build a structure for a use case? | "Design an LRU cache with O(1) get/put" |

**Interview answer template:** What → Why (what breaks without it) → How → When not / trade-off.

**Score per answer (/10):** Correctness 4 · Depth 2 · Trade-offs 2 · Clarity 2
**Problem score:** ✅ solved alone, optimal Big-O · 🟡 solved with a hint or non-optimal · 🔴 not solved · 📖 learned from the solution (re-solve in a later session)

**Ratings:** ✅ ≥ 7.5 · 🟡 5–7.4 · 🔴 < 5. 🟡/🔴 topics go to **Weak spots** and come back in later warm-ups.

---

## 📈 Scoreboard

| Module | Phase | Quick check | Problems | Interview / drill | Rating |
|---|---|---|---|---|---|
| 0 | 0.1 How interviews work | 🟡 gates: 4 signals ✅ · no-hire reasons 🟡 → ✅ · clock ✅ (out-loud 📖 postponed) · topics ✅ / CalibCache why 🟡 | – | 🟡 template drill 4.5 (W 2 · Y 1.5 · H 1 · T 0) | 🟡 |

---

## 🧩 Problem log (re-solve 🟡/🔴/📖 after 3 days, then 1 week)

| Date | Problem | Pattern | Cold? | Difficulty | Result | Time | Hints used | Clue I missed | Re-solve on |
|---|---|---|---|---|---|---|---|---|---|
| – | – | – | – | – | – | – | – | – | – |

---

## ⚔️ War games (weekly, never-seen problems, process rubric /10)

| Date | Problems | Understand /2 | Approach /2 | Code /3 | Test /1.5 | Big-O + talk /1.5 | Total | Lesson |
|---|---|---|---|---|---|---|---|---|
| – | – | – | – | – | – | – | – | – |

**Cold-problem record:** pattern named correctly 0 / 0

---

## 🔁 Weak spots (revisit)

| Topic | From | Status |
|---|---|---|
| 📖 Think out loud: "I'll use a ___ so that ___, which costs ___" | 0.1 idea 2 (postponed) | 🔁 re-test in 0.4 |
| 🟡 Brute force → shows the bottleneck + becomes the test oracle | 0.1 drill (How 1/3) | 🔁 revisit |
| 🔴 Trade-off part of answers ("when not") | 0.1 drill (T 0/2) | 🔁 every drill |

---

## 🔍 Patterns to track (tutor's view)

| Pattern | Seen in | Fix |
|---|---|---|
| Skips the 🤔 guess | 0.1 ideas 1–3 (3×) | guess is mandatory first line from 0.2 |
| Gives the what, stops before the why | 0.1 idea 3 Q2 | end answers with "because…" |
| Trade-off missing (also in Zero to Swarm) | 0.1 drill | template card: always say "when not" |

---

## 🗒️ Session log

### 2026-12-29 · Course setup
- Course designed from `MASTER_STUDY_PROMPT.md`. Learner: data scientist, Python basics, used to AI-assisted coding (autocomplete now off). Goal: big-tech DS / AI / ML engineer roles, big-tech level, ~17 weeks, 6 days/week, in parallel with Zero to Swarm.
- Capstone **CalibCache** picked by a sandboxed 9-agent research + debate panel (3/3 votes). Runner-up: LeakScope. See [CAPSTONE.md](CAPSTONE.md).
- Next: **start module 0**.

### 2026-12-30 · Module 0 · Phase 0.1: How big-tech interviews work
- Ideas: 4 signals (correct code ≈ 1 of 4) · 45-min clock (code at ~min 15) · topic frequency + what DS/MLE/AI roles add.
- Gates: 4 signals ✅; no-hire reasons 🟡 (said "didn't explain"; meant "didn't test") → re-check ✅ (memorized vs solved). Clock ✅; out-loud rewrite postponed 📖. Topics ✅; CalibCache why 🟡.
- 🎤 Template drill "why brute force first?": 4.5/10 🟡. What ✅, why half, how half, trade-off missing.
- Guess skipped 3×. Next: Phase 0.2 setup (uv, `has_duplicate.py`, first pytest).
