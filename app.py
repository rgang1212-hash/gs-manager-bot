
import os
import logging
import asyncio

from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

logging.basicConfig(level=logging.INFO)

TOKEN = os.getenv("BOT_TOKEN")


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👑 GS OFFICIAL MANAGER BOT\n\n"
        "Bot berhasil aktif!\n\n"
        "Gunakan /help untuk melihat menu."
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📋 MENU GS BOT\n\n"
        "/start - Mulai bot\n"
        "/help - Bantuan\n"
        "/rules - Peraturan grup"
    )


async def rules(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📌 PERATURAN GRUP GS\n\n"
        "1. Hormati sesama anggota.\n"
        "2. Dilarang spam.\n"
        "3. Dilarang melakukan penipuan.\n"
        "4. Khusus anggota berusia 18+.\n"
        "5. Patuhi peraturan admin."
    )


async def welcome(update: Update, context: ContextTypes.DEFAULT_TYPE):
    for member in update.message.new_chat_members:
        await update.message.reply_text(
            f"Selamat datang, {member.first_name}! 👋"
        )


async def main():
    if not TOKEN:
        raise ValueError("BOT_TOKEN belum diatur!")

    application = Application.builder().token(TOKEN).build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("rules", rules))

    application.add_handler(
        MessageHandler(
            filters.StatusUpdate.NEW_CHAT_MEMBERS,
            welcome
        )
    )

    print("GS OFFICIAL MANAGER BOT AKTIF!")

    await application.initialize()
    await application.start()
    await application.updater.start_polling()

    await asyncio.Event().wait()


if __name__ == "__main__":
    asyncio.run(main())
