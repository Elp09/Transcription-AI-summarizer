from contextlib import asynccontextmanager
import logging
from fastapi import FastAPI
from src.services.whisper_transcriber import load_whisper_model

logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Loading system resources")
    app.state.whisper_model = load_whisper_model()

    yield

    logger.info("Freeing resources")
    del app.state.whisper_model