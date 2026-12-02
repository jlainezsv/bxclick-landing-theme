# Tema de landings BxClick

Guía interna para las tres landings.

## Resumen

Base estática con HTML5, CSS, JavaScript y GSAP 3.13.0. Sirve dist/ con cualquier servidor estático. Para regenerar los archivos HTML, ejecuta `python3 render.py` con Python 3.10 o posterior.

- El Word define marca, ancho, destinos, atribución y comprobaciones. Las diapositivas 2–10 del PowerPoint fijan la composición y los textos de las tres landings.
- El sitio comercial inspeccionado usa CSS propio servido en /_next/static/. La hoja principal no contiene firmas de Bootstrap ni de Tailwind. La maqueta aplica Poppins a toda la interfaz según el encargo. El sitio oficial usa Poppins en titulares e Inter en cuerpo.
- La dirección conserva el grafito, el cian y el verde de BxClick, su CTA degradado y sus capturas reales. La paleta oscura se aplica a toda la landing y a la documentación, con acentos menta para la jerarquía y superficies diferenciadas para el proceso, los precios y las preguntas.
- Cada landing tiene su propia URL canónica de producción y navegación por secciones. La portada y /control-horario-empresas/ muestran la misma maqueta. La guía vive en /documentation/ y lleva noindex.
- La landing no incluye un formulario, porque el flujo aprobado enlaza al registro de BxClick. La maqueta no instala cookies ni tecnologías de medición, por lo que no necesita el enlace Configurar cookies.

## Design tokens

### Color

| Token | Valor |
| --- | --- |
| `--cyan` | `#00dbff` |
| `--green` | `#00ff78` |
| `--brand-slate` | `#303446` |
| `--yellow` | `#fff500` |
| `--ink` | `#e4eaf4` |
| `--heading` | `#f9fbff` |
| `--muted` | `#b4c0d3` |
| `--night` | `#111725` |
| `--night-raised` | `#1a2030` |
| `--on-night` | `#f9fbff` |
| `--muted-night` | `#c4ccda` |
| `--background` | `#151b29` |
| `--surface` | `#1b2232` |
| `--raised` | `#20293b` |
| `--header` | `#111725` |
| `--accent-surface` | `#173735` |
| `--accent-border` | `#569988` |
| `--line` | `#354155` |
| `--line-strong` | `#738298` |
| `--accent` | `#86efd6` |
| `--focus` | `#46e3ff` |
| `--error` | `#ffa5a5` |
| `--on-primary` | `#111725` |
| `--gradient` | `linear-gradient(105deg,var(--cyan),var(--green))` |

### Tipografía

| Token | Valor |
| --- | --- |
| `--font` | `Poppins,system-ui,sans-serif` |
| `--small` | `.875rem` |
| `--body` | `1rem` |
| `--lead` | `1.125rem` |
| `--h3` | `1.125rem` |
| `--h2` | `clamp(1.875rem,1.38rem + 1.65vw,2.8rem)` |
| `--h1` | `clamp(2.25rem,1.5rem + 3.8vw,4.25rem)` |
| `--regular` | `400` |
| `--medium` | `500` |
| `--semibold` | `600` |
| `--bold` | `700` |
| `--line-body` | `1.68` |
| `--line-heading` | `1.14` |

### Espaciado y contenedores

| Token | Valor |
| --- | --- |
| `--space-1` | `.25rem` |
| `--space-2` | `.5rem` |
| `--space-3` | `.75rem` |
| `--space-4` | `1rem` |
| `--space-5` | `1.5rem` |
| `--space-6` | `2rem` |
| `--space-7` | `3rem` |
| `--space-8` | `4rem` |
| `--space-9` | `6rem` |
| `--gutter` | `clamp(1rem,4vw,2.5rem)` |
| `--section-space` | `clamp(3.5rem,7vw,6.25rem)` |
| `--container` | `75rem` |
| `--reading` | `43rem` |
| `--header-height` | `4.5rem` |

### Bordes, iconos y sombras

| Token | Valor |
| --- | --- |
| `--border` | `1px solid var(--line)` |
| `--radius-sm` | `.5rem` |
| `--radius` | `.875rem` |
| `--radius-lg` | `1.375rem` |
| `--radius-pill` | `999px` |
| `--shadow` | `0 16px 48px -24px #070c17cc` |
| `--shadow-device` | `0 22px 42px #070c17bb` |
| `--icon` | `1.5rem` |
| `--icon-tile` | `3rem` |

