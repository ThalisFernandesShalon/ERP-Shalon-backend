import time
from flask import request, g, jsonify
from core.logger import get_logger

logger = get_logger("erp.request")

def register_middlewares(app):

    @app.before_request
    def start_timer():
        g.start_time = time.time()

    @app.after_request
    def log_request(response):
        duration_ms = round((time.time() - g.get("start_time", time.time())) * 1000, 2)
        logger.info(
            "%s %s %s %sms user=%s",
            request.method,
            request.path,
            response.status_code,
            duration_ms,
            g.get("user_id", "anonymous")
        )
        # Headers de segurança mínimos
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "DENY"
        return response

    # Handler global — sem isso, exceções viram HTML 500 em vez de JSON
    @app.errorhandler(Exception)
    def handle_exception(e):
        logger.exception("Unhandled exception: %s", str(e))
        return jsonify({"error": "Erro interno do servidor"}), 500

    @app.errorhandler(404)
    def not_found(e):
        return jsonify({"error": "Rota não encontrada"}), 404

    @app.errorhandler(405)
    def method_not_allowed(e):
        return jsonify({"error": "Método não permitido"}), 405