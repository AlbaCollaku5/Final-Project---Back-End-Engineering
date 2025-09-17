from pydantic_settings import BaseSettings, SettingsConfigDict

'''read environment variables from .env into the Settings class'''

class Settings(BaseSettings):
    database_url: str
    jwt_secret: str
    open_api_key: str

model_config = SettingsConfigDict(env_file=".env")