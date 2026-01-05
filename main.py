from fastapi import FastAPI
from app.api.chat import router as chat_router

app = FastAPI(title="Conversational Power BI Agent")

app.include_router(chat_router)
