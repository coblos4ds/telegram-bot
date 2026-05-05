import requests
import schedule
import time
import os

TOKEN = os.environ.get("BOT_TOKEN")
CHANNEL = os.environ.get("CHANNEL_ID")

GAMBAR_URL = "https://amp-coblos-4d.pages.dev/akses-mudah.jpg"

def kirim_broadcast():
    caption = """
🎁 *Bonus New Member 100% (Slot Pragmatic)*
💰 Bonus New Member 10% (All Slot)
💰 Bonus Deposit Harian 5% (All games)
🔄 Bonus Rollingan Up to 1%
💸 Bonus Cashback Up to 5%
👥 Bonus Referral 1%

🎯 Partner resmi & terpercaya!
🔒 Aman, cepat, dan terpercaya.
💬 Langsung gabung & claim bonus!
"""
    keyboard = {
        "inline_keyboard": [
            [
                {"text": "📞 WHATSAPP OFFICIAL", "url": "https://wa.me/6287855814735"},
                {"text": "💬 LIVECHAT 24/7", "url": "https://direct.lc.chat/17271027/"}
            ],
            [
                {"text": "⚡ RTP POLA GACOR", "url": "https://rtp.coblos4d.fyi/rtp/"},
                {"text": "🔮 PREDIKSI TOGEL", "url": "https://prediksi.coblos4d.fyi/togel/"}
            ],
            [
                {"text": "📱 LINK ALTERNATIF", "url": "https://coblos4d.situsbet200.org/"}
            ]
        ]
    }

    requests.post(
        f"https://api.telegram.org/bot{TOKEN}/sendPhoto",
        json={
            "chat_id": CHANNEL,
            "photo": GAMBAR_URL,
            "caption": caption,
            "parse_mode": "Markdown",
            "reply_markup": keyboard
        }
    )
    print("✅ Broadcast terkirim!")

schedule.every().day.at("09:00").do(kirim_broadcast)
schedule.every().day.at("13:00").do(kirim_broadcast)
schedule.every().day.at("20:00").do(kirim_broadcast)

kirim_broadcast()

while True:
    schedule.run_pending()
    time.sleep(1)
