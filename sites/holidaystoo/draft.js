/* EmmasThreads made-to-measure drafting. All lengths in centimetres.
 * SPDX-License-Identifier: AGPL-3.0-or-later
 * Works in a browser (window.EmmaDraft) and in Node (require). No dependencies.
 * Outlines are net seam lines: add seam allowance when cutting. */
(function (root, make) {
  if (typeof module === 'object' && module.exports) module.exports = make();
  else root.EmmaDraft = make();
})(typeof self !== 'undefined' ? self : this, function () {
  'use strict';
  const LIMITS = {
    waist: [50, 170], hip: [70, 190], hipDepth: [14, 30], length: [30, 110], hand: [14, 30],
    neck: [28, 60], drop: [60, 175], head: [48, 68], over: [55, 85]
  };
  const r1 = x => Math.round(x * 10) / 10;

  function check(m, keys) {
    for (const k of keys) {
      const v = m[k], [lo, hi] = LIMITS[k];
      if (typeof v !== 'number' || !isFinite(v) || v < lo || v > hi)
        throw new RangeError(k + ' must be between ' + lo + ' and ' + hi + ' cm');
    }
  }

  /* A flat slit of length z opens to a perimeter of 2z, so the hand (measured
   * round the knuckles, thumb tucked) must fit inside 2z. 8 cm of ease. */
  const zipFor = hand => Math.max(15, Math.ceil((hand + 8) / 2));

  /* One quarter of a straight skirt, x from the centre line, y down from the waist. */
  function quarter(waistQ, hipQ, depth, length, dartLen) {
    const diff = hipQ - waistQ;
    /* Shape the side seam first and put the rest into darts. Under 2 cm needs no dart. */
    const side = diff < 2 ? diff : Math.min(diff * 0.45, 4);
    const take = diff - side, n = Math.ceil(take / 3.2);
    const topX = hipQ - side, darts = [];
    for (let i = 1; i <= n; i++) {
      const c = topX * i / (n + 1), w = take / n;
      darts.push([[r1(c - w / 2), 0], [r1(c), dartLen], [r1(c + w / 2), 0]]);
    }
    return { topX, hipQ, darts, take,
      path: `M0 0L${r1(topX)} -1Q${r1(topX + side * 0.75)} ${r1(depth * 0.55)} ${r1(hipQ)} ${r1(depth)}L${r1(hipQ)} ${r1(length)}L0 ${r1(length)}Z` };
  }

  function skirt(m) {
    m = Object.assign({ hipDepth: 20 }, m);
    check(m, ['waist', 'hip', 'hipDepth', 'length', 'hand']);
    if (m.length < m.hipDepth + 8) throw new RangeError('length must reach at least 8 cm below the hip line');
    const W = m.waist + 2, H = Math.max(m.hip + 4, W), L = m.length, z = zipFor(m.hand);
    if (6 + z > L - 3) throw new RangeError('length is too short for a zip that fits this hand');
    const f = quarter(W / 4 + 0.5, H / 4 + 0.5, m.hipDepth, L, 9);
    const b = quarter(W / 4 - 0.5, H / 4 - 0.5, m.hipDepth, L, 12);
    /* The extra zip sits on the back panel, leaning in from the side seam. */
    const lean = 0.22, dy = z * Math.cos(lean), dx = z * Math.sin(lean), x0 = b.topX - 3;
    const zip = [[r1(x0), 6], [r1(x0 - dx), r1(6 + dy)]];
    const pieces = [
      { name: 'Front', cut: 'cut 1 on fold', w: f.hipQ, h: L, path: f.path, darts: f.darts, fold: true },
      { name: 'Back', cut: 'cut 2, centre-back zip', w: b.hipQ, h: L, path: b.path, darts: b.darts, zip },
      { name: 'Reach-in lining', cut: 'cut 2 per zip', w: 14, h: z + 6, path: `M0 0H14V${z + 6}H0Z`, darts: [] },
      { name: 'Zip guard', cut: 'cut 1 per zip on fold', w: 4, h: z + 4, path: `M0 0H4V${z + 4}H0Z`, darts: [], fold: true }
    ];
    const cloth = 148, seam = 1.5, across = 2 * f.hipQ + 2 * b.hipQ + 6 * seam;   // usable width of 150 cm cloth
    const len = L + 7;                                                             // hem 4, seams 3
    const metres = Math.ceil(((across <= cloth ? len : 2 * len) + 10) / 10) / 10;  // +10 for the waistband
    return { kind: 'skirt', m, zipLength: z, pieces, metres,
      waistFinished: 2 * (f.topX - f.take) + 2 * (b.topX - b.take), hipFinished: 2 * f.hipQ + 2 * b.hipQ,
      waistband: r1(W + 3) };
  }

  /* Half-circle hooded cloak in four 45-degree gores, so it fits 150 cm cloth. */
  function cloak(m) {
    check(m, ['neck', 'drop', 'head', 'over']);
    const r = (m.neck + 4) / Math.PI, R = r + m.drop, s = Math.SQRT1_2, cloth = 148;
    if (R * s > cloth) throw new RangeError('drop is too long for 150 cm cloth');
    const path = `M${r1(r)} 0L${r1(R)} 0A${r1(R)} ${r1(R)} 0 0 1 ${r1(R * s)} ${r1(R * s)}L${r1(r * s)} ${r1(r * s)}A${r1(r)} ${r1(r)} 0 0 0 ${r1(r)} 0Z`;
    const hd = m.head / 2 + 1, hh = m.over / 2 + 5;
    const hood = `M0 ${r1(hh)}L0 ${r1(hh * 0.12)}Q0 0 ${r1(hd * 0.2)} 0L${r1(hd * 0.55)} 0Q${r1(hd)} 0 ${r1(hd)} ${r1(hh * 0.45)}L${r1(hd)} ${r1(hh * 0.8)}Q${r1(hd)} ${r1(hh)} ${r1(hd * 0.85)} ${r1(hh)}Z`;
    /* Two gores nest head to tail: the second is turned 180 degrees about the
     * middle of a square of side q = min(R, cloth). See tests/draft.test.js. */
    const q = Math.min(R, cloth), pair = Math.max(R, q) - Math.min(0, q - R);
    const metres = Math.ceil((2 * (pair + 3) + hh + 4) / 10) / 10;
    return { kind: 'cloak', m, r, R, nest: { q, pair }, metres, hem: Math.PI * R, neckline: Math.PI * r,
      pieces: [
        { name: 'Gore', cut: 'cut 4', w: R, h: R * s, path, darts: [] },
        { name: 'Hood', cut: 'cut 2 + 2 lining', w: hd, h: hh, path: hood, darts: [] }
      ] };
  }

  /* Pieces side by side at true scale; the viewBox is in centimetres. */
  function svg(d, o) {
    o = Object.assign({ ink: 'currentColor', accent: 'currentColor', fill: 'none', size: false }, o);
    const gap = 9, top = 11, H = Math.max(...d.pieces.map(p => p.h)) + top + 6;
    let x = 4, g = '';
    for (const p of d.pieces) {
      const w = Math.max(p.w, 24);   // room for the label
      g += `<g transform="translate(${r1(x)} ${top})"><path d="${p.path}" fill="${o.fill}" stroke="${o.ink}" stroke-width=".45"/>` +
        p.darts.map(t => `<path d="M${t.map(a => a.join(' ')).join('L')}" fill="none" stroke="${o.ink}" stroke-width=".35"/>`).join('') +
        (p.fold ? `<path d="M0 0V${r1(p.h)}" stroke="${o.ink}" stroke-width=".9" stroke-dasharray="3 1.5"/>` : '') +
        (p.zip ? `<path d="M${p.zip[0].join(' ')}L${p.zip[1].join(' ')}" stroke="${o.accent}" stroke-width="1.6" stroke-dasharray=".8 .5"/>` : '') +
        `<text x="0" y="-6.2" font-size="3.6" fill="${o.ink}">${p.name}</text><text x="0" y="-2.4" font-size="2.8" fill="${o.ink}">${p.cut}</text></g>`;
      x += w + gap;
    }
    const W = r1(x), dim = o.size ? ` width="${W}cm" height="${r1(H)}cm"` : '';
    return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${r1(H)}"${dim} font-family="sans-serif">${g}</svg>`;
  }

  return { skirt, cloak, svg, zipFor, LIMITS };
});
