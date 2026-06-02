from fastapi import FastAPI
from .schemas import ChatRequest, ChatResponse
from fastapi.middleware.cors import CORSMiddleware
from .middleware import add_process_time
from .routers import chat_crew, chat_langchain

import logging
from .errors import handle_unexpected 

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s — %(message)s",
)

app = FastAPI(
    title="AI Backend",version="1.0.0"
)

# 미들웨어 — 등록 순서 역순으로 실행됩니다
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:8080"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.middleware("http")(add_process_time)
app.include_router(chat_langchain.router)
app.include_router(chat_crew.router)

app.add_exception_handler(Exception, handle_unexpected)

@app.get("/health", tags=["meta"])
def health() -> dict[str, str]:
    """헬스 체크 — Docker/k8s liveness 용도."""
    return {"status": "ok"}

@app.post("/echo", response_model=ChatResponse, tags=["meta"])
def echo(req: ChatRequest) -> ChatResponse:
    """Pydantic v2 검증 시연용 echo 엔드포인트."""
    return ChatResponse(answer=req.prompt, model="echo-1")