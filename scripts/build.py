"""Builds every generated Nyfjord page in English and Danish from scripts/content.py, so the two languages never drift apart.
English pages live at the top level, Danish under da/ – except the Danish calculators, which keep their original addresses
(nettoloen/, feriepenge/, fribeloeb/, barsel/, packed/pakkeliste.html). PAIRS links every page to its counterpart; the
language switch (here and in assets/site.js for the hand-written calculators) always leads to the same page in the other language.
Generated: homepage, app pages, guides, press, calculator overviews, privacy policies and redirects from old support addresses.
Hand-written: the calculators themselves (they load assets/site.js for header, footer and switch).
Company details (CVR, email) live in COMPANY – or use scripts/switch_domain.py --cvr/--email.
Usage: python3 scripts/build.py"""
import datetime, html, json, os, re, shutil, subprocess
from urllib.parse import quote
from content import APPS, ORDER, TEXT, TOOLS, GUIDES, GUIDE_META, GUIDE_TEXT, PRIVACY
from packing_content import PACK, PACK_ORDER, PACK_UI, PACK_LANGS

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://nyfjord.com/"
COMPANY = {"email": "hello@nyfjord.com", "cvr": "46996364"}  # set "cvr": "12345678" when it arrives
YEAR = 2027
e = html.escape
LANGS = ("en", "da")

# --- Where each page lives ---
def p_home(l): return "index.html" if l == "en" else "da/index.html"
def p_app(k, l): return f"apps/{k}/index.html" if l == "en" else f"da/apps/{k}/index.html"
def p_guide(g, l): return ("guide/" if l == "en" else "da/guide/") + GUIDE_META[g]["slug"][l] + "/index.html"
def p_guides(l): return "guide/index.html" if l == "en" else "da/guide/index.html"
def p_press(l): return "press/index.html" if l == "en" else "da/press/index.html"
def p_calcs(l): return "calculators/index.html" if l == "en" else "beregnere/index.html"
def p_embed(l): return "calculators/for-websites/index.html" if l == "en" else "beregnere/til-hjemmesider/index.html"
def p_privacy(k, l): return f"{k}/privacy.html" if l == "en" else f"da/{k}/privacy.html"
def url(path): return path[:-len("index.html")] if path.endswith("index.html") else path

PAIRS = [(p_home("en"), p_home("da")), (p_guides("en"), p_guides("da")), (p_press("en"), p_press("da")), (p_calcs("en"), p_calcs("da"))]
PAIRS += [(p_app(k, "en"), p_app(k, "da")) for k in ORDER] + [(p_privacy(k, "en"), p_privacy(k, "da")) for k in ORDER]
PAIRS += [(p_guide(g, "en"), p_guide(g, "da")) for g in GUIDES]
PAIRS += [("calculators/salary-after-tax/index.html", "nettoloen/index.html"), ("calculators/holiday-pay/index.html", "feriepenge/index.html"),
          ("calculators/su-income-limit/index.html", "fribeloeb/index.html"), ("calculators/parental-leave/index.html", "barsel/index.html"),
          ("packed/index.html", "packed/pakkeliste.html")]
import salary
def slugify(name):
    t = name.lower().replace("æ", "ae").replace("ø", "oe").replace("å", "aa").replace("é", "e")
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")
KOMMUNER = sorted(salary.KOMMUNER, key=lambda k: k["name"])
AMOUNTS = [20000, 25000, 30000, 35000, 40000, 45000, 50000, 55000, 60000, 65000, 70000, 75000, 80000, 100000]
def p_muni(k, l): return (f"nettoloen/kommune/{slugify(k['name'])}/index.html" if l == "da" else f"calculators/salary-after-tax/municipality/{slugify(k['name'])}/index.html")
def p_munis(l): return "nettoloen/kommuner/index.html" if l == "da" else "calculators/salary-after-tax/municipalities/index.html"
def p_amount(a, l): return (f"nettoloen/{a}-kr-efter-skat/index.html" if l == "da" else f"calculators/salary-after-tax/{a}-dkk-after-tax/index.html")
PAIRS += [(p_muni(k, "en"), p_muni(k, "da")) for k in KOMMUNER] + [(p_munis("en"), p_munis("da"))]
PAIRS += [(p_amount(a, "en"), p_amount(a, "da")) for a in AMOUNTS]
def p_expat(l): return "moving-to-denmark/index.html" if l == "en" else "da/ny-i-danmark/index.html"
PAIRS += [(p_expat("en"), p_expat("da"))]
# Packing lists: /packing-list/<trip>/ and /pakkeliste/<rejse>/ (lists from the Packed rule engine via scripts/packing.js)
def p_pack(k, l): return f"{PACK_UI[l]['hub_slug']}/{PACK[k][l]['slug']}/index.html"
def p_packs(l): return f"{PACK_UI[l]['hub_slug']}/index.html"
PAIRS += [(p_pack(k, "en"), p_pack(k, "da")) for k in PACK_ORDER] + [(p_packs("en"), p_packs("da"))]
def p_about(l): return "about/index.html" if l == "en" else "da/om/index.html"
PAIRS += [(p_about("en"), p_about("da")), (p_embed("en"), p_embed("da"))]
LIVE_COUNT = sum(a["live"] for a in APPS.values())  # apps on the App Store, shown on the homepage, About and press pages
COUNTER = {a: b for a, b in PAIRS} | {b: a for a, b in PAIRS}
LANG_OF = {a: "en" for a, _ in PAIRS} | {b: "da" for _, b in PAIRS}
# Pages that exist in more than English and Danish (the packing lists): every language version, for hreflang and the switch.
EXTRA_LANGS = tuple(l for l in PACK_LANGS if l not in LANGS)
ALTS = {}
for _group in [{l: p_pack(k, l) for l in PACK_LANGS} for k in PACK_ORDER] + [{l: p_packs(l) for l in PACK_LANGS}]:
    for l, p in _group.items():
        ALTS[p] = _group; LANG_OF[p] = l
    for l in EXTRA_LANGS: COUNTER[_group[l]] = _group["en"]
HREFLANG = {"pt": "pt-BR"}
# Kept for visitors but hidden from search engines (25 Dec 2026): near-identical English pages few people search for. Google's spam policies
# target mass-produced and city pages, so only the Danish ones are indexed. To undo, empty this set and rebuild.
HIDDEN = {p_muni(k, "en") for k in KOMMUNER} | {p_amount(a, "en") for a in AMOUNTS}
OG_LOCALE = {"en": "en_GB", "da": "da_DK", "de": "de_DE", "es": "es_ES", "fr": "fr_FR", "it": "it_IT", "pt": "pt_BR"}
LANG_NAME = {"en": "English", "da": "Dansk", "de": "Deutsch", "es": "Español", "fr": "Français", "it": "Italiano", "pt": "Português"}
def site_lang(l): return l if l in LANGS else "en"   # the rest of the site (apps, guides, calculators) is English/Danish

ICONS = {
    "check": '<circle cx="12" cy="12" r="9"/><path d="m8 12 3 3 5-6"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "phone": '<rect x="6" y="2" width="12" height="20" rx="3"/><path d="M11 18h2"/>',
    "lock": '<rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/>',
    "spark": '<path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5 18 18M6 18l2.5-2.5M15.5 8.5 18 6"/>',
    "card": '<rect x="2" y="5" width="20" height="14" rx="2"/><path d="M2 10h20M6 15h4"/>',
    "ruler": '<path d="M3 17 17 3l4 4L7 21z"/><path d="m7 13 2 2M10 10l2 2M13 7l2 2"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
    "salary": '<rect x="2" y="6" width="20" height="13" rx="2"/><circle cx="12" cy="12.5" r="2.5"/><path d="M6 10v.01M18 15v.01"/>',
    "holiday": '<path d="M12 3v18"/><path d="M4 11a8 8 0 0 1 16 0z"/><path d="M8 21h8"/>',
    "su": '<path d="M22 10 12 5 2 10l10 5z"/><path d="M6 12v5c3 2 9 2 12 0v-5"/>',
    "baby": '<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/>',
    "pack": '<rect x="4" y="7" width="16" height="13" rx="2"/><path d="M9 7V5a2 2 0 0 1 2-2h2a2 2 0 0 1 2 2v2M4 12h16"/>',
    "map": '<path d="m3 6 6-3 6 3 6-3v15l-6 3-6-3-6 3z"/><path d="M9 3v15M15 6v15"/>',
    "car": '<path d="M3 16v-4l2-5h14l2 5v4z"/><path d="M3 12h18"/><circle cx="7" cy="17" r="2"/><circle cx="17" cy="17" r="2"/>',
    "calendar": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
    "bell": '<path d="M6 16V11a6 6 0 0 1 12 0v5l2 2H4z"/><path d="M10 21h4"/>',
    "users": '<circle cx="9" cy="8" r="3.5"/><path d="M2 20c0-3.5 3-6 7-6s7 2.5 7 6"/><path d="M16 4.5a3.5 3.5 0 0 1 0 7M22 20c0-2.8-1.8-5-4.5-5.7"/>',
    "chart": '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
    "list": '<path d="M9 6h12M9 12h12M9 18h12M4 6h.01M4 12h.01M4 18h.01"/>',
    "widget": '<rect x="3" y="3" width="8" height="8" rx="2"/><rect x="13" y="3" width="8" height="8" rx="2"/><rect x="3" y="13" width="8" height="8" rx="2"/><rect x="13" y="13" width="8" height="8" rx="2"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.7 2.5 15.3 0 18M12 3c-2.5 2.7-2.5 15.3 0 18"/>',
    "plane": '<path d="M2 16l20-8-6 12-3-5z"/><path d="m13 15-4 4"/>',
    "photo": '<rect x="3" y="5" width="18" height="15" rx="2"/><circle cx="9" cy="10" r="2"/><path d="m21 17-5-5-8 8"/>',
    "compare": '<path d="M8 3v18M16 3v18M3 8h5M16 16h5"/>',
    "share": '<circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="m8.6 13.5 6.8 4M15.4 6.5l-6.8 4"/>',
    "book": '<path d="M4 4h10a4 4 0 0 1 4 4v12H8a4 4 0 0 1-4-4z"/><path d="M8 8h6"/>',
    "download": '<path d="M12 3v12M6 11l6 6 6-6M4 21h16"/>',
}
SPRITE = '<svg width="0" height="0" style="position:absolute" aria-hidden="true">' + "".join(
    f'<symbol id="{k}" viewBox="0 0 24 24">{v}</symbol>' for k, v in ICONS.items()) + "</svg>"
def ic(name, size=None):
    st = f' style="width:{size}px;height:{size}px"' if size else ""
    return f'<svg class="i"{st}><use href="#{name}"/></svg>'

T = {  # interface text
    "en": dict(apps="Apps", guides="Guides", calcs="Calculators", how="How we work", contact="Contact", press="Press", privacy="Privacy",
               soon="Coming soon to the App Store", get="Get it on the App Store", tagline="Small, honest apps and free calculators from Denmark.",
               nocookies="No cookies. No tracking.", denmark="Denmark", skip="Skip to content", faq="Questions and answers", support="Support",
               free="Free", popular="Pay once", more="Read more", read="Read the guide", go="Calculate", privacy_title="Privacy Policy",
               updated="Last updated", contact_line="Questions or requests"),
    "da": dict(apps="Apps", guides="Guider", calcs="Beregnere", how="Sådan arbejder vi", contact="Kontakt", press="Presse", privacy="Privatliv",
               soon="Kommer snart i App Store", get="Hent i App Store", tagline="Små, ærlige apps og gratis beregnere fra Danmark.",
               nocookies="Ingen cookies. Ingen sporing.", denmark="Danmark", skip="Gå til indhold", faq="Spørgsmål og svar", support="Support",
               free="Gratis", popular="Betal én gang", more="Læs mere", read="Læs guiden", go="Beregn", privacy_title="Privatlivspolitik",
               updated="Senest opdateret", contact_line="Spørgsmål eller henvendelser"),
}

T["de"] = dict(T["en"], apps="Apps", guides="Ratgeber", calcs="Rechner", how="So arbeiten wir", contact="Kontakt", press="Presse", privacy="Datenschutz",
               soon="Bald im App Store", get="Laden im App Store", tagline="Kleine, ehrliche Apps und kostenlose Rechner aus Dänemark.",
               nocookies="Keine Cookies. Kein Tracking.", denmark="Dänemark", skip="Zum Inhalt", faq="Fragen und Antworten", more="Ansehen")
T["es"] = dict(T["en"], apps="Apps", guides="Guías", calcs="Calculadoras", how="Cómo trabajamos", contact="Contacto", press="Prensa", privacy="Privacidad",
               soon="Muy pronto en el App Store", get="Descargar en el App Store", tagline="Apps pequeñas y honestas y calculadoras gratis desde Dinamarca.",
               nocookies="Sin cookies. Sin rastreo.", denmark="Dinamarca", skip="Ir al contenido", faq="Preguntas frecuentes", more="Ver lista")
T["fr"] = dict(T["en"], apps="Apps", guides="Guides", calcs="Calculateurs", how="Notre façon de travailler", contact="Contact", press="Presse", privacy="Confidentialité",
               soon="Bientôt sur l'App Store", get="Télécharger dans l'App Store", tagline="De petites apps honnêtes et des calculateurs gratuits, venus du Danemark.",
               nocookies="Pas de cookies. Pas de pistage.", denmark="Danemark", skip="Aller au contenu", faq="Questions fréquentes", more="Voir la liste")
T["it"] = dict(T["en"], apps="App", guides="Guide", calcs="Calcolatori", how="Come lavoriamo", contact="Contatti", press="Stampa", privacy="Privacy",
               soon="Presto sull'App Store", get="Scarica dall'App Store", tagline="Piccole app oneste e calcolatori gratuiti dalla Danimarca.",
               nocookies="Niente cookie. Niente tracciamento.", denmark="Danimarca", skip="Vai al contenuto", faq="Domande frequenti", more="Vedi la lista")