### Movimiento

| Token | Valor |
| --- | --- |
| `--motion-ui` | `180ms` |
| `--motion-hero` | `.64s` |
| `--motion-reveal` | `.6s` |
| `--motion-stagger` | `.085s` |
| `--ease-ui` | `cubic-bezier(.2,.7,.2,1)` |
| `--ease-reveal` | `power2.out` |

### Breakpoints

- 34rem / 544 px. Funcionalidades en dos columnas.
- 40rem / 640 px. Precios en dos columnas.
- 48rem / 768 px. Hero y FAQ divididos, proceso en línea, Acceder fuera del menú.
- 64rem / 1024 px. Navegación completa y cuatro columnas de funcionalidades.
- 70rem / 1120 px. Ajuste de proporciones en el hero.

## Componentes

### Cabecera y menú móvil

Presenta la marca, la navegación y las acciones de acceso y alta.

- **Anatomía.** Logo, navegación de anclas, enlace Acceder, CTA compacto y menú nativo sobre superficie oscura.
- **Configuración.** brand y header.login/cta obligatorios. header.links opcional, en el orden deseado.
- **Responsive.** Menú debajo de 64rem. Acceder se mueve al menú por debajo de 48rem.
- **Estados.** details alterna abierto y cerrado. Escape devuelve el foco a summary. Clic fuera o en un enlace cierra el menú.
- **Movimiento y JavaScript.** Sin animación de apertura. HTML nativo con mejora opcional en theme.js.

```html
<header class="header"><nav aria-label="Navegación principal">…</nav>
<details class="menu" data-mobile-menu><summary>…</summary><nav>…</nav></details></header>
```

### Botones, enlaces e iconos

Dirigen a un fragmento o destino real y acompañan funciones con símbolos.

- **Anatomía.** Enlace con texto visible. Los iconos decorativos tienen aria-hidden y usan trazos SVG.
- **Configuración.** href y label obligatorios. Variantes primary, outline y compact. registration opcional para atribución.
- **Responsive.** Texto puede partir en varias líneas. Compact se reserva para la cabecera.
- **Estados.** Hover, foco visible y pulsación. No se usan estados disabled para enlaces.
- **Movimiento y JavaScript.** Transición CSS. JavaScript opcional para añadir parámetros permitidos a los enlaces de alta.

```html
<a class="btn btn--primary" href="https://app.bxclick.com/register" data-registration>Empieza gratis</a>
<a class="text-link" href="#tokens">Design tokens</a>
```

### Hero

Presenta el H1, la propuesta y la acción principal.

- **Anatomía.** Contenedor de dos columnas, texto, botón, nota y bloque visual.
- **Configuración.** id, title, text y cta requeridos. label, accent, note, images y spreadsheet opcionales.
- **Responsive.** A partir de 48rem muestra dos columnas. En móvil se apila con el texto primero.
- **Estados.** El CTA conserva el foco visible sobre fondo oscuro.
- **Movimiento y JavaScript.** Entrada escalonada con data-motion=hero. HTML y destino disponibles sin JavaScript.

```html
<section class="hero" aria-labelledby="inicio-title">
  <div class="container hero__grid"><div class="hero__copy">
    <h1 id="inicio-title" class="hero__title" data-motion="hero">…</h1>
  </div></div>
</section>
```

### Capturas de producto

Expone pantallas reales con sus proporciones originales.

- **Anatomía.** Un grupo de figure, img y figcaption opcional, sobre fondo oscuro.
- **Configuración.** Una o dos imágenes con src, alt, width y height. label opcional. spreadsheet agrega una tabla de ejemplo junto a una captura.
- **Responsive.** Anchuras porcentuales y dimensiones intrínsecas. La segunda captura se desplaza verticalmente.
- **Estados.** Imágenes informativas con texto alternativo. El pie añade contexto visible.
- **Movimiento y JavaScript.** Comparte la entrada del hero. La primera captura prioriza la carga en la landing.

```html
<div class="product" data-motion="hero"><div class="product__devices">
  <figure class="device"><img class="device__image" src="…" alt="…" width="780" height="1688"><figcaption class="device__label">…</figcaption></figure>
</div></div>
```

### Cuadrícula de funcionalidades

