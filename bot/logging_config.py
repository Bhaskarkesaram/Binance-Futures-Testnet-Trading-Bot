import logging
import os

os.makedirs("logs", exist_ok=True)

def get_logger(log_file):
    logger = logging.getLogger(log_file)

    if not logger.handlers:
        logger.setLevel(logging.INFO)

        handler = logging.FileHandler(
            f"logs/{log_file}"
        )

        formatter = logging.Formatter(
            "%(asctime)s | %(levelname)s | %(message)s"
        )

        handler.setFormatter(formatter)
        logger.addHandler(handler)

    return logger