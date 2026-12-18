/* ==========================================================
   Les figures geomètriques (unitat 4) · 5é de Primària — ginys interactius
   Cada <div class="widget" data-w="nom"> es munta amb W["nom"](div).
   Unitat de dibuix: U píxels (del viewBox) = 1 cm = 1 quadret.
   ========================================================== */
(function () {
  "use strict";
  var root = document.documentElement, NS = "http://www.w3.org/2000/svg";
  var LANGS = ["va", "es", "en"], HTML_LANG = { va: "ca-ES-valencia", es: "es", en: "en" };
  var lang = root.getAttribute("data-lang") || "va";
  var U = 40, PI = Math.PI;
  var refreshers = [];
  function onLang(fn) { refreshers.push(fn); }
  function T(va, es, en) { return lang === "es" ? es : lang === "en" ? en : va; }
  function L3(va, es, en) { return '<span data-l="va">' + va + '</span><span data-l="es">' + es + '</span><span data-l="en">' + en + "</span>"; }
  function store(k, v) { try { if (v === undefined) return localStorage.getItem(k); localStorage.setItem(k, v); } catch (e) { return null; } }
  function fmt(x, d) { var s = x.toFixed(d == null ? 1 : d); return lang === "en" ? s : s.replace(".", ","); }
  function clamp(x, a, b) { return Math.max(a, Math.min(b, x)); }
  function rnd(a, b) { return a + Math.random() * (b - a); }
  function rint(a, b) { return Math.floor(rnd(a, b + 1)); }
  function pick(arr) { return arr[Math.floor(Math.random() * arr.length)]; }
  function shuffle(a) { for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; } return a; }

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
  function svgPt(svg, e) {
    var p = svg.createSVGPoint(); p.x = e.clientX; p.y = e.clientY;
    return p.matrixTransform(svg.getScreenCTM().inverse());
  }
  /* arrossegar: h.start(p,e) (false = no), h.move(p,e), h.end(p,e) */
  function draggable(svg, target, hd) {
    target.addEventListener("pointerdown", function (e) {
      if (e.button > 0) return;
      var p = svgPt(svg, e);
      if (hd.start && hd.start(p, e) === false) return;
      e.preventDefault(); e.stopPropagation();
      try { target.setPointerCapture(e.pointerId); } catch (er) {}
      function mv(ev) { if (hd.move) hd.move(svgPt(svg, ev), ev); }
      function up(ev) {
        target.removeEventListener("pointermove", mv); target.removeEventListener("pointerup", up); target.removeEventListener("pointercancel", up);
        if (hd.end) hd.end(svgPt(svg, ev), ev);
      }
      target.addEventListener("pointermove", mv); target.addEventListener("pointerup", up); target.addEventListener("pointercancel", up);
    });
  }

  /* ---------- geometria ---------- */
  function P(x, y) { return { x: x, y: y }; }
  function add(a, b) { return P(a.x + b.x, a.y + b.y); }
  function sub(a, b) { return P(a.x - b.x, a.y - b.y); }
  function mul(a, k) { return P(a.x * k, a.y * k); }
  function len(a) { return Math.hypot(a.x, a.y); }
  function dist(a, b) { return Math.hypot(a.x - b.x, a.y - b.y); }
  function unit(a) { var l = len(a) || 1; return P(a.x / l, a.y / l); }
  function cross(a, b) { return a.x * b.y - a.y * b.x; }
  function dot(a, b) { return a.x * b.x + a.y * b.y; }
  function mid(a, b) { return P((a.x + b.x) / 2, (a.y + b.y) / 2); }
  function dirv(a) { return P(Math.cos(a), Math.sin(a)); }
  function angAt(V, A, B) { var u = sub(A, V), v = sub(B, V); return Math.acos(clamp(dot(u, v) / ((len(u) * len(v)) || 1), -1, 1)) * 180 / PI; }
  function centroid(pts) { var x = 0, y = 0; pts.forEach(function (p) { x += p.x; y += p.y; }); return P(x / pts.length, y / pts.length); }
  function pxs(pts) { return pts.map(function (p) { return P(p.x * U, p.y * U); }); }
  function ptsAttr(pts) { return pts.map(function (p) { return p.x.toFixed(1) + "," + p.y.toFixed(1); }).join(" "); }
  function r1(x) { return Math.round(x * 10) / 10; }
  /* arrodoneix angles perquè sumen exactament 180 */
  function round180(a) {
    var f = a.map(Math.floor), rest = 180 - f.reduce(function (s, x) { return s + x; }, 0);
    var ord = a.map(function (x, i) { return [x - Math.floor(x), i]; }).sort(function (p, q) { return q[0] - p[0]; });
    for (var k = 0; k < rest && k < 3; k++) f[ord[k][1]]++;
    return f;
  }
  function segSeg(p1, p2, p3, p4) {
    var d = (p2.x - p1.x) * (p4.y - p3.y) - (p2.y - p1.y) * (p4.x - p3.x);
    if (Math.abs(d) < 1e-9) return [];
    var t = ((p3.x - p1.x) * (p4.y - p3.y) - (p3.y - p1.y) * (p4.x - p3.x)) / d;
    var u = ((p3.x - p1.x) * (p2.y - p1.y) - (p3.y - p1.y) * (p2.x - p1.x)) / d;
    if (t < -1e-6 || t > 1 + 1e-6 || u < -1e-6 || u > 1 + 1e-6) return [];
    return [P(p1.x + t * (p2.x - p1.x), p1.y + t * (p2.y - p1.y))];
  }
  function circCirc(c1, ra, c2, rb) {
    var dx = c2.x - c1.x, dy = c2.y - c1.y, d = Math.hypot(dx, dy);
    if (d < 1e-9 || d > ra + rb || d < Math.abs(ra - rb)) return [];
    var a = (ra * ra - rb * rb + d * d) / (2 * d), hh = Math.sqrt(Math.max(0, ra * ra - a * a));
    var mx = c1.x + a * dx / d, my = c1.y + a * dy / d;
    return [P(mx - hh * dy / d, my + hh * dx / d), P(mx + hh * dy / d, my - hh * dx / d)];
  }
  function segCirc(p1, p2, c, r) {
    var dx = p2.x - p1.x, dy = p2.y - p1.y, fx = p1.x - c.x, fy = p1.y - c.y;
    var A = dx * dx + dy * dy, B = 2 * (fx * dx + fy * dy), C = fx * fx + fy * fy - r * r, D = B * B - 4 * A * C;
    if (D < 0 || A < 1e-9) return [];
    var s = Math.sqrt(D), out = [];
    [(-B - s) / (2 * A), (-B + s) / (2 * A)].forEach(function (t) { if (t >= -1e-6 && t <= 1 + 1e-6) out.push(P(p1.x + t * dx, p1.y + t * dy)); });
    return out;
  }
  function onArc(a, p) {
    var lo = Math.min(a.a0, a.a1), hi = Math.max(a.a0, a.a1);
    if (hi - lo >= 2 * PI - 1e-6) return true;
    var th = Math.atan2(p.y - a.c.y, p.x - a.c.x);
    var d = ((th - lo) % (2 * PI) + 2 * PI) % (2 * PI);
    return d <= hi - lo + 1e-3;
  }
  function arcD(c, r, a0, a1) {
    var n = Math.max(2, Math.ceil(Math.abs(a1 - a0) / (PI / 90))), s = "";
    for (var i = 0; i <= n; i++) { var a = a0 + (a1 - a0) * i / n; s += (i ? "L" : "M") + (c.x + r * Math.cos(a)).toFixed(1) + " " + (c.y + r * Math.sin(a)).toFixed(1); }
    return s;
  }

  /* ---------- marques sobre les figures ---------- */
  function tickMarks(g, A, B, n, color) {
    var m = mid(A, B), d = unit(sub(B, A)), nn = P(-d.y, d.x), s = "";
    for (var i = 0; i < n; i++) {
      var c = add(m, mul(d, (i - (n - 1) / 2) * 7));
      s += "M" + (c.x + nn.x * 9) + " " + (c.y + nn.y * 9) + "L" + (c.x - nn.x * 9) + " " + (c.y - nn.y * 9);
    }
    return sv("path", { d: s, style: "stroke:" + (color || "var(--ink)") + ";stroke-width:3.2;stroke-linecap:round;fill:none" }, g);
  }
  function rightMark(g, V, A, B, size) {
    var s = size || 18, u = unit(sub(A, V)), v = unit(sub(B, V));
    var p1 = add(V, mul(u, s)), p2 = add(add(V, mul(u, s)), mul(v, s)), p3 = add(V, mul(v, s));
    var gg = sv("g", {}, g);
    sv("path", { d: "M" + V.x + " " + V.y + "L" + p1.x + " " + p1.y + "L" + p2.x + " " + p2.y + "L" + p3.x + " " + p3.y + "Z", style: "fill:rgba(245,158,11,.3);stroke:none" }, gg);
    sv("path", { d: "M" + p1.x + " " + p1.y + "L" + p2.x + " " + p2.y + "L" + p3.x + " " + p3.y, style: "fill:none;stroke:#f59e0b;stroke-width:3" }, gg);
    return gg;
  }
  function angleMark(g, V, A, B, r) {
    var u = unit(sub(A, V)), v = unit(sub(B, V)), p1 = add(V, mul(u, r)), p2 = add(V, mul(v, r));
    var sw = cross(u, v) > 0 ? 1 : 0;
    return sv("path", { d: "M" + V.x + " " + V.y + "L" + p1.x + " " + p1.y + "A" + r + " " + r + " 0 0 " + sw + " " + p2.x + " " + p2.y + "Z", style: "fill:rgba(245,158,11,.22);stroke:#f59e0b;stroke-width:3;stroke-linejoin:round" }, g);
  }
  function chevrons(g, A, B, n, color) {
    var m = mid(A, B), d = unit(sub(B, A)), nn = P(-d.y, d.x), s = "";
    for (var i = 0; i < n; i++) {
      var c = add(m, mul(d, (i - (n - 1) / 2) * 10));
      var a = add(sub(c, mul(d, 6)), mul(nn, 8)), t = add(c, mul(d, 5)), b = sub(sub(c, mul(d, 6)), mul(nn, 8));
      s += "M" + a.x + " " + a.y + "L" + t.x + " " + t.y + "L" + b.x + " " + b.y;
    }
    return sv("path", { d: s, style: "stroke:" + color + ";stroke-width:3.5;fill:none;stroke-linecap:round;stroke-linejoin:round" }, g);
  }
  function pill(g, x, y, text, color) {
    var w = text.length * 9.6 + 14;
    var gg = sv("g", {}, g);
    sv("rect", { x: x - w / 2, y: y - 14, width: w, height: 28, rx: 14, style: "fill:var(--surface);stroke:" + (color || "var(--c)") + ";stroke-width:2" }, gg);
    sv("text", { x: x, y: y + 6, "text-anchor": "middle", class: "lab sm" }, gg, text);
    return gg;
  }
  function vlabel(g, V, C, text, dd) {
    var p = add(V, mul(unit(sub(V, C)), dd || 30));
    return sv("text", { x: p.x, y: p.y + 8, "text-anchor": "middle", class: "lab big" }, g, text);
  }

  /* ---------- taulell amb quadrícula ---------- */
  function layout(w, sideFirst) {
    var row = h("div", { class: "wrow" }, w);
    var wrap = h("div", { class: "board-wrap" }, row);
    var side = h("div", { class: "side" }, row);
    return { row: row, wrap: wrap, side: side };
  }
  function board(parent, cols, rows) {
    var W = cols * U, H = rows * U;
    var svg = sv("svg", { viewBox: "0 0 " + W + " " + H, class: "board" }, parent);
    // al mòbil, arrossegar damunt del taulell no ha de desplaçar la pàgina: alguns navegadors (Safari d'iPhone/iPad)
    // no sempre respecten touch-action en un SVG, així que també cancel·lem el touchmove (no passiu)
    svg.addEventListener("touchmove", function (e) { if (e.cancelable) e.preventDefault(); }, { passive: false });
    var g = sv("g", { "pointer-events": "none" }, svg), d = "";
    for (var i = 1; i < cols; i++) d += "M" + i * U + " 0V" + H;
    for (var j = 1; j < rows; j++) d += "M0 " + j * U + "H" + W;
    sv("path", { d: d, class: "g-minor" }, g);
    return { svg: svg, W: W, H: H, cols: cols, rows: rows };
  }
  function handle(parent, color, label) {
    var g = sv("g", { class: "drag-pt" }, parent);
    sv("circle", { r: 24, style: "fill:transparent" }, g);
    sv("circle", { r: 11, style: "fill:" + (color || "var(--c)") + ";stroke:#fff;stroke-width:4" }, g);
    g.place = function (p) { g.setAttribute("transform", "translate(" + p.x.toFixed(1) + " " + p.y.toFixed(1) + ")"); };
    return g;
  }

  /* ---------- confeti ---------- */
  function party() {
    var box = document.getElementById("confetti");
    if (!box) return;
    var cols = ["#ec4899", "#8b5cf6", "#0ea5e9", "#14b8a6", "#f97316", "#22c55e", "#facc15"];
    for (var i = 0; i < 70; i++) {
      var it = h("i", {}, box);
      it.style.left = rnd(0, 100) + "vw"; it.style.background = pick(cols);
      it.style.animationDuration = rnd(1.4, 2.8) + "s"; it.style.animationDelay = rnd(0, .4) + "s";
      it.style.transform = "rotate(" + rint(0, 360) + "deg)";
    }
    setTimeout(function () { clear(box); }, 3400);
  }

  /* ---------- regle i compàs (dibuix) ---------- */
  function Ruler(parent, cm, interactive) {
    var g = sv("g", { class: "ruler" }, parent), L = cm * U;
    this.g = g; this.L = L; this.x = 0; this.y = 0; this.ang = 0;
    this.body = sv("rect", { x: -16, y: 2.5, width: L + 32, height: 56, rx: 9, class: "ruler-body", style: "fill:#fde68a;fill-opacity:.9;stroke:#d97706;stroke-width:2" }, g);
    var d = "";
    for (var i = 0; i <= cm * 10; i++) { var x = i * U / 10, hh = i % 10 === 0 ? 20 : i % 5 === 0 ? 13 : 8; d += "M" + x.toFixed(1) + " 0v" + hh; }
    sv("path", { d: d, "pointer-events": "none", style: "stroke:#78350f;stroke-width:1.3" }, g);
    for (var c = 0; c <= cm; c++) sv("text", { x: c * U, y: 38, "text-anchor": "middle", style: "font:700 14px Fredoka,sans-serif;fill:#78350f" }, g, String(c));
    sv("text", { x: L / 2, y: 53, "text-anchor": "middle", style: "font:700 10px Nunito,sans-serif;fill:#92400e;opacity:.7" }, g, "cm");
    if (interactive) {
      this.knob = sv("g", { class: "drag-pt" }, g);
      sv("circle", { cx: L + 46, cy: 29, r: 20, style: "fill:#fff;stroke:#d97706;stroke-width:3" }, this.knob);
      sv("text", { x: L + 46, y: 37, "text-anchor": "middle", style: "font:700 22px Nunito,sans-serif;fill:#b45309" }, this.knob, "⟳");
      this.knob2 = sv("g", { class: "drag-pt" }, g);
      sv("circle", { cx: -46, cy: 29, r: 20, style: "fill:#fff;stroke:#d97706;stroke-width:3" }, this.knob2);
      sv("text", { x: -46, y: 37, "text-anchor": "middle", style: "font:700 22px Nunito,sans-serif;fill:#b45309" }, this.knob2, "⟳");
    }
  }
  Ruler.prototype.set = function (x, y, ang) {
    this.x = x; this.y = y; this.ang = ang;
    this.g.setAttribute("transform", "translate(" + x.toFixed(1) + " " + y.toFixed(1) + ") rotate(" + (ang * 180 / PI).toFixed(2) + ")");
  };
  Ruler.prototype.local = function (p) {
    var d = dirv(this.ang), n = P(-d.y, d.x), q = sub(p, P(this.x, this.y));
    return P(dot(q, d), dot(q, n));
  };
  Ruler.prototype.world = function (lx) { var d = dirv(this.ang); return P(this.x + d.x * lx, this.y + d.y * lx); };
  Ruler.prototype.show = function (on) { this.g.style.display = on ? "" : "none"; };

  /* escaire: vèrtex de l'angle recte a l'origen, un catet cap a +x i l'altre cap amunt (-y) */
  function SetSq(parent, interactive) {
    var g = sv("g", { class: "setsq" }, parent), Lx = 5 * U, Ly = 9 * U;
    this.g = g; this.Lx = Lx; this.Ly = Ly; this.x = 0; this.y = 0; this.ang = 0;
    var hole = "52,-52 " + (Lx - 52 - 52 * Lx / Ly).toFixed(1) + ",-52 52," + (-(Ly - 52 - 52 * Ly / Lx)).toFixed(1);
    this.body = sv("path", { d: "M0 0L" + Lx + " 0L0 " + (-Ly) + "Z M" + hole.split(" ").join("L") + "Z", "fill-rule": "evenodd", class: "ruler-body", style: "fill:#93c5fd;fill-opacity:.6;stroke:#2563eb;stroke-width:2.5;stroke-linejoin:round" }, g);
    var d = "";
    for (var i = 1; i <= 8; i++) d += "M0 " + (-i * U) + "h" + (i % 5 === 0 ? 14 : 10);
    for (var j = 1; j <= 4; j++) d += "M" + j * U + " 0v-10";
    sv("path", { d: d, "pointer-events": "none", style: "stroke:#1e40af;stroke-width:1.5" }, g);
    sv("path", { d: "M0 -20H20V0", "pointer-events": "none", style: "fill:none;stroke:#1e40af;stroke-width:2" }, g);
    var m = P(Lx / 2, -Ly / 2), nn = unit(P(Ly, -Lx));
    this.kp = add(m, mul(nn, 30));
    if (interactive) {
      this.knob = sv("g", { class: "drag-pt" }, g);
      sv("circle", { cx: this.kp.x, cy: this.kp.y, r: 20, style: "fill:#fff;stroke:#2563eb;stroke-width:3" }, this.knob);
      sv("text", { x: this.kp.x, y: this.kp.y + 8, "text-anchor": "middle", style: "font:700 22px Nunito,sans-serif;fill:#1d4ed8" }, this.knob, "⟳");
    }
  }
  SetSq.prototype.set = Ruler.prototype.set;
  SetSq.prototype.show = Ruler.prototype.show;

  /* transportador: centre a l'origen, base sobre l'eix x i semicercle cap amunt; dues escales (0° a la dreta i 0° a l'esquerra) */
  var PR = 3.6 * U;
  function Prot(parent, interactive) {
    var g = sv("g", { class: "prot" }, parent), R = PR;
    this.g = g; this.x = 0; this.y = 0; this.ang = 0;
    this.body = sv("path", { class: interactive ? "ruler-body" : "", d: "M" + (-R - 10) + " 0A" + (R + 10) + " " + (R + 10) + " 0 0 1 " + (R + 10) + " 0Z", style: "fill:#bbf7d0;fill-opacity:.7;stroke:#16a34a;stroke-width:2.5" }, g);
    var d = "";
    for (var k = 0; k <= 180; k += 5) {
      var a = k * PI / 180, l = k % 10 === 0 ? 15 : 8, c = Math.cos(a), s = -Math.sin(a);
      d += "M" + (R * c).toFixed(1) + " " + (R * s).toFixed(1) + "L" + ((R - l) * c).toFixed(1) + " " + ((R - l) * s).toFixed(1);
    }
    sv("path", { d: d + "M" + (-R - 10) + " 0H" + (R + 10) + "M0 -12V4M-8 0H8", style: "stroke:#14532d;stroke-width:1.5;fill:none" }, g);
    for (var t = 0; t <= 180; t += 30) {
      var b = t * PI / 180;
      sv("text", { x: ((R - 28) * Math.cos(b)).toFixed(1), y: (-(R - 28) * Math.sin(b) + 5).toFixed(1), "text-anchor": "middle", style: "font:700 13px Fredoka,sans-serif;fill:#14532d" }, g, String(t));
      sv("text", { x: ((R - 48) * Math.cos(b)).toFixed(1), y: (-(R - 48) * Math.sin(b) + 4).toFixed(1), "text-anchor": "middle", style: "font:600 11px Fredoka,sans-serif;fill:#15803d;opacity:.75" }, g, String(180 - t));
    }
    if (interactive) {
      this.kp = P((R + 40) * Math.cos(PI / 6), -(R + 40) * Math.sin(PI / 6));
      this.knob = sv("g", { class: "drag-pt" }, g);
      sv("circle", { cx: this.kp.x, cy: this.kp.y, r: 20, style: "fill:#fff;stroke:#16a34a;stroke-width:3" }, this.knob);
      sv("text", { x: this.kp.x, y: this.kp.y + 8, "text-anchor": "middle", style: "font:700 22px Nunito,sans-serif;fill:#15803d" }, this.knob, "⟳");
    }
  }
  Prot.prototype.set = function (x, y, ang) {
    this.x = x; this.y = y; this.ang = ang || 0;
    this.g.setAttribute("transform", "translate(" + x.toFixed(1) + " " + y.toFixed(1) + ") rotate(" + (this.ang * 180 / PI).toFixed(2) + ")");
  };
  Prot.prototype.show = Ruler.prototype.show;

  var LEG = 240;
  function Compass(parent, interactive) {
    var g = sv("g", { class: "compass" }, parent);
    this.g = g; this.c = P(0, 0); this.r = 100; this.ang = 0; this.side = 1;
    // obertura: línia de punts de la punxa al llapis i etiqueta «x cm»
    this.span = sv("line", { style: "stroke:#7c3aed;stroke-width:2.5;stroke-dasharray:5 6;opacity:.8", "pointer-events": "none" }, g);
    this.lab = sv("g", { "pointer-events": "none" }, g);
    this.labR = sv("rect", { x: -44, y: -16, width: 88, height: 32, rx: 16, style: "fill:#7c3aed;stroke:#fff;stroke-width:2.5" }, this.lab);
    this.labT = sv("text", { y: 7, "text-anchor": "middle", style: "font:700 18px Fredoka,sans-serif;fill:#fff" }, this.lab);
    this.body = sv("g", { class: interactive ? "ruler-body" : "" }, g);
    var gb = this.body;
    this.legA = sv("line", { style: "stroke:#64748b;stroke-width:12;stroke-linecap:round" }, gb);
    this.needle = sv("path", { style: "fill:#334155" }, gb);
    this.stem = sv("line", { style: "stroke:#7c3aed;stroke-width:7;stroke-linecap:round" }, gb);
    this.hinge = sv("circle", { r: 13, style: "fill:#7c3aed;stroke:#fff;stroke-width:3" }, gb);
    this.opener = sv("g", { class: interactive ? "opener" : "" }, g);
    this.legB = sv("line", { style: "stroke:#7c3aed;stroke-width:12;stroke-linecap:round" }, this.opener);
    this.lead = sv("line", { style: "stroke:#1f2937;stroke-width:6;stroke-linecap:round" }, this.opener);
    if (interactive) this.stem.style.display = "none";
    this.knob = sv("g", { class: interactive ? "drag-pt" : "" }, g);
    sv("circle", { r: interactive ? 19 : 13, style: "fill:#a78bfa;stroke:#fff;stroke-width:3" }, this.knob);
    if (interactive) {
      this.knob.style.display = "none";
      this.hitC = sv("g", { class: "drag-pt" }, g);
      sv("circle", { r: 22, style: "fill:transparent" }, this.hitC);
      sv("circle", { r: 9, style: "fill:none;stroke:#334155;stroke-width:2.5;stroke-dasharray:3 3" }, this.hitC);
      // punta del llapis: prement-la i arrossegant es gira el compàs i dibuixa
      this.hitT = sv("g", { class: "pencil-tip" }, g);
      sv("circle", { r: 28, style: "fill:transparent" }, this.hitT);
      sv("circle", { r: 14, style: "fill:rgba(124,58,237,.22);stroke:#7c3aed;stroke-width:3" }, this.hitT);
    }
  }
  Compass.prototype.tip = function () { return add(this.c, mul(dirv(this.ang), this.r)); };
  Compass.prototype.set = function (c, r, ang) {
    this.c = c; this.r = clamp(r, 6, LEG * 1.96); this.ang = ang;
    var C = c, Tp = this.tip(), d = dirv(ang), n = mul(P(d.y, -d.x), this.side), half = this.r / 2;
    var hh = Math.sqrt(Math.max(LEG * LEG - half * half, (LEG * .2) * (LEG * .2))) * .5;
    var H = add(mid(C, Tp), mul(n, hh)), K = add(H, mul(n, 34));
    var ua = unit(sub(H, C)), ub = unit(sub(Tp, H));
    var nA = add(C, mul(ua, 14)), nB = sub(Tp, mul(ub, 18));
    function L(el, a, b) { el.setAttribute("x1", a.x.toFixed(1)); el.setAttribute("y1", a.y.toFixed(1)); el.setAttribute("x2", b.x.toFixed(1)); el.setAttribute("y2", b.y.toFixed(1)); }
    L(this.legA, H, nA); L(this.legB, H, nB); L(this.lead, nB, Tp); L(this.stem, H, K);
    var pn = P(-ua.y, ua.x);
    var a1 = add(nA, mul(pn, 4)), a2 = sub(nA, mul(pn, 4));
    this.needle.setAttribute("d", "M" + a1.x + " " + a1.y + "L" + C.x + " " + C.y + "L" + a2.x + " " + a2.y + "Z");
    this.hinge.setAttribute("cx", H.x); this.hinge.setAttribute("cy", H.y);
    this.knob.setAttribute("transform", "translate(" + K.x.toFixed(1) + " " + K.y.toFixed(1) + ")");
    if (this.hitC) { this.hitC.setAttribute("transform", "translate(" + C.x + " " + C.y + ")"); this.hitT.setAttribute("transform", "translate(" + Tp.x + " " + Tp.y + ")"); }
    L(this.span, C, Tp);
    var lp = sub(mid(C, Tp), mul(n, 30));
    this.lab.setAttribute("transform", "translate(" + lp.x.toFixed(1) + " " + lp.y.toFixed(1) + ")");
    this.labT.textContent = fmt(this.r / U) + " cm";
  };
  Compass.prototype.relabel = function () { this.labT.textContent = fmt(this.r / U) + " cm"; };
  /* posa la frontissa cap amunt (i dins del taulell) abans de girar */
  Compass.prototype.knobAt = function (side) {
    var d = dirv(this.ang), n = mul(P(d.y, -d.x), side), half = this.r / 2;
    var hh = Math.sqrt(Math.max(LEG * LEG - half * half, (LEG * .2) * (LEG * .2))) * .5;
    return add(add(mid(this.c, this.tip()), mul(n, hh)), mul(n, 34));
  };
  Compass.prototype.autoSide = function (W, H) {
    var d = dirv(this.ang), up = d.x >= 0 ? 1 : -1;
    var k = this.knobAt(up);
    if (W && (k.x < 20 || k.x > W - 20 || k.y < 20 || k.y > H - 20)) up = -up;
    if (up !== this.side) { this.side = up; this.set(this.c, this.r, this.ang); }
  };
  Compass.prototype.show = function (on) { this.g.style.display = on ? "" : "none"; };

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
     1. LABORATORI DE TRIANGLES
     ===================================================== */
  var SIDE_N = { eq: ["Equilàter", "Equilátero", "Equilateral"], iso: ["Isòsceles", "Isósceles", "Isosceles"], sca: ["Escalè", "Escaleno", "Scalene"] };
  var ANG_N = { ac: ["Acutangle", "Acutángulo", "Acute"], rt: ["Rectangle", "Rectángulo", "Right"], ob: ["Obtusangle", "Obtusángulo", "Obtuse"] };
  function TN(a) { return T(a[0], a[1], a[2]); }
  function triInfo(pts) {
    var A = pts[0], B = pts[1], C = pts[2];
    var s = [dist(B, C), dist(C, A), dist(A, B)];
    var sr = s.map(r1);
    var ang = [angAt(A, B, C), angAt(B, C, A), angAt(C, A, B)];
    var ar = round180(ang);
    var area = Math.abs(cross(sub(B, A), sub(C, A))) / 2;
    var eq = [sr[0] === sr[1], sr[1] === sr[2], sr[2] === sr[0]];
    var sk = eq[0] && eq[1] ? "eq" : eq[0] || eq[1] || eq[2] ? "iso" : "sca";
    var mx = Math.max.apply(null, ar), ak = mx === 90 ? "rt" : mx > 90 ? "ob" : "ac";
    return { s: s, sr: sr, ang: ang, ar: ar, area: area, sk: sk, ak: ak, eq: eq };
  }
  var TRI_MINI = {
    "eq-ac": "20,56 80,56 50,4", "iso-ac": "34,56 66,56 50,3", "sca-ac": "12,56 88,56 36,8",
    "iso-rt": "20,56 80,56 50,26", "sca-rt": "18,56 86,56 18,10",
    "iso-ob": "8,56 92,56 50,36", "sca-ob": "40,56 96,56 4,24"
  };
  function drawTriMarks(g, px, info, opts) {
    // px: punts en píxels; marca costats iguals, angles i mesures
    var A = px[0], B = px[1], C = px[2], sides = [[B, C, A], [C, A, B], [A, B, C]];
    if (info.sk === "eq") sides.forEach(function (s) { tickMarks(g, s[0], s[1], 1); });
    else if (info.sk === "iso") info.eq.forEach(function (e, i) { if (e) { tickMarks(g, sides[i][0], sides[i][1], 1); tickMarks(g, sides[(i + 1) % 3][0], sides[(i + 1) % 3][1], 1); } });
    [[A, B, C], [B, C, A], [C, A, B]].forEach(function (t, i) {
      var r = Math.min(30, .32 * Math.min(dist(t[0], t[1]), dist(t[0], t[2])));
      if (info.ar[i] === 90) rightMark(g, t[0], t[1], t[2], Math.min(20, r));
      else if (opts.arcs !== false) angleMark(g, t[0], t[1], t[2], r);
      if (opts.angles) {
        var bis = unit(add(unit(sub(t[1], t[0])), unit(sub(t[2], t[0]))));
        var q = add(t[0], mul(bis, r + 22));
        sv("text", { x: q.x, y: q.y + 6, "text-anchor": "middle", class: "lab sm amber" }, g, info.ar[i] + "°");
      }
    });
    if (opts.lengths) sides.forEach(function (s, i) {
      var m = mid(s[0], s[1]), d = unit(sub(s[1], s[0])), n = P(-d.y, d.x);
      if (dot(n, sub(m, s[2])) < 0) n = mul(n, -1);
      var q = add(m, mul(n, 26));
      pill(g, q.x, q.y, fmt(info.s[i] / U) + " cm");
    });
  }

  W["tri-lab"] = function (w) {
    var lay = layout(w), B = board(lay.wrap, 16, 10);
    var gFill = sv("g", {}, B.svg), gMarks = sv("g", {}, B.svg), gPts = sv("g", {}, B.svg);
    var poly = sv("polygon", { style: "fill:var(--c-soft);fill-opacity:.9;stroke:var(--c);stroke-width:5;stroke-linejoin:round" }, gFill);
    var pts = [P(3, 8.5), P(11, 8.5), P(5, 3)], magnet = false;
    var labs = [], hs = pts.map(function (p, i) {
      var g = handle(gPts);
      labs.push(sv("text", { "text-anchor": "middle", class: "lab big" }, gPts, "ABC"[i]));
      draggable(B.svg, g, { move: function (q) {
        var x = q.x / U, y = q.y / U;
        if (magnet) { x = Math.round(x * 2) / 2; y = Math.round(y * 2) / 2; }
        pts[i] = P(clamp(x, .4, 15.6), clamp(y, .4, 9.6)); update();
      } });
      return g;
    });
    // panell
    var pS = h("div", { class: "panel" }, lay.side), pA = h("div", { class: "panel" }, lay.side), pC = h("div", { class: "panel" }, lay.side);
    var tools = h("div", { class: "tools" }, w);
    var PRE = {
      eq: [P(4, 8.5), P(10, 8.5), P(7, 8.5 - 3 * Math.sqrt(3))], iso: [P(4, 8.5), P(10, 8.5), P(7, 2)], sca: [P(3, 8.5), P(11, 8.5), P(5, 3)],
      rt: [P(4, 8.5), P(11, 8.5), P(4, 3.5)], ob: [P(5.5, 8.5), P(11, 8.5), P(2, 4)]
    };
    var bPre = [["eq", SIDE_N.eq], ["iso", SIDE_N.iso], ["sca", SIDE_N.sca], ["rt", ANG_N.rt], ["ob", ANG_N.ob]].map(function (k) {
      return btn(tools, L3(k[1][0], k[1][1], k[1][2]), "small ghost", function () { pts = PRE[k[0]].map(function (p) { return P(p.x, p.y); }); update(); });
    });
    var bMag = btn(tools, "🧲 " + L3("Imant", "Imán", "Snap"), "small ghost", function () { magnet = !magnet; bMag.classList.toggle("on", magnet); });
    // taula de classificació
    var tbl = h("div", { class: "ttable" }, w), cells = {};
    h("div", {}, tbl);
    ["eq", "iso", "sca"].forEach(function (k) { h("div", { class: "th" }, tbl, L3(SIDE_N[k][0], SIDE_N[k][1], SIDE_N[k][2])); });
    ["ac", "rt", "ob"].forEach(function (a) {
      h("div", { class: "rh" }, tbl, L3(ANG_N[a][0], ANG_N[a][1], ANG_N[a][2]));
      ["eq", "iso", "sca"].forEach(function (s) {
        var key = s + "-" + a;
        if (!TRI_MINI[key]) { cells[key] = h("div", { class: "cell imp" }, tbl, L3("Impossible!", "¡Imposible!", "Impossible!")); return; }
        var c = h("div", { class: "cell" }, tbl);
        var m = sv("svg", { viewBox: "0 0 100 60" }, c);
        sv("polygon", { points: TRI_MINI[key], class: "kfig", style: "stroke-width:3" }, m);
        cells[key] = c;
      });
    });
    var last = "";
    function update() {
      var px = pxs(pts), info = triInfo(px.map(function (p) { return P(p.x, p.y); }));
      poly.setAttribute("points", ptsAttr(px));
      hs.forEach(function (g, i) { g.place(px[i]); });
      var cen = centroid(px);
      labs.forEach(function (t, i) { var q = add(px[i], mul(unit(sub(px[i], cen)), 32)); t.setAttribute("x", q.x); t.setAttribute("y", q.y + 8); });
      clear(gMarks);
      var flat = info.area / (U * U) < .25;
      if (!flat) drawTriMarks(gMarks, px, info, { lengths: true, angles: true });
      var nm = ["BC", "CA", "AB"];
      pS.innerHTML = "<h4>" + T("Costats", "Lados", "Sides") + '</h4><div class="meas">' + info.s.map(function (s, i) { return "<span>" + nm[i] + "</span><b>" + fmt(s / U) + " cm</b>"; }).join("") + "</div>";
      pA.innerHTML = "<h4>" + T("Angles", "Ángulos", "Angles") + '</h4><div class="meas">' + info.ar.map(function (a, i) { return "<span>" + "ABC"[i] + "</span><b>" + a + "°</b>"; }).join("") +
        '<span class="sum180">' + T("Suma", "Suma", "Sum") + '</span><b class="sum180">' + info.ar.join(" + ") + " = 180° ✓</b></div>";
      var key = flat ? "flat" : info.sk + "-" + info.ak;
      if (key + lang !== last) {
        last = key + lang;
        pC.innerHTML = "<h4>" + T("És un triangle…", "Es un triángulo…", "It's a triangle that is…") + "</h4>" + (flat
          ? "<p>" + T("😮 Ui! Els tres punts estan gairebé en línia: així no hi ha triangle.", "😮 ¡Uy! Los tres puntos están casi en línea: así no hay triángulo.", "😮 Oops! The three points are almost in a line: that's not a triangle.") + "</p>"
          : '<span class="badge">' + TN(SIDE_N[info.sk]) + '</span><span class="badge alt">' + TN(ANG_N[info.ak]) + "</span>");
        Object.keys(cells).forEach(function (k) { cells[k].classList.toggle("on", k === key); });
      }
    }
    update(); onLang(function () { last = ""; update(); });
  };

  /* =====================================================
     1b. JOC: QUIN TRIANGLE ÉS?
     ===================================================== */
  W["tri-game"] = function (w) {
    var lay = layout(w), B = board(lay.wrap, 14, 8);
    var g = sv("g", {}, B.svg), cur = null, prev = "", hint = false, ok = 0, tot = 0, ans = {}, done = false;
    var q1 = h("div", { class: "game-q" }, lay.side, L3("Pels costats és…", "Por sus lados es…", "By its sides it's…"));
    var o1 = h("div", { class: "opts" }, lay.side);
    var q2 = h("div", { class: "game-q" }, lay.side, L3("Pels angles és…", "Por sus ángulos es…", "By its angles it's…"));
    var o2 = h("div", { class: "opts" }, lay.side);
    var fb = h("div", { class: "feedback" }, lay.side);
    var sc = h("div", { class: "stars" }, lay.side);
    var tools = h("div", { class: "tools" }, w);
    btn(tools, "▶ " + L3("Un altre triangle", "Otro triángulo", "Another triangle"), "", next);
    var bHint = btn(tools, "💡 " + L3("Mostra les mesures", "Muestra las medidas", "Show measurements"), "ghost", function () { hint = !hint; bHint.classList.toggle("on", hint); draw(); });
    function mk(box, group, keys, names) {
      return keys.map(function (k) {
        var b = h("button", { type: "button", class: "opt" }, box, L3(names[k][0], names[k][1], names[k][2]));
        b.addEventListener("click", function () {
          if (done) return;
          ans[group] = k;
          box.querySelectorAll(".opt").forEach(function (x) { x.classList.toggle("sel", x === b); });
          if (ans.s && ans.a) check();
        });
        b.dataset.k = k; return b;
      });
    }
    var b1 = mk(o1, "s", ["eq", "iso", "sca"], SIDE_N), b2 = mk(o2, "a", ["ac", "rt", "ob"], ANG_N);
    function gen() {
      var kinds = ["eq-ac", "iso-ac", "iso-rt", "iso-ob", "sca-ac", "sca-rt", "sca-ob"].filter(function (k) { return k !== prev; });
      var k = pick(kinds), al, be, ga, i;
      if (k === "eq-ac") { al = be = 60; }
      else if (k === "iso-ac") { var th; do { th = rnd(34, 80); } while (th > 50 && th < 70); al = be = (180 - th) / 2; }
      else if (k === "iso-rt") { al = be = 45; }
      else if (k === "iso-ob") { al = be = (180 - rnd(108, 140)) / 2; }
      else if (k === "sca-ac") { for (i = 0; i < 200; i++) { al = rnd(38, 80); be = rnd(38, 80); ga = 180 - al - be; if (ga > 38 && ga < 80 && Math.abs(al - be) > 9 && Math.abs(be - ga) > 9 && Math.abs(al - ga) > 9) break; } }
      else if (k === "sca-rt") { do { al = rnd(26, 64); } while (Math.abs(al - 45) < 9); be = 90 - al; }
      else { ga = rnd(104, 132); do { al = rnd(16, 180 - ga - 16); be = 180 - ga - al; } while (Math.abs(al - be) < 9); }
      ga = 180 - al - be;
      var ra = al * PI / 180, rb = be * PI / 180, rg = ga * PI / 180, t = Math.sin(rb) / Math.sin(rg);
      var pts = [P(0, 0), P(1, 0), P(t * Math.cos(ra), -t * Math.sin(ra))];
      var rot = rnd(0, 2 * PI), cs = Math.cos(rot), sn = Math.sin(rot);
      pts = pts.map(function (p) { return P(p.x * cs - p.y * sn, p.x * sn + p.y * cs); });
      shuffle(pts);
      var xs = pts.map(function (p) { return p.x; }), ys = pts.map(function (p) { return p.y; });
      var bw = Math.max.apply(null, xs) - Math.min.apply(null, xs), bh = Math.max.apply(null, ys) - Math.min.apply(null, ys);
      var s = Math.min((B.W - 2.6 * U) / bw, (B.H - 2.2 * U) / bh, 9 * U);
      var cx = (Math.max.apply(null, xs) + Math.min.apply(null, xs)) / 2, cy = (Math.max.apply(null, ys) + Math.min.apply(null, ys)) / 2;
      pts = pts.map(function (p) { return P(B.W / 2 + (p.x - cx) * s, B.H / 2 + (p.y - cy) * s); });
      prev = k;
      return { k: k, pts: pts };
    }
    function draw() {
      clear(g);
      var px = cur.pts, info = triInfo(px);
      var kk = cur.k.split("-");
      info.sk = kk[0]; info.ak = kk[1];
      // força les marques d'acord amb la classe (no amb l'arrodoniment)
      if (info.sk === "iso") { var s = info.s; var best = [0, 1, 2].map(function (i) { return [Math.abs(s[i] - s[(i + 1) % 3]), i]; }).sort(function (a, b) { return a[0] - b[0]; })[0][1]; info.eq = [false, false, false]; info.eq[best] = true; }
      if (info.ak === "rt") { var mi = info.ang.indexOf(Math.max.apply(null, info.ang)); info.ar = info.ar.slice(); if (info.ar[mi] !== 90) { var diff = 90 - info.ar[mi]; info.ar[mi] = 90; info.ar[(mi + 1) % 3] -= diff; } }
      sv("polygon", { points: ptsAttr(px), style: "fill:var(--c-soft);stroke:var(--c);stroke-width:5;stroke-linejoin:round" }, g);
      drawTriMarks(g, px, info, { lengths: hint, angles: hint });
      px.forEach(function (p) { sv("circle", { cx: p.x, cy: p.y, r: 7, style: "fill:var(--ink)" }, g); });
    }
    function check() {
      done = true; tot++;
      var kk = cur.k.split("-"), good = ans.s === kk[0] && ans.a === kk[1];
      b1.concat(b2).forEach(function (b) {
        var right = b.dataset.k === kk[0] || b.dataset.k === kk[1];
        if (right) b.classList.add("good"); else if (b.classList.contains("sel")) b.classList.add("badx");
      });
      if (good) { ok++; party(); }
      fb.className = "feedback " + (good ? "ok" : "ko");
      fb.innerHTML = good ? "🎉 " + L3("Molt bé!", "¡Muy bien!", "Well done!") : "🤔 " + L3("Gairebé! Mira la resposta en verd.", "¡Casi! Mira la respuesta en verde.", "Nearly! Look at the answer in green.");
      score();
    }
    function score() { sc.textContent = tot ? "⭐ " + ok + " / " + tot : ""; }
    function next() {
      cur = gen(); ans = {}; done = false; fb.textContent = ""; fb.className = "feedback";
      b1.concat(b2).forEach(function (b) { b.className = "opt"; });
      draw();
    }
    next(); onLang(function () { draw(); });
  };

  /* =====================================================
     2 i 4. TAULELL LLIURE AMB REGLE I COMPÀS
     ===================================================== */
  var INK = ["#1f2937", "#ec4899", "#2563eb", "#16a34a"];
  W["bench"] = function (w) {
    var lay = layout(w), B = board(lay.wrap, 18, 11), svg = B.svg;
    var gDraw = sv("g", {}, svg), gTmp = sv("g", {}, svg), gTools = sv("g", {}, svg), gInfo = sv("g", {}, svg);
    var items = [], mode = "pen", color = INK[0], magnet = false;  // 🧲 imant: apagat d'entrada (es pot encendre)
    var ruler = new Ruler(gTools, 15, true), sq = new SetSq(gTools, true), prot = new Prot(gTools, true), comp = new Compass(gTools, true);
    ruler.set(40, 330, 0); comp.set(P(470, 190), 120, 0); sq.set(560, 400, 0); prot.set(200, 290, 0); prot.show(false);
    var kind = w.getAttribute("data-tasks");
    sq.show(kind === "quad");
    var info = sv("g", { style: "display:none" }, gInfo), infoT;
    sv("rect", { x: 0, y: 0, width: 130, height: 34, rx: 17, style: "fill:#7c3aed" }, info);
    infoT = sv("text", { x: 65, y: 23, "text-anchor": "middle", style: "font:700 17px Fredoka,sans-serif;fill:#fff" }, info);
    function showInfo(p, text, col) { info.style.display = ""; info.firstChild.style.fill = col || "#7c3aed"; info.setAttribute("transform", "translate(" + clamp(p.x - 65, 4, B.W - 134) + " " + clamp(p.y - 60, 4, B.H - 40) + ")"); infoT.textContent = text; }
    function hideInfo() { info.style.display = "none"; }

    /* punts d'enganxada: punts, extrems i interseccions */
    var snaps = [];
    function computeSnaps() {
      snaps = [];
      var segs = items.filter(function (i) { return i.t === "seg"; }), arcs = items.filter(function (i) { return i.t === "arc"; });
      items.forEach(function (i) { if (i.t === "pt") snaps.push(i.p); if (i.t === "seg") { snaps.push(i.a, i.b); } });
      var k, j;
      for (k = 0; k < segs.length; k++) for (j = k + 1; j < segs.length; j++) snaps.push.apply(snaps, segSeg(segs[k].a, segs[k].b, segs[j].a, segs[j].b));
      for (k = 0; k < segs.length; k++) arcs.forEach(function (a) { segCirc(segs[k].a, segs[k].b, a.c, a.r).forEach(function (p) { if (onArc(a, p)) snaps.push(p); }); });
      for (k = 0; k < arcs.length; k++) for (j = k + 1; j < arcs.length; j++) circCirc(arcs[k].c, arcs[k].r, arcs[j].c, arcs[j].r).forEach(function (p) { if (onArc(arcs[k], p) && onArc(arcs[j], p)) snaps.push(p); });
    }
    function snap(p, tol) {
      if (!magnet) return null;
      var best = null, bd = tol || 16;
      snaps.forEach(function (s) { var d = dist(s, p); if (d < bd) { bd = d; best = s; } });
      return best;
    }
    function nextLabel() {
      var used = items.filter(function (i) { return i.t === "pt"; }).map(function (i) { return i.label; });
      var abc = "ABCDEFGHIJKLMNOPQRSTUVWXYZ";
      for (var i = 0; i < abc.length; i++) if (used.indexOf(abc[i]) < 0) return abc[i];
      return "";
    }
    function render() {
      clear(gDraw);
      items.forEach(function (it) {
        if (it.t === "seg") {
          sv("line", { x1: it.a.x, y1: it.a.y, x2: it.b.x, y2: it.b.y, style: "stroke:" + it.color + ";stroke-width:3.5;stroke-linecap:round" }, gDraw);
        } else if (it.t === "free") {
          sv("path", { d: "M" + it.pts.map(function (p) { return p.x.toFixed(1) + " " + p.y.toFixed(1); }).join("L"), style: "fill:none;stroke:" + it.color + ";stroke-width:3.5;stroke-linecap:round;stroke-linejoin:round" }, gDraw);
        } else if (it.t === "arc") {
          sv("path", { d: arcD(it.c, it.r, it.a0, it.a1), style: "fill:none;stroke:" + it.color + ";stroke-width:2.6;stroke-linecap:round" }, gDraw);
        }
      });
      items.forEach(function (it) {
        if (it.t !== "pt") return;
        sv("circle", { cx: it.p.x, cy: it.p.y, r: 6.5, style: "fill:" + it.color + ";stroke:var(--paper);stroke-width:2" }, gDraw);
        sv("text", { x: it.p.x + 12, y: it.p.y - 10, class: "lab big" }, gDraw, it.label);
      });
      computeSnaps();
    }
    function push(it) { items.push(it); render(); }

    /* dibuixar amb el llapis (a prop de la vora del regle la línia ix recta) */
    svg.addEventListener("pointerdown", function (e) {
      if (e.button > 0) return;
      var p = svgPt(svg, e);
      if (mode === "pt") { var sp = snap(p); push({ t: "pt", p: sp ? P(sp.x, sp.y) : p, label: nextLabel(), color: color }); return; }
      e.preventDefault();
      try { svg.setPointerCapture(e.pointerId); } catch (er) {}
      // vores rectes on el llapis llisca: la del regle i els dos catets de l'escaire
      var edges = [];
      if (ruler.g.style.display !== "none") { var dr = dirv(ruler.ang); edges.push({ o: P(ruler.x, ruler.y), d: dr, out: P(dr.y, -dr.x), L: ruler.L }); }
      if (sq.g.style.display !== "none") { var ds = dirv(sq.ang), ny = P(-ds.y, ds.x); edges.push({ o: P(sq.x, sq.y), d: ds, out: ny, L: sq.Lx }, { o: P(sq.x, sq.y), d: mul(ny, -1), out: mul(ds, -1), L: sq.Ly }); }
      var edge = null, ctm = svg.getScreenCTM(), px = ctm ? 1 / Math.abs(ctm.a) : 1;  // unitats del taulell per píxel de pantalla
      // franja de la vora on el llapis traça recte: almenys 26 unitats, i almenys 34 px a la pantalla (al mòbil el taulell és menut)
      var inK = Math.max(26, 34 * px), outK = Math.max(6, 10 * px), endK = Math.max(12, 16 * px);
      edges.forEach(function (ed) { var q = sub(p, ed.o), t = dot(q, ed.d), o = dot(q, ed.out); if (!edge && t > -endK && t < ed.L + endK && o > -outK && o < inK) edge = ed; });
      var straight = !!edge;
      var tmp = sv("path", { style: "fill:none;stroke:" + color + ";stroke-width:3.5;stroke-linecap:round;stroke-linejoin:round" }, gTmp);
      var pts = [p], a0, a1;
      function ew(t) { return add(edge.o, mul(edge.d, t)); }
      function edgeX(q) {
        var lx = clamp(dot(sub(q, edge.o), edge.d), 0, edge.L), s = snap(ew(lx), 14);
        if (s && Math.abs(dot(sub(s, edge.o), edge.out)) < 4) return clamp(dot(sub(s, edge.o), edge.d), 0, edge.L);
        var cm = Math.round(lx / U) * U;
        return magnet && Math.abs(lx - cm) < 7 ? cm : Math.round(lx / (U / 10)) * (U / 10);
      }
      if (straight) { a0 = edgeX(p); a1 = a0; }
      function mv(ev) {
        var q = svgPt(svg, ev);
        if (straight) {
          a1 = edgeX(q);
          var A = ew(a0), Bq = ew(a1);
          tmp.setAttribute("d", "M" + A.x + " " + A.y + "L" + Bq.x + " " + Bq.y);
          showInfo(Bq, fmt(Math.abs(a1 - a0) / U) + " cm", "#d97706");
        } else { pts.push(q); tmp.setAttribute("d", "M" + pts.map(function (r) { return r.x.toFixed(1) + " " + r.y.toFixed(1); }).join("L")); }
      }
      function up() {
        svg.removeEventListener("pointermove", mv); svg.removeEventListener("pointerup", up); svg.removeEventListener("pointercancel", up);
        gTmp.removeChild(tmp); hideInfo();
        if (straight) { if (Math.abs(a1 - a0) > 3) push({ t: "seg", a: ew(a0), b: ew(a1), color: color }); }
        else if (pts.length > 1) push({ t: "free", pts: pts, color: color });
      }
      svg.addEventListener("pointermove", mv); svg.addEventListener("pointerup", up); svg.addEventListener("pointercancel", up);
    });

    /* regle i escaire: amb un dit es mouen; amb dos dits es giren (segueixen els dits) */
    function toL(t, p, ang) { var d = dirv(ang == null ? t.ang : ang), n = P(-d.y, d.x), q = sub(p, P(t.x, t.y)); return P(dot(q, d), dot(q, n)); }
    function rot(l, ang) { var d = dirv(ang), n = P(-d.y, d.x); return add(mul(d, l.x), mul(n, l.y)); }
    function snapAng(a) { return a; }  // el regle, l'escaire i el transportador giren lliures (sense buscar angles exactes)
    function angInfo(t) { var dg = ((Math.round(-t.ang * 180 / PI) % 360) + 360) % 360; showInfo(P(t.x, t.y), dg + "°", "#d97706"); }
    function keepIn(t, o) { return P(clamp(o.x, -t.reach + 40, B.W + t.reach - 40), clamp(o.y, -t.reach + 40, B.H + t.reach - 40)); }
    ruler.reach = ruler.L; sq.reach = sq.Ly;
    function rigid(t, el) {
      var fingers = {};
      function ids() { return Object.keys(fingers); }
      el.addEventListener("pointerdown", function (e) {
        if (e.button > 0) return;
        e.preventDefault(); e.stopPropagation();
        try { el.setPointerCapture(e.pointerId); } catch (er) {}
        var p = svgPt(svg, e);
        ids().forEach(function (k) { if (fingers[k].w) fingers[k].l = toL(t, fingers[k].w); });
        fingers[e.pointerId] = { l: toL(t, p), w: p };
      });
      el.addEventListener("pointermove", function (e) {
        var f = fingers[e.pointerId];
        if (!f) return;
        f.w = svgPt(svg, e);
        var k = ids(), a = fingers[k[0]], o, ang;
        if (k.length >= 2) {
          var b = fingers[k[1]];
          ang = snapAng(Math.atan2(b.w.y - a.w.y, b.w.x - a.w.x) - Math.atan2(b.l.y - a.l.y, b.l.x - a.l.x));
          o = sub(a.w, rot(a.l, ang));
          t.set(o.x, o.y, ang); angInfo(t);
        } else {
          o = sub(a.w, rot(a.l, t.ang));
          var s = snap(o, 14); if (s) o = P(s.x, s.y);
          o = keepIn(t, o); t.set(o.x, o.y, t.ang);
        }
      });
      function up(e) {
        if (!fingers[e.pointerId]) return;
        delete fingers[e.pointerId];
        ids().forEach(function (k) { fingers[k].l = toL(t, fingers[k].w); });
        if (!ids().length) hideInfo();
      }
      el.addEventListener("pointerup", up); el.addEventListener("pointercancel", up);
    }
    /* botó rodó: gira l'eina al voltant d'un punt fix (pivot) */
    function knobRot(t, el, kl, pl) {
      var pw;
      draggable(svg, el, {
        start: function () { pw = add(P(t.x, t.y), rot(pl, t.ang)); },
        move: function (p) {
          var ang = snapAng(Math.atan2(p.y - pw.y, p.x - pw.x) - Math.atan2(kl.y - pl.y, kl.x - pl.x));
          var o = sub(pw, rot(pl, ang));
          t.set(o.x, o.y, ang); angInfo(t);
        },
        end: hideInfo
      });
    }
    prot.reach = PR;
    rigid(ruler, ruler.body); rigid(sq, sq.body); rigid(prot, prot.body);
    knobRot(prot, prot.knob, prot.kp, P(0, 0));
    knobRot(ruler, ruler.knob, P(ruler.L + 46, 29), P(0, 0));
    knobRot(ruler, ruler.knob2, P(-46, 29), P(ruler.L, 0));
    knobRot(sq, sq.knob, sq.kp, P(0, 0));
    /* compàs: moure (punxa o potes), obrir (pota morada), dibuixar (punta del llapis) */
    draggable(svg, comp.hitC, {
      move: function (p) { var s = snap(p, 16); comp.set(s ? P(s.x, s.y) : p, comp.r, comp.ang); comp.autoSide(B.W, B.H); }
    });
    var ratio, aOff;
    draggable(svg, comp.opener, {
      start: function (p) { var d0 = dist(p, comp.c); ratio = d0 > 4 ? comp.r / d0 : 1; aOff = comp.ang - Math.atan2(p.y - comp.c.y, p.x - comp.c.x); },
      move: function (p) {
        var r = dist(p, comp.c) * ratio, a = Math.atan2(p.y - comp.c.y, p.x - comp.c.x) + aOff;
        var s = snap(add(comp.c, mul(dirv(a), r)), 16);
        if (s) { r = dist(s, comp.c); a = Math.atan2(s.y - comp.c.y, s.x - comp.c.x); }
        else { var cm = Math.round(r / U) * U; r = magnet && Math.abs(r - cm) < 6 ? cm : Math.round(r / (U / 10)) * (U / 10); }
        if (r < 8) return;
        comp.set(comp.c, r, a); comp.autoSide(B.W, B.H);
      }
    });
    /* compàs: arrossegant les potes es mou tot sencer */
    var cOff;
    draggable(svg, comp.body, {
      start: function (p) { cOff = sub(comp.c, p); },
      move: function (p) {
        var c = add(p, cOff), s = snap(c, 16);
        if (s) c = P(s.x, s.y);
        comp.set(P(clamp(c.x, 0, B.W), clamp(c.y, 0, B.H)), comp.r, comp.ang); comp.autoSide(B.W, B.H);
      }
    });
    onLang(function () { comp.relabel(); });
    var arcTmp, st, last, sweep;
    draggable(svg, comp.hitT, {
      start: function (p) {
        st = comp.ang; last = Math.atan2(p.y - comp.c.y, p.x - comp.c.x); sweep = 0;
        arcTmp = sv("path", { style: "fill:none;stroke:" + color + ";stroke-width:2.6;stroke-linecap:round" }, gTmp);
      },
      move: function (p) {
        var a = Math.atan2(p.y - comp.c.y, p.x - comp.c.x), d = a - last;
        while (d > PI) d -= 2 * PI; while (d < -PI) d += 2 * PI;
        last = a; sweep = clamp(sweep + d, -2 * PI, 2 * PI);
        comp.set(comp.c, comp.r, st + sweep);
        arcTmp.setAttribute("d", arcD(comp.c, comp.r, st, st + sweep));
      },
      end: function () {
        gTmp.removeChild(arcTmp);
        if (Math.abs(sweep) > .03) push({ t: "arc", c: P(comp.c.x, comp.c.y), r: comp.r, a0: st, a1: st + sweep, color: color });
      }
    });

    /* barra d'eines */
    var tools = h("div", { class: "tools" }, w);
    var bPen = btn(tools, "✏️ " + L3("Llapis", "Lápiz", "Pencil"), "small ghost on", function () { setMode("pen"); });
    var bPt = btn(tools, "📍 " + L3("Punt", "Punto", "Point"), "small ghost", function () { setMode("pt"); });
    function setMode(m) { mode = m; bPen.classList.toggle("on", m === "pen"); bPt.classList.toggle("on", m === "pt"); }
    var bR = btn(tools, "📏 " + L3("Regle", "Regla", "Ruler"), "small ghost on", function () { var on = ruler.g.style.display === "none"; ruler.show(on); bR.classList.toggle("on", on); });
    var bP = kind === "tri" ? btn(tools, "◠ " + L3("Transportador", "Transportador", "Protractor"), "small ghost", function () { setProt(prot.g.style.display === "none"); }) : null;
    function setProt(on) { prot.show(on); if (bP) bP.classList.toggle("on", on); }
    var bS = btn(tools, "📐 " + L3("Escaire", "Escuadra", "Set square"), "small ghost" + (kind === "quad" ? " on" : ""), function () { var on = sq.g.style.display === "none"; sq.show(on); bS.classList.toggle("on", on); });
    var bC = btn(tools, "🧭 " + L3("Compàs", "Compás", "Compass"), "small ghost on", function () { var on = comp.g.style.display === "none"; comp.show(on); bC.classList.toggle("on", on); });
    var bM = btn(tools, "🧲 " + L3("Imant", "Imán", "Snap"), "small ghost", function () { magnet = !magnet; bM.classList.toggle("on", magnet); computeSnaps(); });
    INK.forEach(function (c, i) {
      var s = h("button", { type: "button", class: "swatch" + (i ? "" : " on"), "aria-label": c }, tools);
      s.style.background = c;
      s.addEventListener("click", function () { color = c; tools.querySelectorAll(".swatch").forEach(function (x) { x.classList.toggle("on", x === s); }); });
    });
    btn(tools, "↶ " + L3("Desfés", "Deshaz", "Undo"), "small ghost", function () { items.pop(); render(); });
    btn(tools, "🗑️ " + L3("Esborra", "Borra", "Clear"), "small ghost", function () { items = []; render(); });

    // tasques
    var task = h("div", { class: "panel task" }, lay.side);
    /* reptes de triangles: 3 costats, 2 costats i l'angle, 1 costat i 2 angles (amb mides noves cada vegada) */
    function triTasks(box) {
      var tk = "sss", KS = [["sss", L3("3 costats", "3 lados", "3 sides")], ["sas", L3("2 costats i 1 angle", "2 lados y 1 ángulo", "2 sides, 1 angle")], ["asa", L3("1 costat i 2 angles", "1 lado y 2 ángulos", "1 side, 2 angles")]];
      h("h4", {}, box, "🎯 " + L3("Tria un repte", "Elige un reto", "Choose a challenge"));
      var seg = h("div", { class: "seg-ctl", style: "flex-wrap:wrap;margin-bottom:8px" }, box);
      var bs = KS.map(function (k) { var b = h("button", { type: "button" }, seg, k[1]); b.addEventListener("click", function () { tk = k[0]; gen(); }); return b; });
      var body = h("div", {}, box);
      btn(box, "🎲 " + L3("Un altre repte", "Otro reto", "Another challenge"), "small ghost", gen);
      var first = true;
      function gen() {
        bs.forEach(function (b, i) { b.classList.toggle("on", KS[i][0] === tk); });
        var a, b, c, A, Bg, x;
        if (tk === "sss") {
          if (first) { a = 4; b = 5; c = 6; } else do { c = rint(5, 8); b = rint(3, 7); a = rint(3, 7); } while (a + b <= c + 1 || b + c <= a || a + c <= b);
          x = L3("<p>Construeix un triangle de costats <b>" + c + " cm</b>, <b>" + b + " cm</b> i <b>" + a + " cm</b>.</p><ol><li>Amb el regle, dibuixa el segment AB de " + c + " cm.</li><li>Obri el compàs " + b + " cm, punxa en A i fes un arc.</li><li>Obri el compàs " + a + " cm, punxa en B i fes un altre arc.</li><li>Amb 📍, marca el punt C on es tallen.</li><li>Uneix C amb A i amb B.</li></ol>",
            "<p>Construye un triángulo de lados <b>" + c + " cm</b>, <b>" + b + " cm</b> y <b>" + a + " cm</b>.</p><ol><li>Con la regla, dibuja el segmento AB de " + c + " cm.</li><li>Abre el compás " + b + " cm, pincha en A y haz un arco.</li><li>Abre el compás " + a + " cm, pincha en B y haz otro arco.</li><li>Con 📍, marca el punto C donde se cortan.</li><li>Une C con A y con B.</li></ol>",
            "<p>Build a triangle with sides <b>" + c + " cm</b>, <b>" + b + " cm</b> and <b>" + a + " cm</b>.</p><ol><li>With the ruler, draw segment AB, " + c + " cm long.</li><li>Open the compass to " + b + " cm, put the needle on A and draw an arc.</li><li>Open it to " + a + " cm, put the needle on B and draw another arc.</li><li>With 📍, mark point C where they cross.</li><li>Join C to A and to B.</li></ol>");
        } else if (tk === "sas") {
          c = rint(5, 8); b = rint(3, 6); A = 5 * rint(6, 24);
          x = L3("<p>Construeix un triangle amb <b>AB = " + c + " cm</b>, <b>AC = " + b + " cm</b> i l'angle <b>Â = " + A + "°</b>.</p><ol><li>Amb el regle, dibuixa AB de " + c + " cm.</li><li>Posa el transportador amb el centre en A i el 0° damunt d'AB. Amb 📍, marca un punt als " + A + "°.</li><li>Amb el regle, traça una línia des d'A que passe pel punt i mesura " + b + " cm: és el punt C.</li><li>Uneix C amb B.</li></ol>",
            "<p>Construye un triángulo con <b>AB = " + c + " cm</b>, <b>AC = " + b + " cm</b> y el ángulo <b>Â = " + A + "°</b>.</p><ol><li>Con la regla, dibuja AB de " + c + " cm.</li><li>Pon el transportador con el centro en A y el 0° encima de AB. Con 📍, marca un punto en los " + A + "°.</li><li>Con la regla, traza una línea desde A que pase por el punto y mide " + b + " cm: es el punto C.</li><li>Une C con B.</li></ol>",
            "<p>Build a triangle with <b>AB = " + c + " cm</b>, <b>AC = " + b + " cm</b> and angle <b>Â = " + A + "°</b>.</p><ol><li>With the ruler, draw AB, " + c + " cm long.</li><li>Put the protractor's centre on A with 0° along AB. With 📍, mark a point at " + A + "°.</li><li>With the ruler, draw a line from A through the point and measure " + b + " cm: that's point C.</li><li>Join C to B.</li></ol>");
        } else {
          do { c = rint(5, 8); A = 5 * rint(6, 15); Bg = 5 * rint(6, 15); var ra = A * PI / 180, rb = Bg * PI / 180; } while (c * Math.sin(ra) * Math.sin(rb) / Math.sin(ra + rb) > 6.5);
          var C3 = 180 - A - Bg;
          x = L3("<p>Construeix un triangle amb <b>AB = " + c + " cm</b> i els angles <b>Â = " + A + "°</b> i <b>B̂ = " + Bg + "°</b>.</p><ol><li>Amb el regle, dibuixa AB de " + c + " cm.</li><li>Transportador en A (0° damunt d'AB): marca " + A + "° amb 📍 i traça una línia des d'A.</li><li>Transportador en B (0° damunt de BA: llig l'altra escala): marca " + Bg + "° i traça una línia des de B.</li><li>On es tallen les línies, marca C amb 📍.</li></ol><p>💡 Mesura Ĉ: ha de fer " + C3 + "°!</p>",
            "<p>Construye un triángulo con <b>AB = " + c + " cm</b> y los ángulos <b>Â = " + A + "°</b> y <b>B̂ = " + Bg + "°</b>.</p><ol><li>Con la regla, dibuja AB de " + c + " cm.</li><li>Transportador en A (0° encima de AB): marca " + A + "° con 📍 y traza una línea desde A.</li><li>Transportador en B (0° encima de BA: lee la otra escala): marca " + Bg + "° y traza una línea desde B.</li><li>Donde se cortan las líneas, marca C con 📍.</li></ol><p>💡 Mide Ĉ: ¡tiene que medir " + C3 + "°!</p>",
            "<p>Build a triangle with <b>AB = " + c + " cm</b> and angles <b>Â = " + A + "°</b> and <b>B̂ = " + Bg + "°</b>.</p><ol><li>With the ruler, draw AB, " + c + " cm long.</li><li>Protractor on A (0° along AB): mark " + A + "° with 📍 and draw a line from A.</li><li>Protractor on B (0° along BA: read the other scale): mark " + Bg + "° and draw a line from B.</li><li>Where the lines cross, mark C with 📍.</li></ol><p>💡 Measure Ĉ: it should be " + C3 + "°!</p>");
        }
        first = false;
        body.innerHTML = x;
        setProt(tk !== "sss");
      }
      gen();
    }
    /* reptes de circumferències: amb el radi, amb el diàmetre o la flor de 6 pètals */
    function circTasks(box) {
      h("h4", {}, box, "🎯 " + L3("Repte", "Reto", "Challenge"));
      var body = h("div", {}, box), first = true, prevK = "";
      btn(box, "🎲 " + L3("Un altre repte", "Otro reto", "Another challenge"), "small ghost", gen);
      function gen() {
        var k = first ? "r" : pick(["r", "d", "f"].filter(function (x) { return x !== prevK; })), r = first ? 3 : rint(2, 4), d = 2 * r;
        prevK = k; first = false;
        if (k === "r") body.innerHTML = L3(
          "<p>Dibuixa una circumferència de <b>radi " + r + " cm</b>.</p><ol><li>Amb 📍, marca el centre O.</li><li>Arrossega el compàs fins que la punxa quede en O.</li><li>Obri'l " + r + " cm amb la pota morada.</li><li>Prem la punta del llapis i fes una volta sencera.</li><li>Amb el regle, dibuixa'n un radi i un diàmetre. Quant fa el diàmetre?</li></ol>",
          "<p>Dibuja una circunferencia de <b>radio " + r + " cm</b>.</p><ol><li>Con 📍, marca el centro O.</li><li>Arrastra el compás hasta que la punta quede en O.</li><li>Ábrelo " + r + " cm con la pata morada.</li><li>Pulsa la punta del lápiz y da una vuelta entera.</li><li>Con la regla, dibuja un radio y un diámetro. ¿Cuánto mide el diámetro?</li></ol>",
          "<p>Draw a circle with a <b>radius of " + r + " cm</b>.</p><ol><li>With 📍, mark the centre O.</li><li>Drag the compass until the needle is on O.</li><li>Open it to " + r + " cm with the purple leg.</li><li>Press the pencil tip and go all the way round.</li><li>With the ruler, draw a radius and a diameter. How long is the diameter?</li></ol>");
        else if (k === "d") body.innerHTML = L3(
          "<p>Dibuixa una circumferència de <b>diàmetre " + d + " cm</b>.</p><ol><li>Pensa: quant fa el radi? (Pista: és la meitat.)</li><li>Marca el centre O amb 📍.</li><li>Obri el compàs amb la mida del radi i fes la volta.</li><li>Comprova-ho: dibuixa un diàmetre amb el regle i mesura'l.</li></ol>",
          "<p>Dibuja una circunferencia de <b>diámetro " + d + " cm</b>.</p><ol><li>Piensa: ¿cuánto mide el radio? (Pista: es la mitad.)</li><li>Marca el centro O con 📍.</li><li>Abre el compás con la medida del radio y da la vuelta.</li><li>Compruébalo: dibuja un diámetro con la regla y mídelo.</li></ol>",
          "<p>Draw a circle with a <b>diameter of " + d + " cm</b>.</p><ol><li>Think: how long is the radius? (Hint: it's half.)</li><li>Mark the centre O with 📍.</li><li>Open the compass to the radius and go round.</li><li>Check it: draw a diameter with the ruler and measure it.</li></ol>");
        else body.innerHTML = L3(
          "<p>Fes una <b>flor de 6 pètals</b> 🌸</p><ol><li>Dibuixa una circumferència de 3 cm de radi.</li><li>Sense obrir ni tancar el compàs, punxa en un punt de la circumferència i fes un arc per dins.</li><li>Punxa on l'arc talla la circumferència i fes-ne un altre.</li><li>Repeteix fins a tornar al principi.</li><li>Repassa els pètals amb colors!</li></ol>",
          "<p>Haz una <b>flor de 6 pétalos</b> 🌸</p><ol><li>Dibuja una circunferencia de 3 cm de radio.</li><li>Sin abrir ni cerrar el compás, pincha en un punto de la circunferencia y haz un arco por dentro.</li><li>Pincha donde el arco corta la circunferencia y haz otro.</li><li>Repite hasta volver al principio.</li><li>¡Repasa los pétalos con colores!</li></ol>",
          "<p>Make a <b>6-petal flower</b> 🌸</p><ol><li>Draw a circle with a 3 cm radius.</li><li>Without opening or closing the compass, put the needle on a point of the circle and draw an arc inside it.</li><li>Put the needle where the arc crosses the circle and draw another.</li><li>Repeat until you get back to the start.</li><li>Go over the petals in colour!</li></ol>");
      }
      gen();
    }
    if (kind === "tri") triTasks(task);
    else if (kind === "circ") circTasks(task);
    else task.innerHTML = "<h4>🎯 " + L3("Repte", "Reto", "Challenge") + "</h4>" + L3(
      "<p>Construeix un <b>quadrat de 5 cm</b> de costat. Després, un <b>rectangle de 7 cm × 4 cm</b>.</p><ol><li>Amb el regle, dibuixa la base AB.</li><li>Posa l'escaire damunt de la base amb l'angle recte en A i traça la perpendicular.</li><li>Amb el compàs, marca D a la perpendicular.</li><li>Busca C amb dos arcs (des de B i des de D) i uneix-lo.</li></ol>",
      "<p>Construye un <b>cuadrado de 5 cm</b> de lado. Después, un <b>rectángulo de 7 cm × 4 cm</b>.</p><ol><li>Con la regla, dibuja la base AB.</li><li>Pon la escuadra sobre la base con el ángulo recto en A y traza la perpendicular.</li><li>Con el compás, marca D en la perpendicular.</li><li>Busca C con dos arcos (desde B y desde D) y únelo.</li></ol>",
      "<p>Build a <b>5 cm square</b>. Then a <b>7 cm × 4 cm rectangle</b>.</p><ol><li>With the ruler, draw the base AB.</li><li>Put the set square on the base with the right angle at A and draw the perpendicular.</li><li>With the compass, mark D on the perpendicular.</li><li>Find C with two arcs (from B and from D) and join it up.</li></ol>");
    h("p", { class: "w-hint", style: "margin:0" }, lay.side, L3("🧲 Amb l'imant encés, les eines s'enganxen als punts, on es tallen les línies i als centímetres exactes.", "🧲 Con el imán encendido, las herramientas se enganchan a los puntos, donde se cortan las líneas y a los centímetros exactos.", "🧲 With the magnet on, the tools snap to points, to where lines cross and to whole centimetres."));
    render();
  };

  /* =====================================================
     REPRODUCTOR DE CONSTRUCCIONS (pas a pas)
     ===================================================== */
  function ease(t) { return t < .5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2; }
  function tween(dur, f, tok) {
    return new Promise(function (res) {
      var t0 = performance.now();
      function fr(now) {
        if (tok.dead) { res(false); return; }
        var t = Math.min(1, (now - t0) / dur); f(ease(t));
        if (t < 1) requestAnimationFrame(fr); else res(true);
      }
      requestAnimationFrame(fr);
    });
  }
  function wait(ms, tok) { return tween(ms, function () {}, tok); }

  function Player(w, cols, rows, setup) {
    var lay = layout(w), B = board(lay.wrap, cols, rows), svg = B.svg;
    var gFill = sv("g", {}, svg), gStat = sv("g", {}, svg), gTmp = sv("g", {}, svg), gTools = sv("g", {}, svg);
    var ruler = new Ruler(gTools, 15, false), sq = new SetSq(gTools, false), prot = new Prot(gTools), comp = new Compass(gTools, false);
    ruler.show(false); comp.show(false); sq.show(false); prot.show(false);
    var pencil = sv("text", { style: "font-size:30px;display:none" }, gTools, "✏️");
    var ctl = h("div", { class: "panel" }, lay.side);
    var getParams = setup(ctl, function () { reset(); });
    var dots = h("div", { class: "steps" }, lay.side);
    var txt = h("div", { class: "step-text" }, lay.side);
    var tools = h("div", { class: "tools" }, w);
    btn(tools, "⏮ " + L3("Comença", "Empieza", "Start"), "ghost", function () { goTo(0); });
    var bPrev = btn(tools, "◀ " + L3("Anterior", "Anterior", "Back"), "ghost", function () { goTo(cur - 1); });
    var bNext = btn(tools, L3("Següent pas", "Siguiente paso", "Next step") + " ▶", "", function () { goTo(cur + 1, true); });
    var bAll = btn(tools, "⏩ " + L3("Tot seguit", "Todo seguido", "Play all"), "ghost", playAll);
    var plan = null, cur = 0, tok = { dead: false };

    function drawItem(it) {
      if (it.t === "seg") sv("line", { x1: it.a.x, y1: it.a.y, x2: it.b.x, y2: it.b.y, style: it.thin ? "stroke:#94a3b8;stroke-width:2.4;stroke-linecap:round" : "stroke:var(--ink);stroke-width:4;stroke-linecap:round" }, gStat);
      else if (it.t === "arc") sv("path", { d: arcD(it.c, it.r, it.a0, it.a1), style: "fill:none;stroke:var(--c);stroke-width:2.8;stroke-linecap:round" }, gStat);
      else if (it.t === "pt") {
        var g = sv("g", { class: "pop" }, gStat);
        sv("circle", { cx: it.p.x, cy: it.p.y, r: it.aux ? 5 : 7, style: "fill:" + (it.aux ? "#94a3b8" : "var(--ink)") + ";stroke:var(--paper);stroke-width:2" }, g);
        var lp = add(it.p, it.off || P(12, -12));
        sv("text", { x: lp.x, y: lp.y + 6, "text-anchor": "middle", class: "lab " + (it.aux ? "sm muted" : "big") }, g, it.label);
      } else if (it.t === "fill") sv("polygon", { points: ptsAttr(it.pts), class: "pop", style: "fill:var(--c);fill-opacity:.22" }, gFill);
      else if (it.t === "right") rightMark(gStat, it.v, it.a, it.b, 16);
      else if (it.t === "mk") {
        var gm = sv("g", { class: "pop" }, gStat), dq = unit(sub(it.p, it.c)), tq = add(it.p, mul(dq, 24));
        sv("circle", { cx: it.p.x, cy: it.p.y, r: 6, style: "fill:#dc2626;stroke:var(--paper);stroke-width:2" }, gm);
        if (it.text) sv("text", { x: tq.x, y: tq.y + 6, "text-anchor": "middle", class: "lab", style: "fill:#dc2626" }, gm, it.text);
      } else if (it.t === "ang") {
        var ga = sv("g", { class: "pop" }, gStat);
        angleMark(ga, it.v, it.a, it.b, 30);
        var bis = unit(add(unit(sub(it.a, it.v)), unit(sub(it.b, it.v)))), qa = add(it.v, mul(bis, 54));
        sv("text", { x: qa.x, y: qa.y + 6, "text-anchor": "middle", class: "lab sm amber" }, ga, it.text);
      }
      else if (it.t === "len") { var gl = pill(gStat, it.p.x, it.p.y, it.text); gl.setAttribute("class", "pop"); }
      else if (it.t === "disc") sv("circle", { cx: it.c.x, cy: it.c.y, r: it.r, class: "pop", style: "fill:var(--c);fill-opacity:.2" }, gFill);
      else if (it.t === "petal") sv("path", { d: "M" + it.a.x + " " + it.a.y + "A" + it.r + " " + it.r + " 0 0 0 " + it.b.x + " " + it.b.y + "A" + it.r + " " + it.r + " 0 0 0 " + it.a.x + " " + it.a.y + "Z", class: "pop", style: "fill:" + it.col + ";fill-opacity:.6;stroke:none" }, gFill);
      else if (it.t === "rseg") sv("line", { x1: it.a.x, y1: it.a.y, x2: it.b.x, y2: it.b.y, class: "pop", style: "stroke:" + it.col + ";stroke-width:4;stroke-linecap:round" }, gStat);
      // "cpos" (posar el compàs) no deixa cap traç
    }
    function staticTo(n) {
      clear(gFill); clear(gStat); clear(gTmp);
      for (var i = 0; i < n; i++) plan.steps[i].acts.forEach(function (a) { drawItem(a.t === "ruler" || a.t === "square" ? { t: "seg", a: a.a, b: a.b, thin: a.thin } : a.t === "prot" ? { t: "mk", p: a.mark, c: a.c, text: i === n - 1 ? a.text : "" } : a); });
    }
    function rulerPose(a, b) {
      // el cos del regle queda a la banda contrària de la figura
      var ang = Math.atan2(b.y - a.y, b.x - a.x), d = dirv(ang), n = P(-d.y, d.x);
      if (dot(sub(plan.center, a), n) > 0) return { o: b, ang: ang + PI };
      return { o: a, ang: ang };
    }
    async function animAct(a, t) {
      if (a.t === "prot") {
        ruler.show(false); comp.show(false); sq.show(false);
        var p0 = add(a.c, P(0, 70));
        prot.set(p0.x, p0.y); prot.show(true);
        if (!await tween(700, function (k) { var q = add(p0, mul(sub(a.c, p0), k)); prot.set(q.x, q.y); }, t)) return false;
        if (!await wait(300, t)) return false;
        drawItem({ t: "mk", p: a.mark, c: a.c, text: a.text });
        return wait(700, t);
      }
      if (a.t === "square") {
        // l'escaire es posa damunt de la base amb l'angle recte en a; el llapis puja per la vora
        ruler.show(false); comp.show(false);
        var s0 = add(a.a, P(3 * U, 2 * U));
        sq.set(s0.x, s0.y, 0); sq.show(true);
        if (!await tween(700, function (k) { var q = add(s0, mul(sub(a.a, s0), k)); sq.set(q.x, q.y, 0); }, t)) return false;
        var lnS = sv("line", { x1: a.a.x, y1: a.a.y, x2: a.a.x, y2: a.a.y, style: "stroke:#94a3b8;stroke-width:2.4;stroke-linecap:round" }, gTmp);
        pencil.style.display = "";
        var okS = await tween(Math.max(500, dist(a.a, a.b) * 2.2), function (k) {
          var q = add(a.a, mul(sub(a.b, a.a), k));
          lnS.setAttribute("x2", q.x); lnS.setAttribute("y2", q.y);
          pencil.setAttribute("x", q.x - 26); pencil.setAttribute("y", q.y + 2);
        }, t);
        pencil.style.display = "none";
        if (!okS) return false;
        gTmp.removeChild(lnS); drawItem({ t: "seg", a: a.a, b: a.b, thin: true });
        return true;
      }
      if (a.t === "ruler") {
        comp.show(false); sq.show(false); prot.show(false);
        var pose = rulerPose(a.a, a.b), was = ruler.g.style.display !== "none";
        var x0 = was ? ruler.x : pose.o.x, y0 = was ? ruler.y : pose.o.y + 40, g0 = was ? ruler.ang : pose.ang;
        var dg = pose.ang - g0; while (dg > PI) dg -= 2 * PI; while (dg < -PI) dg += 2 * PI;
        ruler.show(true);
        if (!await tween(was ? 650 : 400, function (k) { ruler.set(x0 + (pose.o.x - x0) * k, y0 + (pose.o.y - y0) * k, g0 + dg * k); }, t)) return false;
        var ln = sv("line", { x1: a.a.x, y1: a.a.y, x2: a.a.x, y2: a.a.y, style: a.thin ? "stroke:#94a3b8;stroke-width:2.4;stroke-linecap:round" : "stroke:var(--ink);stroke-width:4;stroke-linecap:round" }, gTmp);
        pencil.style.display = "";
        var ok = await tween(Math.max(500, dist(a.a, a.b) * 2.2), function (k) {
          var q = add(a.a, mul(sub(a.b, a.a), k));
          ln.setAttribute("x2", q.x); ln.setAttribute("y2", q.y);
          pencil.setAttribute("x", q.x - 3); pencil.setAttribute("y", q.y + 2);
        }, t);
        pencil.style.display = "none";
        if (!ok) return false;
        gTmp.removeChild(ln); drawItem({ t: "seg", a: a.a, b: a.b, thin: a.thin });
        return true;
      }
      if (a.t === "arc") {
        ruler.show(false); sq.show(false); prot.show(false);
        var vis = comp.g.style.display !== "none";
        var c0 = vis ? comp.c : add(a.c, P(0, -30)), rr0 = vis ? comp.r : a.r * .3, an0 = vis ? comp.ang : a.a0;
        var da = a.a0 - an0; while (da > PI) da -= 2 * PI; while (da < -PI) da += 2 * PI;
        comp.show(true);
        if (!await tween(700, function (k) { comp.set(add(c0, mul(sub(a.c, c0), k)), rr0 + (a.r - rr0) * k, an0 + da * k); comp.autoSide(B.W, B.H); }, t)) return false;
        var path = sv("path", { style: "fill:none;stroke:var(--c);stroke-width:2.8;stroke-linecap:round" }, gTmp);
        if (!await tween(Math.max(600, Math.abs(a.a1 - a.a0) * 500), function (k) {
          var an = a.a0 + (a.a1 - a.a0) * k; comp.set(a.c, a.r, an); path.setAttribute("d", arcD(a.c, a.r, a.a0, an));
        }, t)) return false;
        gTmp.removeChild(path); drawItem(a);
        return true;
      }
      if (a.t === "cpos") {
        // el compàs es col·loca: punxa en a.c i obertura a.r (sense dibuixar)
        ruler.show(false); sq.show(false); prot.show(false);
        var vis2 = comp.g.style.display !== "none";
        var q0 = vis2 ? comp.c : add(a.c, P(0, -30)), qr0 = vis2 ? comp.r : a.r * .3, qa0 = vis2 ? comp.ang : a.ang;
        var dq = a.ang - qa0; while (dq > PI) dq -= 2 * PI; while (dq < -PI) dq += 2 * PI;
        comp.show(true);
        if (!await tween(900, function (k) { comp.set(add(q0, mul(sub(a.c, q0), k)), qr0 + (a.r - qr0) * k, qa0 + dq * k); comp.autoSide(B.W, B.H); }, t)) return false;
        return wait(400, t);
      }
      if (a.t === "fill" || a.t === "disc" || a.t === "petal") { ruler.show(false); comp.show(false); sq.show(false); prot.show(false); }
      drawItem(a);
      return wait(a.t === "pt" ? 350 : 250, t);
    }
    function paint() {
      plan = plan || setup.plan(getParams());
      var n = plan.steps.length;
      clear(dots);
      for (var i = 1; i <= n; i++) h("span", { class: i < cur ? "done" : i === cur ? "cur" : "" }, dots, String(i));
      var s = cur === 0 ? plan.intro() : plan.steps[cur - 1].text();
      txt.innerHTML = s;
      bPrev.disabled = cur === 0; bNext.disabled = cur >= n;
    }
    async function goTo(n, animate) {
      if (!plan) plan = setup.plan(getParams());
      n = clamp(n, 0, plan.steps.length);
      tok.dead = true; tok = { dead: false };
      var t = tok;
      cur = n; paint();
      if (!animate || n === 0) { staticTo(n); ruler.show(false); comp.show(false); sq.show(false); prot.show(false); pencil.style.display = "none"; return true; }
      staticTo(n - 1);
      for (var i = 0; i < plan.steps[n - 1].acts.length; i++) if (!await animAct(plan.steps[n - 1].acts[i], t)) return false;
      if (n === plan.steps.length && plan.happy) party();
      return true;
    }
    async function playAll() {
      if (!plan) plan = setup.plan(getParams());
      if (cur >= plan.steps.length) await goTo(0);
      while (cur < plan.steps.length) {
        if (!await goTo(cur + 1, true)) return;
        if (!await wait(900, tok)) return;
      }
    }
    function reset() { plan = setup.plan(getParams()); goTo(0); }
    reset();
    onLang(function () { plan = setup.plan(getParams()); paint(); comp.relabel(); });
    return { B: B };
  }
  function slider(box, label, min, max, val, onCh, step, unit) {
    var un = unit || " cm";
    var row = h("label", { class: "sl" }, box, "<span>" + label + "</span>");
    var inp = h("input", { type: "range", min: min, max: max, step: step || 1, value: val }, row);
    var out = h("output", {}, row, val + un);
    inp.addEventListener("input", function () { out.textContent = inp.value + un; onCh(); });
    return function () { return +inp.value; };
  }

  /* ---------- 2. construcció d'un triangle ---------- */
  W["build-tri"] = function (w) {
    var mode = "sss";
    var setup = function (box, onCh) {
      var seg = h("div", { class: "seg-ctl", style: "flex-wrap:wrap" }, box);
      var M = [["sss", L3("3 costats", "3 lados", "3 sides")], ["sas", L3("2 costats i 1 angle", "2 lados y 1 ángulo", "2 sides, 1 angle")], ["asa", L3("1 costat i 2 angles", "1 lado y 2 ángulos", "1 side, 2 angles")]];
      var mb = M.map(function (m) { var b = h("button", { type: "button" }, seg, m[1]); b.addEventListener("click", function () { mode = m[0]; sync(); onCh(); }); return b; });
      var sl = h("div", { class: "sliders", style: "margin-top:10px" }, box);
      var rows = {};
      function row(k) { rows[k] = h("div", {}, sl); return rows[k]; }
      var c = slider(row("c"), "c", 3, 9, 7, onCh), b = slider(row("b"), "b", 2, 8, 5, onCh), a = slider(row("a"), "a", 2, 9, 6, onCh);
      var A = slider(row("A"), "Â", 20, 150, 60, onCh, 5, "°"), Bn = slider(row("B"), "B̂", 20, 140, 50, onCh, 5, "°");
      var SHOW = { sss: ["c", "b", "a"], sas: ["c", "b", "A"], asa: ["c", "A", "B"] };
      function sync() {
        mb.forEach(function (b, i) { b.classList.toggle("on", M[i][0] === mode); });
        Object.keys(rows).forEach(function (k) { rows[k].style.display = SHOW[mode].indexOf(k) < 0 ? "none" : ""; });
      }
      sync();
      return function () { return { a: a(), b: b(), c: c(), A: A(), B: Bn() }; };
    };
    function T3(va, es, en) { return function () { return T(va, es, en); }; }
    function finish(A, Bp, C, extra) {
      var info = triInfo([A, Bp, C]), cen = centroid([A, Bp, C]);
      function lp(p1, p2) { var m = mid(p1, p2); return add(m, mul(unit(sub(m, cen)), 26)); }
      function cm(p1, p2) { var d = dist(p1, p2) / U; return (Math.abs(d - Math.round(d)) < .05 ? String(Math.round(d)) : fmt(d)) + " cm"; }
      return { text: function () { return T("🎉 Ja tenim el triangle! És <b>" + TN(SIDE_N[info.sk]).toLowerCase() + "</b> i <b>" + TN(ANG_N[info.ak]).toLowerCase() + "</b>.", "🎉 ¡Ya tenemos el triángulo! Es <b>" + TN(SIDE_N[info.sk]).toLowerCase() + "</b> y <b>" + TN(ANG_N[info.ak]).toLowerCase() + "</b>.", "🎉 There's our triangle! It's <b>" + TN(SIDE_N[info.sk]).toLowerCase() + "</b> and <b>" + TN(ANG_N[info.ak]).toLowerCase() + "</b>."); },
        acts: [{ t: "fill", pts: [A, Bp, C] }, { t: "len", p: lp(A, Bp), text: "c = " + cm(A, Bp) }, { t: "len", p: lp(A, C), text: "b = " + cm(A, C) }, { t: "len", p: lp(Bp, C), text: "a = " + cm(Bp, C) }].concat(extra || []) };
    }
    function base(c) {
      return { text: function () { return T("Amb el <b>regle</b>, dibuixem el costat <b>c = " + c + " cm</b>. Els seus extrems són els vèrtexs <b>A</b> i <b>B</b>.", "Con la <b>regla</b>, dibujamos el lado <b>c = " + c + " cm</b>. Sus extremos son los vértices <b>A</b> y <b>B</b>.", "With the <b>ruler</b>, we draw side <b>c = " + c + " cm</b>. Its ends are vertices <b>A</b> and <b>B</b>."); } };
    }
    function place(xs, hgt) { var mn = Math.min.apply(null, xs), mx = Math.max.apply(null, xs); return { x0: 8 - (mn + mx) / 2, y0: Math.min(10.4, 6.4 + hgt / 2) }; }

    /* 2 costats i l'angle que formen (amb el transportador) */
    function planSAS(p) {
      var c = p.c, b = p.b, al = p.A, ra = al * PI / 180, cx = b * Math.cos(ra), hC = b * Math.sin(ra);
      var o = place([0, c, cx], hC), A = P(o.x0 * U, o.y0 * U), Bp = P((o.x0 + c) * U, o.y0 * U);
      var dA = P(Math.cos(ra), -Math.sin(ra)), C = add(A, mul(dA, b * U)), Mk = add(A, mul(dA, PR - 4));
      var s1 = base(c); s1.acts = [{ t: "ruler", a: A, b: Bp }, { t: "pt", p: A, label: "A", off: P(-14, 22) }, { t: "pt", p: Bp, label: "B", off: P(14, 22) }];
      var steps = [s1,
        { text: function () { return T("Posem el <b>transportador</b> amb el centre en <b>A</b> i la línia del 0° damunt del costat AB. Fem una marca als <b>" + al + "°</b>.", "Ponemos el <b>transportador</b> con el centro en <b>A</b> y la línea del 0° encima del lado AB. Hacemos una marca en los <b>" + al + "°</b>.", "We place the <b>protractor</b> with its centre on <b>A</b> and the 0° line along side AB. We make a mark at <b>" + al + "°</b>."); },
          acts: [{ t: "prot", c: A, mark: Mk, text: al + "°" }] },
        { text: function () { return T("Amb el regle, tracem una línia des d'<b>A</b> que passe per la marca i hi mesurem <b>b = " + b + " cm</b>. Ací hi ha el vèrtex <b>C</b>.", "Con la regla, trazamos una línea desde <b>A</b> que pase por la marca y medimos <b>b = " + b + " cm</b>. Aquí está el vértice <b>C</b>.", "With the ruler, we draw a line from <b>A</b> through the mark and measure <b>b = " + b + " cm</b> along it. That's vertex <b>C</b>."); },
          acts: [{ t: "ruler", a: A, b: C }, { t: "pt", p: C, label: "C", off: P(0, -22) }] },
        { text: T3("Amb el regle, unim <b>C</b> amb <b>B</b>.", "Con la regla, unimos <b>C</b> con <b>B</b>.", "With the ruler, we join <b>C</b> to <b>B</b>."),
          acts: [{ t: "ruler", a: Bp, b: C }] },
        finish(A, Bp, C, [{ t: "ang", v: A, a: Bp, b: C, text: al + "°" }])];
      return { steps: steps, happy: true, center: centroid([A, Bp, C]),
        intro: function () { return T("Volem un triangle amb els costats <b>c = " + c + " cm</b> i <b>b = " + b + " cm</b>, i l'angle <b>Â = " + al + "°</b> entre els dos. Necessitem regle i <b>transportador</b>!", "Queremos un triángulo con los lados <b>c = " + c + " cm</b> y <b>b = " + b + " cm</b>, y el ángulo <b>Â = " + al + "°</b> entre los dos. ¡Necesitamos regla y <b>transportador</b>!", "We want a triangle with sides <b>c = " + c + " cm</b> and <b>b = " + b + " cm</b>, and angle <b>Â = " + al + "°</b> between them. We need a ruler and a <b>protractor</b>!"); } };
    }

    /* 1 costat i els 2 angles dels seus extrems (amb el transportador) */
    function planASA(p) {
      var c = p.c, al = p.A, be = p.B, ra = al * PI / 180, rb = be * PI / 180, ok = al + be < 180;
      var AC = ok ? c * Math.sin(rb) / Math.sin(ra + rb) : 0, BC = ok ? c * Math.sin(ra) / Math.sin(ra + rb) : 0;
      var dA = P(Math.cos(ra), -Math.sin(ra)), dB = P(-Math.cos(rb), -Math.sin(rb));
      var LA = ok ? Math.min(AC + 1.2, 13) : 6, LB = ok ? Math.min(BC + 1.2, 13) : 6;
      var hC = ok ? AC * Math.sin(ra) : 6;
      var o = place([0, c, ok ? AC * Math.cos(ra) : c / 2], Math.min(hC, 9.6)), A = P(o.x0 * U, o.y0 * U), Bp = P((o.x0 + c) * U, o.y0 * U);
      var C = ok ? add(A, mul(dA, AC * U)) : null;
      var s1 = base(c); s1.acts = [{ t: "ruler", a: A, b: Bp }, { t: "pt", p: A, label: "A", off: P(-14, 22) }, { t: "pt", p: Bp, label: "B", off: P(14, 22) }];
      var steps = [s1,
        { text: function () { return T("Posem el <b>transportador</b> amb el centre en <b>A</b> i el 0° damunt d'AB. Marquem <b>" + al + "°</b> i tracem una línia des d'A que passe per la marca.", "Ponemos el <b>transportador</b> con el centro en <b>A</b> y el 0° encima de AB. Marcamos <b>" + al + "°</b> y trazamos una línea desde A que pase por la marca.", "We place the <b>protractor</b> with its centre on <b>A</b> and 0° along AB. We mark <b>" + al + "°</b> and draw a line from A through the mark."); },
          acts: [{ t: "prot", c: A, mark: add(A, mul(dA, PR - 4)), text: al + "°" }, { t: "ruler", a: A, b: add(A, mul(dA, LA * U)), thin: true }] },
        { text: function () { return T("Ara posem el transportador en <b>B</b>, amb el 0° damunt de BA (llegim l'altra escala). Marquem <b>" + be + "°</b> i tracem una altra línia.", "Ahora ponemos el transportador en <b>B</b>, con el 0° encima de BA (leemos la otra escala). Marcamos <b>" + be + "°</b> y trazamos otra línea.", "Now we put the protractor on <b>B</b>, with 0° along BA (we read the other scale). We mark <b>" + be + "°</b> and draw another line."); },
          acts: [{ t: "prot", c: Bp, mark: add(Bp, mul(dB, PR - 4)), text: be + "°" }, { t: "ruler", a: Bp, b: add(Bp, mul(dB, LB * U)), thin: true }] }
      ];
      if (!ok) steps.push({ text: T3("😮 <b>Les línies no es tallen!</b> Els dos angles sumen " + (al + be) + "°, i en un triangle els tres angles sumen 180°. Fes-los més menuts.", "😮 <b>¡Las líneas no se cortan!</b> Los dos ángulos suman " + (al + be) + "°, y en un triángulo los tres ángulos suman 180°. Hazlos más pequeños.", "😮 <b>The lines don't meet!</b> The two angles add up to " + (al + be) + "°, and the three angles of a triangle add up to 180°. Make them smaller."), acts: [] });
      else {
        steps.push({ text: T3("On es tallen les dues línies hi ha el tercer vèrtex: <b>C</b>. Repassem els costats AC i BC.", "Donde se cortan las dos líneas está el tercer vértice: <b>C</b>. Repasamos los lados AC y BC.", "Where the two lines meet is the third vertex: <b>C</b>. We go over sides AC and BC."),
          acts: [{ t: "pt", p: C, label: "C", off: P(0, -22) }, { t: "ruler", a: A, b: C }, { t: "ruler", a: Bp, b: C }] });
        steps.push(finish(A, Bp, C, [{ t: "ang", v: A, a: Bp, b: C, text: al + "°" }, { t: "ang", v: Bp, a: A, b: C, text: be + "°" }]));
      }
      return { steps: steps, happy: ok, center: ok ? centroid([A, Bp, C]) : P((A.x + Bp.x) / 2, A.y - 100),
        intro: function () { return T("Volem un triangle amb el costat <b>c = " + c + " cm</b> i els angles <b>Â = " + al + "°</b> i <b>B̂ = " + be + "°</b> als seus extrems. Necessitem regle i <b>transportador</b>!", "Queremos un triángulo con el lado <b>c = " + c + " cm</b> y los ángulos <b>Â = " + al + "°</b> y <b>B̂ = " + be + "°</b> en sus extremos. ¡Necesitamos regla y <b>transportador</b>!", "We want a triangle with side <b>c = " + c + " cm</b> and angles <b>Â = " + al + "°</b> and <b>B̂ = " + be + "°</b> at its ends. We need a ruler and a <b>protractor</b>!"); } };
    }
    setup.plan = function (p) { return mode === "sas" ? planSAS(p) : mode === "asa" ? planASA(p) : planSSS(p); };
    function planSSS(p) {
      var a = p.a, b = p.b, c = p.c, x0 = 8 - c / 2;
      var ok = a + b > c && a + c > b && b + c > a;
      var xC = (b * b - a * a + c * c) / (2 * c), hC = ok ? Math.sqrt(Math.max(0, b * b - xC * xC)) : 9, y0 = Math.min(10.4, 6.4 + hC / 2);
      var A = P(x0 * U, y0 * U), Bp = P((x0 + c) * U, y0 * U);
      var C = ok ? P((x0 + xC) * U, (y0 - Math.sqrt(Math.max(0, b * b - xC * xC))) * U) : null;
      var tA = ok ? Math.atan2(C.y - A.y, C.x - A.x) : -PI / 2, tB = ok ? Math.atan2(C.y - Bp.y, C.x - Bp.x) : -PI / 2;
      var spA = ok ? .42 : 1.2, spB = ok ? .42 : 1.2;
      if (!ok) { tA = -PI / 2 + .2; tB = -PI / 2 - .2; }
      var steps = [
        { text: function () { return T("Amb el <b>regle</b>, dibuixem el costat <b>c = " + c + " cm</b>. Els seus extrems són els vèrtexs <b>A</b> i <b>B</b>.", "Con la <b>regla</b>, dibujamos el lado <b>c = " + c + " cm</b>. Sus extremos son los vértices <b>A</b> y <b>B</b>.", "With the <b>ruler</b>, we draw side <b>c = " + c + " cm</b>. Its ends are vertices <b>A</b> and <b>B</b>."); },
          acts: [{ t: "ruler", a: A, b: Bp }, { t: "pt", p: A, label: "A", off: P(-14, 22) }, { t: "pt", p: Bp, label: "B", off: P(14, 22) }] },
        { text: function () { return T("Obrim el <b>compàs</b> " + b + " cm (la mida de b). Punxem en <b>A</b> i fem un arc.", "Abrimos el <b>compás</b> " + b + " cm (la medida de b). Pinchamos en <b>A</b> y hacemos un arco.", "We open the <b>compass</b> to " + b + " cm (length b). Needle on <b>A</b>, and we draw an arc."); },
          acts: [{ t: "arc", c: A, r: b * U, a0: tA - spA, a1: tA + spA }] },
        { text: function () { return T("Ara obrim el compàs " + a + " cm (la mida de a). Punxem en <b>B</b> i fem un altre arc.", "Ahora abrimos el compás " + a + " cm (la medida de a). Pinchamos en <b>B</b> y hacemos otro arco.", "Now we open the compass to " + a + " cm (length a). Needle on <b>B</b>, and we draw another arc."); },
          acts: [{ t: "arc", c: Bp, r: a * U, a0: tB + spB, a1: tB - spB }] }
      ];
      if (!ok) steps.push({ text: function () { return T("😮 <b>Els arcs no es tallen!</b> Amb aquestes mides no es pot fer un triangle: el costat més llarg és massa llarg. Canvia les mides.", "😮 <b>¡Los arcos no se cortan!</b> Con estas medidas no se puede hacer un triángulo: el lado más largo es demasiado largo. Cambia las medidas.", "😮 <b>The arcs don't cross!</b> With these lengths there's no triangle: the longest side is too long. Change the lengths."); }, acts: [] });
      else {
        var info = triInfo([A, Bp, C]);
        steps.push({ text: function () { return T("On es tallen els dos arcs hi ha el tercer vèrtex: <b>C</b>.", "Donde se cortan los dos arcos está el tercer vértice: <b>C</b>.", "Where the two arcs cross is the third vertex: <b>C</b>."); },
          acts: [{ t: "pt", p: C, label: "C", off: P(0, -22) }] });
        steps.push({ text: function () { return T("Amb el regle, unim <b>C</b> amb <b>A</b> i <b>C</b> amb <b>B</b>.", "Con la regla, unimos <b>C</b> con <b>A</b> y <b>C</b> con <b>B</b>.", "With the ruler, we join <b>C</b> to <b>A</b> and <b>C</b> to <b>B</b>."); },
          acts: [{ t: "ruler", a: A, b: C }, { t: "ruler", a: Bp, b: C }] });
        var cen = centroid([A, Bp, C]);
        function lp(p1, p2) { var m = mid(p1, p2); return add(m, mul(unit(sub(m, cen)), 26)); }
        steps.push({ text: function () { return T("🎉 Ja tenim el triangle! És <b>" + TN(SIDE_N[info.sk]).toLowerCase() + "</b> i <b>" + TN(ANG_N[info.ak]).toLowerCase() + "</b>.", "🎉 ¡Ya tenemos el triángulo! Es <b>" + TN(SIDE_N[info.sk]).toLowerCase() + "</b> y <b>" + TN(ANG_N[info.ak]).toLowerCase() + "</b>.", "🎉 There's our triangle! It's <b>" + TN(SIDE_N[info.sk]).toLowerCase() + "</b> and <b>" + TN(ANG_N[info.ak]).toLowerCase() + "</b>."); },
          acts: [{ t: "fill", pts: [A, Bp, C] }, { t: "len", p: lp(A, Bp), text: "c = " + c + " cm" }, { t: "len", p: lp(A, C), text: "b = " + b + " cm" }, { t: "len", p: lp(Bp, C), text: "a = " + a + " cm" }] });
      }
      return {
        steps: steps, happy: ok, center: ok ? centroid([A, Bp, C]) : P(A.x + c * U / 2, A.y - 100),
        intro: function () { return T("Volem un triangle amb els costats <b>a = " + a + " cm</b>, <b>b = " + b + " cm</b> i <b>c = " + c + " cm</b>. Prem «Següent pas»!", "Queremos un triángulo con los lados <b>a = " + a + " cm</b>, <b>b = " + b + " cm</b> y <b>c = " + c + " cm</b>. ¡Pulsa «Siguiente paso»!", "We want a triangle with sides <b>a = " + a + " cm</b>, <b>b = " + b + " cm</b> and <b>c = " + c + " cm</b>. Press “Next step”!"); }
      };
    }
    Player(w, 16, 12, setup);
  };

  /* ---------- 4. construcció de quadrats i rectangles ---------- */
  W["build-quad"] = function (w) {
    var shape = "sq";
    var setup = function (box, onCh) {
      var seg = h("div", { class: "seg-ctl" }, box);
      var bs = h("button", { type: "button", class: "on" }, seg, L3("Quadrat", "Cuadrado", "Square"));
      var br = h("button", { type: "button" }, seg, L3("Rectangle", "Rectángulo", "Rectangle"));
      var sl = h("div", { class: "sliders", style: "margin-top:10px" }, box);
      var rowB = h("div", {}, sl), rowH = h("div", {}, sl);
      var base = slider(rowB, L3("base", "base", "base"), 3, 8, 5, onCh), alt = slider(rowH, L3("alt.", "alt.", "ht."), 2, 7, 3, onCh);
      function sync() { bs.classList.toggle("on", shape === "sq"); br.classList.toggle("on", shape === "re"); rowH.style.display = shape === "sq" ? "none" : ""; rowB.querySelector("span").innerHTML = shape === "sq" ? L3("costat", "lado", "side") : L3("base", "base", "base"); }
      bs.addEventListener("click", function () { shape = "sq"; sync(); onCh(); });
      br.addEventListener("click", function () { shape = "re"; sync(); onCh(); });
      sync();
      return function () { var b = base(); return { w: b, h: shape === "sq" ? b : alt() }; };
    };
    setup.plan = function (p) {
      var sq = shape === "sq", wd = p.w, ht = p.h, x0 = Math.max(4, 8.5 - wd / 2), y0 = Math.min(10.4, 6.6 + ht / 2);
      var A = P(x0 * U, y0 * U), Bp = P((x0 + wd) * U, y0 * U), Dp = P(x0 * U, (y0 - ht) * U), C = P((x0 + wd) * U, (y0 - ht) * U);
      var top = P(x0 * U, (y0 - ht - 1) * U);
      var nm = sq ? T("quadrat", "cuadrado", "square") : T("rectangle", "rectángulo", "rectangle");
      var steps = [
        { text: function () { return T("Amb el regle, dibuixem la base <b>AB = " + wd + " cm</b>.", "Con la regla, dibujamos la base <b>AB = " + wd + " cm</b>.", "With the ruler, we draw the base <b>AB = " + wd + " cm</b>."); },
          acts: [{ t: "ruler", a: A, b: Bp }, { t: "pt", p: A, label: "A", off: P(-4, 24) }, { t: "pt", p: Bp, label: "B", off: P(12, 24) }] },
        { text: function () { return T("Ara necessitem una línia <b>perpendicular</b> a la base en A. Posem l'<b>escaire</b> damunt de la base, amb l'angle recte en <b>A</b>, i tracem la línia per la vora. Fa un <b>angle recte</b>! 📐", "Ahora necesitamos una línea <b>perpendicular</b> a la base en A. Ponemos la <b>escuadra</b> sobre la base, con el ángulo recto en <b>A</b>, y trazamos la línea por el borde. ¡Forma un <b>ángulo recto</b>! 📐", "Now we need a line <b>perpendicular</b> to the base at A. We put the <b>set square</b> on the base, with its right angle at <b>A</b>, and draw along its edge. It makes a <b>right angle</b>! 📐"); },
          acts: [{ t: "square", a: A, b: top }, { t: "right", v: A, a: Bp, b: top }] },
        { text: function () { return sq ? T("Obrim el compàs <b>" + ht + " cm</b> (el costat). Punxem en <b>A</b> i marquem el punt <b>D</b> a la perpendicular.", "Abrimos el compás <b>" + ht + " cm</b> (el lado). Pinchamos en <b>A</b> y marcamos el punto <b>D</b> en la perpendicular.", "We open the compass to <b>" + ht + " cm</b> (the side). Needle on <b>A</b>, we mark point <b>D</b> on the perpendicular.")
            : T("Obrim el compàs <b>" + ht + " cm</b> (l'altura). Punxem en <b>A</b> i marquem el punt <b>D</b> a la perpendicular.", "Abrimos el compás <b>" + ht + " cm</b> (la altura). Pinchamos en <b>A</b> y marcamos el punto <b>D</b> en la perpendicular.", "We open the compass to <b>" + ht + " cm</b> (the height). Needle on <b>A</b>, we mark point <b>D</b> on the perpendicular."); },
          acts: [{ t: "arc", c: A, r: ht * U, a0: -PI / 2 - .32, a1: -PI / 2 + .32 }, { t: "pt", p: Dp, label: "D", off: P(-20, -8) }] },
        { text: function () { return T("Busquem l'últim vèrtex. Amb obertura <b>" + ht + " cm</b>, punxem en <b>B</b> i fem un arc. Amb obertura <b>" + wd + " cm</b>, punxem en <b>D</b> i en fem un altre. Es tallen en <b>C</b>.", "Buscamos el último vértice. Con abertura <b>" + ht + " cm</b>, pinchamos en <b>B</b> y hacemos un arco. Con abertura <b>" + wd + " cm</b>, pinchamos en <b>D</b> y hacemos otro. Se cortan en <b>C</b>.", "Now the last vertex. With a <b>" + ht + " cm</b> opening, needle on <b>B</b>, draw an arc. With a <b>" + wd + " cm</b> opening, needle on <b>D</b>, draw another. They cross at <b>C</b>."); },
          acts: [{ t: "arc", c: Bp, r: ht * U, a0: -PI / 2 + .32, a1: -PI / 2 - .32 }, { t: "arc", c: Dp, r: wd * U, a0: -.3, a1: .3 }, { t: "pt", p: C, label: "C", off: P(18, -8) }] },
        { text: function () { return T("Unim <b>B</b> amb <b>C</b> i <b>C</b> amb <b>D</b>. 🎉 Ja tenim el " + nm + " de " + wd + " cm × " + ht + " cm, amb 4 angles rectes!", "Unimos <b>B</b> con <b>C</b> y <b>C</b> con <b>D</b>. 🎉 ¡Ya tenemos el " + nm + " de " + wd + " cm × " + ht + " cm, con 4 ángulos rectos!", "We join <b>B</b> to <b>C</b> and <b>C</b> to <b>D</b>. 🎉 There's our " + wd + " cm × " + ht + " cm " + nm + ", with 4 right angles!"); },
          acts: [{ t: "ruler", a: Bp, b: C }, { t: "ruler", a: Dp, b: C }, { t: "fill", pts: [A, Bp, C, Dp] }, { t: "right", v: Bp, a: A, b: C }, { t: "right", v: C, a: Bp, b: Dp }, { t: "right", v: Dp, a: C, b: A }] }
      ];
      return {
        steps: steps, happy: true, center: P((A.x + C.x) / 2, (A.y + C.y) / 2),
        intro: function () { return sq ? T("Construirem un <b>quadrat de " + wd + " cm</b> de costat. Prem «Següent pas»!", "Construiremos un <b>cuadrado de " + wd + " cm</b> de lado. ¡Pulsa «Siguiente paso»!", "We'll build a <b>square with " + wd + " cm sides</b>. Press “Next step”!")
          : T("Construirem un <b>rectangle de " + wd + " cm × " + ht + " cm</b>. Prem «Següent pas»!", "Construiremos un <b>rectángulo de " + wd + " cm × " + ht + " cm</b>. ¡Pulsa «Siguiente paso»!", "We'll build a <b>" + wd + " cm × " + ht + " cm rectangle</b>. Press “Next step”!"); }
      };
    };
    Player(w, 16, 12, setup);
  };

  /* =====================================================
     3. QUADRILÀTERS
     ===================================================== */
  var QN = {
    square: ["Quadrat", "Cuadrado", "Square"], rect: ["Rectangle", "Rectángulo", "Rectangle"], rhombus: ["Rombe", "Rombo", "Rhombus"], rhomboid: ["Romboide", "Romboide", "Parallelogram"],
    "trap-r": ["Trapezi rectangle", "Trapecio rectángulo", "Right trapezium"], "trap-i": ["Trapezi isòsceles", "Trapecio isósceles", "Isosceles trapezium"], "trap-e": ["Trapezi escalè", "Trapecio escaleno", "Scalene trapezium"], trapz: ["Trapezoide", "Trapezoide", "Irregular quadrilateral"]
  };
  var QG = { square: "par", rect: "par", rhombus: "par", rhomboid: "par", "trap-r": "trap", "trap-i": "trap", "trap-e": "trap", trapz: "trapz" };
  function quadInfo(p) {
    var S = [0, 1, 2, 3].map(function (i) { return sub(p[(i + 1) % 4], p[i]); });
    var L = S.map(len), Lr = L.map(function (x) { return r1(x / U); });
    function par(u, v) { return Math.abs(cross(u, v)) / ((len(u) * len(v)) || 1) < .02; }
    var pr = [par(S[0], S[2]), par(S[1], S[3])];
    var right = [0, 1, 2, 3].map(function (i) { var u = sub(p[(i + 3) % 4], p[i]), v = sub(p[(i + 1) % 4], p[i]); return Math.abs(dot(u, v)) / ((len(u) * len(v)) || 1) < .02; });
    var crossed = segSeg(p[0], p[1], p[2], p[3]).length > 0 || segSeg(p[1], p[2], p[3], p[0]).length > 0;
    var area = 0; for (var i = 0; i < 4; i++) area += cross(p[i], p[(i + 1) % 4]); area = Math.abs(area) / 2 / (U * U);
    var nr = right.filter(Boolean).length, allEq = Lr[0] === Lr[1] && Lr[1] === Lr[2] && Lr[2] === Lr[3], key;
    if (pr[0] && pr[1]) key = allEq ? (nr ? "square" : "rhombus") : (nr ? "rect" : "rhomboid");
    else if (pr[0] || pr[1]) { var legs = pr[0] ? [1, 3] : [0, 2]; key = nr ? "trap-r" : Lr[legs[0]] === Lr[legs[1]] ? "trap-i" : "trap-e"; }
    else key = "trapz";
    return { S: S, L: L, Lr: Lr, pr: pr, right: right, crossed: crossed, flat: area < .5, key: key };
  }
  var PAIR_C = ["#2563eb", "#f97316"];
  function drawQuad(g, px, info, opts) {
    clear(g);
    sv("polygon", { points: ptsAttr(px), style: "fill:var(--c-soft);fill-opacity:.9;stroke:none" }, g);
    var col = [0, 1, 2, 3].map(function (i) { return info.pr[i % 2] ? PAIR_C[i % 2] : "var(--ink)"; });
    for (var i = 0; i < 4; i++) sv("line", { x1: px[i].x, y1: px[i].y, x2: px[(i + 1) % 4].x, y2: px[(i + 1) % 4].y, style: "stroke:" + col[i] + ";stroke-width:5;stroke-linecap:round" }, g);
    if (info.crossed || info.flat) return;
    if (opts.marks) {
      // fletxes de paral·lelisme (les dues del parell apunten igual)
      [0, 1].forEach(function (k) {
        if (!info.pr[k]) return;
        var a = px[k], b = px[k + 1], c = px[k + 2], d = px[(k + 3) % 4];
        chevrons(g, a, b, k + 1, PAIR_C[k]);
        if (dot(sub(b, a), sub(c, d)) > 0) chevrons(g, d, c, k + 1, PAIR_C[k]); else chevrons(g, c, d, k + 1, PAIR_C[k]);
      });
      // costats iguals
      var groups = {}, n = 0;
      info.Lr.forEach(function (l, i) { (groups[l] = groups[l] || []).push(i); });
      Object.keys(groups).sort(function (a, b) { return a - b; }).forEach(function (k) {
        if (groups[k].length < 2) return; n++;
        groups[k].forEach(function (i) {
          var a = px[i], b = px[(i + 1) % 4], m = mid(a, b), d = unit(sub(b, a));
          var off = info.pr[i % 2] ? mul(d, -22) : P(0, 0);
          tickMarks(g, add(a, off), add(b, off), n, "var(--ink)");
        });
      });
      info.right.forEach(function (r, i) { if (r) rightMark(g, px[i], px[(i + 3) % 4], px[(i + 1) % 4], 18); });
    }
    if (opts.lengths) {
      var cen = centroid(px);
      for (var j = 0; j < 4; j++) {
        var a2 = px[j], b2 = px[(j + 1) % 4], m2 = mid(a2, b2), d2 = unit(sub(b2, a2)), nn = P(-d2.y, d2.x);
        if (dot(nn, sub(m2, cen)) < 0) nn = mul(nn, -1);
        var q = add(m2, mul(nn, 26));
        pill(g, q.x, q.y, fmt(info.L[j] / U) + " cm", col[j]);
      }
    }
  }

  W["quad-lab"] = function (w) {
    var lay = layout(w), B = board(lay.wrap, 16, 10);
    var gQ = sv("g", {}, B.svg), gPts = sv("g", {}, B.svg), magnet = true;
    var PRE = {
      square: [P(5, 8), P(10, 8), P(10, 3), P(5, 3)], rect: [P(3, 8), P(12, 8), P(12, 4), P(3, 4)], rhombus: [P(8, 9), P(11, 5), P(8, 1), P(5, 5)],
      rhomboid: [P(3, 8), P(10, 8), P(12, 3), P(5, 3)], "trap-r": [P(3, 8), P(11, 8), P(8, 3), P(3, 3)], "trap-i": [P(3, 8), P(13, 8), P(10, 3), P(6, 3)],
      "trap-e": [P(3, 8), P(12, 8), P(9, 3), P(4, 3)], trapz: [P(3, 8), P(11, 9), P(10, 3), P(5, 2)]
    };
    var pts = PRE.rhomboid.map(function (p) { return P(p.x, p.y); });
    var labs = [], hs = pts.map(function (p, i) {
      var g = handle(gPts);
      labs.push(sv("text", { "text-anchor": "middle", class: "lab big" }, gPts, "ABCD"[i]));
      draggable(B.svg, g, { move: function (q) {
        var x = q.x / U, y = q.y / U;
        if (magnet) { x = Math.round(x); y = Math.round(y); }
        pts[i] = P(clamp(x, .4, 15.6), clamp(y, .4, 9.6)); update();
      } });
      return g;
    });
    var pP = h("div", { class: "panel" }, lay.side), pN = h("div", { class: "panel" }, lay.side);
    var tools = h("div", { class: "tools" }, w);
    Object.keys(PRE).forEach(function (k) { btn(tools, L3(QN[k][0], QN[k][1], QN[k][2]), "small ghost", function () { pts = PRE[k].map(function (p) { return P(p.x, p.y); }); update(); }); });
    var bMag = btn(tools, "🧲 " + L3("Imant", "Imán", "Snap"), "small ghost on", function () { magnet = !magnet; bMag.classList.toggle("on", magnet); });
    var tree = w.closest(".unit").querySelector(".qtree"), last = "";
    function update() {
      var px = pxs(pts), info = quadInfo(px);
      drawQuad(gQ, px, info, { marks: true, lengths: true });
      hs.forEach(function (g, i) { g.place(px[i]); });
      var cen = centroid(px);
      labs.forEach(function (t, i) { var q = add(px[i], mul(unit(sub(px[i], cen)), 32)); t.setAttribute("x", q.x); t.setAttribute("y", q.y + 8); });
      var np = info.pr.filter(Boolean).length, key = info.crossed ? "x" : info.flat ? "f" : info.key;
      if (key + np + lang === last) return;
      last = key + np + lang;
      pP.innerHTML = "<h4>" + T("Costats paral·lels", "Lados paralelos", "Parallel sides") + "</h4>" + (info.crossed || info.flat ? "<p>—</p>" :
        "<p>" + (np === 2 ? "🟦🟧 " + T("<b>2 parells</b> de costats paral·lels", "<b>2 pares</b> de lados paralelos", "<b>2 pairs</b> of parallel sides")
          : np === 1 ? "🟦 " + T("<b>1 parell</b> de costats paral·lels", "<b>1 par</b> de lados paralelos", "<b>1 pair</b> of parallel sides")
            : "✖️ " + T("<b>Cap</b> costat paral·lel", "<b>Ningún</b> lado paralelo", "<b>No</b> parallel sides")) + "</p>");
      pN.innerHTML = "<h4>" + T("És un…", "Es un…", "It's a…") + "</h4>" + (info.crossed
        ? "<p>😵 " + T("Ui! Els costats es creuen. Mou un vèrtex per a desfer el nus.", "¡Uy! Los lados se cruzan. Mueve un vértice para deshacer el nudo.", "Oops! The sides cross. Move a vertex to undo the knot.") + "</p>"
        : info.flat ? "<p>😮 " + T("Està tan aixafat que no és un quadrilàter.", "Está tan aplastado que no es un cuadrilátero.", "It's so squashed it isn't a quadrilateral.") + "</p>"
          : '<span class="badge">' + TN(QN[info.key]) + "</span>");
      if (tree) {
        var ok = !info.crossed && !info.flat;
        tree.querySelectorAll(".qgroup").forEach(function (gq) { gq.classList.toggle("on", ok && gq.dataset.g === QG[info.key]); });
        tree.querySelectorAll(".qk").forEach(function (k) { k.classList.toggle("on", ok && k.dataset.k === info.key); });
      }
    }
    update(); onLang(function () { last = ""; update(); });
  };

  W["quad-game"] = function (w) {
    var lay = layout(w), B = board(lay.wrap, 14, 9), g = sv("g", {}, B.svg);
    var q = h("div", { class: "game-q" }, lay.side, L3("Quin quadrilàter és?", "¿Qué cuadrilátero es?", "Which quadrilateral is it?"));
    var opts = h("div", { class: "opts" }, lay.side), fb = h("div", { class: "feedback" }, lay.side), sc = h("div", { class: "stars" }, lay.side);
    var tools = h("div", { class: "tools" }, w);
    btn(tools, "▶ " + L3("Un altre", "Otro", "Another one"), "", next);
    var hint = false, bHint = btn(tools, "💡 " + L3("Pista", "Pista", "Hint"), "ghost", function () { hint = !hint; bHint.classList.toggle("on", hint); draw(); });
    var cur, prev = "", ok = 0, tot = 0, done = false;
    var bs = Object.keys(QN).map(function (k) {
      var b = h("button", { type: "button", class: "opt" }, opts, L3(QN[k][0], QN[k][1], QN[k][2]));
      b.dataset.k = k;
      b.addEventListener("click", function () {
        if (done) return; done = true; tot++;
        var good = k === cur.key;
        b.classList.add(good ? "good" : "badx");
        bs.forEach(function (x) { if (x.dataset.k === cur.key) x.classList.add("good"); });
        if (good) { ok++; party(); }
        fb.className = "feedback " + (good ? "ok" : "ko");
        fb.innerHTML = good ? "🎉 " + L3("Molt bé!", "¡Muy bien!", "Well done!") : "🤔 " + L3("No és aquest. Mira la resposta en verd i prem «Pista».", "No es ese. Mira la respuesta en verde y pulsa «Pista».", "Not that one. Look at the answer in green and press “Hint”.");
        sc.textContent = "⭐ " + ok + " / " + tot;
      });
      return b;
    });
    function make(k) {
      var a, b, c, d, hh, s;
      switch (k) {
        case "square": s = rint(3, 5); if (Math.random() < .35) { a = rint(1, 3); b = rint(1, 3); return [P(0, 0), P(a, -b), P(a - b, -b - a), P(-b, -a)]; } return [P(0, 0), P(s, 0), P(s, -s), P(0, -s)];
        case "rect": do { a = rint(3, 8); b = rint(2, 5); } while (a === b); return [P(0, 0), P(a, 0), P(a, -b), P(0, -b)];
        case "rhombus": do { a = rint(2, 4); b = rint(2, 4); } while (a === b); return [P(0, 0), P(a, -b), P(0, -2 * b), P(-a, -b)];
        case "rhomboid": do { a = rint(3, 6); s = rint(1, 3) * (Math.random() < .5 ? 1 : -1); hh = rint(2, 4); } while (a * a === s * s + hh * hh); return [P(0, 0), P(a, 0), P(a + s, -hh), P(s, -hh)];
        case "trap-r": do { a = rint(4, 8); b = rint(2, 6); } while (a === b); hh = rint(2, 4); return [P(0, 0), P(a, 0), P(b, -hh), P(0, -hh)];
        case "trap-i": a = rint(6, 9); c = rint(1, Math.floor((a - 2) / 2)); hh = rint(2, 4); return [P(0, 0), P(a, 0), P(a - c, -hh), P(c, -hh)];
        case "trap-e": do { a = rint(6, 9); c = rint(1, 3); d = rint(1, 3); hh = rint(2, 4); } while (c === d || a - c - d < 2); return [P(0, 0), P(a, 0), P(a - d, -hh), P(c, -hh)];
        default: return [P(0, 0), P(rint(4, 7), rint(-1, 1)), P(rint(4, 7), -rint(3, 5)), P(rint(0, 2), -rint(2, 4))];
      }
    }
    function gen() {
      for (var tries = 0; tries < 300; tries++) {
        var k = pick(Object.keys(QN).filter(function (x) { return x !== prev; })), p = make(k);
        var r = rint(0, 3), m = Math.random() < .5;
        p = p.map(function (q) { var x = m ? -q.x : q.x, y = q.y; for (var i = 0; i < r; i++) { var t = x; x = -y; y = t; } return P(x, y); });
        var xs = p.map(function (q) { return q.x; }), ys = p.map(function (q) { return q.y; });
        var mnx = Math.min.apply(null, xs), mxx = Math.max.apply(null, xs), mny = Math.min.apply(null, ys), mxy = Math.max.apply(null, ys);
        if (mxx - mnx > 12 || mxy - mny > 7) continue;
        var ox = Math.round(7 - (mxx + mnx) / 2), oy = Math.round(4.5 - (mxy + mny) / 2);
        p = p.map(function (q) { return P(q.x + ox, q.y + oy); });
        var info = quadInfo(pxs(p));
        if (info.crossed || info.flat || info.key !== k) continue;
        if (k === "trapz" && !convex(p)) continue;
        prev = k;
        return { key: k, pts: p };
      }
      return { key: "square", pts: [P(5, 7), P(9, 7), P(9, 3), P(5, 3)] };
    }
    function convex(p) { var s = 0; for (var i = 0; i < 4; i++) { var c = cross(sub(p[(i + 1) % 4], p[i]), sub(p[(i + 2) % 4], p[(i + 1) % 4])); if (c === 0) return false; s += Math.sign(c); } return Math.abs(s) === 4; }
    function draw() {
      var px = pxs(cur.pts), info = quadInfo(px);
      if (!hint) info.pr = [false, false];
      drawQuad(g, px, info, { marks: hint, lengths: false });
      px.forEach(function (p) { sv("circle", { cx: p.x, cy: p.y, r: 7, style: "fill:var(--ink)" }, g); });
    }
    function next() { cur = gen(); done = false; fb.textContent = ""; fb.className = "feedback"; bs.forEach(function (b) { b.className = "opt"; }); draw(); }
    next();
  };

  /* =====================================================
     5. SIMETRIES
     ===================================================== */
  W["sym-mirror"] = function (w) {
    var lay = layout(w), B = board(lay.wrap, 16, 10);
    var gAx = sv("g", {}, B.svg), gImg = sv("g", {}, B.svg), gOrig = sv("g", {}, B.svg), gCnt = sv("g", {}, B.svg), gPts = sv("g", {}, B.svg);
    var axis = "v", sel = 0, showImg = true;
    var PRE = {
      v: { casa: [P(2, 8), P(6, 8), P(6, 5), P(4, 2), P(2, 5)], estel: [P(4, 1), P(6, 4), P(4, 9), P(2, 4)], vela: [P(2, 7), P(6, 7), P(5, 2)] },
      h: { casa: [P(3, 4), P(7, 4), P(7, 2), P(5, 1), P(3, 2)], estel: [P(4, 2), P(8, 1), P(13, 2), P(8, 4)], vela: [P(3, 4), P(9, 4), P(5, 1)] }
    };
    var shapeK = "casa", pts;
    var polyO = sv("polygon", { style: "fill:#fed7aa;fill-opacity:.85;stroke:#f97316;stroke-width:5;stroke-linejoin:round" }, gOrig);
    var polyI = sv("polygon", { style: "fill:#bfdbfe;fill-opacity:.85;stroke:#2563eb;stroke-width:5;stroke-linejoin:round" }, gImg);
    var axL = sv("line", { style: "stroke:#dc2626;stroke-width:5;stroke-dasharray:14 9;stroke-linecap:round" }, gAx);
    var hs = [], his = [], lo = [], li = [];
    function refl(p) { return axis === "v" ? P(16 - p.x, p.y) : P(p.x, 10 - p.y); }
    function build() {
      clear(gPts); hs = []; his = []; lo = []; li = [];
      pts = PRE[axis][shapeK].map(function (p) { return P(p.x, p.y); });
      sel = 0;
      pts.forEach(function (p, i) {
        var a = handle(gPts, "#f97316"), b = handle(gPts, "#2563eb");
        lo.push(sv("text", { "text-anchor": "middle", class: "lab" }, gPts, "ABCDEFG"[i]));
        li.push(sv("text", { "text-anchor": "middle", class: "lab" }, gPts, "ABCDEFG"[i] + "'"));
        draggable(B.svg, a, { start: function () { sel = i; update(); }, move: function (q) { pts[i] = P(clamp(Math.round(q.x / U), 0, 16), clamp(Math.round(q.y / U), 0, 10)); update(); } });
        draggable(B.svg, b, { start: function () { sel = i; update(); }, move: function (q) { pts[i] = refl(P(clamp(Math.round(q.x / U), 0, 16), clamp(Math.round(q.y / U), 0, 10))); update(); } });
        hs.push(a); his.push(b);
      });
      update();
    }
    var info = h("div", { class: "panel" }, lay.side);
    function update() {
      if (axis === "v") { axL.setAttribute("x1", 8 * U); axL.setAttribute("x2", 8 * U); axL.setAttribute("y1", 4); axL.setAttribute("y2", B.H - 4); }
      else { axL.setAttribute("y1", 5 * U); axL.setAttribute("y2", 5 * U); axL.setAttribute("x1", 4); axL.setAttribute("x2", B.W - 4); }
      var px = pxs(pts), pi = pxs(pts.map(refl)), co = centroid(px), ci = centroid(pi);
      polyO.setAttribute("points", ptsAttr(px)); polyI.setAttribute("points", ptsAttr(pi));
      gImg.style.display = showImg ? "" : "none";
      pts.forEach(function (p, i) {
        hs[i].place(px[i]); his[i].place(pi[i]); his[i].style.display = showImg ? "" : "none"; li[i].style.display = showImg ? "" : "none";
        var a = add(px[i], mul(unit(sub(px[i], co)), 26)), b = add(pi[i], mul(unit(sub(pi[i], ci)), 26));
        lo[i].setAttribute("x", a.x); lo[i].setAttribute("y", a.y + 7); li[i].setAttribute("x", b.x); li[i].setAttribute("y", b.y + 7);
      });
      // distància del punt triat a l'eix (comptant quadrets)
      clear(gCnt);
      var p = pts[sel], q = refl(p), n = axis === "v" ? Math.abs(8 - p.x) : Math.abs(5 - p.y);
      var foot = axis === "v" ? P(8, p.y) : P(p.x, 5);
      var A = P(p.x * U, p.y * U), F = P(foot.x * U, foot.y * U), Q2 = P(q.x * U, q.y * U);
      sv("line", { x1: A.x, y1: A.y, x2: (showImg ? Q2 : F).x, y2: (showImg ? Q2 : F).y, style: "stroke:#16a34a;stroke-width:3;stroke-dasharray:6 6" }, gCnt);
      if (n > 0) {
        var m1 = mid(A, F), m2 = mid(F, Q2), o = axis === "v" ? P(0, -16) : P(18, 0);
        sv("text", { x: m1.x + o.x, y: m1.y + o.y + 7, "text-anchor": "middle", class: "lab big green" }, gCnt, String(n));
        if (showImg) sv("text", { x: m2.x + o.x, y: m2.y + o.y + 7, "text-anchor": "middle", class: "lab big green" }, gCnt, String(n));
      }
      if (n !== 0 && showImg) sv("rect", { x: F.x - 7, y: F.y - 7, width: 14, height: 14, style: "fill:none;stroke:#16a34a;stroke-width:2.5", transform: "rotate(0)" }, gCnt);
      var nm = "ABCDEFG"[sel];
      info.innerHTML = "<h4>📏 " + T("Comptem quadrets", "Contamos cuadraditos", "Count the squares") + "</h4><p>" +
        (n === 0 ? T("El punt <b>" + nm + "</b> és damunt de l'eix: la seua imatge és ell mateix!", "El punto <b>" + nm + "</b> está encima del eje: ¡su imagen es él mismo!", "Point <b>" + nm + "</b> is on the line: it is its own image!")
          : T("<b>" + nm + "</b> està a <b>" + n + "</b> " + (n === 1 ? "quadret" : "quadrets") + " de l'eix, i <b>" + nm + "'</b> també, a l'altre costat.", "<b>" + nm + "</b> está a <b>" + n + "</b> " + (n === 1 ? "cuadradito" : "cuadraditos") + " del eje, y <b>" + nm + "'</b> también, al otro lado.", "<b>" + nm + "</b> is <b>" + n + "</b> " + (n === 1 ? "square" : "squares") + " from the line, and so is <b>" + nm + "'</b>, on the other side.")) + "</p>";
    }
    var tools = h("div", { class: "tools" }, w);
    var seg = h("div", { class: "seg-ctl" }, tools);
    var bV = h("button", { type: "button", class: "on" }, seg, L3("Eix vertical", "Eje vertical", "Vertical line"));
    var bH = h("button", { type: "button" }, seg, L3("Eix horitzontal", "Eje horizontal", "Horizontal line"));
    bV.addEventListener("click", function () { axis = "v"; bV.classList.add("on"); bH.classList.remove("on"); build(); });
    bH.addEventListener("click", function () { axis = "h"; bH.classList.add("on"); bV.classList.remove("on"); build(); });
    [["casa", "🏠"], ["estel", "🪁"], ["vela", "⛵"]].forEach(function (s) { btn(tools, s[1], "small ghost", function () { shapeK = s[0]; build(); }); });
    var bS = btn(tools, "🙈 " + L3("Amaga la imatge", "Oculta la imagen", "Hide the image"), "small ghost", function () { showImg = !showImg; bS.classList.toggle("on", !showImg); update(); });
    h("p", { class: "w-hint", style: "margin:0" }, lay.side, L3("🙈 Amaga la imatge, endevina on anirà cada punt i després mostra-la per a comprovar-ho.", "🙈 Oculta la imagen, adivina dónde irá cada punto y después muéstrala para comprobarlo.", "🙈 Hide the image, guess where each point will go, then show it to check."));
    build(); onLang(update);
  };

  var PAL = { r: "#ef4444", o: "#f97316", y: "#facc15", g: "#22c55e", b: "#3b82f6", p: "#a855f7", k: "#f472b6", n: "#92400e" };
  var PATTERNS = [
    { n: "❤️", rows: [".rr...", "rrrr..", "rrrrrr", "rrrrrr", ".rrrrr", "..rrrr", "...rrr", "....rr"] },
    { n: "🌲", rows: [".....g", "....gg", "...ggg", "..gggg", ".ggggg", "gggggg", ".....n", ".....n"] },
    { n: "🚀", rows: [".....b", "....bb", "....by", "....bb", "...rbb", "..rrbb", "....oo", ".....o"] },
    { n: "🐱", rows: [".p....", ".pp...", ".ppppp", ".pyppp", ".ppppp", ".ppppk", "..pppp", "...ppp"] },
    { n: "🦋", rows: ["oo....", "ooo...", "oyoo.n", ".oooon", "..ooon", ".kkk.n", "kkkk..", ".kk..."] }
  ];
  W["sym-paint"] = function (w) {
    var C = 12, R = 8, lay = layout(w), B = board(lay.wrap, C, R), svg = B.svg;
    var gCells = sv("g", {}, svg), gBad = sv("g", {}, svg);
    sv("line", { x1: 6 * U, y1: 0, x2: 6 * U, y2: R * U, style: "stroke:#dc2626;stroke-width:5;stroke-dasharray:14 9", "pointer-events": "none" }, svg);
    var mode = "rep", pi = 0, col = "r", cells = [], rects = [];
    for (var r = 0; r < R; r++) { cells.push([]); rects.push([]); for (var c = 0; c < C; c++) { cells[r].push(""); rects[r].push(sv("rect", { x: c * U + 2, y: r * U + 2, width: U - 4, height: U - 4, rx: 6, class: "paint-cell", style: "fill:transparent" }, gCells)); } }
    function full(p, r, c) { return c < 6 ? p.rows[r][c] : p.rows[r][11 - c]; }
    function load() {
      clear(gBad);
      for (var r = 0; r < R; r++) for (var c = 0; c < C; c++) { var v = mode === "rep" && c < 6 ? full(PATTERNS[pi], r, c) : ""; cells[r][c] = v === "." ? "" : v; }
      if (mode === "rep") { var used = {}; PATTERNS[pi].rows.join("").split("").forEach(function (ch) { if (ch !== ".") used[ch] = 1; }); col = Object.keys(used)[0]; paintPal(); }
      paint(); fb.textContent = ""; fb.className = "feedback";
      title.innerHTML = mode === "rep" ? T("Repte", "Reto", "Challenge") + " " + (pi + 1) + "/" + PATTERNS.length + " " + PATTERNS[pi].n : T("Mirall automàtic", "Espejo automático", "Auto mirror") + " ↔️";
    }
    function paint() {
      for (var r = 0; r < R; r++) for (var c = 0; c < C; c++) {
        var v = cells[r][c], locked = mode === "rep" && c < 6;
        rects[r][c].style.fill = v ? PAL[v] : "transparent";
        rects[r][c].style.opacity = locked ? .95 : 1;
      }
    }
    function setCell(r, c, v) {
      if (r < 0 || r >= R || c < 0 || c >= C) return;
      if (mode === "rep" && c < 6) return;
      cells[r][c] = v;
      if (mode === "free") cells[r][11 - c] = v;
    }
    var paintVal = null;
    svg.addEventListener("pointerdown", function (e) {
      var p = svgPt(svg, e), r = Math.floor(p.y / U), c = Math.floor(p.x / U);
      if (r < 0 || r >= R || c < 0 || c >= C || (mode === "rep" && c < 6)) return;
      e.preventDefault(); clear(gBad);
      paintVal = col === "x" ? "" : cells[r][c] === col ? "" : col;
      setCell(r, c, paintVal); paint();
      try { svg.setPointerCapture(e.pointerId); } catch (er) {}
    });
    svg.addEventListener("pointermove", function (e) {
      if (paintVal === null) return;
      var p = svgPt(svg, e); setCell(Math.floor(p.y / U), Math.floor(p.x / U), paintVal); paint();
    });
    ["pointerup", "pointercancel"].forEach(function (ev) { svg.addEventListener(ev, function () { paintVal = null; }); });

    var title = h("div", { class: "game-q" }, lay.side);
    var pal = h("div", { class: "tools", style: "margin:0" }, lay.side);
    function paintPal() { pal.querySelectorAll(".swatch").forEach(function (s) { s.classList.toggle("on", s.dataset.c === col); }); }
    Object.keys(PAL).concat(["x"]).forEach(function (k) {
      var s = h("button", { type: "button", class: "swatch", "aria-label": k === "x" ? "🧽" : k }, pal, k === "x" ? "🧽" : "");
      s.dataset.c = k; if (k !== "x") s.style.background = PAL[k]; else s.style.background = "var(--surface)";
      s.addEventListener("click", function () { col = k; paintPal(); });
    });
    var fb = h("div", { class: "feedback" }, lay.side);
    var tools = h("div", { class: "tools" }, w);
    var seg = h("div", { class: "seg-ctl" }, tools);
    var bRep = h("button", { type: "button", class: "on" }, seg, L3("Reptes", "Retos", "Challenges"));
    var bFree = h("button", { type: "button" }, seg, L3("Dibuix lliure", "Dibujo libre", "Free drawing"));
    var bPrev = btn(tools, "◀", "small ghost", function () { pi = (pi + PATTERNS.length - 1) % PATTERNS.length; load(); });
    var bNext = btn(tools, "▶", "small ghost", function () { pi = (pi + 1) % PATTERNS.length; load(); });
    var bChk = btn(tools, "✔️ " + L3("Comprova", "Comprueba", "Check"), "", check);
    var bSol = btn(tools, "👀 " + L3("Solució", "Solución", "Solution"), "small ghost", function () { for (var r = 0; r < R; r++) for (var c = 6; c < C; c++) { var v = full(PATTERNS[pi], r, c); cells[r][c] = v === "." ? "" : v; } clear(gBad); paint(); });
    btn(tools, "🗑️ " + L3("Esborra", "Borra", "Clear"), "small ghost", function () { for (var r = 0; r < R; r++) for (var c = 0; c < C; c++) if (mode === "free" || c >= 6) cells[r][c] = ""; clear(gBad); paint(); });
    function setMode(m) {
      mode = m; bRep.classList.toggle("on", m === "rep"); bFree.classList.toggle("on", m === "free");
      [bPrev, bNext, bChk, bSol].forEach(function (b) { b.style.display = m === "rep" ? "" : "none"; });
      load();
    }
    bRep.addEventListener("click", function () { setMode("rep"); });
    bFree.addEventListener("click", function () { setMode("free"); });
    function check() {
      clear(gBad);
      var bad = 0;
      for (var r = 0; r < R; r++) for (var c = 6; c < C; c++) {
        var v = full(PATTERNS[pi], r, c); v = v === "." ? "" : v;
        if (cells[r][c] !== v) { bad++; sv("path", { d: "M" + (c * U + 9) + " " + (r * U + 9) + "l" + (U - 18) + " " + (U - 18) + "M" + (c * U + U - 9) + " " + (r * U + 9) + "l" + (18 - U) + " " + (U - 18), style: "stroke:#dc2626;stroke-width:4;stroke-linecap:round" }, gBad); }
      }
      fb.className = "feedback " + (bad ? "ko" : "ok");
      fb.innerHTML = bad ? "🤔 " + T("Hi ha " + bad + (bad === 1 ? " quadret" : " quadrets") + " per revisar (marcats amb ✗).", "Hay " + bad + (bad === 1 ? " cuadradito" : " cuadraditos") + " por revisar (marcados con ✗).", bad + (bad === 1 ? " square needs" : " squares need") + " checking (marked ✗).") : "🎉 " + T("Perfecte! És simètric.", "¡Perfecto! Es simétrico.", "Perfect! It's symmetric.");
      if (!bad) party();
    }
    setMode("rep"); onLang(function () { fb.textContent = ""; fb.className = "feedback"; title.innerHTML = mode === "rep" ? T("Repte", "Reto", "Challenge") + " " + (pi + 1) + "/" + PATTERNS.length + " " + PATTERNS[pi].n : T("Mirall automàtic", "Espejo automático", "Auto mirror") + " ↔️"; });
  };

  /* ---------- dibuixa la figura simètrica punt a punt ---------- */
  var SDRAW = [
    { n: ["Cotxe", "Coche", "Car"], e: "🚗", polys: [[P(1, 7), P(1, 5), P(2, 5), P(3, 3), P(6, 3), P(7, 5), P(7, 7)]] },
    { n: ["Vaixell", "Barco", "Boat"], e: "⛵", polys: [[P(1, 6), P(7, 6), P(6, 8), P(2, 8)], [P(4, 5), P(4, 1), P(7, 5)]] },
    { n: ["Casa", "Casa", "House"], e: "🏠", polys: [[P(2, 9), P(2, 5), P(1, 5), P(4, 2), P(7, 5), P(6, 5), P(6, 9)]] },
    { n: ["Peix", "Pez", "Fish"], e: "🐟", polys: [[P(1, 3), P(2, 5), P(1, 7)], [P(3, 5), P(5, 3), P(7, 5), P(5, 7)]] },
    { n: ["Arbre", "Árbol", "Tree"], e: "🌲", polys: [[P(4, 1), P(7, 5), P(5, 5), P(5, 8), P(3, 8), P(3, 5), P(1, 5)]] },
    { n: ["Avió", "Avión", "Plane"], e: "✈️", polys: [[P(1, 5), P(2, 4), P(5, 4), P(7, 2), P(7, 4), P(8, 4), P(8, 6), P(2, 6)]] },
    { n: ["Lletra F", "Letra F", "Letter F"], e: "F", polys: [[P(2, 1), P(6, 1), P(6, 2), P(3, 2), P(3, 4), P(5, 4), P(5, 5), P(3, 5), P(3, 8), P(2, 8)]] }
  ];
  W["sym-draw"] = function (w) {
    var lay = layout(w), B = board(lay.wrap, 16, 10), svg = B.svg;
    var gO = sv("g", {}, svg), gHelp = sv("g", {}, svg), gK = sv("g", {}, svg), gBad = sv("g", {}, svg);
    sv("line", { x1: 8 * U, y1: 4, x2: 8 * U, y2: B.H - 4, style: "stroke:#dc2626;stroke-width:5;stroke-dasharray:14 9;stroke-linecap:round", "pointer-events": "none" }, svg);
    var fi = 0, F = [], placed = [], bad = {}, help = true, done = false;
    var title = h("div", { class: "game-q" }, lay.side), info = h("div", { class: "step-text" }, lay.side), fb = h("div", { class: "feedback" }, lay.side);
    function lab(i) { return "ABCDEFGHIJKLMNOP"[i]; }
    function exp(i) { return P(16 - F[i].p.x, F[i].p.y); }
    function same(a, b) { return a.x === b.x && a.y === b.y; }
    function load() {
      var fg = SDRAW[fi]; F = [];
      fg.polys.forEach(function (poly, pi) { poly.forEach(function (p, k) { F.push({ p: p, pi: pi, k: k, last: k === poly.length - 1 }); }); });
      placed = []; bad = {}; done = false; fb.textContent = ""; fb.className = "feedback";
      clear(gO);
      fg.polys.forEach(function (poly) {
        var px = pxs(poly), cen = centroid(px);
        sv("polygon", { points: ptsAttr(px), style: "fill:#fed7aa;fill-opacity:.85;stroke:#f97316;stroke-width:4;stroke-linejoin:round" }, gO);
        px.forEach(function (q) { sv("circle", { cx: q.x, cy: q.y, r: 6, style: "fill:#f97316;stroke:var(--paper);stroke-width:2" }, gO); poly.cen = cen; });
      });
      F.forEach(function (f, i) {
        var q = P(f.p.x * U, f.p.y * U), cen = SDRAW[fi].polys[f.pi].cen, l = add(q, mul(unit(sub(q, cen)), 22));
        sv("text", { x: l.x, y: l.y + 7, "text-anchor": "middle", class: "lab" }, gO, lab(i));
      });
      paint();
    }
    function paint() {
      clear(gK); clear(gHelp);
      var n = placed.length, i;
      // línies que uneixen els punts marcats (i figura tancada quan s'acaba)
      for (i = 0; i < n; i++) {
        var f = F[i], q = P(placed[i].x * U, placed[i].y * U);
        if (i > 0 && F[i - 1].pi === f.pi) { var o = P(placed[i - 1].x * U, placed[i - 1].y * U); sv("line", { x1: o.x, y1: o.y, x2: q.x, y2: q.y, style: "stroke:#2563eb;stroke-width:4;stroke-linecap:round" }, gK); }
        if (f.last) {
          var first = i - f.k, pts = placed.slice(first, i + 1).map(function (p) { return P(p.x * U, p.y * U); });
          sv("polygon", { points: ptsAttr(pts), style: "fill:#bfdbfe;fill-opacity:.7;stroke:#2563eb;stroke-width:4;stroke-linejoin:round" }, gK);
        }
      }
      for (i = 0; i < n; i++) {
        var p = P(placed[i].x * U, placed[i].y * U), col = bad[i] ? "#dc2626" : "#2563eb";
        sv("circle", { cx: p.x, cy: p.y, r: 7, style: "fill:" + col + ";stroke:var(--paper);stroke-width:2" }, gK);
        sv("text", { x: p.x + 14, y: p.y - 10, class: "lab", style: "fill:" + col }, gK, lab(i) + "'");
      }
      // ajuda: el punt que toca, amb els quadrets fins a l'eix
      if (n < F.length && !done) {
        var t = F[n].p, tq = P(t.x * U, t.y * U), d = 8 - t.x;
        sv("circle", { cx: tq.x, cy: tq.y, r: 15, class: "pulse", style: "fill:none;stroke:#f97316;stroke-width:4" }, gHelp);
        if (help && d > 0) {
          sv("line", { x1: tq.x, y1: tq.y, x2: 8 * U, y2: tq.y, style: "stroke:#16a34a;stroke-width:3;stroke-dasharray:6 6" }, gHelp);
          sv("text", { x: (tq.x + 8 * U) / 2, y: tq.y - 10, "text-anchor": "middle", class: "lab big green" }, gHelp, String(d));
        }
      }
      var fg = SDRAW[fi];
      title.innerHTML = fg.e + " " + T(fg.n[0], fg.n[1], fg.n[2]) + " <small>(" + (fi + 1) + "/" + SDRAW.length + ")</small>";
      if (n < F.length) {
        var nm = lab(n), dd = 8 - F[n].p.x;
        info.innerHTML = T("Marca el punt <b>" + nm + "'</b>, el simètric de <b>" + nm + "</b>.", "Marca el punto <b>" + nm + "'</b>, el simétrico de <b>" + nm + "</b>.", "Mark point <b>" + nm + "'</b>, the mirror image of <b>" + nm + "</b>.") +
          (help ? "<br><small>" + (dd === 0 ? T(nm + " és damunt de l'eix: " + nm + "' és al mateix lloc.", nm + " está encima del eje: " + nm + "' está en el mismo sitio.", nm + " is on the line: " + nm + "' is in the same place.")
            : T(nm + " està a " + dd + " " + quads(dd) + " de l'eix.", nm + " está a " + dd + " " + quads(dd) + " del eje.", nm + " is " + dd + " " + quads(dd) + " from the line.")) + "</small>" : "");
      } else info.innerHTML = T("Has marcat tots els punts.", "Has marcado todos los puntos.", "You've marked all the points.");
    }
    function finish() {
      var nb = 0; bad = {};
      F.forEach(function (f, i) { if (!same(placed[i], exp(i))) { bad[i] = true; nb++; } });
      if (!nb) { done = true; party(); }
      fb.className = "feedback " + (nb ? "ko" : "ok");
      fb.innerHTML = nb ? "🤔 " + T("Hi ha " + nb + (nb === 1 ? " punt en roig: desfés-lo" : " punts en roig: desfés-los") + " i torna-ho a provar.", "Hay " + nb + (nb === 1 ? " punto en rojo: deshazlo" : " puntos en rojo: deshazlos") + " y vuelve a intentarlo.", nb + (nb === 1 ? " point is in red: undo it" : " points are in red: undo them") + " and try again.")
        : "🎉 " + T("Perfecte! La figura és simètrica.", "¡Perfecto! La figura es simétrica.", "Perfect! The shape is symmetric.");
      paint();
    }
    svg.addEventListener("pointerdown", function (e) {
      if (e.button > 0 || done || placed.length >= F.length) return;
      e.preventDefault();
      var p = svgPt(svg, e), x = Math.round(p.x / U), y = Math.round(p.y / U), n = placed.length;
      if (x < 8) { fb.className = "feedback ko"; fb.innerHTML = "➡️ " + T("Els punts nous van a l'altra banda de l'eix.", "Los puntos nuevos van al otro lado del eje.", "The new points go on the other side of the line."); return; }
      if (help && !same(P(x, y), exp(n))) {
        var c = sv("circle", { cx: x * U, cy: y * U, r: 9, style: "fill:#dc2626;opacity:.85" }, gBad);
        setTimeout(function () { if (c.parentNode) c.parentNode.removeChild(c); }, 900);
        var nm = lab(n), d = 8 - F[n].p.x;
        fb.className = "feedback ko";
        fb.innerHTML = "🤔 " + T("Ací no. Compta: " + nm + " està a " + d + " " + quads(d) + " de l'eix, i " + nm + "' ha d'estar a " + d + " " + quads(d) + " a l'altra banda, a la mateixa altura.", "Aquí no. Cuenta: " + nm + " está a " + d + " " + quads(d) + " del eje, y " + nm + "' tiene que estar a " + d + " " + quads(d) + " al otro lado, a la misma altura.", "Not there. Count: " + nm + " is " + d + " " + quads(d) + " from the line, so " + nm + "' must be " + d + " " + quads(d) + " on the other side, at the same height.");
        return;
      }
      fb.textContent = ""; fb.className = "feedback";
      placed.push(P(x, y));
      if (placed.length === F.length) finish(); else paint();
    });
    var tools = h("div", { class: "tools" }, w);
    btn(tools, "◀", "small ghost", function () { fi = (fi + SDRAW.length - 1) % SDRAW.length; load(); });
    SDRAW.forEach(function (fg, i) { btn(tools, fg.e, "small ghost", function () { fi = i; load(); }); });
    btn(tools, "▶", "small ghost", function () { fi = (fi + 1) % SDRAW.length; load(); });
    btn(tools, "↶ " + L3("Desfés", "Deshaz", "Undo"), "small ghost", function () { if (!placed.length) return; placed.pop(); bad = {}; done = false; fb.textContent = ""; fb.className = "feedback"; paint(); });
    btn(tools, "🗑️ " + L3("Torna a començar", "Vuelve a empezar", "Start again"), "small ghost", load);
    var bHelp = btn(tools, "💡 " + L3("Ajuda", "Ayuda", "Help"), "small ghost on", function () { help = !help; bHelp.classList.toggle("on", help); paint(); });
    btn(tools, "👀 " + L3("Solució", "Solución", "Solution"), "small ghost", function () { placed = F.map(function (f, i) { return exp(i); }); bad = {}; done = true; fb.textContent = ""; paint(); });
    h("p", { class: "w-hint", style: "margin:0" }, lay.side, L3("💡 Amb l'ajuda activada, cada punt es comprova al moment. Sense ajuda, es comprova tot al final.", "💡 Con la ayuda activada, cada punto se comprueba al momento. Sin ayuda, se comprueba todo al final.", "💡 With help on, each point is checked straight away. Without help, everything is checked at the end."));
    load(); onLang(paint);
  };

  W["sym-axes"] = function (w) {
    function reg(n, r, a0) { var p = []; for (var i = 0; i < n; i++) { var a = (a0 + 360 * i / n) * PI / 180; p.push(P(100 + r * Math.cos(a), 100 + r * Math.sin(a))); } return p; }
    var FIG = [
      { n: ["Triangle equilàter", "Triángulo equilátero", "Equilateral triangle"], pts: reg(3, 82, -90), ax: [90, 30, 150], y: 12 },
      { n: ["Triangle isòsceles", "Triángulo isósceles", "Isosceles triangle"], pts: [P(100, 20), P(148, 178), P(52, 178)], ax: [90] },
      { n: ["Triangle escalè", "Triángulo escaleno", "Scalene triangle"], pts: [P(30, 170), P(180, 170), P(75, 40)], ax: [] },
      { n: ["Quadrat", "Cuadrado", "Square"], pts: [P(35, 35), P(165, 35), P(165, 165), P(35, 165)], ax: [0, 45, 90, 135] },
      { n: ["Rectangle", "Rectángulo", "Rectangle"], pts: [P(15, 55), P(185, 55), P(185, 145), P(15, 145)], ax: [0, 90] },
      { n: ["Rombe", "Rombo", "Rhombus"], pts: [P(100, 12), P(158, 100), P(100, 188), P(42, 100)], ax: [0, 90] },
      { n: ["Romboide", "Romboide", "Parallelogram"], pts: [P(55, 55), P(190, 55), P(145, 145), P(10, 145)], ax: [] },
      { n: ["Pentàgon regular", "Pentágono regular", "Regular pentagon"], pts: reg(5, 88, -90), ax: [90, 18, 162, 54, 126], y: 6 },
      { n: ["Hexàgon regular", "Hexágono regular", "Regular hexagon"], pts: reg(6, 88, 0), ax: [0, 30, 60, 90, 120, 150] },
      { n: ["Cercle", "Círculo", "Circle"], circle: true, ax: "inf" },
      { n: ["Cor", "Corazón", "Heart"], heart: true, ax: [90] },
      { n: ["Trapezi isòsceles", "Trapecio isósceles", "Isosceles trapezium"], pts: [P(60, 50), P(140, 50), P(185, 150), P(15, 150)], ax: [90] }
    ];
    var lay = layout(w), svg = sv("svg", { viewBox: "-10 -10 220 220", class: "board", style: "max-width:420px;margin:0 auto" }, lay.wrap);
    var gF = sv("g", {}, svg), gA = sv("g", {}, svg);
    var nm = h("div", { class: "game-q" }, lay.side), opts = h("div", { class: "opts" }, lay.side), fb = h("div", { class: "feedback" }, lay.side), sc = h("div", { class: "stars" }, lay.side);
    var tools = h("div", { class: "tools" }, w);
    btn(tools, "▶ " + L3("Una altra figura", "Otra figura", "Another shape"), "", next);
    var order = shuffle(FIG.slice()), idx = -1, cur, done = false, ok = 0, tot = 0;
    var bs = ["0", "1", "2", "3", "4", "5", "6", "∞"].map(function (v) {
      var b = h("button", { type: "button", class: "opt", style: "min-width:56px" }, opts, v);
      b.addEventListener("click", function () {
        if (done) return; done = true; tot++;
        var n = cur.ax === "inf" ? "∞" : String(cur.ax.length), good = v === n;
        b.classList.add(good ? "good" : "badx");
        bs.forEach(function (x) { if (x.textContent === n) x.classList.add("good"); });
        if (good) { ok++; party(); }
        fb.className = "feedback " + (good ? "ok" : "ko");
        fb.innerHTML = (good ? "🎉 " : "👀 ") + (n === "∞" ? L3("En té infinits! Qualsevol línia que passe pel centre.", "¡Tiene infinitos! Cualquier línea que pase por el centro.", "Infinitely many! Any line through the centre.")
          : n === "0" ? L3("No en té cap: no la pots doblegar per la meitat i que encaixe.", "No tiene ninguno: no la puedes doblar por la mitad y que encaje.", "None: you can't fold it in half so it matches.")
            : L3("En té " + n + ".", "Tiene " + n + ".", "It has " + n + "."));
        sc.textContent = "⭐ " + ok + " / " + tot;
        showAxes();
      });
      return b;
    });
    function showAxes() {
      clear(gA);
      var list = cur.ax === "inf" ? [0, 15, 30, 45, 60, 75, 90, 105, 120, 135, 150, 165] : cur.ax, cy = 100 + (cur.y || 0);
      list.forEach(function (a, i) {
        var d = dirv(-a * PI / 180), p1 = add(P(100, cy), mul(d, 108)), p2 = add(P(100, cy), mul(d, -108));
        sv("line", { x1: p1.x, y1: p1.y, x2: p2.x, y2: p2.y, class: "axis-line", style: "stroke:#dc2626;stroke-width:3;stroke-dasharray:8 6;animation-delay:" + (i * .25) + "s" }, gA);
      });
    }
    function draw() {
      clear(gF); clear(gA);
      var st = "fill:#fed7aa;stroke:#f97316;stroke-width:4;stroke-linejoin:round";
      if (cur.circle) sv("circle", { cx: 100, cy: 100, r: 85, style: st }, gF);
      else if (cur.heart) sv("path", { d: "M100 180 C40 135 10 100 25 60 C38 25 85 22 100 60 C115 22 162 25 175 60 C190 100 160 135 100 180 Z", style: st }, gF);
      else sv("polygon", { points: ptsAttr(cur.pts.map(function (p) { return P(p.x, p.y + (cur.y || 0)); })), style: st }, gF);
      nm.innerHTML = L3(cur.n[0], cur.n[1], cur.n[2]);
    }
    function next() {
      idx = (idx + 1) % order.length; cur = order[idx]; done = false;
      fb.textContent = ""; fb.className = "feedback"; bs.forEach(function (b) { b.className = "opt"; });
      draw();
    }
    next();
  };

  /* =====================================================
     6. TRANSLACIONS
     ===================================================== */
  var TSHAPES = {
    casa: [P(0, 0), P(3, 0), P(3, -2), P(1.5, -3.5), P(0, -2)],
    ela: [P(0, 0), P(3, 0), P(3, -1), P(1, -1), P(1, -3), P(0, -3)],
    peix: [P(0, 0), P(2, -1), P(3, 0), P(4, -1), P(4, 1), P(3, 0), P(2, 1)],
    tri: [P(0, 0), P(3, 0), P(1, -3)]
  };
  function shapeBox(sh) { var xs = sh.map(function (p) { return p.x; }), ys = sh.map(function (p) { return p.y; }); return { x0: Math.min.apply(null, xs), x1: Math.max.apply(null, xs), y0: Math.min.apply(null, ys), y1: Math.max.apply(null, ys) }; }
  function quads(n) { return n === 1 ? T("quadret", "cuadradito", "square") : T("quadrets", "cuadraditos", "squares"); }
  function moveText(dx, dy) {
    var parts = [];
    if (dx) parts.push("<b>" + Math.abs(dx) + "</b> " + quads(Math.abs(dx)) + " " + (dx > 0 ? T("a la dreta ➡️", "a la derecha ➡️", "right ➡️") : T("a l'esquerra ⬅️", "a la izquierda ⬅️", "left ⬅️")));
    if (dy) parts.push("<b>" + Math.abs(dy) + "</b> " + quads(Math.abs(dy)) + " " + (dy < 0 ? T("amunt ⬆️", "arriba ⬆️", "up ⬆️") : T("avall ⬇️", "abajo ⬇️", "down ⬇️")));
    return parts.length ? parts.join(" " + T("i", "y", "and") + " ") : T("no s'ha mogut", "no se ha movido", "it hasn't moved");
  }
  W["trans-lab"] = function (w) {
    var lay = layout(w), B = board(lay.wrap, 16, 10), svg = B.svg;
    var defs = sv("defs", {}, svg), mk = sv("marker", { id: "arrowT", viewBox: "0 0 10 10", refX: 6, refY: 5, markerWidth: 4, markerHeight: 4, orient: "auto-start-reverse" }, defs);
    sv("path", { d: "M0 0L10 5L0 10z", style: "fill:#f59e0b" }, mk);
    var gL = sv("g", {}, svg), gO = sv("g", {}, svg), gI = sv("g", {}, svg), gV = sv("g", {}, svg), gH = sv("g", {}, svg);
    var sh = "casa", A = P(2, 8), v = P(6, -3);
    var polyO = sv("polygon", { class: "drag-pt", style: "fill:#bbf7d0;stroke:#16a34a;stroke-width:4;stroke-linejoin:round;fill-opacity:.9" }, gO);
    var polyI = sv("polygon", { style: "fill:#86efac;stroke:#15803d;stroke-width:4;stroke-linejoin:round" }, gI);
    var arrow = sv("line", { style: "stroke:#f59e0b;stroke-width:7;stroke-linecap:round", "marker-end": "url(#arrowT)" }, gV);
    var tip = handle(gH, "#f59e0b");
    var info = h("div", { class: "panel" }, lay.side);
    function fits(a) { var b = shapeBox(TSHAPES[sh]); return a.x + b.x0 >= .5 && a.x + b.x1 <= 15.5 && a.y + b.y0 >= .5 && a.y + b.y1 <= 9.5; }
    var off;
    draggable(svg, polyO, {
      start: function (p) { off = sub(A, P(p.x / U, p.y / U)); },
      move: function (p) { var n = P(Math.round(p.x / U + off.x), Math.round(p.y / U + off.y)); if (fits(n) && fits(add(n, v))) { A = n; update(); } }
    });
    draggable(svg, tip, { move: function (p) { var nv = sub(P(Math.round(p.x / U), Math.round(p.y / U)), A); if (fits(add(A, nv))) { v = nv; update(); } } });
    function update() {
      var shp = TSHAPES[sh], o = shp.map(function (p) { return P((A.x + p.x) * U, (A.y + p.y) * U); }), im = shp.map(function (p) { return P((A.x + v.x + p.x) * U, (A.y + v.y + p.y) * U); });
      polyO.setAttribute("points", ptsAttr(o)); polyI.setAttribute("points", ptsAttr(im));
      clear(gL);
      o.forEach(function (p, i) { if (i) sv("line", { x1: p.x, y1: p.y, x2: im[i].x, y2: im[i].y, style: "stroke:#16a34a;stroke-width:2;stroke-dasharray:5 6;opacity:.7" }, gL); });
      var a = o[0], c = P(a.x + v.x * U, a.y), b = im[0];
      if (v.x) { sv("line", { x1: a.x, y1: a.y, x2: c.x, y2: c.y, style: "stroke:#2563eb;stroke-width:4;stroke-dasharray:2 7;stroke-linecap:round" }, gL); sv("text", { x: (a.x + c.x) / 2, y: a.y + (v.y < 0 ? 26 : -12), "text-anchor": "middle", class: "lab big blue" }, gL, String(Math.abs(v.x))); }
      if (v.y) { sv("line", { x1: c.x, y1: c.y, x2: b.x, y2: b.y, style: "stroke:#9333ea;stroke-width:4;stroke-dasharray:2 7;stroke-linecap:round" }, gL); sv("text", { x: c.x + (v.x < 0 ? -18 : 18), y: (c.y + b.y) / 2 + 7, "text-anchor": "middle", class: "lab big purple" }, gL, String(Math.abs(v.y))); }
      arrow.setAttribute("x1", a.x); arrow.setAttribute("y1", a.y); arrow.setAttribute("x2", b.x); arrow.setAttribute("y2", b.y);
      arrow.style.display = v.x || v.y ? "" : "none";
      tip.place(b);
      info.innerHTML = "<h4>🏹 " + T("El moviment", "El movimiento", "The move") + "</h4><p>" + moveText(v.x, v.y) + "</p><p class=\"w-hint\" style=\"margin:0\">" +
        T("Totes les puntes de la figura es mouen igual. Fixa't en les línies de punts!", "Todos los vértices de la figura se mueven igual. ¡Fíjate en las líneas de puntos!", "Every corner of the shape moves the same way. Look at the dotted lines!") + "</p>";
    }
    var tools = h("div", { class: "tools" }, w);
    [["casa", "🏠"], ["ela", "L"], ["peix", "🐟"], ["tri", "🔺"]].forEach(function (s) {
      btn(tools, s[1], "small ghost", function () { sh = s[0]; A = P(2, 8); v = P(6, -3); if (!fits(A)) A = P(2, 7); update(); });
    });
    update(); onLang(update);
  };

  W["trans-game"] = function (w) {
    var lay = layout(w), B = board(lay.wrap, 16, 10), svg = B.svg;
    var gT = sv("g", {}, svg), gO = sv("g", {}, svg), gM = sv("g", {}, svg);
    var polyO = sv("polygon", { style: "fill:none;stroke:#64748b;stroke-width:3;stroke-dasharray:8 6;stroke-linejoin:round" }, gO);
    var polyT = sv("polygon", { style: "fill:rgba(34,197,94,.15);stroke:#16a34a;stroke-width:3;stroke-dasharray:4 6;stroke-linejoin:round;display:none" }, gT);
    var polyM = sv("polygon", { class: "drag-pt", style: "fill:#86efac;stroke:#15803d;stroke-width:4;stroke-linejoin:round" }, gM);
    var ins = h("div", { class: "step-text" }, lay.side), cnt = h("div", { class: "panel" }, lay.side), fb = h("div", { class: "feedback" }, lay.side), sc = h("div", { class: "stars" }, lay.side);
    var pad = h("div", { class: "pad" }, lay.side);
    var sh, A, M, tgt, ok = 0, tot = 0, done = false;
    function fits(a) { var b = shapeBox(TSHAPES[sh]); return a.x + b.x0 >= .5 && a.x + b.x1 <= 15.5 && a.y + b.y0 >= .5 && a.y + b.y1 <= 9.5; }
    function mv(dx, dy) { var n = P(M.x + dx, M.y + dy); if (fits(n)) { M = n; done = false; fb.textContent = ""; update(); } }
    [["", 0, 0], ["⬆️", 0, -1], ["", 0, 0], ["⬅️", -1, 0], ["", 0, 0], ["➡️", 1, 0], ["", 0, 0], ["⬇️", 0, 1], ["", 0, 0]].forEach(function (k) {
      if (!k[0]) { h("span", {}, pad); return; }
      btn(pad, k[0], "ghost", function () { mv(k[1], k[2]); });
    });
    w.setAttribute("tabindex", "0");
    w.addEventListener("keydown", function (e) {
      var m = { ArrowUp: [0, -1], ArrowDown: [0, 1], ArrowLeft: [-1, 0], ArrowRight: [1, 0] }[e.key];
      if (m) { e.preventDefault(); mv(m[0], m[1]); }
    });
    var off;
    draggable(svg, polyM, {
      start: function (p) { off = sub(M, P(p.x / U, p.y / U)); },
      move: function (p) { var n = P(Math.round(p.x / U + off.x), Math.round(p.y / U + off.y)); if (fits(n) && (n.x !== M.x || n.y !== M.y)) { M = n; done = false; fb.textContent = ""; update(); } }
    });
    function update() {
      var s = TSHAPES[sh];
      function at(a) { return ptsAttr(s.map(function (p) { return P((a.x + p.x) * U, (a.y + p.y) * U); })); }
      polyO.setAttribute("points", at(A)); polyM.setAttribute("points", at(M)); polyT.setAttribute("points", at(add(A, tgt)));
      ins.innerHTML = "🎯 " + T("Mou la figura ", "Mueve la figura ", "Move the shape ") + moveText(tgt.x, tgt.y) + ".";
      cnt.innerHTML = "<h4>" + T("Has mogut:", "Has movido:", "You've moved:") + "</h4><p>" + moveText(M.x - A.x, M.y - A.y) + "</p>";
    }
    function newGame() {
      sh = pick(Object.keys(TSHAPES));
      for (var i = 0; i < 500; i++) {
        A = P(rint(0, 16), rint(0, 10)); tgt = P(rint(-7, 7), rint(-5, 5));
        if (fits(A) && fits(add(A, tgt)) && (tgt.x || tgt.y) && Math.abs(tgt.x) + Math.abs(tgt.y) >= 3) break;
      }
      M = P(A.x, A.y); done = false; polyT.style.display = "none"; fb.textContent = ""; fb.className = "feedback";
      update();
    }
    var tools = h("div", { class: "tools" }, w);
    btn(tools, "✔️ " + L3("Comprova", "Comprueba", "Check"), "", function () {
      if (done) return;
      var dx = tgt.x - (M.x - A.x), dy = tgt.y - (M.y - A.y), good = !dx && !dy;
      done = true; tot++;
      if (good) { ok++; party(); }
      fb.className = "feedback " + (good ? "ok" : "ko");
      fb.innerHTML = good ? "🎉 " + T("Molt bé! Has fet la translació.", "¡Muy bien! Has hecho la traslación.", "Well done! That's the translation.")
        : "🤔 " + T("Encara falta moure-la ", "Todavía falta moverla ", "You still need to move it ") + moveText(dx, dy) + ".";
      sc.textContent = "⭐ " + ok + " / " + tot;
    });
    btn(tools, "👀 " + L3("Solució", "Solución", "Solution"), "ghost", function () { polyT.style.display = ""; });
    btn(tools, "↺ " + L3("Torna a l'inici", "Vuelve al inicio", "Back to start"), "ghost", function () { M = P(A.x, A.y); done = false; fb.textContent = ""; update(); });
    btn(tools, "▶ " + L3("Nou repte", "Nuevo reto", "New challenge"), "ghost", newGame);
    newGame(); onLang(update);
  };

  /* =====================================================
     5. CIRCUMFERÈNCIA I CERCLE
     ===================================================== */
  function nAng(a) { while (a > PI) a -= 2 * PI; while (a <= -PI) a += 2 * PI; return a; }
  function cm1(x) { var r = Math.round(x * 10) / 10; return (Math.abs(r - Math.round(r)) < .05 ? String(Math.round(r)) : fmt(r)) + " cm"; }
  var CEL = {
    centre: { n: ["Centre", "Centro", "Centre"], col: "#1f2937",
      d: ["El punt del mig. Tots els punts de la circumferència estan a la mateixa distància del centre.", "El punto del medio. Todos los puntos de la circunferencia están a la misma distancia del centro.", "The point in the middle. Every point on the circle is the same distance from the centre."] },
    radi: { n: ["Radi", "Radio", "Radius"], col: "#f59e0b",
      d: ["Segment que va del centre a un punt de la circumferència.", "Segmento que va del centro a un punto de la circunferencia.", "A segment from the centre to a point on the circle."] },
    diam: { n: ["Diàmetre", "Diámetro", "Diameter"], col: "#2563eb",
      d: ["Segment que uneix dos punts de la circumferència passant pel centre. Fa el doble que el radi.", "Segmento que une dos puntos de la circunferencia pasando por el centro. Mide el doble que el radio.", "A segment joining two points on the circle through the centre. It's twice as long as the radius."] },
    corda: { n: ["Corda", "Cuerda", "Chord"], col: "#16a34a",
      d: ["Segment que uneix dos punts qualssevol de la circumferència.", "Segmento que une dos puntos cualesquiera de la circunferencia.", "A segment joining any two points on the circle."] },
    arc: { n: ["Arc", "Arco", "Arc"], col: "#9333ea",
      d: ["Tros de circumferència comprés entre dos punts. Cada corda talla la circumferència en dos arcs.", "Trozo de circunferencia comprendido entre dos puntos. Cada cuerda corta la circunferencia en dos arcos.", "A piece of the circle between two points. Each chord splits the circle into two arcs."] },
    circ: { n: ["Circumferència", "Circunferencia", "Circle"], col: "#ef4444",
      d: ["La línia corba i tancada: només la vora.", "La línea curva y cerrada: solo el borde.", "The closed curved line: just the edge."] },
    cercle: { n: ["Cercle", "Círculo", "Disc"], col: "#ef4444",
      d: ["La superfície: la circumferència i tota la part de dins.", "La superficie: la circunferencia y toda la parte de dentro.", "The surface: the circle and everything inside it."] }
  };
  function CN(k) { return TN(CEL[k].n); }

  W["circ-lab"] = function (w) {
    var lay = layout(w), B = board(lay.wrap, 16, 10), svg = B.svg;
    var O = P(6.5, 5), r = 3.5, aR = -1.05, aD = PI, aC1 = .55, aC2 = 2.35, focus = "all";
    var gDisc = sv("g", {}, svg), disc = sv("circle", { style: "fill:var(--c)" }, gDisc);
    var G = {};
    ["circ", "arc", "corda", "diam", "radi", "centre"].forEach(function (k) { G[k] = sv("g", { style: "transition:opacity .25s" }, svg); });
    var gH = sv("g", {}, svg);
    var cLine = sv("circle", { style: "fill:none;stroke:var(--c);stroke-width:5" }, G.circ);
    var arcP = sv("path", { style: "fill:none;stroke:" + CEL.arc.col + ";stroke-width:11;stroke-linecap:round;opacity:.85" }, G.arc);
    var chord = sv("line", { style: "stroke:" + CEL.corda.col + ";stroke-width:5;stroke-linecap:round" }, G.corda);
    var diam = sv("line", { style: "stroke:" + CEL.diam.col + ";stroke-width:5;stroke-linecap:round" }, G.diam);
    var gDL = sv("g", {}, G.diam);
    var rad = sv("line", { style: "stroke:" + CEL.radi.col + ";stroke-width:6;stroke-linecap:round" }, G.radi);
    var gRL = sv("g", {}, G.radi);
    var cDot = sv("circle", { r: 7, style: "fill:" + CEL.centre.col }, G.centre);
    var cLab = sv("text", { "text-anchor": "middle", class: "lab big" }, G.centre, "O");
    var hO = handle(gH, "#1f2937"), hR = handle(gH, CEL.radi.col), hD1 = handle(gH, CEL.diam.col), hD2 = handle(gH, CEL.diam.col), hC1 = handle(gH, CEL.corda.col), hC2 = handle(gH, CEL.corda.col);
    // panell: noms (per a destacar-ne un) i explicació
    var pN = h("div", { class: "panel" }, lay.side);
    h("h4", {}, pN, L3("Toca un nom", "Toca un nombre", "Tap a name"));
    var chips = h("div", { class: "chips" }, pN);
    var keys = ["all", "centre", "radi", "diam", "corda", "arc", "circ", "cercle"], cb = {};
    keys.forEach(function (k) {
      var b = h("button", { type: "button", class: "opt" + (k === "all" ? " sel" : "") }, chips,
        k === "all" ? "✨ " + L3("Tots", "Todos", "All") : '<i style="background:' + CEL[k].col + (k === "circ" ? ";background:none;border:3px solid " + CEL[k].col : "") + '"></i>' + L3(CEL[k].n[0], CEL[k].n[1], CEL[k].n[2]));
      b.addEventListener("click", function () { focus = k; keys.forEach(function (x) { cb[x].classList.toggle("sel", x === k); }); update(); });
      cb[k] = b;
    });
    var pI = h("div", { class: "panel" }, lay.side);
    function fits() { O = P(clamp(O.x, r + .25, 16 - r - .25), clamp(O.y, r + .25, 10 - r - .25)); }
    function snapA(a) { var dg = a * 180 / PI, n = Math.round(dg / 15) * 15; return Math.abs(dg - n) < 4 ? n * PI / 180 : a; }
    var off;
    draggable(svg, hO, {
      start: function (p) { off = sub(O, P(p.x / U, p.y / U)); },
      move: function (p) { var q = add(P(p.x / U, p.y / U), off); O = P(Math.round(q.x * 2) / 2, Math.round(q.y * 2) / 2); fits(); update(); }
    });
    draggable(svg, hR, { move: function (p) {
      var q = sub(P(p.x / U, p.y / U), O);
      r = clamp(Math.round(len(q) * 2) / 2, 1.5, 4.5); aR = snapA(Math.atan2(q.y, q.x)); fits(); update();
    } });
    function angOf(p) { return Math.atan2(p.y / U - O.y, p.x / U - O.x); }
    draggable(svg, hD1, { move: function (p) { aD = snapA(angOf(p)); update(); } });
    draggable(svg, hD2, { move: function (p) { aD = snapA(angOf(p) + PI); update(); } });
    function chordSnap() { var d = nAng(aC2 - aC1); if (Math.abs(Math.abs(d) - PI) < 6 * PI / 180) aC2 = aC1 + (d > 0 ? PI : -PI); }
    draggable(svg, hC1, { move: function (p) { aC1 = angOf(p); chordSnap(); update(); } });
    draggable(svg, hC2, { move: function (p) { aC2 = angOf(p); chordSnap(); update(); } });
    var tools = h("div", { class: "tools" }, w);
    btn(tools, "↺ " + L3("Torna a començar", "Vuelve a empezar", "Start again"), "small ghost", function () { O = P(6.5, 5); r = 3.5; aR = -1.05; aD = PI; aC1 = .55; aC2 = 2.35; update(); });
    btn(tools, "🎲 " + L3("Una corda qualsevol", "Una cuerda cualquiera", "Random chord"), "small ghost", function () { aC1 = rnd(-PI, PI); aC2 = aC1 + rnd(.8, 2.6) * (Math.random() < .5 ? 1 : -1); update(); });
    function update() {
      var o = P(O.x * U, O.y * U), R = r * U;
      function at(a) { return add(o, mul(dirv(a), R)); }
      cLine.setAttribute("cx", o.x); cLine.setAttribute("cy", o.y); cLine.setAttribute("r", R);
      disc.setAttribute("cx", o.x); disc.setAttribute("cy", o.y); disc.setAttribute("r", R);
      disc.style.fillOpacity = focus === "cercle" ? .38 : focus === "all" ? .08 : 0;
      var pR = at(aR), d1 = at(aD), d2 = at(aD + PI), c1 = at(aC1), c2 = at(aC2), dc = nAng(aC2 - aC1);
      rad.setAttribute("x1", o.x); rad.setAttribute("y1", o.y); rad.setAttribute("x2", pR.x); rad.setAttribute("y2", pR.y);
      diam.setAttribute("x1", d1.x); diam.setAttribute("y1", d1.y); diam.setAttribute("x2", d2.x); diam.setAttribute("y2", d2.y);
      chord.setAttribute("x1", c1.x); chord.setAttribute("y1", c1.y); chord.setAttribute("x2", c2.x); chord.setAttribute("y2", c2.y);
      arcP.setAttribute("d", arcD(o, R, aC1, aC1 + dc));
      cDot.setAttribute("cx", o.x); cDot.setAttribute("cy", o.y);
      var lo = add(o, mul(dirv(aR + PI * .72), 26)); cLab.setAttribute("x", lo.x); cLab.setAttribute("y", lo.y + 8);
      clear(gRL); clear(gDL);
      var nr = P(-Math.sin(aR), Math.cos(aR)), mr = add(mid(o, pR), mul(nr, 24));
      pill(gRL, mr.x, mr.y, "r = " + cm1(r), CEL.radi.col);
      var nd = P(-Math.sin(aD), Math.cos(aD)), md = add(add(o, mul(dirv(aD), R * .55)), mul(nd, 24));
      pill(gDL, md.x, md.y, "d = " + cm1(2 * r), CEL.diam.col);
      hO.place(o); hR.place(pR); hD1.place(d1); hD2.place(d2); hC1.place(c1); hC2.place(c2);
      Object.keys(G).forEach(function (k) { G[k].style.opacity = focus === "all" || focus === k || (focus === "cercle" && k === "circ") ? 1 : .12; });
      var hv = { centre: [hO], radi: [hR], diam: [hD1, hD2], corda: [hC1, hC2], arc: [hC1, hC2] };
      [hO, hR, hD1, hD2, hC1, hC2].forEach(function (x) { x.style.opacity = .35; });
      (focus === "all" || focus === "circ" || focus === "cercle" ? [hO, hR, hD1, hD2, hC1, hC2] : hv[focus]).forEach(function (x) { x.style.opacity = 1; });
      var isD = Math.abs(Math.abs(dc) - PI) < 1e-6, cl = dist(c1, c2) / U;
      var m = "";
      if (focus === "all") {
        m = "<h4>" + T("Les mesures", "Las medidas", "The measurements") + '</h4><div class="meas"><span>' + CN("radi") + "</span><b>" + cm1(r) + "</b><span>" + CN("diam") + "</span><b>" + cm1(2 * r) + "</b><span>" + CN("corda") + "</span><b>" + cm1(cl) + "</b></div>" +
          '<p style="margin:6px 0 0"><b>d = 2 × r</b> → ' + cm1(2 * r) + " = 2 × " + cm1(r) + "</p>";
      } else {
        m = '<p class="el-def"><b class="nm" style="color:' + (CEL[focus].col) + '">' + CN(focus) + "</b><br>" + TN(CEL[focus].d) + "</p>";
        if (focus === "radi") m += '<p style="margin:8px 0 0">r = <b>' + cm1(r) + "</b></p>";
        if (focus === "diam") m += '<p style="margin:8px 0 0">d = 2 × ' + cm1(r) + " = <b>" + cm1(2 * r) + "</b></p>";
        if (focus === "corda") m += '<p style="margin:8px 0 0">' + T("Aquesta corda fa", "Esta cuerda mide", "This chord is") + " <b>" + cm1(cl) + "</b>.</p>";
      }
      if (isD && (focus === "all" || focus === "corda")) m += '<span class="badge" style="background:' + CEL.corda.col + '">🎉 ' + T("La corda passa pel centre: és un diàmetre!", "La cuerda pasa por el centro: ¡es un diámetro!", "The chord goes through the centre: it's a diameter!") + "</span>";
      pI.innerHTML = m;
    }
    update(); onLang(update);
  };

  /* ---------- 5b. joc: circumferències i cercles ---------- */
  W["circ-game"] = function (w) {
    var lay = layout(w), B = board(lay.wrap, 12, 8), svg = B.svg, g = sv("g", {}, svg);
    var q = h("div", { class: "game-q" }, lay.side), o = h("div", { class: "opts" }, lay.side), fb = h("div", { class: "feedback" }, lay.side), sc = h("div", { class: "stars" }, lay.side);
    var tools = h("div", { class: "tools" }, w);
    btn(tools, "▶ " + L3("Una altra pregunta", "Otra pregunta", "Another question"), "", next);
    var cur, ok = 0, tot = 0, done = false, prevK = "";
    var NAMES = ["centre", "radi", "diam", "corda", "arc", "circ", "cercle"];
    var OBJ = [["💍", "circ"], ["⭕", "circ"], ["🍕", "cercle"], ["🍪", "cercle"], ["🪙", "cercle"]];
    function gen() {
      var t = Math.random(), c = P(6 * U, 4 * U), R = 3 * U, a = rnd(-PI, PI);
      if (t < .55) {
        var k; do { k = pick(NAMES); } while (k === prevK);
        prevK = k;
        var others = shuffle(NAMES.filter(function (x) { return x !== k; })).slice(0, 3);
        return { kind: "name", k: k, a: a, ans: k, opts: shuffle(others.concat([k])), q: ["Com es diu el que està pintat?", "¿Cómo se llama lo que está pintado?", "What is the coloured part called?"] };
      }
      if (t < .85) {
        var rr = rint(2, 9), fromR = Math.random() < .5, ans = fromR ? 2 * rr : rr;
        var opts = [ans];
        [fromR ? rr : 2 * rr, ans + 1, ans - 1, ans + 2, 4 * rr, rr + 2].forEach(function (v) { if (v > 0 && opts.indexOf(v) < 0 && opts.length < 4) opts.push(v); });
        return { kind: "num", r: rr, fromR: fromR, a: a, ans: String(ans), opts: shuffle(opts.map(String)),
          q: fromR ? ["El radi fa " + rr + " cm. Quant fa el diàmetre?", "El radio mide " + rr + " cm. ¿Cuánto mide el diámetro?", "The radius is " + rr + " cm. How long is the diameter?"]
                   : ["El diàmetre fa " + 2 * rr + " cm. Quant fa el radi?", "El diámetro mide " + 2 * rr + " cm. ¿Cuánto mide el radio?", "The diameter is " + 2 * rr + " cm. How long is the radius?"] };
      }
      var ob = pick(OBJ);
      return { kind: "obj", e: ob[0], ans: ob[1], opts: ["circ", "cercle"], q: ["S'assembla més a una circumferència o a un cercle?", "¿Se parece más a una circunferencia o a un círculo?", "Is it more like a circle (a line) or a disc?"] };
    }
    function draw() {
      clear(g);
      var c = P(6 * U, 4 * U), R = 3 * U, a = cur.a || 0;
      function at(x) { return add(c, mul(dirv(x), R)); }
      if (cur.kind === "obj") { sv("text", { x: c.x, y: c.y + 52, "text-anchor": "middle", class: "emoji-q" }, g, cur.e); return; }
      var k = cur.kind === "name" ? cur.k : "";
      var hi = "stroke:var(--c);stroke-width:8;stroke-linecap:round;fill:none";
      sv("circle", { cx: c.x, cy: c.y, r: R, style: k === "cercle" ? "fill:var(--c);fill-opacity:.35;stroke:var(--c);stroke-width:5" : k === "circ" ? "fill:none;stroke:var(--c);stroke-width:9" : "fill:none;stroke:#94a3b8;stroke-width:4" }, g);
      if (cur.kind === "num") {
        var e = at(a), e1 = at(a + PI);
        if (cur.fromR) {
          sv("line", { x1: e1.x, y1: e1.y, x2: e.x, y2: e.y, style: "stroke:#2563eb;stroke-width:4;stroke-dasharray:8 8;stroke-linecap:round" }, g);
          sv("line", { x1: c.x, y1: c.y, x2: e.x, y2: e.y, style: "stroke:#f59e0b;stroke-width:7;stroke-linecap:round" }, g);
          pill(g, (c.x + e.x) / 2 - Math.sin(a) * 24, (c.y + e.y) / 2 + Math.cos(a) * 24, "r = " + cur.r + " cm", "#f59e0b");
          pill(g, (c.x + e1.x) / 2 - Math.sin(a) * 24, (c.y + e1.y) / 2 + Math.cos(a) * 24, "d = ?", "#2563eb");
        } else {
          var b = at(a + 1.9);
          sv("line", { x1: e1.x, y1: e1.y, x2: e.x, y2: e.y, style: "stroke:#2563eb;stroke-width:7;stroke-linecap:round" }, g);
          sv("line", { x1: c.x, y1: c.y, x2: b.x, y2: b.y, style: "stroke:#f59e0b;stroke-width:4;stroke-dasharray:8 8;stroke-linecap:round" }, g);
          pill(g, c.x - Math.sin(a) * 26 + Math.cos(a) * 60, c.y + Math.cos(a) * 26 + Math.sin(a) * 60, "d = " + 2 * cur.r + " cm", "#2563eb");
          var mb = mid(c, b); pill(g, mb.x - Math.sin(a + 1.9) * 24, mb.y + Math.cos(a + 1.9) * 24, "r = ?", "#f59e0b");
        }
        sv("circle", { cx: c.x, cy: c.y, r: 6, style: "fill:var(--ink)" }, g);
        return;
      }
      if (k === "radi") { var p = at(a); sv("line", { x1: c.x, y1: c.y, x2: p.x, y2: p.y, style: hi }, g); }
      if (k === "diam") { var p1 = at(a), p2 = at(a + PI); sv("line", { x1: p1.x, y1: p1.y, x2: p2.x, y2: p2.y, style: hi }, g); }
      if (k === "corda") { var q1 = at(a), q2 = at(a + rnd(1.2, 2.3)); sv("line", { x1: q1.x, y1: q1.y, x2: q2.x, y2: q2.y, style: hi }, g); }
      if (k === "arc") sv("path", { d: arcD(c, R, a, a + rnd(1, 2.2)), style: hi + ";stroke-width:11" }, g);
      sv("circle", { cx: c.x, cy: c.y, r: k === "centre" ? 11 : 5, class: k === "centre" ? "pulse" : "", style: "fill:" + (k === "centre" ? "var(--c)" : "#94a3b8") }, g);
    }
    function label(x) { return cur.kind === "num" ? x + " cm" : L3(CEL[x].n[0], CEL[x].n[1], CEL[x].n[2]); }
    function next() {
      cur = gen(); done = false; fb.textContent = ""; fb.className = "feedback";
      q.innerHTML = L3(cur.q[0], cur.q[1], cur.q[2]);
      clear(o);
      cur.opts.forEach(function (x) {
        var b = h("button", { type: "button", class: "opt" }, o, label(x));
        b.dataset.k = x;
        b.addEventListener("click", function () {
          if (done) return;
          done = true; tot++;
          var good = x === cur.ans;
          o.querySelectorAll(".opt").forEach(function (y) { if (y.dataset.k === cur.ans) y.classList.add("good"); else if (y === b) y.classList.add("badx"); });
          if (good) { ok++; party(); }
          fb.className = "feedback " + (good ? "ok" : "ko");
          fb.innerHTML = good ? "🎉 " + L3("Molt bé!", "¡Muy bien!", "Well done!") : "🤔 " + L3("Gairebé! Mira la resposta en verd.", "¡Casi! Mira la respuesta en verde.", "Nearly! Look at the answer in green.");
          sc.textContent = "⭐ " + ok + " / " + tot;
        });
      });
      draw();
    }
    next();
  };

  /* =====================================================
     6. DIBUIXEM UNA CIRCUMFERÈNCIA (pas a pas)
     ===================================================== */
  W["build-circ"] = function (w) {
    var mode = "r";
    function T3(va, es, en) { return function () { return T(va, es, en); }; }
    var setup = function (box, onCh) {
      var seg = h("div", { class: "seg-ctl", style: "flex-wrap:wrap" }, box);
      var M = [["r", L3("Amb el radi", "Con el radio", "From the radius")], ["d", L3("Amb el diàmetre", "Con el diámetro", "From the diameter")], ["f", "🌸 " + L3("Flor", "Flor", "Flower")]];
      var mb = M.map(function (m) { var b = h("button", { type: "button" }, seg, m[1]); b.addEventListener("click", function () { mode = m[0]; sync(); onCh(); }); return b; });
      var sl = h("div", { class: "sliders", style: "margin-top:10px" }, box), rows = {};
      function row(k) { rows[k] = h("div", {}, sl); return rows[k]; }
      var r = slider(row("r"), L3("radi", "radio", "radius"), 2, 5, 3, onCh), d = slider(row("d"), L3("diàm.", "diám.", "diam."), 4, 10, 8, onCh, 2), f = slider(row("f"), L3("radi", "radio", "radius"), 2, 4, 3, onCh);
      function sync() {
        mb.forEach(function (b, i) { b.classList.toggle("on", M[i][0] === mode); });
        Object.keys(rows).forEach(function (k) { rows[k].style.display = k === mode ? "" : "none"; });
      }
      sync();
      return function () { return { r: r(), d: d(), f: f() }; };
    };
    var O = P(8 * U, 6 * U);
    function circleSteps(rc, withRuler) {
      var Rr = rc * U, Rp = add(O, P(Rr, 0)), st = [];
      st.push({ text: T3("Marquem un punt amb el llapis: serà el <b>centre O</b>.", "Marcamos un punto con el lápiz: será el <b>centro O</b>.", "We mark a dot with the pencil: it will be the <b>centre O</b>."),
        acts: [{ t: "pt", p: O, label: "O", off: P(-18, -14) }] });
      if (withRuler) {
        st.push({ text: T3("Posem el <b>regle</b> amb el 0 en O i fem una marca als <b>" + rc + " cm</b>.", "Ponemos la <b>regla</b> con el 0 en O y hacemos una marca en los <b>" + rc + " cm</b>.", "We put the <b>ruler</b> with 0 on O and make a mark at <b>" + rc + " cm</b>."),
          acts: [{ t: "ruler", a: O, b: Rp, thin: true }, { t: "pt", p: Rp, label: "", aux: true }] });
        st.push({ text: T3("Obrim el <b>compàs</b>: la <b>punxa</b> en O i el <b>llapis</b> a la marca. L'obertura és el radi: <b>" + rc + " cm</b>.", "Abrimos el <b>compás</b>: la <b>punta</b> en O y el <b>lápiz</b> en la marca. La abertura es el radio: <b>" + rc + " cm</b>.", "We open the <b>compass</b>: <b>needle</b> on O and <b>pencil</b> on the mark. The opening is the radius: <b>" + rc + " cm</b>."),
          acts: [{ t: "cpos", c: O, r: Rr, ang: 0 }] });
      } else st[0].acts.push({ t: "cpos", c: O, r: Rr, ang: -PI / 2 });
      st.push({ text: T3("Girem el compàs <b>una volta sencera</b>, sense moure la punxa i sense obrir-lo ni tancar-lo.", "Giramos el compás <b>una vuelta entera</b>, sin mover la punta y sin abrirlo ni cerrarlo.", "We turn the compass <b>all the way round</b>, without moving the needle or opening or closing it."),
        acts: [{ t: "arc", c: O, r: Rr, a0: withRuler ? 0 : -PI / 2, a1: (withRuler ? 0 : -PI / 2) - 2 * PI }] });
      return st;
    }
    function planCirc(rc, dd) {
      var Rr = rc * U, st = circleSteps(rc, true);
      if (dd) st.unshift({ text: T3("Ens diuen que el <b>diàmetre</b> fa <b>" + dd + " cm</b>. El compàs s'obri amb el radi, que és la meitat: <b>" + dd + " ÷ 2 = " + rc + " cm</b>.", "Nos dicen que el <b>diámetro</b> mide <b>" + dd + " cm</b>. El compás se abre con el radio, que es la mitad: <b>" + dd + " : 2 = " + rc + " cm</b>.", "We're told the <b>diameter</b> is <b>" + dd + " cm</b>. We open the compass to the radius, which is half of it: <b>" + dd + " ÷ 2 = " + rc + " cm</b>."), acts: [] });
      var top = P(O.x, O.y - Rr), bot = P(O.x, O.y + Rr);
      st.push({ text: T3("🎉 Ja tenim la circumferència de centre O i <b>radi " + rc + " cm</b>. El seu <b>diàmetre</b> fa <b>" + 2 * rc + " cm</b>.", "🎉 Ya tenemos la circunferencia de centro O y <b>radio " + rc + " cm</b>. Su <b>diámetro</b> mide <b>" + 2 * rc + " cm</b>.", "🎉 There's our circle with centre O and <b>radius " + rc + " cm</b>. Its <b>diameter</b> is <b>" + 2 * rc + " cm</b>."),
        acts: [{ t: "disc", c: O, r: Rr }, { t: "rseg", a: O, b: add(O, P(Rr, 0)), col: "#f59e0b" }, { t: "rseg", a: top, b: bot, col: "#2563eb" },
          { t: "len", p: add(O, P(Rr / 2, -20)), text: "r = " + rc + " cm" }, { t: "len", p: P(O.x - 58, O.y + Rr / 2), text: "d = " + 2 * rc + " cm" }] });
      return { steps: st, happy: true, center: O,
        intro: dd ? T3("Volem una circumferència de <b>diàmetre " + dd + " cm</b>. Necessitem el regle i el compàs.", "Queremos una circunferencia de <b>diámetro " + dd + " cm</b>. Necesitamos la regla y el compás.", "We want a circle with a <b>diameter of " + dd + " cm</b>. We need a ruler and a compass.")
          : T3("Volem una circumferència de <b>radi " + rc + " cm</b>. Necessitem el regle i el compàs.", "Queremos una circunferencia de <b>radio " + rc + " cm</b>. Necesitamos la regla y el compás.", "We want a circle with a <b>radius of " + rc + " cm</b>. We need a ruler and a compass.") };
    }
    function planFlower(rc) {
      var Rr = rc * U, st = circleSteps(rc, false);
      st[0].text = T3("Marquem el <b>centre O</b> i obrim el compàs <b>" + rc + " cm</b>.", "Marcamos el <b>centro O</b> y abrimos el compás <b>" + rc + " cm</b>.", "We mark the <b>centre O</b> and open the compass to <b>" + rc + " cm</b>.");
      var Pk = [], th = [];
      for (var k = 0; k < 6; k++) { th.push(-PI / 2 + k * PI / 3); Pk.push(add(O, mul(dirv(th[k]), Rr))); }
      function arcK(k) { return { t: "arc", c: Pk[k], r: Rr, a0: th[k] + PI - PI / 3, a1: th[k] + PI + PI / 3 }; }
      function ptK(k) { return { t: "pt", p: Pk[k], label: String(k + 1), aux: true, off: mul(dirv(th[k]), 20) }; }
      st.push({ text: T3("<b>Sense canviar l'obertura</b>, punxem en un punt de la circumferència (el 1) i fem un arc per dins. Mira: passa pel centre!", "<b>Sin cambiar la abertura</b>, pinchamos en un punto de la circunferencia (el 1) y hacemos un arco por dentro. ¡Mira: pasa por el centro!", "<b>Without changing the opening</b>, we put the needle on a point of the circle (point 1) and draw an arc inside. Look: it goes through the centre!"),
        acts: [ptK(0), arcK(0)] });
      st.push({ text: T3("L'arc talla la circumferència en el punt 2. Punxem allí i fem un altre arc.", "El arco corta la circunferencia en el punto 2. Pinchamos allí y hacemos otro arco.", "The arc crosses the circle at point 2. We put the needle there and draw another arc."),
        acts: [ptK(1), arcK(1)] });
      st.push({ text: T3("Fem el mateix amb cada punt nou (3, 4, 5 i 6) fins a tornar al principi.", "Hacemos lo mismo con cada punto nuevo (3, 4, 5 y 6) hasta volver al principio.", "We do the same with each new point (3, 4, 5 and 6) until we get back to the start."),
        acts: [ptK(2), arcK(2), ptK(3), arcK(3), ptK(4), arcK(4), ptK(5), arcK(5)] });
      var COLS = ["#f472b6", "#fb923c", "#facc15", "#4ade80", "#60a5fa", "#a78bfa"];
      st.push({ text: T3("🌸 Pintem els pètals. Quina flor més bonica! Tots els arcs tenen el mateix radi que la circumferència.", "🌸 Pintamos los pétalos. ¡Qué flor más bonita! Todos los arcos tienen el mismo radio que la circunferencia.", "🌸 We colour the petals. What a lovely flower! Every arc has the same radius as the circle."),
        acts: Pk.map(function (p, k) { return { t: "petal", a: O, b: p, r: Rr, col: COLS[k] }; }) });
      return { steps: st, happy: true, center: O,
        intro: T3("Amb el compàs també podem fer dibuixos. Fem una <b>flor de 6 pètals</b>!", "Con el compás también podemos hacer dibujos. ¡Hagamos una <b>flor de 6 pétalos</b>!", "We can also make pictures with a compass. Let's make a <b>6-petal flower</b>!") };
    }
    setup.plan = function (p) { return mode === "f" ? planFlower(p.f) : mode === "d" ? planCirc(p.d / 2, p.d) : planCirc(p.r, 0); };
    Player(w, 16, 12, setup);
  };

  /* =====================================================
     7. POSICIONS RELATIVES
     ===================================================== */
  var POS_L = {
    ext: { n: ["Exterior", "Exterior", "Outside"], k: 0 },
    tan: { n: ["Tangent", "Tangente", "Tangent"], k: 1 },
    sec: { n: ["Secant", "Secante", "Secant"], k: 2 }
  };
  var POS_C = {
    ext: { n: ["Exteriors", "Exteriores", "Separate"], k: 0 },
    tanE: { n: ["Tangents exteriors", "Tangentes exteriores", "Touching outside"], k: 1 },
    sec: { n: ["Secants", "Secantes", "Intersecting"], k: 2 },
    tanI: { n: ["Tangents interiors", "Tangentes interiores", "Touching inside"], k: 1 },
    int: { n: ["Interiors", "Interiores", "One inside the other"], k: 0 },
    conc: { n: ["Concèntriques", "Concéntricas", "Concentric"], k: 0 }
  };
  function nPts(n) { return n + " " + (n === 1 ? T("punt en comú", "punto en común", "point in common") : T("punts en comú", "puntos en común", "points in common")); }
  function redDot(g, p) { sv("circle", { cx: p.x, cy: p.y, r: 8, class: "pop", style: "fill:#dc2626;stroke:var(--paper);stroke-width:3" }, g); }
  function lineCirc(Q, t, c, R) { var L = 30 * U; return segCirc(sub(Q, mul(t, L)), add(Q, mul(t, L)), c, R); }
  function classLine(d, R) { return Math.abs(d - R) < .5 ? "tan" : d > R ? "ext" : "sec"; }
  function classCirc(D, r1, r2) {
    var e = .5;
    if (Math.abs(D - (r1 + r2)) < e) return "tanE";
    if (D > r1 + r2) return "ext";
    if (D < e) return Math.abs(r1 - r2) < e ? "same" : "conc";
    if (Math.abs(D - Math.abs(r1 - r2)) < e) return "tanI";
    if (D < Math.abs(r1 - r2)) return "int";
    return "sec";
  }
  function circPts(c1, r1, c2, r2, k) {
    var u = unit(sub(c2, c1));
    if (k === "tanE") return [add(c1, mul(u, r1))];
    if (k === "tanI") return r1 >= r2 ? [add(c1, mul(u, r1))] : [add(c2, mul(u, -r2))];
    if (k === "sec") return circCirc(c1, r1, c2, r2);
    return [];
  }

  W["pos-line"] = function (w) {
    var lay = layout(w), B = board(lay.wrap, 16, 10), svg = B.svg;
    var O = P(7 * U, 5 * U), R = 3 * U, Q = P(7 * U, 1.2 * U), t = P(1, 0);
    var gC = sv("g", {}, svg), gD = sv("g", {}, svg), gL = sv("g", {}, svg), gP = sv("g", {}, svg), gH = sv("g", {}, svg);
    var disc = sv("circle", { style: "fill:var(--c-soft);stroke:var(--c);stroke-width:5" }, gC);
    sv("circle", { cx: O.x, cy: O.y, r: 6, style: "fill:var(--ink)" }, gC);
    sv("text", { x: O.x - 18, y: O.y + 26, class: "lab big" }, gC, "O");
    var line = sv("line", { style: "stroke:var(--ink);stroke-width:5;stroke-linecap:round" }, gL);
    var hit = sv("line", { class: "line-hit", style: "stroke:transparent;stroke-width:44" }, gL);
    var knob = sv("g", { class: "drag-pt" }, gH);
    sv("circle", { r: 20, style: "fill:#fff;stroke:var(--c);stroke-width:3" }, knob);
    sv("text", { y: 8, "text-anchor": "middle", style: "font:700 22px Nunito,sans-serif;fill:var(--c)" }, knob, "⟳");
    var pR = h("div", { class: "panel" }, lay.side), pB = h("div", { class: "panel" }, lay.side);
    var rr = slider(h("div", { class: "sliders" }, pR), L3("radi", "radio", "radius"), 2, 4, 3, function () { R = rr() * U; snapT(); update(); });
    function nrm() { return P(-t.y, t.x); }
    function dist0() { return Math.abs(dot(sub(O, Q), nrm())); }
    var magnet = false;  // 🧲 imant: quan està encés, la recta s'enganxa en ser tangent
    function snapT() {
      if (!magnet) return;
      var n = nrm(), s = dot(sub(Q, O), n), d = Math.abs(s);
      if (Math.abs(d - R) < .3 * U) Q = add(Q, mul(n, (s >= 0 ? 1 : -1) * (R - d)));
    }
    function keep() { Q = P(clamp(Q.x, .6 * U, B.W - .6 * U), clamp(Q.y, .6 * U, B.H - .6 * U)); }
    var off;
    draggable(svg, hit, {
      start: function (p) { off = sub(Q, p); },
      move: function (p) { Q = add(p, off); keep(); snapT(); update(); }
    });
    draggable(svg, knob, { move: function (p) {
      var v = sub(p, Q); if (len(v) < 20) return;
      t = dirv(Math.atan2(v.y, v.x)); snapT(); update();  // gir lliure
    } });
    var tools = h("div", { class: "tools" }, w);
    [["ext", 4.4], ["tan", 3], ["sec", 1.4]].forEach(function (k) {
      btn(tools, L3(POS_L[k[0]].n[0], POS_L[k[0]].n[1], POS_L[k[0]].n[2]), "small ghost", function () { t = P(1, 0); R = rr() * U; Q = P(7 * U, O.y - (k[0] === "tan" ? R : k[0] === "ext" ? R + 1.3 * U : R * .45)); update(); });
    });
    var bM = btn(tools, "🧲 " + L3("Imant", "Imán", "Snap"), "small ghost", function () { magnet = !magnet; bM.classList.toggle("on", magnet); snapT(); update(); });
    function update() {
      disc.setAttribute("cx", O.x); disc.setAttribute("cy", O.y); disc.setAttribute("r", R);
      var a = sub(Q, mul(t, 30 * U)), b = add(Q, mul(t, 30 * U));
      [line, hit].forEach(function (l) { l.setAttribute("x1", a.x); l.setAttribute("y1", a.y); l.setAttribute("x2", b.x); l.setAttribute("y2", b.y); });
      // el botó de girar va sobre la recta, dins del taulell i lluny de la circumferència (per no tapar els punts)
      var kp = null;
      [6, 5, 4.2, 3.4, 2.6].some(function (sd) { return [1, -1].some(function (sg) {
        var c = add(Q, mul(t, sd * U * sg));
        if (c.x > 24 && c.x < B.W - 24 && c.y > 24 && c.y < B.H - 24 && dist(c, O) > R + 30) { kp = c; return true; }
        return false;
      }); });
      if (!kp) kp = add(Q, mul(t, 3.2 * U));
      knob.setAttribute("transform", "translate(" + kp.x.toFixed(1) + " " + kp.y.toFixed(1) + ")");
      var d = dist0(), k = classLine(d, R), n = nrm(), F = sub(O, mul(n, dot(sub(O, Q), n)));
      clear(gD); clear(gP);
      if (d > 4) {
        sv("line", { x1: O.x, y1: O.y, x2: F.x, y2: F.y, style: "stroke:#9333ea;stroke-width:3;stroke-dasharray:6 6" }, gD);
        if (k === "tan") rightMark(gD, F, O, add(F, t), 16);
      }
      var pts = k === "tan" ? [F] : k === "sec" ? lineCirc(Q, t, O, R) : [];
      pts.forEach(function (p) { redDot(gP, p); });
      pB.innerHTML = '<h4>' + T("La recta és…", "La recta es…", "The line is…") + '</h4><span class="badge">' + TN(POS_L[k].n) + "</span><p style=\"margin:6px 0 0\"><b>" + nPts(pts.length) + "</b></p>" +
        '<div class="meas" style="margin-top:6px"><span>' + T("Distància d'O a la recta", "Distancia de O a la recta", "Distance from O to the line") + "</span><b style=\"color:#9333ea\">" + cm1(d / U) + "</b><span>" + T("Radi", "Radio", "Radius") + "</span><b>" + cm1(R / U) + "</b></div>";
    }
    update(); onLang(update);
  };

  W["pos-circ"] = function (w) {
    var lay = layout(w), B = board(lay.wrap, 16, 10), svg = B.svg;
    var C = [P(5 * U, 5 * U), P(11 * U, 5 * U)], R = [3 * U, 2 * U], A = [-PI / 4, -PI / 4];
    var COL = ["var(--c)", "#2563eb"], FILL = ["var(--c-soft)", "rgba(37,99,235,.1)"];
    var gC = sv("g", {}, svg), gP = sv("g", {}, svg), gH = sv("g", {}, svg);
    var cs = [0, 1].map(function (i) { return sv("circle", { style: "fill:" + FILL[i] + ";fill-opacity:.6;stroke:" + COL[i] + ";stroke-width:5" }, gC); });
    var labs = [0, 1].map(function (i) { return sv("text", { "text-anchor": "middle", class: "lab" }, gC, ""); });
    var hc = [0, 1].map(function (i) { return handle(gH, i ? "#2563eb" : "#ca8a04"); });
    var hr = [0, 1].map(function (i) { var g = handle(gH, i ? "#93c5fd" : "#fde047"); return g; });
    var pB = h("div", { class: "panel" }, lay.side);
    function fit(i) { C[i] = P(clamp(C[i].x, .5 * U, B.W - .5 * U), clamp(C[i].y, .5 * U, B.H - .5 * U)); }
    var magnet = false;  // 🧲 imant: quan està encés, les circumferències s'enganxen en ser tangents o concèntriques
    function snapC(i) {
      if (!magnet) return;
      var j = 1 - i, v = sub(C[i], C[j]), D = len(v), u = D > 1e-6 ? unit(v) : P(1, 0), tol = .3 * U;
      [R[0] + R[1], Math.abs(R[0] - R[1])].forEach(function (tg) { if (tg > 1 && Math.abs(D - tg) < tol) { C[i] = add(C[j], mul(u, tg)); D = tg; } });
      if (D < tol) C[i] = P(C[j].x, C[j].y);
    }
    [0, 1].forEach(function (i) {
      var off;
      draggable(svg, hc[i], {
        start: function (p) { off = sub(C[i], p); },
        move: function (p) { C[i] = add(p, off); fit(i); snapC(i); update(); }
      });
      draggable(svg, hr[i], { move: function (p) {
        var v = sub(p, C[i]);
        R[i] = clamp(Math.round(len(v) / U * 2) / 2, 1, 4.5) * U; A[i] = Math.atan2(v.y, v.x);
        snapC(1); update();
      } });
    });
    var tools = h("div", { class: "tools" }, w);
    var PRE = { ext: [3, 2, 7], tanE: [3, 2, 5], sec: [3, 2, 3.5], tanI: [3.5, 1.5, 2], int: [3.5, 1.5, .8], conc: [3.5, 1.5, 0] };
    Object.keys(PRE).forEach(function (k) {
      btn(tools, L3(POS_C[k].n[0], POS_C[k].n[1], POS_C[k].n[2]), "small ghost", function () {
        var p = PRE[k]; R = [p[0] * U, p[1] * U]; var cx = 8 - p[2] / 2;
        C = [P(cx * U, 5 * U), P((cx + p[2]) * U, 5 * U)]; update();
      });
    });
    var bM = btn(tools, "🧲 " + L3("Imant", "Imán", "Snap"), "small ghost", function () { magnet = !magnet; bM.classList.toggle("on", magnet); snapC(1); update(); });
    function update() {
      [0, 1].forEach(function (i) {
        cs[i].setAttribute("cx", C[i].x); cs[i].setAttribute("cy", C[i].y); cs[i].setAttribute("r", R[i]);
        hc[i].place(C[i]); hr[i].place(add(C[i], mul(dirv(A[i]), R[i])));
        labs[i].textContent = "r = " + cm1(R[i] / U);
        var lp = add(C[i], P(0, R[i] + 24));
        if (lp.y > B.H - 6) lp = sub(C[i], P(0, R[i] + 12));
        labs[i].setAttribute("x", lp.x); labs[i].setAttribute("y", lp.y);
        labs[i].style.fill = i ? "#2563eb" : "#a16207";
      });
      var D = dist(C[0], C[1]), k = classCirc(D, R[0], R[1]);
      clear(gP);
      var pts = k === "same" ? [] : circPts(C[0], R[0], C[1], R[1], k);
      pts.forEach(function (p) { redDot(gP, p); });
      pB.innerHTML = '<h4>' + T("Les circumferències són…", "Las circunferencias son…", "The circles are…") + "</h4>" +
        (k === "same" ? "<p>😮 " + T("Són la mateixa circumferència! Fes-ne una més gran.", "¡Son la misma circunferencia! Haz una más grande.", "They're the same circle! Make one of them bigger.") + "</p>"
          : '<span class="badge">' + TN(POS_C[k].n) + '</span><p style="margin:6px 0 0"><b>' + nPts(pts.length) + "</b></p>") +
        '<div class="meas" style="margin-top:6px"><span>' + T("Distància entre els centres", "Distancia entre los centros", "Distance between the centres") + "</span><b>" + cm1(D / U) + "</b></div>";
    }
    update(); onLang(update);
  };

  /* ---------- 7b. joc: quina posició és? ---------- */
  W["pos-game"] = function (w) {
    var lay = layout(w), B = board(lay.wrap, 12, 8), svg = B.svg, g = sv("g", {}, svg), gP = sv("g", {}, svg);
    var q = h("div", { class: "game-q" }, lay.side), o = h("div", { class: "opts" }, lay.side), fb = h("div", { class: "feedback" }, lay.side), sc = h("div", { class: "stars" }, lay.side);
    var tools = h("div", { class: "tools" }, w);
    btn(tools, "▶ " + L3("Un altre", "Otro", "Another one"), "", next);
    var bHint = btn(tools, "💡 " + L3("Pista: marca els punts en comú", "Pista: marca los puntos en común", "Hint: show the points in common"), "ghost", function () { showPts(); });
    var cur, ok = 0, tot = 0, done = false, prev = "";
    function gen() {
      var M = P(6 * U, 4 * U);
      if (Math.random() < .4) {
        var k; do { k = pick(Object.keys(POS_L)); } while (k === prev); prev = k;
        var R = rnd(2, 2.6) * U, d = k === "tan" ? R : k === "ext" ? R + rnd(.5, .8) * U : R * rnd(0, .65);
        var a = rnd(-PI, PI), n = dirv(a), t = P(-n.y, n.x), Q = add(M, mul(n, d));
        return { type: "line", k: k, O: M, R: R, Q: Q, t: t, pts: k === "tan" ? [Q] : k === "sec" ? lineCirc(Q, t, M, R) : [] };
      }
      var kk; do { kk = pick(Object.keys(POS_C)); } while (kk === prev); prev = kk;
      var r1, r2, D;
      if (kk === "ext" || kk === "tanE" || kk === "sec") {
        r1 = rnd(1.5, 2.2) * U; r2 = rnd(1, 1.7) * U;
        D = kk === "ext" ? r1 + r2 + rnd(.6, 1.2) * U : kk === "tanE" ? r1 + r2 : rnd(Math.abs(r1 - r2) + .7 * U, r1 + r2 - .7 * U);
      } else {
        r1 = rnd(2.6, 3.1) * U; r2 = rnd(1, 1.6) * U;
        D = kk === "tanI" ? r1 - r2 : kk === "int" ? rnd(.4, r1 - r2 - .5 * U) : 0;
      }
      var b = rnd(-.45, .45) + (Math.random() < .5 ? PI : 0), u = dirv(b);
      var c1 = kk === "ext" || kk === "tanE" || kk === "sec" ? sub(M, mul(u, D / 2)) : sub(M, mul(u, D * .3)), c2 = add(c1, mul(u, D));
      return { type: "circ", k: kk, c1: c1, r1: r1, c2: c2, r2: r2, pts: circPts(c1, r1, c2, r2, kk) };
    }
    function showPts() {
      clear(gP);
      cur.pts.forEach(function (p) { redDot(gP, p); });
      if (!cur.pts.length) sv("text", { x: B.W / 2, y: B.H - 14, "text-anchor": "middle", class: "lab" }, gP, T("Cap punt en comú!", "¡Ningún punto en común!", "No points in common!"));
    }
    function draw() {
      clear(g); clear(gP);
      if (cur.type === "line") {
        sv("circle", { cx: cur.O.x, cy: cur.O.y, r: cur.R, style: "fill:var(--c-soft);stroke:var(--c);stroke-width:5" }, g);
        var a = sub(cur.Q, mul(cur.t, 30 * U)), b = add(cur.Q, mul(cur.t, 30 * U));
        sv("line", { x1: a.x, y1: a.y, x2: b.x, y2: b.y, style: "stroke:var(--ink);stroke-width:5;stroke-linecap:round" }, g);
      } else {
        sv("circle", { cx: cur.c1.x, cy: cur.c1.y, r: cur.r1, style: "fill:var(--c-soft);fill-opacity:.6;stroke:var(--c);stroke-width:5" }, g);
        sv("circle", { cx: cur.c2.x, cy: cur.c2.y, r: cur.r2, style: "fill:rgba(37,99,235,.1);stroke:#2563eb;stroke-width:5" }, g);
        if (cur.k === "conc" || cur.k === "int") sv("circle", { cx: cur.c1.x, cy: cur.c1.y, r: 5, style: "fill:var(--c)" }, g);
        if (cur.k === "conc" || cur.k === "int") sv("circle", { cx: cur.c2.x, cy: cur.c2.y, r: 4, style: "fill:#2563eb" }, g);
      }
    }
    function next() {
      cur = gen(); done = false; fb.textContent = ""; fb.className = "feedback";
      var N = cur.type === "line" ? POS_L : POS_C;
      q.innerHTML = cur.type === "line" ? L3("La recta i la circumferència són…", "La recta y la circunferencia son…", "The line and the circle are…") : L3("Les dues circumferències són…", "Las dos circunferencias son…", "The two circles are…");
      clear(o);
      Object.keys(N).forEach(function (x) {
        var b = h("button", { type: "button", class: "opt" }, o, L3(N[x].n[0], N[x].n[1], N[x].n[2]));
        b.dataset.k = x;
        b.addEventListener("click", function () {
          if (done) return;
          done = true; tot++;
          var good = x === cur.k;
          o.querySelectorAll(".opt").forEach(function (y) { if (y.dataset.k === cur.k) y.classList.add("good"); else if (y === b) y.classList.add("badx"); });
          if (good) { ok++; party(); }
          showPts();
          fb.className = "feedback " + (good ? "ok" : "ko");
          fb.innerHTML = good ? "🎉 " + L3("Molt bé!", "¡Muy bien!", "Well done!") : "🤔 " + L3("Gairebé! Compta els punts rojos.", "¡Casi! Cuenta los puntos rojos.", "Nearly! Count the red dots.");
          sc.textContent = "⭐ " + ok + " / " + tot;
        });
      });
      draw();
    }
    next(); onLang(function () { if (gP.firstChild) showPts(); });
  };

  /* =====================================================
     Idioma, tema i muntatge
     ===================================================== */
  var ICON = {
    moon: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>',
    sun: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>'
  };
  var TITLES = { va: "Les figures geomètriques · 5é de Primària · FentMates", es: "Las figuras geométricas · 5º de Primaria · FentMates", en: "Geometric shapes · 5th Primary · FentMates" };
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
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init); else init();
})();
