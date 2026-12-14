import html, json, os
HERE=os.path.dirname(os.path.abspath(__file__))
OUT=os.path.join(HERE,"..","docs")
# Digistore24 product IDs (None = noch nicht angelegt)
DS=json.load(open(os.path.join(HERE,"ds24.json")))
P=[
dict(slug="paket",name="Selbstständigen-Paket",short="Alle 5 Vorlagen zum halben Preis",price="35 €",img="bundle-01.jpg",shots=[],
 eyebrow="Alle 5 Excel-Vorlagen · 50 % gespart",h1="Das komplette Paket für Kleinunternehmer und Freelancer",
 lead="Alle fünf Solovorlagen in einem Download – für 35 € statt 70 €. Preise festlegen, Rechnungen schreiben, Umsatzgrenzen im Blick behalten und die Steuererklärung vorbereiten.",
 content="Ein ZIP mit 5 Ordnern: Kleinunternehmer-Cockpit, Rechnungs-Generator, Stundensatz-Rechner, Fahrtenbuch, Anlagenverzeichnis & AfA-Rechner – jeweils Excel-Vorlage (.xlsx) plus PDF-Kurzanleitung",
 feats=[]),
dict(slug="cockpit",name="Kleinunternehmer-Cockpit",short="Umsatzgrenzen-Ampel, Einnahmen, Ausgaben, EÜR",price="19 €",img="produkt.jpg",shots=["cockpit.jpg","euer.jpg","monate.jpg"],
 eyebrow="Excel-Vorlage zum Download · für Kleinunternehmer",h1="Weißt du, wie nah du an der Umsatzgrenze bist?",
 lead="Seit 2025 endet die Kleinunternehmerregelung sofort, wenn du im laufenden Jahr 100.000 € überschreitest – und wer in einem Jahr mehr als 25.000 € Umsatz macht, ist im Folgejahr kein Kleinunternehmer mehr. Das Cockpit zeigt dir mit einer Ampel, wo du stehst, auch im Gründungsjahr. Dazu Einnahmen, Ausgaben, EÜR-Übersicht und Steuerrücklage.",
 content="5 verknüpfte Tabellenblätter: Start (Einstellungen & Anleitung), Cockpit mit Umsatzgrenzen-Ampel, EÜR-Übersicht, Einnahmen, Ausgaben",
 feats=[("Umsatzgrenzen-Ampel","Zeigt, wie viel der 100.000-€-Grenze ausgeschöpft ist, rechnet aufs Jahr hoch und warnt vor der 25.000-€-Grenze fürs Folgejahr. Mit dem Schalter „Tätigkeit in diesem Jahr begonnen“ prüft die Ampel im Gründungsjahr die 25.000-€-Grenze, die dann sofort gilt."),
 ("Einnahmen nach Zahlungsdatum","Für die Umsatzgrenzen zählt, wann das Geld eingeht. Deshalb erfasst du Einnahmen mit dem Zahlungsdatum."),
 ("Cockpit mit Monatsübersicht","Einnahmen, Ausgaben, Gewinn und kumulierter Umsatz für jeden Monat, dazu ein Diagramm."),
 ("EÜR-Übersicht","Summen nach 20 Kategorien (5 Einnahmen, 15 Ausgaben) – die Grundlage für die Anlage EÜR in ELSTER."),
 ("Steuerrücklage","Berechnet, welchen Anteil deines Gewinns du für die Steuer zurücklegen solltest.")]),
dict(slug="rechnung",name="Rechnungs-Generator",short="Rechnungen mit Pflichtangaben, offene Posten, Zahlungserinnerung",price="15 €",img="rechnung-01.jpg",shots=["rechnung-02.jpg","rechnung-03.jpg"],
 eyebrow="Excel-Vorlage zum Download · für Kleinunternehmer",h1="Rechnungen mit allen Pflichtangaben nach § 34a UStDV – und immer wissen, wer noch zahlen muss",
 lead="Der Rechnungs-Generator erstellt Rechnungen mit allen Pflichtangaben für Kleinunternehmer und dem Hinweis „Steuerfreie Kleinunternehmerleistung gemäß § 19 Abs. 1 UStG.“, zeigt die nächste freie Rechnungsnummer an, markiert doppelte und behält deine offenen Rechnungen im Blick. Für Säumige gibt es eine fertige Zahlungserinnerung.",
 content="6 Tabellenblätter: Start, Kunden, Rechnungsbuch, Positionen, Rechnung (druckfertig), Zahlungserinnerung",
 feats=[("Alle Pflichtangaben","Nach § 34a UStDV für Kleinunternehmer inklusive Hinweis „Steuerfreie Kleinunternehmerleistung gemäß § 19 Abs. 1 UStG.“ – plus Rechnungsnummer und Leistungszeitraum."),
 ("Rechnungsnummern im Blick","Die nächste freie Nummer wird angezeigt, doppelte Nummern werden markiert."),
 ("Rechnungsbuch","Status Offen, Überfällig oder Bezahlt automatisch – mit Summe der offenen Posten."),
 ("Zahlungserinnerung","Überfällige Rechnung auswählen – der freundliche Brief mit neuer Frist ist fertig.")]),
dict(slug="stundensatz",name="Stundensatz-Rechner",short="Was du verlangen musst, damit es reicht",price="12 €",img="stundensatz-01.jpg",shots=["stundensatz-02.jpg","stundensatz-03.jpg"],
 eyebrow="Excel-Vorlage zum Download · für Selbstständige",h1="Was musst du pro Stunde verlangen?",
 lead="Viele Selbstständige rechnen zu niedrig, weil sie Krankenversicherung, Altersvorsorge, Urlaub, Krankheit und unbezahlte Arbeitszeit vergessen. Der Stundensatz-Rechner nimmt alles mit und zeigt dir deinen realistischen Stunden- und Tagessatz.",
 content="4 Tabellenblätter: Start, Rechner, Szenarien, Projekt-Kalkulation",
 feats=[("Realistischer Stundensatz","Mit Versicherungen, Altersvorsorge, Betriebskosten, Steuern und Puffer."),
 ("Gesetzlich oder privat versichert","Krankenversicherung wählbar: Bei gesetzlicher KV wird der Beitrag automatisch aus dem Gewinn berechnet, bei privater KV trägst du deinen Monatsbeitrag ein."),
 ("Echte Arbeitszeit","Urlaub, Feiertage, Krankheit, Fortbildung und der Anteil abrechenbarer Stunden."),
 ("Wohin dein Geld geht","Aufschlüsselung jeder Stunde – du siehst, warum der Satz so hoch sein muss."),
 ("Szenarien & Angebote","Stundensatz für verschiedene Ziele vergleichen und Projektpreise kalkulieren.")]),
dict(slug="fahrtenbuch",name="Fahrtenbuch & Fahrtkosten-Rechner",short="Fahrtkosten-Nachweis fürs Privatfahrzeug, Sätze 2026",price="12 €",img="fahrten-01.jpg",shots=["fahrten-02.jpg","fahrten-03.jpg"],
 eyebrow="Excel-Vorlage zum Download · Stand 2026",h1="Jede betriebliche Fahrt zählt – wenn du sie sauber aufschreibst",
 lead="Mit dem Privatauto zum Kunden oder ins Büro? Die Vorlage ist ein Fahrtkosten-Nachweis für betriebliche Fahrten mit deinem Privatfahrzeug: Sie erfasst alle nötigen Angaben, rechnet mit 0,30 € pro km für betriebliche Fahrten und der Entfernungspauschale von 0,38 € je vollem Entfernungskilometer und warnt bei Lücken im km-Stand. Sie ist kein Fahrtenbuch für Firmenwagen als Alternative zur 1-%-Regel. Gilt nur, solange du das Fahrzeug höchstens zu 50 % betrieblich nutzt – darüber gehört es zum Betriebsvermögen.",
 content="3 Tabellenblätter: Start (Einstellungen), Fahrten, Auswertung",
 feats=[("Alle Angaben","Datum, Start, Ziel, Zweck, km-Stand und Kennzeichen."),
 ("Richtige Sätze 2026","0,30 €/km für betriebliche Fahrten, 0,38 € Entfernungspauschale für volle Kilometer – automatisch nur einmal pro Tag."),
 ("Privatfahrzeug, nicht Firmenwagen","Für Fahrzeuge im Privatvermögen. Bei mehr als 50 % betrieblicher Nutzung gehört das Fahrzeug zum Betriebsvermögen – dann gelten die tatsächlichen Kosten statt der Pauschalen."),
 ("Automatische Prüfung","Warnt bei Lücken zum letzten km-Stand und unlogischen Werten."),
 ("Fertig für die EÜR","Monatsübersicht und Gesamtbetrag der Fahrtkosten.")]),
dict(slug="afa",name="Anlagenverzeichnis & AfA-Rechner",short="Sofort absetzen oder abschreiben?",price="12 €",img="afa-01.jpg",shots=["afa-02.jpg","afa-03.jpg"],
 eyebrow="Excel-Vorlage zum Download · Stand 2026",h1="Sofort absetzen oder abschreiben? Die Vorlage rechnet es aus",
 lead="Laptop, Schreibtisch, Kamera: Das Anlagenverzeichnis ordnet jede Anschaffung anhand der aktuellen Grenzen ein – Sofortabzug, GWG oder Abschreibung – und rechnet monatsgenau inklusive Restbuchwert. Den Sammelposten wählst du je Anschaffung in der Spalte »Methode« – die Übersicht prüft, ob du ihn im Jahr einheitlich nutzt. Für Kleinunternehmer prüft die Vorlage die Grenzen netto und schreibt den Bruttobetrag ab.",
 content="4 Tabellenblätter: Start, Anlagen, Übersicht, Kategorien",
 feats=[("Einordnung nach den Grenzen","Sofortabzug bis 250 €, GWG bis 800 € oder lineare AfA (Grenzen netto). Den Sammelposten wählst du je Anschaffung in der Spalte »Methode«."),
 ("Kleinunternehmer-Schalter","Grenzen werden netto geprüft, abgeschrieben wird der Bruttobetrag, weil Kleinunternehmer keine Vorsteuer abziehen (§ 9b EStG)."),
 ("1-Jahres-Regel","Für Computerhardware und Software (BMF-Schreiben vom 22.02.2022)."),
 ("Monatsgenaue AfA","Abschreibung und Restbuchwert zum 31.12. für jedes Wirtschaftsgut."),
 ("Prüfungen","Warnt bei unzulässigem Sammelposten oder fehlender Nutzungsdauer.")]),
]
BY={p["slug"]:p for p in P}
def buy(p,cls="btn",label=None):
    pid=DS.get(p["slug"])
    if pid: return f'<a class="{cls}" href="https://www.checkout-ds24.com/product/{pid}">{label or "Jetzt kaufen – "+p["price"]}</a>'
    return f'<span class="{cls} soon" aria-disabled="true">Bald verfügbar</span>'
