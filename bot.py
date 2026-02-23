from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Updater, CommandHandler, MessageHandler, Filters, CallbackQueryHandler, ConversationHandler, CallbackContext
import logging

BOT_TOKEN = "7302030428:AAGuvNh380ffxRfXwops11dhGXt0Ld-JoMk"
CHANNEL_USERNAME = "@Ibrat_reading"

ISM, KITOB = range(2)

logging.basicConfig(level=logging.INFO)

def start(update: Update, context: CallbackContext):
    keyboard = [[InlineKeyboardButton("✅ Kanalga qo'shildim", callback_data="joined")]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    update.message.reply_text(
        "Assalomu alaykum! 👋\n\n"
        "Davom etish uchun avval kanalimizga qo'shiling 👇\n"
        "👉 https://t.me/Ibrat_reading\n\n"
        "Qo'shilgandan so'ng pastdagi tugmani bosing ✅",
        reply_markup=reply_markup
    )

def check_joined(update: Update, context: CallbackContext):
    query = update.callback_query
    query.answer()
    user_id = query.from_user.id
    try:
        member = context.bot.get_chat_member(CHANNEL_USERNAME, user_id)
        if member.status in ["member", "administrator", "creator"]:
            query.message.reply_text("✅ Ajoyib! Endi ism-familiyangizni yozing 👇\n\nMisol: Abdullayev Jasur")
            return ISM
        else:
            keyboard = [[InlineKeyboardButton("✅ Kanalga qo'shildim", callback_data="joined")]]
            reply_markup = InlineKeyboardMarkup(keyboard)
            query.message.reply_text(
                "❌ Siz hali kanalga qo'shilmadingiz!\n\n"
                "👉 https://t.me/Ibrat_reading\n\n"
                "Qo'shilgandan so'ng tugmani bosing:",
                reply_markup=reply_markup
            )
            return ConversationHandler.END
    except Exception:
        keyboard = [[InlineKeyboardButton("✅ Kanalga qo'shildim", callback_data="joined")]]
        reply_markup = InlineKeyboardMarkup(keyboard)
        query.message.reply_text(
            "❌ Tekshirib bo'lmadi. Iltimos kanalga qo'shiling:\n"
            "👉 https://t.me/Ibrat_reading",
            reply_markup=reply_markup
        )
        return ConversationHandler.END

def ism_olish(update: Update, context: CallbackContext):
    context.user_data["ism"] = update.message.text
    update.message.reply_text(
        f"✅ Rahmat, {update.message.text}!\n\n"
        f"Endi o'qimoqchi bo'lgan kitob nomini yozing 📚"
    )
    return KITOB

def kitob_olish(update: Update, context: CallbackContext):
    kitob = update.message.text
    ism = context.user_data.get("ism", "")
    update.message.reply_text(
        f"🎉 Muvaffaqiyatli bajarildi!\n\n"
        f"👤 Ism: {ism}\n"
        f"📖 Kitob: {kitob}\n\n"
        f"Tez orada siz bilan bog'lanamiz! 😊"
    )
    return ConversationHandler.END

def main():
    updater = Updater(BOT_TOKEN)
    dp = updater.dispatcher

    conv_handler = ConversationHandler(
        entry_points=[CallbackQueryHandler(check_joined, pattern="joined")],
        states={
            ISM: [MessageHandler(Filters.text & ~Filters.command, ism_olish)],
            KITOB: [MessageHandler(Filters.text & ~Filters.command, kitob_olish)],
        },
        fallbacks=[CommandHandler("start", start)],
    )

    dp.add_handler(CommandHandler("start", start))
    dp.add_handler(conv_handler)

    print("Bot ishga tushdi! ✅")
    updater.start_polling()
    updater.idle()

if __name__ == "__main__":
    main()
