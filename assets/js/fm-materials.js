/* ==========================================================
   Tema comú de les pàgines de materials (apunts, calculadora,
   exercicis PAU, exàmens…).
   - Detecta el bloc de la unitat a partir del nom del fitxer.
   - Posa el color del bloc al banner dels apunts i als números
     i títols de les seccions (vegeu fm-materials.css).
   - Totes (apunts, exàmens, calculadora, PAU): barra de dalt i
     banner blaus amb el logo [∫·Σ]ᵀ (assets/img/logo/) i detalls
     del color del curs.
   Les pàgines l'enllacen amb _eines/tema/aplica.py.
   ========================================================== */
(function () {
  "use strict";
  var BLOCKS = {
    ari: { c: "#e6b84a", c2: "#c99a2e" },
    alg: { c: "#4e81bd", c2: "#3d6aa0" },
    algg: { c: "#3a669f", c2: "#2a4f80" },
    plg: { c: "#e07f30", c2: "#b9601a" },
    pl:  { c: "#f79645", c2: "#dc7a29" },
    geo: { c: "#f79645", c2: "#dc7a29" },
    an:  { c: "#7fa040", c2: "#6a8a33" },
    pr:  { c: "#8064a1", c2: "#684e88" },
    all: { c: "#e3a21a", c2: "#c98a0c" }
  };
  // color de cada curs, igual que LEVELS a materials.js
  var COURSES = {
    "1eso": "#e6b84a", "2eso": "#3b82f6", "3eso": "#ff7a50", "4eso-a": "#a78bfa", "4eso-b": "#6d28d9",
    "1batx-mi": "#9b1c1c", "1batx-ccss": "#ef6b6b", "2batx-mii": "#1e6b47", "2batx-ccss": "#2bb3a3"
  };
  var LOGO_DIR = ((document.currentScript && document.currentScript.src) || "").replace(/js\/fm-materials\.js.*$/, "img/logo/");

  // bloc de cada pàgina segons la carpeta i el nom del fitxer
  function blockOf(path) {
    var m = path.match(/materials\/([^/]+)\/([^/?#]+)/);
    if (!m) return "all";
    var course = m[1], file = m[2];
    if (/resum-teoric/.test(file)) return "all";
    if (/^global-algebra/.test(file)) return "algg";
    if (/^global-pl/.test(file)) return "plg";
    var n = (file.match(/(?:^t|-u)(\d+)/) || [])[1];
    n = n ? +n : 0;
    if (course === "1eso") return n === 6 ? "alg" : n === 7 || n === 8 ? "geo" : n === 9 ? "an" : n === 10 ? "pr" : "ari";
    if (course === "2eso") return n <= 2 ? "ari" : "all";
    if (course === "3eso") return n === 12 ? "pr" : n >= 9 && n <= 11 ? "geo" : n === 7 || n === 8 ? "an" : n >= 4 ? "alg" : "ari";
    if (course === "2batx-ccss") return n === 3 ? "pl" : n >= 4 && n <= 8 ? "an" : n >= 9 ? "pr" : "alg";
    if (course === "2batx-mii" && (n === 3 || n === 4)) return "geo";
    if (course === "2batx-mii" && n >= 5 && n <= 9) return "an";
    if (course === "2batx-mii" && n >= 10) return "pr";
    if (/^2batx/.test(course)) return "alg";
    if (course === "4eso-a") return n <= 2 ? "ari" : n >= 3 && n <= 5 ? "alg" : n === 6 || n === 7 ? "an" : n === 8 ? "geo" : n >= 9 ? "pr" : "all";
    if (course === "4eso-b") return n === 1 ? "ari" : n >= 2 && n <= 4 ? "alg" : n === 5 || n === 6 ? "geo" : n === 7 || n === 8 ? "an" : n === 9 ? "pr" : "all";
    if (course === "1batx-ccss") return n === 1 ? "ari" : n === 2 || n === 3 ? "alg" : n >= 4 && n <= 7 ? "an" : n >= 8 && n <= 10 ? "pr" : "all";
    if (course === "1batx-mi") return n === 1 ? "ari" : n === 2 || n === 3 ? "alg" : n === 4 || n === 5 ? "geo" : n >= 6 && n <= 9 ? "an" : n === 10 ? "pr" : "all";
    return "all";
  }

  var key = blockOf(location.pathname);
  var b = BLOCKS[key] || BLOCKS.all;
  var root = document.documentElement;
  root.setAttribute("data-fm-block", key);
  root.style.setProperty("--fm-c", b.c);
  root.style.setProperty("--fm-c2", b.c2);
  // les pàgines de calculadora i PAU usen --c com a color principal
  if (/\/(casio|pau)-/.test(location.pathname)) root.style.setProperty("--c", b.c);
  if (/resum-teoric/.test(location.pathname)) root.setAttribute("data-fm-resum", "");
  var kind = (location.pathname.match(/\/(casio|pau)-/) || [])[1] || "notes";
  root.setAttribute("data-fm-kind", kind);
  var course = (location.pathname.match(/materials\/([^/]+)\//) || [])[1];
  root.style.setProperty("--fm-curs", COURSES[course] || "#e9a919");

  function brand() {
    document.querySelectorAll("a.brand").forEach(function (a) {
      if (a.dataset.fm) return;
      a.dataset.fm = "1";
      a.innerHTML = '<img class="fm-logo-h" src="' + LOGO_DIR + 'horitzontal-fosc.svg" alt="FentMates" width="149" height="30">';
    });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", brand);
  else brand();
})();

/* Enllaç a un exercici concret de les pàgines PAU (p. ex. des del simulacre del Centre PAU):
   pau-u9-probabilitat.html#ex12 baixa fins a l'exercici 12 i obri la seua solució. */
(function () {
  "use strict";
  var m = /^#ex(\d+)$/.exec(location.hash);
  if (!m || typeof EXERCICIS === "undefined") return;
  function go() {
    var a = document.getElementById("ex" + m[1]);
    if (!a) return;
    var d = a.querySelector("details.sol");
    if (d) d.open = true;
    a.scrollIntoView({ block: "start" });
  }
  // després que KaTeX haja dibuixat les fórmules (canvia l'alçada de la llista)
  window.addEventListener("load", function () { go(); setTimeout(go, 400); });
})();

/* Mode projector (Laboratori): pagina.html?projecta=w-id mostra només aquesta eina interactiva,
   gran i a pantalla completa. Si la pàgina és dins del Laboratori (en un marc), el botó de tancar el
   posa el Laboratori; si s'obri sola, en posa un ací. */
(function () {
  "use strict";
  var id = new URLSearchParams(location.search).get("projecta");
  if (!id || !/^[\w-]+$/.test(id)) return;
  function go() {
    var w = document.getElementById(id);
    if (!w) return;
    for (var p = w.parentElement; p; p = p.parentElement) if (p.tagName === "DETAILS") p.open = true;
    var big = window.innerWidth > 1100 ? 1.3 : 1;
    var bg = getComputedStyle(document.body).backgroundColor;
    var css = document.createElement("style");
    css.textContent =
      "html,body{overflow:hidden!important}body *{visibility:hidden!important}" +
      "#" + id + ",#" + id + " *,.fm-proj-x,.fm-proj-x *{visibility:visible!important}" +
      "#" + id + "{position:fixed!important;inset:14px!important;z-index:2147483000!important;overflow:auto!important;margin:0!important;" +
      "max-width:none!important;zoom:" + big + ";background:" + (bg && bg !== "rgba(0, 0, 0, 0)" ? bg : "#fff") + "!important}" +
      ".fm-proj-x{position:fixed;right:22px;top:20px;z-index:2147483001;border:0;border-radius:999px;padding:8px 14px;" +
      "font:700 14px Inter,system-ui,sans-serif;background:#1b2748;color:#fff;cursor:pointer}";
    document.head.appendChild(css);
    if (window.top === window) {
      var x = document.createElement("button");
      x.type = "button"; x.className = "fm-proj-x"; x.textContent = "✕";
      x.setAttribute("aria-label", "Tanca");
      x.addEventListener("click", function () { location.href = location.pathname + "#" + id; });
      document.body.appendChild(x);
    }
  }
  if (document.readyState === "complete") go(); else window.addEventListener("load", go);
})();
