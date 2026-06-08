from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "AI Pulse OS"
    environment: str = "local"

    database_path: str = "data/ai_pulse_os.db"

    openai_api_key: str = ""
    openai_model: str = "gpt-4.1-mini"
    enable_openai: bool = False
    openai_timeout_seconds: int = 45

    fast_demo_mode: bool = True
    max_research_signals: int = 3
    max_generated_assets: int = 4

    cors_origins: str = "http://localhost:5173,http://127.0.0.1:5173"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()


def get_cors_origins() -> list[str]:
    return [
        origin.strip()
        for origin in settings.cors_origins.split(",")
        if origin.strip()
    ]