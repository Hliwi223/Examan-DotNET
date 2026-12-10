import logging
from pathlib import Path


class LogGen:
    @staticmethod
    def getLogger(name):
        logger = logging.getLogger(name)
        if logger.handlers:
            return logger

        log_path = Path(__file__).resolve().parents[1] / "Logs" / "automation.log"
        log_path.parent.mkdir(parents=True, exist_ok=True)

        handler = logging.FileHandler(log_path, encoding="utf-8")
        handler.setFormatter(
            logging.Formatter("%(asctime)s %(levelname)s %(name)s: %(message)s")
        )
        logger.addHandler(handler)
        logger.setLevel(logging.INFO)
        logger.propagate = False
        return logger
