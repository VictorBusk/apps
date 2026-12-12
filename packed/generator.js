// Packing-list generator for the web – a port of the Packed app's rule engine (iOS Generator / Android Model.kt),
// so the web and the apps give the same list. Item names are translated with the app's own catalog (strings.json).
(function () {
  const LANG = document.documentElement.lang.startsWith('da') ? 'da' : 'en';
  const UI = {
    en: { make: 'Make my list', nights: 'Nights', weather: 'Weather', items: 'items', packed: 'packed', print: 'Print', copy: 'Copy list',
          copied: 'Copied!', reset: 'Start over', buy: 'Buy', ad: 'Ad', rain: 'Rain likely', flying: 'Flying', abroad: 'Going abroad',
          laundry: 'Laundry there', kids: 'Kids coming', workout: 'Working out' },
    da: { make: 'Lav min liste', nights: 'Nætter', weather: 'Vejr', items: 'ting', packed: 'pakket', print: 'Print', copy: 'Kopiér listen',
          copied: 'Kopieret!', reset: 'Start forfra', buy: 'Køb', ad: 'Reklame', rain: 'Regn', flying: 'Flyver', abroad: 'Til udlandet',
          laundry: 'Vaskemaskine', kids: 'Børn med', workout: 'Træning' },
  }[LANG];
  let S = {};
  const tr = k => (LANG === 'en' ? k : (S[k] && S[k][LANG]) || k);
  const CATS = [['Documents & money', '💳'], ['Clothes', '👕'], ['Shoes', '👟'], ['Toiletries', '🧴'], ['Health', '🩹'], ['Tech', '🔌'],
                ['Gear', '🎒'], ['Kids', '🧸'], ['Other', '📦'], ['Before you leave', '🏠']];
  const [DOC, CLO, SHO, TOI, HEA, TEC, GEA, KID, MIS, BEF] = CATS.map(c => c[0]);
  const KINDS = [['CITY', 'City', '🏙️'], ['BEACH', 'Beach', '🏖️'], ['HIKING', 'Hiking', '🥾'], ['WINTER', 'Snow & ski', '⛷️'],
                 ['BUSINESS', 'Work', '💼'], ['CAMPING', 'Camping', '⛺️'], ['FESTIVAL', 'Festival', '🎪']];
  const p = { nights: 4, kinds: new Set(['CITY']), weather: 'Mild', rain: false, flying: true, abroad: true, laundry: false, kids: false, workout: false };

  function list(p) {
    const out = [], add = (name, c, q = 1) => out.push({ name, c, q: Math.max(q, 1) });
    const days = p.nights + 1, clothesDays = p.laundry ? Math.min(days, 5) : Math.min(days, 10), k = p.kinds, hot = p.weather === 'Hot';
    if (p.abroad) add('Passport / ID card', DOC);
    add('Payment cards', DOC, 2); add('Some cash', DOC);
    if (p.abroad) { add('Travel insurance details', DOC); add('Health insurance card', DOC); }
    if (p.flying) add('Boarding passes', DOC);
    add('Keys', DOC);
    add('Underwear', CLO, clothesDays); add('Socks', CLO, clothesDays);
    add(hot ? 'T-shirts / tops' : 'Tops', CLO, Math.max(2, clothesDays - 1));
    add(hot ? 'Shorts / skirts' : 'Trousers', CLO, Math.min(3, Math.max(1, Math.floor(days / 3))));
    add('Sleepwear', CLO);
    if (!hot || k.has('HIKING')) add('Sweater / fleece', CLO);
    if (p.weather === 'Hot') add('Light jacket for evenings', CLO);
    else if (p.weather === 'Mild') add('Jacket', CLO);
    else { add('Warm coat', CLO); add('Hat, scarf & gloves', CLO); add('Thermal underwear', CLO, 2); }
    if (p.rain) { add('Rain jacket', CLO); add('Compact umbrella', GEA); }
    if (k.has('BUSINESS')) { add('Work outfits', CLO, Math.min(days, 4)); add('Smart shoes', SHO); add('Belt', CLO); add('Laptop & charger', TEC); add('Business cards', DOC); }
    if (k.has('CITY')) { add('Evening outfit', CLO); add('Day bag', GEA); }
    if (k.has('BEACH') || hot) { add('Swimwear', CLO, k.has('BEACH') ? 2 : 1); add('Sunglasses', GEA); add('Sun hat', CLO); add('Sunscreen', TOI); add('After-sun', TOI); }
    if (k.has('BEACH')) { add('Beach towel', GEA); add('Sandals / flip-flops', SHO); add('Beach bag', GEA); }
    if (p.workout) { add('Workout clothes', CLO, Math.min(3, Math.max(1, Math.floor(days / 2)))); add('Running shoes', SHO); }
    add('Comfortable walking shoes', SHO);
    if (k.has('HIKING')) { add('Hiking boots', SHO); add('Hiking socks', CLO, Math.min(days, 4)); add('Daypack', GEA); add('Water bottle', GEA); add('Headlamp', GEA);
      add('Blister plasters', HEA); add('Snacks / energy bars', MIS, 4); add('Offline maps downloaded', BEF); }
    if (k.has('WINTER')) { add('Ski jacket & trousers', CLO); add('Ski socks', CLO, Math.min(days, 4)); add('Goggles', GEA); add('Neck warmer / buff', CLO);
      add('Lip balm with SPF', TOI); add('Hand warmers', MIS, 4); add('Winter boots', SHO); }
    if (k.has('CAMPING')) { add('Tent', GEA); add('Sleeping bag', GEA); add('Sleeping mat', GEA); add('Camping stove & gas', GEA); add('Lighter / matches', GEA);
      add('Pocket knife', GEA); add('Mug & cutlery', GEA); add('Rubbish bags', MIS); }
    if (k.has('FESTIVAL')) { add('Festival ticket / wristband', DOC); add('Earplugs', HEA); add('Wet wipes', TOI); add('Poncho', CLO); add('Rubber boots', SHO); add('Bum bag', GEA); }
    add('Toothbrush & toothpaste', TOI); add('Deodorant', TOI); add('Shampoo & shower gel', TOI); add('Hairbrush / comb', TOI); add('Razor', TOI); add('Glasses / contact lenses', TOI);
    if (p.flying) add('Clear liquids bag (max 100 ml each)', TOI);
    add('Medication you take', HEA); add('Painkillers', HEA); add('Plasters', HEA);
    if (hot || k.has('HIKING') || k.has('CAMPING')) add('Insect repellent', HEA);
    if (p.abroad) add('Stomach medicine', HEA);
    add('Phone charger', TEC); add('Power bank', TEC); add('Headphones', TEC);
    if (p.abroad) add('Plug adapter', TEC);
    if (p.flying) { add('Neck pillow', MIS); add('Reusable water bottle', GEA); }
    if (p.kids) { add("Kids' clothes (extra set per day)", KID, days); add('Nappies / wipes', KID); add('Snacks for the journey', KID); add('Favourite toy / cuddly', KID);
      add("Tablet & kids' headphones", KID); add("Kids' medicine & thermometer", KID); if (p.abroad) add("Kids' passports", DOC); }
    add('Water plants', BEF); add('Empty the fridge', BEF); add('Take out the rubbish', BEF); add('Lock windows & doors', BEF); add('Turn off heating / appliances', BEF);
    if (p.flying) add('Check in online', BEF);
    if (p.nights >= 5) add('Pause the post / ask a neighbour', BEF);
    const seen = new Map(), res = [];
    for (const e of out) { const key = e.name.toLowerCase(); if (seen.has(key)) { const r = res[seen.get(key)]; r.q = Math.max(r.q, e.q); continue; } seen.set(key, res.length); res.push(e); }
    return res;
  }

  // Amazon partner search (marked as an ad) when affiliates.json has a tag for the shopper's storefront.
  let amazon = null;
  const store = LANG === 'da' ? 'de' : 'co.uk';
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const el = id => document.getElementById(id);
  const KEY = 'packed-web-' + LANG;
  let checked = new Set();
  try { checked = new Set(JSON.parse(localStorage.getItem(KEY) || '[]')); } catch (e) {}
  const save = () => { try { localStorage.setItem(KEY, JSON.stringify([...checked])); } catch (e) {} };

  function controls() {
    el('kinds').innerHTML = KINDS.map(([id, key, emo]) => `<button data-k="${id}" class="${p.kinds.has(id) ? 'on' : ''}">${emo} ${esc(tr(key))}</button>`).join('');
    el('weather').innerHTML = ['Hot', 'Mild', 'Cold'].map(w => `<button data-w="${w}" class="${p.weather === w ? 'on' : ''}">${esc(tr(w))}</button>`).join('');
    el('toggles').innerHTML = ['rain', 'flying', 'abroad', 'laundry', 'kids', 'workout'].map(t => `<button data-t="${t}" class="${p[t] ? 'on' : ''}">${UI[t]}</button>`).join('');
    el('nightsVal').textContent = p.nights;
  }

  function render() {
    const items = list(p);
    const done = items.filter(i => checked.has(i.name)).length;
    el('count').textContent = `${items.length} ${UI.items} · ${done} ${UI.packed}`;
    el('list').innerHTML = CATS.map(([c, emo]) => {
      const inCat = items.filter(i => i.c === c);
      if (!inCat.length) return '';
      return `<div class="cat"><h3>${emo} ${esc(tr(c))}</h3>` + inCat.map(i => {
        const name = tr(i.name);
        const buy = amazon && c !== DOC && c !== BEF
          ? ` <a class="buy" href="https://www.amazon.${store}/s?k=${encodeURIComponent(name)}&tag=${encodeURIComponent(amazon)}" rel="sponsored noopener" target="_blank">${UI.buy} · ${UI.ad}</a>` : '';
        return `<label class="item"><input type="checkbox" data-n="${esc(i.name)}" ${checked.has(i.name) ? 'checked' : ''}><span>${esc(name)}${i.q > 1 ? ` <b>×${i.q}</b>` : ''}</span>${buy}</label>`;
      }).join('') + '</div>';
    }).join('');
  }

  function update() { controls(); render(); }

  document.addEventListener('click', e => {
    const b = e.target.closest('button');
    if (!b) return;
    if (b.dataset.k) { p.kinds.has(b.dataset.k) ? p.kinds.size > 1 && p.kinds.delete(b.dataset.k) : p.kinds.add(b.dataset.k); update(); }
    if (b.dataset.w) { p.weather = b.dataset.w; update(); }
    if (b.dataset.t) { p[b.dataset.t] = !p[b.dataset.t]; update(); }
    if (b.id === 'print') window.print();
    if (b.id === 'reset') { checked.clear(); save(); render(); }
    if (b.id === 'copy') {
      const text = list(p).map(i => `☐ ${tr(i.name)}${i.q > 1 ? ' ×' + i.q : ''}`).join('\n');
      navigator.clipboard && navigator.clipboard.writeText(text).then(() => { b.textContent = UI.copied; setTimeout(() => b.textContent = UI.copy, 1500); });
    }
  });
  document.addEventListener('change', e => {
    if (e.target.dataset.n) { e.target.checked ? checked.add(e.target.dataset.n) : checked.delete(e.target.dataset.n); save(); render(); }
  });
  el('nights').addEventListener('input', e => { p.nights = +e.target.value; update(); });
  el('print').textContent = UI.print; el('copy').textContent = UI.copy; el('reset').textContent = UI.reset;

  const base = document.currentScript.src.replace(/packed\/generator\.js.*$/, '');
  Promise.all([
    fetch(base + 'packed/strings.json').then(r => r.json()).catch(() => ({})),
    fetch(base + 'affiliates.json').then(r => r.json()).catch(() => ({})),
  ]).then(([s, a]) => { S = s; amazon = ((a.amazon || {})[store]) || null; update(); });
  update();
})();
