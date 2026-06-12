import asyncio
import os
from telethon import TelegramClient, events
from telethon.tl.types import DocumentAttributeFilename

# ==============================
# CONFIG
# ==============================
API_ID = 123456
API_HASH = "TU_API_HASH"
PHONE = "+549XXXXXXXXX"

SESSION_NAME = "ultimate_visor_x"

KEYWORDS = ["password", "mail", "user", "token"]  # editables

OUTPUT_FILE = "resultados.txt"
CHAT_ID_DESTINO = 123456789  # tu chat privado

CHANNELS_FILE = "channels.txt"


# ==============================
# CLIENT
# ==============================
client = TelegramClient(SESSION_NAME, API_ID, API_HASH)


# ==============================
# UTILS
# ==============================
def load_channels():
    if not os.path.exists(CHANNELS_FILE):
        return []
    with open(CHANNELS_FILE, "r") as f:
        return [line.strip() for line in f.readlines()]


def save_channel(channel):
    with open(CHANNELS_FILE, "a") as f:
        f.write(channel + "\n")


def remove_channel(channel):
    channels = load_channels()
    channels = [c for c in channels if c != channel]
    with open(CHANNELS_FILE, "w") as f:
        f.write("\n".join(channels))


def match_keywords(line):
    return any(k.lower() in line.lower() for k in KEYWORDS)


async def process_txt(file_path):
    results = []

    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            if match_keywords(line):
                results.append(line.strip())

    if results:
        with open(OUTPUT_FILE, "a", encoding="utf-8") as out:
            for r in results:
                out.write(r + "\n")

        await client.send_message(
            CHAT_ID_DESTINO,
            f"📄 Se encontraron {len(results)} coincidencias en un TXT"
        )

        await client.send_file(CHAT_ID_DESTINO, OUTPUT_FILE)


# ==============================
# EVENT LISTENER
# ==============================
@client.on(events.NewMessage)
async def handler(event):
    try:
        if not event.is_channel:
            return

        channels = load_channels()
        chat = await event.get_chat()

        if str(chat.id) not in channels:
            return

        if event.document:
            for attr in event.document.attributes:
                if isinstance(attr, DocumentAttributeFilename):
                    filename = attr.file_name

                    if filename.endswith(".txt"):
                        print(f"[+] TXT detectado: {filename}")

                        path = await event.download_media()

                        await process_txt(path)

                        os.remove(path)

    except Exception as e:
        print("Error:", e)


# ==============================
# CMD SYSTEM (simple)
# ==============================
async def cmd_listener():
    while True:
        cmd = input(">> ")

        if cmd.startswith("add "):
            ch = cmd.split(" ")[1]
            save_channel(ch)
            print("[+] Canal agregado")

        elif cmd.startswith("remove "):
            ch = cmd.split(" ")[1]
            remove_channel(ch)
            print("[-] Canal eliminado")

        elif cmd == "list":
            print("Canales:")
            for c in load_channels():
                print("-", c)

        elif cmd.startswith("keywords "):
            global KEYWORDS
            KEYWORDS = cmd.replace("keywords ", "").split(",")
            print("[+] Keywords actualizadas")

        elif cmd == "exit":
            print("Cerrando...")
            await client.disconnect()
            break


# ==============================
# MAIN
# ==============================
async def main():
    await client.start(phone=PHONE)

    logo = r"""
 ▄▄    ▄  ▄▄▄  ▄▄▄     ▄▄▄▄▄   ▄▄▄▄▄             ▄▄▄  ▄▄▄       ▄▄▄▄▄   ▄▄    ▄   ▄▄▄▄▄    
██▀▀ ▐█▄▄▀███▄▀▀█▀▀  ▄▀▀ ▀██▄▄▀███▀▀█▄▄       ▄████▀▀████     ▄▀▀ ▀██▄▄██▀▀  ▐█▄▄▀████▀▀▄▄ 
███   ███ ███▀▀▄▄▄   ██    ███ ███▄▄▄▀▀      █▀▀ ▀▀  ██▀▀     ██    ██████    ███ ████  ▐▌▌
▐█▄▄▄███  ███  ▄▄▀██▐█▄▄ ▄███  ██▄ ▀██▄▌    ███▄▄    ███▄▄   ▐█▄▄ ▄███ ▐█▄▄ ▄███  ██▄▄▄▄▀▀ 
 ▀██▀▀▀   █▀▀ ▀██▀▀  ▀███▀▀▀  ▄██▀  ▀█▀▀     ▀████▀▀  ▀████▀▀ ▀███▀▀▀   ▀███▀▀▀   ▀█▀▀▀ 

                ☁️  𝖁⃤ 𝕴⃤ 𝕾⃤ 𝕺⃤ 𝕽⃤  𝕮⃤ 𝕷⃤ 𝕺⃤ 𝖀⃤ 𝕯⃤   ☁️
    """

    print(logo)

    asyncio.create_task(cmd_listener())
    await client.run_until_disconnected()


with client:
    client.loop.run_until_complete(main())

