"""
Module 0 · Phase 0.3: first_tool_call.py
One tool call by hand: the model asks → WE run the tool → send the result back → the model answers.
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


def chat(messages, tools=None):
    """One HTTP call to the LLM. Sends the FULL history every time (the API has no memory)."""
    body = {"model": MODEL, "messages": messages, "temperature": 0}
    if tools:
        body["tools"] = tools
    resp = httpx.post(
        f"{BASE_URL}/chat/completions",
        headers={"Authorization": f"Bearer {API_KEY}"},
        json=body,
        timeout=60,
    )
    if resp.status_code >= 400:
        sys.exit(f"❌ API error {resp.status_code}: {resp.text}")
    return resp.json()


# ── 1) The REAL tool: plain Python. The LLM never runs this; we do. ──
def http_get(url: str) -> dict:
    """Send a GET request and report the status code."""
    try:
        r = httpx.get(url, timeout=10, follow_redirects=True)
        return {"url": url, "status_code": r.status_code, "ok": r.is_success}
    except httpx.HTTPError as e:
        return {"url": url, "error": str(e)}   # errors become results, not crashes


# Name → function. This is a tiny "tool registry".
TOOL_FUNCTIONS = {"http_get": http_get}

# ── 2) The tool DESCRIPTION for the LLM (JSON Schema). This is all the LLM ever sees. ──
TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "http_get",
            "description": "Send an HTTP GET request to a URL and return its status code. "
                           "Use it to check whether an endpoint works.",
            "parameters": {
                "type": "object",
                "properties": {
                    "url": {"type": "string", "description": "Full URL including https://"}
                },
                "required": ["url"],
            },
        },
    }
]

messages = [
    {"role": "system", "content": "You are an API tester. Use tools to check endpoints. Never guess status codes."},
    {"role": "user", "content": "Check these endpoints and tell me which are broken: "
                                "https://api.github.com and https://api.github.com/this-does-not-exist"},
]

# ── CALL 1: the model decides what to do ──
print("━━━ CALL 1: question + tool list ━━━")
data = chat(messages, TOOLS)
msg = data["choices"][0]["message"]
print("finish_reason:", data["choices"][0]["finish_reason"])
print("prompt_tokens:", data["usage"]["prompt_tokens"])
print(json.dumps(msg, indent=2))

if not msg.get("tool_calls"):
    sys.exit(f"Model answered without tools: {msg['content']}")

# ── WE run the tools ──
messages.append(msg)  # keep the model's tool request in the history
for call in msg["tool_calls"]:
    name = call["function"]["name"]
    args = json.loads(call["function"]["arguments"])   # arguments arrive as a JSON *string*
    print(f"\n🔧 Running {name}({args})")
    result = TOOL_FUNCTIONS[name](**args)
    print("   →", result)
    messages.append({
        "role": "tool",
        "tool_call_id": call["id"],      # links this result to the model's request
        "content": json.dumps(result),
    })

# ── CALL 2: send the results back, get the final answer ──
print("\n━━━ CALL 2: history + tool results ━━━")
data = chat(messages, TOOLS)
print("finish_reason:", data["choices"][0]["finish_reason"])
print("prompt_tokens:", data["usage"]["prompt_tokens"])
print("\n💬 FINAL ANSWER:", data["choices"][0]["message"]["content"])
print(f"\n📜 History now has {len(messages)} messages")