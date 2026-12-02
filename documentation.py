"""Render the interactive component and token reference from the theme source."""
from copy import deepcopy
import json
import re

from render import (
    DIST, button, callout, esc, faq_list, feature_list, features, footer, head, header, hero, icon,
    plans, product, section_heading, steps_list, conversion,
)

TOKENS = {
    "Color": "cyan green brand-slate yellow ink heading muted night night-raised on-night muted-night background surface raised header accent-surface accent-border line line-strong accent focus error on-primary gradient",
    "Tipografía": "font small body lead h3 h2 h1 regular medium semibold bold line-body line-heading",
    "Espaciado y contenedores": "space-1 space-2 space-3 space-4 space-5 space-6 space-7 space-8 space-9 gutter section-space container reading header-height",
    "Bordes, iconos y sombras": "border radius-sm radius radius-lg radius-pill shadow shadow-device icon icon-tile",
    "Movimiento": "motion-ui motion-hero motion-reveal motion-stagger ease-ui ease-reveal",
}

# Each specimen below calls the same renderer used by the landing.
COMPONENTS = [
    ("cabecera", "Cabecera y menú móvil", "Presenta la marca, la navegación y las acciones de acceso y alta.",
     "Logo, navegación de anclas, enlace Acceder, CTA compacto y menú nativo sobre superficie oscura.",
     "brand y header.login/cta obligatorios. header.links opcional, en el orden deseado.",
     "Menú debajo de 64rem. Acceder se mueve al menú por debajo de 48rem.",
     "details alterna abierto y cerrado. Escape devuelve el foco a summary. Clic fuera o en un enlace cierra el menú.",
     "Sin animación de apertura. HTML nativo con mejora opcional en theme.js.",
     '<header class="header"><nav aria-label="Navegación principal">…</nav>\n<details class="menu" data-mobile-menu><summary>…</summary><nav>…</nav></details></header>'),
    ("acciones", "Botones, enlaces e iconos", "Dirigen a un fragmento o destino real y acompañan funciones con símbolos.",
     "Enlace con texto visible. Los iconos decorativos tienen aria-hidden y usan trazos SVG.",
     "href y label obligatorios. Variantes primary, outline y compact. registration opcional para atribución.",
     "Texto puede partir en varias líneas. Compact se reserva para la cabecera.",
     "Hover, foco visible y pulsación. No se usan estados disabled para enlaces.",
     "Transición CSS. JavaScript opcional para añadir parámetros permitidos a los enlaces de alta.",
     '<a class="btn btn--primary" href="https://app.bxclick.com/register" data-registration>Empieza gratis</a>\n<a class="text-link" href="#tokens">Design tokens</a>'),
    ("hero", "Hero", "Presenta el H1, la propuesta y la acción principal.",
     "Contenedor de dos columnas, texto, botón, nota y bloque visual.",
     "id, title, text y cta requeridos. label, accent, note, images y spreadsheet opcionales.",
     "A partir de 48rem muestra dos columnas. En móvil se apila con el texto primero.",
     "El CTA conserva el foco visible sobre fondo oscuro.",
     "Entrada escalonada con data-motion=hero. HTML y destino disponibles sin JavaScript.",
     '<section class="hero" aria-labelledby="inicio-title">\n  <div class="container hero__grid"><div class="hero__copy">\n    <h1 id="inicio-title" class="hero__title" data-motion="hero">…</h1>\n  </div></div>\n</section>'),
    ("producto", "Capturas de producto", "Expone pantallas reales con sus proporciones originales.",
     "Un grupo de figure, img y figcaption opcional, sobre fondo oscuro.",
     "Una o dos imágenes con src, alt, width y height. label opcional. spreadsheet agrega una tabla de ejemplo junto a una captura.",
     "Anchuras porcentuales y dimensiones intrínsecas. La segunda captura se desplaza verticalmente.",
     "Imágenes informativas con texto alternativo. El pie añade contexto visible.",
     "Comparte la entrada del hero. La primera captura prioriza la carga en la landing.",
     '<div class="product" data-motion="hero"><div class="product__devices">\n  <figure class="device"><img class="device__image" src="…" alt="…" width="780" height="1688"><figcaption class="device__label">…</figcaption></figure>\n</div></div>'),
    ("funciones", "Cuadrícula de funcionalidades", "Enumera capacidades con título y descripción breves.",
     "section-heading, cuadrícula de article y losetas de iconos lineales.",
     "Título y al menos un item con title y text. icon, source y layout: split son opcionales. source contiene label y href.",
     "Una columna, dos desde 34rem y hasta cuatro desde 64rem. La variante split separa el título desde 48rem.",
     "Lectura lineal de títulos y descripciones.",
     "Usa data-motion-group en el ancestro y data-motion=reveal en cada artículo.",
     '<div class="features__grid"><article class="feature" data-motion="reveal">\n  <h3>Fichaje digital</h3><p>…</p>\n</article></div>'),
    ("pasos", "Proceso por pasos", "Guía al visitante con una secuencia en orden.",
     "Cabecera, lista ordenada con contador CSS y CTA.",
     "Título e items con title y text requeridos. cta opcional.",
     "Apilado en móvil. Cabecera y lista de tres columnas desde 48rem.",
     "La numeración sigue el orden del contenido. El botón es un enlace real.",
     "Revelado escalonado por paso y CTA con ScrollTrigger.",
     '<ol class="steps__grid" role="list">\n  <li class="step" data-motion="reveal"><h3>Crea tu empresa</h3><p>…</p></li>\n</ol>'),
    ("bloque-cta", "Llamada a la acción intermedia", "Presenta una alternativa o resume los pasos antes de los precios.",
     "Panel destacado, título, texto de apoyo y CTA.",
     "id, title, text y cta requeridos. label opcional.",
     "Apilado en móvil. El botón pasa a la derecha a partir de 48rem.",
     "Enlace real con estados de hover, foco y pulsación.",
     "Revela el panel como una unidad mediante ScrollTrigger.",
     '<section class="section callout" data-motion-group>\n  <div class="container"><div class="callout__panel" data-motion="reveal">…</div></div>\n</section>'),
    ("planes", "Planes y precios", "Presenta los precios y las llamadas a la acción de uno o varios planes.",
     "Cabecera centrada y tarjetas con nombre, precio, detalle y enlace.",
     "items obligatorio. Cada plan puede incluir title, price, period, text, note, examples, cta, featured y variant. También se admite una nota y un CTA para toda la sección.",
     "Una columna en móvil o con un único plan. Con dos planes, dos columnas desde 40rem. El precio puede ocupar varias líneas.",
     "Plan estándar con borde neutro y destacado con fondo verde oscuro. CTA primary u outline.",
     "Revelado por tarjeta al entrar en pantalla.",
     '<div class="pricing__grid"><article class="plan plan--featured" data-motion="reveal">\n  <h3>Pro</h3><p class="plan__price"><strong>1,50 €</strong><span class="plan__period">…</span></p>\n</article></div>'),
    ("acordeon", "Preguntas frecuentes", "Permite abrir las respuestas de forma independiente.",
     "Cabecera, lista de details y summary con un icono decorativo.",
     "Título de sección y al menos un item con title y text.",
     "Una columna en móvil. Cabecera y preguntas en dos columnas desde 48rem.",
     "Cerrado, abierto, hover y foco. Activación con Espacio o Intro.",
     "El símbolo gira mediante CSS. La apertura es nativa y no requiere JavaScript.",
     '<details class="faq"><summary>¿Tengo que instalar algo? …</summary>\n  <p>Puedes fichar desde el móvil o el navegador.</p>\n</details>'),
    ("cierre", "Llamada final", "Repite el acceso al alta al concluir la lectura.",
     "Banda oscura con título, texto de apoyo y CTA.",
     "id, title y cta requeridos. text opcional.",
     "Apilado en móvil y alineado horizontalmente desde 48rem.",
     "Foco cian sobre el fondo oscuro. Destino y atribución como el resto de altas.",
     "Revelado en dos grupos de contenido con ScrollTrigger.",
     '<section class="conversion" data-motion-group>\n  <div class="container conversion__row"><div data-motion="reveal"><h2>…</h2></div>…</div>\n</section>'),
    ("pie", "Pie legal", "Ofrece los destinos legales verificados y un enlace de marca.",
     "Logotipo para fondo oscuro y navegación legal.",
     "brand y footer.links. Añadir control de consentimiento si la integración de producción lo requiere.",
     "Enlaces se ajustan en varias líneas cuando es necesario.",
     "Enlaces subrayados, foco visible y áreas táctiles de 44 px.",
     "Sin animación y sin dependencia de JavaScript en la maqueta.",
     '<footer class="footer"><div class="container footer__row">\n  <a class="logo" href="#inicio">…</a><nav aria-label="Información legal">…</nav>\n</div></footer>'),
]

