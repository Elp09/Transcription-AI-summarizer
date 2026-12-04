from fastapi import FastAPI
from src.core.lifespan import lifespan
from src.api.v1.router import router

app = FastAPI(lifespan=lifespan, title="AI transcription and summary Pipeline")

app.include_router(router, prefix="/api/v1")