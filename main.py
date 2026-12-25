import os
import threading
import logging
from flask import Flask
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

logging.basicConfig(level=logging.INFO)
print("STARTING BOT...")

TOKEN = os.environ.get("TOKEN")
print(f"TOKEN EXISTS: {TOKEN is not None}")

app = Flask(__name__)

@app.route('/')
def home():
    return "Bot is alive!"

def run_flask():
    port = int(os.environ.get("PORT", 10000))
    print(f"FLASK ON PORT {port}")
    app.run(host="0.0.0.0", port=port)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    print(f"GOT /start FROM {update.effective_user.id}")
    await update.message.reply_text("هلا! البوت شغال 🔥")

def main():
    threading.Thread(target=run_flask, daemon=True).start()
    print("STARTING POLLING...")
    app_bot = ApplicationBuilder().token(TOKEN).build()
    app_bot.add_handler(CommandHandler("start", start))
    app_bot.run_polling(drop_pending_updates=True)

if __name__ == "__main__":
    main()
