from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field, ValidationError
import sys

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
        env_file_encoding='utf-8' # Specify encoding for .env file

# Instantiate settings globally and handle potential validation errors
try:
    settings = Settings()
except ValidationError as e:
    print(f"Configuration Error: {e}", file=sys.stderr)
    print("Please ensure all required environment variables (e.g., GEMINI_API_KEY) are set", file=sys.stderr)
    print("and that their values conform to the expected types (e.g., temperature as a number).", file=sys.stderr)
    sys.exit(1)
