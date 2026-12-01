#!/usr/bin/env python3
"""Erzeugt alle HTML-Seiten aus content.py (Deutsch) und translations.py (Englisch, Spanisch).
Ausführen: python3 build.py"""
import copy
from pathlib import Path
from html import escape

from content import (SITE, HERO, TOOLS, SERVICES, ABOUT, FOOTER_WORDS,
                     PROJECTS, GROUPS, HERO_STACK, ALL_PROJECTS)
from translations import LANGS, PREFIX, LOCALE, LANG_NAME, UI, TR

ROOT = Path(__file__).parent
_SIZES = {}

# ---------- Sprachen ----------
# Aktueller Zustand beim Erzeugen einer Seite: Sprache, Seitenpfad (ohne Sprachpräfix) und Weg zur Wurzel.
CUR = {"lang": "de", "path": "", "base": ""}
DE_FOOTER = {"before": "Lass uns", "words": FOOTER_WORDS, "after": "gemeinsam großartige Arbeit."}


def t(key):
    """Kurzen Oberflächentext in der aktuellen Sprache holen."""
    return UI[key][CUR["lang"]]


def L(path=""):
    """Link auf eine Seite in der aktuellen Sprache (relativ zur aktuellen Seite)."""
    return (CUR["base"] + PREFIX[CUR["lang"]] + path) or "./"


def DE(path=""):
    """Link auf eine Seite, die es nur auf Deutsch gibt (Impressum, Datenschutz)."""
    return (CUR["base"] + path) or "./"


def set_page(lang, path):
    CUR["lang"], CUR["path"] = lang, path
    depth = (PREFIX[lang] + path).count("/")
    CUR["base"] = "../" * depth


def tr(lang, *keys):
    node = TR[lang]
    for k in keys:
        node = node[k]
    return node


def site(key):
    return SITE[key] if CUR["lang"] == "de" else tr(CUR["lang"], "site", key)


def hero(key):
    return HERO[key] if CUR["lang"] == "de" else tr(CUR["lang"], "hero", key)


def group_heading(g):
    return g["heading"] if CUR["lang"] == "de" else tr(CUR["lang"], "groups", g["id"])


def localize(p, lang):
    """Projekt in der gewünschten Sprache zurückgeben (Deutsch = Original)."""
    if lang == "de":
        return p
    o = tr(lang, "projects", p["slug"])
    q = copy.deepcopy(p)
    for k in ("name", "category", "title", "heading", "client", "text", "services"):
        if k in o:
            q[k] = o[k]
    if p.get("link"):
        q["link"] = (o["link"], p["link"][1])
    caps = o["captions"]
    if len(caps) != len(p["media"]):
        raise SystemExit(f"Übersetzung {lang}/{p['slug']}: {len(caps)} Bildunterschriften, erwartet {len(p['media'])}")
    q["media"] = [tuple(m[:2]) + (c,) + tuple(m[3:]) for m, c in zip(p["media"], caps)]
    return q


def P(slug):
    """Projekt in der aktuellen Sprache."""
    return LOC[CUR["lang"]][slug]


LOC = {}


def img_size(name):
    """Breite und Höhe eines JPEG/PNG aus assets/img lesen (ohne externe Bibliotheken)."""
    if name not in _SIZES:
        data = (ROOT / "assets/img" / name).read_bytes()
        if data[:8] == b"\x89PNG\r\n\x1a\n":
            _SIZES[name] = (int.from_bytes(data[16:20], "big"), int.from_bytes(data[20:24], "big"))
        else:
            i = 2
            while i < len(data):
                marker, length = data[i + 1], int.from_bytes(data[i + 2:i + 4], "big")
                if 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
                    _SIZES[name] = (int.from_bytes(data[i + 7:i + 9], "big"), int.from_bytes(data[i + 5:i + 7], "big"))
                    break
                i += 2 + length
    return _SIZES[name]


def img(base, name, alt="", lazy=True, extra=""):
    w, h = img_size(name)
    loading = ' loading="lazy" decoding="async"' if lazy else ""
    return f'<img src="{base}assets/img/{name}" alt="{escape(alt)}" width="{w}" height="{h}"{loading}{extra}>'

