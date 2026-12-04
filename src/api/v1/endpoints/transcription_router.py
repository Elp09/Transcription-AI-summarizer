import asyncio
import logging
from pathlib import Path
import shutil

from fastapi import APIRouter, Depends, HTTPException, Request, UploadFile
from src.core.exceptions import TranscriptionError
from src.dependencies import validate_audio_file
from src.services.whisper_transcriber import transcribe_audio_file
import tempfile

router = APIRouter()

logger = logging.getLogger(__name__)

@router.post("", response_model=str)
async def transcribe_onlytext(request: Request, file: UploadFile = Depends(validate_audio_file)):
    model = request.app.state.whisper_model
    tmp_path: Path | None = None
    extension = Path(file.filename or "").suffix.lower()
    await file.seek(0)
    try:
        with tempfile.NamedTemporaryFile(mode="wb", suffix=extension, delete=False) as tmp:
            shutil.copyfileobj(file.file, tmp)
            tmp_path = Path(tmp.name)

        result = await asyncio.to_thread(transcribe_audio_file, model, tmp_path)
        return result.text
        
    except TranscriptionError:
        logger.exception("Transcription error for file %s", file.filename)
        raise HTTPException(
            status_code=500,
            detail="There was a problem with the transcription process"
        )
    except Exception:
        logger.exception("Unexpected server error during audio transcription")
        raise HTTPException(
            status_code=500,
            detail="There was a problem with the server"
        )
    finally:
        if tmp_path is not None:
            tmp_path.unlink(missing_ok=True)

