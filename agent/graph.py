from langgraph.graph import StateGraph, END
from agent.state import AgentState
from agent.nodes import intent_node, rag_node, lead_node, tool_node

def intent_router(state):
    if state["intent"] == "high_intent":
        return "lead"
    else:
        return "rag"

def lead_router(state):
    if state["lead_ready"]:
        return "tool"
    else:
        return "end"  # ask for missing field, wait for next turn

builder = StateGraph(AgentState)

builder.add_node("intent", intent_node)
builder.add_node("rag", rag_node)
builder.add_node("lead", lead_node)
builder.add_node("tool", tool_node)

builder.set_entry_point("intent")

builder.add_conditional_edges("intent", intent_router, {
    "lead": "lead",
    "rag": "rag"
})

builder.add_conditional_edges("lead", lead_router, {
    "tool": "tool",
    "end": END
})

builder.add_edge("rag", END)
builder.add_edge("tool", END)

graph = builder.compile()
