from pydantic_settings import BaseSettings, SettingsConfigDict

class AuthConfig(BaseSettings):
    API_KEY: str

    model_config = SettingsConfigDict(env_file=".env")

auth_config = AuthConfig()