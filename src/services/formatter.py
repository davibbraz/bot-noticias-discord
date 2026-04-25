from src.config import TEMAS
from src.services.rss_service import buscar_noticias_brasil_rss
from src.services.newsapi_service import buscar_noticias_mundo


def buscar_resumo_brasil():
    blocos = []
    urls_gerais = set()

    for nome_categoria, categoria_api, limite in TEMAS:
        noticias_tema = buscar_noticias_brasil_rss(categoria_api, limite)

        noticias_filtradas = []
        for noticia in noticias_tema:
            link = noticia.split("\n")[-1].strip()

            if link in urls_gerais:
                continue

            urls_gerais.add(link)
            noticias_filtradas.append(noticia)

        if noticias_filtradas:
            bloco = [f"## {nome_categoria}"]
            bloco.extend(noticias_filtradas)
            blocos.append("\n\n".join(bloco))

    return blocos


def buscar_resumo_mundo():
    blocos = []
    urls_gerais = set()

    for nome_categoria, categoria_api, limite in TEMAS:
        noticias_tema = buscar_noticias_mundo(categoria_api, limite)

        noticias_filtradas = []
        for noticia in noticias_tema:
            link = noticia.split("\n")[-1].strip()

            if link in urls_gerais:
                continue

            urls_gerais.add(link)
            noticias_filtradas.append(noticia)

        if noticias_filtradas:
            bloco = [f"## {nome_categoria}"]
            bloco.extend(noticias_filtradas)
            blocos.append("\n\n".join(bloco))

    return blocos


def buscar_resumo_completo():
    partes = []

    blocos_brasil = buscar_resumo_brasil()
    blocos_mundo = buscar_resumo_mundo()

    if blocos_brasil:
        partes.append("# 🇧🇷 Notícias do Brasil")
        partes.extend(blocos_brasil)

    if blocos_mundo:
        partes.append("# 🌍 Notícias do Mundo")
        partes.extend(blocos_mundo)

    return partes


def dividir_mensagem(texto, limite=2000):
    partes = []

    while len(texto) > limite:
        corte = texto.rfind("\n", 0, limite)
        if corte == -1:
            corte = limite

        partes.append(texto[:corte])
        texto = texto[corte:].lstrip()

    if texto:
        partes.append(texto)

    return partes