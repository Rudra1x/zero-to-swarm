# Module 2: Harness Engineering

> The agent is smart but not trusted, so the harness is dumb but strict.

---

# Phase 2.1: What & why (2026-12-28) 🟡

## TL;DR
- **Agent** = LLM + tools + loop. It **decides** what to do.
- **Harness** = the code **around** the loop. It **limits, records, protects and tests**. It never decides.
- A better model makes fewer mistakes. A harness controls the mistakes that still happen, plus failures that aren't the model's fault (outages, bills, no record).

## Picture
```
            ┌──────────────── HARNESS ────────────────┐
 config ──► │ run ID + run dir   budgets   permissions │
            │        ┌──────── AGENT LOOP ───────┐     │
            │        │ LLM ⇄ tools (sandboxed)   │     │ ──► trace.jsonl
            │        └───────────────────────────┘     │ ──► result + stop_reason
            │ retries/backoff   checkpoints   mock LLM │
            └──────────────────────────────────────────┘
```
🚗 Driver = agent (decides where to go). Car + road = harness (brakes, speed limiter, seatbelt, dashcam, crash test).

## The 6 jobs: L-R-C-P-R-T
| Job | Fixes | Car part | Phase |
|---|---|---|---|
| **Limit** | runaway loops and bills | speed limiter | 2.3 |
| **Record** | "what happened yesterday?" | dashcam | 2.4 |
| **Contain** | a tool damages the machine | crash cage | 2.5 |
| **Permit** | dangerous action without a human check | check before moving | 2.6 |
| **Recover** | one API blip kills the run | spare tyre | 2.7 |
| **Test** | "did my prompt change break things?" | crash test | 2.8 |
The **run lifecycle** (2.2: run ID, run folder, config) is where all six live.

## Contrast pairs
- **Memory vs trace:** memory = a few curated facts **for the model** (goes into the prompt). Trace = **everything** that happened, **for engineers** (never goes into the prompt: cost, noise, context overflow, privacy).
- **Contain vs permit:** permit = it must ask first. Contain = if something bad happens anyway, the damage stays in a box. Use both: a human can click "yes" by mistake, and a permission check can be tricked.
- **Agent loop vs retry loop:** the agent loop repeats **different** steps (the model decides). The retry loop repeats **the same** failed call (code decides, only for temporary errors), with MAX_RETRIES + backoff.
- **Tool error vs LLM-API error:** a tool error ("city not found") goes back to the **model** as an observation. An LLM-API error (401/429/503) means the model never ran, so **code** handles it.

## Error rules
| Code | Meaning | Retry? |
|---|---|---|
| 400 / 401 | you sent something wrong (bad request, bad key) | ❌ fail fast + alert |
| 429 | too many requests | ✅ wait, then retry |
| 503 | server busy or temporarily down | ✅ wait, then retry |
- **Backoff** (1 s → 2 s → 4 s) gives the busy server time to recover. Instant retries from many clients make it worse (a *thundering herd*). Add random **jitter** so clients don't retry at the same second.
- Retries run out → **code-only graceful exit** (the LLM is down, so no final LLM call): save partial results + trace, `stop_reason = "llm_unavailable"`, a friendly message, alert.

## 🐝 In our swarm
- The API-tester sends real HTTP requests: **Permit** blocks DELETE unless the target spec allows it.
- The code-tester runs pytest: **Contain** keeps it in a sandbox folder.
- **Record**: every request goes into the trace, so the verifier and you can replay a finding.
- Files: `harness/runner.py`, `core/budget.py`, `core/trace.py`, `harness/sandbox.py`.

## Industry practice
- Trace tools: LangSmith, Langfuse, Arize Phoenix. Production agents (Claude Code, Codex, SWE-agent) all ship with budgets, sandboxes and permission prompts.

## Mistakes to avoid
- Thinking "a smarter model removes the need for a harness."
- Storing the trace as long-term memory.
- Retrying a 401 (it never succeeds).
- Mixing up MAX_RETRIES (API retries) with MAX_REVISIONS (critic limit).

## 🎤 Interview Q&A
- **Why does an agent need a harness, isn't a good model enough?**
  → **What:** code around the loop that limits, records, protects and tests it. **Why:** even a perfect model can't stop a 503, cap its own bill or leave a record; without it, one bad run loops, burns credits, runs `rm -rf` and you can't see why. **How:** budgets, JSONL trace, sandbox + allowlists + human approval, retries with backoff, mock-LLM tests. **When not:** for a one-off script keep it tiny; too strict blocks real tasks and adds latency, so size it to the risk.

## ❓ Questions I missed (plain answers)
- 🟡 **Where should "what the agent did yesterday" be saved?**
  → In a trace file kept by the harness, for engineers to read. Not in long-term memory, which is only for small facts the model needs.
- 🟡 **`call_llm` has no retry. Which harness job is missing?**
  → Recover. The agent loop exists, but nothing retries the single LLM call when the server has a temporary problem.
- 🔴 **Should we retry a 401 from the LLM API?**
  → No. 401 means our key is wrong; the model never even ran. Retrying sends the same bad key. Fail fast and alert.
- 🔴 **Why wait longer between each retry?**
  → To give the busy server time to recover. If everyone retries instantly, the server stays overloaded.
- 🟡 **Template drill: forgot to answer "isn't a good model enough?"**
  → A better model makes fewer mistakes; a harness controls the mistakes that still happen and the failures that aren't the model's fault.

## 🃏 Flashcards (cover the answer, try to say it, then check)
- **What is the difference between an agent and a harness?**
  → The agent decides what to do. The harness is the code around it that sets limits, keeps records, blocks danger and lets you test it.
- **Which errors are worth retrying?**
  → Only temporary ones, like "server busy" (503), "too many requests" (429) or a timeout. Errors caused by our own request, like a bad key (401), will fail again.
- **Who fixes a "city not found" tool error?**
  → The model. It sees the error as a tool result and can try another city.
- **What does the harness do when all retries fail?**
  → It saves what it has, sets a clear stop reason, tells the user to try later and alerts an engineer. It can't ask the LLM, because the LLM is the thing that's down.
