import os
import random
import logging
from datetime import datetime
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, CallbackQueryHandler, ContextTypes, filters
from groq import Groq

# ======================
# 🔐 مفاتيح من البيئة
# ======================
TELEGRAM_BOT_TOKEN = os.environ.get("BOT_TOKEN")
GROQ_API_KEY = os.environ.get("GROQ_KEY")

GROQ_MODEL = "llama-3.3-70b-versatile"

groq_client = Groq(api_key=GROQ_API_KEY)

logging.basicConfig(level=logging.INFO)

# ======================
# 🧠 AI Function
# ======================
async def ask_groq(prompt, system="أنت مساعد ذكي", temperature=0.7):
    try:
        res = groq_client.chat.completions.create(
            model=GROQ_MODEL,
            messages=[
                {"role": "system", "content": system},
                {"role": "user", "content": prompt}
            ],
            temperature=temperature,
            max_tokens=1200,
        )
        return res.choices[0].message.content
    except Exception as e:
        return f"Error: {e}"

# ======================
# /start
# ======================
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🚀 البوت يعمل على Render بنجاح!")

# ======================
# رسالة عادية
# ======================
async def handle(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = update.message.text

    reply = await ask_groq(msg, "أنت مساعد ذكي وتجيب بالعربية")
    await update.message.reply_text(reply)

# ======================
# تشغيل البوت
# ======================
def main():
    app = Application.builder().token(TELEGRAM_BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle))

    app.run_polling()

if __name__ == "__main__":
    main()