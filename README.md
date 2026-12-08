# 🐝 Zero to Swarm

A hands-on course in agentic AI engineering, from a single agent loop to a multi-agent testing swarm, built from scratch in Python.

## What's inside

| Folder | What it is |
|---|---|
| [`zero-to-swarm/`](zero-to-swarm/) | The course: [learning plan](zero-to-swarm/LEARNING_PLAN.md), revision notes, practice code |
| [`testagents/`](testagents/) | 🏆 Capstone: **Testing-Agents**, an agent-swarm harness that tests APIs, web apps, AI agents and code |
| [`examples/`](examples/) | Deliberately vulnerable targets for the swarm to test |
| [`tests/`](tests/) | Tests for the harness itself |

## Topics

Agent loop (ReAct) · harness engineering · multi-agent systems · swarm AI · evaluation & verification · testing/red-teaming AI systems · production concerns.

## Stack

Python · raw LLM APIs (DeepSeek and other OpenAI-compatible providers) · no agent frameworks: everything is built from scratch to learn how it works.

## Setup

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -e .
cp .env.example .env   # then add your API key
```
