from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    DISCORD_TOKEN: str
    GUILD_ID: Optional[int] = None

    CH_GITHUB_LOGS: Optional[int] = None
    CH_TRELLO_UPDATES: Optional[int] = None
    CH_LEADS_NOTIFICATION: Optional[int] = None
    CH_WELCOME: Optional[int] = None
    CH_SERVER_MONITOR: Optional[int] = None

    class Config:
        env_file = ".env"
        extra = "ignore"

settings = Settings()
