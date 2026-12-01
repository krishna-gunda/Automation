from langgraph.graph import END, StateGraph

from app.agents.router import route_intent
from app.agents.state import AgentState
from app.agents.tool_boundary import execute_read_only_or_prepare_approval


def build_agent():
    graph = StateGraph(AgentState)
    graph.add_node("route_intent", route_intent)
    graph.add_node("tool_boundary", execute_read_only_or_prepare_approval)
    graph.set_entry_point("route_intent")
    graph.add_edge("route_intent", "tool_boundary")
    graph.add_edge("tool_boundary", END)
    return graph.compile()


agent = build_agent()


def run_agent(message: str) -> AgentState:
    return agent.invoke({"message": message})
