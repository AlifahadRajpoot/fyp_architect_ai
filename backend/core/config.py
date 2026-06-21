from pydantic_settings import BaseSettings
from pydantic_settings import SettingsConfigDict


class Settings(
    BaseSettings
):
    SECRET_KEY: str

    ALGORITHM: str

    ACCESS_TOKEN_EXPIRE_MINUTES: int

    DATABASE_URL: str

    CHECKPOINTER_DB_URI: str


    MERMAID_MCP_SERVER_NAME: str


    EXPORTS_DIRECTORY: str

    model_config = SettingsConfigDict(

        env_file=".env",

        extra="ignore"
    )


settings = Settings()