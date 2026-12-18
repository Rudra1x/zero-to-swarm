"""
Module 1 · Phase 1.3 · W3: the native loop, "no tool_calls = done"   ✅ DONE (2026-12-18)
Travel agent with 2 tools: get_coordinates → get_weather (Open-Meteo, no key).
New vs W2: for-loop + exit door (no tool_calls) + MAX_STEPS + for…else.
Fix done: get_weather returns labeled now/today/tomorrow (ACI) instead of parallel lists.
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

def get_coordinates(city: str) -> dict:
    r = httpx.get("https://geocoding-api.open-meteo.com/v1/search",
                  params={"name": city, "count": 1}, timeout=20)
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

TOOL_FUNCTIONS = {"get_coordinates": get_coordinates, "get_weather": get_weather}

MAX_STEPS = 6                                          # ── 5. LIMIT ──

messages = [
    {"role": "system", "content": SYSTEM_PROMPT},
    {"role": "user", "content": "Should I carry an umbrella in Tokyo tomorrow?"},
]

# ── 4. LOOP ──
for step in range(1, MAX_STEPS + 1):
    print(f"\n━━━━ STEP {step} ━━━━")
    msg = llm(messages)
    messages.append(msg)                               # remember what it said (+ its tool_calls)

    tool_calls = msg.get("tool_calls") or []
    if not tool_calls:                                 # 🆕 the exit door: no tool requested = final answer
        print("✅ ANSWER:", msg["content"])
        break

    if msg.get("content"):
        print("💭", msg["content"])                    # the model's "thought" (may be empty)

    for call in tool_calls:                            # same as W2
        name = call["function"]["name"]
        args = json.loads(call["function"]["arguments"])
        result = TOOL_FUNCTIONS[name](**args)
        print(f"🔧 {name}({args}) → {result}")
        messages.append({"role": "tool", "tool_call_id": call["id"], "content": json.dumps(result)})
else:
    print(f"\n⛔ Stopped: hit MAX_STEPS ({MAX_STEPS})")

print(f"\n📨 messages in history: {len(messages)}")
