# -*- coding: utf-8 -*-
"""Generador del sitio Stratos Bridge Capital (rediseño nov-2026).
Produce HTML estático en ../site. Cada texto visible se define en ES y EN
y se generan DOS versiones estáticas: español en la raíz (/) e inglés en /en/,
cada una con su URL propia (indexable por Google) y datos estructurados JSON-LD."""
from html import escape
import os, textwrap

_HERE = os.path.dirname(os.path.abspath(__file__))
# En el repositorio, build.py vive en _generador/ y escribe en la raíz del repo;
# en el entorno de trabajo original escribe en ../site
if os.path.basename(_HERE) == '_generador':
    _P = os.path.dirname(_HERE)
    OUT = os.path.join(_P, 'sitio') if os.path.isdir(os.path.join(_P, 'sitio')) else _P   # carpeta 04 (sitio/) o raíz del repo
else:
    OUT = os.path.join(_HERE, '..', 'site')
YEAR = 2026
EMAIL = 'adriandm@stratosbcap.com'
PHONE = '+1 786-297-8284'
PHONE_HREF = 'tel:+17862978284'
FORMSPREE = 'https://formspree.io/f/REEMPLAZAR'   # <- reemplazar con el ID real del formulario
SITE = 'https://www.stratosbridgecapital.com'
ROOT = OUT
CUR = 'es'            # idioma que se está generando ('es' o 'en')
DRAFT = True          # True = muestra etiquetas "Borrador para aprobación" (quitar antes de producción)
import sys
STAGING = '--staging' in sys.argv   # python build.py --staging  -> agrega noindex (repositorio de prueba)
import json

# ------------------------------------------------------------------ helpers
def L(es, en=None):
    """Devuelve el texto en el idioma que se está generando."""
    return es if (CUR == 'es' or en is None) else en

def T(es, en=None, tag='span', cls=None, **attrs):
    a = ''.join(f' {k.replace("_","-")}="{escape(str(v), quote=True)}"' for k, v in attrs.items())
    c = f' class="{cls}"' if cls else ''
    return f'<{tag}{c}{a}>{L(es, en)}</{tag}>'

def draft_badge():
    return T("Borrador para aprobación", "Draft for approval", "span", "badge") if DRAFT else ''

def title(es, en, cls='', center=False, h='h2'):
    c = 'ttl' + (' center' if center else '') + (' ' + cls if cls else '')
    return f'<{h} class="{c}">{T(es, en)}<span class="ul" aria-hidden="true"></span></{h}>'

def ul(items):
    return '<ul class="list">' + ''.join(T(es, en, 'li') for es, en in items) + '</ul>'

ICON = {
 'arrow': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
 'check': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>',
 'chev': '<svg viewBox="0 0 12 12" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M2 4l4 4 4-4"/></svg>',
 'pin': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 22s7-6.2 7-12a7 7 0 1 0-14 0c0 5.8 7 12 7 12z"/><circle cx="12" cy="10" r="2.6"/></svg>',
 'phone': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>',
 'mail': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 6-10 7L2 6"/></svg>',
 'globe': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2a15.3 15.3 0 0 1 0 20M12 2a15.3 15.3 0 0 0 0 20"/></svg>',
 'building': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="4" y="2" width="16" height="20" rx="1"/><path d="M9 22v-4h6v4M8 6h.01M12 6h.01M16 6h.01M8 10h.01M12 10h.01M16 10h.01M8 14h.01M12 14h.01M16 14h.01"/></svg>',
 'doc': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M12 18v-6M9 15l3 3 3-3"/></svg>',
 'alert': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
}

def img(src, alt_es='', alt_en=None, cls='', w=None, h=None, lazy=True):
    alt = escape(L(alt_es, alt_en), quote=True)
    extra = ''
    wh = (f' width="{w}"' if w else '') + (f' height="{h}"' if h else '')
    return f'<img src="{src}" alt="{alt}"{extra}{wh}{" class=%s" % chr(34)+cls+chr(34) if cls else ""}{" loading=%slazy%s" % (chr(34),chr(34)) if lazy else ""} decoding="async">'

# ------------------------------------------------------------------ navegación
WORK = [
    ('sma', 'SMA – Cuentas Gestionadas', 'SMAs – Managed Accounts', 'sma.html'),
    ('acceso', 'Acceso Institucional', 'Institutional Access', 'acceso-institucional.html'),
    ('liquidez', 'Liquidez – Treasury', 'Liquidity – Treasury', 'liquidez.html'),
]
NAV = [
    ('inicio', 'Inicio', 'Home', 'index.html'),
    ('como', 'Cómo Trabajamos', 'How We Work', WORK),
    ('track', 'Track Record', 'Track Record', 'track-record.html'),
    ('notas', 'Notas Estructuradas', 'Structured Notes', 'notas-estructuradas.html'),
    ('equipo', 'Equipo', 'Team', 'equipo.html'),
    ('contacto', 'Contacto', 'Contact', 'contacto.html'),
]

def nav_desktop(active):
    out = []
    for key, es, en, href in NAV:
        if isinstance(href, list):
            act = active in [k for k, *_ in href]
            items = ''.join(
                f'<a href="{h}"{" class=%sactive%s aria-current=%spage%s" % ((chr(34),)*4) if active == k else ""}>{T(e1, e2)}</a>'
                for k, e1, e2, h in href)
            out.append(
                f'<div class="dd"><button type="button" class="dd-btn{" active" if act else ""}" aria-expanded="false" aria-haspopup="true">'
                f'{T(es, en)}{ICON["chev"]}</button><div class="dd-menu">{items}</div></div>')
        else:
            a = ' class="active" aria-current="page"' if active == key else ''
            out.append(f'<a href="{href}"{a}>{T(es, en)}</a>')
    return f'<nav class="nav" aria-label="{L("Principal","Main")}">' + ''.join(out) + '</nav>'

def nav_mobile(active):
    out = []
    for key, es, en, href in NAV:
        if isinstance(href, list):
            out.append(T(es, en, 'span', 'grp'))
            for k, e1, e2, h in href:
                a = ' active' if active == k else ''
                out.append(f'<a href="{h}" class="sub{a}">{T(e1, e2)}</a>')
        else:
            a = ' class="active"' if active == key else ''
            out.append(f'<a href="{href}"{a}>{T(es, en)}</a>')
    return f'<nav aria-label="{L("Móvil","Mobile")}">' + ''.join(out) + '</nav>'

def lang_switch(fname):
    sep = '<span aria-hidden="true">|</span>'
    if CUR == 'es':
        return (f'<div class="lang" role="group" aria-label="Idioma / Language"><span class="on" aria-current="true">ESP</span>{sep}'
                f'<a href="en/{fname}" hreflang="en" lang="en" title="English">ENG</a></div>')
    return (f'<div class="lang" role="group" aria-label="Idioma / Language"><a href="../{fname}" hreflang="es" lang="es" title="Español">ESP</a>{sep}'
            f'<span class="on" aria-current="true">ENG</span></div>')

def header(active, fname):
    return f'''<a class="skip" href="#main">{T("Saltar al contenido","Skip to content")}</a>
<header id="hdr">
  <div class="wrap hdr-in">
    <a href="index.html" class="logo" aria-label="{L('Stratos Bridge Capital – Inicio','Stratos Bridge Capital – Home')}">{img("assets/img/logos/lc.svg","Stratos Bridge Capital",w=74,h=46,lazy=False)}</a>
    {nav_desktop(active)}
    <div class="hdr-r">
      {lang_switch(fname)}
      <button type="button" class="burger" id="burger" aria-expanded="false" aria-controls="mob" aria-label="{L('Abrir menú','Open menu')}">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" aria-hidden="true"><path d="M4 6h16M4 12h16M4 18h16"/></svg>
      </button>
    </div>
  </div>
</header>
<div class="mob-ov" data-mob-close></div>
<aside class="mob" id="mob" aria-hidden="true">
  <div class="mob-top">
    {img("assets/img/logos/lw.svg","Stratos Bridge Capital",w=55,h=34,lazy=False)}
    <button type="button" class="mob-close" data-mob-close aria-label="{L('Cerrar menú','Close menu')}">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg>
    </button>
  </div>
  {nav_mobile(active)}
  {lang_switch(fname)}
</aside>'''