T["pt"] = dict(T["en"], apps="Apps", guides="Guias", calcs="Calculadoras", how="Como trabalhamos", contact="Contato", press="Imprensa", privacy="Privacidade",
               soon="Em breve na App Store", get="Baixar na App Store", tagline="Apps pequenos e honestos e calculadoras grátis da Dinamarca.",
               nocookies="Sem cookies. Sem rastreamento.", denmark="Dinamarca", skip="Pular para o conteúdo", faq="Perguntas frequentes", more="Ver lista")

# --- Page shell ---
# --- Apple's Smart App Banner ("Open in the App Store" at the top in Safari on iPhone; nothing in other browsers) ---
BANNER_PREFIX = {"nettoloen": "nettoloen", "calculators/salary-after-tax": "nettoloen", "moving-to-denmark": "nettoloen", "da/ny-i-danmark": "nettoloen",
                 "fribeloeb": "fribeloeb", "calculators/su-income-limit": "fribeloeb", "barsel": "barsel", "calculators/parental-leave": "barsel", "packed": "packed"}
BANNER = {url(p_app(k, l)).rstrip("/"): k for k in ORDER for l in LANGS} | BANNER_PREFIX
BANNER |= {url(p_guide(g, l)).rstrip("/"): GUIDE_META[g]["app"] for g in GUIDES for l in LANGS} | {PACK_UI[l]["hub_slug"]: "packed" for l in PACK_LANGS}
def app_banner(path):
    """The page's own app, once it's live; none on the homepage, overviews and privacy pages."""
    k = next((k for prefix, k in BANNER.items() if path.startswith(prefix + "/")), None)
    if not k or not APPS[k]["live"] or path.endswith("privacy.html"): return ""
    return f'<meta name="apple-itunes-app" content="app-id={APPS[k]["store"].rsplit("/id", 1)[1]}">'

def short(text, limit=158):
    """Meta descriptions Google shows in full: cut at a word boundary."""
    text = re.sub(r"\s+", " ", text).strip()
    return text if len(text) <= limit else text[:limit].rsplit(" ", 1)[0].rstrip(",;:–-") + "…"

def shell(path, title, desc, body, jsonld=None, image="assets/og.jpg"):
    lang = LANG_OF[path]; t = T[lang]
    desc = short(desc)
    jsonld = list(jsonld or [])
    # Every page but the homepage gets a breadcrumb trail for search results, unless it already has one.
    if path != p_home(lang) and not any(x.get("@type") == "BreadcrumbList" for x in jsonld):
        jsonld.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Nyfjord", "item": SITE + url(p_home(lang))},
            {"@type": "ListItem", "position": 2, "name": re.sub(r"\s*[|–].*$", "", title).strip(), "item": SITE + url(path)}]})
    r = "../" * path.count("/")
    other = COUNTER[path]
    alt = ALTS.get(path) or {lang: path, ("da" if lang == "en" else "en"): other}
    hreflang = "".join(f'<link rel="alternate" hreflang="{HREFLANG.get(l, l)}" href="{SITE + url(p)}">' for l, p in alt.items())
    hreflang += f'<link rel="alternate" hreflang="x-default" href="{SITE + url(alt["en"])}">'
    if HIDDEN & set(alt.values()): hreflang = ""  # no language pairs pointing at a page Google shouldn't index
    if path in HIDDEN: hreflang += '<meta name="robots" content="noindex,follow">'
    switch = '<span class="lang">' + "".join(
        f'<a href="{r}{url(alt[l])}" class="{"on" if l == lang else ""}" lang="{l}" hreflang="{HREFLANG.get(l, l)}">{l.upper()}</a>' for l in LANGS + ((lang,) if lang not in LANGS else ())) + "</span>"
    sl = site_lang(lang)
    home = r + url(p_home(sl))
    ld = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in (jsonld or []))
    cvr = f' · CVR {COMPANY["cvr"]}' if COMPANY["cvr"] else ""
    apps_col = "".join(f'<a href="{r}{url(p_app(k, sl))}">{APPS[k]["name"]}</a>' for k in ORDER)
    tools_col = "".join(f'<a href="{r}{p}">{n}</a>' for p, _, _, n, _ in TOOLS[sl])
    guides_col = "".join(f'<a href="{r}{url(p_guide(g, sl))}">{GUIDE_META[g]["card"][sl][0]}</a>' for g in GUIDES)
    return f"""<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{SITE + url(path)}">{hreflang}
<link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" href="/assets/nyfjord-mark.svg" type="image/svg+xml"><link rel="icon" href="/assets/favicon-96.png" sizes="96x96" type="image/png"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="{r}manifest.webmanifest">
<meta name="theme-color" content="#f5f7fa" media="(prefers-color-scheme: light)"><meta name="theme-color" content="#070d15" media="(prefers-color-scheme: dark)">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{SITE + url(path)}"><meta property="og:type" content="website">
<meta property="og:image" content="{SITE}{image}"><meta property="og:site_name" content="Nyfjord"><meta property="og:locale" content="{OG_LOCALE[lang]}"><meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="{r}assets/nyfjord.css">{app_banner(path)}{ld}
</head><body>
<a class="skip" href="#main">{t['skip']}</a>
{SPRITE}
<header class="top"><div class="wrap nav">
  <a class="brand" href="{home}"><img src="{r}assets/nyfjord-mark.svg" alt="" width="30" height="30"><span><span class="ny">ny</span>fjord</span></a>
  <nav><a href="{home}#apps">{t['apps']}</a><a href="{r}{url(p_guides(sl))}" class="hide">{t['guides']}</a><a href="{r}{url(p_calcs(sl))}" class="hide">{t['calcs']}</a>{switch}<a href="{home}#contact" class="pill hide">{t['contact']}</a></nav>
</div></header>
<main id="main">
{body}
</main>
<footer><div class="wrap">
  <div class="cols">
    <div><a class="brand" href="{home}" style="font-size:18px"><img src="{r}assets/nyfjord-mark.svg" alt="" width="26" height="26"><span><span class="ny">ny</span>fjord</span></a><p>{t['tagline']}</p></div>
    <div><h4>{t['apps']}</h4>{apps_col}</div>
    <div><h4>{t['calcs']}</h4>{tools_col}</div>
    <div><h4>{t['guides']}</h4>{guides_col}<a href="{r}{url(p_packs(lang))}">{PACK_UI[lang]['lists']}</a></div>
    <div><h4>Nyfjord</h4><a href="{r}{url(p_about(sl))}">{"Om Nyfjord" if lang == "da" else "About"}</a><a href="{home}#how">{t['how']}</a><a href="{r}{url(p_press(sl))}">{t['press']}</a><a href="mailto:{COMPANY['email']}">{t['contact']}</a></div>
  </div>
  <div class="legal"><span class="footer-company">© {YEAR} Nyfjord · {t['denmark']}{cvr}</span><span>{t['nocookies']}</span></div>
</div></footer>
<script>
try {{ localStorage.setItem('nf-lang', '{lang}'); }} catch (e) {{}}
if (!matchMedia('(prefers-reduced-motion: reduce)').matches && 'IntersectionObserver' in window) {{
  const io = new IntersectionObserver(es => es.forEach(x => {{ if (x.isIntersecting) {{ x.target.classList.add('in'); io.unobserve(x.target); }} }}), {{ rootMargin: '0px 0px -8% 0px' }});
  document.querySelectorAll('.head, .show, .tool, .value, .faq, .contact, .stat, .guide, .plan').forEach(el => {{ el.classList.add('reveal'); io.observe(el); }});
}}
</script>
</body></html>
"""

def faq_html(items):
    return '<div class="faq">' + "".join(f"<details><summary>{e(q)}</summary><p>{a}</p></details>" for q, a in items) + "</div>"

def faq_ld(items):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}} for q, a in items]}

def store_button(a, lang):
    t = T[lang]
    if a["live"]:  # Apple's official badge: black on light pages, white on dark (assets/badges, from Apple's marketing toolbox)
        loc, alt = ("da-dk", "Hent i App Store") if lang == "da" else ("en-us", "Download on the App Store")
        return (f'<a class="store-badge" href="{a["store"]}"><picture>'
                f'<source srcset="/assets/badges/appstore-{loc}-white.svg" media="(prefers-color-scheme: dark)">'
                f'<img src="/assets/badges/appstore-{loc}-black.svg" alt="{alt}" width="144" height="48"></picture></a>')
    return f'<span class="store off">{ic("phone")}{t["soon"]}</span>'

def phone(src, r, alt="", lazy=True, cls=""):
    extra = ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    return f'<div class="phone {cls}"><img src="{r}assets/shots/{src}.webp" alt="{e(alt)}" width="560" height="1217"{extra}></div>'

def tool_cards(lang, r):
    return "".join(f'<a class="tool" href="{r}{p}"><span class="ic {g}">{ic(i)}</span><b>{n}</b><span>{d}</span><em>{T[lang]["go"]} {ic("arrow", 16)}</em></a>' for p, g, i, n, d in TOOLS[lang])

def guide_cards(lang, r):
    return "".join(f'<a class="guide" href="{r}{url(p_guide(g, lang))}"><span class="ic {GUIDE_META[g]["grad"]}">{ic(GUIDE_META[g]["icon"])}</span>'
                   f'<b>{e(GUIDE_META[g]["card"][lang][0])}</b><span>{e(GUIDE_META[g]["card"][lang][1])}</span><em>{T[lang]["read"]} →</em></a>' for g in GUIDES)

