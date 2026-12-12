import json
import os
import sys

import httpx
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("DEEPSEEK_API_KEY")
BASE_URL = os.getenv("DEEPSEEK_BASE_URL",  "https://api.deepseek.com")
MODEL = os.getenv("DEEPSEEK_MODEL", "deepseek-chat")

if not API_KEY:
    sys.exit("DEEPSEEK_API_KEY missing in .env")

body = {
    "model": MODEL,
    "messages": [
        {"role": "system", "content": "You are a senior QA engineer. Answer in 2 sentences."},
        {"role": "user", "content": "What is the most common bug in REST APIs?"},
    
    ],
    "temperature": 0.2,
}

print("Request Body")
print(json.dumps(body, indent=2))


resp = httpx.post(
    f"{BASE_URL}/chat/completions",
    headers = {"Authorization": f"Bearer {API_KEY}"},
    json=body,
    timeout=60,
)
if resp.status_code >=400:
    sys.exit(f"API error {resp.status_code}: {resp.text}")
data = resp.json()

print("\nFULL RESPONSE")
print(json.dumps(data, indent=2))

choice = data["choices"][0]
usage= data["usage"]
print("\nANSWER:", choice["message"]["content"])
print("FINISH REASON:", choice["finish_reason"])
print(f"TOKENS: in={usage['prompt_tokens']} out={usage['completion_tokens']} total={usage['total_tokens']}")
