from typing import Any
import requests
from loguru import logger
from scriptsuv.config.settings import Settings


class WebhookService:
    def __init__(self, settings: Settings) -> None:
        self._target_url = settings.test_webhook_target_url
        self._timeout = settings.test_webhook_timeout

    def execute(self, payload: dict[str, Any], trace_id: str) -> dict[str, Any]:
        with logger.contextualize(trace_id=trace_id):
            logger.info(
                f"Disparando POST externo | url={self._target_url} | keys={list(payload.keys())}"
            )
            response = requests.post(
                self._target_url,
                json={"title": "Teste ScriptsUV", "body": payload, "userId": 1},
                timeout=self._timeout,
            )
            response.raise_for_status()
            data = response.json()
            logger.success(f"POST externo concluído | external_id={data.get('id')}")
            return data