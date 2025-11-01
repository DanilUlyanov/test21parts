# telegram_bot/bot_app.py
from config import settings
from telegram.ext import Application, CommandHandler, MessageHandler, filters

from .handlers import handle_message, help_command, start, weather


def create_bot_application() -> Application:
    application = Application.builder().token(settings.tg_key).build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("weather", weather))
    application.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message)
    )

    return application
