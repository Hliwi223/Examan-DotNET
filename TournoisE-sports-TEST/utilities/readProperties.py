import configparser
import os
from pathlib import Path


_CONFIG_PATH = Path(__file__).resolve().parents[1] / "Configurations" / "config.ini"
_CONFIG = configparser.ConfigParser()

if not _CONFIG.read(_CONFIG_PATH, encoding="utf-8"):
    raise FileNotFoundError(f"Test configuration file not found: {_CONFIG_PATH}")


class ReadConfig:
    @staticmethod
    def getApplicationURL():
        return os.environ.get(
            "ESPORT_FRONTEND_URL",
            _CONFIG.get("common info", "baseURL"),
        ).rstrip("/")

    @staticmethod
    def getBrowser():
        return _CONFIG.get("common info", "browser")

    @staticmethod
    def isHeadless():
        return _CONFIG.getboolean("common info", "headless")

    @staticmethod
    def getWaitTimeout():
        return _CONFIG.getint("common info", "waitTimeout")

    @staticmethod
    def getAdminCredentials():
        email_variable = _CONFIG.get("common info", "adminEmailEnv")
        password_variable = _CONFIG.get("common info", "adminPasswordEnv")
        return os.environ.get(email_variable), os.environ.get(password_variable)
