import requests

from src.config import NEWS_API_KEY


def buscar_noticias_mundo(categoria, limite=2):
    url = "https://newsapi.org/v2/top-headlines"

    params = {
        "category": categoria,
        "language": "en",
        "pageSize": 10,
        "apiKey": NEWS_API_KEY,
    }

    try:
        response = requests.get(url, params=params, timeout=15)
        data = response.json()

        print(f"RESPOSTA MUNDO [{categoria}]:", data)

        if data.get("status") != "ok":
            print("Erro da API:", data)
            return []

        artigos = data.get("articles", [])
        if not artigos:
            return []

        noticias = []
        urls_vistas = set()

        for artigo in artigos:
            titulo = artigo.get("title", "Sem título").strip()
            link = artigo.get("url", "").strip()
            fonte = artigo.get("source", {}).get("name", "Fonte desconhecida")

            if not link or link in urls_vistas:
                continue

            urls_vistas.add(link)
            noticias.append(f"**{titulo}**\nFonte: {fonte}\n{link}")

            if len(noticias) >= limite:
                break

        return noticias

    except Exception as e:
        print(f"Erro ao buscar notícias do mundo [{categoria}]: {e}")
        return []