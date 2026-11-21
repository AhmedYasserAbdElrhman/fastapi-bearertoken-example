from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(__file__).resolve().parents[3]

class AuthConfig(BaseSettings):
    api_key: str

    model_config = SettingsConfigDict(
        env_file=BASE_DIR / ".env"
    )

auth_config = AuthConfig()