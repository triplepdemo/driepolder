"""Bouwt de demowebsite van Gemeente Driepolder uit content/kennisbank.md.

Gebruik:  python tools/bouw.py
Elk hoofdstuk (## ...) uit de kennisbank wordt een pagina. De site en Pien
gebruiken zo dezelfde teksten. Geen extra pakketten nodig.
"""
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BRON = ROOT / "content" / "kennisbank.md"
# Versie van de stylesheet in de link, zodat browsers na een wijziging niet de oude versie tonen.
def versie(naam):
    return __import__("hashlib").md5((ROOT / "assets" / naam).read_bytes()).hexdigest()[:8]


CSS_VERSIE = versie("style.css")

TELEFOON = "Nummer volgt"  # invullen zodra het Driepolder-nummer bekend is
EMAIL = "tpdemo.kcc@tpdemo.nl"  # standaardadres, als er geen demo is gekozen
# De demokeuze (assets/demo.js) vervangt dit adres als er voor de gekozen demo een eigen adres is.
MAILLINK = f'<a data-demo-email href="mailto:{EMAIL}">{EMAIL}</a>'



def demo_config():
    """Maakt assets/demo-config.js uit content/demo.json en de chatscripts in content/chat/."""
    demos = json.loads((ROOT / "content" / "demo.json").read_text(encoding="utf-8"))
    for sleutel, demo in demos.items():
        code = (ROOT / "content" / "chat" / f"{sleutel}.html").read_text(encoding="utf-8")
        demo["chat"] = re.sub(r"<!--.*?-->", "", code, flags=re.S).strip()
        if "document.write" in demo["chat"]:
            print(f"Let op: het chatscript van {sleutel} gebruikt document.write; dat werkt niet met de demokeuze.")
    js = ("/* Gemaakt door tools/bouw.py uit content/demo.json en content/chat/. Niet met de hand aanpassen. */\n"
          "window.DRIEPOLDER_DEMOS = " + json.dumps(demos, ensure_ascii=False, indent=1) + ";\n")
    (ROOT / "assets" / "demo-config.js").write_text(js, encoding="utf-8")
    return demos


DEMOS = demo_config()

# Hoofdstukken die niet op de site komen (intern).
OVERSLAAN = {"Over deze kennisbank", "Bronnen"}

# Vaste namen voor de pagina's; nieuwe hoofdstukken krijgen vanzelf een naam.
SLUGS = {
    "Contact en openingstijden": "contact",
    "Hulp bij nood": "hulp-bij-nood",
    "Organisatie en afdelingen": "afdelingen",
    "Doorverwijzen naar andere organisaties": "andere-organisaties",
    "Afspraak maken, verzetten of afzeggen": "afspraak",
    "Hoe staat het met mijn aanvraag?": "status-aanvraag",
    "Vragen over een brief": "brief",
    "Bezwaar maken": "bezwaar",
    "Melding openbare ruimte": "melding",
    "Afval: Polderrein": "afval",
    "Verhuizing doorgeven": "verhuizen",
    "Tarieven": "tarieven",
    "Paspoort aanvragen (18 jaar en ouder)": "paspoort",
    "Paspoort en ID-kaart voor kinderen": "paspoort-kinderen",
    "Paspoort of ID-kaart kwijt of gestolen": "paspoort-kwijt",
    "Spoedaanvraag": "spoed",
    "Rijbewijs verlengen": "rijbewijs-verlengen",
    "Rijbewijs aanvragen voor de eerste keer": "rijbewijs-eerste-keer",
    "Rijbewijs kwijt of gestolen": "rijbewijs-kwijt",
}
# Verwijzingen in de tekst ("zie Tarieven") die een link worden.
ALIASSEN = {"Doorverwijzen": "andere-organisaties"}
# Woorden die een link naar een echte, openbare website worden.
EXTERN = {
    "website van de RDW": "https://www.rdw.nl/het-rijbewijs/aanvragen-of-verlengen/rijbewijs-online-verlengen",
}

# Zinnen met deze woorden zijn bedoeld voor ons of voor Pien, niet voor inwoners.
INTERN = [
    "verzonnen", "voor de demo", "voor deze demo", "gecontroleerd", "ipster",
    "de tijden zijn een gemiddelde", "gangbare indeling", "callflow",
    "voor pien:", "voor alles daarbuiten", "demonummer", "die we bekeken",
    "namen verschillen per gemeente", "laat pien",
]

