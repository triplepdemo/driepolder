# Gemeente Driepolder — demowebsite

Website van de fictieve Gemeente Driepolder, voor de demo van Pien, de digitale assistent op ipster. Draait op GitHub Pages; later op driepolder.tpdemo.nl.

## Teksten bijwerken

De pagina's komen uit `content/kennisbank.md`, dezelfde teksten als de kennisbank van Pien. Elk hoofdstuk (`## ...`) wordt een pagina.

1. Werk `content/kennisbank.md` bij (export van de kennisbank als Markdown).
2. Draai `python tools/bouw.py`.
3. Commit en push.

Zinnen die voor ons of voor Pien bedoeld zijn (bijvoorbeeld "verzonnen voor de demo"), laat het script weg; zie `INTERN` in `tools/bouw.py`. Het telefoonnummer staat bovenin het script bij `TELEFOON`.

## Vormgeving

`assets/style.css`. Kleuren afgeleid van de Triple P-presentaties: groen `#3b6200` / `#6ba100`, donker `#2b3a1f`, lichtgroen `#eef6dc`, paars `#7c2e88` voor Pien.
