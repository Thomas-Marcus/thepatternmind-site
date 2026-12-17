#!/usr/bin/env python3
"""Erzeugt index.html, energie.html und finance.html im CI V1.9."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

NAV = [
    ("index.html", "Start", "m-core", "core"),
    ("dialog.html", "The Pattern Dialog", "m-dialog", "dialog"),
    ("energie.html", "TPM Energy", "m-energy", "energy"),
    ("finance.html", "TPM Finance", "m-finance", "finance"),
    ("arbeitsproben.html", "Arbeitsproben", "m-core", "arbeitsproben"),
    ("index.html#profil", "Profil", "", "profil"),
    ("#kontakt", "Kontakt", "", "kontakt"),
]

def head(title, desc, canonical):
    return f"""<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="color-scheme" content="dark">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="author" content="Thomas Marcus Köhler">
<meta name="robots" content="index, follow">
<link rel="canonical" href="https://thepatternmind.de/{canonical}">
<meta property="og:type" content="website">
<meta property="og:locale" content="de_DE">
<meta property="og:site_name" content="THE PATTERN MIND">
<meta property="og:url" content="https://thepatternmind.de/{canonical}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://thepatternmind.de/og-image.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="assets/img/favicon.png">
<link rel="stylesheet" href="assets/tpm.css?v=20261209-1230">
<script src="assets/stats.js" defer></script>
</head>
"""

def header(active):
    items = []
    for href, label, cls, key in NAV:
        cur = ' aria-current="page"' if key == active else ""
        c = f' class="{cls}"' if cls else ""
        items.append(f'<li><a{c} href="{href}"{cur}>{label}</a></li>')
    return f"""<body class="p-{active}">
<a class="skip" href="#inhalt">Zum Inhalt springen</a>
<header class="topbar">
  <div class="container">
    <a class="brand" href="index.html" aria-label="THE PATTERN MIND, zur Startseite">
      <img class="emblem-klein" src="assets/img/emblem-rund-96.png" alt="" width="96" height="96">
      <div><strong>THE PATTERN MIND</strong><span>PATTERN REVEALS GROWTH</span></div>
    </a>
    <nav class="haupt" aria-label="Hauptnavigation">
      <ul>{''.join(items)}</ul>
    </nav>
  </div>
</header>
<main id="inhalt">
"""

BEREICHE = """<div class="bereiche" aria-label="Bereiche">
  <a href="dialog.html" style="--m:var(--dialog)">THE PATTERN DIALOG</a><span class="sep" aria-hidden="true"></span>
  <a href="energie.html" style="--m:var(--energy)">TPM ENERGY</a><span class="sep" aria-hidden="true"></span>
  <a href="finance.html" style="--m:var(--finance)">TPM FINANCE</a>
</div>"""

def logo_block():
    return """<div class="logo logo-rund">
      <img src="assets/img/emblem-rund.webp" alt="Logo THE PATTERN MIND: goldener Hirschkopf mit vernetztem Geweih, Schriftzug THE PATTERN MIND und Claim Pattern reveals Growth" width="480" height="480">
    </div>"""

def hirsch_block():
    """Unterseiten: nur der Hirsch im festgelegten Gold, ohne Medaillon und Wortmarke."""
    return """<div class="logo-hirsch">
      <img src="assets/img/signet-gold.png" alt="Goldener Hirsch mit vernetztem Geweih, Signet von THE PATTERN MIND" width="720" height="435">
    </div>"""

HIRSCH_KLEIN = '<img class="hirsch-klein" src="assets/img/signet-gold-128.png" alt="" width="128" height="77">'
EMBLEM_KLEIN = '<img class="emblem-klein" src="assets/img/emblem-rund-96.png" alt="" width="96" height="96">'

KONTAKT_TEXTE = {
    "arbeitsproben": "Sie möchten über Prozesse, Requirements Engineering oder Operations-Daten sprechen? Auf den Austausch freue ich mich.",
    "core": "Sie möchten sich über meine Analysen, Methoden oder mögliche gemeinsame Projekte austauschen? Ich freue mich auf Ihre Nachricht.",
    "energy": "Sie arbeiten an Flexibilität, Systemstabilität oder wirtschaftlichen Infrastrukturentscheidungen? Ich freue mich auf den fachlichen Austausch.",
    "finance": "Sie beschäftigen sich mit Beratungsqualität, evidenzbasierten Entscheidungen oder Prozessverbesserung in Finanzdienstleistungen? Lassen Sie uns über konkrete Fragestellungen sprechen.",
}

KONTAKT = """<section class="kontakt" id="kontakt">
  <div class="container kontakt-grid">
   <div>
    <p class="rubrik">Kontakt</p>
    <h2>Lassen Sie uns sprechen.</h2>
    <p class="lead">{kontakt_text}</p>
    <a class="mail" href="mailto:thomas.koehler@thepatternmind.de">thomas.koehler@thepatternmind.de</a>
    <div class="profile">
      <a href="https://www.linkedin.com/in/thomasmarcuskoehler">LinkedIn</a>
      <a href="https://orcid.org/0009-0006-1808-3141">ORCID</a>
      <a href="https://github.com/Thomas-Marcus">GitHub</a>
    </div>
   </div>
   <figure class="kontakt-foto"><img src="assets/img/augustusplatz.webp" alt="Thomas Marcus Köhler am Abend auf dem Augustusplatz in Leipzig" width="640" height="640"></figure>
  </div>
</section>
"""

FOOTER = """</main>
<footer>
  <div class="container">
    <div class="hirsch"><img class="emblem-klein" src="assets/img/emblem-rund-96.png" alt="" width="96" height="96"><span>© 2026 Thomas Marcus Köhler · THE PATTERN MIND</span></div>
    <nav aria-label="Rechtliches"><a href="impressum.html">Impressum</a><a href="datenschutz.html">Datenschutz</a></nav>
  </div>
</footer>
<dialog id="grafik-gross" class="grafik-gross" aria-label="Vergrößerte Grafik">
  <button type="button" class="grafik-schliessen" aria-label="Schließen">×</button>
  <img src="" alt="">
