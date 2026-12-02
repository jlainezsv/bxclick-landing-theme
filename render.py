"""Optional renderer for the static reference. Run with Python 3.10+."""
from html import escape
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parent
DIST = ROOT / "dist"
ICONS = {
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "dashboard": '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9h18M9 9v11M12 13h5m-5 3h3"/>',
    "report": '<path d="M7 3h7l4 4v14H6V3h1Zm7 0v5h4m-9 4h6m-6 4h6"/>',
    "calendar": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M7 3v4m10-4v4M3 10h18m-13 5 2 2 5-5"/>',
    "check": '<circle cx="12" cy="12" r="9"/><path d="m8 12 2.5 2.5L16 9"/>',
    "menu": '<path d="M4 6h16M4 12h16M4 18h16"/>',
    "close": '<path d="m6 6 12 12M18 6 6 18"/>',
    "plus": '<path d="M12 5v14M5 12h14"/>',
}


def esc(value):
    return escape(str(value), quote=True)


def icon(name, classes=""):
    return (f'<span class="icon {classes}" aria-hidden="true">'
            f'<svg viewBox="0 0 24 24" focusable="false">{ICONS[name]}</svg></span>')


def link(item, classes="text-link"):
    tracking = ' data-registration' if item.get("registration") else ""
    return f'<a class="{classes}" href="{esc(item["href"])}"{tracking}>{esc(item["label"])}</a>'


def button(item, variant="primary", compact=False):
    classes = f"btn btn--{variant}" + (" btn--compact" if compact else "")
    return link(item, classes)


def logo(brand, base, dark=False):
    asset = brand["dark" if dark else "light"]
    return (f'<a class="logo" href="{esc(brand["home"])}"><img src="{base}assets/brand/{esc(asset)}"'
            f' alt="{esc(brand["name"])}" width="1044" height="250"></a>')


def header(page, base):
    config = page["header"]
    sections = {s["id"]: s for s in page["sections"] if s.get("enabled", True)}
    navigation = "".join(
        link({"href": f"#{section_id}", "label": sections[section_id]["label"]}, "")
        for section_id in config.get("links", []) if section_id in sections
    )
    return f'''<header class="header">
  <div class="container header__row">
    {logo(page["brand"], base, dark=True)}
    <nav class="header__nav" aria-label="Navegación principal">{navigation}</nav>
    <div class="header__actions">
      {link(config["login"], "header__login")}
      {button(config["cta"], compact=True)}
      <details class="menu" data-mobile-menu>
        <summary aria-label="Menú de navegación">{icon("menu", "menu__bars")}{icon("close", "menu__close")}</summary>
        <nav aria-label="Navegación móvil">{navigation}{link(config["login"], "menu__login")}</nav>
      </details>
    </div>
  </div>
</header>'''


def footer(page, base):
    legal = "".join(link(item) for item in page["footer"]["links"])
    return f'''<footer class="footer">
  <div class="container footer__row">
    {logo(page["brand"], base, dark=True)}
    <nav aria-label="Información legal">{legal}</nav>
  </div>
</footer>'''


def section_heading(section, center=False):
    label = section.get("label")
    eyebrow = f'<p class="eyebrow">{esc(label)}</p>' if label and label != section["title"] else ""
    classes = "section-heading" + (" section-heading--center" if center else "")
    return f'<div class="{classes}" data-motion="reveal">{eyebrow}<h2 id="{esc(section["id"])}-title">{esc(section["title"])}</h2></div>'


def sample_sheet(sheet):
    headings = "".join(f'<th scope="col">{esc(label)}</th>' for label in sheet["columns"])
    rows = "".join(
        f'<tr><th scope="row">{esc(day)}</th>'
        + "".join(f"<td>{esc(value)}</td>" for value in values)
        + "</tr>"
        for day, *values in sheet["rows"]
    )
    return f'''<table class="sample-sheet">
      <caption>{icon("report")}{esc(sheet["caption"])}</caption>
      <thead><tr>{headings}</tr></thead>
      <tbody>{rows}</tbody>
    </table>'''


def product(images, base, eager=True, spreadsheet=None):
    frames = []
    for img in images:
        mode = 'fetchpriority="high"' if eager and not frames else ('loading="lazy"' if not eager else '')
        label = f'<figcaption class="device__label">{esc(img["label"])}</figcaption>' if img.get("label") else ""
        frames.append(f'''<figure class="device{" device--single" if len(images) == 1 and not spreadsheet else ""}">
      <img class="device__image" src="{base}assets/shots/{esc(img["src"])}" alt="{esc(img["alt"])}"
           width="{int(img["width"])}" height="{int(img["height"])}" {mode} decoding="async">
      {label}
    </figure>''')
    comparison = " product--comparison" if spreadsheet else ""
    return f'''<div class="product{comparison}" data-motion="hero">
    <div class="product__grid" aria-hidden="true"></div>
    <div class="product__ring" aria-hidden="true"></div>
    <div class="product__devices">{sample_sheet(spreadsheet) if spreadsheet else ""}{"".join(frames)}</div>
  </div>'''