BREAKPOINTS = (
    ("34rem / 544 px", "Funcionalidades en dos columnas"),
    ("40rem / 640 px", "Precios en dos columnas"),
    ("48rem / 768 px", "Hero y FAQ divididos, proceso en línea, Acceder fuera del menú"),
    ("64rem / 1024 px", "Navegación completa y cuatro columnas de funcionalidades"),
    ("70rem / 1120 px", "Ajuste de proporciones en el hero"),
)

INTEGRATION = [
    ("Estructura del tema", """Instala un tema dedicado en .theme/ dentro de la raíz de contenido configurada, por ejemplo docs/.theme/. Para un tema existente, agrega el layout a .overrides/<tema>/ dentro de esa raíz si tu configuración admite overrides. Configura baseURL como https://www.bxclick.com y valida la política de barras finales de tu despliegue. Incluye layout.bxm y page.bxm para contenido general. Usa landing.bxm como documento completo y delega el cuerpo a includes/sections/*.bxm. En una página Markdown, layout: landing selecciona el mismo archivo en ambos slots. Evita incluir variables.bodyFile desde landing.bxm, ya que apuntaría al propio archivo."""),
    ("Variables, datos y frontmatter", """Copia los tres JSON de content/ a docs/data/. bxSites carga JSON por nombre de archivo en variables.data. Crea un docs/<slug>/index.md para cada landing. Relaciona variables.page.urlPath con el nombre de datos y usa variables.page.title, description, ogImage y canonicalUrl para la cabecera. Verifica la forma de urlPath en el build instalado y fija baseURL para que se calcule canonicalUrl."""),
    ("Renderizado de secciones", """Recorre la lista sections en el orden del archivo. Omite enabled: false. Traduce el registro SECTIONS a un mapa de includes explícitamente permitidos. Escapa texto y atributos en BXM. Mantén una sección hero activa para el único H1. Actualiza header.links al editar identificadores. Para encabezados con fragmento de color, conserva el texto completo como una sola frase y envuelve el fragmento indicado por accent."""),
    ("CSS, recursos y GSAP", """Traslada dist/assets a .theme/assets. Usa themeAssetUrl('theme.css') y themeAssetUrl('theme.js') en el shell. Los archivos copiados bajo assets/theme/ preservan sus rutas relativas, incluidas las de fuentes. En las etiquetas directas de imagen y scripts, usa themeAssetUrl con la ruta pertinente y verifica basePath y los archivos copiados. Carga con defer, en este orden, GSAP, ScrollTrigger y theme.js. Conserva data-motion, data-motion-group y data-registration. El HTML inicial mantiene el contenido visible y respeta el ajuste de movimiento reducido."""),
    ("Contenido editorial y documentación", """page.bxm puede renderizar variables.page.contentHtml para páginas Markdown, con un layout contextual para la guía interna. Los bloques ::: include y ::: card-grid de bxSites son opciones editoriales para Markdown. Las secciones de marketing se trasladan con sus includes BXM para conservar las clases, semántica y animaciones. Excluye la guía de la navegación pública y aplica el control de acceso del entorno interno de producción."""),
    ("Validación e integraciones pendientes", """La maqueta se ejecuta como HTML estático. No se ejecutó un build nativo de bxSites. Verifica el resultado de bxSites build, las rutas, el prefijo basePath, los metadatos y los recursos copiados. Los CTA enlazan al registro real y conservan utm_* y los identificadores de clic habituales sin almacenamiento. La captura de atribución en la app, el consentimiento reutilizado, la confirmación de GTM-MZX8FWQN y GA4 G-3LXRD4ZYTJ y el evento sign_up único al completar un alta quedan pendientes de integración y verificación de extremo a extremo. El tema de referencia no instala etiquetas de medición ni realiza altas de prueba."""),
]

