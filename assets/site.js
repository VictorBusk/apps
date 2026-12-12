// Shared by the hand-written pages (the calculators): the Nyfjord header with the EN/DA switch, the footer, partner boxes
// (marked "Ad"/"Reklame") filled from affiliates.json – hidden while a placement has no links – links to the other free
// calculators and the feedback card. Usage: <script src="../assets/site.js" defer></script>, optional
// <div data-partner="placement" hidden></div> and <nav id="more-tools"></nav>. Pages built by scripts/build.py have their own
// header and footer. SITE-DATA (page pairs and links per language) is written by scripts/build.py – don't edit it by hand.
(function () {
  const CVR = null; // set by scripts/switch_domain.py --cvr
  const DATA = /*SITE-DATA*/{"pairs": {"": "da/", "guide/": "da/guide/", "press/": "da/press/", "calculators/": "beregnere/", "apps/packed/": "da/apps/packed/", "apps/trippilot/": "da/apps/trippilot/", "apps/nettoloen/": "da/apps/nettoloen/", "apps/barsel/": "da/apps/barsel/", "apps/fribeloeb/": "da/apps/fribeloeb/", "packed/privacy.html": "da/packed/privacy.html", "trippilot/privacy.html": "da/trippilot/privacy.html", "nettoloen/privacy.html": "da/nettoloen/privacy.html", "barsel/privacy.html": "da/barsel/privacy.html", "fribeloeb/privacy.html": "da/fribeloeb/privacy.html", "guide/parental-leave-2027/": "da/guide/barsel-2027/", "guide/salary-after-tax-2027/": "da/guide/loen-efter-skat-2027/", "guide/su-income-limit-2027/": "da/guide/su-fribeloeb-2027/", "guide/holiday-pay/": "da/guide/feriepenge/", "calculators/salary-after-tax/": "nettoloen/", "calculators/holiday-pay/": "feriepenge/", "calculators/su-income-limit/": "fribeloeb/", "calculators/parental-leave/": "barsel/", "packed/": "packed/pakkeliste.html", "da/": "", "da/guide/": "guide/", "da/press/": "press/", "beregnere/": "calculators/", "da/apps/packed/": "apps/packed/", "da/apps/trippilot/": "apps/trippilot/", "da/apps/nettoloen/": "apps/nettoloen/", "da/apps/barsel/": "apps/barsel/", "da/apps/fribeloeb/": "apps/fribeloeb/", "da/packed/privacy.html": "packed/privacy.html", "da/trippilot/privacy.html": "trippilot/privacy.html", "da/nettoloen/privacy.html": "nettoloen/privacy.html", "da/barsel/privacy.html": "barsel/privacy.html", "da/fribeloeb/privacy.html": "fribeloeb/privacy.html", "da/guide/barsel-2027/": "guide/parental-leave-2027/", "da/guide/loen-efter-skat-2027/": "guide/salary-after-tax-2027/", "da/guide/su-fribeloeb-2027/": "guide/su-income-limit-2027/", "da/guide/feriepenge/": "guide/holiday-pay/", "nettoloen/": "calculators/salary-after-tax/", "feriepenge/": "calculators/holiday-pay/", "fribeloeb/": "calculators/su-income-limit/", "barsel/": "calculators/parental-leave/", "packed/pakkeliste.html": "packed/"}, "links": {"en": {"home": "", "guides": "guide/", "calcs": "calculators/", "press": "press/", "apps": [["Packed", "apps/packed/"], ["TripPilot", "apps/trippilot/"], ["Nettoløn", "apps/nettoloen/"], ["Barselsplan", "apps/barsel/"], ["Fribeløb", "apps/fribeloeb/"]], "tools": [["calculators/salary-after-tax/", "g-netto", "salary", "Salary after tax", "Danish take-home pay 2026 and 2027"], ["calculators/holiday-pay/", "g-holiday", "holiday", "Holiday pay", "Holiday days, holiday pay and supplement"], ["calculators/su-income-limit/", "g-fri", "su", "SU income limit", "How much can you earn next to SU?"], ["calculators/parental-leave/", "g-barsel", "baby", "Parental leave", "Split the weeks and see every deadline"], ["packed/", "g-packed", "pack", "Packing list", "A complete packing list in seconds"]], "guideLinks": [["Parental leave in Denmark 2027", "guide/parental-leave-2027/"], ["Salary after tax in Denmark 2027", "guide/salary-after-tax-2027/"], ["SU income limit 2027 explained", "guide/su-income-limit-2027/"], ["Holiday pay in Denmark", "guide/holiday-pay/"]]}, "da": {"home": "da/", "guides": "da/guide/", "calcs": "beregnere/", "press": "da/press/", "apps": [["Packed", "da/apps/packed/"], ["TripPilot", "da/apps/trippilot/"], ["Nettoløn", "da/apps/nettoloen/"], ["Barselsplan", "da/apps/barsel/"], ["Fribeløb", "da/apps/fribeloeb/"]], "tools": [["nettoloen/", "g-netto", "salary", "Løn efter skat", "Nettoløn 2026 og 2027 med din kommune"], ["feriepenge/", "g-holiday", "holiday", "Feriepenge", "Feriedage, feriepenge og ferietillæg"], ["fribeloeb/", "g-fri", "su", "SU-fribeløb", "Hvad må du tjene ved siden af SU?"], ["barsel/", "g-barsel", "baby", "Barselsberegner", "Fordel barslen og se alle frister"], ["packed/pakkeliste.html", "g-packed", "pack", "Pakkeliste", "En komplet pakkeliste på sekunder"]], "guideLinks": [["Barsel 2027: sådan fungerer reglerne", "da/guide/barsel-2027/"], ["Løn efter skat 2027", "da/guide/loen-efter-skat-2027/"], ["SU-fribeløb 2027 forklaret", "da/guide/su-fribeloeb-2027/"], ["Feriepenge og ferietillæg", "da/guide/feriepenge/"]]}}}/*END*/;
  const base = (document.currentScript || document.querySelector('script[src*="assets/site.js"]')).src.replace(/assets\/site\.js.*$/, '');
  const lang = document.documentElement.lang.startsWith('da') ? 'da' : 'en';
  const da = lang === 'da';
  const L = (d, e) => (da ? d : e);
  const links = (DATA.links || {})[lang] || { home: '', guides: 'guide/', calcs: 'beregnere/', press: 'press/', apps: [], tools: [], guideLinks: [] };
  const here = location.href.split(/[?#]/)[0].replace(base, '').replace(/index\.html$/, '');
  const other = (DATA.pairs || {})[here];
  try { localStorage.setItem('nf-lang', lang); } catch (e) {}
  const link = document.createElement('link');
  link.rel = 'stylesheet';
  link.href = base + 'assets/chrome.css';
  document.head.appendChild(link);
  if (!document.querySelector('link[rel="icon"]')) document.head.insertAdjacentHTML('beforeend', `<link rel="icon" href="${base}assets/nyfjord-mark.svg" type="image/svg+xml">`);
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const icon = (d, size = 20) => `<svg width="${size}" height="${size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${d}</svg>`;
  const I = {
    salary: '<rect x="2" y="6" width="20" height="13" rx="2"/><circle cx="12" cy="12.5" r="2.5"/><path d="M6 10v.01M18 15v.01"/>',
    holiday: '<path d="M12 3v18"/><path d="M4 11a8 8 0 0 1 16 0z"/><path d="M8 21h8"/>',
    su: '<path d="M22 10 12 5 2 10l10 5z"/><path d="M6 12v5c3 2 9 2 12 0v-5"/>',
    baby: '<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/>',
    pack: '<rect x="4" y="7" width="16" height="13" rx="2"/><path d="M9 7V5a2 2 0 0 1 2-2h2a2 2 0 0 1 2 2v2M4 12h16"/>',
    mail: '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
  };
  const cls = { 'g-netto': 'nf-salary', 'g-holiday': 'nf-holiday', 'g-fri': 'nf-su', 'g-barsel': 'nf-baby', 'g-packed': 'nf-pack' };

  // Header with the language switch (to the same page in the other language)
  const sw = other ? `<span class="nf-lang">${['en', 'da'].map(l => l === lang
      ? `<a class="on" lang="${l}">${l.toUpperCase()}</a>`
      : `<a href="${base}${other}" lang="${l}" hreflang="${l}">${l.toUpperCase()}</a>`).join('')}</span>` : '';
  const header = document.createElement('header');
  header.className = 'nf-top';
  header.innerHTML = `<div class="nf-wrap nf-nav">
    <a class="nf-brand" href="${base}${links.home}"><img src="${base}assets/nyfjord-mark.svg" alt="" width="28" height="28"><span><span class="nf-ny">ny</span>fjord</span></a>
    <nav><a href="${base}${links.home}#apps">Apps</a><a href="${base}${links.guides}" class="nf-hide">${L('Guider', 'Guides')}</a><a href="${base}${links.calcs}" class="nf-hide">${L('Beregnere', 'Calculators')}</a>${sw}</nav></div>`;
  document.body.prepend(header);
  if (other) document.head.insertAdjacentHTML('beforeend', `<link rel="alternate" hreflang="${da ? 'en' : 'da'}" href="${base}${other}">`);

  // Partner boxes
  fetch(base + 'affiliates.json').then(r => r.json()).then(a => {
    document.querySelectorAll('[data-partner]').forEach(el => {
      const items = ((a.links || {})[el.dataset.partner] || []).filter(l => /^https:\/\//.test(l.url));
      if (!items.length) return;
      el.className = 'nf-partners';
      el.innerHTML = `<div class="nf-partners-h">${L('Partnere', 'Partners')} <span>${L('Reklame', 'Ad')}</span></div>` + items.map(l =>
        `<a class="nf-partner" href="${esc(l.url)}" rel="sponsored noopener" target="_blank"><b>${esc(l.name)}</b>${l.note ? `<small>${esc(l.note)}</small>` : ''}</a>`).join('');
      el.hidden = false;
    });
  }).catch(() => {});

  // More calculators (in this page's language, without the current one)
  const nav = document.getElementById('more-tools');
  if (nav) nav.innerHTML = `<h2>${L('Flere gratis beregnere', 'More free calculators')}</h2><div class="nf-tools">` +
    links.tools.filter(t => here !== t[0].replace(/index\.html$/, ''))
      .map(([p, g, i, n, d]) => `<a class="nf-tool ${cls[g] || ''}" href="${base}${p}"><span class="nf-ic">${icon(I[i])}</span><span><b>${n}</b><small>${d}</small></span></a>`).join('') + '</div>';

  // Feedback (the visitor's own mail app – nothing is collected by the page)
  const subject = encodeURIComponent('[Feedback] Web ' + (document.title.split(/ [–|] /)[0] || location.pathname));
  const fb = document.createElement('aside');
  fb.className = 'nf-feedback';
  fb.innerHTML = `<span class="nf-ic">${icon(I.mail, 22)}</span>
    <div><b>${L('Idéer eller fejl?', 'Ideas or problems?')}</b><small>${L('Skriv til os – vi læser alt og bruger det til at gøre siden bedre.', 'Write to us – we read everything and use it to improve.')}</small></div>
    <a class="nf-btn" href="mailto:contact.nyfjord+feedback@gmail.com?subject=${subject}">${L('Skriv til os', 'Write to us')}</a>`;
  if (nav) nav.after(fb); else (document.querySelector('main') || document.body).appendChild(fb);

  // Footer
  const col = (title, items) => `<div><h4>${title}</h4>${items.map(([n, p]) => `<a href="${base}${p}">${n}</a>`).join('')}</div>`;
  const footer = document.createElement('footer');
  footer.className = 'nf-footer';
  footer.innerHTML = `<div class="nf-wrap nf-cols">
    <div><a class="nf-brand" href="${base}${links.home}"><img src="${base}assets/nyfjord-mark.svg" alt="" width="22" height="22"><span><span class="nf-ny">ny</span>fjord</span></a>
      <p>${L('Små, ærlige apps og gratis beregnere fra Danmark.', 'Small, honest apps and free calculators from Denmark.')}</p></div>
    ${col('Apps', links.apps)}
    ${col(L('Beregnere', 'Calculators'), links.tools.map(t => [t[3], t[0]]))}
    ${col(L('Guider', 'Guides'), links.guideLinks)}
    ${col('Nyfjord', [[L('Sådan arbejder vi', 'How we work'), links.home + '#how'], [L('Presse', 'Press'), links.press]])}
  </div><div class="nf-wrap nf-legal">© 2026 Nyfjord · ${L('Danmark', 'Denmark')}${CVR ? ' · CVR ' + CVR : ''} · <a href="mailto:contact.nyfjord@gmail.com">${L('Kontakt', 'Contact')}</a></div>`;
  document.body.appendChild(footer);
})();