# ---------- Icons ----------
def svg(body, size=20, sw=1.8):
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{body}</svg>')

ARROW = svg('<path d="M7 17 17 7M8 7h9v9"/>', 14, 2)

SOCIAL = {
    "instagram": ('<svg viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" stroke-width="2.2">'
                  '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/>'
                  '<circle cx="17.5" cy="6.5" r="0.6" fill="currentColor"/></svg>', "Instagram"),
    "behance": ('<svg viewBox="0 0 24 24" width="15" height="15" fill="currentColor"><path d="M8.2 11.4c.9-.4 1.4-1.1 '
                '1.4-2.2 0-2-1.5-2.7-3.4-2.7H1v11h5.4c2 0 3.9-1 3.9-3.2 0-1.4-.7-2.5-2.1-2.9zM3.4 8.4h2.3c.9 0 1.6.2 '
                '1.6 1.2 0 .9-.6 1.2-1.5 1.2H3.4V8.4zm2.5 7.2H3.4v-3h2.6c1 0 1.7.4 1.7 1.5 0 1.1-.8 1.5-1.8 1.5zM20.9 '
                '13.9c.2-2.7-1.4-4.9-4.1-4.9-2.5 0-4.2 1.9-4.2 4.3 0 2.5 1.6 4.3 4.2 4.3 1.9 0 3.2-.9 3.8-2.8h-2c-.2.7-1 '
                '1-1.7 1-1.3 0-2-.7-2-1.9h6zm-6-1.3c.1-1 .7-1.7 1.8-1.7s1.6.7 1.7 1.7h-3.5zM14.5 6.9h4.6v1.2h-4.6z"/></svg>',
                "Behance"),
    "linkedin": ('<svg viewBox="0 0 24 24" width="13" height="13" fill="currentColor"><path d="M4.98 3.5a2.5 2.5 0 1 1 0 '
                 '5 2.5 2.5 0 0 1 0-5zM3 9.5h4V21H3zM9.5 9.5h3.8v1.6h.1c.5-1 1.8-2 3.8-2 4 0 4.8 2.6 4.8 6V21h-4v-5.2c0-1.2 '
                 '0-2.9-1.8-2.9s-2 1.4-2 2.8V21h-4z"/></svg>', "LinkedIn"),
}

SERVICE_ICONS = {
    "billboard": svg('<rect x="3" y="4" width="18" height="11" rx="1.5"/><path d="M8 15v5M16 15v5M3 20h18"/>'),
    "tag": svg('<path d="M3 12V4a1 1 0 0 1 1-1h8l9 9-9 9z"/><circle cx="7.5" cy="7.5" r="1.3" fill="currentColor"/>'),
    "book": svg('<path d="M4 5a2 2 0 0 1 2-2h13v15H6a2 2 0 0 0-2 2z"/><path d="M4 20a2 2 0 0 0 2 2h13v-4"/>'),
    "social": svg('<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9h18"/>'),
    "wand": svg('<path d="m15 4 5 5L9 20l-5-5z"/><path d="M19 2v3M17.5 3.5h3M5 3v3M3.5 4.5h3"/>'),
    "box": svg('<path d="M12 2 3 7v10l9 5 9-5V7z"/><path d="m3 7 9 5 9-5M12 12v10"/>'),
    "layout": svg('<rect x="3" y="3" width="18" height="18" rx="2"/><path d="M3 9h18M9 9v12"/>'),
}

TOOL_ICONS = {
    "Ae": ("After Effects", '<span class="tool-txt">Ae</span>'),
    "Ai": ("Illustrator", '<span class="tool-txt">Ai</span>'),
    "Ps": ("Photoshop", '<span class="tool-txt">Ps</span>'),
    "Pr": ("Premiere Pro", '<span class="tool-txt">Pr</span>'),
    "higgsfield": ("Higgsfield", '<span class="tool-txt">Hf</span>'),
    "framer": ("Framer", '<svg viewBox="0 0 24 24" width="16" height="16" fill="currentColor"><path d="M5 2h14v7h-7zM5 9h7l7 7H12v6l-7-7z"/></svg>'),
    "claude": ("Claude", '<svg viewBox="0 0 24 24" width="17" height="17" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round">'
               + "".join(f'<path d="M12 12 12 3" transform="rotate({a} 12 12)"/>' for a in range(0, 360, 30)) + '</svg>'),
    "chatgpt": ("ChatGPT", '<svg viewBox="0 0 24 24" width="17" height="17" fill="none" stroke="currentColor" stroke-width="1.7">'
                + "".join(f'<ellipse cx="12" cy="12" rx="4" ry="9" transform="rotate({a} 12 12)"/>' for a in (0, 60, 120)) + '</svg>'),
}


