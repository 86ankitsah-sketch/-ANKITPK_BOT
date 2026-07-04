import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

# ==========================
# BOT TOKEN
# ==========================
TOKEN = "8616569408:AAE4V-LqXRHoJD1XbhtSsIHhVNjoUUQBJhE"

bot = telebot.TeleBot(TOKEN)

# ==========================
# SETTINGS
# ==========================
CHANNEL = "https://t.me/tiger24x7predicition"
OWNER = "https://t.me/Owner1baap"
GAME = "https://www.lottery7r.com/#/register?invitationCode=1163316209245"

# ==========================
# START COMMAND
# ==========================
@bot.message_handler(commands=['start'])
def start(message):
    text = """
⚡ *WELCOME TO THE PREMIUM PREDICTION SYSTEM* ⚡

Advanced AI Predictions aur VIP Signals access karne ke liye niche diye gaye button par click karke account verify karein.

👇 Activation process complete karein.
"""

    markup = InlineKeyboardMarkup(row_width=1)

    markup.add(
        InlineKeyboardButton("🔑 Activate Bot Access", url=GAME),
        InlineKeyboardButton("📢 Join Channel", url=CHANNEL),
        InlineKeyboardButton("👑 Owner", url=OWNER)
    )

    bot.send_message(
        message.chat.id,
        text,
        parse_mode="Markdown",
        reply_markup=markup
    )