</dialog>
<script>
(function () {
  var d = document.getElementById('grafik-gross');
  if (!d || !d.showModal) return;
  var bild = d.querySelector('img');
  document.querySelectorAll('.projekt-diagramm').forEach(function (b) {
    b.addEventListener('click', function () {
      var q = b.querySelector('img');
      bild.src = q.currentSrc || q.src; bild.alt = q.alt;
      d.showModal();
    });
  });
  d.querySelector('.grafik-schliessen').addEventListener('click', function () { d.close(); });
  d.addEventListener('click', function (e) { if (e.target === d) d.close(); });
  document.querySelectorAll('[data-dialog]').forEach(function (b) {
    var z = document.getElementById(b.getAttribute('data-dialog'));
    if (!z) return;
    b.addEventListener('click', function () { z.showModal(); });
    z.querySelector('.grafik-schliessen').addEventListener('click', function () { z.close(); });
    z.addEventListener('click', function (e) { if (e.target === z) z.close(); });
  });
})();
</script>
</body>
</html>
"""

def page(active, title, desc, canonical, body):
    html = head(title, desc, canonical) + header(active) + body + KONTAKT.format(kontakt_text=KONTAKT_TEXTE[active]) + FOOTER
    if active != "core":  # vollständiges Logo nur auf der Startseite
        html = html.replace(EMBLEM_KLEIN, HIRSCH_KLEIN)
    if active == "energy":  # TPM ENERGY: Hirsch in der Energy-Farbe aus dem CI (Variante B)
        html = html.replace("assets/img/signet-gold-128.png", "assets/img/signet-energy-128.png").replace("assets/img/signet-gold.png", "assets/img/signet-energy.png")
        html = html.replace("Goldener Hirsch mit vernetztem Geweih", "Hirsch mit vernetztem Geweih in der Energy-Farbe")
    return html

# ---------------------------------------------------------------- Startseite
INDEX = f"""
<section class="hero" id="start">
  <div class="container">
    <div class="grid">
      <div>
        <p class="rubrik">THE PATTERN MIND · Decision Intelligence</p>
        <h1>Komplexe Zusammenhänge erkennen. Entscheidungen verbessern.</h1>
        <p class="sub">THE PATTERN MIND ist meine unabhängige Plattform für Forschung, Systemanalysen und die Entwicklung nachvollziehbarer Entscheidungsprozesse. Die Arbeit verbindet wirtschaftliche Erfahrung mit Datenanalyse, KI und kritischer Gegenprüfung.</p>
        <p><strong>Thomas Marcus Köhler</strong><br>Business Development · Data Analytics · AI Strategy</p>
        <p class="studie"><strong>Aktuelle Forschungsarbeit</strong><br>Das deutsche Stromsystem 2015–2025 im Vergleich. <a href="energie.html">Preprint, Daten und Code</a></p>
        <div class="buttons">
          <a class="btn btn-voll" href="#projekte">Forschung und Projekte</a>
          <a class="btn btn-linie" href="#kontakt">Fachlicher Austausch</a>
        </div>
      </div>
      {logo_block()}
    </div>
    {BEREICHE}
  </div>
</section>

<section id="projekte"><div class="container" id="arbeitsfelder">
    <div class="methodik-bruecke methodik-oben" aria-labelledby="methodik-titel">
  <h2 id="methodik-titel">Eine Methodik. Unterschiedliche Anwendungsfelder.</h2>
  <ol class="methodik-ablauf">
    <li><strong>Beobachten</strong><span>Daten, Prozesse und Feldnotizen</span></li>
    <li><strong>Einordnen</strong><span>Fakten, Hypothesen und Annahmen trennen</span></li>
    <li class="methodik-pruefung"><strong>Gegenprüfen</strong><span>Quellen, Widersprüche und Alternativen prüfen</span></li>
    <li><strong>Entscheidungs&shy;vorschlag</strong><span>Handlungsoptionen und Begründung offenlegen</span></li>
    <li class="methodik-entscheidung"><strong>Menschliche Entscheidung</strong><span>Abwägen, entscheiden und verantworten</span></li>
  </ol>
  <div class="methodik-rueckweg"><p>Bei Widerspruch zurück zur Einordnung</p></div>
