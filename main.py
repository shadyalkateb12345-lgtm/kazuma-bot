import os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes
import yt_dlp

TOKEN = os.getenv("TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("ارسل لي رابط من تيك توك / انستا / يوتيوب / بنترست / فيسبوك، وانا احمله لك بدون علامة مائية 🔥")

async def download(update: Update, context: ContextTypes.DEFAULT_TYPE):
    url = update.message.text
    if "http" not in url:
        await update.message.reply_text("ارسل رابط صحيح")
        return
    await update.message.reply_text("جاري التحميل... ⏳")
    ydl_opts = {'format': 'best', 'outtmpl': 'video.%(ext)s', 'quiet': True}
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            filename = ydl.prepare_filename(info)
        await update.message.reply_video(video=open(filename, 'rb'), caption="تم ✅")
        os.remove(filename)
    except:
        await update.message.reply_text("ما قدرت احمله، تأكد ان الفيديو عام ومو خاص ❌")

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, download))
app.run_polling()
