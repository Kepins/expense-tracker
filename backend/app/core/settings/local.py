from pydantic_settings import SettingsConfigDict

from . import Settings


class LocalSettings(Settings):
    model_config = SettingsConfigDict(
        env_file=".envs/.local/api.env",
        env_file_encoding="utf-8",
        case_sensitive=False,
    )
