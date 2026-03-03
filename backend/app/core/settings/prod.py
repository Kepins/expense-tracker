from pydantic_settings import SettingsConfigDict

from . import Settings


class ProdSettings(Settings):
    model_config = SettingsConfigDict(
        env_file=".envs/.prod/api.env",
        env_file_encoding="utf-8",
        case_sensitive=False,
    )
