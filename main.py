from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes
import os
import asyncio
asyncio.set_event_loop(asyncio.new_event_loop())

TOKEN = "9177505076:AAHOFDm6sezkG93sL_iXlyqerzGlqCqo3zA"
URL = "https://vegeto-blue-bot-1.onrender.com"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("هلا! البوت شغال 🔥")

if __name__ == "__main__":
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    print("STARTING WEBHOOK...")
    app.run_webhook(
        listen="0.0.0.0",
        port=int(os.environ.get("PORT", 10000)),
        url_path="webhook",
        webhook_url=f"{URL}/webhook"
    )