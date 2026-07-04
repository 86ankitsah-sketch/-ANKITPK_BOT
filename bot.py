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
# ==========================
# HELP COMMAND
# ==========================
@bot.message_handler(commands=['help'])
def help_cmd(message):
    bot.send_message(
        message.chat.id,
        """📋 *Available Commands*

/start - Start Bot
/help - Help Menu
/owner - Contact Owner
/channel - Join Channel
/game - Open Game Link
""",
        parse_mode="Markdown"
    )


# ==========================
# OWNER
# ==========================
@bot.message_handler(commands=['owner'])
def owner(message):
    markup = InlineKeyboardMarkup()
    markup.add(
        InlineKeyboardButton("👑 Contact Owner", url=OWNER)
    )

    bot.send_message(
        message.chat.id,
        "👑 Click the button below to contact the owner.",
        reply_markup=markup
    )


# ==========================
# CHANNEL
# ==========================
@bot.message_handler(commands=['channel'])
def channel(message):
    markup = InlineKeyboardMarkup()
    markup.add(
        InlineKeyboardButton("📢 Join Channel", url=CHANNEL)
    )

    bot.send_message(
        message.chat.id,
        "📢 Join our official Telegram channel.",
        reply_markup=markup
    )


# ==========================
# GAME
# ==========================
@bot.message_handler(commands=['game'])
def game(message):
    markup = InlineKeyboardMarkup()
    markup.add(
        InlineKeyboardButton("🎮 Open Game", url=GAME)
    )

    bot.send_message(
        message.chat.id,
        "🎮 Click below to open the game.",
        reply_markup=markup
    )
    # ==========================
# AUTO REPLY
# ==========================

@bot.message_handler(func=lambda message: True)
def auto_reply(message):
    text = message.text.lower()

    if text in ["hi", "hello", "hyy", "hy", "hey"]:
        bot.reply_to(
            message,
            "👋 Hello!\n\nUse /start to open the Premium Prediction Panel."
        )
    else:
        bot.reply_to(
            message,
            "⚡ Premium Prediction Bot Active!\n\nUse /start to continue."
        )


# ==========================
# START BOT
# ==========================

print("✅ Bot is Running Successfully...")

bot.infinity_polling(skip_pending=True)
