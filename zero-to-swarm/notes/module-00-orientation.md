# Module 0: Orientation & Setup · Quick Notes

> 🔴 = weak (revise first) · 🟡 = okay, needs polish · 🐝 = where it's used in our swarm

| Phase | Status |
|---|---|
| [0.1 Big picture](#phase-01-big-picture) | 🟡 |
| [0.2 Environment (uv)](#phase-02-environment-uv) | 🟡 |
| [0.3 First calls](#phase-03-first-calls) | 📖 learned from solutions |

---

# Phase 0.1: Big picture

## Chatbot vs. Workflow vs. Agent
**Key question: who decides the next step?**

| Type | Decides | Analogy |
|---|---|---|
| Chatbot | You | Help desk: ask → answer |
| Workflow | **Code**, written in advance | Assembly line |
| Agent | **LLM**, at runtime | Intern with a toolbox |

```
WORKFLOW: In ─▶ [step 1] ─▶ [step 2] ─▶ [step 3] ─▶ Out   (fixed path)
AGENT:    Goal ─▶ [think] ─▶ [use tool] ─▶ [see result] ─┐
                    ▲─────────────────────────────────────┘ until done
```

## When NOT to use an agent 🟡
Use a **workflow** when the steps are known. It's:
- cheaper and faster
- predictable (same input → same path)
- easier to test and debug

Agents' **errors add up** with every step.
**Rule:** start simple. Add an agent only when needed.

## Agent components 🔴
**Agent = Brain + P-M-T**

![Agent overview](https://lilianweng.github.io/posts/2023-06-23-agent/agent-overview.png)
*Image: Lilian Weng*

| Part | Meaning |
|---|---|
| 🧠 Brain | The LLM |
| 📋 **P**lanning | Break the task into steps + reflect on mistakes |
| 💾 **M**emory | Short-term (context window) + long-term (vector DB, files) |
| 🔧 **T**ools | APIs, code, search |

⚠️ NOT "orchestrator / evaluator". That's a **system** of agents, not one agent.

## Memory + vector search 🟡
| Memory | In an agent |
|---|---|
| Short-term | Context window (limited, old messages get dropped or summarized) |
| Long-term | External store: vector DB, files, SQL |

**ANN search.** *Analogy: a library.* Checking every book = exact but slow. Checking only the nearest shelves = fast, but might miss one.
- Trade-off: **speed vs. accuracy (recall)**
- Knobs: `nprobe` (FAISS), `efSearch` (HNSW)

**Terms 🟡**
- FAISS = **library** · HNSW = **algorithm** · Pinecone / Qdrant / Chroma / pgvector = **databases**
- MIPS = Maximum Inner Product **Search**

## Anthropic patterns 🔴
| Pattern | One line | Example |
|---|---|---|
| Prompt chaining | Fixed steps in a row | Outline → write → check |
| **Routing** | Pick 1 path from a **fixed menu** | Support tickets → billing / tech / refund |
| Parallelization | Run parts at the same time | Security + speed + style checks |
| **Orchestrator-workers** | Manager **creates the plan at runtime** | Coding agent deciding which files to change |
| Evaluator-optimizer | One makes, one checks, repeat | Verifier rejecting false bugs |

**Routing vs. orchestrator:** routing = choose from a menu · orchestrator = writes the menu on the fly.

## Harness 🟡
**Analogy:** the agent is a strong horse; the harness keeps it on the road.

**What goes wrong without one: L-C-D-V-O**
| | Problem | Fix |
|---|---|---|
| L | Infinite **L**oops | Max steps |
| C | **C**ost explosion | Budget |
| D | **D**angerous actions | Sandbox, allowlist |
| V | No **V**isibility | Tracing |
| O | Messy **O**utput | Structured output |

💡 Cost grows **faster** than steps: each step resends the whole history.

## Swarm 🟡
| ✅ Good | ❌ Bad |
|---|---|
| Specialists | ~N× cost |
| Clean context each | Duplicate findings |
| Parallel = fast | Needs coordination |
| More angles | More false alarms → need a verifier |

## 🐝 In our swarm
```
WORKFLOW (code):  [Plan] ─▶ [Test in parallel] ─▶ [Verify] ─▶ [Report]
AGENTS (LLM):    orchestrator   tester agents       verifier
```
- Routing → orchestrator picks testers by target type
- Parallelization → testers run together (`harness/runner.py`)
- Evaluator → `agents/verifier.py` drops false bugs
- L-C-D-V-O → `budget.py` · `sandbox.py` · `trace.py` · `report/models.py`

## ❓ Questions I missed (0.1)
- **Agent components?** → LLM brain + Planning + Memory + Tools.
- **Why not always agents?** → Workflows are cheaper, faster, predictable, easier to debug; agent errors add up.
- **10k tickets into 5 categories?** → Workflow + **routing**, with a cheap model.
- **Code-review system?** → Parallel reviewers → **aggregator** (merge, dedup) → **evaluator** (drop false alarms) → PR comments.
- **$2,000 overnight bill?** → Endless loop or retries. Fix: max steps, cost cap, timeouts, alerts, tracing.

---

# Phase 0.2: Environment (uv)

## Files 🔴
```
.python-version  🐍 Python version (3.12)        → commit
pyproject.toml   🛒 shopping list                 → commit
uv.lock          🧾 receipt                       → commit
.venv/           🧰 installed toolbox             → NEVER commit
.env             🔐 secrets                       → NEVER commit
.env.example     📋 list of needed secrets, empty → commit
```

**Shopping list vs. receipt 🔴**
| `pyproject.toml` | `uv.lock` |
|---|---|
| Only the libs **you** chose | **All** libs, incl. their deps (transitive) |
| Ranges: `httpx>=0.27` | Exact: `httpx==0.28.1` |
| Your intent | Reproducible install |

**Delete `.venv`?** Safe. It's rebuilt from the lock in milliseconds.
**Delete `uv.lock`?** Not safe. The next install may pick newer versions.

## uv commands
| Command | Does |
|---|---|
| `uv python pin 3.12` | Set the Python version |
| `uv sync` | Build `.venv` from the lockfile |
| `uv add x` / `uv add --dev x` | Add a library / a dev-only library |
| `uv run python x.py` | Run inside `.venv` (no activate needed) |

## Which Python? 🟡
- `python3` → system 3.9 → no httpx
- `uv run python` → `.venv` 3.12 → has httpx
- **Libraries belong to one Python.**

**`ModuleNotFoundError` fixes:**
1. IDE uses the wrong Python (**most common**) → *Select Interpreter* → `.venv`
2. Check with `which python` / `sys.executable`
3. Install with `uv add` (or `python -m pip`)

## Secrets
- **Rule:** secrets in the **environment**, never in **code**.
- `load_dotenv()` → `os.getenv("KEY")`
- Mask when printing: `sk-a…f9z2`
- Exit code: `0` = ok, `1` = failed

**Production 🔴:** no `.env`. Secrets are **injected at runtime** from a **secret manager** (AWS, GCP, Azure, Vault) or **CI secrets**. Same `os.getenv` code.
*Analogy:* the hotel gives you a key card at check-in. You don't carry it in your suitcase.

**Leaked key playbook 🟡**
1. **Revoke** immediately
2. Check usage logs
3. New key
4. Clean history (`git filter-repo`), but it's already leaked
5. Prevent: secret scanning, push protection, pre-commit hooks

⚠️ Adding `.env` to `.gitignore` **later** does NOT remove it from history.

## Agent secrets 🔴
**Rule:** the LLM never sees the secret. The **tool** adds it.
**Analogy:** a bank teller. You say "send $50 to Bob", and the **teller** uses the vault key. You never hold the key.

**Why it's risky in agents:** traces log everything · prompts can leak · prompt injection can make the agent send secrets away · tools (shell) can find secrets · more agents = more copies
```
❌ prompt: "use token sk-abc"
✅ LLM: send_request(GET, /orders) → tool adds the token
```

## 🐝 In our swarm
- `uv.lock` → re-run a found bug next month with identical libraries
- `.env` → LLM keys + **target login tokens**
- `mask()` → redaction in `core/trace.py`
- Tool adds the auth header → `tools/http_tools.py`; the LLM never sees the token
- Exit code ≠ 0 when bugs are found → can block a deploy in CI
- Python 3.12 → `asyncio.TaskGroup` for parallel agents (Module 4)

## ❓ Questions I missed (0.2)
- **pyproject vs. lockfile?** → Direct libs with ranges vs. all libs at exact versions. Commit both, never `.venv`.
- **Secrets in production?** → Injected at runtime from secret managers or CI secrets; least privilege; rotate.
- **Why are agent secrets harder?** → Traces, LLM context, prompt injection, tools, scale. Keep secrets out of the LLM; the tool injects them.
- **Leaked key?** → Revoke first, check logs, new key, clean history, add scanning.
- **`ModuleNotFoundError`?** → Wrong interpreter (usually the IDE). Check `sys.executable`.
- **Routing vs. orchestrator (asked twice)?** → Menu vs. plan made on the fly. Tickets vs. coding agent.

---

# Phase 0.3: First calls

## 📐 The API contract
Every API publishes a **contract** = its API reference docs.
DeepSeek is **OpenAI-compatible** → learn the format once, use it everywhere (OpenAI, Groq, Ollama…).
*Analogy:* a government form. Right boxes, right shape → processed. Wrong → **400 Bad Request**.

**Reading API docs:** API Reference → endpoint → request body → response → run their example first.

## Request
```
POST {base_url}/chat/completions
Authorization: Bearer <KEY>      ← key in the HEADER, never in messages
```
```json
{"model": "deepseek-chat", "messages": [...], "tools": [...], "temperature": 0.2, "max_tokens": 500}
```
`model` + `messages` are required. The rest are optional.

## Messages: 4 roles
| Role | Written by | Extra |
|---|---|---|
| `system` | You: rules | — |
| `user` | You: task | — |
| `assistant` | Model (copy it back into history) | may have `tool_calls` |
| `tool` | Your code: result | `tool_call_id` |

## Tool schema (JSON Schema)
```json
{"type": "function", "function": {
  "name": "http_get",
  "description": "WHEN to use it",
  "parameters": {"type": "object",
    "properties": {"url": {"type": "string", "description": "..."}},
    "required": ["url"]}}}
```
- Types: `string` `integer` `number` `boolean` `array` `object`
- `enum` = allowed values · `required` = must be given
- **The description is all the model knows** → a bad description means wrong or no tool use

## Response
```
data["choices"][0]["message"]        → reply (content or tool_calls)
data["choices"][0]["finish_reason"]  → why it stopped
data["usage"]                        → prompt / completion / total tokens
```
| `finish_reason` | Meaning |
|---|---|
| `stop` | Done |
| `tool_calls` | Run a tool |
| `length` | Cut off at `max_tokens` → don't trust the output |
| `content_filter` | Blocked |

## Stateless 🔴
The API remembers **nothing** → send the **full history every call**.
*Analogy:* a call center where a new person answers every time; you re-send the whole case file.
→ Each call costs more than the last → trim or summarize long histories.

## Why 4 pieces? 🍽️ Restaurant
**Key fact:** the LLM is on DeepSeek's computer; it **can't see your Python code**. Only JSON travels.

| Piece | Restaurant | Why it must exist |
|---|---|---|
| `http_get()` functions | 👨‍🍳 Chefs | Someone must **do** the work; the LLM can't run code |
| `TOOLS` (list of dicts) | 📜 Menu | The LLM can't see the kitchen, only a **JSON description**. List = many dishes, dict = one dish's details |
| `TOOL_FUNCTIONS` (dict) | 🧾 Waiter's order book | The LLM replies with a **name (text)**; we need text → real function |
| `messages` (list) | 📓 Order history | API is stateless; hand over the full history every visit |

**Code analogy (REST API):** LLM = API client · functions = route handlers · `TOOLS` = Swagger/OpenAPI docs · `TOOL_FUNCTIONS` = router · `messages` = full log resent because there's no session.
```
input()  →  "http_get"  →  TOOL_FUNCTIONS["http_get"]  →  http_get(url)  →  result
  LLM    →  "http_get"  →  TOOL_FUNCTIONS["http_get"]  →  http_get(url)  →  result
```
The LLM's choice is **just a string**, like `input()`. The router turns it into a real function call.
**Interview line:** "The LLM requests a tool by name; my code looks it up in the router, runs it on my machine, and sends the result back in messages."

**One name links all three:** `def http_get` = `"name": "http_get"` = `{"http_get": http_get}`. A mismatch → `KeyError`.
🐝 Capstone: a `@tool` decorator writes the menu + order book automatically from the function.

## Tool call = 2 HTTP calls
```
CALL 1: [question + tools] ─▶ LLM ─▶ tool_calls (finish_reason = tool_calls)
YOU:    run the function, add {role: tool, tool_call_id, content: json.dumps(result)}
CALL 2: [full history]     ─▶ LLM ─▶ final answer (finish_reason = stop)
```
- **The LLM never runs tools.** It only requests. Your code is the hands.
- Several independent tasks → **parallel tool calls** in one response.
- `arguments` = **JSON string** → `json.loads()`; may be broken.
- Tool errors → return an error dict (an observation), don't crash.

**400 rules:**
- Every `tool_call_id` needs a matching `tool` message
- Tool messages go right after the assistant message that asked for them
- `content` must be a string

**Adding a tool = 3 steps:** function → schema → register in `TOOL_FUNCTIONS`. The loop doesn't change.

## 🐝 In our swarm
| Today | Testing-Agents |
|---|---|
| `chat()` | `llm/openai_compat.py` |
| `http_get` / `http_post` | `tools/http_tools.py` → `send_request()` |
| Hand-written schema | `core/tools.py` auto-generates it from Python functions |
| `TOOL_FUNCTIONS` | Tool registry + dispatcher |
| `messages` | Agent's short-term memory |
| Call → tool → call, repeated | **The agent loop** (Module 1) |
| `finish_reason` | The loop's continue / stop signal |
| `usage` | `core/budget.py` |

## ❓ Questions (learned from solutions; re-test in Module 1)
- **Stateless?** → No memory; full history every call; cost grows each step.
- **Tool use at HTTP level?** → Call 1 returns tool_calls → my code runs it → tool message with tool_call_id → Call 2 answer.
- **400 after a tool request?** → Missing or mismatched tool result for a tool_call_id (or bad order, or non-string content).
- **Model guesses instead of using the tool?** → Clear name + description, "never guess" system prompt, force with `tool_choice`.
- **`finish_reason: length`?** → Cut off at max_tokens; don't trust it; retry with a higher limit; log it.