</div>
    <div class="projekt-grid">
      <article class="projekt projekt-energy projekt-breit"><div class="projekt-text"><p class="rubrik projekt-marke">{HIRSCH_KLEIN}TPM ENERGY · STRATEGIE</p><h3>Energy Pattern Intelligence</h3><p>Wie werden aus verstreuten Planungen von Kommunen, Netzbetreibern und Industrie prüfbare Infrastrukturentscheidungen?</p><ul class="stichworte"><li>Modellfall: 5 Mio. € koordiniertes Infrastrukturvolumen</li><li>Gestrichelte Linie: 60.000 € Pilotkosten für 12&#8209;Wochen&#8209;Pilot</li><li>Balken: vermiedene Kosten bei 0,5 %, 2 % und 5 %</li><li>Zahl über dem Balken: Nettoeffekt nach Pilotkosten</li><li>Break-even ab 1,2 % vermiedener Kosten</li></ul><a href="energie.html#strategiepapier">Zu TPM Energy · Strategiepapier</a></div><button type="button" class="projekt-diagramm" aria-label="Grafik vergrößern"><img src="assets/img/energy-pattern-intelligence.png" width="1278" height="684" loading="lazy" decoding="async" alt="Szenariorechnung Energy Pattern Intelligence bei 5 Millionen Euro Infrastrukturvolumen und 60.000 Euro Pilotkosten. Vorsichtig, 0,5 Prozent vermiedene Kosten: minus 35.000 Euro. Basis, 2 Prozent: plus 40.000 Euro. Optimistisch, 5 Prozent: plus 190.000 Euro. Break-even bei 1,2 Prozent. Ein negativer Fall ist ausdrücklich möglich. Erst der fachliche Abgleich macht aus einer Überlagerung eine Synergie."></button></article>
      <article class="projekt projekt-energy"><p class="rubrik projekt-marke">{HIRSCH_KLEIN}TPM ENERGY</p><h3>Vom Mengenziel zur Systemfrage</h3><p>Eine Analyse des deutschen Stromsystems 2015–2025.</p><p>Wie haben sich Spitzenresiduallast und Solar-Marktwert entwickelt, und was bedeuten die Strompreise für Großbatterien?</p><p>Preprint · offene Daten und Forschungssoftware</p><button type="button" class="projekt-diagramm" aria-label="Grafik vergrößern"><img src="assets/img/solar-marktwert-2019-2025.png?v=2" width="1278" height="684" loading="lazy" decoding="async" alt="Marktwert von Solarstrom in Prozent des durchschnittlichen Börsenpreises. 2019: 92,7 %. 2022: 94,4 %. 2025: 51,6 %."></button><a href="energie.html#systemanalyse">Zur Stromsystemanalyse</a></article>
      <article class="projekt projekt-finance"><p class="rubrik projekt-marke">{HIRSCH_KLEIN}TPM FINANCE</p><h3>Entscheidungen in der Finanzberatung</h3><p>Wie lassen sich wiederkehrende Entscheidungsmuster in der Beratung nachvollziehbar und überprüfbar machen?</p><p>Anonymisierte Arbeitsprobe · modellierter Business Case</p><button type="button" class="projekt-diagramm" aria-label="Grafik vergrößern"><img src="assets/img/finance-umsatzmodell.png" width="1278" height="684" loading="lazy" decoding="async" alt="Modellrechnung zum Jahresumsatz pro Berater. 90.000 Euro Ausgangsumsatz plus 27.000 Euro aus mehr Erstabschlüssen und 10.000 Euro aus Cross-Selling ergeben 127.000 Euro."></button><a href="finance.html#arbeitsprobe">Zur FINANCE-Arbeitsprobe</a></article>
      <aside class="teaser-streifen" aria-label="Nächste Veröffentlichung"><p class="rubrik">TPM ENERGY · Nächste Veröffentlichung</p><p><strong>Energy System Resilience</strong> · Was geschieht mit der Stromversorgung unter Stress?</p><p class="teaser-status">In Arbeit · vor der Veröffentlichung rechnen unabhängige Prüfer die Kernzahlen mathematisch nach</p></aside>
      <article class="projekt"><h3 class="projekt-marke">{HIRSCH_KLEIN}ROBO</h3><p>Wie lassen sich Anforderungen, Tests und menschliche Freigaben in einem mehrstufigen Dokumentenprozess abbilden?</p><p>Umgesetzter Workflow · Prüf- und Freigabeschritte dokumentiert</p><button type="button" class="projekt-diagramm" aria-label="Grafik vergrößern"><img src="assets/img/robo-anforderung-abnahme.png" width="1278" height="684" loading="lazy" decoding="async" alt="ROBO: von der Anforderung zur Abnahme in fünf Stufen. Anforderung mit der Definition of Done als Maßstab, Spezifikation mit Entscheidungen je Stufe, Test mit synthetischen Testfällen, Abnahme jeder Stufe im Test, Live erst nach Abnahme. Echte Nutzung misst und korrigiert die Anforderungen. Beispiel: Eine bereits gebaute KI-Schnittstelle wurde zurückgenommen, weil sie Ergebnis und Kosten nicht verbesserte."></button><a href="arbeitsproben.html#robo">Zur Entwicklungsfallstudie</a></article>
      <article class="projekt"><h3 class="projekt-marke">{HIRSCH_KLEIN}Operations Intelligence</h3><p>Wie lässt sich Erfahrungswissen zu Haltepunkten, Zugängen und Laufwegen in der Zustellung für die nächste Tour nutzen?</p><p>Feldstudie · Systementwurf und Pilotplan</p><button type="button" class="projekt-diagramm" aria-label="Grafik vergrößern"><img src="assets/img/operations-nettoeffekt.png?v=2" width="1278" height="684" loading="lazy" decoding="async" alt="Modellrechnung zum Nettoeffekt des Adresskontexts M03 pro Jahr. 118.610 Euro Lohnzeitwert plus 18.870 Euro Fahrzeugkosten, abzüglich 21.965 Euro Erfassungsaufwand und 40.000 Euro für Projekt und Betrieb, ergeben 75.515 Euro. Break-even bei 2,77 Prozent Problemstopps, das Modell rechnet mit 8 Prozent. Low-Code-Regelschicht trägt den Nettoeffekt. KI klassifiziert Fahrerhinweise und erkennt Dubletten."></button><a href="arbeitsproben.html#operations-intelligence">Zur Operations-Arbeitsprobe</a></article>
    </div>
    <div class="methodik-schluss">
  <p><strong>51 % Mensch · 49 % KI</strong><br>Die KI hilft, Widersprüche und Alternativen sichtbar zu machen. Die Entscheidung und die Verantwortung liegen beim Menschen.</p>
  <p><a href="dialog.html#reiseentscheidung-titel">Am Beispiel Reisebereitschaft nachvollziehen</a></p>
  <p><a class="dialog-link" href="dialog.html">THE PATTERN DIALOG · Methode und Field Notes<img src="assets/img/signet-gold-128.png" alt="" width="24" height="14"></a></p>
</div>

  </div>
</section>


