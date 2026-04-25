import os
from datetime import time
from zoneinfo import ZoneInfo

import discord
from dotenv import load_dotenv

load_dotenv()

DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")
NEWS_API_KEY = os.getenv("NEWS_API_KEY")
CANAL_ID = os.getenv("CANAL_ID")

if CANAL_ID is not None:
    CANAL_ID = int(CANAL_ID)

INTENTS = discord.Intents.default()
INTENTS.message_content = True

FUSO = ZoneInfo("America/Sao_Paulo")
HORARIO_ENVIO = time(hour=19, minute=0, tzinfo=FUSO)

RSS_BRASIL = {
    "business": [
        "https://g1.globo.com/rss/g1/economia/",
        "https://rss.uol.com.br/feed/economia.xml",
        "https://www.cnnbrasil.com.br/economia/feed/",
    ],
    "technology": [
        "https://g1.globo.com/rss/g1/tecnologia/",
        "https://rss.uol.com.br/feed/tecnologia.xml",
        "https://www.cnnbrasil.com.br/tecnologia/feed/",
    ],
    "science": [
        "https://g1.globo.com/rss/g1/ciencia-e-saude/",
    ],
    "entertainment": [
        "https://g1.globo.com/rss/g1/pop-arte/",
        "https://rss.uol.com.br/feed/entretenimento.xml",
    ],
    "sports": [
        "https://g1.globo.com/rss/g1/esporte/",
        "https://rss.uol.com.br/feed/esporte.xml",
        "https://www.cnnbrasil.com.br/esportes/feed/",
    ],
    "general": [
        "https://g1.globo.com/rss/g1/",
        "https://rss.uol.com.br/feed/noticias.xml",
        "https://www.cnnbrasil.com.br/feed/",
    ],
}

TEMAS = [
    ("💵 Economia", "business", 2),
    ("💻 Tecnologia", "technology", 2),
    ("🔬 Ciências", "science", 2),
    ("🍿 Entretenimento", "entertainment", 2),
    ("⚽ Esportes", "sports", 2),
    ("📰 Geral", "general", 2),
]