# --- Homepage text ---
HOME = {
    "en": dict(title="Nyfjord – small, useful apps from Denmark",
               desc="Nyfjord makes small, honest apps and free calculators: Danish salary after tax, SU, parental leave, packing lists and trip planning. No account, no tracking, pay once.",
               eyebrow=f"{LIVE_COUNT} apps now on the App Store", h1="Small apps that <span>just help.</span>",
               lead="Nyfjord makes focused, honest apps for everyday questions – what you'll actually be paid, how to share parental leave, what to pack for the trip. Made in Denmark.",
               cta1="Explore the apps", cta2="Free calculators",
               stats=[("5", "apps for iPhone"), ("5", "free web calculators"), ("0", "trackers or ads"), ("🇩🇰", "made in Denmark")],
               apps_k="Apps", apps_h="One job each, done well", apps_p="The core of every app is free. A one-time Pro unlock adds the extras – and you can preview every Pro feature with your own numbers before you buy.",
               more="Read more", tools_k="Free calculators", tools_h="Quick answers, right in your browser", tools_p="Official Danish rates, no login and nothing tracked – everything is calculated on your own device. (In Danish.)",
               go="Calculate", guides_k="Guides", guides_h="The rules, explained simply", guides_p="Short Danish guides to the questions people search for – with the official numbers for 2027.",
               how_k="How we work", how_h="Promises that hold for every product", how_p="Simple rules we build everything around.",
               values=[("lock", "No account, no tracking", "Your data stays on your phone. No sign-up, no analytics, no ads following you around."),
                       ("spark", "Try before you buy", "Preview every Pro feature with your own numbers first. The free part is genuinely useful on its own."),
                       ("card", "Pay once", "A one-time unlock instead of subscriptions wherever we can – shared with your family."),
                       ("ruler", "Official numbers", "Rates come from public Danish sources and update automatically when the rules change.")],
               faq_h="Good to know",
               faq=[("Do the apps collect my data?", "No. There are no accounts, no analytics and no advertising IDs. What you enter stays on your device. The apps only download public files – tax and benefit rates – so they stay up to date."),
                    ("What do I get for free, and what is Pro?", "Each app's core is free with no time limit. Pro is a one-time purchase that unlocks the extras – for example the money view in Barselsplan or unlimited smart lists in Packed. You can preview Pro features before buying, and Family Sharing is on."),
                    ("Are the calculations official advice?", "They use the published Danish rules and rates, but they are guides, not tax or legal advice. The authorities' own calculation – for example on skat.dk, su.dk or borger.dk – is always the one that counts."),
                    ("Is there an Android version?", "Android versions of Nettoløn, Fribeløb, Packed and Barselsplan are in testing and coming to Google Play."),
                    ("I found a mistake or have an idea", f'Please tell us at <a href="mailto:{COMPANY["email"]}">{COMPANY["email"]}</a> – every app also has a "Send feedback" button. We read everything.')],
               hello="Say hello", hello_p="Ideas, a bug, or something that confused you? We read every message and use it to make the apps better.",
               shots=["nettoloen-1salary", "packed-1home", "trippilot-2plan"]),
    "da": dict(title="Nyfjord – små, nyttige apps fra Danmark",
               desc="Nyfjord laver små, ærlige apps og gratis beregnere: løn efter skat, SU-fribeløb, barsel, pakkelister og rejseplanlægning. Ingen konto, ingen sporing, betal én gang.",
               eyebrow=f"{LIVE_COUNT} apps nu i App Store", h1="Små apps, der <span>bare hjælper.</span>",
               lead="Nyfjord laver fokuserede, ærlige apps til hverdagens spørgsmål – hvad du reelt får udbetalt, hvordan I deler barslen, og hvad der skal med på turen. Lavet i Danmark.",
               cta1="Se vores apps", cta2="Gratis beregnere",
               stats=[("5", "apps til iPhone"), ("5", "gratis beregnere"), ("0", "sporing eller reklamer"), ("🇩🇰", "lavet i Danmark")],
               apps_k="Apps", apps_h="Én opgave hver – løst godt", apps_p="Kernen i hver app er gratis. Et engangskøb af Pro giver det ekstra – og du kan prøve alle Pro-funktioner med dine egne tal, før du køber.",
               more="Læs mere", tools_k="Gratis beregnere", tools_h="Hurtige svar direkte i browseren", tools_p="Officielle satser, intet login og ingen sporing – alt regnes ud på din egen enhed.",
               go="Beregn", guides_k="Guider", guides_h="Reglerne forklaret enkelt", guides_p="Korte guider til de spørgsmål, folk søger på – med de officielle tal for 2027.",
               how_k="Sådan arbejder vi", how_h="Løfter, der gælder for alt, vi laver", how_p="Enkle regler, vi bygger det hele efter.",
               values=[("lock", "Ingen konto, ingen sporing", "Dine data bliver på din telefon. Ingen tilmelding, ingen statistik, ingen reklamer, der følger efter dig."),
                       ("spark", "Prøv før du køber", "Se alle Pro-funktioner med dine egne tal først. Den gratis del er brugbar i sig selv."),
                       ("card", "Betal én gang", "Et engangskøb i stedet for abonnement, hvor vi kan – delt med familien."),
                       ("ruler", "Officielle tal", "Satserne kommer fra offentlige danske kilder og opdateres automatisk, når reglerne ændres.")],
               faq_h="Godt at vide",
               faq=[("Indsamler apps'ene mine data?", "Nej. Der er ingen konto, ingen statistik og intet reklame-id. Det, du indtaster, bliver på din enhed. Apps'ene henter kun offentlige filer – skatte- og ydelsessatser – så de er opdaterede."),
                    ("Hvad er gratis, og hvad er Pro?", "Kernen i hver app er gratis uden tidsbegrænsning. Pro er et engangskøb, der låser det ekstra op – fx hvad barslen koster i Barselsplan eller ubegrænsede smarte lister i Packed. Du kan prøve Pro-funktionerne først, og Familiedeling er slået til."),
                    ("Er beregningerne officiel rådgivning?", "De bruger de offentliggjorte danske regler og satser, men de er vejledende – ikke skatte- eller juridisk rådgivning. Myndighedernes egen beregning på skat.dk, su.dk eller borger.dk er altid den, der gælder."),
                    ("Findes der Android-versioner?", "Android-versioner af Nettoløn, Fribeløb, Packed og Barselsplan er i test og kommer på Google Play."),
                    ("Jeg har fundet en fejl eller har en idé", f'Skriv til os på <a href="mailto:{COMPANY["email"]}">{COMPANY["email"]}</a> – alle apps har også en "Send feedback"-knap. Vi læser alt.')],
               hello="Sig hej", hello_p="Idéer, en fejl eller noget, der var svært at forstå? Vi læser alle beskeder og bruger dem til at gøre apps'ene bedre.",
               shots=["nettoloen-da-1salary", "packed-da-1home", "trippilot-2plan"]),
}
# --- Homepage ---
def home(lang):
    h = HOME[lang]; t = T[lang]; path = p_home(lang); r = "../" * path.count("/")
    stats = "".join(f'<div class="stat"><b>{a}</b><span>{b}</span></div>' for a, b in h["stats"])
    rows = ""
    for k in ORDER:
        a = APPS[k]; x = TEXT[k][lang]
        lis = "".join(f"<li>{ic('check')}{e(f)}</li>" for f in x["bullets"])
        rows += f"""
  <div class="show">
    <div class="shot {a['grad']}">{phone(a['shots'][lang][0], r, a['name'])}</div>
    <div class="info">
      <div class="title"><img src="{r}assets/icons/{k}.webp" alt="" width="60" height="60" loading="lazy" decoding="async"><div><h3>{a['name']}</h3><div class="tag">{x['short']}</div></div></div>
      <p class="desc">{e(x['desc'])}</p>
      <ul class="feat">{lis}</ul>
      <div class="badges">{store_button(a, lang)}<a class="soft" href="{r}{url(p_app(k, lang))}">{t['more']} {ic('arrow', 16)}</a></div>
    </div>
  </div>"""
    values = "".join(f'<div class="value"><div class="ic">{ic(i)}</div><h3>{a}</h3><p>{b}</p></div>' for i, a, b in h["values"])
    s1, s2, s3 = h["shots"]
    tools_p = h["tools_p"].replace(" (In Danish.)", "")
    body = f"""<div class="hero">
  <div class="wrap grid">
    <div>
      <div class="eyebrow"><b></b>{h['eyebrow']}</div>
      <h1>{h['h1']}</h1>
      <p class="lead">{h['lead']}</p>
      <div class="cta"><a class="btn primary" href="#apps">{h['cta1']} {ic('arrow')}</a><a class="btn ghost" href="#tools">{h['cta2']}</a></div>
    </div>
    <div class="phones" aria-hidden="true">{phone(s1, r, cls='p2', lazy=False)}{phone(s2, r, cls='p3', lazy=False)}{phone(s3, r, cls='p1', lazy=False)}</div>
  </div>
  <svg class="fjord" viewBox="0 0 1440 220" preserveAspectRatio="none" aria-hidden="true">
    <defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3b82c4" stop-opacity=".3"/><stop offset="1" stop-color="#3b82c4" stop-opacity="0"/></linearGradient></defs>
    <path d="M0 140 L180 60 L300 120 L420 30 L600 130 L760 70 L900 125 L1060 25 L1240 125 L1340 85 L1440 130 V160 H0Z" fill="#1f5fa6" opacity=".14"/>
    <path d="M0 155 L140 100 L260 145 L380 85 L540 150 L700 105 L860 152 L1000 90 L1180 150 L1320 115 L1440 152 V160 H0Z" fill="#1f5fa6" opacity=".26"/>
    <rect y="160" width="1440" height="60" fill="url(#w)"/><path d="M0 160 H1440" stroke="#3b82c4" stroke-width="2" opacity=".55"/>
  </svg>
  <div class="wrap stats">{stats}</div>
</div>
<section id="apps"><div class="wrap">
  <div class="head"><div class="kicker">{h['apps_k']}</div><h2>{h['apps_h']}</h2><p>{h['apps_p']}</p></div>{rows}
</div></section>
<section id="tools" class="alt"><div class="wrap">
  <div class="head"><div class="kicker">{h['tools_k']}</div><h2>{h['tools_h']}</h2><p>{tools_p}</p></div>
  <div class="tools">{tool_cards(lang, r)}</div>
</div></section>
<section id="guides"><div class="wrap">
  <div class="head"><div class="kicker">{h['guides_k']}</div><h2>{h['guides_h']}</h2><p>{h['guides_p']}</p></div>
  <div class="guides">{guide_cards(lang, r)}</div>
  <p style="text-align:center;margin-top:22px;display:flex;gap:10px;justify-content:center;flex-wrap:wrap"><a class="btn ghost" href="{r}{url(p_expat(lang))}">{"Ny i Danmark? Det vigtigste om penge →" if lang == "da" else "New to Denmark? The money essentials →"}</a><a class="btn ghost" href="{r}{url(p_packs(lang))}">{"🧳 Pakkelister til alle rejser →" if lang == "da" else "🧳 Packing lists for every trip →"}</a></p>
</div></section>
<section id="how" class="alt"><div class="wrap">
  <div class="head"><div class="kicker">{h['how_k']}</div><h2>{h['how_h']}</h2><p>{h['how_p']}</p></div>
  <div class="values">{values}</div>
</div></section>
<section id="faq"><div class="wrap">
  <div class="head"><div class="kicker">FAQ</div><h2>{h['faq_h']}</h2></div>
  {faq_html(h['faq'])}
</div></section>
<section id="contact" style="padding-top:0"><div class="wrap">
  <div class="contact">
    <h2>{h['hello']}</h2><p>{h['hello_p']}</p>
    <a class="btn" href="mailto:{COMPANY['email']}">{ic('mail')}{COMPANY['email']}</a>
    <svg class="bg" viewBox="0 0 1440 160" preserveAspectRatio="none" aria-hidden="true"><path d="M0 120 L180 50 L300 100 L420 20 L600 110 L760 55 L900 105 L1060 15 L1240 105 L1340 70 L1440 110 V160 H0Z" fill="#fff"/></svg>
  </div>
</div></section>"""
    org = {"@context": "https://schema.org", "@type": "Organization", "name": "Nyfjord", "url": SITE, "logo": SITE + "assets/icon-512.png",
           "email": COMPANY["email"], "address": {"@type": "PostalAddress", "addressCountry": "DK"}}
    if COMPANY["cvr"]: org["vatID"] = "DK" + COMPANY["cvr"]
    return path, shell(path, h["title"], h["desc"], body, jsonld=[org, faq_ld(h["faq"])])

# --- App pages ---
def app_page(k, lang):
    a = APPS[k]; x = TEXT[k][lang]; t = T[lang]; path = p_app(k, lang); r = "../" * path.count("/"); da = lang == "da"
    gallery = "".join(phone(s, r, f"{a['name']} screenshot") for s in a["shots"][lang])
    feats = "".join(f'<div class="value"><div class="ic">{ic(i)}</div><h3>{e(n)}</h3><p>{e(d)}</p></div>' for i, n, d in x["features"])
    free = "".join(f"<li>{ic('check')}{e(v)}</li>" for v in x["free"])
    pro = "".join(f"<li>{ic('check')}{e(v)}</li>" for v in x["pro"])
    web = f'<a class="btn ghost" href="{r}{a["web"][lang]}">{x["web_label"]}</a>' if a["web"] else ""
    home = r + url(p_home(lang))
    privacy = r + p_privacy(k, lang)
    faq = x["faq"] + [(("Hvordan får jeg hjælp?" if da else "How do I get help?"),
                       (f'Skriv til <a href="mailto:{COMPANY["email"]}">{COMPANY["email"]}</a> – vi svarer inden for et par dage. Se også <a href="{privacy}">privatlivspolitikken</a>.' if da else
                        f'Email <a href="mailto:{COMPANY["email"]}">{COMPANY["email"]}</a> – we reply within a few days. See also the <a href="{privacy}">privacy policy</a>.'))]
    body = f"""<div class="wrap"><p class="crumb"><a href="{home}">Nyfjord</a> › <a href="{home}#apps">Apps</a> › {a['name']}</p></div>
<div class="phero"><div class="wrap grid">
  <div>
    <img class="appicon" src="{r}assets/icons/{k}.png" alt="{a['name']} app icon" width="96" height="96">
    <h1>{a['name']}</h1>
    <p class="lead"><b>{e(x['tag'])}.</b> {e(x['lead'])}</p>
    <div class="cta">{store_button(a, lang)}{web}</div>
    <div class="meta"><span>{ic('phone', 16)}iPhone</span><span>{ic('globe', 16)}{x['langs']}</span><span>{ic('lock', 16)}{"Ingen konto · ingen sporing" if da else "No account · no tracking"}</span></div>
  </div>
  <div class="shot {a['grad']}" style="height:460px">{phone(a['shots'][lang][0], r, a['name'], lazy=False)}</div>
</div></div>
<section style="padding-top:40px"><div class="wrap">
  <div class="head"><div class="kicker">{"Skærmbilleder" if da else "Screenshots"}</div><h2>{"Se appen" if da else "Take a look"}</h2></div>
  <div class="gallery">{gallery}</div>
</div></section>
<section class="alt"><div class="wrap">
  <div class="head"><div class="kicker">{"Funktioner" if da else "Features"}</div><h2>{"Det kan " + a['name'] if da else "What " + a['name'] + " does"}</h2></div>
  <div class="fgrid">{feats}</div>
</div></section>
<section><div class="wrap">
  <div class="head"><div class="kicker">{"Pris" if da else "Pricing"}</div><h2>{"Gratis at bruge – Pro når du vil have mere" if da else "Free to use – Pro when you want more"}</h2><p>{"Prøv alle Pro-funktioner med dine egne tal, før du køber." if da else "Preview every Pro feature with your own numbers before you buy."}</p></div>
  <div class="plans">
    <div class="plan"><h3>{t['free']}</h3><p class="price">{x['price_free']}</p><ul class="feat">{free}</ul></div>
    <div class="plan pro"><span class="badge">{t['popular']}</span><h3>Pro</h3><p class="price">{e(x['price_pro'])}</p><ul class="feat">{pro}</ul></div>
  </div>
</div></section>
<section class="alt" id="support"><div class="wrap">
  <div class="head"><div class="kicker">{t['support']}</div><h2>{t['faq']}</h2></div>
  {faq_html(faq)}
</div></section>"""
    app_ld = {"@context": "https://schema.org", "@type": "SoftwareApplication", "name": a["name"], "operatingSystem": "iOS",
              "applicationCategory": a["category"], "description": x["lead"], "url": SITE + url(path), "image": SITE + f"assets/icons/{k}.png",
              "inLanguage": lang, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "DKK"}, "publisher": {"@type": "Organization", "name": "Nyfjord"}}
    if a["live"]: app_ld["downloadUrl"] = a["store"]
    return path, shell(path, f"{a['name']} – {x['tag']} | Nyfjord", f"{x['tag']}. {x['lead']}"[:300], body, jsonld=[app_ld, faq_ld(faq)], image=f"assets/og/app-{k}-{lang}.jpg")

# --- Guides ---
def callout(g, lang, r):
    m = GUIDE_META[g]; c = GUIDE_TEXT[g][lang]["callout"]
    target = (APPS[m["app"]]["web"] or {lang: url(p_app(m["app"], lang))})[lang] if m["app"] else ("calculators/holiday-pay/" if lang == "en" else "feriepenge/")
    if m["app"]: icon = f'<img src="{r}assets/icons/{m["app"]}.webp" alt="" width="56" height="56">'
    else: icon = f'<span class="ic {m["grad"]}" style="width:56px;height:56px;border-radius:13px;display:grid;place-items:center;color:#fff;flex:none">{ic(m["icon"])}</span>'
    return f'<div class="callout">{icon}<div><b>{c[0]}</b><p>{c[1]}</p></div><a class="btn primary" href="{r}{target}">{c[2]}</a></div>'

