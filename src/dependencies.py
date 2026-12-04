from pathlib import Path
from src.config import settings
from fastapi import HTTPException, UploadFile

VALID_EXTENSIONS = (".mp3", ".wav", ".flac", ".m4a", ".ogg", 
    ".opus", ".aac", ".mp4", ".webm", ".mpeg", ".mpga")

MAX_AUDIO_SIZE_BYTES = settings.MAX_AUDIO_SIZE_MB * 1024 * 1024
CHUNK_SIZE = 1024 * 1024 #1 MB


async def validate_audio_file(file: UploadFile):
    if not file.filename:
        raise HTTPException(
            status_code=422,
            detail="File name is empty"
        )
    
    extension = Path(file.filename).suffix.lower()
    if extension not in VALID_EXTENSIONS:
        raise HTTPException(
            status_code=422,
            detail=f"File extension {extension} is not valid"
        )
    
    if not file.size:
        raise HTTPException(
            status_code=422,
            detail="File is empty"
        )

    #Esta validación es por si en el multipart de http el tamaño viene como None
    if not await file.read(1):
        raise HTTPException(
            status_code=422,
            detail="File is empty"
        )
    await file.seek(0)

    if file.size is not None and file.size > MAX_AUDIO_SIZE_BYTES:
        raise HTTPException(
            status_code=413,
            detail=f"File size is higher than {settings.MAX_AUDIO_SIZE_MB}"
        )

     #Esta validación es por si en el multipart de http el tamaño viene como None
    total_bytes = 0
    chunk = await file.read(CHUNK_SIZE)
    while chunk:
        total_bytes += len(chunk)
        if total_bytes > MAX_AUDIO_SIZE_BYTES:
            raise HTTPException(
                status_code=413,
                detail=f"File size is higher than {settings.MAX_AUDIO_SIZE_MB}"
            )
        chunk = await file.read(CHUNK_SIZE)

    await file.seek(0)
    
    return file