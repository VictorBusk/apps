"""Builds the Nyfjord pages from one set of building blocks, so English and Danish never drift apart:
the homepage (index.html, da/index.html), one page per app, the Danish guides (guide/) and the press page (press/).
The calculators, privacy pages and beregnere/ are hand-written and get their header/footer from assets/site.js.
Company details (CVR, email) live in COMPANY below – change them there and rebuild.
Usage: python3 scripts/build.py"""
import html, json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://nyfjord.com/"
COMPANY = {"email": "contact.nyfjord@gmail.com", "cvr": None}  # set "cvr": "12345678" when it arrives
YEAR = 2026
e = html.escape

# --- Icons (one sprite, used with <svg class="i"><use href="#name"/></svg>) ---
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

# --- Apps ---
APPS = {
    "packed": dict(name="Packed", lang="en", page="packed/app.html", grad="g-packed", store="https://apps.apple.com/app/id6843771725", live=True,
        tag="Smart packing lists", web=("packed/", "Try the free web version"), privacy="packed/privacy.html",
        lead="Tell Packed where you're going, for how long and what the weather is like – and get a complete packing list in seconds. Tick things off as you pack and get a reminder the evening before you leave.",
        shots=["packed-1home", "packed-2detail", "packed-3new", "packed-4dark"], category="TravelApplication",
        langs="7 languages", price_free="0 kr. – forever", price_pro="Packed Pro · 39 kr. once",
        features=[("list", "Lists that fit the trip", "City, beach, ski, hiking, camping, festival or work – with nights, weather and kids taken into account."),
                  ("check", "Tick off as you pack", "Packed items sink to the bottom, so you always see what's left."),
                  ("bell", "Evening-before reminder", "A gentle nudge the night before you leave, plus a before-you-go checklist."),
                  ("widget", "Widgets", "Your next trip and what's still to pack on the Home Screen and Lock Screen."),
                  ("book", "Your own templates", "Save a list you love and reuse it for the next trip."),
                  ("globe", "7 languages", "English, Danish, German, Spanish, French, Portuguese and Italian.")],
        free=["Unlimited lists", "Six ready-made lists", "Two smart lists, tailored to your trip", "Reminders and widgets"],
        pro=["Unlimited smart lists", "Save your own templates", "Family Sharing"],
        faq=[("How do I restore Pro on a new phone?", "Open Settings (the gear icon) → Unlock Packed Pro → Restore purchase."),
             ("Where are my lists stored?", "Only on your phone. Packed has no account and no server."),
             ("Is there an Android version?", "Yes – it's in testing and coming to Google Play.")]),
    "trippilot": dict(name="TripPilot", lang="en", page="trippilot/index.html", grad="g-trip", store=None, live=False,
        tag="Travel planner", web=None, privacy="trippilot/privacy.html",
        lead="Your whole trip in one place: the route and day plan on a map, every booking with its deadline, shared costs and the packing list – and your photos afterwards.",
        shots=["trippilot-1trips", "trippilot-2plan", "trippilot-3book", "trippilot-4map", "trippilot-5money", "trippilot-6pack"], category="TravelApplication",
        langs="7 languages", price_free="0 kr. – forever", price_pro="Pro · 149 kr./year (1 week free) or 349 kr. once",
        features=[("map", "Route and day plan", "Stops on a map with a day-by-day plan and the weather for your dates."),
                  ("calendar", "Bookings with deadlines", "Flights, stays, trains and activities – with \"book by\" dates so nothing sells out."),
                  ("users", "Shared costs", "Expenses in any currency, receipt scanning and who owes whom."),
                  ("pack", "Packing and checklists", "A packing list and to-dos for every trip."),
                  ("photo", "Photos by day", "Your camera roll by day and place, with a shareable recap."),
                  ("spark", "Free AI ideas", "Ideas, packing lists and itineraries with Apple Intelligence on your iPhone – no key, no cost.")],
        free=["Two trips", "Route, day plan and map", "Bookings and deadlines", "Packing and checklists"],
        pro=["Unlimited trips", "Money & split costs", "Photos and recap", "AI ideas and itineraries"],
        faq=[("Where is my data?", "Only on your iPhone. Use Profile → Settings → Back up to save a copy to iCloud Drive or Files."),
             ("How do I restore Pro on a new phone?", "Profile → Get TripPilot Pro → Restore purchases."),
             ("How do I cancel the yearly plan?", "iPhone Settings → your name → Subscriptions → TripPilot."),
             ("Do I need an AI subscription?", "No. The AI features use free Apple Intelligence on your iPhone where available. Optionally you can add your own Claude API key, paid directly to Anthropic.")]),
    "nettoloen": dict(name="Nettoløn", lang="da", page="nettoloen/app.html", grad="g-netto", store=None, live=False,
        tag="Løn efter skat", web=("nettoloen/", "Prøv den gratis beregner"), privacy="nettoloen/privacy.html",
        lead="Se hvad du reelt får udbetalt – med din egen kommunes skat og reglerne for 2026 og 2027. Og se hvad en lønstigning, aktier eller din aktiesparekonto betyder efter skat.",
        shots=["nettoloen-da-1salary", "nettoloen-da-2shares", "nettoloen-da-3compare"], category="FinanceApplication",
        langs="Dansk og engelsk", price_free="0 kr. – for altid", price_pro="Nettoløn Pro · 29 kr. én gang",
        features=[("salary", "Løn efter skat", "Udbetalt løn og hvor hver krone går hen – AM-bidrag, bundskat, kommuneskat og mellemskat."),
                  ("compare", "Alle 98 kommuner", "Sammenlign din udbetaling i alle kommuner med det samme."),
                  ("chart", "Aktier og ASK", "Skat af aktieindkomst og lagerbeskatning på aktiesparekontoen."),
                  ("arrow", "Lønforhandling", "Find den bruttoløn, der giver præcis det beløb, du vil have udbetalt."),
                  ("calendar", "2026 og 2027", "De nye regler med mellemskat – og 2027-satserne, så snart de kendes."),
                  ("ruler", "Officielle satser", "Fra Skatteministeriet og Danmarks Statistik, opdateret automatisk.")],
        free=["Løn efter skat med din kommune", "2026 og 2027", "Forhåndsvisning af alle Pro-funktioner"],
        pro=["Aktieskat og aktiesparekonto", "Sammenlign alle 98 kommuner", "Præcis lønforhandling", "Familiedeling"],
        faq=[("Hvordan gendanner jeg Pro på en ny telefon?", "Åbn Indstillinger i appen → Nettoløn Pro → Gendan køb."),
             ("Er det skatterådgivning?", "Nej. Nettoløn er en vejledende beregning. Din forskudsopgørelse på skat.dk viser dine egne tal."),
             ("Findes der en Android-version?", "Ja – den er i test og kommer snart på Google Play.")]),
    "barsel": dict(name="Barselsplan", lang="da", page="barsel/info.html", grad="g-barsel", store=None, live=False,
        tag="Planlæg jeres barsel", web=("barsel/", "Prøv den gratis beregner"), privacy="barsel/privacy.html",
        lead="Se hvem der holder hvilke uger, hvornår I skal give arbejdet besked og søge barselsdagpenge – og hvad barslen koster jer efter skat, måned for måned.",
        shots=["barsel-da-1plan", "barsel-da-2split", "barsel-da-3dates", "barsel-da-4money"], category="LifestyleApplication",
        langs="Dansk og engelsk", price_free="0 kr. – for altid", price_pro="Barselsplan Pro · 39 kr. én gang",
        features=[("users", "Begge forældre på én tidslinje", "De 4 uger før termin og 2 × 24 uger efter – med de øremærkede uger styr på."),
                  ("arrow", "Flyt uger mellem jer", "Appen holder øje med de 11 uger, der er jeres egne."),
                  ("bell", "Advarsler", "Hvis øremærkede uger går tabt, eller der opstår et hul uden pasning."),
                  ("calendar", "Alle frister", "Besked til arbejdsgiveren, ansøgning om barselsdagpenge og 1-årsdagen."),
                  ("chart", "Hvad barslen koster", "Husstandens indkomst efter skat måned for måned (Pro)."),
                  ("share", "I kalenderen", "Hele planen i kalenderen og et overblik til arbejdsgiveren (Pro).")],
        free=["Hele planen og tidslinjen", "Flyt uger mellem jer", "Alle vigtige datoer og advarsler", "Soloforælder med 22 ekstra uger"],
        pro=["Hvad barslen koster, måned for måned", "Gem uger til senere", "Planen i kalenderen", "Familiedeling – ét køb til jer begge"],
        faq=[("Hvordan gendanner jeg Pro på en ny telefon?", "Åbn Indstillinger i appen → Lås Barselsplan Pro op → Gendan køb."),
             ("Hvilke regler bruger appen?", "borger.dk's regler for lønmodtagere med børn født fra 2. august 2022. Selvstændige, ledige, studerende, adoption og flerfødsler har andre regler."),
             ("Er det Udbetaling Danmarks afgørelse?", "Nej. Barselsplan er vejledende – Udbetaling Danmark afgør jeres orlov og dagpenge.")]),
    "fribeloeb": dict(name="Fribeløb", lang="da", page="fribeloeb/info.html", grad="g-fri", store=None, live=False,
        tag="Hvor meget må du tjene på SU?", web=("fribeloeb/", "Prøv den gratis beregner"), privacy="fribeloeb/privacy.html",
        lead="Se dit årsfribeløb for 2026 og 2027, hvor meget du stadig må tjene – og et skøn over tilbagebetaling, hvis du tjener for meget.",
        shots=["fribeloeb-1quick", "fribeloeb-da-2months", "fribeloeb-da-3locked", "fribeloeb-da-4over"], category="EducationalApplication",
        langs="Dansk", price_free="0 kr. – for altid", price_pro="Fribeløb Pro · 19 kr. én gang",
        features=[("su", "Dit fribeløb", "Årsfribeløbet ud fra SU's officielle satser – også med børn."),
                  ("chart", "Hvor meget du må tjene", "Hvad der er tilbage, før du skal betale SU tilbage."),
                  ("calendar", "Måned for måned", "Planlæg sommerjob, eksamen og fravalg af SU (Pro)."),
                  ("bell", "Påmindelse", "Besked før fristen for at fravælge SU (Pro)."),
                  ("ruler", "Officielle satser", "Fra su.dk – opdateret automatisk."),
                  ("lock", "Ingen konto", "Dine tal bliver på din telefon.")],
        free=["Dit fribeløb og hvad du må tjene", "2026 og 2027", "Skøn over tilbagebetaling"],
        pro=["Planlæg måned for måned", "Simulér fravalg af SU", "Påmindelse før fristen", "Familiedeling"],
        faq=[("Hvordan gendanner jeg Pro på en ny telefon?", "Åbn Indstillinger i appen → Fribeløb Pro → Gendan køb."),
             ("Er det SU's egen beregning?", "Nej. Fribeløb er vejledende – SU's beregning efter året er afgørende."),
             ("Findes der en Android-version?", "Ja – den er i test og kommer snart på Google Play.")]),
}
ORDER = ["packed", "trippilot", "nettoloen", "barsel", "fribeloeb"]

