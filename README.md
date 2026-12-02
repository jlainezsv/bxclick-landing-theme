# Tema de landings BxClick

Tres landings independientes con un tema oscuro compartido, contenido en JSON y navegación interna por sección. El repositorio entrega HTML estático listo para alojar. La migración a plantillas nativas de bxSites se describe abajo y queda por validar en el proyecto receptor.

| Landing | Ruta | Contenido |
| --- | --- | --- |
| Software de control horario | `/control-horario-empresas/` | [control-horario.json](content/control-horario.json) |
| Registro de jornada laboral | `/registro-jornada-laboral/` | [registro-jornada-laboral.json](content/registro-jornada-laboral.json) |
| Fichaje digital para pymes | `/fichaje-digital-pymes/` | [fichaje-digital-pymes.json](content/fichaje-digital-pymes.json) |

## Qué reutilizar

| Pieza | Archivo | Responsabilidad |
| --- | --- | --- |
| Datos de página | [content/](content/) | Título SEO, canónica, metadatos sociales, cabecera, pie, textos aprobados, imágenes, CTA y composición. |
| Tokens y componentes | [theme.css](dist/assets/theme.css) | El bloque `:root` define colores, Poppins, escala, espacio, bordes, foco y tiempos. Las clases de componente traducen estos tokens a layouts y estados. |
| Interacciones | [theme.js](dist/assets/theme.js) | Menú móvil, inicialización de GSAP y ScrollTrigger, movimiento reducido y propagación de parámetros en enlaces de alta. |
| Estructura HTML | [render.py](render.py) | Shell, cabecera, pie y registro `SECTIONS`. Los HTML de cada ruta en `dist/` permiten copiar la estructura ya renderizada. |
| Recursos | [dist/assets/](dist/assets/) | SVG oficiales, capturas WebP, Poppins y librerías GSAP 3.13.0. |
| Guía y ejemplos | [guía Markdown](dist/documentation/guia-bxclick.md) | Variantes, anatomía, configuración y ejemplos. Para ver la biblioteca interactiva, sirve `dist/` y abre `/documentation/`. |

**Contrato de composición.** El array `sections` controla el orden. Cada bloque tiene `type` e `id`, y `enabled: false` permite omitirlo. Mantén un `hero` activo con el único H1. Define las anclas por página con `header.links` y conserva las landings separadas. Las secciones compartidas son `hero`, `features`, `steps`, `callout`, `pricing`, `faq` y `conversion`.

**Contrato de estilos.** Carga una sola copia de `theme.css`. Conserva `.container`, `.section` y las clases BEM de cada componente para mantener los 1.200 px máximos, los breakpoints y la composición móvil. Para ajustes globales, cambia los tokens en `:root`. Para una variante, extiende el componente con un modificador, como `.plan--featured` o `.product--comparison`. Mantén las dimensiones de las capturas y sus textos alternativos.

**Contrato de interacción.** Conserva `data-mobile-menu`, `data-motion`, `data-motion-group` y `data-registration`. Carga con `defer` y en este orden `vendor/gsap.min.js`, `vendor/ScrollTrigger.min.js` y `theme.js`. Los enlaces, el menú móvil y las FAQ funcionan con su HTML nativo. La atribución y el movimiento son mejoras de JavaScript.

## Opción 1. Alojar las páginas estáticas

1. Clona el repo y entra en el directorio.

   ```sh
   git clone https://github.com/jlainezsv/bxclick-landing-theme.git
   cd bxclick-landing-theme
   ```