def footer():
    links = []
    for key, es, en, href in NAV:
        if isinstance(href, list):
            for k, e1, e2, h in href:
                links.append(f'<li><a href="{h}">{T(e1, e2)}</a></li>')
        else:
            links.append(f'<li><a href="{href}">{T(es, en)}</a></li>')
    links.append(f'<li><a href="faq.html">{T("Preguntas Frecuentes", "FAQ")}</a></li>')
    half = 5
    return f'''<footer>
  <div class="wrap">
    <div class="ft">
      <div>
        {img("assets/img/logos/lm.svg","SBC",cls="logo-f",w=81,h=40,lazy=False)}
        <p class="tag">Investment Services &nbsp;|&nbsp; Advisory Services &nbsp;|&nbsp; Asset Management</p>
        <p style="margin-top:14px">{T("Edificio Green Tower, Piso 20","Green Tower Building, 20th Floor")}</p>
        <p style="margin-top:8px"><a href="{PHONE_HREF}">{PHONE}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a></p>
      </div>
      <div><h4>{T("Navegación","Navigation")}</h4><ul>{"".join(links[:half])}</ul></div>
      <div><h4 class="blank" aria-hidden="true">&nbsp;</h4><ul>{"".join(links[half:])}</ul></div>
    </div>
    <div class="disc">
      {T("Stratos Bridge Capital, Ltd. La información contenida en este sitio tiene fines exclusivamente informativos y no constituye una oferta, recomendación o solicitud para comprar o vender valores o instrumentos financieros. Toda inversión implica riesgos, incluida la posible pérdida de capital, y puede no ser adecuada para todos los inversionistas. Resultados pasados no garantizan retornos futuros. Los Treasuries no son depósitos bancarios.",
         "Stratos Bridge Capital, Ltd. The information on this website is provided for informational purposes only and does not constitute an offer, recommendation or solicitation to buy or sell any securities or financial instruments. All investments involve risk, including the possible loss of capital, and may not be suitable for all investors. Past performance does not guarantee future returns. Treasuries are not bank deposits.", "p")}
      {T("La metodología, procesos de inversión, análisis y demás material contenido en este sitio constituyen propiedad intelectual de Stratos Bridge Capital.",
         "The methodology, investment processes, analyses and other material on this website are the intellectual property of Stratos Bridge Capital.", "p")}
      {T(f'© {YEAR} Stratos Bridge Capital, Ltd. · Investment Manager regulado en las Islas Vírgenes Británicas (BVI). <em class="todo">Licencia N.º [por confirmar]</em>',
         f'© {YEAR} Stratos Bridge Capital, Ltd. · Investment Manager regulated in the British Virgin Islands (BVI). <em class="todo">License No. [to be confirmed]</em>', "p", "legal")}
    </div>
  </div>
</footer>'''

def phead(es, en, sub_es, sub_en, icon=None, crumb=None):
    ic = img(f'assets/img/icons/{icon}', '', cls='ico', w=56, h=56, lazy=False) if icon else ''
    cr = ''
    if crumb:
        cr = f'<p class="crumbs">{T(crumb[0], crumb[1])}</p>'
    return f'''<section class="phead">
  <svg class="hero-deco" viewBox="0 0 1200 300" preserveAspectRatio="xMaxYMid slice" aria-hidden="true">{deco_lines()}</svg>
  <div class="wrap fade">{cr}{ic}
    <h1>{T(es, en)}<span class="ul" aria-hidden="true"></span></h1>
    {T(sub_es, sub_en, "p")}
  </div>
</section>'''

def deco_lines():
    # líneas finas decorativas (sin capturar toques: pointer-events:none vía .hero-deco)
    s = ''
    for i in range(7):
        y = 40 + i * 34
        s += f'<path d="M560 {y+120} C 760 {y+40}, 900 {y+90}, 1200 {y-30}" fill="none" stroke="#7FB2E0" stroke-opacity="{0.10+0.03*i:.2f}" stroke-width="1"/>'
    return s

HERO_DECO = deco_lines() + deco_lines().replace('M560', 'M420')

def cta(es='Conversemos sobre la solución adecuada para su perfil de inversión.',
        en="Let's talk about the right solution for your investment profile."):
    return f'''<section class="cta"><div class="wrap">
  {T(es, en, "h2")}
  <a href="contacto.html" class="btn btn-p">{T("Contáctenos","Contact us")}{ICON["arrow"]}</a>
</div></section>'''

# ------------------------------------------------------------------ SEO / GEO
HOME_TITLE = ('Stratos Bridge Capital – Asesoría Financiera, Inversión y Gestión de Activos',
              'Stratos Bridge Capital – Financial Advisory, Investment & Asset Management')
DESC = {
 'index.html': ('Stratos Bridge Capital es una firma de asesoría financiera, inversión y gestión de activos con estándares globales: cuentas gestionadas (SMA), acceso institucional y soluciones de liquidez (Treasury).',
                'Stratos Bridge Capital is a financial advisory, investment and asset management firm with global standards: separately managed accounts (SMAs), institutional access and Treasury liquidity solutions.'),
 'sma.html': ('Cuentas gestionadas (SMA) de Stratos Bridge Capital: mandatos de renta fija y de notas estructuradas a la medida de cada inversionista, con costos de custodia transparentes.',
              'Stratos Bridge Capital separately managed accounts (SMAs): fixed income and structured notes mandates tailored to each investor, with transparent custody costs.'),
 'acceso-institucional.html': ('Acceso Institucional de Stratos Bridge Capital: ideas y ejecución de calibre institucional con su banco actual o con custodios globales como Raymond James, Pershing (vía ACP Group) y AV Securities.',
              'Stratos Bridge Capital Institutional Access: institutional-grade ideas and execution through your current bank or global custodians such as Raymond James, Pershing (via ACP Group) and AV Securities.'),
 'liquidez.html': ('Soluciones de liquidez Treasury de Stratos Bridge Capital: T-bills y bonos del Tesoro de EE.UU. para empresas, instituciones educativas y family offices.',
              'Stratos Bridge Capital Treasury liquidity solutions: U.S. Treasury bills and notes for companies, educational institutions and family offices.'),
 'track-record.html': ('Track record de Stratos Bridge Capital: estrategias de renta fija Investment Grade y High Yield en SMA y portafolio de notas estructuradas.',
              'Stratos Bridge Capital track record: Investment Grade and High Yield fixed income strategies in SMAs and a structured notes portfolio.'),
 'notas-estructuradas.html': ('Qué son las notas estructuradas, cómo funcionan las notas de ingreso y de crecimiento, y cómo Stratos Bridge Capital aporta transparencia a este mercado.',
              'What structured notes are, how income and growth notes work, and how Stratos Bridge Capital brings transparency to this market.'),
 'equipo.html': ('Liderazgo corporativo y Comité de Inversiones de Stratos Bridge Capital: Adrian Doria Medina (CEO & CIO), Gonzalo Belaunde y Armando Gumucio.',
              'Corporate leadership and Investment Committee of Stratos Bridge Capital: Adrian Doria Medina (CEO & CIO), Gonzalo Belaunde and Armando Gumucio.'),
 'contacto.html': ('Contacte a Stratos Bridge Capital: Edificio Green Tower, Piso 20 · +1 786-297-8284 · adriandm@stratosbcap.com',
              'Contact Stratos Bridge Capital: Green Tower Building, 20th Floor · +1 786-297-8284 · adriandm@stratosbcap.com'),
 'faq.html': ('Preguntas frecuentes sobre Stratos Bridge Capital: servicios, formas de trabajar, cuentas gestionadas (SMA), acceso institucional, notas estructuradas y soluciones de liquidez.',
              'Frequently asked questions about Stratos Bridge Capital: services, ways of working, SMAs, institutional access, structured notes and liquidity solutions.'),
}
ORG_ID = SITE + '/#organization'
SITE_ID = SITE + '/#website'
LOGO_URL = SITE + '/assets/img/logo-stratos.png'
OG_IMG = SITE + '/assets/img/og-stratos.png'

def url_of(fname, lang=None):
    lang = lang or CUR
    base = SITE + ('/en/' if lang == 'en' else '/')
    return base + ('' if fname == 'index.html' else fname)

def org_node(full=False):
    n = {"@type": "FinancialService", "@id": ORG_ID, "name": "Stratos Bridge Capital",
         "legalName": "Stratos Bridge Capital, Ltd.", "url": SITE + '/', "logo": LOGO_URL}
    if full:
        n.update({
          "alternateName": "SBC",
          "description": L("Stratos Bridge Capital es una firma de asesoría financiera, inversión y gestión de activos con estándares globales. Adaptamos la solución al perfil del inversionista, su preferencia de control versus delegación y sus necesidades de liquidez.",
                           "Stratos Bridge Capital is a financial advisory, investment and asset management firm with global standards. We tailor each solution to the investor’s profile, their preference for control versus delegation, and their liquidity needs."),
          "slogan": "Investment Services | Advisory Services | Asset Management",
          "image": OG_IMG, "email": EMAIL, "telephone": "+1-786-297-8284",
          "address": {"@type": "PostalAddress", "streetAddress": L("Edificio Green Tower, Piso 20", "Green Tower Building, 20th Floor")},
          "contactPoint": {"@type": "ContactPoint", "contactType": L("atención a inversionistas", "investor relations"),
                           "email": EMAIL, "telephone": "+1-786-297-8284", "availableLanguage": ["Spanish", "English"]},
          "knowsAbout": [L(a, b) for a, b in [
              ("Gestión de activos", "Asset management"), ("Cuentas gestionadas (SMA)", "Separately managed accounts (SMAs)"),
              ("Notas estructuradas", "Structured notes"), ("Renta fija", "Fixed income"), ("US Treasuries", "U.S. Treasuries"),
              ("Asesoría de inversión", "Investment advisory"), ("Finanzas corporativas", "Corporate finance")]],
          "hasOfferCatalog": {"@type": "OfferCatalog", "name": L("Servicios", "Services"), "itemListElement": [
              {"@type": "Offer", "itemOffered": {"@type": "Service", "name": L(es, en), "description": L(des, den).replace('&amp;', '&')}}
              for _, es, en, des, den in SERVICES]},
          "employee": [{"@id": SITE + '/equipo.html#' + k} for k in ("adrian-doria-medina", "gonzalo-belaunde", "armando-gumucio")],
        })
    return n