def hero(section, base, level=1):
    title = esc(section["title"])
    if section.get("accent") and section["accent"] in section["title"]:
        accent = esc(section["accent"])
        title = title.replace(accent, f'<span class="hero__accent">{accent}</span>', 1)
    images = section.get("images", [])
    label = f'<p class="hero__eyebrow" data-motion="hero">{esc(section["label"])}</p>' if section.get("label") else ""
    note = f'<p class="hero__note">{icon("check")}{esc(section["note"])}</p>' if section.get("note") else ""
    sid = esc(section["id"])
    return f'''<section class="hero" id="{sid}" aria-labelledby="{sid}-title">
  <div class="container hero__grid{" hero__grid--solo" if not images else ""}">
    <div class="hero__copy">
      {label}
      <h{level} class="hero__title" id="{sid}-title" data-motion="hero">{title}</h{level}>
      <p class="hero__lead" data-motion="hero">{esc(section["text"])}</p>
      <div class="hero__actions" data-motion="hero">{button(section["cta"])}{note}</div>
    </div>
    {product(images, base, eager=level == 1, spreadsheet=section.get("spreadsheet")) if images else ""}
  </div>
</section>'''


def feature_list(section):
    items = []
    for item in section["items"]:
        artwork = icon(item["icon"], "feature__icon") if item.get("icon") else ""
        items.append(f'''<article class="feature" data-motion="reveal">
      {artwork}<h3>{esc(item["title"])}</h3><p>{esc(item["text"])}</p>
    </article>''')
    compact_grid = " features__grid--three" if len(items) == 3 else ""
    return f'<div class="features__grid{compact_grid}">{"".join(items)}</div>'


def features(section, _):
    source = section.get("source")
    citation = f'<p class="features__source" data-motion="reveal">{link(source)}</p>' if source else ""
    split = "features__split" if section.get("layout") == "split" else ""
    body = f'<div>{feature_list(section)}{citation}</div>'
    return section_frame(section, "features", body, layout=split)


def steps_list(section):
    items = "".join(
        f'<li class="step" data-motion="reveal"><h3>{esc(item["title"])}</h3><p>{esc(item["text"])}</p></li>'
        for item in section["items"]
    )
    action = f'<div class="section-action" data-motion="reveal">{button(section["cta"])}</div>' if section.get("cta") else ""
    return f'<div class="steps__body"><ol class="steps__grid" role="list">{items}</ol>{action}</div>'


def plans(section):
    rendered = []
    for item in section["items"]:
        period = f'<span class="plan__period">{esc(item["period"])}</span>' if item.get("period") else ""
        featured = " plan--featured" if item.get("featured") else ""
        action = button(item["cta"], item.get("variant", "primary")) if item.get("cta") else ""
        title = f'<h3>{esc(item["title"])}</h3>' if item.get("title") else ""
        price = f'<p class="plan__price"><strong>{esc(item["price"])}</strong>{period}</p>' if item.get("price") else ""
        description = f'<p class="plan__description">{esc(item["text"])}</p>' if item.get("text") else ""
        note = f'<p class="plan__note">{esc(item["note"])}</p>' if item.get("note") else ""
        examples = "".join(f"<div><dt>{esc(size)}</dt><dd>{esc(cost)}</dd></div>" for size, cost in item.get("examples", []))
        breakdown = f'<dl class="plan__examples">{examples}</dl>' if examples else ""
        body = "\n      ".join(filter(None, (title, price, description, note, breakdown, action)))
        rendered.append(f'''<article class="plan{featured}" data-motion="reveal">
      {body}
    </article>''')
    single = " pricing__grid--single" if len(rendered) == 1 else ""
    note = f'<p>{esc(section["note"])}</p>' if section.get("note") else ""
    action = button(section["cta"]) if section.get("cta") else ""
    shared = f'<div class="pricing__shared" data-motion="reveal">{note}{action}</div>' if note or action else ""
    return f'<div class="pricing__grid{single}">{"".join(rendered)}</div>{shared}'


def faq_list(section):
    items = "".join(
        f'''<details class="faq" data-motion="reveal">
      <summary>{esc(item["title"])}{icon("plus")}</summary><p>{esc(item["text"])}</p>
    </details>''' for item in section["items"]
    )
    return f'<div class="faq__list">{items}</div>'