<section id="profil">
  <div class="container">
    <p class="rubrik">Persönliches Profil</p>
    <h2>Track Record: Daten, KI, Strategie und Wachstum.</h2>
    <ul class="kpis" aria-label="Track Record in Zahlen">
      <li class="kpi"><strong>25+ Jahre</strong><span>Führung, Vertrieb und Unternehmensgründung</span></li>
      <li class="kpi"><strong>18 Jahre</strong><span>Standortleitung bei MLP mit Budget- und Personalverantwortung</span></li>
      <li class="kpi"><strong>+40 %</strong><span>Teamumsatz im besten Jahr gesteigert</span></li>
      <li class="kpi kpi-link"><button type="button" class="kpi-knopf" data-dialog="referenzen" aria-haspopup="dialog"><strong>220.000 DM</strong><span>vom Kunden bestätigte jährliche Einsparung (Gondrom)</span><span class="kpi-hinweis">Kundenreferenzen ansehen</span></button></li>
    </ul>
    <dialog id="referenzen" class="referenzen-dialog" aria-labelledby="referenzen-titel">
      <button type="button" class="grafik-schliessen" aria-label="Schließen">×</button>
      <div class="referenzen-inhalt">
        <p class="rubrik">Silberhorn &amp; Köhler · 1998–2003</p>
        <h2 id="referenzen-titel">Kundenreferenzen</h2>
        <ul class="referenzliste">
          <li><strong>Gondrom GmbH &amp; Co. KG · Bindlach</strong><span>Gebäudereinigung und Stromversorgung für Firmensitz und 21 Filialen: über 220.000 DM Einsparung pro Jahr, schriftlich bestätigt</span></li>
          <li><strong>KUKA Werkzeugbau Schwarzenberg GmbH</strong><span>Energiekosten: 215.900 DM wirtschaftlicher Vorteil im Jahr 2001, davon rund 166.800 DM dauerhaft pro Jahr</span></li>
          <li><strong>Sächsische Staatsbäder GmbH · Bad Elster</strong><span>Stromlieferverträge: 139.227 DM Stromkostensenkung pro Jahr</span></li>
          <li><strong>LAMILUX Heinrich Strunz GmbH &amp; Co. KG · Rehau</strong><span>Frachtkosten und Distributionslogistik, schriftliche Referenz</span></li>
        </ul>
        <figure class="referenz-brief">
          <img src="assets/img/referenz-gondrom-2000.webp" width="1370" height="1810" loading="lazy" decoding="async" alt="Referenzschreiben der Gondrom GmbH &amp; Co. KG vom 28.02.2000 an Silberhorn &amp; Köhler: Durch die vorgeschlagenen und umgesetzten Maßnahmen zur Gebäudereinigung und Stromversorgung des Firmensitzes und der 21 Filialen wurden Einsparungen von über DM 220.000 pro Jahr erzielt, ohne Leistungsminderung.">
          <figcaption>Referenzschreiben Gondrom vom 28.02.2000 · Unterschrift und Bankverbindung geschwärzt</figcaption>
        </figure>
        <p class="referenzen-hinweis">Weitere Referenzen und Erfolgsnachweise auf Anfrage.</p>
      </div>
    </dialog>
    <div class="profil-grid">
      <div>
        <img class="foto-gross" src="assets/img/portrait-dunkel.webp" alt="Porträt von Thomas Marcus Köhler vor dunklem Hintergrund" width="640" height="800">
        <h3 class="profil-titel">Erfahrung trifft neue Perspektiven.</h3>
        <p class="zitat">Technologie beginnt mit einer Frage. Wertschöpfung beginnt mit dem Verständnis des Problems.</p>
      </div>
      <div>
        <p>Als Diplom-Betriebswirt (FH) und zertifizierter Data Analyst mit Schwerpunkt Künstliche Intelligenz verbinde ich Datenanalyse mit mehr als 25 Jahren Führung, Vertrieb und Unternehmensgründung. Dabei untersuche ich Muster in Daten, prüfe die zugrunde liegenden Annahmen und übersetze die Ergebnisse in Entscheidungsmodelle und Anforderungen für KI-gestützte Prozesse.</p>
        <p>Das Thema Energie begleitet mich seit der Liberalisierung des Strommarkts Ende der 1990er-Jahre: zuerst in der Energiekostenberatung für Unternehmen, später in Photovoltaik und Projektentwicklung, heute in eigenständiger Systemanalyse des deutschen Stromsystems.</p>
        <p>Unter THE PATTERN MIND sind meine eigenständigen Analysen zu Energie, Finanzdienstleistung, Infrastruktur und KI gebündelt. Für eine Aufgabe an der Schnittstelle von Business Development, Datenanalyse und KI-Strategie bin ich offen, insbesondere in Energie, Infrastruktur oder Finance.</p>
        <ul class="stationen" aria-label="Stationen">
          <li><h3>THE PATTERN MIND · Eigenständiges Analyse-Portfolio</h3><p>System- und Datenanalysen zu Energie, Finanzdienstleistung, Infrastruktur und KI: Energiesystemanalyse mit offenen Daten in Python, Strategiepapiere sowie Konzepte für KI-gestützte Entscheidungs- und Prozessabläufe.</p></li>
          <li><h3>KLM Projektentwicklung / ENERPARC</h3><p>Projektentwicklung Photovoltaik-Freiflächen, Flächenscouting und Projektpipeline.</p></li>
          <li><h3>Enpal · Photovoltaik-Beratung</h3><p>Über 400 Interessenten beraten, Bedarf und Wirtschaftlichkeit strukturiert analysiert und kundengerechte PV- und Energielösungen entwickelt. Umsetzungsquote über 30 Prozent.</p></li>
          <li><h3>MLP Finanzberatung SE · Standortleitung Chemnitz/Erzgebirge</h3><p>18 Jahre Führungs-, Budget- und Vertriebsverantwortung: Aufbau und Führung von Beratungsteams, mehr als 14 neue Berater ausgebildet, Teamumsatz im besten Jahr um 40 % gesteigert, durch Hochschulkooperationen im Schnitt 25 % mehr qualifizierte Leads pro Jahr.</p></li>
          <li><h3>Trust &amp; Competence · Gründungsmitglied und Finanzvorstand</h3><p>Mitgründung eines bundesweiten Beraternetzwerks mit rund 40 Firmen, mehr als zwei Jahre Finanzverantwortung.</p></li>
          <li><h3>Silberhorn &amp; Köhler · Managing Consultant und Gesellschafter</h3><p>Energie- und Kostenoptimierung für Geschäftskunden in mehr als 15 Kostenkategorien, Begleitung der Strommarktliberalisierung.</p></li>
        </ul>
      </div>
    </div>
    <div class="ausbildung">
      <div class="card"><p class="sym">HOCHSCHULABSCHLUSS</p><h3>Dipl.-Betriebswirt (FH)</h3><p>Hochschule Nürnberg Georg Simon Ohm</p></div>
      <div class="card"><p class="sym">ZERTIFIZIERUNG</p><h3>Data Analyst · Schwerpunkt KI</h3><p>Masterschool: SQL, Python, Tableau, BigQuery, dbt, ETL, KPI- und BI-Analyse.</p></div>
      <div class="card"><p class="sym">FÜHRUNG</p><h3>Offiziersausbildung</h3><p>Bundeswehr. Sprachen: Deutsch, Englisch C1.</p></div>
    </div>
  </div>
</section>

<section id="nachweise">
  <div class="container">
    <p class="rubrik">Quellen</p>
    <h2>Offene Quellen. Nachvollziehbare Arbeit.</h2>
    <ul class="nachweise">
      <li><a href="https://zenodo.org/records/24341519"><strong>DOI · Zenodo</strong><span>Studie „Vom Mengenziel zur Systemfrage“, Preprint</span></a></li>
      <li><a href="https://doi.org/10.5281/zenodo.24116810"><strong>DOI · Zenodo</strong><span>Forschungssoftware v1.0.0</span></a></li>
      <li><a href="https://github.com/Thomas-Marcus"><strong>GitHub</strong><span>Forschungslinie, Repositories und Programme von THE PATTERN MIND</span></a></li>
      <li><a href="https://github.com/Thomas-Marcus/tpm-robo"><strong>GitHub · ROBO</strong><span>Candidate Decision Intelligence – Entwicklungsfallstudie, Requirements Engineering und Software-Architektur</span></a></li>
      <li><a href="https://orcid.org/0009-0006-1808-3141"><strong>ORCID</strong><span>0009-0006-1808-3141 · wissenschaftliche Kennung</span></a></li>
    </ul>
  </div>
