from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field

class Settings(BaseSettings):
    """
    Configuration settings for the LLM prototype.
    Reads environment variables for sensitive data like API keys.
    """
    model_config = SettingsConfigDict(
        env_file='.env', # Optional: load variables from a .env file
