import requests
import schedule
import time
import os

TOKEN = os.environ.get("BOT_TOKEN")
CHANNEL = os.environ.get("CHANNEL_ID")  # contoh: @namachannel

def kirim_broadcast():
    pesan = """
🎁 *Bonus New Member 20%*
💰 Bonus Deposit Harian 5% (All games)
💳 Bonus Deposit Khusus E-wallet 2%
🔄 Bonus TurnOver 0.8%
💸 Bonus Cashback Up to 5%
👥 Bonus Referral 1%

🎯 Partner resmi & terpercaya!
🔒 Aman, cepat, dan terpercaya.
💬 Langsung gabung & claim bonus!
"""
    keyboard = {
        "inline_keyboard": [
            [
                {"text": "📞 WHATSAPP OFFICIAL", "url": "https://wa.me/628xxxxxxx"},
                {"text": "✈️ TELEGRAM ADMIN", "url": "https://t.me/adminmu"}
            ],
            [
                {"text": "💬 LIVECHAT 24/7", "url": "https://linklivechat.com"},
                {"text": "⚡ RTP POLA GACOR", "url": "https://linkrtp.com"}
            ],
            [
                {"text": "🔥 BUKTI JACKPOT", "url": "https://linkbuktijackpot.com"},
                {"text": "🎱 KALKULATOR POLA", "url": "https://linkkalkulator.com"}
            ],
            [
                {"text": "🎰 MAINKAN SEKARANG 🎰", "url": "https://linkgame.com"}
            ],
            [
                {"text": "📱 DOWNLOAD APK", "url": "https://linkapk.com"}
            ]
        ]
    }

    requests.post(
        f"https://api.telegram.org/bot{TOKEN}/sendMessage",
        json={
            "chat_id": CHANNEL,
            "text": pesan,
            "parse_mode": "Markdown",
            "reply_markup": keyboard
        }
    )
    print("✅ Broadcast terkirim!")

# Jadwal kirim — ubah sesuai kebutuhan
schedule.every().day.at("09:00").do(kirim_broadcast)
schedule.every().day.at("13:00").do(kirim_broadcast)
schedule.every().day.at("20:00").do(kirim_broadcast)

# Kirim sekali saat bot pertama nyala
kirim_broadcast()

while True:
    schedule.run_pending()
    time.sleep(1)