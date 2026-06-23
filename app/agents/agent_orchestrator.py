# app/agents/agent_orchestrator.py

from app.agents.router_agent import classify_user_intent
from app.agents.retrieval_agent import retrieve_context_with_sources
from app.agents.answer_agent import generate_final_answer


def run_agent(user_input: str, top_k: int = 5):
    intent = classify_user_intent(user_input)

    retrieved = retrieve_context_with_sources(user_input, top_k)

    context = retrieved["context"]
    sources = retrieved["sources"]

    if intent == "question_answering":
        answer = generate_final_answer(
            question=user_input,
            context=context
        )

    elif intent == "summarize":
        answer = generate_final_answer(
            question=f"Summarize the following context for this user request: {user_input}",
            context=context
        )

    elif intent == "compare":
        answer = generate_final_answer(
            question=f"Compare the relevant information for this request: {user_input}",
            context=context
        )

    else:
        answer = "I could not determine how to handle this request."

    return {
        "answer": answer,
        "sources": sources
    }