# ---------- Bausteine ----------
def social_links(cls="social"):
    return f'<div class="{cls}">' + "".join(
        f'<a href="{SITE[k]}" target="_blank" rel="noopener" aria-label="{label}">{icon}</a>'
        for k, (icon, label) in SOCIAL.items()) + "</div>"


def head(title, description, base, path=None, image="ritter-cover.jpg", langs=LANGS):
    path = CUR["path"] if path is None else path
    lang = CUR["lang"]
    url = SITE["url"] + PREFIX[lang] + path
    alts = "".join(f'<link rel="alternate" hreflang="{l}" href="{SITE["url"]}{PREFIX[l]}{path}">\n' for l in langs)
    if len(langs) > 1:
        alts += f'<link rel="alternate" hreflang="x-default" href="{SITE["url"]}{path}">\n'
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<script>document.documentElement.classList.add("js")</script>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(description)}">
<meta property="og:type" content="website">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(description)}">
<meta property="og:image" content="{SITE['url']}assets/img/{image}">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="{LOCALE[lang]}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#fafafa">
<link rel="canonical" href="{url}">
{alts}<link rel="icon" type="image/png" href="{base}assets/img/avatar-64.png">
<link rel="apple-touch-icon" href="{base}assets/img/apple-touch-icon.png">
<link rel="preload" href="{base}assets/fonts/switzer-500.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{base}assets/css/style.css">
<script defer src="{base}assets/js/main.js"></script>
</head>
<body>
<a class="skip-link" href="#main">{t("skip")}</a>
<div class="frame">"""


def lang_switch(cls="lang-switch", langs=LANGS):
    """Links auf dieselbe Seite in den anderen Sprachen."""
    links = []
    for l in LANGS:
        target = CUR["base"] + PREFIX[l] + (CUR["path"] if l in langs else "")
        cur = ' aria-current="true"' if l == CUR["lang"] else ""
        links.append(f'<a href="{target or "./"}" hreflang="{l}" lang="{l}" title="{LANG_NAME[l]}"{cur}>{l.upper()}</a>')
    return f'<nav class="{cls}" aria-label="{t("language")}">{"".join(links)}</nav>'


def nav(base=None, current="", langs=LANGS):
    base = CUR["base"] if base is None else base
    cur = ' aria-current="page"' if current == "projects" else ""
    return f"""
<header class="nav" data-nav>
  <a class="nav-brand" href="{L()}" aria-label="{t("home")}"><img src="{base}assets/img/avatar-64.png" alt="" width="32" height="32"><span translate="no">{SITE['name']}</span></a>
  <nav class="nav-links" id="nav-links" aria-label="{t("main_menu")}">
    <a href="{L("projects/")}"{cur}>{t("work")}</a>
    <a href="{L()}#branding">{t("branding")}</a>
    <a href="{L()}#about">{t("about")}</a>
    <a class="nav-cta" href="mailto:{SITE['email']}">{t("contact")}</a>
  </nav>
  <button class="nav-toggle" type="button" aria-label="{t("menu_open")}" data-label-open="{t("menu_open")}" data-label-close="{t("menu_close")}" aria-expanded="false" aria-controls="nav-links"><i></i><i></i><i></i></button>
</header>
{lang_switch(langs=langs)}"""


def footer(base=None, langs=LANGS):
    f = DE_FOOTER if CUR["lang"] == "de" else tr(CUR["lang"], "footer")
    words = f["words"]
    return f"""
