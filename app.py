from uuid import uuid4

from graph.builder import graph

initial_state = {
    "session_id": str(uuid4()),
    "raw_input": "",
    "parsed_text": "",
    "source_type": "text",

    "intent": "",
    "current_step": None,

    "goal": "",
    "scope": "",

    "requirements": [],
    "non_functional_requirements": [],
    "constraints": [],
    "dependencies": [],
    "personas": [],

    "clarifications": [],
    "current_question_index": 0,
    "assumptions": [],
    "confidence_score": 0.0,
    "confidence_reason": [],
    "clarification_complete": False,
    "gaps": [],

    "epics": [],

    "approved": False,
    "response": "",
    "pending_action": ""
}

thread_id = "demo-thread"

config = {
    "configurable": {
        "thread_id": thread_id
    }
}

print("\n===== AI Scrum Master =====\n")

while True:

    user_input = input("You: ")

    if user_input.lower() in ["exit", "quit"]:
        break

    initial_state["raw_input"] = user_input

    if initial_state.get("current_step") == "waiting_for_user":

        if initial_state["pending_action"] == "clarification":
            initial_state["current_step"] = "clarification"

        elif initial_state["pending_action"] == "approval":
            initial_state["current_step"] = "jira"

    elif initial_state.get("current_step") == "end":

        initial_state["current_step"] = None
        initial_state["intent"] = ""
        initial_state["response"] = ""

    result = graph.invoke(
        initial_state,
        config=config
    )

    print("\nAssistant:")
    print(result.get("response"))

    initial_state = result