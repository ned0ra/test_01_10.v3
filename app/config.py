import os

from pydantic import BaseModel
from pydantic_settings import BaseSettings, SettingsConfigDict
from functools import lru_cache


@lru_cache
def get_settings():
    env_file = os.getenv('ENV')
    env_path = os.path.join('vars', env_file)
    return Settings(_env_file=env_path)  # noqa


class Settings(BaseSettings):
    db_url: str
    access_token_expires_mins: int = 3600
    secret_key: str = 'SDqr76OTrmp6yOLlnJzLByOchfad45DDojg3y9lCA4A21Jp'
    algo: str = 'HS256'
    app_logging_path: str = 'logs/app.log'
    adm_user: str
    adm_pass: str
    model_config = SettingsConfigDict(env_file='.env')


class LogConfig(BaseModel):
    """Logging configuration to be set for the server"""

    LOGGER_NAME: str = "spread-racer-stats"
    LOG_FORMAT: str = "%(levelprefix)s | %(asctime)s | %(message)s"
    LOG_LEVEL: str = "DEBUG"

    # Logging config
    version: int = 1
    disable_existing_loggers: bool = False
    formatters: dict = {
        "default": {
            "()": "uvicorn.logging.DefaultFormatter",
            "fmt": LOG_FORMAT,
            "datefmt": "%Y-%m-%d %H:%M:%S",
        },
    }
    handlers: dict = {
        "default": {
            "formatter": "default",
            "class": "logging.StreamHandler",
            "stream": "ext://sys.stderr",
        },

    }
    loggers: dict = {
        LOGGER_NAME: {"handlers": ["default"], "level": LOG_LEVEL},
    }
