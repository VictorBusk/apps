"""Text for the generated pages, in English and Danish. scripts/build.py turns it into HTML.
Facts and figures must match the calculators' data files (nettoloen/rates.json, fribeloeb/su.json, barsel/barsel.json)."""

# --- Apps: shared facts, then text per language ---
APPS = {
    "packed": dict(name="Packed", grad="g-packed", store="https://apps.apple.com/app/id6843771725", live=True, category="TravelApplication",
        shots={"en": ["packed-1home", "packed-2detail", "packed-3new", "packed-4dark"], "da": ["packed-da-1home", "packed-da-2detail", "packed-da-3new", "packed-da-4dark"]},
        web={"en": "packed/", "da": "packed/pakkeliste.html"}),
    "trippilot": dict(name="TripPilot", grad="g-trip", store="https://apps.apple.com/app/id6843772366", live=True, category="TravelApplication",
        shots={"en": ["trippilot-1trips", "trippilot-7drive", "trippilot-8stops", "trippilot-2plan", "trippilot-3book", "trippilot-4map", "trippilot-5money", "trippilot-6pack"],
               "da": ["trippilot-da-1trips", "trippilot-da-7drive", "trippilot-da-8stops", "trippilot-da-2plan", "trippilot-da-3book", "trippilot-da-4map", "trippilot-da-5money", "trippilot-da-6pack"]},
        web=None),
    "nettoloen": dict(name="Nettoløn", grad="g-netto", store="https://apps.apple.com/app/id6843771103", live=True, category="FinanceApplication",
        shots={"en": ["nettoloen-1salary", "nettoloen-2shares", "nettoloen-3compare"], "da": ["nettoloen-da-1salary", "nettoloen-da-2shares", "nettoloen-da-3compare"]},
        web={"en": "calculators/salary-after-tax/", "da": "nettoloen/"}),
    "barsel": dict(name="Barselsplan", grad="g-barsel", store="https://apps.apple.com/app/id6846415458", live=True, category="LifestyleApplication",
        shots={"en": ["barsel-1diary", "barsel-8help", "barsel-7memories", "barsel-5plan", "barsel-6money"], "da": ["barsel-da-1diary", "barsel-da-8help", "barsel-da-7memories", "barsel-da-5plan", "barsel-da-6money"]},
        web={"en": "calculators/parental-leave/", "da": "barsel/"}),
    "steka": dict(name="Steka", grad="g-kitchen", store=None, live=False, category="LifestyleApplication",
        shots={"en": ["steka-1recipes", "steka-2import", "steka-3plan", "steka-4cook", "steka-5cookmode"],
               "da": ["steka-da-1recipes", "steka-da-2import", "steka-da-3plan", "steka-da-4cook", "steka-da-5cookmode"]},
        web=None),
    "fribeloeb": dict(name="Fribeløb", grad="g-fri", store="https://apps.apple.com/app/id6843771252", live=True, category="EducationalApplication",
        shots={"en": ["fribeloeb-1quick", "fribeloeb-da-2months", "fribeloeb-da-3locked", "fribeloeb-da-4over"],
               "da": ["fribeloeb-1quick", "fribeloeb-da-2months", "fribeloeb-da-3locked", "fribeloeb-da-4over"]},
        web={"en": "calculators/su-income-limit/", "da": "fribeloeb/"}),
}
# Kitchen got its public name Steka on 23 Dec 2026 (key "steka"; screenshots from Kitchen/scripts/shoot.sh).
ORDER = ["steka", "packed", "trippilot", "nettoloen", "barsel", "fribeloeb"]

