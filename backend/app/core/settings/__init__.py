import importlib
import logging
import logging.config
import os
from functools import lru_cache

from .base import Settings

logger = logging.getLogger(__name__)

_SETTINGS_MAP = {
    "local": "app.core.settings.local.LocalSettings",
    "prod": "app.core.settings.prod.ProdSettings",
}

@lru_cache
def get_settings() -> Settings:
    SETTINGS = os.getenv("SETTINGS")

    if not SETTINGS:
        raise RuntimeError(
            f"Environment variable SETTINGS variable is not set. "
            f"Must be one of: {', '.join(_SETTINGS_MAP.keys())}"
        )

    if SETTINGS not in _SETTINGS_MAP:
        raise RuntimeError(
            f"Environment variable SETTINGS is set to: {SETTINGS}. "
            f"Must be one of: {', '.join(_SETTINGS_MAP.keys())}"
        )

    settings_class_dotted = _SETTINGS_MAP[SETTINGS]
    module_path, class_name = settings_class_dotted.rsplit(".", 1)
    settings_class = getattr(importlib.import_module(module_path), class_name)

    settings: Settings = settings_class()
    logging.config.dictConfig(settings.logging_config)
    logger.info("Using settings: %(settings_class_dotted)s" % {"settings_class_dotted": settings_class_dotted})
    return settings
