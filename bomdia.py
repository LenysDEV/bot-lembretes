import os
import requests
import time
from urllib.parse import quote
from datetime import datetime
from zoneinfo import ZoneInfo

TOKEN = os.environ["DISCORD_TOKEN"]
CHANNEL_ID = os.environ["BOMDIA_CHANNEL_ID"]

# Dia da semana no fuso de Brasília (0=segunda ... 6=domingo)
DIAS = [
    ("segunda-feira", "f"),
    ("terça-feira",   "f"),
    ("quarta-feira",  "f"),
    ("quinta-feira",  "f"),
    ("sexta-feira",   "f"),
    ("sábado",        "m"),
    ("domingo",       "m"),
]
idx = datetime.now(ZoneInfo("America/Sao_Paulo")).weekday()
nome, genero = DIAS[idx]
titulo = ("Ótima" if genero == "f" else "Ótimo") + " " + nome

with open("bomdia.txt", "r", encoding="utf-8") as f:
    texto = f.read().strip()

texto = texto.replace("{titulo}", titulo)

url = f"https://discord.com/api/v10/channels/{CHANNEL_ID}/messages"
headers = {"Authorization": f"Bot {TOKEN}"}

r = requests.post(url, headers=headers, json={"content": texto})
r.raise_for_status()
msg_id = r.json()["id"]

for emoji in ["🇱", "🇪", "🇳", "🇾", "🇸"]:
    requests.put(f"{url}/{msg_id}/reactions/{quote(emoji)}/@me", headers=headers)
    time.sleep(0.5)

print("Bom dia enviado com titulo dinamico!")
