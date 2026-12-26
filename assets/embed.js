// Puts a Nyfjord calculator on any website. No cookies, no tracking.
//   <div data-nyfjord="salary" data-lang="da"></div>
//   <script src="https://nyfjord.com/assets/embed.js" async></script>
// data-nyfjord: salary | holiday | su | leave · data-lang: da | en · data-theme: light | dark | auto · data-key: customers' own colour
(function () {
  const base = document.currentScript.src.replace(/assets\/embed\.js.*$/, ''), origin = new URL(base).origin;
  const PAGES = {
    salary: { da: ['nettoloen/', 'Løn efter skat'], en: ['calculators/salary-after-tax/', 'Danish salary after tax'] },
    holiday: { da: ['feriepenge/', 'Feriepenge'], en: ['calculators/holiday-pay/', 'Danish holiday pay'] },
    su: { da: ['fribeloeb/', 'SU-fribeløb'], en: ['calculators/su-income-limit/', 'SU income limit'] },
    leave: { da: ['barsel/', 'Barselsberegner'], en: ['calculators/parental-leave/', 'Danish parental leave'] },
  };
  const frames = window.__nyfjordFrames = window.__nyfjordFrames || [];
  const start = () => document.querySelectorAll('[data-nyfjord]:not([data-ready])').forEach(el => {
    const page = PAGES[el.dataset.nyfjord];
    if (!page) return;
    const [path, title] = page[el.dataset.lang === 'en' ? 'en' : 'da'];
    const q = new URLSearchParams({ embed: '1' });
    if (el.dataset.theme) q.set('theme', el.dataset.theme);
    if (el.dataset.key) q.set('key', el.dataset.key);
    const f = document.createElement('iframe');
    f.src = base + path + '?' + q;
    f.title = title;
    f.loading = 'lazy';
    f.style.cssText = 'display:block;width:100%;border:0;height:760px;background:transparent';
    el.dataset.ready = '1';
    el.replaceChildren(f);
    frames.push(f);
  });
  if (!window.__nyfjordListens) {
    window.__nyfjordListens = true;
    addEventListener('message', e => {
      if (e.origin !== origin || !e.data || e.data.nyfjord !== 'height') return;
      const f = frames.find(x => x.contentWindow === e.source), h = Number(e.data.value);
      if (f && h > 0 && h < 10000) f.style.height = h + 'px';
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();