CSS=open(os.path.join(HERE,"style.css")).read()
open(os.path.join(OUT,"style.css"),"w").write(CSS)
import re as _re_img
def _webp_variants():
    # WebP-Varianten (1000 und 500 px) der Produktbilder; ohne Pillow (z. B. im Feed-Workflow) wird nur verlinkt, was schon existiert
    try:
        from PIL import Image as _I
    except Exception:
        return
    d=os.path.join(OUT,"img")
    for f in os.listdir(d):
        if not f.endswith(".jpg"): continue
        src=os.path.join(d,f); b=src[:-4]
        for suf,w in (("",1000),("-500",500)):
            dst=b+suf+".webp"
            if os.path.exists(dst) and os.path.getmtime(dst)>=os.path.getmtime(src): continue
            im=_I.open(src).convert("RGB"); im.thumbnail((w,w)); im.save(dst,"WEBP",quality=80,method=6)
_webp_variants()
def _pic(h):
    def r(m):
        tag,name=m.group(0),m.group(1)
        if not (os.path.exists(os.path.join(OUT,"img",name+".webp")) and os.path.exists(os.path.join(OUT,"img",name+"-500.webp"))): return tag
        sizes="(max-width:640px) 100vw, 460px" if "heroimg" in tag else "(max-width:640px) 100vw, 360px"
        return f'<picture><source type="image/webp" srcset="img/{name}-500.webp 500w, img/{name}.webp 1000w" sizes="{sizes}">{tag}</picture>'
    return _re_img.sub(r'<img [^>]*src="img/([\w-]+)\.jpg"[^>]*>',r,h)