</div>
<footer class="footer">
  <div class="footer-inner">
    <h2 class="footer-title">
      <span class="ft-line">{f["before"]} <span class="words" data-words="{",".join(words)}"><span class="word is-active">{words[0]}</span></span> </span>
      <span class="ft-muted">{f["after"]}</span>
    </h2>
    <div class="footer-contact">
      <div><p class="label">{t("email")}</p><a class="footer-mail" href="mailto:{SITE['email']}">{SITE['email']}</a></div>
      <div><p class="label">{t("social_label")}</p>{social_links("social social-dark")}</div>
    </div>
    <div class="footer-meta">
      <div><p class="label">{t("menu")}</p><a href="{L("projects/")}">{t("work")}</a><a href="{L()}#branding">{t("branding")}</a><a href="{L()}#social-media">{t("social")}</a><a href="{L()}#services">{t("skills")}</a></div>
      <div><p class="label">{t("legal")}</p><a href="{DE("impressum/")}" hreflang="de">{t("impressum")}</a><a href="{DE("datenschutz/")}" hreflang="de">{t("privacy")}</a></div>
      <div class="footer-end">{lang_switch("lang-switch lang-switch-footer", langs=langs)}<p class="copy">© {SITE['year']} {SITE['name']}</p></div>
    </div>
  </div>
  <div class="footer-giant" aria-hidden="true" translate="no">ERNESTO</div>
</footer>
</body>
</html>
"""


def card(p, base=None, eager=False):
    base = CUR["base"] if base is None else base
    return f"""
    <a class="card reveal" href="{L("projects/" + p['slug'] + "/")}">
      <div class="card-media">{img(base, p['cover'], p['name'], lazy=not eager)}</div>
      <div class="card-info">
        <div><h3>{escape(p['name'])}</h3><p>{escape(p['category'])}</p></div>
        <span class="card-link">{ARROW}{t("view_project")}</span>
      </div>
    </a>"""


def all_projects_link(base=None):
    return f'<div class="center"><a class="text-link" href="{L("projects/")}">{t("all_projects")} {ARROW}</a></div>'


def group_section(g, base=None, first=False, link=True):
    muted, main = group_heading(g)
    home = CUR["path"] == ""
    sid = "work" if first and home else g["id"]
    heading = f'{muted} {main}' if g["id"] == "projekte" else f'<span class="muted">{muted}</span><br>{main}'
    cards = "".join(card(P(s), eager=first and i < 2) for i, s in enumerate(g["slugs"]))
    more = all_projects_link() if link and home and g is [x for x in GROUPS if x["home"]][-1] else ""
    return f"""
  <section class="section" id="{sid}">
    <h2 class="h2 reveal">{heading}</h2>
    <div class="grid">{cards}
    </div>
    {more}
  </section>
"""


# ---------- Seiten ----------
def page_home():
    base = CUR["base"]
    stack = "".join(
        f'<a class="stack-card" href="{L("projects/" + s + "/")}" aria-label="{escape(P(s)["name"])}">'
        f'{img(base, P(s)["cover"], lazy=False, extra=chr(32) + "fetchpriority=" + chr(34) + ("high" if k == 0 else "auto") + chr(34))}'
        f'<span class="stack-label">{escape(P(s)["name"])}<small>{escape(P(s)["category"])}</small></span></a>'
        for k, s in enumerate(HERO_STACK))
    dots = "".join(f'<button class="stack-dot" type="button" aria-label="{escape(t("show").format(P(s)["name"]))}"></button>'
                   for s in HERO_STACK)
    dots += (f'<button class="stack-pause" type="button" aria-label="{t("pause")}" data-label-pause="{t("pause")}" '
             f'data-label-play="{t("play")}" aria-pressed="false">'
             '<svg viewBox="0 0 24 24" width="12" height="12" fill="currentColor" aria-hidden="true">'
             '<path class="i-pause" d="M7 5h3v14H7zM14 5h3v14h-3z"/><path class="i-play" d="M8 5v14l11-7z"/></svg></button>')
    tools = "".join(f'<li class="tool" title="{name}"><span aria-hidden="true">{icon}</span><span class="sr-only">{name}</span></li>'
                    for name, icon in (TOOL_ICONS[t] for t in TOOLS))
    labels = [x for _, x in SERVICES] if CUR["lang"] == "de" else tr(CUR["lang"], "services")
    services = "".join(f'<li class="service reveal"><span class="service-icon">{SERVICE_ICONS[i]}</span>{escape(x)}</li>'
                       for (i, _), x in zip(SERVICES, labels))
    about_txt = ABOUT if CUR["lang"] == "de" else tr(CUR["lang"], "about")
    about = "".join(f"<p>{escape(x)}</p>" for x in about_txt)
    groups = "".join(group_section(g, first=(k == 0)) for k, g in enumerate(x for x in GROUPS if x["home"]))
    sk, ab = t("skills_h"), t("about_h")
    return head(site("title"), site("description"), base, "", P(HERO_STACK[0])["cover"]) + nav() + f"""
