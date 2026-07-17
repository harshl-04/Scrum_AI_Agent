from graph.state import ScrumState
from langgraph.graph import END

# After Orchestrator

def route_after_orchestrator(state: ScrumState) -> str:
    current_step = state.get("current_step")

    if current_step == None:
        return "input"
    elif current_step == "end":
        return END

    routes = {
        "input": "input",
        "requirement": "requirement",
        "clarification": "clarification",
        "backlog": "backlog",
        "jira": "jira",
        "general_response": "general_response",
        "end": END,
        "waiting_for_user": END,
    }

    return routes.get(current_step, END)

# After Input Agent

def route_after_input(state: ScrumState) -> str:
     return "orchestrator"


# After Requirement Agent

def route_after_requirement(state: ScrumState) -> str:
     return "orchestrator"


# After Clarification Agent

def route_after_clarification(state: ScrumState) -> str:
     return "orchestrator"

# After Backlog Agent

def route_after_backlog(state: ScrumState) -> str:
     return "orchestrator"


# After Jira Agent

def route_after_jira(state: ScrumState) -> str:
     return "orchestrator"
