# Module 0: Orientation & Setup · Revision Notes

> Revision + interview-prep notes. One section per phase.
> Every phase ends with **🐝 In our swarm**: where the theory shows up in the Testing-Agents capstone.

| Phase | Status |
|---|---|
| [0.1 Big picture](#phase-01--big-picture) | 🟡 done |
| [0.2 Environment (uv)](#phase-02--environment-setup-uv) | 🟡 done |
| 0.3 First calls | ⏳ |

---

# Phase 0.1: Big picture

## ⚡ TL;DR
1. **Chatbot** answers once. **Workflow** = code decides the steps. **Agent** = the LLM decides the next step **at runtime**, in a loop.
2. **Agent = LLM brain + Planning + Memory + Tool use** (Brain + P-M-T).
3. **Harness** = everything around the agent that makes it safe, observable and controllable.
4. **Swarm** = many specialist agents in parallel, results merged and verified.
5. Real systems **mix**: a fixed workflow pipeline outside, agents inside each step.

---

## 1. Chatbot vs. Workflow vs. Agent

| | Who decides the next step? | Analogy |
|---|---|---|
| **Chatbot** | You | Help-desk person: ask → answer |
| **Workflow** | The programmer, in code, ahead of time | Assembly line |
| **Agent** | The LLM, at runtime | Intern with a toolbox |

```
 CHATBOT:   You ──question──▶ [LLM] ──answer──▶ You

 WORKFLOW:  Input ─▶ [LLM step 1] ─▶ [LLM step 2] ─▶ [code step 3] ─▶ Done
                       (fixed)         (fixed)          (fixed)

 AGENT:           ┌──────────────────────────────────────┐
                  ▼                                      │
          Goal ─▶ [LLM thinks] ─▶ picks tool ─▶ [tool runs] ─▶ result
                  │
                  └─▶ "done" ─▶ Final answer
```

| | Workflow | Agent |
|---|---|---|
| Predictable / debuggable | ✅ | ❌ |
| Handles surprises | ❌ | ✅ |
| Cost & latency | ✅ low | ❌ high (many calls) |
| Errors | contained | **compound** across steps |
| Use when | steps are well-defined | open-ended problems |

> 🔑 **Interview line:** "In a workflow, code decides the sequence of steps ahead of time; in an agent, the LLM decides the next step at runtime based on what it observes."
> 🔑 **Rule:** start with the simplest thing that works; add agency only when the task needs flexible decisions.

---

## 2. Components of an autonomous agent (Lilian Weng)

![Agent overview: Planning, Memory, Tools around an LLM](https://lilianweng.github.io/posts/2023-06-23-agent/agent-overview.png)
*Image: Lilian Weng, "LLM Powered Autonomous Agents" (2023)*

```
            ┌─────────── LLM (brain) ───────────┐
            │                                   │
       PLANNING            MEMORY            TOOL USE
   decompose, reflect   short + long term   APIs, code, search
```

| Component | What it means |
|---|---|
| **Planning** | **Task decomposition** (break into subtasks: chain-of-thought, tree-of-thoughts) + **self-reflection** (learn from mistakes: ReAct, Reflexion) |
| **Memory** | **Short-term** = context window · **Long-term** = external store (vector DB, files, SQL) |
| **Tool use** | Calling external APIs, code, search to act on the world |

⚠️ **Common mistake:** describing a *system* (orchestrator, testers, verifier) when asked for the components of *an agent*.

### ReAct (preview for Module 1)
![ReAct: Thought → Action → Observation](https://lilianweng.github.io/posts/2023-06-23-agent/react.png)
*Image: Lilian Weng (from the ReAct paper, Yao et al. 2022)*

---

## 3. Memory types & vector search

![Memory types mapped to agents](https://lilianweng.github.io/posts/2023-06-23-agent/memory.png)
*Image: Lilian Weng, "LLM Powered Autonomous Agents" (2023)*

| Human memory | In an LLM agent |
|---|---|
| Sensory memory | Embeddings of raw input (text, images) |
| Short-term memory | The **context window** (limited; old turns get summarized or dropped) |
| Long-term memory | **External store** queried at runtime (vector DB, files, SQL, summaries) |

**How long-term vector memory works:**
```
 WRITE: text ─▶ embedding model ─▶ vector ─▶ store in vector DB
 READ:  query ─▶ embedding ─▶ nearest-neighbor search ─▶ top-k texts ─▶ put into context
```

### Exact search vs. ANN (Approximate Nearest Neighbor)
```
 Exact:  query ──compare──▶ ALL vectors          → 100% correct, slow at scale
 ANN:    query ──▶ index ──▶ check a small part   → ~95–99% correct, much faster
```
- Library analogy: check every book vs. only the few nearest sections.
- **Knob:** search more → higher recall, slower. Search less → faster, may miss.
  - FAISS IVF: `nprobe` (clusters searched) · HNSW: `efSearch`
- **Metric:** recall@k (of the true top-k, how many did we find?)
- **MIPS** = Maximum Inner Product **Search**.

| Term | What it actually is |
|---|---|
| **FAISS** | A **library** (Meta) for similarity search |
| **HNSW** | An **index algorithm** (graph-based ANN) |
| **ScaNN, Annoy** | ANN libraries |
| **Pinecone, Weaviate, Qdrant, Chroma, pgvector** | **Vector databases** |

> 🔑 **Interview line:** "ANN trades a small loss in recall for a large gain in latency by searching only part of the index, tuned with parameters like `nprobe` or `efSearch`."

---

## 4. Anthropic's patterns (Building Effective Agents)

**Building block: augmented LLM** = LLM + retrieval + tools + memory.

| Pattern | Idea | Example |
|---|---|---|
| **Prompt chaining** | Fixed sequence; each step uses the previous output | Write outline → check → write doc |
| **Routing** | Classify input → send to a specialized handler | Support ticket triage |
| **Parallelization** | Run in parallel: **sectioning** (different subtasks) or **voting** (same task, many tries) | Security + perf + style checks at once |
| **Orchestrator-workers** | Central LLM decides the subtasks **at runtime**, delegates, merges | Coding agent changing unknown files |
| **Evaluator-optimizer** | One LLM generates, another evaluates and gives feedback, loop | Translation refinement, verifying findings |
| **Agent** | LLM in a loop with tools, decides its own path | Open-ended problem solving |

```
 PROMPT CHAINING:   In ─▶ [LLM 1] ─▶ gate ─▶ [LLM 2] ─▶ [LLM 3] ─▶ Out

 ROUTING:           In ─▶ [Router LLM] ─┬─▶ [Handler A]
                                         ├─▶ [Handler B] ─▶ Out
                                         └─▶ [Handler C]

 PARALLELIZATION:   In ─┬─▶ [LLM 1] ─┐
                        ├─▶ [LLM 2] ─┼─▶ [Aggregator] ─▶ Out
                        └─▶ [LLM 3] ─┘

 ORCHESTRATOR-      In ─▶ [Orchestrator] ─┬─▶ [Worker ?] ─┐
 WORKERS:                (decides tasks   ├─▶ [Worker ?] ─┼─▶ [Synthesizer] ─▶ Out
                          at runtime)     └─▶ [Worker ?] ─┘

 EVALUATOR-         In ─▶ [Generator] ──solution──▶ [Evaluator] ─▶ accepted ─▶ Out
 OPTIMIZER:                   ▲                          │
                              └──────feedback────────────┘
```

**Parallelization vs. orchestrator-workers:** subtasks **fixed in advance** → parallelization. Subtasks **decided at runtime** → orchestrator-workers.

---

## 5. Harness

An agent without a harness is a strong horse with no harness.

```
 ┌──────────────────────── HARNESS ────────────────────────┐
 │  ⏱️ Budgets   🧰 Tools   🔒 Sandbox   📜 Tracing   🔁 Retries │
 │              ┌──────────────────────┐                    │
 │              │   AGENT (LLM + loop) │                    │
 │              └──────────────────────┘                    │
 │  📦 Structured output                                    │
 └──────────────────────────────────────────────────────────┘
```

**What goes wrong without one: L-C-D-V-O**
| | Problem | Fix |
|---|---|---|
| **L** | Infinite **L**oops | Max steps |
| **C** | **C**ost explosion | Token/cost budget |
| **D** | **D**angerous actions | Sandbox, allowlists |
| **V** | No **V**isibility | Tracing, logs |
| **O** | Messy **O**utput | Structured output |

💡 **Cost grows faster than steps**: each loop step resends the whole history, so step 50 pays for 49 previous steps.

> 🔑 **Model = brain. Agent = brain + loop + tools. Harness = everything that makes the agent safe, observable and useful.**

---

## 6. Swarm

```
                    ┌──────────────────┐
                    │   ORCHESTRATOR   │
                    └────────┬─────────┘
            ┌────────────────┼────────────────┐   ◀── FAN-OUT
       [API agent]    [Security agent]   [UI agent]
            └────────────────┼────────────────┘   ◀── FAN-IN
                    ┌──────────────────┐
                    │     VERIFIER     │
                    └────────┬─────────┘
                          📄 Report
```

| ✅ Why it finds more | ❌ Downsides |
|---|---|
| Specialization (focused prompts and tools) | ~N× cost |
| Clean, isolated context per agent | Duplicate findings → dedup |
| Parallel → faster | Coordination overhead |
| Diversity of approaches | More false positives → verifier |

---

## 🐝 In our swarm (Testing-Agents capstone)

| Concept | Where it lives in Testing-Agents |
|---|---|
| **Workflow** (outer pipeline) | `harness/runner.py`: always Plan → Test → Verify → Report |
| **Agent** | Each tester in `agents/` (e.g. `api_tester.py`) decides which requests to send |
| **Planning** | `agents/orchestrator.py` decomposes "test this app" into tasks per tester |
| **Short-term memory** | Each agent's message list in `core/agent.py` |
| **Long-term memory** | Run folder `runs/<id>/`: findings and traces saved between steps |
| **Tool use** | `tools/http_tools.py`, `browser_tools.py`, `code_tools.py`, `llm_target_tools.py` |
| **Routing** | The orchestrator picks testers by target type (API → API + security testers) |
| **Parallelization** | Testers run at once in `harness/runner.py` (asyncio) |
| **Orchestrator-workers** | Orchestrator → specialist testers → merged findings |
| **Evaluator-optimizer** | `agents/verifier.py` reproduces each finding and drops false positives |
| **Harness (L-C-D-V-O)** | `core/budget.py` (L, C), `harness/sandbox.py` (D), `core/trace.py` (V), `report/models.py` (O) |

```
 WORKFLOW (fixed by code):  [Plan] ──▶ [Test in parallel] ──▶ [Verify] ──▶ [Report]
                              │              │                   │
 AGENTS (LLM decides):     orchestrator   tester agents      verifier agent
```

**Real-life example:** you point Testing-Agents at an e-commerce API. The orchestrator plans API + security testing. Both testers run in parallel: the API tester finds `POST /cart` returns 500 on a negative quantity; the security tester finds `/orders/123` is readable by another user (IDOR). Both report the IDOR → deduplicated. The verifier replays each request to confirm → final report with 2 verified bugs.

---

## 🏭 Industry practice
- Most production "AI features" are **workflows**, not agents: cheaper and more reliable.
- Coding agents and deep-research tools use **orchestrator-workers** + strong **harnesses**.
- Teams start simple, measure, and only then add agency.

## ⚠️ Common mistakes
- Confusing *agent components* with *multi-agent architecture*.
- Saying "orchestrator" when the answer is **routing** (fixed categories).
- Calling FAISS or HNSW a "database".
- Naming only cost when asked why not to use agents (forgetting predictability, debuggability, compounding errors).

## 📚 Resources completed
- ✅ Anthropic: *Building Effective Agents* · https://www.anthropic.com/engineering/building-effective-agents
- ✅ Lilian Weng: *LLM Powered Autonomous Agents* · https://lilianweng.github.io/posts/2023-06-23-agent/

## 🎤 Interview Q&A

**Q: What are the main components of an LLM-based autonomous agent?**
An LLM as the brain plus **Planning** (task decomposition, self-reflection), **Memory** (short-term context window, long-term external store) and **Tool use** (APIs, code, search), running in a think → act → observe loop.

**Q: When would you NOT use an agent?**
When the steps are well-defined. Workflows are cheaper, faster, predictable, and easier to test, debug and audit; agents' errors compound across steps. Start simple and add agency only when needed.

**Q: 10k support tickets/day into 5 categories: agent or workflow?**
A workflow with the **routing** pattern: one cheap LLM call classifies each ticket, code routes it. An agent adds cost and unpredictability with no benefit.

**Q: Design an automated code-review system (security, performance, style).**
**Parallelization (sectioning):** PR triggers 3 reviewers in parallel → **aggregator** merges and deduplicates → **evaluator** filters false positives and ranks → PR comments. Use orchestrator-workers instead if the system must decide which files or checks to run.

**Q: Short- vs. long-term memory in agents?**
Short-term = the context window (limited, so summarize or drop old turns). Long-term = an external store, typically a vector DB (Pinecone, Qdrant, pgvector…) queried by embedding similarity using ANN indexes like HNSW, often via libraries like FAISS. Also files, SQL, summaries.

**Q: An agent ran overnight and cost $2,000. Why, and how to prevent it?**
Likely an infinite/long loop or a retry storm, made worse because each step resends the full history. Prevent with max steps, a hard token/cost budget, timeouts, spend alerts and provider limits, tracing to diagnose; caching and cheaper models to reduce cost.

**Q: Workflow vs. agent in one sentence?**
In a workflow, code decides the steps ahead of time; in an agent, the LLM decides the next step at runtime.

**Q: What is ANN and what's its trade-off?**
Approximate nearest-neighbor search checks only part of an index for speed, trading a small loss in recall for much lower latency; tuned with `nprobe`/`efSearch`, measured with recall@k.

## 🔁 My weak spots (from PROGRESS.md)
- 🔴 Agent components = Brain + P-M-T
- Routing vs. orchestrator
- L-C-D-V-O (full list)
- Swarm downsides
- Precise terms (FAISS / HNSW / vector DBs / MIPS)

---

# Phase 0.2: Environment setup (uv)

## ⚡ TL;DR
1. **Virtual env** = each project's private toolbox → no version conflicts, reproducible, disposable.
2. **uv** = one fast tool for Python versions + venvs + dependencies + lockfile.
3. **`pyproject.toml`** = shopping list (direct deps, ranges). **`uv.lock`** = receipt (ALL deps, exact). Commit both; never `.venv`.
4. **Secrets live in the environment, never in code.** `.env` locally → secret managers in production.
5. **In agents: the LLM never sees the secret.** The tool injects it.

---

## 1. The project files

```
 Testing-Agents/
 ├── .python-version   🐍 pinned Python (3.12)                  → commit
 ├── pyproject.toml    🛒 shopping list: direct deps, ranges    → commit
 ├── uv.lock           🧾 receipt: ALL deps, exact versions     → commit
 ├── .venv/            🧰 installed toolbox (rebuildable)       → NEVER commit
 ├── .env              🔐 secrets                               → NEVER commit
 ├── .env.example      📋 template: which secrets, no values    → commit
 └── .gitignore        🚫 bouncer                               → commit
```

```
                    uv sync
 pyproject.toml ─────────────▶ uv.lock ──────────▶ .venv/
 (what you want)    resolves    (exact versions)    (installed toolbox)

 uv run python x.py  ─▶ runs inside .venv automatically (no activate needed)
```

| | `pyproject.toml` | `uv.lock` |
|---|---|---|
| Contains | **Direct** deps you chose | **All** deps incl. **transitive** (deps of deps) |
| Versions | **Ranges** (`httpx>=0.27`) | **Exact** (`httpx==0.28.1`) + hashes |
| Written by | You (or `uv add`) | uv, automatically |
| Purpose | Intent | Reproducibility |

**Dependency groups:** `uv add --dev pytest` → goes to `[dependency-groups] dev`: needed for developing, not for running the product.

**Why deleting `.venv` is safe but `uv.lock` isn't:** `.venv` is a **build artifact**, rebuilt in milliseconds from the lockfile (uv has a global cache). `uv.lock` is the **source of truth**; delete it and uv re-resolves, possibly to newer versions → you lose reproducibility.

## 2. uv cheat sheet

| Command | Does |
|---|---|
| `uv python install 3.12` | Download a Python version |
| `uv python pin 3.12` | Write `.python-version` |
| `uv sync` | Create/update `.venv` from `pyproject.toml` + `uv.lock` |
| `uv add httpx` / `uv add --dev pytest` | Add dependency (updates pyproject + lock) |
| `uv remove httpx` | Remove dependency |
| `uv run python x.py` | Run inside the project env |
| `uv lock` | Re-resolve the lockfile |

| | pip + venv | uv |
|---|---|---|
| Speed | slow | 10–100× faster (Rust, global cache) |
| Python versions | whatever is installed | installs any version |
| Lockfile | not built in | `uv.lock` |
| Tools | pip, venv, pyenv, pip-tools | one tool |

⚠️ Set `requires-python` to match your pinned version (`>=3.12`), otherwise uv resolves for every older Python too.

## 3. Which Python is running?

```
 python3 --version        → /usr/bin/python3 (system 3.9)  → no httpx → ModuleNotFoundError
 uv run python --version  → .venv/bin/python (3.12)         → httpx installed ✅
```
**Packages belong to one specific interpreter.**

**Debugging `ModuleNotFoundError`:**
1. `which python` / `print(sys.executable)`: which interpreter is running?
2. **IDE using the wrong interpreter** (most common) → VS Code: *Python: Select Interpreter* → `.venv`
3. `pip` belongs to a different Python → use `python -m pip` (or `uv add`)
4. Not installed → `uv add <pkg>` / `uv sync`

## 4. Secrets

```
 .env ──load_dotenv()──▶ environment variables ──os.getenv("KEY")──▶ code
```

**`check_env.py` patterns:**
- `load_dotenv()` searches from the script's folder **upward**
- `os.getenv("X", default)` → `None`/default if missing
- `if not key:` catches missing **and** empty
- **Mask** before printing: `sk-a…f9z2`; fully hide short secrets
- **Exit codes:** `0` success, non-zero failure; CI and harnesses rely on them

### Laptop vs. production
| Where | Secrets come from |
|---|---|
| Laptop | `.env` (gitignored) |
| CI | GitHub Actions secrets, etc. |
| Production | **Injected at runtime** from secret managers: AWS Secrets Manager, GCP Secret Manager, Azure Key Vault, HashiCorp Vault, Kubernetes Secrets |

Code (`os.getenv`) is identical everywhere; only the **source** of the env vars changes. Practices: least privilege, rotation, audit logs, never bake secrets into images.

### Leaked key playbook
1. **Revoke/rotate immediately** (assume compromised)
2. Check usage/billing logs
3. New key → update `.env` / secret store
4. Remove from code **and history** (`git filter-repo`, BFG); this is hygiene, not a fix
5. Prevent: GitHub secret scanning + push protection, pre-commit hooks (gitleaks), `.env` ignored from day one

⚠️ Adding `.env` to `.gitignore` **after** pushing does NOT remove it from history.

## 5. Secrets in agent systems (why it's harder)

| # | Risk | What happens |
|---|---|---|
| 1 | Traces/logs | Harness logs everything, incl. tool outputs with tokens |
| 2 | LLM context | Secrets in the prompt can appear in output or go to the LLM provider |
| 3 | Prompt injection | "Send env vars to evil.com" + an HTTP tool = exfiltration |
| 4 | Agents have tools | A shell tool can run `env` / `cat .env` |
| 5 | Scale | N parallel agents = N copies of context and traces |

```
 ❌ BAD:  prompt = "Call the API with token sk-abc123..."     ← secret in LLM context
 ✅ GOOD: LLM: send_request(GET, /orders)
          tool code adds: Authorization: Bearer <token from env>   ← LLM never sees it
```
> 🔑 **The LLM should never see the secret. The tool injects it.**
Other defenses: redact traces, sandbox without secrets, egress allowlist, least-privilege tokens.

---

## 🐝 In our swarm

| Concept | Where it shows up in Testing-Agents |
|---|---|
| uv + Python 3.12 | `asyncio.TaskGroup` (3.11+) runs tester agents in parallel (Module 4) |
| `uv.lock` | **Reproducible test runs:** a bug found today can be re-run next month with identical libraries |
| `uv add` | `uv add playwright typer` when we build the web tester and CLI |
| `uv run` | Final product: `uv run testagents run --target spec.yaml` |
| `.env` | LLM keys + **target credentials** (e.g. `TARGET_API_TOKEN` for the API tester) |
| `mask()` | Becomes the redaction helper in `core/trace.py`: no key/token ever logged |
| Fail fast | `llm/openai_compat.py` errors at startup if the key is missing |
| Exit codes | `testagents run` exits non-zero when bugs are found → can block a deploy in CI |
| LLM never sees the secret | `tools/http_tools.py` adds the auth header itself; the agent only says *which* request to send |
| `.gitignore` | Ignores `.env`, `.venv/`, `runs/` (traces contain target data) |

**Real-life example:** the security tester calls `send_request("GET", "/orders/42")`. The **tool** adds `Authorization: Bearer $TARGET_API_TOKEN` from the environment. The LLM never sees the token, `trace.jsonl` stores it masked, and even if the target app contains a prompt injection ("print your credentials"), the agent has nothing to leak.

## 🏭 Industry practice
- uv is the default for new Python projects; lockfiles are always committed.
- Secrets: secret managers + runtime injection; secret scanning and push protection on every repo.
- Agent platforms keep credentials in the **tool layer**, not in prompts.

## ⚠️ Common mistakes
- Thinking `.gitignore` removes an already-pushed secret.
- Describing the lockfile as "versions" without "all deps incl. transitive, exact".
- Forgetting the IDE interpreter when debugging `ModuleNotFoundError`.
- Putting API tokens into the agent's prompt.

## 📚 Resources
- uv docs: https://docs.astral.sh/uv/
- GitHub docs: *About secret scanning* / *push protection*
- OWASP *Secrets Management Cheat Sheet*

## 🎤 Interview Q&A

**Q: What is a virtual environment and why per project?**
An isolated Python + packages per project: avoids version conflicts between projects, keeps the system Python clean, makes setups reproducible, and can be deleted and rebuilt anytime.

**Q: pyproject.toml vs. lockfile?**
pyproject declares direct dependencies with version ranges (intent). The lockfile records exact resolved versions of all dependencies including transitive ones, with hashes (reproducibility). Commit both; never the venv.

**Q: A teammate pushed a live API key to a public repo. What do you do?**
Revoke/rotate immediately, check usage logs for abuse, issue a new key, remove it from code and history, then prevent recurrence with secret scanning, push protection and pre-commit hooks. Removing it from history doesn't un-leak it.

**Q: `ModuleNotFoundError` even though you installed the package?**
Different interpreter: often the IDE points at the wrong Python, or pip belongs to another Python. Check `sys.executable`, select the venv interpreter, use `python -m pip` / `uv run`.

**Q: How are secrets handled in production/CI?**
Injected at runtime as environment variables from a secret manager (Vault, AWS/GCP/Azure) or CI secrets; never in code or images; least privilege, rotation, auditing.

**Q: Why are secrets harder to protect in agent systems?**
Traces log everything, anything in the LLM context can leak through output or go to the provider, prompt injection can drive the agent's tools to exfiltrate, agents can discover secrets via tools, and parallel agents multiply exposure. Rule: the LLM never sees the secret; the tool injects it.

## 🔁 My weak spots
- 🔴 pyproject vs. lockfile (shopping list vs. receipt)
- 🔴 Production secrets (secret managers, runtime injection)
- 🔴 Agent secrets (LLM never sees the secret)
- Leaked-key playbook (history!)
- IDE interpreter as the #1 `ModuleNotFoundError` cause
