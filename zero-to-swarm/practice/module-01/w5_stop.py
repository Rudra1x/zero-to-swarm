"""
Module 1 · Phase 1.4 · W5: stop conditions   ✅ DONE (2026-12-20)
Same 3-tool travel agent as W4, plus 5 ways to stop:
① done (no tool_calls) ② loop detector (MAX_REPEATS) ③ errors in a row (MAX_ERRORS)
④ MAX_STEPS ⑤ graceful exit (one last call with tools OFF) + stop_reason.
Break done: forecastX + no error policy + insistent user → LOOP blocked at step 4
→ too_many_errors → honest best-effort answer.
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

def llm(messages: list, use_tools: bool = True)-> dict:
    body = {"model": MODEL, "messages": messages, "temperature":0}
    if use_tools:
        body["tools"] = TOOLS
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

QUESTION = "I'm visiting the Eiffel Tower tomorrow. Which city is it in, and should I take an umbrella?"

# ── 5. LIMITS (🆕 more than one!) ──
MAX_STEPS = 8          # step budget
MAX_REPEATS = 2        # same tool + same args more than this → loop
MAX_ERRORS = 3         # this many tool errors in a row → give up

messages = [
    {"role": "system", "content": SYSTEM_PROMPT},
    {"role": "user", "content": QUESTION},
]

seen = {}              # 🆕 (tool name, arguments) → how many times called
errors_in_a_row = 0    # 🆕
stop_reason = None     # 🆕 WHY did we stop? "done" | "max_steps" | "too_many_errors"

# ── 4. LOOP ──
for step in range(1, MAX_STEPS + 1):
    print(f"\n━━━━ STEP {step} ━━━━")
    msg = llm(messages)
    messages.append(msg)

    tool_calls = msg.get("tool_calls") or []
    if not tool_calls:
        stop_reason = "done"                                       # 🆕 ① natural stop
        print("✅ ANSWER:", msg["content"])
        break

    if msg.get("content"):
        print("💭", msg["content"])

    for call in tool_calls:
        key = (call["function"]["name"], call["function"]["arguments"])
        seen[key] = seen.get(key, 0) + 1
        if seen[key] > MAX_REPEATS:                                # 🆕 ② loop detector
            output = json.dumps({"error": f"LOOP: you called {key[0]} with these exact arguments "
                                          f"{MAX_REPEATS} times already. Don't repeat it. Change approach "
                                          f"or answer with what you have."})
        else:
            output = run_tool(call)

        if output.startswith('{"error"'):                          # 🆕 ③ error budget
            errors_in_a_row += 1
        else:
            errors_in_a_row = 0
        print(f"🔧 {key[0]}({key[1]}) → {output[:160]}")
        messages.append({"role": "tool", "tool_call_id": call["id"], "content": output})

    if errors_in_a_row >= MAX_ERRORS:
        stop_reason = "too_many_errors"
        print(f"\n🧯 {errors_in_a_row} errors in a row → stopping")
        break
else:
    stop_reason = "max_steps"                                      # ④ budget ran out
    print(f"\n⛔ hit MAX_STEPS ({MAX_STEPS})")

# 🆕 ⑤ GRACEFUL EXIT: never leave the user with nothing
if stop_reason != "done":
    messages.append({"role": "user", "content":
        "Stop using tools now. Give your best final answer with what you have, "
        "and clearly say what you could not find out."})
    final = llm(messages, use_tools=False)                         # tools OFF → it must answer
    print("🟡 BEST-EFFORT ANSWER:", final["content"])

print(f"\n🏁 stop_reason = {stop_reason} · steps = {step} · messages = {len(messages)}")
