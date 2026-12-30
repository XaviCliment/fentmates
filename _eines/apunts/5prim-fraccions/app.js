/* ==========================================================
   Les fraccions. Comparació (unitat 5) · 5é de Primària — ginys interactius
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
     Fraccions: escriure-les, llegir-les, comparar-les i dibuixar-les
     ===================================================== */
  function fr(n, d, cls) { return '<span class="fr ' + (cls || "") + '" role="img" aria-label="' + n + "/" + d + '"><i>' + n + "</i><i>" + d + "</i></span>"; }
  var NUMS = {
    va: ["zero", "un", "dos", "tres", "quatre", "cinc", "sis", "set", "huit", "nou", "deu", "onze", "dotze", "tretze", "catorze", "quinze", "setze", "disset", "díhuit", "dènou", "vint"],
    es: ["cero", "un", "dos", "tres", "cuatro", "cinco", "seis", "siete", "ocho", "nueve", "diez", "once", "doce", "trece", "catorce", "quince", "dieciséis", "diecisiete", "dieciocho", "diecinueve", "veinte"],
    en: ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen", "twenty"]
  };
  /* denominador: [singular, plural] */
  var DENS = {
    va: { 2: ["mig", "mitjos"], 3: ["terç", "terços"], 4: ["quart", "quarts"], 5: ["cinqué", "cinquens"], 6: ["sisé", "sisens"], 7: ["seté", "setens"], 8: ["huité", "huitens"], 9: ["nové", "novens"], 10: ["desé", "desens"], 11: ["onzé", "onzens"], 12: ["dotzé", "dotzens"] },
    es: { 2: ["medio", "medios"], 3: ["tercio", "tercios"], 4: ["cuarto", "cuartos"], 5: ["quinto", "quintos"], 6: ["sexto", "sextos"], 7: ["séptimo", "séptimos"], 8: ["octavo", "octavos"], 9: ["noveno", "novenos"], 10: ["décimo", "décimos"], 11: ["onceavo", "onceavos"], 12: ["doceavo", "doceavos"] },
    en: { 2: ["half", "halves"], 3: ["third", "thirds"], 4: ["quarter", "quarters"], 5: ["fifth", "fifths"], 6: ["sixth", "sixths"], 7: ["seventh", "sevenths"], 8: ["eighth", "eighths"], 9: ["ninth", "ninths"], 10: ["tenth", "tenths"], 11: ["eleventh", "elevenths"], 12: ["twelfth", "twelfths"] }
  };
  function read(n, d) { return NUMS[lang][n] + " " + DENS[lang][d][n === 1 ? 0 : 1]; }
  /* compara a/b amb c/d: "<", "=" o ">" */
  function cmp(a, b, c, d) { var x = a * d - c * b; return x < 0 ? "<" : x > 0 ? ">" : "="; }
  function pie(p, cx, cy, r, d, n, cls) {
    var els = [];
    if (d === 1) { els.push(sv("circle", { cx: cx, cy: cy, r: r, class: "pz " + (n > 0 ? "on " : "") + (cls || "") }, p)); return els; }
    for (var i = 0; i < d; i++) {
      var a = 2 * Math.PI * i / d - Math.PI / 2, b = 2 * Math.PI * (i + 1) / d - Math.PI / 2;
      els.push(sv("path", { d: "M" + cx + " " + cy + " L" + (cx + r * Math.cos(a)).toFixed(2) + " " + (cy + r * Math.sin(a)).toFixed(2) + " A" + r + " " + r + " 0 0 1 " + (cx + r * Math.cos(b)).toFixed(2) + " " + (cy + r * Math.sin(b)).toFixed(2) + " Z", class: "pz " + (i < n ? "on " : "") + (cls || "") }, p));
    }
    return els;
  }
  function bar(p, x, y, w, hh, d, n, cls) {
    var els = [], s = w / d;
    for (var i = 0; i < d; i++) els.push(sv("rect", { x: (x + i * s).toFixed(2), y: y, width: s.toFixed(2), height: hh, rx: 4, class: "pz " + (i < n ? "on " : "") + (cls || "") }, p));
    return els;
  }
  /* n/d amb tantes unitats com calga, cada una d'amplada uw */
  function strip(p, x, y, uw, hh, n, d, cls) {
    var units = Math.max(1, Math.ceil(n / d));
    for (var u = 0; u < units; u++) {
      bar(p, x + u * uw, y, uw, hh, d, Math.min(d, n - u * d), cls);
      sv("rect", { x: x + u * uw, y: y, width: uw, height: hh, rx: 4, class: "unit-box" }, p);
    }
  }
  /* dues fraccions en barres alineades, amb la línia on acaba cadascuna */
  function twoBars(svg, a, b, c, d, la, lb) {
    clear(svg);
    var units = Math.max(1, Math.ceil(a / b), Math.ceil(c / d)), uw = 560 / units, x = 110;
    svg.setAttribute("viewBox", "0 0 700 210");
    [[a, b, 24, "", la], [c, d, 122, "alt", lb]].forEach(function (r) {
      strip(svg, x, r[2], uw, 62, r[0], r[1], r[3]);
      if (r[4]) sv("text", { x: 52, y: r[2] + 40, "text-anchor": "middle", class: "lab big" }, svg, r[4]);
      else {
        sv("text", { x: 52, y: r[2] + 24, "text-anchor": "middle", class: "lab big" }, svg, String(r[0]));
        sv("path", { d: "M32 " + (r[2] + 32) + " H72", class: "nl-t big" }, svg);
        sv("text", { x: 52, y: r[2] + 58, "text-anchor": "middle", class: "lab big" }, svg, String(r[1]));
      }
      var e = x + uw * r[0] / r[1];
      sv("path", { d: "M" + e.toFixed(1) + " 10 V198", class: "guide" }, svg);
    });
  }
  function whyCmp(a, b, c, d) {
    var s = cmp(a, b, c, d), F = fr(a, b) + " " + s.replace("<", "&lt;").replace(">", "&gt;") + " " + fr(c, d);
    if (s === "=") return F + ". " + T("Són <b>iguals</b>: ocupen el mateix tros.", "Son <b>iguales</b>: ocupan el mismo trozo.", "They are <b>equal</b>: they cover the same amount.");
    if (b === d) return F + ". " + T("Els trossos són igual de grans: és major la que en té <b>més</b> (el numerador més gran).", "Los trozos son igual de grandes: es mayor la que tiene <b>más</b> (el numerador más grande).", "The pieces are the same size: the one with <b>more</b> pieces (bigger numerator) is greater.");
    if (a === c) return F + ". " + T("Hi ha els mateixos trossos, però són <b>més grans</b> els que tenen el denominador <b>més menut</b>.", "Hay los mismos trozos, pero son <b>más grandes</b> los que tienen el denominador <b>más pequeño</b>.", "There are the same number of pieces, but the pieces are <b>bigger</b> when the denominator is <b>smaller</b>.");
    return F + ". " + T("Ho veiem al dibuix: la barra major arriba <b>més lluny</b>.", "Lo vemos en el dibujo: la barra mayor llega <b>más lejos</b>.", "The drawing shows it: the greater bar reaches <b>further</b>.");
  }

  /* ---------- controls − valor + ---------- */
  function stepper(parent, labFn, get, set) {
    var l = h("span", { class: "ctl-l" }, parent);
    var m = btn(parent, "−", "small ghost", function () { set(get() - 1); });
    var o = h("b", { class: "big-n" }, parent);
    var p = btn(parent, "+", "small ghost", function () { set(get() + 1); });
    return function () { l.innerHTML = labFn() + ":"; o.textContent = get(); m.setAttribute("aria-label", labFn() + " −1"); p.setAttribute("aria-label", labFn() + " +1"); };
  }
  function segctl(parent, opts, cur, onPick) {
    var s = h("div", { class: "seg-ctl" }, parent);
    opts.forEach(function (o) {
      var b = h("button", { type: "button", class: o[0] === cur ? "on" : "", "aria-pressed": String(o[0] === cur) }, s, o[1]);
      b.addEventListener("click", function () { s.querySelectorAll("button").forEach(function (x) { x.classList.toggle("on", x === b); x.setAttribute("aria-pressed", String(x === b)); }); onPick(o[0]); });
    });
    return s;
  }

  /* ---------- joc de preguntes ----------
     gen() torna { q: fn→html, opts: [{ h: fn→html, ok: bool }], ex: fn→html, draw: fn(caixa, respost), cls } */
  function quiz(w, gen, noNext) {
    var q = h("div", { class: "game-q big-q" }, w), fig = h("div", { class: "qz-fig" }, w), opts = h("div", { class: "opts" }, w);
    var fb = h("div", { class: "feedback", "aria-live": "polite" }, w), tools = h("div", { class: "tools" }, w);
    btn(tools, "▶ " + L3("Una altra", "Otra", "Next one"), "ghost", next);
    var sc = h("span", { class: "stars" }, tools), ok = 0, tot = 0, P, sel;
    function paint() {
      q.innerHTML = P.q(); clear(fig); if (P.draw) P.draw(fig, sel !== null);
      clear(opts); fb.className = "feedback"; fb.innerHTML = "";
      P.opts.forEach(function (o, i) {
        var b = h("button", { type: "button", class: "opt " + (P.cls || "") }, opts, o.h());
        if (sel !== null) { b.disabled = true; if (o.ok) b.classList.add("good"); else if (i === sel) b.classList.add("badx"); }
        b.addEventListener("click", function () { if (sel !== null) return; sel = i; tot++; if (o.ok) { ok++; party(); } paint(); stars(sc, ok, tot); });
      });
      if (sel !== null) { var g = P.opts[sel].ok; feedback(fb, g, (g ? "🎉 " : "🤔 ") + P.ex()); }
    }
    function next() { P = gen(); sel = null; paint(); }
    next(); stars(sc, 0, 0); onLang(paint);
    return next;
  }
  function frOpts(list) {   // la primera és la bona; lleva repetides
    var seen = {}, r = [];
    list.forEach(function (f, i) { var k = f[0] + "/" + f[1]; if (seen[k] || f[0] < 1 || f[1] < 1) return; seen[k] = 1; r.push({ h: function () { return fr(f[0], f[1]); }, ok: i === 0 }); });
    var good = r.shift(); return shuffle([good].concat(r.slice(0, 3)));
  }

  /* =====================================================
     1. FRACCIONS: parts i lectura
     ===================================================== */
  W["fr-build"] = function (w) {
    var top = h("div", { class: "tools top" }, w), shape = "pizza", d = 8, on = [1, 1, 1], goal = null;
    segctl(top, [["pizza", "🍕 " + L3("Pizza", "Pizza", "Pizza")], ["xoco", "🍫 " + L3("Xocolate", "Chocolate", "Chocolate")], ["got", "🥛 " + L3("Got", "Vaso", "Glass")]], "pizza", function (s) { shape = s; paint(); });
    var pD = stepper(top, function () { return T("Parts iguals", "Partes iguales", "Equal parts"); }, function () { return d; }, function (v) { d = Math.max(2, Math.min(12, v)); on = on.slice(0, d); msg(); paint(); });
    var lay = layout(w), svg = sv("svg", { class: "board", viewBox: "0 0 600 380" }, lay.wrap);
    var out = h("div", { class: "readout" }, lay.side), txt = h("div", { class: "step-text" }, lay.side);
    var gq = h("div", { class: "game-q" }, w), fb = h("div", { class: "feedback", "aria-live": "polite" }, w), tools = h("div", { class: "tools" }, w);
    btn(tools, "🎯 " + L3("Dona'm un repte", "Dame un reto", "Give me a challenge"), "", function () {
      var dd; do { dd = rint(2, 12); } while (dd === d); goal = [rint(1, dd - 1), dd]; on = []; msg(); paint();
    });
    var bc = btn(tools, "✔ " + L3("Comprova", "Comprueba", "Check"), "ghost", function () {
      if (!goal) return; var n = count();
      if (n === goal[0] && d === goal[1]) { feedback(fb, true, "🎉 " + T("Perfecte! Això és ", "¡Perfecto! Eso es ", "Perfect! That's ") + fr(n, d)); goal = null; party(); paint(); }
      else feedback(fb, false, "🤔 " + (d !== goal[1] ? T("Mira en quantes parts iguals l'has de partir (el denominador).", "Mira en cuántas partes iguales lo tienes que partir (el denominador).", "Check how many equal parts you need (the denominator).") : T("Les parts estan bé. Compta quantes n'has de pintar (el numerador).", "Las partes están bien. Cuenta cuántas tienes que pintar (el numerador).", "The parts are right. Count how many to colour (the numerator).")));
    });
    btn(tools, "🧽 " + L3("Esborra", "Borra", "Clear"), "ghost", function () { on = []; msg(); paint(); });
    function msg() { fb.className = "feedback"; fb.innerHTML = ""; }
    function count() { var c = 0; for (var i = 0; i < d; i++) if (on[i]) c++; return c; }
    function paint() {
      pD(); clear(svg); var els = [], n = count(), i;
      if (shape === "pizza") els = pie(svg, 300, 190, 165, d, 0);
      else if (shape === "xoco") {
        var rows = d % 2 === 0 && d > 2 ? 2 : 1, cols = d / rows, s = Math.min(500 / cols, 300 / rows, 150), ox = 300 - cols * s / 2, oy = 190 - rows * s / 2;
        for (i = 0; i < d; i++) els.push(sv("rect", { x: ox + (i % cols) * s, y: oy + Math.floor(i / cols) * s, width: s, height: s, rx: 6, class: "pz" }, svg));
      } else {
        for (i = 0; i < d; i++) els.push(sv("rect", { x: 210, y: 345 - (i + 1) * 310 / d, width: 180, height: 310 / d, class: "pz" }, svg));
        sv("path", { d: "M206 22 V338 Q206 354 222 354 H378 Q394 354 394 338 V22", fill: "none", class: "unit-box" }, svg);
      }
      els.forEach(function (e, k) {
        e.classList.add("tap"); if (on[k]) e.classList.add("on");
        e.addEventListener("click", function () {
          if (shape === "got") { var c = count(), v = c === k + 1 ? k : k + 1; on = []; for (var j = 0; j < v; j++) on[j] = 1; }
          else on[k] = on[k] ? 0 : 1;
          msg(); paint();
        });
      });
      if (shape === "got") { els.forEach(function (e, k) { e.classList.toggle("on", k < n); }); }
      gq.innerHTML = goal ? "🎯 " + T("Repte: representa ", "Reto: representa ", "Challenge: show ") + "<b>«" + read(goal[0], goal[1]) + "»</b>" : "";
      bc.disabled = !goal;
      out.innerHTML = goal ? '<span class="fr xl two"><i>?</i><i>?</i></span>' : '<div class="fig-lbls">' + fr(n, d, "xl two") + '<div class="ll"><span class="cA">' + T("numerador", "numerador", "numerator") + "</span><span>" + T("denominador", "denominador", "denominator") + "</span></div></div>" + '<span class="say">' + (n ? "«" + read(n, d) + "»" : "0") + "</span>";
      txt.innerHTML = goal ? T("Tria les parts iguals i toca la figura per a pintar-les.", "Elige las partes iguales y toca la figura para pintarlas.", "Choose the equal parts and tap the shape to colour them.")
        : T("Hem partit la unitat en <b>" + d + " parts iguals</b> i n'hem agafat <b>" + n + "</b>.", "Hemos partido la unidad en <b>" + d + " partes iguales</b> y hemos cogido <b>" + n + "</b>.", "We split the whole into <b>" + d + " equal parts</b> and took <b>" + n + "</b>.") + (n === d ? " " + T("Les tenim totes: és la <b>unitat</b> sencera!", "Las tenemos todas: ¡es la <b>unidad</b> entera!", "We have them all: that's the <b>whole</b>!") : "");
    }
    paint(); onLang(function () { msg(); paint(); });
  };

  W["fr-names"] = function (w) {
    var grid = h("div", { class: "names" }, w);
    function paint() {
      clear(grid);
      for (var d = 2; d <= 12; d++) {
        var c = h("div", { class: "nm" }, grid), s = sv("svg", { viewBox: "0 0 60 60", "aria-hidden": "true" }, c);
        pie(s, 30, 30, 27, d, 1);
        h("div", {}, c, fr(1, d) + " " + read(1, d)); h("small", {}, c, DENS[lang][d][1]);
      }
    }
    paint(); onLang(paint);
  };

  W["fr-read"] = function (w) {
    quiz(w, function () {
      var d = rint(2, 12), n = rint(1, Math.min(11, d + 2)), toName = Math.random() < .5, list = [[n, d]], cand = [[n, d < 12 ? d + 1 : d - 1], [n + 1, d], [n, d > 2 ? d - 1 : 12], [n + 1, d > 3 ? d - 2 : d + 2]];
      if (n >= 2 && n !== d) cand.unshift([d, n]);
      cand.forEach(function (c) { if (list.length < 4 && !list.some(function (f) { return f[0] === c[0] && f[1] === c[1]; })) list.push(c); });
      var o = shuffle(list.map(function (f, i) { return { ok: i === 0, h: function () { return toName ? read(f[0], f[1]) : fr(f[0], f[1]); } }; }));
      return {
        q: function () { return toName ? T("Com es llig ", "¿Cómo se lee ", "How do you read ") + fr(n, d) + "?" : T("Quina fracció és ", "¿Qué fracción es ", "Which fraction is ") + "<b>«" + read(n, d) + "»</b>?"; },
        opts: o,
        ex: function () { return fr(n, d) + " " + T("es llig", "se lee", "is read") + " <b>«" + read(n, d) + "»</b>. " + T("Primer diem el numerador i després el nom del denominador.", "Primero decimos el numerador y después el nombre del denominador.", "First say the numerator, then the name of the denominator."); }
      };
    });
  };

  var REAL = [
    function () { var d = 12, n = rint(1, 11); return { n: n, d: d, a: "🍳", b: "🥚", t: ["D'una caixa de <b>12 ous</b> n'hem gastat <b>" + n + "</b>. Quina fracció de la caixa hem gastat?", "De una caja de <b>12 huevos</b> hemos gastado <b>" + n + "</b>. ¿Qué fracción de la caja hemos gastado?", "From a box of <b>12 eggs</b> we have used <b>" + n + "</b>. What fraction of the box have we used?"] }; },
    function () { var d = 7, n = rint(2, 6); return { n: n, d: d, a: "🌧️", b: "☀️", t: ["Aquesta <b>setmana</b> ha plogut <b>" + n + " dies</b>. Quina fracció de la setmana ha plogut?", "Esta <b>semana</b> ha llovido <b>" + n + " días</b>. ¿Qué fracción de la semana ha llovido?", "It has rained on <b>" + n + " days</b> this <b>week</b>. What fraction of the week has it rained?"] }; },
    function () { var a = rint(2, 5), b; do { b = rint(2, 6); } while (a === b); return { n: a, d: a + b, a: "🍏", b: "🍎", t: ["En una bossa hi ha <b>" + a + " pomes verdes</b> i <b>" + b + " de roges</b>. Quina fracció de les pomes són verdes?", "En una bolsa hay <b>" + a + " manzanas verdes</b> y <b>" + b + " rojas</b>. ¿Qué fracción de las manzanas son verdes?", "A bag has <b>" + a + " green apples</b> and <b>" + b + " red ones</b>. What fraction of the apples are green?"] }; },
    function () { var d = rint(8, 11), n = rint(2, d - 2); if (2 * n === d) n++; return { n: n, d: d, a: "🚗", b: "🅿️", t: ["En un aparcament de <b>" + d + " places</b> n'hi ha <b>" + n + " d'ocupades</b>. Quina fracció de les places està ocupada?", "En un aparcamiento de <b>" + d + " plazas</b> hay <b>" + n + " ocupadas</b>. ¿Qué fracción de las plazas está ocupada?", "In a car park with <b>" + d + " spaces</b>, <b>" + n + " are taken</b>. What fraction of the spaces is taken?"] }; },
    function () { var a = rint(2, 5), b; do { b = rint(2, 5); } while (a === b); return { n: a, d: a + b, a: "🏀", b: "⚽", t: ["Al gimnàs de l'escola hi ha <b>" + a + " pilotes de bàsquet</b> i <b>" + b + " de futbol</b>. Quina fracció són de bàsquet?", "En el gimnasio de la escuela hay <b>" + a + " balones de baloncesto</b> y <b>" + b + " de fútbol</b>. ¿Qué fracción son de baloncesto?", "The school gym has <b>" + a + " basketballs</b> and <b>" + b + " footballs</b>. What fraction are basketballs?"] }; }
  ];
  W["fr-real"] = function (w) {
    var bag = [];
    quiz(w, function () {
      if (!bag.length) bag = shuffle(REAL.slice());
      var P = bag.pop()(), n = P.n, d = P.d;
      return {
        q: function () { return T(P.t[0], P.t[1], P.t[2]); },
        opts: frOpts([[n, d], [n, d - n], [d - n, d], [d, n], [n + 1, d]]),
        draw: function (box) { h("div", { class: "emo", "aria-hidden": "true" }, box, new Array(n + 1).join(P.a + " ") + new Array(d - n + 1).join(P.b + " ")); },
        ex: function () { return T("En total n'hi ha <b>" + d + "</b> (denominador) i en comptem <b>" + n + "</b> (numerador): ", "En total hay <b>" + d + "</b> (denominador) y contamos <b>" + n + "</b> (numerador): ", "There are <b>" + d + "</b> in total (denominator) and we count <b>" + n + "</b> (numerator): ") + fr(n, d) + ", «" + read(n, d) + "»."; }
      };
    });
  };

  /* =====================================================
     2. COMPARACIÓ AMB LA UNITAT
     ===================================================== */
  function unitKind(n, d) { return n < d ? 0 : n === d ? 1 : 2; }
  function kindTxt(k) { return [T("menor que la unitat · pròpia", "menor que la unidad · propia", "less than one whole · proper"), T("igual a la unitat", "igual a la unidad", "equal to one whole"), T("major que la unitat · impròpia", "mayor que la unidad · impropia", "greater than one whole · improper")][k]; }
  function whyUnit(n, d) {
    var k = unitKind(n, d);
    if (k === 0) return fr(n, d) + " &lt; 1. " + T("El numerador és <b>menor</b> que el denominador: no arriba a la unitat, li falten ", "El numerador es <b>menor</b> que el denominador: no llega a la unidad, le faltan ", "The numerator is <b>smaller</b> than the denominator: it doesn't reach one whole, it needs ") + fr(d - n, d) + (lang === "en" ? " more." : ".");
    if (k === 1) return fr(n, d) + " = 1. " + T("Numerador i denominador són <b>iguals</b>: tenim totes les parts.", "Numerador y denominador son <b>iguales</b>: tenemos todas las partes.", "Numerator and denominator are <b>equal</b>: we have all the parts.");
    return fr(n, d) + " &gt; 1. " + T("El numerador és <b>major</b> que el denominador: passa de la unitat en ", "El numerador es <b>mayor</b> que el denominador: pasa de la unidad en ", "The numerator is <b>bigger</b> than the denominator: it goes past one whole by ") + fr(n - d, d) + ".";
  }
  W["un-lab"] = function (w) {
    var top = h("div", { class: "tools top" }, w), shape = "pie", n = 5, d = 4;
    segctl(top, [["pie", "🍕 " + L3("Pizzes", "Pizzas", "Pizzas")], ["bar", "🍫 " + L3("Barres", "Barras", "Bars")]], "pie", function (s) { shape = s; paint(); });
    var pN = stepper(top, function () { return T("Numerador", "Numerador", "Numerator"); }, function () { return n; }, function (v) { n = Math.max(1, Math.min(3 * d, v)); paint(); });
    var pD = stepper(top, function () { return T("Denominador", "Denominador", "Denominator"); }, function () { return d; }, function (v) { d = Math.max(2, Math.min(10, v)); n = Math.min(n, 3 * d); paint(); });
    var lay = layout(w), svg = sv("svg", { class: "board", viewBox: "0 0 640 330" }, lay.wrap);
    var out = h("div", { class: "readout" }, lay.side), txt = h("div", { class: "step-text" }, lay.side);
    var tools = h("div", { class: "tools" }, w);
    btn(tools, "🎲 " + L3("Una altra fracció", "Otra fracción", "Another fraction"), "ghost", function () { d = rint(2, 10); var k = rint(0, 2); n = k === 0 ? rint(1, d - 1) : k === 1 ? d : rint(d + 1, 3 * d); paint(); });
    function paint() {
      pN(); pD(); clear(svg);
      for (var u = 0; u < 3; u++) {
        var m = Math.max(0, Math.min(d, n - u * d)), need = u === 0 || m > 0;
        if (shape === "pie") { if (need) pie(svg, 120 + u * 200, 112, 88, d, m); else sv("circle", { cx: 120 + u * 200, cy: 112, r: 88, class: "pz ghost" }, svg); }
        else { if (need) { bar(svg, 32 + u * 194, 70, 186, 80, d, m); sv("rect", { x: 32 + u * 194, y: 70, width: 186, height: 80, rx: 4, class: "unit-box" }, svg); } else sv("rect", { x: 32 + u * 194, y: 70, width: 186, height: 80, rx: 4, class: "pz ghost" }, svg); }
      }
      var X = function (v) { return 40 + v * 186; }, y = 262;
      sv("path", { d: "M" + X(0) + " " + y + " H" + (X(3) + 16), class: "nl" }, svg);
      for (var i = 0; i <= 3 * d; i++) { var big = i % d === 0; sv("path", { d: "M" + X(i / d).toFixed(1) + " " + (y - (big ? 14 : 8)) + " V" + (y + (big ? 14 : 8)), class: "nl-t" + (big ? " big" : "") }, svg); if (big) sv("text", { x: X(i / d), y: y + 42, "text-anchor": "middle", class: "lab big" }, svg, String(i / d)); }
      sv("path", { d: "M" + X(0) + " " + y + " H" + X(n / d).toFixed(1), class: "nl-hop" }, svg);
      sv("circle", { cx: X(n / d).toFixed(1), cy: y, r: 11, class: "nl-dot" }, svg);
      var k = unitKind(n, d), q = Math.floor(n / d), r = n % d;
      out.innerHTML = '<div class="fig-lbls">' + fr(n, d, "xl two") + '<span class="fr lg" style="display:inline">' + ["&lt;", "=", "&gt;"][k] + " 1</span></div>" + '<span class="badge ' + (k === 1 ? "alt" : "") + '">' + kindTxt(k) + "</span>";
      txt.innerHTML = whyUnit(n, d) + (k === 2 ? "<br>" + T("Són ", "Son ", "That's ") + "<b>" + q + "</b> " + (q === 1 ? T("unitat sencera", "unidad entera", "whole") : T("unitats senceres", "unidades enteras", "wholes")) + (r ? " " + T("i", "y", "and") + " " + fr(r, d) : "") + "." : "");
    }
    paint(); onLang(paint);
  };

  W["un-game"] = function (w) {
    quiz(w, function () {
      var d = rint(2, 12), k = rint(0, 2), n = k === 0 ? rint(1, d - 1) : k === 1 ? d : rint(d + 1, Math.min(2 * d, d + 5));
      return {
        q: function () { return T("Com és la fracció ", "¿Cómo es la fracción ", "What kind of fraction is ") + fr(n, d) + "?"; },
        opts: [0, 1, 2].map(function (j) { return { ok: j === k, h: function () { return ["&lt; 1", "= 1", "&gt; 1"][j] + " · " + [T("Pròpia", "Propia", "Proper"), T("Igual a la unitat", "Igual a la unidad", "Equal to one whole"), T("Impròpia", "Impropia", "Improper")][j]; } }; }),
        draw: function (box, done) { if (!done) return; var s = sv("svg", { viewBox: "0 0 700 100" }, box), units = Math.ceil(n / d); strip(s, 30, 20, 640 / Math.max(units, 1.4), 60, n, d); },
        ex: function () { return whyUnit(n, d); }
      };
    });
  };

  var ENOUGH = [
    { e: "🥛", t: function (F) { return ["Tens <b>1 litre</b> de llet i la recepta de les postres en necessita " + F + " de litre.", "Tienes <b>1 litro</b> de leche y la receta del postre necesita " + F + " de litro.", "You have <b>1 litre</b> of milk and the dessert recipe needs " + F + " of a litre."]; } },
    { e: "🎀", t: function (F) { return ["Tens <b>1 metre</b> de cinta i per a embolicar el regal en necessites " + F + " de metre.", "Tienes <b>1 metro</b> de cinta y para envolver el regalo necesitas " + F + " de metro.", "You have <b>1 metre</b> of ribbon and you need " + F + " of a metre to wrap the present."]; } },
    { e: "🎨", t: function (F) { return ["Tens <b>1 pot</b> de pintura i per a pintar el mural en calen " + F + " de pot.", "Tienes <b>1 bote</b> de pintura y para pintar el mural hacen falta " + F + " de bote.", "You have <b>1 tin</b> of paint and the mural needs " + F + " of a tin."]; } },
    { e: "🍕", t: function (F) { return ["Heu comprat <b>1 pizza</b> i, entre tots, en voleu menjar " + F + " de pizza.", "Habéis comprado <b>1 pizza</b> y, entre todos, queréis comer " + F + " de pizza.", "You've bought <b>1 pizza</b> and together you want to eat " + F + " of a pizza."]; } }
  ];
  W["un-enough"] = function (w) {
    quiz(w, function () {
      var C = pick(ENOUGH), d = rint(3, 8), k = rint(0, 2), n = k === 0 ? rint(2, d - 1) : k === 1 ? d : rint(d + 1, d + 3);
      return {
        q: function () { var t = C.t(fr(n, d)); return C.e + " " + T(t[0], t[1], t[2]) + " " + T("En tens prou?", "¿Tienes bastante?", "Is it enough?"); },
        opts: [0, 1, 2].map(function (j) { return { ok: j === k, h: function () { return ["👍 " + T("Sí, i en sobra", "Sí, y sobra", "Yes, with some left"), "👌 " + T("Sí, just", "Sí, justo", "Yes, exactly"), "👎 " + T("No, en falta", "No, falta", "No, not enough")][j]; } }; }),
        draw: function (box, done) { if (!done) return; var s = sv("svg", { viewBox: "0 0 700 100" }, box); strip(s, 30, 20, 330, 60, n, d); },
        ex: function () { return whyUnit(n, d) + (k === 0 ? " " + T("N'hi ha prou!", "¡Hay bastante!", "It's enough!") : k === 2 ? " " + T("En falta!", "¡Falta!", "Not enough!") : ""); }
      };
    });
  };

  /* =====================================================
     3. COMPARACIÓ DE FRACCIONS
     ===================================================== */
  function randPair(mode) {
    var a, b, c, d;
    if (mode === "den") { b = d = rint(3, 12); a = rint(1, b); do { c = rint(1, b); } while (c === a); }
    else if (mode === "num") { a = c = rint(1, 7); b = rint(Math.max(2, a), 12); do { d = rint(Math.max(2, a), 12); } while (d === b); }
    else {
      if (Math.random() < .25) return shuffle([[1, 2, 2, 4], [1, 2, 3, 6], [2, 3, 4, 6], [1, 3, 2, 6], [3, 4, 6, 8], [1, 2, 4, 8], [2, 5, 4, 10], [1, 4, 2, 8]])[0];
      do { b = rint(2, 10); d = rint(2, 10); a = rint(1, b - 1); c = rint(1, d - 1); } while (b === d || a === c || Math.abs(a / b - c / d) < .06);
    }
    return [a, b, c, d];
  }
  W["cmp-lab"] = function (w) {
    var A = [3, 8, 5, 8], hide = false;
    var top = h("div", { class: "tools top" }, w);
    btn(top, "🎲 " + L3("Mateix denominador", "Mismo denominador", "Same denominator"), "small", function () { set(randPair("den")); });
    btn(top, "🎲 " + L3("Mateix numerador", "Mismo numerador", "Same numerator"), "small", function () { set(randPair("num")); });
    btn(top, "🎲 " + L3("Tot diferent", "Todo diferente", "All different"), "small", function () { set(randPair("mix")); });
    var bh = btn(top, "🙈 " + L3("Endevina el signe", "Adivina el signo", "Guess the sign"), "small ghost", function () { hide = !hide; paint(); });
    var row = h("div", { class: "two-ctl" }, w), c1 = h("div", { class: "ctlrow cA" }, row), c2 = h("div", { class: "ctlrow cB" }, row), st = [];
    function set(v) { A = v; paint(); }
    function mk(par, i) {
      st.push(stepper(par, function () { return T("Numerador", "Numerador", "Numerator"); }, function () { return A[i]; }, function (v) { A[i] = Math.max(1, Math.min(2 * A[i + 1], v)); paint(); }));
      st.push(stepper(par, function () { return T("Denominador", "Denominador", "Denominator"); }, function () { return A[i + 1]; }, function (v) { A[i + 1] = Math.max(2, Math.min(12, v)); A[i] = Math.min(A[i], 2 * A[i + 1]); paint(); }));
    }
    mk(c1, 0); mk(c2, 2);
    var line = h("button", { type: "button", class: "cmpline", style: "width:100%;border:0;background:none;color:inherit;cursor:pointer" }, w);
    line.addEventListener("click", function () { if (hide) { hide = false; paint(); } });
    var svg = sv("svg", { class: "board", viewBox: "0 0 700 210" }, w), txt = h("div", { class: "step-text" }, w);
    function paint() {
      st.forEach(function (f) { f(); });
      var s = cmp(A[0], A[1], A[2], A[3]);
      bh.classList.toggle("on", hide);
      line.innerHTML = '<span class="cA">' + fr(A[0], A[1], "xl") + '</span><span class="sg pop">' + (hide ? "?" : s.replace("<", "&lt;").replace(">", "&gt;")) + '</span><span class="cB">' + fr(A[2], A[3], "xl") + "</span>";
      if (hide) { clear(svg); svg.setAttribute("viewBox", "0 0 700 210"); sv("text", { x: 350, y: 128, "text-anchor": "middle", "font-size": 70 }, svg, "🙈"); }
      else twoBars(svg, A[0], A[1], A[2], A[3]);
      txt.innerHTML = hide ? T("Quin signe hi va: &lt;, = o &gt;? Pensa-ho i toca l'interrogant per a descobrir-ho.", "¿Qué signo va: &lt;, = o &gt;? Piénsalo y toca el interrogante para descubrirlo.", "Which sign goes here: &lt;, = or &gt;? Think, then tap the question mark to find out.") : whyCmp(A[0], A[1], A[2], A[3]);
    }
    paint(); onLang(paint);
  };

  W["cmp-game"] = function (w) {
    var mode = "den", nx;
    segctl(h("div", { class: "tools top" }, w), [["den", L3("Mateix denominador", "Mismo denominador", "Same denominator")], ["num", L3("Mateix numerador", "Mismo numerador", "Same numerator")], ["mix", L3("Amb el dibuix", "Con el dibujo", "With the drawing")]], mode, function (m) { mode = m; nx(); });
    nx = quiz(w, function () {
      var p = randPair(mode), s = cmp(p[0], p[1], p[2], p[3]), m = mode;
      return {
        cls: "sgn",
        q: function () { return T("Quin signe hi va?", "¿Qué signo va?", "Which sign goes here?"); },
        opts: ["<", "=", ">"].map(function (x) { return { ok: x === s, h: function () { return x.replace("<", "&lt;").replace(">", "&gt;"); } }; }),
        draw: function (box, done) {
          h("div", { class: "versus" }, box, '<span class="cA">' + fr(p[0], p[1], "xl") + '</span><span class="sg">' + (done ? s.replace("<", "&lt;").replace(">", "&gt;") : "?") + '</span><span class="cB">' + fr(p[2], p[3], "xl") + "</span>");
          if (done || m === "mix") twoBars(sv("svg", {}, box), p[0], p[1], p[2], p[3]);
        },
        ex: function () { return whyCmp(p[0], p[1], p[2], p[3]); }
      };
    });
  };

  W["cmp-make"] = function (w) {
    var mode = "den", n, d, big, done, ok = 0;
    segctl(h("div", { class: "tools top" }, w), [["den", L3("Et done el denominador", "Te doy el denominador", "Denominator given")], ["num", L3("Et done el numerador", "Te doy el numerador", "Numerator given")]], mode, function (m) { mode = m; next(); });
    var q = h("div", { class: "game-q big-q" }, w), line = h("div", { class: "cmpline" }, w), svg = sv("svg", { class: "board", viewBox: "0 0 700 210" }, w);
    var fb = h("div", { class: "feedback", "aria-live": "polite" }, w), tools = h("div", { class: "tools" }, w), inp;
    btn(tools, "✔ " + L3("Comprova", "Comprueba", "Check"), "", check);
    btn(tools, "▶ " + L3("Una altra", "Otra", "Next one"), "ghost", next);
    var sc = h("span", { class: "stars" }, tools);
    function next() {
      if (mode === "den") { d = rint(4, 12); n = rint(2, d - 1); } else { n = rint(1, 6); d = rint(Math.max(3, n + 1), 11); }
      big = Math.random() < .5; done = null; fb.className = "feedback"; fb.innerHTML = ""; clear(svg); svg.style.display = "none"; line.innerHTML = ""; paint();
    }
    function paint() {
      var v = inp && line.firstChild ? inp.value : "";
      q.innerHTML = (big ? T("Escriu una fracció <b>major</b> que ", "Escribe una fracción <b>mayor</b> que ", "Write a fraction <b>greater</b> than ") : T("Escriu una fracció <b>menor</b> que ", "Escribe una fracción <b>menor</b> que ", "Write a fraction <b>less</b> than ")) + fr(n, d) + (mode === "den" ? T(" amb denominador <b>", " con denominador <b>", " with denominator <b>") + d : T(" amb numerador <b>", " con numerador <b>", " with numerator <b>") + n) + "</b>.";
      line.innerHTML = '<span class="cA">' + fr(n, d, "xl") + '</span><span class="sg">' + (big ? "&lt;" : "&gt;") + '</span><span class="cB"><span class="fr xl">' + (mode === "den" ? "<i><input></i><i>" + d + "</i>" : "<i>" + n + "</i><i><input></i>") + "</span></span>";
      inp = line.querySelector("input"); inp.type = "text"; inp.inputMode = "numeric"; inp.maxLength = 3; inp.autocomplete = "off"; inp.value = v;
      inp.setAttribute("aria-label", mode === "den" ? T("numerador", "numerador", "numerator") : T("denominador", "denominador", "denominator"));
      inp.addEventListener("keydown", function (ev) { if (ev.key === "Enter") check(); });
    }
    function check() {
      var v = num(inp.value); svg.style.display = "none";
      if (isNaN(v)) { feedback(fb, false, "✍️ " + T("Escriu un nombre al quadre.", "Escribe un número en el cuadro.", "Type a number in the box.")); return; }
      if (mode === "num" && v === 0) { feedback(fb, false, "🤔 " + T("El denominador no pot ser 0: no podem fer 0 parts!", "El denominador no puede ser 0: ¡no podemos hacer 0 partes!", "The denominator can't be 0: we can't make 0 parts!")); return; }
      var a = mode === "den" ? v : n, b = mode === "den" ? d : v, good = cmp(a, b, n, d) === (big ? ">" : "<");
      if (a / b <= 5 && b <= 40) { svg.style.display = ""; twoBars(svg, n, d, a, b); } else svg.style.display = "none";
      var o = [], i;
      if (mode === "den") { for (i = big ? n + 1 : 1; big ? o.length < 4 : i < n; i++) if (i !== v) o.push(fr(i, d)); }
      else { for (i = big ? 1 : d + 1; big ? i < d : o.length < 4; i++) if (i !== v) o.push(fr(n, i)); }
      o = o.slice(0, 4);
      if (good) {
        feedback(fb, true, "🎉 " + whyCmp(n, d, a, b) + (o.length ? " " + T("També valdrien: ", "También valdrían: ", "These would work too: ") + o.join(", ") + "…".slice(0, big === (mode === "den") ? 1 : 0) : ""));
        if (!done) { done = true; ok++; sc.textContent = "⭐ " + ok; party(); }
      } else feedback(fb, false, "🤔 " + whyCmp(n, d, a, b) + " " + T("Prova-ho amb un altre nombre.", "Prueba con otro número.", "Try another number."));
    }
    next(); sc.textContent = "⭐ 0"; onLang(function () { paint(); fb.className = "feedback"; fb.innerHTML = ""; });
  };

  W["cmp-race"] = function (w) {
    var mode = "den", R, done, ok = 0, ANIM = ["🐢", "🐇", "🦊", "🐸", "🐿️", "🦔"];
    segctl(h("div", { class: "tools top" }, w), [["den", L3("Mateix denominador", "Mismo denominador", "Same denominator")], ["num", L3("Mateix numerador", "Mismo numerador", "Same numerator")]], mode, function (m) { mode = m; next(); });
    var q = h("div", { class: "game-q" }, w), rc = h("div", { class: "racers" }, w), pod = h("div", { class: "podium" }, w), svg = sv("svg", { class: "board", viewBox: "0 0 700 250" }, w);
    var fb = h("div", { class: "feedback", "aria-live": "polite" }, w), tools = h("div", { class: "tools" }, w);
    btn(tools, "▶ " + L3("Una altra cursa", "Otra carrera", "Another race"), "ghost", next);
    var sc = h("span", { class: "stars" }, tools);
    function next() {
      var k = [], f = mode === "den" ? rint(6, 12) : rint(1, 4);
      if (mode === "den") for (var i = 1; i < f; i++) k.push(i); else for (i = Math.max(2, f + 1); i <= 12; i++) k.push(i);
      k = shuffle(k).slice(0, 4); var an = shuffle(ANIM.slice());
      R = k.map(function (v, i) { return { a: an[i], n: mode === "den" ? v : f, d: mode === "den" ? f : v }; }); done = [];
      fb.className = "feedback"; fb.innerHTML = ""; paint();
    }
    function sorted() { return R.slice().sort(function (x, y) { return x.n / x.d - y.n / y.d; }); }
    function paint() {
      q.innerHTML = T("Cada animal ha recorregut aquesta fracció de la pista. Toca'ls <b>de menor a major</b>: primer, el que ha recorregut menys.", "Cada animal ha recorrido esta fracción de la pista. Tócalos <b>de menor a mayor</b>: primero, el que ha recorrido menos.", "Each animal has run this fraction of the track. Tap them <b>from least to greatest</b>: start with the one that has run the least.");
      clear(rc);
      R.forEach(function (r) {
        var b = h("button", { type: "button", class: "racer" + (done.indexOf(r) >= 0 ? " done" : "") }, rc, r.a + " " + fr(r.n, r.d));
        b.addEventListener("click", function () {
          if (done.indexOf(r) >= 0) return;
          if (sorted()[done.length] === r) { done.push(r); if (done.length === R.length) { ok++; sc.textContent = "⭐ " + ok; party(); } fb.className = "feedback"; fb.innerHTML = ""; paint(); }
          else { b.classList.remove("shake"); void b.offsetWidth; b.classList.add("shake"); feedback(fb, false, "🤔 " + (mode === "den" ? T("Els trossos són iguals: qui en té menys?", "Los trozos son iguales: ¿quién tiene menos?", "The pieces are equal: who has fewer?") : T("Tots tenen els mateixos trossos: qui els té més menuts?", "Todos tienen los mismos trozos: ¿quién los tiene más pequeños?", "They all have the same number of pieces: whose are the smallest?"))); }
        });
      });
      clear(pod);
      R.forEach(function (_, i) { if (i) h("span", {}, pod, "&lt;"); h("div", { class: "slot" + (done[i] ? " full" : "") }, pod, done[i] ? done[i].a + " " + fr(done[i].n, done[i].d) : ""); });
      clear(svg);
      R.forEach(function (r, i) {
        var y = 40 + i * 56, full = done.length === R.length, x = 50 + (full ? 580 * r.n / r.d : 0);
        sv("path", { d: "M50 " + y + " H630", class: "nl-t" }, svg);
        if (full) { for (var j = 0; j <= r.d; j++) sv("path", { d: "M" + (50 + 580 * j / r.d).toFixed(1) + " " + (y - 7) + " V" + (y + 7), class: "nl-t" }, svg); sv("path", { d: "M50 " + y + " H" + x.toFixed(1), class: "nl-hop" }, svg); }
        sv("text", { x: x.toFixed(1), y: y + 4, "font-size": 38, "text-anchor": "middle" }, svg, r.a);
      });
      sv("text", { x: 662, y: 134, "font-size": 40, "text-anchor": "middle" }, svg, "🏁");
      if (done.length === R.length) feedback(fb, true, "🎉 " + (mode === "den" ? T("Amb el mateix denominador, és major la de numerador més gran.", "Con el mismo denominador, es mayor la de numerador más grande.", "With the same denominator, the bigger the numerator, the greater the fraction.") : T("Amb el mateix numerador, és major la de denominador més menut.", "Con el mismo numerador, es mayor la de denominador más pequeño.", "With the same numerator, the smaller the denominator, the greater the fraction.")));
    }
    next(); sc.textContent = "⭐ 0"; onLang(paint);
  };

  /* problemes de comparar: m = +1 pregunta pel major, −1 pel menor */
  var CPROB = [
    { e: "🍕", m: 1, A: ["La Laia", "Laia", "Laia"], B: ["El Pau", "Pau", "Pau"], t: function (x, y) { return ["Dues pizzes iguals: la Laia se n'ha menjat " + x + " i el Pau, " + y + ". Qui ha menjat <b>més</b> pizza?", "Dos pizzas iguales: Laia se ha comido " + x + " y Pau, " + y + ". ¿Quién ha comido <b>más</b> pizza?", "Two equal pizzas: Laia ate " + x + " and Pau ate " + y + ". Who ate <b>more</b> pizza?"]; } },
    { e: "🚴", m: -1, A: ["L'Anna", "Anna", "Anna"], B: ["El Marc", "Marc", "Marc"], t: function (x, y) { return ["En una ruta amb bici, l'Anna ha recorregut " + x + " del camí i el Marc, " + y + ". A qui li falta <b>més</b> camí?", "En una ruta en bici, Anna ha recorrido " + x + " del camino y Marc, " + y + ". ¿A quién le falta <b>más</b> camino?", "On a bike route, Anna has done " + x + " of the way and Marc " + y + ". Who has <b>more</b> left to go?"]; } },
    { e: "🔋", m: 1, A: ["La tauleta", "La tableta", "The tablet"], B: ["El mòbil", "El móvil", "The phone"], t: function (x, y) { return ["La bateria de la tauleta està a " + x + " de la càrrega i la del mòbil, a " + y + ". Quina bateria està <b>més</b> plena?", "La batería de la tableta está a " + x + " de la carga y la del móvil, a " + y + ". ¿Qué batería está <b>más</b> llena?", "The tablet's battery is at " + x + " of its charge and the phone's at " + y + ". Which battery is <b>fuller</b>?"]; } },
    { e: "💧", m: -1, A: ["La blava", "La azul", "The blue one"], B: ["La groga", "La amarilla", "The yellow one"], t: function (x, y) { return ["Dues botelles iguals: la blava està plena fins a " + x + " i la groga, fins a " + y + ". Quina té <b>menys</b> aigua?", "Dos botellas iguales: la azul está llena hasta " + x + " y la amarilla, hasta " + y + ". ¿Cuál tiene <b>menos</b> agua?", "Two equal bottles: the blue one is filled to " + x + " and the yellow one to " + y + ". Which has <b>less</b> water?"]; } },
    { e: "📚", m: 1, A: ["La Marta", "Marta", "Marta"], B: ["El Biel", "Biel", "Biel"], t: function (x, y) { return ["La Marta i el Biel lligen el mateix llibre. Ella n'ha llegit " + x + " i ell, " + y + ". Qui ha llegit <b>més</b>?", "Marta y Biel leen el mismo libro. Ella ha leído " + x + " y él, " + y + ". ¿Quién ha leído <b>más</b>?", "Marta and Biel are reading the same book. She has read " + x + " and he has read " + y + ". Who has read <b>more</b>?"]; } }
  ];
  W["cmp-prob"] = function (w) {
    var bag = [];
    quiz(w, function () {
      if (!bag.length) bag = shuffle(CPROB.slice());
      var C = bag.pop(), p; do { p = randPair(Math.random() < .5 ? "den" : "num"); } while (p[0] >= p[1] || p[2] >= p[3]);
      var aBig = cmp(p[0], p[1], p[2], p[3]) === ">", aWin = C.m > 0 ? aBig : !aBig;
      return {
        q: function () { var t = C.t(fr(p[0], p[1]), fr(p[2], p[3])); return C.e + " " + T(t[0], t[1], t[2]); },
        opts: [{ ok: aWin, h: function () { return T(C.A[0], C.A[1], C.A[2]); } }, { ok: !aWin, h: function () { return T(C.B[0], C.B[1], C.B[2]); } }],
        draw: function (box, done) { if (done) twoBars(sv("svg", {}, box), p[0], p[1], p[2], p[3]); },
        ex: function () { var X = aWin ? C.A : C.B; return "<b>" + T(X[0], X[1], X[2]) + "</b>. " + whyCmp(p[0], p[1], p[2], p[3]); }
      };
    });
  };

  /* =====================================================
     4. FRACCIÓ D'UN NOMBRE
     ===================================================== */
  W["of-lab"] = function (w) {
    var n = 3, d = 4, k = 5, st = 0, em = "🍓", top = h("div", { class: "tools top" }, w);
    var pN = stepper(top, function () { return T("Numerador", "Numerador", "Numerator"); }, function () { return n; }, function (v) { n = Math.max(1, Math.min(d, v)); paint(); });
    var pD = stepper(top, function () { return T("Denominador", "Denominador", "Denominator"); }, function () { return d; }, function (v) { d = Math.max(2, Math.min(10, v)); n = Math.min(n, d); st = 0; build(); });
    var pT = stepper(top, function () { return "🧺 " + T("Total", "Total", "Total"); }, function () { return d * k; }, function (v) { k = Math.max(1, Math.min(6, k + (v > d * k ? 1 : -1))); st = 0; build(); });
    var lay = layout(w), svg = sv("svg", { class: "board", viewBox: "0 0 700 380" }, lay.wrap);
    var out = h("div", { class: "readout" }, lay.side), txt = h("div", { class: "step-text", "aria-live": "polite" }, lay.side), tools = h("div", { class: "tools" }, w), items = [], boxes = [], gB;
    var bN = btn(tools, "⏭ " + L3("Següent pas", "Siguiente paso", "Next step"), "", function () { st = Math.min(2, st + 1); if (st === 2) party(); paint(); });
    btn(tools, "↩ " + L3("Torna a començar", "Vuelve a empezar", "Start again"), "ghost", function () { st = 0; paint(); });
    btn(tools, "🎲 " + L3("Un altre", "Otro", "Another one"), "ghost", function () { d = rint(2, 8); n = rint(1, d - 1); k = rint(2, 6); em = pick(["🍓", "🍪", "⚽", "🌻", "🐟", "🍊", "🖍️"]); st = 0; build(); });
    function build() {
      clear(svg); items = []; boxes = []; gB = sv("g", {}, svg);
      var cols = Math.min(5, d), rows = Math.ceil(d / cols), bw = 680 / cols, bh = 360 / rows, i;
      for (i = 0; i < d; i++) boxes.push(sv("rect", { x: 14 + (i % cols) * bw, y: 14 + Math.floor(i / cols) * bh, width: bw - 8, height: bh - 8, rx: 18, class: "gbox" }, gB));
      var N = d * k, hc = Math.min(12, Math.max(5, Math.ceil(Math.sqrt(N * 2)))), hr = Math.ceil(N / hc);
      for (i = 0; i < N; i++) {
        var g = i % d, j = Math.floor(i / d), kc = k > 3 ? 3 : k, kr = Math.ceil(k / kc);
        var it = sv("text", { x: 0, y: 0, "font-size": 34, "text-anchor": "middle", class: "item" }, svg, em);
        it.p0 = [350 + (i % hc - (hc - 1) / 2) * 50, 200 + (Math.floor(i / hc) - (hr - 1) / 2) * 50];
        it.p1 = [10 + (g % cols) * bw + bw / 2 + (j % kc - (kc - 1) / 2) * Math.min(42, (bw - 20) / kc), 22 + Math.floor(g / cols) * bh + bh / 2 + (Math.floor(j / kc) - (kr - 1) / 2) * 46];
        it.style.transform = "translate(" + it.p0[0] + "px," + it.p0[1] + "px)"; items.push(it);
      }
      paint();
    }
    function paint() {
      pN(); pD(); pT(); var N = d * k;
      gB.style.display = st ? "" : "none";
      boxes.forEach(function (b, i) { b.setAttribute("class", "gbox" + (st === 2 && i < n ? " on" : "")); });
      items.forEach(function (it, i) { var p = st ? it.p1 : it.p0; it.style.transform = "translate(" + p[0] + "px," + p[1] + "px)"; it.style.opacity = st === 2 && i % d >= n ? .3 : 1; });
      bN.disabled = st === 2;
      out.innerHTML = '<div class="fig-lbls">' + fr(n, d, "lg two") + '<span class="fr lg" style="display:inline">' + T("de", "de", "of") + " " + N + (st === 2 ? " = " + n * k : " = ?") + "</span></div>";
      txt.innerHTML = st === 0 ? T("Tenim <b>" + N + "</b> en total i en volem ", "Tenemos <b>" + N + "</b> en total y queremos ", "We have <b>" + N + "</b> in total and want ") + fr(n, d) + ". " + T("Què fem primer?", "¿Qué hacemos primero?", "What do we do first?")
        : st === 1 ? '<span class="stp">1</span> ' + T("El <b>denominador</b> diu quantes parts iguals fem: ", "El <b>denominador</b> dice cuántas partes iguales hacemos: ", "The <b>denominator</b> tells us how many equal parts to make: ") + "<b>" + N + " " + dsign() + " " + d + " = " + k + "</b>. " + T("A cada part n'hi ha " + k + ".", "En cada parte hay " + k + ".", "There are " + k + " in each part.")
        : '<span class="stp">2</span> ' + T("El <b>numerador</b> diu quantes parts agafem: ", "El <b>numerador</b> dice cuántas partes cogemos: ", "The <b>numerator</b> tells us how many parts to take: ") + "<b>" + k + " × " + n + " = " + n * k + "</b>. " + fr(n, d) + " " + T("de", "de", "of") + " " + N + " = <b>" + n * k + "</b>.";
    }
    build(); onLang(paint);
  };

  W["of-practice"] = function (w) {
    var lvl = "1", n, d, N, ok = 0, done, q, rows = h("div");
    segctl(h("div", { class: "tools top" }, w), [["1", L3("Nombres menuts", "Números pequeños", "Small numbers")], ["2", L3("Nombres grans", "Números grandes", "Big numbers")]], lvl, function (v) { lvl = v; next(); });
    q = h("div", { class: "game-q big-q" }, w); rows = h("div", { class: "psteps" }, w);
    var R = [0, 1].map(function () { var e = h("div", { class: "pstep" }, rows), r = { el: e }; r.q = h("div", { class: "pq" }, e); var p = h("div", { class: "pa" }, e); r.inp = h("input", { type: "text", inputmode: "numeric", autocomplete: "off" }, p); r.mk = h("span", { class: "mk" }, p); r.inp.addEventListener("keydown", function (ev) { if (ev.key === "Enter") check(); }); return r; });
    var fb = h("div", { class: "feedback", "aria-live": "polite" }, w), tools = h("div", { class: "tools" }, w), hint = false;
    btn(tools, "✔ " + L3("Comprova", "Comprueba", "Check"), "", check);
    btn(tools, "💡 " + L3("Pista", "Pista", "Hint"), "ghost", function () { hint = true; paint(); });
    btn(tools, "▶ " + L3("Una altra", "Otra", "Next one"), "ghost", next);
    var sc = h("span", { class: "stars" }, tools);
    function next() {
      d = rint(3, 10); n = rint(2, d - 1); N = d * (lvl === "1" ? rint(2, 10) : rint(4, 30) * 5); done = false; hint = false;
      fb.className = "feedback"; fb.innerHTML = ""; R.forEach(function (r) { r.inp.value = ""; r.mk.textContent = ""; r.el.className = "pstep"; }); paint();
    }
    function paint() {
      q.innerHTML = T("Calcula ", "Calcula ", "Work out ") + fr(n, d) + " " + T("de", "de", "of") + " <b>" + nf(N) + "</b>";
      R[0].q.innerHTML = '<b class="pn">1</b> ' + T("Quant val una part? ", "¿Cuánto vale una parte? ", "How much is one part? ") + fr(1, d) + " " + T("de", "de", "of") + " " + nf(N) + (hint ? ' <span class="pop-op">🧮 ' + nf(N) + " " + dsign() + " " + d + "</span>" : "");
      R[1].q.innerHTML = '<b class="pn">2</b> ' + T("Quant valen " + n + " parts?", "¿Cuánto valen " + n + " partes?", "How much are " + n + " parts?") + (hint ? ' <span class="pop-op">🧮 × ' + n + "</span>" : "");
      if (done) final();
    }
    function final() { feedback(fb, true, "🎉 " + nf(N) + " " + dsign() + " " + d + " = " + nf(N / d) + "; " + nf(N / d) + " × " + n + " = <b>" + nf(N / d * n) + "</b>"); }
    function check() {
      var a = [N / d, N / d * n], all = true;
      R.forEach(function (r, i) { if (!r.inp.value.trim()) { all = false; r.mk.textContent = ""; r.el.className = "pstep"; return; } var g = num(r.inp.value) === a[i]; r.mk.textContent = g ? "✔" : "✘"; r.el.className = "pstep " + (g ? "good" : "bad"); if (!g) all = false; });
      if (all) { if (!done) { done = true; ok++; sc.textContent = "⭐ " + ok; party(); } final(); }
      else feedback(fb, false, "🤔 " + T("Primer divideix entre el denominador i després multiplica pel numerador.", "Primero divide entre el denominador y después multiplica por el numerador.", "First divide by the denominator, then multiply by the numerator."));
    }
    next(); sc.textContent = "⭐ 0"; onLang(paint);
  };

  W["of-choose"] = function (w) {
    quiz(w, function () {
      var a, b; function one() { var d = rint(2, 6), n = rint(1, d - 1), k = rint(2, 9); return { n: n, d: d, N: d * k * (k < 5 ? 2 : 1), v: 0 }; }
      do { a = one(); b = one(); a.v = a.N / a.d * a.n; b.v = b.N / b.d * b.n; } while (a.v === b.v || a.N === b.N || (a.n === b.n && a.d === b.d));
      function lab(o) { return function () { return "💶 " + fr(o.n, o.d) + " " + T("de", "de", "of") + " " + (lang === "en" ? "€" + o.N : o.N + " €"); }; }
      function ln(o) { return fr(o.n, o.d) + " " + T("de", "de", "of") + " " + o.N + " = <b>" + o.v + " €</b>"; }
      return {
        q: function () { return T("Has guanyat un premi i pots triar. Amb quin tindràs <b>més diners</b>?", "Has ganado un premio y puedes elegir. ¿Con cuál tendrás <b>más dinero</b>?", "You've won a prize and you can choose. Which gives you <b>more money</b>?"); },
        cls: "big-opt", opts: [{ ok: a.v > b.v, h: lab(a) }, { ok: b.v > a.v, h: lab(b) }],
        ex: function () { return ln(a) + " · " + ln(b); }
      };
    });
  };

  /* problemes: cada pas té pregunta, operació i resultat */
  function P3(e, t, s, f) { return { e: e, t: t, s: s, f: f }; }
  function ofOp(N, d, n) { return function () { return n === 1 ? nf(N) + " " + dsign() + " " + d : nf(N) + " " + dsign() + " " + d + " × " + n; }; }
  function sub(a, b) { return function () { return nf(a) + " − " + nf(b); }; }
  var PROBS = [
    function () { var d = pick([3, 4, 6, 8]), n = rint(2, d - 1), N = 24, x = N / d * n;
      return P3("🍽️", ["En una classe hi ha <b>" + N + " alumnes</b> i " + fr(n, d) + " es queden al menjador.", "En una clase hay <b>" + N + " alumnos</b> y " + fr(n, d) + " se quedan en el comedor.", "There are <b>" + N + " pupils</b> in a class and " + fr(n, d) + " stay for school lunch."],
        [{ t: ["Quants alumnes es queden al menjador?", "¿Cuántos alumnos se quedan en el comedor?", "How many pupils stay for lunch?"], op: ofOp(N, d, n), a: x }, { t: ["Quants se'n van a dinar a casa?", "¿Cuántos se van a comer a casa?", "How many go home for lunch?"], op: sub(N, x), a: N - x }],
        ["Es queden al menjador " + x + " alumnes i " + (N - x) + " dinen a casa.", "Se quedan en el comedor " + x + " alumnos y " + (N - x) + " comen en casa.", x + " pupils stay for lunch and " + (N - x) + " eat at home."]); },
    function () { var d = pick([3, 4, 5, 6, 8]), n = rint(2, d - 1), N = d * pick([20, 30, 40]), x = N / d * n;
      return P3("📖", ["El llibre de la Marta té <b>" + N + " pàgines</b> i ja n'ha llegit " + fr(n, d) + ".", "El libro de Marta tiene <b>" + N + " páginas</b> y ya ha leído " + fr(n, d) + ".", "Marta's book has <b>" + N + " pages</b> and she has read " + fr(n, d) + "."],
        [{ t: ["Quantes pàgines ha llegit?", "¿Cuántas páginas ha leído?", "How many pages has she read?"], op: ofOp(N, d, n), a: x }, { t: ["Quantes li'n falten?", "¿Cuántas le faltan?", "How many are left?"], op: sub(N, x), a: N - x }],
        ["Ha llegit " + x + " pàgines i li'n falten " + (N - x) + ".", "Ha leído " + x + " páginas y le faltan " + (N - x) + ".", "She has read " + x + " pages and has " + (N - x) + " left."]); },
    function () { var d = pick([4, 5, 6, 8]), N = d * pick([20, 30, 40, 50]), x = N / d;
      return P3("🚲", ["Una bicicleta val <b>" + N + " €</b>, però està rebaixada: ens descompten " + fr(1, d) + " del preu.", "Una bicicleta vale <b>" + N + " €</b>, pero está rebajada: nos descuentan " + fr(1, d) + " del precio.", "A bike costs <b>€" + N + "</b>, but it's on sale: they take " + fr(1, d) + " off the price."],
        [{ t: ["Quants euros ens descompten?", "¿Cuántos euros nos descuentan?", "How many euros do they take off?"], op: ofOp(N, d, 1), a: x }, { t: ["Quant pagarem?", "¿Cuánto pagaremos?", "How much will we pay?"], op: sub(N, x), a: N - x }],
        ["Ens descompten " + x + " € i pagarem " + (N - x) + " €.", "Nos descuentan " + x + " € y pagaremos " + (N - x) + " €.", "They take €" + x + " off and we pay €" + (N - x) + "."]); },
    function () { var d = pick([3, 4, 5, 6]), n = rint(1, d - 1), x = 60 / d * n, s = pick([20, 30, 40]);
      return P3("⏱️", ["El Marc estudia " + fr(n, d) + " d'hora i després juga a bàsquet <b>" + s + " minuts</b>. (1 hora = 60 minuts)", "Marc estudia " + fr(n, d) + " de hora y después juega a baloncesto <b>" + s + " minutos</b>. (1 hora = 60 minutos)", "Marc studies for " + fr(n, d) + " of an hour and then plays basketball for <b>" + s + " minutes</b>. (1 hour = 60 minutes)"],
        [{ t: ["Quants minuts estudia?", "¿Cuántos minutos estudia?", "How many minutes does he study?"], op: ofOp(60, d, n), a: x }, { t: ["Quants minuts passen en total?", "¿Cuántos minutos pasan en total?", "How many minutes is that in total?"], op: function () { return x + " + " + s; }, a: x + s }],
        ["Estudia " + x + " minuts i en total passen " + (x + s) + " minuts.", "Estudia " + x + " minutos y en total pasan " + (x + s) + " minutos.", "He studies for " + x + " minutes; " + (x + s) + " minutes in total."]); },
    function () { var d = pick([5, 6, 7, 8]), a = rint(2, 3), b = d - a - 1, N = d * pick([10, 12, 20]), k = N / d;
      return P3("🍊", ["En un hort hi ha <b>" + N + " arbres</b>: " + fr(a, d) + " són tarongers, " + fr(b, d) + " són llimeres i la resta, oliveres.", "En un huerto hay <b>" + N + " árboles</b>: " + fr(a, d) + " son naranjos, " + fr(b, d) + " son limoneros y el resto, olivos.", "An orchard has <b>" + N + " trees</b>: " + fr(a, d) + " are orange trees, " + fr(b, d) + " are lemon trees and the rest are olive trees."],
        [{ t: ["Quants tarongers hi ha?", "¿Cuántos naranjos hay?", "How many orange trees are there?"], op: ofOp(N, d, a), a: k * a }, { t: ["Quantes llimeres hi ha?", "¿Cuántos limoneros hay?", "How many lemon trees are there?"], op: ofOp(N, d, b), a: k * b }, { t: ["Quantes oliveres hi ha?", "¿Cuántos olivos hay?", "How many olive trees are there?"], op: function () { return N + " − " + k * a + " − " + k * b; }, a: k }],
        ["Hi ha " + k * a + " tarongers, " + k * b + " llimeres i " + k + " oliveres.", "Hay " + k * a + " naranjos, " + k * b + " limoneros y " + k + " olivos.", "There are " + k * a + " orange trees, " + k * b + " lemon trees and " + k + " olive trees."]); },
    function () { var d = pick([4, 5, 8, 10]), n = rint(2, d - 1), N = d * 100, x = N / d * n, g = 10;
      return P3("🚿", ["El dipòsit d'aigua de l'escola té <b>" + nf(N) + " litres</b> quan està ple. Ara està ple fins a " + fr(n, d) + ".", "El depósito de agua de la escuela tiene <b>" + nf(N) + " litros</b> cuando está lleno. Ahora está lleno hasta " + fr(n, d) + ".", "The school's water tank holds <b>" + nf(N) + " litres</b> when full. Now it is " + fr(n, d) + " full."],
        [{ t: ["Quants litres hi ha?", "¿Cuántos litros hay?", "How many litres are there?"], op: ofOp(N, d, n), a: x }, { t: ["Quantes regadores de " + g + " litres podem omplir?", "¿Cuántas regaderas de " + g + " litros podemos llenar?", "How many " + g + "-litre watering cans can we fill?"], op: function () { return nf(x) + " " + dsign() + " " + g; }, a: x / g }],
        ["Hi ha " + nf(x) + " litres: podem omplir " + x / g + " regadores.", "Hay " + nf(x) + " litros: podemos llenar " + x / g + " regaderas.", "There are " + nf(x) + " litres: we can fill " + x / g + " watering cans."]); }
  ];
  W["of-prob"] = function (w) {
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
     Idioma, tema i muntatge
     ===================================================== */
  var ICON = {
    moon: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>',
    sun: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>'
  };
  var TITLES = { va: "Les fraccions. Comparació · 5é de Primària · FentMates", es: "Las fracciones. Comparación · 5º de Primaria · FentMates", en: "Fractions. Comparing fractions · 5th Primary · FentMates" };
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
    window.FM5F = { read: read, cmp: cmp, PROBS: PROBS };
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init); else init();
})();
