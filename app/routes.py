import os

from flask import Blueprint, current_app, jsonify

main_bp = Blueprint("main", __name__)


@main_bp.route("/")
def home():
    return "Bonjour, ceci est une application Docker TP !"


@main_bp.route("/health")
def health():
    return jsonify({"status": "ok"}), 200


@main_bp.route("/api/info")
def info():
    return jsonify(
        {
            "service": "flask-tp-pro",
            "environment": current_app.config["ENV_NAME"],
            "hostname": os.getenv("HOSTNAME", "unknown"),
        }
    ), 200
