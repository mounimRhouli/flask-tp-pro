import os

from flask import Flask

from .routes import main_bp


def create_app() -> Flask:
    app = Flask(__name__)
    app.config["ENV_NAME"] = os.getenv("APP_ENV", "development")
    app.register_blueprint(main_bp)
    return app
