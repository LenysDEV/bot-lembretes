import os
import requests
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

TOKEN = os.environ["DISCORD_TOKEN"]
CHANNEL_ID = os.environ["STATUS_CHANNEL_ID"]

tz = ZoneInfo("America/Sao_Paulo")
agora = datetime.now(tz)

horarios = [9, 15, 23]
proximo = None
for h in horarios:
    candidato = agora.replace(hour=h, minute=0, second=0, microsecond=0)
    if candidato > agora:
        proximo = candidato
        break
if proximo is None:
    proximo = (agora + timedelta(days=1)).replace(hour=9, minute=0, second=0, microsecond=0)

texto = (
    "# 🟢 STATUS DO BOT 🟢\n\n"
    "━━━━━━━━━━━━━━━━━━━━━━\n"
    "**Status:** ONLINE\n"
    "**Erros:** 0\n"
    "━━━━━━━━━━━━━━━━━━━━━━\n\n"
    f"🕐 **Última execução:** {agora.strftime('%d/%m/%Y às %H:%M')}\n"
    f"📅 **Próximo anúncio:** {proximo.strftime('%H:%M')}\n"
    "📊 **Canais ativos:** 2 (boas-vindas + torneios)\n\n"
    "💜 Bot Lenynho operando normalmente\n"
    "@everyone"
)

url = f"https://discord.com/api/v10/channels/{CHANNEL_ID}/messages"
headers = {"Authorization": f"Bot {TOKEN}"}

r = requests.post(url, headers=headers, json={"content": texto})
r.raise_for_status()
print(f"Status enviado em {agora.strftime('%H:%M')}!")