GROEPEN = {
    "paspoort": ["paspoort", "paspoort-kinderen", "paspoort-kwijt", "spoed", "tarieven", "afspraak", "status-aanvraag"],
    "rijbewijs": ["rijbewijs-verlengen", "rijbewijs-eerste-keer", "rijbewijs-kwijt", "spoed", "tarieven", "afspraak", "status-aanvraag"],
    "algemeen": ["contact", "afdelingen", "andere-organisaties", "hulp-bij-nood", "afspraak"],
}

ICONEN = {
    "paspoort": '<rect x="5" y="3" width="14" height="18" rx="2"/><circle cx="12" cy="10" r="3"/><path d="M9 17h6"/>',
    "rijbewijs": '<rect x="3" y="6" width="18" height="12" rx="2"/><circle cx="8" cy="12" r="2"/><path d="M13 10h5M13 14h4"/>',
    "afspraak": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
    "status": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "melding": '<path d="M5 21V4h11l-2 4 2 4H5"/>',
    "afval": '<path d="M4 7h16M9 7V4h6v3M6 7l1 14h10l1-14"/>',
    "verhuizen": '<path d="M3 11l9-7 9 7M5 10v10h14V10"/>',
    "bezwaar": '<path d="M6 3h9l4 4v14H6zM14 3v5h5M9 13h7M9 17h5"/>',
    "tarieven": '<path d="M17 6a7 7 0 1 0 0 12M4 10h9M4 14h9"/>',
    "contact": '<path d="M5 4h4l2 5-3 2a11 11 0 0 0 5 5l2-3 5 2v4a2 2 0 0 1-2 2A17 17 0 0 1 3 6a2 2 0 0 1 2-2"/>',
    "brief": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
}

TEGELS = [
    ("paspoort", "paspoort", "Paspoort en ID-kaart", "Aanvragen, voor kinderen, kwijt of spoed"),
    ("rijbewijs-verlengen", "rijbewijs", "Rijbewijs", "Verlengen, eerste keer of kwijt"),
    ("afspraak", "afspraak", "Afspraak maken", "Ook 's avonds en in het weekend, via Pien"),
    ("status-aanvraag", "status", "Status van uw aanvraag", "Hoe staat het met mijn aanvraag?"),
    ("melding", "melding", "Melding openbare ruimte", "Kapotte lamp, losse stoeptegel, zwerfafval"),
    ("afval", "afval", "Afval en grofvuil", "Polderrein haalt het op"),
    ("verhuizen", "verhuizen", "Verhuizing doorgeven", "Naar of binnen Driepolder"),
    ("bezwaar", "bezwaar", "Bezwaar maken", "Niet eens met een besluit?"),
    ("brief", "brief", "Vragen over een brief", "Spreek de behandelaar"),
    ("tarieven", "tarieven", "Tarieven", "Kosten van paspoort en rijbewijs"),
]

LOGO = ('<svg viewBox="0 0 48 48" aria-hidden="true"><rect width="48" height="48" rx="12" fill="#6ba100"/>'
        '<path d="M8 16q8-6 16 0t16 0M8 25q8-6 16 0t16 0M8 34q8-6 16 0t16 0" fill="none" stroke="#fff" '
        'stroke-width="3" stroke-linecap="round"/></svg>')

NAV = [("index", "Home"), ("paspoort", "Paspoort en ID-kaart"), ("rijbewijs-verlengen", "Rijbewijs"),
       ("afspraak", "Afspraak maken"), ("contact", "Contact")]


def slug(titel):
    if titel in SLUGS:
        return SLUGS[titel]
    s = re.sub(r"[^a-z0-9]+", "-", titel.lower()).strip("-")
    return s or "pagina"


def icoon(naam):
    return f'<span class="icoon"><svg viewBox="0 0 24 24" aria-hidden="true">{ICONEN[naam]}</svg></span>'


def opschonen(tekst):
    """Haalt interne zinnen weg en noemt de digitale assistent bij naam."""
    zinnen = re.split(r"(?<=[.!?])\s+(?=[A-Z*“‘\"])", tekst.strip())
    zinnen = [z for z in zinnen if not any(w in z.lower() for w in INTERN)]
    tekst = " ".join(zinnen)
    tekst = tekst.replace("De digitale assistent", "Pien").replace("de digitale assistent", "Pien")
    tekst = tekst.replace("de assistent", "Pien")
    return tekst


