"""
Module 1 · Phase 1.3 · W4: survive failures + a 3rd tool (Wikipedia)   ✅ DONE (2026-12-18)
Native tool-calling travel agent: wiki_summary → get_coordinates → get_weather.
New vs W3: run_tool() safe dispatch (3 error doors), raise_for_status(), finish_reason
"length" check, error policy in the prompt. Breaks done: forecastX 404 (honest answer),
Zzyzx Tower (hallucination with tools → verifier).
"""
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
Use wiki_summary to look up places or landmarks you need facts about.
If a tool returns an error, try to fix your request once; if it still fails, tell the user honestly.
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


TOOL_FUNCTIONS = {"get_coordinates": get_coordinates, "get_weather": get_weather,
                  "wiki_summary": wiki_summary}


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


MAX_STEPS = 8                                                      # ── 5. LIMIT ──

messages = [
    {"role": "system", "content": SYSTEM_PROMPT},
    {"role": "user", "content": "I'm visiting the Eiffel Tower tomorrow. Which city is it in, and should I take an umbrella?"},
]

# ── 4. LOOP ──
for step in range(1, MAX_STEPS + 1):
    print(f"\n━━━━ STEP {step} ━━━━")
    msg = llm(messages)
    messages.append(msg)

    tool_calls = msg.get("tool_calls") or []
    if not tool_calls:
        print("✅ ANSWER:", msg["content"])
        break

    if msg.get("content"):
        print("💭", msg["content"])

    for call in tool_calls:
        output = run_tool(call)                                    # 🆕 never crashes
        print(f"🔧 {call['function']['name']}({call['function']['arguments']}) → {output[:200]}")
        messages.append({"role": "tool", "tool_call_id": call["id"], "content": output})
else:
    print(f"\n⛔ Stopped: hit MAX_STEPS ({MAX_STEPS})")

print(f"\n📨 messages in history: {len(messages)}")