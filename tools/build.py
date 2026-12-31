"""Сайт Majstro: одна страница на 5 языках. Словацкий (первый рынок) — в корне.

    python3 tools/build.py      # index.html, en/, de/, uk/, ru/, 404.html, sitemap.xml, robots.txt

Тексты: content/<язык>.json. Готовые страницы руками не править. Зависимостей нет.
Логотип, иконки, снимки и ролики взяты из ~/Trades (art/, sales/store/screenshots, marketing/video/out).
"""
import html
import json
import time
import urllib.parse
from pathlib import Path

VER = time.strftime("%Y%m%d%H%M")        # номер версии style.css против старого кэша
SITE_URL = "https://majstro.octotechnology.dev/"        # поменять, если куплен свой домен (и файл CNAME)
STUDIO_URL = "https://octotechnology.dev/"
EMAIL = "octo.technology.dev@gmail.com"
LANGS = {"sk": "SK", "en": "EN", "de": "DE", "uk": "УКР", "ru": "РУС"}
MAIN = "sk"
TRADES = ["electrician", "plumber", "tiler", "painter", "carpenter", "handyman"]
ROOT = Path(__file__).resolve().parent.parent
e = html.escape

# Лента рулетки: ровная → звуковая волна → ровная. Деления — вторая линия штрихами вдоль того же пути.
WAVE = "M-40 150 H250 C310 150 322 70 380 70 S450 228 510 228 S580 48 640 48 S710 228 770 228 S840 80 900 80 S970 150 1030 150 H1640"
TAPE = (f'<svg class="tape" viewBox="0 0 1600 280" aria-hidden="true">'
        f'<path class="t-edge" d="{WAVE}"/><path class="t-body" d="{WAVE}"/><path class="t-tick" d="{WAVE}"/><path class="t-five" d="{WAVE}"/></svg>')


BARS = "".join(f'<i style="height:{h}%;animation-delay:-{k * .13:.2f}s"></i>' for k, h in enumerate([22, 38, 64, 90, 58, 34, 72, 100, 66, 40, 82, 54, 28, 60, 94, 70, 36, 50, 78, 44, 26, 48, 30, 18]))   # голос


def write(path, text):
    p = ROOT / path
    p.parent.mkdir(parents=True, exist_ok=True)
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print("  wrote", path)


def nb(s):
    return f'<span class="nb">{s}</span>'   # не рвать по дефису


def url(lang):
    return SITE_URL + ("" if lang == MAIN else lang + "/")


def mail(subject):
    return f"mailto:{EMAIL}?subject={urllib.parse.quote(subject)}"


def page(lang):
    d = json.loads((ROOT / f"content/{lang}.json").read_text(encoding="utf-8"))
    t = {k: e(v) for k, v in d.items() if isinstance(v, str)}
    r = "" if lang == MAIN else "../"
    a = r + "assets/"
    alt = "".join(f'  <link rel="alternate" hreflang="{l}" href="{url(l)}">\n' for l in LANGS)
    langs = "".join(f'<a href="{r}{"" if l == MAIN else l + "/"}index.html" lang="{l}"{" aria-current=page" if l == lang else ""}>{n}</a>' for l, n in LANGS.items())
    doc = d["doc"]
    rows = "".join(f"<tr><td>{e(n)}<small>{e(q)}</small></td><td>{e(s)}</td></tr>" for n, q, s in doc["rows"])
    flow = "".join(f'<li><img src="{a}icons/{i}.webp" alt="" width="110" height="110" loading="lazy"><h3>{e(h)}</h3><ul>'
                   + "".join(f"<li>{e(x)}</li>" for x in xs) + "</ul></li>" for i, h, xs in d["flow"])
    screens = "".join(f'<figure><img src="{a}screens/{lang}-{n}.webp" alt="" width="560" height="1216" loading="lazy"><figcaption>{e(c)}</figcaption></figure>' for n, c in d["screens"])
    trades = "".join(f'<li><img src="{a}icons/{i}.webp" alt="" width="96" height="96" loading="lazy">{e(n)}</li>' for i, n in zip(TRADES, d["trades"]))
    you = "".join(f"<div><h3>{e(h)}</h3><p>{e(p)}</p></div>" for h, p in d["you"])
    film = film_cta = ""
    if d["film_h"]:
        film_cta = f'<a class="btn line" href="#film">{t["film_cta"]}</a>'
        film = (f'<section id="film" class="film"><div class="wrap"><h2>{t["film_h"]}</h2><video controls playsinline preload="none" poster="{a}film-{lang}.jpg">'
                f'<source src="{a}film-{lang}.mp4" type="video/mp4"><track kind="subtitles" srclang="{lang}" label="{LANGS[lang]}" src="{a}film-{lang}.vtt"></video></div></section>')
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{t["title"]}</title>
  <meta name="description" content="{t["desc"]}">
  <meta name="theme-color" content="#1E252E">
  <link rel="canonical" href="{url(lang)}">
{alt}  <link rel="alternate" hreflang="x-default" href="{url("en")}">
  <meta property="og:title" content="{t["title"]}">
  <meta property="og:description" content="{t["desc"]}">
  <meta property="og:type" content="website">
  <meta property="og:url" content="{url(lang)}">
  <meta property="og:site_name" content="Majstro">
  <meta property="og:image" content="{SITE_URL}assets/og-{lang}.jpg">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="{a}favicon.svg" type="image/svg+xml">
  <link rel="icon" href="{a}favicon-32.png" type="image/png" sizes="32x32">
  <link rel="apple-touch-icon" href="{a}apple-touch-icon.png">
  <link rel="preload" href="{a}fonts/rubik.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="{r}style.css?v={VER}">
