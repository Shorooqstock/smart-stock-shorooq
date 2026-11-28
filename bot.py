
import os
import asyncio
from threading import Thread
from http.server import HTTPServer, BaseHTTPRequestHandler

from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes,
)

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
PORT = int(os.getenv("PORT", "10000"))


class HealthHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/health":
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"Shorooqstock is running")
        else:
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"Shorooqstock")


def start_web_server():
    server = HTTPServer(("0.0.0.0", PORT), HealthHandler)
    server.serve_forever()


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🌅 أهلاً بك في Shorooqstock\n\n"
        "🇺🇸 ماسح الأسهم الأمريكية\n\n"
        "🔍 رصد التجميع السعري\n"
        "🚀 اكتشاف الانفجارات السعرية\n"
        "📊 مراقبة حجم التداول\n\n"
        "البوت للتحليل والتنبيه فقط."
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📈 Shorooqstock\n\n"
        "/start - تشغيل البوت\n"
        "/status - حالة البوت\n"
        "/help - المساعدة"
    )


async def status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🟢 Shorooqstock يعمل.")


async def run_bot():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("status", status))

    await app.initialize()
    await app.start()
    await app.updater.start_polling()

    try:
        await asyncio.Event().wait()
    finally:
        await app.updater.stop()
        await app.stop()
        await app.shutdown()


def main():
    if not TOKEN:
        raise ValueError("TELEGRAM_BOT_TOKEN is missing")

    Thread(target=start_web_server, daemon=True).start()
    asyncio.run(run_bot())


if __name__ == "__main__":
    main()
