# 🐝 Zero to Swarm — Learning Plan

> From zero to building a multi-agent **testing swarm** from scratch.
> Learn agent loops, harness engineering, multi-agent systems, swarm AI, evaluation and AI red-teaming —
> then prove it all by building **Testing-Agents** as the capstone.

---

## 🎯 Goal

Become an AI engineer who can **design, build, evaluate and secure agentic systems from scratch**, with no framework doing the hard parts for you.

**Already known (prerequisites ✅):** LLM fundamentals · prompt & context engineering · tool use / function calling · software testing concepts · Python for AI systems.

---

## 🔁 How each module works

```
 ┌──────────┐   ┌───────────┐   ┌─────────────┐   ┌──────────┐   ┌──────────┐   ┌──────────┐
 │ 1. LEARN │──▶│ 2. PRACT- │──▶│ 3. ONLINE   │──▶│ 4. TEST  │──▶│ 5. NOTES │──▶│ 6. NEXT  │
 │ in chat  │   │   ICE     │   │  RESOURCE   │   │ interview│   │ revision │   │  MODULE  │
 │why→what  │   │ hands-on  │   │ course/blog │   │+practical│   │+interview│   │          │
 │→how      │   │ code      │   │ "completed" │   │          │   │  Q&A     │   │          │
 └──────────┘   └───────────┘   └─────────────┘   └──────────┘   └──────────┘   └──────────┘
```

**Lesson loop (every concept):** Why → What → How → Predict → Do → Break → Explain back

**Teaching techniques:** Feynman technique · active recall · spaced repetition · scaffolding (help fades over time) · learning by doing

**Visuals:** ASCII diagrams in chat by default · online sources for richer visuals · custom visuals only after asking first

---

## 🧪 How you're tested

| Test | When | Format |
|---|---|---|
| Quick quiz | End of each lesson | 3–5 Qs, includes older topics (spaced repetition) |
| Predict the output | During lessons | "What happens if…?" |
| Code challenge | End of each lesson | Build a small feature, no hints |
| Debug challenge | Mid-module | Find the bug in broken agent code |
| Interview round | End of each module | Real interview-style questions (concepts + system design) |
| Practical round | End of each module | Industry-style task: how it's actually done in production |
| Explain-back | End of each module | Teach the concept to a beginner |
| Module checkpoint | End of each module | Mini-project, must pass to move on |
| **Final exam** | Course end | **Capstone: Testing-Agents** |

**Ratings:** ✅ solid · 🟡 needs review · 🔴 redo
🟡/🔴 topics come back in later quizzes.

---

## 🗺️ Course map

| # | Module | Checkpoint project |
|---|---|---|
| 0 | Orientation & Setup | First raw LLM call + tool call |
| 1 | The Agent Loop | Agent loop from scratch |
| 2 | Harness Engineering | Harness around your agent: budgets, traces, sandbox |
| 3 | Multi-Agent Systems | Orchestrator + specialist workers |
| 4 | Swarm AI | Parallel swarm with aggregation and voting |
| 5 | Evaluation & Verification | Benchmark + judge/verifier agent |
| 6 | Testing AI / Agentic Systems | Red-team agent vs. a vulnerable chatbot |
| 7 | Production & Product | CLI tool with cost tracking + reports |
| 8 | 🏆 Capstone: Testing-Agents | Full agent-swarm testing harness |

---

## Module 0 — Orientation & Setup

**Goal:** see the big picture and get a working environment.

| Phase | Topics |
|---|---|
| 0.1 Big picture | Agent vs. workflow vs. chatbot · what a harness is · what a swarm is · the course map |
| 0.2 Environment | Virtual env · `.env` & API keys · project layout · git workflow |
| 0.3 First calls | Raw HTTP call to DeepSeek · OpenAI-compatible APIs · one tool call by hand |

**Resources:**
- 📖 Anthropic — *Building Effective Agents* (blog)
- 📖 Lilian Weng — *LLM Powered Autonomous Agents* (blog)

**Practice:** `practice/module-00/` — `first_call.py`, `first_tool_call.py`
**Checkpoint:** make a raw tool-calling request and explain every field in the JSON.

---

## Module 1 — The Agent Loop

**Goal:** understand and build the core loop that every agent runs on.

| Phase | Topics |
|---|---|
| 1.1 What is an agent | LLM + tools + loop · autonomy levels · workflows vs. agents |
| 1.2 ReAct | Reason → Act → Observe · thought traces |
| 1.3 Build the loop | Message list · tool dispatch · feeding results back |
| 1.4 Stop conditions | Final answer · max steps · infinite-loop failure modes |
| 1.5 Observations | Large outputs · truncation · error messages as observations |
| 1.6 Planning & reflection | Plan-then-act · self-critique · retry on failure |
| 1.7 Memory | Short-term (context) · scratchpad · long-term (files/DB) |

