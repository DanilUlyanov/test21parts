# telegram_bot/handlers.py
import logging

from config import settings
from telegram import KeyboardButton, ReplyKeyboardMarkup, Update
from telegram.ext import ContextTypes
from weather.openweathermap import OpenWeatherMapClient


logger = logging.getLogger(__name__)

# Создаём клиент один раз (можно передавать через контекст, но для простоты — глобально)
weather_client = OpenWeatherMapClient(settings.api_key)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [[KeyboardButton(city)] for city in settings.default_cities]
    reply_markup = ReplyKeyboardMarkup(
        keyboard, resize_keyboard=True, one_time_keyboard=False
    )
    await update.message.reply_text(
        "Привет! Выберите город из списка или введите свой:",
        reply_markup=reply_markup,
        parse_mode="HTML",
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    help_text = (
        "🤖 <b>Помощник погодного бота</b>\n\n"
        "Доступные команды:\n"
        "/start — открыть клавиатуру с городами\n"
        "/help — показать эту справку\n"
        "/weather <город> — погода в указанном городе\n\n"
        "Вы также можете просто написать название города.\n\n"
        "Пример:\n"
        "/weather Москва"
    )
    await update.message.reply_text(help_text, parse_mode="HTML")


async def weather(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if context.args:
        city = " ".join(context.args)
        result = weather_client.get_weather(city)
        if isinstance(result, str):  # ошибка
            await update.message.reply_text(result, parse_mode="HTML")
        else:
            await update.message.reply_text(result.to_message(), parse_mode="HTML")
    else:
        await update.message.reply_text(
            "❌ Укажите город после команды /weather", parse_mode="HTML"
        )


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    city = update.message.text.strip()
    result = weather_client.get_weather(city)
    if isinstance(result, str):
        await update.message.reply_text(result, parse_mode="HTML")
    else:
        await update.message.reply_text(result.to_message(), parse_mode="HTML")
        context.user_data["last_city"] = city
        logger.info(
            f"Пользователь {update.effective_user.id} запросил погоду для {city}"
        )
