"""
Module 1 · Phase 1.2: Python toolkit drill
5 tools used in react_agent.py. PREDICT each output before running!
"""
import json

print("── 1) splitlines / strip / startswith ──")
# WHERE: parse_action() goes through the model's reply line by line
text = "Thought: check users\n  Action: {\"url\": \"/users\"}\n"
lines = text.splitlines()           # string → list of lines
print(lines)                        # PREDICT A
for line in lines:
    print(line.strip().startswith("Action:"))   # PREDICT B (one per line)


print("\n── 2) split(sep, 1) ──")
# WHERE: cut everything AFTER "Action:" to get the JSON
line = 'Action: {"url": "/users"}'
parts = line.split("Action:", 1)    # split at the FIRST "Action:" only
print(parts)                        # PREDICT C
print(parts[1].strip())             # PREDICT D


print("\n── 3) json.loads / json.dumps ──")
# WHERE: the Action is JSON *text* → we need a dict. The result is a dict → we need text.
raw = '{"tool": "http_get", "input": {"url": "/users"}}'
action = json.loads(raw)            # text → dict
print(type(raw), type(action))      # PREDICT E
print(action["input"]["url"])       # PREDICT F
back = json.dumps({"status": 200})  # dict → text
print(back, type(back))             # PREDICT G


print("\n── 4) try / except / else ──")
# WHERE: the model may write broken JSON. Don't crash; turn it into an error message.
for raw in ['{"url": "/users"}', '{"url": /users}']:     # 2nd one is broken JSON
    try:
        data = json.loads(raw)          # might fail
    except json.JSONDecodeError:
        print("❌ broken JSON")         # runs ONLY if try failed
    else:
        print("✅ parsed:", data)       # runs ONLY if try succeeded
# PREDICT H (two lines)


print("\n── 5) dict.get() vs dict[key] ──")
# WHERE: action.get("tool") doesn't crash if the model forgot the "tool" key
action = {"input": {"url": "/users"}}       # "tool" is missing!
print(action.get("tool"))                   # PREDICT I
print(action.get("tool") in {"http_get": 1})  # PREDICT J
print(action["tool"])                       # PREDICT K (careful!)