GUIDE_UPDATED = {"ferie": "2026-12-25", "drive": "2026-12-26", "su": "2027-01-02", "su_rates": "2027-01-02", "loen": "2027-01-02", "barsel": "2027-01-02"}  # real content changes only
MONTHS = {"da": "januar februar marts april maj juni juli august september oktober november december".split(), "en": "January February March April May June July August September October November December".split()}
def guide_page(g, lang):
    x = GUIDE_TEXT[g][lang]; path = p_guide(g, lang); r = "../" * path.count("/"); t = T[lang]
    home = r + url(p_home(lang))
    day = GUIDE_UPDATED.get(g, "2026-12-12"); mon = MONTHS["da" if lang == "da" else "en"][int(day[5:7]) - 1]; d = f"{int(day[-2:])}{'.' if lang == 'da' else ''} {mon} {day[:4]}"
    byline = f"Opdateret {d} · Kilder: de officielle danske myndigheder" if lang == "da" else f"Updated {d} · Sources: the official Danish authorities"
    if g == "drive": byline = (f"Opdateret {d} · Priser fra de officielle vignetbutikker, se links i tabellen" if lang == "da" else f"Updated {d} · Prices from the official vignette shops, linked in the table")
    note = (f'Guiden er vejledende og ikke rådgivning. Myndighedernes egen afgørelse og beregning gælder altid. Fandt du en fejl? Skriv til <a href="mailto:{COMPANY["email"]}">{COMPANY["email"]}</a>.' if lang == "da" else
            f'This guide is for information, not advice. The authorities\' own decision and calculation always apply. Found a mistake? Email <a href="mailto:{COMPANY["email"]}">{COMPANY["email"]}</a>.')
    body = f"""<div class="wrap"><article class="article">
<p class="crumb"><a href="{home}">Nyfjord</a> › <a href="{r}{url(p_guides(lang))}">{t['guides']}</a></p>
<h1>{e(x['title'])}</h1>
<p class="lead">{x['lead']}</p>
<p class="byline">{byline}</p>
{x['body'].replace('{callout}', callout(g, lang, r))}
<h2>{t['faq']}</h2>
{faq_html(x['faq'])}
<p class="note">{note}</p>
</article></div>"""
    art = {"@context": "https://schema.org", "@type": "Article", "headline": x["title"], "description": x["desc"], "inLanguage": lang,
           "dateModified": day, "author": {"@type": "Organization", "name": "Nyfjord"},
           "publisher": {"@type": "Organization", "name": "Nyfjord", "logo": {"@type": "ImageObject", "url": SITE + "assets/icon-512.png"}},
           "mainEntityOfPage": SITE + url(path)}
    crumbs = crumbs_ld([("Nyfjord", p_home(lang)), (t["guides"], p_guides(lang)), (x["title"], path)])
    return path, shell(path, x["title"] + " | Nyfjord", x["desc"], body, jsonld=[art, faq_ld(x["faq"]), crumbs], image=f"assets/og/guide-{g}-{lang}.jpg")

def guide_index(lang):
    path = p_guides(lang); r = "../" * path.count("/"); t = T[lang]; home = r + url(p_home(lang))
    h, p = (("Reglerne forklaret enkelt", "Korte guider med de officielle tal for 2026 og 2027 – fra løn og barsel til bilferien i Europa.") if lang == "da" else
            ("The rules, explained simply", "Short guides with the official figures for 2026 and 2027 – from salary and leave to driving in Europe."))
    body = f"""<div class="wrap"><p class="crumb"><a href="{home}">Nyfjord</a> › {t['guides']}</p></div>
<section style="padding-top:30px"><div class="wrap">
  <div class="head"><div class="kicker">{t['guides']}</div><h1>{h}</h1><p>{p}</p></div>
  <div class="guides">{guide_cards(lang, r)}</div>
  <p style="text-align:center;margin-top:22px;display:flex;gap:10px;justify-content:center;flex-wrap:wrap"><a class="btn ghost" href="{r}{url(p_expat(lang))}">{"Ny i Danmark? Det vigtigste om penge →" if lang == "da" else "New to Denmark? The money essentials →"}</a><a class="btn ghost" href="{r}{url(p_packs(lang))}">{"🧳 Pakkelister til alle rejser →" if lang == "da" else "🧳 Packing lists for every trip →"}</a></p>
</div></section>"""
    title = "Guider – barsel, løn efter skat, SU og feriepenge | Nyfjord" if lang == "da" else "Guides – Danish parental leave, salary after tax, SU and holiday pay | Nyfjord"
    desc = "Korte danske guider til barsel 2027, løn efter skat, SU-fribeløb og feriepenge – med officielle tal og gratis beregnere." if lang == "da" else \
           "Short guides to Danish parental leave, salary after tax, the SU income limit and holiday pay in 2027 – with official figures and free calculators."
    return path, shell(path, title, desc, body)

# --- Calculator overviews ---
def calc_hub(lang):
    path = p_calcs(lang); r = "../" * path.count("/"); t = T[lang]; home = r + url(p_home(lang))
    h, p = (("Gratis beregnere", "Små, hurtige værktøjer med officielle satser. Ingen login, ingen sporing – det hele regnes ud i din browser.") if lang == "da" else
            ("Free calculators", "Small, fast tools with the official Danish rates. No login, no tracking – everything is calculated in your browser."))
    body = f"""<div class="wrap"><p class="crumb"><a href="{home}">Nyfjord</a> › {t['calcs']}</p></div>
<section style="padding-top:30px"><div class="wrap">
  <div class="head"><div class="kicker">{t['calcs']}</div><h1>{h}</h1><p>{p}</p></div>
  <div class="tools">{tool_cards(lang, r)}</div>
  <p style="margin-top:18px"><a href="{r}{url(p_embed(lang))}">{"Sæt en beregner på jeres egen hjemmeside →" if lang == "da" else "Put a calculator on your own website →"}</a></p>
</div></section>
<section class="alt"><div class="wrap">
  <div class="head"><div class="kicker">{t['guides']}</div><h2>{"Forstå reglerne" if lang == "da" else "Understand the rules"}</h2></div>
  <div class="guides">{guide_cards(lang, r)}</div>
</div></section>"""
    title = "Gratis beregnere: løn efter skat, feriepenge, SU, barsel og pakkeliste | Nyfjord" if lang == "da" else \
            "Free Danish calculators: salary after tax, holiday pay, SU, parental leave | Nyfjord"
    desc = "Gratis danske beregnere uden login: løn efter skat 2027, feriepenge, SU-fribeløb, barselsplan og pakkeliste. Officielle satser, ingen sporing." if lang == "da" else \
           "Free Danish calculators without login: salary after tax 2027, holiday pay, SU income limit, parental leave and a packing list. Official rates, no tracking."
    return path, shell(path, title, desc, body)

# --- Calculators for other people's websites (assets/embed.js) ---
EMBEDS = [("salary", 0), ("holiday", 1), ("su", 2), ("leave", 3)]  # data-nyfjord value, position in TOOLS
def embed_page(lang):
    path = p_embed(lang); r = "../" * path.count("/"); da = lang == "da"; t = T[lang]; home = r + url(p_home(lang))
    if da:
        title, h1 = "Beregnere til din hjemmeside – løn, feriepenge, SU og barsel | Nyfjord", "Beregnere til din hjemmeside"
        desc = "Sæt en dansk lønberegner, feriepengeberegner, SU-beregner eller barselsberegner på jeres egen side. Gratis, to linjer kode, ingen cookies, nye satser hvert år."
        lead = "Sæt vores beregnere på jeres egen side med to linjer kode. Gratis, uden cookies – og satserne opdateres, når reglerne ændres."
        pick, lng, theme, prev, code, copy, copied = "Beregner", "Sprog", "Udseende", "Sådan ser den ud", "Kopiér koden ind på siden", "Kopiér", "Kopieret"
        themes = [("light", "Lys"), ("dark", "Mørk"), ("auto", "Følger besøgendes enhed")]
        plans = [("Gratis", "0 kr.", ["Alle fire beregnere", "Dansk og engelsk", "Nye satser hvert år", "En lille linje med »Beregner fra Nyfjord«"]),
                 ("Jeres eget udtryk", "399 kr./md. ekskl. moms", ["Alt i Gratis", "Jeres egen farve", "Ingen Nyfjord-linje", "Hjælp til opsætningen", "Ingen binding"])]
        ask, subj = "Skriv til os", "Beregner til vores hjemmeside"
        qs = [("Sætter beregneren cookies?", "Nej. Den regner i den besøgendes browser, og de indtastede tal sendes ikke til os. Selve beregneren hentes fra nyfjord.com, så vores webhost ser besøgets IP-adresse, som ved al anden indlejring."),
              ("Hvor kommer satserne fra?", "Fra Skatteministeriet, Danmarks Statistik, su.dk og borger.dk. Når satserne ændres, opdaterer vi dem hos os, og jeres side følger automatisk med."),
              ("Virker det i WordPress?", "Ja, i en blok af typen »Brugerdefineret HTML«. Det samme gælder andre systemer, hvor man kan indsætte sin egen HTML og et script."),
              ("Kan I lave en beregner til os?", "Skriv, hvad den skal regne på, så svarer vi med, om vi kan, og hvad det koster.")]
    else:
        title, h1 = "Danish calculators for your website – salary, holiday pay, leave | Nyfjord", "Calculators for your website"
        desc = "Put a Danish salary after tax, holiday pay, SU or parental leave calculator on your own site. Free, two lines of code, no cookies, new rates every year."
        lead = "Put our Danish calculators on your own site with two lines of code. Free, no cookies – and the rates are updated when the rules change. Useful for relocation, recruiting and HR pages."
        pick, lng, theme, prev, code, copy, copied = "Calculator", "Language", "Appearance", "How it looks", "Copy the code into your page", "Copy", "Copied"
        themes = [("light", "Light"), ("dark", "Dark"), ("auto", "Follows the visitor's device")]
        plans = [("Free", "DKK 0", ["All four calculators", "English and Danish", "New rates every year", "A small “Calculator by Nyfjord” line"]),
                 ("Your own look", "DKK 399/month excl. VAT", ["Everything in Free", "Your own colour", "No Nyfjord line", "Help with the setup", "Cancel any time"])]
        ask, subj = "Write to us", "Calculator for our website"
        qs = [("Does the calculator set cookies?", "No. It calculates in the visitor's browser, and the numbers they type aren't sent to us. The calculator itself is loaded from nyfjord.com, so our web host sees the visit's IP address, as with any embedded content."),
              ("Where do the rates come from?", "The Danish Ministry of Taxation, Statistics Denmark, su.dk and borger.dk. When rates change, we update them on our side and your page follows automatically."),
              ("Does it work in WordPress?", "Yes, in a “Custom HTML” block. The same goes for other systems that let you insert your own HTML and a script."),
              ("Can you make a calculator for us?", "Tell us what it should work out, and we'll answer whether we can and what it costs.")]
    names = [TOOLS[lang][i][3] for _, i in EMBEDS]
    opts = "".join(f'<option value="{k}">{n}</option>' for (k, _), n in zip(EMBEDS, names))
    cards = "".join(f'<div class="eplan"><h3>{n}</h3><p class="eprice">{pr}</p><ul>{"".join(f"<li>{x}</li>" for x in xs)}</ul>'
                    + (f'<a class="ebtn" href="mailto:{COMPANY["email"]}?subject={subj.replace(" ", "%20")}">{ask}</a>' if i else "") + "</div>" for i, (n, pr, xs) in enumerate(plans))
    body = f"""<style>
.epick{{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:12px;margin:22px 0}}.epick label{{display:grid;gap:6px;font-weight:600;font-size:14px}}
.epick select{{font:inherit;font-weight:400;padding:11px 12px;border-radius:12px;border:1px solid var(--line);background:var(--card);color:var(--text);width:100%}}
.ecode{{position:relative;background:#0c1d30;color:#eaf1f8;border-radius:16px;padding:16px;margin:0 0 26px}}.ecode pre{{margin:0;white-space:pre-wrap;overflow-wrap:anywhere;font:13.5px/1.6 ui-monospace,Menlo,Consolas,monospace}}
.ecode button{{margin-top:12px;font:inherit;font-weight:700;border:0;border-radius:99px;padding:9px 18px;background:#fff;color:#0c1d30;cursor:pointer}}
.eprev{{border:1px solid var(--line);border-radius:20px;padding:14px;background:#fff;margin:0 0 30px}}.eprev.dark{{background:#0a0f14}}
.eplans{{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:14px;margin:14px 0 30px}}.eplan{{border:1px solid var(--line);border-radius:18px;padding:18px;background:var(--card)}}
.eplan h3{{margin:0}}.eprice{{font-size:21px;font-weight:800;margin:4px 0 10px}}.eplan ul{{margin:0 0 14px;padding-left:18px}}.ebtn{{display:inline-block;background:#1f5fa6;color:#fff;padding:11px 20px;border-radius:99px;font-weight:700;text-decoration:none}}
</style>
<div class="wrap"><article class="article">
<p class="crumb"><a href="{home}">Nyfjord</a> › <a href="{r}{url(p_calcs(lang))}">{t['calcs']}</a> › {h1}</p>
<h1>{h1}</h1><p class="lead">{lead}</p>
<div class="epick"><label>{pick}<select id="e-calc">{opts}</select></label>
<label>{lng}<select id="e-lang"><option value="da"{" selected" if da else ""}>Dansk</option><option value="en"{"" if da else " selected"}>English</option></select></label>
<label>{theme}<select id="e-theme">{"".join(f'<option value="{k}">{n}</option>' for k, n in themes)}</select></label></div>
<h2>{code}</h2><div class="ecode"><pre id="e-code"></pre><button type="button" id="e-copy">{copy}</button></div>
<h2>{prev}</h2><div class="eprev" id="e-prev"></div>
<h2>{"Priser" if da else "Prices"}</h2><div class="eplans">{cards}</div>
{faq_html(qs)}
</article></div>
<script>
(() => {{
  const $ = i => document.getElementById(i), load = () => {{ const s = document.createElement('script'); s.src = '{r}assets/embed.js'; document.body.append(s); s.onload = () => s.remove(); }};
  const show = () => {{
    const c = $('e-calc').value, l = $('e-lang').value, t = $('e-theme').value, extra = t === 'light' ? '' : ` data-theme="${{t}}"`;
    $('e-code').textContent = `<div data-nyfjord="${{c}}" data-lang="${{l}}"${{extra}}></div>\n<script src="{SITE}assets/embed.js" async><\\/script>`;
    $('e-prev').innerHTML = `<div data-nyfjord="${{c}}" data-lang="${{l}}" data-theme="${{t}}"></div>`;
    $('e-prev').classList.toggle('dark', t === 'dark' || (t === 'auto' && matchMedia('(prefers-color-scheme:dark)').matches));
    load();
  }};
  ['e-calc', 'e-lang', 'e-theme'].forEach(i => $(i).addEventListener('change', show));
  $('e-copy').addEventListener('click', async () => {{ await navigator.clipboard.writeText($('e-code').textContent); $('e-copy').textContent = '{copied}'; setTimeout(() => $('e-copy').textContent = '{copy}', 1800); }});
  show();
}})();
</script>"""
    return path, shell(path, title, desc, body, jsonld=[faq_ld(qs), crumbs_ld([("Nyfjord", p_home(lang)), (t["calcs"], p_calcs(lang)), (h1, path)])])

