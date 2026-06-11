from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.routers.upload import router as upload_router
from backend.routers.chat import router as chat_router
from backend.routers.summary import router as summary_router

app = FastAPI(
    title="AI Meeting Intelligence Platform",
    version="1.0.0"
)

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(chat_router)
app.include_router(summary_router)
app.include_router(upload_router)


@app.get("/")
def home():
    return {"message": "AI Meeting Intelligence Platform Running"}