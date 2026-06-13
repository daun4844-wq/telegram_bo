import os
import asyncio
import requests
from telethon import TelegramClient, events
from flask import Flask

API_ID = 34550512
API_HASH = "6e6fb2fd47633149ff38ab87b8fd6f71"
BOT_TOKEN = "8364341746:AAHOiti7VRCcoa_lBbyJ2t4nrd_s72ssG5E"

app = Flask(__name__)
PORT = int(os.environ.get("PORT", 8080))

@app.route('/')
def home():
    return "Бот работает"

def run_web():
    app.run(host="0.0.0.0", port=PORT)

client = TelegramClient("bot", API_ID, API_HASH).start(bot_token=BOT_TOKEN)

@client.on(events.NewMessage(pattern='/start'))
async def start(event):
    await event.reply("Бот работает")

@client.on(events.NewMessage(pattern='/check_contact (.*)'))
async def check_contact(event):
    contact = event.pattern_match.group(1)
    msg = await event.reply(f"Проверяю {contact}...")
    try:
        r = requests.get(f"https://t.me/{contact}", timeout=15)
        if r.status_code == 200:
            await msg.edit("Профиль существует")
        else:
            await msg.edit("Профиль не найден")
    except:
        await msg.edit("Ошибка")

async def main():
    await client.start()
    print("Бот запущен")
    await client.run_until_disconnected()

if __name__ == "__main__":
    threading.Thread(target=run_web, daemon=True).start()
    asyncio.run(main())