def breadcrumb(fname, name):
    items = [{"@type": "ListItem", "position": 1, "name": L("Inicio", "Home"), "item": url_of('index.html')}]
    if fname != 'index.html':
        items.append({"@type": "ListItem", "position": 2, "name": name, "item": url_of(fname)})
    return {"@type": "BreadcrumbList", "@id": url_of(fname) + '#breadcrumb', "itemListElement": items}

EXTRA_LD = {}   # fname -> función que devuelve nodos extra (se llama por idioma)

def jsonld(fname, title_, desc):
    name = title_.replace('Stratos Bridge Capital – ', '')
    graph = [org_node(full=fname in ('index.html', 'contacto.html')),
             {"@type": "WebPage", "@id": url_of(fname) + '#webpage', "url": url_of(fname), "name": title_,
              "description": desc, "inLanguage": CUR, "isPartOf": {"@id": SITE_ID}, "about": {"@id": ORG_ID},
              "breadcrumb": {"@id": url_of(fname) + '#breadcrumb'}},
             breadcrumb(fname, name)]
    if fname == 'index.html':
        graph.append({"@type": "WebSite", "@id": SITE_ID, "url": SITE + '/', "name": "Stratos Bridge Capital",
                      "inLanguage": ["es", "en"], "publisher": {"@id": ORG_ID}})
    if fname in EXTRA_LD:
        graph += EXTRA_LD[fname]()
    data = {"@context": "https://schema.org", "@graph": graph}
    txt = json.dumps(data, ensure_ascii=False, indent=1).replace('</', '<\\/')
    return f'<script type="application/ld+json">\n{txt}\n</script>'

def page(fname, active, t_es, t_en, desc_es, body):
    full = f'Stratos Bridge Capital – {L(t_es, t_en)}' if t_es else L(*HOME_TITLE)
    desc = L(*DESC[fname]) if fname in DESC else desc_es
    canon = url_of(fname)
    alt_es, alt_en = url_of(fname, 'es'), url_of(fname, 'en')
    locale = 'es_ES' if CUR == 'es' else 'en_US'
    alt_loc = 'en_US' if CUR == 'es' else 'es_ES'
    html = f'''<!DOCTYPE html>
<html lang="{CUR}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{escape(full)}</title>
<meta name="description" content="{escape(desc, quote=True)}">
<meta name="theme-color" content="#0D1C48">
{'<meta name="robots" content="noindex, nofollow">' + chr(10) if STAGING else ''}<link rel="canonical" href="{canon}">
<link rel="alternate" hreflang="es" href="{alt_es}">
<link rel="alternate" hreflang="en" href="{alt_en}">
<link rel="alternate" hreflang="x-default" href="{alt_es}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Stratos Bridge Capital">
<meta property="og:locale" content="{locale}">
<meta property="og:locale:alternate" content="{alt_loc}">
<meta property="og:title" content="{escape(full, quote=True)}">
<meta property="og:description" content="{escape(desc, quote=True)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{OG_IMG}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="assets/img/favicon.png">
<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Roboto:ital,wght@0,300;0,400;0,500;0,700;1,400;1,500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/site.css?v=20261125">
{jsonld(fname, full, desc)}
</head>
<body>
{header(active, fname)}
<main id="main">
{body}
</main>
{footer()}
<script src="assets/js/site.js?v=20261125"></script>
</body>
</html>
'''
    out_dir = ROOT if CUR == 'es' else os.path.join(ROOT, 'en')
    if CUR == 'en':
        html = html.replace('src="assets/', 'src="../assets/').replace('href="assets/', 'href="../assets/')
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, fname), 'w', encoding='utf-8') as f:
        f.write(html)

# ------------------------------------------------------------------ bloques reutilizables
SERVICES = [
    ('gestion.png', 'Gestión de Activos', 'Asset Management',
     'Cuentas gestionadas (SMAs), securitización y soluciones de liquidez (Treasury).',
     'Separately managed accounts (SMAs), securitization and liquidity solutions (Treasury).'),
    ('asesoria.png', 'Asesoría de Inversión', 'Investment Advisory',
     'Research, construcción de portafolio y gestión de riesgos.',
     'Research, portfolio construction and risk management.'),
    ('mercado.png', 'Mercado e Inversiones', 'Markets & Investments',
     'Negociación y ejecución (trading), estructuración de valores y custodia.',
     'Trading and execution, securities structuring and custody.'),
    ('finanzas.png', 'Finanzas Corporativas', 'Corporate Finance',
     'Estructuración legal, M&amp;A y advisory.',
     'Legal structuring, M&amp;A and advisory.'),
]

def services_block(sec='sec-white'):
    cards = ''.join(f'''<div class="card cen navy">{img("assets/img/icons/"+ic,"",cls="ico",w=44,h=44)}
      {T(es,en,"h3")}{T(des,den,"p")}</div>''' for ic, es, en, des, den in SERVICES)
    return f'''<section class="sec {sec}"><div class="wrap">
  {title("Qué Servicios Ofrecemos","What We Offer")}
  <div class="grid g4">{cards}</div>
</div></section>'''

STATS = [
    ('~USD 70MM', '~USD 70MM',
     'en renta fija gestionados desde 2025: Treasuries, crédito corporativo Investment Grade y High Yield.',
     'in fixed income managed since 2025: Treasuries, investment grade and high yield corporate credit.'),
    ('+4 años', '4+ years',
     'gestionando y cogestionando un portafolio de ~USD 25MM en notas estructuradas.',
     'managing and co-managing a ~USD 25MM structured notes portfolio.'),
    ('~USD 5MM', '~USD 5MM',
     'gestionados en cuentas SMA, principalmente en notas estructuradas.',
     'managed in SMAs, mainly in structured notes.'),
    ('~USD 13MM', '~USD 13MM',
     'ejecutados en notas estructuradas durante 2026.',
     'executed in structured notes during 2026.'),
]

CLOSING = ('Transformamos un producto tradicionalmente opaco en una solución institucional, transparente y alineada con los intereses del inversionista.',
           'We turn a traditionally opaque product into an institutional, transparent solution aligned with the investor’s interests.')

def why_block():
    st = ''.join(f'<div class="stat">{T(a,b,"div","n")}{T(c,d,"p")}</div>' for a, b, c, d in STATS)
    return f'''<section class="sec sec-dark"><div class="wrap">
  {title("¿Por Qué Stratos?","Why Stratos?")}
  {T("Invertimos junto a nuestros clientes","We invest alongside our clients","span","kicker")}
  <div class="stats" style="margin-top:22px">{st}</div>
</div></section>'''

PILLARS = [
    ('Experiencia Global', 'Global Expertise',
     'Trayectoria en mercados financieros internacionales, hedge funds, family offices y finanzas corporativas.',
     'Track record in international financial markets, hedge funds, family offices and corporate finance.'),
    ('Transparencia', 'Transparency',
     'Costos, riesgos y estructuras visibles para el inversionista.',
     'Costs, risks and structures visible to the investor.'),
    ('Innovación', 'Innovation',
     'Análisis cuantitativo y soluciones a la medida de cada objetivo.',
     'Quantitative analysis and solutions tailored to each objective.'),
]

def about_block():
    pl = ''.join(f'<div class="pillar">{T(a,b,"h3")}{T(c,d,"p")}</div>' for a, b, c, d in PILLARS)
    return f'''<section class="sec sec-white" id="sobre"><div class="wrap">
  {draft_badge()}
  {title("Sobre Stratos Bridge Capital","About Stratos Bridge Capital")}
  {T("Stratos Bridge Capital, Ltd. es una firma de asesoría financiera, inversión y gestión de activos con estándares globales. Trabajamos con inversionistas, empresas, instituciones y family offices a través de tres modelos —cuentas gestionadas (SMA), acceso institucional y soluciones de liquidez (Treasury)—, adaptando cada solución a su perfil, su preferencia de control versus delegación y sus necesidades de liquidez.",
     "Stratos Bridge Capital, Ltd. is a financial advisory, investment and asset management firm with global standards. We work with investors, companies, institutions and family offices through three models —separately managed accounts (SMAs), institutional access and Treasury liquidity solutions—, tailoring each solution to their profile, their preference for control versus delegation and their liquidity needs.","p","lead just")}
  <div class="pillars" style="margin-top:34px">{pl}</div>
</div></section>'''