</section>
"""

# ---------------------------------------------------------------- Energie
ENERGIE = f"""
<section class="hero">
  <div class="container">
    <div class="grid">
      <div>
        <p class="rubrik">TPM ENERGY</p>
        <div class="balken"></div>
        <h1>Wie Systemdaten profitable Energie-Entscheidungen schaffen.</h1>
        <p class="sub">Decision Intelligence für Energie und Infrastruktur. Seit der Liberalisierung des Strommarkts Ende der 1990er-Jahre begleitet mich Energie: in der Kostenberatung für Unternehmen, in der Photovoltaik-Projektentwicklung und heute in eigenständiger Systemanalyse.</p>
        <div class="buttons">
          <a class="btn btn-voll" href="#systemanalyse">Zur Systemanalyse</a>
          <a class="btn btn-linie" href="#kontakt">Gespräch vereinbaren</a>
        </div>
      </div>
      {hirsch_block()}
    </div>
    {BEREICHE}
  </div>
</section>

<section id="systemanalyse">
  <div class="container">
    <div class="probe">
      <div>
        <p class="rubrik">01 / Systemanalyse · Offene Daten</p>
        <h3 class="titel">Vom Mengenziel zur Systemfrage</h3>
        <p><strong>Kosten- und Systemwirkungen der deutschen Stromwende 2015–2025</strong></p>
        <p>Eine eigenständige Systemanalyse des deutschen Stromsystems auf Basis von rund 96.000 Stunden offener Daten der Bundesnetzagentur. Acht Modelle untersuchen Spitzenlast, Marktwerte, Speicher, Außenhandel und ein Szenario für 2030; 42 automatische Tests sichern die Ergebnisse ab.</p>
        <div class="links">
          <a href="https://zenodo.org/records/24341519">Studie · DOI (Zenodo)</a>
          <a href="https://github.com/Thomas-Marcus/energiesystem-deutschland">GitHub-Repository</a>
          <a href="https://doi.org/10.5281/zenodo.24116810">Programme und Daten · DOI</a>
        </div>
      </div>
      <dl class="steps">
        <dt>Ausgangslage</dt><dd>Mehr erneuerbare Erzeugung verändert die zeitlichen Muster des Stromsystems. Für Fragen zu Flexibilität und Wirtschaftlichkeit reicht der Blick auf Jahresmengen nicht aus.</dd>
        <dt>Vorgehen</dt><dd>Auswertung offener Zeitreihen, acht Modelle, vier Robustheitsprüfungen und 42 automatische Tests. Daten, Programme und Ergebnisse sind dokumentiert.</dd>
        <dt>Ergebnis</dt><dd>Quantifizierte Befunde zu Spitzenresiduallast, Solar-Marktwert und Speicherwirtschaftlichkeit; öffentliches Repository und zitierfähige Fassung.</dd>
      </dl>
    </div>
    <ul class="kpis drei">
      <li class="kpi"><strong>−9,5 %</strong><span>Spitzenresiduallast 2015–2025 auf 68,3 GW gesunken, bei 81 % höherer Wind- und Solarstromerzeugung. Seit 2022 laut eigener Analyse überwiegend durch gesunkene Netzlast erklärt.</span></li>
      <li class="kpi"><strong>51,6 %</strong><span>Marktwert von Solarstrom 2025, gemessen am durchschnittlichen Börsenpreis</span></li>
      <li class="kpi"><strong>231–274 €/kWh</strong><span>Modellierte Break-even-Investitionskosten für Großbatteriespeicher (Zweistundenspeicher) auf Basis der Erlöse von 2025. Nur Day-Ahead-Handel; ohne Regelleistung, Intraday, Netzentgelte und Preiswirkung des eigenen Einsatzes.</span></li>
    </ul>
    <p class="hinweis">Die vollständige Studie „Vom Mengenziel zur Systemfrage“ (95 Seiten) ist als Preprint auf Zenodo veröffentlicht und zitierfähig.</p>
  </div>
</section>

<section id="strategie">
  <div class="container">
    <div class="probe" id="strategiepapier">
      <div>
        <p class="rubrik">02 / Strategie · Energieinfrastruktur</p>
        <h3 class="titel">Energy Pattern Intelligence</h3>
        <p>Ein eigenständiges, anbieterneutrales Strategiepapier zur KI-gestützten Infrastrukturentwicklung für die Energiewende: Netzausbau, Kommunen, Industrie sowie Daten und KI in einem gemeinsamen Entscheidungsrahmen.</p>
        <p>Die Leitthese: Nicht mehr Daten sind die Antwort, sondern die richtigen Verbindungen zwischen Daten, Erfahrung und Entscheidungen.</p>
        <div class="links">
          <a class="pdf" href="assets/downloads/Energy_Pattern_Intelligence_Projektexpose.pdf">Projektexposé (5 Seiten)</a>
          <a class="pdf" href="assets/downloads/Energy_Pattern_Intelligence_Strategieauszug.pdf">Strategieauszug (6 Seiten)</a>
        </div>
      </div>
      <dl class="steps">
        <dt>Ausgangslage</dt><dd>Netzausbau, kommunale Wärmeplanung, neue Industriebedarfe und Elektrifizierung laufen zeitlich und organisatorisch nicht synchron. Gleiche Räume werden mehrfach geplant und aufgegraben.</dd>
        <dt>Vorgehen</dt><dd>Vier Handlungsfelder: kommunale Infrastruktur, Netzanschlüsse, Netzassets und industrielle Energietransformation. Jede Aussage ist als Fakt, Hypothese, Annahme oder Entscheidungsvorschlag gekennzeichnet.</dd>
        <dt>Ergebnis</dt><dd>Ein 30-seitiges Strategiepapier mit Wertschöpfungsmodell, Wirtschaftlichkeit, Roadmap, KPI-System, Governance und Risikobetrachtung. Die Gesamtfassung stelle ich auf Anfrage vor.</dd>
      </dl>
    </div>
  </div>
</section>

<section id="erfahrung">
  <div class="container">
    <p class="rubrik">03 / Praxiserfahrung</p>
    <h2>Energieberatung und Photovoltaik-Projektentwicklung</h2>
    <ul class="liste">
      <li><strong>Silberhorn &amp; Köhler · Energiekostenberatung für Unternehmen</strong><span>Akquise und Beratung von Unternehmenskunden; Energie- und Kostenoptimierung mit Partnern unter Einbeziehung von Energieversorgern für Unternehmen, Kliniken und staatliche Einrichtungen.</span><button type="button" class="liste-link" data-dialog="sk-projekte" aria-haspopup="dialog">Projektbeispiele ansehen</button></li>
      <li><strong>KLM Projektentwicklung · Flächensicherung für Freiflächen-PV</strong><span>Mit GIS mehr als 120 Hektar potenzielle Flächen für Freiflächen-PV im Saalekreis und im Burgenlandkreis identifiziert. Die technische und wirtschaftliche Machbarkeit einschließlich der Netzanbindung geprüft. Pachtverträge mit Eigentümern verhandelt.</span></li>
      <li><strong>Enpal · Energy Solutions Consultant (2022–2023)</strong><span>Über 400 Interessenten beraten, Bedarf und Wirtschaftlichkeit strukturiert analysiert und kundengerechte PV- und Energielösungen entwickelt. Umsetzungsquote über 30 Prozent.</span></li>
    </ul>
  </div>

