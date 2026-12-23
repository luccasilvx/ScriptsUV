import time
import uuid
from flask import Flask, g, jsonify, request
from loguru import logger
from scriptsuv.config.settings import Settings


def register_http_middlewares(app: Flask, settings: Settings) -> None:
    @app.before_request
    def before_request():
        g.trace_id = request.headers.get("X-Trace-Id") or str(uuid.uuid4())
        g.start_time = time.perf_counter()

        if request.path == "/health":
            return

        client_key = request.headers.get("X-API-Key")
        if client_key != settings.api_key:
            with logger.contextualize(trace_id=g.trace_id):
                logger.warning(
                    f"Acesso negado | {request.method} {request.path} | IP={request.remote_addr}"
                )
            return jsonify({"error": "Unauthorized", "traceId": g.trace_id}), 401

    @app.after_request
    def after_request(response):
        duration_ms = (time.perf_counter() - g.start_time) * 1000
        response.headers["X-Trace-Id"] = g.trace_id

        with logger.contextualize(trace_id=g.trace_id):
            msg = f"{request.method} {request.path} -> {response.status_code} ({duration_ms:.2f}ms)"
            if response.status_code >= 500:
                logger.error(msg)
            elif response.status_code >= 400:
                logger.warning(msg)
            else:
                logger.info(msg)

        return response