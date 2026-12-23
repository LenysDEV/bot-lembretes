import os
import requests

TOKEN = os.environ["DISCORD_TOKEN"]
CHANNEL_ID = os.environ["CHANNEL_ID"]
MENSAGEM = os.environ["MENSAGEM"]

url = f"https://discord.com/api/v10/channels/{CHANNEL_ID}/messages"
headers = {"Authorization": f"Bot {TOKEN}"}

r = requests.post(url, headers=headers, json={"content": MENSAGEM})
print("Status:", r.status_code)
r.raise_for_status()
