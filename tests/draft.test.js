// node --test tests/
const test = require('node:test'), A = require('node:assert'), fs = require('fs'), path = require('path');
const D = require('../patterns/draft.js');
const near = (a, b, e = 0.05) => A.ok(Math.abs(a - b) <= e, `${a} is not near ${b}`);

test('sewn skirt equals body plus ease, over the whole size range', () => {
  for (let waist = 55; waist <= 165; waist += 5) for (let hip = 75; hip <= 185; hip += 5) {
    const s = D.skirt({ waist, hip, length: 60, hand: 21 });
    near(s.waistFinished, waist + 2);
    near(s.hipFinished, Math.max(hip + 4, waist + 2));
  }
});

test('darts never overlap and stay on the panel', () => {
  for (const [waist, hip] of [[60, 110], [70, 96], [90, 130], [100, 100], [60, 130]])
    for (const p of D.skirt({ waist, hip, length: 60, hand: 21 }).pieces) {
      let last = 0;
      for (const d of p.darts) { A.ok(d[0][0] > last); last = d[2][0]; }
      A.ok(last < p.w);
    }
});

test('the zip admits the hand it was measured for, and lies on the back panel', () => {
  for (let hand = 14; hand <= 30; hand++) {
    const s = D.skirt({ waist: 72, hip: 98, length: 60, hand }), b = s.pieces[1];
    A.ok(2 * s.zipLength >= hand + 8);
    for (const [x, y] of b.zip) A.ok(x > 0 && x < b.w && y > 0 && y < b.h);
    A.ok(b.darts.every(d => d[2][0] < b.zip[0][0]), 'zip crosses a dart at the waist');
  }
});

test('cloak neckline equals neck plus ease', () => {
  const c = D.cloak({ neck: 38, drop: 140, head: 57, over: 66 });
  near(c.neckline, 42);
});

test('two gores nest without overlapping, inside the cloth', () => {
  for (const drop of [80, 110, 135, 140, 160]) {
    const c = D.cloak({ neck: 38, drop, head: 57, over: 66 }), { q, pair } = c.nest;
    const inGore = (x, y) => { const d = Math.hypot(x, y); return y > 0.01 && y < x - 0.01 && d > c.r && d < c.R; };
    let minX = 1e9, maxX = -1e9;
    for (let x = -80; x < 220; x += 1) for (let y = -80; y < 220; y += 1) {
      const a = inGore(x, y), b = inGore(q - x, q - y);
      A.ok(!(a && b), 'overlap');
      if (a || b) { A.ok(y >= 0 && y <= 148, 'off the cloth'); minX = Math.min(minX, x); maxX = Math.max(maxX, x); }
    }
    A.ok(maxX - minX <= pair + 1);
  }
});

test('nonsense measurements are refused', () => {
  A.throws(() => D.skirt({ waist: 7, hip: 98, length: 60, hand: 21 }), RangeError);
  A.throws(() => D.skirt({ waist: 72, hip: NaN, length: 60, hand: 21 }), RangeError);
  A.throws(() => D.cloak({ neck: 38, drop: 400, head: 57, over: 66 }), RangeError);
});

test('each site carries the current drafting code', () => {
  const want = fs.readFileSync(path.join(__dirname, '../patterns/draft.js'), 'utf8');
  for (const s of ['extrazipper', 'holidaystoo'])
    A.equal(fs.readFileSync(path.join(__dirname, '../sites', s, 'draft.js'), 'utf8'), want, 'run: make sites');
});
