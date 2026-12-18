MAX_STEPS = 8

messages = [
    {"role": "system", "content": SYSTEM_PROMPT},
    {"role": "user", "content": "Find bugs in the orders API."},
]

for step in range(1, MAX_STEPS+1):
    print("STEP", step)
    reply = llm(messages)
    print(reply)
    messages.append({"role": "assistant", "content": reply})

    action = parse_action(reply)
    result = TOOL_FUNCTIONS[action["tool"]](**action["input"])
    observation = json.dumps(result)
    print("observation:", observation)
    messages.append({"role": "user", "content": f"Observation: {observation}"})
    