TOOLS = [("nettoloen/", "g-netto", "salary", "Løn efter skat", "Nettoløn 2026 og 2027 med din kommune"),
         ("feriepenge/", "g-holiday", "holiday", "Feriepenge", "Feriedage, feriepenge og ferietillæg"),
         ("fribeloeb/", "g-fri", "su", "SU-fribeløb", "Hvad må du tjene ved siden af SU?"),
         ("barsel/", "g-barsel", "baby", "Barselsberegner", "Fordel barslen og se alle frister"),
         ("packed/pakkeliste.html", "g-packed", "pack", "Pakkeliste", "En komplet pakkeliste på sekunder")]

T = {  # interface text
    "en": dict(apps="Apps", guides="Guides", calcs="Calculators", how="How we work", contact="Contact", press="Press", privacy="Privacy",
               soon="Coming soon to the App Store", get="Get it on the App Store", tagline="Small, honest apps and free calculators from Denmark.",
               nocookies="No cookies. No tracking.", denmark="Denmark", skip="Skip to content", faq="FAQ", support="Support",
               free="Free", pro="Pro", popular="Pay once"),
    "da": dict(apps="Apps", guides="Guider", calcs="Beregnere", how="Sådan arbejder vi", contact="Kontakt", press="Presse", privacy="Privatliv",
               soon="Kommer snart i App Store", get="Hent i App Store", tagline="Små, ærlige apps og gratis beregnere fra Danmark.",
               nocookies="Ingen cookies. Ingen sporing.", denmark="Danmark", skip="Gå til indhold", faq="Spørgsmål og svar", support="Support",
               free="Gratis", pro="Pro", popular="Betal én gang"),
}

