# web/server.py
import logging

from config import settings
from flask import Flask


logger = logging.getLogger(__name__)

app = Flask(__name__)


@app.route("/")
def home():
    return "Бот запущен и работает!", 200


@app.route("/health")
def health():
    return {"status": "healthy"}, 200


def run_flask():
    logger.info(f"Запуск Flask на порту {settings.port}")
    app.run(host="0.0.0.0", port=settings.port)
