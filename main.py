
from telethon import TelegramClient, events

api_id = cf9b0392c99720a3ebe926309f99b58f
api_hash = "API_HASHINGIZ"

client = TelegramClient("userbot", api_id, api_hash)

@client.on(events.NewMessage(incoming=True))
async def handler(event):
    text = event.raw_text.lower()

    if "salom" in text:
        await event.reply("Salom! Qalaysiz? 😊")

    elif "yaxwimsz" in text or "pul" in text:
        await event.reply("Ha yaxwi raxmat o'zingiz yaxwimsz.")

    elif "ha yaxwi" in text:
        await event.reply("yaxwi 😊")

    else:
        await event.reply("Xabaringizni oldim. Tez orada javob beraman.")

client.start()
client.run_until_disconnected()