2. Para probar localmente, ejecuta `python3 -m http.server 8000 --directory dist` y abre las rutas de la tabla en `http://localhost:8000`. Para publicarlas, configura `dist/` como raíz de documentos o directorio de publicación con soporte para `index.html` en subdirectorios. No hace falta un comando de build.
3. Si el dominio ya aloja otro sitio, copia las tres carpetas de ruta y `dist/assets/` bajo la misma raíz de publicación. Conserva la relación `<raíz>/<ruta>/index.html` y `<raíz>/assets/`, porque los HTML enlazan los recursos con `../assets/`. Si `/assets/` ya existe y necesitas aislar los archivos, copia los recursos bajo un subdirectorio propio y ajusta las referencias de los HTML sin separar el CSS de sus carpetas `fonts/` y `vendor/`.
4. Publica `dist/index.html` solo si quieres que la raíz muestre **Software de control horario**. Reserva `dist/documentation/` para uso interno. La etiqueta `noindex` de la guía indica a los buscadores que no la indexen. Para restringir su acceso, utiliza el control de acceso de tu hosting.
5. Revisa las canónicas y `og:url` cuando el dominio o la política de barras finales cambien. Tras editar el contenido, ejecuta `python3 render.py` con Python 3.10+ y vuelve a copiar los HTML generados. Python se usa únicamente al regenerar.

También puedes extraer [bxclick-frontend.zip](dist/documentation/bxclick-frontend.zip). La exportación contiene el código, los datos, la guía y el HTML generado. Si sirves esa copia y quieres habilitar el botón de descarga de la guía, copia el ZIP completo a `dist/documentation/bxclick-frontend.zip`.

## Opción 2. Integrar el diseño en bxSites

