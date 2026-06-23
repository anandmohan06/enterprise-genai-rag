from app.services.llm import generate_answer


def generate_final_answer(question: str, context: str) -> str:
    return generate_answer(
        question=question,
        context=context
    )