import logging
import io
from PIL import Image
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters
try:
    import config  # type: ignore
except ImportError:
    from . import config as config

from detection import get_detector, FoodDetectionResult

logging.basicConfig(level=logging.INFO, format="[%(levelname)s] %(message)s")
logger = logging.getLogger("foodkcal-bot")

detector = get_detector()

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🍎 Welcome to FoodKcal Bot! Send a food image to analyze.")

async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Send a food image and I will try to detect items and estimate calories.\nIf I reply with a weights missing notice, download weights to 'models/foodkcal.h5'.")

async def photo_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message or not update.message.photo:
        return
    photo_file = await update.message.photo[-1].get_file()
    bio = io.BytesIO()
    await photo_file.download_to_memory(out=bio)
    bio.seek(0)
    image = Image.open(bio)
    result: FoodDetectionResult = detector.detect(image)
    if not result.classes:
        await update.message.reply_text(f"⚠️ {result.notes}")
        return
    classes_str = ", ".join(result.classes)
    reply = (
        f"🍽️ Detected: {classes_str}\n"
        f"🔥 Estimated Calories: {result.calories:.1f} kcal (placeholder)\n"
        f"📝 {result.notes}"
    )
    await update.message.reply_text(reply)

async def unknown_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("I only understand /start, /help, and images right now.")


def main():
    token = getattr(config, 'TELEGRAM_BOT_TOKEN', None)
    if not token or token == "PUT_YOUR_TOKEN_HERE":
        logger.error("Telegram bot token not configured. Edit telegram_bot/config.py with your token.")
        return
    app = ApplicationBuilder().token(token).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_cmd))
    app.add_handler(MessageHandler(filters.PHOTO, photo_handler))
    app.add_handler(MessageHandler(filters.COMMAND, unknown_handler))
    logger.info("Starting FoodKcal Telegram bot...")
    app.run_polling()

if __name__ == "__main__":
    main()
