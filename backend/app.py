# Lib imports 
from flask import Flask
from core.config import Config
from core.middlewares import register_middlewares
from core.db import close_db
#=== 

# Modules imports
from modules.clientes.routes import bp as clientes_bp
from core.users.routes import bp as users_bp

# from modules.contratos.routes import bp as contratos_bp

#===
# Models

from core.models.clientes import Clientes
from core.models.contas import Conta
from core.models.users import Users


#== 


def create_app():
    Config.validate()  # Falha rápido se env incompleto

    app = Flask(__name__)
    register_middlewares(app)

    # Blueprints
    app.register_blueprint(clientes_bp, url_prefix="/api/v1/clientes")
    app.register_blueprint(users_bp, url_prefix="/api/v1/users")

    # Teardown da sessão do banco
    @app.teardown_appcontext
    def shutdown_session(exception=None):
        close_db()

    return app

app = create_app()



if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=Config.DEBUG)