"""Guide "drive": vignettes, tolls and rules for driving in Europe. Country facts come from trippilot/driving.json (the same file the
TripPilot app reads), so there is one place to update. Vignette prices are typed here, each read from the official shop where possible."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RULES = json.load(open(os.path.join(ROOT, "trippilot/driving.json"), encoding="utf-8"))["countries"]
OUTSIDE = {"AU", "CA", "NZ", "US"}

NAMES = {
 "en": dict(AD="Andorra", AL="Albania", AT="Austria", BA="Bosnia and Herzegovina", BE="Belgium", BG="Bulgaria", CH="Switzerland", CY="Cyprus", CZ="Czechia", DE="Germany", DK="Denmark", EE="Estonia", ES="Spain", FI="Finland", FR="France", GB="United Kingdom", GR="Greece", HR="Croatia", HU="Hungary", IE="Ireland", IS="Iceland", IT="Italy", LI="Liechtenstein", LT="Lithuania", LU="Luxembourg", LV="Latvia", MC="Monaco", MD="Moldova", ME="Montenegro", MK="North Macedonia", MT="Malta", NL="Netherlands", NO="Norway", PL="Poland", PT="Portugal", RO="Romania", RS="Serbia", SE="Sweden", SI="Slovenia", SK="Slovakia", SM="San Marino", TR="Türkiye", XK="Kosovo"),
 "da": dict(AD="Andorra", AL="Albanien", AT="Østrig", BA="Bosnien-Hercegovina", BE="Belgien", BG="Bulgarien", CH="Schweiz", CY="Cypern", CZ="Tjekkiet", DE="Tyskland", DK="Danmark", EE="Estland", ES="Spanien", FI="Finland", FR="Frankrig", GB="Storbritannien", GR="Grækenland", HR="Kroatien", HU="Ungarn", IE="Irland", IS="Island", IT="Italien", LI="Liechtenstein", LT="Litauen", LU="Luxembourg", LV="Letland", MC="Monaco", MD="Moldova", ME="Montenegro", MK="Nordmakedonien", MT="Malta", NL="Holland", NO="Norge", PL="Polen", PT="Portugal", RO="Rumænien", RS="Serbien", SE="Sverige", SI="Slovenien", SK="Slovakiet", SM="San Marino", TR="Tyrkiet", XK="Kosovo")}

W = {
 "en": dict(toll=dict(free="No general road charge", vignette="Vignette needed on motorways", distance="Pay by distance on motorways", some="Tolls on some roads", plate="Cameras read your number plate – pay online"),
    zone=dict(sticker="Buy the sticker before you drive into the cities", cities="Rules in some cities – check yours", register="Register the car before you enter", camera="Closed old towns watched by cameras – park outside", pay="Pay per day in some cities"),
    kit=dict(triangle="warning triangle", vest="reflective vest", firstAid="first-aid kit", extinguisher="fire extinguisher"),
    road="Road charge", zonel="City zones", kitl="In the car", speed="Speed (town / country / motorway)", bac="Alcohol limit", lights="Lights on all day", left="Drive on the left", winter="Winter tyre rules can apply", shop="Official site", none="nothing special", nolimit="no limit (130 advised)", zero="zero",
    be="From 1 May 2027 (planned, not finally approved): vignette", hr="From 1 March 2027: no barriers – register your number plate", se="Congestion charge in Stockholm and Gothenburg, and bridge fees, by number plate", pick="Which countries are you driving through?", hint="Tap the countries, or start with a route:", clear="Clear", empty="Pick a country to see what you need."),
 "da": dict(toll=dict(free="Ingen generel vejafgift", vignette="Vignet på motorvejen", distance="Betal pr. strækning på motorvejen", some="Betaling på nogle veje", plate="Kameraer læser nummerpladen – betal online"),
    zone=dict(sticker="Køb mærket, før du kører ind i byerne", cities="Regler i nogle byer – tjek din", register="Registrér bilen, før du kører ind", camera="Lukkede bykerner med kameraer – parkér udenfor", pay="Betal pr. dag i nogle byer"),
    kit=dict(triangle="advarselstrekant", vest="refleksvest", firstAid="førstehjælpskasse", extinguisher="ildslukker"),
    road="Vejafgift", zonel="Miljøzoner", kitl="I bilen", speed="Fart (by / land / motorvej)", bac="Promillegrænse", lights="Lys på hele dagen", left="Kør i venstre side", winter="Regler om vinterdæk kan gælde", shop="Officiel side", none="intet særligt", nolimit="fri fart (130 anbefales)", zero="nul",
    be="Fra 1. maj 2027 (planlagt, ikke endeligt vedtaget): vignet", hr="Fra 1. marts 2027: ingen bomme – registrér nummerpladen", se="Trængselsafgift i Stockholm og Göteborg samt broafgifter via nummerpladen", pick="Hvilke lande kører du igennem?", hint="Tryk på landene, eller start med en rute:", clear="Ryd", empty="Vælg et land for at se, hvad du skal bruge."),
}
ROUTES = {"en": [("UK → Italy", "FR CH IT"), ("Germany → Croatia", "DE AT SI HR"), ("Denmark → Lake Garda", "DE AT IT"), ("Netherlands → Spain", "BE FR ES"), ("Germany → Hungary", "DE AT HU")],
          "da": [("Gardasøen", "DE AT IT"), ("Kroatien", "DE AT SI HR"), ("Schweiz", "DE CH"), ("Frankrig", "DE BE FR"), ("Norge", "SE NO"), ("Tjekkiet", "DE CZ"), ("Polen", "DE PL"), ("Spanien", "DE BE FR ES")]}

def flag(c): return "".join(chr(0x1F1E6 + ord(x) - 65) for x in c)
def order(lang): return sorted((c for c in RULES if c not in OUTSIDE), key=lambda c: NAMES[lang][c].lower().replace("ø", "zz").replace("æ", "zy"))

def facts(c, lang):
    r, w = RULES[c], W[lang]; f = []
    charge = w["se"] if c == "SE" else w["toll"][r["toll"]]
    if c in ("BE", "HR"): charge += ". " + w[c.lower()]
    f.append((w["road"], charge))
    if r.get("zone"): f.append((w["zonel"], f'{r["zoneName"]}: {w["zone"][r["zone"]]}'))
    f.append((w["kitl"], ", ".join(w["kit"][k] for k in r["kit"]) or w["none"]))
    if r.get("speed"):
        unit = " mph" if r.get("mph") else " km/" + ("t" if lang == "da" else "h")
        f.append((w["speed"], " / ".join("–" if not s else w["nolimit"] if s == [0] else "–".join(map(str, s)) for s in r["speed"]) + unit))
    if "bac" in r:
        b = w["zero"] if r["bac"] == 0 else f'{r["bac"]}'.replace(".", "," if lang == "da" else ".") + " ‰"
        f.append((w["bac"], b))
    extra = [w[k] for k in ("left", "lights", "winter") if r.get(k)]
    return f, extra, (r.get("url"), r.get("zoneURL"))

# Official shops, read 26 Dec 2026: ASFINAG, edalnice.gov.cz, eznamka.sk, evinjeta.dars.si, ch.ch. Hungary: Budapest Business Journal on the operator's
# announcement of 4 Nov 2026. Bulgaria: official list at bgtoll.bg (from 1 Aug 2026), read 2 Jan 2027.
# SI, SK and CZ checked again 2 Jan 2027: unchanged. Romania shows no prices as text at the source, so it has none here.
PRICES = [("AT", "9.80 €", "13.00 €", "32.60 €*", "108.90 €", "shop.asfinag.at", "https://shop.asfinag.at/en/"),
          ("CH", "–", "–", "–", "40 CHF", "e-vignette.ch", "https://via.admin.ch/shop/dashboard"),
          ("CZ", "230 CZK", "300 CZK", "480 CZK", "2,570 CZK", "edalnice.gov.cz", "https://edalnice.gov.cz/en"),
          ("HU", "5,630 HUF", "6,990 HUF", "11,320 HUF", "62,560 HUF", "nemzetiutdij.hu", "https://nemzetiutdij.hu/en"),
          ("SK", "8.10 €", "10.80 €", "17.10 €", "90.00 €", "eznamka.sk", "https://eznamka.sk/en"),
          ("SI", "–", "16.00 €*", "32.00 €", "117.50 €", "evinjeta.dars.si", "https://evinjeta.dars.si/en"),
          ("RO", "", "", "", "", "erovinieta.ro", "https://www.erovinieta.ro/"),
          ("BG", "5.30 €", "10.00 €*", "19.90 €", "64.50 €", "bgtoll.bg", "https://web.bgtoll.bg/")]

def price_table(lang):
    da = lang == "da"
    num = lambda s: s.replace(",", "§").replace(".", ",").replace("§", ".") if da else s
    head = ("Land", "1 dag", "10 dage", "1 måned", "1 år", "Køb her") if da else ("Country", "1 day", "10 days", "1 month", "1 year", "Buy here")
    rows = ""
    for c, *p, shop, u in PRICES:
        cells = "".join(f'<td class="n">{num(x)}</td>' for x in p) if p[3] else f'<td colspan="4" class="mut">{"Se prisen i den officielle butik" if da else "See the price in the official shop"}</td>'
        rows += f'<tr><td>{flag(c)} {NAMES[lang][c]}</td>{cells}<td><a href="{u}" rel="noopener">{shop}</a></td></tr>'
    return '<div class="scroll"><table><tr>' + "".join(f'<th{" class=n" if 0 < i < 5 else ""}>{h}</th>' for i, h in enumerate(head)) + "</tr>" + rows + "</table></div>"

def country_table(lang):
    da = lang == "da"; rows = ""
    for c in order(lang):
        f, _, _ = facts(c, lang); d = dict(f); w = W[lang]
        rows += f'<tr id="{c.lower()}"><td>{flag(c)} <b>{NAMES[lang][c]}</b></td><td>{d[w["road"]]}</td><td>{d.get(w["zonel"], "–")}</td><td>{d[w["kitl"]]}</td></tr>'
    w = W[lang]
    return f'<div class="scroll"><table class="all"><tr><th>{"Land" if da else "Country"}</th><th>{w["road"]}</th><th>{w["zonel"]}</th><th>{w["kitl"]}</th></tr>{rows}</table></div>'

CSS = """<style>.scroll{overflow-x:auto;margin:18px 0}.scroll table{margin:0;min-width:600px}.scroll td.n,.scroll td:first-child{white-space:nowrap}.article .all td{font-size:14.5px;line-height:1.45;vertical-align:top}.mut{color:var(--muted)}
.dr{background:var(--card);border:1px solid var(--line);border-radius:22px;padding:20px;margin:26px 0}.dr h2{margin:0 0 4px;font-size:22px}.dr p{margin:0 0 12px;font-size:15px;color:var(--muted)}
.chips{display:flex;flex-wrap:wrap;gap:7px}.chips+.chips{margin-top:14px;padding-top:14px;border-top:1px solid var(--line);max-height:176px;overflow:auto}
.chips button{font:600 14px/1 inherit;font-family:inherit;border:1px solid var(--line);background:var(--bg);color:var(--text);border-radius:999px;padding:9px 13px;cursor:pointer}.chips button[aria-pressed=true]{background:var(--accent);border-color:var(--accent);color:#fff}
@media (prefers-color-scheme:dark){.chips button[aria-pressed=true]{color:#06121f}}.chips .route{background:var(--chip);border-color:transparent}
.need{margin-top:16px;display:grid;gap:12px}.need article{border:1px solid var(--line);border-radius:16px;padding:14px 16px;background:var(--bg)}.need h3{margin:0 0 8px;font-size:18px}
.need dl{display:grid;grid-template-columns:minmax(104px,34%) 1fr;gap:6px 12px;margin:0;font-size:15px;line-height:1.4}.need dt{color:var(--muted)}.need dd{margin:0}.need .x{margin:10px 0 0;font-size:14px}</style>"""

def tool(lang):
    w = W[lang]; data = {}
    for c in order(lang):
        f, extra, urls = facts(c, lang); data[c] = [f"{flag(c)} {NAMES[lang][c]}", f, extra, urls[0], urls[1] if urls[1] and "urbanaccess" not in urls[1] else None, RULES[c].get("zoneName")]
    routes = "".join(f'<button type="button" class="route" data-r="{cs}">{n}</button>' for n, cs in ROUTES[lang])
    chips = "".join(f'<button type="button" data-c="{c}" aria-pressed="false">{data[c][0]}</button>' for c in order(lang))
    return f"""<div class="dr" id="tool"><h2>{w['pick']}</h2><p>{w['hint']}</p><div class="chips">{routes}<button type="button" id="clr">{w['clear']}</button></div><div class="chips" id="cs">{chips}</div>
<div class="need" id="need" aria-live="polite"><p style="margin:0">{w['empty']}</p></div></div>
<script>(()=>{{const D={json.dumps(data, ensure_ascii=False, separators=(",", ":"))},on=['AT'],need=document.getElementById('need'),empty=need.innerHTML,B=[...document.querySelectorAll('#cs button')];
const link=(u,t)=>u?`<a href="${{u}}" rel="noopener">${{t}}</a>`:'';
function draw(){{B.forEach(b=>b.setAttribute('aria-pressed',on.includes(b.dataset.c)));need.innerHTML=on.length?on.map(c=>{{const [n,f,x,u,z,zn]=D[c];return `<article><h3>${{n}}</h3><dl>${{f.map(([a,b])=>`<dt>${{a}}</dt><dd>${{b}}</dd>`).join('')}}</dl><p class="x">${{[...x,link(u,'{w['shop']} →'),link(z,zn+' →')].filter(Boolean).join(' · ')}}</p></article>`}}).join(''):empty}}
B.forEach(b=>b.onclick=()=>{{const i=on.indexOf(b.dataset.c);i<0?on.push(b.dataset.c):on.splice(i,1);draw()}});
document.querySelectorAll('.route').forEach(b=>b.onclick=()=>{{on.splice(0,on.length,...b.dataset.r.split(' '));draw()}});document.getElementById('clr').onclick=()=>{{on.length=0;draw()}};draw()}})()</script>"""

META = {"drive": dict(grad="g-trip", icon="map", app="trippilot", slug={"en": "europe-vignettes-tolls-2027", "da": "vignet-vejafgift-europa-2027"},
    card={"en": ("Vignettes and tolls in Europe 2027", "Pick your route and see vignettes, tolls, city zones and what to keep in the car."),
          "da": ("Vignet og vejafgift i Europa 2027", "Vælg din rute og se vignetter, vejafgifter, miljøzoner og hvad du skal have i bilen.")})}

def text():
    da = dict(title="Vignet og vejafgift i Europa 2027: priser land for land",
      desc="Vignet til Østrig koster 13 € for 10 dage i 2027. Se priser for alle lande, vejafgifter, miljøzoner og hvad du skal have i bilen på kør selv-ferien.",
      lead="Skal du på bilferie i 2027? Vælg landene på din rute og se, om du skal bruge vignet, hvor du betaler vejafgift, og hvad der skal ligge i bilen.",
      callout=("Planlæg hele turen i TripPilot", "Rute, overnatninger, fælles udgifter og pakkeliste samlet på din iPhone. To rejser er gratis.", "Se TripPilot"),
      body=CSS + tool("da") + """<h2>Hvad koster en vignet i 2027?</h2>
<p>Priser for en almindelig personbil. Køb altid i den officielle butik – mange andre sider lægger et gebyr oveni.</p>""" + price_table("da") + """
<p class="note" style="margin-top:0;border:0;padding-top:0">* Østrig: 2 måneder i stedet for 1. Slovenien og Bulgarien: 7 dage i stedet for 10. Slovenien, Slovakiet, Tjekkiet og Bulgarien er tjekket hos operatørerne 2. januar 2027. Høje biler (fx mange autocampere) betaler mere i Slovenien. Ungarn: priserne er fra operatørens udmelding i november, som gengivet i pressen. Ungarske årsvignetter købt fra 1. juli 2027 gælder i 365 dage.</p>
<h2>Vignet til Østrig: det skal du vide</h2>
<ul><li><b>Kun digital.</b> Klistermærket er afskaffet fra 2027. Vignetten følger nummerpladen.</li>
<li><b>Vent ikke med de lange.</b> Køber du 2-måneders- eller årsvignetten på nettet som privat, gælder den først 18 dage efter købet. 1- og 10-dagesvignetten kan gælde med det samme.</li>
<li><b>Brenner koster ekstra.</b> A13 over Brenner, Tauern, Karawanken, Arlberg, Pyhrn og Gleinalm har egen afgift og er ikke med i vignetten.</li>
<li><b>Uden vignet</b> koster det 200 € for en personbil.</li></ul>
<h2>Kør selv til Gardasøen</h2>
<p>Gennem <b>Tyskland</b> er motorvejen gratis for personbiler. I <b>Østrig</b> skal du bruge vignet og betale for Brenner. I <b>Italien</b> trækker du en billet og betaler for strækningen. Hold øje med ZTL-skiltene i de italienske byer: kameraerne sender bøden hjem til dig.</p>
{callout}
<h2>Nyt i 2027</h2>
<ul><li><b>Kroatien, fra 1. marts:</b> betalingen går over til kameraer og nummerplade. Registrér bilen, før du kører.</li>
<li><b>Belgien, planlagt fra 1. maj:</b> vignet også for udenlandske biler. Den er ikke endeligt vedtaget endnu.</li>
<li><b>Tjekkiet:</b> 1-dagsvignetten gælder nu i 24 timer. Priserne er uændrede.</li></ul>
<h2>Miljøzoner i Tyskland og Frankrig</h2>
<p>I mange tyske byer skal bilen have et grønt miljømærke (<i>Umweltplakette</i>), og i flere franske byer et <i>Crit'Air</i>-mærke. Det gælder også danske biler. Bestil i god tid, for mærket skal sendes med posten.</p>
<h2>Alle lande: vejafgift, miljøzoner og udstyr</h2>
<p>Udstyret er det, vi anbefaler at have med. Nogle lande kræver det kun af biler, der er indregistreret i landet.</p>""" + country_table("da"),
      faq=[("Hvad koster vignet til Østrig i 2027?", "Fra 1. januar 2027: 9,80 € for 1 dag, 13,00 € for 10 dage, 32,60 € for 2 måneder og 108,90 € for et år."),
           ("Skal man bruge vignet i Tyskland?", "Nej, ikke til personbiler. Men mange byer kræver et miljømærke."),
           ("Skal man bruge vignet i Italien?", "Nej. Du betaler for den strækning, du kører på motorvejen."),
           ("Hvilke lande i Europa kræver vignet?", "Østrig, Schweiz, Tjekkiet, Slovakiet, Ungarn, Slovenien, Rumænien, Bulgarien og Moldova. Belgien har planlagt en fra 1. maj 2027."),
           ("Hvad koster vignet til Schweiz?", "40 schweizerfranc. Der findes kun en årsvignet. 2027-vignetten gælder fra 1. december 2026 til 31. januar 2028.")])
    en = dict(title="Europe vignettes and tolls 2027: prices by country",
      desc="Austria's 10-day vignette costs €13 in 2027. See prices for every country, tolls, low-emission zones and what to keep in the car when driving in Europe.",
      lead="Driving in Europe in 2027? Pick the countries on your route and see whether you need a vignette, where you pay tolls, and what to keep in the car.",
      callout=("Plan the whole trip in TripPilot", "Route, stays, shared costs and packing list together on your iPhone. Two trips are free.", "See TripPilot"),
      body=CSS + tool("en") + """<h2>What does a vignette cost in 2027?</h2>
<p>Prices for an ordinary car. Always buy from the official shop – many other sites add a fee.</p>""" + price_table("en") + """
<p class="note" style="margin-top:0;border:0;padding-top:0">* Austria: 2 months instead of 1. Slovenia and Bulgaria: 7 days instead of 10. Slovenia, Slovakia, Czechia and Bulgaria were checked with the operators on 2 January 2027. Tall vehicles (many campervans) pay more in Slovenia. Hungary: prices from the operator's November announcement, as reported in the press. Hungarian annual vignettes bought from 1 July 2027 are valid for 365 days.</p>
<h2>Austrian vignette: what to know</h2>
<ul><li><b>Digital only.</b> The sticker is gone from 2027. The vignette belongs to your number plate.</li>
<li><b>Buy the long ones early.</b> Bought online as a private person, the 2-month and annual vignettes only start 18 days after purchase. The 1-day and 10-day ones can start right away.</li>
<li><b>The Brenner costs extra.</b> The A13 Brenner, Tauern, Karawanken, Arlberg, Pyhrn and Gleinalm sections have their own toll and aren't covered.</li>
<li><b>Without a vignette</b> you pay €200 for a car.</li></ul>
<h2>Which countries charge how?</h2>
<p>In <b>Austria, Switzerland, Czechia, Slovakia, Hungary, Slovenia, Romania, Bulgaria and Moldova</b> you buy a vignette for a period. In <b>France, Italy, Greece and Serbia</b> you pay for the distance. In <b>Norway and Portugal</b> cameras read your number plate on many roads. <b>Germany</b> is free for cars, but many cities need an environmental sticker.</p>
{callout}
<h2>New in 2027</h2>
<ul><li><b>Croatia, from 1 March:</b> payment moves to cameras and number plates. Register the car before you go.</li>
<li><b>Belgium, planned from 1 May:</b> a vignette, for foreign cars too. It isn't finally approved yet.</li>
<li><b>Czechia:</b> the 1-day vignette now lasts 24 hours. Prices are unchanged.</li></ul>
<h2>Stickers for German and French cities</h2>
<p>Many German cities require a green <i>Umweltplakette</i>, and several French cities a <i>Crit'Air</i> sticker. Foreign cars need them too. Order in good time, because the sticker comes by post.</p>
<h2>Every country: road charge, city zones and equipment</h2>
<p>The equipment is what we recommend carrying. Some countries only require it of cars registered there.</p>""" + country_table("en"),
      faq=[("How much is the Austrian vignette in 2027?", "From 1 January 2027: €9.80 for 1 day, €13.00 for 10 days, €32.60 for 2 months and €108.90 for a year."),
           ("Which European countries need a vignette?", "Austria, Switzerland, Czechia, Slovakia, Hungary, Slovenia, Romania, Bulgaria and Moldova. Belgium plans one from 1 May 2027."),
           ("Do I need a vignette for Germany?", "No, not for cars. But many cities require an environmental sticker."),
           ("Do I need a vignette for Italy or France?", "No. You pay for the distance you drive on the motorway."),
           ("How much is the Swiss vignette?", "CHF 40. There is only an annual one. The 2027 vignette is valid from 1 December 2026 to 31 January 2028.")])
    return {"drive": {"da": da, "en": en}}
