# Gemeente Driepolder — demowebsite

Website van de fictieve Gemeente Driepolder, voor de demo van Pien, de digitale assistent op ipster. Draait op GitHub Pages; later op driepolder.tpdemo.nl.

## Teksten bijwerken

De pagina's komen uit `content/kennisbank.md`, dezelfde teksten als de kennisbank van Pien. Elk hoofdstuk (`## ...`) wordt een pagina.

1. Werk `content/kennisbank.md` bij (export van de kennisbank als Markdown).
2. Draai `python tools/bouw.py`.
3. Commit en push.

Zinnen die voor ons of voor Pien bedoeld zijn (bijvoorbeeld "verzonnen voor de demo"), laat het script weg; zie `INTERN` in `tools/bouw.py`. Het telefoonnummer staat bovenin het script bij `TELEFOON`.

## Demokeuze: Mitel, Elevate of Teams met Voca

Je kiest per browsertabblad welk KCC achter de website zit. De chat, het e-mailadres en het telefoonnummer in de voettekst gaan samen mee. Andere bezoekers merken er niets van.

- Met een link: `?demo=mitel`, `?demo=elevate`, `?demo=voca` of `?demo=geen` achter het adres.
- Met het menu "Demo" in de donkere balk bovenaan.

Instellen:

1. Plak het chatscript van de leverancier in `content/chat/<demo>.html`.
2. Zet telefoonnummer en e-mailadres in `content/demo.json`. Leeg betekent: het algemene adres of nummer blijft staan. Het algemene e-mailadres is `EMAIL` in `tools/bouw.py` (nu hetzelfde als dat van Teams met Voca) en staat ook in `content/kennisbank.md`. Met `onderwerp` vult de maillink alvast het begin van het onderwerp in; Mitel heeft `[tpdemo]` nodig. De nummers en adressen zijn leidend in het fundament van de demo-omgeving (`ingangen.js`).
3. Draai `python tools/bouw.py`, test lokaal met `python -m http.server`, commit en push.

Deze repository en de website zijn openbaar. Zet er nooit geheime sleutels, tokens of wachtwoorden in.

## Vormgeving

`assets/style.css`. Kleuren afgeleid van de Triple P-presentaties: groen `#3b6200` / `#6ba100`, donker `#2b3a1f`, lichtgroen `#eef6dc`, paars `#7c2e88` voor Pien.
