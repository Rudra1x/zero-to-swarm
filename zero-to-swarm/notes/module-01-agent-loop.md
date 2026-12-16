# Module 1: The Agent Loop · Quick Notes

> 🔴 = weak (revise first) · 🟡 = okay, needs polish · 🐝 = where it's used in our swarm

| Phase | Status |
|---|---|
| [1.1 What is an agent](#phase-11-what-is-an-agent) | 🟡 |
| [1.2 ReAct](#phase-12-react) | 🟡 |
| 1.3 Build the real loop | ⏳ |
| 1.4 Stop conditions | ⏳ |
| 1.5 Observations | ⏳ |
| 1.6 Planning & reflection | ⏳ |
| 1.7 Memory | ⏳ |

---

# Phase 1.1: What is an agent

## Why a loop?
Real tasks have **steps that depend on earlier results**:
```
GET /users → id 7 → GET /users/7 → order 42 → GET /orders/42 → 500 🐞
```
You can't know the number of steps in advance → a fixed 2-call script can't do it → **loop**.

## Definition 🟡
**Agent = LLM + Tools + Loop.** The LLM picks a tool, sees the result, picks again… until it decides it's done.
*Analogy:* you doing **exploratory testing**: try → see the result → decide the next move → stop when satisfied.

**One-sentence interview answer:**
> "In a workflow, code decides the steps in advance; in an agent, the LLM decides the next step in a loop, based on what its tools return, until the goal is done."

⚠️ The agent does **not** make its own rules. **You** set the rules (system prompt, tools, limits); the agent picks the steps **inside** them.

## Autonomy ladder
| Level | Name | Who decides the path |
|---|---|---|
| 0 | Single call | Nobody |
| 1 | Workflow | Code |
| 2 | Router | LLM, once |
| 3 | **Agent** | LLM, every step, in a loop |
| 4 | Multi-agent | Agents create tasks for agents |

## The loop
```
messages = [system, user goal]
repeat (max N times):
    reply = LLM(messages, tools)
    no tool_calls?  → ✅ done, return answer      ← exit door
    else run each tool → add result to messages   ← act + observe
```
```
 [messages] ─▶ LLM ─▶ tool_calls? ──yes──▶ run tools ─▶ add results ─┐
     ▲                   │ no                                       │
     │                   ▼                                          │
     │             ✅ final answer                                  │
     └──────────────────────────────────────────────────────────────┘
```
- Messages **grow** each step (2 → 4 → 6 → 8 → 9) → each call costs more.
- `MAX_STEPS` = safety limit. Too low → stops before finishing. Too high → wastes money.
- Python: `for … else` → the `else` runs only if the loop ended **without `break`** (= hit the limit).

## Fake LLM (mock) lessons 🔑
- A fake LLM returns **pre-written replies**; it **doesn't read** `messages`.
  *Code analogy:* a **mock** in unit tests: `mock.return_value = 500`, always.
- Good for testing the **loop/harness** (free, predictable). Useless for testing **reasoning**.
- Script runs out → `StopIteration` crash → agents can end **without an answer**; the harness must handle it.
- Server returned 200 but the fake still said "500 bug" → even **real** LLMs can claim bugs without evidence (hallucination) → **always verify findings**.

## Faked observations 🔴 (from HF Unit 1)
The model requests a tool, then **keeps writing** and **invents the result**:
```
Action: get_weather(London)
Observation: sunny, 25°C     ← ❌ written by the MODEL, tool never ran
```
**Why:** an LLM is autocomplete; after "Action" the likely next text is "Observation".
*Analogy:* a student writes "I will measure" then "Result: 25°C" without measuring.
**Fix:** stop generating at `Observation:` (`stop=["Observation:"]`); **your code** runs the tool and writes the real Observation.
🔑 Model writes Thought + Action only. **Observation always comes from code.**

| Problem | Fix |
|---|---|
| Model **skips** the tool (answers from memory) | Clear description, "never guess", `tool_choice` |
| Model **fakes** the observation | Stop before Observation |

Native tool calling does the stop for you → `finish_reason: tool_calls`.

## 🐝 In our swarm
| Today | Testing-Agents |
|---|---|
| The loop | `core/agent.py`: heart of every tester |
| `fake_llm` | `MockLLM` for harness tests (Module 2.8) |
| `MAX_STEPS` | `core/budget.py` |
| `/users → /users/7 → /orders/42` | How the API tester explores |
| Fake claims a bug that isn't there | Why `agents/verifier.py` re-checks every finding |

## ❓ Questions I missed (1.1)
- **Agent vs. workflow in one sentence?** → Code decides steps in advance vs. the LLM decides the next step in a loop from tool results.
- **Who makes the agent's rules?** → You (system prompt, tools, limits). The agent only picks steps.
- **Why did the fake still say 500?** → It's a mock: scripted, doesn't read messages. The 200 *was* in memory.
- **Why stop before Observation?** → LLMs autocomplete and may invent tool results; stopping forces the real result to come from our code. (I first thought the model skipped the tool; actually it faked the result.)

---

# Phase 1.2: ReAct

## What & why
**ReAct = Reason + Act**, interleaved: `Thought → Action → Observation → Thought → …` (Yao et al., 2022).
| Style | Problem |
|---|---|
| Reason-only (chain-of-thought) | Not grounded: **hallucinates facts**, can't check anything |
| Act-only | No plan: random actions, loses track, can't handle surprises |
| **ReAct** | Thought **plans/tracks progress**, Action **grounds** it in real results |

![ReAct Figure 1](https://lilianweng.github.io/posts/2023-06-23-agent/react.png)
*Image: Lilian Weng, "LLM Powered Autonomous Agents" (2023), from the ReAct paper.*

## Text ReAct format (the prompt IS the protocol)
```
Thought: <reasoning>
Action: {"tool": "http_get", "input": {"url": "/users"}}     ← model writes, stops here
Observation: {"status": 200, ...}                              ← OUR code writes this
...
Final Answer: <bugs + evidence>                                ← exit door
```

## The 5-part skeleton 🦴 (every agent)
```
1 CONFIG     key, model, prompt
2 TOOLS      functions + TOOL_FUNCTIONS (name → function)
3 LLM CALL   messages in → text out (+ stop=["Observation:"])
4 LOOP       ask → done? → parse → run → append observation
5 LIMIT      MAX_STEPS + for…else ("ran out" report)
```
Built as v1 talk → v2 act once → v3 loop+memory → v4 exit door+stop → v5 survive mistakes.

## Key code lines
- `parse_action`: `splitlines` → `strip().startswith("Action:")` → `split("Action:", 1)[1]` → `json.loads`
- `TOOL_FUNCTIONS[name](**args)` = look up the function by name, call it with the model's args
- `.get("tool")` / `.get("input", {})` → missing keys don't crash
- Done check **before** parsing (a Final Answer has no Action → `None["tool"]` = TypeError)
- Observation goes back as `role: "user"` (text ReAct has no tool role)

## Error observations (v5)
Every failure → an `Error:` observation → model fixes itself next step. **The loop never crashes on model mistakes.**
| Failure | Caught by |
|---|---|
| Broken JSON | `except json.JSONDecodeError` |
| No Action line | `action is None` |
| Unknown tool | `.get("tool") not in TOOL_FUNCTIONS` |
| Bad args / tool bug | inner `except Exception` |

🟡 **Good error = written for the MODEL:** what went wrong + **how to fix it** (expected format, `Available: ['http_get']`). Vague "Error" → no recovery (we saw it in Break 3).

## What the real runs taught 🔑
- **No map → wandering.** Without a `/` endpoint list the model guessed 404s for 8 steps. Agents need a way to discover.
- 🔴 **No stopping rule → never finishes.** "When you are done" ran 12 steps, no Final Answer. "As soon as you find a 5xx, STOP" → done at step 7–8. **"Done" must be defined.**
- **MAX_STEPS needs headroom**; `for…else` tells "finished" from "ran out".
- **Prompt = request, stop = guarantee.** DeepSeek obeyed "never write Observation" without stop, but nothing *guarantees* it.
- **DSML leak:** without format rules DeepSeek printed its internal native tool-call markup as text → models are trained on native tool calls → that's why production uses native.

## 🧰 Same thing in a framework
smolagents / OpenAI Agents SDK: `agent.run("Find bugs")` hides the loop, history, stop, `max_steps` and error feedback.

## 🐝 In our swarm
| Today | Testing-Agents |
|---|---|
| Loop + error observations | `core/agent.py` |
| Stopping rule in prompt | `agents/prompts/*.md`: each tester's "done when…" |
| `MAX_STEPS` + "ran out" report | `core/budget.py` + run report |
| `/` endpoint map | API tester starts from the OpenAPI spec (`load_openapi`) |
| Real life | Claude Code's loop ends when the model stops calling tools; a turn limit caps it |

## Mistakes to avoid
- Parsing before the done check · `action["input"]` instead of `.get` · no stopping rule · vague error text · MAX_STEPS with no margin.

## Interview Q&A
- **What is ReAct?** → Interleave reasoning and tool actions; thoughts plan, observations ground.
- **Why stop at "Observation:"?** → The model autocompletes the pattern and may invent results; stop guarantees the result comes from code.
- **Agent never finishes?** → No/unclear stopping rule, no way to discover, unrecoverable errors, limit too low → define done, give a map, helpful errors, budget + "ran out" report.
- **Why errors as observations?** → The model can read and fix them; an exception kills the whole run.

## ❓ Questions I missed (1.2 quiz)
- 🟡 **Q1 What does ReAct fix?** → Act-only has no plan; reason-only (CoT) **hallucinates** because nothing checks it. ReAct = plan + grounding.
- 🟡 **Q2 Why stop if the prompt forbids it?** → Not "as fast as possible": after `Action:` the **most likely next text** is `Observation:` (pattern from training). Prompt = request, stop = guarantee.
- 🔴 **Q3 10 steps, no Final Answer?** → Main cause we saw: **no stopping rule**. Also: no map (wandering), errors it can't recover from, limit too low. Fixes: "STOP and write Final Answer when…", give a discovery endpoint/spec, helpful errors, budget + report. (Not "add more loops".)
- 🟡 **Q4 Good error message?** → It's read by the **model**, not a developer: what's wrong + exact fix + valid options.
- 🔴 **Q6 `finish_reason: "length"`?** → Output **cut off** at `max_tokens`/context limit. In our loop: Action JSON cut mid-way → `JSONDecodeError`, or a cut-off Final Answer. Fix: raise `max_tokens`, check `finish_reason`, retry/continue.
  - v4 → crashes (uncaught `JSONDecodeError`, loud). v5 → caught, model blamed, retries, cut again → **silent money loop**.
  - ⚠️ A cut at a sentence end **looks complete** → user trusts a half report. Always check `finish_reason` before trusting text.
  - ✅ Re-check after re-explain: both answers correct (2026-12-16).

## Weak spots
- 🔴 Writing the loop **from memory** (blank page was copied → retry A/B/C pending)
- 🔴 `finish_reason: length` · 🔴 why agents don't finish
