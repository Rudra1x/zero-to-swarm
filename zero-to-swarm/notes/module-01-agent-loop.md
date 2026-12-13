# Module 1: The Agent Loop · Quick Notes

> 🔴 = weak (revise first) · 🟡 = okay, needs polish · 🐝 = where it's used in our swarm

| Phase | Status |
|---|---|
| [1.1 What is an agent](#phase-11-what-is-an-agent) | 🟡 |
| 1.2 ReAct | ⏳ |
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
