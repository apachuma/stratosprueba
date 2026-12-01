# Sitio web — Stratos Bridge Capital

Sitio corporativo bilingüe de **Stratos Bridge Capital, Ltd.** (`www.stratosbridgecapital.com`).
HTML estático: no tiene base de datos ni framework, y no necesita compilarse para publicarse.

> El contexto completo del proyecto (decisiones, aprobaciones y pendientes) se mantiene **fuera de este repositorio**, porque el repositorio es público: está en el archivo `00_CONTEXTO_PROYECTO_Stratos_Web.md` que se comparte de forma privada.

## Estructura del repositorio

| Ruta | Qué es |
|---|---|
| `*.html` (raíz) | Páginas en **español**: index, sma, acceso-institucional, liquidez, track-record, notas-estructuradas, equipo, faq, contacto |
| `en/*.html` | Las mismas páginas en **inglés** (URLs propias, indexables por Google) |
| `la-firma.html`, `quienes-somos.html`, `soluciones.html`, `modelo.html`, `insights.html` | Redirecciones desde las URLs del sitio anterior |
| `assets/css/site.css` · `assets/js/site.js` · `assets/img/` | Estilos, script (menú y formulario) e imágenes, compartidos por todas las páginas |
| `sitemap.xml` · `robots.txt` | Para Google (incluyen ambos idiomas) |
| `.htaccess` | Redirecciones 301 y caché, **solo para hosting Apache (GoDaddy)**; GitHub Pages lo ignora |
| `_generador/build.py` | **Fuente de todos los textos ES/EN.** Genera los HTML. No se publica |
| `_config.yml` | Le indica a GitHub Pages qué no publicar |

## Cómo hacer cambios

**Cambios de texto o contenido (recomendado):**
1. Editar el texto en `_generador/build.py`. Cada texto se escribe en los dos idiomas: `T("texto español", "English text", ...)`.
2. Ejecutar `python _generador/build.py` (requiere Python 3; no necesita librerías adicionales). Regenera **en el mismo repositorio** todas las páginas en ambos idiomas, las redirecciones, `sitemap.xml`, `robots.txt` y `.htaccess`.
3. Revisar los cambios (GitHub Desktop muestra qué archivos cambiaron) y subirlos.

Si se edita un HTML a mano, ese cambio **se pierde** la próxima vez que alguien ejecute `build.py`. En ese caso hay que replicar el cambio en `build.py`.

**Cambios de estilo:** directamente en `assets/css/site.css`.

**Antes de publicar en producción:** en `build.py`, `DRAFT = False` (quita las etiquetas "Borrador para aprobación") y regenerar.

## Entornos (dos repositorios con el mismo contenido)

| Repositorio | Rol | Cómo se genera |
|---|---|---|
| `apachuma/stratosprueba` | **Prueba / revisión** → `https://apachuma.github.io/stratosprueba/` | `python _generador/build.py --staging` (agrega `noindex` para que Google no indexe la copia de prueba) |
| `apachuma/stratosbridgecapital-web` | **Producción** → `stratosbridgecapital.com` (cuando se conecte el dominio) | `python _generador/build.py` |

Flujo: se cambia y se revisa en **prueba**, Adrian aprueba, y el mismo cambio se aplica en **producción**.
- Cada versión revisada se marca con un *release* (`v2.0-borrador-N`); la versión aprobada final será `v2.0`.

## Reglas

- Todo contenido nuevo (cifras, rendimientos, menciones regulatorias) requiere la **aprobación de Adrian Doria Medina**.
- Paleta: `#134377`, `#037BC0`, `#0D1C48`, degradado `#174479 → #0D1C48`, fondo `#E8ECF1`. Tipografía Roboto. Sin dorado ni naranja.
- Verificar cada cambio en escritorio y en celular, en ambos idiomas.
