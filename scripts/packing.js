// Runs the packing-list rule engine from packed/generator.js (the same rules as the Packed app) for a few typical trips
// and prints them as JSON for scripts/build.py. Usage: node scripts/packing.js > scripts/packing.json
const fs = require('fs'), path = require('path');
const src = fs.readFileSync(path.join(__dirname, '../packed/generator.js'), 'utf8');
const start = src.indexOf('const CATS'), end = src.indexOf('\n  }\n', src.indexOf('function list(p)')) + 4;
const engine = new Function(src.slice(start, end).replace(/const p = \{[^\n]*\n/, '') + '\nreturn { list, CATS };')();
const strings = JSON.parse(fs.readFileSync(path.join(__dirname, '../packed/strings.json'), 'utf8'));
const SL = { pt: 'pt-BR' };  // page language → Packed's string-catalog language
const missing = new Set();
const tr = (k, l) => { if (l === 'en') return k; const v = strings[k] && strings[k][SL[l] || l]; if (!v) missing.add(l + ': ' + k); return v || k; };
// Typical trip per page: kinds, nights, weather and toggles (the visitor can change all of it in the tool).
const TRIPS = {
  city: { kinds: ['CITY'], nights: 3, weather: 'Mild', flying: true, abroad: true },
  beach: { kinds: ['BEACH'], nights: 7, weather: 'Hot', flying: true, abroad: true },
  hiking: { kinds: ['HIKING'], nights: 5, weather: 'Mild', rain: true, flying: false, abroad: true },
  ski: { kinds: ['WINTER'], nights: 6, weather: 'Cold', flying: true, abroad: true },
  business: { kinds: ['BUSINESS'], nights: 2, weather: 'Mild', flying: true, abroad: true },
  camping: { kinds: ['CAMPING'], nights: 3, weather: 'Mild', rain: true, flying: false, abroad: false },
  festival: { kinds: ['FESTIVAL'], nights: 4, weather: 'Mild', rain: true, flying: false, abroad: false },
};
const out = {};
for (const [key, t] of Object.entries(TRIPS)) {
  const p = { rain: false, laundry: false, kids: false, workout: false, ...t, kinds: new Set(t.kinds) };
  const items = engine.list(p);
  out[key] = { nights: t.nights, weather: t.weather };
  for (const l of ['en', 'da', 'de', 'es', 'fr', 'it', 'pt']) {
    const groups = [];
    for (const [cat, emoji] of engine.CATS) {
      const its = items.filter(i => i.c === cat).map(i => [tr(i.name, l), i.q]);
      if (its.length) groups.push([tr(cat, l), emoji, its]);
    }
    out[key][l] = groups;
  }
}
console.log(JSON.stringify(out, null, 1));
if (missing.size) console.error('untranslated:', [...missing].join(' | '));