<dialog id="sk-projekte" class="referenzen-dialog sk-dialog" aria-labelledby="sk-titel">
  <button type="button" class="grafik-schliessen" aria-label="Schließen">×</button>
  <div class="referenzen-inhalt">
    <div class="sk-kopf">
      <img class="sk-broschuere" src="assets/img/silberhorn-koehler-broschuere.webp" width="959" height="1354" loading="lazy" decoding="async" alt="Titelseite der Firmenbroschüre von Silberhorn &amp; Köhler, Gesellschaft für Kostenmanagement mbH, mit einem modernen Bürogebäude">
      <div>
        <p class="rubrik">Silberhorn &amp; Köhler · 1998–2003</p>
        <h2 id="sk-titel">Projektbeispiele</h2>
        <p>Gesellschaft für Kostenmanagement mbH in Hof, gegründet im Oktober 1998. Geschäftsführung: Robert Silberhorn und Thomas Köhler. Schwerpunkt waren Sach- und Dienstleistungskosten von Unternehmen und Verwaltungen, von Energie über Logistik bis Gebäudereinigung. 1999 gehörte Thomas Köhler zu den Initiatoren und Gründungsmitgliedern des bundesweiten Beraternetzwerks Trust &amp; Competence und war mehr als zwei Jahre dessen Finanzvorstand. Technische Analysen und Messungen entstanden überwiegend mit Fachpartnern aus diesem Netzwerk.</p>
        <p class="sk-vorgehen">Vorgehen in jedem Mandat: Ist-Analyse der Verträge und Abrechnungen → Handlungsalternativen → Verhandlung und Umsetzung → Soll-Ist-Vergleich.</p>
      </div>
    </div>
    <article class="sk-projekt">
      <p class="rubrik">Energie · 2000–2001</p>
      <h3>KUKA Werkzeugbau Schwarzenberg</h3>
      <dl>
        <dt>Ausgangslage</dt><dd>Werkzeugbau mit rund 550 Beschäftigten. Energiekosten 1999 rund 1,22 Mio. DM, davon drei Viertel für Strom.</dd>
        <dt>Vorgehen</dt><dd>Verträge und Monatsabrechnungen ausgewertet, Kurzanalyse erstellt. Strommischpreis mit den Stadtwerken in mehreren Verhandlungsrunden von 12,53 auf 10,66 Pf/kWh gesenkt, dazu 2 % Bündelungsrabatt auf Strom, Gas und Dampf und Rückwirkung ab 01.07.2000. Wärmeversorgung anhand taggenauer Gasverbräuche und einer Energiekennlinie analysiert: Der neue zweite Kessel wurde verriegelt statt zusätzlich beim Versorger angemeldet.</dd>
        <dt>Ergebnis</dt><dd>215.900 DM wirtschaftlicher Vorteil im Jahr 2001, das sind 17,6 % der Energiekosten von 1999. Davon rund 166.800 DM dauerhaft pro Jahr aus niedrigeren Tarifen und vermiedenen Leistungskosten, dazu 49.200 DM Rückvergütung für das zweite Halbjahr 2000.</dd>
      </dl>
    </article>
    <article class="sk-projekt">
      <p class="rubrik">Energie · 1999</p>
      <h3>Sächsische Staatsbäder · Bad Elster</h3>
      <dl>
        <dt>Ausgangslage</dt><dd>Kur- und Badebetrieb mit mehreren Abnahmestellen in Bad Elster und Bad Brambach. Stromverbrauch rund 1,78 Mio. kWh, Stromkosten 394.449 DM, im Schnitt 22 Pf/kWh.</dd>
        <dt>Vorgehen</dt><dd>Abnahmestellen gebündelt und Kündigungsfristen geprüft. Angebot des Versorgers envia mit einem Wettbewerbsangebot der Volkswagen Kraftwerk GmbH verglichen und auf gleiche Laufzeit umgerechnet. Zwei Nachverhandlungen mit envia.</dd>
        <dt>Ergebnis</dt><dd>35 % niedrigere Stromkosten, im Schnitt 14 Pf/kWh: 139.227 DM pro Jahr. Dazu 12.202 DM einmalige Rückvergütung für das Badehaus.</dd>
      </dl>
    </article>
    <article class="sk-projekt">
      <p class="rubrik">Gebäudereinigung und Energie · bis 2000</p>
      <h3>Gondrom · Bindlach</h3>
      <dl>
        <dt>Ausgangslage</dt><dd>Buchhandelskette mit Firmensitz in Bindlach und 21 Filialen.</dd>
        <dt>Vorgehen</dt><dd>Kosten für Gebäudereinigung und Stromversorgung von Firmensitz und Filialen analysiert, Maßnahmen vorgeschlagen und in enger Abstimmung mit Gondrom umgesetzt.</dd>
        <dt>Ergebnis</dt><dd>Über 220.000 DM Einsparung pro Jahr ohne Leistungsminderung, vom Kunden schriftlich bestätigt.</dd>
      </dl>
    </article>
    <article class="sk-projekt">
      <p class="rubrik">Energie · 2001</p>
      <h3>Drews-Meerane GmbH · Textilveredelung</h3>
      <dl>
        <dt>Ausgangslage</dt><dd>Textilveredler mit rund 160 Beschäftigten, jährlich rund 7,9 Mio. kWh Strom und rund 50 Mio. kWh Erdgas. Wärme über zwei Dampfkessel und ein weit verzweigtes Dampfnetz.</dd>
        <dt>Vorgehen</dt><dd>Ist-Analyse für Strom und Erdgas, Angebote mehrerer Versorger eingeholt. Befund: Die Strompreise waren bereits marktgerecht, eine Einsparung wurde deshalb nicht behauptet. Nach einer Betriebsbegehung ein Energiekonzept entwickelt: Lastgangmessungen mit eigenen Messgeräten, Dampfnetz und Kessel, Abwärmenutzung, elektrisches Lastmanagement und Druckluft.</dd>
        <dt>Ergebnis</dt><dd>Auftrag zur Optimierung der Energieversorgung im Dezember 2001 mit einem Volumen von 70.000 DM, Projektstart mit Werksbegehung und Messungen.</dd>
      </dl>
    </article>
    <p class="sk-weitere">Weitere Referenzkunden: LAMILUX, MAN Plamag, WERTBAU, DRONCO und Klinikum Coburg.</p>
    <p class="referenzen-hinweis">Historische Projekte von Silberhorn &amp; Köhler. Weitere Unterlagen auf Anfrage.</p>
  </div>
