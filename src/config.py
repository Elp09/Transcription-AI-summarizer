from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    WHISPER_MODEL: str = "small"
    WHISPER_DEVICE: str = "cpu"
    WHISPER_COMPUTE: str = "int8"
    WHISPER_BEAMSIZE: int = 5

    MAX_AUDIO_SIZE_MB: int = 25

    LOGGING_LEVEL: str = "INFO"
    LOGGING_DIR: str = "logs"

    

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )

settings = Settings()