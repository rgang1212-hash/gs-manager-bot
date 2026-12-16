
import os
import logging
import asyncio

from telegram import Update
from telegram.constants import ParseMode
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

# =========================
# CONFIGURATION
# =========================

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)

TOKEN = os.getenv("BOT_TOKEN")

HEADER = (
    "👑 <b>GS OFFICIAL MANAGER</b>\n"
    "<i>Premium Group Management System</i>\n"
    "━━━━━━━━━━━━━━━━━━━━"
)

FOOTER = (
    "━━━━━━━━━━━━━━━━━━━━\n"
    "💜 <b>GS MANAGEMENT SYSTEM</b>\n"
    "<i>Powered by GS Official Manager</i>"
)


async def send_panel(update, content):
    await update.effective_message.reply_text(
        f"{HEADER}\n\n{content}\n\n{FOOTER}",
        parse_mode=ParseMode.HTML,
    )


# =========================
# START
# =========================

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user

    content = (
        f"✨ Selamat datang, <b>{user.first_name}</b>!\n\n"
        "Bot berhasil terhubung dan siap digunakan.\n\n"
        "┌ 💠 <b>SYSTEM STATUS</b>\n"
        "│ 🟢 Status: Online\n"
        "│ 🛡️ Mode: Group Manager\n"
        "│ 👑 Version: Premium\n"
        "└ 💜 Community: GS\n\n"
        "Gunakan /help untuk melihat menu."
    )

    await send_panel(update, content)


# =========================
# HELP
# =========================

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    content = (
        "📋 <b>MENU UTAMA</b>\n\n"
        "🔹 <code>/start</code> — Memulai bot\n"
        "🔹 <code>/help</code> — Menu bantuan\n"
        "🔹 <code>/rules</code> — Peraturan grup\n\n"

        "👤 <b>INFORMASI ANGGOTA</b>\n\n"
        "🔹 <code>/id</code> — ID akun dan chat\n"
        "🔹 <code>/info</code> — Informasi profil\n\n"

        "🛡️ <b>ADMINISTRASI GRUP</b>\n\n"
        "🔹 <code>/admins</code> — Daftar admin\n\n"

        "💡 <i>Pilih perintah sesuai kebutuhan.</i>"
    )

    await send_panel(update, content)


# =========================
# RULES
# =========================

async def rules(update: Update, context: ContextTypes.DEFAULT_TYPE):
    content = (
        "📜 <b>PERATURAN RESMI GRUP</b>\n\n"
        "01. Hormati seluruh anggota.\n"
        "02. Dilarang melakukan spam.\n"
        "03. Dilarang melakukan penipuan.\n"
        "04. Grup khusus orang dewasa 18+.\n"
        "05. Jangan mengganggu anggota lain.\n"
        "06. Patuhi arahan administrator.\n\n"
        "⚠️ <i>Pelanggaran dapat ditindak oleh admin.</i>"
    )

    await send_panel(update, content)


# =========================
# ID
# =========================

async def get_id(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    chat = update.effective_chat

    content = (
        "🆔 <b>IDENTITY INFORMATION</b>\n\n"
        f"👤 Nama: <b>{user.full_name}</b>\n"
        f"🪪 User ID: <code>{user.id}</code>\n"
        f"💬 Chat ID: <code>{chat.id}</code>\n"
        f"🤖 Bot Account: {'Yes' if user.is_bot else 'No'}"
    )

    await send_panel(update, content)


# =========================
# INFO
# =========================

async def info(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user

    username = (
        f"@{user.username}"
        if user.username
        else "Tidak tersedia"
    )

    content = (
        "👤 <b>MEMBER PROFILE</b>\n\n"
        f"💠 Nama: <b>{user.full_name}</b>\n"
        f"🔗 Username: {username}\n"
        f"🆔 User ID: <code>{user.id}</code>\n"
        f"🤖 Bot: {'Yes' if user.is_bot else 'No'}\n\n"
        "💜 <i>GS Member Information</i>"
    )

    await send_panel(update, content)


# =========================
# ADMINS
# =========================

async def admins(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat = update.effective_chat

    if chat.type == "private":
        await send_panel(
            update,
            "⚠️ Perintah ini hanya dapat digunakan di grup."
        )
        return

    try:
        admin_list = await context.bot.get_chat_administrators(chat.id)

        lines = ["🛡️ <b>GROUP ADMINISTRATORS</b>\n"]

        for index, admin in enumerate(admin_list, start=1):
            member = admin.user
            name = member.full_name

            if member.username:
                name += f" (@{member.username})"

            lines.append(f"{index}. 👑 {name}")

        await send_panel(update, "\n".join(lines))

    except Exception:
        await send_panel(
            update,
            "❌ Gagal mengambil daftar administrator."
        )


# =========================
# WELCOME
# =========================

async def welcome(update: Update, context: ContextTypes.DEFAULT_TYPE):
    for member in update.message.new_chat_members:
        if member.is_bot:
            continue

        name = member.first_name

        content = (
            f"🎉 <b>WELCOME TO GS!</b>\n\n"
            f"Halo, <b>{name}</b>!\n"
            "Selamat datang di komunitas GS.\n\n"
            "📜 Silakan baca peraturan grup:\n"
            "Gunakan /rules\n\n"
            "💜 Enjoy your stay!"
        )

        await update.message.reply_text(
            f"{HEADER}\n\n{content}\n\n{FOOTER}",
            parse_mode=ParseMode.HTML,
        )


# =========================
# MAIN
# =========================

async def main():
    if not TOKEN:
        raise ValueError("BOT_TOKEN belum diatur!")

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

    print("👑 GS OFFICIAL MANAGER PREMIUM ONLINE!")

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
