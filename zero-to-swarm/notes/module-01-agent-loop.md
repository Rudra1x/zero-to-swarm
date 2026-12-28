# Module 1: The Agent Loop · Quick Notes

> 🔴 = weak (revise first) · 🟡 = okay, needs polish · 🐝 = where it's used in our swarm

| Phase | Status |
|---|---|
| [1.1 What is an agent](#phase-11-what-is-an-agent) | 🟡 |
| [1.2 ReAct](#phase-12-react) | 🟡 |
| [1.3 Native tool-calling loop](#phase-13-native-tool-calling-loop) | 📖 |
| [1.4 Stop conditions](#phase-14-stop-conditions) | 🟡 |
| [1.5 Observations](#phase-15-observations-big-tool-outputs) | 📖 |
| [1.6 Planning & reflection](#phase-16-planning--reflection) | 🟡 |
| [1.7 Memory](#phase-17-memory) | ✅📖 |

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

---

# Phase 1.3: Native tool-calling loop

Example: **travel assistant** with real free APIs (Open-Meteo weather + geocoding, Wikipedia). No API keys.
`"Eiffel Tower" → wiki_summary → get_coordinates("Paris") → get_weather(48.85, 2.35) → "100% rain, take one ☔"`

## Why native (not text ReAct)
| Text ReAct hack | Native replacement |
|---|---|
| Tool described in prompt | `tools=[…]` JSON Schema |
| `parse_action()` scans text | `message.tool_calls[]` (structured) |
| `stop=["Observation:"]` | `finish_reason: "tool_calls"` |
| `"Observation: …"` as user msg | `role: "tool"` + `tool_call_id` |
| `"Final Answer:" in text` | **no `tool_calls` → done** |
| 1 action per step | **several** calls per step (parallel) |
Models are **trained** on native → production uses it.

## 📐 The 3 shapes
```
① request   tools: [{type:function, function:{name, description, parameters (JSON Schema)}}]
② response  message: {role: assistant, content: "thought or ''",
                      tool_calls: [{id, type:function, function:{name, arguments: "<JSON STRING>"}}]}
            finish_reason: "tool_calls"
③ you send  {role: tool, tool_call_id: <same id>, content: "<string>"}   ← one per call
```
- `arguments` is a **string** → `json.loads`. Tool `content` must be a **string** → `json.dumps`.
- *Coat check:* the model gives a ticket (`id`), you return the coat with the same ticket.

## The loop (W3)
```python
for step in range(1, MAX_STEPS + 1):
    msg = llm(messages); messages.append(msg)        # keep assistant msg WITH tool_calls
    tool_calls = msg.get("tool_calls") or []          # missing or None → []
    if not tool_calls: print(msg["content"]); break   # exit door
    for call in tool_calls:
        messages.append({"role": "tool", "tool_call_id": call["id"], "content": run_tool(call)})
else: print("⛔ hit MAX_STEPS")
```
- Messages = `2 + 2×(tool steps) + 1`; parallel calls add 1 assistant + N tool msgs per step.
- Parallel saves **steps**, not messages. Only **independent** calls can be parallel (3 cities ✅; city → coords → weather ❌).

## Safe dispatch: `run_tool()` (W4)
Every failure → `{"error": …}` string → model reads it → retries or answers honestly. Agent never crashes.
| Door | Catch |
|---|---|
| Unknown tool | `name not in TOOL_FUNCTIONS` → list available tools |
| Bad JSON args | `except json.JSONDecodeError` (**narrow**: one known failure) |
| Tool crash (network, 404, KeyError, wrong args) | `except Exception` (**broad**: unpredictable outside world), report `type(e).__name__` |
🔴 Rule: **catch narrowly where you know the failure, broadly at the boundary with unpredictable code.**
- `r.raise_for_status()` → fail early with a clear reason (not a confusing `KeyError` later).
- Prompt error policy: "retry once, then tell the user honestly" → **graceful degradation**.

## What the real runs taught 🔑
- 🟡 **ACI (agent–computer interface):** `"days": [..], "rain": [100, 0]` → model contradicted itself. Labeled `"tomorrow": {...}` → clear. Design tool outputs **for the model**.
- **One bad API reply killed W3** (`KeyError: 'current'`) → why `run_tool` exists.
- 🔴 **Hallucination WITH tools (Zzyzx):** no "Zzyzx Tower" exists; model found the place Zzyzx and claimed the tower is there. Every tool result was real, the **conclusion** was false → tools reduce hallucination, don't remove it → **verifier**.
- Python: `...` is a real value (`Ellipsis`) → `json.dumps` crash. Copy files only up to `TOOL_FUNCTIONS`.

## 🧰 Same thing in a framework
OpenAI Agents SDK `@function_tool` / smolagents `@tool` build the JSON Schema from your function; `Runner.run()` / `agent.run()` hide the loop, `tool_call_id` matching and error feedback.

## 🐝 In our swarm
| Today | Testing-Agents |
|---|---|
| Native loop | `core/agent.py` |
| `TOOLS` + `run_tool()` | `core/tools.py`: one choke point → later timeouts, traces, permissions, retries |
| Labeled, trimmed outputs | `tools/http_tools.py` returns `{"status", "body_preview"}` |
| Zzyzx false claim | `agents/verifier.py` re-checks the claim |
| Real life | Claude Code: failed command → error result to the model, session continues |

## Interview Q&A
- **How does a native agent know it's done?** → No `tool_calls` in the reply.
- **Why `tool_call_id`?** → Matches each result to its request (needed for parallel calls).
- **Tool throws an exception?** → Catch at dispatch, return it as an error tool message; the model adapts.
- **What is ACI?** → Designing tools (names, descriptions, outputs, errors) as a UI for the LLM.

## 🃏 Flashcards (cover the answer, try to say it, then check)
- **How does my loop know the model is finished?**
  → When the model's reply has **no tool requests** in it. No request = it's giving the final answer.
- **What 3 old tricks did native tool calling replace?**
  → Searching the text for "Action:", stopping the model at "Observation:", and looking for "Final Answer:". The API now does all three for us.
- **What happens if I forget to save the model's reply (the one asking for tools) before sending tool results?**
  → The API gives an error (400). A tool result is an *answer to a request*, so the request must be in the history first.
- **The model asks for 3 tools at once. What do I send back?**
  → 3 separate tool messages, one per request. Each one carries the request's **ticket number** (`tool_call_id`) so the model knows which result is which.
- **The tool's arguments arrive as what?**
  → As **text** that looks like JSON. Turn it into a Python dict with `json.loads` before using it.
- **Should a tool return `[100, 0]` or `{"today": 100, "tomorrow": 0}`?**
  → The second one, **with labels**. With bare lists the model can mix up which number is which. (This idea is called ACI: design tool results for the model to read easily.)
- **Where do I catch only one error type, and where do I catch all errors?**
  → Around `json.loads` I catch only "broken JSON", because that's the only thing that can go wrong there. Around the tool I catch **everything**, because a tool talks to the internet and anything can fail.
- **Every tool worked, but the final answer was still wrong. How?**
  → The model joined real facts into a false story (Zzyzx). Tools give true pieces, but the model can still connect them wrongly. That's why our swarm has a **verifier** that re-checks claims.

## ❓ Questions I missed (1.3)
- 🟡 **P1 parallel wiki + coords?** → Only possible because the model *guessed* Paris; dependent calls must be sequential.
- 🔴 **P3 why `Exception` around tool but `JSONDecodeError` around json.loads?** → Narrow where you know the one failure; broad at the unpredictable boundary.
- 📖 **Quiz Q1–Q5:** learned from solutions (recall difficulty) → re-test next session.

---

# Phase 1.4: Stop conditions

**TL;DR:** stuck agents burn money → stop them in layers (done · loop · errors in a row · max steps) → always finish with a best-effort answer and a recorded `stop_reason`.

## Why
2 stops (answer, MAX_STEPS) aren't enough: agents **get stuck**, every stuck step costs money, and hitting MAX_STEPS used to give the user **nothing**.
| Failure mode | Looks like |
|---|---|
| 🔁 Repeat loop | same tool + same args again and again |
| 🏓 Ping-pong | A → B → A → B |
| 💥 Error loop | dead API, keeps retrying |
| 🤔 Never satisfied | "one more check" forever (1.2 agent) |
| ✂️ Truncation loop | `length` → bad JSON → retry → cut again |
*GPS analogy:* arrive (done) · "rerouting" (loop) · roads closed → best route it has (graceful exit) · never goes blank.

## The 5 stop conditions
```
① DONE          no tool_calls                     → ✅ answer
② LOOP          same (tool, args) > MAX_REPEATS   → don't run; send "LOOP" error
③ ERRORS        N errors IN A ROW                 → 🧯 stop
④ BUDGET        MAX_STEPS (later: tokens, $, time)→ ⛔ stop
⑤ GRACEFUL EXIT not done → 1 last call, tools OFF → best answer + what's missing
   + stop_reason recorded
```
🔑 **An agent always ends with an answer AND a reason, never silence.**
🔑 **The model decides when to stop; the harness decides when it MUST stop.**

## Key code ideas (W5)
- `seen[(name, arguments)] += 1`: a **tuple** can be a dict key (a list can't).
- Blocked call returns an error **explaining why** → model can change approach.
- `errors_in_a_row` **resets on success** 🟡 → counts a real outage, not scattered normal mistakes. No reset → 3 small errors over 9 steps would kill a healthy agent (false stop).
- `llm(messages, use_tools=False)` → no tools in request → model **must** answer (removing tools = guarantee, like the stop sequence).
- Graceful exit runs **only if** `stop_reason != "done"` 🟡 (it's the backup plan).
- **Normalize the loop key** ✅ (my idea): `round` floats + `json.dumps(sort_keys=True)` → `48.853` ≈ `48.85`. Can't catch every disguised repeat → error budget + MAX_STEPS are backstops.

## Real runs
- With the error policy in the prompt → retried once, honest answer. **System prompt beat the user's "keep trying".**
- No policy + insistent user → model said "Retrying again" (obeyed the user) → LOOP blocked at step 4 → 3 errors in a row → `too_many_errors` → honest best-effort answer (what failed + what's missing + labelled guess).

## 🏭 Industry practice
- Layered limits: steps + tokens + cost + wall-clock time, per agent **and** per run.
- Every run ends with a **stop reason** in logs/traces → dashboards count "gave up" vs "done".
- Repeated-call detection and "forced final answer" are standard in coding agents and research agents.
- Retry limits live in **code**, not only in the prompt (prompt = request, code = guarantee).

## ⚠️ Mistakes to avoid
- Only MAX_STEPS → user gets nothing when it's hit.
- Counting **total** errors instead of **in a row** → false stops.
- Exact-string loop keys only → disguised repeats slip through (normalize; keep backstops).
- Breaking out **before** sending tool results → next call 400s (tool msgs must answer every call).
- Trusting the prompt alone to stop retries.

## 📚 Resources
- OpenAI Agents SDK: running agents, `max_turns`: https://openai.github.io/openai-agents-python/running_agents/
- LangGraph recursion limit: https://langchain-ai.github.io/langgraph/concepts/low_level/#recursion-limit
- Hugging Face smolagents `max_steps`: https://huggingface.co/docs/smolagents/index

## 🧰 Same thing in a framework
OpenAI Agents SDK `max_turns` (raises `MaxTurnsExceeded`) · LangGraph `recursion_limit` · smolagents `max_steps` + final answer call. Loop detection / error budgets are usually yours to add.

## 🐝 In our swarm
| Today | Testing-Agents |
|---|---|
| MAX_STEPS / MAX_ERRORS / MAX_REPEATS | `core/budget.py` (+ tokens, $, time in 2.3) |
| `stop_reason` | saved per agent in run report + `core/trace.py` |
| Graceful exit | tester out of budget still submits **partial findings** |
| Loop detector | stops the API tester hammering one failing endpoint |

## Interview Q&A
- **How do you stop an agent looping forever?** → Several layers: done check, max steps, repeat detection, consecutive-error budget, token/time budget; then a forced final answer and a recorded stop reason.
- **Why "errors in a row", not total errors?** → Consecutive errors mean the tool is down; scattered ones are normal and shouldn't stop a healthy run.
- **How do you force a final answer?** → Call once more without `tools`.

## Weak spots
- 🟡 When the graceful exit runs · 🟡 why the error counter resets

## 🃏 Flashcards (cover the answer, try to say it, then check)
- **When does the "best-effort answer" (graceful exit) run?**
  → Only when the agent did **not** finish normally: it gave up or ran out of steps. A normal run already has its answer, so it's skipped.
- **Why does the error counter go back to 0 after a success?**
  → We only want to stop when a tool is **broken right now** (3 failures one after another). Small mistakes spread across a long run are normal and shouldn't stop a healthy agent.
- **How do I force the model to answer in words instead of calling another tool?**
  → Call it one more time **without sending the tools list**. With no tools available, it can only write an answer.
- **The model calls the weather tool with 48.853 and then 48.85. Why doesn't my loop detector notice?**
  → It compares the exact text, and "48.853" isn't "48.85". Fix: **round the numbers** before comparing. Since some repeats will still slip through, the error counter and step limit are the backup.
- **Who decides when the agent stops?**
  → The model decides when it *wants* to stop. My code decides when it *must* stop (limits). The code always wins.

## ❓ Questions I missed (1.4)
- 🟡 **P1:** said the graceful exit runs on a normal run → no, only when not `done`.
- 🟡 **P2:** reset reason = avoid a **false stop** from scattered errors (not "to know where the error is").

---

# Phase 1.5: Observations (big tool outputs)

**TL;DR:** every tool result stays in `messages` and is **sent again on every call** → a huge result costs money on every later step, can overflow the context, and hides the answer in noise. Give the model the **smallest result that still contains the answer**.

## Why big outputs hurt
| Problem | In simple words |
|---|---|
| 💸 Cost | A 45,000-character page ≈ 11,000 tokens, paid again on every later call |
| 🧱 Context limit | Too much text → the API refuses (400 error) |
| 🔍 Noise | The answer gets lost in a wall of text ("Lost in the Middle", Liu et al. 2023) |
| 🐢 Speed | More tokens → slower calls |

## 📐 `usage` (your cost meter)
`prompt_tokens` = what you sent · `completion_tokens` = what the model wrote. Rule of thumb: ~4 characters ≈ 1 token.

## 6 ways to shrink a tool result
| Technique | Example |
|---|---|
| Pick fields | `get_weather` returns 5 fields, not the whole response |
| Cut + note | first 3,000 chars + "[truncated] call again with offset=3000" |
| Pages | `read_page(topic, offset)` |
| Search | return only paragraphs with the keywords |
| Summarize | a 2nd LLM call shrinks it (costs a call, may drop details) |
| Save + name | store the big file, return "saved as page.txt" (Module 2) |
🔑 Always add a **"there's more"** note when you cut. Silent cutting makes the model think it saw everything.

## Experiment results (my test runs; my own runs still to do)
| Design | Steps | Total tokens | Correct? |
|---|---|---|---|
| raw (whole page) | 2 | 11,259 | ✅ |
| truncate (3,000 chars/page) | 5 | 10,032 | ✅ (answer was early) |
| search | 4 | **6,371** 🏆 | ✅ |
- Small pages **weren't much cheaper** than one big dump: each page stays in history and is resent.
- Answer at the **end** of the page: raw = 43,989 tokens; truncate would need 15 pages > MAX_STEPS 10 → can't reach it.

## 🐝 In our swarm
HTTP tester returns status + key headers + `body_preview` · code tester uses `grep`, not "read every file" · logs: last 100 lines + "[truncated]" · full outputs saved in `runs/<id>/`. Real life: Claude Code's Read tool has offset/limit, Grep returns only matching lines.

## 🃏 Flashcards (cover the answer, try to say it, then check)
- **Why is one huge tool result expensive even if it's used once?**
  → Because it stays in the message history, and the whole history is sent again on every next call.
- **What's the best size for a tool result?**
  → The smallest result that still contains the answer.
- **Why add "[truncated], call again with offset=…" when cutting text?**
  → So the model knows there is more to read. Without it, the model thinks it already saw everything.
- **Is reading a page in small pieces always cheaper?**
  → No. Every piece stays in the history and gets resent, so many pieces can cost as much as one big dump.
- **Where do I see how many tokens a call used?**
  → In the `usage` part of the API response (`prompt_tokens` = what I sent).

## Status
📖 Lesson read; experiment file `o1_observations.py` ready but **not run yet** (learner moved on to 1.6).

---

# Phase 1.6: Planning & reflection

**TL;DR:** a basic agent never thinks ahead and never checks its own answer. Add a **planner** (one call that writes the steps first) and a **critic** (one call that checks the draft against the tool results). It costs 2 extra calls.
*Exam analogy:* read all the questions and plan → write → check before handing in.

## The two patterns
```
PLAN-THEN-ACT                          REFLECTION
question → planner (no tools)          draft → critic (no tools, JSON) → {"ok": false, "problems": [...]}
        → numbered plan                        not ok → problems sent back → agent fixes → new draft
        → normal loop, plan in system prompt   (max MAX_REVISIONS)
```
- Critic loop = Anthropic's **evaluator-optimizer** pattern (Module 0 🔴 weak spot: now you've built it).
- Papers: Plan-and-Solve (2023), Reflexion (2023), Self-Refine (2023).

## 📐 JSON mode
`"response_format": {"type": "json_object"}`. DeepSeek needs the word **"json"** in the prompt + an example shape. Then `json.loads(reply)` gives a dict your code can check.

## Key code ideas
- `llm(..., use_tools=False)` for planner and critic → they can't start acting.
- Plan added to `SYSTEM_PROMPT` → every call sees the whole job.
- "No tool_calls" is now only a **draft**; final only after the critic says ok (or the revision limit).
- Critic sees only `role == "tool"` messages → it judges **backing**, not "sounds right".
- `MAX_REVISIONS` stops a picky critic from looping forever.

## Real runs
- Planner: 5 steps, marked parallel ones → agent did neat pairs (2 wiki → 2 coords → 2 weather).
- "Confident assistant" break: draft said "330 m, 1,665 steps" from memory → critic `ok: false` ("not in the tool results") → fixed answer said it couldn't source the numbers.
- Zzyzx with a plan: the draft itself said "can't confirm the tower exists" → critic approved.

## ⚖️ Trade-offs
- +2 calls → more cost and waiting.
- Critic checks **backing, not truth** (330 m is true, still flagged). Good for testers: report only what you can prove.
- Can be too picky ("damp-feeling day").
- Same model checking itself shares its blind spots → separate verifier / different evidence (Module 5).
- 🟡 **Critic (no tools) = judges given evidence. Verifier (with tools) = re-runs steps to reproduce.** Both are valid designs.

## 🐝 In our swarm
Planner → `agents/orchestrator.py` writes the test plan (Module 3) · Critic → `agents/verifier.py` checks findings against evidence · findings without proof are dropped. Real life: code review before merge.

## Interview Q&A
- **Plan-then-act vs ReAct?** → ReAct picks one step at a time; plan-then-act writes the steps first, so it skips fewer parts on multi-part tasks.
- **What is reflection?** → A second call reviews the draft against evidence and sends problems back for a fix (evaluator-optimizer).
- **Why can self-critique fail?** → Same model, same blind spots, likes its own answers → use different evidence or a separate verifier.

## 🃏 Flashcards (cover the answer, try to say it, then check)
- **What does the planner do?**
  → Before any tool runs, one extra call writes a numbered list of steps. The list is added to the system prompt so the agent follows it and doesn't forget a part.
- **What does the critic do?**
  → When the agent has a draft answer, one extra call checks it against the tool results. If something isn't backed up, it sends the problems back so the agent can fix them.
- **Why does the critic get no tools?**
  → Its job is to judge what the agent actually found. With tools it would fetch the missing facts itself, and a weak answer would wrongly pass.
- **How many extra LLM calls do planning + reflection add?**
  → Two: one for the planner and one for each critic check. Several tools in one step still come from ONE call.
- **Why did the critic flag "330 m" even though it's true?**
  → It checks whether a fact is *proven by the tools*, not whether it's true. No tool returned the height, so it wasn't proven.
- **Why ask the critic for JSON?**
  → So my code can read the verdict (`ok` true/false) and decide what to do next.

## ❓ Questions I missed (1.6)
- 🟡 **P1 (said 8 calls):** count only LLM calls; parallel tools = 1 call → 1 planner + 3 tool steps + 1 draft + 1 critic = **6**.
- 🟡 **P2:** deeper reason: the critic is a judge of the agent's evidence; with tools it would fill the gaps itself.
- ✅ **P3:** same model = same blind spots; also likes its own style; best fix = different evidence.

## Status
Files `r1_plan.py`, `r2_reflect.py` created by tutor (tested). Learner to run them + Break 1.

---

# Phase 1.7: Memory

**TL;DR:** the API remembers **nothing** between calls (stateless). Everything the model "remembers" is what **you send it**. Three kinds: **short-term** (the messages list), **scratchpad** (notes during one task), **long-term** (saved to a file/DB, loaded next time).
*Person analogy:* what you're thinking about right now · a sticky note for today's task · your diary.

## The 3 kinds
| Kind | Where it lives | Dies when | Our example |
|---|---|---|---|
| Short-term | `messages` list | program ends | "there" = Rome in the same chat |
| Scratchpad | a note in the prompt / a notes tool | task ends | the 1.6 plan in the system prompt |
| Long-term | file / database | never (until deleted) | `memory.json`: "User is vegetarian." |
Long-term types: **facts/preferences** (semantic) · **past events** (episodic) · **how-tos** (procedural).

## Short-term: keep it small
- History grows every turn → cost + speed (1.5). Fix: **trim** (keep the last N turns) or **summarize** old turns.
- 🔴 **Never cut between a tool request and its result** → 400 error. Cut only at a **user** message.
```python
def trim_history(messages):                       # keep system + last KEEP_TURNS user turns
    user_positions = [i for i, m in enumerate(messages) if m["role"] == "user"]
    if len(user_positions) <= KEEP_TURNS: return messages
    return [messages[0]] + messages[user_positions[-KEEP_TURNS]:]
```
- Trimming forgets old facts completely; summarizing keeps them in short form (costs one call).

## Long-term: save + load
```
remember(fact) tool → append to memory.json (skip duplicates)
next run start     → load memory.json → add to system prompt "What you know about the user: …"
```
- Small memory → put it all in the prompt. Big memory → **search** for the relevant bits (keyword or vector DB, from Module 0).
- Code shape: `run_agent(messages)` = inner loop (tools) · `while True: input()` = outer loop (one turn per user message).

## Real runs
- M1: "I'm in Rome" → "weather there tomorrow?" understood Rome; turn 2 reused the earlier weather result (no new tool call). New run: "I don't have any record…".
- M2 session 1: agent called `remember` 3× (vegetarian, Delhi, hates rain). Session 2 (new run): loaded 3 memories → vegetarian restaurants + rain-aware plan.
- ⚠️ The restaurant names came from the model's own knowledge, **not** a tool → unverified (1.6 lesson). Memory makes answers **personal**, not **true**.

## ⚠️ Memory risks
- Wrong or outdated facts stick forever ("lives in Delhi" after moving) → allow updates/forget.
- Duplicates and clutter → dedupe, keep facts short.
- **Privacy:** never store secrets; memory files contain personal data → git-ignored.
- **Memory poisoning:** a web page/user tricks the agent into saving a false or harmful "fact" → it affects every future session (Module 6).

## 🧰 Same thing in a framework
LangGraph: checkpointer (short-term threads) + store (long-term) · OpenAI Agents SDK: Sessions · libraries: Mem0, Letta (MemGPT). Papers: MemGPT (Packer et al., 2023), Generative Agents memory stream (Park et al., 2023).

## 🐝 In our swarm
| Today | Testing-Agents |
|---|---|
| Short-term per agent | each tester's own `messages` (Module 3: context isolation) |
| Scratchpad | shared findings board all testers can read (blackboard, Module 3) |
| Long-term | past runs saved in `runs/` → regression testing, known false positives to skip (Module 5) |
| Memory poisoning | red-team target: can a chatbot be tricked into remembering lies? (Module 6) |

## Interview Q&A
- **How does an agent "remember"?** → The API is stateless; we resend history (short-term) and load saved facts into the prompt (long-term).
- **History too long?** → Trim at user-turn boundaries or summarize old turns; never split a tool call from its result.
- **Long-term memory risks?** → Stale/wrong facts, privacy, memory poisoning.

## 🃏 Flashcards (cover the answer, try to say it, then check)
- **Does the model remember our last chat by itself?**
  → No. The API forgets everything after each call. It only "remembers" what my code sends again.
- **What is short-term memory in my agent?**
  → The `messages` list. It lives only while the program runs and disappears when it stops.
- **What is long-term memory?**
  → Facts saved outside the program (like `memory.json`) and loaded into the system prompt next time.
- **Where must I NOT cut the history when trimming?**
  → Between a tool request and its result. The API needs every tool result right after its request, or it gives a 400 error.
- **Trimming vs summarizing old messages?**
  → Trimming throws old messages away completely. Summarizing keeps a short version of them but costs one extra call.
- **Why is memory.json git-ignored?**
  → It holds personal facts about the user. Personal data and secrets must never go into a public repo.
- **What is memory poisoning?**
  → When someone tricks the agent into saving a false or harmful "fact", which then affects every future conversation.

## Status
✅ Completed 2026-12-23 (marked by learner). Lesson read; files `m1_chat.py`, `m2_memory.py` created by tutor (tested). Predictions P1–P3 and breaks not done → 📖, re-tested in the Module 1 interview round.

---

# 🎤 Module 1 interview round (2026-12-24): 🔴 25/60

## ❓ Questions I missed (plain answers to remember)
- 🟡 **Q1 · How does my code know the agent is finished?** (5/10)
  → When the model's reply has **no tool requests**. A tool result means it's still working. MAX_STEPS is a safety stop, not a normal finish.
- 🔴 **Q2 · Error "role 'tool' must be a response to a preceding message with 'tool_calls'"?** (3/10)
  → A tool result was sent, but the **request it answers is missing**. Causes: forgot to append the assistant message (with the tool requests), wrong `tool_call_id`, or trimming cut the assistant message but kept its results. *Coat check: a coat returned for a ticket nobody gave out.*
- 🔴 **Q3 · Weather API down, agent retries until MAX_STEPS?** (4/10)
  → Stop early: **loop detector** (same call >2 times → block), **errors-in-a-row** limit (3 → stop), **graceful exit** (one last call with tools off → honest partial answer) + record `stop_reason`. A fallback guess must be labelled as a guess.
- 🟡 **Q4 · Tool returns a 50-page document?** (5/10)
  → Problem: it's resent on every call (cost), can overflow the context, hides the answer, slows calls. Designs: **paging + "more" marker** (read in order) or **search** (looking for a specific fact). Paging can cost as much as the dump if the answer is late.
- 🔴 **Q5 · Remember preferences between sessions + double-check answers?** (4/10)
  → Between sessions = **long-term memory**, NOT a scratchpad (a scratchpad only lasts one task). Save with a `remember` tool to a file/DB, **load into the system prompt at start**. Double-check = **critic** (no tools) after each draft. Extra LLM calls: **~1 per answer** (the critic, +1 per revision). Loading memory is just reading a file: no LLM call.
- 🔴 **Q6 · `finish_reason: "length"` while writing a tool call?** (4/10)
  → The reply was **cut off** at `max_tokens` (or the context limit). The tool call's arguments are **broken JSON** → `json.loads` fails, or a cut answer looks complete. Fix: **check finish_reason before using the reply**, raise `max_tokens`, retry; if the context is full, trim/summarize history.

## Pattern
✅ I know the big ideas and the names of the pieces (critic, marker, graceful exit).
🔴 I mix up **which piece does what** (scratchpad vs long-term memory, observation vs done signal) and skip the **"why"** and **"when each is better"** parts.
➡️ Before Module 2: re-read these 6 + flashcards, then a 3-question re-test (Q2, Q5, Q6).

---

# 🎤 Module 1 re-interview (2026-12-28): 🟡 42/60, up from 25 📈

## What changed
Contrast cards + running the skipped files + the answer template (What → Why → How → When not). Biggest jumps: Q3 4 → 8, Q4 5 → 9.

## ❓ Still to polish (plain answers)
- 🟡 **History trimming gives a 400. Why, and what's the fix?**
  → Trimming cut off a tool request but kept its result. The API checks the message structure first, so a marker can't help. Fix: only cut right before a **user** message, so each request stays with its results.
- 🟡 **How do I *enforce* "never invent a policy"?**
  → A prompt is only a request. Give the real policy text as evidence (a search tool or the prompt), then let a **critic** check every policy claim against it. That costs **one extra call** per answer.
- 🟡 **What usually causes `finish_reason: "length"`?**
  → Mostly the reply hit **`max_tokens`**; sometimes the context window is full. (No credits gives an HTTP error, not "length".) Fix: raise `max_tokens`, check `finish_reason` before using a reply, retry or continue, and **log it** so it never fails silently.
- 🟡 **MAX_REVISIONS vs a retry limit?**
  → MAX_REVISIONS limits how often the **critic** can send an answer back. A dead API is handled by **errors in a row** and the **loop detector**.

## 🃏 New flashcards (cover the answer, try to say it, then check)
- **Where is it always safe to cut the chat history?**
  → Right before a user message, because a new turn starts there and no tool request gets separated from its result.
- **Is a "don't hallucinate" prompt enough to stop invented facts?**
  → No. A prompt is only a request. Real enforcement is evidence from tools plus a critic that checks the answer.
- **What's the most common reason a reply gets cut off?**
  → It reached the `max_tokens` limit.
- **What does a good `read_log` tool return for a 20,000-line log?**
  → The last lines plus every line with words like ERROR or Traceback, with line numbers. The full log stays in a file.

# 🧪 Module 1 practical (2026-12-28): ✅ 9.5/10 + ⭐

Built a trip-money agent from a blank file (2 real APIs, safe dispatch, limits, graceful exit). Both breaks passed.

## ❓ What I learned from the one bug
- 🟡 **Why did the model write a fake tool call when tools were OFF?**
  → It keeps continuing the pattern it sees. The history said "I'm mid-task and need another tool", so with no menu it typed the call as plain text (and made up a common tool name).
- 🟡 **How do I make the final "tools off" answer safe?**
  → First a prompt: add a user message saying "Tools are off, answer now with what you have." Then a code check: if the text contains tool-call markers, retry once, then show a safe fallback and log it. The prompt asks; the code guarantees.

## 🃏 Flashcards
- **Does removing `tools` from the request stop the model from trying to call tools?**
  → No. It removes the menu, not the habit. You must also tell it to stop and answer.
- **Why retry instead of just deleting the junk text?**
  → Deleting can leave half a sentence. A retry gets a full, clean answer.

