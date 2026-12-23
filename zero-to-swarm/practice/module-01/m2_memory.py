"""
Module 1 · Phase 1.7 · M2: long-term memory in a file   (created by tutor, tested 2026-12-23)
The agent saves lasting user facts with the remember tool into memory.json (git-ignored);
next run loads them into the system prompt.
"""
import json, os, sys
from pathlib import Path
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
Use wiki_summary to look up places or landmarks you need facts about.
If a tool returns an error, try to fix your request once; if it still fails, tell the user honestly.
When the user tells you a LASTING fact or preference about themselves (diet, likes, dislikes,
home city), call remember with one short sentence. Don't store passwords or other secrets.
Use what you know about the user to personalise your advice.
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
        "function": {
            "name": "get_weather",
            "description": "Get current weather and the rain chance for today and tomorrow at a location.",
            "parameters": {
                "type": "object",
                "properties": {
                    "latitude": {"type": "number"},
                    "longitude": {"type": "number"},
                },
                "required": ["latitude", "longitude"],
            },
        },
    },
        {
        "type": "function",
        "function": {
            "name": "wiki_summary",
            "description": "Get a short Wikipedia summary of a place, landmark or topic.",
            "parameters": {
                "type": "object",
                "properties": {"topic": {"type": "string", "description": "Wikipedia page title, e.g. Eiffel Tower"}},
                "required": ["topic"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "remember",
            "description": "Save a lasting fact or preference about the user for future conversations.",
            "parameters": {
                "type": "object",
                "properties": {"fact": {"type": "string", "description": "One short sentence, e.g. 'User is vegetarian.'"}},
                "required": ["fact"],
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
    if choice["finish_reason"] == "length":       
        print("⚠️ reply was cut off (finish_reason=length)")
    return choice["message"]

def get_coordinates(city: str) -> dict:
    r = httpx.get("https://geocoding-api.open-meteo.com/v1/search",
                  params={"name": city, "count": 1}, timeout=20)
    r.raise_for_status()            
    results = r.json().get("results")
    if not results:
        return {"error": f"city '{city}' not found"}
    top = results[0]
    return {"name": top["name"], "country": top["country"],
            "latitude": top["latitude"], "longitude": top["longitude"]}

def get_weather(latitude: float, longitude: float) -> dict:
    r = httpx.get("https://api.open-meteo.com/v1/forecast", params={
        "latitude": latitude, "longitude": longitude,
        "current": "temperature_2m,wind_speed_10m",
        "daily": "precipitation_probability_max,temperature_2m_max",
        "forecast_days": 2, "timezone": "auto"}, timeout=20)
    r.raise_for_status()
    d = r.json()
    return {
        "now": {
            "temp_c":   d["current"]["temperature_2m"],
            "wind_kmh": d["current"]["wind_speed_10m"],
        },
        "today": {
            "date":            d["daily"]["time"][0],
            "rain_chance_pct": d["daily"]["precipitation_probability_max"][0],
            "max_temp_c":      d["daily"]["temperature_2m_max"][0],
        },
        "tomorrow": {
            "date":            d["daily"]["time"][1],
            "rain_chance_pct": d["daily"]["precipitation_probability_max"][1],
            "max_temp_c":      d["daily"]["temperature_2m_max"][1],
        },
    }

# 🆕 3rd tool: Wikipedia (free, no key; they ask for a descriptive User-Agent)
def wiki_summary(topic: str) -> dict:
    r = httpx.get(f"https://en.wikipedia.org/api/rest_v1/page/summary/{topic.replace(' ', '_')}",
                  headers={"User-Agent": "zero-to-swarm-learning/0.1"}, timeout=20)
    if r.status_code == 404:
        return {"error": f"no Wikipedia page called '{topic}'. Try a more exact title."}
    r.raise_for_status()
    return {"title": r.json()["title"], "summary": r.json()["extract"][:600]}   # trimmed!


# 🆕 LONG-TERM MEMORY: a JSON file next to this script (survives restarts)
MEMORY_FILE = Path(__file__).with_name("memory.json")

def load_memories() -> list:
    if MEMORY_FILE.exists():
        return json.loads(MEMORY_FILE.read_text())
    return []

def remember(fact: str) -> dict:
    memories = load_memories()
    if fact not in memories:                      # don't store the same fact twice
        memories.append(fact)
        MEMORY_FILE.write_text(json.dumps(memories, indent=2))
    return {"saved": fact, "total_memories": len(memories)}

TOOL_FUNCTIONS = {"get_coordinates": get_coordinates, "get_weather": get_weather,
                  "wiki_summary": wiki_summary, "remember": remember}


# 🆕 SAFE DISPATCH: every failure becomes a message the model can read
def run_tool(call: dict) -> str:
    name = call["function"]["name"]
    if name not in TOOL_FUNCTIONS:                                 # ① made-up tool
        return json.dumps({"error": f"unknown tool '{name}'. Available: {list(TOOL_FUNCTIONS)}"})
    try:
        args = json.loads(call["function"]["arguments"])           # ② broken JSON args
    except json.JSONDecodeError:
        return json.dumps({"error": "arguments were not valid JSON"})
    try:
        result = TOOL_FUNCTIONS[name](**args)                      # ③ wrong args / tool crash
    except Exception as e:
        return json.dumps({"error": f"{name} failed: {type(e).__name__}: {e}"})
    return json.dumps(result)


MAX_STEPS = 8

# 🆕 the agent loop, wrapped in a function so we can call it once per user message
def run_agent(messages: list) -> str:
    for step in range(1, MAX_STEPS + 1):
        msg = llm(messages)
        messages.append(msg)
        tool_calls = msg.get("tool_calls") or []
        if not tool_calls:
            return msg["content"]
        for call in tool_calls:
            output = run_tool(call)
            print(f"   🔧 {call['function']['name']}({call['function']['arguments']})")
            messages.append({"role": "tool", "tool_call_id": call["id"], "content": output})
    return "(stopped: hit MAX_STEPS)"

# 🆕 SHORT-TERM MEMORY LIMIT: keep the system prompt + the last few user turns
KEEP_TURNS = 3

def trim_history(messages: list) -> list:
    user_positions = [i for i, m in enumerate(messages) if m["role"] == "user"]
    if len(user_positions) <= KEEP_TURNS:
        return messages
    cut = user_positions[-KEEP_TURNS]          # cut at a USER message, never between a tool call and its result
    return [messages[0]] + messages[cut:]

# 🆕 at start: load long-term memories INTO the system prompt
memories = load_memories()
memory_text = "\n".join(f"- {m}" for m in memories) or "- (nothing yet)"
print(f"📂 Loaded {len(memories)} memories from {MEMORY_FILE.name}")

messages = [{"role": "system", "content": SYSTEM_PROMPT + "\n\nWhat you know about the user:\n" + memory_text}]
print("💬 Chat started. Type 'quit' to stop.")
while True:
    user = input("\nYou: ").strip()
    if user.lower() in {"quit", "exit"}:
        break
    messages.append({"role": "user", "content": user})
    messages = trim_history(messages)
    answer = run_agent(messages)
    print(f"🤖 {answer}")
print(f"👋 Bye. Short-term memory is gone, but {MEMORY_FILE.name} keeps {len(load_memories())} facts.")
