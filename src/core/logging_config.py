from logging.handlers import RotatingFileHandler
from pathlib import Path
from src.config import settings
import logging

def setup_logging():
    logs_path = Path(settings.LOGGING_DIR)
    logs_path.mkdir(parents=True, exist_ok=True)

    console_formatter = logging.Formatter(
        fmt="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
        datefmt="%H:%M:%S",
    )

    file_formatter = logging.Formatter(
        fmt="%(asctime)s | %(levelname)-8s | %(name)-45s | %(lineno)4d | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )
    root_logger = logging.getLogger()
    root_logger.setLevel(settings.LOGGING_LEVEL.upper())

    root_logger.handlers.clear()

    console_handler = logging.StreamHandler()
    console_handler.setLevel(settings.LOGGING_LEVEL.upper())
    console_handler.setFormatter(console_formatter)

    app_handler = RotatingFileHandler(
        filename=logs_path / "app.log",
        maxBytes=5 * 1024 * 1024,
        backupCount=5,
        encoding="utf-8"
    )
    app_handler.setLevel(logging.INFO)
    app_handler.setFormatter(file_formatter)

    error_handler = RotatingFileHandler(
            filename=logs_path / "app.log",
            maxBytes=5 * 1024 * 1024,
            backupCount=5,
            encoding="utf-8"
        )
    error_handler.setLevel(logging.ERROR)
    error_handler.setFormatter(file_formatter)

    root_logger.addHandler(console_handler)
    root_logger.addHandler(app_handler)
    root_logger.addHandler(error_handler)
