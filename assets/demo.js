/* Demokeuze: bepaalt per browsertabblad welk KCC achter de website zit.
   Kiezen kan met ?demo=mitel, ?demo=elevate, ?demo=voca of ?demo=geen, of met het menu in de balk bovenaan.
   De gegevens komen uit assets/demo-config.js; dat bestand maakt tools/bouw.py. */
(function () {
  "use strict";
  var DEMOS = window.DRIEPOLDER_DEMOS || {};
  var SLEUTEL = "driepolder-demo";

  function geldig(k) { return k === "geen" || Object.prototype.hasOwnProperty.call(DEMOS, k); }
  // Het tabblad gaat voor, zodat twee tabbladen elk een eigen demo kunnen tonen.
  function lees() {
    try {
      var k = sessionStorage.getItem(SLEUTEL) || localStorage.getItem(SLEUTEL);
      return geldig(k) ? k : "geen";
    } catch (e) { return "geen"; }
  }
  function bewaar(k) {
    try { sessionStorage.setItem(SLEUTEL, k); localStorage.setItem(SLEUTEL, k); } catch (e) { /* opslag geblokkeerd */ }
  }

  var url = new URL(location.href);
  var gevraagd = (url.searchParams.get("demo") || "").toLowerCase();
  var keuze = geldig(gevraagd) ? gevraagd : lees();
  bewaar(keuze);
  if (url.searchParams.has("demo")) {
    // Uit de adresbalk halen, anders wint de link het later van het menu.
    url.searchParams.delete("demo");
    try { history.replaceState(history.state, "", url); } catch (e) { /* bijvoorbeeld file:// */ }
  }

  function menu() {
    var balk = document.querySelector(".demo-top .wrap");
    if (!balk) return;
    var label = document.createElement("label");
    label.className = "demo-keuze";
    label.append("Demo: ");
    var select = document.createElement("select");
    select.add(new Option("geen chat", "geen"));
    Object.keys(DEMOS).forEach(function (k) {
      select.add(new Option(DEMOS[k].naam + (DEMOS[k].chat ? "" : " (chat volgt)"), k));
    });
    select.value = keuze;
    select.autocomplete = "off";
    select.addEventListener("change", function () {
      bewaar(select.value);
      location.reload(); // een nieuwe pagina, zodat de vorige chat echt weg is
    });
    label.append(select);
    balk.append(label);
  }

  function contact(demo) {
    if (demo.email) document.querySelectorAll("[data-demo-email]").forEach(function (a) {
      a.textContent = demo.email;
      a.href = "mailto:" + demo.email + (demo.onderwerp ? "?subject=" + encodeURIComponent(demo.onderwerp) : "");
    });
    if (demo.telefoon) document.querySelectorAll("[data-demo-telefoon]").forEach(function (el) {
      var a = document.createElement("a");
      a.href = "tel:" + demo.telefoon;
      a.textContent = demo.telefoon;
      el.replaceChildren("Bellen: ", a);
    });
  }

  // Scripts uit innerHTML voert de browser niet uit. Daarom maken we ze opnieuw, op volgorde.
  async function chat(code) {
    var sjabloon = document.createElement("template");
    sjabloon.innerHTML = code;
    var scripts = Array.from(sjabloon.content.querySelectorAll("script"));
    document.body.append(sjabloon.content);
    for (var oud of scripts) {
      var nieuw = document.createElement("script");
      for (var attr of oud.attributes) nieuw.setAttribute(attr.name, attr.value);
      nieuw.textContent = oud.textContent;
      var klaar = nieuw.src ? new Promise(function (ok, fout) {
        nieuw.onload = ok;
        nieuw.onerror = function () { fout(new Error("Chatscript niet geladen: " + nieuw.src)); };
      }) : null;
      oud.replaceWith(nieuw);
      if (klaar) await klaar;
    }
  }

  menu();
  if (keuze !== "geen") {
    var demo = DEMOS[keuze];
    contact(demo);
    if (demo.chat) chat(demo.chat).catch(function (e) { console.error("Demo " + keuze + ":", e); });
  }

  // Terug-knop: toont de browser een bewaarde pagina met een oude keuze, dan opnieuw laden.
  addEventListener("pageshow", function (e) { if (e.persisted && lees() !== keuze) location.reload(); });
})();
