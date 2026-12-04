from dataclasses import dataclass
import logging
from pathlib import Path

from faster_whisper import WhisperModel
from faster_whisper.transcribe import TranscriptionInfo

from src.config import settings

from src.core.exceptions import TranscriptionError

logger = logging.getLogger(__name__)

def load_whisper_model() -> WhisperModel:
    logger.info(
        "Loading Whisper model (model=%s, device=%s, compute_type=%s)",
        settings.WHISPER_MODEL,
        settings.WHISPER_DEVICE,
        settings.WHISPER_COMPUTE,
    )
    return WhisperModel(
        model_size_or_path=settings.WHISPER_MODEL,
        device=settings.WHISPER_DEVICE,
        compute_type=settings.WHISPER_COMPUTE,
    )

@dataclass(frozen=True)
class TranscriptionResult:
    text: str
    info: TranscriptionInfo

def transcribe_audio_file(
    model: WhisperModel, 
    file_path: str | Path
) -> TranscriptionResult:
    if model is None:
        raise TranscriptionError("Whisper model instance was not provided (None).")

    if not isinstance(file_path, (str, Path)):
        raise TranscriptionError(f"Invalid file path type: expected str or Path, got {type(file_path).__name__}")

    path = Path(file_path)

    if not path.is_file():
        raise TranscriptionError(f"Audio provided does not exist or is not a file: {path}")

    if path.stat().st_size == 0:
        raise TranscriptionError(f"File: {path} is empty (0 bytes)")

    try:
        segments, info = model.transcribe(str(path),beam_size=settings.WHISPER_BEAMSIZE)
        text = "".join([segment.text for segment in segments]).strip()
    except Exception as exc:
        logger.exception("Failed while transcribing audio file %s", path)
        raise TranscriptionError(f"Whisper transcription failed for: {path.name}, reason: {exc}") from exc

    logger.info(
        "Transcription completed for '%s' (language=%s, probability=%.2f, duration=%.2fs)", 
        path.name,
        info.language,
        info.language_probability,
        info.duration
    )

    return TranscriptionResult(info=info, text=text)

    

