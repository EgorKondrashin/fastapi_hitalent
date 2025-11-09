from functools import lru_cache

from pydantic import BaseModel, SecretStr
from pydantic_settings import BaseSettings


class AppSettings(BaseModel):
    app_name: str = 'Task manager'
    version: str = '0.0.1'
    debug: bool = True


class EnvSettings(  # type: ignore[call-arg]
    BaseSettings,
    env_file='.env',
):
    postgres_dsn: SecretStr


@lru_cache
def get_app_settings() -> AppSettings:
    return AppSettings()


@lru_cache
def get_env_settings() -> EnvSettings:
    return EnvSettings()
