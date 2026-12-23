from flask import Flask, g, jsonify
from scriptsuv.config.logging import setup_logging
from scriptsuv.config.settings import load_settings
from scriptsuv.contexts.webhooks.routes import create_test_webhook_blueprint
from scriptsuv.contexts.webhooks.service import WebhookService
from scriptsuv.middleware.http import register_http_middlewares


def create_app() -> Flask:
    settings = load_settings()
    setup_logging(settings.log_level)

    app = Flask(__name__)
    register_http_middlewares(app, settings)

    @app.route("/health", methods=["GET"])
    def health():
        return jsonify({"status": "ok", "traceId": g.trace_id}), 200

    # Injeção de dependências por contexto
    test_webhook_service = WebhookService(settings=settings)
    app.register_blueprint(
        create_test_webhook_blueprint(
            service=test_webhook_service,
            route=settings.test_webhook_route,
        )
    )

    return app


app = create_app()