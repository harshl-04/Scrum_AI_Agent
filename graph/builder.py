from langgraph.graph import StateGraph, START, END

from graph.state import ScrumState
from graph.router import route_after_orchestrator

from services.postgres import checkpointer

# Agents
from agents.scrum_master_agent_orchestrator import scrum_master_agent_orchestrator
from agents.input_agent import input_agent
from agents.requirement_agent import requirement_agent
from agents.clarification_agent import clarification_agent
from agents.backlog_agent import backlog_agent
from agents.jira_agent import jira_agent
from agents.general_response_agent import general_response_agent


# Create the state graph
builder = StateGraph(ScrumState)

# Nodes
builder.add_node("orchestrator", scrum_master_agent_orchestrator.execute)
builder.add_node("input", input_agent.execute)
builder.add_node("requirement", requirement_agent.execute)
builder.add_node("clarification", clarification_agent.execute)
builder.add_node("backlog", backlog_agent.execute)
builder.add_node("jira", jira_agent.execute)
builder.add_node("general_response", general_response_agent.execute)

# Edges
builder.add_edge(START, "orchestrator")
builder.add_conditional_edges("orchestrator", route_after_orchestrator)

builder.add_edge("input", "orchestrator")
builder.add_edge("requirement", "orchestrator")
builder.add_edge("clarification", "orchestrator")
builder.add_edge("backlog", "orchestrator")
builder.add_edge("jira", "orchestrator")
builder.add_edge("general_response", "orchestrator")

# Compile Graph
graph = builder.compile(checkpointer=checkpointer)