Enumera capacidades con título y descripción breves.

- **Anatomía.** section-heading, cuadrícula de article y losetas de iconos lineales.
- **Configuración.** Título y al menos un item con title y text. icon, source y layout: split son opcionales. source contiene label y href.
- **Responsive.** Una columna, dos desde 34rem y hasta cuatro desde 64rem. La variante split separa el título desde 48rem.
- **Estados.** Lectura lineal de títulos y descripciones.
- **Movimiento y JavaScript.** Usa data-motion-group en el ancestro y data-motion=reveal en cada artículo.

```html
<div class="features__grid"><article class="feature" data-motion="reveal">
  <h3>Fichaje digital</h3><p>…</p>
</article></div>
```

### Proceso por pasos

Guía al visitante con una secuencia en orden.

- **Anatomía.** Cabecera, lista ordenada con contador CSS y CTA.
- **Configuración.** Título e items con title y text requeridos. cta opcional.
- **Responsive.** Apilado en móvil. Cabecera y lista de tres columnas desde 48rem.
- **Estados.** La numeración sigue el orden del contenido. El botón es un enlace real.
- **Movimiento y JavaScript.** Revelado escalonado por paso y CTA con ScrollTrigger.

```html
<ol class="steps__grid" role="list">
  <li class="step" data-motion="reveal"><h3>Crea tu empresa</h3><p>…</p></li>
</ol>
```

### Llamada a la acción intermedia

Presenta una alternativa o resume los pasos antes de los precios.

- **Anatomía.** Panel destacado, título, texto de apoyo y CTA.
- **Configuración.** id, title, text y cta requeridos. label opcional.
- **Responsive.** Apilado en móvil. El botón pasa a la derecha a partir de 48rem.
- **Estados.** Enlace real con estados de hover, foco y pulsación.
- **Movimiento y JavaScript.** Revela el panel como una unidad mediante ScrollTrigger.

```html
<section class="section callout" data-motion-group>
  <div class="container"><div class="callout__panel" data-motion="reveal">…</div></div>
</section>
```

### Planes y precios

Presenta los precios y las llamadas a la acción de uno o varios planes.

- **Anatomía.** Cabecera centrada y tarjetas con nombre, precio, detalle y enlace.
- **Configuración.** items obligatorio. Cada plan puede incluir title, price, period, text, note, examples, cta, featured y variant. También se admite una nota y un CTA para toda la sección.
- **Responsive.** Una columna en móvil o con un único plan. Con dos planes, dos columnas desde 40rem. El precio puede ocupar varias líneas.
- **Estados.** Plan estándar con borde neutro y destacado con fondo verde oscuro. CTA primary u outline.
- **Movimiento y JavaScript.** Revelado por tarjeta al entrar en pantalla.

```html
<div class="pricing__grid"><article class="plan plan--featured" data-motion="reveal">
  <h3>Pro</h3><p class="plan__price"><strong>1,50 €</strong><span class="plan__period">…</span></p>
</article></div>
```

### Preguntas frecuentes

Permite abrir las respuestas de forma independiente.

- **Anatomía.** Cabecera, lista de details y summary con un icono decorativo.
- **Configuración.** Título de sección y al menos un item con title y text.
- **Responsive.** Una columna en móvil. Cabecera y preguntas en dos columnas desde 48rem.
- **Estados.** Cerrado, abierto, hover y foco. Activación con Espacio o Intro.
- **Movimiento y JavaScript.** El símbolo gira mediante CSS. La apertura es nativa y no requiere JavaScript.

```html
<details class="faq"><summary>¿Tengo que instalar algo? …</summary>
  <p>Puedes fichar desde el móvil o el navegador.</p>
</details>
```

### Llamada final

Repite el acceso al alta al concluir la lectura.

- **Anatomía.** Banda oscura con título, texto de apoyo y CTA.
- **Configuración.** id, title y cta requeridos. text opcional.
- **Responsive.** Apilado en móvil y alineado horizontalmente desde 48rem.
- **Estados.** Foco cian sobre el fondo oscuro. Destino y atribución como el resto de altas.
- **Movimiento y JavaScript.** Revelado en dos grupos de contenido con ScrollTrigger.

```html
<section class="conversion" data-motion-group>
  <div class="container conversion__row"><div data-motion="reveal"><h2>…</h2></div>…</div>
</section>
```

