from telegram.ext import Updater, CommandHandler
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Get token from .env file
TOKEN = os.getenv("BOT_TOKEN")

# Create updater
updater = Updater(TOKEN, use_context=True)
dispatcher = updater.dispatcher




def start(update, context):
    update.message.reply_text("Hello! Welcome to Inventra AI 🤖")

def help_command(update, context):
    update.message.reply_text(
        """
/start -> Welcome message
/help -> Help menu
/content -> About purchase, sale, inventory, expiry, stock
/purchase -> Purchased products
/sale -> Sold products
/inventory -> Remaining inventory
/expiry -> Products near expiry
/stock -> Stock status
/contact -> Contact information
        """
    )

def content(update, context):
    update.message.reply_text("We provide content on purchase, sale, inventory & expiry.")

def purchase(update, context):
    update.message.reply_text("What do you want to purchase?")

def sale(update, context):
    update.message.reply_text("Which item's sale do you want to see?")

def inventory(update, context):
    update.message.reply_text("Here is the inventory of all products.")

def expiry(update, context):
    update.message.reply_text("Which product's expiry do you want to see?")

def stock(update, context):
    update.message.reply_text("Here is the stock information.")

def contact(update, context):
    update.message.reply_text("You can contact us through our website.")




dispatcher.add_handler(CommandHandler("start", start))
dispatcher.add_handler(CommandHandler("help", help_command))
dispatcher.add_handler(CommandHandler("content", content))
dispatcher.add_handler(CommandHandler("purchase", purchase))
dispatcher.add_handler(CommandHandler("sale", sale))
dispatcher.add_handler(CommandHandler("inventory", inventory))
dispatcher.add_handler(CommandHandler("expiry", expiry))
dispatcher.add_handler(CommandHandler("stock", stock))
dispatcher.add_handler(CommandHandler("contact", contact))




updater.start_polling()
updater.idle()