<main id="main">
  <section class="hero">
    <div class="hero-text">
      <p class="badge"><span class="dot"></span>{site("available")}</p>
      <h1 class="display">{hero("title")}</h1>
      <p class="lead">{hero("text")}</p>
      <a class="btn" href="mailto:{SITE['email']}"><img src="{base}assets/img/avatar-64.png" alt="" width="28" height="28">{hero("cta")}</a>
    </div>
    <div class="stack-wrap">
      <div class="stack" data-stack role="region" aria-roledescription="{t("carousel")}" aria-label="{t("featured")}">{stack}</div>
      <div class="stack-dots" data-stack-dots>{dots}</div>
    </div>
  </section>

{groups}
  <section class="section split" id="services">
    <div>
      <h2 class="h2 reveal"><span class="muted">{sk[0]}</span><br>{sk[1]}</h2>
      <p class="small-title">{t("tools")}</p>
      <ul class="tools">{tools}</ul>
    </div>
    <ul class="services">{services}</ul>
  </section>

  <section class="section" id="about">
    <h2 class="h2 reveal"><span class="muted">{ab[0]}</span><br>{ab[1]}</h2>
    <div class="about">
      <div class="about-card reveal">
        <div class="portrait">
          {img(base, "portrait.png", t("portrait"))}
          {social_links("social social-overlay")}
        </div>
        <p class="about-name">Ernesto Carrera</p>
        <p class="about-role">{t("role")}</p>
      </div>
      <div class="about-text">{about}</div>
    </div>
  </section>
</main>""" + footer()


def page_projects():
    base = CUR["base"]
    groups = "".join(group_section(g, first=(k == 0)) for k, g in enumerate(GROUPS))
    h = t("projects_h")
    return head(f"{t('work')} | {SITE['name']}", t("projects_lead"), base) + nav(current="projects") + f"""
<main id="main">
  <section class="page-head">
    <h1 class="display reveal"><span class="muted">{h[0]}</span><br>{h[1]}</h1>
    <p class="lead">{t("projects_lead")}</p>
  </section>
{groups}
</main>""" + footer()


def media_block(m, base):
    if m[0] == "posts":
        _, src, caption, cols = m
        if len(src) == 1:
            inner = f'<div class="media media-vertical">{img(base, src[0], caption)}</div>'
        else:
            imgs = "".join(f'<div class="media post">{img(base, x, caption if k == 0 else "")}</div>' for k, x in enumerate(src))
            inner = f'<div class="posts-grid cols-{cols}">{imgs}</div>'
        return f'<figure class="block reveal">{inner}<figcaption>{escape(caption)}</figcaption></figure>'
    kind, src, caption = m
    if kind.startswith("video"):
        srcs = src if isinstance(src, list) else [src]
        cls = "media media-vertical" if kind == "video-vertical" else "media"
        vids = "".join(f'<div class="{cls}"><video src="{base}assets/video/{v}#t=0.5" muted loop playsinline controls '
                       f'preload="metadata" data-autoplay></video></div>' for v in srcs)
        inner = f'<div class="media-row">{vids}</div>' if len(srcs) > 1 else vids
    elif kind == "sheet":
        imgs = "".join(img(base, s, caption if k == 0 else "") for k, s in enumerate(src))
        inner = f'<div class="media sheet">{imgs}</div>'
    else:
        cls = "media-row" if len(src) > 1 else ""
        imgs = "".join(f'<div class="media">{img(base, s, caption)}</div>' for s in src)
        inner = f'<div class="{cls}">{imgs}</div>' if cls else imgs
    return f'<figure class="block reveal">{inner}<figcaption>{escape(caption)}</figcaption></figure>'


def page_project(p):
    base = CUR["base"]
    group = next(g["slugs"] for g in GROUPS if p["slug"] in g["slugs"])
    order = group if len(group) >= 3 else ALL_PROJECTS
    i = order.index(p["slug"])
    more = [P(order[(i + k) % len(order)]) for k in (1, 2)]
    text = "".join(f"<p>{escape(t)}</p>" for t in p["text"])
    chips = "".join(f"<li>{escape(s)}</li>" for s in p["services"])
    link = (f'<a class="text-link" href="{p["link"][1]}" target="_blank" rel="noopener">{p["link"][0]} {ARROW}</a>'
            if p.get("link") else "")
    blocks = "".join(media_block(m, base) for m in p["media"])
    more_cards = "".join(card(m) for m in more)
    desc = " ".join(p["text"])
    desc = desc if len(desc) <= 160 else desc[:157].rsplit(" ", 1)[0] + "…"
    mh = t("more_h")
    return head(f"{p['title']} | {SITE['name']}, {t('title_suffix')}", desc, base,
                image=p["cover"]) + nav(current="projects") + f"""