def inline(tekst, titels, eigen):
    t = html.escape(tekst.replace("\\_", "_"), quote=False)
    for alias, doel in titels.items():
        if doel == eigen:
            continue
        a = html.escape(alias, quote=False)
        t = re.sub(r"(\b[Zz]ie |\bbij )(" + re.escape(a) + r")(?![\w-])",
                   lambda m: f'{m.group(1)}<a href="{doel}.html">{m.group(2)}</a>', t, count=1)
    for woorden, url in EXTERN.items():
        t = t.replace(woorden, f'<a href="{url}">{woorden}</a>')
    t = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    return t.replace(EMAIL, MAILLINK)


def blokken(regels, titels, eigen):
    uit, para, lijst, tabel = [], [], None, []

    def sluit():
        nonlocal para, lijst, tabel
        if para:
            tekst = opschonen(" ".join(para))
            if tekst:
                uit.append(f"<p>{inline(tekst, titels, eigen)}</p>")
            para = []
        if lijst:
            soort, items = lijst
            items = [opschonen(i) for i in items]
            items = [i for i in items if i]
            if items:
                lis = "".join(f"<li>{inline(i, titels, eigen)}</li>" for i in items)
                uit.append(f"<{soort}>{lis}</{soort}>")
            lijst = None
        if tabel:
            rijen = [[c.strip() for c in r.strip().strip("|").split("|")] for r in tabel]
            kop, rest = rijen[0], [r for r in rijen[1:] if not set("".join(r)) <= set("-: ")]
            th = "".join(f"<th>{inline(c, titels, eigen)}</th>" for c in kop)
            tr = "".join("<tr>" + "".join(f"<td>{inline(c, titels, eigen)}</td>" for c in r) + "</tr>" for r in rest)
            uit.append(f'<div class="tabel-scroll"><table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>')
            tabel = []

    for r in regels:
        s = r.strip()
        if not s:
            sluit()
        elif s.startswith("### "):
            sluit()
            uit.append(f"<h2>{inline(s[4:], titels, eigen)}</h2>")
        elif s.startswith("|"):
            if para or lijst:
                sluit()
            tabel.append(s)
        elif re.match(r"^[-*] ", s) or re.match(r"^\d+\. ", s):
            soort = "ul" if s[0] in "-*" else "ol"
            if para or tabel or (lijst and lijst[0] != soort):
                sluit()
            if lijst is None:
                lijst = (soort, [])
            lijst[1].append(re.sub(r"^([-*]|\d+\.) ", "", s))
        else:
            if lijst or tabel:
                sluit()
            para.append(s)
    sluit()
    return "\n".join(uit)


def pien_blok(kop="h2"):
    return f"""<section class="pien" aria-label="Pien, de digitale assistent">
  <{kop}>Vraag het Pien</{kop}>
  <p>Pien is de digitale assistent van Gemeente Driepolder. Ze beantwoordt uw vraag en maakt een afspraak, ook 's avonds en in het weekend. Is de gemeente open, dan verbindt ze u door met een medewerker. Is de gemeente gesloten, dan legt ze een terugbelverzoek vast.</p>
  <p><strong>Bellen of WhatsApp:</strong> {TELEFOON}</p>
</section>"""


def pagina(titel, eigen, inhoud, zijkant="", kruimel=True):
    huidig = ' aria-current="page"'
    nav = "".join(
        f'<li><a href="{s}.html"{huidig if s == eigen else ""}>{n}</a></li>' for s, n in NAV)
    krm = (f'<nav class="kruimel wrap" aria-label="Kruimelpad"><ol><li><a href="index.html">Home</a></li>'
           f'<li aria-current="page">{html.escape(titel)}</li></ol></nav>') if kruimel else ""
    return f"""<!DOCTYPE html>
<html lang="nl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(titel)} | Gemeente Driepolder</title>
<meta name="description" content="Gemeente Driepolder is een fictieve gemeente voor een demonstratie.">
<meta name="robots" content="noindex">
<link rel="stylesheet" href="assets/style.css?v={CSS_VERSIE}">
</head>
<body>
<a class="skip" href="#inhoud">Naar de inhoud</a>
<div class="demo-top"><div class="wrap"><span>Demonstratieomgeving van <a href="https://www.triple-p.nl">Triple P</a> · Gemeente Driepolder is een fictieve gemeente</span></div></div>
<header class="site-header">
  <div class="wrap">
    <a class="logo" href="index.html">{LOGO}<span>Gemeente Driepolder<small>Samen in de polder</small></span></a>
    <nav class="site-nav" aria-label="Hoofdmenu"><ul>{nav}</ul></nav>
  </div>
</header>
{krm}
<main id="inhoud">
{inhoud if not zijkant else f'<div class="wrap pagina"><article class="inhoud">{inhoud}</article><aside class="zijkant">{zijkant}</aside></div>'}
</main>
<footer class="site-footer">
  <div class="wrap">
    <div><h2>Bezoekadres</h2><p>Stadhuis<br>Polderplein 3<br>3927 PP Driepolder</p></div>
    <div><h2>Contact</h2><p><span data-demo-telefoon>Bellen of WhatsApp: {TELEFOON}</span><br>{MAILLINK}<br><a href="hulp-bij-nood.html">Hulp bij nood</a></p></div>
    <div><h2>Openingstijden</h2><p>Maandag tot en met donderdag 8.30 tot 17.00 uur<br>Vrijdag 8.30 tot 13.00 uur<br>Pien is altijd bereikbaar</p></div>
  </div>
  <div class="demo-balk"><div class="wrap">Gemeente Driepolder is een fictieve gemeente, gemaakt voor de demonstratie omgeving van <a href="https://www.triple-p.nl">Triple P</a>. Landelijke regels en tarieven volgen Rijksoverheid en RDW.</div></div>
</footer>
<script src="assets/demo-config.js?v={versie("demo-config.js")}"></script>
<script src="assets/demo.js?v={versie("demo.js")}"></script>
</body>
</html>
"""