### Pie legal

Ofrece los destinos legales verificados y un enlace de marca.

- **Anatomía.** Logotipo para fondo oscuro y navegación legal.
- **Configuración.** brand y footer.links. Añadir control de consentimiento si la integración de producción lo requiere.
- **Responsive.** Enlaces se ajustan en varias líneas cuando es necesario.
- **Estados.** Enlaces subrayados, foco visible y áreas táctiles de 44 px.
- **Movimiento y JavaScript.** Sin animación y sin dependencia de JavaScript en la maqueta.

```html
<footer class="footer"><div class="container footer__row">
  <a class="logo" href="#inicio">…</a><nav aria-label="Información legal">…</nav>
</div></footer>
```

## Composición

Cabecera, secciones ordenadas y pie legal.

### Software de control horario

`/control-horario-empresas/`

1. Software de control horario para empresas
2. Todo lo que necesitas para gestionar la jornada
3. Empieza a fichar en tres pasos
4. Un precio que se adapta a tu empresa
5. Preguntas frecuentes
6. Empieza a controlar la jornada de tu equipo

### Fichaje digital para pymes

`/fichaje-digital-pymes/`

1. Deja atrás el papel y Excel para controlar la jornada
2. ¿Te resulta familiar?
3. Tu equipo ficha y tú ves la jornada
4. Empieza en tres pasos
5. Paga según el tamaño de tu equipo
6. Preguntas frecuentes
7. Menos hojas de cálculo

### Registro de jornada laboral

`/registro-jornada-laboral/`

1. ¿Está tu empresa preparada para una inspección de trabajo?
2. Qué exige la normativa española
3. Ten los registros a mano
4. ¿Sigues usando papel o Excel?
5. BxClick Pro para tu empresa
6. Preguntas frecuentes
7. Ten los registros preparados

Edita el JSON de la landing en `content/`. Reordena `sections` o usa `enabled: false`. Cambia los objetos `images` y `cta`, y actualiza `header.links` cuando cambies identificadores. Ejecuta `python3 render.py` para regenerar los archivos.

## Integración con bxSites

### Estructura del tema

Instala un tema dedicado en .theme/ dentro de la raíz de contenido configurada, por ejemplo docs/.theme/. Para un tema existente, agrega el layout a .overrides/<tema>/ dentro de esa raíz si tu configuración admite overrides. Configura baseURL como https://www.bxclick.com y valida la política de barras finales de tu despliegue. Incluye layout.bxm y page.bxm para contenido general. Usa landing.bxm como documento completo y delega el cuerpo a includes/sections/*.bxm. En una página Markdown, layout: landing selecciona el mismo archivo en ambos slots. Evita incluir variables.bodyFile desde landing.bxm, ya que apuntaría al propio archivo.

### Variables, datos y frontmatter

Copia los tres JSON de content/ a docs/data/. bxSites carga JSON por nombre de archivo en variables.data. Crea un docs/<slug>/index.md para cada landing. Relaciona variables.page.urlPath con el nombre de datos y usa variables.page.title, description, ogImage y canonicalUrl para la cabecera. Verifica la forma de urlPath en el build instalado y fija baseURL para que se calcule canonicalUrl.

### Renderizado de secciones

Recorre la lista sections en el orden del archivo. Omite enabled: false. Traduce el registro SECTIONS a un mapa de includes explícitamente permitidos. Escapa texto y atributos en BXM. Mantén una sección hero activa para el único H1. Actualiza header.links al editar identificadores. Para encabezados con fragmento de color, conserva el texto completo como una sola frase y envuelve el fragmento indicado por accent.

### CSS, recursos y GSAP

Traslada dist/assets a .theme/assets. Usa themeAssetUrl('theme.css') y themeAssetUrl('theme.js') en el shell. Los archivos copiados bajo assets/theme/ preservan sus rutas relativas, incluidas las de fuentes. En las etiquetas directas de imagen y scripts, usa themeAssetUrl con la ruta pertinente y verifica basePath y los archivos copiados. Carga con defer, en este orden, GSAP, ScrollTrigger y theme.js. Conserva data-motion, data-motion-group y data-registration. El HTML inicial mantiene el contenido visible y respeta el ajuste de movimiento reducido.

### Contenido editorial y documentación