TREE = """bxsites.yaml             # source: docs
docs/
  .theme/
    layout.bxm
    page.bxm
    landing.bxm
    includes/
      header.bxm
      footer.bxm
      sections/           # hero, features, callout, steps, pricing, faq, conversion
    assets/               # copia de dist/assets
  control-horario-empresas/index.md
  registro-jornada-laboral/index.md
  fichaje-digital-pymes/index.md
  data/
    control-horario.json
    registro-jornada-laboral.json
    fichaje-digital-pymes.json"""

FRONTMATTER = """---
title: Software de control horario para empresas | BxClick
description: Gestiona los fichajes, las horas trabajadas y las incidencias de tu equipo desde un único lugar.
layout: landing
ogImage: https://www.bxclick.com/shots/panel-dark.webp
---"""

BXM = """<!--- Fragmento de landing.bxm. El archivo completo incluye head y landmarks. --->
<bx:script>
  variables.marketing = variables.data["control-horario"];
  variables.sectionTemplates = {
    hero: "hero", features: "features", callout: "callout", steps: "steps",
    pricing: "pricing", faq: "faq", conversion: "conversion"
  };
</bx:script>
<bx:loop array="#variables.marketing.sections#" index="variables.section">
  <bx:if (variables.section.enabled ?: true) && variables.sectionTemplates.keyExists(variables.section.type)>
    <bx:include template="#variables.themeDir#/includes/sections/#variables.sectionTemplates[variables.section.type]#.bxm">
  </bx:if>
</bx:loop>"""