# ------------------------------------------------------------------ páginas
def build_index():
    work_cards = [
        ('gestion.png', 'SMA', 'SMA', 'Cuentas Gestionadas', 'Managed Accounts', [
            ('Portafolio a la medida de su perfil', 'Portfolio tailored to your profile'),
            ('Gestión profesional activa por Stratos', 'Active professional management by Stratos'),
            ('Optimización continua de riesgo-retorno', 'Ongoing risk-return optimization'),
        ], ('Ideal para clientes que buscan delegar el manejo.', 'Ideal for clients who prefer to delegate management.'), 'sma.html'),
        ('mercado.png', 'Acceso Institucional', 'Institutional Access', 'Ejecución y Acceso', 'Execution & Access', [
            ('Control total', 'Full control'), ('Competitividad', 'Competitive terms'), ('Transparencia', 'Transparency'),
            ('Acceso amplio', 'Broad access'), ('Flexibilidad y experiencia', 'Flexibility and expertise'),
        ], ('Ideal para inversionistas con experiencia que optimizan su proceso actual.', 'Ideal for experienced investors optimizing their current process.'), 'acceso-institucional.html'),
        ('liquidez.png', 'Liquidez', 'Liquidity', 'Soluciones de Liquidez', 'Liquidity Solutions', [
            ('T-bills y bonos del Tesoro de Estados Unidos', 'U.S. Treasury bills and notes'),
            ('Mayor rendimiento que un depósito bancario', 'Higher yield than a bank deposit'),
            ('Alta liquidez y muy bajo riesgo crediticio', 'High liquidity and very low credit risk'),
        ], ('Ideal para empresas e instituciones con liquidez ociosa.', 'Ideal for companies and institutions with idle cash.'), 'liquidez.html'),
    ]
    cards = ''
    for ic, h_es, h_en, s_es, s_en, items, ideal, href in work_cards:
        cards += f'''<div class="card cen">{img("assets/img/icons/"+ic,"",cls="ico",w=44,h=44)}
      {T(h_es,h_en,"h3")}{T(s_es,s_en,"p","h3sub")}{ul(items)}
      {T(ideal[0],ideal[1],"p","ideal")}
      <a class="more" href="{href}">{T("Ver más","Learn more")}<svg style="width:16px;height:16px" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a></div>'''
    body = f'''<section class="hero">
  <svg class="hero-deco" viewBox="0 0 1200 600" preserveAspectRatio="xMaxYMid slice" aria-hidden="true">{HERO_DECO}</svg>
  <div class="wrap hero-in single">
    <div class="fade">
      <p class="tagline">Investment Services <i>|</i> Advisory Services <i>|</i> Asset Management</p>
      {T("Stratos Bridge Capital es una firma de <b>asesoría financiera, inversión y gestión de activos</b> con estándares globales.",
         "Stratos Bridge Capital is a <b>financial advisory, investment and asset management</b> firm with global standards.","h1")}
      {T("Adaptamos la solución al perfil del inversionista, su preferencia de control versus delegación y sus necesidades de liquidez.",
         "We tailor each solution to the investor’s profile, their preference for control versus delegation, and their liquidity needs.","p","sub")}
      <div class="btns">
        <a href="contacto.html" class="btn btn-p">{T("Contacto","Contact")}{ICON["arrow"]}</a>
        <a href="#formas" class="btn btn-o">{T("Cómo trabajamos","How we work")}</a>
      </div>
    </div>
  </div>
</section>
{about_block()}
{services_block('sec-light')}
<section class="sec sec-white" id="formas"><div class="wrap">
  {title("Tres Formas de Trabajar con Stratos","Three Ways to Work with Stratos")}
  {T("Adaptamos la solución al perfil del inversionista, su preferencia de control versus delegación y sus necesidades de liquidez.",
     "We tailor each solution to the investor’s profile, their preference for control versus delegation, and their liquidity needs.","p","lead")}
  <div class="grid g3" style="margin-top:34px">{cards}</div>
</div></section>
{why_block()}
{cta()}'''
    page('index.html', 'inicio', '', '',
         'Stratos Bridge Capital es una firma de asesoría financiera, inversión y gestión de activos con estándares globales: SMA, Acceso Institucional y Soluciones de Liquidez (Treasury).',
         body)

def build_equipo():
    team = [
        ('adrian-doria-medina.jpg', 'Adrian Doria Medina', 'CEO &amp; CIO', 'CEO &amp; CIO', [
            ('MSc en Finanzas Cuantitativas, Washington University in St. Louis – Olin Business School.',
             'MSc in Quantitative Finance, Washington University in St. Louis – Olin Business School.'),
            ('Más de 10 años de experiencia en mercados financieros internacionales y gestión de inversiones, incluyendo hedge funds y family offices.',
             'Over 10 years of experience in international financial markets and investment management, including hedge funds and family offices.'),
            ('Especializado en renta fija, crédito, equities y estrategias estructuradas con enfoque en optimización de portafolios.',
             'Specialized in fixed income, credit, equities and structured strategies, with a focus on portfolio optimization.'),
        ]),
        ('gonzalo-belaunde.jpg', 'Gonzalo Belaunde', 'Comité de Inversiones', 'Investment Committee', [
            ('Economista con más de 30 años de experiencia como CFO en finanzas corporativas y planificación estratégica.',
             'Economist with over 30 years of experience as CFO in corporate finance and strategic planning.'),
            ('Trayectoria en valoración, M&amp;A y estructuración de financiamiento, con foco en creación de valor y eficiencia fiscal.',
             'Background in valuation, M&amp;A and financing structuring, focused on value creation and tax efficiency.'),
            ('Experiencia en asset management y wealth management, liderando portafolios diversificados y estructuración internacional de inversiones y patrimonio.',
             'Experience in asset and wealth management, leading diversified portfolios and international structuring of investments and wealth.'),
        ]),
        ('armando-gumucio.jpg', 'Armando Gumucio', 'Comité de Inversiones', 'Investment Committee', [
            ('Más de 35 años de experiencia en dirección empresarial y estructuración financiera.',
             'Over 35 years of experience in business leadership and financial structuring.'),
            ('Experiencia liderando procesos de M&amp;A, financiamiento estructurado y levantamiento de capital.',
             'Experience leading M&amp;A processes, structured financing and capital raising.'),
            ('Trayectoria como CEO en empresas líderes en sectores diversificados.',
             'Track record as CEO of leading companies across diversified sectors.'),
            ('Participación activa en ámbitos gremiales e institucionales, con visión integral del entorno financiero y de inversiones.',
             'Active participation in business and institutional organizations, with a comprehensive view of the financial and investment landscape.'),
        ]),
    ]
    cards = ''.join(f'''<article class="member" id="{ph[:-4]}">{img("assets/img/team/"+ph,nm,w=150,h=150)}
      <h3>{nm}</h3>{T(r1,r2,"p","role")}{ul(items)}</article>''' for ph, nm, r1, r2, items in team)
    body = f'''{phead("Liderazgo Corporativo y Comité de Inversiones","Corporate Leadership and Investment Committee","Experiencia en mercados internacionales, finanzas corporativas y gestión de inversiones.","Experience in international markets, corporate finance and investment management.")}
<section class="sec sec-light"><div class="wrap">
  <div class="team">{cards}</div>
</div></section>
{cta()}'''
    def ld():
        out = []
        for ph, nm, r1, r2, items in team:
            n = {"@type": "Person", "@id": SITE + '/equipo.html#' + ph[:-4], "name": nm,
                 "jobTitle": L(r1, r2).replace('&amp;', '&'), "image": SITE + '/assets/img/team/' + ph,
                 "worksFor": {"@id": ORG_ID},
                 "description": ' '.join(L(a, b) for a, b in items).replace('&amp;', '&')}
            if ph.startswith('adrian'):
                n["alumniOf"] = {"@type": "CollegeOrUniversity", "name": "Washington University in St. Louis – Olin Business School"}
            out.append(n)
        return out
    EXTRA_LD['equipo.html'] = ld
    page('equipo.html', 'equipo', 'Equipo', 'Team',
         'Liderazgo corporativo y Comité de Inversiones de Stratos Bridge Capital: Adrian Doria Medina, Gonzalo Belaunde y Armando Gumucio.', body)

