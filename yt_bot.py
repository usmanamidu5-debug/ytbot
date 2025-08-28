import os
from telegram import Update
from telegram.ext import ApplicationBuilder, Co>

BOT_TOKEN = os.environ.get("TOKEN")  # Telegram>

async def start(update: Update, context: Contex>
    await update.message.reply_text(" ^=^t  Wel>

if __name__ == "__main__":
    app = ApplicationBuilder().token(BOT_TOKEN)>
    app.add_handler(CommandHandler("start", sta>
    print("Bot is running...")
    app.run_polling()
