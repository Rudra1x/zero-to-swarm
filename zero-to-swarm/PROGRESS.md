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
| 0 | 0.2 Environment (uv) | ✅ hands-on | – | 🟡 35/80 (4.4) · 33/60 core (5.5) | 🟡 |
| 0 | 0.3 First calls | 📖 solutions given | – | 📖 not scored | 📖 |
| 1 | 1.1 What is an agent | 🟡 (definition 7/10) | ✅ HF Unit 1 | – | 🟡 |
| 1 | 1.2 ReAct | ✅ v1–v5 built · 📄 blank page copied (retry) | ✅ ReAct abstract + Fig. 1 | 🟡 31/60 (5.2) | 🟡 |
| 1 | 1.3 Native tool-calling loop | ✅ W1–W4 built (real APIs) | – | 📖 solutions given (recall) | 📖 |
| 1 | 1.4 Stop conditions | ✅ W5 built + break run | – | 🟡 P1 🟡 · P2 🟡 · P3 ✅ | 🟡 |
| 1 | 1.5 Observations | 📖 lesson read · experiment not run | – | – | 📖 |
| 1 | 1.6 Planning & reflection | 📖 files created by tutor, not run yet | – | 🟡 P1 🟡 · P2 🟡 · P3 ✅ | 🟡 |
| 1 | 1.7 Memory | ✅ completed · 📖 predictions/breaks not done | – | – | 📖 |
| 2 | 2.1 What & why | 🟡 gates: agent vs harness ✅, contain vs permit ✅, 401/backoff 🔴 → re-check ✅ | – | 🟡 template drill 6.5 | 🟡 |
| 2 | 2.2 Run lifecycle | ✅ h1_run_setup built (ID, folder, finally, YAML) · all breaks run | – | 🟡 template drill 4 → 6 | 🟡 |

---

## 🔁 Weak spots (revisit)

