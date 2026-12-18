// Runs the calculator's own calc() – read from nettoloen/index.html, not a copy – for every municipality, salary level,
// year and church choice, and prints the results for scripts/check_salary.py to compare with scripts/salary.py.
const fs = require('fs'), h = fs.readFileSync(__dirname + '/../nettoloen/index.html', 'utf8');
const start = h.indexOf('function calc(G,i,r,k,y)'), end = h.indexOf('return x}', start) + 'return x}'.length;
const calc = new Function(h.slice(start, end) + '\nreturn calc;')();
const R = require(__dirname + '/../nettoloen/rates.json'), K = require(__dirname + '/../nettoloen/kommuner.json'), out = [];
for (const y of ['2026', '2027']) for (const k of K) for (const G of [120000, 300000, 480000, 720000, 900000, 1200000, 3000000]) for (const c of [false, true])
  out.push(calc(G, { pension: 4, atp: true, church: c, union: 3000, other: 0 }, R.years[y], k, y).net);
console.log(JSON.stringify(out));