TEXT = {
"packed": {
  "en": dict(tag="Smart packing lists", short="Smart packing lists · iPhone",
    lead="Tell Packed where you're going, for how long and what the weather is like – and get a complete packing list in seconds. Tick things off as you pack and get a reminder the evening before you leave.",
    desc="Tell it where you're going, for how long and what the weather is like – and get a complete packing list in seconds.",
    bullets=["Lists tailored to city, beach, ski, hiking, festival or work trips", "Tick off as you pack, with a reminder the evening before you leave", "Home Screen widget, your own templates, 7 languages"],
    web_label="Try the free web version", langs="7 languages", price_free="0 kr. – forever", price_pro="Packed Pro · 39 kr. once",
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
  "da": dict(tag="Smarte pakkelister", short="Smarte pakkelister · iPhone",
    lead="Fortæl Packed, hvor du skal hen, hvor længe og hvordan vejret bliver – og få en komplet pakkeliste på sekunder. Sæt flueben, mens du pakker, og få en påmindelse aftenen før afrejse.",
    desc="Fortæl hvor du skal hen, hvor længe og hvordan vejret er – og få en komplet pakkeliste på sekunder.",
    bullets=["Lister til storby, strand, ski, vandring, festival eller arbejde", "Sæt flueben, mens du pakker – med påmindelse aftenen før", "Widget, egne skabeloner og 7 sprog"],
    web_label="Prøv den gratis webversion", langs="7 sprog", price_free="0 kr. – for altid", price_pro="Packed Pro · 39 kr. én gang",
    features=[("list", "Lister der passer til turen", "Storby, strand, ski, vandring, camping, festival eller arbejde – med nætter, vejr og børn regnet med."),
              ("check", "Sæt flueben, mens du pakker", "Pakkede ting ryger nederst, så du altid kan se, hvad der mangler."),
              ("bell", "Påmindelse aftenen før", "Et lille skub aftenen før afrejse – og en tjekliste, før du går ud ad døren."),
              ("widget", "Widgets", "Din næste tur og det, du mangler at pakke, på hjemme- og låseskærmen."),
              ("book", "Dine egne skabeloner", "Gem en liste, du er glad for, og brug den igen næste gang."),
              ("globe", "7 sprog", "Dansk, engelsk, tysk, spansk, fransk, portugisisk og italiensk.")],
    free=["Ubegrænsede lister", "Seks færdige lister", "To smarte lister, der passer til turen", "Påmindelser og widgets"],
    pro=["Ubegrænsede smarte lister", "Gem dine egne skabeloner", "Familiedeling"],
    faq=[("Hvordan gendanner jeg Pro på en ny telefon?", "Åbn Indstillinger (tandhjulet) → Lås Packed Pro op → Gendan køb."),
         ("Hvor gemmes mine lister?", "Kun på din telefon. Packed har ingen konto og ingen server."),
         ("Findes der en Android-version?", "Ja – den er i test og kommer snart på Google Play.")]),
},
"trippilot": {
  "en": dict(tag="Travel planner", short="Travel planner · iPhone",
    lead="Your whole trip in one place: the route and day plan on a map, every booking with its deadline, shared costs and the packing list – and your photos afterwards.",
    desc="Your whole trip in one place – from the first idea to the photos afterwards.",
    bullets=["Route and day-by-day plan on a map, with weather", "Road trips with easy driving days, stops, vignettes and tolls", "Every booking with \"book by\" deadlines, so nothing sells out", "Shared costs in any currency and who owes whom"],
    web_label=None, langs="7 languages", price_free="0 kr. – forever", price_pro="Pro · 149 kr./year (1 week free) or 349 kr. once",
    features=[("map", "Route and day plan", "Stops on a map with a day-by-day plan and the weather for your dates."),
              ("car", "Road trips", "Say how many hours you want to drive a day. TripPilot splits the drive, finds stops along the way and shows vignettes, tolls and fuel costs."),
              ("calendar", "Bookings with deadlines", "Flights, stays, trains and activities – with \"book by\" dates so nothing sells out."),
              ("users", "Shared costs", "Expenses in any currency, receipt scanning and who owes whom."),
              ("photo", "Photos by day", "Your camera roll by day and place, with a shareable recap."),
              ("spark", "Free AI ideas", "Ideas, packing lists and itineraries with Apple Intelligence on your iPhone – no key, no cost.")],
    free=["Two trips", "Route, day plan and map", "Bookings and deadlines", "Packing and checklists"],
    pro=["Unlimited trips", "Money & split costs", "Photos and recap", "AI ideas and itineraries"],
    faq=[("Where is my data?", "Only on your iPhone. Use Profile → Settings → Back up to save a copy to iCloud Drive or Files."),
         ("How do I restore Pro on a new phone?", "Profile → Get TripPilot Pro → Restore purchases."),
         ("How do I cancel the yearly plan?", "iPhone Settings → your name → Subscriptions → TripPilot."),
         ("Do I need an AI subscription?", "No. The AI features use free Apple Intelligence on your iPhone where available. Optionally you can add your own Claude API key, paid directly to Anthropic.")]),
  "da": dict(tag="Rejseplanlægger", short="Rejseplanlægger · iPhone",
    lead="Hele rejsen ét sted: rute og dagsplan på et kort, alle bookinger med frister, fælles udgifter og pakkelisten – og dine billeder bagefter.",
    desc="Hele rejsen ét sted – fra den første idé til billederne bagefter.",
    bullets=["Rute og dag-for-dag-plan på et kort med vejret", "Bilferie med rolige køredage, stop, vignetter og vejafgift", "Alle bookinger med \"book senest\"-frister", "Fælles udgifter i alle valutaer – og hvem skylder hvem"],
    web_label=None, langs="7 sprog", price_free="0 kr. – for altid", price_pro="Pro · 149 kr./år (1 uge gratis) eller 349 kr. én gang",
    features=[("map", "Rute og dagsplan", "Stop på et kort med en plan for hver dag og vejret på jeres datoer."),
              ("car", "Bilferie", "Vælg, hvor mange timer I vil køre om dagen. TripPilot deler turen op, finder stop på vejen og viser vignetter, vejafgift og brændstof."),
              ("calendar", "Bookinger med frister", "Fly, hoteller, tog og oplevelser – med \"book senest\"-datoer, så intet bliver udsolgt."),
              ("users", "Fælles udgifter", "Udgifter i alle valutaer, scanning af kvitteringer og hvem skylder hvem."),
              ("photo", "Billeder dag for dag", "Kamerarullen sorteret efter dag og sted – med et overblik, du kan dele."),
              ("spark", "Gratis AI-idéer", "Idéer, pakkelister og rejseplaner med Apple Intelligence på din iPhone – uden nøgle og uden udgift.")],
    free=["To rejser", "Rute, dagsplan og kort", "Bookinger og frister", "Pakkeliste og tjeklister"],
    pro=["Ubegrænsede rejser", "Penge og fælles udgifter", "Billeder og overblik", "AI-idéer og rejseplaner"],
    faq=[("Hvor er mine data?", "Kun på din iPhone. Brug Profil → Indstillinger → Sikkerhedskopi for at gemme en kopi i iCloud Drive eller Filer."),
         ("Hvordan gendanner jeg Pro på en ny telefon?", "Profil → Hent TripPilot Pro → Gendan køb."),
         ("Hvordan opsiger jeg årsabonnementet?", "iPhone-indstillinger → dit navn → Abonnementer → TripPilot."),
         ("Skal jeg have et AI-abonnement?", "Nej. AI-funktionerne bruger gratis Apple Intelligence på din iPhone, hvor det findes. Du kan også tilføje din egen Claude-nøgle, som du betaler direkte til Anthropic.")]),
},
"nettoloen": {
  "en": dict(tag="Danish salary after tax", short="Danish salary after tax · iPhone",
    lead="See what you'll actually be paid in Denmark – with your own municipality's tax and the 2026 and 2027 rules. And see what a raise, shares or your share savings account mean after tax.",
    desc="See what you'll actually be paid – with your own municipality's tax and the 2026 and 2027 rules.",
    bullets=["Take-home pay and where every krone goes", "Share tax and share savings account (ASK) tax", "Compare all 98 municipalities and find the raise you need"],
    web_label="Try the free calculator", langs="Danish and English", price_free="0 kr. – forever", price_pro="Nettoløn Pro · 29 kr. once",
    features=[("salary", "Salary after tax", "Take-home pay and where every krone goes – labour market contribution, bottom, municipal and middle tax."),
              ("compare", "All 98 municipalities", "Compare your take-home pay across every municipality at once."),
              ("chart", "Shares and ASK", "Tax on share income and the annual tax on a share savings account."),
              ("arrow", "Salary negotiation", "Find the gross salary that gives exactly the take-home pay you want."),
              ("calendar", "2026 and 2027", "The new rules with middle tax – and the 2027 rates as soon as they're known."),
              ("ruler", "Official rates", "From the Danish Ministry of Taxation and Statistics Denmark, updated automatically.")],
    free=["Salary after tax with your municipality", "2026 and 2027", "Previews of every Pro feature"],
    pro=["Share tax and share savings account", "Compare all 98 municipalities", "Exact salary negotiation", "Family Sharing"],
    faq=[("How do I restore Pro on a new phone?", "Open Settings in the app → Nettoløn Pro → Restore purchase."),
         ("Is it tax advice?", "No. Nettoløn is a guide. Your preliminary income assessment (forskudsopgørelse) on skat.dk shows your own figures."),
         ("Is there an Android version?", "Yes – it's in testing and coming to Google Play.")]),
  "da": dict(tag="Løn efter skat", short="Løn efter skat · iPhone",
    lead="Se hvad du reelt får udbetalt – med din egen kommunes skat og reglerne for 2026 og 2027. Og se hvad en lønstigning, aktier eller din aktiesparekonto betyder efter skat.",
    desc="Se hvad du reelt får udbetalt – med din kommunes skat og reglerne for 2026 og 2027.",
    bullets=["Udbetalt løn og hvor hver krone går hen", "Aktieskat og aktiesparekonto", "Sammenlign alle 98 kommuner og find lønstigningen"],
    web_label="Prøv den gratis beregner", langs="Dansk og engelsk", price_free="0 kr. – for altid", price_pro="Nettoløn Pro · 29 kr. én gang",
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
},
"barsel": {
  "en": dict(tag="Parental leave, baby diary and help in the first year", short="Leave, baby diary & help · iPhone",
    lead="Plan your Danish parental leave – then follow your baby day by day: feeds, sleep and the next nap, a first-year checklist, a memory book and calm, sourced help when you're unsure.",
    desc="Parental leave, a baby diary for feeds and sleep, and reassuring help through the first year.",
    bullets=["Baby diary: breastfeeding left/right, sleep, bottle, nappies – shared with the other parent", "Help when you're unsure: \"completely normal\" notes, sourced guides, when to call", "Your whole parental leave on one timeline, with every deadline"],
    web_label="Try the free leave calculator", langs="Danish and English", price_free="0 kr. – forever", price_pro="Barselsplan Pro · 39 kr. once",
    features=[("baby", "Baby diary", "Breastfeeding timer for left and right, sleep, bottle, pumping and nappies – one tap, also at 3 a.m."),
              ("users", "Shared with the other parent", "Both phones see every feed and nap straight away – through your own iCloud."),
              ("bell", "Help and reassurance", "\"Completely normal\" notes for the baby's age, guides on feeding, sleep and crying, and when to call 112 or the doctor."),
              ("calendar", "The first year", "A Danish checklist – health visitor, GP checks, vaccinations – that you can customise, with reminders."),
              ("photo", "Memory book and baby album", "First smile, first bath, first steps – with photos, shared as a card."),
              ("chart", "Parental leave and money", "Both parents' weeks on one timeline, every deadline, and what the leave costs after tax (Pro).")],
    free=["The baby diary, shared with the other parent", "Help tab, first-year checklist and memory book", "The whole leave plan, timeline and deadlines", "Lock Screen timer and Home Screen widget"],
    pro=["Next nap window that learns your baby's rhythm", "The week's sleep and feeds, and a summary for the health visitor", "What the leave costs, month by month", "Family Sharing – one purchase for both of you"],
    faq=[("How do we share the diary?", "Diary → the person icon → Invite the other parent. You both need an iPhone with iCloud; the data stays in your own iCloud."),
         ("Is the health guidance medical advice?", "No. It's general knowledge from the Danish Health Authority and sundhed.dk, with links to the sources. When in doubt, call your doctor or the out-of-hours doctor."),
         ("How do I restore Pro on a new phone?", "Open Settings in the app → Unlock Barselsplan Pro → Restore purchase."),
         ("Which leave rules does the app use?", "borger.dk's rules for employees with children born from 2 August 2022. Self-employed, unemployed, students, adoption and multiple births have other rules – Udbetaling Danmark decides.")]),
  "da": dict(tag="Barsel, babydagbog og hjælp i det første år", short="Barsel, babydagbog & hjælp · iPhone",
    lead="Planlæg jeres barsel – og følg så babyen dag for dag: amning, søvn og næste lur, en tjekliste for det første år, en mindebog og rolig hjælp med kilder, når I er i tvivl.",
    desc="Barsel, babydagbog med amning og søvn, og tryg hjælp gennem det første år.",
    bullets=["Babydagbog: amning venstre/højre, søvn, flaske, bleer – delt med den anden forælder", "Hjælp, når I er i tvivl: \"helt normalt\"-kort, guides med kilder, hvornår I skal ringe", "Hele barslen på én tidslinje med alle frister"],
    web_label="Prøv den gratis barselsberegner", langs="Dansk og engelsk", price_free="0 kr. – for altid", price_pro="Barselsplan Pro · 39 kr. én gang",
    features=[("baby", "Babydagbog", "Ur til amning i venstre og højre bryst, søvn, flaske, pumpning og bleer – ét tryk, også kl. 3 om natten."),
              ("users", "Delt med den anden forælder", "Begge telefoner ser hvert måltid og hver lur med det samme – gennem jeres egen iCloud."),
              ("bell", "Hjælp og tryghed", "\"Helt normalt\"-kort efter babyens alder, guides om amning, søvn og gråd, og hvornår I skal ringe 112 eller til lægen."),
              ("calendar", "Det første år", "En dansk tjekliste – sundhedsplejerske, børneundersøgelser, vaccinationer – som I selv kan tilpasse, med påmindelser."),
              ("photo", "Mindebog og babyalbum", "Første smil, første bad, første skridt – med billeder, delt som et fint kort."),
              ("chart", "Barsel og økonomi", "Begge forældres uger på én tidslinje, alle frister, og hvad barslen koster efter skat (Pro).")],
    free=["Babydagbogen, delt med den anden forælder", "Hjælp, tjekliste for første år og mindebog", "Hele barselsplanen, tidslinjen og fristerne", "Ur på låseskærmen og widget"],
    pro=["Næste lur, der lærer af jeres babys rytme", "Ugens søvn og måltider og et overblik til sundhedsplejersken", "Hvad barslen koster, måned for måned", "Familiedeling – ét køb til jer begge"],
    faq=[("Hvordan deler vi dagbogen?", "Dagbog → personikonet → Invitér den anden forælder. I skal begge have en iPhone med iCloud; data ligger i jeres egen iCloud."),
         ("Er rådene lægefaglig rådgivning?", "Nej. Det er generel viden fra Sundhedsstyrelsen og sundhed.dk med links til kilderne. Er I i tvivl, så ring til lægen eller lægevagten."),
         ("Hvordan gendanner jeg Pro på en ny telefon?", "Åbn Indstillinger i appen → Lås Barselsplan Pro op → Gendan køb."),
         ("Hvilke barselsregler bruger appen?", "borger.dk's regler for lønmodtagere med børn født fra 2. august 2022. Selvstændige, ledige, studerende, adoption og flerfødsler har andre regler – Udbetaling Danmark afgør det.")]),
},
"steka": {
  "en": dict(tag="Recipes, meal plan and a shared shopping list", short="Recipes & shopping · iPhone",
    lead="Save recipes from any website, cookbook or Instagram post. Plan the week, and the shopping list fills itself – sorted by store section and shared with everyone at home.",
    desc="Save recipes from anywhere, plan the week and shop together from one shared list.",
    bullets=["Save from any recipe site with one tap – free and unlimited", "The week's dinners on the shopping list in one tap, sorted by store section", "One list for the whole household, updated live"],
    web_label=None, langs="7 languages", price_free="0 kr. – forever", price_pro="Pro · 199 kr./year (2 weeks free), 25 kr./month or 449 kr. once",
    features=[("download", "Save from anywhere", "Any recipe website, a photo of a cookbook page or a handwritten card, or an Instagram or TikTok post."),
              ("users", "Shop together", "Share the list with your household – whoever is in the shop sees what's needed."),
              ("calendar", "Plan the week", "Put dinners on days and send the whole week to the shopping list in one tap."),
              ("list", "Sorted by store section", "Items group themselves – fruit & veg, dairy, frozen – in your store's order."),
              ("check", "Cook mode", "One step at a time in big type, with timers and the screen kept on."),
              ("spark", "Free AI chef", "\"What can I cook?\", new recipes from what you have and substitutes – with Apple Intelligence on your iPhone.")],
    free=["Unlimited recipes and web imports", "One shared shopping list", "Servings that scale every amount", "Cook mode, timers and widgets", "5 smart imports a month"],
    pro=["Week plan → shopping list in one tap", "Unlimited smart imports and AI chef", "More lists, in your store's order", "Bring your library from Paprika", "Family Sharing"],
    faq=[("Do I need an account?", "No. Your recipes are stored on your iPhone and, if you use iCloud, synced privately between your own devices."),
         ("How does sharing the list work?", "Tap Share on the list and invite people through Messages. It runs on Apple's iCloud – we never see the list."),
         ("Which sites can it import from?", "Almost every recipe site, because they publish their recipes in a standard format. Other pages can be read by the AI chef on iPhones with Apple Intelligence."),
         ("Is there an Android version?", "Not yet. Android users can get the list as a text message.")]),
  "da": dict(tag="Opskrifter, madplan og fælles indkøbsliste", short="Opskrifter & indkøb · iPhone",
    lead="Gem opskrifter fra enhver hjemmeside, kogebog eller Instagram-opslag. Planlæg ugen, så fylder indkøbslisten sig selv – sorteret efter afdeling og delt med hele husstanden.",
    desc="Gem opskrifter fra alle steder, planlæg ugen og handl ind sammen fra én fælles liste.",
    bullets=["Gem fra enhver opskriftsside med ét tryk – gratis og ubegrænset", "Ugens aftensmad på indkøbslisten med ét tryk, sorteret efter afdeling", "Én liste til hele husstanden, opdateret med det samme"],
    web_label=None, langs="7 sprog", price_free="0 kr. – for altid", price_pro="Pro · 199 kr./år (14 dage gratis), 25 kr./md. eller 449 kr. én gang",
    features=[("download", "Gem fra alle steder", "Enhver opskriftsside, et billede af en kogebogsside eller et håndskrevet kort – eller et opslag fra Instagram og TikTok."),
              ("users", "Handl sammen", "Del listen med husstanden – den, der står i butikken, kan se, hvad der mangler."),
              ("calendar", "Planlæg ugen", "Sæt aftensmad på dagene og send hele ugen til indkøbslisten med ét tryk."),
              ("list", "Sorteret efter afdeling", "Varerne grupperer sig selv – frugt & grønt, mejeri, frost – i din butiks rækkefølge."),
              ("check", "Madlavning trin for trin", "Ét trin ad gangen med stor tekst, timere og skærmen tændt."),
              ("spark", "Gratis AI-kok", "\"Hvad kan jeg lave?\", nye opskrifter ud fra det, du har, og erstatninger – med Apple Intelligence på din iPhone.")],
    free=["Ubegrænsede opskrifter og webimport", "Én delt indkøbsliste", "Antal personer, der omregner alle mængder", "Trin-for-trin, timere og widgets", "5 smart imports om måneden"],
    pro=["Madplan → indkøbsliste med ét tryk", "Ubegrænset smart import og AI-kok", "Flere lister i din butiks rækkefølge", "Flyt din samling fra Paprika", "Familiedeling"],
    faq=[("Skal jeg oprette en konto?", "Nej. Dine opskrifter gemmes på din iPhone og – hvis du bruger iCloud – synkroniseres privat mellem dine egne enheder."),
         ("Hvordan deler man listen?", "Tryk Del på listen og invitér via Beskeder. Det kører på Apples iCloud – vi ser aldrig listen."),
         ("Hvilke sider kan den hente fra?", "Næsten alle opskriftssider, fordi de udgiver opskrifterne i et fælles format. Andre sider kan AI-kokken læse på iPhones med Apple Intelligence."),
         ("Findes der en Android-version?", "Ikke endnu. Android-brugere kan få listen som en sms.")]),
},
"fribeloeb": {
  "en": dict(tag="How much can you earn on SU?", short="SU income limit · iPhone",
    lead="For students in Denmark: see your yearly income limit (fribeløb) for 2026 and 2027, how much more you can earn – and an estimate of what you'd pay back if you earn too much.",
    desc="For Danish students: how much more you can earn next to your SU before you have to pay any back.",
    bullets=["Your yearly limit from the official SU rates", "Plan month by month, including pausing SU", "A reminder before the deadline"],
    web_label="Try the free calculator", langs="Danish", price_free="0 kr. – forever", price_pro="Fribeløb Pro · 19 kr. once",
    features=[("su", "Your income limit", "Your yearly limit from SU's official rates – including children."),
              ("chart", "How much you can earn", "What's left before you have to pay SU back."),
              ("calendar", "Month by month", "Plan summer jobs, exams and opting out of SU (Pro)."),
              ("bell", "Reminder", "A nudge before the deadline for opting out of SU (Pro)."),
              ("ruler", "Official rates", "From su.dk – updated automatically."),
              ("lock", "No account", "Your numbers stay on your phone.")],
    free=["Your limit and what you can earn", "2026 and 2027", "Estimated repayment"],
    pro=["Plan month by month", "Simulate opting out of SU", "Reminder before the deadline", "Family Sharing"],
    faq=[("How do I restore Pro on a new phone?", "Open Settings in the app → Fribeløb Pro → Restore purchase."),
         ("Is this SU's own calculation?", "No. Fribeløb is a guide – SU's calculation after the year decides."),
         ("Is the app in English?", "The app is in Danish, since SU is for students in Denmark. The free web calculator is available in English.")]),
  "da": dict(tag="Hvor meget må du tjene på SU?", short="SU-fribeløb · iPhone",
    lead="Se dit årsfribeløb for 2026 og 2027, hvor meget du stadig må tjene – og et skøn over tilbagebetaling, hvis du tjener for meget.",
    desc="For studerende: hvor meget du må tjene ved siden af SU, før du skal betale tilbage.",
    bullets=["Dit årsfribeløb fra de officielle SU-satser", "Planlæg måned for måned – også med fravalg af SU", "Påmindelse før fristen"],
    web_label="Prøv den gratis beregner", langs="Dansk", price_free="0 kr. – for altid", price_pro="Fribeløb Pro · 19 kr. én gang",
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
},
}

# --- Calculators (the hand-written pages) ---
TOOLS = {
    "en": [("calculators/salary-after-tax/", "g-netto", "salary", "Salary after tax", "Danish take-home pay 2026 and 2027"),
           ("calculators/holiday-pay/", "g-holiday", "holiday", "Holiday pay", "Holiday days, holiday pay and supplement"),
           ("calculators/su-income-limit/", "g-fri", "su", "SU income limit", "How much can you earn next to SU?"),
           ("calculators/parental-leave/", "g-barsel", "baby", "Parental leave", "Split the weeks and see every deadline"),
           ("packed/", "g-packed", "pack", "Packing list", "A complete packing list in seconds")],
    "da": [("nettoloen/", "g-netto", "salary", "Løn efter skat", "Nettoløn 2026 og 2027 med din kommune"),
           ("feriepenge/", "g-holiday", "holiday", "Feriepenge", "Feriedage, feriepenge og ferietillæg"),
           ("fribeloeb/", "g-fri", "su", "SU-fribeløb", "Hvad må du tjene ved siden af SU?"),
           ("barsel/", "g-barsel", "baby", "Barselsberegner", "Fordel barslen og se alle frister"),
           ("packed/pakkeliste.html", "g-packed", "pack", "Pakkeliste", "En komplet pakkeliste på sekunder")],
}

# --- Guides: one entry per topic, each with an English and a Danish version ---
GUIDES = ["barsel", "loen", "su", "ferie"]
GUIDE_META = {
    "barsel": dict(grad="g-barsel", icon="baby", app="barsel",
        slug={"en": "parental-leave-2027", "da": "barsel-2027"},
        card={"en": ("Parental leave in Denmark 2027", "24 weeks each, 11 earmarked, parental benefit and deadlines – explained simply."),
              "da": ("Barsel 2027: sådan fungerer reglerne", "24 uger hver, 11 øremærkede, barselsdagpenge og frister – forklaret enkelt.")}),
    "loen": dict(grad="g-netto", icon="salary", app="nettoloen",
        slug={"en": "salary-after-tax-2027", "da": "loen-efter-skat-2027"},
        card={"en": ("Salary after tax in Denmark 2027", "Personal allowance, middle tax and top tax – and what you take home."),
              "da": ("Løn efter skat 2027", "Personfradrag, mellemskat og topskat – og hvad du får udbetalt.")}),
    "su": dict(grad="g-fri", icon="su", app="fribeloeb",
        slug={"en": "su-income-limit-2027", "da": "su-fribeloeb-2027"},
        card={"en": ("SU income limit 2027 explained", "How much students can earn next to SU, and what happens if you earn too much."),
              "da": ("SU-fribeløb 2027 forklaret", "Hvor meget du må tjene, og hvad der sker, hvis du tjener for meget.")}),
    "ferie": dict(grad="g-holiday", icon="holiday", app=None,
        slug={"en": "holiday-pay", "da": "feriepenge"},
        card={"en": ("Holiday pay in Denmark", "How many holiday days you earn, holiday pay vs. supplement, and when to take it."),
              "da": ("Feriepenge og ferietillæg", "Hvor mange feriedage du optjener, og hvornår ferien skal holdes.")}),
}

GUIDE_TEXT = {
"barsel": {
  "da": dict(title="Barsel 2027: sådan fungerer reglerne",
    desc="Barsel 2027 forklaret: 24 ugers barsel til hver forælder, 11 øremærkede uger, barselsdagpenge på op til 5.195 kr. om ugen og alle fristerne.",
    lead="Har I barn på vej i 2027? Her er reglerne for barsel forklaret enkelt – hvor mange uger I får, hvilke der er øremærkede, hvad barselsdagpenge giver, og hvornår arbejdet skal have besked.",
    callout=("Prøv barselsberegneren", "Fordel ugerne mellem jer og se alle jeres frister – gratis og uden login.", "Beregn barsel"),
    body="""<h2>Hvor mange uger får I?</h2>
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
<h2>Børne- og ungeydelse i 2027</h2>
<p>Når barnet er født, får I også børneydelse ("børnepenge"). Bor I sammen og har fælles forældremyndighed, får I som udgangspunkt halvdelen hver.</p>
<table><tr><th>Barnets alder</th><th class="n">2026</th><th class="n">2027</th></tr>
<tr><td>0-2 år, pr. kvartal</td><td class="n">5.370 kr.</td><td class="n">5.478 kr.</td></tr>
<tr><td>3-6 år, pr. kvartal</td><td class="n">4.248 kr.</td><td class="n">4.332 kr.</td></tr>
<tr><td>7-14 år, pr. kvartal</td><td class="n">3.342 kr.</td><td class="n">3.408 kr.</td></tr>
<tr><td>15-17 år, pr. måned</td><td class="n">1.114 kr.</td><td class="n">1.136 kr.</td></tr></table>
<p>Børneydelsen udbetales den <b>20. januar, 20. april, 20. juli og 20. oktober</b> – eller hverdagen før, hvis dagen er en weekend eller helligdag. Den sættes ned med 2 % af det, du selv tjener over 989.100 kr. i 2027.</p>
<h2>Soloforælder?</h2>
<p>Soloforældre kan søge <b>22 ekstra uger</b>, inden barnet fylder 1 år.</p>""",
    faq=[("Hvor mange ugers barsel får man i 2027?", "Hver forælder har 24 uger efter fødslen, og mor har desuden 4 uger før termin."),
         ("Hvor meget er barselsdagpenge i 2027?", "Højst 5.195 kr. om ugen før skat ved 37 timer om ugen og en månedsløn over ca. 22.512 kr."),
         ("Kan far overdrage barsel til mor?", "Ja, op til 13 uger. 11 uger er øremærket og kan ikke overdrages."),
         ("Hvornår udbetales børnepenge i 2027?", "Børneydelse udbetales 20. januar, 20. april, 20. juli og 20. oktober. Ungeydelse for 15-17-årige udbetales den 20. i hver måned."),
         ("Hvad sker der med øremærkede uger, man ikke holder?", "De går tabt. De 9 øremærkede uger skal holdes, inden barnet fylder 1 år.")]),
  "en": dict(title="Parental leave in Denmark 2027: how the rules work",
    desc="Danish parental leave (barsel) 2027 explained: 24 weeks for each parent, 11 earmarked weeks, parental benefit of up to DKK 5,195 a week and all the deadlines.",
    lead="Expecting a baby in Denmark in 2027? Here are the parental leave rules explained simply – how many weeks you get, which are earmarked, what parental benefit pays, and when to tell your employer.",
    callout=("Try the parental leave calculator", "Split the weeks between you and see every deadline – free and without login.", "Calculate leave"),
    body="""<h2>How many weeks do you get?</h2>
<p>For children born from 2 August 2022, <b>each parent has 24 weeks of leave</b> with parental benefit after the birth. The mother also has <b>4 weeks before the due date</b>. In total you can be at home for up to 52 weeks – and longer if you save weeks or agree more with your employer.</p>
<table><tr><th></th><th class="n">Mother</th><th class="n">Father/co-mother</th></tr>
<tr><td>Before the due date</td><td class="n">4 weeks</td><td class="n">–</td></tr>
<tr><td>Around the birth</td><td class="n">2 weeks</td><td class="n">2 weeks</td></tr>
<tr><td>Earmarked (before the 1st birthday)</td><td class="n">9 weeks</td><td class="n">9 weeks</td></tr>
<tr><td>Can be transferred to the other parent</td><td class="n">up to 13 weeks</td><td class="n">up to 13 weeks</td></tr>
<tr><td><b>Total after the birth</b></td><td class="n"><b>24 weeks</b></td><td class="n"><b>24 weeks</b></td></tr></table>
<h2>What is earmarked leave?</h2>
<p><b>11 of each parent's weeks can't be transferred</b>: 2 weeks around the birth and 9 weeks that must be taken before the child turns 1. If you don't take them, they're lost. The rest – up to 13 weeks – you can freely give to each other.</p>
<p>The mother must also take the first 2 weeks after the birth. The father or co-mother usually takes their 2 weeks within the first 10 weeks.</p>
<h2>How much is parental benefit in 2027?</h2>
<p>Parental benefit (barselsdagpenge) is at most <b>DKK 5,195 a week before tax</b> in 2027 (DKK 5,085 in 2026). You get the full amount if you work 37 hours a week and earn more than about <b>DKK 22,512 a month</b>. If you earn less, you get a lower amount based on your hourly pay.</p>
<p>Many collective agreements give <b>full pay</b> for part of the leave – then your employer pays salary instead of benefit. Check your contract or collective agreement.</p>
{callout}
<h2>Can you save leave for later?</h2>
<p>Yes. Up to <b>5 weeks can be saved</b> without the employer's agreement and taken in one go until the child turns 9 – for example for the school start. With an agreement you can save more.</p>
<h2>When must your employer be told?</h2>
<ul><li><b>Mother:</b> at least 3 months before the due date – about the due date and leave before the birth.</li>
<li><b>Father/co-mother:</b> at least 4 weeks before the due date – about leave in the first 10 weeks.</li>
<li><b>Both:</b> within 6 weeks of the birth – about how the rest of the leave will be taken.</li></ul>
<p>Parental benefit is applied for on borger.dk (Min barsel) no later than 8 weeks after your pay stops.</p>
<h2>Child benefit in 2027</h2>
<p>Once the child is born, you also get child benefit (børneydelse, or "børnepenge"). If you live together and share custody, each parent normally gets half.</p>
<table><tr><th>Child's age</th><th class="n">2026</th><th class="n">2027</th></tr>
<tr><td>0–2 years, per quarter</td><td class="n">DKK 5,370</td><td class="n">DKK 5,478</td></tr>
<tr><td>3–6 years, per quarter</td><td class="n">DKK 4,248</td><td class="n">DKK 4,332</td></tr>
<tr><td>7–14 years, per quarter</td><td class="n">DKK 3,342</td><td class="n">DKK 3,408</td></tr>
<tr><td>15–17 years, per month</td><td class="n">DKK 1,114</td><td class="n">DKK 1,136</td></tr></table>
<p>It's paid on <b>20 January, 20 April, 20 July and 20 October</b> – or the weekday before if that's a weekend or public holiday. It's reduced by 2 % of what you yourself earn above DKK 989,100 in 2027.</p>
<h2>Single parent?</h2>
<p>Single parents can apply for <b>22 extra weeks</b> before the child turns 1.</p>""",
    faq=[("How much parental leave do you get in Denmark in 2027?", "Each parent has 24 weeks after the birth, and the mother also has 4 weeks before the due date."),
         ("How much is Danish parental benefit in 2027?", "At most DKK 5,195 a week before tax at 37 hours a week and a monthly salary above about DKK 22,512."),
         ("Can the father transfer leave to the mother?", "Yes, up to 13 weeks. 11 weeks are earmarked and can't be transferred."),
         ("What happens to earmarked weeks you don't take?", "They're lost. The 9 earmarked weeks must be taken before the child turns 1.")]),
},
"loen": {
  "da": dict(title="Løn efter skat 2027: sådan regnes det",
    desc="Løn efter skat 2027: AM-bidrag, personfradrag på 55.700 kr., bundskat, mellemskat og topskat – forklaret med eksempler.",
    lead="Hvad får du reelt udbetalt i 2027? Her er skatterne og fradragene, der afgør din løn efter skat – og hvordan du regner det ud for din egen kommune.",
    callout=("Beregn din løn efter skat", "Med din egen kommune, pension og fradrag – for 2026 og 2027.", "Beregn løn"),
    body="""<h2>Sådan regnes din løn efter skat</h2>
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
<p>Grænserne gælder den personlige indkomst efter AM-bidrag pr. år. 2027-satserne kan stadig blive ændret ved ny lov.</p>
<h2>Pension og fradrag: grænserne for 2027</h2>
<table><tr><th></th><th class="n">2026</th><th class="n">2027</th></tr>
<tr><td>Ratepension, højst pr. år</td><td class="n">68.700 kr.</td><td class="n">70.700 kr.</td></tr>
<tr><td>Aldersopsparing, højst pr. år</td><td class="n">9.900 kr.</td><td class="n">10.200 kr.</td></tr>
<tr><td>Aldersopsparing de sidste 7 år før folkepension</td><td class="n">64.200 kr.</td><td class="n">66.000 kr.</td></tr>
<tr><td>Jobfradrag, maks.</td><td class="n">3.100 kr.</td><td class="n">3.200 kr.</td></tr>
<tr><td>Ekstra beskæftigelsesfradrag til enlige forsørgere, maks.</td><td class="n">50.600 kr.</td><td class="n">52.000 kr.</td></tr>
<tr><td>Fagforening, maks.</td><td class="n">7.000 kr.</td><td class="n">7.000 kr.</td></tr>
<tr><td>Servicefradrag (BoligJob), maks.</td><td class="n">18.300 kr.</td><td class="n">18.800 kr.</td></tr></table>
<h2>Hvad er mellemskat?</h2>
<p>Mellemskat er en ny skat fra 2026 på <b>7,5 %</b> af indkomsten over <b>659.900 kr.</b> i 2027. Topskatten på yderligere 7,5 % gælder over <b>800.500 kr.</b> I kommuner med høj skat nedsættes mellemskatten af skatteloftet på 44,57 %.</p>
<h2>Eksempel</h2>
<p>Med <b>40.000 kr. om måneden</b> før skat, 4 % egen pension og ATP i Københavns Kommune giver Nettoløn-beregneren ca. <b>25.661 kr. udbetalt om måneden</b> i 2027. Din kommune, kirkeskat og fradrag ændrer tallet – prøv selv nedenfor.</p>
{callout}
<h2>Hvorfor passer det ikke helt med lønsedlen?</h2>
<p>Lønsedlen bygger på din forskudsopgørelse med dine egne fradrag, fx befordring, renter og fagforening. En beregner viser niveauet – din forskudsopgørelse på skat.dk viser dine egne tal.</p>""",
    faq=[("Hvad er personfradraget i 2027?", "55.700 kr. (54.100 kr. i 2026)."),
         ("Hvornår betaler man mellemskat i 2027?", "Af indkomst efter AM-bidrag over 659.900 kr. om året. Satsen er 7,5 %."),
         ("Hvornår betaler man topskat i 2027?", "Af indkomst over 800.500 kr. om året – 7,5 % oveni mellemskatten."),
         ("Hvad er maks. for ratepension i 2027?", "70.700 kr. om året (68.700 kr. i 2026)."),
         ("Hvor meget er AM-bidraget?", "8 % af lønnen, trukket før alle andre skatter.")]),
  "en": dict(title="Salary after tax in Denmark 2027: how it's calculated",
    desc="Danish salary after tax 2027: labour market contribution, a personal allowance of DKK 55,700, bottom tax, middle tax and top tax – explained with an example.",
    lead="What will you actually be paid in Denmark in 2027? Here are the taxes and deductions that decide your take-home pay – and how to work it out for your own municipality.",
    callout=("Calculate your salary after tax", "With your own municipality, pension and deductions – for 2026 and 2027.", "Calculate"),
    body="""<h2>How your salary after tax is calculated</h2>
<ol><li>The <b>labour market contribution (AM-bidrag) of 8 %</b> is deducted from your pay (after your own pension and ATP).</li>
<li>The <b>personal allowance</b> is tax-free – <b>DKK 55,700</b> in 2027 (DKK 54,100 in 2026).</li>
<li><b>Bottom tax of 12.01 %</b> and <b>municipal tax</b> (and church tax if you're a member) are paid on the rest.</li>
<li>The <b>employment deduction</b> (12.75 %, at most DKK 65,200 in 2027) and the job deduction lower the municipal tax.</li>
<li>High earners also pay <b>middle tax</b> and <b>top tax</b>.</li></ol>
<h2>The rates for 2026 and 2027</h2>
<table><tr><th></th><th class="n">2026</th><th class="n">2027</th></tr>
<tr><td>Labour market contribution</td><td class="n">8 %</td><td class="n">8 %</td></tr>
<tr><td>Personal allowance</td><td class="n">DKK 54,100</td><td class="n">DKK 55,700</td></tr>
<tr><td>Bottom tax</td><td class="n">12.01 %</td><td class="n">12.01 %</td></tr>
<tr><td>Middle tax (7.5 %) above</td><td class="n">DKK 641,200</td><td class="n">DKK 659,900</td></tr>
<tr><td>Top tax (7.5 %) above</td><td class="n">DKK 777,900</td><td class="n">DKK 800,500</td></tr>
<tr><td>Top-top tax (5 %) above</td><td class="n">DKK 2,592,700</td><td class="n">DKK 2,668,200</td></tr>
<tr><td>Employment deduction, max.</td><td class="n">DKK 63,300</td><td class="n">DKK 65,200</td></tr></table>
<p>The thresholds apply to personal income after the labour market contribution per year. The 2027 rates can still be changed by new legislation.</p>
<h2>Pension and deductions: the 2027 limits</h2>
<table><tr><th></th><th class="n">2026</th><th class="n">2027</th></tr>
<tr><td>Instalment pension (ratepension), max. per year</td><td class="n">DKK 68,700</td><td class="n">DKK 70,700</td></tr>
<tr><td>Old-age savings (aldersopsparing), max. per year</td><td class="n">DKK 9,900</td><td class="n">DKK 10,200</td></tr>
<tr><td>Old-age savings in the last 7 years before state pension</td><td class="n">DKK 64,200</td><td class="n">DKK 66,000</td></tr>
<tr><td>Job deduction, max.</td><td class="n">DKK 3,100</td><td class="n">DKK 3,200</td></tr>
<tr><td>Extra employment deduction for single parents, max.</td><td class="n">DKK 50,600</td><td class="n">DKK 52,000</td></tr>
<tr><td>Union fees, max.</td><td class="n">DKK 7,000</td><td class="n">DKK 7,000</td></tr>
<tr><td>Home services (BoligJob), max.</td><td class="n">DKK 18,300</td><td class="n">DKK 18,800</td></tr></table>
<h2>What is the middle tax?</h2>
<p>Middle tax (mellemskat) is a new tax from 2026 of <b>7.5 %</b> on income above <b>DKK 659,900</b> in 2027. Top tax of a further 7.5 % applies above <b>DKK 800,500</b>. In high-tax municipalities the middle tax is reduced by the tax ceiling of 44.57 %.</p>
<h2>Example</h2>
<p>With <b>DKK 40,000 a month</b> before tax, 4 % own pension and ATP in Copenhagen Municipality, the Nettoløn calculator gives about <b>DKK 25,661 paid out per month</b> in 2027. Your municipality, church tax and deductions change the figure – try it yourself below.</p>
{callout}
<h2>Why doesn't it match my payslip exactly?</h2>
<p>Your payslip is based on your preliminary income assessment (forskudsopgørelse) with your own deductions, such as commuting, interest and union fees. A calculator shows the level – your assessment on skat.dk shows your own figures.</p>""",
    faq=[("What is the personal allowance in Denmark in 2027?", "DKK 55,700 (DKK 54,100 in 2026)."),
         ("When do you pay middle tax in 2027?", "On income after the labour market contribution above DKK 659,900 a year. The rate is 7.5 %."),
         ("When do you pay top tax in 2027?", "On income above DKK 800,500 a year – 7.5 % on top of the middle tax."),
         ("What is the maximum for a Danish ratepension in 2027?", "DKK 70,700 a year (DKK 68,700 in 2026)."),
         ("How much is the labour market contribution?", "8 % of your pay, deducted before all other taxes.")]),
},
"su": {
  "da": dict(title="Fribeløb SU 2027: så meget må du tjene",
    desc="SU-fribeløb 2027: 21.351 kr. om måneden med SU, 24.282 kr. ved fravalg – og hvad der sker, hvis du tjener for meget.",
    lead="Hvor meget må du tjene ved siden af SU i 2027? Her er fribeløbene, hvordan de regnes, og hvad du kan gøre, hvis du er ved at tjene for meget.",
    callout=("Beregn dit fribeløb", "Se hvor meget du stadig må tjene i 2026 og 2027 – gratis og uden login.", "Beregn fribeløb"),
    body="""<h2>Fribeløbene i 2027</h2>
<p>Dit fribeløb afhænger af, hvilke måneder du får SU. Det regnes af din indkomst <b>efter AM-bidrag, men før skat</b>.</p>
<table><tr><th>Måned</th><th class="n">2026</th><th class="n">2027</th></tr>
<tr><td>Måned med SU</td><td class="n">20.749 kr.</td><td class="n">21.351 kr.</td></tr>
<tr><td>Måned hvor SU er fravalgt</td><td class="n">23.598 kr.</td><td class="n">24.282 kr.</td></tr>
<tr><td>Måned uden ret til SU</td><td class="n">45.420 kr.</td><td class="n">46.737 kr.</td></tr>
<tr><td>Tillæg pr. barn under 18 (pr. år)</td><td class="n">34.129 kr.</td><td class="n">35.119 kr.</td></tr></table>
<p>Tallene gælder videregående uddannelser. På en ungdomsuddannelse er fribeløbet i måneder med SU <b>16.926 kr.</b> i 2027.</p>
<h2>Hvad svarer det til i løn?</h2>
<p>21.351 kr. efter AM-bidrag svarer til en løn på ca. <b>23.200 kr. om måneden</b> før AM-bidrag og skat. Med SU alle 12 måneder i 2027 er dit årsfribeløb <b>256.212 kr.</b> – ca. 278.500 kr. i løn. Det er hele årets indkomst, der tæller, så en god sommer kan udlignes af stille måneder.</p>
<h2>Hvad tæller med?</h2>
<ul><li><b>Tæller med:</b> løn, feriepenge, dagpenge, honorarer, legater og renter.</li>
<li><b>Tæller ikke med:</b> selve din SU, SU-lån, ATP og din kærestes eller ægtefælles indkomst.</li></ul>
<p>Almindelige skattefradrag, fx for befordring, sænker ikke den indkomst, SU regner med.</p>
<h2>Hvad sker der, hvis du tjener for meget?</h2>
<p>Du skal betale SU tilbage <b>krone for krone</b> for det, du har tjent over fribeløbet – dog højst den SU og det SU-lån, du har fået i året. Skal du betale mere end én måneds SU for udeboende plus én måneds SU-lån tilbage (<b>11.500 kr.</b> i 2027), kommer der et <b>tillæg på 7 %</b> oveni.</p>
<table><tr><th>Du tjener for meget</th><th class="n">Du betaler tilbage</th></tr>
<tr><td>5.000 kr.</td><td class="n">5.000 kr.</td></tr>
<tr><td>10.000 kr.</td><td class="n">10.000 kr.</td></tr>
<tr><td>20.000 kr.</td><td class="n">21.400 kr.</td></tr></table>
<p>SU regner det ud fra dine skatteoplysninger. Du får normalt besked mellem april og august året efter.</p>
{callout}
<h2>Fravælg SU og tjen mere</h2>
<p>Fravælger du SU i en måned i minSU, regnes måneden med det højere fribeløb (24.282 kr. i 2027), og du gemmer månedens klip til senere. Det kan betale sig i måneder med sommerjob eller meget arbejde. </p>
<p><b>Fristen er den 15. i måneden før.</b> Vil du fravælge SU for juli, skal du altså gøre det senest den 15. juni. Du kan aldrig fravælge SU bagud i tid, heller ikke hvis du opdager, at du har tjent for meget. Et fravalg stopper også SU-lånet den måned.</p>
<h2>Gode råd</h2>
<ul><li>Hold øje med din indkomst hen over året – ikke kun måned for måned.</li>
<li>Har du børn, hæves fribeløbet med 35.119 kr. pr. barn i 2027.</li>
<li>Er du i tvivl, så tjek din indkomst og dine muligheder på su.dk og i minSU.</li></ul>""",
    faq=[("Hvor meget må man tjene på SU i 2027?", "21.351 kr. om måneden efter AM-bidrag med SU – 256.212 kr. for et helt år med SU."),
         ("Er fribeløbet før eller efter skat?", "Det regnes af indkomsten efter AM-bidrag, men før skat."),
         ("Hvad koster det at tjene for meget?", "Du betaler SU tilbage krone for krone for beløbet over fribeløbet, højst den SU og det SU-lån du har fået. Er det over 11.500 kr. i 2027, kommer der 7 % i tillæg."),
         ("Kan man fravælge SU for at tjene mere?", "Ja. En måned med fravalgt SU har et fribeløb på 24.282 kr. i 2027, og du gemmer klippet. Fristen er den 15. i måneden før."),
         ("Tæller feriepenge med i fribeløbet?", "Ja. Feriepenge, der beskattes i året, tæller med ligesom løn.")]),
  "en": dict(title="SU income limit 2027: how much can you earn?",
    desc="The SU income limit (fribeløb) 2027: DKK 21,351 a month with SU, DKK 24,282 when opted out – and what happens if you earn too much.",
    lead="How much can you earn next to the Danish student grant (SU) in 2027? Here are the income limits, how they're counted, and what you can do if you're about to earn too much.",
    callout=("Calculate your income limit", "See how much more you can earn in 2026 and 2027 – free and without login.", "Calculate"),
    body="""<h2>The income limits in 2027</h2>
<p>Your income limit (fribeløb) depends on which months you receive SU. It's counted on your income <b>after the labour market contribution, but before tax</b>.</p>
<table><tr><th>Month</th><th class="n">2026</th><th class="n">2027</th></tr>
<tr><td>Month with SU</td><td class="n">DKK 20,749</td><td class="n">DKK 21,351</td></tr>
<tr><td>Month with SU opted out</td><td class="n">DKK 23,598</td><td class="n">DKK 24,282</td></tr>
<tr><td>Month without SU entitlement</td><td class="n">DKK 45,420</td><td class="n">DKK 46,737</td></tr>
<tr><td>Extra per child under 18 (per year)</td><td class="n">DKK 34,129</td><td class="n">DKK 35,119</td></tr></table>
<p>The figures are for higher education. In upper secondary and vocational education the limit in months with SU is <b>DKK 16,926</b> in 2027.</p>
<h2>What is that in salary?</h2>
<p>DKK 21,351 after the labour market contribution equals a salary of about <b>DKK 23,200 a month</b> before contribution and tax. With SU all 12 months in 2027, your yearly limit is <b>DKK 256,212</b> – about DKK 278,500 in salary. The whole year's income counts, so a good summer can be evened out by quiet months.</p>
<h2>What counts?</h2>
<ul><li><b>Counts:</b> salary, holiday pay, unemployment benefit, fees, grants and interest.</li>
<li><b>Doesn't count:</b> your SU itself, SU loans, ATP and your partner's income.</li></ul>
<p>Ordinary tax deductions, such as commuting, don't lower the income SU looks at.</p>
<h2>What happens if you earn too much?</h2>
<p>You pay SU back <b>krone for krone</b> for what you earned above the limit – at most the SU and SU loans you received that year. If you owe more than one month's SU for living away from home plus one month's SU loan (<b>DKK 11,500</b> in 2027), a <b>7 % surcharge</b> is added.</p>
<table><tr><th>You earn too much</th><th class="n">You pay back</th></tr>
<tr><td>DKK 5,000</td><td class="n">DKK 5,000</td></tr>
<tr><td>DKK 10,000</td><td class="n">DKK 10,000</td></tr>
<tr><td>DKK 20,000</td><td class="n">DKK 21,400</td></tr></table>
<p>SU works it out from your tax information. You normally hear between April and August the year after.</p>
{callout}
<h2>Opt out of SU and earn more</h2>
<p>If you opt out of SU for a month in minSU, that month counts with the higher limit (DKK 24,282 in 2027), and you save the month's grant for later. That can pay off in months with a summer job or a lot of work. </p>
<p><b>The deadline is the 15th of the month before.</b> To opt out for July, do it by 15 June. You can never opt out backwards in time, even if you find out you earned too much. Opting out also stops your SU loan that month.</p>
<h2>Good advice</h2>
<ul><li>Keep an eye on your income across the year – not just month by month.</li>
<li>If you have children, the limit rises by DKK 35,119 per child in 2027.</li>
<li>If in doubt, check your income and options on su.dk and in minSU.</li></ul>""",
    faq=[("How much can you earn on SU in 2027?", "DKK 21,351 a month after the labour market contribution with SU – DKK 256,212 for a full year with SU."),
         ("Is the income limit before or after tax?", "It's counted on income after the labour market contribution, but before tax."),
         ("What does it cost to earn too much?", "You pay SU back krone for krone for the amount above the limit, at most the SU and SU loans you received. If that is more than DKK 11,500 in 2027, a 7 % surcharge is added."),
         ("Can you opt out of SU to earn more?", "Yes. A month with SU opted out has a limit of DKK 24,282 in 2027, and you save the month's grant. The deadline is the 15th of the month before."),
         ("Does holiday pay count towards the SU income limit?", "Yes. Holiday pay taxed during the year counts just like salary.")]),
},
"ferie": {
  "da": dict(title="Feriepenge og ferietillæg 2027: regler og eksempler",
    desc="Hvor mange feriedage optjener du pr. måned, hvad får du i feriepenge eller ferietillæg – og hvad sker der med ferie, du ikke når at holde? Med eksempler.",
    lead="Du optjener 2,08 feriedage om måneden. Enten får du løn under ferien plus 1 % i ferietillæg, eller også får du 12,5 % i feriepenge. Her er reglerne med eksempler.",
    callout=("Beregn dine feriepenge", "Feriedage, feriepenge og ferietillæg – gratis og uden login.", "Beregn ferie"),
    body="""<h2>Feriedage pr. måned</h2>
<p>Du optjener <b>2,08 feriedage pr. måned</b>, uanset om du arbejder fuld tid eller deltid. Et helt ferieår giver <b>25 dage (5 uger)</b>. Du kan holde ferien, så snart den er optjent.</p>
<table><tr><th>Måneder ansat</th><th class="n">Optjente feriedage</th></tr>
<tr><td>1 måned</td><td class="n">2,08</td></tr>
<tr><td>3 måneder</td><td class="n">6,24</td></tr>
<tr><td>6 måneder</td><td class="n">12,48</td></tr>
<tr><td>9 måneder</td><td class="n">18,72</td></tr>
<tr><td>12 måneder</td><td class="n">25</td></tr></table>
<p>Vil du holde ferie, før du har optjent den, kan du aftale <b>ferie på forskud</b> med din arbejdsgiver.</p>
{callout}
<h2>Ferietillæg eller feriepenge?</h2>
<table><tr><th></th><th>Løn under ferie</th><th>Feriepenge</th></tr>
<tr><td>Hvem</td><td>Typisk månedslønnede</td><td>Typisk timelønnede</td></tr>
<tr><td>Du får</td><td>Normal løn + 1 % i ferietillæg</td><td>12,5 % af lønnen</td></tr></table>
<ul><li><b>Ferietillæg:</b> 35.000 kr. om måneden giver <b>4.200 kr.</b> på et år.</li>
<li><b>Feriepenge:</b> 25.000 kr. om måneden giver <b>37.500 kr.</b> på et år, eller 1.500 kr. pr. feriedag.</li></ul>
<p>Beløbene er før skat. Din overenskomst kan give mere, fx et højere ferietillæg eller en 6. ferieuge.</p>
<h2>Hvornår får du ferietillægget?</h2>
<p>Ferietillægget er 1 % af din løn fra 1. september til 31. august. Det kommer enten sammen med ferien eller i to dele: med lønnen i <b>maj</b> for de første 9 måneder og i <b>august</b> for de sidste 3. I eksemplet ovenfor er det 3.150 kr. i maj og 1.050 kr. i august.</p>
<h2>Ferieberettiget løn på lønsedlen</h2>
<p>Den ferieberettigede løn er det beløb, dine 12,5 % regnes af. Den opgøres <b>før AM-bidrag og skat</b> og er derfor ofte højere end det, du får udbetalt.</p>
<ul><li><b>Tæller med:</b> løn, tillæg, overarbejde, værdien af fx firmabil og telefon og dit eget pensionsbidrag.</li>
<li><b>Tæller ikke med:</b> diæter, feriepenge, løn under ferie og ferietillæg.</li></ul>
<h2>Lav dit eget ferieregnskab</h2>
<p>Gang antallet af måneder siden 1. september med 2,08, og træk de dage fra, du har holdt. Har du været ansat fra 1. september til 31. december, har du optjent 8,32 dage. Har du holdt 5 af dem, har du <b>3,32 dage</b> tilbage. Husk også dage, du har med fra året før.</p>
<h2>Hvornår skal ferien holdes?</h2>
<p>Ferie, du optjener fra <b>1. september til 31. august</b>, skal holdes inden <b>31. december</b> efter ferieårets slutning. Du har altså 16 måneder til det. Hovedferien på 3 uger i træk ligger mellem 1. maj og 30. september.</p>
<h2>Hvad sker der med ferie, du ikke når?</h2>
<p>Det gælder den del af ferien, der ligger <b>ud over 4 uger</b> – altså den 5. ferieuge:</p>
<ul><li><b>Overfør den.</b> Op til 1 uge kan flyttes til næste år, hvis du og din arbejdsgiver aftaler det skriftligt senest 31. december.</li>
<li><b>Få den udbetalt.</b> Efter 31. december kan du selv bestille pengene. Har du været ansat på fuld tid samme sted i hele perioden, bliver de udbetalt automatisk senest 31. marts.</li></ul>
<p>Bliver du syg, før ferien begynder, kan du udskyde den. Bliver du syg undervejs, kan du have ret til erstatningsferie, men normalt først efter 5 sygedage. Meld dig syg med det samme, og få en lægeerklæring.</p>
<h2>Når du skifter job</h2>
<p>Feriepenge fra et tidligere job bestiller du i "Se og bestil feriepenge" på borger.dk, når du holder ferien.</p>
<p><small>Kilde: <a href="https://www.borger.dk/arbejde-dagpenge-ferie/Oversigt-ferie/loenmodtager-og-ferie">borger.dk om ferie</a> og <a href="https://www.borger.dk/arbejde-dagpenge-ferie/Oversigt-ferie/loenmodtager-og-ferie/ferie-du-ikke-har-holdt">ferie, du ikke har holdt</a>, læst 25. december 2026. Din overenskomst kan have andre regler.</small></p>""",
    faq=[("Hvor mange feriedage optjener man pr. måned?", "2,08 dage. Det giver 25 dage på et helt ferieår, også på deltid."),
         ("Hvor meget er feriepenge?", "12,5 % af din løn før AM-bidrag og skat, hvis du ikke får løn under ferie."),
         ("Hvad er ferietillæg?", "Mindst 1 % af din løn i ferieåret oven i den normale løn under ferien, medmindre din overenskomst siger noget andet. Med 35.000 kr. om måneden er det 4.200 kr. om året før skat."),
         ("Hvornår skal ferien holdes?", "Ferie optjent fra 1. september til 31. august skal holdes inden 31. december samme år, som ferieåret slutter."),
         ("Kan jeg få den 5. ferieuge udbetalt?", "Ja. Efter 31. december kan du bestille pengene for ferie ud over 4 uger, som du ikke har holdt eller overført.")]),
  "en": dict(title="Holiday pay in Denmark 2027: rules and examples",
    desc="How many holiday days you earn a month in Denmark, what you get in holiday pay or holiday supplement, and what happens to days you don't take. With examples.",
    lead="You earn 2.08 holiday days a month in Denmark. You either get your normal pay during holidays plus a 1 % supplement, or 12.5 % in holiday pay. Here are the rules, with examples.",
    callout=("Calculate your holiday pay", "Holiday days, holiday pay and supplement – free and without login.", "Calculate"),
    body="""<h2>Holiday days per month</h2>
<p>You earn <b>2.08 holiday days per month</b>, whether you work full time or part time. A full holiday year gives <b>25 days (5 weeks)</b>. You can take the days as soon as you've earned them.</p>
<table><tr><th>Months employed</th><th class="n">Days earned</th></tr>
<tr><td>1 month</td><td class="n">2.08</td></tr>
<tr><td>3 months</td><td class="n">6.24</td></tr>
<tr><td>6 months</td><td class="n">12.48</td></tr>
<tr><td>9 months</td><td class="n">18.72</td></tr>
<tr><td>12 months</td><td class="n">25</td></tr></table>
<p>New in the job? You can agree with your employer to take <b>holiday in advance</b>, before you've earned it.</p>
{callout}
<h2>Holiday supplement or holiday pay?</h2>
<table><tr><th></th><th>Paid holiday</th><th>Holiday pay (feriepenge)</th></tr>
<tr><td>Who</td><td>Typically monthly paid</td><td>Typically hourly paid</td></tr>
<tr><td>You get</td><td>Normal pay + a 1 % supplement (ferietillæg)</td><td>12.5 % of your pay</td></tr></table>
<ul><li><b>Supplement:</b> DKK 35,000 a month gives <b>DKK 4,200</b> for a year.</li>
<li><b>Holiday pay:</b> DKK 25,000 a month gives <b>DKK 37,500</b> for a year, or DKK 1,500 per holiday day.</li></ul>
<p>The amounts are before tax. Your collective agreement may give more, such as a higher supplement or a 6th holiday week.</p>
<h2>When is the supplement paid?</h2>
<p>The supplement is 1 % of your pay from 1 September to 31 August. It comes either with your holiday or in two parts: with your <b>May</b> pay for the first 9 months and your <b>August</b> pay for the last 3. In the example above that's DKK 3,150 in May and DKK 1,050 in August.</p>
<h2>"Ferieberettiget løn" on your payslip</h2>
<p>This is the pay your 12.5 % is calculated from. It's <b>before labour market contribution and tax</b>, so it's often higher than what you're paid out.</p>
<ul><li><b>Included:</b> pay, supplements, overtime, the value of benefits such as a company car or phone, and your own pension contribution.</li>
<li><b>Not included:</b> travel allowances, holiday pay, pay during holidays and the holiday supplement.</li></ul>
<h2>When must the holiday be taken?</h2>
<p>Holiday earned from <b>1 September to 31 August</b> must be taken by <b>31 December</b> after the holiday year ends, so you have 16 months in all. The main holiday of 3 weeks in a row falls between 1 May and 30 September.</p>
<h2>What happens to days you don't take?</h2>
<p>This is about the part of your holiday <b>beyond 4 weeks</b>, the 5th week:</p>
<ul><li><b>Carry it over.</b> Up to 1 week can move to the next year if you and your employer agree in writing by 31 December.</li>
<li><b>Have it paid out.</b> After 31 December you can request the money yourself. If you worked full time for the same employer for the whole period, it's paid automatically by 31 March.</li></ul>
<p>If you fall ill before your holiday starts, you can postpone it. If you fall ill during it, you may be entitled to replacement days, but normally only after 5 sick days. Report it straight away and get a doctor's certificate.</p>
<h2>When you change jobs or leave Denmark</h2>
<p>You request holiday pay from a previous job in "Se og bestil feriepenge" on borger.dk when you take the holiday. If you stop working in Denmark and move abroad, there are special rules for having it paid out. Check <a href="https://www.borger.dk/arbejde-dagpenge-ferie/Oversigt-ferie/udland-og-ferie">borger.dk (in Danish)</a> before you go.</p>
<p><small>Source: <a href="https://www.borger.dk/arbejde-dagpenge-ferie/Oversigt-ferie/loenmodtager-og-ferie">borger.dk on holiday</a> (in Danish), read 25 December 2026. Your collective agreement may have other rules.</small></p>""",
    faq=[("How many holiday days do you earn per month in Denmark?", "2.08 days. That's 25 days in a full holiday year, also if you work part time."),
         ("How much is holiday pay in Denmark?", "12.5 % of your pay before labour market contribution and tax, if you're not paid during holidays."),
         ("What is the holiday supplement?", "At least 1 % of your pay for the holiday year on top of normal pay during holidays, unless your collective agreement says otherwise. At DKK 35,000 a month that's DKK 4,200 a year before tax."),
         ("When must the holiday be taken?", "Holiday earned from 1 September to 31 August must be taken by 31 December in the year the holiday year ends."),
         ("Can the 5th holiday week be paid out?", "Yes. After 31 December you can request the money for holiday beyond 4 weeks that you haven't taken or carried over.")]),
},
}

# --- Privacy policies ---
PRIVACY = {
"steka": {
  "en": dict(updated="23 December 2026", body="""<p>Steka is a recipe, meal-plan and shopping-list app made by Nyfjord, Denmark. In short: <strong>we don't collect, sell or see your data.</strong> There is no account, no server of ours, no analytics and no tracking.</p>
<h2>Data stored on your device and in your iCloud</h2><p>Recipes, photos, notes, meal plans and shopping lists are stored on your iPhone. If you're signed in to iCloud, they're synced privately between your own devices through Apple's iCloud, under Apple's privacy policy. We can't read them.</p>
<h2>Sharing a list</h2><p>If you invite someone to your shopping list, Apple's iCloud shares it with the people you choose. Only they can see it, and you can stop sharing at any time.</p>
<h2>Importing recipes</h2><p>When you import a recipe, your iPhone fetches the page you chose directly from that website (or, for TikTok, its public link preview) – like opening it in Safari. Photos are read on your phone. Nothing is sent to us.</p>
<h2>AI features</h2><p>The AI chef, smart import and substitutes use Apple Intelligence on your iPhone. Your text and photos are processed on the device and are not uploaded.</p>
<h2>Finding recipes online</h2><p>To search recipes from other sites, the app downloads a public list of recipe titles and links from nyfjord.com – the same file for everyone, so your searches stay on your phone. Opening a result fetches that recipe directly from its own website. Titles in other languages are translated on your iPhone with Apple's translation, which works offline.</p>
<h2>Other connections</h2><p>The app downloads a public settings file for partner links (nyfjord.com/affiliates.json). Partner links are marked "Ad"; if you buy, we may earn a commission at no extra cost to you.</p>
<h2>Purchases</h2><p>Steka Pro is sold through Apple's App Store, which handles payment. The app only receives confirmation that the purchase is active.</p>"""),
  "da": dict(updated="23. december 2026", body="""<p>Steka er en app til opskrifter, madplan og indkøbsliste lavet af Nyfjord, Danmark. Kort sagt: <strong>vi indsamler, sælger og ser ikke dine data.</strong> Der er ingen konto, ingen server hos os, ingen statistik og ingen sporing.</p>
<h2>Data på din enhed og i din iCloud</h2><p>Opskrifter, billeder, noter, madplaner og indkøbslister gemmes på din iPhone. Er du logget ind på iCloud, synkroniseres de privat mellem dine egne enheder via Apples iCloud efter Apples privatlivspolitik. Vi kan ikke læse dem.</p>
<h2>Deling af en liste</h2><p>Inviterer du nogen til din indkøbsliste, deler Apples iCloud den med de personer, du vælger. Kun de kan se den, og du kan stoppe delingen når som helst.</p>
<h2>Import af opskrifter</h2><p>Når du henter en opskrift, henter din iPhone den side, du har valgt, direkte fra hjemmesiden (eller for TikTok dens offentlige link-forhåndsvisning) – ligesom når du åbner den i Safari. Billeder læses på telefonen. Intet sendes til os.</p>
<h2>AI-funktioner</h2><p>AI-kokken, smart import og erstatninger bruger Apple Intelligence på din iPhone. Din tekst og dine billeder behandles på enheden og uploades ikke.</p>
<h2>Find opskrifter på nettet</h2><p>For at søge i opskrifter fra andre sider henter appen en offentlig liste med opskriftstitler og links fra nyfjord.com – den samme fil for alle, så dine søgninger bliver på din telefon. Åbner du et resultat, hentes opskriften direkte fra dens egen hjemmeside. Titler på andre sprog oversættes på din iPhone med Apples oversættelse, som virker uden net.</p>
<h2>Andre forbindelser</h2><p>Appen henter en offentlig indstillingsfil til partnerlinks (nyfjord.com/affiliates.json). Partnerlinks er markeret "Reklame"; køber du, kan vi få provision uden ekstra udgift for dig.</p>
<h2>Køb</h2><p>Steka Pro sælges via Apples App Store, som håndterer betalingen. Appen får kun besked om, at købet er aktivt.</p>"""),
},
"packed": {
  "en": dict(updated="5 December 2026", body="""<p>Packed is a packing-list app made by Nyfjord, Denmark. <strong>Packed collects no data at all.</strong> Your lists are stored only on your phone. There is no account, no server, no analytics and no tracking. The app only downloads a public settings file for partner links (nyfjord.com/affiliates.json) and talks to Apple or Google Play for purchases – nothing about you is sent.</p>
<h2>Partner links</h2><p>Some items can be bought on Amazon through a partner link marked "Ad". If you buy, we may earn a commission at no extra cost to you. Amazon's own privacy policy applies on their site.</p>
<h2>Notifications</h2><p>If you turn on reminders, Packed schedules local notifications on your phone. Nothing is sent anywhere.</p>
<h2>Purchases</h2><p>Packed Pro is sold through Apple's App Store and Google Play. They handle payment; the app only receives confirmation that the purchase is active.</p>"""),
  "da": dict(updated="5. december 2026", body="""<p>Packed er en pakkeliste-app lavet af Nyfjord, Danmark. <strong>Packed indsamler ingen data.</strong> Dine lister gemmes kun på din telefon. Der er ingen konto, ingen server, ingen statistik og ingen sporing. Appen henter kun en offentlig indstillingsfil til partnerlinks (nyfjord.com/affiliates.json) og taler med Apple eller Google Play ved køb – intet om dig bliver sendt.</p>
<h2>Partnerlinks</h2><p>Nogle ting kan købes hos Amazon via et partnerlink markeret "Reklame". Køber du, kan vi få provision uden ekstra udgift for dig. Amazons egen privatlivspolitik gælder på deres side.</p>
<h2>Notifikationer</h2><p>Slår du påmindelser til, planlægger Packed lokale notifikationer på din telefon. Intet sendes nogen steder hen.</p>
<h2>Køb</h2><p>Packed Pro sælges via Apples App Store og Google Play. De håndterer betalingen; appen får kun besked om, at købet er aktivt.</p>"""),
},
"trippilot": {
  "en": dict(updated="26 December 2026", body="""<p>TripPilot is a travel planner made by Nyfjord, Denmark. In short: <strong>your trips stay on your iPhone. We don't collect, sell or see your data, and the app has no analytics or tracking. A few booking links are partner links, marked "Ad".</strong></p>
<h2>Data stored on your device</h2><p>Trips, plans, bookings, expenses, packing lists, notes, documents and your traveller profile are stored only on your iPhone (and in backups you choose to make, e.g. to iCloud Drive). We have no server and no account system.</p>
<h2>Services the app contacts</h2><p>To show certain information, the app sends the minimum needed directly from your phone to these services. None of them receive your name or contact details from TripPilot:</p>
<ul><li><strong>Apple Maps (MapKit)</strong> – place search, maps, satellite images, and driving routes and places to stop on road trips (the places on your route).</li>
<li><strong>Open-Meteo</strong> – weather for your stops (place coordinates and dates).</li>
<li><strong>Frankfurter (ECB exchange rates)</strong> – currency conversion (currency codes only).</li>
<li><strong>Wikipedia, Wikimedia Commons and Wikidata</strong> – photos of destinations and road trip sights, and texts about sights you open (only the names or ids of the places).</li>
<li><strong>nyfjord.com</strong> – the app downloads a public file with road rules (vignettes, tolls, speed limits). No data about you or your trip is sent.</li>
<li><strong>Booking and travel sites</strong> (e.g. Google Flights, Booking.com, Skyscanner) – only when you tap a link; the site opens in your browser with your search filled in. Partner links are marked "Ad": if you tap one, the partner network (Travelpayouts) and the site can see the click and set cookies in your browser, and we may earn a commission. The app downloads a public settings file for these links (no data about you is sent).</li>
<li><strong>Anthropic (Claude), optional</strong> – only if you add your own Claude API key and tap an AI button. The request (your trip details and profile text) goes from your phone directly to Anthropic under your own Anthropic account and their privacy policy. TripPilot never sees your key or the requests.</li></ul>
<h2>Permissions</h2><p>Photos (show photos from your trips – read on the device only), Camera (scan receipts), Calendar (add your plan – write only), Location (show what's near you), Face ID (lock your documents), Notifications (trip reminders). Each is optional and asked for only when you use the feature.</p>
<h2>Purchases</h2><p>TripPilot Pro is sold through Apple's App Store. Apple handles payment; we only receive anonymous confirmation that a purchase is active.</p>
<h2>Children</h2><p>TripPilot is not directed at children under 13 and collects no data from anyone.</p>"""),
  "da": dict(updated="26. december 2026", body="""<p>TripPilot er en rejseplanlægger lavet af Nyfjord, Danmark. Kort sagt: <strong>dine rejser bliver på din iPhone. Vi indsamler, sælger eller ser ikke dine data, og appen har ingen statistik eller sporing. Nogle få bookinglinks er partnerlinks, markeret "Reklame".</strong></p>
<h2>Data gemt på din enhed</h2><p>Rejser, planer, bookinger, udgifter, pakkelister, noter, dokumenter og din rejseprofil gemmes kun på din iPhone (og i sikkerhedskopier, du selv vælger at lave, fx i iCloud Drive). Vi har ingen server og intet kontosystem.</p>
<h2>Tjenester appen kontakter</h2><p>For at vise visse oplysninger sender appen det mindst mulige direkte fra din telefon til disse tjenester. Ingen af dem får dit navn eller dine kontaktoplysninger fra TripPilot:</p>
<ul><li><strong>Apple Kort (MapKit)</strong> – stedsøgning, kort, satellitbilleder samt køreruter og steder at stoppe på bilferier (stederne på din rute).</li>
<li><strong>Open-Meteo</strong> – vejret for dine stop (koordinater og datoer).</li>
<li><strong>Frankfurter (ECB-valutakurser)</strong> – omregning af valuta (kun valutakoder).</li>
<li><strong>Wikipedia, Wikimedia Commons og Wikidata</strong> – billeder af destinationer og seværdigheder langs ruten samt tekster om seværdigheder, du åbner (kun stedernes navne eller id-numre).</li>
<li><strong>nyfjord.com</strong> – appen henter en offentlig fil med vejregler (vignetter, vejafgifter, fartgrænser). Der sendes ingen data om dig eller din rejse.</li>
<li><strong>Booking- og rejsesider</strong> (fx Google Flights, Booking.com, Skyscanner) – kun når du trykker på et link; siden åbner i din browser med din søgning udfyldt. Partnerlinks er markeret "Reklame": trykker du på et, kan partnernetværket (Travelpayouts) og siden se klikket og sætte cookies i din browser, og vi kan tjene en provision. Appen henter en offentlig indstillingsfil til disse links (der sendes ingen data om dig).</li>
<li><strong>Anthropic (Claude), valgfrit</strong> – kun hvis du tilføjer din egen Claude-nøgle og trykker på en AI-knap. Forespørgslen (dine rejsedetaljer og profiltekst) går direkte fra din telefon til Anthropic under din egen Anthropic-konto og deres privatlivspolitik. TripPilot ser aldrig din nøgle eller forespørgslerne.</li></ul>
<h2>Tilladelser</h2><p>Billeder (vis billeder fra dine rejser – læses kun på enheden), Kamera (scan kvitteringer), Kalender (tilføj din plan – kun skrivning), Lokalitet (vis hvad der er i nærheden), Face ID (lås dine dokumenter), Notifikationer (påmindelser om rejsen). Alle er valgfrie og spørges kun om, når du bruger funktionen.</p>
<h2>Køb</h2><p>TripPilot Pro sælges via Apples App Store. Apple håndterer betalingen; vi får kun en anonym besked om, at et køb er aktivt.</p>
<h2>Børn</h2><p>TripPilot er ikke rettet mod børn under 13 år og indsamler ingen data fra nogen.</p>"""),
},
"nettoloen": {
  "en": dict(updated="5 December 2026", body="""<p>Nettoløn is a salary-after-tax app made by Nyfjord, Denmark. <strong>Nettoløn collects no data.</strong> What you enter (salary, municipality etc.) is stored only on your phone. There is no account, no ads, no analytics and no tracking. The app only downloads public files with tax rates and partner links (nyfjord.com) – without sending anything about you. Partner links are marked "Ad". Purchases are handled by Apple or Google Play.</p>"""),
  "da": dict(updated="5. december 2026", body="""<p>Nettoløn er en app til løn efter skat lavet af Nyfjord, Danmark. <strong>Nettoløn indsamler ingen data.</strong> Det, du skriver (løn, kommune m.m.), gemmes kun på din telefon. Der er ingen konto, ingen reklamer, ingen statistik og ingen sporing. Appen henter kun offentlige filer med skattesatser og partnerlinks (nyfjord.com) – uden at sende noget om dig. Partnerlinks er markeret "Reklame". Køb håndteres af Apple eller Google Play.</p>"""),
},
"barsel": {
  "en": dict(updated="19 December 2026", body="""<p>Barselsplan is a parental-leave planner and baby diary made by Nyfjord, Denmark. In short: <strong>we don't collect, sell or see your data.</strong> There is no account, no server of ours, no analytics and no tracking.</p>
<h2>Stored on your phone</h2><p>The leave plan, the baby diary (feeds, sleep, nappies, weighings), the first-year checklist, questions for the health visitor, memories and their photos are stored only on your phone. Your "How are you today?" check-ins stay on your phone and are never shared – not even with the other parent.</p>
<h2>Shared through your own iCloud – only if you choose</h2><p>If you invite the other parent, the diary, the checklist, questions and memories (with their photos) are shared through Apple's iCloud, in your own iCloud accounts. We run no server and can't see the data. You can stop sharing at any time.</p>
<h2>Photos</h2><p>The memory book keeps a copy of the photos you add to a memory. The baby album only points at pictures in your photo library that you pick – it doesn't copy or upload them, and the album isn't shared.</p>
<h2>What the app downloads</h2><p>Public files with leave rules, benefit rates and partner links from nyfjord.com – without sending anything about you. Partner links are marked "Ad".</p>
<h2>Notifications and purchases</h2><p>Reminders (vitamin D, checklist items) are local notifications on your phone. Purchases are handled by Apple or Google Play – we never see your payment details.</p>
<h2>Health information</h2><p>The guidance in the Help tab is general knowledge from the Danish Health Authority and sundhed.dk, with links to the sources. It is not a medical assessment of your baby.</p>"""),
  "da": dict(updated="19. december 2026", body="""<p>Barselsplan er en barselsplanlægger og babydagbog lavet af Nyfjord, Danmark. Kort sagt: <strong>Vi indsamler, sælger og ser ikke dine data.</strong> Der er ingen konto, ingen server hos os, ingen statistik og ingen sporing.</p>
<h2>Gemt på din telefon</h2><p>Barselsplanen, babydagbogen (måltider, søvn, bleer, vejninger), tjeklisten for det første år, spørgsmål til sundhedsplejersken, minder og deres billeder gemmes kun på din telefon. Dit "Hvordan har du det i dag?" bliver på din telefon og deles aldrig – heller ikke med den anden forælder.</p>
<h2>Delt gennem jeres egen iCloud – kun hvis I vælger det</h2><p>Inviterer du den anden forælder, deles dagbogen, tjeklisten, spørgsmålene og minderne (med billeder) gennem Apples iCloud i jeres egne iCloud-konti. Vi har ingen server og kan ikke se data. I kan stoppe delingen når som helst.</p>
<h2>Billeder</h2><p>Mindebogen gemmer en kopi af de billeder, du føjer til et minde. Babyalbummet peger kun på billeder i din fotosamling, som du selv vælger – det kopierer eller uploader dem ikke, og albummet deles ikke.</p>
<h2>Hvad appen henter</h2><p>Offentlige filer med barselsregler, satser og partnerlinks fra nyfjord.com – uden at sende noget om dig. Partnerlinks er markeret "Reklame".</p>
<h2>Notifikationer og køb</h2><p>Påmindelser (D-vitamin, punkter på tjeklisten) er lokale notifikationer på din telefon. Køb håndteres af Apple eller Google Play – vi ser aldrig dine betalingsoplysninger.</p>
<h2>Sundhedsoplysninger</h2><p>Rådene i fanen Hjælp er generel viden fra Sundhedsstyrelsen og sundhed.dk med links til kilderne. De er ikke en lægefaglig vurdering af jeres barn.</p>"""),
},
"fribeloeb": {
  "en": dict(updated="6 December 2026", body="""<p>Fribeløb is an SU income-limit app made by Nyfjord, Denmark. <strong>Fribeløb collects no data.</strong> Your SU, pay and plan are stored only on your phone. No account, no analytics, no tracking. The app only downloads public files with SU rates and partner links (nyfjord.com) – without sending anything about you. Partner links are marked "Ad". Reminders are local notifications. Purchases are handled by Apple or Google Play.</p>"""),
  "da": dict(updated="6. december 2026", body="""<p>Fribeløb er en app til SU-fribeløb lavet af Nyfjord, Danmark. <strong>Fribeløb indsamler ingen data.</strong> Din SU, løn og plan gemmes kun på din telefon. Ingen konto, ingen statistik, ingen sporing. Appen henter kun offentlige filer med SU-satser og partnerlinks (nyfjord.com) – uden at sende noget om dig. Partnerlinks er markeret "Reklame". Påmindelser er lokale notifikationer. Køb håndteres af Apple eller Google Play.</p>"""),
},
}

# --- More guides (13 Dec 2026). Figures from fribeloeb/su.json, nettoloen/rates.json and barsel/barsel.json. ---
GUIDES += ["su_rates", "toptax", "far", "drive"]
GUIDE_META.update({
    "su_rates": dict(grad="g-fri", icon="su", app="fribeloeb",
        slug={"en": "su-rates-2027", "da": "su-satser-2027"},
        card={"en": ("SU rates 2027", "What Danish students get each month in 2027 – living away or at home."),
              "da": ("SU-satser 2027", "Hvad du får i SU om måneden i 2027 – udeboende og hjemmeboende.")}),
    "toptax": dict(grad="g-netto", icon="salary", app="nettoloen",
        slug={"en": "top-tax-denmark-2027", "da": "topskat-2027"},
        card={"en": ("Middle and top tax 2027", "The new tax brackets in Denmark – who pays, and how much."),
              "da": ("Topskat og mellemskat 2027", "De nye skattetrin – hvem betaler, og hvor meget.")}),
    "far": dict(grad="g-barsel", icon="baby", app="barsel",
        slug={"en": "paternity-leave-denmark-2027", "da": "barsel-for-far-2027"},
        card={"en": ("Paternity leave in Denmark 2027", "The father's or co-mother's 24 weeks, the 11 earmarked weeks and pay."),
              "da": ("Barsel for far og medmor 2027", "Fars og medmors 24 uger, de 11 øremærkede uger og dagpenge.")}),
})
GUIDE_TEXT.update({
"su_rates": {
  "da": dict(title="SU 2027: satser for ude- og hjemmeboende",
    desc="SU-satser 2027: udeboende 7.608 kr. om måneden før skat, hjemmeboende fra 1.182 kr. – og fribeløbet ved siden af.",
    lead="Hvor meget får du i SU i 2027? Her er satserne for videregående uddannelser – og hvor meget du må tjene ved siden af.",
    callout=("Beregn dit fribeløb", "Se hvor meget du må tjene ved siden af SU i 2026 og 2027.", "Beregn fribeløb"),
    body="""<h2>SU pr. måned (videregående uddannelse)</h2>
<table><tr><th></th><th class="n">2026</th><th class="n">2027</th></tr>
<tr><td>Udeboende</td><td class="n">7.426 kr.</td><td class="n">7.608 kr.</td></tr>
<tr><td>Hjemmeboende, grundbeløb</td><td class="n">1.154 kr.</td><td class="n">1.182 kr.</td></tr>
<tr><td>Hjemmeboende, højst (afhænger af forældrenes indkomst)</td><td class="n">3.202 kr.</td><td class="n">3.280 kr.</td></tr></table>
<p>Beløbene er før skat. SU er skattepligtig indkomst, men du betaler ikke AM-bidrag af den. Bor du hjemme, afhænger beløbet over grundbeløbet af dine forældres indkomst.</p>
<h2>Hvor meget er SU efter skat?</h2>
<p>Har du kun SU som udeboende, får du ca. <b>6.500 kr. udbetalt om måneden</b> i 2027 med en gennemsnitlig kommuneskat og uden kirkeskat. Dit personfradrag på 55.700 kr. dækker en stor del. Har du job ved siden af, bruger lønnen typisk en del af fradraget, og så bliver der trukket mere i skat af din SU. Som hjemmeboende uden anden indkomst betaler du ingen skat af SU'en.</p>
<h2>Ungdomsuddannelse, tillæg og lån i 2027</h2>
<table><tr><th>Pr. måned før skat</th><th class="n">2027</th></tr>
<tr><td>Ungdomsuddannelse, udeboende fra 20 år</td><td class="n">7.608 kr.</td></tr>
<tr><td>Ungdomsuddannelse, udeboende 18-19 år med godkendelse, grundsats</td><td class="n">4.881 kr.</td></tr>
<tr><td>Forsørgertillæg, enlig</td><td class="n">7.608 kr.</td></tr>
<tr><td>Forsørgertillæg, hvis du bor med en, der også får SU</td><td class="n">3.039 kr.</td></tr>
<tr><td>Handicaptillæg, videregående uddannelse</td><td class="n">10.821 kr.</td></tr>
<tr><td>SU-lån, højst</td><td class="n">3.892 kr.</td></tr>
<tr><td>Ekstra SU-lån til forsørgere, højst</td><td class="n">1.947 kr.</td></tr>
<tr><td>Slutlån, højst</td><td class="n">10.041 kr.</td></tr></table>
{callout}
<h2>Hvor meget må du tjene ved siden af?</h2>
<p>Med SU alle 12 måneder i 2027 er fribeløbet <b>21.351 kr. om måneden</b> efter AM-bidrag – 256.212 kr. for hele året. Tjener du mere, betaler du SU tilbage. Se <a href="../su-fribeloeb-2027/">guiden til SU-fribeløb 2027</a>.</p>
<h2>Gode at vide</h2>
<ul><li>Satserne reguleres hvert år og står på su.dk.</li><li>Har du børn, kan du søge forsørgertillæg – og fribeløbet hæves med 35.119 kr. pr. barn i 2027.</li></ul>""",
    faq=[("Hvor meget er SU for udeboende i 2027?", "7.608 kr. om måneden før skat."),
         ("Hvor meget er SU for hjemmeboende i 2027?", "Grundbeløbet er 1.182 kr. om måneden og højst 3.280 kr., afhængigt af forældrenes indkomst."),
         ("Hvor meget er SU efter skat i 2027?", "Ca. 6.500 kr. om måneden for udeboende, hvis SU er din eneste indkomst."),
         ("Hvor meget kan man låne i SU-lån i 2027?", "Højst 3.892 kr. om måneden."),
         ("Betaler man skat af SU?", "Ja, SU er skattepligtig, men der betales ikke AM-bidrag.")]),
  "en": dict(title="SU 2027: rates for Danish students, before and after tax",
    desc="Danish SU rates 2027: DKK 7,608 a month before tax living away from home, from DKK 1,182 living at home – and the income limit next to it.",
    lead="How much SU (the Danish student grant) do you get in 2027? Here are the rates for higher education – and how much you can earn on the side.",
    callout=("Calculate your income limit", "See how much you can earn next to SU in 2026 and 2027.", "Calculate"),
    body="""<h2>SU per month (higher education)</h2>
<table><tr><th></th><th class="n">2026</th><th class="n">2027</th></tr>
<tr><td>Living away from home</td><td class="n">DKK 7,426</td><td class="n">DKK 7,608</td></tr>
<tr><td>Living at home, basic amount</td><td class="n">DKK 1,154</td><td class="n">DKK 1,182</td></tr>
<tr><td>Living at home, maximum (depends on parents' income)</td><td class="n">DKK 3,202</td><td class="n">DKK 3,280</td></tr></table>
<p>The amounts are before tax. SU is taxable income, but no labour market contribution is deducted. If you live at home, the amount above the basic rate depends on your parents' income.</p>
<h2>How much is SU after tax?</h2>
<p>If SU is your only income and you live away from home, you get about <b>DKK 6,500 a month paid out</b> in 2027, with an average municipal tax and no church tax. Your personal allowance of DKK 55,700 covers a large part. With a job on the side, your salary usually uses some of the allowance, so more tax is taken from your SU. Living at home with no other income, you pay no tax on SU.</p>
<h2>Upper secondary, supplements and loans in 2027</h2>
<table><tr><th>Per month before tax</th><th class="n">2027</th></tr>
<tr><td>Upper secondary, away from home from age 20</td><td class="n">DKK 7,608</td></tr>
<tr><td>Upper secondary, away from home aged 18–19 with approval, basic rate</td><td class="n">DKK 4,881</td></tr>
<tr><td>Parent supplement, single parent</td><td class="n">DKK 7,608</td></tr>
<tr><td>Parent supplement, living with someone who also gets SU</td><td class="n">DKK 3,039</td></tr>
<tr><td>Disability supplement, higher education</td><td class="n">DKK 10,821</td></tr>
<tr><td>SU loan, at most</td><td class="n">DKK 3,892</td></tr>
<tr><td>Extra SU loan for parents, at most</td><td class="n">DKK 1,947</td></tr>
<tr><td>Final-year loan (slutlån), at most</td><td class="n">DKK 10,041</td></tr></table>
{callout}
<h2>How much can you earn on the side?</h2>
<p>With SU all 12 months in 2027 the income limit is <b>DKK 21,351 a month</b> after the labour market contribution – DKK 256,212 for the year. Earn more and you pay SU back. See the <a href="../su-income-limit-2027/">guide to the SU income limit 2027</a>.</p>
<h2>Good to know</h2>
<ul><li>Rates are adjusted every year and published on su.dk.</li><li>Students with children can apply for a supplement – and the income limit rises by DKK 35,119 per child in 2027.</li></ul>""",
    faq=[("How much is SU living away from home in 2027?", "DKK 7,608 a month before tax."),
         ("How much is SU living at home in 2027?", "The basic amount is DKK 1,182 a month and at most DKK 3,280, depending on your parents' income."),
         ("How much is SU after tax in 2027?", "About DKK 6,500 a month living away from home, if SU is your only income."),
         ("How much can you borrow in SU loans in 2027?", "At most DKK 3,892 a month."),
         ("Is SU taxed?", "Yes, SU is taxable, but no labour market contribution is deducted.")]),
},
"toptax": {
  "da": dict(title="Topskat og mellemskat 2027: hvem betaler hvad?",
    desc="Topskat og mellemskat 2027: mellemskat 7,5 % over 659.900 kr., topskat 7,5 % over 800.500 kr. og toptopskat 5 % over 2.668.200 kr.",
    lead="Fra 2026 har Danmark tre skattetrin oven på bundskatten: mellemskat, topskat og toptopskat. Her er grænserne for 2027 – og hvad de betyder for din løn.",
    callout=("Se din løn efter skat", "Beregneren regner mellemskat og topskat med for din kommune.", "Beregn løn"),
    body="""<h2>Skattetrinnene i 2027</h2>
<table><tr><th>Skat</th><th class="n">Sats</th><th class="n">Betales af indkomst over</th></tr>
<tr><td>Mellemskat</td><td class="n">7,5 %</td><td class="n">659.900 kr.</td></tr>
<tr><td>Topskat</td><td class="n">7,5 %</td><td class="n">800.500 kr.</td></tr>
<tr><td>Toptopskat</td><td class="n">5 %</td><td class="n">2.668.200 kr.</td></tr></table>
<p>Grænserne gælder den personlige indkomst efter AM-bidrag pr. år (2026: 641.200, 777.900 og 2.592.700 kr.). Du betaler kun den ekstra skat af den del af indkomsten, der ligger over grænsen.</p>
<h2>Hvor meget løn giver mellemskat?</h2>
<p>Efter 8 % AM-bidrag svarer 659.900 kr. til en bruttoløn på ca. <b>717.000 kr. om året</b> – omkring 60.000 kr. om måneden, før pension trækkes fra. Pension, du selv indbetaler, sænker den indkomst, der tæller.</p>
<h2>Skatteloftet</h2>
<p>I kommuner med høj kommuneskat nedsættes mellemskatten, så den samlede marginalskat ikke overstiger skatteloftet på 44,57 % (før AM-bidrag).</p>
{callout}""",
    faq=[("Hvornår betaler man topskat i 2027?", "Af personlig indkomst efter AM-bidrag over 800.500 kr. om året."),
         ("Hvad er mellemskat?", "En skat på 7,5 % af indkomst over 659.900 kr. i 2027, indført fra 2026."),
         ("Hvad er toptopskat?", "5 % ekstra af indkomst over 2.668.200 kr. i 2027.")]),
  "en": dict(title="Middle and top tax in Denmark 2027: who pays what?",
    desc="Danish middle and top tax 2027: middle tax 7.5 % above DKK 659,900, top tax 7.5 % above DKK 800,500 and top-top tax 5 % above DKK 2,668,200.",
    lead="Since 2026 Denmark has three tax brackets on top of the bottom tax: middle tax, top tax and top-top tax. Here are the 2027 thresholds – and what they mean for your pay.",
    callout=("See your salary after tax", "The calculator includes middle and top tax for your municipality.", "Calculate"),
    body="""<h2>The brackets in 2027</h2>
<table><tr><th>Tax</th><th class="n">Rate</th><th class="n">Paid on income above</th></tr>
<tr><td>Middle tax (mellemskat)</td><td class="n">7.5 %</td><td class="n">DKK 659,900</td></tr>
<tr><td>Top tax (topskat)</td><td class="n">7.5 %</td><td class="n">DKK 800,500</td></tr>
<tr><td>Top-top tax (toptopskat)</td><td class="n">5 %</td><td class="n">DKK 2,668,200</td></tr></table>
<p>The thresholds apply to personal income after the labour market contribution per year (2026: DKK 641,200, 777,900 and 2,592,700). You only pay the extra tax on the part of your income above each threshold.</p>
<h2>What salary triggers middle tax?</h2>
<p>After the 8 % labour market contribution, DKK 659,900 corresponds to a gross salary of about <b>DKK 717,000 a year</b> – around DKK 60,000 a month before pension. Pension you pay in yourself lowers the income that counts.</p>
<h2>The tax ceiling</h2>
<p>In high-tax municipalities the middle tax is reduced so the combined marginal tax doesn't exceed the tax ceiling of 44.57 % (before the labour market contribution).</p>
{callout}""",
    faq=[("When do you pay top tax in Denmark in 2027?", "On personal income after the labour market contribution above DKK 800,500 a year."),
         ("What is the Danish middle tax?", "A 7.5 % tax on income above DKK 659,900 in 2027, introduced in 2026."),
         ("What is top-top tax?", "An extra 5 % on income above DKK 2,668,200 in 2027.")]),
},
"far": {
  "da": dict(title="Barsel for far og medmor 2027",
    desc="Barsel for far og medmor 2027: 24 uger efter fødslen, heraf 11 øremærkede, barselsdagpenge op til 5.195 kr. om ugen og fristerne.",
    lead="Fædre og medmødre har samme ret til barsel som mødre efter fødslen. Her er reglerne for 2027 – og hvordan I får mest ud af ugerne.",
    callout=("Planlæg jeres barsel", "Fordel ugerne og se jeres frister – gratis og uden login.", "Beregn barsel"),
    body="""<h2>24 uger – heraf 11 øremærkede</h2>
<p>Far eller medmor har <b>24 ugers barsel</b> med barselsdagpenge efter fødslen (børn født fra 2. august 2022):</p>
<ul><li><b>2 uger</b> omkring fødslen – typisk inden for de første 10 uger.</li>
<li><b>9 øremærkede uger</b>, der skal holdes, inden barnet fylder 1 år.</li>
<li><b>Op til 13 uger</b>, der kan gives til mor – eller holdes selv.</li></ul>
<p>Holder far eller medmor ikke de 11 øremærkede uger, går de tabt – de kan ikke overdrages.</p>
<h2>Barselsdagpenge</h2>
<p>Højst <b>5.195 kr. om ugen før skat</b> i 2027. Mange overenskomster giver fuld løn i en periode – se din kontrakt.</p>
{callout}
<h2>Frister</h2>
<ul><li>Senest <b>4 uger før termin</b>: giv arbejdsgiveren besked om orlov i de første 10 uger.</li>
<li>Senest <b>6 uger efter fødslen</b>: fortæl, hvordan resten af orloven holdes.</li>
<li>Barselsdagpenge søges på borger.dk senest 8 uger efter, at lønnen stopper.</li></ul>
<p>Se også <a href="../barsel-2027/">guiden til barsel 2027</a>.</p>""",
    faq=[("Hvor mange ugers barsel har far i 2027?", "24 uger efter fødslen, heraf 11 øremærkede."),
         ("Kan far give barsel til mor?", "Ja, op til 13 uger. De 11 øremærkede uger kan ikke overdrages."),
         ("Hvornår skal far give besked til arbejdsgiveren?", "Senest 4 uger før termin om orlov i de første 10 uger.")]),
  "en": dict(title="Paternity leave in Denmark 2027",
    desc="Paternity and co-mother leave in Denmark 2027: 24 weeks after the birth, 11 earmarked, parental benefit up to DKK 5,195 a week and the deadlines.",
    lead="In Denmark fathers and co-mothers have the same right to leave after the birth as mothers. Here are the 2027 rules – and how to make the most of the weeks.",
    callout=("Plan your leave", "Split the weeks and see your deadlines – free and without login.", "Calculate leave"),
    body="""<h2>24 weeks – 11 of them earmarked</h2>
<p>The father or co-mother has <b>24 weeks of leave</b> with parental benefit after the birth (children born from 2 August 2022):</p>
<ul><li><b>2 weeks</b> around the birth – usually within the first 10 weeks.</li>
<li><b>9 earmarked weeks</b> that must be taken before the child turns 1.</li>
<li><b>Up to 13 weeks</b> that can be given to the mother – or taken yourself.</li></ul>
<p>If the father or co-mother doesn't take the 11 earmarked weeks, they're lost – they can't be transferred.</p>
<h2>Parental benefit</h2>
<p>At most <b>DKK 5,195 a week before tax</b> in 2027. Many collective agreements give full pay for a period – check your contract.</p>
{callout}
<h2>Deadlines</h2>
<ul><li>At least <b>4 weeks before the due date</b>: tell your employer about leave in the first 10 weeks.</li>
<li>Within <b>6 weeks of the birth</b>: say how the rest of the leave will be taken.</li>
<li>Parental benefit is applied for on borger.dk no later than 8 weeks after your pay stops.</li></ul>
<p>See also the <a href="../parental-leave-2027/">guide to parental leave in 2027</a>.</p>""",
    faq=[("How much paternity leave is there in Denmark in 2027?", "24 weeks after the birth, 11 of them earmarked."),
         ("Can the father give leave to the mother?", "Yes, up to 13 weeks. The 11 earmarked weeks can't be transferred."),
         ("When must the father tell his employer?", "At least 4 weeks before the due date, about leave in the first 10 weeks.")]),
},
})

from driving import META as _DRIVE_META, text as _drive_text
GUIDE_META.update(_DRIVE_META); GUIDE_TEXT.update(_drive_text())