<main id="main">
  <section class="project-head">
    <h1 class="h1 reveal">{p['heading']}</h1>
    <dl class="meta"><div><dt>{t("client")}</dt><dd>{escape(p['client'])}</dd></div>{f"<div><dt>{t('year')}</dt><dd>{p['year']}</dd></div>" if p.get("year") else ""}</dl>
    <div class="project-text">{text}</div>
    <p class="small-label">{t("my_role")}</p>
    <ul class="chips">{chips}</ul>
    {link}
  </section>
  <section class="section blocks">{blocks}</section>
  <section class="section">
    <h2 class="h2 reveal"><span class="muted">{mh[0]}</span> {mh[1]}</h2>
    <div class="grid">{more_cards}
    </div>
    {all_projects_link()}
  </section>
</main>""" + footer()


def page_privacy():
    base = CUR["base"]
    return head(f"Datenschutz | {SITE['name']}", "Datenschutzerklärung", base, langs=["de"]) + nav(langs=["de"]) + f"""
<main id="main">
  <section class="project-head legal">
    <h1 class="h1">Datenschutz&shy;erklärung</h1>
    <h2>Verantwortlicher</h2>
    <p>{address()}<br>E-Mail: <a href="mailto:{SITE['email']}">{SITE['email']}</a></p>
    <h2>Allgemeines</h2>
    <p>Diese Website ist ein persönliches Portfolio. Es gibt keine Kontaktformulare, kein Nutzerkonto und keine
    Analyse- oder Marketing-Tools. Es werden keine Cookies gesetzt. Schriften und Medien werden direkt von diesem
    Server geladen, nicht von Drittanbietern.</p>
    <h2>Server-Logfiles</h2>
    <p>Beim Aufruf der Website verarbeitet der Hosting-Anbieter technisch notwendige Daten (z.&nbsp;B. IP-Adresse,
    Datum und Uhrzeit, aufgerufene Seite, Browsertyp), um die Website auszuliefern und ihre Sicherheit zu gewährleisten
    (Art.&nbsp;6 Abs.&nbsp;1 lit.&nbsp;f DSGVO). Diese Daten werden nicht mit anderen Datenquellen zusammengeführt.</p>
    <h2>Kontakt per E-Mail</h2>
    <p>Wenn du mir eine E-Mail schreibst, verarbeite ich deine Angaben ausschließlich zur Bearbeitung deiner Anfrage
    (Art.&nbsp;6 Abs.&nbsp;1 lit.&nbsp;b und f DSGVO) und lösche sie, sobald sie nicht mehr benötigt werden.</p>
    <h2>Externe Links</h2>
    <p>Diese Website verlinkt auf Instagram, Behance und LinkedIn. Erst wenn du einen dieser Links anklickst, gelten
    die Datenschutzbestimmungen des jeweiligen Anbieters.</p>
    <h2>Deine Rechte</h2>
    <p>Du hast das Recht auf Auskunft, Berichtigung, Löschung, Einschränkung der Verarbeitung, Datenübertragbarkeit
    und Widerspruch sowie das Recht, dich bei einer Datenschutz-Aufsichtsbehörde zu beschweren. Schreib mir dazu
    einfach an die oben genannte E-Mail-Adresse.</p>
  </section>
