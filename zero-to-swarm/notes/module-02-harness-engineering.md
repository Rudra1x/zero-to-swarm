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

---

# Phase 2.2: Run lifecycle (2026-12-29) 🟡

## TL;DR
- Every run gets an **ID** (time + random) and a **folder** `runs/<id>/`.
- 3 stages: **SETUP** (validate config → make folder → save config) → **EXECUTE** (agent loop) → **TEARDOWN** (write `result.json`, always, even on a crash).
- Settings live in `config.yaml` (committed). Secrets live in `.env` (never committed, never copied into runs).

## Picture
```
load_config ─► start_run ─► try: agent ─► finally: finish_run
 (validate)    (ID+folder)   (work)        (result.json, always)

runs/
└── 20261229-143205-a1b2/      ← time (sortable) + 4 random hex chars (no clashes)
    ├── config.json            ← settings used: makes the run reproducible
    ├── trace.jsonl            ← every step (built in 2.4)
    └── result.json            ← summary: answer, stop_reason, error, times
```
🍳 Kitchen ticket: each order gets a number and a tray, and the ticket is closed even if the dish burnt.

## Key rules
- **Time + random ID:** time keeps folders sorted; random stops two runs in the same second from clashing.
- **`mkdir(exist_ok=False)`:** a clash crashes loudly instead of silently mixing two runs in one folder. Loud failure beats silent corruption.
- **Assume failure, prove success:** set `stop_reason = "crashed"` before `try`; set `"done"` only on the last line of `try`. This also covers Ctrl+C, which `except Exception` doesn't catch but `finally` does.
- **`except` notes, `finally` saves:** `except` runs only on an error, `finally` always.
- **Bare `raise`:** re-throws the same error. Swallowing it still writes the file, but the exit code becomes 0, so CI and the runner think it worked.
- **`except` is the reaction, not the source:** to test a crash, put the error inside the `try` (in the agent), not in `except`.
- **Validate first, then create:** `load_config` before `start_run`, so a bad config leaves no empty folder.
- **`yaml.safe_load`, never `yaml.load`:** plain `load` can build arbitrary Python objects (a security hole).
- **YAML guesses types:** `6` is an int, `"6"` is text.
- **result.json vs trace.jsonl:** summary vs full story.
- **Code check vs agent check:** if a simple `if` can decide it (stop_reason), use code. Use an LLM only for judgment (is this finding real?).

## 🐝 In our swarm
- `harness/runner.py` makes `runs/<id>/` with a subfolder per agent (`runs/<id>/api_tester/`), and `report.md` at the top.
- The runner reads each agent's `result.json` (code, not LLM) to mark it ok/failed. The verifier agent judges the findings themselves.
- Target spec + settings come from YAML (`examples/targets/*.yaml`).

## Industry practice
- ML/agent tools do this as "experiments/runs": MLflow, Weights & Biases, LangSmith runs. All store the config + outputs per run ID.
- Retention policies (delete after N days) and redaction of user data in stored runs.

## Mistakes I made
- Predicted 1 folder for 2 runs (each run = a new folder).
- Ran the break only once (`exist_ok=False` fires on the 2nd run).
- Typo `results.json` vs `result.json`: the program printed a file that didn't exist. Store the name once in a constant.
- Put the test `raise` in `except` instead of in the agent.
- Predicted YAML `6` is a str (it's an int).
- Added `pyaml` instead of `pyyaml` (worked only by luck through a sub-dependency; typosquatting risk).

## 🎤 Interview Q&A
- **Why should every agent run have its own ID and folder?**
  → **What:** a unique ID (time + random) and a folder with config, trace and result. **Why:** without it a crashed run leaves no record, odd results can't be reproduced, and parallel agents overwrite each other. **How:** validate config, `mkdir(exist_ok=False)`, run in `try`, write `result.json` in `finally` with a "crashed" default. **Trade-off:** folders pile up and may hold user data, so add retention and redaction; overkill for a one-off script.

## ❓ Questions I missed (plain answers)
- 🟡 **Why set `stop_reason = "crashed"` before `try`?**
  → So any way of not finishing (an error, Ctrl+C, a kill) is recorded as crashed. "done" is only written when the work truly finishes.
- 🔴 **What do we lose if `except` swallows the error (no `raise`)?**
  → The file is still saved, but the program reports success (exit code 0), so CI, scripts and the swarm runner think it worked.
- 🟡 **Template drill (6/10): what goes where?**
  → result.json holds the short summary. The step-by-step observations go in trace.jsonl. Always add a trade-off: old runs pile up, so delete them after a while.

## 🃏 Flashcards (cover the answer, try to say it, then check)
- **Why is the run ID time plus random letters?**
  → The time keeps runs in order, and the random part stops two runs started in the same second from getting the same name.
- **What does `finally` do?**
  → It runs no matter what, whether the code worked, crashed, or the user pressed Ctrl+C. That's why we save result.json there.
- **What goes in config.yaml and what goes in .env?**
  → config.yaml holds normal settings like the model and max steps, and it's committed to git. `.env` holds secret keys and is never committed or copied into run folders.
- **Why check the config before creating the run folder?**
  → So a broken config stops the program early without leaving an empty, useless run folder behind.
