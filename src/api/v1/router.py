from fastapi import APIRouter
from src.api.v1.endpoints import transcription_router

router = APIRouter()

router.include_router(transcription_router.router, prefix="/transcription", tags=["Transcription"],)

