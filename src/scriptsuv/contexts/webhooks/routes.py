import requests
from flask import Blueprint, g, jsonify, request
from loguru import logger
from scriptsuv.contexts.webhooks.service import WebhookService


def create_test_webhook_blueprint(service: WebhookService, route: str) -> Blueprint:
    bp = Blueprint("test_webhook", __name__)

    @bp.route(route, methods=["POST"])
    def handle_test_webhook():
        payload = request.get_json(silent=True) or {}
        try:
            external_data = service.execute(payload=payload, trace_id=g.trace_id)
            return jsonify(
                {
                    "status": "success",
                    "traceId": g.trace_id,
                    "external_response": external_data,
                }
            ), 200
        except requests.RequestException as exc:
            with logger.contextualize(trace_id=g.trace_id):
                logger.error(f"Erro na integração externa: {exc}")
            return jsonify(
                {"status": "error", "traceId": g.trace_id, "detail": str(exc)}
            ), 502

    return bp