from typing import TypedDict


class ScrumState(TypedDict):

    session_id: str

    raw_input: str

    parsed_text: str

    source_type: str

    intent: str

    current_step: str

    goal: str

    scope: str

    personas: list

    requirements: list

    non_functional_requirements: list

    constraints: list

    dependencies: list

    clarifications: list

    gaps: list

    pending_action: str

    current_question_index: int

    assumptions: list

    confidence_score: float

    confidence_reason: list

    clarification_complete: bool

    epics: list

    estimates: list

    jira_payload: list

    approved: bool

    response: str