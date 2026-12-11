(function () {
  "use strict";
  var STORE = "https://jewelsbymaurice.com";
  var IMG = "https://cdn.shopify.com/s/files/1/0553/3093/0855/files/";
  var LOGO = STORE + "/cdn/shop/files/Jewels-by-Maurice-Logo_260c9cfd-4ef7-4e5f-a4dc-c21679471ef5_300x300.png?v=1619168373";
  var reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  var hasG = !!(window.gsap && window.ScrollTrigger);
  var motion = hasG && !reduce, lenis = null;
  if (!motion) document.documentElement.classList.remove("motion");
  if (hasG) gsap.registerPlugin(ScrollTrigger);
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var q = function (k) { return new URLSearchParams(location.search).get(k); };
  function esc(s) { return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }
  function money(n) { var x = Number(n); return "$" + x.toLocaleString("en-US", { minimumFractionDigits: x % 1 ? 2 : 0, maximumFractionDigits: 2 }) + " USD"; }
  function iu(s, w) { var a = s.split("|"); return IMG + a[0] + "?v=" + a[1] + (w ? "&width=" + w : ""); }
  function srcset(s, ws) { return ws.map(function (w) { return iu(s, w) + " " + w + "w"; }).join(", "); }
  function ext(path, w) { return STORE + "/cdn/shop/files/" + path + (w ? "&width=" + w : ""); }
  function extset(path, ws) { return ws.map(function (w) { return ext(path, w) + " " + w + "w"; }).join(", "); }
  var cl = function (h) { return "collection.html?c=" + encodeURIComponent(h); };
  var pl = function (h, c) { return "product.html?p=" + encodeURIComponent(h) + (c ? "&c=" + encodeURIComponent(c) : ""); };
  function J(u) { return fetch(u).then(function (r) { if (!r.ok) throw new Error(u); return r.json(); }); }

  var STOCK = [["in-stock-earrings", "En existencia - Aretes"], ["in-stock-necklaces", "En existencia - Collares"], ["in-stock-bracelets", "En existencia - Pulseras"], ["in-stock-rings", "En existencia - Anillos"], ["in-stock-pendants", "En existencia - Dijes"]];
  var MTO = [["earrings", "Aretes"], ["necklaces", "Collares"], ["bracelets", "Pulseras"], ["rings", "Anillos"], ["pendants-charms", "Dijes y charms"]];

  function card(it, c, big) {
    var sz = "(max-width:1000px) 46vw, 22vw", s = it[3];
    return '<a class="pc rv" href="' + pl(it[0], c) + '"><div class="im' + (it[4] === "c" ? " cv" : "") + '"' + (it[4] && it[4] !== "c" ? ' style="background:#' + it[4] + '"' : "") + '>' + (s ? '<img loading="' + (big ? "eager" : "lazy") + '" decoding="async" width="600" height="600" alt="' + esc(it[1]) + '" src="' + iu(s, 480) + '" srcset="' + srcset(s, [360, 540, 800]) + '" sizes="' + (big ? "(max-width:1000px) 46vw, 24vw" : sz) + '">' : "") + '</div><div class="m"><h3>' + esc(it[1]) + '</h3><div class="pr">' + money(it[2]) + '</div></div></a>';
  }

  function chrome() {
    var dd = function (arr) { return '<div class="drop"><div>' + arr.map(function (a) { return '<a href="' + cl(a[0]) + '">' + esc(a[1]) + '</a>'; }).join("") + '</div></div>'; };
    var nav = '<div class="it"><a class="top" href="index.html">Inicio</a></div><div class="it"><a class="top" href="' + cl("in-stock") + '">En existencia</a>' + dd(STOCK) + '</div><div class="it"><a class="top" href="' + cl("made-to-order") + '">Sobre pedido</a>' + dd(MTO) + '</div><div class="it"><a class="top" href="https://jewels-by-maurice.myshopify.com/apps/parcelpanel">Rastrea tu pedido</a></div><div class="it"><a class="top" href="https://www.instagram.com/770finejewelry/">Compra en Instagram</a></div>';
    var drawer = '<span class="g">En existencia</span>' + STOCK.map(function (a) { return '<a href="' + cl(a[0]) + '">' + esc(a[1]) + '</a>'; }).join("") + '<span class="g">Sobre pedido</span>' + MTO.map(function (a) { return '<a href="' + cl(a[0]) + '">' + esc(a[1]) + '</a>'; }).join("") + '<span class="g">Más</span><a href="https://jewels-by-maurice.myshopify.com/apps/parcelpanel">Rastrea tu pedido</a><a href="https://www.instagram.com/770finejewelry/">Compra en Instagram</a><a href="' + STORE + '/account/login">Iniciar sesión</a><a href="' + STORE + '/cart">Carrito</a>';
    $("#chrome-header").innerHTML = '<header class="site"><div class="wrap bar"><a class="logo" href="index.html" aria-label="Jewels By Maurice"><img src="' + LOGO + '" alt="Jewels By Maurice" width="140" height="27"></a><nav class="main" aria-label="Principal">' + nav + '</nav><div class="nav-r"><button class="ib sc" id="sbtn" type="button" aria-label="Buscar"><svg viewBox="0 0 24 24"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg><span>Buscar</span></button><a class="ib hd" href="' + STORE + '/account/login">Iniciar sesión</a><a class="ib" href="' + STORE + '/cart" aria-label="Carrito"><svg viewBox="0 0 24 24"><path d="M5 8h14l-1 12H6L5 8Z"/><path d="M9 8a3 3 0 0 1 6 0"/></svg><span class="hd">Carrito</span></a><button class="hamb" type="button" aria-label="Menú" aria-expanded="false"><i></i><i></i></button></div></div></header><div class="drawer" aria-hidden="true">' + drawer + '</div>' +
      '<div class="sov" id="sov"><div class="sbox"><form id="sform" action="collection.html"><input id="sq" name="q" type="search" placeholder="Buscar productos" autocomplete="off" aria-label="Buscar productos"><button class="btn solid" type="submit">Buscar</button></form><div class="sres" id="sres"></div></div></div>';
    var li = function (a) { return '<li><a href="' + cl(a[0]) + '">' + esc(a[1]) + '</a></li>'; };
    $("#chrome-footer").innerHTML = '<footer class="site"><div class="wrap"><div class="cols"><div><a class="logo" href="index.html"><img src="' + LOGO + '" alt="Jewels By Maurice" width="140" height="27"></a><p>No te conformes con menos que joyería. Luce elegante y brilla.</p></div>' +
      '<div><h4>Tienda</h4><ul>' + STOCK.map(li).join("") + MTO.map(li).join("") + '</ul></div>' +
      '<div><h4>Ayuda</h4><ul><li><a href="info.html?p=faqs">Preguntas frecuentes</a></li><li><a href="' + STORE + '/pages/contact-us">Contáctanos</a></li><li><a href="' + STORE + '/pages/privacy-policy">Política de privacidad</a></li><li><a href="info.html?p=shipping-delivery">Envíos y entregas</a></li><li><a href="' + STORE + '/pages/terms-and-conditions">Términos y condiciones</a></li><li><a href="info.html?p=refunds-returns-policy">Reembolsos y devoluciones</a></li></ul></div>' +
      '<div><h4>Síguenos</h4><ul><li><a href="' + STORE + '/">Facebook</a></li><li><a href="http://instagram.com/jewelsbymaurice">Instagram</a></li><li><a href="https://jewels-by-maurice.myshopify.com/apps/parcelpanel">Rastrea tu pedido</a></li><li><a href="' + STORE + '">jewelsbymaurice.com</a></li></ul></div></div>' +
      '<div class="bt"><span>© 2026, Jewels By Maurice. Todos los derechos reservados.</span><span>Concepto de rediseño, no es el sitio oficial · Las compras se realizan en jewelsbymaurice.com</span></div></div></footer>';
    var hb = $(".hamb"), dr = $(".drawer");
    function lock(o) { if (lenis) { o ? lenis.stop() : lenis.start(); } else document.documentElement.style.overflow = o ? "hidden" : ""; }
    function menu(o) { document.body.classList.toggle("menu", o); hb.setAttribute("aria-expanded", o); dr.setAttribute("aria-hidden", !o); lock(o); }
    function srch(o) { document.body.classList.toggle("srch", o); lock(o); if (o) { setTimeout(function () { $("#sq").focus(); }, 60); loadSearch(); } }
    hb.addEventListener("click", function () { menu(!document.body.classList.contains("menu")); });
    $("#sbtn").addEventListener("click", function () { srch(true); });
    $("#sov").addEventListener("click", function (e) { if (e.target.id === "sov") srch(false); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape") { menu(false); srch(false); } });
    $("#sq").addEventListener("input", function () {
      var t = this.value.trim().toLowerCase(); if (t.length < 2 || !SEARCH) { $("#sres").innerHTML = ""; return; }
      $("#sres").innerHTML = find(t, 8).map(function (it) { return '<a href="' + pl(it[0]) + '"><img loading="lazy" width="48" height="48" alt="" src="' + iu(it[3], 96) + '"><span>' + esc(it[1]) + '<small>' + money(it[2]) + '</small></span></a>'; }).join("");
    });
  }
  var SEARCH = null, SP = null;
  function loadSearch() { if (!SP) SP = J("data/search.json").then(function (d) { SEARCH = d; return d; }); return SP; }
  function find(t, n) { var w = t.split(/\s+/).filter(Boolean), out = []; for (var i = 0; i < SEARCH.length && out.length < (n || 9999); i++) { var s = (SEARCH[i][1] + " " + (SEARCH[i][5] || "")).toLowerCase(); if (w.every(function (x) { return s.indexOf(x) >= 0; })) out.push(SEARCH[i]); } return out; }

  function reveal() {
    var els = $$(".rv:not([data-rv])"); els.forEach(function (e) { e.setAttribute("data-rv", 1); });
    if (!motion || !els.length) return;
    gsap.set(els, { y: 28 });
    ScrollTrigger.batch(els, { start: "top 96%", once: true, onEnter: function (b) { gsap.to(b, { opacity: 1, y: 0, duration: 1.1, ease: "power3.out", stagger: .08, overwrite: true }); } });
  }
  function initLenis() {
    if (!motion || !window.Lenis) return;
    lenis = new Lenis({ duration: 1.15, smoothWheel: true });
    lenis.on("scroll", ScrollTrigger.update);
    gsap.ticker.add(function (t) { lenis.raf(t * 1000); }); gsap.ticker.lagSmoothing(0);
  }

  var SLIDES = [
    ["COLLARES", "Sé valiosa, sé tú", "necklace_5b10b2b1-5368-4465-8df8-6a95eef1de5a.jpg?v=1618907462", "necklaces"],
    ["PULSERAS", "Luce tu estilo", "bracelet_de14fd01-1f6c-4bd6-92d5-c5fef2546d8d.jpg?v=1618907462", "bracelets"],
    ["ANILLOS", "Simplemente lo mejor", "Rings_0967cbbf-2d88-4bd5-bd2e-648ba52accd7.jpg?v=1618907462", "rings"],
    ["DIJES", "Nosotros lo creamos, tú lo luces", "charm_238f339a-023d-4334-94c7-e76ebbdaba5c.jpg?v=1618907462", "pendants-charms"],
    ["HOMBRE", "Sé tu propia marca", "men_s_banner.jpg?v=1618908378", "bracelets"]
  ];
  var TILES = [["Aretes de boda", "JBM_24.png?v=1618901962", "earrings"], ["Anillos", "jbm_13.png?v=1618900572", "rings"], ["Aretes", "jbm_14.png?v=1618900672", "earrings"], ["Pulseras", "JBM_21.png?v=1618901073", "bracelets"], ["Collares", "jbm_16.png?v=1618900705", "necklaces"], ["Dijes", "JBM_23.png?v=1618901120", "pendants-charms"]];

  function home() {
    $("#slides").innerHTML = SLIDES.map(function (s, i) {
      return '<a class="sl rv" href="' + cl(s[3]) + '"><img loading="' + (i < 2 ? "eager" : "lazy") + '" decoding="async" width="1231" height="490" alt="' + esc(s[0]) + '" src="' + ext(s[2], 720) + '" srcset="' + extset(s[2], [540, 720, 1080]) + '" sizes="(max-width:700px) 92vw, 50vw"><div class="tx"><small>' + s[0] + '</small><h3>' + esc(s[1]) + '</h3><span>COMPRAR →</span></div></a>';
    }).join("");
    var F = [["Collares", "13-emerald-necklace.jpg?v=1795889029", "necklaces"], ["Aretes", "14-emerald-earrings.jpg?v=1795889035", "earrings"]];
    $("#feat").innerHTML = F.map(function (f) { return '<a class="ft rv" href="' + cl(f[2]) + '"><div class="im"><img loading="lazy" decoding="async" width="800" height="800" alt="' + f[0] + '" src="' + ext(f[1], 600) + '" srcset="' + extset(f[1], [400, 600, 900]) + '" sizes="(max-width:700px) 92vw, 46vw"></div><div class="t"><h3>' + f[0] + '</h3><small>COMPRAR →</small></div></a>'; }).join("");
    $("#tiles").innerHTML = TILES.map(function (t) { return '<a class="tl rv" href="' + cl(t[2]) + '"><img loading="lazy" decoding="async" width="400" height="533" alt="' + esc(t[0]) + '" src="' + ext(t[1], 400) + '" srcset="' + extset(t[1], [300, 400, 555]) + '" sizes="(max-width:700px) 46vw, (max-width:1000px) 30vw, 16vw"><span>' + esc(t[0]) + '</span></a>'; }).join("");
    J("data/c/home-highlights.json").then(function (d) {
      $("#newcol").innerHTML = d.i.slice(0, 8).map(function (it) { return card(it, "home-highlights"); }).join("");
      $("#hc").innerHTML = d.i.slice(0, 3).map(function (it, i) { return card(it, "home-highlights", i === 0).replace(" rv", ""); }).join("");
      if (motion) gsap.from("#hc .pc", { y: 50, opacity: 0, duration: 1.3, stagger: .14, ease: "power3.out", delay: .25 });
      reveal();
    });
    J("data/c/new-arrivals.json").then(function (d) { $("#newarr").innerHTML = d.i.slice(0, 8).map(function (it) { return card(it, "new-arrivals"); }).join(""); reveal(); });
    if (motion) {
      gsap.from(".hero .ht>*", { y: 30, opacity: 0, duration: 1.2, stagger: .1, ease: "power3.out" });
      gsap.to("#hc", { yPercent: -6, ease: "none", scrollTrigger: { trigger: ".hero", start: "top top", end: "bottom top", scrub: true } });
    }
  }

  function collection() {
    var h = q("c") || "in-stock", term = (q("q") || "").trim(), STEP = 24, shown = 0, items = [], title;
    var ready;
    if (term) {
      title = 'Búsqueda: “' + term + '”';
      ready = loadSearch().then(function () { items = find(term.toLowerCase()); });
    } else {
      ready = J("data/c/" + encodeURIComponent(h) + ".json").then(function (d) { title = d.t; items = d.i; }).catch(function () { title = "Colección no encontrada"; items = []; });
    }
    var chips = [["in-stock", "En existencia"]].concat(STOCK, [["made-to-order", "Sobre pedido"]], MTO, [["new-arrivals", "Novedades"], ["home-highlights", "Nueva colección"]]);
    $("#cchips").innerHTML = chips.map(function (k) { return '<a class="' + (k[0] === h && !term ? "on" : "") + '" href="' + cl(k[0]) + '">' + esc(k[1]) + '</a>'; }).join("");
    ready.then(function () {
      document.title = title + " · Jewels By Maurice (concepto de rediseño)";
      $("#ctitle").textContent = title; $("#bc").textContent = title; $("#cnt").textContent = items.length + (items.length === 1 ? " pieza" : " piezas");
      $("#empty").hidden = items.length > 0;
      function list() { var s = $("#sort").value, a = items.slice(); if (s) a.sort(function (x, y) { return s === "asc" ? x[2] - y[2] : y[2] - x[2]; }); return a; }
      function draw(reset) {
        var a = list(); if (reset) { shown = 0; $("#grid").innerHTML = ""; }
        var next = a.slice(shown, shown + STEP); shown += next.length;
        $("#grid").insertAdjacentHTML("beforeend", next.map(function (it) { return card(it, term ? "" : h); }).join(""));
        $("#more").hidden = shown >= a.length; $("#more").textContent = "Ver más (" + (a.length - shown) + ")"; reveal();
      }
      $("#sort").addEventListener("change", function () { draw(true); });
      $("#more").addEventListener("click", function () { draw(false); });
      draw(true);
      if (motion) gsap.from(".ph .wrap>*", { y: 24, opacity: 0, duration: 1, stagger: .08, ease: "power3.out" });
    });
  }

  function bgc(u) { var c = u.split("|")[2]; return c && c !== "c" ? "#" + c : "#fff"; }
  function bgs(u) { var c = u.split("|")[2]; return c && c !== "c" ? ' style="background:#' + c + '"' : ""; }
  function cvc(u) { return u.split("|")[2] === "c" ? " cv" : ""; }
  function shard(h) { var x = 0; for (var i = 0; i < h.length; i++) x = (Math.imul(x, 31) + h.charCodeAt(i)) >>> 0; return x % 64; }
  var TYPE = { Rings: "rings", Earrings: "earrings", Pendants: "pendants-charms", Bracelets: "bracelets", Necklaces: "necklaces" };
  function product() {
    var h = q("p") || "", root = $("#pd");
    J("data/d/" + shard(h) + ".json").then(function (D) {
      var d = D[h]; if (!d) throw 0;
      document.title = d.t + " · Jewels By Maurice (concepto de rediseño)";
      var cc = q("c") || TYPE[d.y] || "rings", ct = (STOCK.concat(MTO, [["in-stock", "En existencia"], ["made-to-order", "Sobre pedido"], ["new-arrivals", "Novedades"], ["home-highlights", "Nueva colección"]]).filter(function (a) { return a[0] === cc; })[0] || [cc, "Colección"])[1];
      var g = d.g.length ? d.g : [];
      root.innerHTML = '<div class="gal"><div class="th">' + (g.length > 1 ? g.map(function (u, i) { return '<button type="button"' + bgs(u) + ' class="' + (i ? "" : "on") + cvc(u) + '" aria-label="Foto ' + (i + 1) + '"><img loading="lazy" width="84" height="84" alt="" src="' + iu(u, 160) + '" srcset="' + srcset(u, [120, 200, 320]) + '" sizes="84px"></button>'; }).join("") : "") + '</div><div class="mainim" id="mim"' + bgs(g[0]) + '>' + (g[0] ? '<img id="mi" width="900" height="900" alt="' + esc(d.t) + '" src="' + iu(g[0], 720) + '" srcset="' + srcset(g[0], [480, 720, 960, 1400]) + '" sizes="(max-width:1000px) 92vw, 52vw">' : "") + '</div></div>' +
        '<div class="info"><div class="crumbs"><a href="index.html">Inicio</a> / <a href="' + cl(cc) + '">' + esc(ct) + '</a></div><h1>' + esc(d.t) + '</h1><div class="code">SKU ' + esc(d.s || h) + '</div><div class="price">' + money(d.p) + '</div><div class="desc">' + d.d + '</div>' +
        '<div class="buy"><a class="btn solid" href="' + STORE + '/products/' + encodeURIComponent(h) + '">Comprar en jewelsbymaurice.com <span class="ar">→</span></a><a class="btn line" href="' + STORE + '/pages/contact-us">Contáctanos</a></div><div class="note">El pago se realiza en la tienda oficial.</div>' +
        '<div class="perks"><span>✓ Envío gratis desde nuestras bodegas en EUA por USPS</span><span>✓ Envíos a más de 200 países</span><span>✓ Protección al comprador al comprar en la tienda oficial</span></div></div>';
      var mi = $("#mi");
      $$(".th button").forEach(function (b, i) { b.addEventListener("click", function () { $$(".th button").forEach(function (x) { x.classList.remove("on"); }); b.classList.add("on"); $("#mim").style.background = bgc(g[i]); mi.src = iu(g[i], 720); mi.srcset = srcset(g[i], [480, 720, 960, 1400]); }); });
      if (motion) gsap.from(".info>*", { y: 24, opacity: 0, duration: 1, stagger: .07, ease: "power3.out" });
      return J("data/c/" + encodeURIComponent(cc) + ".json").then(function (c) {
        var i = 0; c.i.some(function (it, k) { if (it[0] === h) { i = k; return true; } });
        var rel = []; for (var k = 1; k <= c.i.length && rel.length < 4; k++) { var it = c.i[(i + k) % c.i.length]; if (it[0] !== h) rel.push(it); }
        $("#rel").innerHTML = rel.map(function (it) { return card(it, cc); }).join(""); reveal();
      });
    }).catch(function () { root.innerHTML = '<div><h1 style="font-size:48px">Producto no encontrado</h1><p><a class="btn line" href="index.html">Volver al inicio</a></p></div>'; });
  }

  var DOCS = {
    "faqs": ["Preguntas frecuentes", [["¿Cómo buscar productos?", ["Busca productos escribiendo el nombre del producto o una palabra clave en la barra de búsqueda de la parte superior de cualquier página. Intenta escribir una descripción general. Mientras más palabras clave uses, menos productos obtendrás en la página de resultados. Cuando encuentres un producto que te interese, solo haz clic en el nombre o en la imagen del producto para ver más detalles."]], ["¿Cómo se calculan los costos de envío?", ["Los costos de envío se calculan según el método de envío (aéreo, marítimo o terrestre) y el peso o volumen del producto. Cada empresa de envíos tiene tarifas distintas, así que lo mejor es revisar y comparar cuál es la más accesible y económica. Para más detalles sobre cómo se calculan los costos de envío, contáctanos directamente."]], ["¿Qué es la Protección al comprador?", ["La Protección al comprador es un conjunto de garantías que permite a los compradores comprar con confianza en nuestro sitio web. Estás protegido cuando: el artículo que pediste no llegó dentro del tiempo prometido por el vendedor; el artículo que recibiste no era como se describía; el artículo que recibiste y que se aseguraba que era genuino resultó ser falso."]]]],
    "shipping-delivery": ["Envíos y entregas", [["ENVÍO GRATIS", ["Nos da gusto ofrecer a nuestros clientes un gran valor y servicio. Por eso ofrecemos envío gratis desde nuestras bodegas en EUA por USPS."]], ["ENVÍOS A MÁS DE 200 PAÍSES", ["Nos enorgullece ofrecer servicios de envío internacional. Sin embargo, hay algunos lugares a los que no podemos enviar. Si eres de uno de esos países, nos pondremos en contacto contigo."]], ["ADUANAS", ["No somos responsables de ningún cargo de aduana una vez que los artículos han sido enviados. Al comprar nuestros productos, aceptas que uno o más paquetes pueden enviarse y que podrían generar cargos de aduana al llegar a tu país."]], ["TIEMPO DE ENVÍO", ["El tiempo de envío varía según la ubicación. Estas son nuestras estimaciones:", "<ul><li>Estados Unidos: 10 a 30 días hábiles</li><li>Canadá, Europa: 10 a 30 días hábiles</li><li>Australia, Nueva Zelanda: 10 a 30 días hábiles</li><li>México, Centroamérica, Sudamérica: 15 a 30 días hábiles</li></ul>", "Tiempo máximo de entrega: 45 días hábiles. *Esto no incluye nuestro tiempo de procesamiento de 2 a 5 días."]], ["INFORMACIÓN DE RASTREO", ["Recibirás un correo con un número de rastreo cuando tu pedido sea enviado, aunque a veces, por tratarse de envío gratis, el rastreo no está disponible. Por motivos logísticos, los artículos de una misma compra pueden enviarse en paquetes separados aunque hayas indicado envío combinado. Si tienes cualquier otra pregunta, contáctanos y haremos nuestro mejor esfuerzo por ayudarte."]]]],
    "refunds-returns-policy": ["Reembolsos y devoluciones", [["Cancelación de pedidos", ["Todos los pedidos pueden cancelarse hasta que sean enviados. Si tu pedido ya fue pagado y necesitas cambiarlo o cancelarlo, debes contactarnos dentro de las 12 horas siguientes. Una vez que comenzó el proceso de empaque y envío, ya no puede cancelarse."]], ["Reembolsos", ["Tu satisfacción es nuestra prioridad número 1. Por eso, puedes solicitar un reembolso o el reenvío de los productos pedidos si:", "<ul><li>no los recibes dentro del tiempo garantizado (45 días sin incluir los 2 a 5 días de procesamiento)</li><li>recibes el artículo equivocado</li><li>no quieres el producto que recibiste (pero debes devolver el artículo por tu cuenta y el artículo debe estar sin usar)</li></ul>", "No emitimos el reembolso si:", "<ul><li>tu pedido no llega por factores que están bajo tu control (por ejemplo, proporcionar una dirección de envío incorrecta)</li><li>tu pedido no llega por circunstancias excepcionales fuera de nuestro control (por ejemplo, no fue liberado por la aduana o se retrasó por un desastre natural).</li></ul>", "*Puedes enviar solicitudes de reembolso dentro de los 15 días posteriores a que expire el periodo garantizado de entrega (45 días). Puedes hacerlo enviando un mensaje en la página Contáctanos."]]]]
  };
  function info() {
    var k = q("p") || "faqs", d = DOCS[k] || DOCS.faqs; k = DOCS[k] ? k : "faqs";
    document.title = d[0] + " · Jewels By Maurice (concepto de rediseño)"; $("#ctitle").textContent = d[0]; $("#bc").textContent = d[0];
    $("#doc").innerHTML = d[1].map(function (b) { return "<h2>" + esc(b[0]) + "</h2>" + b[1].map(function (p) { return p.charAt(0) === "<" ? p : "<p>" + esc(p) + "</p>"; }).join(""); }).join("") + '<a class="btn line" href="' + STORE + '/pages/' + k + '">Ver esta página en el sitio oficial <span class="ar">→</span></a>';
  }

  chrome(); initLenis();
  var pg = document.body.dataset.page;
  if (pg === "home") home(); else if (pg === "collection") collection(); else if (pg === "product") product(); else info();
  reveal();
})();
