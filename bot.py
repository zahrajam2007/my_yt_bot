from telegram import Update
from telegram.ext import ApplicationBuilder , MessageHandler , filters , ContextTypes
import yt_dlp
import os
TOKEN = "8739736850:AAG5XPAkxlLYgA6xz79bm08AE8KYm0FFYag"

ydl_opts= { 'format': 'bestaudio/best' , 'outtmpl' : 'audio.%(ext)s' , 'postprocessors':[{'key':'FFmpegExtractAudio', 'preferredcodec' : 'mp3' , 'preferredquality': '192' }]}

async def reply(update: Update , context: ContextTypes.DEFAULT_TYPE):
    url = update.message.text
    if "youtube.com" in url.lower() or "youtu.be" in url.lower() :
        await update.message.reply_text ("downloading and converting ... ")
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])

        await update.message.reply_audio(audio=open("audio.mp3", "rb"))
        os.remove("audio.mp3")

from telegram.ext import CommandHandler
async def start (update:Update, _ : ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("hello , u can send ur link to be converted to audio")


app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start" , start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND , reply))

app.run_polling()
