import json, os, sys                                    # 🆕 json
import httpx
from dotenv import load_dotenv

# ── 1. CONFIG ── (same as v1: load_dotenv, API_KEY, BASE_URL, MODEL, SYSTEM_PROMPT)

# ── 2. TOOLS ──                                         🆕
FAKE_SERVER = {
    "/":          {"status": 200, "body": {"endpoints": ["/users", "/users/{id}", "/orders/{id}"]}},
    "/users":     {"status": 200, "body": [{"id": 7, "name": "Asha"}]},
    "/users/7":   {"status": 200, "body": {"id": 7, "name": "Asha", "orders": [42]}},
    "/orders/42": {"status": 500, "body": "Internal Server Error"},
}

def http_get(url: str) -> dict:
    return FAKE_SERVER.get(url, {"status": 404, "body": "Not Found"})

TOOL_FUNCTIONS = {"http_get": http_get}

# ── 3. LLM CALL ── (same llm() as v1)

# 🆕 PARSE: text → dict
def parse_action(text: str):
    for line in text.splitlines():
        if line.strip().startswith("Action:"):
            return json.loads(line.split("Action:", 1)[1].strip())
    return None

messages = [
    {"role": "system", "content": SYSTEM_PROMPT},
    {"role": "user", "content": "Find bugs in the orders API."},
]
reply = llm(messages)
print("🧠 LLM said:\n" + reply)

action = parse_action(reply)                     # 🆕 text → dict
print("\n📦 Parsed:", action)

func = TOOL_FUNCTIONS[action["tool"]]            # 🆕 name → function
result = func(**action["input"])                 # 🆕 OUR code runs it
print("👀 Observation:", json.dumps(result))