</dialog>
</section>
"""

# ---------------------------------------------------------------- Finance
FINANCE = f"""
<section class="hero">
  <div class="container">
    <div class="grid">
      <div>
        <p class="rubrik">TPM FINANCE</p>
        <div class="balken"></div>
        <h1>Decision Intelligence durch evidenzbasierte Risiko- und Prozessanalyse.</h1>
        <p class="sub">From Data Intelligence to Decision Intelligence · Evidenzstufen E0–E3. Grundlage sind 18 Jahre Führung in der Finanzberatung und Finanzverantwortung in einem bundesweiten Beraternetzwerk.</p>
        <div class="buttons">
          <a class="btn btn-voll" href="#arbeitsprobe">Zur Arbeitsprobe</a>
          <a class="btn btn-linie" href="#kontakt">Gespräch vereinbaren</a>
        </div>
      </div>
      {hirsch_block()}
    </div>
    {BEREICHE}
  </div>
</section>

<section id="arbeitsprobe">
  <div class="container">
    <div class="probe">
      <div>
        <p class="rubrik">01 / Financial Services · Anonymisierte Arbeitsprobe</p>
        <h3 class="titel">Decision Pattern Mapping</h3>
        <p>Wie erkannte Kundenbedarfe in der Finanzberatung zu besserer Beratung, höherer Abschlussqualität und wirtschaftlichem Wachstum führen. Im CRM sind Einkommen, Produktbestand und Gesprächshistorie dokumentiert, die Motive hinter Entscheidungen dagegen kaum: Warum zögert jemand, warum bleibt ein Einwand offen, warum entsteht Storno?</p>
        <div class="links"><a class="pdf" href="assets/downloads/Arbeitsprobe_Decision_Pattern_Mapping_Financial_Services.pdf">Arbeitsprobe (8 Seiten)</a></div>
      </div>
      <dl class="steps">
        <dt>Evidenzkette</dt><dd>Beobachtung, Gegenprüfung, Pattern Insight, IT-Anforderung, Pilot und Wert.</dd>
        <dt>Vier getrennte Werthebel</dt><dd>Abschlussquote, Cross-Selling, Kundenbindung und Beratungseffizienz, jeweils mit eigener Baseline und ohne Doppelzählung.</dd>
        <dt>Architektur</dt><dd>Ein Decision Pattern Copilot als prüfbare Assistenzschicht über dem CRM: Regeln vor komplexer KI, Pattern Cards mit Evidenzgrad und Gegenindikator, Freigabe durch die Beraterin oder den Berater.</dd>
      </dl>
    </div>
    <ul class="kpis">
      <li class="kpi"><strong>90.000 €</strong><span>modellierter Ausgangsumsatz je Berater und Jahr</span></li>
      <li class="kpi"><strong>+30 %</strong><span>relative Steigerung der Abschlussquote (50 % auf 65 %)</span></li>
      <li class="kpi"><strong>+41,1 %</strong><span>modellierter Jahresumsatz, 127.000 € inklusive Cross-Selling</span></li>
      <li class="kpi"><strong>100 h</strong><span>Beratungszeit pro Jahr durch weniger Vor- und Nachbereitung</span></li>
    </ul>
    <p class="grundsatz">Nicht die KI entscheidet, welches Produkt verkauft wird. Sie macht überprüfbare Muster sichtbar; die Beraterin oder der Berater klärt offene Punkte und trägt die fachliche Verantwortung.</p>
    <p class="hinweis">Modellhafte Business-Case-Rechnung mit hypothetischen Werten. Keine Ist-Wirkung und keine Kundendaten.</p>
  </div>
</section>

<section id="hintergrund">
  <div class="container">
    <p class="rubrik">02 / Praxiserfahrung</p>
    <h2>Meine Erfahrung in der Finanzbranche.</h2>
    <p class="lead">Stationen aus meinem beruflichen Werdegang, auf denen meine Finance-Arbeiten aufbauen.</p>
    <ul class="liste">
      <li><strong>MLP Finanzberatung · 18 Jahre Standortleitung</strong><span>Führungs-, Budget- und Vertriebsverantwortung, mehr als 14 Berater ausgebildet, Teamumsatz im besten Jahr um 40 % gesteigert.</span></li>
      <li><strong>Trust &amp; Competence · Gründungsmitglied und Finanzvorstand</strong><span>Bundesweites Beraternetzwerk mit rund 40 Firmen, mehr als zwei Jahre Finanzverantwortung.</span></li>
      <li><strong>Silberhorn &amp; Köhler · Managing Consultant und Gesellschafter</strong><span>Gemeinkosten- und Prozesskostenmanagement in mehr als 15 Kostenkategorien, bis hin zu Treasury.</span></li>
      <li><strong>Masterschool · Zertifizierter Data Analyst, Schwerpunkt KI</strong><span>SQL, Python, BI und KPI-Analyse als Werkzeuge für nachvollziehbar gerechnete Business Cases.</span></li>
    </ul>
  </div>