def build_sma():
    rf = [('Portafolio de renta fija diseñado según horizonte, liquidez y perfil de riesgo', 'Fixed income portfolio designed around horizon, liquidity and risk profile'),
          ('US Treasuries, crédito corporativo investment grade y high yield', 'U.S. Treasuries, investment grade and high yield corporate credit'),
          ('Selección disciplinada de crédito y oportunidades de valor relativo', 'Disciplined credit selection and relative value opportunities'),
          ('Gestión activa de duración', 'Active duration management'),
          ('Experiencia: ~USD 70MM en activos de renta fija bajo gestión desde 2025', 'Experience: ~USD 70MM in fixed income assets under management since 2025')]
    ne = [('Portafolio de notas estructuradas diseñado a la medida del perfil de riesgo', 'Structured notes portfolio tailored to the risk profile'),
          ('Selección de subyacentes, barreras y cupones calibrados a cada objetivo de retorno', 'Underlyings, barriers and coupons calibrated to each return objective'),
          ('Diversificación por emisores, subyacentes y vencimientos', 'Diversification across issuers, underlyings and maturities'),
          ('Mecanismos de protección de capital ajustados a la tolerancia al riesgo de cada cliente', 'Capital protection mechanisms adjusted to each client’s risk tolerance'),
]
    body = f'''{phead("SMAs – Cuentas Gestionadas","SMAs – Separately Managed Accounts","Portafolios gestionados a la medida de cada inversionista, con costos de custodia transparentes.","Portfolios managed to fit each investor, with transparent custody costs.","gestion-w.png",("Cómo Trabajamos","How We Work"))}
<section class="sec sec-white"><div class="wrap">
  {title("Dos Mandatos","Two Mandates")}
  {T("Dos mandatos a la medida, cada uno con objetivos y perfil de riesgo propios.","Two tailored mandates, each with its own objectives and risk profile.","p","lead")}
  <div class="grid g2-lg" style="margin-top:32px">
    <div class="card navy">{T("Renta Fija","Fixed Income","h3")}<p class="h3sub">SMA</p>{ul(rf)}</div>
    <div class="card">{T("Notas Estructuradas","Structured Notes","h3")}<p class="h3sub">SMA</p>{ul(ne)}</div>
  </div>
</div></section>
{cta()}'''
    EXTRA_LD['sma.html'] = lambda: [{"@type": "Service", "@id": url_of('sma.html') + '#service', "name": L('Cuentas gestionadas (SMA)', 'Separately managed accounts (SMAs)'),
        "serviceType": L('Cuentas gestionadas (SMA)', 'Separately managed accounts (SMAs)'), "description": L(*DESC['sma.html']), "provider": {"@id": ORG_ID}, "url": url_of('sma.html')}]
    page('sma.html', 'sma', 'SMA – Cuentas Gestionadas', 'SMAs – Managed Accounts',
         'Cuentas gestionadas (SMA) de Stratos Bridge Capital: mandatos de renta fija y notas estructuradas a la medida, con custodia institucional y reportes mensuales.', body)

def build_acceso():
    chips = [('Control total', 'Full control'), ('Competitividad', 'Competitive terms'), ('Transparencia', 'Transparency'),
             ('Acceso amplio', 'Broad access'), ('Flexibilidad y experiencia', 'Flexibility and expertise')]
    ch = ''.join(f'<span class="chip">{ICON["check"]}{T(a,b)}</span>' for a, b in chips)
    arrow = '<svg class="arr" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
    body = f'''{phead("Acceso Institucional","Institutional Access","Acceso a capacidades institucionales manteniendo control total sobre cada inversión.","Access to institutional capabilities while keeping full control over every investment.","mercado-w.png",("Cómo Trabajamos","How We Work"))}
<section class="sec sec-white"><div class="wrap">
  {title("Ejecución y Acceso","Execution &amp; Access", center=True)}
  {T("Stratos aporta ideas y ejecución de calibre institucional, y se adapta a la estructura legal y de gobernanza de cada inversionista.",
     "Stratos brings institutional-grade ideas and execution, and adapts to each investor’s legal and governance structure.","p","lead center-txt")}
  <div class="chips" style="margin-top:28px">{ch}</div>
  {T("Ideal para inversionistas con experiencia que optimizan su proceso actual.","Ideal for experienced investors optimizing their current process.","p","closing")}
</div></section>
<section class="sec sec-light"><div class="wrap">
  {title("Dos Métodos de Trabajo","Two Ways of Working")}
  {T("El inversionista tiene dos opciones para trabajar con Stratos:","Investors have two options to work with Stratos:","p","lead")}
  <div class="grid g2-lg" style="margin-top:30px;align-items:stretch">
    <div class="opt navy"><div class="num">1</div>{T("Utilice su banco actual","Use your current bank","h3")}
      {T("Coordinamos todos los detalles directamente con la institución con la que trabaja en la actualidad.",
         "We coordinate all details directly with the institution you currently work with.","p")}</div>
    <div class="opt"><div class="num">2</div>{T("Abra una cuenta con nuestros custodios","Open an account with our custodians","h3")}
      {T("Socios disponibles de renombre global:","Globally renowned partners available:","p")}
      <div class="cust">
        <div class="cust-row">{img("assets/img/logos/cu2.svg","Raymond James",w=150,h=24)}</div>
        <div class="cust-row">{img("assets/img/logos/cu1.svg","Pershing",w=120,h=24)}{arrow}{img("assets/img/logos/cu3.svg","ACP Group",cls="acp",w=60,h=34)}</div>
        <div class="cust-row nw">{img("assets/img/logos/cu4.svg","AV Securities",cls="av",w=140,h=28)}{arrow}
          <p class="note">{T("Su inversión le presta dinero","Your investment lends you money","b")}{T("Préstamo usando sus notas estructuradas como garantía","Loans using your structured notes as collateral")}</p></div>
      </div></div>
  </div>
</div></section>
{cta()}'''
    EXTRA_LD['acceso-institucional.html'] = lambda: [{"@type": "Service", "@id": url_of('acceso-institucional.html') + '#service', "name": L('Acceso Institucional', 'Institutional Access'),
        "serviceType": L('Acceso Institucional', 'Institutional Access'), "description": L(*DESC['acceso-institucional.html']), "provider": {"@id": ORG_ID}, "url": url_of('acceso-institucional.html')}]
    page('acceso-institucional.html', 'acceso', 'Acceso Institucional', 'Institutional Access',
         'Acceso Institucional de Stratos Bridge Capital: ejecución de calibre institucional con su banco actual o con custodios globales (Raymond James, Pershing vía ACP Group, AV Securities).', body)

def build_liquidez():
    params = [
        ('Objetivo e Instrumentos', 'Objective &amp; Instruments',
         'Mejorar el rendimiento de la liquidez corporativa e institucional con T-bills y bonos del Tesoro de Estados Unidos: muy bajo riesgo crediticio y alta liquidez.',
         'Improve the yield on corporate and institutional cash with U.S. Treasury bills and notes: very low credit risk and high liquidity.'),
        ('Plazo y Liquidez', 'Term &amp; Liquidity',
         '<b>Liquidez:</b> T-bills de 1 a 12 meses.<br><b>Reserva:</b> bonos hasta 2 años, para excedentes que no se necesitarán en el año.',
         '<b>Liquidity:</b> T-bills from 1 to 12 months.<br><b>Reserve:</b> notes up to 2 years, for surplus cash not needed within the year.'),
        ('Custodia', 'Custody', 'Cuenta a nombre del cliente en un custodio institucional.', 'Account in the client’s name with an institutional custodian.'),
        ('Ideal Para', 'Ideal For',
         'Empresas, instituciones educativas y family offices con liquidez en bancos comerciales; también como complemento de liquidez para personas naturales.',
         'Companies, educational institutions and family offices holding cash in commercial banks; also as a liquidity complement for individuals.'),
    ]
    rows = ''.join(f'<tr>{T(a,b,"th",scope="row")}{T(c,d,"td")}</tr>' for a, b, c, d in params)
    body = f'''{phead("Soluciones de Liquidez: Treasury","Liquidity Solutions: Treasury","Optimización de la liquidez corporativa e institucional con instrumentos del Tesoro de Estados Unidos.","Optimizing corporate and institutional liquidity with U.S. Treasury instruments.","liquidez-w.png",("Cómo Trabajamos","How We Work"))}
<section class="sec sec-white"><div class="wrap">
  {title("Cómo Funciona","How It Works")}
  <table class="ptable stack"><thead><tr>{T("Parámetro","Parameter","th",scope="col")}{T("Detalle","Detail","th",scope="col")}</tr></thead><tbody>{rows}</tbody></table>
</div></section>
{cta("Conversemos sobre cómo optimizar la liquidez de su empresa o institución.","Let’s talk about optimizing your company’s or institution’s liquidity.")}'''
    EXTRA_LD['liquidez.html'] = lambda: [{"@type": "Service", "@id": url_of('liquidez.html') + '#service', "name": L('Soluciones de Liquidez (Treasury)', 'Treasury Liquidity Solutions'),
        "serviceType": L('Soluciones de Liquidez (Treasury)', 'Treasury Liquidity Solutions'), "description": L(*DESC['liquidez.html']), "provider": {"@id": ORG_ID}, "url": url_of('liquidez.html')}]
    page('liquidez.html', 'liquidez', 'Liquidez – Treasury', 'Liquidity – Treasury',
         'Soluciones de liquidez de Stratos Bridge Capital: T-bills y bonos del Tesoro de EE.UU. para empresas, instituciones y family offices.', body)

