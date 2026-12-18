"""
Blank-page challenge: ReAct agent from memory.
Task: find the bug in a fake orders API.
"""
# ── 1. CONFIG ──
# load key / base url / model from .env (exit if key missing)
# SYSTEM_PROMPT: role, the tool + its input, the exact format
#   (Thought / Action as one-line JSON / you'll receive Observation / Final Answer),
#   a stopping rule, and where to start
import os, sys
import json
import httpx
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("DEEPSEEK_API_KEY")
BASE_URL = os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com")
MODEL = os.getenv("DEEPSEEK_MODEL", "deepseek-chat")
if not API_KEY:
    sys.exit("❌ DEEPSEEK_API_KEY missing in .env")


# ── 2. TOOLS ──
# FAKE_SERVER: "/" (endpoint map), "/users", "/users/7" (has order 42), "/orders/42" → 500
# http_get(url) → response dict, 404 if unknown
# TOOL_FUNCTIONS: name → function

USE_STOP = True      # 💥 Break 1: set to False and watch the model fake observations
MAX_STEPS = 8

# ── The fake API (same hidden bug as 1.1) ──
FAKE_SERVER = {
    "/users":     {"status": 200, "body": [{"id": 7, "name": "Asha"}]},
    "/users/7":   {"status": 200, "body": {"id": 7, "name": "Asha", "orders": [42]}},
    "/orders/42": {"status": 500, "body": "Internal Server Error"},
}

def http_get(url:str)-> dict:
    return FAKE_SERVER.get(url, {"status":404, "body": "Not Found"})

TOOL_FUNCTIONS = {"http_get": http_get}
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
# ── 3. LLM CALL ──
# llm(messages) → reply text
#   POST {base}/chat/completions, auth header, temperature 0,
#   stop sequence so it can't fake results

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


# parse_action(text) → dict or None
#   find the "Action:" line, take the JSON after it, text → dict

def parse_action(text:str):
    for line in text.splitlines():
        if line.strip().startswith("Action:"):
            return json.loads(line.split("Action:", 1)[1].strip())
    return None

    


# ── 4. LOOP ──
messages = [
    {"role": "system", "content": SYSTEM_PROMPT},
    {"role": "user", "content": "Find bugs in the orders API."},
]
# messages = system + user task
# for each step:
#   ask llm, print, remember the reply
#   done? → print + break
#   parse → (broken JSON? / no action? / unknown tool? / tool crashed?) → error observation
#         → otherwise run the tool → observation
#   print + remember the observation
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

# ── 5. LIMIT ──
# MAX_STEPS, and report clearly if we ran out (for…else)