# --- Press ---
def press(lang):
    path = p_press(lang); r = "../" * path.count("/"); t = T[lang]; home = r + url(p_home(lang)); da = lang == "da"
    facts = ([("Nyfjord", "Dansk app-studie, grundlagt 2026"), ("Produkter", f"{LIVE_COUNT} iPhone-apps · 5 gratis beregnere"),
              ("Principper", "Ingen konto, ingen sporing, betal én gang")] if da else
             [("Nyfjord", "Danish app studio, founded 2026"), ("Products", f"{LIVE_COUNT} iPhone apps · 5 free web calculators"),
              ("Principles", "No account, no tracking, pay once")])
    facts.append((t["contact"], f'<a href="mailto:{COMPANY["email"]}">{COMPANY["email"]}</a>'))
    if COMPANY["cvr"]: facts.append(("CVR", COMPANY["cvr"]))
    facts_html = "".join(f'<div class="fact"><b>{a}</b><span>{b}</span></div>' for a, b in facts)
    dl = "hent" if da else "download"
    assets = [("assets/nyfjord-mark.svg", "Logo", "SVG"), ("assets/icon-512.png", "Logo", "PNG · 512 px"), ("assets/og.jpg", "Delebillede" if da else "Share image", "JPG · 1200×630")]
    assets_html = "".join(f'<a class="asset" href="{r}{p}" download><img src="{r}{p}" alt="{n}"><b>{n}</b><span>{f} · {dl}</span></a>' for p, n, f in assets)
    apps_html = "".join(f'<a class="asset" href="{r}assets/icons/{k}.png" download><img src="{r}assets/icons/{k}.png" alt="{APPS[k]["name"]}" style="border-radius:18px"><b>{APPS[k]["name"]}</b><span>{"App-ikon" if da else "App icon"} · PNG</span></a>' for k in ORDER)
    h, p, note = (("Nyfjord kort fortalt", "Logo, ikoner og fakta til journalister, samarbejdspartnere og alle, der skriver om os. Skærmbilleder af hver app ligger på appens side.",
                   f'Ændr venligst ikke logo eller ikoner. Navnet skrives <b>Nyfjord</b> (ét stort bogstav). Spørgsmål eller interviews: <a href="mailto:{COMPANY["email"]}">{COMPANY["email"]}</a>.') if da else
                  ("Nyfjord at a glance", "Logos, icons and facts for journalists, partners and anyone writing about us. Screenshots of each app are on its page.",
                   f'Please don\'t alter the logo or icons. Write the name as <b>Nyfjord</b> (one capital). Questions or interview requests: <a href="mailto:{COMPANY["email"]}">{COMPANY["email"]}</a>.'))
    body = f"""<div class="wrap"><p class="crumb"><a href="{home}">Nyfjord</a> › {t['press']}</p></div>
<section style="padding-top:30px"><div class="wrap">
  <div class="head"><div class="kicker">{t['press']}</div><h1>{h}</h1><p>{p}</p></div>
  <div class="facts">{facts_html}</div>
  <h3 style="margin:44px 0 14px;font-size:20px">Logo</h3>
  <div class="assets">{assets_html}</div>
  <h3 style="margin:44px 0 14px;font-size:20px">{"App-ikoner" if da else "App icons"}</h3>
  <div class="assets">{apps_html}</div>
  <p class="note" style="max-width:720px">{note}</p>
</div></section>"""
    return path, shell(path, f"{t['press']} – Nyfjord", "Nyfjords pressekit: logo, app-ikoner, skærmbilleder og fakta om virksomheden til journalister og samarbejdspartnere." if da else "Nyfjord press kit: logo, app icons, screenshots and company facts for journalists and partners.", body)

# --- Privacy ---
def privacy(k, lang):
    x = PRIVACY[k][lang]; t = T[lang]; path = p_privacy(k, lang); r = "../" * path.count("/"); home = r + url(p_home(lang))
    name = APPS[k]["name"]
    body = f"""<div class="wrap"><article class="article">
<p class="crumb"><a href="{home}">Nyfjord</a> › <a href="{r}{url(p_app(k, lang))}">{name}</a> › {t['privacy']}</p>
<h1>{name} – {t['privacy_title']}</h1>
<p class="byline">{t['updated']}: {x['updated']}</p>
{x['body']}
<h2>{t['contact']}</h2><p>{t['contact_line']}: <a href="mailto:{COMPANY['email']}">{COMPANY['email']}</a></p>
</article></div>"""
    return path, shell(path, f"{name} – {t['privacy_title']}", f"{name}: {t['privacy_title'].lower()} – Nyfjord.", body)

# --- Old support addresses (App Store Connect points here) forward to the app page in the visitor's language ---
LEGACY = {"trippilot/index.html": "trippilot", "barsel/info.html": "barsel", "fribeloeb/info.html": "fribeloeb"}
def redirect(path, k):
    r = "../" * path.count("/")
    en, da = r + url(p_app(k, "en")), r + url(p_app(k, "da"))
    primary = en if k in ("trippilot", "packed") else da
    return f"""<!doctype html><html><head><meta charset="utf-8"><title>{APPS[k]['name']} – Nyfjord</title>
<link rel="canonical" href="{SITE + url(p_app(k, 'en'))}"><meta name="robots" content="noindex">
<meta http-equiv="refresh" content="0; url={primary}">
<script>var l='';try{{l=localStorage.getItem('nf-lang')||''}}catch(e){{}}if(!l)l=(navigator.language||'').slice(0,2)==='da'?'da':'en';location.replace(l==='da'?'{da}':'{en}');</script>
</head><body><p><a href="{primary}">{APPS[k]['name']}</a></p></body></html>
"""


# --- Salary pages: one per municipality, an overview, and one per salary level (numbers from scripts/salary.py) ---
def kr(v, lang): return f"{round(v):,} kr.".replace(",", ".") if lang == "da" else f"DKK {round(v):,}"
def pct(v, lang): return (f"{v:.2f}".rstrip("0").rstrip(".") + " %").replace(".", ",") if lang == "da" else f"{v:.2f}".rstrip("0").rstrip(".") + " %"
Y = "2027"
AVG = {"name": "average", "kommune2026": sum(k["kommune2026"] for k in KOMMUNER) / len(KOMMUNER), "kommune2027": sum(k["kommune2027"] for k in KOMMUNER) / len(KOMMUNER),
       "kirke2026": sum(k["kirke2026"] for k in KOMMUNER) / len(KOMMUNER), "kirke2027": sum(k["kirke2027"] for k in KOMMUNER) / len(KOMMUNER)}
RANK = {k["name"]: i + 1 for i, k in enumerate(sorted(KOMMUNER, key=lambda k: (k["kommune" + Y], k["name"])))}
LEVELS = [25000, 30000, 35000, 40000, 45000, 50000, 60000, 75000]
BIG = ["København", "Aarhus", "Odense", "Aalborg", "Frederiksberg"]
def calc_link(lang, r, kommune=None, gross=None):
    q = "&".join(x for x in [f"kommune={quote(kommune)}" if kommune else "", f"gross={gross}" if gross else ""] if x)
    return r + ("nettoloen/" if lang == "da" else "calculators/salary-after-tax/") + (f"?{q}" if q else "")

def muni_page(k, lang):
    path = p_muni(k, lang); r = "../" * path.count("/"); da = lang == "da"; home = r + url(p_home(lang)); n = k["name"]
    kom, kir, kom26 = k["kommune" + Y], k["kirke" + Y], k["kommune2026"]
    net40 = salary.monthly_net(40000, k); avg40 = salary.monthly_net(40000, AVG); diff = (net40 - avg40) * 12
    rows = "".join(f'<tr><td>{kr(g, lang)}</td><td class="n">{kr(salary.monthly_net(g, k), lang)}</td><td class="n">{kr(salary.monthly_net(g, k, church=True), lang)}</td></tr>' for g in LEVELS)
    similar = sorted((x for x in KOMMUNER if x is not k), key=lambda x: abs(x["kommune" + Y] - kom))[:6]
    sim_links = ", ".join(f'<a href="{r}{url(p_muni(x, lang))}">{x["name"]}</a> ({pct(x["kommune" + Y], lang)})' for x in similar)
    change = kom - kom26
    if da:
        title = f"Løn efter skat i {n} 2027"
        desc = f"Løn efter skat i {n} Kommune 2027: kommuneskat {pct(kom, lang)}, kirkeskat {pct(kir, lang)}. Med 40.000 kr. om måneden får du ca. {kr(net40, lang)} udbetalt."
        lead = f"Kommuneskatten i {n} er <b>{pct(kom, lang)}</b> i 2027, og kirkeskatten er <b>{pct(kir, lang)}</b>. Med en månedsløn på 40.000 kr. får du ca. <b>{kr(net40, lang)}</b> udbetalt om måneden."
        facts = [("Kommuneskat 2027", pct(kom, lang)), ("Kirkeskat 2027", pct(kir, lang)), ("Placering", f"nr. {RANK[n]} af 98 (1 = lavest skat)"),
                 ("I forhold til gennemsnittet", f"{'+' if diff >= 0 else '−'}{kr(abs(diff), lang)} om året ved 40.000 kr./md.")]
        ch = "uændret fra 2026" if abs(change) < 0.005 else f"{'op' if change > 0 else 'ned'} fra {pct(kom26, lang)} i 2026"
        body_text = f"""<h2>Udbetalt løn i {n} ved forskellige lønninger</h2>
<p>Udbetalt pr. måned i 2027 med 4 % egen pension og ATP – uden og med kirkeskat.</p>
<table><tr><th>Månedsløn før skat</th><th class="n">Udbetalt</th><th class="n">Med kirkeskat</th></tr>{rows}</table>
<div class="callout"><img src="{r}assets/icons/nettoloen.webp" alt="" width="56" height="56"><div><b>Beregn din egen løn i {n}</b><p>Med din løn, pension og fradrag – for 2026 og 2027.</p></div><a class="btn primary" href="{calc_link(lang, r, n)}">Beregn løn</a></div>
<h2>Skatten i {n}</h2>
<p>Kommuneskatten er {pct(kom, lang)} ({ch}). Gennemsnittet for de 98 kommuner er {pct(AVG['kommune' + Y], lang)}. Med 40.000 kr. om måneden giver det {'ca. ' + kr(abs(diff), lang) + (' mere' if diff >= 0 else ' mindre')} om året end i en gennemsnitlig kommune.</p>
<p>Oveni kommuneskatten betaler alle AM-bidrag (8 %) og bundskat (12,01 %), og høje indkomster betaler mellemskat og topskat. Se <a href="{r}{url(p_guide('loen', lang))}">guiden til løn efter skat 2027</a>.</p>
<h2>Kommuner med lignende skat</h2><p>{sim_links}. Se <a href="{r}{url(p_munis(lang))}">alle 98 kommuner</a>.</p>"""
        faq = [(f"Hvad er kommuneskatten i {n} i 2027?", f"{pct(kom, lang)}. Kirkeskatten er {pct(kir, lang)}."),
               (f"Hvor meget får jeg udbetalt af 40.000 kr. i {n}?", f"Ca. {kr(net40, lang)} om måneden i 2027 med 4 % egen pension og ATP, uden kirkeskat.")]
    else:
        title = f"Salary after tax in {n} 2027"
        desc = f"Salary after tax in {n} Municipality, Denmark, 2027: municipal tax {pct(kom, lang)}, church tax {pct(kir, lang)}. On DKK 40,000 a month you take home about {kr(net40, lang)}."
        lead = f"The municipal tax in {n} is <b>{pct(kom, lang)}</b> in 2027, and the church tax is <b>{pct(kir, lang)}</b>. On a monthly salary of DKK 40,000 you take home about <b>{kr(net40, lang)}</b> a month."
        facts = [("Municipal tax 2027", pct(kom, lang)), ("Church tax 2027", pct(kir, lang)), ("Rank", f"no. {RANK[n]} of 98 (1 = lowest tax)"),
                 ("Compared with the average", f"{'+' if diff >= 0 else '−'}{kr(abs(diff), lang)} a year at DKK 40,000/month")]
        ch = "unchanged from 2026" if abs(change) < 0.005 else f"{'up' if change > 0 else 'down'} from {pct(kom26, lang)} in 2026"
        body_text = f"""<h2>Take-home pay in {n} at different salaries</h2>
<p>Paid out per month in 2027 with a 4 % own pension contribution and ATP – without and with church tax.</p>
<table><tr><th>Monthly salary before tax</th><th class="n">Take-home</th><th class="n">With church tax</th></tr>{rows}</table>
<div class="callout"><img src="{r}assets/icons/nettoloen.webp" alt="" width="56" height="56"><div><b>Calculate your own pay in {n}</b><p>With your salary, pension and deductions – for 2026 and 2027.</p></div><a class="btn primary" href="{calc_link(lang, r, n)}">Calculate</a></div>
<h2>Tax in {n}</h2>
<p>The municipal tax is {pct(kom, lang)} ({ch}). The average across Denmark's 98 municipalities is {pct(AVG['kommune' + Y], lang)}. On DKK 40,000 a month that means about {kr(abs(diff), lang)} {'more' if diff >= 0 else 'less'} a year than in an average municipality.</p>
<p>On top of municipal tax everyone pays the labour market contribution (8 %) and bottom tax (12.01 %); high earners also pay middle and top tax. See the <a href="{r}{url(p_guide('loen', lang))}">guide to salary after tax in 2027</a>.</p>
<h2>Municipalities with similar tax</h2><p>{sim_links}. See <a href="{r}{url(p_munis(lang))}">all 98 municipalities</a>.</p>"""
        faq = [(f"What is the municipal tax in {n} in 2027?", f"{pct(kom, lang)}. The church tax is {pct(kir, lang)}."),
               (f"How much do I take home from DKK 40,000 in {n}?", f"About {kr(net40, lang)} a month in 2027 with a 4 % own pension and ATP, without church tax.")]
    facts_html = "".join(f'<div class="fact"><b>{b}</b><span>{a}</span></div>' for a, b in facts)
    crumb = f'<p class="crumb"><a href="{home}">Nyfjord</a> › <a href="{r}{url(p_munis(lang))}">{"Løn efter skat i alle kommuner" if da else "Salary after tax by municipality"}</a></p>'
    note = ("Vejledende beregning med Skatteministeriets og Danmarks Statistiks satser for 2027 – ikke skatterådgivning. Din forskudsopgørelse viser dine egne tal." if da else
            "A guide using the Danish Ministry of Taxation's and Statistics Denmark's 2027 rates – not tax advice. Your preliminary income assessment shows your own figures.")
    body = f"""<div class="wrap"><article class="article">{crumb}
<h1>{e(title)}</h1><p class="lead">{lead}</p>
<div class="facts" style="margin:22px 0">{facts_html}</div>
{body_text}
<h2>{T[lang]['faq']}</h2>{faq_html(faq)}
<p class="note">{note}</p></article></div>"""
    return path, shell(path, title + " | Nyfjord", desc, body, jsonld=[faq_ld(faq)])