def build_track():
    def row(n_es, n_en, s_es, s_en, v1, v2):
        return f'<div class="tr-row"><div class="name">{T(n_es,n_en)}<small>{T(s_es,s_en)}</small></div><div class="val">{v1}</div><div class="val">{v2}</div></div>'
    vs = lambda pct, bench, bps, cls: f'<b>{pct}</b><span>vs {bench} <em class="{cls}" style="font-style:normal">{bps}</em></span>'
    body = f'''{phead("Track Record","Track Record","Desempeño de las estrategias gestionadas por Stratos Bridge Capital.","Performance of the strategies managed by Stratos Bridge Capital.","liquidez-w.png")}
<section class="sec sec-light"><div class="wrap">
  <div class="tr" role="table" aria-label="Track Record">
    <div class="tr-row tr-head" role="row"><div>{T("Estrategia","Strategy")}</div><div>2025</div><div>{T("2026 (YTD oct.)","2026 (YTD Oct.)")}</div></div>
    {row("Investment Grade (IG)","Investment Grade (IG)","Renta fija institucional · SMA","Institutional fixed income · SMA", vs("7.72%","6.73%","+99 bps","pos"), vs("1.94%*","1.05%","+89 bps","pos"))}
    {row("High Yield (HY)","High Yield (HY)","Renta fija institucional · SMA","Institutional fixed income · SMA", vs("8.26%","8.64%","−38 bps","neg"), vs("4.54%*","0.24%","+430 bps","pos"))}
    {row("Notas Estructuradas","Structured Notes","Stratos Bridge Capital · ~USD 25MM","Stratos Bridge Capital · ~USD 25MM",
         '<b>15.59%</b>' + T("Sin benchmark directo","No direct benchmark"),
         '<b>10.92%**</b>' + T("Sin benchmark directo","No direct benchmark"))}
  </div>
  {T("*2026: cifra YTD a octubre (IG/HY), neto de comisiones. Retornos 2025 (IG/HY): ganancia sobre AUM de las cuentas de crédito corporativo. Benchmarks: IG vs. VCSH (Vanguard Short-Term Corporate Bond ETF); HY vs. HYS (PIMCO 0–5 Year High Yield Corporate Bond ETF); retorno total con ingreso reinvertido (fuente: Bloomberg). **2026: cifra YTD a octubre (Notas Estructuradas). No se muestra benchmark por no existir un índice comparable para notas estructuradas a la medida. Resultados pasados no garantizan retornos futuros.",
     "*2026: YTD figure through October (IG/HY), net of fees. 2025 returns (IG/HY): gain on AUM of the corporate credit accounts. Benchmarks: IG vs. VCSH (Vanguard Short-Term Corporate Bond ETF); HY vs. HYS (PIMCO 0–5 Year High Yield Corporate Bond ETF); total return with income reinvested (source: Bloomberg). **2026: YTD figure through October (Structured Notes). No benchmark is shown because there is no comparable index for tailored structured notes. Past performance does not guarantee future returns.","p","fn")}
</div></section>
{cta()}'''
    page('track-record.html', 'track', 'Track Record', 'Track Record',
         'Track record de Stratos Bridge Capital: estrategias de renta fija Investment Grade y High Yield en SMA y portafolio de notas estructuradas.', body)

def build_notas():
    scn = [('+40.00%', '', '+33.00%', '$1,330.00', False), ('+20.00%', '', '+33.00%', '$1,330.00', False),
           ('0.00%', '', '+33.00%', '$1,330.00', False), ('−20.00%', ('Barrera cupón', 'Coupon barrier'), '+33.00%', '$1,330.00', True),
           ('−30.00%', '', '0.00%', '$1,000.00', False), ('−40.00%', ('Barrera capital', 'Capital barrier'), '0.00%', '$1,000.00', True),
           ('−50.00%', '', '−50.00%', '$500.00', False), ('−60.00%', '', '−60.00%', '$400.00', False)]
    trs = ''
    for u, lab, n, p, bar in scn:
        l = f'<small>{T(lab[0], lab[1])}</small>' if lab else ''
        trs += f'<tr{" class=%sbar%s" % (chr(34),chr(34)) if bar else ""}><td>{u}{l}</td><td>{n}</td><td>{p}</td></tr>'
    issues = [('Comisiones elevadas, poco visibles y/o no transparentadas', 'High, hidden and/or undisclosed fees'),
              ('Conflictos de interés en la distribución', 'Conflicts of interest in distribution'),
              ('Riesgos no completamente transparentados', 'Risks not fully disclosed'),
              ('Falta de análisis riguroso riesgo-retorno', 'Lack of rigorous risk-return analysis'),
              ('Menor eficiencia en la construcción de portafolios', 'Less efficient portfolio construction'),
              ('Dificultad en el seguimiento de las inversiones', 'Difficulty tracking investments')]
    iss = ''.join(f'<div class="issue">{ICON["alert"]}{T(a,b)}</div>' for a, b in issues)
    def port(cls, lab_es, lab_en, mix, segs, ret):
        bar = ''.join(f'<span class="{c}" style="width:{w}%">{w}%</span>' for c, w in segs)
        return f'<div class="port {cls}">{T(lab_es,lab_en,"div","lab")}<div class="mix">{mix}</div><div class="bar">{bar}</div><div class="ret">{T("Retorno esperado al año","Expected annual return")}<b>{ret}</b></div></div>'
    body = f'''{phead("¿Qué son las Notas Estructuradas?","What Are Structured Notes?","Acceso institucional directo a mercados globales de productos estructurados.","Direct institutional access to global structured products markets.","liquidez-w.png")}
<section class="sec sec-white"><div class="wrap">
  {title("Definición","Definition")}
  {T("Instrumentos de inversión emitidos por bancos globales de prestigio que combinan bonos y derivados financieros para ofrecer soluciones personalizadas según objetivos y perfil de riesgo.",
     "Investment instruments issued by leading global banks that combine bonds and financial derivatives to offer customized solutions based on objectives and risk profile.","p","lead just")}
  {T("Su principal beneficio es la posibilidad de generar ingresos superiores con un riesgo definido; son ampliamente utilizadas en wealth management y en portafolios institucionales globales.",
     "Their main benefit is the potential to generate higher income with defined risk; they are widely used in wealth management and global institutional portfolios.","p","lead just")}
  <div class="eq">
    <div class="card navy">{img("assets/img/icons/bono.png","",cls="ico",w=44,h=44)}{T("Bono","Bond","h3")}{T("Protección de capital","Capital protection","p")}</div>
    <div class="op" aria-hidden="true">+</div>
    <div class="card navy">{img("assets/img/icons/mercado.png","",cls="ico",w=44,h=44)}{T("Derivado","Derivative","h3")}{T("Potencial de retorno","Return potential","p")}</div>
    <div class="op" aria-hidden="true">=</div>
    <div class="card">{img("assets/img/icons/liquidez.png","",cls="ico",w=44,h=44)}{T("Nota Estructurada","Structured Note","h3")}{T("Instrumento personalizado","Customized instrument","p")}</div>
  </div>
</div></section>
<section class="sec sec-light"><div class="wrap">
  {title("Mecánica de una Nota Estructurada","How a Structured Note Works")}
  <div class="vs">
    <div class="card navy">{T("Notas de Ingreso","Income Notes","h3")}<dl style="margin-top:14px">
      {T("Cupones periódicos","Periodic coupons","dt")}{T("Generan flujo de ingresos vía cupones, calibrados al objetivo de retorno y horizonte del inversionista.","Generate income through coupons, calibrated to the investor’s return objective and horizon.","dd")}
      {T("Protección a medida","Tailored protection","dt")}{T("Incluyen mecanismos de mitigación de riesgo y protección de capital ajustados al perfil de riesgo del inversionista.","Include risk mitigation and capital protection mechanisms adjusted to the investor’s risk profile.","dd")}
      {T("Equivalente a vender un seguro","Similar to selling insurance","dt")}{T("Retornos previsibles, salvo que se materialicen escenarios de mercado específicos.","Predictable returns, unless specific market scenarios materialize.","dd")}
    </dl></div>
    <div class="card">{T("Notas de Crecimiento","Growth Notes","h3")}<dl style="margin-top:14px">
      {T("Exposición direccional","Directional exposure","dt")}{T("Capturan el desempeño del subyacente (alza o baja), frecuentemente con apalancamiento al alza a cambio de retornos máximos.","Capture the underlying’s performance (up or down), often with upside leverage in exchange for capped returns.","dd")}
      {T("Protección a medida","Tailored protection","dt")}{T("Incluyen mecanismos de mitigación de riesgo y protección de capital ajustados al perfil de riesgo del inversionista.","Include risk mitigation and capital protection mechanisms adjusted to the investor’s risk profile.","dd")}
      {T("Equivalente a comprar una opción","Similar to buying an option","dt")}{T("Captura el alza del subyacente con pérdida limitada a la baja.","Captures the underlying’s upside with limited downside loss.","dd")}
    </dl></div>
  </div>
</div></section>
<section class="sec sec-white"><div class="wrap">
  {title("Desafíos de Invertir en Notas Estructuradas","Challenges of Investing in Structured Notes", cls="nowrap")}
  {T("<strong>Transparencia: el gran punto de inflexión del mercado.</strong> Históricamente, la construcción y distribución de notas estructuradas ha presentado una transparencia limitada. Si bien la regulación y la tecnología han mejorado la visibilidad de procesos, costos y riesgos, estos avances han sido desiguales: la regulación en Estados Unidos y Europa protege principalmente a los inversionistas dentro de esas jurisdicciones, dejando a muchos inversionistas internacionales con niveles de transparencia insuficientes.",
     "<strong>Transparency: the market’s key turning point.</strong> Historically, the construction and distribution of structured notes has offered limited transparency. Although regulation and technology have improved visibility into processes, costs and risks, progress has been uneven: regulation in the United States and Europe mainly protects investors within those jurisdictions, leaving many international investors with insufficient transparency.","p","lead just")}
  {T("Esto resulta en:","This results in:","p","h4", style="margin-top:22px")}
  <div class="issues">{iss}</div>
  {T(CLOSING[0], CLOSING[1], "p", "closing")}
</div></section>
{cta()}'''
    page('notas-estructuradas.html', 'notas', 'Notas Estructuradas', 'Structured Notes',
         'Qué son las notas estructuradas, cómo funcionan las notas de ingreso y de crecimiento, y cómo Stratos Bridge Capital aporta transparencia a este mercado.', body)

