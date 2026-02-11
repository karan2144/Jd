import os
import asyncio
from telethon import TelegramClient, events
from flask import Flask
from threading import Thread

API_ID = int(os.getenv("39591568"))
API_HASH = os.getenv("ab439249f71c26e5894d606ef2dc0a3b")
SOURCE_ID = int(os.getenv("-1002242580827"))
TARGET_ID = int(os.getenv("-5235920268"))

client = TelegramClient("session", API_ID, API_HASH)

# ---------------- WEB SERVER (KEEP ALIVE) ---------------- #

app = Flask(__name__)

@app.route("/")
def home():
    return "Bot is running 🚀"

def run_web():
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)

# ---------------- TELEGRAM LISTENER ---------------- #

async def telegram_listener():
    await client.start()
    print("✅ Telegram Connected")

    @client.on(events.NewMessage(chats=SOURCE_ID))
    async def handler(event):
        if not event.message.text:
            return

        formatted = f"""
🕒 {event.message.date.strftime('%Y-%m-%d %H:%M:%S')}

{event.message.text}
"""

        await client.send_message(TARGET_ID, formatted)
        print("⚡ Signal Forwarded")

    print("🚀 Listening in REAL-TIME...")
    await client.run_until_disconnected()

# ---------------- MAIN ---------------- #

if __name__ == "__main__":
    Thread(target=run_web).start()
    asyncio.run(telegram_listener())
