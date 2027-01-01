// Confronta previsioni e realta' sullo storico. Uso:
//   git clone --depth 1 https://github.com/datasets/football-datasets /tmp/fd
//   node sviluppo/verifica-motore.js /tmp/fd/datasets/serie-a
// Lancialo prima e dopo ogni modifica al motore: pubblica solo se l'errore scende.
const fs = require('fs'), path = require('path'), R = path.join(__dirname, '..'), D = process.argv[2];
if (!D) { console.log('Indica la cartella dello storico (vedi le istruzioni nel file).'); process.exit(1); }
const h = fs.readFileSync(path.join(R, 'index.html'), 'utf8');
const E = new Function(h.slice(h.indexOf('// ===== MOTORE'), h.indexOf('// ===== FINE MOTORE')) + ';return{parseCSV,expected,probOver,PARAMS}')();
const S = [...['2223', '2324', '2425'].map(s => path.join(D, `season-${s}.csv`)), ...['precedente', 'corrente'].map(f => path.join(R, 'data', f + '.csv'))].map(f => E.parseCSV(fs.readFileSync(f, 'utf8')));
const L = { gol: [2.5, 1.5], corner: [9.5, 4.5], cartellini: [4.5, 1.5], tiri: [24.5, 12.5], sot: [8.5, 4.5] };
for (const k in L) for (const sq of [0, 1]) {
  const P = E.PARAMS[k], B = {}; let e1 = 0, e0 = 0, n = 0;
  for (let i = 1; i < S.length; i++) { const ms = [...S[i - 1], ...S[i]]; for (const m of S[i]) {
    const e = m.s[k] && E.expected(ms, k, m.home, m.away, m.date); if (!e) continue; const [a, b] = m.s[k];
    for (const [u, v, c] of sq ? [[e.lh, a, e.LH], [e.la, b, e.LA]] : [[e.lh + e.la, a + b, e.LH + e.LA]]) {
      const phi = sq ? P.phiT : P.phi, p = E.probOver(L[k][sq], u, phi), y = v > L[k][sq] ? 1 : 0; e1 += (p - y) ** 2; e0 += (E.probOver(L[k][sq], c, phi) - y) ** 2; n++;
      const f = p < .35 ? '<35' : p < .5 ? '35-50' : p < .65 ? '50-65' : '>65', t = B[f] = B[f] || [0, 0, 0]; t[0]++; t[1] += p; t[2] += y; } } }
  console.log(`${k} ${sq ? 'squadra' : 'totale'} Over ${L[k][sq]}: errore ${(e1 / n).toFixed(4)}, media campionato ${(e0 / n).toFixed(4)} |`, ['<35', '35-50', '50-65', '>65'].filter(f => B[f] && B[f][0] > 39).map(f => `${(B[f][1] / B[f][0] * 100).toFixed(0)}% -> ${(B[f][2] / B[f][0] * 100).toFixed(0)}% (${B[f][0]})`).join('  '));
}
