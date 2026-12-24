// Base 240 for the web page: the same system as the Python files, in exact
// arithmetic (BigInt fractions). Works in the browser (Base240) and in Node.
(function (root) {
  'use strict';

  const BIG = [120, 80, 60, 48, 40, 30, 24, 20];
  const BIG_CHARS = [937, 438, 397, 606, 662, 546, 580, 1039].map(c => String.fromCharCode(c));
  const symbols = new Map(BIG.map((v, i) => [v, BIG_CHARS[i]]));
  for (let n = 1; n < 20; n++) symbols.set(n, n < 10 ? String(n) : String.fromCharCode(n + 55));
  const values = new Map([...symbols].map(([v, s]) => [s, v]));

  // The fewest symbols for each digit; in a tie, the biggest symbol first.
  const spellings = [];
  const better = (a, b) => {
    if (!b) return true;
    if (a.length !== b.length) return a.length < b.length;
    const i = a.findIndex((v, k) => v !== b[k]);
    return i >= 0 && a[i] > b[i];
  };
  for (let mask = 0; mask < 256; mask++) {
    const big = BIG.filter((_, i) => mask >> i & 1);
    for (let unit = 0; unit < 20; unit++) {
      const s = unit ? [...big, unit] : big;
      const total = s.reduce((a, b) => a + b, 0);
      if (total < 240 && better(s, spellings[total])) spellings[total] = s;
    }
  }

  // Exact fractions: {n, d}, reduced, d > 0.
  const abs = a => a < 0n ? -a : a;
  const gcd = (a, b) => { while (b) [a, b] = [b, a % b]; return a; };
  function frac(n, d = 1n) {
    if (d === 0n) throw new Error('You can’t divide by zero');
    if (d < 0n) { n = -n; d = -d; }
    const g = gcd(abs(n), d);
    return { n: n / g, d: d / g };
  }

  // Digits of x in a base. repeatAt is where the repeating part starts, or -1.
  // cut means there are more digits than we kept.
  function expand(x, base = 240, most = 60) {
    const B = BigInt(base), n = abs(x.n);
    let whole = n / x.d, rest = n % x.d;
    const int = [];
    do { int.unshift(Number(whole % B)); whole /= B; } while (whole);
    const digits = [], seen = new Map();
    while (rest && !seen.has(rest) && digits.length < most) {
      seen.set(rest, digits.length);
      rest *= B;
      digits.push(Number(rest / x.d));
      rest %= x.d;
    }
    const repeatAt = rest && seen.has(rest) ? seen.get(rest) : -1;
    return { negative: x.n < 0n, int, digits, repeatAt, cut: rest !== 0n && repeatAt < 0 };
  }

  const digitText = v => v ? spellings[v].map(s => symbols.get(s)).join(' ') : '0';

  function toText(x) {
    const e = expand(x, 240, 1000);
    if (e.cut) throw new Error('Too many digits to write');
    const write = list => list.map(digitText).join(' / ');
    let text = (e.negative ? '-' : '') + write(e.int);
    if (e.digits.length) {
      const at = e.repeatAt < 0 ? e.digits.length : e.repeatAt, parts = [];
      if (at) parts.push(write(e.digits.slice(0, at)));
      if (at < e.digits.length) parts.push('(' + write(e.digits.slice(at)) + ')');
      text += ' . ' + parts.join(' / ');
    }
    return text;
  }

  function readDigit(text) {
    if (text === '0') return 0;
    if (!text) throw new Error('There’s an empty digit');
    const read = [...text].map(s => {
      if (!values.has(s)) throw new Error(`“${s}” isn’t a symbol of this system`);
      return values.get(s);
    });
    if (new Set(read).size < read.length) throw new Error('A digit can’t use the same symbol twice');
    if (read.filter(v => v < 20).length > 1) throw new Error('A digit can only have one symbol below 20');
    const total = read.reduce((a, b) => a + b, 0);
    if (total >= 240) throw new Error(`A digit has to stay below 240, and that one is ${total}`);
    return total;
  }

  function fromText(text) {
    text = text.replace(/\s/g, '');
    const m = /^(-?)([^-.()]+)(?:\.(?:([^-.()]+?)(?:\/(?=\()|$))?(?:\(([^-.()]+)\))?)?$/.exec(text);
    if (!m || text.endsWith('.')) throw new Error('That isn’t a finished number yet');
    const read = part => {
      const list = part ? part.split('/').map(readDigit) : [];
      return [list.reduce((a, d) => a * 240n + BigInt(d), 0n), 240n ** BigInt(list.length)];
    };
    const [whole] = read(m[2]), [fixed, size] = read(m[3]);
    let n = whole * size + fixed, d = size;
    if (m[4]) {
      const [rep, period] = read(m[4]);
      n = n * (period - 1n) + rep;
      d = size * (period - 1n);
    }
    return frac(m[1] ? -n : n, d);
  }

  // Base 10 sums: 2,520   0.1 + 0.2   (1/3 + 1/4) * 2
  function calculate(text) {
    if (text.length > 200) throw new Error('That’s too long for me');
    const tokens = text.match(/[\d.,]+|\S/g) || [];
    let i = 0;
    const number = t => {
      if (!/^(\d+|\d{1,3}(,\d{3})+)?(\.\d+)?$/.test(t)) throw new Error(`I can’t read “${t}”`);
      const [a, b = ''] = t.replace(/,/g, '').split('.');
      return frac(BigInt((a || '0') + b), 10n ** BigInt(b.length));
    };
    const atom = () => {
      const t = tokens[i++];
      if (t === undefined) throw new Error('That sum isn’t finished');
      if (t === '-' || t === '−') { const a = atom(); return frac(-a.n, a.d); }
      if (t === '(') {
        const a = sum();
        if (tokens[i++] !== ')') throw new Error('A bracket isn’t closed');
        return a;
      }
      return number(t);
    };
    const product = () => {
      let a = atom();
      while (/^[*×/÷]$/.test(tokens[i] || '')) {
        const times = /[*×]/.test(tokens[i++]), b = atom();
        a = times ? frac(a.n * b.n, a.d * b.d) : frac(a.n * b.d, a.d * b.n);
      }
      return a;
    };
    const sum = () => {
      let a = product();
      while (/^[+−-]$/.test(tokens[i] || '')) {
        const plus = tokens[i++] === '+', b = product();
        a = frac(a.n * b.d + (plus ? 1n : -1n) * b.n * a.d, a.d * b.d);
      }
      return a;
    };
    const result = sum();
    if (i < tokens.length) throw new Error(`I didn’t expect “${tokens[i]}” there`);
    return result;
  }

  const api = { BIG, symbols, spellings, frac, expand, digitText, toText, fromText, calculate };
  if (typeof module !== 'undefined') module.exports = api; else root.Base240 = api;
})(this);
