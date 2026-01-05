from fastapi import APIRouter
from app.intent.parser import parse_intent
from app.dax.templates import build_dax_query
from app.powerbi.client import run_dax_query
from app.context.builder import build_context
from app.llm.ollama import ask_llm

router = APIRouter(prefix="/chat")

@router.post("")
def chat(user_query: str):
    intent = parse_intent(user_query)

    dax_query = build_dax_query(intent)

    powerbi_data = run_dax_query(dax_query)

    context = build_context(powerbi_data)

    answer = ask_llm(user_query, context)

    return {
        "answer": answer,
        "data": powerbi_data
    }