ASSETS = [
    ("Marca BxClick", "full-dark en la cabecera, el pie y la guía. icon-full como favicon. El ZIP incluye full-light para fondos claros y cuatro variantes monocromas: icon-mono-dark, icon-mono-light, logo-mono-dark y logo-mono-light.", "https://github.com/Ortus-Solutions/ortus-artwork/tree/main/bxclick/SVG"),
    ("Capturas oficiales", "panel-dark.webp y fichar-dark.webp se usan en los heroes de control horario y pymes. informe-dark.webp se usa en el hero de normativa. correcciones-dark.webp aparece en la guía. El ZIP también conserva las cuatro capturas claras.", "https://www.bxclick.com/"),
    ("Hoja de ejemplo", "Tabla HTML ilustrativa con horarios ficticios, configurada en el JSON de pymes. Se presenta junto a la captura oficial de fichaje.", ""),
    ("Poppins", "Latin, pesos 400, 500, 600 y 700. WOFF2 alojado con el tema y licencia SIL OFL incluida.", "https://fonts.google.com/specimen/Poppins"),
    ("GSAP y ScrollTrigger", "Versión 3.13.0 alojada con el tema. Consulte los términos de GSAP antes de redistribuirlo como biblioteca.", "https://gsap.com/community/standard-license/"),
    ("Iconos de interfaz", "Trazos SVG del tema para fichaje, panel, informes, turnos, verificación, menú, cierre y FAQ. Se generan desde ICONS en render.py.", ""),
]