1. **Localiza el directorio de contenido.** Lee el valor `source` de la configuración del proyecto receptor. En los ejemplos siguientes se usa `docs/`. Si el proyecto tiene un tema general activo, usa `docs/.overrides/<tema>/landing.bxm` cuando su configuración admita overrides. Si el proyecto ya usa `docs/.theme/`, agrega allí `landing.bxm`. Para un tema dedicado nuevo, crea `docs/.theme/` con `layout.bxm` y `page.bxm` además de `landing.bxm`. El archivo `layout.bxm` es el shell general y `page.bxm` renderiza `variables.page.contentHtml`. [Convenciones oficiales de temas](https://skills.boxlang.io/skills/raw/ortus-boxlang/bx-sites-skills/skills~bx-sites-themes)
2. **Copia los datos y crea las rutas.** Copia los tres JSON a `docs/data/`. Para cada ruta, crea `docs/<slug>/index.md` con su frontmatter. Los datos están disponibles en `variables.data` con el nombre de archivo sin extensión, por ejemplo `variables.data["control-horario"]`. Resuelve la clave usando `variables.page.urlPath` de acuerdo con la forma que entregue tu versión de bxSites. La primera ruta se mapea explícitamente de `control-horario-empresas` a `control-horario`. Las otras dos coinciden con el nombre de su JSON.
3. **Extrae el layout y sus bloques.** Usa el HTML renderizado de `dist/<slug>/index.html` y sus renderizadores en `render.py` como referencia. `landing.bxm` es un documento completo con `head`, cabecera, `main` y pie. Extrae cabecera, pie y cada tipo de sección a includes BXM del mismo tema. Recorre `sections` en orden, omite `enabled: false` y limita los includes a un mapa explícito de los siete tipos. Escapa los textos y atributos al renderizar. En páginas Markdown, `layout: landing` resuelve el mismo archivo en los slots de shell y cuerpo, así que `landing.bxm` debe incluir sus propios parciales. Incluir `variables.bodyFile` ahí haría que se incluyera a sí mismo.
4. **Copia los recursos compartidos.** En un tema dedicado, copia `dist/assets/` a `docs/.theme/assets/`; con overrides, a `docs/.overrides/<tema>/assets/`. Conserva nombres y subdirectorios para que funcionen las referencias CSS a fuentes. Usa `themeAssetUrl("theme.css")` para el CSS y el mismo helper con `theme.js`, `vendor/gsap.min.js`, `vendor/ScrollTrigger.min.js`, `brand/…` y `shots/…`. Comprueba las URLs emitidas con el `basePath` de destino.
5. **Valida antes de alojar.** Ajusta `baseURL` y usa `variables.page.canonicalUrl` en el layout. Ejecuta `bxSites build` en el proyecto receptor y comprueba las rutas y los recursos desde el directorio de salida. Verifica que cada página tenga un solo H1, conserve su copia aprobada, quepa desde 320 px y funcione con teclado y movimiento reducido. Comprueba que cada CTA lleve a `https://app.bxclick.com/register` con los parámetros de campaña y que no existan enlaces entre las landings. Antes de activar anuncios, valida por separado consentimiento, atribución en la aplicación y un único `sign_up` tras completar el alta. [Guía de componentes y migración](dist/documentation/guia-bxclick.md)

Ejemplo de `docs/registro-jornada-laboral/index.md`:

```yaml
---
title: Registro de jornada laboral | BxClick
description: Digitaliza el registro de jornada, organiza el historial de fichajes y prepara los informes de tu equipo.
layout: landing
ogImage: https://www.bxclick.com/shots/informe-dark.webp
---
```

## Prompts para el equipo de desarrollo

Los prompts suponen que el agente puede leer este repositorio y el proyecto bxSites receptor. Úsalos por separado para revisar primero el diseño o juntos para completar la integración.

### 1. Extraer el layout y el sistema de estilos

```text
Actúa como frontend developer. Lee este README y la guía dist/documentation/guia-bxclick.md.
Usa content/*.json, render.py y el HTML de las tres rutas en dist/ para localizar el
shell, cabecera, hero, secciones, FAQ y pie. Usa el bloque :root de dist/assets/theme.css
como fuente de los tokens. Revisa también dist/assets/theme.js, las fuentes y las
capturas para identificar sus dependencias.

Prepara el tema reutilizable para mi proyecto. Extrae la estructura de cada bloque
y propón una correspondencia de archivo por componente. Mantén una sola hoja
theme.css con sus tokens, clases, variantes oscuras y breakpoints. Conserva Poppins,
las dimensiones de las capturas, el foco, los atributos data-* y la jerarquía original.
Separa los textos, imágenes y CTA de los parciales para que las tres páginas se
compongan desde los JSON. Usa una estructura de datos por landing y evita enlaces entre ellas.

Entrega la correspondencia de archivos, la lista de recursos y un checklist de
comparación a 320, 768, 1440 y 1920 px. Identifica qué archivos son fuente, cuáles
se generan y qué partes de la configuración del sitio receptor hay que respetar.
```

### 2. Integrar y validar en un proyecto bxSites

```text
Integra las tres landings BxClick de este repositorio en el proyecto bxSites que
tengo abierto. Lee primero su configuración, su raíz de contenido, el tema activo,
la versión de bxSites y su mecanismo de overrides. Lee el README de la referencia
y la guía oficial bx-sites-themes enlazada allí. Reutiliza el tema del proyecto receptor
para el contenido general y limita la personalización de marketing a las tres rutas.

Crea un landing.bxm completo y parciales BXM reutilizables usando render.py y el
HTML de dist/ como fuente de estructura. Copia los tres JSON al data/ de la raíz
de contenido y crea un index.md con layout: landing en cada ruta. Relaciona
variables.page.urlPath con la clave JSON, conserva el orden de sections y omite
enabled: false. Respeta el HTML semántico, los textos en español, los precios, la
canónica, los CTA oficiales y la separación entre las tres páginas.

Copia una sola vez theme.css, theme.js, GSAP, ScrollTrigger, las fuentes, los
logotipos y las capturas. Resuelve URLs con themeAssetUrl o con el mecanismo de
assets del proyecto receptor. Mantén los atributos de navegación, atribución y
movimiento. Deja las integraciones de analítica existentes a cargo del sitio receptor
y conserva la guía de componentes como material interno.

Ejecuta bxSites build y comprueba las tres rutas generadas en el destino previsto.
Verifica carga de recursos, anclas, CTA, foco, FAQ y ausencia de desbordamiento a
320, 375, 390, 768, 1024, 1440 y 1920 px. Indica qué archivos cambiaste, el comando
que ejecutaste y cualquier verificación pendiente. Si el build falla o el entorno
carece de bxSites, identifica el error concreto y evita dar la integración por validada.
```
