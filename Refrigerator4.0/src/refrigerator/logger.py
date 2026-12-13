import logging
from pathlib import Path

LOG_FILE = Path(__file__).resolve().parents[2] / "refrigerator.log"


def setup_logging(level=logging.INFO):
    logger = logging.getLogger("refrigerator")
    logger.setLevel(level)

    if logger.handlers:
        return logger  

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    file_handler = logging.FileHandler(LOG_FILE, encoding="utf-8")
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(formatter)

    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)
    return logger


def get_logger(name: str):
    return logging.getLogger(f"refrigerator.{name}")