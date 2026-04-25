import feedparser

from src.config import RSS_BRASIL


def buscar_noticias_brasil_rss(categoria, limite=2):
    feeds = RSS_BRASIL.get(categoria, [])
    noticias = []
    urls_vistas = set()

    for feed_url in feeds:
        try:
            feed = feedparser.parse(feed_url)

            for item in feed.entries:
                titulo = item.get("title", "Sem título").strip()
                link = item.get("link", "").strip()
                fonte = feed.feed.get("title", "Fonte desconhecida")

                if not link or link in urls_vistas:
                    continue

                urls_vistas.add(link)

                data_pub = item.get("published_parsed") or item.get("updated_parsed")

                noticias.append({
                    "titulo": titulo,
                    "link": link,
                    "fonte": fonte,
                    "data": data_pub,
                })

        except Exception as e:
            print(f"Erro ao ler feed RSS [{categoria}] {feed_url}: {e}")

    noticias.sort(
        key=lambda n: n["data"] if n["data"] is not None else (0,),
        reverse=True
    )

    noticias = noticias[:limite]

    return [
        f"**{n['titulo']}**\nFonte: {n['fonte']}\n{n['link']}"
        for n in noticias
    ]