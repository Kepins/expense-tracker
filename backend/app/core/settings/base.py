from pydantic import SecretStr
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    database_url: SecretStr
    logging_config: dict = {
        "version": 1,
        "disable_existing_loggers": False,
        "filters": {},
        "formatters": {
            "simple": {
                "format": "%(levelname)-10s %(message)s"
            }
        },
        "handlers": {
            "console": {
                "level": "INFO",
                "class": "logging.StreamHandler",
                "formatter": "simple",
            }
        },
        "loggers": {
            "app": {
                "handlers": ["console"],
                "level": "INFO",
            },
            "uvicorn": {
                "handlers": ["console"],
                "level": "INFO",
            }
        },
    }
