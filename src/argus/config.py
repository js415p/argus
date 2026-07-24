"""Configuration management for Argus."""

from pathlib import Path

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    # LLM
    qwen_api_key: str = ""
    qwen_base_url: str = "https://dashscope.aliyuncs.com/compatible-mode/v1"
    qwen_model: str = "qwen-plus"

    # Search APIs
    tavily_api_key: str = ""

    # Media APIs
    youtube_api_key: str = ""
    news_api_key: str = ""

    # Academic APIs (비활성화)
    # semantic_scholar_api_key: str = ""

    # Database
    db_path: str = "data/argus.db"
    log_level: str = "INFO"

    model_config = {"env_file": ".env", "env_file_encoding": "utf-8"}

    @property
    def database_url(self) -> str:
        """Get the SQLite database URL."""
        return f"sqlite:///{self.db_path}"


settings = Settings()
