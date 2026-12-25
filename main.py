import os, asyncio
from flask import Flask, request
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = "9177505076:AAHOFDm6sezkG93sL_iXlyqerzGlqCqo3zA"
URL = "https://vegeto-blue-bot-1.onrender.com"

app = Flask(__name__)
application = Application.builder().token(TOKEN).build()

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("هلا! البوت شغال 🔥")

application.add_handler(CommandHandler("start", start))

@app.route("/webhook", methods=["POST"])
def webhook():
    update = Update.de_json(request.get_json(force=True), application.bot)
    asyncio.run(application.process_update(update))
    return "ok"

@app.route("/")
def home():
    return "Bot is running"

if __name__ == "__main__":
    async def setup():
        await application.initialize()
        await application.start()
        await application.bot.set_webhook(url=f"{URL}/webhook")
        print("WEBHOOK SET")
    asyncio.run(setup())
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))