**Resources:**
- 📄 ReAct paper (Yao et al., 2022): intro + figures
- 🎓 Hugging Face *Agents Course*: Unit 1
- 🎓 Microsoft *AI Agents for Beginners* (GitHub): early lessons

**Practice:** `practice/module-01/`
**Checkpoint:** a from-scratch agent with 3+ tools that solves a multi-step task.

---

## Module 2 — Harness Engineering

**Goal:** wrap agents in a system that makes them controllable, observable and safe.

| Phase | Topics |
|---|---|
| 2.1 What & why | Harness vs. agent · why raw agents fail in production |
| 2.2 Run lifecycle | Setup → execute → teardown · run IDs · run directories · config (.env, YAML) |
| 2.3 Budgets | Step, token, cost and time limits · graceful stopping |
| 2.4 Tracing & observability | JSONL traces · spans · replaying a run |
| 2.5 Sandboxing | Isolated workdirs · subprocess limits · Docker basics |
| 2.6 Permissions | Allowlists · dangerous-action gates · human-in-the-loop |
| 2.7 Reliability | Retries · backoff · malformed tool calls · checkpoints & resume |
| 2.8 Testing the harness | Mock LLM · deterministic tests · pytest |
| 2.9 Tool & context design | Agent-computer interface · tool descriptions · context engineering for agents |

**Resources:**
- 📄 SWE-agent paper: agent-computer interfaces
- 📖 Anthropic engineering blog: posts on writing tools for agents and context engineering
- 🎓 Hugging Face *Agents Course*: tools units

**Practice:** `practice/module-02/`
**Checkpoint:** wrap your Module 1 agent in a harness with budgets, JSONL tracing, a sandboxed shell tool and mock-LLM tests.

---

## Module 3 — Multi-Agent Systems

**Goal:** split work across specialized agents that coordinate.

| Phase | Topics |
|---|---|
| 3.1 When to go multi-agent | Single vs. multi · cost/benefit · failure modes |
| 3.2 Orchestrator–worker | Manager plans, workers execute · structured task specs |
| 3.3 Specialist roles | Role prompts · per-role tools · least privilege |
| 3.4 Context isolation | Separate context windows · what to share, what to hide |
| 3.5 Communication | Message passing · shared state/blackboard · structured outputs |
| 3.6 Handoffs | Delegation · routing · agents-as-tools |
| 3.7 Task decomposition | Planning · dependency graphs · re-planning |

**Resources:**
- 📖 Anthropic — *How we built our multi-agent research system* (blog)
- 💻 OpenAI *Swarm* repo (educational handoff patterns)
- 🎓 DeepLearning.AI — *Multi AI Agent Systems with crewAI* (short course)

**Practice:** `practice/module-03/`
**Checkpoint:** an orchestrator that splits a task across 2+ specialist workers and merges their outputs.

---

## Module 4 — Swarm AI

**Goal:** run many agents in parallel and combine their results intelligently.

| Phase | Topics |
|---|---|
| 4.1 Swarm vs. hierarchy | Architectures · decentralized vs. centralized coordination |
| 4.2 Parallel execution | `asyncio` · `gather` · semaphores |
| 4.3 Fan-out / fan-in | Splitting work · collecting results |
| 4.4 Aggregation | Merging · deduplication · ranking |
| 4.5 Consensus | Voting · self-consistency · majority vs. judge |
| 4.6 Scaling | Rate limits · queues · backpressure · cost explosion |
| 4.7 Failure modes | Partial failures · timeouts · echo chambers · coordination overhead |

**Resources:**
- 📄 *Self-Consistency* paper (Wang et al., 2022)
- 📄 *More Agents Is All You Need* (2024)
- 💻 OpenAI *Swarm* repo (revisit)

**Practice:** `practice/module-04/`
**Checkpoint:** a parallel swarm of N reviewer agents with dedup + voting, under a concurrency limit.

---

## Module 5 — Evaluation & Verification

**Goal:** measure whether agents actually work, and cut their false positives.

| Phase | Topics |
|---|---|
| 5.1 Why evals | Vibes vs. measurement · eval-driven development |
| 5.2 Ground truth | Datasets · planted-bug benchmarks · golden outputs |
| 5.3 Metrics | Precision · recall · F1 · cost per finding · latency |
| 5.4 LLM-as-judge | Rubrics · judge biases · calibration |
| 5.5 Verifier agents | Reproduce-to-confirm · false-positive filtering |
| 5.6 Trajectory evals | Judging the path, not just the answer |
| 5.7 Regression testing | Eval suites in CI · comparing prompts/models |