SOURCES = [
    ("Sitio oficial de BxClick", "https://www.bxclick.com/"),
    ("Repositorio bxSites", "https://github.com/ortus-boxlang/bx-sites"),
    ("Sitio de bxSites", "https://bxsites.io/"),
    ("Guía oficial de temas", "https://skills.boxlang.io/skills/raw/ortus-boxlang/bx-sites-skills/skills~bx-sites-themes"),
    ("Ejemplo oficial home.bxm", "https://github.com/ortus-boxlang/bx-sites/blob/development/docs/.overrides/bootstrap/home.bxm"),
    ("Guía de bloques de contenido", "https://skills.boxlang.io/skills/raw/ortus-boxlang/bx-sites-skills/skills~bx-sites-content-blocks"),
    ("Repositorio de proyecto BxClick", "https://github.com/jlainezsv/bxclick-landing-theme"),
]

DETAILS = [
    "El Word define marca, ancho, destinos, atribución y comprobaciones. Las diapositivas 2–10 del PowerPoint fijan la composición y los textos de las tres landings.",
    "El sitio comercial inspeccionado usa CSS propio servido en /_next/static/. La hoja principal no contiene firmas de Bootstrap ni de Tailwind. La maqueta aplica Poppins a toda la interfaz según el encargo. El sitio oficial usa Poppins en titulares e Inter en cuerpo.",
    "La dirección conserva el grafito, el cian y el verde de BxClick, su CTA degradado y sus capturas reales. La paleta oscura se aplica a toda la landing y a la documentación, con acentos menta para la jerarquía y superficies diferenciadas para el proceso, los precios y las preguntas.",
    "Cada landing tiene su propia URL canónica de producción y navegación por secciones. La portada y /control-horario-empresas/ muestran la misma maqueta. La guía vive en /documentation/ y lleva noindex.",
    "La landing no incluye un formulario, porque el flujo aprobado enlaza al registro de BxClick. La maqueta no instala cookies ni tecnologías de medición, por lo que no necesita el enlace Configurar cookies.",
]


def token_data():
    style = (DIST / "assets/theme.css").read_text()
    root = style.split(":root {", 1)[1].split("}", 1)[0]
    return dict(re.findall(r"--([\w-]+):([^;]+);", root))


def code(text):
    return f"<pre><code>{esc(text)}</code></pre>"


def docs_preview(page):
    return dict(zip((c[0] for c in COMPONENTS), [
        f'<div class="docs-header-demo">{header(page, "../")}<div class="docs-menu-demo">{header(page, "../")}</div></div>',
        '<div class="docs-actions">' + button(page["header"]["cta"]) +
        button(page["header"]["cta"], "outline") + button(page["header"]["cta"], compact=True) +
        '<a class="text-link" href="#tokens">Design tokens</a>' +
        "".join(icon(name, "feature__icon") for name in ("clock", "dashboard", "report", "calendar")) + "</div>",
    ]))


