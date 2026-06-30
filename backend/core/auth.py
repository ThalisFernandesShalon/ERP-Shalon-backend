import jwt
import functools
from datetime import datetime, timedelta, timezone, UTC
from flask import request, jsonify, g
from core.config import Config

def generate_token(user_id: int, role: str) -> str:
    payload = {
        "sub": user_id,
        "role": role,
        "iat": datetime.now(timezone.utc),
        "exp": datetime.now(timezone.utc) + timedelta(
                   hours=6)
    }
    return jwt.encode(payload, Config.JWT_SECRET_KEY, algorithm="HS256")

def decode_token(token: str) -> dict:
    """
        Function to decode and validate a JWT token.
        @param token: str
        @return dict with token payload
    """
    
    return jwt.decode(token, Config.JWT_SECRET_KEY, algorithms=["HS256"])

def require_auth(*allowed_roles):
    """
    Uso: @require_auth("admin", "gestor")
    Se allowed_roles vazio, aceita qualquer role autenticado.
    """
    def decorator(fn):
        @functools.wraps(fn)
        def wrapper(*args, **kwargs):
            auth_header = request.headers.get("Authorization", "")
            if not auth_header.startswith("Bearer "):
                return jsonify({"error": "Token ausente"}), 401
            try:
                token = auth_header.split(" ")[1]
                payload = decode_token(token)
            except jwt.ExpiredSignatureError:
                return jsonify({"error": "Token expirado"}), 401
            except jwt.InvalidTokenError:
                return jsonify({"error": "Token inválido"}), 401

            if allowed_roles and payload.get("role") not in allowed_roles:
                return jsonify({"error": "Sem permissão"}), 403

            # Disponível em g para qualquer camada na mesma requisição
            g.user_id = payload["sub"]
            g.user_role = payload["role"]
            return fn(*args, **kwargs)
        return wrapper
    return decorator