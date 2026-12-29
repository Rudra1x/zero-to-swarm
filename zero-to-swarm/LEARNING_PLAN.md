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

**🤝 Learning contract (from 2026-12-24):** one idea per message · 2 gate questions after each idea (no answer → no next) · contrast pairs · interview template *What → Why → How → When not* · learner guesses first, runs every file + 1 break, tries before asking for solutions.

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

**🎯 Aim:** see the big picture of agentic systems and get a working environment.

**Objectives** (by the end you can):
- Explain the difference between a chatbot, a workflow and an agent
- Describe what a harness and a swarm are, and where each fits
- Set up a Python venv, `.env` secrets and the project layout
- Make a raw HTTP call to DeepSeek and explain every field of the request and response
- Make one tool call by hand and trace the full request → tool → result cycle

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

**🎯 Aim:** understand and build, from scratch, the core loop that every AI agent runs on.

**Objectives** (by the end you can):
- Define an agent as *LLM + tools + loop* and explain when to use one
- Explain and implement the ReAct pattern (Reason → Act → Observe)
- Build an agent loop with tool dispatch, without any framework
- Design stop conditions and prevent infinite loops
- Handle large or failing tool outputs safely
- Add planning, self-reflection and simple memory to an agent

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

**🎯 Aim:** wrap agents in a harness that makes them controllable, observable, safe and testable.

**Objectives** (by the end you can):
- Explain why a raw agent loop isn't enough for real products
- Manage a run's lifecycle with run IDs, run directories and config
- Enforce step, token, cost and time budgets
- Trace every LLM and tool call to JSONL and replay a run
- Sandbox risky tools and gate dangerous actions with allowlists and human approval
- Make agents reliable with retries, backoff and checkpoints
- Test agents deterministically with a mock LLM
- Design good tools and manage context for agents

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

**🎯 Aim:** split complex work across specialized agents that coordinate well.

**Objectives** (by the end you can):
- Decide when multi-agent beats a single agent, and when it doesn't
- Build an orchestrator–worker system with structured task specs
- Design specialist roles with their own prompts and least-privilege tools
- Isolate context between agents and choose what to share
- Implement message passing, shared state and handoffs
- Decompose a task into a plan and re-plan when things fail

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

**🎯 Aim:** run many agents in parallel and combine their results intelligently.

**Objectives** (by the end you can):
- Compare swarm (decentralized) and hierarchical architectures
- Run agents concurrently with `asyncio`, `gather` and semaphores
- Implement fan-out / fan-in patterns
- Aggregate, deduplicate and rank results from many agents
- Use voting and self-consistency to reach consensus
- Handle rate limits, partial failures, timeouts and cost explosion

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

**🎯 Aim:** measure whether agents actually work, and cut their false positives.

**Objectives** (by the end you can):
- Explain why evals matter and practice eval-driven development
- Build a ground-truth dataset and a planted-bug benchmark
- Compute precision, recall, F1, cost per finding and latency
- Build an LLM-as-judge with a rubric, and know its biases
- Build a verifier agent that confirms findings by reproducing them
- Evaluate agent trajectories and run regression evals when prompts or models change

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

**🎯 Aim:** attack and test LLM apps and agents the way real security and QA teams do.

**Objectives** (by the end you can):
- Threat-model an LLM application and map its trust boundaries
- Perform direct and indirect prompt injection, and explain defenses
- Test for jailbreaks, system prompt leakage and data/PII leakage
- Detect hallucinations and excessive agency or tool misuse
- Map findings to the OWASP Top 10 for LLM Applications
- Automate red-teaming with an attacker agent and scoring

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

**🎯 Aim:** turn agent code into a reliable, affordable, shippable product.

**Objectives** (by the end you can):
- Track tokens and cost per run, and choose cheap vs. strong models
- Use prompt/context caching and response caching to cut cost
- Handle API keys and secrets safely
- Add structured logging and basic monitoring
- Build model fallback behind a provider abstraction
- Generate Markdown/JSON/HTML reports and package a CLI tool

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

**🎯 Aim:** build the full Testing-Agents swarm, mostly on your own, to prove everything you've learned. Lives in `testagents/` at the repo root.

**Objectives** (by the end you can):
- Design and build a complete agent-swarm system end to end from scratch
- Coordinate specialist testers (API, web, security, LLM red-team, code) under an orchestrator
- Verify findings and produce a professional test report
- Measure the swarm's quality (precision/recall) on a planted-bug benchmark
- Present and explain the system in an interview, as a portfolio project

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

Each module gets a revision file in `notes/` (e.g. `notes/module-01-agent-loop.md`) with **one section per phase**, written as soon as each phase is completed. Every phase section includes:

1. **TL;DR**: the module in 5 lines
2. **Key concepts**: simple words + analogies
3. **Diagrams**: ASCII architecture diagrams + images from the resources (credited)
4. **Code snippets**: the essential patterns
5. **Common mistakes**
6. **🐝 In our swarm**: where the concept appears in the Testing-Agents capstone, with a real-life example
7. **Industry practice**: how it's done in real products
8. **Resources completed**
9. **Interview Q&A**: questions with short model answers
10. **My weak spots**: what to revisit

---

## 📊 Progress tracker

| Module | Lessons | Resource done | Interview | Practical | Checkpoint | Notes | Rating |
|---|---|---|---|---|---|---|---|
| 0 Orientation & Setup | ✅ | ✅ | 🟡 | 📖 | 📖 | ✅ | 🟡 |
| 1 Agent Loop | ✅ | ✅ | 🟡 42/60 (was 🔴 25) | ✅ 9.5/10 +⭐ | ✅ | ✅ | 🟡 |
| 2 Harness Engineering | 🔄 2.1–2.2 | ⬜ | ⬜ | ⬜ | ⬜ | 🔄 | – |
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
| 2026-12-10 | 0 | Phase 0.1 lesson + reading done; quick check 🟡; interview round pending. Details: [PROGRESS.md](PROGRESS.md) |
| 2026-12-11 | 0 | Phases 0.2 (uv) 🟡 and 0.3 (first calls, 📖 solutions) done. Module 0 complete 🟡 |
| 2026-12-23 | 1 | All 7 phases done (1.1 🟡 · 1.2 🟡 · 1.3 📖 · 1.4 🟡 · 1.5 📖 · 1.6 🟡 · 1.7 📖). Checkpoint met by W4/W5 (3 tools, multi-step). Module 1 interview + practical round pending. Details: [PROGRESS.md](PROGRESS.md) |
| 2026-12-28 | 1 | Repair + re-interview 🟡 42/60 (was 🔴 25). Practical round ✅ 9.5/10 +⭐ (trip money helper, written from a blank file). **Module 1 complete 🟡** → next: Module 2 Harness Engineering |
