import logging
from pathlib import Path


def setup_logging(base_dir: Path) -> logging.Logger:
    logger = logging.getLogger("coursework_app")
    logger.setLevel(logging.INFO)
    if logger.handlers:
        return logger

    formatter = logging.Formatter(
        "%(asctime)s [%(levelname)s] %(module)s: %(message)s"
    )
    file_handler = logging.FileHandler(base_dir / "app.log", encoding="utf-8")
    file_handler.setFormatter(formatter)

    stream_handler = logging.StreamHandler()
    stream_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(stream_handler)
    return logger