def section_frame(section, classes, body, center=False, layout=""):
    sid = esc(section["id"])
    return f'''<section class="section {classes}" id="{sid}" aria-labelledby="{sid}-title" data-motion-group>
  <div class="container {layout}">
    {section_heading(section, center)}
    {body}
  </div>
</section>'''


def conversion(section):
    sid = esc(section["id"])
    supporting = f'<p>{esc(section["text"])}</p>' if section.get("text") else ""
    return f'''<section class="conversion" id="{sid}" aria-labelledby="{sid}-title" data-motion-group>
  <div class="container conversion__row">
    <div data-motion="reveal"><h2 id="{sid}-title">{esc(section["title"])}</h2>{supporting}</div>
    <div data-motion="reveal">{button(section["cta"])}</div>
  </div>
</section>'''


def callout(section, _):
    label = f'<p class="eyebrow">{esc(section["label"])}</p>' if section.get("label") else ""
    sid = esc(section["id"])
    return f'''<section class="section callout" id="{sid}" aria-labelledby="{sid}-title" data-motion-group>
  <div class="container">
    <div class="callout__panel" data-motion="reveal">
      <div>{label}<h2 id="{sid}-title">{esc(section["title"])}</h2>
        <p class="callout__text">{esc(section["text"])}</p></div>
      {button(section["cta"])}
    </div>
  </div>
</section>'''


SECTIONS = {
    "hero": hero,
    "features": features,
    "callout": callout,
    "steps": lambda s, _: section_frame(s, "steps", steps_list(s), layout="steps__layout"),
    "pricing": lambda s, _: section_frame(s, "pricing", plans(s), center=True),
    "faq": lambda s, _: section_frame(s, "faq-section", faq_list(s), layout="faq__layout"),
    "conversion": lambda s, _: conversion(s),
}


def head(page, base, internal=False):
    title, description = esc(page["title"]), esc(page["description"])
    image = page.get("social_image", {
        "src": "https://www.bxclick.com/shots/panel-dark.webp",
        "alt": "Captura del panel de administración de BxClick",
    })
    metadata = '  <meta name="robots" content="noindex, nofollow">' if internal else f'''
  <link rel="canonical" href="{esc(page["canonical"])}">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="BxClick">
  <meta property="og:locale" content="es_ES">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{description}">
  <meta property="og:url" content="{esc(page["canonical"])}">
  <meta property="og:image" content="{esc(image["src"])}">
  <meta property="og:image:alt" content="{esc(image["alt"])}">'''
    docs_style = f'  <link rel="stylesheet" href="{base}assets/documentation.css">' if internal else ""
    return f'''<!doctype html>
<html lang="{esc(page["lang"])}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="theme-color" content="#111725">
  <title>{title}</title>
  <meta name="description" content="{description}">
{metadata}
  <link rel="icon" href="{base}assets/brand/bxclick-icon-full.svg" type="image/svg+xml">
  <link rel="stylesheet" href="{base}assets/theme.css">
{docs_style}
  <script src="{base}assets/vendor/gsap.min.js" defer></script>
  <script src="{base}assets/vendor/ScrollTrigger.min.js" defer></script>
  <script src="{base}assets/theme.js" defer></script>
</head>'''


def landing(page, base):
    enabled = [s for s in page["sections"] if s.get("enabled", True)]
    if sum(s["type"] == "hero" for s in enabled) != 1:
        raise ValueError("The page requires exactly one active hero to render its H1.")
    body = "\n".join(SECTIONS[s["type"]](s, base) for s in enabled)
    return f'''{head(page, base)}
<body>
  <a class="skip" href="#contenido">Saltar al contenido</a>
  {header(page, base)}
  <main id="contenido">
    {body}
  </main>
  {footer(page, base)}
</body>
</html>
'''


def build():
    from documentation import documentation, markdown_guide
    pages = [json.loads(path.read_text(encoding="utf-8")) for path in sorted((ROOT / "content").glob("*.json"))]
    page = next(entry for entry in pages if entry["slug"] == "control-horario-empresas")
    additional = [entry for entry in pages if entry is not page]
    outputs = {
        DIST / "index.html": landing(page, "./"),
        DIST / "documentation/index.html": documentation(page, additional),
        DIST / "documentation/guia-bxclick.md": markdown_guide(page, additional),
        **{DIST / entry["slug"] / "index.html": landing(entry, "../") for entry in pages},
    }
    for path, html in outputs.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(html, encoding="utf-8")


if __name__ == "__main__":
    build()
