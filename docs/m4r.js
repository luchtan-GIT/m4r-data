/* M4R shared helpers: record cards, track bands, one shared player. */
(function (w) {
  var NS = 'http://www.w3.org/2000/svg', WIN = 15;
  var RAW = 'https://raw.githubusercontent.com/luchtan-GIT/m4r-data/main/tracks/';
  var DARK = { '#2C4A8C': 1, '#C8412A': 1, '#161616': 1, '#55684A': 1 };

  function el(tag, attrs, parent, svg) {
    var e = svg ? document.createElementNS(NS, tag) : document.createElement(tag);
    if (attrs) for (var k in attrs) e.setAttribute(k, attrs[k]);
    if (parent) parent.appendChild(e);
    return e;
  }
  /* A record's cover, or a plain field with its title while it has none. */
  function cover(r, parent, lazy) {
    if (r.cover) return el('img', { src: r.cover, alt: 'Cover of ' + r.title, loading: lazy ? 'lazy' : 'eager', width: 600, height: 600 }, parent);
    var d = el('div', { class: 'cover-blank', role: 'img', 'aria-label': r.title }, parent);
    el('span', {}, d).textContent = r.title;
    return d;
  }
  /* A record's cover and title, linking to its page. */
  function card(r) {
    var a = el('a', { class: 'cover-card', href: 'record.html?r=' + r.slug });
    cover(r, a, true);
    el('span', { class: 't' }, a).textContent = r.title;
    el('span', { class: 'y' }, a).textContent = r.date;
    return a;
  }
  /* One coloured band per piece: a thread for each note in its first moments. */
  function band(t, col, holder) {
    var svg = el('svg', { viewBox: '0 0 300 44', preserveAspectRatio: 'none', 'aria-hidden': 'true' }, holder, true);
    el('rect', { x: 0, y: 0, width: 300, height: 44, fill: col }, svg, true);
    var thread = DARK[col] ? '#EFEBE3' : '#161616';
    (t.fp || []).forEach(function (o) {
      var x = 4 + o[0] / WIN * 292;
      el('line', { x1: x, y1: 6, x2: x, y2: 38, stroke: thread, 'stroke-width': 1 + 1.6 * o[1], 'vector-effect': 'non-scaling-stroke' }, svg, true);
    });
    return svg;
  }
  function mmss(s) { s = Math.round(s); return Math.floor(s / 60) + ':' + ('0' + (s % 60)).slice(-2); }
  function audioUrl(slug) { return RAW + slug + '/audio.mp3'; }
  function toast(msg) {
    var t = document.getElementById('toast') || el('div', { class: 'toast', id: 'toast', role: 'status' }, document.body);
    t.textContent = msg; t.classList.add('on');
    clearTimeout(toast._t); toast._t = setTimeout(function () { t.classList.remove('on'); }, 3200);
  }
  function copy(text, msg) {
    if (navigator.clipboard) navigator.clipboard.writeText(text).then(function () { toast(msg); }, function () { toast(text); });
    else toast(text);
  }
  /* Critic prose: paragraphs split on blank lines, *words* in italics. */
  function prose(parent, text) {
    (text || '').split(/\n\s*\n/).forEach(function (para) {
      para = para.trim(); if (!para) return;
      var p = el('p', {}, parent);
      para.split(/(\*[^*\n]+\*)/).forEach(function (seg) {
        if (/^\*[^*]+\*$/.test(seg)) el('em', {}, p).textContent = seg.slice(1, -1);
        else if (seg) p.appendChild(document.createTextNode(seg.replace(/\n/g, ' ')));
      });
    });
  }
  /* The two critics on one track, side by side. */
  function critics(t, parent) {
    var wrap = el('div', { class: 'critic-pair' }, parent);
    [['Robach', 'robach', '#2C4A8C'], ['Goghbot', 'goghbot', '#C9952B']].forEach(function (c) {
      var a = el('article', { class: 'analysis', style: 'border-color:' + c[2] }, wrap);
      el('p', { class: 'label' }, a).textContent = c[0];
      prose(a, t.critiques[c[1]]);
    });
    return wrap;
  }
  var player = new Audio(), playing = null;
  function stop() { if (!playing) return; player.pause(); playing.row.classList.remove('playing'); playing.btn.textContent = 'listen'; playing = null; }
  function toggle(slug, row, btn) {
    if (playing && playing.row === row) { stop(); return; }
    stop(); player.src = audioUrl(slug);
    var p = player.play(); if (p && p.catch) p.catch(function () { stop(); toast('This piece could not be played here.'); });
    playing = { row: row, btn: btn }; row.classList.add('playing'); btn.textContent = 'pause';
  }
  player.addEventListener('ended', stop);
  function loadRecords() { return fetch('media/records.json').then(function (r) { return r.json(); }); }
  w.M4R = { el: el, card: card, band: band, mmss: mmss, audioUrl: audioUrl, toast: toast, copy: copy, toggle: toggle, loadRecords: loadRecords, prose: prose, critics: critics, cover: cover };
})(window);
