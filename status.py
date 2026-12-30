import os
import requests
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

TOKEN = os.environ["DISCORD_TOKEN"]
CHANNEL_ID = os.environ["STATUS_CHANNEL_ID"]

tz = ZoneInfo("America/Sao_Paulo")
agora = datetime.now(tz)

# Calcula o próximo horário (9h, 15h ou 23h)
horarios = [9, 15, 23]
proximo = None
for h in horarios:
    candidato = agora.replace(hour=h, minute=0, second=0, microsecond=0)
    if candidato > agora:
        proximo = candidato
        break
if proximo is None:
    proximo = (agora + timedelta(days=1)).replace(hour=9, minute=0, second=0, microsecond=0)

# Lê o txt e substitui as horas
with open("status.txt", "r", encoding="utf-8") as f:
    texto = f.read().strip()

texto = texto.replace("{ultima_execucao}", agora.strftime('%d/%m/%Y às %H:%M'))
texto = texto.replace("{proximo_anuncio}", proximo.strftime('%H:%M'))

url = f"https://discord.com/api/v10/channels/{CHANNEL_ID}/messages"
headers = {"Authorization": f"Bot {TOKEN}"}

r = requests.post(url, headers=headers, json={"content": texto})
r.raise_for_status()
print(f"Status enviado em {agora.strftime('%H:%M')}!")
