// Shared by every calculator page: partner boxes (marked "Reklame") filled from affiliates.json – hidden while a placement
// has no links – and links to the other free calculators. Usage: <div data-partner="placement" hidden></div>, <nav id="more-tools"></nav>.
(function () {
  const base = document.currentScript.src.replace(/assets\/site\.js.*$/, '');
  const css = document.createElement('style');
  css.textContent = `.pt-box{margin:14px 0}.pt-h{font-size:13px;font-weight:700;color:var(--muted,#666);margin:0 0 6px;display:flex;justify-content:space-between}
.pt{display:block;background:var(--card,#fff);border:1px solid var(--line,#ddd);border-radius:14px;padding:12px 14px;margin:6px 0;color:inherit;text-decoration:none}
.pt b{display:block}.pt small{color:var(--muted,#666)}
.mt{display:flex;flex-wrap:wrap;gap:8px}.mt a{background:var(--card,#fff);border:1px solid var(--line,#ddd);border-radius:99px;padding:8px 14px;color:inherit;text-decoration:none;font-weight:600}`;
  document.head.appendChild(css);
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  fetch(base + 'affiliates.json').then(r => r.json()).then(a => {
    document.querySelectorAll('[data-partner]').forEach(el => {
      const links = ((a.links || {})[el.dataset.partner] || []).filter(l => /^https:\/\//.test(l.url));
      if (!links.length) return;
      el.className = 'pt-box';
      el.innerHTML = '<div class="pt-h">Partnere <span>Reklame</span></div>' + links.map(l =>
        `<a class="pt" href="${esc(l.url)}" rel="sponsored noopener" target="_blank"><b>${esc(l.name)}</b>${l.note ? `<small>${esc(l.note)}</small>` : ''}</a>`).join('');
      el.hidden = false;
    });
  }).catch(() => {});
  const tools = [['nettoloen/', '💰', 'Løn efter skat'], ['feriepenge/', '🏖️', 'Feriepenge'], ['fribeloeb/', '🎓', 'SU-fribeløb'],
                 ['barsel/', '👶', 'Barsel'], ['packed/', '🧳', 'Pakkeliste']];
  const nav = document.getElementById('more-tools');
  if (nav) nav.innerHTML = '<h2>Flere gratis beregnere</h2><div class="mt">' + tools.filter(t => !location.pathname.includes('/' + t[0]))
    .map(t => `<a href="${base}${t[0]}">${t[1]} ${t[2]}</a>`).join('') + '</div>';
  // Feedback by email (the visitor's own mail app – nothing is collected by the page).
  const fb = document.createElement('p');
  fb.className = 'muted';
  const subject = encodeURIComponent('[Feedback] Web ' + (document.title.split(/ [–|] /)[0] || location.pathname));
  const da = document.documentElement.lang.startsWith('da');
  fb.innerHTML = `<small>✉️ <a href="mailto:contact.nyfjord+feedback@gmail.com?subject=${subject}">${da ? 'Idéer eller fejl? Skriv til os' : 'Ideas or problems? Write to us'}</a></small>`;
  (nav || document.querySelector('main') || document.body).appendChild(fb);
})();
