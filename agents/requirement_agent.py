import json
from utlis.json_parser import parse_json

from services.llm import llm
from graph.state import ScrumState
from prompts.requirement_prompt import REQUIREMENT_AGENT_PROMPT

class requirement_agent:

    def execute(self, state: ScrumState) -> ScrumState:

        print("\n============= Requirement Agent =============")

        requirement = state.get("parsed_text", "")

        prompt = f"""
        {REQUIREMENT_AGENT_PROMPT}
        Requirement: {requirement}
        """

        response = llm.invoke(prompt)
        print("========== RAW REQUIREMENT RESPONSE ==========")
        print(response.content)
        print("==============================================")

        try:
            result = parse_json(response.content)

            state["goal"] = result.get("goal", "")
            state["scope"] = result.get("scope", "")
            state["requirements"] = result.get("functional_requirements", [])
            state["non_functional_requirements"] = result.get("non_functional_requirements", [])
            state["constraints"] = result.get("constraints", [])
            state["dependencies"] = result.get("dependencies", [])
            state["personas"] = result.get("personas", [])
            state["gaps"] = result.get("gaps", [])
            
            # Normalize gaps
            for gap in state["gaps"]:
                gap.setdefault("status", "PENDING")
                gap.setdefault("assumption", "")

            print("\n========== Requirement Summary ==========")
            print(f"Goal         : {state['goal']}")
            print(f"Scope        : {state['scope']}")
            print(f"Requirements : {len(state['requirements'])}")
            print(f"Gaps         : {len(state['gaps'])}")

            if state["gaps"]:
                print("\nMissing Information:")
                for gap in state["gaps"]:
                    print(f"- {gap['topic']} ({gap['status']})")

            print("=========================================\n")

            # Initialize clarification workflow
            state["clarifications"] = []
            state["current_question_index"] = 0
            state["assumptions"] = []
            state["confidence_score"] = 0.0
            state["confidence_reason"] = []
            state["clarification_complete"] = False

            state["current_step"] = "clarification"

        except Exception as e:

            print("Requirement extraction failed")
            print(e)

            state["response"] = (
                "I couldn't understand the requirement. "
                "Please rephrase it or provide more details."
            )

            state["current_step"] = "end"
        
        return state

requirement_agent = requirement_agent()