# --- Page shell ---
def shell(path, lang, title, desc, body, alt=None, jsonld=None, image="assets/og.jpg", home_anchor=""):
    r = "../" * path.count("/")
    t = T[lang]
    url = SITE + path.replace("index.html", "")
    alt = alt or {}
    hreflang = "".join(f'<link rel="alternate" hreflang="{l}" href="{SITE + p.replace("index.html", "")}">' for l, p in alt.items())
    if alt: hreflang += f'<link rel="alternate" hreflang="x-default" href="{SITE + alt.get("en", path).replace("index.html", "")}">'
    switch = ""
    if alt:
        switch = '<span class="lang">' + "".join(
            f'<a href="{r}{p.replace("index.html", "")}" class="{"on" if l == lang else ""}" lang="{l}">{l.upper()}</a>' for l, p in sorted(alt.items(), key=lambda x: x[0] != "en")) + "</span>"
    home = r + ("da/" if lang == "da" else "")
    ld = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in (jsonld or []))
    cvr = f' · CVR {COMPANY["cvr"]}' if COMPANY["cvr"] else ""
    apps_col = "".join(f'<a href="{r}{APPS[k]["page"].replace("index.html", "")}">{APPS[k]["name"]}</a>' for k in ORDER)
    tools_col = "".join(f'<a href="{r}{p}">{n}</a>' for p, _, _, n, _ in TOOLS)
    return f"""<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">{hreflang}
<link rel="icon" href="{r}assets/nyfjord-mark.svg" type="image/svg+xml"><link rel="icon" href="{r}assets/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="{r}assets/apple-touch-icon.png"><link rel="manifest" href="{r}manifest.webmanifest">
<meta name="theme-color" content="#f5f7fa" media="(prefers-color-scheme: light)"><meta name="theme-color" content="#070d15" media="(prefers-color-scheme: dark)">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}"><meta property="og:type" content="website">
<meta property="og:image" content="{SITE}{image}"><meta property="og:site_name" content="Nyfjord"><meta property="og:locale" content="{'da_DK' if lang == 'da' else 'en_GB'}"><meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="{r}assets/nyfjord.css">{ld}
</head><body>
<a class="skip" href="#main">{t['skip']}</a>
{SPRITE}
<header class="top"><div class="wrap nav">
  <a class="brand" href="{home}"><img src="{r}assets/nyfjord-mark.svg" alt="" width="30" height="30"><span><span class="ny">ny</span>fjord</span></a>
  <nav><a href="{home}#apps">{t['apps']}</a><a href="{r}guide/" class="hide">{t['guides']}</a><a href="{r}beregnere/" class="hide">{t['calcs']}</a>{switch}<a href="{home}#contact" class="pill">{t['contact']}</a></nav>
</div></header>
<main id="main">
{body}
</main>
<footer><div class="wrap">
  <div class="cols">
    <div><a class="brand" href="{home}" style="font-size:18px"><img src="{r}assets/nyfjord-mark.svg" alt="" width="26" height="26"><span><span class="ny">ny</span>fjord</span></a><p>{t['tagline']}</p></div>
    <div><h4>{t['apps']}</h4>{apps_col}</div>
    <div><h4>{t['calcs']}</h4>{tools_col}</div>
    <div><h4>{t['guides']}</h4><a href="{r}guide/barsel-2027/">Barsel 2027</a><a href="{r}guide/loen-efter-skat-2027/">Løn efter skat 2027</a><a href="{r}guide/su-fribeloeb-2027/">SU-fribeløb 2027</a><a href="{r}guide/feriepenge/">Feriepenge</a></div>
    <div><h4>Nyfjord</h4><a href="{home}#how">{t['how']}</a><a href="{r}press/">{t['press']}</a><a href="mailto:{COMPANY['email']}">{t['contact']}</a></div>
  </div>
  <div class="legal"><span class="footer-company">© {YEAR} Nyfjord · {t['denmark']}{cvr}</span><span>{t['nocookies']}</span></div>
</div></footer>
<script>
if (!matchMedia('(prefers-reduced-motion: reduce)').matches && 'IntersectionObserver' in window) {{
  const io = new IntersectionObserver(es => es.forEach(x => {{ if (x.isIntersecting) {{ x.target.classList.add('in'); io.unobserve(x.target); }} }}), {{ rootMargin: '0px 0px -8% 0px' }});
  document.querySelectorAll('.head, .show, .tool, .value, .faq, .contact, .stat, .guide, .plan, .fgrid .value').forEach(el => {{ el.classList.add('reveal'); io.observe(el); }});
}}
</script>
</body></html>
"""

def faq_html(items):
    return '<div class="faq">' + "".join(f"<details><summary>{e(q)}</summary><p>{a}</p></details>" for q, a in items) + "</div>"

def faq_ld(items):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": html.unescape(a.replace("<b>", "").replace("</b>", ""))}} for q, a in items]}

def store_button(a, lang, r):
    t = T[lang]
    if a["live"]: return f'<a class="store" href="{a["store"]}">{ic("phone")}{t["get"]}</a>'
    return f'<span class="store off">{ic("phone")}{t["soon"]}</span>'

def phone(src, r, alt="", lazy=True, cls=""):
    extra = ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    return f'<div class="phone {cls}"><img src="{r}assets/shots/{src}.webp" alt="{e(alt)}" width="560" height="1217"{extra}></div>'