def page(title,desc,body,path,head=""):
    h=f"""<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="stylesheet" href="style.css">
<link rel="canonical" href="https://solovorlagen.de/{"" if path=="index.html" else path}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="https://solovorlagen.de/{"" if path=="index.html" else path}">
<meta property="og:locale" content="de_DE">
<meta name="p:domain_verify" content="6619a1c3e96181cb258971813ee2eca4"/>
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="icon" href="favicon-48.png" sizes="48x48" type="image/png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<meta property="og:image" content="https://solovorlagen.de/img/bundle-01.jpg">
<meta name="theme-color" content="#1F3A5F">
{head}
</head>
<body>
<header><div class="wrap">
<a class="brand" href="index.html" aria-label="Solovorlagen – Startseite"><svg class="mark" viewBox="0 0 64 64" aria-hidden="true"><rect width="64" height="64" rx="14" fill="#1F3A5F"/><rect x="9" y="9" width="46" height="46" rx="10" fill="#F6F7F4"/><text x="27" y="46" text-anchor="middle" font-family="Georgia,serif" font-weight="700" font-size="36" fill="#1F3A5F">S</text><circle cx="46" cy="20" r="4" fill="#2E7D6B"/><circle cx="46" cy="32" r="4" fill="#E0A800"/><circle cx="46" cy="44" r="4" fill="#B02A37"/></svg><span class="serif">Solovorlagen</span></a>
<nav aria-label="Hauptnavigation"><a href="index.html#vorlagen">Vorlagen</a><a href="rechner.html">Rechner</a><a href="ratgeber.html">Ratgeber</a><a class="navbuy" href="paket.html">Paket für 35 €</a></nav>
</div></header>
<main>
{body}
</main>
<footer><div class="wrap">
<div class="fbrand"><a class="brand" href="index.html"><svg class="mark" viewBox="0 0 64 64" aria-hidden="true"><rect width="64" height="64" rx="14" fill="#1F3A5F"/><rect x="9" y="9" width="46" height="46" rx="10" fill="#F6F7F4"/><text x="27" y="46" text-anchor="middle" font-family="Georgia,serif" font-weight="700" font-size="36" fill="#1F3A5F">S</text><circle cx="46" cy="20" r="4" fill="#2E7D6B"/><circle cx="46" cy="32" r="4" fill="#E0A800"/><circle cx="46" cy="44" r="4" fill="#B02A37"/></svg><span class="serif">Solovorlagen</span></a>
<p>Excel-Vorlagen und kostenlose Rechner für Kleinunternehmer und Freelancer in Deutschland. Stand 2026.</p></div>
<nav aria-label="Fußzeile"><a href="index.html#vorlagen">Vorlagen</a><a href="paket.html">Paket</a><a href="rechner.html">Kostenlose Rechner</a><a href="ratgeber.html">Ratgeber</a><a href="impressum.html">Impressum</a><a href="datenschutz.html">Datenschutz</a><a href="mailto:hallo@solovorlagen.de">hallo@solovorlagen.de</a></nav>
<p class="copy">© 2026 Solovorlagen · Felix Merklinger-Lötzsch</p>
</div></footer>
</body>
</html>
"""
    open(os.path.join(OUT,path),"w").write(_pic(h))