</main>""" + footer(langs=["de"])


def address():
    return "<br>".join(escape(x) for x in (SITE["legal_name"], SITE["street"], SITE["city"]) if x)


def page_impressum():
    base = CUR["base"]
    tel = SITE["phone"].replace(" ", "")
    return head(f"Impressum | {SITE['name']}", "Impressum", base, langs=["de"]) + nav(langs=["de"]) + f"""
<main id="main">
  <section class="project-head legal">
    <h1 class="h1">Impressum</h1>
    <h2>Angaben gemäß § 5 DDG</h2>
    <p>{address()}</p>
    <h2>Kontakt</h2>
    <p>Telefon: <a href="tel:{tel}">{escape(SITE['phone'])}</a><br>
    E-Mail: <a href="mailto:{SITE['email']}">{SITE['email']}</a></p>
  </section>
</main>""" + footer(langs=["de"])


def page_404():
    # Absolute Pfade, weil die 404-Seite unter jeder Adresse ausgeliefert wird
    CUR["base"] = base = SITE["url"]
    return head(f"Seite nicht gefunden | {SITE['name']}", "Diese Seite gibt es nicht.", base, langs=["de"]) + nav(langs=["de"]) + f"""
<main id="main">
  <section class="page-head notfound">
    <p class="small-label">Fehler 404</p>
    <h1 class="display"><span class="muted">Diese Seite</span><br>gibt es nicht.</h1>
    <p class="lead">Vielleicht wurde sie verschoben. Hier geht es weiter:</p>
    <p class="notfound-alt" lang="en">Page not found – <a href="{base}en/">continue in English</a></p>
    <p class="notfound-alt" lang="es">Página no encontrada – <a href="{base}es/">continuar en español</a></p>
    <div class="notfound-links">
      <a class="btn" href="{base}">Zur Startseite</a>
      <a class="text-link" href="{base}projects/">Alle Projekte ansehen {ARROW}</a>
    </div>
  </section>
</main>""" + footer(langs=["de"])


def sitemap():
    multi = ["", "projects/"] + [f"projects/{p['slug']}/" for p in PROJECTS]
    urls = ""
    for x in multi:
        alts = "".join(f'    <xhtml:link rel="alternate" hreflang="{l}" href="{SITE["url"]}{PREFIX[l]}{x}"/>\n' for l in LANGS)
        for l in LANGS:
            urls += f"  <url><loc>{SITE['url']}{PREFIX[l]}{x}</loc>\n{alts}  </url>\n"
    for x in ("impressum/", "datenschutz/"):
        urls += f"  <url><loc>{SITE['url']}{x}</loc></url>\n"
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
            f'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n{urls}</urlset>\n')


def write(path, html):
    out = ROOT / path
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    print("✓", path)


if __name__ == "__main__":
    for lang in LANGS:
        LOC[lang] = {p["slug"]: localize(p, lang) for p in PROJECTS}
    for lang in LANGS:
        pre = PREFIX[lang]
        set_page(lang, "")
        write(f"{pre}index.html", page_home())
        set_page(lang, "projects/")
        write(f"{pre}projects/index.html", page_projects())
        for p in PROJECTS:
            set_page(lang, f"projects/{p['slug']}/")
            write(f"{pre}projects/{p['slug']}/index.html", page_project(LOC[lang][p["slug"]]))
    set_page("de", "datenschutz/")
    write("datenschutz/index.html", page_privacy())
    set_page("de", "impressum/")
    write("impressum/index.html", page_impressum())
    set_page("de", "404.html")
    write("404.html", page_404())
    write("sitemap.xml", sitemap())
