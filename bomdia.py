import os
import requests
from urllib.parse import quote

TOKEN = os.environ["DISCORD_TOKEN"]
CHANNEL_ID = os.environ["BOMDIA_CHANNEL_ID"]   # ← agora lê a secret nova

with open("bomdia.txt", "r", encoding="utf-8") as f:
    texto = f.read().strip()

url = f"https://discord.com/api/v10/channels/{CHANNEL_ID}/messages"
headers = {"Authorization": f"Bot {TOKEN}"}

r = requests.post(url, headers=headers, json={"content": texto})
r.raise_for_status()
msg_id = r.json()["id"]

for emoji in ["🟢", "🔴"]:
    requests.put(f"{url}/{msg_id}/reactions/{quote(emoji)}/@me", headers=headers)

print("Bom dia enviado no canal certo com botões 🟢🔴!")
