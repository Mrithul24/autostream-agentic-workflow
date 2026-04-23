from agent.graph import graph

state = {
    "user_input": "",
    "intent": "",
    "response": "",
    "name": None,
    "email": None,
    "platform": None,
    "lead_ready": False,
    "missing_field": None
}

print("🚀 AutoStream Agent Ready\n")

while True:
    user = input("You: ").strip()

    if user.lower() in ["exit", "quit", "bye"]:
        print("Bot: Goodbye! 👋")
        break

    if not user:
        continue

    state["user_input"] = user

    
    if state.get("missing_field"):
        state["intent"] = "high_intent"

    state = graph.invoke(state)
    print(f"Bot: {state['response']}\n")
