# main.py

import logging
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, MessageHandler, filters

from config import BOT_TOKEN
from handlers import commands, callbacks

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)

def main() -> None:
    application = Application.builder().token(BOT_TOKEN).build()

    application.add_handler(CommandHandler("start", commands.start))
    application.add_handler(CommandHandler("stop", commands.stop))
    application.add_handler(CommandHandler("language", commands.language))

    application.add_handler(MessageHandler(
        filters.TEXT & ~filters.COMMAND, commands.handle_main_menu
    ))

    application.add_handler(CallbackQueryHandler(callbacks.set_language, pattern="^setlang_"))
    application.add_handler(CallbackQueryHandler(callbacks.regio_keuze_handler, pattern="^(eten|drinken|zien)_"))

    print("Bot is gestart...")
    application.run_polling()

if __name__ == "__main__":
    main()