# --- Homepage ---
HOME = {
    "en": dict(title="Nyfjord – small, useful apps from Denmark",
               desc="Nyfjord makes small, honest apps and free calculators: Danish salary after tax, SU, parental leave, packing lists and trip planning. No account, no tracking, pay once.",
               eyebrow="Packed is now on the App Store", h1="Small apps that <span>just help.</span>",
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
               eyebrow="Packed er nu i App Store", h1="Små apps, der <span>bare hjælper.</span>",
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
SHOW_DA = {  # Danish one-liners and feature bullets for the homepage showcase
    "packed": ("Smarte pakkelister · iPhone", "Fortæl hvor du skal hen, hvor længe og hvordan vejret er – og få en komplet pakkeliste på sekunder.",
               ["Lister til storby, strand, ski, vandring, festival eller arbejde", "Sæt flueben, mens du pakker – med påmindelse aftenen før", "Widget, egne skabeloner og 7 sprog"]),
    "trippilot": ("Rejseplanlægger · iPhone", "Hele rejsen ét sted – fra den første idé til billederne bagefter.",
                  ["Rute og dag-for-dag-plan på et kort med vejret", "Alle bookinger med \"book senest\"-frister", "Fælles udgifter i alle valutaer – og hvem skylder hvem"]),
    "nettoloen": ("Løn efter skat · iPhone", "Se hvad du reelt får udbetalt – med din kommunes skat og reglerne for 2026 og 2027.",
                  ["Udbetalt løn og hvor hver krone går hen", "Aktieskat og aktiesparekonto", "Sammenlign alle 98 kommuner og find lønstigningen"]),
    "barsel": ("Barsel · iPhone", "Planlæg barslen sammen: hvem tager hvilke uger, alle frister – og hvad det koster.",
               ["Begge forældre på én tidslinje med de øremærkede uger", "Alle frister: besked til arbejdet, barselsdagpenge, 1-årsdagen", "Husstandens indkomst efter skat, måned for måned"]),
    "fribeloeb": ("SU-fribeløb · iPhone", "For studerende: hvor meget du må tjene ved siden af SU, før du skal betale tilbage.",
                  ["Dit årsfribeløb fra de officielle SU-satser", "Planlæg måned for måned – også med fravalg af SU", "Påmindelse før fristen"]),
}
SHOW_EN = {
    "packed": ("Smart packing lists · iPhone", "Tell it where you're going, for how long and what the weather is like – and get a complete packing list in seconds.",
               ["Lists tailored to city, beach, ski, hiking, festival or work trips", "Tick off as you pack, with a reminder the evening before you leave", "Home Screen widget, your own templates, 7 languages"]),
    "trippilot": ("Travel planner · iPhone", "Your whole trip in one place – from the first idea to the photos afterwards.",
                  ["Route and day-by-day plan on a map, with weather", "Every booking with \"book by\" deadlines, so nothing sells out", "Shared costs in any currency and who owes whom"]),
    "nettoloen": ("Danish salary after tax · iPhone", "See what you'll actually be paid – with your own municipality's tax and the 2026 and 2027 rules.",
                  ["Take-home pay and where every krone goes", "Share tax and share savings account (ASK) tax", "Compare all 98 municipalities and find the raise you need"]),
    "barsel": ("Danish parental leave · iPhone", "Plan your leave together: who takes which weeks, every deadline – and what the leave will cost.",
               ["Both parents on one timeline, with the earmarked weeks handled", "All key dates: telling work, applying for benefit, the first birthday", "Household income after tax, month by month"]),
    "fribeloeb": ("SU income limit · iPhone", "For Danish students: how much more you can earn next to your SU before you have to pay any back.",
                  ["Your yearly limit from the official SU rates", "Plan month by month, including pausing SU", "A reminder before the deadline"]),
}
GUIDES = [("barsel-2027", "g-barsel", "baby", "Barsel 2027: sådan fungerer reglerne", "24 uger hver, 11 øremærkede, barselsdagpenge og frister – forklaret enkelt."),
          ("loen-efter-skat-2027", "g-netto", "salary", "Løn efter skat 2027", "Personfradrag, mellemskat og topskat – og hvad du får udbetalt."),
          ("su-fribeloeb-2027", "g-fri", "su", "SU-fribeløb 2027 forklaret", "Hvor meget du må tjene, og hvad der sker, hvis du tjener for meget."),
          ("feriepenge", "g-holiday", "holiday", "Feriepenge og ferietillæg", "Hvor mange feriedage du optjener, og hvornår ferien skal holdes.")]

def home(lang):
    h = HOME[lang]; t = T[lang]; r = "../" if lang == "da" else ""
    show = SHOW_DA if lang == "da" else SHOW_EN
    stats = "".join(f'<div class="stat"><b>{a}</b><span>{b}</span></div>' for a, b in h["stats"])
    rows = ""
    for k in ORDER:
        a = APPS[k]; tag, desc, feats = show[k]
        shot = {"packed": "packed-1home", "trippilot": "trippilot-1trips", "nettoloen": "nettoloen-1salary", "barsel": "barsel-1plan", "fribeloeb": "fribeloeb-1quick"}[k]
        if lang == "da" and k in ("nettoloen", "barsel"): shot = {"nettoloen": "nettoloen-da-1salary", "barsel": "barsel-da-1plan"}[k]
        if lang == "da" and k == "packed": shot = "packed-da-1home"
        lis = "".join(f"<li>{ic('check')}{e(f)}</li>" for f in feats)
        rows += f"""
  <div class="show">
    <div class="shot {a['grad']}">{phone(shot, r, a['name'])}</div>
    <div class="info">
      <div class="title"><img src="{r}assets/icons/{k}.webp" alt="" width="60" height="60" loading="lazy" decoding="async"><div><h3>{a['name']}</h3><div class="tag">{tag}</div></div></div>
      <p class="desc">{e(desc)}</p>
      <ul class="feat">{lis}</ul>
      <div class="badges">{store_button(a, lang, r)}<a class="soft" href="{r}{a['page'].replace('index.html', '')}">{h['more']} {ic('arrow', 16)}</a></div>
    </div>
  </div>"""
    tools = "".join(f'<a class="tool" href="{r}{p}"><span class="ic {g}">{ic(i)}</span><b>{n}</b><span>{d}</span><em>{h["go"]} {ic("arrow", 16)}</em></a>' for p, g, i, n, d in TOOLS)
    guides = "".join(f'<a class="guide" href="{r}guide/{s}/"><span class="ic {g}">{ic(i)}</span><b>{e(n)}</b><span>{e(d)}</span><em>Læs guiden →</em></a>' for s, g, i, n, d in GUIDES)
    values = "".join(f'<div class="value"><div class="ic">{ic(i)}</div><h3>{a}</h3><p>{b}</p></div>' for i, a, b in h["values"])
    s1, s2, s3 = h["shots"]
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
  <div class="head"><div class="kicker">{h['tools_k']}</div><h2>{h['tools_h']}</h2><p>{h['tools_p']}</p></div>
  <div class="tools">{tools}</div>
</div></section>
<section id="guides"><div class="wrap">
  <div class="head"><div class="kicker">{h['guides_k']}</div><h2>{h['guides_h']}</h2><p>{h['guides_p']}</p></div>
  <div class="guides">{guides}</div>
</div></section>
<section id="how" class="alt"><div class="wrap">
  <div class="head"><div class="kicker">{h['how_k']}</div><h2>{h['how_h']}</h2><p>{h['how_p']}</p></div>
  <div class="values">{values}</div>
</div></section>
<section id="faq"><div class="wrap">
  <div class="head"><div class="kicker">{t['faq'] if lang == 'en' else 'FAQ'}</div><h2>{h['faq_h']}</h2></div>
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
    path = "da/index.html" if lang == "da" else "index.html"
    return path, shell(path, lang, h["title"], h["desc"], body, alt={"en": "index.html", "da": "da/index.html"}, jsonld=[org, faq_ld(h["faq"])])

# --- App pages ---
def app_page(k):
    a = APPS[k]; lang = a["lang"]; t = T[lang]; path = a["page"]; r = "../" * path.count("/")
    gallery = "".join(phone(s, r, f"{a['name']} screenshot") for s in a["shots"])
    feats = "".join(f'<div class="value"><div class="ic">{ic(i)}</div><h3>{e(n)}</h3><p>{e(d)}</p></div>' for i, n, d in a["features"])
    free = "".join(f"<li>{ic('check')}{e(x)}</li>" for x in a["free"])
    pro = "".join(f"<li>{ic('check')}{e(x)}</li>" for x in a["pro"])
    web = f'<a class="btn ghost" href="{r}{a["web"][0]}">{a["web"][1]}</a>' if a["web"] else ""
    crumb_home = r + ("da/" if lang == "da" else "")
    da = lang == "da"
    faq = a["faq"] + [(("Hvordan får jeg hjælp?" if da else "How do I get help?"),
                       (f'Skriv til <a href="mailto:{COMPANY["email"]}">{COMPANY["email"]}</a> – vi svarer inden for et par dage. Se også <a href="{r}{a["privacy"]}">privatlivspolitikken</a>.' if da else
                        f'Email <a href="mailto:{COMPANY["email"]}">{COMPANY["email"]}</a> – we reply within a few days. See also the <a href="{r}{a["privacy"]}">privacy policy</a>.'))]
    body = f"""<div class="wrap"><p class="crumb"><a href="{crumb_home}">Nyfjord</a> › <a href="{crumb_home}#apps">Apps</a> › {a['name']}</p></div>
<div class="phero"><div class="wrap grid">
  <div>
    <img class="appicon" src="{r}assets/icons/{k}.png" alt="{a['name']} app icon" width="96" height="96">
    <h1>{a['name']}</h1>
    <p class="lead"><b>{e(a['tag'])}.</b> {e(a['lead'])}</p>
    <div class="cta">{store_button(a, lang, r)}{web}</div>
    <div class="meta"><span>{ic('phone', 16)}iPhone</span><span>{ic('globe', 16)}{a['langs']}</span><span>{ic('lock', 16)}{"Ingen konto · ingen sporing" if da else "No account · no tracking"}</span></div>
  </div>
  <div class="shot {a['grad']}" style="height:460px">{phone(a['shots'][0], r, a['name'], lazy=False)}</div>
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
    <div class="plan"><h3>{t['free']}</h3><p class="price">{a['price_free']}</p><ul class="feat">{free}</ul></div>
    <div class="plan pro"><span class="badge">{t['popular']}</span><h3>Pro</h3><p class="price">{e(a['price_pro'])}</p><ul class="feat">{pro}</ul></div>
  </div>
</div></section>
<section class="alt" id="support"><div class="wrap">
  <div class="head"><div class="kicker">{t['support']}</div><h2>{t['faq']}</h2></div>
  {faq_html(faq)}
</div></section>"""
    title = f"{a['name']} – {a['tag']} | Nyfjord"
    desc = f"{a['tag']}. {a['lead']}"[:300]
    app_ld = {"@context": "https://schema.org", "@type": "SoftwareApplication", "name": a["name"], "operatingSystem": "iOS",
              "applicationCategory": a["category"], "description": a["lead"], "url": SITE + path.replace("index.html", ""),
              "image": SITE + f"assets/icons/{k}.png", "inLanguage": "da" if da else "en",
              "offers": {"@type": "Offer", "price": "0", "priceCurrency": "DKK"}, "publisher": {"@type": "Organization", "name": "Nyfjord"}}
    if a["live"]: app_ld["downloadUrl"] = a["store"]
    return path, shell(path, lang, title, desc, body, jsonld=[app_ld, faq_ld(faq)], image="assets/og.jpg")

# --- Guides (Danish) ---
def callout(k, r, text):
    a = APPS[k]
    target = a["web"][0] if a["web"] else a["page"]
    return f'<div class="callout"><img src="{r}assets/icons/{k}.webp" alt="" width="56" height="56"><div><b>{text[0]}</b><p>{text[1]}</p></div><a class="btn primary" href="{r}{target}">{text[2]}</a></div>'

def guide_page(slug, title, desc, lead, content, faq, updated="12. december 2026"):
    path = f"guide/{slug}/index.html"; r = "../../"
    body = f"""<div class="wrap"><article class="article">
<p class="crumb"><a href="{r}da/">Nyfjord</a> › <a href="{r}guide/">Guider</a></p>
<h1>{e(title)}</h1>
<p class="lead">{lead}</p>
<p class="byline">Opdateret {updated} · Kilder: de officielle danske myndigheder</p>
{content.replace('{r}', r)}
<h2>Spørgsmål og svar</h2>
{faq_html(faq)}
<p class="note">Guiden er vejledende og ikke rådgivning. Myndighedernes egen afgørelse og beregning gælder altid. Fandt du en fejl? Skriv til <a href="mailto:{COMPANY['email']}">{COMPANY['email']}</a>.</p>
</article></div>"""
    art = {"@context": "https://schema.org", "@type": "Article", "headline": title, "description": desc, "inLanguage": "da",
           "dateModified": "2026-12-12", "author": {"@type": "Organization", "name": "Nyfjord"}, "publisher": {"@type": "Organization", "name": "Nyfjord", "logo": {"@type": "ImageObject", "url": SITE + "assets/icon-512.png"}},
           "mainEntityOfPage": SITE + path.replace("index.html", "")}
    return path, shell(path, "da", title + " | Nyfjord", desc, body, jsonld=[art, faq_ld(faq)])

def guides():
    out = []
    out.append(guide_page("barsel-2027", "Barsel 2027: sådan fungerer reglerne",
        "Barsel 2027 forklaret: 24 ugers barsel til hver forælder, 11 øremærkede uger, barselsdagpenge på op til 5.195 kr. om ugen og alle fristerne.",
        "Har I barn på vej i 2027? Her er reglerne for barsel forklaret enkelt – hvor mange uger I får, hvilke der er øremærkede, hvad barselsdagpenge giver, og hvornår arbejdet skal have besked.",
        """<h2>Hvor mange uger får I?</h2>
<p>For børn født fra 2. august 2022 har <b>hver forælder 24 ugers barsel</b> med barselsdagpenge efter fødslen. Mor har desuden <b>4 uger før termin</b>. I alt kan I altså være hjemme i op til 52 uger – og længere, hvis I gemmer uger eller aftaler mere med arbejdsgiveren.</p>
<table><tr><th></th><th class="n">Mor</th><th class="n">Far/medmor</th></tr>
<tr><td>Før termin</td><td class="n">4 uger</td><td class="n">–</td></tr>
<tr><td>Omkring fødslen</td><td class="n">2 uger</td><td class="n">2 uger</td></tr>
<tr><td>Øremærket (inden 1-årsdagen)</td><td class="n">9 uger</td><td class="n">9 uger</td></tr>
<tr><td>Kan overdrages til den anden</td><td class="n">op til 13 uger</td><td class="n">op til 13 uger</td></tr>
<tr><td><b>I alt efter fødslen</b></td><td class="n"><b>24 uger</b></td><td class="n"><b>24 uger</b></td></tr></table>
<h2>Hvad er øremærket barsel?</h2>
<p><b>11 af hver forælders uger kan ikke overdrages</b>: 2 uger omkring fødslen og 9 uger, der skal holdes, inden barnet fylder 1 år. Holder man dem ikke, går de tabt. Resten – op til 13 uger – kan I frit give til hinanden.</p>
<p>Mor skal desuden holde de første 2 uger efter fødslen. Far eller medmor holder typisk sine 2 uger inden for de første 10 uger.</p>
<h2>Hvor meget er barselsdagpenge i 2027?</h2>
<p>Barselsdagpenge er højst <b>5.195 kr. om ugen før skat</b> i 2027 (5.085 kr. i 2026). Du får det fulde beløb, hvis du arbejder 37 timer om ugen og tjener mere end ca. <b>22.512 kr. om måneden</b>. Tjener du mindre, får du et lavere beløb ud fra din timeløn.</p>
<p>Mange overenskomster giver <b>fuld løn</b> i en del af barslen – så betaler arbejdsgiveren løn i stedet for dagpenge. Se din kontrakt eller overenskomst.</p>
{callout}
<h2>Kan man gemme barsel til senere?</h2>
<p>Ja. Op til <b>5 uger kan gemmes</b> uden aftale med arbejdsgiveren og holdes samlet, indtil barnet fylder 9 år – fx til skolestart. Med en aftale kan I gemme flere.</p>
<h2>Hvornår skal arbejdsgiveren have besked?</h2>
<ul><li><b>Mor:</b> senest 3 måneder før termin – om terminen og orlov før fødslen.</li>
<li><b>Far/medmor:</b> senest 4 uger før termin – om orlov i de første 10 uger.</li>
<li><b>Begge:</b> senest 6 uger efter fødslen – om hvordan resten af orloven holdes.</li></ul>
<p>Barselsdagpenge søges på borger.dk (Min barsel) senest 8 uger efter, at lønnen stopper.</p>
<h2>Soloforælder?</h2>
<p>Soloforældre kan søge <b>22 ekstra uger</b>, inden barnet fylder 1 år.</p>""".replace("{callout}", callout("barsel", "{r}", ("Prøv barselsberegneren", "Fordel ugerne mellem jer og se alle jeres frister – gratis og uden login.", "Beregn barsel"))),
        [("Hvor mange ugers barsel får man i 2027?", "Hver forælder har 24 uger efter fødslen, og mor har desuden 4 uger før termin."),
         ("Hvor meget er barselsdagpenge i 2027?", "Højst 5.195 kr. om ugen før skat ved 37 timer om ugen og en månedsløn over ca. 22.512 kr."),
         ("Kan far overdrage barsel til mor?", "Ja, op til 13 uger. 11 uger er øremærket og kan ikke overdrages."),
         ("Hvad sker der med øremærkede uger, man ikke holder?", "De går tabt. De 9 øremærkede uger skal holdes, inden barnet fylder 1 år.")]))
    out.append(guide_page("loen-efter-skat-2027", "Løn efter skat 2027: sådan regnes det",
        "Løn efter skat 2027: AM-bidrag, personfradrag på 55.700 kr., bundskat, mellemskat og topskat – forklaret med eksempler.",
        "Hvad får du reelt udbetalt i 2027? Her er skatterne og fradragene, der afgør din løn efter skat – og hvordan du regner det ud for din egen kommune.",
        """<h2>Sådan regnes din løn efter skat</h2>
<ol><li><b>AM-bidrag på 8 %</b> trækkes af din løn (efter din egen pension og ATP).</li>
<li><b>Personfradraget</b> er skattefrit – <b>55.700 kr.</b> i 2027 (54.100 kr. i 2026).</li>
<li><b>Bundskat på 12,01 %</b> og <b>kommuneskat</b> (og evt. kirkeskat) betales af resten.</li>
<li><b>Beskæftigelsesfradraget</b> (12,75 %, højst 65.200 kr. i 2027) og jobfradraget sænker kommuneskatten.</li>
<li>Tjener du meget, kommer <b>mellemskat</b> og <b>topskat</b> oveni.</li></ol>
<h2>Satserne for 2026 og 2027</h2>
<table><tr><th></th><th class="n">2026</th><th class="n">2027</th></tr>
<tr><td>AM-bidrag</td><td class="n">8 %</td><td class="n">8 %</td></tr>
<tr><td>Personfradrag</td><td class="n">54.100 kr.</td><td class="n">55.700 kr.</td></tr>
<tr><td>Bundskat</td><td class="n">12,01 %</td><td class="n">12,01 %</td></tr>
<tr><td>Mellemskat (7,5 %) over</td><td class="n">641.200 kr.</td><td class="n">659.900 kr.</td></tr>
<tr><td>Topskat (7,5 %) over</td><td class="n">777.900 kr.</td><td class="n">800.500 kr.</td></tr>
<tr><td>Toptopskat (5 %) over</td><td class="n">2.592.700 kr.</td><td class="n">2.668.200 kr.</td></tr>
<tr><td>Beskæftigelsesfradrag, maks.</td><td class="n">63.300 kr.</td><td class="n">65.200 kr.</td></tr></table>
<p>Grænserne gælder den personlige indkomst efter AM-bidrag pr. år. 2027-satserne kan stadig ændres med finansloven.</p>
<h2>Hvad er mellemskat?</h2>
<p>Mellemskat er en ny skat fra 2026 på <b>7,5 %</b> af indkomsten over <b>659.900 kr.</b> i 2027. Topskatten på yderligere 7,5 % gælder over <b>800.500 kr.</b> I kommuner med høj skat nedsættes mellemskatten af skatteloftet på 44,57 %.</p>
<h2>Eksempel</h2>
<p>Med <b>40.000 kr. om måneden</b> før skat, 4 % egen pension og ATP i Københavns Kommune giver Nettoløn-beregneren ca. <b>25.661 kr. udbetalt om måneden</b> i 2027. Din kommune, kirkeskat og fradrag ændrer tallet – prøv selv nedenfor.</p>
{callout}
<h2>Hvorfor passer det ikke helt med lønsedlen?</h2>
<p>Lønsedlen bygger på din forskudsopgørelse med dine egne fradrag, fx befordring, renter og fagforening. En beregner viser niveauet – din forskudsopgørelse på skat.dk viser dine egne tal.</p>""".replace("{callout}", callout("nettoloen", "{r}", ("Beregn din løn efter skat", "Med din egen kommune, pension og fradrag – for 2026 og 2027.", "Beregn løn"))),
        [("Hvad er personfradraget i 2027?", "55.700 kr. (54.100 kr. i 2026)."),
         ("Hvornår betaler man mellemskat i 2027?", "Af indkomst efter AM-bidrag over 659.900 kr. om året. Satsen er 7,5 %."),
         ("Hvornår betaler man topskat i 2027?", "Af indkomst over 800.500 kr. om året – 7,5 % oveni mellemskatten."),
         ("Hvor meget er AM-bidraget?", "8 % af lønnen, trukket før alle andre skatter.")]))
    out.append(guide_page("su-fribeloeb-2027", "SU-fribeløb 2027 forklaret",
        "SU-fribeløb 2027: 21.351 kr. om måneden med SU, 24.282 kr. ved fravalg – og hvad der sker, hvis du tjener for meget.",
        "Hvor meget må du tjene ved siden af SU i 2027? Her er fribeløbene, hvordan de regnes, og hvad du kan gøre, hvis du er ved at tjene for meget.",
        """<h2>Fribeløbene i 2027</h2>
<p>Dit fribeløb afhænger af, hvilke måneder du får SU. Det regnes af din indkomst <b>efter AM-bidrag, men før skat</b>.</p>
<table><tr><th>Måned</th><th class="n">2026</th><th class="n">2027</th></tr>
<tr><td>Måned med SU</td><td class="n">20.749 kr.</td><td class="n">21.351 kr.</td></tr>
<tr><td>Måned hvor SU er fravalgt</td><td class="n">23.598 kr.</td><td class="n">24.282 kr.</td></tr>
<tr><td>Måned uden ret til SU</td><td class="n">45.420 kr.</td><td class="n">46.737 kr.</td></tr>
<tr><td>Tillæg pr. barn under 18 (pr. år)</td><td class="n">34.129 kr.</td><td class="n">35.119 kr.</td></tr></table>
<p>Med SU alle 12 måneder i 2027 er dit årsfribeløb altså <b>256.212 kr.</b> efter AM-bidrag.</p>
<h2>Hvad sker der, hvis du tjener for meget?</h2>
<p>Du skal betale SU tilbage <b>krone for krone</b> for det, du har tjent over fribeløbet – dog højst den SU, du har fået i året – plus et <b>tillæg på 7 %</b>. SU regner det ud efter året ud fra dine skatteoplysninger.</p>
{callout}
<h2>Fravælg SU og tjen mere</h2>
<p>Fravælger du SU i en måned i minSU, regnes måneden med det højere fribeløb (24.282 kr. i 2027), og du gemmer månedens klip til senere. Det kan betale sig i måneder med sommerjob eller meget arbejde. Fravalget skal ske i tide – tjek fristerne på su.dk.</p>
<h2>Gode råd</h2>
<ul><li>Hold øje med din indkomst hen over året – ikke kun måned for måned.</li>
<li>Har du børn, hæves fribeløbet med 35.119 kr. pr. barn i 2027.</li>
<li>Er du i tvivl, så tjek din indkomst og dine muligheder på su.dk og i minSU.</li></ul>""".replace("{callout}", callout("fribeloeb", "{r}", ("Beregn dit fribeløb", "Se hvor meget du stadig må tjene i 2026 og 2027 – gratis og uden login.", "Beregn fribeløb"))),
        [("Hvor meget må man tjene på SU i 2027?", "21.351 kr. om måneden efter AM-bidrag med SU – 256.212 kr. for et helt år med SU."),
         ("Er fribeløbet før eller efter skat?", "Det regnes af indkomsten efter AM-bidrag, men før skat."),
         ("Hvad koster det at tjene for meget?", "Du betaler SU tilbage krone for krone for beløbet over fribeløbet, højst den SU du har fået, plus 7 % i tillæg."),
         ("Kan man fravælge SU for at tjene mere?", "Ja. En måned med fravalgt SU har et fribeløb på 24.282 kr. i 2027, og du gemmer klippet.")]))
    out.append(guide_page("feriepenge", "Feriepenge og ferietillæg: sådan virker det",
        "Feriepenge forklaret: 2,08 feriedage om måneden, 12,5 % i feriepenge eller 1 % i ferietillæg, og hvornår ferien skal holdes.",
        "Hvor mange feriedage optjener du, hvad får du i feriepenge – og hvornår skal ferien holdes? Her er ferieloven forklaret enkelt.",
        """<h2>Hvor mange feriedage optjener man?</h2>
<p>Du optjener <b>2,08 feriedage pr. måned</b> – <b>25 dage (5 uger)</b> på et helt år – uanset om du arbejder fuld tid eller deltid. Ferien optjenes og holdes samtidig (samtidighedsferie).</p>
<h2>Feriepenge eller løn under ferie?</h2>
<table><tr><th></th><th>Hvem</th><th class="n">Beløb</th></tr>
<tr><td><b>Løn under ferie</b> + ferietillæg</td><td>Typisk funktionærer og månedslønnede</td><td class="n">1 % af årslønnen</td></tr>
<tr><td><b>Feriepenge</b></td><td>Typisk timelønnede</td><td class="n">12,5 % af lønnen</td></tr></table>
<p>Feriepenge på 12,5 % regnes af din løn før AM-bidrag og skat – inklusive faste tillæg, overarbejde og dit eget pensionsbidrag. Ferietillægget på 1 % udbetales typisk i maj og august. Din overenskomst kan give mere, fx 1,5 % eller en 6. ferieuge.</p>
{callout}
<h2>Hvornår skal ferien holdes?</h2>
<p>Ferie optjent fra <b>1. september til 31. august</b> skal holdes fra 1. september til <b>31. december året efter</b>. Hovedferien – 3 uger i træk – kan holdes fra 1. maj til 30. september.</p>
<p>Op til 1 uge ud over 4 uger kan overføres til næste periode, hvis I aftaler det skriftligt inden 31. december.</p>
<h2>Når du skifter job</h2>
<p>Feriepenge fra en tidligere arbejdsplads bestiller du i "Se og bestil feriepenge" på borger.dk, når du holder ferien.</p>""".replace("{callout}", '<div class="callout"><span class="ic" style="width:56px;height:56px;border-radius:13px;display:grid;place-items:center;color:#fff;background:linear-gradient(135deg,#ffb347,#f0634a);flex:none">' + ic("holiday") + '</span><div><b>Beregn dine feriepenge</b><p>Feriedage, feriepenge og ferietillæg – gratis og uden login.</p></div><a class="btn primary" href="{r}feriepenge/">Beregn ferie</a></div>'),
        [("Hvor mange feriedage optjener man om måneden?", "2,08 dage – 25 dage på et helt år."),
         ("Hvor meget er feriepenge?", "12,5 % af lønnen før AM-bidrag og skat, hvis du ikke har løn under ferie."),
         ("Hvad er ferietillæg?", "1 % af årslønnen til dig, der har løn under ferie. Overenskomsten kan give mere."),
         ("Hvornår skal ferien holdes?", "Ferie optjent 1. september – 31. august skal holdes inden 31. december året efter.")]))
    cards = "".join(f'<a class="guide" href="{s}/"><span class="ic {g}">{ic(i)}</span><b>{e(n)}</b><span>{e(d)}</span><em>Læs guiden →</em></a>' for s, g, i, n, d in GUIDES)
    body = f"""<div class="wrap"><p class="crumb"><a href="../da/">Nyfjord</a> › Guider</p></div>
<section style="padding-top:30px"><div class="wrap">
  <div class="head"><div class="kicker">Guider</div><h2>Reglerne forklaret enkelt</h2><p>Korte guider med de officielle tal for 2026 og 2027 – og en gratis beregner til hver.</p></div>
  <div class="guides">{cards}</div>
</div></section>"""
    out.append(("guide/index.html", shell("guide/index.html", "da", "Guider – barsel, løn efter skat, SU og feriepenge | Nyfjord",
        "Korte danske guider til barsel 2027, løn efter skat, SU-fribeløb og feriepenge – med officielle tal og gratis beregnere.", body)))
    return out

# --- Press ---
def press():
    path = "press/index.html"; r = "../"
    facts = [("Nyfjord", "Danish app studio, founded 2026"), ("Products", "5 iPhone apps · 5 free web calculators"),
             ("Principles", "No account, no tracking, pay once"), ("Contact", f'<a href="mailto:{COMPANY["email"]}">{COMPANY["email"]}</a>')]
    if COMPANY["cvr"]: facts.append(("CVR", COMPANY["cvr"]))
    facts_html = "".join(f'<div class="fact"><b>{a}</b><span>{b}</span></div>' for a, b in facts)
    assets = [("assets/nyfjord-mark.svg", "Logo mark", "SVG"), ("assets/icon-512.png", "Logo mark", "PNG · 512 px"), ("assets/og.jpg", "Share image", "JPG · 1200×630")]
    assets_html = "".join(f'<a class="asset" href="{r}{p}" download><img src="{r}{p}" alt="{n}"><b>{n}</b><span>{f} · download</span></a>' for p, n, f in assets)
    apps_html = "".join(f'<a class="asset" href="{r}assets/icons/{k}.png" download><img src="{r}assets/icons/{k}.png" alt="{APPS[k]["name"]} icon" style="border-radius:18px"><b>{APPS[k]["name"]}</b><span>App icon · PNG</span></a>' for k in ORDER)
    body = f"""<div class="wrap"><p class="crumb"><a href="../">Nyfjord</a> › Press</p></div>
<section style="padding-top:30px"><div class="wrap">
  <div class="head"><div class="kicker">Press</div><h2>Nyfjord at a glance</h2><p>Logos, icons and facts for journalists, partners and anyone writing about us. Screenshots of each app are on its page.</p></div>
  <div class="facts">{facts_html}</div>
  <h3 style="margin:44px 0 14px;font-size:20px">Logo</h3>
  <div class="assets">{assets_html}</div>
  <h3 style="margin:44px 0 14px;font-size:20px">App icons</h3>
  <div class="assets">{apps_html}</div>
  <p class="note" style="max-width:720px">Please don't alter the logo or icons. Write the name as <b>Nyfjord</b> (one capital). Questions or interview requests: <a href="mailto:{COMPANY['email']}">{COMPANY['email']}</a>.</p>
</div></section>"""
    return path, shell(path, "en", "Press – Nyfjord", "Nyfjord press kit: logo, app icons and company facts.", body)

def main():
    pages = [home("en"), home("da")] + [app_page(k) for k in ORDER] + guides() + [press()]
    for path, text in pages:
        full = os.path.join(ROOT, path)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        open(full, "w", encoding="utf-8").write(text)
        print("built", path)

if __name__ == "__main__":
    main()
