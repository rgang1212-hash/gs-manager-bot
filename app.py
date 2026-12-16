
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

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)

TOKEN = os.getenv("BOT_TOKEN")


# =========================
# START
# =========================

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.effective_message.reply_text(
        "👑 GS OFFICIAL MANAGER BOT\n\n"
        "Bot berhasil aktif!\n"
        "Selamat datang di GS.\n\n"
        "Ketik /help untuk melihat semua perintah."
    )


# =========================
# HELP
# =========================

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.effective_message.reply_text(
        "👑 GS OFFICIAL MANAGER\n"
        "━━━━━━━━━━━━━━━━━━\n\n"
        "📋 MENU UMUM\n"
        "/start - Mulai bot\n"
        "/help - Menu bantuan\n"
        "/rules - Peraturan grup\n"
        "/id - Melihat ID chat dan akun\n"
        "/info - Informasi akun kamu\n\n"
        "🛡️ MENU ADMIN\n"
        "/admins - Daftar admin grup\n\n"
        "━━━━━━━━━━━━━━━━━━\n"
        "Gunakan perintah sesuai kebutuhan."
    )


# =========================
# RULES
# =========================

async def rules(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.effective_message.reply_text(
        "📌 PERATURAN GRUP GS\n\n"
        "1. Hormati sesama anggota.\n"
        "2. Dilarang spam.\n"
        "3. Dilarang melakukan penipuan.\n"
        "4. Khusus anggota berusia 18+.\n"
        "5. Dilarang mengganggu anggota lain.\n"
        "6. Patuhi arahan admin grup."
    )


# =========================
# ID
# =========================

async def get_id(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    chat = update.effective_chat

    await update.effective_message.reply_text(
        "🆔 INFORMASI ID\n\n"
        f"Nama: {user.full_name}\n"
        f"User ID: {user.id}\n"
        f"Chat ID: {chat.id}"
    )


# =========================
# INFO
# =========================

async def info(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user

    username = f"@{user.username}" if user.username else "Tidak ada"

    await update.effective_message.reply_text(
        "👤 INFORMASI AKUN\n\n"
        f"Nama: {user.full_name}\n"
        f"Username: {username}\n"
        f"User ID: {user.id}\n"
        f"Bot: {'Ya' if user.is_bot else 'Tidak'}"
    )


# =========================
# ADMINS
# =========================

async def admins(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat = update.effective_chat

    if chat.type == "private":
        await update.effective_message.reply_text(
            "Perintah ini hanya bisa digunakan di grup."
        )
        return

    try:
        admin_list = await context.bot.get_chat_administrators(chat.id)

        result = "🛡️ DAFTAR ADMIN GRUP\n\n"

        for admin in admin_list:
            user = admin.user
            result += f"• {user.full_name}"
            if user.username:
                result += f" (@{user.username})"
            result += "\n"

        await update.effective_message.reply_text(result)

    except Exception:
        await update.effective_message.reply_text(
            "Gagal mengambil daftar admin grup."
        )


# =========================
# WELCOME MEMBER
# =========================

async def welcome(update: Update, context: ContextTypes.DEFAULT_TYPE):
    for member in update.message.new_chat_members:
        if member.is_bot:
            continue

        await update.message.reply_text(
            f"👋 Selamat datang, {member.first_name}!\n\n"
            "Selamat bergabung di GS.\n"
            "Silakan baca peraturan grup dengan /rules."
        )


# =========================
# MAIN
# =========================

async def main():
    if not TOKEN:
        raise ValueError("BOT_TOKEN belum diatur di Railway Variables!")

    application = Application.builder().token(TOKEN).build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("rules", rules))
    application.add_handler(CommandHandler("id", get_id))
    application.add_handler(CommandHandler("info", info))
    application.add_handler(CommandHandler("admins", admins))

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

    try:
        await asyncio.Event().wait()
    finally:
        await application.updater.stop()
        await application.stop()
        await application.shutdown()


if __name__ == "__main__":
    asyncio.run(main())