def build_contacto():
    opts = [('', 'Seleccione una opción', 'Select an option'),
            ('SMA', 'SMA – Cuentas Gestionadas', 'SMAs – Managed Accounts'),
            ('Acceso Institucional', 'Acceso Institucional', 'Institutional Access'),
            ('Liquidez Treasury', 'Soluciones de Liquidez (Treasury)', 'Liquidity Solutions (Treasury)'),
            ('Notas Estructuradas', 'Notas Estructuradas', 'Structured Notes'),
            ('Otro', 'Otro', 'Other')]
    op = ''.join(f'<option value="{v}"{" disabled selected" if not v else ""} >{L(a, b)}</option>' for v, a, b in opts)
    def field(name, es, en, typ='text', req=False, ac=''):
        star = ' *' if req else ''
        return (f'<div><label for="f-{name}">{T(es+star, en+star)}</label>'
                f'<input id="f-{name}" name="{name}" type="{typ}"{" required" if req else ""}{" autocomplete=%s%s%s" % (chr(34),ac,chr(34)) if ac else ""}></div>')
    body = f'''{phead("Contacto","Contact","Conecte con Stratos Bridge Capital.","Get in touch with Stratos Bridge Capital.")}
<section class="sec sec-light"><div class="wrap contact">
  <div>
    {title("Stratos Bridge Capital, Ltd.","Stratos Bridge Capital, Ltd.")}
    <div class="cinfo">
      <div class="it">{ICON["pin"]}<div>{T("Dirección","Address","small")}{T("Edificio Green Tower, Piso 20","Green Tower Building, 20th Floor")}</div></div>
      <div class="it">{ICON["phone"]}<div>{T("Teléfono","Phone","small")}<a href="{PHONE_HREF}">{PHONE}</a></div></div>
      <div class="it">{ICON["mail"]}<div><small>Email</small><a href="mailto:{EMAIL}">{EMAIL}</a></div></div>
      <div class="it">{ICON["globe"]}<div><small>Web</small><a href="{SITE}">www.stratosbridgecapital.com</a></div></div>
    </div>
  </div>
  <form class="form" id="contact-form" action="{FORMSPREE}" method="POST" novalidate>
    {T("Envíenos un mensaje","Send us a message","h3","h4")}
    <input type="hidden" name="_subject" value="Nuevo contacto desde stratosbridgecapital.com">
    <input type="text" name="_gotcha" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
    <div class="two">{field("nombre","Nombre","Name",req=True,ac="name")}{field("empresa","Empresa / Institución","Company / Institution",ac="organization")}</div>
    <div class="two">{field("email","Email","Email","email",True,"email")}{field("telefono","Teléfono","Phone","tel",ac="tel")}</div>
    <div><label for="f-interes">{T("Área de interés","Area of interest")}</label><select id="f-interes" name="interes">{op}</select></div>
    <div><label for="f-mensaje">{T("Mensaje *","Message *")}</label><textarea id="f-mensaje" name="mensaje" required></textarea></div>
    <label class="chk"><input type="checkbox" name="consentimiento" value="si" required>{T("Acepto que Stratos Bridge Capital utilice estos datos únicamente para responder a mi consulta. *","I agree that Stratos Bridge Capital may use this information solely to respond to my inquiry. *")}</label>
    <div id="form-msg" class="form-msg" role="status" aria-live="polite"></div>
    <button type="submit" class="btn btn-n">{T("Enviar mensaje","Send message")}{ICON["arrow"]}</button>
  </form>
</div></section>'''
    page('contacto.html', 'contacto', 'Contacto', 'Contact',
         'Contacte a Stratos Bridge Capital: Edificio Green Tower, Piso 20 · +1 786-297-8284 · adriandm@stratosbcap.com', body)