def year_change(k, monthly):  # yearly take-home 2027 minus 2026 with the same salary (4 % pension, ATP, no church tax)
    return salary.calc(monthly * 12, "2027", k)["net"] - salary.calc(monthly * 12, "2026", k)["net"]

TIGHT = "<style>.tight td.n{white-space:nowrap}@media(max-width:600px){.tight td,.tight th{padding:10px 7px;font-size:13.5px}}</style>"
def changes_html(lang, r):
    """What the 2027 rules mean per municipality, most negative first. Used by the press (January 2027); link: #aendringer / #changes."""
    da = lang == "da"; sg = lambda v: ("+" if round(v) > 0 else "−" if round(v) < 0 else "") + f"{round(abs(v)):,}".replace(",", "." if da else ",")
    moved = sorted((k for k in KOMMUNER if k["kommune2026"] != k["kommune2027"]), key=lambda k: year_change(k, 35000))
    rest = [k for k in KOMMUNER if k["kommune2026"] == k["kommune2027"]]
    less = [k["name"] for k in moved if all(round(year_change(k, g)) < 0 for g in range(30000, 60001, 1000))]
    rng = lambda g: "+" + "–<br>".join(f"{round(f(year_change(k, g) for k in rest)):,}".replace(",", "." if da else ",") for f in (min, max))
    rows = "".join(f'<tr><td><a href="{r}{url(p_muni(k, lang))}">{k["name"]}</a></td><td class="n">{pct(k["kommune2026"], lang)[:-2]} → {pct(k["kommune2027"], lang)[:-2]}</td><td class="n">{sg(year_change(k, 35000))}</td><td class="n">{sg(year_change(k, 50000))}</td></tr>' for k in moved)
    names = ", ".join(less[:-1]) + (" og " if da else " and ") + less[-1]
    if da:
        return f"""<h2 id="aendringer">Her får du mindre udbetalt i 2027</h2>
<p>Højere fradrag giver de fleste lidt mere udbetalt i 2027. Men i {["nul", "en", "to", "tre", "fire", "fem", "seks", "syv"][len(less)]} kommuner stiger kommuneskatten så meget, at man får <strong>mindre</strong> end i 2026 med samme løn: {names}. Det gælder ved lønninger fra 30.000 til 60.000 kr. om måneden.</p>
<p><strong>Forskel i udbetalt løn pr. år, i kr.:</strong></p>
{TIGHT}<table class="tight"><tr><th>Kommune</th><th class="n">Skat i %</th><th class="n">35.000 kr./md.</th><th class="n">50.000 kr./md.</th></tr>{rows}<tr><td>De øvrige {len(rest)}</td><td class="n">uændret</td><td class="n">{rng(35000)}</td><td class="n">{rng(50000)}</td></tr></table>
<p class="note">Forskel i udbetalt løn 2027 mod 2026 med samme bruttoløn, 4 % egen pension og ATP, uden kirkeskat og andre fradrag. Boligskat er ikke med.</p>
<h2>Alle 98 kommuner</h2>"""
    return f"""<h2 id="changes">Where take-home pay falls in 2027</h2>
<p>Higher deductions give most people slightly more in 2027. But in {["no", "one", "two", "three", "four", "five", "six", "seven"][len(less)]} municipalities the municipal tax rises so much that the same salary pays out <strong>less</strong> than in 2026: {names}. This holds for salaries from DKK 30,000 to 60,000 a month.</p>
<p><strong>Change in take-home pay per year, in DKK:</strong></p>
{TIGHT}<table class="tight"><tr><th>Municipality</th><th class="n">Tax in %</th><th class="n">35,000 a month</th><th class="n">50,000 a month</th></tr>{rows}<tr><td>The other {len(rest)}</td><td class="n">unchanged</td><td class="n">{rng(35000)}</td><td class="n">{rng(50000)}</td></tr></table>
<p class="note">Change in take-home pay 2027 against 2026 with the same gross salary, a 4 % own pension and ATP, without church tax and other deductions. Property tax isn't included.</p>
<h2>All 98 municipalities</h2>"""

def munis_page(lang):
    path = p_munis(lang); r = "../" * path.count("/"); da = lang == "da"; home = r + url(p_home(lang))
    order = sorted(KOMMUNER, key=lambda k: (k["kommune" + Y], k["name"]))
    rows = "".join(f'<tr><td class="n">{RANK[k["name"]]}</td><td><a href="{r}{url(p_muni(k, lang))}">{k["name"]}</a></td><td class="n">{pct(k["kommune" + Y], lang)}</td><td class="n">{pct(k["kirke" + Y], lang)}</td><td class="n">{kr(salary.monthly_net(40000, k), lang)}</td></tr>' for k in order)
    if da:
        title = "Løn efter skat i alle 98 kommuner 2027"; desc = "Kommuneskat, kirkeskat og udbetalt løn ved 40.000 kr. om måneden i alle 98 kommuner i 2027 – fra laveste til højeste skat."
        lead = f"Kommuneskatten går fra {pct(order[0]['kommune' + Y], lang)} i {order[0]['name']} til {pct(order[-1]['kommune' + Y], lang)} i {order[-1]['name']}. Her er alle 98 kommuner – med den udbetalte løn ved 40.000 kr. om måneden."
        head = '<tr><th class="n">#</th><th>Kommune</th><th class="n">Kommuneskat</th><th class="n">Kirkeskat</th><th class="n">Udbetalt ved 40.000 kr.</th></tr>'
    else:
        title = "Salary after tax in all 98 Danish municipalities 2027"; desc = "Municipal tax, church tax and take-home pay at DKK 40,000 a month in all 98 Danish municipalities in 2027 – from lowest to highest tax."
        lead = f"Municipal tax ranges from {pct(order[0]['kommune' + Y], lang)} in {order[0]['name']} to {pct(order[-1]['kommune' + Y], lang)} in {order[-1]['name']}. Here are all 98 municipalities – with take-home pay at DKK 40,000 a month."
        head = '<tr><th class="n">#</th><th>Municipality</th><th class="n">Municipal tax</th><th class="n">Church tax</th><th class="n">Take-home at DKK 40,000</th></tr>'
    body = f"""<div class="wrap"><article class="article"><p class="crumb"><a href="{home}">Nyfjord</a> › <a href="{r}{url(p_calcs(lang))}">{T[lang]['calcs']}</a></p>
<h1>{e(title)}</h1><p class="lead">{lead}</p>
{changes_html(lang, r)}
<table>{head}{rows}</table>
<p class="note">{"Udbetalt pr. måned med 4 % egen pension og ATP, uden kirkeskat. Satser: Danmarks Statistik (PSKAT) og Skatteministeriet." if da else "Take-home per month with a 4 % own pension and ATP, without church tax. Rates: Statistics Denmark (PSKAT) and the Ministry of Taxation."}</p>
</article></div>"""
    return path, shell(path, title + " | Nyfjord", desc, body)

def amount_page(a, lang):
    path = p_amount(a, lang); r = "../" * path.count("/"); da = lang == "da"; home = r + url(p_home(lang))
    avg = salary.calc(a * 12, Y, AVG); net = avg["net"] / 12
    byname = {k["name"]: k for k in KOMMUNER}
    order = sorted(KOMMUNER, key=lambda k: (k["kommune" + Y], k["name"]))  # same order as the overview page
    lo, hi = order[0], order[-1]
    sel = [byname[n] for n in BIG] + [x for x in (lo, hi) if x["name"] not in BIG]
    rows = "".join(f'<tr><td><a href="{r}{url(p_muni(k, lang))}">{k["name"]}</a></td><td class="n">{pct(k["kommune" + Y], lang)}</td><td class="n">{kr(salary.monthly_net(a, k), lang)}</td></tr>' for k in sel)
    parts = [("AM-bidrag" if da else "Labour market contribution", avg["am"]), ("Bundskat" if da else "Bottom tax", avg["bund"]), ("Kommuneskat" if da else "Municipal tax", avg["kom"]),
             ("Mellemskat" if da else "Middle tax", avg["mellem"]), ("Topskat" if da else "Top tax", avg["top"]), ("Pension (4 %)", avg["pension"]), ("ATP", avg["atp"])]
    prow = "".join(f'<tr><td>{n_}</td><td class="n">{kr(v / 12, lang)}</td></tr>' for n_, v in parts if v > 0)
    i = AMOUNTS.index(a); near = [x for x in AMOUNTS[max(0, i - 2): i + 3] if x != a]
    near_links = " · ".join(f'<a href="{r}{url(p_amount(x, lang))}">{kr(x, lang)}</a>' for x in near)
    if da:
        title = f"{kr(a, lang)} efter skat 2027"
        desc = f"Hvad er {kr(a, lang)} om måneden efter skat i 2027? Ca. {kr(net, lang)} udbetalt i en gennemsnitlig kommune – se tallet i din kommune."
        lead = f"Med en månedsløn på <b>{kr(a, lang)}</b> før skat får du ca. <b>{kr(net, lang)}</b> udbetalt om måneden i 2027 i en gennemsnitlig kommune (4 % egen pension og ATP, uden kirkeskat)."
        h_k, h_p = "Udbetalt i forskellige kommuner", "Hvor pengene går hen (gennemsnitlig kommune)"
        head = '<tr><th>Kommune</th><th class="n">Kommuneskat</th><th class="n">Udbetalt</th></tr>'
        cta = ("Beregn med din egen kommune", "Læg din pension, kirkeskat og fradrag ind.", "Beregn løn")
        more = f"<h2>Andre lønninger</h2><p>{near_links}</p>"
        faq = [(f"Hvad er {kr(a, lang)} efter skat?", f"Ca. {kr(net, lang)} om måneden i 2027 i en gennemsnitlig kommune med 4 % egen pension og ATP."),
               ("Betyder kommunen noget?", f"Ja. I {lo['name']} får du ca. {kr(salary.monthly_net(a, lo), lang)}, i {hi['name']} ca. {kr(salary.monthly_net(a, hi), lang)} om måneden.")]
    else:
        title = f"DKK {a:,} after tax in Denmark 2027"
        desc = f"What is DKK {a:,} a month after tax in Denmark in 2027? About {kr(net, lang)} take-home in an average municipality – see your own municipality."
        lead = f"On a monthly salary of <b>{kr(a, lang)}</b> before tax you take home about <b>{kr(net, lang)}</b> a month in 2027 in an average Danish municipality (4 % own pension and ATP, without church tax)."
        h_k, h_p = "Take-home in different municipalities", "Where the money goes (average municipality)"
        head = '<tr><th>Municipality</th><th class="n">Municipal tax</th><th class="n">Take-home</th></tr>'
        cta = ("Calculate with your own municipality", "Add your pension, church tax and deductions.", "Calculate")
        more = f"<h2>Other salaries</h2><p>{near_links}</p>"
        faq = [(f"What is DKK {a:,} after tax in Denmark?", f"About {kr(net, lang)} a month in 2027 in an average municipality with a 4 % own pension and ATP."),
               ("Does the municipality matter?", f"Yes. In {lo['name']} you take home about {kr(salary.monthly_net(a, lo), lang)}, in {hi['name']} about {kr(salary.monthly_net(a, hi), lang)} a month.")]
    body = f"""<div class="wrap"><article class="article"><p class="crumb"><a href="{home}">Nyfjord</a> › <a href="{r}{url(p_calcs(lang))}">{T[lang]['calcs']}</a></p>
<h1>{e(title)}</h1><p class="lead">{lead}</p>
<h2>{h_k}</h2><table>{head}{rows}</table>
<div class="callout"><img src="{r}assets/icons/nettoloen.webp" alt="" width="56" height="56"><div><b>{cta[0]}</b><p>{cta[1]}</p></div><a class="btn primary" href="{calc_link(lang, r, gross=a)}">{cta[2]}</a></div>
<h2>{h_p}</h2><table>{prow}<tr><td><b>{"Udbetalt" if da else "Take-home"}</b></td><td class="n"><b>{kr(net, lang)}</b></td></tr></table>
{more}
<h2>{T[lang]['faq']}</h2>{faq_html(faq)}
<p class="note">{"Gennemsnitlig kommune = gennemsnittet af de 98 kommuners skatteprocenter. Vejledende – ikke skatterådgivning." if da else "Average municipality = the average of the 98 municipalities' tax rates. A guide – not tax advice."}</p>
</article></div>"""
    return path, shell(path, title + " | Nyfjord", desc, body, jsonld=[faq_ld(faq)])


