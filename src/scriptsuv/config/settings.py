import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()


def _require_env(name: str) -> str:
    value = os.getenv(name, "").strip()
    if not value:
        raise ValueError(f"Variável de ambiente obrigatória ausente: {name}")
    return value


@dataclass(frozen=True)
class Settings:
    app_env: str
    log_level: str
    api_key: str
    test_webhook_route: str
    test_webhook_target_url: str
    test_webhook_timeout: int


def load_settings() -> Settings:
    return Settings(
        app_env=os.getenv("APP_ENV", "production"),
        log_level=os.getenv("LOG_LEVEL", "INFO").upper(),
        api_key=_require_env("API_KEY"),
        test_webhook_route=os.getenv("TEST_WEBHOOK_ROUTE", "/test-webhook"),
        test_webhook_target_url=_require_env("TEST_WEBHOOK_TARGET_URL"),
        test_webhook_timeout=int(os.getenv("TEST_WEBHOOK_TIMEOUT", "10")),
    )