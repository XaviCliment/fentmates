/* ==========================================================
   Lògica comuna: idioma, tema, menú, nivells, PAU i reptes.
   Normalment no cal tocar res d'ací.
   ========================================================== */
(function () {
  "use strict";

  var LANGS = ["va", "es", "en"];
  var HTML_LANG = { va: "ca", es: "es", en: "en" };
  var DATE_LOCALE = { va: "ca-ES", es: "es-ES", en: "en-GB" };
  var SITE = window.SITE || {};
  var LEVELS = window.LEVELS || {};

  var ICONS = {
    notes: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M8 13h8M8 17h5"/></svg>',
    exercises: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 20h9"/><path d="M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4z"/></svg>',
    video: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="5" width="15" height="14" rx="2"/><path d="m17 10 5-3v10l-5-3z"/></svg>',
    resource: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><path d="m16.2 7.8-2.1 6.3-6.3 2.1 2.1-6.3z"/></svg>',
    calc: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="5" y="2" width="14" height="20" rx="2"/><rect x="8" y="5" width="8" height="4" rx="1"/><path d="M8 13h.01M12 13h.01M16 13h.01M8 17h.01M12 17h.01M16 17h.01"/></svg>',
    exam: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 11l3 3 8-8"/><path d="M20 12v7a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11"/></svg>',
    download: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3v12"/><path d="m7 10 5 5 5-5"/><path d="M5 21h14"/></svg>',
    chev: '<svg class="chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="m6 9 6 6 6-6"/></svg>',
    menu: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg>',
    moon: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>',
    sun: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>',
    mail: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 6-10 7L2 6"/></svg>',
    linkedin: '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M20.45 20.45h-3.56v-5.57c0-1.33-.02-3.04-1.85-3.04-1.85 0-2.14 1.45-2.14 2.94v5.67H9.35V9h3.41v1.56h.05c.48-.9 1.64-1.85 3.37-1.85 3.6 0 4.27 2.37 4.27 5.46zM5.34 7.43a2.06 2.06 0 1 1 0-4.13 2.06 2.06 0 0 1 0 4.13zM7.12 20.45H3.56V9h3.56zM22.22 0H1.77C.79 0 0 .77 0 1.73v20.54C0 23.23.79 24 1.77 24h20.45c.98 0 1.78-.77 1.78-1.73V1.73C24 .77 23.2 0 22.22 0z"/></svg>',
    x: '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M18.9 2H22l-6.8 7.8L23 22h-6.3l-4.9-6.4L6.2 22H3l7.3-8.4L1 2h6.4l4.4 5.9zm-1.1 18h1.7L6.3 3.9H4.5z"/></svg>'
  };

  /* ---------- utilitats ---------- */
  function store(key, val) {
    try {
      if (val === undefined) return localStorage.getItem(key);
      localStorage.setItem(key, val);
    } catch (e) { return null; }
  }

  var params = new URLSearchParams(location.search);
  var lang = params.get("lang");
  if (LANGS.indexOf(lang) < 0) lang = store("lang");
  if (LANGS.indexOf(lang) < 0) lang = "va";

  function t(key) {
    var all = window.I18N || {}, d = all[lang] || {}, va = all.va || {};
    return d[key] != null ? d[key] : (va[key] || key);
  }
  function tx(v) {
    if (v == null) return "";
    return typeof v === "string" ? v : (v[lang] || v.va || "");
  }
  function esc(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }
  function parseDay(s) { var p = String(s).split("-"); return new Date(+p[0], +p[1] - 1, +p[2]); }
  function today() { var d = new Date(); return new Date(d.getFullYear(), d.getMonth(), d.getDate()); }
  function fmtDate(s) {
    return parseDay(s).toLocaleDateString(DATE_LOCALE[lang], { day: "numeric", month: "long", year: "numeric" });
  }
  function el(id) { return document.getElementById(id); }
  // materials visibles (els que porten hidden: true no es mostren)
  function visible(items) { return (items || []).filter(function (i) { return !i.hidden; }); }
  function levelKeys(stage) {
    return Object.keys(LEVELS).filter(function (k) { return !stage || (LEVELS[k].stage || "eso") === stage; });
  }

  /* Fórmules LaTeX amb KaTeX */
  function typeset(root) {
    if (!window.renderMathInElement || !root) return;
    window.renderMathInElement(root, {
      delimiters: [
        { left: "$$", right: "$$", display: true },
        { left: "$", right: "$", display: false },
        { left: "\\(", right: "\\)", display: false },
        { left: "\\[", right: "\\]", display: true }
      ],
      throwOnError: false
    });
  }

  /* ---------- tema ---------- */
  function currentTheme() {
    var th = document.documentElement.getAttribute("data-theme");
    if (th) return th;
    return window.matchMedia && matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
  }
  var savedTheme = store("theme");
  if (savedTheme) document.documentElement.setAttribute("data-theme", savedTheme);

  /* ---------- capçalera i peu ---------- */
  var page = document.body.getAttribute("data-page") || "home";
  var levelKey = document.body.getAttribute("data-level");

  function navLink(href, label, current) {
    return '<li><a href="' + href + '"' + (current ? ' aria-current="page"' : "") + ">" + esc(label) + "</a></li>";
  }

  function renderHeader() {
    var h = el("site-header");
    if (!h) return;
    var links = navLink("index.html", t("nav.home"), page === "home");
    var sub = ["prim", "eso", "batx"].map(function (st) {
      var ks = levelKeys(st);
      if (!ks.length) return "";
      return '<li class="sub-group"><span class="sub-head">' + esc(t("stage." + st)) + "</span><ul>" +
        ks.map(function (k) { return navLink(k + ".html", tx(LEVELS[k].name), k === levelKey).replace("<a ", '<a style="--c:' + LEVELS[k].color + '" '); }).join("") + "</ul></li>";
    }).join("");
    links += '<li class="has-sub' + (levelKey ? " current" : "") + '"><button type="button" class="sub-toggle" aria-expanded="false">' +
      esc(t("nav.courses")) + ICONS.chev + '</button><ul class="sub-menu">' + sub + "</ul></li>";
    links += navLink("novetats.html", t("nav.news"), page === "novetats");
    links += navLink("pau.html", t("nav.pau"), page === "pau");
    // Laboratori amagat (2026-12-13): la pàgina laboratori.html existeix però no és al menú.
    // Per a tornar-lo a mostrar: links += navLink("laboratori.html", t("nav.lab"), page === "lab");
    links += navLink("reptes.html", t("nav.challenges"), page === "reptes");

    var langs = LANGS.map(function (l) {
      return '<button type="button" data-lang="' + l + '" aria-pressed="' + (l === lang) + '">' + l.toUpperCase() + "</button>";
    }).join("");
    h.innerHTML =
      '<div class="container">' +
        '<a class="brand" href="index.html"><img class="brand-img" src="assets/img/logo/horitzontal-fosc.svg" alt="FentMates" width="150" height="30"></a>' +
        '<button class="icon-btn menu-toggle" type="button" aria-controls="main-nav" aria-expanded="false" aria-label="' + esc(t("nav.menu")) + '">' + ICONS.menu + "</button>" +
        '<nav class="main-nav" id="main-nav" aria-label="Principal"><ul>' + links + "</ul></nav>" +
        '<div class="header-tools">' +
          '<div class="lang-switch" role="group" aria-label="Idioma / Language">' + langs + "</div>" +
          '<button class="icon-btn theme-toggle" type="button" aria-label="' + esc(t("nav.theme")) + '">' + (currentTheme() === "dark" ? ICONS.sun : ICONS.moon) + "</button>" +

        "</div>" +
      "</div>";


    h.querySelectorAll("[data-lang]").forEach(function (b) {
      b.addEventListener("click", function () { setLang(b.getAttribute("data-lang")); });
    });
    h.querySelector(".theme-toggle").addEventListener("click", function () {
      var next = currentTheme() === "dark" ? "light" : "dark";
      document.documentElement.setAttribute("data-theme", next);
      store("theme", next);
      this.innerHTML = next === "dark" ? ICONS.sun : ICONS.moon;
    });
    var nav = h.querySelector(".main-nav");
    var mt = h.querySelector(".menu-toggle");
    mt.addEventListener("click", function () {
      var open = nav.classList.toggle("open");
      mt.setAttribute("aria-expanded", open);
    });
    nav.addEventListener("click", function (e) {
      if (e.target.tagName === "A") { nav.classList.remove("open"); mt.setAttribute("aria-expanded", "false"); }
    });
    var hs = h.querySelector(".has-sub"), st = h.querySelector(".sub-toggle");
    st.addEventListener("click", function (e) {
      e.stopPropagation();
      var open = hs.classList.toggle("open");
      st.setAttribute("aria-expanded", open);
    });
    document.addEventListener("click", function (e) {
      if (!hs.contains(e.target)) { hs.classList.remove("open"); st.setAttribute("aria-expanded", "false"); }
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape") { hs.classList.remove("open"); st.setAttribute("aria-expanded", "false"); }
    });
  }

  function contactLinks(cls, menuUp) {
    var links = [];
    if (SITE.x) links.push(["https://x.com/" + SITE.x, "x", "X"]);
    if (SITE.linkedin) links.push([SITE.linkedin, "linkedin", "LinkedIn"]);
    var out = "";
    // Correu: menú amb Gmail, aplicació de correu o copiar l'adreça
    // (el mailto sol no funciona si l'ordinador no té cap aplicació de correu configurada)
    if (SITE.email) {
      var gmail = "https://mail.google.com/mail/?view=cm&fs=1&to=" + encodeURIComponent(SITE.email);
      out += '<span class="mail-wrap"><button type="button" class="' + cls + ' mail-btn" aria-haspopup="true" aria-expanded="false" aria-label="' + esc(t("contact.mail")) + '" title="' + esc(t("contact.mail")) + '">' + ICONS.mail + "</button>" +
        '<span class="mail-menu' + (menuUp ? " up" : "") + '" role="menu">' +
          '<a role="menuitem" href="' + esc(gmail) + '" target="_blank" rel="noopener">' + esc(t("contact.gmail")) + "</a>" +
          '<a role="menuitem" href="mailto:' + esc(SITE.email) + '">' + esc(t("contact.app")) + "</a>" +
          '<button role="menuitem" type="button" class="mail-copy">' + esc(t("contact.copy")) + "</button>" +
        "</span></span>";
    }
    return out + links.map(function (l) {
      return '<a class="' + cls + '" href="' + esc(l[0]) + '" aria-label="' + esc(l[2]) + '" title="' + esc(l[2]) + '" target="_blank" rel="noopener">' + ICONS[l[1]] + "</a>";
    }).join("");
  }

  function closeMailMenus(except) {
    document.querySelectorAll(".mail-wrap.open").forEach(function (w) {
      if (w === except) return;
      w.classList.remove("open");
      w.querySelector(".mail-btn").setAttribute("aria-expanded", "false");
    });
  }

  function setupMailMenu() {
    document.addEventListener("click", function (e) {
      var btn = e.target.closest && e.target.closest(".mail-btn");
      if (btn) {
        var w = btn.parentNode;
        closeMailMenus(w);
        var open = w.classList.toggle("open");
        btn.setAttribute("aria-expanded", open);
        return;
      }
      var copy = e.target.closest && e.target.closest(".mail-copy");
      if (copy) {
        var done = function () { copy.textContent = t("contact.copied"); setTimeout(function () { copy.textContent = t("contact.copy"); }, 2000); };
        if (navigator.clipboard) navigator.clipboard.writeText(SITE.email).then(done, function () { prompt("", SITE.email); });
        else prompt("", SITE.email);
        return;
      }
      if (!(e.target.closest && e.target.closest(".mail-menu"))) closeMailMenus();
      else setTimeout(closeMailMenus, 100);
    });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape") closeMailMenus(); });
  }

  /* Comptador de visites (hits.sh): compta cada pàgina vista del web publicat.
     Estadístiques: https://hits.sh/fentmates.org/  ·  En local no compta. */
  function visitCounter() {
    var h = location.hostname;
    if (!h || h === "localhost" || h === "127.0.0.1" || /\.local$/.test(h)) {
      return '<span class="visits" title="El comptador només funciona al web publicat">' + esc(t("footer.visits")) + ': —</span>';
    }
    return '<span class="visits"><img src="https://hits.sh/fentmates.org.svg?style=flat-square&amp;label=' +
      encodeURIComponent(t("footer.visits")) + '&amp;color=5d6685&amp;labelColor=8a93ad" alt="' + esc(t("footer.visits")) +
      '" width="80" height="20" loading="lazy" referrerpolicy="no-referrer"></span>';
  }

  function renderFooter() {
    var f = el("site-footer");
    if (!f) return;
    f.innerHTML =
      '<div class="container">' +
        "<span>© " + new Date().getFullYear() + " · FentMates · " + esc(t("footer.made")) + "</span>" +
        visitCounter() +
        '<span class="footer-links">' + contactLinks("social-btn small", true) + '<a href="#top">' + esc(t("footer.top")) + "</a></span>" +
      "</div>";
  }

  function renderContact() {
    var c = el("contact-buttons");
    if (c) c.innerHTML = contactLinks("social-btn");
  }

  /* ---------- textos estàtics ---------- */
  function applyI18n() {
    document.documentElement.lang = HTML_LANG[lang];
    document.querySelectorAll("[data-i18n]").forEach(function (n) { n.textContent = t(n.getAttribute("data-i18n")); });
    document.querySelectorAll("[data-i18n-html]").forEach(function (n) { n.innerHTML = t(n.getAttribute("data-i18n-html")); });
    document.querySelectorAll("[data-i18n-attr]").forEach(function (n) {
      n.getAttribute("data-i18n-attr").split(";").forEach(function (pair) {
        var p = pair.split(":");
        n.setAttribute(p[0].trim(), t(p[1].trim()));
      });
    });
    var lvl = levelKey && LEVELS[levelKey];
    var titleKey = document.body.getAttribute("data-title-key");
    document.title = lvl ? tx(lvl.name) + " · FentMates" : titleKey ? t(titleKey) + " · FentMates" : "FentMates";
  }

  function setLang(l) {
    if (LANGS.indexOf(l) < 0) return;
    lang = l;
    store("lang", l);
    var u = new URL(location.href);
    u.searchParams.delete("lang");
    history.replaceState(null, "", u);
    renderAll();
  }

  /* ---------- inici: targetes de nivell ---------- */
  function levelCard(k) {
    var L = LEVELS[k];
    var n = 0;
    L.units.forEach(function (u) { n += visible(u.items).length; });
    var soon = !L.units.length;
    var nu = L.units.filter(function (u) { return !u.num || /^\d+$/.test(u.num); }).length;
    var tag = soon
      ? '<span class="tag">' + esc(t("level.comingsoon")) + "</span>"
      : '<span class="tag">' + nu + " " + esc(t(nu === 1 ? "level.unit1" : "level.units")) + " · " + n + " " + esc(t(n === 1 ? "level.item1" : "level.items")) + "</span>";
    return '<a class="level-card' + (soon ? " soon" : "") + '" href="' + k + '.html" style="--c:' + L.color + '">' +
      '<span class="symbol" aria-hidden="true">' + esc(L.symbol || "") + "</span>" +
      '<span class="tags">' + tag + "</span>" +
      "<h3>" + esc(tx(L.name)) + "</h3>" +
      "<p>" + esc(tx(L.desc)) + "</p>" +
      '<span class="go">' + esc(t("levels.go")) + "</span></a>";
  }

  function renderLevelCards() {
    var box = el("level-cards");
    if (!box) return;
    box.innerHTML = ["prim", "eso", "batx"].map(function (st) {
      var ks = levelKeys(st);
      if (!ks.length) return "";
      return '<div class="level-group"><h3 class="group-title">' + esc(t("stage." + st)) + '</h3><div class="levels">' +
        ks.map(levelCard).join("") + "</div></div>";
    }).join("");
  }

  /* ---------- pàgina de nivell ---------- */
  var state = { q: "", type: "all" };
  var KINDS = ["notes", "exercises", "video", "resource", "exam", "calc"];

  function renderLevelPage() {
    var L = levelKey && LEVELS[levelKey];
    if (!L) return;
    var unitIdx = L.cards ? currentUnit(L) : -1;
    setUnitHero(L, unitIdx);
    document.documentElement.style.setProperty("--c", L.color);
    document.querySelectorAll("[data-level-name]").forEach(function (n) { n.textContent = tx(L.name); });
    var d = el("level-desc"); if (d) d.textContent = tx(L.desc);

    var soon = !L.units.length;
    var tb = document.querySelector(".toolbar");
    if (tb) tb.hidden = soon || unitIdx >= 0;

    var cta = el("level-cta");
    if (cta) cta.innerHTML = L.pau && unitIdx < 0 ? '<a class="pau-cta" href="pau.html">🎯 ' + esc(t("level.pau.cta")) + "</a>" : "";

    var f = el("filters");
    if (f) {
      var present = KINDS.filter(function (k) {
        return L.units.some(function (u) { return visible(u.items).some(function (i) { return i.type === k; }); });
      });
      f.innerHTML = ["all"].concat(present).map(function (k) {
        return '<button type="button" class="filter" data-type="' + k + '" aria-pressed="' + (state.type === k) + '">' +
          esc(k === "all" ? t("level.all") : t("kind." + k)) + "</button>";
      }).join("");
      f.querySelectorAll(".filter").forEach(function (b) {
        b.addEventListener("click", function () { state.type = b.getAttribute("data-type"); renderLevelPage(); });
      });
    }
    var s = el("search");
    if (s && !s.dataset.bound) {
      s.dataset.bound = "1";
      s.addEventListener("input", function () { state.q = s.value.trim().toLowerCase(); renderUnits(L); });
    }
    renderUnits(L);
  }

  /* ---------- Cursos amb targetes (cards: true a materials.js) ---------- */
  var BLOCKS = {
    all: { c: "#e3a21a", c2: "#c98a0c" }, ari: { c: "#e6b84a", c2: "#c99a2e" }, alg: { c: "#4e81bd", c2: "#3d6aa0" },
    algg: { c: "#3a669f", c2: "#2a4f80" }, plg: { c: "#e07f30", c2: "#b9601a" },
    pl: { c: "#f79645", c2: "#dc7a29" }, geo: { c: "#f79645", c2: "#dc7a29" },
    an: { c: "#7fa040", c2: "#6a8a33" }, pr: { c: "#8064a1", c2: "#684e88" }
  };
  function ill(group, key) {
    var I = window.ILLUSTRATIONS;
    return (I && I[group] && I[group][key]) || "";
  }
  function blockOf(u) { return BLOCKS[u.block] || BLOCKS.all; }
  function unitNums(L) {
    var n = 0;
    return L.units.map(function (u) { return u.num || String(++n); });
  }
  function currentUnit(L) {
    var m = location.hash.match(/^#u(\d+)$/);
    var i = m ? +m[1] : -1;
    return i >= 0 && i < L.units.length ? i : -1;
  }
  function countLabel(u) {
    var k = visible(u.items).filter(function (it) { return tx(it.url); }).length;
    return k ? k + " " + t(k === 1 ? "level.item1" : "level.items") : t("level.soon");
  }
  function itemIll(it) {
    var title = (tx(it.title) + " " + tx(it.desc)).toLowerCase();
    if (it.ill) return ill("items", it.ill);  // dibuix propi del material (p. ex. «theory»: apunts de teoria en PDF)
    if (it.type === "notes" && /resum|formulari|resumen|summary/.test(title)) return ill("items", "book");
    // el dibuix «PAU» només per als exercicis tipus PAU (no per a les fitxes que en citen alguns)
    if (/solucions|soluciones|solutions/i.test(tx(it.title))) return ill("items", "solutions");
    if (it.type === "exercises") return ill("items", /pau/i.test(tx(it.title)) ? "pau" : "worksheet");
    return ill("items", it.type) || ill("items", "resource");
  }

  // capçalera de color quan s'està dins d'una unitat
  var heroDefault = null;
  function setUnitHero(L, idx) {
    var hero = document.querySelector(".page-hero");
    if (!hero) return;
    if (heroDefault === null) heroDefault = hero.innerHTML;
    if (idx < 0) {
      if (hero.classList.contains("unit-hero")) { hero.classList.remove("unit-hero"); hero.innerHTML = heroDefault; hero.style.removeProperty("--c2"); }
      return;
    }
    var u = L.units[idx], b = blockOf(u), num = unitNums(L)[idx];
    hero.classList.add("unit-hero");
    hero.style.setProperty("--c2", b.c2);
    hero.innerHTML = '<div class="uh-ill" aria-hidden="true">' + ill("units", u.ill) + '</div><div class="container">' +
      '<div class="breadcrumb"><a href="index.html">' + esc(t("nav.home")) + '</a> / <a href="#">' + esc(tx(L.name)) + "</a> / " + esc(tx(u.title)) + "</div>" +
      '<span class="uh-num">' + (num === "★" && u.block === "all" ? esc(t("level.wholecourse")) + " · " : /^\d+$/.test(num) ? esc(t("level.unit") + " " + num) + " · " : "") + esc(t("block." + (u.block || "all"))) + "</span>" +
      "<h1>" + esc(tx(u.title)) + "</h1><p>" + esc(countLabel(u)) + "</p></div>";
  }

  function icardHTML(it, b) {
      var soon = !tx(it.url);
      var inner = '<span class="side"></span><span class="body"><span class="kind">' + esc(t("kind." + it.type)) + "</span>" +
        '<span class="h">' + esc(tx(it.title)) + '</span><span class="d">' + esc(soon ? t("level.soon") : (tx(it.desc) || t("level.open"))) + "</span></span>" +
        '<span class="ill" aria-hidden="true">' + itemIll(it) + "</span>";
      if (soon) return '<div class="icard soon" style="--c:' + b.c + '">' + inner + "</div>";
      var id = ytId(tx(it.url));
      var attrs = id ? ' data-yt="' + id + '"' : ' target="_blank" rel="noopener"';
      return '<a class="icard" href="' + esc(tx(it.url)) + '"' + attrs + ' style="--c:' + b.c + '">' + inner + "</a>";
  }

  function renderCards(L, box) {
    var nums = unitNums(L);
    var idx = currentUnit(L);
    if (idx < 0) {
      var ucard = function (u, i) {
        var b = blockOf(u);
        return '<a class="ucard" href="#u' + i + '" style="--c2:' + b.c2 + '"><span class="ill" aria-hidden="true">' + ill("units", u.ill) + "</span>" +
          '<span class="block">' + esc(t("block." + (u.block || "all"))) + "</span>" +
          '<span class="content"><span class="num">' + esc(nums[i]) + "</span><span class=\"h\">" + esc(tx(u.title)) + '</span><span class="meta">' + esc(countLabel(u)) + "</span></span></a>";
      };
      box.innerHTML = L.byBlock ? byBlockHTML(L, nums, ucard)
        : '<div class="ucards">' + L.units.map(ucard).join("") + "</div>";
      return;
    }
    var u = L.units[idx], b = blockOf(u);
    var items = visible(u.items);
    var body = !items.length ? '<p class="empty">' + esc(t("level.soon")) + "</p>"
      : L.sections ? sectionsHTML(items)
      : '<div class="icards">' + items.map(function (it) { return icardHTML(it, b); }).join("") + "</div>";
    box.innerHTML = body + '<a class="back-units" href="#">← ' + esc(t("level.allunits")) + "</a>";
    typeset(box);
    if (L.sections) equalCards(box);
  }

  // totes les targetes de les columnes amb la mateixa alçada (la de la més alta)
  function equalCards(box) {
    function run() {
      var cards = box.querySelectorAll(".scols .icard");
      if (!cards.length) return;
      cards.forEach(function (c) { c.style.minHeight = ""; });
      var h = 0;
      cards.forEach(function (c) { h = Math.max(h, c.offsetHeight); });
      cards.forEach(function (c) { c.style.minHeight = h + "px"; });
    }
    run();
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(run);
    if (!equalCards.bound) {
      equalCards.bound = true;
      var tm;
      window.addEventListener("resize", function () { clearTimeout(tm); tm = setTimeout(function () { equalCards(box); }, 120); });
    }
  }

  /* Cursos amb byBlock: true -> les unitats s'agrupen per bloc (Àlgebra, Anàlisi…) amb un títol
     per bloc. Les unitats de tot el curs (block: "all", p. ex. el Resum teòric) van a dalt en una
     franja ampla, i les proves globals (block: "algg", "plg") van dins del bloc d'Àlgebra i del de PL. */
  function byBlockHTML(L, nums, ucard) {
    var html = "", groups = [], byKey = {};
    L.units.forEach(function (u, i) {
      var k = u.block || "all";
      if (k === "all") {
        html += '<a class="ubanner" href="#u' + i + '" style="--c2:' + blockOf(u).c2 + '"><span class="ill" aria-hidden="true">' + ill("units", u.ill) + "</span>" +
          '<span class="num">' + esc(nums[i]) + '</span><span class="txt"><span class="h">' + esc(tx(u.title)) + '</span><span class="meta">' +
          esc(t("level.wholecourse")) + " · " + esc(countLabel(u)) + "</span></span></a>";
        return;
      }
      if (k === "algg") k = "alg";
      if (k === "plg") k = "pl";
      if (!byKey[k]) { byKey[k] = { k: k, list: [] }; groups.push(byKey[k]); }
      byKey[k].list.push(i);
    });
    groups.forEach(function (g) {
      var n = g.list.filter(function (i) { return /^\d+$/.test(nums[i]); }).length;
      html += '<h2 class="bhead" style="--c2:' + (BLOCKS[g.k] || BLOCKS.all).c2 + '"><i aria-hidden="true"></i>' + esc(t("block." + g.k)) +
        (n ? " <small>" + n + " " + esc(t(n === 1 ? "level.unit1" : "level.units")) + "</small>" : "") + "</h2>" +
        '<div class="ucards">' + g.list.map(function (i) { return ucard(L.units[i], i); }).join("") + "</div>";
    });
    return html;
  }

  /* Cursos amb sections: true -> dins de la unitat, els materials van en columnes
     per apartat (Apunts, Vídeos, Exercicis, PAU, Calculadora). Els apartats buits no es mostren. */
  var SECTIONS = [
    { k: "notes", c: "#4e81bd", ill: "notes" },
    { k: "video", c: "#d64550", ill: "video" },
    { k: "exercises", c: "#f79645", ill: "worksheet" },
    { k: "pau", c: "#8064a1", ill: "pau" },
    { k: "calc", c: "#2bb3a3", ill: "calc" }
  ];
  function sectionOf(it) {
    if (it.type === "calc") return "calc";
    if (it.type === "video") return "video";
    if (it.type === "exam") return "pau";
    if (it.type === "exercises") return /pau/i.test(tx(it.title)) ? "pau" : "exercises";
    return "notes"; // apunts i recursos
  }
  function sectionsHTML(items) {
    var gs = SECTIONS.map(function (s) {
      return { s: s, items: items.filter(function (it) { return sectionOf(it) === s.k; }) };
    }).filter(function (g) { return g.items.length; });
    return '<div class="scols n' + gs.length + '" style="--n:' + gs.length + '">' + gs.map(function (g) {
      return '<section class="scol" style="--sc:' + g.s.c + '"><h2 class="scol-h"><span class="ico" aria-hidden="true">' + ill("items", g.s.ill) + "</span>" +
        esc(t("sec." + g.s.k)) + ' <span class="n">' + g.items.length + "</span></h2>" +
        '<div class="icards">' + g.items.map(function (it) { return icardHTML(it, { c: g.s.c }); }).join("") + "</div></section>";
    }).join("") + "</div>";
  }

  function ytId(url) {
    var m = String(url || "").match(/(?:youtube\.com\/(?:watch\?v=|embed\/|shorts\/)|youtu\.be\/)([\w-]{11})/);
    return m ? m[1] : null;
  }

  // resultats del cercador o dels filtres en cursos amb targetes: agrupats per unitat
  function renderFiltered(L, box) {
    var nums = unitNums(L), html = "";
    L.units.forEach(function (u, ui) {
      var utitle = tx(u.title);
      var items = visible(u.items).filter(function (it) {
        if (state.type !== "all" && it.type !== state.type) return false;
        if (!state.q) return true;
        return (utitle + " " + tx(it.title) + " " + tx(it.desc)).toLowerCase().indexOf(state.q) >= 0;
      });
      if (!items.length) return;
      var b = blockOf(u);
      html += '<a class="fgroup" href="#u' + ui + '" style="--c:' + b.c2 + '"><span class="fnum">' + esc(nums[ui]) + "</span>" + esc(utitle) + "</a>" +
        '<div class="icards">' + items.map(function (it) { return icardHTML(it, b); }).join("") + "</div>";
    });
    box.innerHTML = html || '<p class="empty">' + esc(t("level.empty")) + "</p>";
    typeset(box);
  }

  function renderUnits(L) {
    var box = el("units");
    if (!box) return;
    if (L.cards && L.units.length && ((!state.q && state.type === "all") || currentUnit(L) >= 0)) { renderCards(L, box); return; }
    if (L.cards && L.units.length) { renderFiltered(L, box); return; }
    var html = "";
    var openIds = {};
    box.querySelectorAll("details[open]").forEach(function (dd) { openIds[dd.dataset.i] = true; });
    var first = !box.dataset.rendered;

    var unitN = 0;
    L.units.forEach(function (u, ui) {
      var utitle = tx(u.title);
      var num = u.num || String(++unitN);
      var items = visible(u.items).filter(function (it) {
        if (state.type !== "all" && it.type !== state.type) return false;
        if (!state.q) return true;
        return (utitle + " " + tx(it.title) + " " + tx(it.desc)).toLowerCase().indexOf(state.q) >= 0;
      });
      if (!items.length) return;
      var open = state.q || state.type !== "all" || openIds[ui];
      html += '<details class="unit" data-i="' + ui + '"' + (open ? " open" : "") + ">" +
        '<summary><span class="num">' + esc(num) + '</span><span class="u-title">' + esc(utitle) + "</span>" +
        '<span class="count">' + items.length + " " + esc(t("level.items")) + "</span>" + ICONS.chev + "</summary><ul>" +
        items.map(function (it) {
          var inner = '<span class="ico">' + (ICONS[it.type] || ICONS.resource) + "</span>" +
            '<span class="meta"><span class="t">' + esc(tx(it.title)) + "</span>" +
            (tx(it.url) ? (it.desc ? '<span class="d">' + esc(tx(it.desc)) + "</span>" : "") : '<span class="d">' + esc(t("level.soon")) + "</span>") +
            '</span><span class="kind">' + esc(t("kind." + it.type)) + "</span>";
          if (!tx(it.url)) return '<li><div class="item soon">' + inner + "</div></li>";
          var id = ytId(tx(it.url));
          var attrs = id ? ' data-yt="' + id + '"' : ' target="_blank" rel="noopener"';
          var link = '<a class="item" href="' + esc(tx(it.url)) + '"' + attrs + ">" + inner + "</a>";
          if (it.download) return '<li class="has-dl">' + link + '<a class="dl" href="' + esc(tx(it.url)) + '" download title="' + esc(t("item.download")) + '" aria-label="' + esc(t("item.download")) + '">' + ICONS.download + "</a></li>";
          return "<li>" + link + "</li>";
        }).join("") + "</ul></details>";
    });
    if (!L.units.length) html = '<div class="coming-soon"><span class="cs-ico" aria-hidden="true">🚧</span><h2>' + esc(t("level.comingsoon")) +
      "</h2><p>" + esc(t("level.comingsoon.text")) + "</p></div>";
    box.innerHTML = html || '<p class="empty">' + esc(t("level.empty")) + "</p>";
    box.dataset.rendered = "1";
    typeset(box);
  }

  /* ---------- Centre PAU: compte enrere i exàmens oficials ---------- */
  var countdownTimer;
  function renderPau() {
    var P = window.PAU;
    if (!P) return;
    var cd = el("countdown");
    if (cd) {
      var target = new Date(P.date);
      var tick = function () {
        var ms = target - new Date();
        if (ms <= 0) { cd.innerHTML = '<p class="cd-done">' + esc(t("pau.done")) + "</p>"; clearInterval(countdownTimer); return; }
        var d = Math.floor(ms / 864e5), h = Math.floor(ms / 36e5) % 24, m = Math.floor(ms / 6e4) % 60, s = Math.floor(ms / 1e3) % 60;
        cd.innerHTML = [[d, "pau.days"], [h, "pau.hours"], [m, "pau.minutes"], [s, "pau.seconds"]].map(function (p) {
          return '<div class="cd-box"><span class="cd-n">' + p[0] + '</span><span class="cd-l">' + esc(t(p[1])) + "</span></div>";
        }).join("");
      };
      clearInterval(countdownTimer);
      tick();
      countdownTimer = setInterval(tick, 1000);
      var dl = el("pau-date");
      if (dl) dl.textContent = target.toLocaleDateString(DATE_LOCALE[lang], { weekday: "long", day: "numeric", month: "long", year: "numeric" }) +
        (P.confirmed ? "" : " · " + t("pau.date.note"));
    }

    var link = function (url, key, icon) {
      return url
        ? '<a class="pill" href="' + esc(url) + '" target="_blank" rel="noopener">' + ICONS[icon] + esc(t(key)) + "</a>"
        : '<span class="pill soon" title="' + esc(t("level.soon")) + '">' + ICONS[icon] + esc(t(key)) + "</span>";
    };
    var renderExams = function (ex, list) {
      if (!ex || !list) return;
      var years = {};
      list.forEach(function (e) { (years[e.year] = years[e.year] || []).push(e); });
      ex.innerHTML = Object.keys(years).sort(function (a, b) { return b - a; }).map(function (y) {
        return '<div class="year-card"><h3>' + y + "</h3>" + years[y].map(function (e) {
          return '<div class="conv"><span class="conv-name">' + esc(t("pau." + e.conv)) + "</span>" +
            '<span class="conv-links">' + link(e.exam, "pau.exam", "notes") + link(e.criteria, "pau.criteria", "exam") + "</span></div>";
        }).join("") + "</div>";
      }).join("");
    };
    renderExams(el("pau-exams"), P.exams);
    renderExams(el("pau-exams-mii"), P.examsMII);
  }

  /* ---------- Centre PAU: exercicis per temes i models d'examen ----------
     Dades: window.PAU_CENTRE (assets/js/pau-centre.js) i, per als enunciats,
     assets/data/pau-enunciats-<va|es>.json (es descarreguen en generar el primer model).
     Les generen _eines/pau/dades-centre.py. */
  var CP_BLOCS = { alg: "#3d6aa0", pl: "#dc7a29", geo: "#dc7a29", an: "#6a8a33", pr: "#684e88" };
  // Estructura de la PAU (juny 2026). Cada apartat: blocs d'on ix cada opció i puntuació.
  var CP_ESTR = {
    "2batx-ccss": { name: "cp.subj.ccss", kind: "ccss", time: 90,
      aps: [{ t: "cp.ap.algpl", opc: ["alg", "pl"], pts: "3,5" }, { t: "cp.b.an", opc: ["an", "an"], pts: "3,5" }, { t: "cp.b.pr", opc: ["pr"], pts: "3" }] },
    "2batx-mii": { name: "cp.subj.mii", kind: "mii", time: 90, binom: true,
      aps: [{ t: "cp.ap.prob", opc: ["pr"], pts: "2,5" }, { t: "cp.b.alg", opc: ["alg", "alg"], pts: "2,5" }, { t: "cp.b.geo", opc: ["geo", "geo"], pts: "2,5" }, { t: "cp.b.an", opc: ["an", "an"], pts: "2,5" }] }
  };
  var cp = { c: store("centre-pau-curs") === "2batx-mii" ? "2batx-mii" : "2batx-ccss", p: "all", bound: false, txt: {}, timer: null, lang: null };
  function cpF(key, o) { return t(key).replace(/\{(\w+)\}/g, function (_, k) { return o && o[k] != null ? o[k] : ""; }); }
  function cpDone(u) {
    // la clau antiga (sense el curs) per si encara no s'ha obert la pàgina de la unitat des del canvi
    var old = "fentmates-pau-" + u.f.split("/").pop().replace(".html", "");
    try { return JSON.parse(localStorage.getItem(u.k) || localStorage.getItem(old) || "{}"); } catch (e) { return {}; }
  }
  function cpPeriods() {
    var max = 0;
    Object.keys(window.PAU_CENTRE).forEach(function (c) { window.PAU_CENTRE[c].forEach(function (u) { u.y.forEach(function (y) { if (y > max) max = y; }); }); });
    return [["all", t("cp.p.all"), 0, 9999], ["2020", "2020–" + max, 2020, 9999], ["2010", "2010–2019", 2010, 2019], ["old", t("cp.p.old"), 0, 2009]];
  }
  function cpUrl(u) { return lang === "va" ? u.f : u.fes; }

  function renderCentrePau() {
    var D = window.PAU_CENTRE;
    if (!D || !el("cp-units")) return;
    if (cp.lang && cp.lang !== lang) el("cp-exam").innerHTML = "";   // el model era en l'altre idioma
    cp.lang = lang;
    var U = D[cp.c], E = CP_ESTR[cp.c];
    el("cp-switch").innerHTML = Object.keys(CP_ESTR).map(function (c) {
      return '<button type="button" data-c="' + c + '" aria-pressed="' + (c === cp.c) + '">' + esc(t(CP_ESTR[c].name)) + "</button>";
    }).join("");
    document.querySelectorAll(".cp-official").forEach(function (s) { s.hidden = s.getAttribute("data-subj") !== cp.c; });

    var P = cpPeriods(), p = P.filter(function (x) { return x[0] === cp.p; })[0] || P[0];
    var total = 0, fets = 0, all = 0, per = {};
    U.forEach(function (u) {
      var dn = cpDone(u);
      u._n = 0; u._d = 0;
      u.y.forEach(function (y, i) {
        all++;
        if (y < p[2] || y > p[3]) return;
        u._n++; if (dn[i + 1]) u._d++;
      });
      total += u._n; fets += u._d;
      per[u.b] = per[u.b] || [0, 0]; per[u.b][0] += u._n; per[u.b][1] += u._d;
    });
    el("cp-total").innerHTML = cpF("cp.progress", { d: "<b>" + fets + "</b>", n: "<b>" + total + "</b>" });
    el("cp-q-topics").textContent = cpF("cp.q.topics.d", { n: all });
    el("cp-blocks").innerHTML = Object.keys(per).map(function (b) {
      var x = per[b];
      return '<div class="cp-bk" style="--c:' + CP_BLOCS[b] + '"><b>' + esc(t("cp.b." + b)) + "</b><small>" + esc(cpF("cp.done", { d: x[1], n: x[0] })) +
        '</small><div class="cp-meter"><i style="width:' + (x[0] ? 100 * x[1] / x[0] : 0) + '%"></i></div></div>';
    }).join("");
    el("cp-periods").innerHTML = P.map(function (x) {
      return '<button type="button" data-p="' + x[0] + '" aria-pressed="' + (x[0] === p[0]) + '">' + esc(x[1]) + "</button>";
    }).join("");
    el("cp-units").innerHTML = U.map(function (u) {
      var ys = u.y.filter(Boolean);
      return '<a class="cp-un" href="' + esc(cpUrl(u)) + '" style="--c:' + CP_BLOCS[u.b] + '"><span class="cp-tag">' + esc(t("level.unit")) + " " + u.u + " · " + esc(t("cp.b." + u.b)) +
        "</span><h3>" + esc(tx(u.t)) + '</h3><span class="cp-meta"><span>' + esc(cpF("cp.ex", { n: u._n })) + " · " + Math.min.apply(null, ys) + "–" + Math.max.apply(null, ys) +
        "</span><span>" + esc(cpF("cp.fets", { n: u._d })) + '</span></span><div class="cp-meter"><i style="width:' + (u._n ? 100 * u._d / u._n : 0) + '%"></i></div></a>';
    }).join("");
    el("cp-struct").innerHTML = E.aps.map(function (a, i) {
      return '<div class="cp-ap" style="--c:' + CP_BLOCS[a.opc[0]] + '"><b>' + esc(t("cp." + E.kind + ".ap")) + " " + (i + 1) + " · " + esc(t(a.t)) + "</b><small>" +
        esc(t(a.opc.length > 1 ? "cp.choose" : "cp.mandatory")) + " · " + esc(cpF("cp.pts", { p: a.pts })) + "</small></div>";
    }).join("");
    if (!cp.bound) cpBind();
  }

  function cpBind() {
    cp.bound = true;
    el("cp-switch").addEventListener("click", function (e) {
      var b = e.target.closest("button[data-c]"); if (!b) return;
      cp.c = b.getAttribute("data-c"); store("centre-pau-curs", cp.c);
      el("cp-exam").innerHTML = ""; cpStop(); el("cp-start").disabled = el("cp-print").disabled = true;
      renderCentrePau();
    });
    el("cp-periods").addEventListener("click", function (e) {
      var b = e.target.closest("button[data-p]"); if (!b) return;
      cp.p = b.getAttribute("data-p"); renderCentrePau();
    });
    el("cp-gen").addEventListener("click", cpGenerate);
    el("cp-start").addEventListener("click", cpStart);
    el("cp-print").addEventListener("click", function () { window.print(); });
  }

  function cpLoad(l) {
    if (cp.txt[l]) return Promise.resolve(cp.txt[l]);
    return fetch("assets/data/pau-enunciats-" + l + ".json?v=" + (window.PAU_CENTRE_V || "1")).then(function (r) {
      if (!r.ok) throw new Error(r.status);
      return r.json();
    }).then(function (d) { cp.txt[l] = d; return d; });
  }

  function cpPick(arr) { return arr.length ? arr[Math.floor(Math.random() * arr.length)] : null; }

  function cpGenerate() {
    var l = lang === "va" ? "va" : "es", ex = el("cp-exam");
    ex.innerHTML = '<p class="cp-note">' + esc(t("cp.loading")) + "</p>";
    cpLoad(l).then(function (T) {
      var curs = cp.c, U = window.PAU_CENTRE[curs], E = CP_ESTR[curs];
      var onlyNew = el("cp-onlynew").checked, recent = el("cp-recent").checked, used = {}, lack = [];
      var pool = function (b, avoid) {
        var out = [];
        U.forEach(function (u) {
          if (u.b !== b || u.u === avoid) return;
          var dn = cpDone(u);
          u.y.forEach(function (y, i) {
            if (used[u.k + (i + 1)] || (onlyNew && dn[i + 1]) || (recent && y < 2010)) return;
            out.push({ u: u, i: i });
          });
        });
        return out;
      };
      var html = '<div class="cp-exam-h"><h3>' + esc(cpF("cp.model", { s: t(E.name) })) + "</h3><span>" +
        esc(cpF("cp.generated", { d: new Date().toLocaleDateString(DATE_LOCALE[lang]) })) + "</span></div>" +
        '<div class="cp-barem">' + t("cp." + E.kind + ".barem") + "</div>";
      E.aps.forEach(function (a, i) {
        var n = i + 1, choose = a.opc.length > 1;
        html += '<p class="cp-aph"><b>' + esc(t("cp." + E.kind + ".ap")) + " " + n + ". " + esc(t(a.t)) + " (" + esc(cpF("cp.pts", { p: a.pts })) + ").</b> " +
          esc(cpF(choose ? "cp." + E.kind + ".choose" : "cp." + E.kind + ".only", { a: n + ".1", b: n + ".2" })) + "</p>";
        var prevUnit = null;
        a.opc.forEach(function (b, k) {
          // la segona opció del mateix bloc, si pot ser, d'una altra unitat
          var g = cpPick(pool(b, k ? prevUnit : null)) || cpPick(pool(b, null));
          if (!g) { if (lack.indexOf(t("cp.b." + b)) < 0) lack.push(t("cp.b." + b)); return; }
          used[g.u.k + (g.i + 1)] = 1; prevUnit = g.u.u;
          var item = T[curs][String(g.u.u)][g.i];
          var label = E.kind === "ccss" ? t("cp.problem") + " " + n + (choose ? "." + "AB"[k] : "") : (choose ? n + "." + (k + 1) : "");
          html += '<div class="cp-pr" style="--c:' + CP_BLOCS[b] + '"><div class="cp-pr-h">' + (label ? '<span class="cp-n">' + esc(label) + "</span>" : "") +
            '<span class="cp-bl">' + esc(t("cp.b." + b)) + '</span><span class="cp-src">PAU ' + esc(item[0] || t("cp.model0")) + " · " + esc(t("level.unit")) + " " + g.u.u + " " + esc(tx(g.u.t)) +
            '</span><a href="' + esc(cpUrl(g.u)) + "#ex" + (g.i + 1) + '" target="_blank" rel="noopener">' + esc(t("cp.sol")) + '</a></div><div class="cp-body">' + item[1] + "</div></div>";
        });
      });
      if (E.binom) html += cpBinomial();
      if (lack.length) html = '<p class="cp-note">' + esc(cpF("cp.lack", { b: lack.join(", ") })) + "</p>" + html;
      ex.innerHTML = html;
      typeset(ex);
      el("cp-start").disabled = el("cp-print").disabled = false;
      cpStop();
      ex.scrollIntoView({ behavior: "smooth", block: "start" });
    }).catch(function () {
      ex.innerHTML = '<p class="cp-note">' + esc(t("cp.err")) + "</p>";
    });
  }

  // Taula de la distribució binomial F(x) = P(X ≤ x), com la que acompanya l'examen de MII
  function cpBinomial() {
    var ps = [0.01, 0.05, 0.1, 0.2, 0.25, 0.3, 1 / 3, 0.35, 0.4, 0.45, 0.5];
    var pl = ["0,01", "0,05", "0,10", "0,20", "0,25", "0,30", "1/3", "0,35", "0,40", "0,45", "0,50"];
    var C = function (n, k) { var r = 1; for (var i = 1; i <= k; i++) r = r * (n - k + i) / i; return r; };
    var rows = "";
    for (var n = 1; n <= 13; n++) {
      for (var k = 0; k <= n; k++) {
        rows += "<tr" + (k ? "" : ' class="cp-n0"') + "><th>" + (k ? "" : n) + "</th><th>" + k + "</th>" + ps.map(function (p) {
          var s = 0;
          for (var j = 0; j <= k; j++) s += C(n, j) * Math.pow(p, j) * Math.pow(1 - p, n - j);
          return "<td>" + Math.min(1, s).toFixed(4).replace(".", ",") + "</td>";
        }).join("") + "</tr>";
      }
    }
    return '<div class="cp-binom"><h4>' + esc(t("cp.binom")) + ' &nbsp; $F(x)=P(X\\le x)=\\sum_{k=0}^{x}\\binom{n}{k}p^k q^{n-k}$</h4><div class="cp-binom-wrap"><table><thead><tr><th>n</th><th>k</th>' +
      pl.map(function (x) { return "<th>" + x + "</th>"; }).join("") + "</tr></thead><tbody>" + rows + "</tbody></table></div></div>";
  }

  function cpStop() { clearInterval(cp.timer); cp.timer = null; var tm = el("cp-timer"); if (tm) { tm.hidden = true; tm.classList.remove("end"); } }
  function cpStart() {
    var tm = el("cp-timer"), end = Date.now() + CP_ESTR[cp.c].time * 60000;
    cpStop(); tm.hidden = false;
    var tick = function () {
      var s = Math.max(0, Math.round((end - Date.now()) / 1000));
      tm.textContent = s ? Math.floor(s / 3600) + ":" + String(Math.floor(s / 60) % 60).padStart(2, "0") + ":" + String(s % 60).padStart(2, "0") : t("cp.timeup");
      if (!s) { clearInterval(cp.timer); tm.classList.add("end"); }
    };
    tick(); cp.timer = setInterval(tick, 1000);
  }

  /* ---------- Laboratori: les eines interactives dels apunts ----------
     Dades: window.LAB (assets/js/laboratori.js, el genera _eines/laboratori/inventari.py).
     📽 Projecta obri l'eina sola dins d'un marc (pàgina?projecta=id; vegeu fm-materials.js). */
  var LAB_BLOCS = ["ari", "alg", "geo", "an", "pr"];
  var LAB_C = { ari: "#c99a2e", alg: "#3d6aa0", pl: "#3d6aa0", geo: "#dc7a29", an: "#6a8a33", pr: "#684e88" };
  var LAB_K = { grafica: "📈", calcula: "🧮", practica: "🎯" };
  // destacades (pàgina#id): una de cada bloc
  var LAB_FEAT = ["materials/1batx-ccss/t10-distribucions-probabilitat.html#w-norm", "materials/1batx-ccss/t7-derivades.html#w-sec",
    "materials/1batx-mi/t5-trigonometria.html#w-rt", "materials/1batx-ccss/t3-sistemes-inequacions.html#w-sis2"];
  var LAB_SYM = { ari: "½", alg: "x²", pl: "x²", geo: "△", an: "∫", pr: "σ" };
  var lab = { q: "", c: "all", b: "all", k: "all", n: 60, bound: false, fav: null };
  function labB(b) { return b === "pl" ? "alg" : b; }
  function labFold(s) { return String(s).toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, ""); }
  function labL() { return lang === "es" ? 1 : lang === "en" ? 2 : 0; }
  function labFav() {
    if (!lab.fav) { try { lab.fav = JSON.parse(store("lab-fav") || "{}"); } catch (e) { lab.fav = {}; } }
    return lab.fav;
  }
  function labCard(w, feat) {
    var key = w.f + "#" + w.id, fav = labFav()[key], L = LEVELS[w.c];
    var where = esc(tx(L.name)) + " · " + esc(t("level.unit")) + " " + esc(w.num) + (feat ? " · " + esc(w.u[labL()]) : "");
    var acts = '<div class="lab-acts"><button type="button" class="lab-pj" data-proj="' + esc(key) + '">📽 ' + esc(t("lab.project")) + "</button>" +
      '<a href="' + esc(w.f) + "#" + esc(w.id) + '">' + esc(t("lab.open")) + "</a>" +
      '<button type="button" class="lab-star" data-fav="' + esc(key) + '" aria-pressed="' + !!fav + '" aria-label="' + esc(t("lab.star")) + '" title="' + esc(t("lab.star")) + '">★</button></div>';
    if (feat) {
      return '<div class="lab-ft" style="--c:' + LAB_C[w.b] + '"><div class="lab-art" aria-hidden="true"><small>' + esc(t("lab.b." + labB(w.b))) + "</small>" + LAB_SYM[w.b] +
        '</div><div class="lab-bd"><p>' + esc(w.d[labL()]) + '</p><small class="lab-where">' + where + "</small>" + acts + "</div></div>";
    }
    return '<div class="lab-card" style="--c:' + LAB_C[w.b] + '"><div class="lab-meta"><span class="lab-tag">' + esc(t("lab.b." + labB(w.b))) + '</span><span class="lab-kind">' +
      LAB_K[w.k] + " " + esc(t("lab.k." + w.k)) + "</span></div><p>" + esc(w.d[labL()]) + "</p>" + acts + "</div>";
  }
  function labChips(id, opts, cur, attr) {
    el(id).innerHTML = opts.map(function (o) {
      return '<button type="button" data-' + attr + '="' + o[0] + '" aria-pressed="' + (o[0] === cur) + '"' + (o[2] ? ' style="--c:' + o[2] + '"' : "") + ">" + (o[2] ? '<i aria-hidden="true"></i>' : "") + esc(o[1]) + "</button>";
    }).join("");
  }

  function renderLab() {
    var ALL = window.LAB;
    if (!ALL || !el("lab-list")) return;
    var li = labL();
    ALL.forEach(function (w) { if (!w.s) w.s = labFold(w.d.join(" ") + " " + w.u.join(" ")); });
    var cursos = Object.keys(LEVELS).filter(function (k) { return ALL.some(function (w) { return w.c === k; }); });
    var units = {}; ALL.forEach(function (w) { units[w.f] = 1; });
    el("lab-stats").innerHTML = '<span><b>' + ALL.length + "</b> " + esc(t("lab.tools")) + "</span><span><b>" + Object.keys(units).length + "</b> " + esc(t("lab.units")) + "</span>" +
      Object.keys(LAB_K).map(function (k) {
        return "<span>" + LAB_K[k] + " <b>" + ALL.filter(function (w) { return w.k === k; }).length + "</b> " + esc(t("lab.k." + k).toLowerCase()) + "</span>";
      }).join("");
    el("lab-feat").innerHTML = LAB_FEAT.map(function (key) {
      var w = ALL.filter(function (x) { return x.f + "#" + x.id === key; })[0];
      return w ? labCard(w, true) : "";
    }).join("");
    labChips("lab-f-c", [["all", t("lab.all.chip")], ["mine", "⭐ " + t("lab.mine")]].concat(cursos.map(function (k) { return [k, tx(LEVELS[k].name), LEVELS[k].color]; })), lab.c, "c");
    labChips("lab-f-b", [["all", t("lab.all.chip")]].concat(LAB_BLOCS.map(function (b) { return [b, t("lab.b." + b), LAB_C[b]]; })), lab.b, "b");
    labChips("lab-f-k", [["all", t("lab.all.chip")]].concat(Object.keys(LAB_K).map(function (k) { return [k, LAB_K[k] + " " + t("lab.k." + k)]; })), lab.k, "k");
    var fav = labFav(), q = labFold(lab.q.trim());
    var res = ALL.filter(function (w) {
      if (lab.c === "mine" ? !fav[w.f + "#" + w.id] : (lab.c !== "all" && w.c !== lab.c)) return false;
      if (lab.b !== "all" && labB(w.b) !== lab.b) return false;
      if (lab.k !== "all" && w.k !== lab.k) return false;
      return !q || q.split(/\s+/).every(function (p) { return w.s.indexOf(p) >= 0; });
    });
    el("lab-count").textContent = res.length + " " + t(res.length === 1 ? "lab.tool" : "lab.tools");
    var html = "", last = "";
    res.slice(0, lab.n).forEach(function (w) {
      if (w.f !== last) {
        if (last) html += "</div>";
        var n = res.filter(function (x) { return x.f === w.f; }).length;
        html += '<h3 class="lab-group"><span>' + esc(tx(LEVELS[w.c].name)) + " · " + esc(t("level.unit")) + " " + esc(w.num) + " · " + esc(w.u[li]) +
          "</span><small>" + n + " " + esc(t(n === 1 ? "lab.tool" : "lab.tools")) + '</small></h3><div class="lab-grid">';
        last = w.f;
      }
      html += labCard(w, false);
    });
    if (last) html += "</div>";
    if (!res.length) html = '<p class="lab-empty">' + esc(t(lab.c === "mine" ? "lab.empty.mine" : "lab.empty")) + "</p>";
    if (res.length > lab.n) html += '<button type="button" class="lab-more" id="lab-more">' + esc(t("lab.more").replace("{n}", res.length - lab.n)) + "</button>";
    el("lab-list").innerHTML = html;
    el("lab-proj-x").textContent = "✕ " + t("lab.close");
    if (!lab.bound) labBind();
  }

  function labProject(key) {
    var w = (window.LAB || []).filter(function (x) { return x.f + "#" + x.id === key; })[0];
    if (!w) return;
    var box = el("lab-proj"), f = el("lab-proj-f");
    el("lab-proj-t").textContent = tx(LEVELS[w.c].name) + " · " + t("level.unit") + " " + w.num + " · " + w.u[labL()];
    el("lab-proj-open").href = w.f + "#" + w.id;
    f.src = w.f + "?projecta=" + encodeURIComponent(w.id);
    box.hidden = false;
    document.body.style.overflow = "hidden";
    el("lab-proj-x").focus();
  }
  function labClose() {
    var box = el("lab-proj");
    if (box.hidden) return;
    box.hidden = true; el("lab-proj-f").src = "about:blank"; document.body.style.overflow = "";
  }

  function labBind() {
    lab.bound = true;
    var rerender = function () { renderLab(); typeset(el("lab-list")); };
    el("lab-q").addEventListener("input", function () { lab.q = this.value; lab.n = 60; rerender(); });
    el("main").addEventListener("click", function (e) {
      var b = e.target.closest("button"); if (!b) return;
      var d = b.dataset;
      if (d.proj) return labProject(d.proj);
      if (d.fav) {
        var f = labFav(); if (f[d.fav]) delete f[d.fav]; else f[d.fav] = 1;
        store("lab-fav", JSON.stringify(f));
        document.querySelectorAll('[data-fav="' + d.fav.replace(/"/g, '\\"') + '"]').forEach(function (s) { s.setAttribute("aria-pressed", !!f[d.fav]); });
        if (lab.c === "mine") rerender();
        return;
      }
      if (b.id === "lab-more") { lab.n += 60; return rerender(); }
      if (d.c) { lab.c = d.c; lab.n = 60; return rerender(); }
      if (d.b) { lab.b = d.b; lab.n = 60; return rerender(); }
      if (d.k && b.closest("#lab-f-k")) { lab.k = d.k; lab.n = 60; return rerender(); }
    });
    el("lab-proj-x").addEventListener("click", labClose);
    document.addEventListener("keydown", function (e) { if (e.key === "Escape") labClose(); });
  }

  /* ---------- Reptes i curiositats ---------- */
  function publishedChallenges() {
    return (window.CHALLENGES || []).filter(function (c) { return parseDay(c.date) <= today(); })
      .sort(function (a, b) { return parseDay(b.date) - parseDay(a.date); });
  }

  function challengeHTML(c) {
    return '<article class="challenge">' +
      '<div class="ch-meta"><span class="tag">' + esc(tx(c.level)) + "</span>" +
      '<span class="ch-date">' + esc(t("ch.week")) + " " + esc(fmtDate(c.date)) + "</span></div>" +
      "<h3>" + esc(tx(c.title)) + "</h3>" +
      '<p class="ch-statement">' + esc(tx(c.statement)) + "</p>" +
      // reptes amb hideSolution: true no mostren la solució
      (c.hideSolution ? "" :
      '<details class="solution"><summary><span class="show">' + esc(t("ch.show")) + '</span><span class="hide">' + esc(t("ch.hide")) + "</span></summary>" +
      "<p>" + esc(tx(c.solution)) + "</p></details>") + "</article>";
  }

  function curiosityHTML(c) {
    return '<article class="curiosity"><span class="cu-ico" aria-hidden="true">💡</span><h3>' + esc(tx(c.title)) + "</h3><p>" + esc(tx(c.text)) + "</p></article>";
  }

  function renderChallenges() {
    var list = publishedChallenges();
    var cus = window.CURIOSITIES || [];

    var home = el("challenge-home");
    if (home) home.innerHTML = list.slice(0, 2).map(challengeHTML).join("");
    var cuHome = el("curiosity-home");
    if (cuHome && cus.length) {
      // dues curiositats que van canviant cada setmana
      var week = Math.floor(today() / (7 * 864e5));
      var picks = [cus[week % cus.length]];
      if (cus.length > 1) picks.push(cus[(week + 1) % cus.length]);
      cuHome.innerHTML = picks.map(curiosityHTML).join("");
    }

    var cur = el("challenge-current");
    if (cur) cur.innerHTML = list.length ? challengeHTML(list[0]) : "";
    var arch = el("challenge-archive");
    if (arch) arch.innerHTML = list.slice(1).map(challengeHTML).join("");
    var archWrap = el("archive-wrap");
    if (archWrap) archWrap.hidden = list.length < 2;
    var cuList = el("curiosities-list");
    if (cuList) cuList.innerHTML = cus.map(curiosityHTML).join("");
  }

  /* ---------- modal de vídeo ---------- */
  function setupVideoModal() {
    var dlg = el("video-modal");
    if (!dlg) return;
    document.addEventListener("click", function (e) {
      var a = e.target.closest && e.target.closest("a[data-yt]");
      if (!a || !dlg.showModal) return;
      e.preventDefault();
      dlg.querySelector(".frame").innerHTML =
        '<iframe src="https://www.youtube-nocookie.com/embed/' + a.getAttribute("data-yt") + '?autoplay=1&rel=0" allow="autoplay; encrypted-media; picture-in-picture" allowfullscreen title="Vídeo"></iframe>';
      dlg.showModal();
    });
    dlg.querySelector(".close").addEventListener("click", function () { dlg.close(); });
    dlg.addEventListener("click", function (e) { if (e.target === dlg) dlg.close(); });
    dlg.addEventListener("close", function () { dlg.querySelector(".frame").innerHTML = ""; });
  }

  /* ---------- animació d'entrada ---------- */
  function setupReveal() {
    var els = document.querySelectorAll(".reveal:not(.in)");
    if (!("IntersectionObserver" in window)) { els.forEach(function (e) { e.classList.add("in"); }); return; }
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); } });
    }, { threshold: 0.1 });
    els.forEach(function (e) { io.observe(e); });
    // per seguretat: si alguna cosa no s'ha mostrat en 2 s, es mostra igualment
    setTimeout(function () { els.forEach(function (e) { e.classList.add("in"); }); }, 2000);
  }


  /* ---------- novetats (a partir de la data de cada material de materials.js) ---------- */
  var newsState = { level: "all", days: 8 };

  function newsEntries() {
    var out = [];
    Object.keys(LEVELS).forEach(function (k, ki) {
      var L = LEVELS[k], nums = unitNums(L);
      (L.units || []).forEach(function (u, i) {
        visible(u.items).forEach(function (it, j) {
          if (!it.date || !tx(it.url)) return;
          out.push({ d: it.date, k: k, ki: ki, i: i, j: j, num: nums[i], u: u, it: it });
        });
      });
    });
    // més recents primer; el mateix dia, en l'ordre dels cursos i de les unitats
    out.sort(function (a, b) { return a.d < b.d ? 1 : a.d > b.d ? -1 : a.ki - b.ki || a.i - b.i || a.j - b.j; });
    return out;
  }
  // agrupa per dia i, dins de cada dia, per curs i unitat
  function newsGroups(list) {
    var days = [], byKey = {};
    list.forEach(function (e) {
      var day = days.length && days[days.length - 1].d === e.d ? days[days.length - 1] : null;
      if (!day) { day = { d: e.d, units: [] }; days.push(day); }
      var key = e.d + "|" + e.k + "|" + e.i;
      if (!byKey[key]) { byKey[key] = { d: e.d, k: e.k, i: e.i, num: e.num, u: e.u, items: [] }; day.units.push(byKey[key]); }
      byKey[key].items.push(e.it);
    });
    return days;
  }
  function newsUnitHTML(g, withDate) {
    var L = LEVELS[g.k];
    var href = g.k + ".html" + (L.cards ? "#u" + g.i : "");
    var label = (/^\d+$/.test(g.num) ? t("level.unit") + " " + g.num + " · " : "") + tx(g.u.title);
    var mats = g.items.map(function (it) {
      var url = tx(it.url), yt = ytId(url);
      var link = yt ? ' href="' + esc(href) + '"' : ' href="' + esc(url) + '" target="_blank" rel="noopener"';
      return '<li><a' + link + '><span class="ico" aria-hidden="true">' + (ICONS[it.type] || ICONS.resource) + "</span>" + esc(tx(it.title)) + "</a></li>";
    }).join("");
    return '<article class="news-item" style="--c:' + L.color + '">' +
      (withDate ? '<time class="news-when" datetime="' + g.d + '">' + esc(fmtDate(g.d)) + "</time>" : "") +
      '<a class="news-unit" href="' + esc(href) + '"><span class="news-level">' + esc(tx(L.name)) + '</span><span class="news-u">' + esc(label) + "</span></a>" +
      '<ul class="news-mats">' + mats + "</ul></article>";
  }
  function renderNews() {
    var all = newsEntries();
    var home = el("news-home");
    if (home) {
      var units = [];
      newsGroups(all).some(function (day) { units = units.concat(day.units); return units.length >= 6; });
      home.innerHTML = units.slice(0, 6).map(function (g) { return newsUnitHTML(g, true); }).join("");
    }
    var box = el("news-list");
    if (!box) return;
    var f = el("news-filters");
    if (f) {
      var present = Object.keys(LEVELS).filter(function (k) { return all.some(function (e) { return e.k === k; }); });
      f.innerHTML = ["all"].concat(present).map(function (k) {
        return '<button type="button" class="filter" data-level="' + k + '" aria-pressed="' + (newsState.level === k) + '"' +
          (k === "all" ? "" : ' style="--c:' + LEVELS[k].color + '"') + ">" + esc(k === "all" ? t("level.all") : tx(LEVELS[k].name)) + "</button>";
      }).join("");
      f.querySelectorAll(".filter").forEach(function (b) {
        b.addEventListener("click", function () { newsState.level = b.getAttribute("data-level"); newsState.days = 8; renderNews(); });
      });
    }
    var days = newsGroups(all.filter(function (e) { return newsState.level === "all" || e.k === newsState.level; }));
    box.innerHTML = days.length ? days.slice(0, newsState.days).map(function (day) {
      return '<section class="news-day"><h2 class="news-date"><time datetime="' + day.d + '">' + esc(fmtDate(day.d)) + "</time></h2>" +
        '<div class="news-grid">' + day.units.map(function (g) { return newsUnitHTML(g, false); }).join("") + "</div></section>";
    }).join("") + (days.length > newsState.days ? '<button type="button" class="btn news-more" id="news-more">' + esc(t("news.more")) + "</button>" : "")
      : '<p class="empty">' + esc(t("news.empty")) + "</p>";
    var more = el("news-more");
    if (more) more.addEventListener("click", function () { newsState.days += 8; renderNews(); typeset(box); });
  }


  /* ---------- cercador del banner de l'inici (unitats i materials de tots els cursos) ---------- */
  var heroIndex = null;
  function fold(s) { return String(s || "").toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, ""); }
  function allLangs(v) { return v == null ? "" : typeof v === "string" ? v : LANGS.map(function (l) { return v[l] || ""; }).join(" "); }
  function buildHeroIndex() {
    var out = [];
    Object.keys(LEVELS).forEach(function (k) {
      var L = LEVELS[k], nums = unitNums(L);
      (L.units || []).forEach(function (u, i) {
        var items = visible(u.items);
        out.push({ k: k, i: i, num: nums[i], u: u, L: L,
          title: fold(allLangs(u.title)),
          rest: fold(items.map(function (it) { return allLangs(it.title) + " " + allLangs(it.desc); }).join(" ")) });
      });
    });
    return out;
  }
  function renderHeroSearch() {
    var box = el("hero-search");
    if (!box) return;
    var q = el("hero-q"), res = el("hero-res");
    if (!heroIndex) heroIndex = buildHeroIndex();
    var active = -1;
    function close() { res.classList.remove("open"); q.setAttribute("aria-expanded", "false"); active = -1; }
    function mark() {
      res.querySelectorAll("a").forEach(function (a, i) { a.classList.toggle("active", i === active); a.setAttribute("aria-selected", i === active); });
      var a = res.querySelectorAll("a")[active]; if (a) a.scrollIntoView({ block: "nearest" });
    }
    function search() {
      var words = fold(q.value).split(/\s+/).filter(function (w) { return w.length > 1; });
      if (!words.length) { close(); return; }
      // primer les unitats que ho porten al títol; després les que ho porten en algun material
      var hits = heroIndex.map(function (e) {
        var inTitle = words.every(function (w) { return e.title.indexOf(w) >= 0; });
        var any = words.every(function (w) { return e.title.indexOf(w) >= 0 || e.rest.indexOf(w) >= 0; });
        return { e: e, score: inTitle ? 2 : any ? 1 : 0 };
      }).filter(function (h) { return h.score; }).sort(function (a, b) { return b.score - a.score; }).slice(0, 8);
      res.innerHTML = hits.length ? hits.map(function (h, n) {
        var e = h.e, href = e.k + ".html" + (e.L.cards ? "#u" + e.i : "");
        var label = (/^\d+$/.test(e.num) ? t("level.unit") + " " + e.num + " · " : "") + tx(e.u.title);
        return '<a href="' + esc(href) + '" role="option" id="hero-opt' + n + '" style="--c:' + e.L.color + '"><i></i><span>' + esc(label) + "</span><small>" + esc(tx(e.L.name)) + "</small></a>";
      }).join("") : '<div class="none">' + esc(t("search.none")) + "</div>";
      active = -1;
      res.classList.add("open");
      q.setAttribute("aria-expanded", "true");
      typeset(res);
    }
    if (box.dataset.ready) { if (q.value) search(); return; }
    box.dataset.ready = "1";
    q.addEventListener("input", search);
    q.addEventListener("focus", function () { if (q.value) search(); });
    q.addEventListener("keydown", function (e) {
      var n = res.querySelectorAll("a").length;
      if (e.key === "ArrowDown" && n) { e.preventDefault(); active = (active + 1) % n; mark(); }
      else if (e.key === "ArrowUp" && n) { e.preventDefault(); active = (active - 1 + n) % n; mark(); }
      else if (e.key === "Enter" && n) { e.preventDefault(); res.querySelectorAll("a")[Math.max(active, 0)].click(); }
      else if (e.key === "Escape") close();
    });
    document.addEventListener("click", function (e) { if (!box.contains(e.target)) close(); });
  }

  /* ---------- inici: decoració de Nadal al banner (de l'1 de desembre al 6 de gener) ----------
     Neu que cau, etiqueta «Bones festes», barrets als adhesius π i x² i un arbre on hi ha la ∫.
     Per a veure-la fora de dates: index.html?nadal  (estils a style.css, «decoració de Nadal») */
  var XMAS_HAT = '<svg class="mini-hat" viewBox="0 0 100 80" aria-hidden="true">' +
    '<path d="M12 60 C16 34 38 10 68 9 C86 8 96 20 93 32 L88 44 C84 31 74 27 66 34 C59 41 60 51 62 60 Z" fill="#d93a3a"/>' +
    '<path d="M62 60 C60 51 59 41 66 34 C74 27 84 31 88 44 L93 32 C93 30 92 28 91 27 C80 22 66 26 58 38 C53 46 54 54 56 60 Z" fill="#b52a2f"/>' +
    '<rect x="4" y="54" width="66" height="17" rx="8.5" fill="#fff"/><rect x="4" y="64" width="66" height="7" rx="3.5" fill="#e3e8f4"/>' +
    '<circle cx="88" cy="46" r="10" fill="#fff"/><circle cx="91" cy="49" r="5" fill="#e3e8f4"/></svg>';
  var XMAS_TREE = '<svg viewBox="0 0 160 200" aria-hidden="true">' +
    '<rect x="69" y="166" width="22" height="26" rx="3" fill="#8a5a3b"/>' +
    '<g stroke-linejoin="round" stroke-width="10"><path d="M80 100 L146 170 H14 Z" fill="#257d57" stroke="#257d57"/>' +
    '<path d="M80 58 L128 122 H32 Z" fill="#2f9e6e" stroke="#2f9e6e"/><path d="M80 30 L112 78 H48 Z" fill="#3bb37f" stroke="#3bb37f"/></g>' +
    '<path d="M52 76 Q80 90 106 72 M38 120 Q80 138 120 116 M22 166 Q80 184 138 160" fill="none" stroke="#ffd166" stroke-width="2.5" stroke-dasharray="1 5" stroke-linecap="round"/><g>' +
    [[66, 64, 6, "#ff7a50"], [95, 68, 5, "#3b82f6"], [78, 96, 5, "#ffd166"], [57, 108, 6, "#a78bfa"], [101, 108, 7, "#ef6b6b"],
     [60, 140, 5, "#ffd166"], [104, 140, 5, "#a78bfa"], [40, 158, 7, "#2bb3a3"], [80, 152, 7, "#ff7a50"], [118, 156, 7, "#3b82f6"]]
      .map(function (b) { return '<circle class="xmas-twinkle" cx="' + b[0] + '" cy="' + b[1] + '" r="' + b[2] + '" fill="' + b[3] + '"/>'; }).join("") +
    '</g><g fill="#fff" opacity=".7"><circle cx="64" cy="62" r="1.8"/><circle cx="99" cy="105" r="2"/><circle cx="38" cy="155" r="2"/><circle cx="78" cy="149" r="2"/><circle cx="116" cy="153" r="2"/></g>' +
    '<polygon class="xmas-star" points="80,4 83.5,13.1 93.3,13.7 85.7,19.9 88.2,29.3 80,24 71.8,29.3 74.3,19.9 66.7,13.7 76.5,13.1" fill="#ffd166" stroke="#f2a93b" stroke-width="1.5" stroke-linejoin="round"/></svg>';
  var XMAS_FLAKE = '<svg viewBox="0 0 24 24" aria-hidden="true"><g fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round">' +
    '<path d="M12 2v20M3.3 7l17.4 10M3.3 17 20.7 7"/><path d="m9 3.5 3 2.5 3-2.5M9 20.5l3-2.5 3 2.5M3.6 10.8l3.7-.8-1.3-3.6M20.4 13.2l-3.7.8 1.3 3.6M3.6 13.2l3.7.8-1.3 3.6M20.4 10.8l-3.7-.8 1.3-3.6"/></g></svg>';

  function xmasSeason() {
    var d = new Date(), m = d.getMonth(), day = d.getDate();
    return m === 11 || (m === 0 && day <= 6) || new URLSearchParams(location.search).has("nadal");
  }
  function renderXmas() {
    var hero = document.querySelector(".hero-home");
    if (!hero || !xmasSeason()) return;
    if (!hero.classList.contains("xmas")) {
      hero.classList.add("xmas");
      function r(a, b) { return a + Math.random() * (b - a); }
      var snow = "", n = innerWidth < 700 ? 35 : 70;
      for (var i = 0; i < n; i++) {
        var big = i % 9 === 0;
        snow += '<i class="' + (big ? "big" : "") + '" style="--x:' + r(0, 100).toFixed(1) + "%;--y:" + r(0, 95).toFixed(1) + "%;--s:" +
          (big ? r(11, 17) : r(2, 6)).toFixed(1) + "px;--o:" + r(.45, .95).toFixed(2) + ";--d:" + r(7, 15).toFixed(1) + "s;--dl:-" +
          r(0, 15).toFixed(1) + "s;--dx:" + r(-25, 25).toFixed(0) + 'px">' + (big ? "❄" : "") + "</i>";
      }
      hero.insertAdjacentHTML("afterbegin", '<div class="xmas-snow" aria-hidden="true">' + snow + "</div>");
      hero.insertAdjacentHTML("beforeend", '<div class="xmas-bank" aria-hidden="true"><svg viewBox="0 0 1200 16" preserveAspectRatio="none">' +
        '<path d="M0 16 V9 C40 2 80 2 120 8 S200 13 250 6 S350 1 400 8 S480 14 540 7 S640 1 700 8 S790 13 850 6 S950 2 1000 8 S1080 13 1130 6 S1180 4 1200 7 V16 Z" fill="currentColor"/></svg></div>');
      var h1 = hero.querySelector("h1");
      if (h1) h1.insertAdjacentHTML("beforebegin", '<span class="xmas-kicker">' + XMAS_FLAKE + '<span class="xmas-text"></span></span>');
      // adhesius: fora la ∫ (hi va l'arbre), els altres s'arrimen i π i x² porten barret
      var st = hero.querySelector(".hero-stickers");
      if (st) {
        var spans = st.querySelectorAll("span"), lefts = ["2%", "18%", "34%", "50%", "64%"];
        if (spans.length === 6) {
          spans[5].remove();
          for (var k = 0; k < 5; k++) spans[k].style.left = lefts[k];
          spans[0].insertAdjacentHTML("afterbegin", XMAS_HAT);
          spans[4].insertAdjacentHTML("afterbegin", XMAS_HAT);
        }
        st.insertAdjacentHTML("beforeend", '<div class="xmas-tree">' + XMAS_TREE + "</div>");
      }
    }
    // l'any nou: al desembre, el següent
    var d = new Date(), year = d.getFullYear() + (d.getMonth() === 11 ? 1 : 0);
    var txt = hero.querySelector(".xmas-text");
    if (txt) txt.innerHTML = t("xmas.greeting").replace("{y}", year);
  }

  // si una part falla, la resta de la pàgina es pinta igualment (i l'error queda a la consola)
  function safe(f) {
    try { f(); } catch (e) { if (window.console) console.error("FentMates:", f.name || "", e); }
  }

  function renderAll() {
    [renderHeader, renderFooter, renderContact, renderLevelCards, renderLevelPage, renderPau,
     renderCentrePau, renderLab, renderChallenges, renderNews, renderHeroSearch, renderXmas, applyI18n,
     function typesetMain() { typeset(document.querySelector("main")); }].forEach(safe);
  }

  safe(setupReveal);
  renderAll();
  safe(setupVideoModal);
  // entrar i eixir d'una unitat (cursos amb targetes)
  window.addEventListener("hashchange", function () {
    var L = levelKey && LEVELS[levelKey];
    if (!L || !L.cards) return;
    renderLevelPage();
    window.scrollTo(0, 0);
  });
  safe(setupMailMenu);
  safe(setupReveal);
})();
