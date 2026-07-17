import json
from utlis.json_parser import parse_json

from services.llm import llm
from graph.state import ScrumState
from prompts.input_prompt import INPUT_AGENT_PROMPT

class input_agent:

    def execute(self, state: ScrumState) -> ScrumState:
        
        # User is answering a clarification question
        if state.get("current_step") == "clarification":
            return state

        print("\n============= Input Agent =============")

        user_input = state.get("raw_input", "")

        prompt = f"""
        {INPUT_AGENT_PROMPT}

        User Input: {user_input}
        """

        response = llm.invoke(prompt)
        print("========== RAW LLM RESPONSE ==========")
        print(response.content)
        print("======================================")

        try:
            result = parse_json(response.content)

            state["intent"] = result.get("intent", "").strip().upper()
            state["parsed_text"] = result.get("parsed_text", "")
        except Exception as e:
            print("Error parsing response:")
            print(e)
            state["intent"] = "GENERAL"
            state["parsed_text"] = user_input
        
        if state["intent"] == "SCRUM":
            state["current_step"] = "requirement"
        else:
            state["current_step"] = "general_response"  
        
        print(f"Intent       : {state['intent']}")
        print(f"Next Step    : {state['current_step']}")
        print("===============================\n")

        return state

input_agent = input_agent()