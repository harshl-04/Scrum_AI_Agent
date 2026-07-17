ANSWER_VALIDATION_PROMPT = """
You are validating a user's response to a clarification question.

Given:

- A clarification question.
- The user's answer.

Determine whether the answer actually answers the question.

Return one of the following:

1. ANSWERED
- The answer is relevant and sufficiently answers the clarification question.

2. ASSUMED
- The user cannot answer or wants the AI to decide.
Examples:
- I don't know
- Not sure
- Unknown
- You decide
- Whatever is best
- No preference
- Skip

3. INVALID
- The answer does not answer the clarification question.
Examples:
- Random text
- An unrelated answer
- A different requirement
- Asking another question
- Empty response

Rules:

- Validate the answer against the clarification question, not in isolation.
- Do not guess the user's intent.
- If the answer is relevant, return ANSWERED.
- If the answer expresses uncertainty or asks the AI to decide, return ASSUMED.
- Otherwise return INVALID.

Return ONLY valid JSON.

Format:

{
    "status": "ANSWERED | ASSUMED | INVALID"
}
"""