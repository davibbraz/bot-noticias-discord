from discord.ext import tasks

from src.config import CANAL_ID, HORARIO_ENVIO
from src.services.formatter import buscar_resumo_completo, dividir_mensagem


def iniciar_tasks(bot):
    @tasks.loop(time=HORARIO_ENVIO)
    async def enviar_resumo_diario():
        if CANAL_ID is None:
            print("CANAL_ID não foi configurado no .env.")
            return

        canal = bot.get_channel(CANAL_ID)

        if canal is None:
            print("Canal não encontrado.")
            return

        partes = buscar_resumo_completo()

        if not partes:
            await canal.send("Hoje não encontrei notícias para o resumo diário.")
            return

        for parte in partes:
            if len(parte) <= 2000:
                await canal.send(parte)
            else:
                for trecho in dividir_mensagem(parte):
                    await canal.send(trecho)

    @enviar_resumo_diario.before_loop
    async def before_envio():
        await bot.wait_until_ready()

    if not enviar_resumo_diario.is_running():
        enviar_resumo_diario.start()