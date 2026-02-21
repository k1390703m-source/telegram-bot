# Import required classes from python-telegram-bot library
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

# This function runs when user sends /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # Reply message to the user
    await update.message.reply_text(
        "Hello  I am alive and working!"
    )

#  PUT YOUR BOTFATHER TOKEN HERE
# Example: "123456789:AAHhGg...."
app = ApplicationBuilder().token(
    "8327441732:AAEjV1dofFbtuETNpUu-07h58m-epreRin8"
).build()

# Connect /start command to the start() function
app.add_handler(CommandHandler("start", start))

# Console message to show bot is running
print("Bot running...")

# Start the bot and keep it listening for messages
app.run_polling()