</section>
"""

ARBEITSPROBEN = f"""
<section id="weitere" class="seite-oben">
  <div class="container">
    <p class="rubrik">Arbeitsproben im Detail</p>
    <h2>Prozesse, Logistik und Software.</h2>
    <div class="probe" id="operations-intelligence" style="margin-top:2rem">
      <div>
        <p class="rubrik">Logistik · Anonymisierte Arbeitsprobe</p>
        <h3 class="titel">Operations Intelligence</h3>
        <p>In der Zustellung entsteht Reibung oft erst am Stopp: Haltepunkte, Zugänge, Laufwege oder ein plausibler, aber falscher Zielort. Das Konzept eines Adresskontext-Agenten macht geprüftes Wissen verfügbar, bevor ein Fahrzeug losfährt, und lässt neue Beobachtungen der Fahrer in die nächste Tour einfließen.</p>
        <div class="links"><a class="pdf" href="assets/downloads/Arbeitsprobe_Operations_Intelligence.pdf">Arbeitsprobe (7 Seiten)</a></div>
      </div>
      <dl class="steps">
        <dt>Ausgangslage</dt><dd>Erfahrungswissen zu Haltepunkten, Innenhöfen und Eingängen bleibt bei einzelnen Fahrern; formal korrekte Adressen führen gelegentlich zum falschen Ort.</dd>
        <dt>Vorgehen</dt><dd>Feldnotizen aus einer eigenständigen Feldstudie, abgeleitete Ursachenmuster und die Spezifikation eines hybriden Agenten: Regeln und Geodaten prüfen den Zielort, KI strukturiert Fahrerhinweise, bei Konflikten entscheidet ein Mensch.</dd>
        <dt>Ergebnis</dt><dd>Sechs funktionale Anforderungen, API-Kontrakte für ein MVP, ein Datenschutz- und Governance-Konzept, eine Modellrechnung zum Zeitgewinn und ein Pilotplan.</dd>
      </dl>
    </div>
    <div class="probe" id="robo" style="margin-top:3.5rem">
      <div>
        <p class="rubrik">Requirements Engineering · Software-Architektur</p>
        <h3 class="titel">ROBO · Von der Anforderung zur Abnahme</h3>
        <p>Ein eigenes Softwareprojekt und zugleich mein Nachweis für Requirements Engineering: ein mehrstufiger Dokumenten- und Freigabeprozess, vom ersten Anforderungssatz über Spezifikation und Test bis zur Abnahme durchgezogen. Umgesetzt in Google Apps Script und Google Sheets.</p>
        <p>Methodische Grundlage ist das Zertifikat Anforderungsanalyse (Ploenzke) aus dem Studium.</p>
        <div class="links"><a href="https://github.com/Thomas-Marcus/tpm-robo">ROBO auf GitHub · Öffentliche Projekt­dokumentation</a></div>
      </div>
      <dl class="steps">
        <dt>Anforderungen</dt><dd>Eine schriftliche Definition of Done als verbindlicher Abnahmemaßstab. Funktionale Anforderungen je Stufe, dazu nicht-funktionale: höchstens drei Schritte bis zum fertigen Vorgang, höchstens drei Optionen je Entscheidung, Kostengrenzen je Vorgang, Schutz produktiver Daten.</dd>
        <dt>Vorgehen</dt><dd>Stufenplan mit dokumentierten Entscheidungen, Workflow als Zustandsautomat modelliert, getrennte Test- und Live-Umgebung, synthetische Testfälle. Jede Stufe wird im Test abgenommen, bevor sie live geht.</dd>
        <dt>Validierung</dt><dd>Anforderungen werden an der echten Nutzung gemessen und korrigiert: Eine bereits gebaute KI-Schnittstelle wurde zurückgenommen, weil sie Ergebnis und Kosten nicht verbesserte; eine zu sperrige Bedienung wurde auf Klickentscheidungen reduziert.</dd>
        <dt>Ergebnis</dt><dd>Statusführung, Priorisierung und Dokumentation; Schutzmechanismen verhindern, dass freigegebene Vorgänge unbeabsichtigt zurückgesetzt werden.</dd>
        <dt>KI-Prinzip · Gegenläufigkeit</dt><dd>Zwei unterschiedliche KI-Modelle arbeiten gegeneinander: Das eine entwirft, das andere prüft auf Fakten, Quellen und Widersprüche. Darüber liegt die feste Regelprüfung von ROBO. Das letzte Wort hat der Mensch; ohne persönliche Freigabe verlässt nichts das System.</dd>
        <dt>Zielbild</dt><dd>Vorgänge erfassen, vorbewerten und fertige Dokumente im Originaldesign erzeugen, in höchstens drei Schritten. Heute läuft die KI-Arbeit noch über einen bewussten manuellen Zwischenschritt; die direkte Anbindung folgt, sobald sie bessere Ergebnisse zu vertretbaren Kosten liefert. Langfristig entsteht daraus eine eigenständige Anwendung.</dd>
      </dl>
      <figure class="robo-ablauf" aria-labelledby="robo-ablauf-titel">
        <figcaption id="robo-ablauf-titel">ROBO · Vom Entwurf zur Freigabe</figcaption>
        <ol>
          <li><strong>Entwurf</strong><span>Ein KI-Modell erstellt den Entwurf.</span></li>
          <li><strong>Gegenprüfung</strong><span>Ein zweites Modell prüft Fakten, Quellen und Widersprüche.</span></li>
          <li><strong>Regelprüfung</strong><span>ROBO prüft nach festen Regeln.</span></li>
          <li><strong>Freigabe</strong><span>Der Mensch entscheidet, ob das Dokument das System verlässt.</span></li>
        </ol>
        <p>Die KI-Arbeit ist derzeit über einen manuellen Zwischenschritt eingebunden.</p>
        <p class="links"><a href="dialog.html#reiseentscheidung-titel"><img src="assets/img/vorschau-dialog.png" alt="" width="112" height="50" style="vertical-align: middle; margin-inline-end: .65rem; max-width: 35%; height: auto; border: 1px solid #555b66; border-radius: .3rem">Wie die Gegenprüfung funktioniert · Beispiel Reisebereitschaft</a></p>
      </figure>
    </div>
  </div>
</section>
"""

PAGES = {
    "index.html": ("core", "Thomas Marcus Köhler · THE PATTERN MIND",
                   "THE PATTERN MIND: unabhängige Forschung, Systemanalysen und Entwicklung nachvollziehbarer Entscheidungsprozesse für Energie, Infrastruktur und Finanzdienstleistungen von Thomas Marcus Köhler.", "", INDEX),
    "energie.html": ("energy", "TPM ENERGY · THE PATTERN MIND",
                     "TPM ENERGY: Systemanalyse des deutschen Stromsystems mit offenen Daten und das Strategiepapier Energy Pattern Intelligence zur KI-gestützten Infrastrukturentwicklung (AI in Energy) von Thomas Marcus Köhler.", "energie.html", ENERGIE),
    "finance.html": ("finance", "TPM FINANCE · THE PATTERN MIND",
                     "TPM FINANCE: KI-gestütztes Decision Pattern Mapping in Financial Services (AI in Financial Services), eine anonymisierte Arbeitsprobe mit gerechnetem Business Case von Thomas Marcus Köhler.", "finance.html", FINANCE),
    "arbeitsproben.html": ("arbeitsproben", "Arbeitsproben · THE PATTERN MIND", "Arbeitsproben von Thomas Marcus Köhler: ROBO, ein mehrstufiger Dokumentenprozess mit Definition of Done, Tests und menschlicher Freigabe, und Operations Intelligence, eine Feldstudie zur Zustellung mit gerechnetem Business Case.", "arbeitsproben.html", ARBEITSPROBEN),
}

import sys as _sys
_sys.path.insert(0, str(Path(__file__).parent))
from tpm_name import markiere

if __name__ == "__main__":
    for fn, (active, title, desc, canon, body) in PAGES.items():
        (ROOT / fn).write_text(markiere(page(active, title, desc, canon, body)), encoding="utf-8")
        print("geschrieben:", fn)
