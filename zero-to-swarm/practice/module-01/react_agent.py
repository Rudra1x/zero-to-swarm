"""
Module 1 · Phase 1.2: react_agent.py
A TEXT-based ReAct agent: Thought → Action → Observation, parsed by OUR code.
"""
import json
import os
import sys

import httpx
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("DEEPSEEK_API_KEY")
BASE_URL = os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com")
MODEL = os.getenv("DEEPSEEK_MODEL", "deepseek-chat")
if not API_KEY:
    sys.exit("❌ DEEPSEEK_API_KEY missing in .env")

USE_STOP = True      # 💥 Break 1: set to False and watch the model fake observations
MAX_STEPS = 8

# ── The fake API (same hidden bug as 1.1) ──
FAKE_SERVER = {
    "/users":     {"status": 200, "body": [{"id": 7, "name": "Asha"}]},
    "/users/7":   {"status": 200, "body": {"id": 7, "name": "Asha", "orders": [42]}},
    "/orders/42": {"status": 500, "body": "Internal Server Error"},
}


def http_get(url: str) -> dict:
    return FAKE_SERVER.get(url, {"status": 404, "body": "Not Found"})


TOOL_FUNCTIONS = {"http_get": http_get}

# ── The prompt IS the protocol ──
SYSTEM_PROMPT = """You are an API tester. Explore the API step by step to find bugs.

You have one tool:
- http_get: sends a GET request. Input: {"url": "<path>"}, for example {"url": "/users"}

Always use EXACTLY this format, one step at a time:

Thought: <your reasoning about what to do next>
Action: {"tool": "http_get", "input": {"url": "<path>"}}

You will then receive:
Observation: <the result>   (NEVER write an Observation yourself)

When you are done, write:
Thought: <why you are done>
Final Answer: <the bugs you found, with evidence>

Start with GET /users."""


def llm(messages: list) -> str:
    body = {"model": MODEL, "messages": messages, "temperature": 0}
    if USE_STOP:
        body["stop"] = ["Observation:"]          # ✋ stop before the model invents a result
    resp = httpx.post(
        f"{BASE_URL}/chat/completions",
        headers={"Authorization": f"Bearer {API_KEY}"},
        json=body,
        timeout=60,
    )
    if resp.status_code >= 400:
        sys.exit(f"❌ API error {resp.status_code}: {resp.text}")
    return resp.json()["choices"][0]["message"]["content"]


def parse_action(text: str):
    """Find the 'Action:' line and turn its JSON into a dict. None if there's no Action."""
    for line in text.splitlines():
        if line.strip().startswith("Action:"):
            return json.loads(line.split("Action:", 1)[1].strip())
    return None


# ── THE ReAct LOOP ──
messages = [
    {"role": "system", "content": SYSTEM_PROMPT},
    {"role": "user", "content": "Find bugs in the orders API."},
]

for step in range(1, MAX_STEPS + 1):
    print(f"\n━━━━━━━━ STEP {step} ━━━━━━━━")
    text = llm(messages)                                  # REASON + ACT (as text)
    print(text.strip())
    messages.append({"role": "assistant", "content": text})

    if "Final Answer:" in text:                           # exit door
        print("\n✅ DONE")
        break

    try:
        action = parse_action(text)
    except json.JSONDecodeError:
        observation = "Error: your Action was not valid JSON. Use the exact format."
    else:
        if action is None:
            observation = "Error: no Action found. Use the exact format."
        elif action.get("tool") not in TOOL_FUNCTIONS:
            observation = f"Error: unknown tool '{action.get('tool')}'."
        else:
            result = TOOL_FUNCTIONS[action["tool"]](**action["input"])   # OUR code runs it
            observation = json.dumps(result)

    print(f"👀 Observation: {observation}")
    messages.append({"role": "user", "content": f"Observation: {observation}"})   # OBSERVE
else:
    print(f"\n⛔ Stopped: hit MAX_STEPS ({MAX_STEPS})")