</head>
<body>
  <div class="top" id="top">
    <header class="bar">
      <a class="logo" href="#top" aria-label="Majstro"><img src="{a}mark.webp" alt="" width="64" height="45"><img src="{a}wordmark.svg" alt="" width="112" height="27"></a>
      <nav><a href="#how">{e(d["nav"][0])}</a><a href="#what">{e(d["nav"][1])}</a><a href="#pro">{e(d["nav"][2])}</a></nav>
      <div class="langs">{langs}</div>
    </header>
    <div class="hero">
      {TAPE}
      <div class="hero-text">
        <h1><span>{e(d["h1"][0])}</span> <span class="y">{e(d["h1"][1])}</span></h1>
        <p>{t["lead"]}</p>
        <div class="row"><a class="btn" href="{mail(d["mail_subject"])}">{t["cta"]}</a>{film_cta}</div>
        <p class="soon">{t["soon"]}</p>
      </div>
      <div class="phone"><img src="{a}screens/{lang}-2.webp" alt="" width="560" height="1216"></div>
    </div>
  </div>

  <main>
    <section id="how" class="wrap how">
      <div class="head"><h2>{t["demo_h"].replace("по-своему", nb("по-своему")).replace("по-своєму", nb("по-своєму"))}</h2><p>{t["demo_p"]}</p></div>
      <div class="demo">
        <figure class="say"><figcaption>{t["say"]}</figcaption><div class="voice" aria-hidden="true"><img src="{a}icons/mic.webp" alt="" width="96" height="96">{BARS}</div><blockquote>{t["speech"]}</blockquote></figure>
        <figure class="paper"><figcaption>{t["gets"]} <b>{doc["code"]}</b></figcaption>
          <div lang="{doc["lang"]}"><h3>{e(doc["title"])}</h3><p>{e(doc["client"])}</p><table><tbody>{rows}</tbody><tfoot><tr><td>{e(doc["total"][0])}</td><td>{e(doc["total"][1])}</td></tr></tfoot></table></div></figure>
      </div>
      <p class="small">{t["langs"]} {t["sample"]}</p>
    </section>

    <section id="what" class="flow">
      <div class="wrap"><h2>{t["flow_h"]}</h2><ol>{flow}</ol></div>
    </section>

    <section class="screens" aria-label="{e(d["nav"][1])}"><div>{screens}</div></section>
    {film}
    <section class="wrap trades"><h2>{t["trades_h"]}</h2><ul>{trades}</ul></section>

    <section class="wrap you"><h2>{t["you_h"]}</h2><div>{you}</div></section>

    <section id="pro" class="wrap"><div class="pro"><img src="{a}pro.webp" alt="" width="200" height="200" loading="lazy">
      <div><h2>{t["pro_h"]}</h2><p>{t["pro_p"]}</p><p class="note">{t["pro_note"]}</p><a class="btn" href="{mail(d["pro_subject"])}">{t["pro_cta"]}</a></div></div></section>
  </main>

  <footer>
    <div class="wrap">
      <h2>{t["end_h"]}</h2>
      <a class="btn" href="{mail(d["mail_subject"])}">{t["cta"]}</a>
      <p class="legal">{t["legal"]}</p>
      <div class="foot"><span>© 2026 Majstro</span><a href="mailto:{EMAIL}">{t["write"]}</a><a href="{STUDIO_URL}">Created by OctoTechnology</a></div>
    </div>
  </footer>
</body>
</html>
'''


def main():
    for l in LANGS:
        write(("" if l == MAIN else l + "/") + "index.html", page(l))
    write("404.html", '<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Page not found — Majstro</title><link rel="icon" href="/assets/favicon-32.png" type="image/png" sizes="32x32">'
          '<link rel="stylesheet" href="/style.css"></head><body class="lost"><img src="/assets/mark.webp" alt="" width="260" height="183"><h1>This page isn’t here</h1><a class="btn" href="/">Majstro home</a></body></html>\n')
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
          + "".join(f"  <url><loc>{url(l)}</loc></url>\n" for l in LANGS) + "</urlset>\n")
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}sitemap.xml\n")


if __name__ == "__main__":
    main()
