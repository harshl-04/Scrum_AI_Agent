from services.llm import llm
from graph.state import ScrumState
from prompts.general_response_prompty import GENERAL_RESPONSE_AGENT_PROMPT

class general_response_agent:

    def execute(self, state: ScrumState) -> ScrumState:
        print("\n============ General Response Agent =============")

        prompt = f"""
        {GENERAL_RESPONSE_AGENT_PROMPT}
        User Input: {state.get("raw_input", "")}
        """
        response = llm.invoke(prompt)
        
        state["response"] = response.content

        state["current_step"] = "end"

        print("General response generated")
        print("===============================\n")
        return state

general_response_agent = general_response_agent()