def documentation(page, additional):
    demo = deepcopy(page)
    demo["brand"]["home"] = "#hero"
    indexed = {section["type"]: section for section in demo["sections"]}
    for section in indexed.values():
        section["id"] = "demo-" + section["id"]
    demo["header"]["links"] = [s["id"] for s in demo["sections"] if s["type"] in ("features", "steps", "pricing", "faq")]
    info = {"lang": "es", "title": "Documentación del tema | BxClick", "description": "Guía interna del tema de landings BxClick."}
    base = "../"

    previews = docs_preview(demo)
    fs, ss, ps, qs = (indexed[k] for k in ("features", "steps", "pricing", "faq"))
    single = {"src": "informe-dark.webp", "alt": "Captura del informe de jornada en BxClick", "width": 780,
              "height": 1688, "label": "Informe de jornada"}
    corrections = {"src": "correcciones-dark.webp", "alt": "Cola de correcciones pendientes en BxClick", "width": 780,
                   "height": 1688, "label": "Correcciones"}
    variants = {entry["slug"]: {s["id"]: s for s in entry["sections"]} for entry in additional}
    sme = variants["fichaje-digital-pymes"]
    legal = variants["registro-jornada-laboral"]
    product_demo = sme["inicio"]
    comparison = product(product_demo["images"], base, eager=False, spreadsheet=product_demo["spreadsheet"])
    source_demo, split_demo, callout_demo = (
        {**legal[key], "id": "demo-" + key} for key in ("normativa", "registros", "papel-excel")
    )
    previews.update({
        "hero": hero(indexed["hero"], base, level=4),
        "producto": '<div class="docs-product">' + product([single, corrections], base, eager=False)
                    + product([single], base, eager=False) + comparison + "</div>",
        "funciones": f'<div class="container" id="{esc(fs["id"])}">{section_heading(fs)}{feature_list(fs)}</div>'
                     + features(source_demo, base) + features(split_demo, base),
        "pasos": f'<div class="container steps__layout" id="{esc(ss["id"])}">{section_heading(ss)}{steps_list(ss)}</div>',
        "bloque-cta": callout(callout_demo, base),
        "planes": f'<div class="container docs-plan-demos" id="{esc(ps["id"])}">{section_heading(ps, center=True)}'
                  + plans(ps) + plans(legal["precios"]) + plans(sme["precios"]) + "</div>",
        "acordeon": f'<div class="container faq__layout" id="{esc(qs["id"])}">{section_heading(qs)}{faq_list(qs)}</div>',
        "cierre": conversion(indexed["conversion"]),
        "pie": footer(demo, base),
    })
    tokens = token_data()
    palette = "".join(
        f'<li><span class="swatch" style="background:var(--{name})"></span><code>--{name}</code><small>{esc(tokens[name])}</small></li>'
        for name in TOKENS["Color"].split()
    )
    groups = "".join(
        f'<details class="docs-token-set"><summary>{esc(group)}</summary><dl>' +
        "".join(f'<div><dt><code>--{s}</code></dt><dd>{esc(tokens[s])}</dd></div>' for s in names.split()) + "</dl></details>"
        for group, names in TOKENS.items() if group != "Color"
    )
    blocks = []
    for sid, name, purpose, *facts, html in COMPONENTS:
        labels = ["Anatomía", "Configuración", "Responsive", "Estados", "Movimiento y JavaScript"]
        rows = "".join(f"<dt>{label}</dt><dd>{esc(value)}</dd>" for label, value in zip(labels, facts))
        blocks.append(f'''<article class="docs-component" id="{sid}">
          <h3>{esc(name)}</h3><p>{esc(purpose)}</p>
          <div class="docs-sample" data-motion-group>{re.sub(r"(<[/]?)h(2|3)(?=[ >])", lambda m: m[1] + ("h4" if m[2] == "2" else "h5"), previews[sid])}</div>
          <details class="docs-api"><summary>Configuración y HTML</summary><dl>{rows}</dl>{code(html)}</details>
        </article>''')
    order = "".join(
        f'<h3>{esc(entry.get("name", "Software de control horario"))}</h3>'
        f'<p><code>/{esc(entry["slug"])}/</code></p><ol class="docs-list">'
        + "".join(f'<li>{esc(section["title"])}</li>' for section in entry["sections"]) + "</ol>"
        for entry in [page, *additional]
    )
    mapping = "".join(f'<h3>{esc(title)}</h3><p>{esc(description)}</p>' for title, description in INTEGRATION)
    inventory = "".join(
        f'<li><strong>{esc(title)}</strong><p>{esc(description)}' +
        (f' <a class="text-link" href="{esc(url)}">Ver fuente</a>' if url else "") + "</p></li>"
        for title, description, url in ASSETS
    )
    details = "".join(f"<li>{esc(value)}</li>" for value in DETAILS)
    sources = "".join(f'<li><a class="text-link" href="{esc(url)}">{esc(title)}</a></li>' for title, url in SOURCES)
    indexes = [("resumen", "Resumen"), ("tokens", "Design tokens"), ("componentes", "Componentes"),
               ("composicion", "Composición"), ("bxs", "Integración bxSites"), ("recursos", "Recursos")]
    indexes = "".join(f'<a href="#{sid}">{label}</a>' for sid, label in indexes)
    breakpoints = "".join(f'<div><dt>{width}</dt><dd>{desc}</dd></div>' for width, desc in BREAKPOINTS)
    return f'''{head(info, base, internal=True)}
<body class="docs">
  <a class="skip" href="#documentacion">Saltar a la documentación</a>
  <header class="docs-top">
    <div class="container docs-top__row">
      <a class="logo" href="../"><img src="../assets/brand/bxclick-logo-full-dark.svg" width="1044" height="250" alt="BxClick"></a>
      <a class="text-link" href="../control-horario-empresas/">Ver landing</a>
    </div>
  </header>
  <main id="documentacion">
    <div class="docs-hero">
      <div class="container">
        <p class="docs-kicker">Guía de desarrollo</p>
        <h1>Tema de landings BxClick</h1>
        <p>Design tokens, componentes reutilizables y migración a bxSites.</p>
        <div class="docs-actions"><a class="btn btn--primary" href="bxclick-frontend.zip" download>Descargar código fuente</a>
          <a class="btn btn--outline" href="guia-bxclick.md" download>Descargar guía Markdown</a></div>
      </div>
    </div>
    <div class="container docs-layout">
      <nav class="docs-index" aria-label="Índice de la guía">{indexes}</nav>
      <div class="docs-main">
        <section id="resumen"><h2>Resumen del tema</h2>
          <p>Base común para landings B2B de BxClick. Usa HTML5 semántico, CSS estándar, JavaScript nativo y GSAP con ScrollTrigger 3.13.0. La retícula usa CSS Grid por sección y Flexbox para navegación, acciones y ajustes en línea. Los archivos en <code>dist/</code> funcionan en cualquier servidor estático. Python 3.10+ se usa solo si se quiere regenerar el HTML.</p>
          <ul class="docs-list">{details}</ul>
        </section>
        <section id="tokens"><h2>Design tokens</h2>
          <p>Los valores se generan desde el bloque <code>:root</code> de <code>theme.css</code>.</p>
          <ul class="swatches">{palette}</ul>
          <div class="docs-type"><b>Control horario</b><p>Poppins · Áéíóú · 1,50 €</p></div>
          {groups}<details class="docs-token-set"><summary>Breakpoints</summary><dl>{breakpoints}</dl></details>
        </section>
        <section id="componentes"><h2>Biblioteca de componentes</h2>
          <p>Los ejemplos comparten los mismos renderizadores, estilos e interacciones que la landing.</p>
          <nav class="docs-component-index" aria-label="Componentes">{''.join(f'<a href="#{c[0]}">{esc(c[1])}</a>' for c in COMPONENTS)}</nav>
          {''.join(blocks)}
        </section>
        <section id="composicion"><h2>Composición de las landings</h2>
          <p>Cabecera, bloques de contenido en el siguiente orden y pie legal.</p>
          {order}
          <p>Edita el JSON de la landing en <code>content/</code>. Cambia el orden de <code>sections</code>, edita <code>title</code>, <code>text</code>, <code>images</code> y <code>cta</code> o usa <code>enabled: false</code>. Mantén los ID únicos por página y referencia los activos locales. Regenera con <code>python3 render.py</code>.</p>
          {code('{"type": "features", "id": "funcionalidades", "enabled": false}')}
        </section>
        <section id="bxs"><h2>Integración con bxSites</h2>
          {mapping}{code(TREE)}
          <h3>Frontmatter de ejemplo</h3>{code(FRONTMATTER)}
          <h3>Datos de ejemplo</h3>{code('{"sections": [{"type": "conversion", "id": "empieza", "title": "Empieza a controlar la jornada de tu equipo", "cta": {"label": "Empieza gratis", "href": "https://app.bxclick.com/register", "registration": true}}]}')}
          <h3>Fragmento BXM de referencia</h3>{code(BXM)}
        </section>
        <section id="recursos"><h2>Inventario y fuentes</h2>
          <ul class="docs-list">{inventory}</ul>
          <p>Fuentes de contenido. <cite>BxClick - Instrucciones para las landings.docx</cite> y <cite>BxClick · Las tres landings.pptx</cite>.</p>
          <ul class="docs-list">{sources}</ul>
        </section>
      </div>
    </div>
  </main>
</body>
</html>
'''


