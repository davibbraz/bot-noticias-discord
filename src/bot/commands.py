from src.services.formatter import buscar_resumo_completo, dividir_mensagem


def registrar_comandos(bot):
    @bot.command()
    async def noticias(ctx):
        partes = buscar_resumo_completo()

        if not partes:
            await ctx.send("Não encontrei notícias no momento.")
            return

        for parte in partes:
            if len(parte) <= 2000:
                await ctx.send(parte)
            else:
                for trecho in dividir_mensagem(parte):
                    await ctx.send(trecho)