from fastapi import FastAPI
from src.core.lifespan import lifespan
from src.api.v1.router import router
from src.core.logging_config import setup_logging

setup_logging()

app = FastAPI(lifespan=lifespan, title="AI transcription and summary Pipeline")

app.include_router(router, prefix="/api/v1")