FAQ="""<section class="band" id="fragen"><div class="wrap faq">
<h2 class="serif">Häufige Fragen</h2>
<h3>Wie bekomme ich die Datei?</h3><p>Direkt nach der Zahlung über den Download-Link auf der Bestätigungsseite und zusätzlich per E-Mail von Digistore24.</p>
<h3>Funktioniert das mit Google Sheets oder auf dem Mac?</h3><p>Ja. Die Vorlagen sind normale Excel-Dateien (.xlsx) und laufen in Microsoft Excel (Windows und Mac), Google Sheets und LibreOffice.</p>
<h3>Ersetzen die Vorlagen eine Steuerberatung?</h3><p>Nein. Sie verschaffen dir Überblick und nehmen dir Rechnerei ab. Bei Fragen zu deiner persönlichen Situation hilft eine Steuerberatung. Excel-Tabellen sind nicht GoBD-zertifiziert.</p>
<h3>Auf welchem Stand sind die Regeln?</h3><p>Stand 2026. Grenzwerte und Sätze stehen jeweils in eigenen Feldern und lassen sich bei Gesetzesänderungen anpassen.</p>
<h3>Ich habe eine Frage.</h3><p>Schreib an <a href="mailto:hallo@solovorlagen.de">hallo@solovorlagen.de</a>.</p>
</div></section>"""
def card(p):
    return f"""<a class="pcard" href="{p['slug']}.html"><img src="img/{p['img']}" width="1000" height="1000" alt="Produktbild {html.escape(p['name'])}" loading="lazy">
<div class="pbody"><h3>{html.escape(p['name'])}</h3><p>{html.escape(p['short'])}</p><div class="prow"><span class="price">{p['price']}</span><span class="more">Ansehen</span></div></div></a>"""
# ---- index
singles=[p for p in P if p["slug"]!="paket"]
idx=f"""<section class="banner"><picture class="bphoto"><source type="image/webp" srcset="img/foto/hero-800.webp 800w, img/foto/hero-1600.webp 1600w" sizes="100vw"><img src="img/foto/hero.jpg" width="1600" height="1200" alt="Selbstständiger am Schreibtisch im Homeoffice" fetchpriority="high"></picture><div class="wrap bwrap">
<div class="btext">
<h1 class="serif">Klare Zahlen für Solo-Selbst&shy;ständige</h1>
<p class="lead">Excel-Vorlagen und kostenlose Rechner für Kleinunternehmer und Freelancer in Deutschland: Umsatzgrenzen, Rechnungen, Stundensatz, Fahrtkosten und Abschreibungen – nach den Regeln von 2026.</p>
<div class="cta2"><a class="btn" href="#vorlagen">Vorlagen ansehen</a><a class="btn ghost" href="rechner.html">Kostenlose Rechner</a></div>
<ul class="facts"><li>Einmal kaufen, kein Abo</li><li>Download sofort nach der Zahlung</li><li>Excel, Google Sheets, LibreOffice</li></ul>
</div>
<div class="ampel" aria-labelledby="amh">
<div class="sheet-head" aria-hidden="true"><span></span><span>A</span><span>B</span><span>C</span></div>
<div class="sheet">
<p id="amh" class="amh">Wie nah bist du an der Kleinunternehmergrenze?</p>
<label for="amr">Dein Umsatz 2026 bisher</label>
<div class="amrow"><input type="range" id="amr" min="0" max="110000" step="500" value="21500" aria-describedby="amout"><output id="amv" for="amr">21.500 €</output></div>
<div class="lights" aria-hidden="true"><i class="lg"></i><i class="ly"></i><i class="lr"></i></div>
<p id="amout" class="amout" aria-live="polite"></p>
<p class="amnote">Vereinfacht: angenommen, dein Vorjahresumsatz lag bei höchstens 25.000 € und du hast nicht erst dieses Jahr gegründet (dann gilt schon 25.000 €). <a href="grenzen-check.html">Genau prüfen im Grenzen-Check</a></p>
</div>
</div>
</div></section>
<script>
(function(){{var r=document.getElementById('amr'),v=document.getElementById('amv'),o=document.getElementById('amout'),L=document.querySelector('.lights');
function f(n){{return n.toLocaleString('de-DE')+' €'}}
function u(){{var n=+r.value;v.textContent=f(n);var c,t;
 if(n>100000){{c='r';t='Über 100.000 €: Die Kleinunternehmerregelung endet sofort.'}}
 else if(n>25000){{c='y';t='Dieses Jahr noch Kleinunternehmer – aber über 25.000 € bist du es im nächsten Jahr nicht mehr.'}}
 else if(n>=20000){{c='y';t='Noch '+f(25000-n)+' bis zur 25.000-€-Grenze fürs nächste Jahr.'}}
 else{{c='g';t='Im grünen Bereich – noch '+f(25000-n)+' bis zur 25.000-€-Grenze.'}}
 L.className='lights on-'+c;o.textContent=t;r.style.setProperty('--p',(n/110000*100)+'%')}}
r.addEventListener('input',u);u()}})();
</script>
<section class="rechnerband"><div class="wrap">
<h2 class="serif">Kostenlose Rechner</h2>
<ul class="rlist">
<li><a href="grenzen-check.html"><b>Umsatzgrenzen-Check</b><span>Bin ich 2026 und im nächsten Jahr noch Kleinunternehmer?</span></a></li>
<li><a href="rechnungstext-kleinunternehmer.html"><b>Rechnungstext-Generator</b><span>Hinweis nach § 19 UStG und alle Pflichtangaben prüfen</span></a></li>
<li><a href="gwg-rechner.html"><b>GWG-Rechner</b><span>Sofort absetzen oder abschreiben?</span></a></li>
<li><a href="fahrtkosten-rechner.html"><b>Fahrtkosten-Rechner</b><span>0,30 € je km und Entfernungspauschale 2026</span></a></li>
</ul>
</div></section>
<section class="band" id="vorlagen"><div class="wrap">
<h2 class="serif">Die Vorlagen</h2>
<p class="sub2">Jede Vorlage löst ein konkretes Problem – und rechnet das Wichtigste automatisch.</p>
<div class="pgrid">{''.join(card(p) for p in singles)}
<a class="pcard pbundle" href="paket.html"><div class="pbody"><p class="eyebrow" style="color:#cfe0f0">Alle 5 zusammen</p><h3 style="color:#fff;font-size:24px;hyphens:auto;overflow-wrap:break-word">Selbstständigen-Paket</h3>
<p style="color:#dbe6f0">Alle Vorlagen in einem Download – du sparst die Hälfte.</p><div class="prow"><span class="price" style="color:#fff">35 € <s style="font-size:16px;opacity:.7">70 €</s></span><span class="more" style="color:#fff">Ansehen</span></div></div></a>
</div></div></section>
<section class="about"><div class="wrap duo">
<div class="duo-img"><picture><source type="image/webp" srcset="img/foto/laptop-800.webp 800w, img/foto/laptop-1600.webp 1600w" sizes="(max-width:800px) 100vw, 540px"><img src="img/foto/laptop.jpg" width="1600" height="1068" alt="Mann arbeitet am Laptop an einem Holztisch" loading="lazy"></picture></div>
<div class="duo-txt"><h2 class="serif">Für Leute, die allein arbeiten</h2>
<p>Wer solo selbstständig ist, macht die Zahlen nebenbei: abends die Rechnung, am Monatsende die Belege, im Frühjahr die Steuererklärung. Die Vorlagen nehmen dir die Rechnerei ab und zeigen, worauf es nach den Regeln von 2026 ankommt.</p>
<p>Solovorlagen ist ein kleines Angebot von Felix Merklinger-Lötzsch aus Aßlar in Hessen. Grenzwerte und Sätze stützen sich auf Gesetzestexte und Schreiben des Bundesfinanzministeriums; die Quellen stehen in den Ratgebern.</p>
<h3>Warum Solovorlagen?</h3>
<ol class="why">
<li><b>Echte Probleme</b> Jede Vorlage beantwortet eine Frage, die sich Selbstständige wirklich stellen – vom Stundensatz bis zur Abschreibung.</li>
<li><b>Sofort einsatzbereit</b> Gelbe Felder ausfüllen, fertig. Jede Vorlage hat ein Startblatt mit Anleitung und Beispielwerten.</li>
<li><b>Kein Abo</b> Einmal kaufen, dauerhaft nutzen. Deine Daten bleiben in deiner eigenen Datei.</li>
</ol></div>
</div></section>
{FAQ}"""
page("Solovorlagen – Excel-Vorlagen für Selbstständige & Kleinunternehmer","Excel-Vorlagen für Kleinunternehmer und Freelancer: Umsatzgrenzen-Ampel, Rechnungs-Generator, Stundensatz-Rechner, Fahrtenbuch, AfA-Rechner. Sofort-Download, kein Abo.",idx,"index.html")
# ---- product pages
for p in P:
    rows=[("Produkt",p["name"]+" – Excel-Vorlage" if p["slug"]!="paket" else "Selbstständigen-Paket – 5 Excel-Vorlagen"),
          ("Art","Digitales Produkt zum Herunterladen. Kein Versand, keine Software-Installation, kein Abo."),
          ("Format","ZIP-Datei mit Excel-Vorlage (.xlsx) und PDF-Kurzanleitung, Sprache Deutsch. Läuft in Microsoft Excel, Google Sheets und LibreOffice." if p["slug"]!="paket" else "ZIP-Datei mit 5 Ordnern, jeweils Excel-Vorlage (.xlsx) und PDF-Kurzanleitung. Sprache Deutsch."),
          ("Inhalt",p["content"]),("Lieferung","Download-Link sofort nach der Zahlung, zusätzlich per E-Mail von Digistore24"),
          ("Preis",f"<strong>{p['price']} einmalig</strong>"+(" (statt 70 € einzeln)" if p["slug"]=="paket" else "")),
          ("Für wen","Selbstständige, Freelancer und Kleinunternehmer in Deutschland")]
    tbl="".join(f"<tr><th>{k}</th><td>{v if k=='Preis' else html.escape(v)}</td></tr>" for k,v in rows)
    shots="".join(f'<img src="img/{s}" width="1000" height="1000" alt="Beispielansicht {html.escape(p["name"])}" loading="lazy">' for s in p["shots"])
    feats="".join(f'<div class="feat"><h3>{html.escape(t)}</h3><p>{html.escape(d)}</p></div>' for t,d in p["feats"])
    extra=""
    if p["slug"]=="paket":
        extra='<section><div class="wrap"><h2 class="serif">Im Paket enthalten</h2><div class="pgrid">'+"".join(card(q) for q in singles)+'</div><p class="note" style="margin-top:16px">Einzeln zusammen 70 € – im Paket 35 €.</p></div></section>'
    body=f"""<div class="wrap hero">
<div>
<p class="eyebrow">{html.escape(p['eyebrow'])}</p>
<h1 class="serif">{html.escape(p['h1'])}</h1>
<p class="lead">{html.escape(p['lead'])}</p>
{buy(p)}
<p class="note">Digitales Produkt · Download-Link direkt nach dem Kauf · Einmalzahlung, kein Abo</p>
</div>
<div><img class="heroimg" src="img/{p['img']}" width="1000" height="1000" alt="Produktbild {html.escape(p['name'])}"></div>
</div>
<section class="band" id="inhalt"><div class="wrap">
<h2 class="serif">Das bekommst du</h2>
<div class="split"><div><table class="spec">{tbl}</table></div>
{f'<div class="shots">{shots}</div>' if shots else ''}</div>
{'<p class="note" style="margin-top:12px">Screenshots mit Beispieldaten.</p>' if shots else ''}
</div></section>
{f'<section id="funktionen"><div class="wrap"><h2 class="serif">Was die Vorlage kann</h2><div class="grid2">{feats}</div></div></section>' if feats else ''}
{extra}
{FAQ}
<section id="kaufen" class="band"><div class="wrap buy">
<h2 class="serif">{html.escape(p['name'])} kaufen</h2>
<p class="sub2">Digitaler Download · sofort nach der Zahlung verfügbar</p>
<div class="price-big serif">{p['price']}</div>
{buy(p,"btn btn-lg","Jetzt kaufen")}
<p class="note">Sichere Zahlung und Rechnung über Digistore24. Preis inkl. gesetzlicher MwSt., sofern anfallend.</p>
{'' if p['slug']=='paket' else '<p class="note"><a href="paket.html">Alle 5 Vorlagen im Paket für 35 € statt 70 €</a></p>'}
</div></section>"""
    md=p["lead"] if len(p["lead"])<=158 else p["lead"][:155].rsplit(" ",1)[0]+" …"
    page(f"{p['name']} – Excel-Vorlage | Solovorlagen",md,body,f"{p['slug']}.html")
print("ok", DS)

exec(open(os.path.join(HERE,"content.py")).read())
