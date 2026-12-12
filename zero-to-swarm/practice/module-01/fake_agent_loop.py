"""
Module 1 · Phase 1.1: fake_agent_loop.py
The agent loop with a FAKE LLM (scripted replies): see the loop's shape with no API cost.
"""
import json

# ── 1) A fake API with a hidden bug ──
FAKE_SERVER = {
    "/users":     {"status": 200, "body": [{"id": 7, "name": "Asha"}]},
    "/users/7":   {"status": 200, "body": {"id": 7, "name": "Asha", "orders": [42]}},
    "/orders/42": {"status": 200, "body": "Internal Server Error"},   # 🐞 the bug
}


# ── 2) The tool ──
def http_get(url: str) -> dict:
    """Pretend to send a GET request."""
    return FAKE_SERVER.get(url, {"status": 404, "body": "Not Found"})


TOOL_FUNCTIONS = {"http_get": http_get}


# ── 3) The fake LLM: a script of replies, in the REAL API format ──
def tool_request(call_id: str, url: str) -> dict:
    """Build an assistant message that asks for http_get(url)."""
    return {
        "role": "assistant",
        "content": None,
        "tool_calls": [{
            "id": call_id,
            "type": "function",
            "function": {"name": "http_get", "arguments": json.dumps({"url": url})},
        }],
    }


SCRIPT = iter([
    tool_request("call_1", "/users"),
    tool_request("call_2", "/users/7"),
    tool_request("call_3", "/orders/42"),
    {"role": "assistant", "content": "🐞 Bug: GET /orders/42 returns 500 Internal Server Error."},
])


def fake_llm(messages: list) -> dict:
    print(f"   🧠 LLM reads {len(messages)} messages")
    return next(SCRIPT)          # a real LLM would decide; ours follows the script


# ── 4) THE AGENT LOOP ──
MAX_STEPS = 10
messages = [
    {"role": "system", "content": "You are an API tester. Explore the API and find bugs."},
    {"role": "user", "content": "Find a bug in the orders API."},
]

for step in range(1, MAX_STEPS + 1):
    print(f"\n🔁 STEP {step}")
    msg = fake_llm(messages)          # THINK: the LLM decides
    messages.append(msg)              # remember what it said

    if not msg.get("tool_calls"):     # EXIT DOOR: no tools requested = done
        print("✅ FINAL ANSWER:", msg["content"])
        break

    for call in msg["tool_calls"]:    # ACT: run every requested tool
        name = call["function"]["name"]
        args = json.loads(call["function"]["arguments"])
        result = TOOL_FUNCTIONS[name](**args)
        print(f"   🔧 {name}({args}) → {result}")
        messages.append({             # OBSERVE: the result goes back into memory
            "role": "tool",
            "tool_call_id": call["id"],
            "content": json.dumps(result),
        })
else:
    print(f"\n⛔ Stopped: hit MAX_STEPS ({MAX_STEPS}) without a final answer")

print(f"\n📜 Total messages: {len(messages)}")