**Resources:**
- 🎓 DeepLearning.AI — *Evaluating AI Agents* (short course)
- 📄 *Judging LLM-as-a-Judge* (Zheng et al., 2023)
- 📖 Hamel Husain — *Your AI Product Needs Evals* (blog)

**Practice:** `practice/module-05/`
**Checkpoint:** a planted-bug benchmark + verifier agent, reporting precision/recall.

---

## Module 6 — Testing AI / Agentic Systems

**Goal:** attack and test LLM apps and agents the way security teams do.

| Phase | Topics |
|---|---|
| 6.1 Threat modeling | Attack surface of LLM apps · trust boundaries |
| 6.2 Prompt injection | Direct · indirect (via documents/web/tools) |
| 6.3 Jailbreaks | Guardrail bypass techniques · defenses |
| 6.4 Prompt leakage | Extracting system prompts · secrets in prompts |
| 6.5 Hallucination | Detection · grounding checks |
| 6.6 Excessive agency | Tool misuse · over-permissioned agents |
| 6.7 Data leakage | PII exposure · cross-user leakage |
| 6.8 Automated red-teaming | Attack generation · scoring · tools like garak and PyRIT |

**Resources:**
- 📖 OWASP *Top 10 for LLM Applications* (genai.owasp.org)
- 🎓 DeepLearning.AI — *Red Teaming LLM Applications* (short course)
- 🎮 Lakera *Gandalf* (prompt-injection game)
- 📖 Simon Willison's blog: prompt injection series

**Practice:** `practice/module-06/`
**Checkpoint:** a red-team agent that finds planted weaknesses in a toy chatbot.

---

## Module 7 — Production & Product

**Goal:** turn agent code into a reliable, affordable product.

| Phase | Topics |
|---|---|
| 7.1 Cost | Token accounting · cost per run · cheap vs. strong models |
| 7.2 Caching | Prompt/context caching · response caching |
| 7.3 Secrets & security | API key handling · `.env` · never commit secrets |
| 7.4 Logging & monitoring | Structured logs · dashboards · OpenTelemetry basics |
| 7.5 Model strategy | Model selection · fallback · provider abstraction |
| 7.6 Reports | Markdown / JSON / HTML output |
| 7.7 Packaging | CLI (Typer) · config files · README & docs |

**Resources:**
- 📖 DeepSeek API docs (context caching, pricing)
- 📖 Typer docs
- 📖 OpenTelemetry GenAI conventions (overview)

**Practice:** `practice/module-07/`
**Checkpoint:** a packaged CLI tool with cost tracking and a generated report.

---

## Module 8 — 🏆 Capstone: Testing-Agents

**Goal:** build the full agent-swarm testing harness, mostly on your own. Lives in `testagents/` at the repo root.

| Phase | Build |
|---|---|
| 8.1 | LLM layer (DeepSeek + provider abstraction) |
| 8.2 | Core agent loop + tool registry |
| 8.3 | Harness: budgets, traces, sandbox, run dirs |
| 8.4 | API tester + security tester vs. a vulnerable API |
| 8.5 | Orchestrator + parallel swarm |
| 8.6 | Verifier + reporter |
| 8.7 | Web tester (Playwright) |
| 8.8 | LLM red-team agent vs. a vulnerable chatbot |
| 8.9 | Code tester in a sandbox |
| 8.10 | Benchmark, polish, README, demo |

**Final exam:** the swarm finds the planted bugs, with measured precision/recall and a full report.

---

## 📝 Notes system

Each module gets a revision file in `notes/` (e.g. `notes/module-01-agent-loop.md`), written after the module is completed:

1. **TL;DR**: the module in 5 lines
2. **Key concepts**: simple words + analogies
3. **Diagrams**: ASCII
4. **Code snippets**: the essential patterns
5. **Common mistakes**
6. **Industry practice**: how it's done in real products
7. **Resources completed**
8. **Interview Q&A**: questions with short model answers
9. **My weak spots**: what to revisit

---

## 📊 Progress tracker

| Module | Lessons | Resource done | Interview | Practical | Checkpoint | Notes | Rating |
|---|---|---|---|---|---|---|---|
| 0 Orientation & Setup | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |
| 1 Agent Loop | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |
| 2 Harness Engineering | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |
| 3 Multi-Agent Systems | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |
| 4 Swarm AI | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |
| 5 Evaluation & Verification | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |
| 6 Testing AI Systems | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |
| 7 Production & Product | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |
| 8 🏆 Capstone | ⬜ | – | ⬜ | ⬜ | ⬜ | ⬜ | – |

### Log
| Date | Module | What happened |
|---|---|---|
| 2026-12-08 | – | Course designed, repo created |
