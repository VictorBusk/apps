// Shared by every subpage (calculators, app info, privacy): the Nyfjord header and footer, partner boxes (marked
// "Reklame") filled from affiliates.json – hidden while a placement has no links – links to the other free calculators
// and the feedback card. Usage: <script src="../assets/site.js" defer></script>, optional <div data-partner="placement"
// hidden></div> and <nav id="more-tools"></nav>. The homepage has its own header and footer and doesn't load this.
(function () {
  const CVR = null; // set by scripts/switch_domain.py --cvr

  const base = (document.currentScript || document.querySelector('script[src*="assets/site.js"]')).src.replace(/assets\/site\.js.*$/, '');
  const da = document.documentElement.lang.startsWith('da');
  const L = (d, e) => (da ? d : e);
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
    arrow: '<path d="M5 12h14M13 6l6 6-6 6"/>',
  };

  // Header
  const header = document.createElement('header');
  header.className = 'nf-top';
  header.innerHTML = `<div class="nf-wrap nf-nav">
    <a class="nf-brand" href="${base}${da ? 'da/' : ''}"><img src="${base}assets/nyfjord-mark.svg" alt="" width="28" height="28"><span><span class="nf-ny">ny</span>fjord</span></a>
    <nav><a href="${base}${da ? 'da/' : ''}#apps">Apps</a><a href="${base}guide/">${L('Guider', 'Guides')}</a><a href="${base}beregnere/">${L('Beregnere', 'Calculators')}</a></nav></div>`;
  document.body.prepend(header);

  // Partner boxes
  fetch(base + 'affiliates.json').then(r => r.json()).then(a => {
    document.querySelectorAll('[data-partner]').forEach(el => {
      const links = ((a.links || {})[el.dataset.partner] || []).filter(l => /^https:\/\//.test(l.url));
      if (!links.length) return;
      el.className = 'nf-partners';
      el.innerHTML = `<div class="nf-partners-h">${L('Partnere', 'Partners')} <span>${L('Reklame', 'Ad')}</span></div>` + links.map(l =>
        `<a class="nf-partner" href="${esc(l.url)}" rel="sponsored noopener" target="_blank"><b>${esc(l.name)}</b>${l.note ? `<small>${esc(l.note)}</small>` : ''}</a>`).join('');
      el.hidden = false;
    });
  }).catch(() => {});

  // More calculators
  const tools = [['nettoloen/', 'salary', 'Løn efter skat', 'Nettoløn 2026 og 2027'], ['feriepenge/', 'holiday', 'Feriepenge', 'Feriedage og tillæg'],
                 ['fribeloeb/', 'su', 'SU-fribeløb', 'Hvad må du tjene?'], ['barsel/', 'baby', 'Barsel', 'Fordel ugerne'],
                 ['packed/pakkeliste.html', 'pack', 'Pakkeliste', 'Klar på sekunder']];
  const nav = document.getElementById('more-tools');
  if (nav) nav.innerHTML = `<h2>${L('Flere gratis beregnere', 'More free calculators')}</h2><div class="nf-tools">` +
    tools.filter(t => !location.pathname.includes('/' + t[0].split('/')[0] + '/'))
      .map(t => `<a class="nf-tool nf-${t[1]}" href="${base}${t[0]}"><span class="nf-ic">${icon(I[t[1]])}</span><span><b>${t[2]}</b><small>${t[3]}</small></span></a>`).join('') + '</div>';

  // Feedback (the visitor's own mail app – nothing is collected by the page)
  const subject = encodeURIComponent('[Feedback] Web ' + (document.title.split(/ [–|] /)[0] || location.pathname));
  const fb = document.createElement('aside');
  fb.className = 'nf-feedback';
  fb.innerHTML = `<span class="nf-ic">${icon(I.mail, 22)}</span>
    <div><b>${L('Idéer eller fejl?', 'Ideas or problems?')}</b><small>${L('Skriv til os – vi læser alt og bruger det til at gøre siden bedre.', 'Write to us – we read everything and use it to improve.')}</small></div>
    <a class="nf-btn" href="mailto:contact.nyfjord+feedback@gmail.com?subject=${subject}">${L('Skriv til os', 'Write to us')}</a>`;
  if (nav) nav.after(fb); else (document.querySelector('main') || document.body).appendChild(fb);

  // Footer
  const footer = document.createElement('footer');
  footer.className = 'nf-footer';
  footer.innerHTML = `<div class="nf-wrap nf-cols">
    <div><a class="nf-brand" href="${base}"><img src="${base}assets/nyfjord-mark.svg" alt="" width="22" height="22"><span><span class="nf-ny">ny</span>fjord</span></a>
      <p>${L('Små, ærlige apps og gratis beregnere fra Danmark.', 'Small, honest apps and free calculators from Denmark.')}</p></div>
    <div><h4>Apps</h4><a href="${base}packed/app.html">Packed</a><a href="${base}trippilot/">TripPilot</a><a href="${base}nettoloen/app.html">Nettoløn</a><a href="${base}barsel/info.html">Barselsplan</a><a href="${base}fribeloeb/info.html">Fribeløb</a></div>
    <div><h4>${L('Beregnere', 'Calculators')}</h4>${tools.map(t => `<a href="${base}${t[0]}">${t[2]}</a>`).join('')}</div>
    <div><h4>${L('Guider', 'Guides')}</h4><a href="${base}guide/barsel-2027/">Barsel 2027</a><a href="${base}guide/loen-efter-skat-2027/">Løn efter skat 2027</a><a href="${base}guide/su-fribeloeb-2027/">SU-fribeløb 2027</a><a href="${base}guide/feriepenge/">Feriepenge</a></div>
    <div><h4>Nyfjord</h4><a href="${base}${da ? 'da/' : ''}#how">${L('Sådan arbejder vi', 'How we work')}</a><a href="${base}press/">${L('Presse', 'Press')}</a><a href="mailto:contact.nyfjord@gmail.com">${L('Kontakt', 'Contact')}</a></div>
  </div><div class="nf-wrap nf-legal">© 2026 Nyfjord · ${L('Danmark', 'Denmark')}${CVR ? ' · CVR ' + CVR : ''}</div>`;
  document.body.appendChild(footer);
})();