def markdown_guide(page, additional):
    tokens = token_data()
    parts = ["# Tema de landings BxClick", "Guía interna para las tres landings.",
             "## Resumen", "Base estática con HTML5, CSS, JavaScript y GSAP 3.13.0. Sirve dist/ con cualquier servidor estático. Para regenerar los archivos HTML, ejecuta `python3 render.py` con Python 3.10 o posterior.",
             "\n".join("- " + item for item in DETAILS), "## Design tokens"]
    for group, names in TOKENS.items():
        parts.extend([f"### {group}", "| Token | Valor |\n| --- | --- |\n" +
                      "\n".join(f"| `--{name}` | `{tokens[name]}` |" for name in names.split())])
    parts.extend(["### Breakpoints", "\n".join(f"- {size}. {desc}." for size, desc in BREAKPOINTS), "## Componentes"])
    for _, name, purpose, *facts, html in COMPONENTS:
        labels = ["Anatomía", "Configuración", "Responsive", "Estados", "Movimiento y JavaScript"]
        parts.extend([f"### {name}", purpose, "\n".join(f"- **{label}.** {value}" for label, value in zip(labels, facts)),
                      f"```html\n{html}\n```"])
    parts.extend(["## Composición", "Cabecera, secciones ordenadas y pie legal."])
    for entry in [page, *additional]:
        parts.extend([f"### {entry.get('name', 'Software de control horario')}", f"`/{entry['slug']}/`",
                      "\n".join(f"{i}. {s['title']}" for i, s in enumerate(entry["sections"], 1))])
    parts.extend(["Edita el JSON de la landing en `content/`. Reordena `sections` o usa `enabled: false`. Cambia los objetos `images` y `cta`, y actualiza `header.links` cuando cambies identificadores. Ejecuta `python3 render.py` para regenerar los archivos.",
                  "## Integración con bxSites"])
    for title, copy in INTEGRATION:
        parts.extend([f"### {title}", copy])
    data = {"sections": [page["sections"][-1]]}
    parts.extend(["### Estructura de archivos", f"```text\n{TREE}\n```", "### Frontmatter", f"```yaml\n{FRONTMATTER}\n```",
                  "### Datos", f"```json\n{json.dumps(data, ensure_ascii=False, indent=2)}\n```",
                  "### Fragmento BXM de referencia", f"```html\n{BXM}\n```", "## Inventario"])
    for title, copy, url in ASSETS:
        parts.append(f"- **{title}.** {copy}" + (f" [Fuente]({url})" if url else ""))
    parts.extend(["## Fuentes", "Adjuntos BxClick - Instrucciones para las landings.docx y BxClick · Las tres landings.pptx.",
                  "\n".join(f"- [{title}]({url})" for title, url in SOURCES)])
    return "\n\n".join(parts) + "\n"
