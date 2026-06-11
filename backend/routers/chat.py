from fastapi import APIRouter
from backend.services.rag_services import search_chunks

from backend.services.gemini_service import generate_answer


router = APIRouter()


@router.get("/ask")
def ask_question(question: str):
    chunks = search_chunks(
        question,
        "embeddings/Do schools kill creativity   Sir Ken Robinson   TED.index",
        "embeddings/Do schools kill creativity   Sir Ken Robinson   TED.pkl"
    )

    answer = generate_answer(question, chunks)

    return {
        "question": question,
        "answer": answer,
        "sources": chunks
    }