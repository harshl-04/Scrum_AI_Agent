import json
from utlis.json_parser import parse_json

from services.llm import llm
from graph.state import ScrumState
from prompts.backlog_prompt import BACKLOG_AGENT_PROMPT


class backlog_agent:

    def execute(self, state: ScrumState) -> ScrumState:

        print("\n============= Backlog Agent =============")

        prompt = f"""
{BACKLOG_AGENT_PROMPT}

Goal:
{state["goal"]}

Scope:
{state["scope"]}

Requirements:
{state["requirements"]}

Non Functional Requirements:
{state["non_functional_requirements"]}

Constraints:
{state["constraints"]}

Dependencies:
{state["dependencies"]}

Personas:
{state["personas"]}

Clarifications:
{state["clarifications"]}

Assumptions:
{state["assumptions"]}
"""

        response = llm.invoke(prompt)

        try:

            result = parse_json(response.content)

            state["epics"] = result.get("epics", [])

            print("\n========== GENERATED BACKLOG ==========")
            print(json.dumps(state["epics"], indent=4))
            print("=======================================\n")

        except Exception as e:

            print("Backlog generation failed")
            print(e)

            state["epics"] = []

        # Wait for user approval
        state["approved"] = False

        state["response"] = {
            "message": "Backlog generated successfully. Do you want to create Jira issues? (yes/no)",
            "confidence_score": state["confidence_score"],
            "confidence_reason": state["confidence_reason"],
            "assumptions": state["assumptions"],
            "epics": state["epics"]
        }

        # Pause graph and wait for approval
        state["pending_action"] = "jira"
        state["current_step"] = "waiting_for_user"

        # print("Backlog generated successfully.")
        # print("=========================================\n")

        return state

backlog_agent = backlog_agent()