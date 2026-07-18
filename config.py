from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field

class Settings(BaseSettings):
    """
    Configuration settings for the LLM prototype.
    Reads environment variables for sensitive data like API keys.
    """
    api_key: str = Field(..., env="GEMINI_API_KEY")
    model_name: str = Field("gemini-1.5-flash", env="GEMINI_MODEL_NAME")
    temperature: float = Field(0.7, env="GEMINI_TEMPERATURE")
    max_tokens: int = Field(2048, env="GEMINI_MAX_TOKENS")
    model_config = SettingsConfigDict(
        env_file='.env', # Optional: load variables from a .env file
