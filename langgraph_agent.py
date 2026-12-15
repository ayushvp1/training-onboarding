import os
from typing import TypedDict

from openai import OpenAI
from langgraph.graph import StateGraph, END


class AgentState(TypedDict):
    input: str
    intent: str
    output: str


client = OpenAI(
    base_url=os.getenv("LLM_BASE_URL", "http://localhost:4000/v1"),
    api_key=os.getenv("LLM_API_KEY", "sk-local"),
)

MODEL = os.getenv("LLM_MODEL", "local-llama")


def classify(state: AgentState):
    text = state["input"].lower()
    intent = "order_status" if "order" in text and "status" in text else "general"
    return {"intent": intent}


def tool_call(state: AgentState):
    if state["intent"] == "order_status":
        return {"output": "Order status tool: This is a mock order-status response."}
    return {"output": ""}


def respond(state: AgentState):
    if state["output"]:
        return {}

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": "You are a helpful support assistant."},
            {"role": "user", "content": state["input"]},
        ],
    )
    return {"output": response.choices[0].message.content or ""}


workflow = StateGraph(AgentState)
workflow.add_node("classify", classify)
workflow.add_node("tool_call", tool_call)
workflow.add_node("respond", respond)

workflow.set_entry_point("classify")
workflow.add_edge("classify", "tool_call")
workflow.add_edge("tool_call", "respond")
workflow.add_edge("respond", END)

agent = workflow.compile()


if __name__ == "__main__":
    result = agent.invoke({
        "input": "Can you check my order status?",
        "intent": "",
        "output": "",
    })
    print(result["output"])
