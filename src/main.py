from discord.ext import commands

from src.bot.commands import registrar_comandos
from src.config import DISCORD_TOKEN, INTENTS
from src.tasks import iniciar_tasks


def main():
    if not DISCORD_TOKEN:
        raise ValueError("DISCORD_TOKEN não foi definido no arquivo .env")

    bot = commands.Bot(command_prefix="!", intents=INTENTS)

    registrar_comandos(bot)

    @bot.event
    async def on_ready():
        print(f"Bot online como {bot.user}")
        iniciar_tasks(bot)

    bot.run(DISCORD_TOKEN)
    
    print("TOKEN:", DISCORD_TOKEN)