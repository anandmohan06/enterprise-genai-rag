def classify_user_intent(user_input: str) -> str:
    text = user_input.lower()

    if "summarize" in text or "summary" in text:
        return "summarize"

    if "compare" in text or "difference" in text:
        return "compare"

    return "question_answering"