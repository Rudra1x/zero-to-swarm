import json, os, sys
import httpx
from dotenv import load_dotenv
import requests

load_dotenv()
API_URL = "https://api.deepseek.com/chat/completions"
API_KEY = os.getenv("DEEPSEEK_API_KEY")
BASE_URL = os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com")
MODEL = os.getenv("DEEPSEEK_MODEL", "deepseek-chat")
if not API_KEY:
    sys.exit("DEEPSEEK_API_KEY missing in .env")

MAX_STEPS = 1
CITY_URL = "https://geocoding-api.open-meteo.com/v1/search"
FX_URL = "https://api.frankfurter.dev/v1/latest"

def find_city(name: str) -> dict:
    r = requests.get(CITY_URL, params={"name": name, "count": 1}, timeout=10)
    r.raise_for_status()
    data = r.json()
    results = data.get("results")
    if not results:
        return {"error": f"city not found: {name}"}
    c = results[0]
    return {
        "name": c.get("name"),
        "country": c.get("country"),
        "country_code": c.get("country_code"),
        "timezone": c.get("timezone"),
    } 

def convert(amount: float, from_currency: str, to_currency: str) -> dict:
    r = requests.get(
        FX_URL,
        params={"amount": amount, "from": from_currency, "to": to_currency},
        timeout=10,
    )
    r.raise_for_status()
    data = r.json()
    rate = data.get("rates", {}).get(to_currency.upper())
    if rate is None:
        return {"error": f"no rate for {to_currency}"}
    return {
        "amount": data.get("amount"),
        "from": data.get("base"),
        "to": to_currency.upper(),
        "converted": rate,
        "date": data.get("date"),
    }
TOOL_SCHEMAS = [
    {
        "type": "function",
        "function": {
            "name": "find_city",
            "description": "Look up a city and return its country and timezone.",
            "parameters": {
                "type": "object",
                "properties": {
                    "name": {"type": "string", "description": "City name, e.g. Tokyo"}
                },
                "required": ["name"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "convert",
            "description": "Convert an amount of money between two currencies.",
            "parameters": {
                "type": "object",
                "properties": {
                    "amount": {"type": "number", "description": "Amount to convert"},
                    "from_currency": {"type": "string", "description": "3-letter code, e.g. USD"},
                    "to_currency": {"type": "string", "description": "3-letter code, e.g. JPY"},
                },
                "required": ["amount", "from_currency", "to_currency"],
            },
        },
    },
]

TOOL_FUNCTIONS = {
    "find_city": find_city,
    "convert": convert,
}

def run_tool(name: str, arguments: str) -> str:
    fn = TOOL_FUNCTIONS.get(name)
    if fn is None:
        return json.dumps({"error": f"unknown tool: {name}"})
    try:
        args = json.loads(arguments) if arguments else {}
    except json.JSONDecodeError as e:
        return json.dumps({"error": f"bad json: {e}"})
    try:
        result = fn(**args)
    except Exception as e:
        return json.dumps({"error": f"{type(e).__name__}: {e}"})
    return json.dumps(result)

def call_llm(messages: list, use_tools: bool = True):
    payload = {
        "model": MODEL,
        "messages": messages,
    }
    if use_tools:
        payload["tools"] = TOOL_SCHEMAS
    r = requests.post(
        API_URL,
        headers={
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json",
        },
        json=payload,
        timeout=60,
    )
    r.raise_for_status()
    return r.json()
def main():
    messages = [
        {"role": "system", "content": "You are a helpful assistant. Use the tools to answer questions about cities and currency."},
        {"role": "user", "content": "I'm visiting Zzyzxqq and Bangkok with 1000 USD for each. Which country is each city in, and how much local money do I get?"},
    ]

    stop_reason = None
    errors_in_a_row = 0

    for step in range(MAX_STEPS):
        resp = call_llm(messages, use_tools=True)
        choice = resp["choices"][0]
        msg = choice["message"]
        finish_reason = choice.get("finish_reason")

        if finish_reason == "length":
            stop_reason = "length"
            break

        messages.append(msg)          # assistant msg BEFORE tool msgs

        tool_calls = msg.get("tool_calls")
        if not tool_calls:            # done = no tool_calls
            stop_reason = "done"
            print(msg.get("content"))
            break

        for tc in tool_calls:
            fn_name = tc["function"]["name"]
            result = run_tool(fn_name, tc["function"]["arguments"])
            if result.startswith('{"error"'):
                errors_in_a_row += 1
            else:
                errors_in_a_row = 0
            messages.append({
                "role": "tool",
                "tool_call_id": tc["id"],
                "content": result,
            })

        if errors_in_a_row >= 3:
            stop_reason = "errors_in_a_row"
            break
    else:
        stop_reason = "max_steps"

    if stop_reason != "done":
        final = call_llm(messages, use_tools=False)   # graceful exit, tools OFF
        print(final["choices"][0]["message"].get("content"))

    print("stop_reason:", stop_reason)
if __name__ == "__main__":
    main()