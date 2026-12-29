import logging
from pathlib import Path

def setup_logger() -> logging.Logger:
    Path("logs").mkdir(exist_ok=True)
    logger = logging.getLogger("tiktok_bot")
    logger.setLevel(logging.INFO)

    if not logger.handlers:
        fmt = logging.Formatter("%(asctime)s [%(levelname)s] %(message)s", "%H:%M:%S")
        ch = logging.StreamHandler()
        ch.setFormatter(fmt)
        fh = logging.FileHandler("logs/bot.log", encoding="utf-8")
        fh.setFormatter(fmt)
        logger.addHandler(ch)
        logger.addHandler(fh)

    return logger
