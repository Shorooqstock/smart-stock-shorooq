
import os
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes
)

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = (
        "🌅 أهلاً بك في Shorooqstock\n\n"
        "🇺🇸 ماسح الأسهم الأمريكية\n\n"
        "🔍 رصد التجميع السعري\n"
        "🚀 اكتشاف الانفجارات السعرية\n"
        "📊 مراقبة حجم التداول\n"
        "🟢 إشارات شراء محتملة\n"
        "🔴 إشارات بيع محتملة\n\n"
        "البوت للتحليل والتنبيه فقط، "
        "ولا ينفذ صفقات تلقائية.\n\n"
        "اختر /help لمعرفة الأوامر."
    )
    await update.message.reply_text(message)

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📈 Shorooqstock\n\n"
        "/start - تشغيل البوت\n"
        "/status - حالة البوت\n"
        "/help - المساعدة\n\n"
        "قريباً ستتوفر أدوات مسح الأسهم الأمريكية."
    )

async def status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🟢 البوت يعمل.\n"
        "📊 نظام تحليل الأسهم قيد التجهيز."
    )

def main():
    if not TOKEN:
        raise ValueError("لم يتم ضبط TELEGRAM_BOT_TOKEN")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("status", status))

    print("Shorooqstock is running")
    app.run_polling()

if __name__ == "__main__":
    main()
