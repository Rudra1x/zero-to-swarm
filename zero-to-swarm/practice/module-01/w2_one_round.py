# 🆕 the REAL functions (they run on YOUR machine and call real free APIs, no key needed)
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
    return {"now_temp_c": d["current"]["temperature_2m"],
            "now_wind_kmh": d["current"]["wind_speed_10m"],
            "days": d["daily"]["time"],
            "rain_chance_pct": d["daily"]["precipitation_probability_max"],
            "max_temp_c": d["daily"]["temperature_2m_max"]}

TOOL_FUNCTIONS = {"get_coordinates": get_coordinates, "get_weather": get_weather}

messages = [
    {"role": "system", "content": SYSTEM_PROMPT},
    {"role": "user", "content": "Should I carry an umbrella in Tokyo tomorrow?"},
]

# CALL 1: the model asks for a tool
msg = llm(messages)
messages.append(msg)                                   # 🆕 keep the assistant msg WITH its tool_calls

for call in msg.get("tool_calls") or []:               # 🆕 can be several calls
    name = call["function"]["name"]
    args = json.loads(call["function"]["arguments"])   # 🆕 STRING → dict
    result = TOOL_FUNCTIONS[name](**args)              # same router idea as before
    print(f"🔧 {name}({args}) → {result}")
    messages.append({                                  # 🆕 one answer per call
        "role": "tool",
        "tool_call_id": call["id"],                    # 🆕 the ticket number
        "content": json.dumps(result),                 # must be a string
    })

# CALL 2: the model sees the result and continues
msg2 = llm(messages)
print("\n🧠 content:", msg2.get("content"))
print("🧠 tool_calls:", [(c["function"]["name"], c["function"]["arguments"])
                        for c in msg2.get("tool_calls") or []])