from loguru import logger
from graph.state import ScrumState

class scrum_master_agent_orchestrator:

    def execute(self, state: ScrumState) -> ScrumState:
        logger.info("=" * 60)
        logger.info("Scrum Master Orchestrator")
        logger.info(f"Current step: {state['current_step']}")
        logger.info(f"Intent      : {state['intent']}")
        logger.info("=" * 60)

        if state.get("pending_action") == "jira":
            answer = state.get("raw_input", "").strip().lower()

            if answer in ["yes", "y"]:
                state["approved"] = True
                state["pending_action"] = ""
                state["current_step"] = "jira"
           
            elif answer in ["no", "n"]:
                state["approved"] = False
                state["pending_action"] = ""
                state["current_step"] = "end"
            
            else:
                state["response"] = (
                    "Please answer 'yes' or 'no'."
                )
                state["pending_action"] = "jira"
                state["current_step"] = "waiting_for_user"


        return state

scrum_master_agent_orchestrator = scrum_master_agent_orchestrator()
        