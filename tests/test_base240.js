// Run with: node --test tests/test_base240.js
const test = require('node:test');
const assert = require('node:assert');
const path = require('node:path');
const { execFileSync } = require('node:child_process');
const B = require('../base240.js');

const str = x => x.d === 1n ? String(x.n) : `${x.n}/${x.d}`;

test('writes and reads the same text as Python', () => {
  const out = execFileSync('python', [path.join(__dirname, 'cases.py')], { encoding: 'utf8' });
  const cases = JSON.parse(out);
  assert.ok(cases.length > 1000);
  for (const [n, d, text] of cases) {
    const x = B.frac(BigInt(n), BigInt(d));
    assert.strictEqual(B.toText(x), text);
    assert.strictEqual(str(B.fromText(text)), str(x));
  }
});

test('refuses bad base 240 text', () => {
  const half = B.symbols.get(120), third = B.symbols.get(80), quarter = B.symbols.get(60);
  for (const t of ['', '-', '/', '1/', '/1', '1.', '.1', '1..2', '12', 'AA', '00', '01', 'K',
    '1.()', '1.(2', '1.2(3)', '1.(2)3', '1.(2)/3', '1.2/', '(1)', '--1', half + third + quarter])
    assert.throws(() => B.fromText(t), Error, t);
});

test('calculates exactly', () => {
  const ok = { '2,520': '2520', '0.1 + 0.2': '3/10', '1/3 + 1/4': '7/12', '(1/3+1/4)*2': '7/6',
    '2+3*4': '14', '10-4-3': '3', '8/4/2': '1', '-1/2': '-1/2', '2 × 3 ÷ 4': '3/2', '3 − 5': '-2',
    '.5': '1/2', '12,252,240': '12252240' };
  for (const [t, want] of Object.entries(ok)) assert.strictEqual(str(B.calculate(t)), want, t);
  for (const t of ['', '1/0', '1+', '(1', '1)', '1 2', '1,5', '1.2.3', '.', 'x', '1/(1-1)'])
    assert.throws(() => B.calculate(t), Error, t);
});

test('expands in other bases', () => {
  assert.deepStrictEqual(B.expand(B.frac(1n, 7n), 2520).digits, [360]);
  assert.deepStrictEqual(B.expand(B.frac(1n, 6n), 10), { negative: false, int: [0], digits: [1, 6], repeatAt: 1, cut: false });
  assert.ok(B.expand(B.frac(1n, 1009n), 240, 5).cut);
});
