"""
Module 1 · Phase 1.5 · O1: big observations — raw vs truncate vs search
Same question, 3 tool designs. Compare tokens, steps and answer quality.
"""
import json, os, sys
import httpx
from dotenv import load_dotenv

# ── 1. CONFIG ──
load_dotenv()
API_KEY = os.getenv("DEEPSEEK_API_KEY")
BASE_URL = os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com")
MODEL = os.getenv("DEEPSEEK_MODEL", "deepseek-chat")
if not API_KEY:
    sys.exit("❌ DEEPSEEK_API_KEY missing in .env")

MODE = "raw"            # 🧪 try: "raw" | "truncate" | "search"
MAX_CHARS = 3000        # page size for "truncate"

SYSTEM_PROMPT = """You answer questions about places using ONLY the Wikipedia tool results.
Do not use your own memory. Quote short phrases from the page as evidence.
If the page you have read so far doesn't contain the answer, keep reading or searching."""
QUESTION = "Who protested against the Eiffel Tower before it was built, and what did Guy de Maupassant supposedly do there?"

# ── 2. TOOLS ──
def fetch_page(topic: str) -> str:
    """Full plain-text Wikipedia article (can be HUGE)."""
    r = httpx.get("https://en.wikipedia.org/w/api.php", params={
        "action": "query", "prop": "extracts", "explaintext": 1,
        "titles": topic, "format": "json", "formatversion": 2},
        headers={"User-Agent": "zero-to-swarm-learning/0.1"}, timeout=20)
    r.raise_for_status()
    page = r.json()["query"]["pages"][0]
    if "extract" not in page:
        raise ValueError(f"no Wikipedia page called '{topic}'")
    return page["extract"]

# Design A: dump everything
def read_page_raw(topic: str) -> dict:
    return {"text": fetch_page(topic)}

# Design B: one window at a time + a marker that says how to get more
def read_page(topic: str, offset: int = 0) -> dict:
    text = fetch_page(topic)
    chunk = text[offset: offset + MAX_CHARS]
    end = offset + len(chunk)
    result = {"text": chunk, "showing": f"chars {offset}-{end} of {len(text)}"}
    if end < len(text):
        result["more"] = f"[truncated] call read_page again with offset={end} to continue"
    return result

# Design C: only the paragraphs that matter
def search_page(topic: str, query: str) -> dict:
    words = [w.lower() for w in query.split() if len(w) > 3]
    paragraphs = [p for p in fetch_page(topic).split("\n") if p.strip()]
    hits = [p for p in paragraphs if any(w in p.lower() for w in words)]
    return {"matches": [h[:600] for h in hits[:4]], "total_matches": len(hits)}

TOPIC = {"type": "string", "description": "Wikipedia page title, e.g. Eiffel Tower"}
DESIGNS = {
    "raw": (read_page_raw, {"name": "read_page_raw",
        "description": "Get the FULL text of a Wikipedia article.",
        "parameters": {"type": "object", "properties": {"topic": TOPIC}, "required": ["topic"]}}),
    "truncate": (read_page, {"name": "read_page",
        "description": f"Read a Wikipedia article {MAX_CHARS} characters at a time. Use offset to continue.",
        "parameters": {"type": "object", "properties": {"topic": TOPIC,
            "offset": {"type": "integer", "description": "Start position, default 0"}}, "required": ["topic"]}}),
    "search": (search_page, {"name": "search_page",
        "description": "Search inside a Wikipedia article; returns only paragraphs containing your keywords.",
        "parameters": {"type": "object", "properties": {"topic": TOPIC,
            "query": {"type": "string", "description": "Keywords, e.g. 'protest artists'"}}, "required": ["topic", "query"]}}),
}
func, schema = DESIGNS[MODE]
TOOLS = [{"type": "function", "function": schema}]
TOOL_FUNCTIONS = {schema["name"]: func}

# ── 3. LLM CALL ── (🆕 prints token usage)
total_prompt_tokens = 0

def llm(messages: list) -> dict:
    global total_prompt_tokens
    body = {"model": MODEL, "messages": messages, "tools": TOOLS, "temperature": 0}
    resp = httpx.post(f"{BASE_URL}/chat/completions",
                      headers={"Authorization": f"Bearer {API_KEY}"}, json=body, timeout=120)
    if resp.status_code >= 400:
        sys.exit(f"❌ API error {resp.status_code}: {resp.text[:300]}")
    data = resp.json()
    used = data["usage"]["prompt_tokens"]
    total_prompt_tokens += used
    print(f"   📊 this call: {used} prompt tokens")
    return data["choices"][0]["message"]

def run_tool(call: dict) -> str:
    name = call["function"]["name"]
    if name not in TOOL_FUNCTIONS:
        return json.dumps({"error": f"unknown tool '{name}'"})
    try:
        args = json.loads(call["function"]["arguments"])
        return json.dumps(TOOL_FUNCTIONS[name](**args))
    except Exception as e:
        return json.dumps({"error": f"{name} failed: {type(e).__name__}: {e}"})

# ── 4. LOOP + 5. LIMIT ──
MAX_STEPS = 10
messages = [{"role": "system", "content": SYSTEM_PROMPT}, {"role": "user", "content": QUESTION}]

print(f"🧪 MODE = {MODE}")
for step in range(1, MAX_STEPS + 1):
    print(f"\n━━━━ STEP {step} ━━━━")
    msg = llm(messages)
    messages.append(msg)
    tool_calls = msg.get("tool_calls") or []
    if not tool_calls:
        print("✅ ANSWER:", msg["content"])
        break
    for call in tool_calls:
        output = run_tool(call)
        print(f"🔧 {call['function']['name']}({call['function']['arguments']}) → {len(output)} chars")
        messages.append({"role": "tool", "tool_call_id": call["id"], "content": output})
else:
    print(f"\n⛔ hit MAX_STEPS ({MAX_STEPS})")

print(f"\n🏁 MODE={MODE} · steps={step} · TOTAL prompt tokens={total_prompt_tokens}")
