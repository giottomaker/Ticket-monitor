
import os
import logging
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes
)

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)

TOKEN = os.getenv("BOT_TOKEN")

ROUTES = [
    "Ташкент → Нукус",
    "Нукус → Ташкент"
]


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🚆 Добро пожаловать в Nukus Ticket Monitor!\n\n"
        "Я буду отслеживать свободные железнодорожные билеты.\n\n"
        "Доступные команды:\n"
        "/routes — мои маршруты\n"
        "/status — статус мониторинга\n"
        "/help — помощь"
    )


async def routes(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = "📍 Твои маршруты:\n\n"

    for route in ROUTES:
        message += f"• {route}\n"

    await update.message.reply_text(message)


async def status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "⚙️ Nukus Ticket Monitor\n\n"
        "Статус: бот подключён к Telegram.\n"
        "Мониторинг билетов: пока не запущен.\n\n"
        "Скоро подключим поиск поездов!"
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📖 Справка\n\n"
        "/start — запуск бота\n"
        "/routes — список маршрутов\n"
        "/status — состояние системы\n"
        "/help — помощь"
    )


def main():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN is not configured!")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("routes", routes))
    app.add_handler(CommandHandler("status", status))
    app.add_handler(CommandHandler("help", help_command))

    print("Nukus Ticket Monitor is running!")
    app.run_polling()


if __name__ == "__main__":
    main()
