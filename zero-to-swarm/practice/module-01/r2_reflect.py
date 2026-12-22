"""
Module 1 · Phase 1.6 · R2: plan → act → critique → fix   ✅ DONE (2026-12-22, file created by tutor, tested)
R1 + a CRITIC: when the agent has a draft, one extra LLM call (no tools, JSON mode) checks it
against the tool results. If not ok, the problems go back to the agent (max MAX_REVISIONS).
Break to try: SYSTEM_PROMPT = "You are a confident travel assistant. Answer quickly. Use tools
only for weather; for facts, use what you know." + the height/steps question → critic catches it.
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

def llm(messages: list, use_tools: bool = True, json_mode: bool = False) -> dict:
    body = {"model": MODEL, "messages": messages, "temperature": 0}
    if use_tools:
        body["tools"] = TOOLS
    if json_mode:                                                 # 🆕 force a JSON reply
        body["response_format"] = {"type": "json_object"}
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


# 🆕 PLANNER: think before acting (one call, no tools)
PLANNER_PROMPT = """You are a planner. Do NOT answer the question and do NOT call tools.
Break the user's question into a short numbered plan (max 5 steps).
Each step says which tool to use: wiki_summary(topic), get_coordinates(city),
get_weather(latitude, longitude). Mark steps that can run at the same time."""

def make_plan(question: str) -> str:
    msg = llm([{"role": "system", "content": PLANNER_PROMPT},
               {"role": "user", "content": question}], use_tools=False)
    return msg["content"]

# 🆕 CRITIC: check the draft before the user sees it (one call, no tools, JSON out)
CRITIC_PROMPT = """You are a strict reviewer. Compare the DRAFT ANSWER with the QUESTION and the TOOL RESULTS.
Reply ONLY in json like {"ok": true, "problems": []}.
Set ok to false if ANY of these is true:
- a part of the question is not answered
- the answer states a fact that is NOT in the tool results
- the answer treats something as real when the tool results could not confirm it exists"""

def critique(question: str, messages: list, draft: str) -> dict:
    tool_results = "\n".join(m["content"] for m in messages if m.get("role") == "tool")
    content = f"QUESTION:\n{question}\n\nTOOL RESULTS:\n{tool_results}\n\nDRAFT ANSWER:\n{draft}"
    msg = llm([{"role": "system", "content": CRITIC_PROMPT},
               {"role": "user", "content": content}], use_tools=False, json_mode=True)
    return json.loads(msg["content"])

QUESTION = "I'm visiting the Eiffel Tower and the Colosseum tomorrow. Which cities are they in, and where will I need an umbrella?"

MAX_STEPS = 10
MAX_REVISIONS = 1        # 🆕 how many times the critic may send it back

print("🗺️ PLAN:")
plan = make_plan(QUESTION)
print(plan)

messages = [
    {"role": "system", "content": SYSTEM_PROMPT + "\n\nFollow this plan:\n" + plan},
    {"role": "user", "content": QUESTION},
]
revisions = 0

for step in range(1, MAX_STEPS + 1):
    print(f"\n━━━━ STEP {step} ━━━━")
    msg = llm(messages)
    messages.append(msg)
    tool_calls = msg.get("tool_calls") or []

    if not tool_calls:                                     # a DRAFT answer, not final yet
        print("📝 DRAFT:", msg["content"])
        if revisions >= MAX_REVISIONS:
            print("\n✅ FINAL (revision limit reached)")
            break
        review = critique(QUESTION, messages, msg["content"])   # 🆕 reflect
        print("🔎 CRITIC:", review)
        if review.get("ok"):
            print("\n✅ FINAL (critic approved)")
            break
        revisions += 1
        messages.append({"role": "user", "content":           # 🆕 feed the critique back
            "A reviewer found problems with your answer: " + "; ".join(review.get("problems", []))
            + ". Fix them (use tools if needed) and answer again."})
        continue

    for call in tool_calls:
        output = run_tool(call)
        print(f"🔧 {call['function']['name']}({call['function']['arguments']}) → {output[:120]}")
        messages.append({"role": "tool", "tool_call_id": call["id"], "content": output})
else:
    print(f"\n⛔ hit MAX_STEPS ({MAX_STEPS})")
