
import os
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes
)

OWNER = "zyraa44aa"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("📦 LIHAT PAKET", callback_data="packages")],
        [InlineKeyboardButton("🛒 ORDER", callback_data="order")],
        [InlineKeyboardButton("📊 STATUS", callback_data="status")],
        [InlineKeyboardButton("❓ HELP", callback_data="help")]
    ]
    await update.message.reply_text(
        "🔥 SELAMAT DATANG DI TELEBOOST\n\n"
        "Layanan promosi dan pemasaran digital.\n"
        "Silakan pilih menu di bawah.",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def packages(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📦 DAFTAR PAKET TELEBOOST\n\n"
        "Hubungi owner untuk melihat paket dan harga terbaru."
    )

async def order(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [[
        InlineKeyboardButton(
            "💬 CHAT OWNER",
            url=f"https://t.me/{OWNER}"
        )
    ]]
    await update.message.reply_text(
        "🛒 PEMESANAN TELEBOOST\n\n"
        "Silakan hubungi owner untuk melakukan pemesanan.",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📊 STATUS PESANAN\n\n"
        "Silakan hubungi owner untuk mengecek pesanan."
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "❓ BANTUAN TELEBOOST\n\n"
        "/start - Menu utama\n"
        "/packages - Daftar paket\n"
        "/order - Pemesanan\n"
        "/status - Status pesanan\n"
        "/help - Bantuan"
    )

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "packages":
        await query.message.reply_text("📦 Untuk daftar paket, silakan chat owner.")
    elif query.data == "order":
        await query.message.reply_text(
            "💬 https://t.me/zyraa44aa"
        )
    elif query.data == "status":
        await query.message.reply_text("📊 Hubungi owner untuk status pesanan.")
    elif query.data == "help":
        await query.message.reply_text("Ketik /help untuk melihat panduan.")

def main():
    token = os.environ.get("BOT_TOKEN")
    if not token:
        raise ValueError("BOT_TOKEN belum diatur")

    app = Application.builder().token(token).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("packages", packages))
    app.add_handler(CommandHandler("order", order))
    app.add_handler(CommandHandler("status", status))
    app.add_handler(CommandHandler("help", help_command))

    from telegram.ext import CallbackQueryHandler
    app.add_handler(CallbackQueryHandler(button_handler))

    app.run_polling()

if __name__ == "__main__":
    main()
  
