/* ==========================================================
   La divisió. Múltiples i divisors (unitat 3) · 5é de Primària — ginys interactius
   Cada <div class="widget" data-w="nom"> es munta amb W["nom"](div).
   ========================================================== */
(function () {
  "use strict";
  var root = document.documentElement, NS = "http://www.w3.org/2000/svg";
  var LANGS = ["va", "es", "en"], HTML_LANG = { va: "ca-ES-valencia", es: "es", en: "en" };
  var lang = root.getAttribute("data-lang") || "va";
  var refreshers = [];
  function onLang(fn) { refreshers.push(fn); }
  function T(va, es, en) { return lang === "es" ? es : lang === "en" ? en : va; }
  function L3(va, es, en) { return '<span data-l="va">' + va + '</span><span data-l="es">' + es + '</span><span data-l="en">' + en + "</span>"; }
  function store(k, v) { try { if (v === undefined) return localStorage.getItem(k); localStorage.setItem(k, v); } catch (e) { return null; } }
  function rnd(a, b) { return a + Math.random() * (b - a); }
  function rint(a, b) { return Math.floor(rnd(a, b + 1)); }
  function pick(arr) { return arr[Math.floor(Math.random() * arr.length)]; }
  function shuffle(a) { for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
  /* nombres: 4 xifres sense separador i, de 5 en amunt, amb espai fi (en anglés, coma des de 1 000) */
  function nf(n) {
    var s = String(n);
    if (lang === "en") return n >= 1000 ? s.replace(/\B(?=(\d{3})+(?!\d))/g, ",") : s;
    return n >= 10000 ? s.replace(/\B(?=(\d{3})+(?!\d))/g, "\u202F") : s;
  }
  /* executa fn amb nombres aleatoris repetibles (per a tornar a escriure un problema en un altre idioma) */
  function seeded(seed, fn) {
    var a = seed >>> 0, saved = Math.random;
    Math.random = function () { a = (a + 0x6D2B79F5) >>> 0; var t = a; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
    try { return fn(); } finally { Math.random = saved; }
  }
  function num(s) { s = String(s).replace(/[\s.,\u202F\u00a0']/g, ""); return /^\d+$/.test(s) ? Number(s) : NaN; }
  var DV = { va: ":", es: ":", en: "÷" };
  function dsign() { return DV[lang]; }

  /* ---------- DOM i SVG ---------- */
  function h(tag, attrs, parent, html) {
    var e = document.createElement(tag);
    for (var k in attrs || {}) e.setAttribute(k, attrs[k]);
    if (html != null) e.innerHTML = html;
    if (parent) parent.appendChild(e);
    return e;
  }
  function sv(tag, attrs, parent, text) {
    var e = document.createElementNS(NS, tag);
    for (var k in attrs || {}) e.setAttribute(k, attrs[k]);
    if (text != null) e.textContent = text;
    if (parent) parent.appendChild(e);
    return e;
  }
  function clear(e) { while (e.firstChild) e.removeChild(e.firstChild); }
  function btn(parent, html, cls, onClick) {
    var b = h("button", { type: "button", class: "btn " + (cls || "") }, parent, html);
    if (onClick) b.addEventListener("click", onClick);
    return b;
  }
  function layout(w) {
    var row = h("div", { class: "wrow" }, w);
    var wrap = h("div", { class: "board-wrap" }, row);
    var side = h("div", { class: "side" }, row);
    return { row: row, wrap: wrap, side: side };
  }
  function numInput(parent, label, val, wide) {
    var lb = h("label", { class: "numin" + (wide ? " wide" : "") }, parent);
    var sp = h("span", {}, lb, label);
    var inp = h("input", { type: "text", inputmode: "numeric", autocomplete: "off", value: val == null ? "" : val }, lb);
    inp.lab = sp;
    return inp;
  }
  function stars(el, ok, tot) { el.textContent = "⭐ " + ok + " / " + tot; }
  function feedback(fb, good, html) { fb.className = "feedback " + (good ? "ok" : "ko"); fb.innerHTML = html; }

  /* ---------- confeti ---------- */
  function party() {
    var box = document.getElementById("confetti");
    if (!box) return;
    var cols = ["#ec4899", "#8b5cf6", "#3b82f6", "#16a34a", "#f97316", "#facc15", "#14b8a6"];
    for (var i = 0; i < 70; i++) {
      var it = h("i", {}, box);
      it.style.left = rnd(0, 100) + "vw"; it.style.background = pick(cols);
      it.style.animationDuration = rnd(1.4, 2.8) + "s"; it.style.animationDelay = rnd(0, .4) + "s";
      it.style.transform = "rotate(" + rint(0, 360) + "deg)";
    }
    setTimeout(function () { clear(box); }, 3400);
  }

  /* ---------- pantalla completa ---------- */
  function addFullscreen(w) {
    var b = h("button", { type: "button", class: "fs-btn", title: "⛶" }, w, "⛶");
    b.addEventListener("click", function () {
      var fe = document.fullscreenElement || document.webkitFullscreenElement;
      if (fe) { (document.exitFullscreen || document.webkitExitFullscreen).call(document); return; }
      var rq = w.requestFullscreen || w.webkitRequestFullscreen;
      if (rq) rq.call(w);
    });
    function lab() { b.setAttribute("aria-label", T("Pantalla completa", "Pantalla completa", "Full screen")); b.title = b.getAttribute("aria-label"); }
    lab(); onLang(lab);
  }

  var W = {};

  /* =====================================================
     DIVISIÓ LLARGA (disposició de l'escola: dividend | divisor, quocient davall del divisor)
     ===================================================== */
  function longDiv(D, d) {
    var ds = String(D).split("").map(Number), n = ds.length, k = 0, cur = 0, steps = [];
    while (k < n && cur < d) { cur = cur * 10 + ds[k]; k++; }
    if (cur < d) return { D: D, d: d, q: 0, r: D, steps: [], first: n, ds: ds };
    var i = k - 1, curStr = String(cur), qs = "";
    for (;;) {
      var q = Math.floor(cur / d), prod = q * d, rem = cur - prod;
      steps.push({ end: i, cur: cur, curStr: curStr, q: q, prod: prod, rem: rem, down: i + 1 < n ? ds[i + 1] : null });
      qs += q;
      if (i + 1 >= n) break;
      i++; curStr = String(rem) + ds[i]; cur = rem * 10 + ds[i];
    }
    return { D: D, d: d, q: Number(qs), r: steps[steps.length - 1].rem, steps: steps, first: k, ds: ds };
  }
  /* Construeix els elements del dibuix i la llista d'esdeveniments (un per pas). */
  function divModel(D, d, explicit) {
    var L = longDiv(D, d), items = [], evs = [], n = L.ds.length;
    var qlen = Math.max(1, L.steps.length), dlen = String(d).length;
    function ev(kind, s) { evs.push({ kind: kind, s: s }); return evs.length - 1; }
    // fila 0: dividend i divisor (sempre visibles)
    L.ds.forEach(function (x, c) { items.push({ t: "dg", col: c, row: 0, txt: String(x), cls: "", ev: -1, id: "D" + c }); });
    if (!L.steps.length) {
      var e0 = ev("none", null);
      items.push({ t: "q", pos: 0, txt: "0", ev: e0 });
      return { L: L, items: items, evs: evs, n: n, qlen: 1, dlen: dlen, rows: 1, explicit: explicit };
    }
    var rowOf = function (s) { return explicit ? 2 * s + 2 : s + 1; };   // fila del residu del pas s
    L.steps.forEach(function (st, s) {
      var c0 = st.end - st.curStr.length + 1, curRow = s === 0 ? 0 : rowOf(s - 1);
      if (s === 0) items.push({ t: "box", c0: c0, c1: st.end, row: curRow, ev: ev("take", st), only: true });
      var eq = ev("q", st);
      items.push({ t: "box", c0: c0, c1: st.end, row: curRow, ev: eq, only: true, cls: "take" });
      items.push({ t: "q", pos: s, txt: String(st.q), ev: eq });
      var es = ev("sub", st), rr = rowOf(s), rs = String(st.rem);
      if (explicit) {
        var ps = String(st.prod), pr = rr - 1;
        ps.split("").forEach(function (x, j) { items.push({ t: "dg", col: st.end - ps.length + 1 + j, row: pr, txt: x, cls: "prod", ev: es }); });
        items.push({ t: "minus", col: st.end - ps.length + 1, row: pr, ev: es });
        items.push({ t: "line", c0: Math.min(c0, st.end - ps.length + 1), c1: st.end, row: pr, ev: es });
      }
      rs.split("").forEach(function (x, j) { items.push({ t: "dg", col: st.end - rs.length + 1 + j, row: rr, txt: x, cls: "rem", ev: es }); });
      if (st.down != null) {
        var ed = ev("down", st);
        items.push({ t: "dg", col: st.end + 1, row: rr, txt: String(st.down), cls: "down", ev: ed });
        items.push({ t: "arrow", col: st.end + 1, row: rr, ev: ed, only: true });
      }
    });
    ev("end", null);
    var last = L.steps.length - 1;
    return { L: L, items: items, evs: evs, n: n, qlen: qlen, dlen: dlen, rows: rowOf(last) + 1, explicit: explicit };
  }
  var CW = 30, RH = 44, PADL = 36, TOP = 46;
  function divDraw(svg, M, cur) {
    clear(svg);
    var n = M.n, x0 = PADL + n * CW + 22, boxW = Math.max(M.dlen, M.qlen) * CW + 16;
    var Wd = x0 + boxW + 14, Hd = TOP + (M.rows - 1) * RH + 22;
    svg.setAttribute("viewBox", "0 0 " + Wd + " " + Hd);
    svg.style.maxWidth = Math.round(Wd * 1.55) + "px";
    function cx(c) { return PADL + c * CW + CW / 2; }
    function ry(r) { return TOP + r * RH; }
    var gB = sv("g", {}, svg), gT = sv("g", {}, svg);
    // caseta
    sv("path", { d: "M" + (x0 - 12) + " " + (TOP - 34) + "V" + (TOP + 12) + "H" + (x0 - 12 + boxW), class: "dv-line" }, gT);
    String(M.L.d).split("").forEach(function (x, j) { sv("text", { x: x0 + j * CW + CW / 2, y: TOP, class: "dg dvs" }, gT, x); });
    M.items.forEach(function (it) {
      if (it.ev > cur) return;
      if (it.only && it.ev !== cur) return;
      var now = it.ev === cur && it.ev >= 0;
      if (it.t === "dg") sv("text", { x: cx(it.col), y: ry(it.row), class: "dg " + it.cls + (now ? " now pop" : "") }, gT, it.txt);
      else if (it.t === "q") sv("text", { x: x0 + it.pos * CW + CW / 2, y: ry(1), class: "dg qd" + (now ? " now pop" : "") }, gT, it.txt);
      else if (it.t === "minus") sv("text", { x: cx(it.col) - CW * 0.78, y: ry(it.row) - 2, class: "dg prod minus" + (now ? " pop" : "") }, gT, "−");
      else if (it.t === "line") sv("path", { d: "M" + (PADL + it.c0 * CW - 4) + " " + (ry(it.row) + 11) + "H" + (PADL + (it.c1 + 1) * CW + 2), class: "sub-line" }, gT);
      else if (it.t === "box") sv("rect", { x: PADL + it.c0 * CW - 3, y: ry(it.row) - 31, width: (it.c1 - it.c0 + 1) * CW + 6, height: 40, rx: 10, class: "take-box pop" }, gB);
      else if (it.t === "arrow") {
        var ax = cx(it.col);
        sv("path", { d: "M" + ax + " " + (ry(0) + 10) + "V" + (ry(it.row) - 34), class: "down-arrow" }, gB);
        sv("path", { d: "M" + (ax - 7) + " " + (ry(it.row) - 42) + "L" + ax + " " + (ry(it.row) - 32) + "L" + (ax + 7) + " " + (ry(it.row) - 42), class: "down-arrow" }, gB);
      }
    });
    // última passa: quocient i residu destacats
    if (M.evs[cur] && M.evs[cur].kind === "end") {
      var q = String(M.L.q), last = M.L.steps[M.L.steps.length - 1], rs = String(M.L.r);
      sv("rect", { x: x0 - 4, y: ry(1) - 31, width: q.length * CW + 8, height: 40, rx: 10, class: "fin-q pop" }, gB);
      var rr = M.explicit ? 2 * (M.L.steps.length - 1) + 2 : M.L.steps.length;
      sv("rect", { x: PADL + (last.end - rs.length + 1) * CW - 4, y: ry(rr) - 31, width: rs.length * CW + 8, height: 40, rx: 10, class: "fin-r pop" }, gB);
    }
  }
  function times(a, b) { return nf(a) + " × " + nf(b); }
  function divText(M, e) {
    var E = M.evs[e], d = M.L.d, D = M.L.D;
    if (!E) return "";
    var st = E.s;
    if (E.kind === "none") return T("El divisor és més gran que el dividend: no hi cap ni una vegada. Quocient 0, residu " + nf(D) + ".", "El divisor es mayor que el dividendo: no cabe ni una vez. Cociente 0, resto " + nf(D) + ".", "The divisor is bigger than the dividend: it doesn't fit even once. Quotient 0, remainder " + nf(D) + ".");
    if (E.kind === "take") {
      var dl = String(d).length;
      if (M.L.first > dl) {
        var sh = String(D).slice(0, dl);
        return T("Agafem xifres del dividend. Amb " + dl + " xifres tenim <b>" + sh + "</b>, però " + sh + " &lt; " + nf(d) + ": no hi cap. N'agafem una més: <b>" + nf(st.cur) + "</b>.",
          "Cogemos cifras del dividendo. Con " + dl + " cifras tenemos <b>" + sh + "</b>, pero " + sh + " &lt; " + nf(d) + ": no cabe. Cogemos una más: <b>" + nf(st.cur) + "</b>.",
          "Take digits from the dividend. With " + dl + " digits we have <b>" + sh + "</b>, but " + sh + " &lt; " + nf(d) + ": it doesn't fit. Take one more: <b>" + nf(st.cur) + "</b>.");
      }
      return T("Agafem tantes xifres com té el divisor (" + dl + "): <b>" + nf(st.cur) + "</b>. Com que " + nf(st.cur) + " ≥ " + nf(d) + ", el divisor hi cap.",
        "Cogemos tantas cifras como tiene el divisor (" + dl + "): <b>" + nf(st.cur) + "</b>. Como " + nf(st.cur) + " ≥ " + nf(d) + ", el divisor cabe.",
        "Take as many digits as the divisor has (" + dl + "): <b>" + nf(st.cur) + "</b>. Since " + nf(st.cur) + " ≥ " + nf(d) + ", the divisor fits.");
    }
    if (E.kind === "q") {
      if (st.q === 0) return T(nf(d) + " no cap en <b>" + nf(st.cur) + "</b> (" + nf(st.cur) + " &lt; " + nf(d) + "): escrivim un <b>0</b> al quocient.",
        nf(d) + " no cabe en <b>" + nf(st.cur) + "</b> (" + nf(st.cur) + " &lt; " + nf(d) + "): escribimos un <b>0</b> en el cociente.",
        nf(d) + " doesn't fit into <b>" + nf(st.cur) + "</b> (" + nf(st.cur) + " &lt; " + nf(d) + "): we write a <b>0</b> in the quotient.");
      var nx = st.q < 9 ? (st.q + 1) * d : null;
      var more = nx == null ? "" : T(", però " + times(st.q + 1, d) + " = " + nf(nx) + " ja es passa", ", pero " + times(st.q + 1, d) + " = " + nf(nx) + " ya se pasa", ", but " + times(st.q + 1, d) + " = " + nf(nx) + " is too big");
      return T("Quantes vegades cap " + nf(d) + " en <b>" + nf(st.cur) + "</b>? Tantegem amb la taula: " + times(st.q, d) + " = " + nf(st.prod) + more + ". Escrivim <b>" + st.q + "</b> al quocient.",
        "¿Cuántas veces cabe " + nf(d) + " en <b>" + nf(st.cur) + "</b>? Tanteamos con la tabla: " + times(st.q, d) + " = " + nf(st.prod) + more + ". Escribimos <b>" + st.q + "</b> en el cociente.",
        "How many times does " + nf(d) + " go into <b>" + nf(st.cur) + "</b>? Estimate with the table: " + times(st.q, d) + " = " + nf(st.prod) + more + ". Write <b>" + st.q + "</b> in the quotient.");
    }
    if (E.kind === "sub") {
      var ok = " " + nf(st.rem) + " &lt; " + nf(d) + " ✔";
      if (M.explicit) return T("Multipliquem i restem: " + times(st.q, d) + " = " + nf(st.prod) + "; " + nf(st.cur) + " − " + nf(st.prod) + " = <b>" + nf(st.rem) + "</b>." + ok,
        "Multiplicamos y restamos: " + times(st.q, d) + " = " + nf(st.prod) + "; " + nf(st.cur) + " − " + nf(st.prod) + " = <b>" + nf(st.rem) + "</b>." + ok,
        "Multiply and subtract: " + times(st.q, d) + " = " + nf(st.prod) + "; " + nf(st.cur) + " − " + nf(st.prod) + " = <b>" + nf(st.rem) + "</b>." + ok);
      return T("Restem de cap: " + times(st.q, d) + " = " + nf(st.prod) + ", i de " + nf(st.prod) + " fins a " + nf(st.cur) + " van <b>" + nf(st.rem) + "</b>. Escrivim només el que sobra." + ok,
        "Restamos de cabeza: " + times(st.q, d) + " = " + nf(st.prod) + ", y de " + nf(st.prod) + " hasta " + nf(st.cur) + " van <b>" + nf(st.rem) + "</b>. Escribimos solo lo que sobra." + ok,
        "Subtract in your head: " + times(st.q, d) + " = " + nf(st.prod) + ", and from " + nf(st.prod) + " up to " + nf(st.cur) + " is <b>" + nf(st.rem) + "</b>. We only write what's left." + ok);
    }
    if (E.kind === "down") {
      var nc = st.rem * 10 + st.down;
      return T("Baixem la xifra següent, el <b>" + st.down + "</b>: ara tenim <b>" + nf(nc) + "</b>.", "Bajamos la cifra siguiente, el <b>" + st.down + "</b>: ahora tenemos <b>" + nf(nc) + "</b>.", "Bring down the next digit, <b>" + st.down + "</b>: now we have <b>" + nf(nc) + "</b>.");
    }
    if (E.kind === "end") {
      var L = M.L, ex = L.r === 0 ? T(" La divisió és <b>exacta</b>.", " La división es <b>exacta</b>.", " The division is <b>exact</b>.") : T(" La divisió és <b>entera</b>.", " La división es <b>entera</b>.", " There is a <b>remainder</b>.");
      return T("Ja no queden xifres per baixar. Quocient <b>" + nf(L.q) + "</b>, residu <b>" + nf(L.r) + "</b>." + ex + "<br>✅ Prova: " + times(d, L.q) + " + " + nf(L.r) + " = " + nf(d * L.q) + " + " + nf(L.r) + " = <b>" + nf(D) + "</b>",
        "Ya no quedan cifras por bajar. Cociente <b>" + nf(L.q) + "</b>, resto <b>" + nf(L.r) + "</b>." + ex + "<br>✅ Prueba: " + times(d, L.q) + " + " + nf(L.r) + " = " + nf(d * L.q) + " + " + nf(L.r) + " = <b>" + nf(D) + "</b>",
        "No digits left to bring down. Quotient <b>" + nf(L.q) + "</b>, remainder <b>" + nf(L.r) + "</b>." + ex + "<br>✅ Check: " + times(d, L.q) + " + " + nf(L.r) + " = " + nf(d * L.q) + " + " + nf(L.r) + " = <b>" + nf(D) + "</b>");
    }
    return "";
  }
  function randDiv(digits) {
    var d, q, r, D;
    for (var t = 0; t < 200; t++) {
      if (digits === 3) {
        d = rint(101, 989);
        q = Math.random() < .35 ? rint(1, 9) * 100 + rint(0, 9) : rint(12, 99);    // de vegades amb un 0 al mig
      } else {
        d = rint(12, 98);
        q = Math.random() < .5 ? rint(12, 99) : rint(102, 999);
      }
      r = Math.random() < .3 ? 0 : rint(1, d - 1);
      D = d * q + r;
      if (D <= (digits === 3 ? 999999 : 99999) && String(q).length >= 2) return { D: D, d: d };
    }
    return digits === 3 ? { D: 7384, d: 312 } : { D: 875, d: 23 };
  }

  /* ---------- 1. pas a pas ---------- */
  W["div-steps"] = function (w) {
    var digits = Number(w.getAttribute("data-digits")) || 2;
    var ctl = h("div", { class: "tools top" }, w);
    var iD = numInput(ctl, L3("Dividend", "Dividendo", "Dividend"), "", true), iD2 = numInput(ctl, L3("Divisor", "Divisor", "Divisor"), "");
    btn(ctl, "✔ " + L3("Fes-la", "Hazla", "Go"), "small", function () { load(num(iD.value), num(iD2.value)); });
    btn(ctl, "🎲 " + L3("Una altra", "Otra", "Another"), "small ghost", function () { var p = randDiv(digits); load(p.D, p.d); });
    var seg = h("div", { class: "seg-ctl" }, ctl);
    var bE = h("button", { type: "button" }, seg, L3("Restes escrites", "Restas escritas", "Show subtractions"));
    var bC = h("button", { type: "button" }, seg, L3("Restes amagades", "Restas ocultas", "Hide subtractions"));
    var lay = layout(w), svg = sv("svg", { class: "dv-svg" }, lay.wrap);
    var txt = h("div", { class: "step-text" }, lay.side);
    var tabH = h("h4", { class: "tab-h" }, lay.side), tab = h("div", { class: "mtab" }, lay.side);
    var tools = h("div", { class: "tools" }, w);
    var bPrev = btn(tools, "◀ " + L3("Enrere", "Atrás", "Back"), "ghost", function () { if (e > 0) { e--; show(); } });
    var bNext = btn(tools, L3("Següent pas", "Siguiente paso", "Next step") + " ▶", "", function () { if (e < M.evs.length - 1) { e++; show(); } });
    btn(tools, "⏩ " + L3("Tota", "Entera", "All"), "ghost", function () { e = M.evs.length - 1; show(); });
    btn(tools, "↺ " + L3("Des del principi", "Desde el principio", "Restart"), "ghost", function () { e = 0; show(); });
    var explicit = true, M, e = 0, Dv, dv;
    function load(D, d) {
      if (!(D >= 1 && d >= 2 && D <= 9999999 && d <= 9999)) {
        txt.innerHTML = T("⚠️ Escriu un dividend i un divisor (el divisor, de 2 a 9999).", "⚠️ Escribe un dividendo y un divisor (el divisor, de 2 a 9999).", "⚠️ Type a dividend and a divisor (divisor from 2 to 9999).");
        return;
      }
      Dv = D; dv = d; iD.value = D; iD2.value = d; e = 0; build();
    }
    function build() { M = divModel(Dv, dv, explicit); if (e > M.evs.length - 1) e = M.evs.length - 1; show(); }
    function show() {
      divDraw(svg, M, e);
      txt.innerHTML = '<span class="stp">' + T("Pas", "Paso", "Step") + " " + (e + 1) + "/" + M.evs.length + "</span> " + divText(M, e);
      bPrev.disabled = e === 0; bNext.disabled = e === M.evs.length - 1;
      bE.className = explicit ? "on" : ""; bC.className = explicit ? "" : "on";
      // taula del divisor
      tabH.innerHTML = "📋 " + T("Taula del ", "Tabla del ", "Times table of ") + nf(dv);
      clear(tab);
      var E = M.evs[e], st = E && E.s, hl = E && (E.kind === "q" || E.kind === "sub");
      for (var k = 1; k <= 9; k++) {
        var v = k * dv, c = "mt";
        if (hl) { if (k === st.q) c += " on"; else if (v > st.cur) c += " over"; }
        h("div", { class: c }, tab, "<span>" + k + " × " + nf(dv) + "</span><b>" + nf(v) + "</b>");
      }
    }
    bE.addEventListener("click", function () { explicit = true; build(); });
    bC.addEventListener("click", function () { explicit = false; build(); });
    [iD, iD2].forEach(function (i) { i.addEventListener("keydown", function (ev) { if (ev.key === "Enter") load(num(iD.value), num(iD2.value)); }); });
    if (digits === 3) load(25375, 125); else load(875, 23);
    onLang(show);
  };

  /* ---------- 1b. pràctica ---------- */
  W["div-practice"] = function (w) {
    var digits = Number(w.getAttribute("data-digits")) || 2;
    var lay = layout(w);
    var big = h("div", { class: "dv-big" }, lay.wrap);
    var form = h("div", { class: "tools" }, lay.wrap);
    var iq = numInput(form, L3("Quocient", "Cociente", "Quotient"), ""), ir = numInput(form, L3("Residu", "Resto", "Remainder"), "");
    var fb = h("div", { class: "feedback" }, lay.side), sc = h("div", { class: "stars" }, lay.side);
    var sol = h("div", { class: "sol-wrap" }, w), solSvg = null;
    var tools = h("div", { class: "tools" }, w);
    btn(tools, "✔ " + L3("Comprova", "Comprueba", "Check"), "", check);
    btn(tools, "💡 " + L3("Pista", "Pista", "Hint"), "ghost", hint);
    btn(tools, "👀 " + L3("Mostra-la feta", "Muéstrala hecha", "Show it done"), "ghost", showSol);
    btn(tools, "🎲 " + L3("Una altra", "Otra", "Another"), "ghost", next);
    var cur, ok = 0, tot = 0, tried = false, clean = true, solved = false;
    function paint() { big.innerHTML = '<span class="n">' + nf(cur.D) + '</span> <span class="op">' + dsign() + '</span> <span class="n d">' + nf(cur.d) + "</span>"; }
    function next() {
      cur = randDiv(digits); cur.L = longDiv(cur.D, cur.d); tried = false; clean = true; solved = false;
      iq.value = ""; ir.value = ""; fb.className = "feedback"; fb.innerHTML = ""; clear(sol); paint();
    }
    function check() {
      var q = num(iq.value), r = num(ir.value);
      if (isNaN(q) || isNaN(r)) { feedback(fb, false, "✍️ " + T("Escriu el quocient i el residu (si és exacta, el residu és 0).", "Escribe el cociente y el resto (si es exacta, el resto es 0).", "Type the quotient and the remainder (if it's exact, the remainder is 0).")); return; }
      if (!tried) { tried = true; tot++; }
      var D = cur.D, d = cur.d;
      if (q === cur.L.q && r === cur.L.r) {
        if (clean && !solved) ok++;
        solved = true;
        feedback(fb, true, "🎉 " + T("Molt bé!", "¡Muy bien!", "Well done!") + "<br>" + T("Prova", "Prueba", "Check") + ": " + times(d, q) + " + " + nf(r) + " = <b>" + nf(D) + "</b> ✔");
        party();
      } else if (r >= d) {
        clean = false;
        feedback(fb, false, "🤔 " + T("El residu (" + nf(r) + ") no pot ser més gran o igual que el divisor (" + nf(d) + "): encara hi cap una vegada més!", "El resto (" + nf(r) + ") no puede ser mayor o igual que el divisor (" + nf(d) + "): ¡todavía cabe una vez más!", "The remainder (" + nf(r) + ") can't be greater than or equal to the divisor (" + nf(d) + "): it fits once more!"));
      } else {
        var p = d * q + r; clean = false;
        feedback(fb, false, "🤔 " + T("Fem la prova", "Hacemos la prueba", "Let's check") + ": " + times(d, q) + " + " + nf(r) + " = <b>" + nf(p) + "</b>" + (p > D ? " &gt; " : " &lt; ") + nf(D) + ". " +
          (p > D ? T("El quocient és massa gran.", "El cociente es demasiado grande.", "The quotient is too big.") : T("El quocient és massa menut.", "El cociente es demasiado pequeño.", "The quotient is too small.")));
      }
      stars(sc, ok, tot);
    }
    function hint() {
      clean = false;
      var L = cur.L, f = L.steps[0];
      feedback(fb, true, "💡 " + T("Comença per <b>" + nf(f.cur) + "</b>. El quocient tindrà <b>" + L.steps.length + " xifres</b> i la primera és un <b>" + f.q + "</b> (" + times(f.q, cur.d) + " = " + nf(f.prod) + ").",
        "Empieza por <b>" + nf(f.cur) + "</b>. El cociente tendrá <b>" + L.steps.length + " cifras</b> y la primera es un <b>" + f.q + "</b> (" + times(f.q, cur.d) + " = " + nf(f.prod) + ").",
        "Start with <b>" + nf(f.cur) + "</b>. The quotient will have <b>" + L.steps.length + " digits</b> and the first one is <b>" + f.q + "</b> (" + times(f.q, cur.d) + " = " + nf(f.prod) + ")."));
    }
    function showSol() {
      clean = false; clear(sol);
      var s = sv("svg", { class: "dv-svg small" }, sol), M = divModel(cur.D, cur.d, true);
      divDraw(s, M, M.evs.length - 1);
      h("p", { class: "sol-txt" }, sol, divText(M, M.evs.length - 1));
    }
    next(); stars(sc, 0, 0);
    onLang(function () { paint(); if (sol.firstChild) showSol(); });
  };

  /* ---------- 2. la balança del tanteig ---------- */
  W["div-tanteig"] = function (w) {
    var lay = layout(w);
    var q = h("div", { class: "game-q big-q" }, lay.wrap);
    var svg = sv("svg", { class: "board bars", viewBox: "0 0 640 200" }, lay.wrap);
    var pad = h("div", { class: "opts digits" }, lay.wrap);
    var fb = h("div", { class: "feedback" }, lay.side), hintBox = h("div", { class: "panel hint-box", hidden: "" }, lay.side), sc = h("div", { class: "stars" }, lay.side);
    var tools = h("div", { class: "tools" }, w);
    btn(tools, "💡 " + L3("Pista: arredoneix", "Pista: redondea", "Hint: round"), "ghost", function () { hintBox.hidden = false; paintHint(); });
    btn(tools, "▶ " + L3("Un altre", "Otro", "Another one"), "", next);
    var cur, d, qq, ok = 0, tot = 0, done = false, tried = false, clean = true, k = 0;
    for (var i = 1; i <= 9; i++) (function (i) { var b = h("button", { type: "button", class: "opt dg-opt" }, pad, String(i)); b.addEventListener("click", function () { tryK(i, b); }); })(i);
    function paintQ() { q.innerHTML = T("Quantes vegades cap ", "¿Cuántas veces cabe ", "How many times does ") + '<b class="cd">' + nf(d) + "</b>" + T(" en ", " en ", " go into ") + '<b class="cc">' + nf(cur) + "</b>?"; }
    function paintHint() {
      var dr = Math.round(d / 100), cr = Math.floor(cur / 100), est = Math.min(9, Math.floor(cr / dr));
      hintBox.innerHTML = "💡 " + T("Arredoneix el divisor a les centenes: " + nf(d) + " ≈ <b>" + dr + "00</b>. En " + nf(cur) + " hi ha " + cr + " centenes, i " + cr + " " + dsign() + " " + dr + " ≈ <b>" + est + "</b>. Comença provant el " + est + ".",
        "Redondea el divisor a las centenas: " + nf(d) + " ≈ <b>" + dr + "00</b>. En " + nf(cur) + " hay " + cr + " centenas, y " + cr + " " + dsign() + " " + dr + " ≈ <b>" + est + "</b>. Empieza probando el " + est + ".",
        "Round the divisor to the nearest hundred: " + nf(d) + " ≈ <b>" + dr + "00</b>. " + nf(cur) + " has " + cr + " hundreds, and " + cr + " " + dsign() + " " + dr + " ≈ <b>" + est + "</b>. Start by trying " + est + ".");
    }
    function draw() {
      clear(svg);
      var s = 590 / ((qq + 1.6) * d), x0 = 20;   // els blocs que es passen de l'amplada queden retallats
      sv("text", { x: x0, y: 30, class: "lab sm" }, svg, nf(cur));
      sv("rect", { x: x0, y: 40, width: cur * s, height: 44, rx: 8, class: "bar-cur" }, svg);
      if (!k) { sv("text", { x: x0, y: 140, class: "lab sm muted" }, svg, T("Tria una xifra →", "Elige una cifra →", "Choose a digit →")); return; }
      var P = k * d, st = P > cur ? "over" : cur - P >= d ? "more" : "good";
      for (var j = 0; j < k; j++) {
        sv("rect", { x: x0 + j * d * s, y: 110, width: d * s - 2, height: 44, rx: 6, class: "bar-blk " + st + " pop", style: "animation-delay:" + (j * 0.06) + "s" }, svg);
        if (d * s > 34) sv("text", { x: x0 + (j + .5) * d * s, y: 138, "text-anchor": "middle", class: "lab sm white" }, svg, nf(d));
      }
      sv("text", { x: x0, y: 180, class: "lab sm" }, svg, k + " × " + nf(d) + " = " + nf(P));
      sv("path", { d: "M" + (x0 + cur * s) + " 34V164", class: "cur-mark" }, svg);
      if (st !== "over") {
        sv("rect", { x: x0 + P * s, y: 40, width: (cur - P) * s, height: 44, class: "bar-left" }, svg);
        if ((cur - P) * s > 30) sv("text", { x: x0 + (P + (cur - P) / 2) * s, y: 68, "text-anchor": "middle", class: "lab sm" }, svg, nf(cur - P));
      }
    }
    function tryK(i, b) {
      if (done) return;
      k = i; draw();
      if (!tried) { tried = true; tot++; }
      var P = i * d;
      if (P > cur) { clean = false; b.classList.add("badx"); feedback(fb, false, "🔴 " + T(times(i, d) + " = " + nf(P) + " es passa de " + nf(cur) + ". Massa! Prova una xifra més menuda.", times(i, d) + " = " + nf(P) + " se pasa de " + nf(cur) + ". ¡Demasiado! Prueba una cifra más pequeña.", times(i, d) + " = " + nf(P) + " is more than " + nf(cur) + ". Too much! Try a smaller digit.")); }
      else if (cur - P >= d) { clean = false; b.classList.add("sel"); feedback(fb, false, "🟠 " + T("Sobren " + nf(cur - P) + ", i " + nf(cur - P) + " ≥ " + nf(d) + ": encara hi cap una vegada més! Prova una xifra més gran.", "Sobran " + nf(cur - P) + ", y " + nf(cur - P) + " ≥ " + nf(d) + ": ¡todavía cabe una vez más! Prueba una cifra más grande.", nf(cur - P) + " left, and " + nf(cur - P) + " ≥ " + nf(d) + ": it fits once more! Try a bigger digit.")); }
      else {
        b.classList.add("good"); done = true;
        if (clean) ok++;
        feedback(fb, true, "🎉 " + T("Just! Hi cap <b>" + i + "</b> vegades: " + times(i, d) + " = " + nf(P) + " i sobren " + nf(cur - P) + ", que és menys que " + nf(d) + ".", "¡Justo! Cabe <b>" + i + "</b> veces: " + times(i, d) + " = " + nf(P) + " y sobran " + nf(cur - P) + ", que es menos que " + nf(d) + ".", "Exactly! It fits <b>" + i + "</b> times: " + times(i, d) + " = " + nf(P) + " and " + nf(cur - P) + " is left, which is less than " + nf(d) + "."));
        party();
      }
      stars(sc, ok, tot);
    }
    function next() {
      d = rint(112, 989); qq = rint(2, 9); cur = d * qq + rint(0, d - 1);
      k = 0; done = false; tried = false; clean = true; hintBox.hidden = true; fb.className = "feedback"; fb.innerHTML = "";
      pad.querySelectorAll(".opt").forEach(function (x) { x.className = "opt dg-opt"; });
      paintQ(); draw();
    }
    next(); stars(sc, 0, 0);
    onLang(function () { paintQ(); draw(); if (!hintBox.hidden) paintHint(); });
  };

  /* =====================================================
     3. PROBLEMES
     ===================================================== */
  /* Què fem amb el residu? kind: "up" (quocient + 1), "q" (quocient), "r" (residu) */
  var RESID = [
    { e: "🚌", k: "up", g: function () { var b = pick([25, 30, 45, 50, 55, 60]); return [b * rint(2, 6) + rint(1, b - 1), b]; },
      t: function (a, b) { return [a + " alumnes van d'excursió en autobusos de " + b + " places. Quants autobusos calen?", a + " alumnos van de excursión en autobuses de " + b + " plazas. ¿Cuántos autobuses hacen falta?", a + " pupils go on a trip in " + b + "-seat buses. How many buses are needed?"]; } },
    { e: "🥚", k: "q", g: function () { var b = pick([6, 12, 24, 30]); return [b * rint(8, 40) + rint(1, b - 1), b]; },
      t: function (a, b) { return ["Una granja arreplega " + a + " ous i els posa en caixes de " + b + ". Quantes caixes s'omplin del tot?", "Una granja recoge " + a + " huevos y los pone en cajas de " + b + ". ¿Cuántas cajas se llenan del todo?", "A farm collects " + a + " eggs and packs them in boxes of " + b + ". How many boxes are completely full?"]; } },
    { e: "🎟️", k: "q", g: function () { var b = rint(12, 35); return [b * rint(3, 9) + rint(1, b - 1), b]; },
      t: function (a, b) { return ["Tens " + a + " € i cada entrada del parc d'atraccions costa " + b + " €. Quantes entrades pots comprar?", "Tienes " + a + " € y cada entrada del parque de atracciones cuesta " + b + " €. ¿Cuántas entradas puedes comprar?", "You have €" + a + " and each theme-park ticket costs €" + b + ". How many tickets can you buy?"]; } },
    { e: "🃏", k: "r", g: function () { var b = rint(12, 28); return [b * rint(4, 15) + rint(1, b - 1), b]; },
      t: function (a, b) { return ["Repartim " + a + " cromos entre " + b + " amics, tots en tenen els mateixos i tants com es puga. Quants cromos sobren?", "Repartimos " + a + " cromos entre " + b + " amigos, todos tienen los mismos y tantos como se pueda. ¿Cuántos cromos sobran?", "We share " + a + " stickers among " + b + " friends, all getting the same, as many as possible. How many stickers are left over?"]; } },
    { e: "📚", k: "up", g: function () { var b = pick([24, 28, 32, 35, 40]); return [b * rint(4, 20) + rint(1, b - 1), b]; },
      t: function (a, b) { return ["La biblioteca vol guardar " + a + " llibres en prestatges on caben " + b + " llibres. Quants prestatges necessita?", "La biblioteca quiere guardar " + a + " libros en estantes donde caben " + b + " libros. ¿Cuántos estantes necesita?", "The library wants to store " + a + " books on shelves that hold " + b + " books each. How many shelves does it need?"]; } },
    { e: "🎀", k: "q", g: function () { var b = rint(15, 45); return [b * rint(5, 20) + rint(1, b - 1), b]; },
      t: function (a, b) { return ["Amb una cinta de " + a + " cm fem llaços de " + b + " cm. Quants llaços podem fer?", "Con una cinta de " + a + " cm hacemos lazos de " + b + " cm. ¿Cuántos lazos podemos hacer?", "With a " + a + " cm ribbon we make " + b + " cm bows. How many bows can we make?"]; } },
    { e: "🚣", k: "up", g: function () { var b = rint(12, 20); return [b * rint(4, 12) + rint(1, b - 1), b]; },
      t: function (a, b) { return [a + " turistes volen creuar el llac en barques de " + b + " places. Quantes barques calen perquè hi vagen tots alhora?", a + " turistas quieren cruzar el lago en barcas de " + b + " plazas. ¿Cuántas barcas hacen falta para que vayan todos a la vez?", a + " tourists want to cross the lake in " + b + "-seat boats. How many boats are needed for everyone to go at once?"]; } },
    { e: "🍪", k: "r", g: function () { var b = pick([12, 15, 18, 20, 25]); return [b * rint(6, 30) + rint(1, b - 1), b]; },
      t: function (a, b) { return ["Una pastisseria fa " + a + " galetes i les posa en bosses de " + b + ". Quantes galetes queden soltes?", "Una pastelería hace " + a + " galletas y las pone en bolsas de " + b + ". ¿Cuántas galletas quedan sueltas?", "A bakery makes " + a + " biscuits and puts them in bags of " + b + ". How many biscuits are left loose?"]; } },
    { e: "💧", k: "q", g: function () { var b = pick([15, 25, 30, 40]); return [b * rint(10, 40) + rint(1, b - 1), b]; },
      t: function (a, b) { return ["Un dipòsit té " + a + " litres d'aigua i omplim garrafes de " + b + " litres. Quantes garrafes podem omplir del tot?", "Un depósito tiene " + a + " litros de agua y llenamos garrafas de " + b + " litros. ¿Cuántas garrafas podemos llenar del todo?", "A tank holds " + a + " litres of water and we fill " + b + "-litre jugs. How many jugs can we fill completely?"]; } }
  ];
  W["prob-resid"] = function (w) {
    var lay = layout(w);
    var card = h("div", { class: "pcard" }, lay.wrap), opts = h("div", { class: "opts" }, lay.wrap);
    var fb = h("div", { class: "feedback" }, lay.side), sc = h("div", { class: "stars" }, lay.side);
    var tools = h("div", { class: "tools" }, w);
    btn(tools, "▶ " + L3("Una altra situació", "Otra situación", "Another situation"), "", next);
    var cur, a, b, q, r, ok = 0, tot = 0, done = false, prev = -1, ans = null;
    function paint() {
      var t = cur.t(nf(a), nf(b));
      card.innerHTML = '<span class="pe">' + cur.e + '</span><div><p>' + T(t[0], t[1], t[2]) + '</p><p class="pdiv">' + nf(a) + " " + dsign() + " " + nf(b) + " = " + nf(q) + ", " + T("residu", "resto", "remainder") + " " + nf(r) + "</p></div>";
      if (ans) explain();
    }
    function explain() {
      var good = ans.k === cur.k, why = {
        up: T("Amb " + q + " no n'hi ha prou: en queden " + r + " sense lloc. En cal <b>un més</b>: " + (q + 1) + ".", "Con " + q + " no hay suficiente: quedan " + r + " sin sitio. Hace falta <b>uno más</b>: " + (q + 1) + ".", q + " isn't enough: " + r + " would be left without a place. We need <b>one more</b>: " + (q + 1) + "."),
        q: T("Ens quedem amb el <b>quocient</b>: " + q + ". Amb el que sobra (" + r + ") no n'arriba per a un altre.", "Nos quedamos con el <b>cociente</b>: " + q + ". Con lo que sobra (" + r + ") no llega para otro.", "We keep the <b>quotient</b>: " + q + ". What's left (" + r + ") isn't enough for another one."),
        r: T("Ens pregunten el que <b>sobra</b>: el residu, " + r + ".", "Nos preguntan lo que <b>sobra</b>: el resto, " + r + ".", "The question asks what's <b>left over</b>: the remainder, " + r + ".")
      }[cur.k];
      feedback(fb, good, (good ? "🎉 " + T("Molt bé!", "¡Muy bien!", "Well done!") + " " : "🤔 ") + why);
    }
    function next() {
      var i; do { i = rint(0, RESID.length - 1); } while (i === prev); prev = i; cur = RESID[i];
      do { var g = cur.g(); a = g[0]; b = g[1]; q = Math.floor(a / b); r = a % b; } while (r === 0 || r === q || r === q + 1);
      done = false; ans = null; fb.className = "feedback"; fb.innerHTML = "";
      clear(opts);
      shuffle([{ k: "up", v: q + 1 }, { k: "q", v: q }, { k: "r", v: r }]).forEach(function (o) {
        var bt = h("button", { type: "button", class: "opt big-opt" }, opts, nf(o.v));
        bt.addEventListener("click", function () {
          if (done) return; done = true; tot++; ans = o;
          opts.querySelectorAll(".opt").forEach(function (x) { x.disabled = true; });
          bt.classList.add(o.k === cur.k ? "good" : "badx");
          if (o.k !== cur.k) Array.prototype.forEach.call(opts.children, function (x, j) { if (x.textContent === nf(cur.k === "up" ? q + 1 : cur.k === "q" ? q : r)) x.classList.add("good"); });
          if (o.k === cur.k) { ok++; party(); }
          explain(); stars(sc, ok, tot);
        });
      });
      paint();
    }
    next(); stars(sc, 0, 0); onLang(paint);
  };

  /* Problemes pas a pas: cada generador torna { e, t:[va,es,en], s:[{t:[…], op, a}], f:[…] } */
  var PROBS = [
    function () {
      var s = pick([12, 15, 18, 20, 25]), wk = rint(8, 20), H = rint(6, 30) * 5, P = H + s * wk;
      return { e: "🚲", t: ["La Júlia vol comprar una bicicleta que val " + nf(P) + " €. Ja té " + H + " € estalviats i cada setmana n'estalvia " + s + ". Quantes setmanes ha d'estalviar encara?", "Julia quiere comprar una bicicleta que vale " + nf(P) + " €. Ya tiene " + H + " € ahorrados y cada semana ahorra " + s + ". ¿Cuántas semanas tiene que ahorrar todavía?", "Júlia wants to buy a bike that costs €" + nf(P) + ". She has already saved €" + H + " and saves €" + s + " every week. How many more weeks does she need to save?"],
        s: [{ t: ["Quants diners li falten?", "¿Cuánto dinero le falta?", "How much money is she missing?"], op: function () { return nf(P) + " − " + H; }, a: P - H },
            { t: ["Quantes setmanes ha d'estalviar?", "¿Cuántas semanas tiene que ahorrar?", "How many weeks must she save?"], op: function () { return nf(P - H) + " " + dsign() + " " + s; }, a: wk }],
        f: ["Ha d'estalviar " + wk + " setmanes més.", "Tiene que ahorrar " + wk + " semanas más.", "She must save for " + wk + " more weeks."] };
    },
    function () {
      var n = pick([4, 5, 6, 8]), pu = rint(6, 14), e = rint(2, 4), p = n * pu, u = pu + e;
      return { e: "🎟️", t: ["Al cine, un pack de " + n + " entrades costa " + p + " €. Una entrada solta costa " + u + " €. Quant estalvia una família que compra el pack en lloc de " + n + " entrades soltes?", "En el cine, un pack de " + n + " entradas cuesta " + p + " €. Una entrada suelta cuesta " + u + " €. ¿Cuánto ahorra una familia que compra el pack en lugar de " + n + " entradas sueltas?", "At the cinema, a pack of " + n + " tickets costs €" + p + ". A single ticket costs €" + u + ". How much does a family save by buying the pack instead of " + n + " single tickets?"],
        s: [{ t: ["Quant costa cada entrada del pack?", "¿Cuánto cuesta cada entrada del pack?", "How much does each ticket in the pack cost?"], op: function () { return p + " " + dsign() + " " + n; }, a: pu },
            { t: ["Quant s'estalvia en cada entrada?", "¿Cuánto se ahorra en cada entrada?", "How much is saved on each ticket?"], op: function () { return u + " − " + pu; }, a: e },
            { t: ["Quant s'estalvia amb tot el pack?", "¿Cuánto se ahorra con todo el pack?", "How much is saved with the whole pack?"], op: function () { return e + " × " + n; }, a: e * n }],
        f: ["La família estalvia " + e * n + " €.", "La familia ahorra " + e * n + " €.", "The family saves €" + e * n + "."] };
    },
    function () {
      var N = pick([24, 36, 48]), k = rint(50, 80) * 5, E = N * k, m = pick([6, 12]);
      return { e: "☀️", t: ["L'escola té " + N + " plaques solars iguals que produeixen " + nf(E) + " kWh d'electricitat a l'any. Si en posen " + m + " més d'iguals, quants kWh produiran en total cada any?", "La escuela tiene " + N + " placas solares iguales que producen " + nf(E) + " kWh de electricidad al año. Si ponen " + m + " más iguales, ¿cuántos kWh producirán en total cada año?", "The school has " + N + " identical solar panels that produce " + nf(E) + " kWh of electricity a year. If they add " + m + " more identical panels, how many kWh will they produce each year?"],
        s: [{ t: ["Quants kWh produeix cada placa?", "¿Cuántos kWh produce cada placa?", "How many kWh does each panel produce?"], op: function () { return nf(E) + " " + dsign() + " " + N; }, a: k },
            { t: ["Quantes plaques hi haurà?", "¿Cuántas placas habrá?", "How many panels will there be?"], op: function () { return N + " + " + m; }, a: N + m },
            { t: ["Quants kWh produiran en total?", "¿Cuántos kWh producirán en total?", "How many kWh will they produce in total?"], op: function () { return (N + m) + " × " + k; }, a: (N + m) * k }],
        f: ["Produiran " + nf((N + m) * k) + " kWh cada any.", "Producirán " + nf((N + m) * k) + " kWh cada año.", "They will produce " + nf((N + m) * k) + " kWh a year."] };
    },
    function () {
      var b = pick([5, 10, 15, 20, 25]), sacs = rint(60, 240), c = rint(4, 12), K = b * sacs;
      return { e: "🍊", t: ["Una cooperativa arreplega " + nf(K) + " kg de taronges i les envasa en sacs de " + b + " kg. Ven cada sac a " + c + " €. Quants diners obté?", "Una cooperativa recoge " + nf(K) + " kg de naranjas y las envasa en sacos de " + b + " kg. Vende cada saco a " + c + " €. ¿Cuánto dinero obtiene?", "A co-op picks " + nf(K) + " kg of oranges and packs them in " + b + " kg sacks. It sells each sack for €" + c + ". How much money does it get?"],
        s: [{ t: ["Quants sacs omplin?", "¿Cuántos sacos llenan?", "How many sacks do they fill?"], op: function () { return nf(K) + " " + dsign() + " " + b; }, a: sacs },
            { t: ["Quants diners obtenen?", "¿Cuánto dinero obtienen?", "How much money do they get?"], op: function () { return sacs + " × " + c; }, a: sacs * c }],
        f: ["Obté " + nf(sacs * c) + " €.", "Obtiene " + nf(sacs * c) + " €.", "It gets €" + nf(sacs * c) + "."] };
    },
    function () {
      var pl = pick([50, 55, 60]), A, M = rint(5, 9), tot, bus, pb = rint(30, 45) * 10;
      do { A = rint(90, 200); tot = A + M; } while (tot % pl === 0);
      bus = Math.ceil(tot / pl);
      return { e: "🚌", t: ["A l'excursió de final de curs van " + A + " alumnes i " + M + " mestres. Els autobusos tenen " + pl + " places i cada autobús costa " + pb + " €. Quant costaran els autobusos?", "A la excursión de final de curso van " + A + " alumnos y " + M + " maestros. Los autobuses tienen " + pl + " plazas y cada autobús cuesta " + pb + " €. ¿Cuánto costarán los autobuses?", "On the end-of-year trip there are " + A + " pupils and " + M + " teachers. Buses have " + pl + " seats and each bus costs €" + pb + ". How much will the buses cost?"],
        s: [{ t: ["Quantes persones van a l'excursió?", "¿Cuántas personas van a la excursión?", "How many people go on the trip?"], op: function () { return A + " + " + M; }, a: tot },
            { t: ["Quants autobusos calen? (compte amb el residu!)", "¿Cuántos autobuses hacen falta? (¡cuidado con el resto!)", "How many buses are needed? (careful with the remainder!)"], op: function () { return tot + " " + dsign() + " " + pl + " = " + Math.floor(tot / pl) + T(", residu ", ", resto ", " r ") + (tot % pl) + " → +1"; }, a: bus },
            { t: ["Quant costen els autobusos?", "¿Cuánto cuestan los autobuses?", "How much do the buses cost?"], op: function () { return bus + " × " + pb; }, a: bus * pb }],
        f: ["Els autobusos costaran " + nf(bus * pb) + " €.", "Los autobuses costarán " + nf(bus * pb) + " €.", "The buses will cost €" + nf(bus * pb) + "."] };
    },
    function () {
      var Wk = rint(3, 6), x = rint(150, 420), Tt = Wk * x;
      return { e: "♻️", t: ["En " + Wk + " setmanes l'escola ha arreplegat " + nf(Tt) + " taps per a reciclar, i cada setmana n'arreplega els mateixos. Quants taps arreplegarà en tot el curs, que té 36 setmanes?", "En " + Wk + " semanas la escuela ha recogido " + nf(Tt) + " tapones para reciclar, y cada semana recoge los mismos. ¿Cuántos tapones recogerá en todo el curso, que tiene 36 semanas?", "In " + Wk + " weeks the school has collected " + nf(Tt) + " bottle caps for recycling, the same number each week. How many caps will it collect over the whole 36-week school year?"],
        s: [{ t: ["Quants taps arrepleguen cada setmana?", "¿Cuántos tapones recogen cada semana?", "How many caps do they collect each week?"], op: function () { return nf(Tt) + " " + dsign() + " " + Wk; }, a: x },
            { t: ["Quants taps en 36 setmanes?", "¿Cuántos tapones en 36 semanas?", "How many caps in 36 weeks?"], op: function () { return x + " × 36"; }, a: x * 36 }],
        f: ["Arreplegarà " + nf(x * 36) + " taps.", "Recogerá " + nf(x * 36) + " tapones.", "It will collect " + nf(x * 36) + " caps."] };
    },
    function () {
      var x, y, s; do { x = rint(8, 16); y = rint(15, 28); s = 3 * x + 2 * y; } while (s >= 100);
      return { e: "🛒", t: ["El Marc compra 3 samarretes de " + x + " € cadascuna i 2 pantalons de " + y + " € cadascun. Paga amb un bitllet de 100 €. Quant li tornen?", "Marc compra 3 camisetas de " + x + " € cada una y 2 pantalones de " + y + " € cada uno. Paga con un billete de 100 €. ¿Cuánto le devuelven?", "Marc buys 3 T-shirts at €" + x + " each and 2 pairs of trousers at €" + y + " each. He pays with a €100 note. How much change does he get?"],
        s: [{ t: ["Quant costen les samarretes?", "¿Cuánto cuestan las camisetas?", "How much do the T-shirts cost?"], op: function () { return "3 × " + x; }, a: 3 * x },
            { t: ["Quant costen els pantalons?", "¿Cuánto cuestan los pantalones?", "How much do the trousers cost?"], op: function () { return "2 × " + y; }, a: 2 * y },
            { t: ["Quant costa tot?", "¿Cuánto cuesta todo?", "How much does it all cost?"], op: function () { return 3 * x + " + " + 2 * y; }, a: s },
            { t: ["Quant li tornen?", "¿Cuánto le devuelven?", "How much change does he get?"], op: function () { return "100 − " + s; }, a: 100 - s }],
        f: ["Li tornen " + (100 - s) + " €.", "Le devuelven " + (100 - s) + " €.", "He gets €" + (100 - s) + " change."] };
    },
    function () {
      var C = pick([4, 6, 8, 12]), Pp = pick([3, 4, 5]), k = rint(8, 25), L = C * Pp * k;
      return { e: "📚", t: ["La biblioteca reparteix " + nf(L) + " llibres nous a parts iguals entre les " + C + " classes de l'escola. Cada classe els col·loca en " + Pp + " prestatges amb el mateix nombre de llibres. Quants llibres hi haurà a cada prestatge?", "La biblioteca reparte " + nf(L) + " libros nuevos a partes iguales entre las " + C + " clases de la escuela. Cada clase los coloca en " + Pp + " estantes con el mismo número de libros. ¿Cuántos libros habrá en cada estante?", "The library shares " + nf(L) + " new books equally among the school's " + C + " classes. Each class puts them on " + Pp + " shelves with the same number of books. How many books will there be on each shelf?"],
        s: [{ t: ["Quants llibres rep cada classe?", "¿Cuántos libros recibe cada clase?", "How many books does each class get?"], op: function () { return nf(L) + " " + dsign() + " " + C; }, a: L / C },
            { t: ["Quants llibres hi ha a cada prestatge?", "¿Cuántos libros hay en cada estante?", "How many books are on each shelf?"], op: function () { return L / C + " " + dsign() + " " + Pp; }, a: k }],
        f: ["Hi haurà " + k + " llibres a cada prestatge.", "Habrá " + k + " libros en cada estante.", "There will be " + k + " books on each shelf."] };
    },
    function () {
      var V = pick([5, 10, 15]), Nn = rint(4, 12) * 5, D = pick([2, 3, 5]), m = 400 * V, tm = m * Nn, km = tm / 1000;
      return { e: "🏃", t: ["En una cursa solidària, cada volta a la pista fa 400 m. Hi corren " + Nn + " alumnes i cadascun fa " + V + " voltes. Un patrocinador dona " + D + " € per cada quilòmetre recorregut. Quants diners es recapten?", "En una carrera solidaria, cada vuelta a la pista mide 400 m. Corren " + Nn + " alumnos y cada uno da " + V + " vueltas. Un patrocinador da " + D + " € por cada kilómetro recorrido. ¿Cuánto dinero se recauda?", "In a charity run, each lap of the track is 400 m. " + Nn + " pupils run " + V + " laps each. A sponsor gives €" + D + " for every kilometre run. How much money is raised?"],
        s: [{ t: ["Quants metres corre cada alumne?", "¿Cuántos metros corre cada alumno?", "How many metres does each pupil run?"], op: function () { return "400 × " + V; }, a: m },
            { t: ["Quants metres corren entre tots?", "¿Cuántos metros corren entre todos?", "How many metres do they run altogether?"], op: function () { return nf(m) + " × " + Nn; }, a: tm },
            { t: ["Quants quilòmetres són? (1 km = 1000 m)", "¿Cuántos kilómetros son? (1 km = 1000 m)", "How many kilometres is that? (1 km = 1000 m)"], op: function () { return nf(tm) + " " + dsign() + " 1000"; }, a: km },
            { t: ["Quants diners es recapten?", "¿Cuánto dinero se recauda?", "How much money is raised?"], op: function () { return km + " × " + D; }, a: km * D }],
        f: ["Es recapten " + nf(km * D) + " €.", "Se recaudan " + nf(km * D) + " €.", "€" + nf(km * D) + " is raised."] };
    }
  ];
  W["prob-steps"] = function (w) {
    var card = h("div", { class: "pcard" }, w), list = h("div", { class: "psteps" }, w);
    var fb = h("div", { class: "feedback" }, w);
    var tools = h("div", { class: "tools" }, w);
    btn(tools, "✔ " + L3("Comprova", "Comprueba", "Check"), "", check);
    btn(tools, "💡 " + L3("Pista", "Pista", "Hint"), "ghost", hint);
    btn(tools, "▶ " + L3("Un altre problema", "Otro problema", "Another problem"), "ghost", next);
    var sc = h("span", { class: "stars" }, tools);
    var gens = [], P, G, seed, rows = [], solved = 0, done = false;
    function nextGen() { if (!gens.length) gens = shuffle(PROBS.slice()); return gens.pop(); }
    function paint() {
      card.innerHTML = '<span class="pe">' + P.e + "</span><div><p>" + T(P.t[0], P.t[1], P.t[2]) + "</p></div>";
      rows.forEach(function (r, i) {
        r.q.innerHTML = '<b class="pn">' + T("Pas", "Paso", "Step") + " " + (i + 1) + "</b> " + T(r.s.t[0], r.s.t[1], r.s.t[2]);
        if (r.hint) r.op.innerHTML = "🧮 " + r.s.op() + " = ?";
      });
      if (done) final();
    }
    function final() { feedback(fb, true, "🎉 <b>" + T(P.f[0], P.f[1], P.f[2]) + "</b>"); }
    function next() {
      G = nextGen(); seed = rint(1, 1e9); P = seeded(seed, G); rows = []; done = false; clear(list); fb.className = "feedback"; fb.innerHTML = "";
      P.s.forEach(function (s) {
        var r = { s: s, hint: false };
        r.el = h("div", { class: "pstep" }, list);
        r.q = h("div", { class: "pq" }, r.el);
        var right = h("div", { class: "pa" }, r.el);
        r.op = h("span", { class: "pop-op" }, right);
        r.inp = h("input", { type: "text", inputmode: "numeric", autocomplete: "off" }, right);
        r.mk = h("span", { class: "mk" }, right);
        r.inp.addEventListener("keydown", function (ev) { if (ev.key === "Enter") check(); });
        rows.push(r);
      });
      paint();
    }
    function check() {
      var all = true, any = false;
      rows.forEach(function (r) {
        var v = num(r.inp.value);
        if (r.inp.value.trim() === "") { all = false; r.mk.textContent = ""; r.el.className = "pstep"; return; }
        any = true;
        if (v === r.s.a) { r.mk.textContent = "✔"; r.el.className = "pstep good"; }
        else { r.mk.textContent = "✘"; r.el.className = "pstep bad"; all = false; }
      });
      if (all && !done) { done = true; solved++; sc.textContent = "⭐ " + solved; final(); party(); }
      else if (!all) feedback(fb, false, any ? "🤔 " + T("Revisa els passos marcats amb ✘ (o completa els que falten).", "Revisa los pasos marcados con ✘ (o completa los que faltan).", "Check the steps marked ✘ (or fill in the missing ones).") : "✍️ " + T("Escriu el resultat de cada pas.", "Escribe el resultado de cada paso.", "Type the result of each step."));
    }
    function hint() {
      for (var i = 0; i < rows.length; i++) {
        var r = rows[i];
        if (num(r.inp.value) !== r.s.a) { r.hint = true; r.op.innerHTML = "🧮 " + r.s.op() + " = ?"; r.inp.focus(); return; }
      }
    }
    next(); sc.textContent = "⭐ 0";
    onLang(function () { P = seeded(seed, G); rows.forEach(function (r, i) { r.s = P.s[i]; }); paint(); });
  };

  /* =====================================================
     4. MÚLTIPLES
     ===================================================== */
  W["mult-board"] = function (w) {
    var ctl = h("div", { class: "mctl" }, w);
    var rA = h("div", { class: "chips" }, ctl), rB = h("div", { class: "chips" }, ctl);
    var lay = layout(w), grid = h("div", { class: "hboard" }, lay.wrap), info = h("div", { class: "panel minfo" }, lay.side);
    var A = 4, B = 0, cells = [];
    for (var i = 1; i <= 100; i++) cells.push(h("div", { class: "hc" }, grid, String(i)));
    var lA = h("span", { class: "chip-l" }, rA), lB = h("span", { class: "chip-l" }, rB);
    function chips(row, isA) {
      if (!isA) { var b0 = h("button", { type: "button", class: "opt", "data-v": "0" }, row, "—"); b0.addEventListener("click", function () { B = 0; paint(true); }); }
      for (var v = 2; v <= 12; v++) (function (v) {
        var b = h("button", { type: "button", class: "opt", "data-v": String(v) }, row, String(v));
        b.addEventListener("click", function () { if (isA) A = v; else B = v; paint(true); });
      })(v);
    }
    chips(rA, true); chips(rB, false);
    function paint(anim) {
      lA.innerHTML = "🟩 " + T("Múltiples de", "Múltiplos de", "Multiples of");
      lB.innerHTML = "🟦 " + T("i també de", "y también de", "and also of");
      rA.querySelectorAll(".opt").forEach(function (b) { b.classList.toggle("sel", +b.dataset.v === A); });
      rB.querySelectorAll(".opt").forEach(function (b) { b.classList.toggle("sel", +b.dataset.v === B); });
      var com = [];
      cells.forEach(function (c, j) {
        var n = j + 1, a = n % A === 0, b = B && n % B === 0;
        c.className = "hc" + (a && b ? " ab" : a ? " a" : b ? " b" : "");
        if (a && b) com.push(n);
        if (anim && (a || b)) { c.style.animationDelay = (n / Math.max(A, 2) * 0.035).toFixed(2) + "s"; c.classList.add("pop"); }
        else c.style.animationDelay = "";
      });
      var ma = []; for (var k = A; k <= 100; k += A) ma.push(k);
      var html = "<p><b>" + T("Múltiples de ", "Múltiplos de ", "Multiples of ") + A + "</b> " + T("fins a 100", "hasta 100", "up to 100") + ": 0, " + ma.join(", ") + "… <small>(" + ma.length + T(" sense el 0", " sin el 0", " not counting 0") + ")</small></p>";
      if (B) {
        var mb = []; for (k = B; k <= 100; k += B) mb.push(k);
        html += "<p><b>" + T("Múltiples de ", "Múltiplos de ", "Multiples of ") + B + "</b>: 0, " + mb.join(", ") + "…</p>";
        html += com.length ? '<p class="com">✨ <b>' + T("Múltiples comuns", "Múltiplos comunes", "Common multiples") + "</b>: " + com.join(", ") + ". " + T("El més menut (sense el 0) és el <b>", "El más pequeño (sin el 0) es el <b>", "The smallest (not counting 0) is <b>") + com[0] + "</b>.</p>"
          : '<p class="com">' + T("No n'hi ha cap fins a 100.", "No hay ninguno hasta 100.", "There are none up to 100.") + "</p>";
      }
      info.innerHTML = html;
    }
    paint(true); onLang(function () { paint(false); });
  };

  W["mult-frog"] = function (w) {
    var q = h("div", { class: "game-q big-q" }, w);
    var svg = sv("svg", { class: "board frog-svg", viewBox: "0 0 1000 210" }, w);
    var opts = h("div", { class: "opts" }, w), fb = h("div", { class: "feedback" }, w);
    var tools = h("div", { class: "tools" }, w);
    var bJump = btn(tools, "🐸 " + L3("Fes-la saltar", "Hazla saltar", "Make it jump"), "ghost", function () { jump(); });
    btn(tools, "▶ " + L3("Un altre", "Otro", "Another one"), "", next);
    var sc = h("span", { class: "stars" }, tools);
    var n, X, Lm, sx, ok = 0, tot = 0, done = false, timer = null, gArc, frog;
    function xs(v) { return 30 + v * sx; }
    function draw() {
      clear(svg);
      sv("path", { d: "M20 150H985", class: "nl" }, svg);
      for (var v = 0; v <= Lm; v++) {
        var big = v % 10 === 0, mid5 = v % 5 === 0;
        sv("path", { d: "M" + xs(v) + " " + (big ? 138 : mid5 ? 142 : 145) + "V" + (big ? 162 : mid5 ? 158 : 155), class: "nl-t" }, svg);
        if (big || (Lm <= 60 && mid5)) sv("text", { x: xs(v), y: 186, "text-anchor": "middle", class: "lab sm" }, svg, String(v));
      }
      sv("circle", { cx: xs(X), cy: 150, r: 15, class: "stone" }, svg);
      sv("text", { x: xs(X), y: 112 - 0, "text-anchor": "middle", class: "lab big stone-l" }, svg, String(X));
      gArc = sv("g", {}, svg);
      frog = sv("text", { x: xs(0), y: 142, "text-anchor": "middle", class: "frog" }, svg, "🐸");
    }
    function paintQ() { q.innerHTML = T("La granota surt del 0 i salta de <b>" + n + " en " + n + "</b>. Trepitjarà el <b>" + X + "</b>?", "La rana sale del 0 y salta de <b>" + n + " en " + n + "</b>. ¿Pisará el <b>" + X + "</b>?", "The frog starts at 0 and jumps <b>" + n + "</b> at a time. Will it land on <b>" + X + "</b>?"); }
    function explain() {
      var qq = Math.floor(X / n), r = X % n;
      return X + " " + dsign() + " " + n + " = " + qq + (r ? T(", residu ", ", resto ", ", remainder ") + r : T(", exacta", ", exacta", ", exact")) + ". " +
        (r ? T(X + " <b>no</b> és múltiple de " + n + ": la granota passa pel " + qq * n + " i pel " + (qq + 1) * n + ".", X + " <b>no</b> es múltiplo de " + n + ": la rana pasa por el " + qq * n + " y por el " + (qq + 1) * n + ".", X + " is <b>not</b> a multiple of " + n + ": the frog lands on " + qq * n + " and " + (qq + 1) * n + ".")
           : T(X + " <b>és</b> múltiple de " + n + ": " + n + " × " + qq + " = " + X + ".", X + " <b>es</b> múltiplo de " + n + ": " + n + " × " + qq + " = " + X + ".", X + " <b>is</b> a multiple of " + n + ": " + n + " × " + qq + " = " + X + "."));
    }
    function jump() {
      if (timer) return;
      clear(gArc); bJump.disabled = true;
      var pos = 0, stop = Math.min(Lm, (Math.floor(X / n) + 1) * n);
      function step() {
        if (pos + n > Lm || pos >= stop) { timer = null; bJump.disabled = false; return; }
        var a = pos, b = pos + n, t0 = performance.now(), dur = 300;
        sv("path", { d: "M" + xs(a) + " 140 Q" + (xs(a) + xs(b)) / 2 + " " + (140 - Math.min(90, 30 + n * sx * 0.5)) + " " + xs(b) + " 140", class: "jump" + (b === X ? " hit" : "") }, gArc);
        (function anim(now) {
          var t = Math.min(1, (now - t0) / dur), x = xs(a) + (xs(b) - xs(a)) * t, y = 142 - Math.sin(t * Math.PI) * Math.min(90, 30 + n * sx * 0.5);
          frog.setAttribute("x", x.toFixed(1)); frog.setAttribute("y", y.toFixed(1));
          if (t < 1) requestAnimationFrame(anim);
          else { pos = b; sv("circle", { cx: xs(b), cy: 150, r: 6, class: "land" + (b === X ? " hit" : "") }, gArc); timer = setTimeout(step, 70); }
        })(t0);
      }
      timer = setTimeout(step, 50);
    }
    function next() {
      if (timer) { clearTimeout(timer); timer = null; }
      n = rint(3, 9); Lm = n * 12; if (Lm < 40) Lm = 40;
      var yes = Math.random() < .5;
      do { X = yes ? n * rint(3, Math.floor(Lm / n) - 1) : rint(n * 2, Lm - 2); } while (!yes && X % n === 0);
      sx = 950 / Lm; done = false; fb.className = "feedback"; fb.innerHTML = ""; bJump.disabled = false;
      clear(opts);
      [[true, L3("Sí", "Sí", "Yes")], [false, L3("No", "No", "No")]].forEach(function (o) {
        var b = h("button", { type: "button", class: "opt big-opt" }, opts, o[1]);
        b.addEventListener("click", function () {
          if (done) return; done = true; tot++;
          var good = o[0] === (X % n === 0);
          b.classList.add(good ? "good" : "badx");
          if (good) { ok++; party(); }
          feedback(fb, good, (good ? "🎉 " : "🤔 ") + explain());
          stars(sc, ok, tot); jump();
        });
      });
      draw(); paintQ();
    }
    next(); stars(sc, 0, 0);
    onLang(function () { paintQ(); if (done) fb.innerHTML = (fb.classList.contains("ok") ? "🎉 " : "🤔 ") + explain(); });
  };

  /* =====================================================
     5. DIVISORS
     ===================================================== */
  function divisors(n) { var r = []; for (var i = 1; i <= n; i++) if (n % i === 0) r.push(i); return r; }
  W["div-rect"] = function (w) {
    var ctl = h("div", { class: "tools top" }, w);
    var nl = h("span", { class: "ctl-l" }, ctl);
    btn(ctl, "−", "small ghost", function () { setN(N - 1); });
    var nOut = h("b", { class: "big-n" }, ctl);
    btn(ctl, "+", "small ghost", function () { setN(N + 1); });
    var wl = h("span", { class: "ctl-l" }, ctl);
    btn(ctl, "−", "small ghost", function () { setW(Wd - 1); });
    var wOut = h("b", { class: "big-n" }, ctl);
    btn(ctl, "+", "small ghost", function () { setW(Wd + 1); });
    var lay = layout(w), svg = sv("svg", { class: "board rect-svg", viewBox: "0 0 600 380" }, lay.wrap);
    var info = h("div", { class: "step-text" }, lay.side), found = h("div", { class: "panel" }, lay.side);
    var tools = h("div", { class: "tools" }, w);
    var bAll = btn(tools, "🔍 " + L3("Prova-les totes", "Pruébalas todas", "Try them all"), "", tryAll);
    btn(tools, "🎲 " + L3("Un altre nombre", "Otro número", "Another number"), "ghost", function () { setN(pick([12, 16, 18, 20, 24, 28, 30, 36, 40, 42, 45, 48, 13, 17, 23, 29, 31, 37])); });
    var N = 12, Wd = 3, got = {}, auto = null;
    function setN(v) { if (auto) { clearTimeout(auto); auto = null; bAll.disabled = false; } N = Math.max(2, Math.min(60, v)); got = {}; Wd = Math.min(Wd, N); paint(); }
    function setW(v) { Wd = Math.max(1, Math.min(N, v)); paint(); }
    function paint() {
      nl.innerHTML = "🍫 " + T("Quadrets", "Cuadraditos", "Squares") + ":";
      wl.innerHTML = "↔️ " + T("En files de", "En filas de", "Rows of") + ":";
      nOut.textContent = N; wOut.textContent = Wd;
      var q = Math.floor(N / Wd), r = N % Wd, rows = Math.ceil(N / Wd);
      if (!r) { got[Wd] = 1; got[q] = 1; }
      clear(svg);
      var s = Math.min(62, 580 / Wd, 360 / rows), ox = (600 - Wd * s) / 2, oy = (380 - rows * s) / 2;
      for (var i = 0; i < N; i++) {
        var row = Math.floor(i / Wd), col = i % Wd, bad = r && row === rows - 1;
        sv("rect", { x: ox + col * s + 1.5, y: oy + row * s + 1.5, width: s - 3, height: s - 3, rx: Math.min(6, s / 5), class: "sq" + (bad ? " bad" : "") }, svg);
      }
      if (r) for (var j = r; j < Wd; j++) sv("rect", { x: ox + j * s + 1.5, y: oy + (rows - 1) * s + 1.5, width: s - 3, height: s - 3, rx: Math.min(6, s / 5), class: "sq hole" }, svg);
      info.innerHTML = '<span class="big-eq">' + N + " " + dsign() + " " + Wd + " = " + q + (r ? ", " + T("residu", "resto", "remainder") + " " + r : "") + "</span><br>" +
        (r ? "✘ " + T("Sobren <b>" + r + "</b> quadrets: <b>" + Wd + " no és divisor de " + N + "</b>.", "Sobran <b>" + r + "</b> cuadraditos: <b>" + Wd + " no es divisor de " + N + "</b>.", "<b>" + r + "</b> squares left over: <b>" + Wd + " is not a factor of " + N + "</b>.")
           : "✔ " + T("Rectangle de " + q + " × " + Wd + ". <b>" + Wd + " i " + q + " són divisors de " + N + "</b>.", "Rectángulo de " + q + " × " + Wd + ". <b>" + Wd + " y " + q + " son divisores de " + N + "</b>.", "A " + q + " × " + Wd + " rectangle. <b>" + Wd + " and " + q + " are factors of " + N + "</b>."));
      var all = divisors(N), list = all.map(function (x) { return got[x] ? '<span class="dchip">' + x + "</span>" : '<span class="dchip off">?</span>'; }).join("");
      var html = "<h4>" + T("Divisors de ", "Divisores de ", "Factors of ") + N + " " + T("que has trobat", "que has encontrado", "you've found") + "</h4><div class='dchips'>" + list + "</div>";
      var nGot = all.filter(function (x) { return got[x]; }).length;
      if (nGot === all.length) {
        html += "<p>🎉 " + T("Els tens tots! " + N + " té " + all.length + " divisors.", "¡Los tienes todos! " + N + " tiene " + all.length + " divisores.", "You've got them all! " + N + " has " + all.length + " factors.") + (all.length === 2 ? " <b>" + T("És un nombre primer!", "¡Es un número primo!", "It's a prime number!") + "</b>" : "") + "</p>";
        if (!found.dataset.done) { found.dataset.done = "1"; if (!auto) party(); }
      } else found.dataset.done = "";
      found.innerHTML = html;
    }
    function tryAll() {
      if (auto) return;
      bAll.disabled = true; Wd = 0;
      (function stepA() { if (Wd >= N) { auto = null; bAll.disabled = false; party(); return; } setW(Wd + 1); auto = setTimeout(stepA, N > 30 ? 260 : 420); })();
    }
    paint(); onLang(paint);
  };

  W["divs-find"] = function (w) {
    var q = h("div", { class: "game-q big-q" }, w), grid = h("div", { class: "ngrid" }, w), fb = h("div", { class: "feedback" }, w);
    var tools = h("div", { class: "tools" }, w);
    btn(tools, "✔ " + L3("Comprova", "Comprueba", "Check"), "", check);
    btn(tools, "▶ " + L3("Un altre", "Otro", "Another one"), "ghost", next);
    var sc = h("span", { class: "stars" }, tools);
    var n, sel = {}, ok = 0, tot = 0, tried = false, done = false, clean = true, prev = 0;
    function paintQ() { q.innerHTML = T("Toca tots els divisors de <b>" + n + "</b>", "Toca todos los divisores de <b>" + n + "</b>", "Tap all the factors of <b>" + n + "</b>"); }
    function next() {
      do { n = pick([12, 18, 20, 24, 28, 30, 32, 36, 40, 42, 45, 48, 50, 54, 56, 60]); } while (n === prev); prev = n;
      sel = {}; tried = false; done = false; clean = true; fb.className = "feedback"; fb.innerHTML = ""; clear(grid);
      for (var i = 1; i <= n; i++) (function (i) {
        var b = h("button", { type: "button", class: "nb" }, grid, String(i));
        b.addEventListener("click", function () { if (done) return; sel[i] = !sel[i]; b.classList.toggle("sel", !!sel[i]); b.classList.remove("miss", "wrong"); });
      })(i);
      paintQ();
    }
    function check() {
      var ds = divisors(n), miss = [], wrong = [];
      Array.prototype.forEach.call(grid.children, function (b, j) {
        var v = j + 1, isD = n % v === 0;
        b.classList.remove("miss", "wrong", "good");
        if (sel[v] && isD) b.classList.add("good");
        else if (sel[v] && !isD) { b.classList.add("wrong"); wrong.push(v); }
        else if (!sel[v] && isD) miss.push(v);
      });
      if (!tried) { tried = true; tot++; }
      if (!miss.length && !wrong.length) {
        done = true; if (clean) ok++;
        feedback(fb, true, "🎉 " + T("Perfecte! Els divisors de " + n + " són ", "¡Perfecto! Los divisores de " + n + " son ", "Perfect! The factors of " + n + " are ") + ds.join(", ") + "."); party();
      } else {
        clean = false;
        var msg = [];
        if (wrong.length) msg.push(T("Aquests no ho són: ", "Estos no lo son: ", "These aren't: ") + wrong.map(function (v) { return v + " (" + n + " " + dsign() + " " + v + " = " + Math.floor(n / v) + T(", residu ", ", resto ", " r ") + n % v + ")"; }).join("; ") + ".");
        if (miss.length) msg.push(miss.length === 1 ? T("En falta 1. Busca'ls per parelles!", "Falta 1. ¡Búscalos por parejas!", "1 missing. Look for them in pairs!") : T("En falten " + miss.length + ". Busca'ls per parelles!", "Faltan " + miss.length + ". ¡Búscalos por parejas!", miss.length + " missing. Look for them in pairs!"));
        feedback(fb, false, "🤔 " + msg.join(" "));
      }
      stars(sc, ok, tot);
    }
    next(); stars(sc, 0, 0); onLang(paintQ);
  };

  W["div-crit"] = function (w) {
    var q = h("div", { class: "game-q big-q crit-n" }, w), box = h("div", { class: "crit" }, w), fb = h("div", { class: "feedback" }, w);
    var tools = h("div", { class: "tools" }, w);
    btn(tools, "✔ " + L3("Comprova", "Comprueba", "Check"), "", check);
    btn(tools, "▶ " + L3("Un altre", "Otro", "Another one"), "ghost", next);
    var sc = h("span", { class: "stars" }, tools);
    var n, ans = {}, ok = 0, tot = 0, done = false, rows = {};
    var KS = [2, 3, 5, 10];
    KS.forEach(function (k) {
      var r = h("div", { class: "crow" }, box);
      var lab = h("span", { class: "cl" }, r);
      var y = h("button", { type: "button", class: "opt" }, r, L3("Sí", "Sí", "Yes")), no = h("button", { type: "button", class: "opt" }, r, L3("No", "No", "No"));
      var why = h("span", { class: "why" }, r);
      [[y, true], [no, false]].forEach(function (p) { p[0].addEventListener("click", function () { if (done) return; ans[k] = p[1]; y.classList.toggle("sel", p[1]); no.classList.toggle("sel", !p[1]); }); });
      rows[k] = { lab: lab, y: y, no: no, why: why };
    });
    function digitsSum(v) { return String(v).split("").reduce(function (s, x) { return s + +x; }, 0); }
    function reason(k) {
      var last = n % 10, s = String(n), yes = n % k === 0;
      if (k === 3) return s.split("").join("+") + " = " + digitsSum(n) + (yes ? T(", múltiple de 3", ", múltiplo de 3", ", a multiple of 3") : T(", no és múltiple de 3", ", no es múltiplo de 3", ", not a multiple of 3"));
      return T("acaba en ", "acaba en ", "ends in ") + last + (k === 2 ? (last % 2 ? T(" (senar)", " (impar)", " (odd)") : T(" (parell)", " (par)", " (even)")) : "");
    }
    function paint() {
      q.innerHTML = "<b>" + nf(n) + "</b>";
      KS.forEach(function (k) { rows[k].lab.textContent = T("Divisible per ", "Divisible por ", "Divisible by ") + k + "?"; if (done) rows[k].why.textContent = reason(k); });
    }
    function next() {
      var t = Math.random();
      n = t < .25 ? rint(10, 99) * 10 : t < .5 ? rint(20, 199) * 5 : t < .75 ? rint(34, 333) * 3 : rint(100, 1999);
      ans = {}; done = false; fb.className = "feedback"; fb.innerHTML = "";
      KS.forEach(function (k) { var r = rows[k]; r.y.className = "opt"; r.no.className = "opt"; r.why.textContent = ""; });
      paint();
    }
    function check() {
      if (KS.some(function (k) { return ans[k] === undefined; })) { feedback(fb, false, "✍️ " + T("Contesta les quatre preguntes.", "Contesta las cuatro preguntas.", "Answer all four questions.")); return; }
      done = true; tot++;
      var good = 0;
      KS.forEach(function (k) {
        var r = rows[k], yes = n % k === 0;
        (yes ? r.y : r.no).classList.add("good");
        if (ans[k] !== yes) (ans[k] ? r.y : r.no).classList.add("badx"); else good++;
        r.why.textContent = reason(k);
      });
      if (good === 4) { ok++; party(); feedback(fb, true, "🎉 " + T("Totes bé!", "¡Todas bien!", "All correct!")); }
      else feedback(fb, false, "🤔 " + good + "/4. " + T("Llig el perquè de cada una.", "Lee el porqué de cada una.", "Read the reason for each one."));
      stars(sc, ok, tot);
    }
    next(); stars(sc, 0, 0); onLang(paint);
  };

  /* =====================================================
     Idioma, tema i muntatge
     ===================================================== */
  var ICON = {
    moon: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>',
    sun: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>'
  };
  var TITLES = { va: "La divisió. Múltiples i divisors · 5é de Primària · FentMates", es: "La división. Múltiplos y divisores · 5º de Primaria · FentMates", en: "Division. Multiples and factors · 5th Primary · FentMates" };
  function curTheme() { var t = root.getAttribute("data-theme"); return t || (window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light"); }
  function setLang(l) {
    if (LANGS.indexOf(l) < 0) return;
    lang = l; root.setAttribute("data-lang", l); root.lang = HTML_LANG[l]; document.title = TITLES[l]; store("lang", l);
    try { var url = new URL(location.href); if (url.searchParams.has("lang")) { url.searchParams.set("lang", l); history.replaceState(null, "", url); } } catch (e) {}
    refreshers.forEach(function (fn) { fn(); });
  }
  function init() {
    document.title = TITLES[lang];
    var tb = document.getElementById("theme-btn");
    function paintTheme() { tb.innerHTML = curTheme() === "dark" ? ICON.sun : ICON.moon; }
    tb.addEventListener("click", function () { var n = curTheme() === "dark" ? "light" : "dark"; root.setAttribute("data-theme", n); store("theme", n); paintTheme(); });
    var lb = document.querySelectorAll("[data-setlang]");
    function paintLang() { lb.forEach(function (b) { b.setAttribute("aria-pressed", String(b.dataset.setlang === lang)); }); }
    lb.forEach(function (b) { b.addEventListener("click", function () { setLang(b.dataset.setlang); }); });
    onLang(paintLang); paintTheme(); paintLang();
    var top = document.getElementById("to-top");
    window.addEventListener("scroll", function () { top.classList.toggle("show", window.scrollY > 600); }, { passive: true });
    top.addEventListener("click", function () { window.scrollTo({ top: 0, behavior: "smooth" }); });
    document.querySelectorAll(".widget[data-w]").forEach(function (w) {
      addFullscreen(w);
      var f = W[w.getAttribute("data-w")];
      if (f) { try { f(w); } catch (e) { if (window.console) console.error(w.getAttribute("data-w"), e); } }
    });
    window.FM5D = { longDiv: longDiv, divModel: divModel, PROBS: PROBS, RESID: RESID };
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init); else init();
})();
