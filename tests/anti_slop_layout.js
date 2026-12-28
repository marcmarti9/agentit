// Measures the "after" samples of the anti-slop examples in a real browser. Read by test_anti_slop_layout.py.
// Each frame holds one page at one width; every sample must keep the rules that can be measured.
const MONTH = '(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)';
const MES = '(?:ene|feb|mar|abr|may|jun|jul|ago|sept?|oct|nov|dic)';
const MONEY = /^(?:[€$]\s?)?\d[\d.,]*(?:\s?€)?$/;

function measure(frame) {
  const doc = frame.contentDocument, win = frame.contentWindow, width = frame.width | 0;
  const found = [];
  const demos = [...doc.querySelectorAll('.demo[data-side=after]')];
  const samples = demos.length
    ? demos.map((d) => ({ name: d.closest('section').id, root: d.shadowRoot, box: d }))
    : [{ name: 'screen', root: doc.body, box: doc.body }];
  if (doc.documentElement.scrollWidth > width) found.push(`page@${width}: sideways scrolling`);

  // A button in a header line keeps its distance from what is under it.
  for (const play of doc.querySelectorAll('.bar button')) {
    const demo = play.closest('.pane').querySelector('.demo');
    const gap = demo.getBoundingClientRect().top - play.getBoundingClientRect().bottom;
    if (gap < 8) found.push(`${play.closest('section').id}@${width}: the header button is ${Math.round(gap)}px from its sample`);
  }

  for (const { name, root, box } of samples) {
    const say = (what) => found.push(`${name}@${width}: ${what}`);
    const style = (e) => win.getComputedStyle(e);
    const up = (e) => e.parentElement || (e.parentNode && e.parentNode.host) || null;
    const visible = (e) => {
      const r = e.getBoundingClientRect();
      if (!r.width || !r.height) return false;
      for (let n = e; n; n = up(n)) if (style(n).opacity === '0' || style(n).visibility === 'hidden') return false;
      return true;
    };
    const union = (rects) => rects.length ? {
      left: Math.min(...rects.map((r) => r.left)), right: Math.max(...rects.map((r) => r.right)),
      top: Math.min(...rects.map((r) => r.top)), bottom: Math.max(...rects.map((r) => r.bottom)) } : null;
    const textRects = (node) => {
      if (node.nodeType === 3) {
        if (!node.textContent.trim()) return [];
        const range = doc.createRange();
        range.selectNodeContents(node);
        return [...range.getClientRects()].filter((r) => r.width);
      }
      return [...node.childNodes].flatMap(textRects);
    };
    const all = [...root.querySelectorAll('*')].filter((e) => !['STYLE', 'SCRIPT', 'PRE', 'NOSCRIPT'].includes(e.tagName));

    // 1. Columns: the same edge in every row.
    const groups = new Map();
    for (const row of all.filter((e) => e.matches('.row, tr, .rows a, .cols'))) {
      // A header outside its list shares the columns of the list that follows it.
      const key = row.matches('.cols') ? row.nextElementSibling : row.closest('table, ul') || row.parentNode;
      if (!visible(row)) continue;
      const cells = [...row.childNodes].filter((n) => (n.nodeType === 1 && visible(n)) || (n.nodeType === 3 && n.textContent.trim()))
        .map((n) => ({ text: n.textContent.trim().replace(/\s+/g, ' '), ink: union(textRects(n)),
          box: n.nodeType === 1 ? n.getBoundingClientRect() : union(textRects(n)),
          // Something drawn with its own background (a badge) is seen by its box; bare words, by the words.
          drawn: n.nodeType === 1 && (!union(textRects(n)) || style(n).backgroundColor !== 'rgba(0, 0, 0, 0)') }));
      // In a table or a grid the cell always lines up, so what has to line up is what is written in it.
      if (row.matches('tr, .rows a, .cols')) for (const c of cells) c.box = c.ink = c.drawn ? c.box : c.ink;
      if (!groups.has(key)) groups.set(key, []);
      groups.get(key).push(cells);
    }
    const spread = (values) => Math.max(...values) - Math.min(...values);
    const aligned = (cells) => ['box', 'ink'].some((kind) => ['left', 'right'].some((side) =>
      cells.every((c) => c[kind]) && spread(cells.map((c) => c[kind][side])) < 1));
    for (const rows of groups.values()) {
      if (rows.length < 2) continue;
      const column = (list, pick, label) => {
        const cells = list.map(pick);
        if (cells.length > 1 && !aligned(cells)) say(`column ${label} is not aligned: ${cells.map((c) => c.text).join(' | ')}`);
      };
      const first = rows.filter((r) => r.length);
      if (first.length > 1 && spread(first.map((r) => r[0].box.left)) >= 1) say(`column 1 is not aligned: ${first.map((r) => r[0].text).join(' | ')}`);
      const many = rows.filter((r) => r.length > 1);
      column(many, (r) => r[r.length - 1], 'last');
      for (const count of new Set(many.map((r) => r.length))) {
        const same = many.filter((r) => r.length === count);
        for (let i = 1; i < count - 1; i++) column(same, (r) => r[i], i + 1);
      }
      const amounts = many.flat().filter((c) => c.ink && MONEY.test(c.text) && /[€$]|[.,]\d\d$/.test(c.text));
      if (amounts.length > 1 && spread(amounts.map((c) => c.ink.right)) >= 1) say(`amounts are not right aligned: ${amounts.map((c) => c.text).join(' | ')}`);
    }

    // 2. One way to write money, dates and times.
    const spanish = root.querySelector('[lang=es]') !== null || box.lang === 'es';
    for (const e of all) {
      const text = [...e.childNodes].filter((n) => n.nodeType === 3).map((n) => n.textContent).join(' ').replace(/\s+/g, ' ').trim();
      if (!text) continue;
      const wrong = spanish
        ? [/\d,\d\d(?!\d| €)/, new RegExp(`\\d{1,2} ${MES}\\b(?! \\d{4})`, 'i')]
        : [/(?<![€\d.,])\b\d[\d,]*\.\d\d\b/, new RegExp(`\\b\\d{1,2} ${MONTH}\\b(?! \\d{4})`), new RegExp(`\\b${MONTH} \\d{1,2}\\b`),
          new RegExp(`\\b(?:Mon|Tue|Wed|Thu|Fri|Sat|Sun)\\w* \\d{1,2} ${MONTH}`)];
      wrong.push(/\d{4}-\d\d-\d\d|\d\/\d+\/\d/, /(?<![\d:])\d:\d\d/);
      if (wrong.some((w) => w.test(text))) say(`money, date or time written another way: ${text}`);
    }

    // 3. Fields and buttons of one height, one primary button.
    const controls = all.filter((e) => e.matches('input:not([type]), .btn') && visible(e));
    const heights = controls.map((e) => e.getBoundingClientRect().height);
    if (heights.length > 1 && spread(heights) >= 1) say(`fields and buttons differ in height: ${heights.map(Math.round).join(', ')}`);
    const primary = controls.filter((e) => e.matches('.primary'));
    if (primary.length > 1) say(`${primary.length} primary buttons`);

    // Fields stacked in one card: one left edge, one width, one gap.
    const stacks = new Map();
    for (const field of controls.filter((e) => e.matches('input'))) {
      const key = field.closest('.card, .block, form') || root;
      if (!stacks.has(key)) stacks.set(key, []);
      stacks.get(key).push(field.getBoundingClientRect());
    }
    for (const fields of stacks.values()) {
      if (fields.length < 2 || fields.some((f, i) => i && f.top < fields[i - 1].bottom)) continue;
      if (spread(fields.map((f) => f.left)) >= 1) say('fields do not share their left edge');
      if (spread(fields.map((f) => f.width)) >= 1) say('fields differ in width');
      const gaps = fields.slice(1).map((f, i) => f.top - fields[i].bottom);
      if (gaps.length > 1 && spread(gaps) >= 1) say(`gaps between fields differ: ${gaps.map(Math.round).join(', ')}`);
    }

    // Selecting never changes weight or size.
    for (const chosen of all.filter((e) => e.matches('[aria-current], .on') && visible(e))) {
      const other = [...chosen.parentNode.children].find((e) => e !== chosen && e.tagName === chosen.tagName && !e.matches('[aria-current], .on'));
      if (other && ['fontWeight', 'fontSize'].some((k) => style(chosen)[k] !== style(other)[k]))
        say(`the selected item changes weight or size: ${chosen.textContent.trim()}`);
    }

    // 4. Nothing cut off or outside its sample.
    const host = box.getBoundingClientRect();
    for (const e of all) {
      if (!visible(e) || e.closest('svg')) continue;
      const r = e.getBoundingClientRect(), s = style(e);
      if (r.left < host.left - 1 || r.right > host.right + 1) say(`outside its sample: ${e.tagName} ${e.textContent.trim().slice(0, 30)}`);
      if ((s.overflowX !== 'visible' || s.textOverflow === 'ellipsis') && e.tagName !== 'INPUT' && e.scrollWidth > e.clientWidth + 1)
        say(`cut off: ${e.textContent.trim().slice(0, 30)}`);
      if (e.tagName === 'INPUT' && !e.type.match(/checkbox|radio/) && e.scrollWidth > e.clientWidth + 1) say(`cut off in a field: ${e.value}`);
      if (e.matches('.btn') && union(textRects(e)).bottom - union(textRects(e)).top > parseFloat(s.fontSize) * 1.9)
        say(`button label on two lines: ${e.textContent.trim()}`);
    }

    // 5. Contrast and smallest text.
    const rgb = (v) => (v.match(/[\d.]+/g) || []).map(Number);
    const light = ([r, g, b]) => [r, g, b].map((c) => (c /= 255) <= 0.03928 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4)
      .reduce((sum, c, i) => sum + c * [0.2126, 0.7152, 0.0722][i], 0);
    for (const e of all) {
      if (![...e.childNodes].some((n) => n.nodeType === 3 && n.textContent.trim()) || !visible(e)) continue;
      const s = style(e), svg = e.ownerSVGElement;
      let back = null;
      for (let n = e; n && !back; n = up(n)) {
        const c = rgb(style(n).backgroundColor);
        if (c.length === 3 || c[3] === 1) back = c;
      }
      const a = light(rgb(svg ? s.fill : s.color)), b = light(back || [255, 255, 255]);
      const ratio = (Math.max(a, b) + 0.05) / (Math.min(a, b) + 0.05);
      const size = parseFloat(s.fontSize) * (svg ? svg.getBoundingClientRect().width / svg.viewBox.baseVal.width : 1);
      const large = size >= 24 || (size >= 18.66 && s.fontWeight >= 700);
      if (ratio < (large ? 3 : 4.5)) say(`contrast ${ratio.toFixed(2)}: ${e.textContent.trim().slice(0, 30)}`);
      if (size < 11.95) say(`text of ${size.toFixed(1)}px: ${e.textContent.trim().slice(0, 30)}`);
    }

    // 6. Touch targets on a phone.
    if (width <= 390) {
      for (const e of all.filter((x) => x.matches('input:not([type]), .btn, a.row, label.row, label.o, .nav a, .tabs a, small a, .rows a, .side a'))) {
        if (visible(e) && e.getBoundingClientRect().height < 43.5) say(`touch target under 44px: ${e.textContent.trim().slice(0, 30) || e.tagName}`);
      }
    }

    // 7. What a card holds starts on its left edge, or ends on its right one.
    for (const card of all.filter((e) => e.matches('.card, .block') && !e.matches('table, svg') && style(e).display !== 'flex')) {
      const r = card.getBoundingClientRect(), s = style(card);
      const left = r.left + parseFloat(s.borderLeftWidth) + parseFloat(s.paddingLeft);
      const right = r.right - parseFloat(s.borderRightWidth) - parseFloat(s.paddingRight);
      for (const child of card.children) {
        if (child.tagName === 'STYLE' || child.tagName === 'svg' || !visible(child)) continue;
        const parts = textRects(child).concat([child, ...child.querySelectorAll('input, button, img, .btn, .ic, .none, .card')]
          .filter((x) => x.matches('input, button, img, .btn, .ic, .none, .card')).map((x) => x.getBoundingClientRect()));
        const ink = union(parts);
        if (ink && Math.abs(ink.left - left) >= 1 && Math.abs(ink.right - right) >= 1)
          say(`off the card's edges by ${Math.round(ink.left - left)}px: ${child.textContent.trim().slice(0, 30)}`);
      }
    }
  }
  return found;
}

window.addEventListener('load', () => setTimeout(() => {
  let found;
  try {
    found = [...document.querySelectorAll('iframe')].flatMap(measure);
  } catch (error) {
    found = [`the measurement failed: ${error.stack}`];
  }
  document.getElementById('result').textContent = JSON.stringify([...new Set(found)]);
}, 1500));