| Topic | From | Status |
|---|---|---|
| Problems of agents without a harness (L-C-D-V-O: Loops, Cost, Danger, Visibility, Output) | 0.1 quick check | 🔁 revisit |
| Swarm downsides: cost, duplicates, coordination, false positives | 0.1 quick check | 🔁 revisit |
| Name the specific design pattern (orchestrator-workers, parallelization, evaluator-optimizer) | 0.1 reading | 🔁 revisit |
| Components of an agent: LLM brain + Planning + **Memory** + Tool use (not swarm architecture, not "evaluation") | 0.1 Q1 🔴2 → 0.2 Q12 🟡6 📈 | 🔁 revisit |
| Routing pattern = classify, then send to a specialized handler (ticket triage) | 0.1 interview Q3 | 🔁 revisit |
| Terms: FAISS = library, HNSW = index algorithm, vector DBs = Pinecone/Weaviate/Qdrant/Chroma/pgvector; MIPS = Maximum Inner Product Search | 0.1 interview Q5 | 🔁 revisit |
| Why not agents: predictability, debuggability, compounding errors (not just cost) | 0.1 interview Q2 | 🔁 revisit |
| Agent cost grows faster than steps (history resent each step) | 0.1 interview Q6 | 🔁 revisit |
| 🔴 pyproject (direct deps, ranges = shopping list) vs. lockfile (ALL deps incl. transitive, exact + hashes = receipt); commit both, never .venv | 0.2 Q7 | 🔁 revisit |
| 🔴 Production secrets: injected at runtime from secret managers / CI secrets; least privilege, rotation | 0.2 Q10 | 🔁 revisit |
| 🔴 Agent secrets: the LLM never sees the secret; tool injects it; redact traces; egress allowlist | 0.2 Q11 | 🔁 revisit |
| Leaked key: revoke FIRST; .gitignore later doesn't remove it from history | 0.2 Q8 | 🔁 revisit |
| ModuleNotFoundError #1 cause: IDE using wrong interpreter; `python -m pip`; `sys.executable` | 0.2 Q9 | 🔁 revisit |
| Routing (fixed menu) vs. orchestrator-workers (plan made at runtime): with examples | 0.2 Q13 | 🔁 revisit (2nd time) |
| 🔴 Write the agent loop from memory (blank page copied from react_agent.py) | 1.2 blank page | 🔁 retry A/B/C |
| 🔴 `finish_reason: "length"` = output cut at max_tokens → broken Action JSON | 0.3 → 1.2 Q6 1/10 → re-check ✅ | 🔁 revisit once more in a later quiz |
| 🔴 Why agents don't finish: no stopping rule, no discovery, unrecoverable errors, low limit | 1.2 Q3 | 🔁 revisit |
| Error observations are written for the MODEL: what's wrong + how to fix + valid options | 1.2 Q4 | 🔁 revisit |
| LLM "fakes" Observation because it's the most likely next text, not "to be fast" | 1.2 Q2 | 🔁 revisit |
| 🔴 Recall: 1.3 quiz Q1–Q5 (done signal, assistant msg before tool msgs, tool_call_id, ACI, hallucination with tools) | 1.3 quiz 📖 | 🔁 re-test next session |
| 🔴 Narrow vs. broad `except` (known failure vs. unpredictable boundary) | 1.3 P3 | 🔁 revisit |
| Only independent tool calls can run in parallel | 1.3 P1 | 🔁 revisit |
| Graceful exit only runs when stop_reason != "done" | 1.4 P1 | 🔁 revisit |
| Why reset errors_in_a_row: avoid false stops from scattered errors | 1.4 P2 | 🔁 revisit |
| Counting LLM calls: parallel tool calls in one step = ONE LLM call | 1.6 P1 | 🔁 revisit |
| ✅ Done signal = no tool_calls; finished vs stopped | M1 Q1 5 → re-interview 8 | ✅ fixed |
| 🟡 400 "tool must follow tool_calls": trimming must cut only before a user message (markers can't fix structure) | M1 Q2 3 → re-interview 4 → re-check ✅ | 🔁 revisit once |
| ✅ Scratchpad vs long-term memory; code (not model) loads memory | M1 Q5 4 → re-interview 7 | ✅ mostly fixed |
| 🟡 "Prompt = request, code = guarantee": enforce rules with evidence tools + critic, count the critic call | re-interview Q5 | 🔁 revisit |
| 🟡 MAX_REVISIONS (critic) ≠ retry limit (errors in a row) | re-interview Q3 | 🔁 revisit |
| 🟡 finish_reason length: main cause = max_tokens hit (not missing credits, which gives an HTTP error); fix = raise max_tokens + log/alert | 0.3 → 1.2 → M1 Q6 4 → re-interview 6 | 🔁 revisit |
| Critic (no tools, judges given evidence) vs verifier (tools, re-runs steps) | 1.6 P2 | 🔁 revisit |
| 🔴 Tool error (model fixes it) vs LLM-API error (code: retry 429/503, fail fast on 401) | 2.1 | 🔁 revisit |
| 🔴 Backoff = give the busy server time to recover (not about agent steps) | 2.1 | 🔁 revisit |
| 🟡 Memory (for the model) vs trace (for engineers) | 2.1 | 🔁 revisit |
| 🟡 Template "How" part: name concrete mechanisms, keep it ~30 s | 2.1 drill | 🔁 revisit |
| 🔴 Swallowed error (no `raise`) = file saved but exit code 0, so CI/runner think it worked | 2.2 | 🔁 revisit |
| 🟡 Template: always add the trade-off line (2.1 and 2.2 both missed or cut it) | 2.2 drill | 🔁 revisit |
| 🟡 Graceful exit with tools OFF: the model may still write a tool call as text (DSML junk). Fix = tell it "tools are off, answer now" + a code check for markers → retry once → fallback | M1 practical | 🔁 revisit |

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

### Module 0 · Phase 0.2: Environment setup (uv)
**Date:** 2026-12-11

**Hands-on: ✅** uv installed · Python 3.12 pinned · `uv sync` · `uv add --dev pytest` · `.env` with DeepSeek key · `check_env.py` written, run and committed (`d778af6`) · Break 1 & 2 done (rebuilt 18 packages in ~20 ms).

**Part A: hands-on report**
| Q | Result | Note |
|---|---|---|
| 1 Predict 3.9.6 vs 3.12.16 | ✅ | Term: version is *pinned*, not "logged" |
| 2 `uv add --dev pytest` | 🟡 | Missed dev group + transitive deps in uv.lock |
| 3 check_env output | ✅ | Masked correctly |
| 4 Break 1 | ✅ | Packages belong to one interpreter |
| 5 Break 2 | 🟡 | Missed: .venv = rebuildable artifact; uv.lock = source of truth |

**Interview round: 🟡 35/80 (4.4) · core questions 33/60 (5.5)**
| Q | Type | Question | Score | Main gap |
|---|---|---|---|---|
| 6 | Concept | Virtual environments | 7/10 🟡 | Missing reproducibility, system isolation, disposable |
| 7 | Concept | pyproject vs. lockfile | 4/10 🔴 | Missed direct/ranges vs. all/exact distinction |
| 8 | Scenario | Leaked API key | 5/10 🟡 | Revoke ✅; .gitignore doesn't clean history; no prevention steps |
| 9 | Debug | ModuleNotFoundError | 7/10 🟡 | Missed IDE interpreter, `python -m pip` |
| 10 | Production | Secrets in prod/CI | 2/10 🔴 | Confused with .gitignore; secret managers |
| 11 | Agent | Why agent secrets are harder | 0/10 (skipped, taught) | LLM never sees the secret |
| 12 | Revision | Agent components | 6/10 🟡 📈 | Said "evaluation" instead of Memory |
| 13 | Revision | Routing vs. orchestrator | 4/10 🔴 | No examples; orchestrator unclear |

**Tip given:** change `requires-python` to `>=3.12` to stop uv resolving for 3.9+ (duplicate lock entries).

### Module 0 · Phase 0.3: First calls + Module 0 checkpoint
**Date:** 2026-12-11

- Lesson + 📐 format guide (Chat Completions contract) done. Wrote `first_call.py` and `first_tool_call.py`.
- Learner asked for full solutions to the 0.3 test and the checkpoint → **📖 learned from solutions, not scored**.
- **Re-test in Module 1 quizzes:** stateless + cost · tool call at HTTP level · 400 after tool request · model guessing instead of using tools · `finish_reason: length` · explain tool_calls fields.
- Checkpoint (`http_post` second tool): solution provided; learner to run it and commit.

**Module 0 overall: 🟡**: 0.1 🟡 · 0.2 🟡 · 0.3 📖

### Module 1 · Phase 1.1: What is an agent
**Date:** 2026-12-12

- Lesson: why loops (dependent steps), Agent = LLM + Tools + Loop, autonomy ladder, loop pseudo-code.
- Hands-on: `practice/module-01/fake_agent_loop.py` (scripted fake LLM).
- Break 1 (MAX_STEPS=2) ✅ · Break 2 🟡 (expected StopIteration; likely MAX_STEPS still 2) · Break 3: didn't get it at first → learned: fake LLM = mock, doesn't read messages; real LLMs can also claim unsupported bugs → verifier.
- Predictions: terminal cleared, not reported (answers: 4 steps, 9 messages, 🧠 2 → 8).
- One-sentence definition: 🟡 7/10: right ideas, too long; agent doesn't define its own rules.
- Resource: ✅ Hugging Face Agents Course Unit 1 (2026-12-13). New to learner: frameworks/ready-made tool libraries; the "stop before Observation" fix for hallucinated observations. Learner first thought the model skipped the tool → corrected: it requested the tool, then *invented* the result.

### Module 1 · Phase 1.2: ReAct
**Date:** 2026-12-14 → 2026-12-16

- Lesson: text ReAct (`react_agent.py`) with a real DeepSeek run. Found a design flaw: no endpoint map → 8 steps of 404 guesses → fixed with a `/` endpoint.
- Breaks: no stop → DeepSeek still obeyed (prompt = request, stop = guarantee) · no format rules → DSML native markup leaked as text.
- Learner asked for a better way to learn code → new method: 🦴 skeleton · 🧰 toolkit drill · 🪜 v1–v5 · 🔍 predict/trace · 📄 blank page.
- 🧰 Toolkit drill done (predictions not reported). v1–v3 typed; v4/v5 read, not typed. Predictions/break results mostly skipped → answer keys given.
- Real-run lesson: without a stopping rule the model never finished (12 steps); with "STOP at first 5xx" it finished at step 7–8.
- 📄 **Blank page: not scored**: file was a copy of `react_agent.py` (and missed the `/` map, stopping rule, tool-crash catch). Retry split into A (llm) / B (tools+parse) / C (loop).
- Resource: ✅ ReAct paper abstract + Figure 1.

**Quiz: 🟡 31/60 (5.2)**
| Q | Topic | Score | Main gap |
|---|---|---|---|
| 1 | What ReAct fixes vs. Act-only | 6/10 🟡 | Missed reason-only hallucination + grounding |
| 2 | Why stop even with prompt rule | 6/10 🟡 | Autoregressive ✅; "as fast as possible" is wrong: it's the likely next text |
| 3 | 10 steps, no Final Answer | 4/10 🔴 | Missed stopping rule, discovery, errors; fixes unclear |
| 4 | Errors as observations | 6/10 🟡 | Why ✅; good error is for the model, not a developer |
| 5 | Stateless + cost (0.3 re-test) | 8/10 ✅ | Good; bonus: compaction/summarization |
| 6 | `finish_reason: length` (0.3 re-test) | 1/10 🔴 | Didn't know: output truncated at max_tokens |

### Module 1 · Phase 1.3: Native tool-calling loop
**Date:** 2026-12-16 → 2026-12-18

- Learner asked to drop the fake orders-API example → redesigned with a **travel assistant on real free APIs** (Open-Meteo, Wikipedia).
- Built W1 (see tool_calls) → W2 (one round trip) → W3 (loop, no tool_calls = done) → W4 (3 tools + `run_tool` safe dispatch + `raise_for_status` + finish_reason length check).
- Syntax errors in W1/W2 (brackets, `"choice"` typo, leftover code) fixed with the learner; copy-whole-file confusion twice → rule: copy up to `TOOL_FUNCTIONS`. `...` pasted literally → Ellipsis lesson.
- Predictions: W2 call 2 🟡 (expected answer; really another tool call) · W3 P1 ✅ P2 🟡 P3 ✅ · W4 P1 🟡 P2 ✅ P3 🔴.
- Breaks: ACI fix ✅ (contradiction gone) · broken weather URL → retried once, honest answer ✅ · prompt policy removed → still honest · **Zzyzx → hallucination with tools** (big lesson → verifier).
- Quiz: 📖 learner asked for solutions (recall difficulty) → not scored; re-test Q1–Q5 next session. Flashcards added to notes.

### Module 1 · Phase 1.4: Stop conditions
**Date:** 2026-12-18 → 2026-12-20

- Lesson: 5 failure modes, 5 stop conditions (done, loop detector, consecutive-error budget, MAX_STEPS, graceful exit with tools off) + `stop_reason`.
- Built `w5_stop.py`. Break (forecastX + no error policy + insistent user): LOOP blocked at step 4 → `too_many_errors` → honest best-effort answer. Model obeyed the user; code stopped it.
- P1 🟡 (thought the graceful exit runs on a normal run) · P2 🟡 (reset idea right, missed the false-stop reason) · P3 ✅ (proposed normalizing the key by rounding: good instinct).
- Learner also asked for course size and a reusable master study prompt → `MASTER_STUDY_PROMPT.md` (2026-12-18).

### Module 1 · Phase 1.5: Observations
**Date:** 2026-12-20 → 2026-12-22

- Lesson: why big tool outputs hurt (cost, context limit, noise, speed), `usage`, 6 shrinking techniques, raw vs truncate vs search experiment (`o1_observations.py`, tested by tutor).
- Learner asked about API latency for another project → measured: output length dominates latency; caching, streaming, connection reuse checklist + a ready-made prompt.
- Learner asked for plain-language flashcards → all Module 1 flashcards rewritten; standing rule.
- Experiment **not run** by learner (moved on to 1.6) → 📖. Run it later.

### Module 1 · Phase 1.6: Planning & reflection
**Date:** 2026-12-22

- Lesson: planner (plan-then-act) + critic (reflection / evaluator-optimizer), JSON mode, trade-offs.
- Tutor tests: planner → neat parallel pairs; "confident assistant" break → critic caught made-up height/steps; Zzyzx → careful draft, approved.
- P1 🟡 (said 8 LLM calls; really 6, parallel tools = one call) · P2 🟡 (rule right, deeper reason: critic judges given evidence) · P3 ✅ (same model = same blind spots).
- Files `r1_plan.py`, `r2_reflect.py` created by tutor on request; learner hasn't run them or the breaks yet.

### Module 1 · Phase 1.7: Memory
**Date:** 2026-12-23

- Lesson: stateless API → short-term (messages + trim at user turns), scratchpad (plan), long-term (`memory.json` + `remember` tool + load into system prompt), memory risks (stale facts, privacy, memory poisoning).
- Tutor tests: M1 "there" = Rome, new run forgot; M2 saved 3 facts, next run gave vegetarian + rain-aware advice (restaurants unverified → personal ≠ true).
- Files `m1_chat.py`, `m2_memory.py` created by tutor; `memory.json` git-ignored.
- Learner marked the phase completed without predictions/breaks → 📖.

**Module 1 status:** all 7 phases done · checkpoint met (W4/W5) · ⏭️ interview + practical round pending (focus: 📖 1.3, 1.5, 1.7 and 🟡 topics).

### Module 1 · Interview round
**Date:** 2026-12-24 · **Score: 🔴 25/60 (4.2)**

| Q | Type | Question | Score | Main gap |
|---|---|---|---|---|
| 1 | Concept | Agent vs workflow + done signal | 5/10 🟡 | Done ≠ "observation provided"; done = no tool_calls |
| 2 | Debug | 400 "tool must follow tool_calls" | 3/10 🔴 | Reversed: the request is missing, not the result; parse_action is text ReAct |
| 3 | Scenario | API down, loops to MAX_STEPS | 4/10 🔴 | Graceful exit ✅; missing loop detector + errors-in-a-row |
| 4 | Trade-off | 50-page tool result | 5/10 🟡 | Paging + marker ✅; no "why", no search, no "when" |
| 5 | Design | Memory between sessions + double-check | 4/10 🔴 | Scratchpad ≠ long-term memory; critic ✅; call count off |
| 6 | Production | finish_reason length mid tool call | 4/10 🔴 | Missed: cut at max_tokens → broken JSON; check finish_reason |

**Pattern:** knows the pieces' names, mixes up what each does; skips "why" and "when". Several 📖 phases (1.3, 1.5, 1.7) were not practised hands-on → shows here.
**Next:** review notes + flashcards → re-test Q2/Q5/Q6 → practical round → Module 2.

### Module 1 · Repair + re-interview
**Date:** 2026-12-24 → 2026-12-28

- New learning contract applied: 4 contrast cards (done vs working ✅, request vs result ✅, scratchpad vs long-term ✅, length = cut off ✅), code-level "how text triggers a function" demo (`demo_trigger.py`, typed + run, all gates ✅), side question on LLM-made tools (code-as-action, tool making + sandbox).
- Hands-on for skipped phases: `m2_memory.py` 2 runs (predictions matched) · `r2_reflect.py` Break 1 (critic caught unsupported height/steps + a reasoning contradiction).
- Template drill (What → Why → How → When not): 🟡 6.5/10, all 4 parts used.

**Re-interview: 🟡 42/60 (7.0)**, up from 🔴 25/60 (4.2)
| Q | Topic | Before | Now | Main gap left |
|---|---|---|---|---|
| 1 | Done signal, finished vs stopped | 5 | 8 ✅ | add stop_reason + best-effort answer |
| 2 | 400 after trimming | 3 | 4 🔴 → re-check ✅ | proposed a marker; fix = cut before a user message |
| 3 | Dead API, retries | 4 | 8 ✅ | mixed MAX_REVISIONS with retry limit |
| 4 | 20,000-line log tool | 5 | 9 ✅ | use log knowledge (tail + ERROR lines) |
| 5 | Support bot: memory + no invented policy | 4 | 7 🟡 | prompt alone isn't enforcement → critic (+1 call) |
| 6 | finish_reason length | 4 | 6 🟡 | main cause max_tokens missed; "no credits" is wrong |

### Module 1 · Practical round
**Date:** 2026-12-28 · **Score: ✅ 9.5/10 + ⭐ bonus**

- Task: "Trip money helper", a native tool-calling agent written from a blank file (`practical_m1.py`): `find_city` (Open-Meteo geocoding) + `convert` (Frankfurter `.dev/v1`).
- Full marks: tools + schemas, native loop (assistant msg before tool msgs), safe `run_tool` (3 error cases), trimmed outputs + `raise_for_status`, `finish_reason == "length"` check, bonus `errors_in_a_row`.
- Breaks: unknown city "Zzyzxqq" → no crash ✅ · `MAX_STEPS = 1` → graceful exit + `stop_reason: max_steps` ✅.
- −0.5: the graceful exit printed raw tool-call markup (`<｜｜DSML｜｜ calls> … exchange_rate`). With tools off and history mid-task, the model kept "calling" tools as text. Fix (tested): add a "Tools are now OFF, answer with what you have" user message before the final call.
- Gate: Q1 🟡+ (autoregressive continuation; missed "the history says keep calling tools") · Q2 ✅ (code check for markers → retry once → fallback + log).
- Cleanups: unused `httpx`/`BASE_URL`; sturdier error check `"error" in json.loads(result)`.

**Module 1 complete 🟡.** Next: Module 2, Harness Engineering.

### Module 2 · Phase 2.1: What & why
**Date:** 2026-12-28 · 🟡

- Idea 1, agent vs harness: Q1 ✅ (driver/car + "weapon with no safety catch") · Q2 🟡 (wanted logs in long-term memory → memory vs trace contrast) · re-check ✅ (cost + latency; finished: noise, overflow, privacy).
- Idea 2, 6 jobs L-R-C-P-R-T: contain vs permit ✅ (human clicks yes by mistake) · retry Q 🟡 (named the agent loop, not Recover) · re-check 🔴 (mixed 401 with tool errors; backoff reason wrong) → contrast tool error vs LLM-API error → re-check ✅ (model fixes tool error; 3 fails → stop + alert).
- Template drill "Why a harness, isn't a good model enough?": 🟡 6.5 (How too vague, missed the core question, too long).

### Module 2 · Phase 2.2: Run lifecycle
**Date:** 2026-12-29 · 🟡

- Built `practice/module-02/h1_run_setup.py` + `config.yaml`: run ID (time + random), `runs/<id>/`, `config.json`, `result.json` in `finally`, YAML config with fail-fast validation.
- Idea 1 gate ✅✅ (random part prevents clashes; config = reproducible). Prediction 1 🔴 (said 1 folder for 2 runs).
- Idea 2 break `exist_ok=False` ✅ after a nudge (first run alone doesn't fail). Gate ✅✅ (config overwritten; read the traceback bottom-up).
- Idea 3 teardown: filename typo (results/result) caught; `raise` put in `except` instead of the agent → fixed; crash run saved `stop_reason: crashed` ✅. Gate Q1 🟡 Q2 🔴 → re-check ✅✅. Learner idea: read result.json for ground truth → code check vs agent check.
- Idea 4 config: predicted `str` for `max_steps` 🔴 (int); break ✅ (no empty folder); `pyaml` typo → fixed to `pyyaml`. Gate ✅✅.
- Template drill: 🟡 4 → 6 (How added; trade-off missing; mixed result.json with trace).