FAQ = [
 ("¿Qué es Stratos Bridge Capital?", "What is Stratos Bridge Capital?",
  "Stratos Bridge Capital, Ltd. es una firma de asesoría financiera, inversión y gestión de activos con estándares globales. Adaptamos cada solución al perfil del inversionista, su preferencia de control versus delegación y sus necesidades de liquidez.",
  "Stratos Bridge Capital, Ltd. is a financial advisory, investment and asset management firm with global standards. We tailor each solution to the investor’s profile, their preference for control versus delegation, and their liquidity needs."),
 ("¿Qué servicios ofrece Stratos Bridge Capital?", "What services does Stratos Bridge Capital offer?",
  "Cuatro líneas de servicio: Gestión de Activos (cuentas gestionadas o SMAs, securitización y soluciones de liquidez Treasury); Asesoría de Inversión (research, construcción de portafolio y gestión de riesgos); Mercado e Inversiones (negociación y ejecución, estructuración de valores y custodia); y Finanzas Corporativas (estructuración legal, M&amp;A y advisory).",
  "Four service lines: Asset Management (separately managed accounts or SMAs, securitization and Treasury liquidity solutions); Investment Advisory (research, portfolio construction and risk management); Markets &amp; Investments (trading and execution, securities structuring and custody); and Corporate Finance (legal structuring, M&amp;A and advisory)."),
 ("¿Cuáles son las formas de trabajar con Stratos?", "What are the ways to work with Stratos?",
  "Tres modelos: <b>SMA – cuentas gestionadas</b>, ideal para clientes que buscan delegar el manejo; <b>Acceso Institucional</b>, ideal para inversionistas con experiencia que optimizan su proceso actual; y <b>Soluciones de Liquidez (Treasury)</b>, ideal para empresas e instituciones con liquidez ociosa.",
  "Three models: <b>SMAs – managed accounts</b>, ideal for clients who prefer to delegate management; <b>Institutional Access</b>, ideal for experienced investors optimizing their current process; and <b>Liquidity Solutions (Treasury)</b>, ideal for companies and institutions with idle cash."),
 ("¿Qué es una cuenta gestionada (SMA)?", "What is a separately managed account (SMA)?",
  "Es un portafolio gestionado profesionalmente por Stratos a la medida de cada inversionista. Ofrecemos dos mandatos, cada uno con objetivos y perfil de riesgo propios: renta fija (US Treasuries y crédito corporativo investment grade y high yield) y notas estructuradas.",
  "It is a portfolio professionally managed by Stratos and tailored to each investor. We offer two mandates, each with its own objectives and risk profile: fixed income (U.S. Treasuries and investment grade and high yield corporate credit) and structured notes."),
 ("¿Cómo funciona el Acceso Institucional?", "How does Institutional Access work?",
  "Stratos aporta ideas y ejecución de calibre institucional mientras usted mantiene el control total sobre cada inversión. Puede seguir trabajando con su banco actual —coordinamos los detalles directamente con esa institución— o abrir una cuenta con nuestros custodios: Raymond James, Pershing (vía ACP Group) o AV Securities, que permite obtener préstamos usando sus notas estructuradas como garantía.",
  "Stratos brings institutional-grade ideas and execution while you keep full control over every investment. You can keep working with your current bank —we coordinate the details directly with that institution— or open an account with our custodians: Raymond James, Pershing (via ACP Group) or AV Securities, which allows loans using your structured notes as collateral."),
 ("¿Qué son las notas estructuradas?", "What are structured notes?",
  "Son instrumentos de inversión emitidos por bancos globales de prestigio que combinan bonos y derivados financieros para ofrecer soluciones personalizadas según objetivos y perfil de riesgo. Su principal beneficio es la posibilidad de generar ingresos superiores con un riesgo definido.",
  "They are investment instruments issued by leading global banks that combine bonds and financial derivatives to offer customized solutions based on objectives and risk profile. Their main benefit is the potential to generate higher income with defined risk."),
 ("¿Qué diferencia hay entre una nota de ingreso y una nota de crecimiento?", "What is the difference between an income note and a growth note?",
  "Las notas de ingreso generan flujo mediante cupones periódicos calibrados al objetivo de retorno, con retornos previsibles salvo que se materialicen escenarios de mercado específicos. Las notas de crecimiento capturan el desempeño del subyacente, frecuentemente con apalancamiento al alza a cambio de retornos máximos. Ambas pueden incluir mecanismos de protección de capital ajustados al perfil de riesgo del inversionista.",
  "Income notes generate cash flow through periodic coupons calibrated to the return objective, with predictable returns unless specific market scenarios materialize. Growth notes capture the underlying’s performance, often with upside leverage in exchange for capped returns. Both can include capital protection mechanisms adjusted to the investor’s risk profile."),
 ("¿Qué son las Soluciones de Liquidez (Treasury) y para quién son?", "What are the Treasury Liquidity Solutions and who are they for?",
  "Buscan mejorar el rendimiento de la liquidez corporativa e institucional con instrumentos del Tesoro de Estados Unidos: T-bills de 1 a 12 meses para liquidez y bonos de hasta 2 años como reserva. Están pensadas para empresas, instituciones educativas y family offices con liquidez en bancos comerciales, y también como complemento para personas naturales. La cuenta queda a nombre del cliente en un custodio institucional. Los Treasuries no son depósitos bancarios.",
  "They aim to improve the yield on corporate and institutional cash with U.S. Treasury instruments: T-bills from 1 to 12 months for liquidity and notes of up to 2 years as a reserve. They are designed for companies, educational institutions and family offices holding cash in commercial banks, and also as a complement for individuals. The account is held in the client’s name with an institutional custodian. Treasuries are not bank deposits."),
 ("¿Qué experiencia tiene Stratos?", "What experience does Stratos have?",
  "Invertimos junto a nuestros clientes: ~USD 70MM en renta fija gestionados desde 2025; más de 4 años gestionando y cogestionando un portafolio de ~USD 25MM en notas estructuradas; ~USD 5MM gestionados en cuentas SMA; y ~USD 13MM ejecutados en notas estructuradas durante 2026.",
  "We invest alongside our clients: ~USD 70MM in fixed income managed since 2025; over 4 years managing and co-managing a ~USD 25MM structured notes portfolio; ~USD 5MM managed in SMAs; and ~USD 13MM executed in structured notes during 2026."),
 ("¿Quiénes integran el equipo de Stratos?", "Who is on the Stratos team?",
  "Adrian Doria Medina es CEO &amp; CIO. Gonzalo Belaunde y Armando Gumucio integran el Comité de Inversiones.",
  "Adrian Doria Medina is CEO &amp; CIO. Gonzalo Belaunde and Armando Gumucio serve on the Investment Committee."),
 ("¿Cómo puedo contactar a Stratos Bridge Capital?", "How can I contact Stratos Bridge Capital?",
  f"Escríbanos a <a href=\"mailto:{EMAIL}\">{EMAIL}</a>, llámenos al {PHONE}, visítenos en el Edificio Green Tower, Piso 20, o use el formulario de la página de <a href=\"contacto.html\">Contacto</a>.",
  f"Email us at <a href=\"mailto:{EMAIL}\">{EMAIL}</a>, call us at {PHONE}, visit us at the Green Tower Building, 20th Floor, or use the form on our <a href=\"contacto.html\">Contact</a> page."),
]

def build_faq():
    items = ''.join(f'''<details class="faq"{" open" if i == 0 else ""}><summary>{T(q1, q2, "h2", "faq-q")}<span class="faq-ic" aria-hidden="true"></span></summary>
      {T(a1, a2, "div", "faq-a")}</details>''' for i, (q1, q2, a1, a2) in enumerate(FAQ))
    import re as _re
    strip = lambda t: _re.sub(r'<[^>]+>', '', t).replace('&amp;', '&')
    EXTRA_LD['faq.html'] = lambda: [{"@type": "FAQPage", "@id": url_of('faq.html') + '#faq', "mainEntity": [
        {"@type": "Question", "name": L(q1, q2), "acceptedAnswer": {"@type": "Answer", "text": strip(L(a1, a2))}} for q1, q2, a1, a2 in FAQ]}]
    body = f'''{phead("Preguntas Frecuentes","Frequently Asked Questions","Respuestas claras sobre quiénes somos y cómo trabajamos.","Clear answers about who we are and how we work.")}
<section class="sec sec-light"><div class="wrap">
  {draft_badge()}
  <div class="faqs">{items}</div>
</div></section>
{cta()}'''
    page('faq.html', 'faq', 'Preguntas Frecuentes', 'FAQ', '', body)

def build_redirects():
    redirects = {'la-firma.html': 'index.html', 'quienes-somos.html': 'index.html', 'soluciones.html': 'sma.html',
                 'modelo.html': 'sma.html', 'insights.html': 'index.html'}
    for old, new in redirects.items():
        with open(os.path.join(OUT, old), 'w', encoding='utf-8') as f:
            f.write(f'''<!DOCTYPE html>
<html lang="es"><head><meta charset="UTF-8">
<title>Stratos Bridge Capital</title>
<meta name="robots" content="noindex">
<link rel="canonical" href="{SITE}/{new.split('#')[0]}">
<meta http-equiv="refresh" content="0; url={new}">
<script>location.replace("{new}");</script>
</head><body><p>Esta página se ha movido. <a href="{new}">Continuar</a> · This page has moved.</p></body></html>
''')
    ht = '\n'.join(f'Redirect 301 /{o} {SITE}/{n.split("#")[0]}' for o, n in redirects.items() if o != 'insights.html')
    ht += f'\nRedirect 301 /insights.html {SITE}/\n'
    with open(os.path.join(OUT, '.htaccess'), 'w') as f:
        f.write('# GoDaddy (Apache): redirecciones permanentes desde las URLs del sitio anterior\n' + ht +
                '\n# Caché de recursos estáticos\n<IfModule mod_expires.c>\n  ExpiresActive On\n  ExpiresByType text/css "access plus 7 days"\n  ExpiresByType application/javascript "access plus 7 days"\n  ExpiresByType image/png "access plus 30 days"\n  ExpiresByType image/jpeg "access plus 30 days"\n  ExpiresByType image/svg+xml "access plus 30 days"\n</IfModule>\n')
    pages = ['index.html', 'sma.html', 'acceso-institucional.html', 'liquidez.html', 'track-record.html', 'notas-estructuradas.html', 'equipo.html', 'faq.html', 'contacto.html']
    rows = ''
    for p_ in pages:
        es_u, en_u = url_of(p_, 'es'), url_of(p_, 'en')
        alts = (f'    <xhtml:link rel="alternate" hreflang="es" href="{es_u}"/>\n'
                f'    <xhtml:link rel="alternate" hreflang="en" href="{en_u}"/>\n'
                f'    <xhtml:link rel="alternate" hreflang="x-default" href="{es_u}"/>\n')
        for u in (es_u, en_u):
            rows += f'  <url>\n    <loc>{u}</loc>\n    <lastmod>2026-11-25</lastmod>\n{alts}  </url>\n'
    with open(os.path.join(OUT, 'sitemap.xml'), 'w') as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + rows + '</urlset>\n')
    with open(os.path.join(OUT, 'robots.txt'), 'w') as f:
        f.write('User-agent: *\nDisallow: /\n' if STAGING else f'User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n')

if __name__ == '__main__':
    for CUR in ('es', 'en'):
        build_index(); build_equipo(); build_sma(); build_acceso()
        build_liquidez(); build_track(); build_notas(); build_faq(); build_contacto()
    CUR = 'es'
    build_redirects()
    print('ok')