def zie_ook(eigen, titels_per_slug):
    groep = next((g for g, leden in GROEPEN.items() if eigen in leden), "algemeen")
    links = [s for s in GROEPEN[groep] if s != eigen and s in titels_per_slug]
    if not links:
        return ""
    lis = "".join(f'<li><a href="{s}.html">{html.escape(titels_per_slug[s])}</a></li>' for s in links)
    return f'<nav class="zieook" aria-label="Zie ook"><h2>Zie ook</h2><ul>{lis}</ul></nav>'


def home(titels_per_slug):
    tegels = "".join(
        f'<li><a href="{s}.html">{icoon(i)}<strong>{t}</strong><span>{o}</span></a></li>'
        for s, i, t, o in TEGELS if s in titels_per_slug)
    inhoud = f"""<section class="hero">
  <div class="wrap">
    <div>
      <h1>Welkom bij Gemeente Driepolder</h1>
      <p>Regel uw zaken met de gemeente wanneer het u uitkomt. Op deze website, aan de balie of met Pien, onze digitale assistent.</p>
    </div>
    {pien_blok()}
  </div>
</section>
<section class="sectie" aria-labelledby="regelen">
  <div class="wrap">
    <h2 id="regelen">Wat wilt u regelen?</h2>
    <ul class="tegels">{tegels}</ul>
  </div>
</section>
<section class="sectie">
  <div class="wrap twee">
    <div class="kaart">
      <h2>Openingstijden</h2>
      <p>Telefoon en balie, maandag tot en met donderdag 8.30 tot 17.00 uur en vrijdag 8.30 tot 13.00 uur. Op dinsdagavond is de balie van Burgerzaken open van 17.00 tot 19.00 uur, op afspraak.</p>
      <p><a href="contact.html">Contact, openingstijden en feestdagen</a></p>
    </div>
    <div class="kaart nood">
      <h2>Hulp nodig bij nood?</h2>
      <p>Is er direct gevaar? Bel dan altijd 112.</p>
      <p><a href="hulp-bij-nood.html">Andere nummers voor hulp bij nood</a></p>
    </div>
  </div>
</section>"""
    return pagina("Home", "index", inhoud, kruimel=False)


def main():
    tekst = BRON.read_text(encoding="utf-8")
    delen = re.split(r"^## (.+)$", tekst, flags=re.M)
    hoofdstukken = [(delen[i].strip(), delen[i + 1]) for i in range(1, len(delen), 2)]
    hoofdstukken = [(t, b) for t, b in hoofdstukken if t not in OVERSLAAN]

    titels = {t: slug(t) for t, _ in hoofdstukken}
    titels.update(ALIASSEN)
    titels_per_slug = {slug(t): t for t, _ in hoofdstukken}

    for oud in ROOT.glob("*.html"):
        oud.unlink()
    for titel, body in hoofdstukken:
        s = slug(titel)
        inhoud = f"<h1>{html.escape(titel)}</h1>\n" + blokken(body.splitlines(), titels, s)
        zij = pien_blok("h2") + zie_ook(s, titels_per_slug)
        (ROOT / f"{s}.html").write_text(pagina(titel, s, inhoud, zij), encoding="utf-8")
    (ROOT / "index.html").write_text(home(titels_per_slug), encoding="utf-8")
    print(f"{len(hoofdstukken) + 1} pagina's gebouwd")


if __name__ == "__main__":
    main()
