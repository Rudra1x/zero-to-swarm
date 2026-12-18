import os, sys
import httpx
from dotenv import load_dotenv

# ── 1. CONFIG ──
load_dotenv()
API_KEY = os.getenv("DEEPSEEK_API_KEY")
BASE_URL = os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com")
MODEL = os.getenv("DEEPSEEK_MODEL", "deepseek-chat")
if not API_KEY:
    sys.exit("❌ DEEPSEEK_API_KEY missing in .env")

SYSTEM_PROMPT = """You are an API tester.
You have one tool:
- http_get: sends a GET request. Input: {"url": "<path>"}

Answer in EXACTLY this format:
Thought: <your reasoning>
Action: {"tool": "http_get", "input": {"url": "<path>"}}

Start with GET /."""

# ── 3. LLM CALL ──
def llm(messages: list) -> str:
    body = {"model": MODEL, "messages": messages, "temperature": 0}
    resp = httpx.post(
        f"{BASE_URL}/chat/completions",
        headers={"Authorization": f"Bearer {API_KEY}"},
        json=body,
        timeout=60,
    )
    return resp.json()["choices"][0]["message"]["content"]

messages = [
    {"role": "system", "content": SYSTEM_PROMPT},
    {"role": "user", "content": "Find bugs in the orders API."},
]
reply = llm(messages)
print(reply)