def expat_page(lang):
    path = p_expat(lang); r = "../" * path.count("/"); da = lang == "da"; home = r + url(p_home(lang))
    def g(k): return f'{r}{url(p_guide(k, lang))}'
    calc = {t[3]: r + t[0] for t in TOOLS[lang]}
    if da:
        title = "Ny i Danmark: løn, skat, ferie, SU og barsel 2027"
        desc = "Det vigtigste om penge, når man flytter til Danmark: løn efter skat, kommuneskat, feriepenge, SU og barsel – med 2027-tallene og gratis beregnere."
        lead = "Skal du arbejde, studere eller have børn i Danmark? Her er det vigtigste om penge – med de officielle tal for 2027 og en gratis beregner til hvert emne."
        items = [("salary", "Løn efter skat", f'Alle betaler 8 % AM-bidrag, bundskat og kommuneskat (23,39–26,3 % i 2027). De første 55.700 kr. om året er skattefrie (personfradrag). <a href="{calc["Løn efter skat"]}">Beregn din løn</a> · <a href="{r}{url(p_munis(lang))}">alle 98 kommuner</a> · <a href="{g("loen")}">guide</a>'),
                 ("holiday", "Ferie og feriepenge", f'Du optjener 25 feriedage om året. Med løn under ferie får du 1 % ferietillæg; ellers 12,5 % i feriepenge. <a href="{calc["Feriepenge"]}">Beregn ferie</a> · <a href="{g("ferie")}">guide</a>'),
                 ("su", "Studerende og SU", f'SU for udeboende er 7.608 kr. om måneden i 2027, og du må tjene 21.351 kr. om måneden ved siden af. <a href="{calc["SU-fribeløb"]}">Beregn fribeløb</a> · <a href="{g("su_rates")}">SU-satser</a>'),
                 ("baby", "Barsel", f'Hver forælder har 24 ugers barsel efter fødslen, heraf 11 øremærkede, med op til 5.195 kr. om ugen. <a href="{calc["Barselsberegner"]}">Planlæg barsel</a> · <a href="{g("barsel")}">guide</a>')]
        h = "Det vigtigste"
    else:
        title = "Moving to Denmark: salary, tax, holiday pay, SU and parental leave 2027"
        desc = "The money basics when you move to Denmark: salary after tax, municipal tax, holiday pay, the SU student grant and parental leave – with the 2027 figures and free calculators."
        lead = "Coming to Denmark to work, study or start a family? Here are the money basics – with the official 2027 figures and a free calculator for each topic, in English."
        items = [("salary", "Salary after tax", f'Everyone pays the 8 % labour market contribution, bottom tax and municipal tax (23.39–26.3 % in 2027). The first DKK 55,700 a year is tax-free (personal allowance). <a href="{calc["Salary after tax"]}">Calculate your pay</a> · <a href="{r}{url(p_munis(lang))}">all 98 municipalities</a> · <a href="{g("loen")}">guide</a>'),
                 ("holiday", "Holidays and holiday pay", f'You earn 25 holiday days a year. With paid holiday you get a 1 % supplement; otherwise 12.5 % holiday pay. <a href="{calc["Holiday pay"]}">Calculate</a> · <a href="{g("ferie")}">guide</a>'),
                 ("su", "Students and SU", f'The SU student grant is DKK 7,608 a month living away from home in 2027, and you can earn DKK 21,351 a month on the side. <a href="{calc["SU income limit"]}">Calculate</a> · <a href="{g("su_rates")}">SU rates</a>'),
                 ("baby", "Parental leave", f'Each parent has 24 weeks of leave after the birth, 11 of them earmarked, with up to DKK 5,195 a week. <a href="{calc["Parental leave"]}">Plan your leave</a> · <a href="{g("barsel")}">guide</a>')]
        h = "The essentials"
    cards = "".join(f'<div class="value"><div class="ic">{ic(i)}</div><h3>{n}</h3><p>{t}</p></div>' for i, n, t in items)
    body = f"""<div class="wrap"><p class="crumb"><a href="{home}">Nyfjord</a> › {T[lang]['guides']}</p></div>
<div class="phero"><div class="wrap" style="max-width:820px"><h1>{e(title)}</h1><p class="lead">{lead}</p></div></div>
<section style="padding-top:10px"><div class="wrap">
  <div class="head"><h2>{h}</h2></div>
  <div class="fgrid" style="grid-template-columns:repeat(2,1fr)">{cards}</div>
</div></section>
<section class="alt"><div class="wrap">
  <div class="head"><div class="kicker">{T[lang]['guides']}</div><h2>{"Alle guider" if da else "All guides"}</h2></div>
  <div class="guides">{guide_cards(lang, r)}</div>
</div></section>"""
    return path, shell(path, title + " | Nyfjord", desc, body)

# --- Packing lists ---
PACKING = json.load(open(os.path.join(ROOT, "scripts/packing.json"), encoding="utf-8"))

def crumbs_ld(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + url(p)} for i, (n, p) in enumerate(items)]}

def pack_cards(lang, r, skip=None):
    u = PACK_UI[lang]
    return "".join(f'<a class="guide" href="{r}{url(p_pack(k, lang))}"><span class="ic {PACK[k]["grad"]}" style="font-size:22px">{PACK[k]["icon"]}</span>'
                   f'<b>{e(PACK[k][lang]["title"])}</b><span>{sum(len(g[2]) for g in PACKING[k][lang])} {u["items"]} · {PACKING[k]["nights"]} {u["nights"]}</span>'
                   f'<em>{T[lang]["more"]} →</em></a>' for k in PACK_ORDER if k != skip)

def partner_box(placement):
    """Marked partner links on the generated Danish pages, from affiliates.json (the hand-written pages use assets/site.js).
    Web-only placements end in .web or .web.da: Partner-ads doesn't say whether links in apps are allowed."""
    links = json.load(open(os.path.join(ROOT, "affiliates.json"), encoding="utf-8"))["links"].get(placement) or []
    if not links: return ""
    return ('<h2>Partnere <small style="font-size:14px;font-weight:600;color:var(--muted)">Reklame</small></h2><div class="guides">' + "".join(
        f'<a class="guide" href="{e(l["url"])}" rel="sponsored noopener" target="_blank"><b>{e(l["name"])}</b><span>{e(l["note"])}</span></a>' for l in links)
        + '</div><p style="font-size:14px;color:var(--muted)">Vi får provision, hvis du køber. Butikken og partnernetværket sætter cookies, når du trykker.</p>')

def packing_page(k, lang):
    x = PACK[k][lang]; u = PACK_UI[lang]; d = PACKING[k]; path = p_pack(k, lang); r = "../" * path.count("/")
    home = r + url(p_home(site_lang(lang))); groups = d[lang]; n = sum(len(g[2]) for g in groups)
    trip = {"flying": k in ("city", "beach", "ski", "business"), "rain": k in ("hiking", "camping", "festival")}
    facts = [f'{d["nights"]} {u["nights"]}', u["weather"][d["weather"]], u["flying"] if trip["flying"] else u["driving"]] + ([u["rain"]] if trip["rain"] else [])
    chips = "".join(f'<span class="pl-chip">{e(f)}</span>' for f in facts)
    lists = "".join(
        f'<fieldset class="pl-group"><legend>{emo} {e(cat)}</legend>' + "".join(
            f'<label class="pl-item"><input type="checkbox"><span>{e(name)}</span>{f"<b>×{q}</b>" if q > 1 else ""}</label>' for name, q in items) + "</fieldset>"
        for cat, emo, items in groups)
    tips = "".join(f'<div class="value"><h3>{e(h)}</h3><p>{e(t)}</p></div>' for h, t in x["tips"])
    tool = APPS["packed"]["web"].get(lang) or APPS["packed"]["web"]["en"]
    tool_note = "" if lang in APPS["packed"]["web"] else " " + u["tool_note"]
    body = f"""<div class="wrap"><article class="article pl">
<p class="crumb"><a href="{home}">Nyfjord</a> › <a href="{r}{url(p_packs(lang))}">{u['lists']}</a></p>
<h1>{PACK[k]['icon']} {e(x['h1'])}</h1>
<p class="lead">{e(x['lead'])}</p>
<div class="pl-bar"><div class="pl-chips">{chips}<span class="pl-chip strong"><span id="pl-count">0</span>/{n} {u['packed']}</span></div>
<div class="pl-actions"><button class="btn ghost" type="button" onclick="window.print()">{u['print']}</button><button class="btn ghost" type="button" id="pl-reset">{u['reset']}</button></div></div>
<div class="pl-progress"><span id="pl-bar"></span></div>
<div class="pl-list">{lists}</div>
<div class="callout"><img src="{r}assets/icons/packed.webp" alt="" width="56" height="56"><div><b>{u['make']}</b><p>{u['make_p']}{tool_note}</p></div><a class="btn primary" href="{r}{tool}">{u['open']}</a></div>
<h2>{u['tips']}</h2>
<div class="fgrid pl-tips">{tips}</div>
<h2>{T[lang]['faq']}</h2>
{faq_html(x['faq'])}
<div class="callout"><img src="{r}assets/icons/packed.webp" alt="" width="56" height="56"><div><b>{u['app']}</b><p>{u['app_p']}</p></div>{store_button(APPS["packed"], lang)}</div>
{partner_box("packed.web.da") if lang == "da" else ""}
<h2>{u['other']}</h2>
<div class="guides">{pack_cards(lang, r, skip=k)}</div>
{other_langs(path, lang, r)}
</article></div>
<script>
(function(){{
  var boxes=[].slice.call(document.querySelectorAll('.pl-item input')), key='nf-pack-{k}-{lang}', saved=[];
  try{{saved=JSON.parse(localStorage.getItem(key)||'[]')}}catch(e){{}}
  boxes.forEach(function(b,i){{b.checked=saved.indexOf(i)>=0}});
  function upd(){{var on=[];boxes.forEach(function(b,i){{if(b.checked)on.push(i)}});
    document.getElementById('pl-count').textContent=on.length;document.getElementById('pl-bar').style.width=(100*on.length/boxes.length)+'%';
    try{{localStorage.setItem(key,JSON.stringify(on))}}catch(e){{}}}}
  document.querySelector('.pl-list').addEventListener('change',upd);
  document.getElementById('pl-reset').addEventListener('click',function(){{boxes.forEach(function(b){{b.checked=false}});upd()}});
  upd();
}})();
</script>"""
    item_list = {"@context": "https://schema.org", "@type": "ItemList", "name": x["title"], "numberOfItems": n,
                 "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": nm} for i, nm in enumerate(nm for g in groups for nm, _ in g[2])]}
    art = {"@context": "https://schema.org", "@type": "Article", "headline": x["title"], "description": x["desc"], "inLanguage": lang,
           "dateModified": "2026-12-18", "author": {"@type": "Organization", "name": "Nyfjord", "url": SITE},
           "publisher": {"@type": "Organization", "name": "Nyfjord", "logo": {"@type": "ImageObject", "url": SITE + "assets/icon-512.png"}},
           "mainEntityOfPage": SITE + url(path)}
    crumbs = crumbs_ld([("Nyfjord", p_home(lang)), (u["lists"], p_packs(lang)), (x["title"], path)])
    year = " 2027" if k in ("ski", "festival") else ""
    title = (f"{x['title']}{year} – {n} {u['items']} | Nyfjord" if lang == "en" else f"{x['title']}{year} – {n} ting at huske | Nyfjord" if lang == "da"
             else f"{x['title']}{year} – {u['title_tail'].format(n=n)} | Nyfjord")
    return path, shell(path, title, x["desc"], body, jsonld=[art, item_list, faq_ld(x["faq"]), crumbs], image=f"assets/og/pack-{k}-{lang}.jpg")

def other_langs(path, lang, r):
    """Links to the same list in the other languages (helps visitors and search engines find each version)."""
    label = PACK_UI[lang].get("langs", "Denne liste på andre sprog" if lang == "da" else "This list in other languages")
    links = " · ".join(f'<a href="{r}{url(p)}" lang="{l}" hreflang="{HREFLANG.get(l, l)}">{LANG_NAME[l]}</a>' for l, p in ALTS[path].items() if l != lang)
    return f'<p class="pl-langs"><span>🌍 {label}:</span> {links}</p>'