page.bxm puede renderizar variables.page.contentHtml para páginas Markdown, con un layout contextual para la guía interna. Los bloques ::: include y ::: card-grid de bxSites son opciones editoriales para Markdown. Las secciones de marketing se trasladan con sus includes BXM para conservar las clases, semántica y animaciones. Excluye la guía de la navegación pública y aplica el control de acceso del entorno interno de producción.

### Validación e integraciones pendientes

La maqueta se ejecuta como HTML estático. No se ejecutó un build nativo de bxSites. Verifica el resultado de bxSites build, las rutas, el prefijo basePath, los metadatos y los recursos copiados. Los CTA enlazan al registro real y conservan utm_* y los identificadores de clic habituales sin almacenamiento. La captura de atribución en la app, el consentimiento reutilizado, la confirmación de GTM-MZX8FWQN y GA4 G-3LXRD4ZYTJ y el evento sign_up único al completar un alta quedan pendientes de integración y verificación de extremo a extremo. El tema de referencia no instala etiquetas de medición ni realiza altas de prueba.

### Estructura de archivos

```text
bxsites.yaml             # source: docs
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
    fichaje-digital-pymes.json
```

### Frontmatter

```yaml
---
title: Software de control horario para empresas | BxClick
description: Gestiona los fichajes, las horas trabajadas y las incidencias de tu equipo desde un único lugar.
layout: landing
ogImage: https://www.bxclick.com/shots/panel-dark.webp
---
```

### Datos

```json
{
  "sections": [
    {
      "type": "conversion",
      "id": "empieza",
      "title": "Empieza a controlar la jornada de tu equipo",
      "text": "Crea tu cuenta e invita a tus empleados.",
      "cta": {
        "label": "Empieza gratis",
        "href": "https://app.bxclick.com/register",
        "registration": true
      }
    }
  ]
}
```

### Fragmento BXM de referencia

```html
<!--- Fragmento de landing.bxm. El archivo completo incluye head y landmarks. --->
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
</bx:loop>
```

## Inventario

- **Marca BxClick.** full-dark en la cabecera, el pie y la guía. icon-full como favicon. El ZIP incluye full-light para fondos claros y cuatro variantes monocromas: icon-mono-dark, icon-mono-light, logo-mono-dark y logo-mono-light. [Fuente](https://github.com/Ortus-Solutions/ortus-artwork/tree/main/bxclick/SVG)

- **Capturas oficiales.** panel-dark.webp y fichar-dark.webp se usan en los heroes de control horario y pymes. informe-dark.webp se usa en el hero de normativa. correcciones-dark.webp aparece en la guía. El ZIP también conserva las cuatro capturas claras. [Fuente](https://www.bxclick.com/)

- **Hoja de ejemplo.** Tabla HTML ilustrativa con horarios ficticios, configurada en el JSON de pymes. Se presenta junto a la captura oficial de fichaje.

- **Poppins.** Latin, pesos 400, 500, 600 y 700. WOFF2 alojado con el tema y licencia SIL OFL incluida. [Fuente](https://fonts.google.com/specimen/Poppins)

- **GSAP y ScrollTrigger.** Versión 3.13.0 alojada con el tema. Consulte los términos de GSAP antes de redistribuirlo como biblioteca. [Fuente](https://gsap.com/community/standard-license/)

- **Iconos de interfaz.** Trazos SVG del tema para fichaje, panel, informes, turnos, verificación, menú, cierre y FAQ. Se generan desde ICONS en render.py.

## Fuentes

Adjuntos BxClick - Instrucciones para las landings.docx y BxClick · Las tres landings.pptx.

- [Sitio oficial de BxClick](https://www.bxclick.com/)
- [Repositorio bxSites](https://github.com/ortus-boxlang/bx-sites)
- [Sitio de bxSites](https://bxsites.io/)
- [Guía oficial de temas](https://skills.boxlang.io/skills/raw/ortus-boxlang/bx-sites-skills/skills~bx-sites-themes)
- [Ejemplo oficial home.bxm](https://github.com/ortus-boxlang/bx-sites/blob/development/docs/.overrides/bootstrap/home.bxm)
- [Guía de bloques de contenido](https://skills.boxlang.io/skills/raw/ortus-boxlang/bx-sites-skills/skills~bx-sites-content-blocks)
- [Repositorio de proyecto BxClick](https://github.com/jlainezsv/bxclick-landing-theme)
