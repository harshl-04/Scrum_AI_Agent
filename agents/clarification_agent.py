import json
from utlis.json_parser import parse_json

from services.llm import llm
from graph.state import ScrumState
from prompts.clarification_prompt import CLARIFICATION_AGENT_PROMPT
from prompts.answer_validation_prompt import ANSWER_VALIDATION_PROMPT

class clarification_agent:

    def execute(self, state: ScrumState) -> ScrumState:

        print("\n============= Clarification Agent =============")
        
        # Find the first pending gap
        current_gap = None

        for gap in state["gaps"]:
            if gap["status"] == "PENDING":
                current_gap = gap
                break       

        if state["clarifications"]:

            current = state["clarifications"][state["current_question_index"]]

            if current["status"] == "PENDING":

                answer = state.get("raw_input", "").strip()

                if answer:

                    validation_prompt = f"""
                    {ANSWER_VALIDATION_PROMPT}

                    Question:
                    {current["question"]}

                    User Answer:
                    {answer}
                    """

                    validation = llm.invoke(validation_prompt)

                    result = parse_json(validation.content)

                    status = result.get("status", "INVALID")

                    if status == "ANSWERED":

                        current["status"] = "ANSWERED"
                        current["answer"] = answer

                        if current_gap:
                            current_gap["status"] = "ANSWERED"
                            current_gap["answer"] = answer

                    elif status == "ASSUMED":

                        prompt = f"""
                        {CLARIFICATION_AGENT_PROMPT}

                        Goal:
                        {state["goal"]}

                        Scope:
                        {state["scope"]}

                        Requirements:
                        {state["requirements"]}

                        Current Gap:
                        {current_gap["topic"]}

                        The user could not answer this clarification question.

                        Do NOT ask another question.

                        Generate ONLY:

                        {{
                            "assumption": ""
                        }}
                        """

                        response = llm.invoke(prompt)

                        result = parse_json(response.content)

                        assumption = result.get("assumption", "")

                        current["status"] = "ASSUMED"
                        current["assumption"] = assumption

                        state["assumptions"].append(assumption)

                        if current_gap:
                            current_gap["status"] = "ASSUMED"
                            current_gap["assumption"] = assumption

                    else:

                        state["response"] = (
                            "I couldn't understand your answer. "
                            "Could you please answer the question more clearly?"
                        )

                        state["current_step"] = "waiting_for_user"

                        return state
        remaining_gaps = [
            gap
            for gap in state["gaps"]
            if gap["status"] == "PENDING"
        ]

        if not remaining_gaps:

            state["clarification_complete"] = True

            state["confidence_score"] = self.calculate_confidence(state)

            state["confidence_reason"] = self.generate_confidence_reason(state)

            state["current_step"] = "backlog"

            print("\nClarification completed")
            print(f"Confidence Score : {state['confidence_score']}%")

            for reason in state["confidence_reason"]:
                print(f"- {reason}")

            print()

            return state
                
        prompt = f"""
        {CLARIFICATION_AGENT_PROMPT}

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

        Remaining Gaps:
        {remaining_gaps}

        Clarification History:
        {state["clarifications"]}
        """
        response = llm.invoke(prompt)

        print("========== RAW CLARIFICATION RESPONSE ==========")
        print(response.content)
        print("===============================================")
        
        try:
            result = parse_json(response.content)
            question = result.get("question", "")
            print(f"Next Question : {question}")
        except Exception as e:
            print("Clarification generation failed")
            print(e)
            state["clarification_complete"] = True
            state["confidence_score"] = self.calculate_confidence(state)
            state["confidence_reason"] = self.generate_confidence_reason(state)
            state["current_step"] = "backlog"
            return state

        if question == "":
            state["clarification_complete"] = True

            state["confidence_score"] = self.calculate_confidence(state)

            state["confidence_reason"] = self.generate_confidence_reason(state)

            state["current_step"] = "backlog"

            return state
        
        state["clarifications"].append({
            "topic": current_gap["topic"],
            "question": question,
            "answer": "",
            "status": "PENDING",
            "assumption": ""
        })

        state["current_question_index"] = (len(state["clarifications"]) - 1)

        state["response"] = question

        state["pending_action"] = "clarification"
        state["current_step"] = "waiting_for_user"

        return state

    def calculate_confidence(self, state: ScrumState) -> float:
        """
        Confidence is based on how complete the requirement is after
        the clarification process.
        """

        score = 0

        # Core requirement information
        if state.get("goal"):
            score += 25

        if state.get("scope"):
            score += 20

        if state.get("personas"):
            score += 10

        # Gap resolution
        total_gaps = len(state.get("gaps", []))

        if total_gaps == 0:
            score += 45

        else:

            answered = sum(
                1
                for gap in state["gaps"]
                if gap["status"] == "ANSWERED"
            )

            assumed = sum(
                1
                for gap in state["gaps"]
                if gap["status"] == "ASSUMED"
            )

            score += (answered / total_gaps) * 45
            score += (assumed / total_gaps) * 35

        return round(min(score, 100), 2)

    def generate_confidence_reason(self, state: ScrumState) -> list:

        reasons = []

        if state.get("goal"):
            reasons.append("Goal identified.")

        if state.get("scope"):
            reasons.append("Scope identified.")

        if state.get("personas"):
            reasons.append("Target users identified.")

        answered = sum(
            1
            for gap in state["gaps"]
            if gap["status"] == "ANSWERED"
        )

        assumed = sum(
            1
            for gap in state["gaps"]
            if gap["status"] == "ASSUMED"
        )

        pending = sum(
            1
            for gap in state["gaps"]
            if gap["status"] == "PENDING"
        )

        if answered:
            reasons.append(f"{answered} clarification(s) answered.")

        if assumed:
            reasons.append(f"{assumed} clarification(s) assumed.")

        if pending:
            reasons.append(f"{pending} clarification(s) pending.")

        if pending == 0:
            reasons.append("All identified gaps have been resolved.")

        return reasons


clarification_agent = clarification_agent()