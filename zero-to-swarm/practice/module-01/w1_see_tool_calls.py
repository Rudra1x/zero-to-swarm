import json, os, sys
import httpx
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("DEEPSEEK_API_KEY")
BASE_URL = os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com")
MODEL = os.getenv("DEEPSEEK_MODEL", "deepseek-chat")
if not API_KEY:
    sys.exit("DEEPSEEK_API_KEY missing in .env")


SYSTEM_PROMPT = """
You are a helpful travel assistant. Use your tools to get real data. Never guess weather.
"""

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_coordinates",
            "description": "Find the latitude and longitude of a city.",
            "parameters": {
                "type": "object",
                "properties": {"city": {"type":"string", "description": "City name, e.g. Tokyo"}},
                "required": ["city"],
                            }
        }
    },
    {
        "type": "function",
        "function":{
            "name": "get_weather",
            "description": "Get current weather and the rain chance for today and tomorrow at a location.",
            "parameters": {
                "type": "object",
                "properties":{
                    "latitude": {"type": "number"},
                    "longitude": {"type": "number"},
                },
                "required": ["latitude", "longitude"],
            },
        },
    },
]

def llm(messages: list)-> dict:
    body = {"model": MODEL, "messages": messages, "tools": TOOLS, "temperature":0}
    resp = httpx.post(
        f"{BASE_URL}/chat/completions",
        headers = {"Authorization": f"Bearer {API_KEY}"},
        json=body,
        timeout=60,
    )

    if resp.status_code >= 400:
        sys.exit(f"API error {resp.status_code}: {resp.text}")
    choice = resp.json()["choices"][0]
    print("finish_reason:", choice["finish_reason"])
    return choice["message"]

messages =[
    {"role": "system", "content": SYSTEM_PROMPT},
    {"role": "user", "content": "Should I carry an umbrella in Tokyo tomorrow"},
]
msg = llm(messages)
print(json.dumps(msg, indent=2))