def packing_hub(lang):
    u = PACK_UI[lang]; path = p_packs(lang); r = "../" * path.count("/"); home = r + url(p_home(site_lang(lang)))
    body = f"""<div class="wrap"><p class="crumb"><a href="{home}">Nyfjord</a> › {u['lists']}</p></div>
<section style="padding-top:30px"><div class="wrap">
  <div class="head"><div class="kicker">{u['lists']}</div><h1>{e(u['hub_h'])}</h1><p>{e(u['hub_lead'])}</p></div>
  <div class="guides">{pack_cards(lang, r)}</div>
  <div class="callout" style="max-width:760px;margin:34px auto 0"><img src="{r}assets/icons/packed.webp" alt="" width="56" height="56"><div><b>{u['make']}</b><p>{u['make_p']}{"" if lang in APPS["packed"]["web"] else " " + u["tool_note"]}</p></div><a class="btn primary" href="{r}{APPS['packed']['web'].get(lang) or APPS['packed']['web']['en']}">{u['open']}</a></div>
  <div style="max-width:760px;margin:22px auto 0">{other_langs(path, lang, r)}</div>
</div></section>"""
    lst = {"@context": "https://schema.org", "@type": "ItemList", "name": u["hub_title"], "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "url": SITE + url(p_pack(k, lang)), "name": PACK[k][lang]["title"]} for i, k in enumerate(PACK_ORDER)]}
    crumbs = crumbs_ld([("Nyfjord", p_home(lang)), (u["lists"], path)])
    return path, shell(path, u["hub_title"] + " | Nyfjord", u["hub_desc"], body, jsonld=[lst, crumbs], image=f"assets/og/pack-hub-{lang}.jpg")

# --- About ---
def about(lang):
    path = p_about(lang); r = "../" * path.count("/"); da = lang == "da"; home = r + url(p_home(lang)); t = T[lang]
    live = [k for k in ORDER if APPS[k]["live"]]
    apps = "".join(f'<a class="guide" href="{r}{url(p_app(k, lang))}"><img src="{r}assets/icons/{k}.webp" alt="" width="44" height="44" style="border-radius:11px">'
                   f'<b>{APPS[k]["name"]}</b><span>{e(TEXT[k][lang]["tag"])}</span><em>{t["more"]} →</em></a>' for k in ORDER)
    if da:
        title, h1 = "Om Nyfjord – små, ærlige apps fra Danmark", "Om Nyfjord"
        desc = "Nyfjord er et dansk app-studie, der laver små, fokuserede apps og gratis beregnere til hverdagens spørgsmål – uden konto og sporing."
        lead = "Vi laver små, fokuserede apps og gratis beregnere til de spørgsmål, alle har: Hvad får jeg udbetalt? Hvordan deler vi barslen? Hvad skal med i kufferten?"
        why = ("Hvorfor Nyfjord findes", "De officielle regler for løn, SU og barsel er gode – men svære at gennemskue. De fleste værktøjer på nettet er enten tunge, fulde af reklamer eller beder om en konto. Vi laver den ærlige version: hurtig, præcis og til at stole på.")
        facts_h = "Fakta om virksomheden"
        facts = [("Navn", "Nyfjord"), ("Virksomhedsform", "Enkeltmandsvirksomhed"), ("CVR", COMPANY["cvr"]), ("Grundlagt", "2026"), ("Hjemsted", "Danmark"),
                 ("Apps i App Store", str(len(live))), ("Sprog", "Dansk, engelsk, tysk, spansk, fransk, italiensk og portugisisk"), ("Kontakt", f'<a href="mailto:{COMPANY["email"]}">{COMPANY["email"]}</a>')]
        made, press_l = "Det har vi lavet", "Presse og partnere: logo, ikoner og fakta i vores pressekit →"
    else:
        title, h1 = "About Nyfjord – small, honest apps from Denmark", "About Nyfjord"
        desc = "Nyfjord is a Danish app studio making small, focused apps and free calculators for everyday questions – no account and no tracking."
        lead = "We make small, focused apps and free calculators for the questions everyone has: What will I actually be paid? How do we share parental leave? What should go in the suitcase?"
        why = ("Why Nyfjord exists", "The official rules for pay, student grants and parental leave are fair – but hard to see through. Most tools online are slow, full of ads or ask for an account. We build the honest version: fast, accurate and trustworthy.")
        facts_h = "Company facts"
        facts = [("Name", "Nyfjord"), ("Legal form", "Danish sole proprietorship (enkeltmandsvirksomhed)"), ("CVR (company number)", COMPANY["cvr"]), ("Founded", "2026"),
                 ("Based in", "Denmark"), ("Apps on the App Store", str(len(live))), ("Languages", "English, Danish, German, Spanish, French, Italian and Portuguese"),
                 ("Contact", f'<a href="mailto:{COMPANY["email"]}">{COMPANY["email"]}</a>')]
        made, press_l = "What we've made", "Press and partners: logo, icons and facts in our press kit →"
    rows = "".join(f"<tr><th>{k}</th><td>{v}</td></tr>" for k, v in facts)
    body = f"""<div class="wrap"><article class="article">
<p class="crumb"><a href="{home}">Nyfjord</a> › {h1}</p>
<h1>{h1}</h1>
<p class="lead">{lead}</p>
<h2>{why[0]}</h2><p>{why[1]}</p>
<h2>{"Det lover vi" if da else "What we promise"}</h2>
<p>{"Ingen konto og ingen sporing – dine data bliver på din telefon. Prøv før du køber: alle Pro-funktioner kan ses med dine egne tal først. Officielle tal fra offentlige danske kilder. Og en rigtig person svarer, når du skriver." if da else
   "No account and no tracking – your data stays on your phone. Try before you buy: every Pro feature can be previewed with your own numbers. Official figures from public Danish sources. And a real person answers when you write."}</p>
<h2>{made}</h2>
<div class="guides" style="grid-template-columns:repeat(auto-fill,minmax(220px,1fr))">{apps}</div>
<p style="margin-top:18px">{"Plus" if not da else "Plus"} <a href="{r}{url(p_calcs(lang))}">{"gratis beregnere" if da else "free calculators"}</a>, <a href="{r}{url(p_guides(lang))}">{"guider" if da else "guides"}</a> {"og" if da else "and"} <a href="{r}{url(p_packs(lang))}">{PACK_UI[lang]["lists"].lower()}</a>.</p>
<h2>{facts_h}</h2>
<table class="facts">{rows}</table>
<p style="margin-top:22px"><a href="{r}{url(p_press(lang))}">{press_l}</a></p>
</article></div>"""
    org = {"@context": "https://schema.org", "@type": "Organization", "@id": SITE + "#org", "name": "Nyfjord", "url": SITE, "logo": SITE + "assets/icon-512.png",
           "email": COMPANY["email"], "foundingDate": "2026", "vatID": "DK" + COMPANY["cvr"], "taxID": COMPANY["cvr"],
           "address": {"@type": "PostalAddress", "addressCountry": "DK"},
           "sameAs": [APPS[k]["store"] for k in live]}
    page = {"@context": "https://schema.org", "@type": "AboutPage", "name": h1, "url": SITE + url(path), "inLanguage": lang, "about": {"@id": SITE + "#org"}}
    return path, shell(path, title, desc, body, jsonld=[page, org, crumbs_ld([("Nyfjord", p_home(lang)), (h1, path)])])

# --- Hand-written calculators: add whatever the generated pages have and they lack (share image, card, hreflang) ---
CALC_OG = {"nettoloen": "app-nettoloen", "salary-after-tax": "app-nettoloen", "fribeloeb": "app-fribeloeb", "su-income-limit": "app-fribeloeb",
           "barsel": "app-barsel", "parental-leave": "app-barsel", "feriepenge": "guide-ferie", "holiday-pay": "guide-ferie", "packed": "pack-hub"}
def patch_calculator(path):
    full = os.path.join(ROOT, path)
    if not os.path.exists(full): return False
    s = open(full, encoding="utf-8").read()
    s = re.sub(r"<!--nf-meta-->.*?<!--/nf-meta-->", "", s, flags=re.S)
    s = re.sub(r"<!--nf-top-->.*?<!--/nf-top-->", "", s, flags=re.S)
    lang = LANG_OF[path]; key = next((k for k in CALC_OG if f"/{k}/" in "/" + path or path.startswith(k + "/")), None)
    add = []
    if 'property="og:image"' not in s and key:
        add.append(f'<meta property="og:image" content="{SITE}assets/og/{CALC_OG[key]}-{lang}.jpg"><meta property="og:site_name" content="Nyfjord">')
    if "twitter:card" not in s: add.append('<meta name="twitter:card" content="summary_large_image">')
    if 'hreflang="' + ("da" if lang == "en" else "en") + '"' not in s:
        other = COUNTER[path]; en = path if lang == "en" else other
        add.append(f'<link rel="alternate" hreflang="{lang}" href="{SITE + url(path)}"><link rel="alternate" hreflang="{LANG_OF[other]}" href="{SITE + url(other)}">'
                   f'<link rel="alternate" hreflang="x-default" href="{SITE + url(en)}">')
    if "apple-itunes-app" not in s: add.append(app_banner(path))
    # Embed mode is switched on before the first paint, so the header and text never flash inside someone else's page.
    # It also turns browser storage off: on other people's sites we promise no cookies, and storage counts the same.
    add.append("<script>{const q=new URLSearchParams(location.search),h=document.documentElement,t=q.get('theme');if(q.has('embed')){h.classList.add('nf-embed');h.dataset.theme=t==='dark'||t==='auto'?t:'light';Storage.prototype.setItem=()=>{};Storage.prototype.getItem=()=>null}}</script>")
    # Header stylesheet in <head> and an empty header placeholder, so the page doesn't jump when site.js adds the header.
    add.append('<link rel="stylesheet" href="/assets/chrome.css">')
    s = s.replace("</head>", "<!--nf-meta-->" + "".join(add) + "<!--/nf-meta--></head>", 1)
    s = re.sub(r"<body([^>]*)>", r'<body\1><!--nf-top--><header class="nf-top"></header><!--/nf-top-->', s, count=1)
    open(full, "w", encoding="utf-8").write(s)
    return True

# --- Sitemap (every page with its language twin; hand-written calculators included via PAIRS) ---
NO_CONTENT = {"9680ffe"}  # Smart App Banner on 314 pages, 25 Dec 2026
def last_changed():
    """Honest <lastmod>: today for a page that differs from the last commit, otherwise the date of the commit that last changed it.
    Google warns against dates that look fresh without a real change, so commits that only touch tags readers don't see are skipped:
    put [same-content] in the commit message (and in NO_CONTENT for older ones)."""
    git = lambda *a: subprocess.run(["git", "-C", ROOT, "-c", "core.quotepath=off", *a], capture_output=True, text=True, check=True).stdout
    dirty = {l[3:] for l in git("status", "--porcelain", "-uall").splitlines()}
    dates, day = {}, None
    for line in git("log", "--format=@%cs %h %s", "--name-only").splitlines():
        if line.startswith("@"): day = None if "[same-content]" in line or line.split()[1] in NO_CONTENT else line[1:11]
        elif line and day: dates.setdefault(line, day)
    now = datetime.date.today().isoformat()
    return lambda p: now if p in dirty else dates.get(p, now)

def sitemap(paths):
    changed = last_changed()
    rows = []
    for p in sorted(set(paths)):
        if p not in COUNTER or p in HIDDEN: continue
        group = ALTS.get(p) or {LANG_OF[q]: q for q in (p, COUNTER[p])}
        alts = "".join(f'<xhtml:link rel="alternate" hreflang="{HREFLANG.get(l, l)}" href="{SITE + url(q)}"/>' for l, q in group.items())
        alts += f'<xhtml:link rel="alternate" hreflang="x-default" href="{SITE + url(group["en"])}"/>'
        if HIDDEN & set(group.values()): alts = ""
        rows.append(f"<url><loc>{SITE + url(p)}</loc><lastmod>{changed(p)}</lastmod>{alts}</url>")
    extra = []  # recipe-index/ is data for Steka and noindex, so it stays out (2 Jan 2027)
    rows += [f"<url><loc>{SITE + x}</loc><lastmod>{changed(x + "index.html")}</lastmod></url>" for x in extra]
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
            + "\n".join(rows) + "\n</urlset>\n")

def write(path, text):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w", encoding="utf-8").write(text)

def main():
    # Pages from earlier layouts that no longer exist (built on this branch only, never live).
    for old in ["packed/app.html", "nettoloen/app.html", "guide/barsel-2027", "guide/loen-efter-skat-2027", "guide/su-fribeloeb-2027", "guide/feriepenge"]:
        full = os.path.join(ROOT, old)
        if os.path.isdir(full): shutil.rmtree(full)
        elif os.path.exists(full): os.remove(full)
    pages = [home(l) for l in LANGS] + [app_page(k, l) for k in ORDER for l in LANGS] + [guide_page(g, l) for g in GUIDES for l in LANGS]
    pages += [muni_page(k, l) for k in KOMMUNER for l in LANGS] + [munis_page(l) for l in LANGS] + [amount_page(a, l) for a in AMOUNTS for l in LANGS]
    pages += [packing_page(k, l) for k in PACK_ORDER for l in PACK_LANGS] + [packing_hub(l) for l in PACK_LANGS]
    pages += [about(l) for l in LANGS] + [expat_page(l) for l in LANGS] + [guide_index(l) for l in LANGS] + [calc_hub(l) for l in LANGS] + [embed_page(l) for l in LANGS] + [press(l) for l in LANGS] + [privacy(k, l) for k in ORDER for l in LANGS]
    for path, text in pages:
        write(path, text)
    for path, k in LEGACY.items():
        write(path, redirect(path, k))
    generated = {p for p, _ in pages}
    patched = [p for p in COUNTER if p not in generated and patch_calculator(p)]
    print(f"calculator pages given share/hreflang tags: {len(patched)}")
    # Privacy policies stay out of the sitemap (they're linked from the apps, not searched for).
    write("sitemap.xml", sitemap([p for p in COUNTER if "privacy" not in p]))
    # Hand the page pairs and per-language links to assets/site.js (used by the hand-written calculators).
    js_path = os.path.join(ROOT, "assets/site.js")
    js = open(js_path, encoding="utf-8").read()
    data = {"pairs": {url(a): url(b) for a, b in COUNTER.items()},
            "links": {l: {"home": url(p_home(l)), "guides": url(p_guides(l)), "calcs": url(p_calcs(l)), "press": url(p_press(l)),
                          "apps": [[APPS[k]["name"], url(p_app(k, l))] for k in ORDER],
                          "tools": [[p, g, i, n, d] for p, g, i, n, d in TOOLS[l]],
                          "guideLinks": [[GUIDE_META[g]["card"][l][0], url(p_guide(g, l))] for g in GUIDES]} for l in LANGS}}
    js = re.sub(r"/\*SITE-DATA\*/.*?/\*END\*/", "/*SITE-DATA*/" + json.dumps(data, ensure_ascii=False) + "/*END*/", js, flags=re.S)
    open(js_path, "w", encoding="utf-8").write(js)
    print(f"built {len(pages)} pages + {len(LEGACY)} redirects")

if __name__ == "__main__":
    main()
