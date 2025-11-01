# main.py
import logging
import threading

from logger import setup_logger
from telegram_bot.bot_app import create_bot_application
from web.server import run_flask


logger = logging.getLogger(__name__)


def main():
    setup_logger()
    logger.info("Инициализация приложения...")

    # Запуск Flask в фоне
    flask_thread = threading.Thread(target=run_flask, daemon=True)
    flask_thread.start()

    # Запуск Telegram-бота
    bot_app = create_bot_application()
    logger.info("Запуск Telegram-бота...")
    bot_app.run_polling()


if __name__ == "__main__":
    main()
