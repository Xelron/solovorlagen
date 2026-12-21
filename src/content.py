# -*- coding: utf-8 -*-
# Zusatzseiten: Grenzen-Check, Ratgeber. Wird aus gen_site.py per exec ausgeführt (page, html, json, os, OUT verfügbar).
import json as _json, re as _re
STAND="15.10.2026"; ISO="2026-10-15"
AUTHOR={"@type":"Person","name":"Felix Merklinger-Lötzsch","url":"https://solovorlagen.de/impressum.html"}
PUB={"@type":"Organization","name":"Solovorlagen","url":"https://solovorlagen.de/","logo":"https://solovorlagen.de/img/logo.png"}
def ld(obj): return '<script type="application/ld+json">'+_json.dumps(obj,ensure_ascii=False)+'</script>'
def faq_ld(qas): return {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in qas]}
def _nb(x): return _re.sub(r"(\d) (€|%|Euro|Prozent)",lambda m:m.group(1)+" "+m.group(2),x.replace("§ ","§ "))
def faq_html(qas): return "".join(f"<h3>{_nb(html.escape(q))}</h3><p>{_nb(html.escape(a))}</p>" for q,a in qas)
def crumbs(items): return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":u} for i,(n,u) in enumerate(items)]}
def article_ld(headline,desc,url,iso=None):
    iso=iso or ISO
    return {"@context":"https://schema.org","@type":"Article","headline":headline,"description":desc,"inLanguage":"de-DE",
            "datePublished":iso,"dateModified":iso,"author":AUTHOR,"publisher":PUB,"mainEntityOfPage":url}
SRC_KU=[("§ 19 UStG – Gesetzestext (dejure.org)","https://dejure.org/gesetze/UStG/19.html"),
("Deutsche Handwerks Zeitung: Kleinunternehmerregelung 2025 – BMF-Anwendungsschreiben vom 18.03.2025","https://www.deutsche-handwerks-zeitung.de/kleinunternehmerregelung-2025-anwendungsschreiben-beachten-361560/"),
("finanz.de: Kleinunternehmerregelung (Stand 02.10.2026)","https://www.finanz.de/business/kleinunternehmerregelung/"),
("steuertipps.de: Wichtige Änderungen für Kleinunternehmer ab 2025","https://www.steuertipps.de/selbststaendigkeit/wichtige-aenderungen-fuer-kleinunternehmer-ab-2025"),
("§ 34a UStDV – Rechnungen von Kleinunternehmern (dejure.org)","https://dejure.org/gesetze/UStDV/34a.html"),
("BMF-Schreiben vom 18.03.2025 zur Sonderregelung für Kleinunternehmer (PDF-Kopie)","https://www.bistum-trier.de/export/sites/portal/unser-bistum/.galleries/dokumente/2025-03-18-sonderregelung-kleinunternehmer.pdf")]
def _nb(x): return _re.sub(r"(\d) (€|%|Euro|Prozent)",lambda m:m.group(1)+" "+m.group(2),x.replace("§ ","§ "))
def sources(lst): return '<ul class="src">'+"".join(f'<li><a href="{u}" rel="noopener">{_nb(html.escape(t))}</a></li>' for t,u in lst)+'</ul>'
BYLINE=f'<p class="byline">Von <a href="impressum.html">Felix Merklinger-Lötzsch</a>, Solovorlagen · Stand: <time datetime="{ISO}">{STAND}</time></p>'
DISCL='<p class="note">Dieser Ratgeber erklärt die allgemeine Rechtslage verständlich und ersetzt keine Steuerberatung. Für deine konkrete Situation wende dich an eine Steuerberatung oder dein Finanzamt.</p>'
EXTRA_CSS="""<style>
.article{max-width:760px}.article h2{margin-top:44px;font-size:clamp(24px,3.4vw,30px)}.article h3{margin-top:28px;font-size:19px}
.article p,.article li{font-size:17px;color:var(--ink)}.article li{margin-bottom:6px}
.answer{background:#fff;border:1px solid var(--line);border-left:6px solid var(--accent);border-radius:12px;padding:20px 24px;margin:24px 0}
.answer p{margin:0}.byline{font-size:14px;color:var(--soft);margin:0 0 8px}
.tbl{width:100%;border-collapse:collapse;font-size:16px;margin:16px 0;background:#fff}.tbl th{background:var(--navy);color:#fff;text-align:left;padding:10px 12px}
.tbl td{padding:10px 12px;border-bottom:1px solid var(--line);vertical-align:top}.tblwrap{overflow-x:auto}
.cta{background:var(--navy);color:#fff;border-radius:14px;padding:24px;margin:32px 0}.cta h3{color:#fff;margin:0 0 8px}.cta p{color:#dbe6f0;margin:0 0 16px}
.src{font-size:15px}@media(max-width:520px){.tbl.sm{font-size:14px}.tbl.sm th,.tbl.sm td{padding:8px 7px}}.toc{background:#fff;border:1px solid var(--line);border-radius:12px;padding:16px 24px}.toc li{font-size:16px}
.calc{background:#fff;border:1px solid var(--line);border-radius:16px;padding:24px;box-shadow:0 12px 32px rgba(31,58,95,.08)}
.calc label{display:block;font-weight:600;margin:14px 0 6px}.calc input[type=text],.calc input[type=date]{width:100%;height:54px;font-size:18px;padding:12px 14px;border:1px solid #C9D2DC;border-radius:10px;background:#FFFDF2}
.calc input[type=date]{-webkit-appearance:none;appearance:none;display:block;min-width:0;max-width:100%;line-height:1.4;text-align:left;color:inherit;font-family:inherit}
.calc input[type=date]::-webkit-date-and-time-value{text-align:left}
.calc input[type=date]::-webkit-calendar-picker-indicator{margin-left:auto}
.calc .chk{display:flex;gap:10px;align-items:center;font-weight:600;margin-top:16px}.calc .chk input{width:22px;height:22px}
.calc .hint{font-size:14px;color:var(--soft);margin:4px 0 0}
.res{margin-top:22px;display:grid;gap:12px}.light{border-radius:12px;padding:16px 18px;font-weight:600}.light small{display:block;font-weight:400;margin-top:4px;font-size:15px}
.g{background:#D4EDDA;color:#0F5132}.y{background:#FFF3CD;color:#664D03}.r{background:#F8D7DA;color:#842029}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px}.kpi{background:#EEF3F8;border-radius:10px;padding:12px}.kpi span{display:block;font-size:13px;color:var(--soft)}.kpi b{font-size:20px;color:var(--navy)}
.bar{height:14px;background:#E3E8EE;border-radius:7px;overflow:hidden}.bar i{display:block;height:100%;background:var(--accent)}
</style>"""

# ---------------- Grenzen-Check ----------------
CHECK_FAQ=[
("Wie hoch ist die Kleinunternehmergrenze 2026?","Kleinunternehmer nach § 19 UStG ist 2026, wer im Vorjahr 2025 höchstens 25.000 Euro Gesamtumsatz (netto, ohne Umsatzsteuer) hatte und im laufenden Jahr 2026 höchstens 100.000 Euro erzielt. Die Grenzen gelten seit dem 1. Januar 2025 und sind 2026 unverändert."),
("Was passiert, wenn ich im laufenden Jahr mehr als 100.000 Euro Umsatz mache?","Die Kleinunternehmerregelung endet sofort. Bereits der Umsatz, mit dem die Grenze von 100.000 Euro überschritten wird, unterliegt der Regelbesteuerung. Ab dann musst du Umsatzsteuer ausweisen und Voranmeldungen abgeben."),
("Was passiert, wenn ich mehr als 25.000 Euro Umsatz im Jahr mache?","Im laufenden Jahr bleibst du Kleinunternehmer, solange du unter 100.000 Euro bleibst. Im Folgejahr ist die Kleinunternehmerregelung dann aber nicht mehr möglich, weil der Vorjahresumsatz über 25.000 Euro lag."),
("Was gilt im Gründungsjahr?","Im Jahr der Gründung gilt die Grenze von 25.000 Euro für das laufende Jahr. Eine Hochrechnung auf ein volles Jahr findet nicht mehr statt. Wird die Grenze überschritten, ist schon dieser Umsatz regelbesteuert."),
("Zählen die Grenzen brutto oder netto?","Seit 2025 werden die Grenzen mit dem Nettoumsatz verglichen, also ohne Umsatzsteuer. Für Kleinunternehmer entspricht das in der Regel dem Rechnungsbetrag, weil sie keine Umsatzsteuer ausweisen."),
("Welcher Umsatz zählt für die Grenzen?","Maßgeblich ist der Gesamtumsatz nach § 19 Abs. 2 UStG: die Summe deiner im Inland steuerbaren Umsätze nach vereinnahmten Entgelten, also das tatsächlich eingenommene Geld. Leistungen, die im Ausland steuerbar sind (z. B. viele Dienstleistungen an Unternehmen im Ausland), zählen nicht mit. Ebenfalls nicht mitgezählt werden Umsätze aus dem Verkauf von Anlagevermögen sowie bestimmte steuerfreie Umsätze: solche nach § 4 Nr. 8 Buchst. i, Nr. 9 Buchst. b und Nr. 11 bis 29 UStG (z. B. Heilbehandlungen oder Unterrichtsleistungen) und Finanz- und Grundstücksumsätze nach § 4 Nr. 8 Buchst. a bis h, Nr. 9 Buchst. a und Nr. 10 UStG, wenn sie nur Hilfsumsätze sind.")]
check_body=f"""<div class="wrap" style="padding-top:40px;padding-bottom:24px">
<p class="eyebrow">Kostenloser Rechner · Stand 2026</p>
<h1 class="serif">Umsatzgrenzen-Check für Kleinunternehmer 2026</h1>
<div class="answer"><p><strong>Kurz gesagt:</strong> Kleinunternehmer nach § 19 UStG ist 2026, wer 2025 höchstens <strong>25.000 € Umsatz</strong> (netto) hatte und 2026 nicht über <strong>100.000 €</strong> kommt. Wer die 100.000 € überschreitet, verliert den Status <strong>sofort</strong>. Wer über 25.000 € kommt, ist im <strong>Folgejahr</strong> kein Kleinunternehmer mehr. Mit dem Rechner siehst du in 30 Sekunden, wo du stehst.</p></div>
</div>
<div class="wrap" style="padding-bottom:56px"><div class="split">
<div><form class="calc" id="calc" onsubmit="return false">
<div id="vjw"><label for="vj">Umsatz im Vorjahr <span id="vjy">2025</span> (netto, €)</label>
<input type="text" id="vj" inputmode="decimal" placeholder="z. B. 18000" autocomplete="off"></div>
<label for="lj">Umsatz bisher in diesem Jahr (netto, €)</label>
<input type="text" id="lj" inputmode="decimal" placeholder="z. B. 14500" autocomplete="off">
<label for="st">Stand (Datum)</label>
<input type="date" id="st">
<label class="chk"><input type="checkbox" id="gr"> Ich habe meine Tätigkeit in diesem Jahr begonnen</label>
<div id="gdw" style="display:none"><label for="gd">Gründungsdatum (Beginn der Tätigkeit)</label><input type="date" id="gd"></div>
<p class="hint">Netto = ohne Umsatzsteuer. Als Kleinunternehmer ist das meist dein Rechnungsbetrag. Die Daten bleiben in deinem Browser und werden nirgends gespeichert.</p>
<div class="res" id="res" aria-live="polite"></div>
</form></div>
<div>
<h2 class="serif" style="margin-top:0">So rechnet der Check</h2>
<div class="tblwrap"><table class="tbl"><tr><th>Grenze</th><th>Betrag</th><th>Wenn überschritten</th></tr>
<tr><td>Vorjahr</td><td>25.000&nbsp;€</td><td>Dieses Jahr kein Kleinunternehmer</td></tr>
<tr><td>Laufendes Jahr</td><td>100.000&nbsp;€</td><td>Regelung endet sofort</td></tr>
<tr><td>Gründungsjahr</td><td>25.000&nbsp;€</td><td>Regelung endet sofort</td></tr>
<tr><td>Ausblick Folgejahr</td><td>25.000&nbsp;€</td><td>Folgejahr kein Kleinunternehmer</td></tr></table></div>
<p class="note">Die Hochrechnung aufs Jahr ist eine einfache Schätzung: bisheriger Umsatz ÷ vergangene Tage × Tage im Jahr. Im Gründungsjahr wird ab dem Gründungsdatum gerechnet: Umsatz ÷ Tage seit Gründung × Tage von der Gründung bis 31.12.</p>
<div class="cta"><h3>Das ganze Jahr im Blick behalten</h3><p>Das Kleinunternehmer-Cockpit rechnet die Ampel automatisch mit jeder Einnahme mit – dazu Ausgaben, Gewinn, EÜR-Übersicht und Steuerrücklage.</p><a class="btn" href="cockpit.html">Zum Cockpit (19 €)</a></div>
</div></div></div>
<section class="band"><div class="wrap faq">
<h2 class="serif">Häufige Fragen zur Kleinunternehmergrenze</h2>
{faq_html(CHECK_FAQ)}
<p style="margin-top:24px">Ausführlich erklärt: <a href="kleinunternehmerregelung-grenzen.html">Kleinunternehmerregelung 2026 – alle Grenzen und Regeln</a></p>
{DISCL}
</div></section>
<script>
(function(){{
var $=function(i){{return document.getElementById(i)}};
var fmt=function(n){{return n.toLocaleString('de-DE',{{maximumFractionDigits:0}})+' €'}};
var num=function(v){{v=(v||'').replace(/\\s|€/g,'');if(v.indexOf(',')>-1)v=v.replace(/\\./g,'').replace(',','.');else if((v.match(/\\./g)||[]).length>1||/\\.\\d{{3}}$/.test(v))v=v.replace(/\\./g,'');var n=parseFloat(v);return isNaN(n)?null:n}};
var iso=function(d){{return d.getFullYear()+'-'+('0'+(d.getMonth()+1)).slice(-2)+'-'+('0'+d.getDate()).slice(-2)}};
var pd=function(v){{var m=/^(\\d{{4}})-(\\d{{2}})-(\\d{{2}})$/.exec(v||'');return m?new Date(+m[1],+m[2]-1,+m[3]):null}};
var t=new Date();t=new Date(t.getFullYear(),t.getMonth(),t.getDate());$('st').value=iso(t);
function light(c,h,s){{return '<div class="light '+c+'">'+h+(s?'<small>'+s+'</small>':'')+'</div>'}}
function run(){{
 var vj=num($('vj').value),lj=num($('lj').value),gr=$('gr').checked,d=pd($('st').value)||t,Y=d.getFullYear();
 $('vjy').textContent=Y-1;$('vjw').style.display=gr?'none':'block';$('gdw').style.display=gr?'block':'none';
 if((lj!==null&&lj<0)||(!gr&&vj!==null&&vj<0)){{$('res').innerHTML=light('y','Eingabe prüfen','Umsätze können nicht negativ sein.');return}}
 if(lj===null||(!gr&&vj===null)){{$('res').innerHTML='<p class="hint">Trag oben deine Umsätze ein – das Ergebnis erscheint sofort.</p>';return}}
 var start=new Date(Y,0,1),end=new Date(Y,11,31),dd=function(a,b){{return Math.round((b-a)/864e5)}},gd=null,warn='';
 if(gr){{gd=pd($('gd').value);
  if(gd&&gd.getFullYear()!==Y){{warn=light('y','Gründungsdatum prüfen','Das Gründungsdatum liegt nicht im Jahr '+Y+'. Dann ist '+Y+' nicht dein Gründungsjahr – nimm das Häkchen heraus und gib deinen Vorjahresumsatz an.');gd=null}}
  else if(gd&&gd>d){{warn=light('y','Gründungsdatum prüfen','Das Gründungsdatum liegt nach dem Stand-Datum.');gd=null}}
  if(gd)start=gd}}
 var days=Math.max(1,dd(start,d)+1),total=dd(start,end)+1,proj=lj/days*total,noproj=gr&&!gd;
 var lim=gr?25000:100000,pct=Math.min(100,lj/lim*100),out=warn;
 if(!gr&&vj>25000){{out+=light('r','Dieses Jahr kein Kleinunternehmer','Dein Vorjahresumsatz lag über 25.000 €. Die Kleinunternehmerregelung ist in diesem Jahr nicht anwendbar – du musst Umsatzsteuer ausweisen.')}}
 else if(lj>lim){{out+=light('r','Grenze überschritten – Regelung endet sofort','Bereits der Umsatz, mit dem die Grenze von '+fmt(lim)+' überschritten wurde, ist umsatzsteuerpflichtig. Sprich zeitnah mit einer Steuerberatung.')}}
 else if(pct>=80){{out+=light('y','Achtung: Grenze bald erreicht',fmt(lj)+' von '+fmt(lim)+' ausgeschöpft. Noch '+fmt(lim-lj)+' Spielraum.')}}
 else{{out+=light('g','Im grünen Bereich',fmt(lj)+' von '+fmt(lim)+' ausgeschöpft. Noch '+fmt(lim-lj)+' Spielraum.')}}
 if(!(!gr&&vj>25000)){{
  if(lj>25000)out+=light('r','Folgejahr: kein Kleinunternehmer','Du liegst dieses Jahr schon über 25.000 €. Im nächsten Jahr gilt die Regelbesteuerung – Preise und Rechnungen rechtzeitig umstellen.');
  else if(noproj)out+=light('y','Hochrechnung: Gründungsdatum fehlt','Trag oben dein Gründungsdatum ein – dann rechnet der Check ab diesem Tag bis zum 31.12. hoch.');
  else if(gr&&days<45)out+=light('g','Ausblick: noch zu früh für eine Hochrechnung','Prüfe deinen Stand im Laufe des Jahres erneut. Im Gründungsjahr endet die Regelung sofort, sobald dein Umsatz 25.000 € überschreitet.');
  else if(gr&&proj>25000)out+=light('y','Ausblick: 25.000 € könnten dieses Jahr überschritten werden','Hochgerechnet ab deinem Gründungsdatum bis zum 31.12. kommst du auf etwa '+fmt(proj)+'. Im Gründungsjahr endet die Regelung sofort mit dem Umsatz, der 25.000 € überschreitet – und im Folgejahr bist du dann auch kein Kleinunternehmer.');
  else if(gr)out+=light('g','Ausblick: voraussichtlich unter 25.000 €','Hochgerechnet ab deinem Gründungsdatum bis zum 31.12. etwa '+fmt(proj)+' – unter 25.000 €. Dann bist du voraussichtlich auch nächstes Jahr Kleinunternehmer.');
  else if(days<45)out+=light('g','Folgejahr: noch zu früh für eine Hochrechnung','Prüfe deinen Stand im Laufe des Jahres erneut – entscheidend ist, ob du am Jahresende über 25.000 € liegst.');
  else if(proj>25000)out+=light('y','Folgejahr: Grenze im Blick behalten','Hochgerechnet kommst du auf etwa '+fmt(proj)+'. Liegt dein Jahresumsatz am Ende über 25.000 €, bist du nächstes Jahr kein Kleinunternehmer.');
  else out+=light('g','Folgejahr: voraussichtlich weiter Kleinunternehmer','Hochgerechnet etwa '+fmt(proj)+' – unter 25.000 €.');
 }}
 out+='<div class="kpis"><div class="kpi"><span>Ausgeschöpft</span><b>'+pct.toFixed(1).replace('.',',')+' %</b></div><div class="kpi"><span>Hochrechnung bis 31.12.</span><b>'+(noproj?'–':fmt(proj))+'</b></div><div class="kpi"><span>Maßgebliche Grenze</span><b>'+fmt(lim)+'</b></div></div><div class="bar" aria-hidden="true"><i style="width:'+pct+'%"></i></div>';
 $('res').innerHTML=out;
}}
['vj','lj','st','gr','gd'].forEach(function(i){{$(i).addEventListener('input',run);$(i).addEventListener('change',run)}});run();
}})();
</script>"""
check_head=EXTRA_CSS+ld({"@context":"https://schema.org","@type":"WebApplication","name":"Umsatzgrenzen-Check für Kleinunternehmer 2026","url":"https://solovorlagen.de/grenzen-check.html",
 "applicationCategory":"FinanceApplication","operatingSystem":"Browser","inLanguage":"de-DE","offers":{"@type":"Offer","price":"0","priceCurrency":"EUR"},
 "description":"Kostenloser Rechner: Prüft, ob du 2026 die Umsatzgrenzen der Kleinunternehmerregelung (25.000 € Vorjahr, 100.000 € laufendes Jahr) einhältst.","publisher":PUB})+ld(faq_ld(CHECK_FAQ))+ld(crumbs([("Solovorlagen","https://solovorlagen.de/"),("Grenzen-Check","https://solovorlagen.de/grenzen-check.html")]))
page("Umsatzgrenzen-Check 2026: Bin ich noch Kleinunternehmer? | Solovorlagen",
 "Kostenloser Rechner: Prüfe in 30 Sekunden, ob du 2026 die Kleinunternehmergrenzen von 25.000 € und 100.000 € einhältst – mit Ausblick aufs Folgejahr.",check_body,"grenzen-check.html",check_head)

# ---------------- Ratgeber 1: Kleinunternehmerregelung ----------------
KU_FAQ=[
("Wie hoch ist die Umsatzgrenze für Kleinunternehmer 2026?","Der Gesamtumsatz des Vorjahres darf höchstens 25.000 Euro betragen haben, und im laufenden Jahr darf er 100.000 Euro nicht überschreiten. Beide Werte sind Nettobeträge ohne Umsatzsteuer und gelten seit 2025 unverändert."),
("Endet die Kleinunternehmerregelung sofort, wenn ich 100.000 Euro überschreite?","Ja. Seit 2025 endet die Regelung im laufenden Jahr sofort. Schon der Umsatz, mit dem die 100.000-Euro-Grenze überschritten wird, unterliegt der Regelbesteuerung."),
("Bin ich nächstes Jahr noch Kleinunternehmer, wenn ich dieses Jahr 30.000 Euro Umsatz mache?","Nein. Für das Folgejahr ist die Kleinunternehmerregelung nur möglich, wenn der Vorjahresumsatz höchstens 25.000 Euro betrug. Bei 30.000 Euro giltst du im nächsten Jahr als Regelunternehmer."),
("Wird im Gründungsjahr der Umsatz hochgerechnet?","Nein. Im Gründungsjahr gilt eine Grenze von 25.000 Euro für den tatsächlichen Umsatz des laufenden Jahres. Eine Hochrechnung auf ein volles Kalenderjahr findet nicht mehr statt."),
("Welcher Satz muss als Kleinunternehmer auf die Rechnung?","Ein Hinweis darauf, dass die Steuerbefreiung für Kleinunternehmer gilt, zum Beispiel „Steuerfreie Kleinunternehmerleistung gemäß § 19 Abs. 1 UStG.“ Verbreitet ist auch „Gemäß § 19 UStG wird keine Umsatzsteuer berechnet.“ Außerdem verlangt § 34a UStDV Name und Anschrift beider Seiten, Steuernummer oder USt-IdNr., Ausstellungsdatum, Art und Umfang der Leistung und den Gesamtbetrag. Rechnungsnummer und Leistungszeitraum sind nicht vorgeschrieben, aber empfehlenswert."),
("Müssen Kleinunternehmer E-Rechnungen ausstellen?","Nein. Kleinunternehmer müssen E-Rechnungen seit 2025 empfangen können, dürfen aber weiterhin Rechnungen als PDF oder auf Papier ausstellen."),
("Muss ich als Kleinunternehmer eine Umsatzsteuererklärung abgeben?","Seit 2025 in der Regel nicht mehr, sondern nur noch, wenn das Finanzamt dazu auffordert. Die Einkommensteuererklärung mit Einnahmen-Überschuss-Rechnung bleibt Pflicht."),
("Wie lange bin ich gebunden, wenn ich auf die Kleinunternehmerregelung verzichte?","Wer freiwillig zur Regelbesteuerung wechselt, ist daran für mindestens fünf Kalenderjahre gebunden.")]
ku_url="https://solovorlagen.de/kleinunternehmerregelung-grenzen.html"
ku_desc="Kleinunternehmerregelung 2026 einfach erklärt: Umsatzgrenzen 25.000 € und 100.000 €, was beim Überschreiten passiert, Gründungsjahr, Rechnung, E-Rechnung und Beispiele."
ku_body=f"""<div class="wrap" style="padding-top:40px;padding-bottom:64px"><article class="article">
<p class="eyebrow"><a href="ratgeber.html">Ratgeber</a> · Umsatzsteuer</p>
<h1 class="serif">Kleinunternehmerregelung 2026: Die Umsatzgrenzen einfach erklärt</h1>
{BYLINE}
<div class="answer"><p><strong>Die Antwort in Kürze:</strong> Kleinunternehmer nach § 19 UStG ist 2026, wer im Vorjahr 2025 höchstens <strong>25.000 € Umsatz</strong> hatte und im laufenden Jahr <strong>100.000 €</strong> nicht überschreitet – beides netto, also ohne Umsatzsteuer. Wird die 100.000-€-Grenze überschritten, endet die Regelung <strong>sofort</strong>: Schon der Umsatz, mit dem die Grenze überschritten wird, ist umsatzsteuerpflichtig. Wer im Jahr einen Gesamtumsatz von mehr als 25.000 € erzielt, ist im <strong>Folgejahr</strong> kein Kleinunternehmer mehr.</p></div>
<p><a href="grenzen-check.html"><strong>→ Kostenloser Umsatzgrenzen-Check:</strong> In 30 Sekunden sehen, wo du stehst.</a></p>
<nav class="toc" aria-label="Inhalt"><strong>Inhalt</strong><ol>
<li><a href="#grenzen">Welche Umsatzgrenzen gelten 2026?</a></li><li><a href="#100000">Was passiert über 100.000 €?</a></li><li><a href="#25000">Was passiert über 25.000 €?</a></li>
<li><a href="#gruendung">Was gilt im Gründungsjahr?</a></li><li><a href="#umsatz">Welcher Umsatz zählt?</a></li><li><a href="#beispiele">Drei Rechenbeispiele</a></li>
<li><a href="#rechnung">Rechnung, E-Rechnung und Steuererklärung</a></li><li><a href="#verzicht">Lohnt sich der Verzicht?</a></li><li><a href="#faq">Häufige Fragen</a></li></ol></nav>

<h2 class="serif" id="grenzen">Welche Umsatzgrenzen gelten 2026?</h2>
<p>Seit dem 1. Januar 2025 gelten neue Grenzen, die 2026 unverändert sind. Für die Kleinunternehmerregelung müssen <strong>beide</strong> Bedingungen erfüllt sein:</p>
<div class="tblwrap"><table class="tbl"><tr><th>Grenze</th><th>Betrag (netto)</th><th>Zeitraum</th><th>Folge bei Überschreiten</th></tr>
<tr><td>Vorjahresgrenze</td><td>25.000&nbsp;€</td><td>Umsatz 2025</td><td>2026 keine Kleinunternehmerregelung</td></tr>
<tr><td>Grenze laufendes Jahr</td><td>100.000&nbsp;€</td><td>Umsatz 2026</td><td>Regelung endet sofort, ab dem Umsatz, der die Grenze überschreitet</td></tr>
<tr><td>Gründungsjahr</td><td>25.000&nbsp;€</td><td>Umsatz im Jahr der Gründung</td><td>Regelung endet sofort</td></tr></table></div>
<p>Bis 2024 lagen die Grenzen bei 22.000 € (Vorjahr) und 50.000 € (laufendes Jahr, als Prognose), jeweils brutto. Seit 2025 wird mit <strong>Nettoumsätzen</strong> gerechnet, und für das laufende Jahr zählt nicht mehr die Prognose, sondern das <strong>tatsächliche Überschreiten</strong>.</p>

<h2 class="serif" id="100000">Was passiert, wenn ich im laufenden Jahr mehr als 100.000 € Umsatz mache?</h2>
<p>Die Kleinunternehmerregelung endet <strong>sofort</strong> – nicht erst zum Jahresende. Bereits der Umsatz, mit dem du die 100.000 € überschreitest, unterliegt der Regelbesteuerung. Ab diesem Zeitpunkt musst du:</p>
<ul><li>auf Rechnungen Umsatzsteuer ausweisen,</li><li>Umsatzsteuer-Voranmeldungen abgeben,</li><li>deine Preise prüfen – denn ohne Anpassung zahlst du die Umsatzsteuer aus deinem bisherigen Preis.</li></ul>
<p>Bis 2024 blieb man in diesem Fall bis Jahresende Kleinunternehmer, sofern die Umsatzprognose zu Jahresbeginn 50.000 € nicht überstieg. Diese Übergangszeit gibt es nicht mehr.</p>

<h2 class="serif" id="25000">Was passiert, wenn ich mehr als 25.000 € Umsatz mache?</h2>
<p>Im <strong>laufenden Jahr</strong> passiert zunächst nichts: Du bleibst Kleinunternehmer, solange du unter 100.000 € bleibst. Im <strong>Folgejahr</strong> ist die Kleinunternehmerregelung dann aber ausgeschlossen, weil dein Vorjahresumsatz über 25.000 € lag. Diese Grenze überrascht viele, weil sie erst im Januar spürbar wird – dann müssen Rechnungen plötzlich Umsatzsteuer enthalten.</p>
<p><strong>Tipp:</strong> Wer im Herbst merkt, dass er die 25.000 € knapp überschreiten wird, sollte frühzeitig Preise, Rechnungsvorlagen und die Kommunikation mit Stammkunden auf das neue Jahr vorbereiten. Was ab dem Wechsel konkret gilt, erklärt der Ratgeber <a href="regelbesteuerung-kleinunternehmer.html">Kleinunternehmergrenze überschritten: Was ab 2027 auf dich zukommt</a>.</p>

<h2 class="serif" id="gruendung">Was gilt im Gründungsjahr?</h2>
<p>Wer seine Tätigkeit im laufenden Jahr neu aufnimmt, hat noch keinen Vorjahresumsatz. Dann gilt: Der Umsatz im Gründungsjahr darf <strong>25.000 €</strong> nicht überschreiten. Eine Hochrechnung auf ein volles Jahr findet nicht mehr statt – es zählt der tatsächliche Umsatz. Wird die Grenze überschritten, endet die Regelung ebenfalls sofort.</p>

<h2 class="serif" id="umsatz">Welcher Umsatz zählt für die Grenzen?</h2>
<p>Maßgeblich ist der <strong>Gesamtumsatz</strong> nach § 19 Abs. 2 UStG:</p>
<ul><li><strong>Gesamtumsatz nach vereinnahmten Entgelten:</strong> Maßgeblich ist das Geld, das tatsächlich eingegangen ist.</li>
<li><strong>Netto:</strong> ohne Umsatzsteuer. Als Kleinunternehmer ist das in der Regel dein Rechnungsbetrag.</li>
<li><strong>Nur im Inland steuerbare Umsätze:</strong> Leistungen, deren Leistungsort im Ausland liegt – etwa viele Dienstleistungen an Unternehmen in anderen Ländern –, zählen nicht mit.</li>
<li><strong>Nicht mitgezählt</strong> werden Umsätze aus dem Verkauf von Anlagevermögen, etwa der Verkauf deines alten Firmen-Laptops.</li>
<li><strong>Bestimmte steuerfreie Umsätze</strong> werden abgezogen: Umsätze nach § 4 Nr. 8 Buchst. i, Nr. 9 Buchst. b und Nr. 11 bis 29 UStG (z. B. Heilbehandlungen, bestimmte Unterrichtsleistungen) sowie Finanz- und Grundstücksumsätze nach § 4 Nr. 8 Buchst. a bis h, Nr. 9 Buchst. a und Nr. 10 UStG, wenn sie nur Hilfsumsätze sind.</li>
<li><strong>Alle Tätigkeiten zusammen:</strong> Die Grenze gilt pro Person, nicht pro Betrieb. Wer mehrere Gewerbe oder ein Gewerbe und eine freiberufliche Tätigkeit hat, rechnet die Umsätze zusammen.</li></ul>

<h2 class="serif" id="beispiele">Drei Rechenbeispiele</h2>
<div class="tblwrap"><table class="tbl"><tr><th>Situation</th><th>Ergebnis</th></tr>
<tr><td><strong>Anna</strong> hatte 2025 einen Umsatz von 21.000 € und liegt 2026 bis Oktober bei 19.000 €.</td><td>2026 Kleinunternehmerin. Kommt sie bis Dezember über 25.000 €, ist sie 2027 keine Kleinunternehmerin mehr.</td></tr>
<tr><td><strong>Ben</strong> hatte 2025 einen Umsatz von 27.000 €.</td><td>2026 von Anfang an kein Kleinunternehmer – unabhängig vom Umsatz 2026.</td></tr>
<tr><td><strong>Clara</strong> hatte 2025 einen Umsatz von 24.000 € und bekommt 2026 einen Großauftrag; im September überschreitet sie 100.000 €.</td><td>Die Regelung endet im September sofort. Schon der Umsatz, mit dem sie die Grenze überschreitet, unterliegt der Regelbesteuerung. Ab da muss sie Umsatzsteuer ausweisen und ist auch 2027 keine Kleinunternehmerin.</td></tr></table></div>

<h2 class="serif" id="rechnung">Rechnung, E-Rechnung und Steuererklärung</h2>
<h3>Was muss auf die Rechnung?</h3>
<p>Kleinunternehmer-Rechnungen müssen nach § 34a UStDV mindestens enthalten: den vollständigen Namen und die Anschrift von dir und deinem Kunden, deine Steuernummer oder USt-IdNr., das Ausstellungsdatum, Menge und Art der Lieferung bzw. Art und Umfang der Leistung, den Gesamtbetrag und einen Hinweis darauf, dass die Steuerbefreiung für Kleinunternehmer gilt, z. B. <em>„Steuerfreie Kleinunternehmerleistung gemäß § 19 Abs. 1 UStG.“</em> Verbreitet ist auch <em>„Gemäß § 19 UStG wird keine Umsatzsteuer berechnet.“</em> Fertige Formulierungen zum Kopieren gibt es im <a href="rechnungstext-kleinunternehmer.html">Rechnungstext-Generator</a>. Rechnungsnummer und Leistungszeitraum sind für Kleinunternehmer nicht vorgeschrieben, für die eigene Buchhaltung aber sehr empfehlenswert.</p>
<h3>Muss ich E-Rechnungen ausstellen?</h3>
<p>Nein. Kleinunternehmer müssen E-Rechnungen seit 2025 <strong>empfangen</strong> können, dürfen aber weiterhin PDF- oder Papierrechnungen <strong>ausstellen</strong> – auch ab 2027 und 2028. Zeitplan, Aufbewahrung und Beispiel im Ratgeber <a href="e-rechnung-kleinunternehmer.html">E-Rechnung für Kleinunternehmer</a>.</p>
<h3>Muss ich eine Umsatzsteuererklärung abgeben?</h3>
<p>Seit 2025 in der Regel nicht mehr – nur noch, wenn das Finanzamt dazu auffordert. Umsatzsteuer-Voranmeldungen entfallen ebenfalls. Die Einkommensteuererklärung mit der <a href="euer-kleinunternehmer.html">Einnahmen-Überschuss-Rechnung (EÜR)</a> bleibt Pflicht.</p>

<h2 class="serif" id="verzicht">Lohnt sich der Verzicht auf die Kleinunternehmerregelung?</h2>
<p>Du kannst freiwillig zur Regelbesteuerung wechseln, bist dann aber <strong>mindestens fünf Kalenderjahre</strong> daran gebunden (§ 19 Abs. 3 UStG). Das kann sich lohnen, wenn du vor allem Geschäftskunden hast (die sich die Umsatzsteuer als Vorsteuer zurückholen) und hohe Anschaffungen planst, bei denen du selbst Vorsteuer ziehen möchtest. Für Selbstständige mit überwiegend Privatkunden ist die Kleinunternehmerregelung meist günstiger, weil ihre Preise ohne Umsatzsteuer attraktiver sind.</p>

<div class="cta"><h3>Grenzen automatisch im Blick behalten</h3><p>Das Kleinunternehmer-Cockpit ist eine Excel-Vorlage mit Umsatzgrenzen-Ampel: Einnahmen eintragen – die Ampel zeigt, wie viel der 100.000 € ausgeschöpft sind und ob die 25.000 € fürs Folgejahr kritisch werden. Dazu Ausgaben, Gewinn, EÜR-Übersicht und Steuerrücklage.</p><a class="btn" href="cockpit.html">Kleinunternehmer-Cockpit ansehen</a></div>

<h2 class="serif" id="faq">Häufige Fragen</h2>
<div class="faq" style="max-width:none">{faq_html(KU_FAQ)}</div>

<h2 class="serif">Quellen</h2>
{sources(SRC_KU)}
{DISCL}
</article></div>"""
ku_head=EXTRA_CSS+ld(article_ld("Kleinunternehmerregelung 2026: Die Umsatzgrenzen einfach erklärt",ku_desc,ku_url))+ld(faq_ld(KU_FAQ))+ld(crumbs([("Solovorlagen","https://solovorlagen.de/"),("Ratgeber","https://solovorlagen.de/ratgeber.html"),("Kleinunternehmerregelung 2026","https://solovorlagen.de/kleinunternehmerregelung-grenzen.html")]))
page("Kleinunternehmerregelung 2026: Umsatzgrenzen 25.000 € und 100.000 € einfach erklärt",ku_desc,ku_body,"kleinunternehmerregelung-grenzen.html",ku_head)

# ---------------- Ratgeber 2: Stundensatz ----------------
SS_FAQ=[
("Wie berechne ich meinen Stundensatz als Selbstständiger?","Addiere deinen privaten Bedarf (Wunsch-Netto, Kranken- und Pflegeversicherung, Altersvorsorge, Versicherungen), rechne die Einkommensteuer hinzu, addiere die Betriebskosten und einen Puffer. Teile die Summe durch die Zahl der Stunden, die du im Jahr tatsächlich abrechnen kannst."),
("Wie viele Stunden kann ich als Selbstständiger im Jahr abrechnen?","Deutlich weniger als ein Angestellter arbeitet. Nach Abzug von Urlaub, Feiertagen, Krankheit und Fortbildung bleiben oft rund 200 bis 210 Arbeitstage. Davon ist nur ein Teil abrechenbar, weil Akquise, Verwaltung und Buchhaltung nicht bezahlt werden. Mit 8 Stunden pro Tag und 60 Prozent abrechenbarer Zeit sind das etwa 1.000 Stunden im Jahr."),
("Welcher Stundensatz ist für 2.500 Euro netto im Monat nötig?","Mit typischen Annahmen für privat Versicherte – 450 Euro private Kranken- und Pflegeversicherung, 400 Euro Altersvorsorge und Versicherungen, 250 Euro laufende Kosten, 1.500 Euro Anschaffungen pro Jahr, 25 Prozent Steuerquote, 10 Prozent Puffer und 984 abrechenbaren Stunden – liegt der Stundensatz bei rund 65 Euro. Wer freiwillig gesetzlich versichert ist, zahlt rund 21 Prozent vom Gewinn für Kranken- und Pflegeversicherung; mit sonst gleichen Annahmen (kinderlos) sind dann rund 77 Euro nötig. Mit eigenen Werten kann das Ergebnis deutlich abweichen."),
("Warum ist der Stundensatz von Selbstständigen so viel höher als ein Angestellten-Stundenlohn?","Selbstständige zahlen Kranken- und Pflegeversicherung und Altersvorsorge allein, bekommen keinen bezahlten Urlaub und keine Lohnfortzahlung bei Krankheit, tragen eigene Betriebskosten und können nur einen Teil ihrer Arbeitszeit abrechnen."),
("Wie rechne ich vom Stundensatz auf den Tagessatz um?","Tagessatz = Stundensatz × Arbeitsstunden pro Tag. Bei 65 Euro und 8 Stunden sind das 520 Euro pro abgerechnetem Tag. Unbezahlte Zeit für Akquise und Verwaltung steckt bereits im Stundensatz."),
("Was hat der Stundensatz mit der Kleinunternehmerregelung zu tun?","Wer seinen Stundensatz realistisch kalkuliert, kommt oft auf einen Jahresumsatz über 25.000 Euro. Dann ist man im Folgejahr kein Kleinunternehmer mehr und muss Umsatzsteuer zusätzlich zum Preis berechnen. Im Gründungsjahr endet die Regelung sogar sofort, sobald 25.000 Euro überschritten sind, und in jedem Jahr sofort ab 100.000 Euro.")]
ss_url="https://solovorlagen.de/stundensatz-berechnen.html"
ss_desc="Stundensatz berechnen als Selbstständiger: Formel, Schritt-für-Schritt-Anleitung mit Rechenbeispiel (2.500 € netto ≈ 65 € pro Stunde, privat versichert), gesetzliche KV, typische Fehler und Tagessatz."
rows=[("Wunsch-Nettoeinkommen","2.500 € / Monat","30.000 €"),("Kranken- und Pflegeversicherung (Annahme: privat versichert)","450 € / Monat","5.400 €"),("Altersvorsorge und Versicherungen","400 € / Monat","4.800 €"),
("= Privatbedarf","","40.200 €"),("Einkommensteuer (Annahme 25 % auf den Gewinn)","40.200 € ÷ 0,75 − 40.200 €","13.400 €"),("= nötiger Gewinn","","53.600 €"),
("Betriebskosten","250 € / Monat + 1.500 € Anschaffungen","4.500 €"),("Puffer 10 %","","5.810 €"),("= Umsatzziel pro Jahr","","63.910 €")]
tbl1="".join(f"<tr><td>{'<strong>'+a+'</strong>' if a.startswith('=') else a}</td><td>{b}</td><td>{'<strong>'+c+'</strong>' if a.startswith('=') else c}</td></tr>" for a,b,c in rows)
ss_body=f"""<div class="wrap" style="padding-top:40px;padding-bottom:64px"><article class="article">
<p class="eyebrow"><a href="ratgeber.html">Ratgeber</a> · Preise & Kalkulation</p>
<h1 class="serif">Stundensatz berechnen als Selbstständiger: Formel, Beispiel und typische Fehler</h1>
{BYLINE}
<div class="answer"><p><strong>Die Antwort in Kürze:</strong> Stundensatz = (Privatbedarf ÷ (1 − Steuerquote) + Betriebskosten) × (1 + Puffer) ÷ abrechenbare Stunden pro Jahr. Für <strong>2.500 € netto im Monat</strong> kommt man mit typischen Annahmen (privat krankenversichert) auf rund <strong>65 € pro Stunde</strong> bzw. 520 € pro 8-Stunden-Tag – weil Versicherungen, Steuern, Urlaub, Krankheit und unbezahlte Arbeitszeit mitbezahlt werden müssen.</p></div>
<nav class="toc" aria-label="Inhalt"><strong>Inhalt</strong><ol>
<li><a href="#formel">Die Formel</a></li><li><a href="#schritte">Schritt für Schritt mit Beispiel</a></li><li><a href="#stunden">Wie viele Stunden kann ich abrechnen?</a></li>
<li><a href="#fehler">Die 5 häufigsten Fehler</a></li><li><a href="#tagessatz">Tagessatz und Projektpreis</a></li><li><a href="#ku">Stundensatz und Kleinunternehmerregelung</a></li><li><a href="#faq">Häufige Fragen</a></li></ol></nav>

<h2 class="serif" id="formel">Die Formel für deinen Stundensatz</h2>
<p><strong>Stundensatz = Umsatzziel pro Jahr ÷ abrechenbare Stunden pro Jahr</strong></p>
<p>Das Umsatzziel setzt sich zusammen aus:</p>
<ol><li><strong>Privatbedarf:</strong> Wunsch-Netto + Kranken- und Pflegeversicherung + Altersvorsorge + weitere Versicherungen</li>
<li><strong>Steuern:</strong> Der Privatbedarf muss nach Einkommensteuer übrig bleiben → Privatbedarf ÷ (1 − Steuerquote)</li>
<li><strong>Betriebskosten:</strong> Software, Telefon, Büro, Buchhaltung, Anschaffungen</li>
<li><strong>Puffer:</strong> für Auftragsflauten, Zahlungsausfälle und Unvorhergesehenes</li></ol>

<h2 class="serif" id="schritte">Schritt für Schritt: Rechenbeispiel für 2.500 € netto</h2>
<p><strong>Schritt 1 – Umsatzziel ermitteln</strong> (Beispiel: privat krankenversichert mit 450 € Monatsbeitrag):</p>
<div class="tblwrap"><table class="tbl"><tr><th>Posten</th><th>Annahme</th><th>pro Jahr</th></tr>{tbl1}</table></div>
<p><strong>Schritt 2 – abrechenbare Stunden ermitteln:</strong> 52 Wochen × 5 Tage = 260 Tage, abzüglich 30 Urlaubstage, 10 Feiertage, 10 Krankheitstage und 5 Fortbildungstage = <strong>205 Arbeitstage</strong>. Bei 8 Stunden pro Tag und 60 % abrechenbarer Zeit sind das <strong>984 Stunden</strong> im Jahr.</p>
<p><strong>Schritt 3 – teilen:</strong> 63.910 € ÷ 984 Stunden = <strong>64,95 € pro Stunde</strong>. Ohne Puffer wären es 59,04 €.</p>
<p>Die Steuerquote von 25 % ist eine grobe Annahme. Die tatsächliche Einkommensteuer hängt von deinem gesamten Einkommen und deinen Abzügen ab – Beiträge zur Kranken- und Altersvorsorge mindern sie zum Teil. Die Rechnung ist daher bewusst vorsichtig.</p>
<h3>Was ändert sich bei gesetzlicher Krankenversicherung?</h3>
<p>Die 450 € im Beispiel sind eine Annahme für eine private Krankenversicherung. Wer <strong>freiwillig gesetzlich versichert</strong> ist, zahlt keinen festen Betrag, sondern einen Prozentsatz vom Gewinn: 2026 rund <strong>21 %</strong> (ermäßigter Beitragssatz 14,0 % ohne Krankengeld bzw. 14,6 % mit Krankengeld, dazu der kassenindividuelle Zusatzbeitrag, im Durchschnitt 2,9 %, und die Pflegeversicherung mit 3,6 % bzw. 4,2 % für Kinderlose). Beitragspflichtig ist der Gewinn bis zur Beitragsbemessungsgrenze von 5.812,50 € im Monat; für sehr kleine Gewinne gilt ein Mindestbeitrag. Mit sonst gleichen Annahmen (kinderlos, durchschnittlicher Zusatzbeitrag) ergibt das im Beispiel rund <strong>1.135 € im Monat statt 450 €</strong> – der nötige Stundensatz steigt dann von 65 € auf rund <strong>77 €</strong>. Der Stundensatz-Rechner berechnet den gesetzlichen Beitrag automatisch.</p>

<h2 class="serif" id="stunden">Wie viele Stunden kann ich wirklich abrechnen?</h2>
<p>Weniger als die meisten denken. Neben Urlaub, Feiertagen und Krankheit fällt Arbeit an, die dir niemand bezahlt: Akquise, Angebote, E-Mails, Buchhaltung, Weiterbildung. Realistisch sind oft <strong>50 bis 70 % abrechenbare Zeit</strong>. Wie stark das den Preis verändert, zeigt die Tabelle (gleiche Annahmen wie oben):</p>
<div class="tblwrap"><table class="tbl"><tr><th>Abrechenbarer Anteil</th><th>Stunden pro Jahr</th><th>Nötiger Stundensatz</th></tr>
<tr><td>40 %</td><td>656</td><td>97 €</td></tr><tr><td>50 %</td><td>820</td><td>78 €</td></tr><tr><td>60 %</td><td>984</td><td>65 €</td></tr><tr><td>70 %</td><td>1.148</td><td>56 €</td></tr><tr><td>80 %</td><td>1.312</td><td>49 €</td></tr></table></div>

<h2 class="serif" id="fehler">Die 5 häufigsten Fehler</h2>
<ol><li><strong>Den Angestellten-Stundenlohn als Maßstab nehmen.</strong> Arbeitgeber zahlen Sozialabgaben, Urlaub und Lohnfortzahlung mit – als Selbstständiger trägst du alles selbst.</li>
<li><strong>Alle Arbeitsstunden als abrechenbar rechnen.</strong> Wer mit 100 % kalkuliert, aber realistisch nur 60 % abrechnen kann, macht 40 % weniger Umsatz als geplant – der Gewinn sinkt noch stärker, weil Kosten und Versicherungen gleich bleiben.</li>
<li><strong>Kranken- und Pflegeversicherung vergessen.</strong> Sie gehört zum privaten Bedarf und ist für viele Selbstständige einer der größten Posten – bei gesetzlicher Versicherung wächst sie mit dem Gewinn.</li>
<li><strong>Keine Steuern einplanen.</strong> Die Einkommensteuer wird mit dem Steuerbescheid nachgezahlt; danach setzt das Finanzamt meist vierteljährliche Vorauszahlungen fest (10. März, Juni, September, Dezember; § 37 EStG). Ohne Rücklage trifft das doppelt: Nachzahlung fürs Vorjahr plus Vorauszahlungen fürs laufende Jahr.</li>
<li><strong>Keinen Puffer einrechnen.</strong> Flauten, kranke Kinder oder ein ausgefallener Kunde passieren in jedem Jahr.</li></ol>

<h2 class="serif" id="tagessatz">Tagessatz und Projektpreis</h2>
<p><strong>Tagessatz = Stundensatz × Arbeitsstunden pro Tag.</strong> Bei 64,95 € und 8 Stunden sind das rund 520 € pro abgerechnetem Tag. Die unbezahlte Zeit für Akquise und Verwaltung steckt schon im Stundensatz, weil er mit 60 % abrechenbarer Zeit kalkuliert ist. Für Projektpreise schätzt du die Stunden pro Arbeitsschritt, addierst einen Puffer für Unvorhergesehenes (z. B. 15 %) und multiplizierst mit deinem Stundensatz: 23 geschätzte Stunden × 1,15 × 64,95 € ≈ 1.718 €.</p>

<h2 class="serif" id="ku">Stundensatz und Kleinunternehmerregelung</h2>
<p>Ein realistischer Stundensatz führt schnell zu einem Jahresumsatz über <strong>25.000 €</strong> – im Beispiel sind es knapp 64.000 €. Wer diese Grenze überschreitet, ist im Folgejahr kein Kleinunternehmer mehr und muss Umsatzsteuer zusätzlich zum Preis berechnen. Im <strong>Gründungsjahr</strong> gilt die 25.000-€-Grenze schon für das laufende Jahr: Wird sie überschritten, endet die Regelung sofort. Und unabhängig davon endet sie in jedem Jahr sofort, sobald der Umsatz <strong>100.000 €</strong> überschreitet. Mehr dazu: <a href="kleinunternehmerregelung-grenzen.html">Kleinunternehmerregelung 2026 – die Grenzen einfach erklärt</a> und der <a href="grenzen-check.html">kostenlose Grenzen-Check</a>.</p>

<div class="cta"><h3>Deinen Stundensatz mit eigenen Zahlen berechnen</h3><p>Der Stundensatz-Rechner ist eine Excel-Vorlage: Werte eintragen, Stunden- und Tagessatz ablesen – gesetzliche oder private Krankenversicherung wählbar, mit Aufschlüsselung, Szenario-Tabelle und Projekt-Kalkulation für Angebote.</p><a class="btn" href="stundensatz.html">Stundensatz-Rechner ansehen</a></div>

<h2 class="serif" id="faq">Häufige Fragen</h2>
<div class="faq" style="max-width:none">{faq_html(SS_FAQ)}</div>
{DISCL}
</article></div>"""
ss_head=EXTRA_CSS+ld(article_ld("Stundensatz berechnen als Selbstständiger: Formel, Beispiel und typische Fehler",ss_desc,ss_url))+ld(faq_ld(SS_FAQ))+ld(crumbs([("Solovorlagen","https://solovorlagen.de/"),("Ratgeber","https://solovorlagen.de/ratgeber.html"),("Stundensatz berechnen","https://solovorlagen.de/stundensatz-berechnen.html")]))
page("Stundensatz berechnen als Selbstständiger: Formel + Beispiel (2026) | Solovorlagen",ss_desc,ss_body,"stundensatz-berechnen.html",ss_head)

# ---------------- Ratgeber 3: Steuerrücklage ----------------
SR_ISO="2026-10-19"; SR_STAND="19.10.2026"
SR_BYLINE=f'<p class="byline">Von <a href="impressum.html">Felix Merklinger-Lötzsch</a>, Solovorlagen · Stand: <time datetime="{SR_ISO}">{SR_STAND}</time></p>'
SR_FAQ=[
("Wie viel Prozent sollte ich als Selbstständiger für die Steuer zurücklegen?","Das hängt vom zu versteuernden Einkommen ab. Nach dem Einkommensteuertarif 2026 (Einzelveranlagung) liegt die Einkommensteuer bei 25.000 Euro zu versteuerndem Einkommen bei rund 11 Prozent, bei 40.000 Euro bei 18 Prozent und bei 60.000 Euro bei knapp 24 Prozent. Wer den passenden Satz aus der Tabelle nimmt und ein paar Prozentpunkte Puffer aufschlägt, ist meist auf der sicheren Seite."),
("Müssen Kleinunternehmer Umsatzsteuer zurücklegen?","In der Regel nicht. Kleinunternehmer nach § 19 UStG weisen keine Umsatzsteuer aus. Ausnahme: Für bestimmte Leistungen ausländischer Anbieter, etwa Werbung oder Software-Abos aus dem EU-Ausland, schulden auch sie die Umsatzsteuer selbst (Reverse-Charge, § 13b UStG). Zurücklegen müssen sie vor allem für die Einkommensteuer. Wer die Kleinunternehmerregelung verliert, muss die vereinnahmte Umsatzsteuer zusätzlich beiseitelegen, weil sie ans Finanzamt weitergeleitet wird."),
("Wann muss ich Einkommensteuer-Vorauszahlungen leisten?","Am 10. März, 10. Juni, 10. September und 10. Dezember (§ 37 EStG). Das Finanzamt setzt sie per Bescheid fest, meist auf Basis der letzten Steuerfestsetzung. Festgesetzt werden sie nur, wenn sie mindestens 400 Euro im Jahr und mindestens 100 Euro pro Termin betragen."),
("Warum ist das zweite Jahr der Selbstständigkeit oft so teuer?","Weil mit dem ersten Steuerbescheid zwei Zahlungen zusammenkommen können: die Nachzahlung für das Gründungsjahr und die Vorauszahlungen für das laufende Jahr. Wer im Gründungsjahr nichts zurückgelegt hat, muss dann beides aus den laufenden Einnahmen zahlen."),
("Zahle ich als Selbstständiger auch Gewerbesteuer?","Nur Gewerbetreibende, nicht Freiberufler. Für Einzelunternehmer gilt ein Freibetrag von 24.500 Euro Gewerbeertrag. Darüber wird die Gewerbesteuer bis zum 4-Fachen des Steuermessbetrags auf die Einkommensteuer angerechnet (§ 35 EStG). Bis zu einem Hebesatz von 400 Prozent gleicht sich das rechnerisch weitgehend aus. In vielen Großstädten liegt der Hebesatz darüber; dann bleibt ein Rest, der in die Rücklage gehört."),
("Wo sollte ich die Steuerrücklage parken?","Am besten auf einem separaten Konto, zum Beispiel einem Tagesgeldkonto, auf das du bei jedem Zahlungseingang den festen Prozentsatz überweist. So vermischt sich die Rücklage nicht mit dem Geld für laufende Ausgaben.")]
sr_url="https://solovorlagen.de/steuerruecklage-berechnen.html"
sr_desc="Wie viel Steuer sollten Selbstständige zurücklegen? Tabelle zum Tarif 2026, zwei Rechenbeispiele, Vorauszahlungstermine und die Gründer-Falle im zweiten Jahr."
sr_rows=[(15000,435,"2,9","19"),(20000,1570,"7,9","25"),(25000,2850,"11,4","26"),(30000,4217,"14,1","28"),(40000,7209,"18,0","32"),(50000,10548,"21,1","35"),(60000,14233,"23,7","39")]
sr_tbl="".join(f"<tr><td>{x:,}&nbsp;€</td><td>{e:,}&nbsp;€</td>".replace(",",".")+f"<td>{a}&nbsp;%</td><td>≈&nbsp;{g}&nbsp;%</td></tr>" for x,e,a,g in sr_rows)
sr_body=f"""<div class="wrap" style="padding-top:40px;padding-bottom:64px"><article class="article">
<p class="eyebrow"><a href="ratgeber.html">Ratgeber</a> · Steuern & Geld</p>
<h1 class="serif">Steuerrücklage berechnen: Wie viel sollten Selbstständige zurücklegen?</h1>
{SR_BYLINE}
<div class="answer"><p><strong>Die Antwort in Kürze:</strong> Lege von jedem Gewinn den Anteil zurück, der deiner voraussichtlichen <strong>Einkommensteuer</strong> entspricht – plus einen Puffer. Nach dem Tarif 2026 sind das bei&nbsp;<strong>25.000&nbsp;€</strong> zu versteuerndem Einkommen rund&nbsp;<strong>11&nbsp;%</strong>, bei&nbsp;<strong>40.000&nbsp;€</strong> rund&nbsp;<strong>18&nbsp;%</strong> und bei&nbsp;<strong>60.000&nbsp;€</strong> knapp&nbsp;<strong>24&nbsp;%</strong> (Einzelveranlagung, ohne Kirchensteuer). Kleinunternehmer müssen in der Regel keine Umsatzsteuer zurücklegen. Wichtig für Gründer: Mit dem ersten Steuerbescheid kommen oft <strong>Nachzahlung und Vorauszahlungen gleichzeitig</strong>.</p></div>
<nav class="toc" aria-label="Inhalt"><strong>Inhalt</strong><ol>
<li><a href="#warum">Warum brauche ich eine Steuerrücklage?</a></li><li><a href="#tabelle">Wie viel Prozent sind es 2026?</a></li><li><a href="#beispiele">Zwei Rechenbeispiele</a></li>
<li><a href="#vorauszahlungen">Wann werden Vorauszahlungen fällig?</a></li><li><a href="#gruender">Die Gründer-Falle im zweiten Jahr</a></li><li><a href="#weitere">Umsatzsteuer, Gewerbesteuer, Kirchensteuer</a></li>
<li><a href="#praxis">So legst du die Rücklage praktisch an</a></li><li><a href="#faq">Häufige Fragen</a></li></ol></nav>

<h2 class="serif" id="warum">Warum brauche ich als Selbstständiger eine Steuerrücklage?</h2>
<p>Angestellten wird die Lohnsteuer jeden Monat automatisch abgezogen. Selbstständige bekommen ihre Einnahmen dagegen <strong>ohne Steuerabzug</strong> – die Einkommensteuer wird erst mit dem Steuerbescheid fällig, oft viele Monate nach Jahresende. Wer das Geld bis dahin ausgegeben hat, gerät in Zahlungsnot. Die Steuerrücklage ist deshalb nichts anderes als eine selbst organisierte „Lohnsteuer“: Von jedem Euro Gewinn wandert ein fester Anteil auf die Seite.</p>

<h2 class="serif" id="tabelle">Wie viel Prozent vom Gewinn sollte ich 2026 zurücklegen?</h2>
<p>Die Einkommensteuer richtet sich nach dem <strong>zu versteuernden Einkommen</strong> – das ist dein Gewinn abzüglich Vorsorgeaufwendungen (z. B. Kranken- und Pflegeversicherung, Altersvorsorge) und weiterer Abzüge. Die Tabelle zeigt die Einkommensteuer nach dem Tarif 2026 (§&nbsp;32a&nbsp;EStG, Grundfreibetrag 12.348&nbsp;€) für eine Einzelveranlagung:</p>
<div class="tblwrap"><table class="tbl sm"><tr><th>Zu versteuern&shy;des Einkommen</th><th>Einkommen&shy;steuer 2026</th><th>Durch&shy;schnitt</th><th>Grenz&shy;steuer&shy;satz</th></tr>{sr_tbl}</table></div>
<p>Der <strong>Durchschnittssteuersatz</strong> ist der Anteil, den du vom zu versteuernden Einkommen insgesamt an Steuer zahlst – er ist die Basis für deine Rücklage. Der <strong>Grenzsteuersatz</strong> zeigt, wie viel von jedem zusätzlichen Euro an Steuer geht. Einen Solidaritätszuschlag zahlen Ledige 2026 erst, wenn die Einkommensteuer über&nbsp;20.350&nbsp;€ liegt, also ab rund&nbsp;75.000&nbsp;€ zu versteuerndem Einkommen.</p>
<p><strong>Faustregel für die Praxis:</strong> Nimm den Durchschnittssatz für dein erwartetes zu versteuerndes Einkommen und schlage ein paar Prozentpunkte Puffer auf. Weil das zu versteuernde Einkommen kleiner ist als der Gewinn, bist du damit meist auf der sicheren Seite. Bei Zusammenveranlagung mit Partner oder Partnerin oder weiteren Einkünften (etwa aus einem Angestelltenjob) kann der Satz deutlich abweichen.</p>

<h2 class="serif" id="beispiele">Zwei Rechenbeispiele</h2>
<p><strong>Lena</strong> ist Grafikdesignerin, <strong>Tom</strong> IT-Freelancer:</p>
<div class="tblwrap"><table class="tbl sm"><tr><th></th><th>Lena</th><th>Tom</th></tr>
<tr><td>Gewinn 2026</td><td>30.000&nbsp;€</td><td>54.000&nbsp;€</td></tr>
<tr><td>Abzüge (Annahme: Vorsorge, Sonderausgaben)</td><td>− 6.000&nbsp;€</td><td>− 9.000&nbsp;€</td></tr>
<tr><td><strong>Zu versteuerndes Einkommen</strong></td><td><strong>24.000&nbsp;€</strong></td><td><strong>45.000&nbsp;€</strong></td></tr>
<tr><td>Einkommensteuer 2026</td><td>2.587&nbsp;€</td><td>8.835&nbsp;€</td></tr>
<tr><td>Anteil am Gewinn</td><td>8,6&nbsp;%</td><td>16,4&nbsp;%</td></tr>
<tr><td><strong>Rücklage pro Monat</strong></td><td><strong>rund&nbsp;216&nbsp;€</strong></td><td><strong>rund&nbsp;736&nbsp;€</strong></td></tr>
<tr><td>Mit 10&nbsp;% Puffer (Anteil am Gewinn)</td><td>rund&nbsp;237&nbsp;€ (≈&nbsp;9,5&nbsp;%)</td><td>rund&nbsp;810&nbsp;€ (≈&nbsp;18&nbsp;%)</td></tr></table></div>
<p>Beide sind freiberuflich tätig (keine Gewerbesteuer), ledig, ohne Kinder, zahlen keine Kirchensteuer und haben keine weiteren Einkünfte. Mit mehr als 25.000&nbsp;€ Umsatz sind beide <strong>keine Kleinunternehmer</strong>: Die Umsatzsteuer, die sie ihren Kunden berechnen, legen sie zusätzlich und vollständig zurück – sie ist in den Zahlen oben nicht enthalten. Die Abzüge sind vereinfachte Annahmen – wie hoch sie bei dir sind, zeigt dein letzter Steuerbescheid oder eine Steuerberatung.</p>

<h2 class="serif" id="vorauszahlungen">Wann werden Einkommensteuer-Vorauszahlungen fällig?</h2>
<p>Nach dem ersten Steuerbescheid setzt das Finanzamt in der Regel <strong>vierteljährliche Vorauszahlungen</strong> fest (§&nbsp;37&nbsp;EStG). Sie sind fällig am:</p>
<div class="tblwrap"><table class="tbl"><tr><th>Termin</th><th>Fällig</th></tr><tr><td>1. Rate</td><td>10. März</td></tr><tr><td>2. Rate</td><td>10. Juni</td></tr><tr><td>3. Rate</td><td>10. September</td></tr><tr><td>4. Rate</td><td>10. Dezember</td></tr></table></div>
<p>Grundlage ist meist die Steuer aus der letzten Veranlagung. Vorauszahlungen werden nur festgesetzt, wenn sie mindestens <strong>400&nbsp;€ im Jahr</strong> und mindestens <strong>100&nbsp;€ pro Termin</strong> betragen. Steigt oder sinkt dein Gewinn deutlich, kannst du beim Finanzamt eine Anpassung beantragen – und das Finanzamt kann die Vorauszahlungen von sich aus erhöhen. Mit einer Rücklage, die zu deinem tatsächlichen Gewinn passt, bist du in beiden Fällen vorbereitet.</p>

<h2 class="serif" id="gruender">Die Gründer-Falle: Warum das zweite Jahr so teuer werden kann</h2>
<p>Im Gründungsjahr fordert das Finanzamt oft noch wenig oder nichts – Vorauszahlungen richten sich nur nach deiner Schätzung im Fragebogen zur steuerlichen Erfassung. Nach der ersten Steuererklärung kommt dann alles auf einmal:</p>
<ol><li><strong>Die Nachzahlung</strong> für das Gründungsjahr, zu zahlen innerhalb eines Monats nach Bekanntgabe des Bescheids.</li>
<li><strong>Die Vorauszahlungen</strong> für das laufende Jahr – die Beträge für bereits verstrichene Termine werden nachgefordert, ebenfalls zahlbar innerhalb eines Monats nach dem Bescheid.</li></ol>
<p>Beispiel: Lena gründet im Januar 2026 und gibt ihre Erklärung im Sommer 2027 ab. Im Herbst 2027 zahlt sie 2.587&nbsp;€ für 2026 nach und dazu die Vorauszahlungen für 2027. Ohne Rücklage fehlen ihr dann auf einen Schlag mehrere tausend Euro. Wer schon ab der ersten Rechnung zurücklegt, zahlt beides entspannt aus der Rücklage.</p>

<h2 class="serif" id="weitere">Was ist mit Umsatzsteuer, Gewerbesteuer und Kirchensteuer?</h2>
<h3>Umsatzsteuer</h3>
<p><strong>Kleinunternehmer</strong> nach §&nbsp;19&nbsp;UStG weisen keine Umsatzsteuer aus und müssen dafür in der Regel nichts zurücklegen. Ausnahme: Für bestimmte Leistungen ausländischer Anbieter, etwa Werbung oder Software-Abos von Unternehmen aus dem EU-Ausland, schulden auch Kleinunternehmer die Umsatzsteuer selbst (Reverse-Charge, §&nbsp;13b&nbsp;UStG). Wer regelbesteuert ist, zum Beispiel weil der Umsatz die <a href="kleinunternehmerregelung-grenzen.html">Kleinunternehmergrenzen</a> überschritten hat, sollte die vereinnahmte Umsatzsteuer <strong>komplett</strong> beiseitelegen – sie gehört dem Finanzamt und wird mit den Voranmeldungen abgeführt (abzüglich Vorsteuer). Ob du noch unter den Grenzen bist, zeigt der <a href="grenzen-check.html">kostenlose Grenzen-Check</a>.</p>
<h3>Gewerbesteuer</h3>
<p>Nur Gewerbetreibende zahlen Gewerbesteuer, Freiberufler nicht. Für Einzelunternehmer gilt ein <strong>Freibetrag von 24.500&nbsp;€</strong> Gewerbeertrag (§&nbsp;11&nbsp;GewStG). Darüber wird die Gewerbesteuer bis zum 4-Fachen des Steuermessbetrags auf die Einkommensteuer angerechnet (§&nbsp;35&nbsp;EStG) – bis zu einem Hebesatz von 400&nbsp;% gleicht sich das rechnerisch weitgehend aus. In vielen Großstädten liegt der Hebesatz darüber; dann bleibt ein Rest, den du zusätzlich einplanen solltest. Die Gewerbesteuer-Vorauszahlungen (15. Februar, Mai, August, November) gehören ebenfalls in die Liquiditätsplanung.</p>
<h3>Kirchensteuer und Solidaritätszuschlag</h3>
<p>Kirchenmitglieder zahlen zusätzlich <strong>8&nbsp;%</strong> (Bayern, Baden-Württemberg) bzw. <strong>9&nbsp;%</strong> (übrige Länder) der Einkommensteuer. Bei Lena wären das bei&nbsp;9&nbsp;% rund&nbsp;233&nbsp;€ im Jahr. Der Solidaritätszuschlag spielt für die meisten Selbstständigen keine Rolle (siehe oben).</p>

<h2 class="serif" id="praxis">So legst du die Rücklage praktisch an</h2>
<ol><li><strong>Satz festlegen:</strong> Durchschnittssteuersatz aus der Tabelle plus Puffer – bei Abzügen wie in den Beispielen z. B. 10–12&nbsp;% vom Gewinn bei rund&nbsp;30.000&nbsp;€ und 18–20&nbsp;% bei rund&nbsp;55.000&nbsp;€. Bei geringeren Abzügen eher etwas mehr.</li>
<li><strong>Separates Konto:</strong> Ein Tagesgeldkonto nur für Steuern, damit das Geld nicht versehentlich ausgegeben wird.</li>
<li><strong>Bei jedem Zahlungseingang überweisen:</strong> Den festen Prozentsatz der Einnahme (nach Abzug der zugehörigen Ausgaben) sofort umbuchen – oder einmal im Monat vom Monatsgewinn.</li>
<li><strong>Vierteljährlich prüfen:</strong> Passt der Satz noch zum Gewinn? Bei einem starken Jahr den Satz erhöhen, denn mit steigendem Gewinn steigt auch der Steuersatz.</li></ol>

<div class="cta"><h3>Gewinn und Steuerrücklage automatisch im Blick</h3><p>Das Kleinunternehmer-Cockpit ist eine Excel-Vorlage: Einnahmen und Ausgaben eintragen – die Vorlage zeigt deinen Gewinn, die EÜR-Übersicht, die Umsatzgrenzen-Ampel und berechnet, welchen Anteil deines Gewinns du für die Steuer zurücklegen solltest.</p><a class="btn" href="cockpit.html">Kleinunternehmer-Cockpit ansehen</a></div>

<h2 class="serif" id="faq">Häufige Fragen</h2>
<div class="faq" style="max-width:none">{faq_html(SR_FAQ)}</div>

<h2 class="serif">Quellen</h2>
{sources([("§ 32a EStG – Einkommensteuertarif ab 2026 (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/estg/__32a.html"),
("§ 37 EStG – Einkommensteuer-Vorauszahlung (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/estg/__37.html"),
("§ 35 EStG – Steuerermäßigung bei Einkünften aus Gewerbebetrieb (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/estg/__35.html"),
("§ 11 GewStG – Steuermesszahl und Freibetrag (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/gewstg/__11.html"),
("§ 3 SolZG 1995 – Freigrenze Solidaritätszuschlag (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/solzg_1995/__3.html"),
("TK: Solidaritätszuschlag 2026 – Freigrenze weiter erhöht","https://www.tk.de/firmenkunden/service/fachthemen/fachthema-beitraege/solidaritaetszuschlag-2075802"),
("§ 19 UStG – Kleinunternehmer (dejure.org)","https://dejure.org/gesetze/UStG/19.html"),
("§ 13b UStG – Leistungsempfänger als Steuerschuldner (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/ustg_1980/__13b.html"),
("§ 36 EStG – Entstehung und Tilgung der Einkommensteuer (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/estg/__36.html")])}
<p class="note">Die Steuerbeträge sind mit der Tarifformel des §&nbsp;32a&nbsp;EStG für 2026 berechnet (Einzelveranlagung, abgerundet). Die Prozentwerte zum Grenzsteuersatz sind gerundet.</p>
{DISCL}
</article></div>"""
sr_head=EXTRA_CSS+ld(article_ld("Steuerrücklage berechnen: Wie viel sollten Selbstständige zurücklegen?",sr_desc,sr_url,SR_ISO))+ld(faq_ld(SR_FAQ))+ld(crumbs([("Solovorlagen","https://solovorlagen.de/"),("Ratgeber","https://solovorlagen.de/ratgeber.html"),("Steuerrücklage berechnen","https://solovorlagen.de/steuerruecklage-berechnen.html")]))
page("Steuerrücklage berechnen 2026: Wie viel Prozent? | Solovorlagen",sr_desc,sr_body,"steuerruecklage-berechnen.html",sr_head)

# ---------------- Ratgeber 4: EÜR für Kleinunternehmer ----------------
EU_ISO="2026-10-26"; EU_STAND="26.10.2026"
EU_BYLINE=f'<p class="byline">Von <a href="impressum.html">Felix Merklinger-Lötzsch</a>, Solovorlagen · Stand: <time datetime="{EU_ISO}">{EU_STAND}</time></p>'
EU_FAQ=[
("Muss ich als Kleinunternehmer eine EÜR machen?","Ja. Die Kleinunternehmerregelung befreit nur von der Umsatzsteuer, nicht von der Einkommensteuer. Den Gewinn ermitteln Kleinunternehmer in der Regel mit der Einnahmen-Überschuss-Rechnung nach § 4 Abs. 3 EStG und übermitteln sie als Anlage EÜR zusammen mit der Einkommensteuererklärung."),
("Reicht eine formlose Aufstellung statt der Anlage EÜR?","Nein. Die Einnahmen-Überschuss-Rechnung muss nach dem amtlich vorgeschriebenen Datensatz elektronisch übermittelt werden, also als Anlage EÜR, zum Beispiel über ELSTER (§ 60 Abs. 4 EStDV). Nur auf Antrag kann das Finanzamt zur Vermeidung unbilliger Härten einen Papiervordruck zulassen."),
("Trage ich als Kleinunternehmer Ausgaben brutto oder netto ein?","Brutto. Kleinunternehmer dürfen keine Vorsteuer abziehen, deshalb ist die gezahlte Umsatzsteuer Teil der Betriebsausgabe. Auch die Einnahmen trägst du mit dem tatsächlich erhaltenen Betrag ein, in die eigene Zeile für umsatzsteuerliche Kleinunternehmer."),
("Zählt bei der EÜR das Rechnungsdatum oder das Zahlungsdatum?","Das Zahlungsdatum. Einnahmen zählen in dem Jahr, in dem das Geld eingeht, Ausgaben in dem Jahr, in dem du sie bezahlst (§ 11 EStG). Ausnahmen sind regelmäßig wiederkehrende Zahlungen wie Miete oder Abos, die bis zu 10 Tage vor oder nach dem Jahreswechsel fällig sind und gezahlt werden: Sie zählen in dem Jahr, zu dem sie wirtschaftlich gehören. Bei Anschaffungen von Anlagegütern zählt das Jahr der Anschaffung, teure Anschaffungen werden über die Nutzungsdauer abgeschrieben."),
("Bis wann muss ich die EÜR für 2026 abgeben?","Zusammen mit der Einkommensteuererklärung 2026. Wer sie selbst erstellt, hat bis zum 2. August 2027 Zeit, weil der 31. Juli 2027 ein Samstag ist. Mit Steuerberatung oder Lohnsteuerhilfeverein endet die Frist am 29. Februar 2028, sofern das Finanzamt die Erklärung nicht früher anfordert."),
("Wie lange muss ich Belege aufbewahren?","Rechnungen und andere Buchungsbelege 8 Jahre, Bücher und Aufzeichnungen wie deine Einnahmen- und Ausgabenliste 10 Jahre (§ 147 Abs. 3 AO). Die Frist beginnt mit dem Ende des Kalenderjahres, in dem der Beleg entstanden bzw. die letzte Eintragung gemacht wurde.")]
eu_url="https://solovorlagen.de/euer-kleinunternehmer.html"
eu_desc="EÜR für Kleinunternehmer einfach erklärt: Zahlungsdatum statt Rechnungsdatum, Ausgaben brutto, Beispielrechnung, Anlage EÜR, Fristen und Belege."
eu_rows=[("Laptop (1.200&nbsp;€ netto)","Computer: Nutzungsdauer 1 Jahr","1.428&nbsp;€"),
("Bürostuhl (400&nbsp;€ netto)","GWG bis 800&nbsp;€ netto: sofort","476&nbsp;€"),
("Software-Abos","12 × 30&nbsp;€","360&nbsp;€"),
("Telefon und Internet (betrieblicher Anteil)","12 × 20&nbsp;€","240&nbsp;€"),
("Fahrten zu Kunden mit dem Privatauto","1.800&nbsp;km × 0,30&nbsp;€","540&nbsp;€"),
("Online-Kurs und Fachzeitschriften-Abo","im Jahr der Zahlung","290&nbsp;€"),
("Berufshaftpflicht","im Jahr der Zahlung","180&nbsp;€"),
("Kontoführung Geschäftskonto","im Jahr der Zahlung","120&nbsp;€")]
eu_tbl="".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a,b,c in eu_rows)
eu_body=f"""<div class="wrap" style="padding-top:40px;padding-bottom:64px"><article class="article">
<p class="eyebrow"><a href="ratgeber.html">Ratgeber</a> · Steuern & Geld</p>
<h1 class="serif">EÜR für Kleinunternehmer: So funktioniert die Einnahmen-Überschuss-Rechnung</h1>
{EU_BYLINE}
<div class="answer"><p><strong>Die Antwort in Kürze:</strong> Auch Kleinunternehmer müssen ihren Gewinn ermitteln – mit der <strong>Einnahmen-Überschuss-Rechnung (EÜR)</strong>: Betriebseinnahmen minus Betriebsausgaben = Gewinn. Bei Einnahmen und laufenden Ausgaben zählt das <strong>Zahlungsdatum</strong>, nicht das Rechnungsdatum. Ausgaben trägst du <strong>brutto</strong> ein, weil Kleinunternehmer keine Vorsteuer abziehen. Teure Anschaffungen werden abgeschrieben. Die EÜR wird als <strong>Anlage EÜR elektronisch</strong> mit der Einkommensteuererklärung übermittelt – für 2026 bis zum 2.&nbsp;August&nbsp;2027.</p></div>
<nav class="toc" aria-label="Inhalt"><strong>Inhalt</strong><ol>
<li><a href="#wer">Wer muss eine EÜR machen?</a></li><li><a href="#zahlung">Wann zählt eine Einnahme oder Ausgabe?</a></li><li><a href="#brutto">Brutto oder netto?</a></li>
<li><a href="#ausgaben">Welche Ausgaben darf ich abziehen?</a></li><li><a href="#beispiel">Beispiel: Die EÜR einer Kleinunternehmerin</a></li><li><a href="#elster">Anlage EÜR und Fristen</a></li>
<li><a href="#belege">Belege aufbewahren</a></li><li><a href="#fehler">Die 5 häufigsten Fehler</a></li><li><a href="#faq">Häufige Fragen</a></li></ol></nav>

<h2 class="serif" id="wer">Wer muss als Kleinunternehmer eine EÜR machen?</h2>
<p>Die Kleinunternehmerregelung nach §&nbsp;19&nbsp;UStG befreit nur von der <strong>Umsatzsteuer</strong>. Einkommensteuer zahlst du trotzdem auf deinen Gewinn – und den musst du ermitteln. Freiberufler und Gewerbetreibende, die nicht zur doppelten Buchführung verpflichtet sind, tun das mit der Einnahmen-Überschuss-Rechnung nach §&nbsp;4 Abs.&nbsp;3&nbsp;EStG. Buchführungspflichtig werden Gewerbetreibende erst ab mehr als 800.000&nbsp;€ Umsatz oder 80.000&nbsp;€ Gewinn im Jahr (§&nbsp;141&nbsp;AO; die Pflicht beginnt erst nach einer Mitteilung des Finanzamts). Für Kleinunternehmer, die als Einzelunternehmer oder Freiberufler tätig sind, ist die EÜR deshalb praktisch immer der richtige Weg. Eine GmbH oder UG muss dagegen immer bilanzieren.</p>
<p>Das gilt auch <strong>nebenberuflich</strong>: Wer neben dem Angestelltenjob selbstständig ist und damit mehr als 410&nbsp;€ Einkünfte im Jahr erzielt, muss eine Einkommensteuererklärung abgeben (§&nbsp;46 Abs.&nbsp;2 Nr.&nbsp;1&nbsp;EStG) – mit EÜR. Wie du ein <a href="nebengewerbe-anmelden.html">Nebengewerbe anmeldest</a>, steht in einem eigenen Ratgeber.</p>

<h2 class="serif" id="zahlung">Wann zählt eine Einnahme oder Ausgabe?</h2>
<p>In der EÜR gilt das <strong>Zufluss- und Abflussprinzip</strong> (§&nbsp;11&nbsp;EStG): Eine Einnahme zählt in dem Jahr, in dem das Geld auf deinem Konto eingeht – eine Ausgabe in dem Jahr, in dem du sie bezahlst. Das Rechnungsdatum spielt keine Rolle.</p>
<ul><li><strong>Beispiel:</strong> Du stellst am 15.&nbsp;Dezember 2026 eine Rechnung über 1.200&nbsp;€, dein Kunde zahlt am 8.&nbsp;Januar 2027. Die Einnahme gehört in die EÜR <strong>2027</strong>.</li>
<li><strong>Ausnahme – die 10-Tage-Regel:</strong> Regelmäßig wiederkehrende Zahlungen wie Miete, Abos oder Versicherungsbeiträge, die kurz vor oder nach dem Jahreswechsel (bis zu 10 Tage) fällig sind <em>und</em> gezahlt werden, zählen in dem Jahr, zu dem sie wirtschaftlich gehören. Die Anfang Januar fällige, am 28.&nbsp;Dezember gezahlte Januar-Miete fürs Büro gehört also ins neue Jahr.</li>
<li><strong>Ausnahme – Anschaffungen:</strong> Für Anlagegüter – auch geringwertige Wirtschaftsgüter und Computer – zählt das Jahr der Anschaffung (Lieferung), nicht das Jahr der Zahlung. Teure Wirtschaftsgüter, etwa ein Auto oder eine Maschine, setzt du außerdem nicht auf einmal ab, sondern über die Nutzungsdauer (siehe unten).</li></ul>
<p>Das Zahlungsdatum ist übrigens auch für die <a href="kleinunternehmerregelung-grenzen.html">Umsatzgrenzen der Kleinunternehmerregelung</a> maßgeblich – dort zählen ebenfalls die vereinnahmten Entgelte. Was du vor dem Jahreswechsel prüfen solltest, steht in der <a href="jahresende-checkliste-kleinunternehmer.html">Jahresende-Checkliste</a>.</p>

<h2 class="serif" id="brutto">Brutto oder netto: Was ist bei Kleinunternehmern anders?</h2>
<p>Regelbesteuerte Unternehmer behandeln Umsatzsteuer und Vorsteuer in der EÜR als eigene Posten. Bei Kleinunternehmern ist es einfacher:</p>
<ul><li><strong>Einnahmen:</strong> Du weist keine Umsatzsteuer aus – der Betrag, den dein Kunde zahlt, ist deine Betriebseinnahme. In der Anlage EÜR gibt es dafür eine eigene Zeile für <em>Betriebseinnahmen als umsatzsteuerlicher Kleinunternehmer</em>.</li>
<li><strong>Ausgaben:</strong> Du darfst keine Vorsteuer abziehen. Die Umsatzsteuer auf deinen Einkäufen ist deshalb Teil der Kosten – du trägst den <strong>Bruttobetrag</strong> ein (§&nbsp;9b&nbsp;EStG).</li>
<li><strong>Grenzen für Anschaffungen:</strong> Ob etwas ein geringwertiges Wirtschaftsgut ist, prüfst du trotzdem anhand des <strong>Nettopreises</strong> – abgesetzt wird dann der Bruttobetrag. Das rechnet der <a href="gwg-rechner.html">kostenlose GWG-Rechner</a> für dich aus.</li></ul>

<h2 class="serif" id="ausgaben">Welche Ausgaben darf ich als Kleinunternehmer abziehen?</h2>
<p>Betriebsausgaben sind alle Aufwendungen, die durch deine selbstständige Tätigkeit veranlasst sind. Die wichtigsten Regeln im Überblick:</p>
<div class="tblwrap"><table class="tbl sm"><tr><th>Ausgabe</th><th>So zählt sie in der EÜR</th></tr>
<tr><td>Laufende Kosten (Software, Telefon, Porto, Kontogebühren, Versicherungen für den Betrieb)</td><td>Im Jahr der Zahlung voll, als Kleinunternehmer brutto</td></tr>
<tr><td>Anschaffung bis 250&nbsp;€ netto</td><td>Im Jahr der Anschaffung voll absetzbar</td></tr>
<tr><td>Anschaffung 250,01–800&nbsp;€ netto</td><td>Im Jahr der Anschaffung voll als GWG (in einem Verzeichnis festhalten) – oder im Sammelposten (dann einheitlich für alle Anschaffungen von 250,01–1.000&nbsp;€ netto des Jahres)</td></tr>
<tr><td>Anschaffung über 800&nbsp;€ netto</td><td>Abschreibung über die Nutzungsdauer; bis 1.000&nbsp;€ netto alternativ Sammelposten (5 × 20&nbsp;%)</td></tr>
<tr><td>Computer, Laptop, Software</td><td>Nutzungsdauer 1 Jahr – im Anschaffungsjahr voll absetzbar (außer im Sammelposten)</td></tr>
<tr><td>Betriebliche Fahrten mit dem Privatauto</td><td>0,30&nbsp;€ je gefahrenem km; Weg zur ersten Betriebsstätte: 0,38&nbsp;€ je vollem Entfernungs-km (einfache Strecke)</td></tr>
<tr><td>Arbeiten von zu Hause</td><td><a href="homeoffice-pauschale-selbststaendige.html">Homeoffice-Pauschale</a> 6&nbsp;€ je Tag, an dem du überwiegend zu Hause arbeitest, höchstens 1.260&nbsp;€ im Jahr – oder Arbeitszimmer, wenn es der Mittelpunkt deiner Tätigkeit ist</td></tr>
<tr><td>Bewirtung von Geschäftspartnern</td><td>70&nbsp;% der angemessenen Kosten, mit Beleg und Angaben zu Anlass und Teilnehmern; getrennt von anderen Ausgaben aufzeichnen (§&nbsp;4 Abs.&nbsp;7&nbsp;EStG)</td></tr>
<tr><td>Geschenke an Geschäftspartner</td><td>Nur wenn höchstens 50&nbsp;€ je Empfänger und Jahr (Freigrenze: darüber gar nicht absetzbar; bei Kleinunternehmern einschließlich Umsatzsteuer); getrennt aufzeichnen</td></tr>
<tr><td><strong>Nicht</strong> absetzbar: Einkommensteuer, deine eigene Kranken- und Pflegeversicherung, Privatentnahmen</td><td>Gehören nicht in die EÜR. Kranken- und Pflegeversicherung und Altersvorsorge machst du als Vorsorgeaufwendungen in der Einkommensteuererklärung geltend.</td></tr></table></div>
<p>Mehr zu Fahrten: <a href="fahrtkosten-rechner.html">Fahrtkosten-Rechner 2026</a>. Mehr zu Anschaffungen: <a href="gwg-rechner.html">GWG-Rechner</a>.</p>

<h2 class="serif" id="beispiel">Beispiel: Die EÜR einer Kleinunternehmerin</h2>
<p><strong>Mia</strong> ist selbstständige Texterin. 2025 hatte sie 19.000&nbsp;€ Umsatz, ist also 2026 Kleinunternehmerin. 2026 gehen <strong>21.600&nbsp;€</strong> Honorare auf ihrem Konto ein – damit bleibt sie unter 25.000&nbsp;€ und ist auch 2027 Kleinunternehmerin. Eine Dezember-Rechnung über 1.200&nbsp;€, die erst im Januar 2027 bezahlt wird, ist in den 21.600&nbsp;€ nicht enthalten. Ihre Ausgaben 2026, alle brutto:</p>
<div class="tblwrap"><table class="tbl sm"><tr><th>Ausgabe</th><th>Regel</th><th>Betrag</th></tr>{eu_tbl}
<tr><td colspan="2"><strong>Summe Betriebsausgaben</strong></td><td><strong>3.634&nbsp;€</strong></td></tr></table></div>
<div class="tblwrap"><table class="tbl sm"><tr><th>EÜR 2026</th><th>Betrag</th></tr>
<tr><td>Betriebseinnahmen als Kleinunternehmerin</td><td>21.600&nbsp;€</td></tr>
<tr><td>− Betriebsausgaben</td><td>3.634&nbsp;€</td></tr>
<tr><td><strong>= Gewinn</strong></td><td><strong>17.966&nbsp;€</strong></td></tr></table></div>
<p>Der Laptop kostet 1.200&nbsp;€ netto, liegt also über der GWG-Grenze – als Computer hat er aber eine Nutzungsdauer von einem Jahr und ist 2026 voll absetzbar. Der Bürostuhl liegt mit 400&nbsp;€ netto unter 800&nbsp;€ und ist ebenfalls sofort absetzbar. Abgesetzt werden jeweils die Bruttobeträge. Ihre Kranken- und Pflegeversicherung und die Einkommensteuer tauchen in der EÜR nicht auf. Wie viel Mia von ihrem Gewinn für die Steuer zurücklegen sollte, zeigt der Ratgeber <a href="steuerruecklage-berechnen.html">Steuerrücklage berechnen</a>.</p>

<h2 class="serif" id="elster">Wie reiche ich die EÜR ein – und bis wann?</h2>
<p>Die EÜR wird nach amtlich vorgeschriebenem Datensatz <strong>elektronisch</strong> übermittelt (§&nbsp;60 Abs.&nbsp;4&nbsp;EStDV) – in der Praxis als <strong>Anlage EÜR</strong> über Mein ELSTER oder eine Steuersoftware, zusammen mit der Einkommensteuererklärung. Eine formlose Aufstellung reicht nicht. Nur in Härtefällen kann das Finanzamt auf Antrag einen Papiervordruck zulassen.</p>
<div class="tblwrap"><table class="tbl"><tr><th>EÜR für</th><th>Selbst erstellt</th><th>Mit Steuerberatung</th></tr>
<tr><td>2025</td><td>31.07.2026</td><td>01.03.2027</td></tr>
<tr><td>2026</td><td>02.08.2027</td><td>29.02.2028</td></tr></table></div>
<p>Fällt das Fristende auf ein Wochenende oder einen Feiertag, verschiebt es sich auf den nächsten Werktag – deshalb der 2.&nbsp;August&nbsp;2027 und der 1.&nbsp;März&nbsp;2027. Eine <strong>Umsatzsteuererklärung</strong> müssen Kleinunternehmer ab dem Steuerjahr 2025 in der Regel nicht mehr abgeben, nur noch auf Aufforderung des Finanzamts. Die Frist für 2025 ist bereits abgelaufen – wer noch nicht abgegeben hat, sollte das zügig nachholen, sonst kann ein Verspätungszuschlag festgesetzt werden.</p>
<p><strong>Tipp:</strong> Wer seine Einnahmen und Ausgaben übers Jahr nach den Kategorien der Anlage EÜR sortiert, muss am Ende nur noch die Summen in ELSTER übertragen.</p>

<h2 class="serif" id="belege">Wie lange muss ich Belege aufbewahren?</h2>
<p>Seit 2025 gelten verkürzte Fristen (§&nbsp;147 Abs.&nbsp;3&nbsp;AO): <strong>Rechnungen und andere Buchungsbelege 8 Jahre</strong>, <strong>Bücher und Aufzeichnungen</strong> – etwa deine Einnahmen- und Ausgabenliste – <strong>10 Jahre</strong>. Die Frist beginnt jeweils mit dem Ende des Kalenderjahres, in dem der Beleg entstanden ist bzw. die letzte Eintragung gemacht wurde. Digitale Belege bewahrst du digital auf.</p>

<h2 class="serif" id="fehler">Die 5 häufigsten Fehler in der EÜR</h2>
<ol><li><strong>Rechnungsdatum statt Zahlungsdatum.</strong> Eine im Dezember geschriebene, im Januar bezahlte Rechnung gehört ins neue Jahr.</li>
<li><strong>Ausgaben netto eintragen.</strong> Kleinunternehmer verschenken so die Umsatzsteuer, die sie selbst bezahlt haben.</li>
<li><strong>Private Kosten in die EÜR schreiben.</strong> Einkommensteuer, die eigene Kranken- und Pflegeversicherung und Privatentnahmen sind keine Betriebsausgaben.</li>
<li><strong>Teure Anschaffungen sofort voll absetzen.</strong> Über 800&nbsp;€ netto (außer Computer und Software) wird abgeschrieben – bis 1.000&nbsp;€ netto alternativ über den Sammelposten.</li>
<li><strong>Belege nicht sammeln.</strong> Ohne Beleg erkennt das Finanzamt eine Ausgabe im Zweifel nicht an – am besten jeden Beleg gleich ablegen.</li></ol>

<div class="cta"><h3>Einnahmen, Ausgaben und EÜR-Übersicht in einer Datei</h3><p>Das Kleinunternehmer-Cockpit ist eine Excel-Vorlage: Einnahmen mit Zahlungsdatum und Ausgaben eintragen – die EÜR-Übersicht summiert alles nach 20 Kategorien als Grundlage für die Anlage EÜR in ELSTER. Dazu Umsatzgrenzen-Ampel und Steuerrücklage. Für Abschreibungen gibt es das <a href="afa.html" style="color:#fff">Anlagenverzeichnis &amp; den AfA-Rechner</a>.</p><a class="btn" href="cockpit.html">Kleinunternehmer-Cockpit ansehen</a></div>

<h2 class="serif" id="faq">Häufige Fragen</h2>
<div class="faq" style="max-width:none">{faq_html(EU_FAQ)}</div>

<h2 class="serif">Quellen</h2>
{sources([("§ 4 EStG – Gewinnbegriff, Abs. 3 Einnahmen-Überschuss-Rechnung, Abs. 5 nicht abziehbare Betriebsausgaben (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/estg/__4.html"),
("§ 11 EStG – Zufluss und Abfluss (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/estg/__11.html"),
("§ 6 EStG – Bewertung, Abs. 2 GWG und Abs. 2a Sammelposten (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/estg/__6.html"),
("§ 9b EStG – Umsatzsteuerrechtlicher Vorsteuerabzug (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/estg/__9b.html"),
("§ 46 EStG – Veranlagung bei Bezug von Einkünften aus nichtselbständiger Arbeit (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/estg/__46.html"),
("§ 60 EStDV – Unterlagen zur Steuererklärung (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/estdv_1955/__60.html"),
("§ 141 AO – Buchführungspflicht bestimmter Steuerpflichtiger (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/ao_1977/__141.html"),
("§ 147 AO – Ordnungsvorschriften für die Aufbewahrung von Unterlagen (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/ao_1977/__147.html"),
("§ 149 AO – Abgabe der Steuererklärungen (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/ao_1977/__149.html"),
("§ 19 UStG – Besteuerung der Kleinunternehmer (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/ustg_1980/__19.html"),
("Finanzamt Baden-Württemberg: Abgabefristen für die Jahre 2023–2027","https://finanzamt-bw.fv-bwl.de/,Lde/9361700")])}
{DISCL}
</article></div>"""
eu_head=EXTRA_CSS+ld(article_ld("EÜR für Kleinunternehmer: So funktioniert die Einnahmen-Überschuss-Rechnung",eu_desc,eu_url,EU_ISO))+ld(faq_ld(EU_FAQ))+ld(crumbs([("Solovorlagen","https://solovorlagen.de/"),("Ratgeber","https://solovorlagen.de/ratgeber.html"),("EÜR für Kleinunternehmer","https://solovorlagen.de/euer-kleinunternehmer.html")]))
page("EÜR für Kleinunternehmer: Anleitung mit Beispiel | Solovorlagen",eu_desc,eu_body,"euer-kleinunternehmer.html",eu_head)

# ---------------- Ratgeber 5: Homeoffice-Pauschale für Selbstständige ----------------
HO_ISO="2026-11-02"; HO_STAND="02.11.2026"
HO_BYLINE=f'<p class="byline">Von <a href="impressum.html">Felix Merklinger-Lötzsch</a>, Solovorlagen · Stand: <time datetime="{HO_ISO}">{HO_STAND}</time></p>'
HO_FAQ=[
("Wie hoch ist die Homeoffice-Pauschale 2026?","6 Euro für jeden Tag, an dem du überwiegend zu Hause arbeitest, höchstens 1.260 Euro im Jahr. Das entspricht 210 Homeoffice-Tagen. Die Werte gelten seit 2023 unverändert (§ 4 Abs. 5 Satz 1 Nr. 6c EStG)."),
("Können Selbstständige und Kleinunternehmer die Homeoffice-Pauschale absetzen?","Ja. Selbstständige setzen die Homeoffice-Pauschale als Betriebsausgabe in ihrer Einnahmen-Überschuss-Rechnung ab. Das gilt auch für Kleinunternehmer: Die Kleinunternehmerregelung betrifft nur die Umsatzsteuer, die Pauschale mindert den Gewinn und damit die Einkommensteuer."),
("Brauche ich für die Homeoffice-Pauschale ein eigenes Arbeitszimmer?","Nein. Ein Schreibtisch im Wohnzimmer oder eine Arbeitsecke reicht. Entscheidend ist nur, dass du an dem Tag überwiegend zu Hause arbeitest und keine erste Betriebsstätte außerhalb der Wohnung aufsuchst."),
("Zählt ein Tag mit Kundentermin als Homeoffice-Tag?","Ja, wenn du an dem Tag trotzdem mehr als die Hälfte deiner Arbeitszeit zu Hause arbeitest. Steht dir dauerhaft kein anderer Arbeitsplatz zur Verfügung, zählen auch Tage, an denen du überwiegend beim Kunden arbeitest – sofern du an dem Tag zumindest teilweise auch zu Hause arbeitest, etwa zur Vor- oder Nachbereitung. Die Fahrtkosten zum Kunden setzt du zusätzlich ab."),
("Bekomme ich die Pauschale doppelt, wenn ich angestellt und nebenberuflich selbstständig bin?","Nein. Die 6 Euro gibt es pro Tag nur einmal, auch wenn du an diesem Tag für beide Tätigkeiten zu Hause arbeitest, und der Höchstbetrag von 1.260 Euro gilt für alle Tätigkeiten zusammen. Fährst du an einem Tag ins Büro deines Arbeitgebers, gibt es für diesen Tag in der Regel keine Pauschale."),
("Zählt die Homeoffice-Pauschale bei der Kleinunternehmergrenze mit?","Nein. Für die Umsatzgrenzen von 25.000 Euro und 100.000 Euro zählen nur deine Umsätze. Die Homeoffice-Pauschale ist eine Ausgabe und senkt nur deinen Gewinn."),
("Muss ich meine Homeoffice-Tage nachweisen?","Belege für einzelne Kosten brauchst du nicht. Die Tage solltest du aber aufzeichnen und auf Nachfrage glaubhaft machen können, zum Beispiel mit einem Kalender, in dem Homeoffice-Tage und Termine außer Haus stehen.")]
ho_url="https://solovorlagen.de/homeoffice-pauschale-selbststaendige.html"
ho_desc="Homeoffice-Pauschale 2026 für Selbstständige: 6 € je Tag, bis 1.260 € als Betriebsausgabe. Voraussetzungen, Kundentermine, Arbeitszimmer und Beispiel."
ho_body=f"""<div class="wrap" style="padding-top:40px;padding-bottom:64px"><article class="article">
<p class="eyebrow"><a href="ratgeber.html">Ratgeber</a> · Steuern & Geld</p>
<h1 class="serif">Homeoffice-Pauschale 2026 für Selbstständige: 6&nbsp;€ pro Tag absetzen</h1>
{HO_BYLINE}
<div class="answer" id="antwort"><p><strong>Die Antwort in Kürze:</strong> Auch Selbstständige und Kleinunternehmer können die <strong>Homeoffice-Pauschale</strong> als Betriebsausgabe absetzen: <strong>6&nbsp;€ für jeden Tag</strong>, an dem du überwiegend zu Hause arbeitest, höchstens <strong>1.260&nbsp;€ im Jahr</strong> (210&nbsp;Tage). Ein eigenes Arbeitszimmer ist dafür nicht nötig. Hast du dauerhaft keinen anderen Arbeitsplatz, zählen auch Tage, an denen du überwiegend beim Kunden und nur zum Teil zu Hause arbeitest. Arbeitsmittel wie Laptop oder Schreibtisch und die betrieblichen Telefon- und Internetkosten setzt du zusätzlich ab.</p></div>
<nav class="toc" aria-label="Inhalt"><strong>Inhalt</strong><ol>
<li><a href="#hoehe">Wie hoch ist die Pauschale?</a></li><li><a href="#voraussetzungen">Welche Tage zählen?</a></li><li><a href="#kunden">Tage mit Kundenterminen</a></li>
<li><a href="#arbeitszimmer">Pauschale oder Arbeitszimmer?</a></li><li><a href="#zusaetzlich">Was du zusätzlich absetzen kannst</a></li><li><a href="#beispiel">Beispiel: Ein Kleinunternehmer im Homeoffice</a></li>
<li><a href="#euer">Eintrag in der EÜR</a></li><li><a href="#faq">Häufige Fragen</a></li></ol></nav>

<h2 class="serif" id="hoehe">Wie hoch ist die Homeoffice-Pauschale 2026?</h2>
<p>Die Homeoffice-Pauschale heißt im Gesetz <strong>Tagespauschale</strong> und steht in §&nbsp;4 Abs.&nbsp;5 Satz&nbsp;1 Nr.&nbsp;6c&nbsp;EStG. Sie beträgt <strong>6&nbsp;€ je Kalendertag</strong>, höchstens <strong>1.260&nbsp;€ im Jahr</strong> – das entspricht 210 Homeoffice-Tagen. Die Beträge gelten seit 2023 und sind 2026 unverändert. Für Selbstständige ist die Pauschale eine <strong>Betriebsausgabe</strong>: Sie senkt den Gewinn und damit die Einkommensteuer.</p>
<p>Mit der Pauschale sind alle Kosten für die Arbeit in der Wohnung abgegolten, also etwa anteilige Miete, Strom und Heizung. Einzelne Belege dafür brauchst du nicht.</p>

<h2 class="serif" id="voraussetzungen">Welche Tage zählen als Homeoffice-Tag?</h2>
<p>Ein Tag zählt, wenn zwei Bedingungen erfüllt sind:</p>
<ul><li><strong>Überwiegend zu Hause:</strong> Du arbeitest an diesem Tag mehr als die Hälfte deiner tatsächlichen Arbeitszeit in deiner Wohnung. Ein Schreibtisch im Wohnzimmer oder eine Arbeitsecke genügt.</li>
<li><strong>Keine erste Betriebsstätte aufgesucht:</strong> Du fährst an diesem Tag nicht in ein eigenes Büro, eine Praxis oder Werkstatt außerhalb der Wohnung. Für den Weg dorthin gibt es stattdessen die Entfernungspauschale von 0,38&nbsp;€ je Entfernungskilometer (<a href="fahrtkosten-rechner.html#entfernungspauschale">Fahrtkosten-Rechner</a>).</li></ul>
<p>Bist du außerdem angestellt, gilt die Pauschale für alle Tätigkeiten zusammen: Die 6&nbsp;€ gibt es pro Tag <strong>nur einmal</strong>, und die 1.260&nbsp;€ sind der Höchstbetrag für alle Tätigkeiten. Fährst du an einem Tag ins Büro deines Arbeitgebers (erste Tätigkeitsstätte), gibt es für diesen Tag in der Regel keine Pauschale.</p>

<h2 class="serif" id="kunden">Zählen Tage mit Kundenterminen?</h2>
<p>Ja, in zwei Fällen:</p>
<ul><li><strong>Du arbeitest trotzdem überwiegend zu Hause.</strong> Ein zweistündiger Kundentermin an einem Tag mit acht Stunden Arbeit ist kein Problem – sechs Stunden zu Hause sind mehr als die Hälfte.</li>
<li><strong>Du hast dauerhaft keinen anderen Arbeitsplatz.</strong> Dann darfst du die Pauschale auch für Tage ansetzen, an denen du überwiegend auswärts arbeitest, zum Beispiel beim Kunden – vorausgesetzt, du arbeitest an dem Tag <strong>zumindest teilweise auch zu Hause</strong>, etwa für die Vor- oder Nachbereitung (§&nbsp;4 Abs.&nbsp;5 Satz&nbsp;1 Nr.&nbsp;6c Satz&nbsp;2&nbsp;EStG). Ein Tag, an dem du gar nicht zu Hause arbeitest, zählt nicht. Als anderer Arbeitsplatz gilt jeder Platz, an dem du büromäßig arbeiten kannst – etwa ein eigenes Büro oder ein fester Schreibtisch im Coworking-Space, den du jederzeit nutzen kannst.</li></ul>
<p>Die Fahrten zum Kunden setzt du in beiden Fällen <strong>zusätzlich</strong> ab: mit dem Privatauto 0,30&nbsp;€ je gefahrenem Kilometer.</p>

<h2 class="serif" id="arbeitszimmer">Homeoffice-Pauschale oder Arbeitszimmer?</h2>
<p>Ein häusliches Arbeitszimmer kannst du nur absetzen, wenn es den <strong>Mittelpunkt deiner gesamten betrieblichen und beruflichen Tätigkeit</strong> bildet – also dort die inhaltlich wichtigsten Arbeiten stattfinden. Das trifft zum Beispiel oft auf Übersetzer, Texterinnen oder Programmierer zu, die fast nur am Schreibtisch arbeiten.</p>
<div class="tblwrap"><table class="tbl sm"><tr><th></th><th>Homeoffice-Pauschale</th><th>Häusliches Arbeitszimmer</th></tr>
<tr><td>Raum</td><td>Arbeitsecke genügt</td><td>Eigener abgeschlossener Raum, fast nur betrieblich genutzt</td></tr>
<tr><td>Voraussetzung</td><td>Tag überwiegend zu Hause gearbeitet, keine erste Betriebsstätte aufgesucht</td><td>Mittelpunkt der gesamten betrieblichen und beruflichen Tätigkeit</td></tr>
<tr><td>Abzug</td><td>6&nbsp;€ je Tag, höchstens 1.260&nbsp;€ im Jahr</td><td>Tatsächliche Kosten (anteilige Miete, Nebenkosten, Strom, Ausstattung) oder Jahrespauschale 1.260&nbsp;€</td></tr>
<tr><td>Nachweis</td><td>Homeoffice-Tage aufzeichnen</td><td>Kosten belegen und gesondert aufzeichnen; bei der Jahrespauschale nicht nötig</td></tr></table></div>
<p>Beides gleichzeitig geht nicht: Für Zeiträume, in denen du ein Arbeitszimmer absetzt, gibt es keine Tagespauschale. Die <strong>Jahrespauschale</strong> von 1.260&nbsp;€ fürs Arbeitszimmer gibt es unabhängig von der Zahl der Tage, sie sinkt aber um ein Zwölftel für jeden vollen Monat, in dem das Arbeitszimmer nicht der Mittelpunkt ist. Sind deine tatsächlichen Kosten höher, kannst du stattdessen diese absetzen. Als Kleinunternehmer setzt du dabei die Bruttobeträge an, weil du keine Vorsteuer abziehst.</p>

<h2 class="serif" id="zusaetzlich">Was kann ich zusätzlich zur Pauschale absetzen?</h2>
<ul><li><strong>Arbeitsmittel:</strong> Laptop, Monitor, Drucker, Schreibtisch oder Bürostuhl sind mit der Pauschale nicht abgegolten. Computer und Software sind im Jahr der Anschaffung voll absetzbar (außer im Sammelposten), andere Anschaffungen bis 800&nbsp;€ netto als geringwertiges Wirtschaftsgut – das prüft der <a href="gwg-rechner.html">GWG-Rechner</a>.</li>
<li><strong>Telefon und Internet:</strong> den betrieblichen Anteil deiner Kosten.</li>
<li><strong>Fahrtkosten:</strong> Fahrten zu Kunden mit 0,30&nbsp;€ je gefahrenem Kilometer – auch an Tagen, für die du die Pauschale ansetzt.</li></ul>

<h2 class="serif" id="beispiel">Beispiel: Ein Kleinunternehmer im Homeoffice</h2>
<p><strong>Jonas</strong> ist freiberuflicher Übersetzer und Dolmetscher. 2025 hatte er 22.000&nbsp;€ Umsatz, ist also 2026 Kleinunternehmer; für 2026 rechnet er mit rund 23.500&nbsp;€ – weil er auch damit unter 25.000&nbsp;€ bleibt, ist er 2027 ebenfalls Kleinunternehmer. Er arbeitet am Schreibtisch im Wohnzimmer und hat kein Büro und keinen Coworking-Platz. 2026 arbeitet er an 220 Tagen:</p>
<div class="tblwrap"><table class="tbl sm"><tr><th>Arbeitstage 2026</th><th>Tage</th><th>Pauschale</th></tr>
<tr><td>Überwiegend zu Hause übersetzt</td><td>185</td><td>185 × 6&nbsp;€ = 1.110&nbsp;€</td></tr>
<tr><td>Überwiegend beim Kunden gedolmetscht, Vor- und Nachbereitung zu Hause (kein anderer Arbeitsplatz)</td><td>35</td><td>35 × 6&nbsp;€ = 210&nbsp;€</td></tr>
<tr><td>Zusammen</td><td>220</td><td>1.320&nbsp;€</td></tr>
<tr><td colspan="2"><strong>Abziehbar (Höchstbetrag)</strong></td><td><strong>1.260&nbsp;€</strong></td></tr></table></div>
<p>Weil Jonas dauerhaft keinen anderen Arbeitsplatz hat und an diesen Tagen auch zu Hause arbeitet, zählen auch die 35 Tage beim Kunden. Er erreicht damit den Höchstbetrag von <strong>1.260&nbsp;€</strong>. Zusätzlich setzt er die Fahrten zu den Kunden ab: 35 Tage × 50&nbsp;km hin und zurück = 1.750&nbsp;km × 0,30&nbsp;€ = <strong>525&nbsp;€</strong>.</p>
<p><strong>Variante:</strong> Hätte Jonas einen festen Schreibtisch in einem Coworking-Space, den er jederzeit nutzen kann, zählten nur die 185 Tage, an denen er überwiegend zu Hause arbeitet: 185 × 6&nbsp;€ = <strong>1.110&nbsp;€</strong>. Die Kosten für den Coworking-Platz wären dann eigene Betriebsausgaben.</p>
<p>Wie viel Steuer die Pauschale spart, hängt vom persönlichen Grenzsteuersatz ab: Bei 25&nbsp;% bringen 1.260&nbsp;€ weniger Gewinn 315&nbsp;€ weniger Einkommensteuer. An den Umsatzgrenzen der <a href="kleinunternehmerregelung-grenzen.html">Kleinunternehmerregelung</a> ändert die Pauschale nichts – dort zählen nur deine Umsätze.</p>

<h2 class="serif" id="euer">Wie trage ich die Homeoffice-Pauschale in die EÜR ein?</h2>
<p>Selbstständige tragen die Pauschale als Betriebsausgabe in die <a href="euer-kleinunternehmer.html">Einnahmen-Überschuss-Rechnung</a> ein, die sie als Anlage EÜR mit der Einkommensteuererklärung übermitteln. Weil kein Geld fließt, gibt es keinen Beleg – halte stattdessen fest, an welchen Tagen du überwiegend zu Hause gearbeitet hast und an welchen Tagen du beim Kunden warst. Ein einfacher Kalender reicht. Die Pauschale gilt pro Person: Arbeiten zwei Selbstständige in derselben Wohnung, kann jeder sie für seine eigenen Homeoffice-Tage ansetzen.</p>

<div class="cta"><h3>Alle Betriebsausgaben an einem Ort</h3><p>Das Kleinunternehmer-Cockpit ist eine Excel-Vorlage: Einnahmen mit Zahlungsdatum und Ausgaben eintragen – die EÜR-Übersicht summiert alles nach 20 Kategorien als Grundlage für die Anlage EÜR in ELSTER. Dazu Umsatzgrenzen-Ampel und Steuerrücklage. Für Fahrten zum Kunden gibt es das <a href="fahrtenbuch.html" style="color:#fff">Fahrtenbuch mit Fahrtkosten-Rechner</a>.</p><a class="btn" href="cockpit.html">Kleinunternehmer-Cockpit ansehen</a></div>

<h2 class="serif" id="faq">Häufige Fragen</h2>
<div class="faq" style="max-width:none">{faq_html(HO_FAQ)}</div>

<h2 class="serif">Quellen</h2>
{sources([("§ 4 EStG – Abs. 5 Satz 1 Nr. 6b (Arbeitszimmer) und Nr. 6c (Tagespauschale) (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/estg/__4.html"),
("BMF-Schreiben vom 15.08.2023 – Betätigung in der häuslichen Wohnung: Arbeitszimmer und Tagespauschale (Amtliches Lohnsteuer-Handbuch 2026, Anhang 19 I)","https://lsth.bundesfinanzministerium.de/lsth/2026/B-Anhaenge/Anhang-19/I/inhalt.html"),
("§ 9 EStG – Werbungskosten, Abs. 5 entsprechende Anwendung für Arbeitnehmer (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/estg/__9.html"),
("§ 9b EStG – Umsatzsteuerrechtlicher Vorsteuerabzug (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/estg/__9b.html"),
("§ 19 UStG – Besteuerung der Kleinunternehmer (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/ustg_1980/__19.html")])}
{DISCL}
</article></div>"""
ho_head=EXTRA_CSS+ld(article_ld("Homeoffice-Pauschale 2026 für Selbstständige: 6 € pro Tag absetzen",ho_desc,ho_url,HO_ISO))+ld(faq_ld(HO_FAQ))+ld(crumbs([("Solovorlagen","https://solovorlagen.de/"),("Ratgeber","https://solovorlagen.de/ratgeber.html"),("Homeoffice-Pauschale für Selbstständige","https://solovorlagen.de/homeoffice-pauschale-selbststaendige.html")]))
page("Homeoffice-Pauschale 2026 für Selbstständige | Solovorlagen",ho_desc,ho_body,"homeoffice-pauschale-selbststaendige.html",ho_head)

# ---------------- Ratgeber 6: Nebengewerbe anmelden ----------------
NG_ISO="2026-11-09"; NG_STAND="09.11.2026"
NG_BYLINE=f'<p class="byline">Von <a href="impressum.html">Felix Merklinger-Lötzsch</a>, Solovorlagen · Stand: <time datetime="{NG_ISO}">{NG_STAND}</time></p>'
NG_FAQ=[
("Wo melde ich ein Nebengewerbe an?","Beim Gewerbeamt (Ordnungsamt) der Gemeinde, in der du dein Gewerbe betreibst – in vielen Gemeinden auch online. Es gibt kein eigenes Formular für Nebengewerbe: Du füllst die normale Gewerbeanmeldung aus. Freiberufler melden sich nicht beim Gewerbeamt, sondern nur beim Finanzamt."),
("Was kostet es, ein Nebengewerbe anzumelden?","Die Gebühr legt die Gemeinde fest, meist liegt sie zwischen etwa 15 und 65 Euro. Die Anmeldung einer freiberuflichen Tätigkeit beim Finanzamt ist kostenlos."),
("Bis wann muss ich das Nebengewerbe anmelden?","Die Gewerbeanzeige muss gleichzeitig mit dem Beginn erfolgen (§ 14 GewO), also spätestens am ersten Tag. Wer sie nicht oder zu spät erstattet, handelt ordnungswidrig; möglich ist ein Bußgeld bis 1.000 Euro. Den Fragebogen zur steuerlichen Erfassung schickst du innerhalb eines Monats nach Beginn an das Finanzamt."),
("Kann ich mit einem Nebengewerbe Kleinunternehmer sein?","Ja. Im Gründungsjahr darf dein Umsatz 25.000 Euro nicht überschreiten, ab dem Folgejahr gilt: Vorjahr höchstens 25.000 Euro und laufendes Jahr höchstens 100.000 Euro. Es zählen die Umsätze aller deiner selbstständigen Tätigkeiten zusammen, dein Gehalt aus dem Angestelltenjob zählt nicht mit."),
("Ab wann muss ich für ein Nebengewerbe eine Steuererklärung abgeben?","Wenn du als Angestellter neben deinem Gehalt mehr als 410 Euro Einkünfte im Jahr hast, zum Beispiel Gewinn aus dem Nebengewerbe (§ 46 Abs. 2 Nr. 1 EStG). Dann gehört auch die Anlage EÜR dazu. Liegen deine Einkünfte ohne Lohnsteuerabzug insgesamt bei höchstens 410 Euro, fällt darauf im Ergebnis keine Einkommensteuer an; bis 820 Euro wird die Steuer gemildert (Härteausgleich)."),
("Muss ich für ein Nebengewerbe Gewerbesteuer zahlen?","Erst wenn der Gewerbeertrag den Freibetrag von 24.500 Euro im Jahr übersteigt (§ 11 GewStG). Bei den meisten Nebengewerben fällt deshalb keine Gewerbesteuer an. Den IHK-Beitrag zahlst du nicht, solange dein Gewerbeertrag höchstens 5.200 Euro beträgt und du nicht im Handelsregister eingetragen bist."),
("Zahle ich mit Nebengewerbe mehr Krankenversicherung?","Wer als Angestellter gesetzlich pflichtversichert ist und das Gewerbe nebenberuflich betreibt, bleibt in der Regel über den Job versichert; auf den Gewinn aus dem Nebengewerbe fallen keine zusätzlichen Kassenbeiträge an, solange keine Rente oder Versorgungsbezüge bezogen werden. Freiwillig gesetzlich Versicherte zahlen dagegen auch auf den Gewinn Beiträge.")]
ng_url="https://solovorlagen.de/nebengewerbe-anmelden.html"
ng_desc="Nebengewerbe anmelden 2026: Gewerbeamt, Fragebogen ans Finanzamt, Kosten, Kleinunternehmerregelung, Steuern und Krankenversicherung – mit Beispiel."
ng_body=f"""<div class="wrap" style="padding-top:40px;padding-bottom:64px"><article class="article">
<p class="eyebrow"><a href="ratgeber.html">Ratgeber</a> · Gründen & Anmelden</p>
<h1 class="serif">Nebengewerbe anmelden 2026: Ablauf, Kosten und Steuern</h1>
{NG_BYLINE}
<div class="answer" id="antwort"><p><strong>Die Antwort in Kürze:</strong> Ein Nebengewerbe meldest du wie jedes Gewerbe beim <strong>Gewerbeamt</strong> deiner Gemeinde an – spätestens zum Start, die Gebühr liegt meist bei etwa <strong>15 bis 65&nbsp;€</strong>. Danach schickst du innerhalb eines Monats den <strong>Fragebogen zur steuerlichen Erfassung</strong> über ELSTER ans Finanzamt und kannst dort die <strong>Kleinunternehmerregelung</strong> wählen. Freiberufler melden sich nur beim Finanzamt. Der Gewinn wird zusammen mit deinem Gehalt versteuert: Ab mehr als <strong>410&nbsp;€</strong> Gewinn im Jahr musst du eine Steuererklärung abgeben. Gewerbesteuer fällt erst an, wenn der Gewerbeertrag <strong>24.500&nbsp;€</strong> übersteigt.</p></div>
<nav class="toc" aria-label="Inhalt"><strong>Inhalt</strong><ol>
<li><a href="#schritte">Anmeldung Schritt für Schritt</a></li><li><a href="#freiberuflich">Gewerbe oder freiberuflich?</a></li><li><a href="#kosten">Was kostet die Anmeldung?</a></li>
<li><a href="#kleinunternehmer">Nebengewerbe als Kleinunternehmer</a></li><li><a href="#grenzen">Steuern und Beiträge: 4 wichtige Grenzen</a></li><li><a href="#versicherung">Krankenversicherung und Rente</a></li>
<li><a href="#arbeitgeber">Muss der Arbeitgeber zustimmen?</a></li><li><a href="#beispiel">Beispiel: Mias Vintage-Shop</a></li><li><a href="#faq">Häufige Fragen</a></li></ol></nav>

<h2 class="serif" id="schritte">Wie melde ich ein Nebengewerbe an?</h2>
<p>Ein Nebengewerbe ist rechtlich ein ganz normales Gewerbe – nur betreibst du es neben deinem Hauptjob. Es gibt kein eigenes Formular und keine eigene Rechtsform. So gehst du vor:</p>
<ol><li><strong>Klären, ob du überhaupt ein Gewerbe hast.</strong> Freiberufliche Tätigkeiten wie Übersetzen oder Unterrichten brauchen keine Gewerbeanmeldung (siehe <a href="#freiberuflich">nächster Abschnitt</a>). Für manche Gewerbe brauchst du vorher eine Erlaubnis oder Eintragung, etwa für zulassungspflichtige Handwerke oder als Makler.</li>
<li><strong>Arbeitsvertrag prüfen.</strong> Steht dort, dass du Nebentätigkeiten anzeigen musst, informierst du deinen Arbeitgeber (mehr <a href="#arbeitgeber">unten</a>).</li>
<li><strong>Gewerbe beim Gewerbeamt anmelden.</strong> Die Anzeige muss <strong>gleichzeitig mit dem Beginn</strong> erfolgen (§&nbsp;14&nbsp;GewO). In vielen Gemeinden geht das online, sonst vor Ort mit Personalausweis. Das Gewerbeamt informiert unter anderem das Finanzamt und die IHK bzw. Handwerkskammer.</li>
<li><strong>Fragebogen zur steuerlichen Erfassung ausfüllen.</strong> Innerhalb eines Monats nach Beginn übermittelst du ihn elektronisch über <strong>Mein ELSTER</strong> (§&nbsp;138 Abs.&nbsp;1b und 4&nbsp;AO). Dort schätzt du Umsatz und Gewinn für dieses und das nächste Jahr und entscheidest dich für oder gegen die Kleinunternehmerregelung. Danach bekommst du deine Steuernummer.</li>
<li><strong>Buchhaltung einrichten.</strong> Ab der ersten Einnahme zeichnest du Einnahmen und Ausgaben auf – sie sind die Grundlage für deine <a href="euer-kleinunternehmer.html">Einnahmen-Überschuss-Rechnung</a>. Lege außerdem einen Teil jedes Gewinns für die Steuer zurück.</li></ol>
<p>Wer die Gewerbeanzeige nicht, falsch oder zu spät erstattet, handelt ordnungswidrig; das Bußgeld kann bis zu <strong>1.000&nbsp;€</strong> betragen (§&nbsp;146 Abs.&nbsp;2 Nr.&nbsp;2 und Abs.&nbsp;3&nbsp;GewO).</p>

<h2 class="serif" id="freiberuflich">Gewerbe oder freiberuflich – muss ich zum Gewerbeamt?</h2>
<p>Nur Gewerbetreibende melden sich beim Gewerbeamt. <strong>Freiberufler</strong> im Sinne von §&nbsp;18&nbsp;EStG zeigen die Aufnahme ihrer Tätigkeit nur beim Finanzamt an – ebenfalls mit dem Fragebogen zur steuerlichen Erfassung (§&nbsp;138 Abs.&nbsp;1&nbsp;AO). Sie zahlen keine Gewerbesteuer und sind nicht Mitglied der IHK.</p>
<div class="tblwrap"><table class="tbl sm"><tr><th>Typisch Gewerbe</th><th>Typisch freiberuflich</th></tr>
<tr><td>Online-Shop, Verkauf auf Etsy oder eBay mit Gewinnabsicht</td><td>Übersetzen, Dolmetschen, Journalismus</td></tr>
<tr><td>Handwerk, Hausmeister- und Reinigungsservice</td><td>Unterrichten, Nachhilfe, Coaching mit Lehrcharakter</td></tr>
<tr><td>Handel und Vermittlung, Social-Media-Betreuung</td><td>Künstlerische und schriftstellerische Tätigkeit</td></tr></table></div>
<p>Die Grenze ist nicht immer eindeutig: Grafikdesign kann zum Beispiel künstlerisch und damit freiberuflich oder gewerblich sein, und Coaching kann je nach Ausgestaltung auch gewerblich sein. Im Zweifel entscheidet das Finanzamt anhand deiner Angaben im Fragebogen.</p>

<h2 class="serif" id="kosten">Was kostet die Anmeldung?</h2>
<p>Die Gebühr für die Gewerbeanmeldung legt jede Gemeinde selbst fest; meist liegt sie zwischen etwa <strong>15 und 65&nbsp;€</strong>, in kleinen Gemeinden eher am unteren Ende. Der Fragebogen ans Finanzamt ist kostenlos. Laufende Pflichtkosten gibt es bei einem kleinen Nebengewerbe oft keine: Den <strong>IHK-Beitrag</strong> zahlst du nicht, solange du nicht im Handelsregister eingetragen bist und dein Gewerbeertrag höchstens <strong>5.200&nbsp;€</strong> im Jahr beträgt (§&nbsp;3 Abs.&nbsp;3&nbsp;IHKG). Gründer, die in den fünf Jahren davor keine gewerblichen oder selbstständigen Einkünfte hatten, sind im Gründungsjahr und im Jahr danach sogar bis 25.000&nbsp;€ Gewerbeertrag beitragsfrei. Gehörst du als Handwerker zur Handwerkskammer, gelten deren eigene Beitragsregeln. Ein eigenes Geschäftskonto ist für Einzelunternehmer nicht vorgeschrieben, macht die Buchhaltung aber deutlich übersichtlicher.</p>

<h2 class="serif" id="kleinunternehmer">Kann ich mit einem Nebengewerbe Kleinunternehmer sein?</h2>
<p>Ja – und für die meisten Nebengewerbe ist das der Normalfall. Als Kleinunternehmer nach §&nbsp;19&nbsp;UStG weist du keine Umsatzsteuer auf deinen Rechnungen aus und gibst keine Umsatzsteuer-Voranmeldungen ab. Es gelten dieselben Grenzen wie für alle Kleinunternehmer:</p>
<ul><li><strong>Im Gründungsjahr:</strong> Der Umsatz darf <strong>25.000&nbsp;€</strong> nicht überschreiten – sonst endet die Regelung sofort. Eine Hochrechnung aufs volle Jahr gibt es nicht.</li>
<li><strong>Ab dem Folgejahr:</strong> Umsatz im Vorjahr höchstens <strong>25.000&nbsp;€</strong> und im laufenden Jahr höchstens <strong>100.000&nbsp;€</strong>.</li></ul>
<p>Wichtig: Die Grenzen gelten <strong>pro Person</strong>. Hast du mehrere selbstständige Tätigkeiten, zählen ihre Umsätze zusammen. Dein <strong>Gehalt</strong> aus dem Angestelltenjob ist dagegen kein Umsatz und zählt nicht mit. Alle Details stehen im Ratgeber zur <a href="kleinunternehmerregelung-grenzen.html">Kleinunternehmerregelung 2026</a>; wo du gerade stehst, zeigt der kostenlose <a href="grenzen-check.html">Umsatzgrenzen-Check</a>. Auf jede Rechnung gehört ein Hinweis auf die Steuerbefreiung – fertige Formulierungen gibt es im <a href="rechnungstext-kleinunternehmer.html">Rechnungstext-Generator</a>.</p>

<h2 class="serif" id="grenzen">Welche Steuern und Beiträge fallen an? 4 wichtige Grenzen</h2>
<div class="tblwrap"><table class="tbl sm"><tr><th>Grenze</th><th>Was sie bedeutet</th></tr>
<tr><td><strong>410&nbsp;€</strong> Einkünfte neben dem Gehalt</td><td>Darüber musst du als Angestellter eine Einkommensteuererklärung abgeben (§&nbsp;46 Abs.&nbsp;2 Nr.&nbsp;1&nbsp;EStG). Bis 410&nbsp;€ fällt darauf im Ergebnis keine Einkommensteuer an, bis 820&nbsp;€ wird die Steuer gemildert (Härteausgleich, §&nbsp;46 Abs.&nbsp;3&nbsp;EStG, §&nbsp;70&nbsp;EStDV).</td></tr>
<tr><td><strong>5.200&nbsp;€</strong> Gewerbeertrag</td><td>Bis hierhin kein IHK-Beitrag, wenn du nicht im Handelsregister eingetragen bist (§&nbsp;3 Abs.&nbsp;3&nbsp;IHKG).</td></tr>
<tr><td><strong>24.500&nbsp;€</strong> Gewerbeertrag</td><td>Freibetrag bei der Gewerbesteuer (§&nbsp;11&nbsp;GewStG). Erst was darüber liegt, wird besteuert – und größtenteils auf die Einkommensteuer angerechnet (§&nbsp;35&nbsp;EStG).</td></tr>
<tr><td><strong>25.000&nbsp;€</strong> Umsatz</td><td>Kleinunternehmergrenze für das Gründungsjahr und für den Vorjahresumsatz (§&nbsp;19&nbsp;UStG).</td></tr></table></div>
<p>Bei der 410-€-Grenze zählt die Summe deiner Einkünfte ohne Lohnsteuerabzug – beim Nebengewerbe also dein <strong>Gewinn</strong> (Einnahmen minus Betriebsausgaben, nicht der Umsatz), dazu etwa Mieteinkünfte. Der Gewerbeertrag entspricht bei kleinen Nebengewerben meist ungefähr dem Gewinn.</p>
<h3>Wie wird der Gewinn versteuert?</h3>
<p>Der Gewinn aus dem Nebengewerbe wird zu deinem Gehalt addiert und mit deinem <strong>persönlichen Steuersatz</strong> versteuert. Weil auf dein Gehalt schon Lohnsteuer einbehalten wurde, führt der zusätzliche Gewinn meist zu einer <strong>Nachzahlung</strong>. Ist sie hoch genug, setzt das Finanzamt außerdem vierteljährliche Vorauszahlungen fest. Wie du eine Rücklage anlegst, erklärt der Ratgeber <a href="steuerruecklage-berechnen.html">Steuerrücklage berechnen</a>. Neben einem Gehalt rechnest du dabei nicht mit dem Durchschnitts-, sondern mit deinem <strong>Grenzsteuersatz</strong>, denn der Zusatzgewinn wird obendrauf besteuert.</p>

<h2 class="serif" id="versicherung">Krankenversicherung und Rente: Was ändert sich?</h2>
<ul><li><strong>Gesetzlich pflichtversicherte Angestellte:</strong> Du bleibst über deinen Job versichert, solange die Selbstständigkeit nicht hauptberuflich ist (§&nbsp;5 Abs.&nbsp;5 SGB&nbsp;V). Wer mehr als 20 Stunden pro Woche angestellt ist und mehr als die Hälfte der monatlichen Bezugsgröße verdient, gilt nach den Grundsätzen der Krankenkassen in der Regel nicht als hauptberuflich selbstständig – anders kann es sein, wenn du für das Gewerbe regelmäßig Mitarbeiter beschäftigst. Auf den Gewinn aus dem Nebengewerbe fallen dann keine zusätzlichen Kassenbeiträge an – außer du beziehst daneben eine Rente oder Versorgungsbezüge (§&nbsp;226 SGB&nbsp;V).</li>
<li><strong>Freiwillig gesetzlich Versicherte</strong> (z.&nbsp;B. mit Gehalt über der Versicherungspflichtgrenze): Die Beiträge richten sich nach allen Einnahmen, also auch nach dem Gewinn aus dem Nebengewerbe – bis zur Beitragsbemessungsgrenze.</li>
<li><strong>Privat Versicherte:</strong> Der Beitrag hängt nicht vom Einkommen ab, das Nebengewerbe ändert daran nichts.</li>
<li><strong>Familienversicherte</strong>, etwa Studierende oder Ehepartner ohne eigenes Einkommen, verlieren die Familienversicherung, wenn ihr Einkommen eine Grenze übersteigt oder sie hauptberuflich selbstständig sind (§&nbsp;10 SGB&nbsp;V). Sprich in diesem Fall vorher mit deiner Krankenkasse.</li></ul>
<p><strong>Rentenversicherung:</strong> Die meisten Selbstständigen sind nicht rentenversicherungspflichtig. Ausnahmen regelt §&nbsp;2 SGB&nbsp;VI, unter anderem für selbstständige Lehrkräfte ohne eigene Angestellte, in die Handwerksrolle eingetragene Handwerker und Selbstständige, die auf Dauer im Wesentlichen nur für einen Auftraggeber arbeiten und keine Angestellten haben. Das gilt auch nebenberuflich; versicherungsfrei bleibt nur eine geringfügige selbstständige Tätigkeit (§&nbsp;5 Abs.&nbsp;2 SGB&nbsp;VI). Wer nebenbei etwa Nachhilfe gibt, sollte das mit der Deutschen Rentenversicherung klären.</p>

<h2 class="serif" id="arbeitgeber">Muss mein Arbeitgeber zustimmen?</h2>
<p>Eine Nebentätigkeit ist grundsätzlich erlaubt. Viele Arbeits- und Tarifverträge verlangen aber, dass du sie <strong>vorher anzeigst</strong> oder genehmigen lässt – schau deshalb in deinen Vertrag. Untersagen darf der Arbeitgeber das Nebengewerbe in der Regel nur, wenn seine berechtigten Interessen beeinträchtigt sind, etwa weil du ihm Konkurrenz machst oder deine Arbeitsleistung leidet. Beamtinnen und Beamte brauchen für die meisten Nebentätigkeiten eine Genehmigung ihres Dienstherrn.</p>

<h2 class="serif" id="beispiel">Beispiel: Mias Vintage-Shop</h2>
<p><strong>Mia</strong> ist in Vollzeit als Bürokauffrau angestellt und gesetzlich pflichtversichert. Am 2.&nbsp;März&nbsp;2026 startet sie nebenbei einen Online-Shop, in dem sie angekaufte Vintage-Kleidung weiterverkauft. Sie meldet das Gewerbe am selben Tag online an (Gebühr in ihrer Gemeinde: 26&nbsp;€), schickt im März den Fragebogen über ELSTER und wählt die Kleinunternehmerregelung. Ihre Zahlen für 2026:</p>
<div class="tblwrap"><table class="tbl sm"><tr><th>2026</th><th>Betrag</th><th>Folge</th></tr>
<tr><td>Umsatz (März bis Dezember)</td><td>8.400&nbsp;€</td><td>Unter 25.000&nbsp;€: 2026 Klein&shy;unternehmerin, 2027 ebenfalls (bei höchstens 100.000&nbsp;€ Umsatz 2027)</td></tr>
<tr><td>Betriebs&shy;ausgaben (Wareneinkauf, Verpackung, Porto, Shop-Gebühren, Anmeldegebühr)</td><td>−&nbsp;5.100&nbsp;€</td><td>als Klein&shy;unternehmerin brutto angesetzt</td></tr>
<tr><td><strong>Gewinn</strong></td><td><strong>3.300&nbsp;€</strong></td><td>Über 410&nbsp;€: Steuer&shy;erklärung mit Anlage EÜR ist Pflicht</td></tr>
<tr><td>Gewerbe&shy;ertrag (hier gleich Gewinn)</td><td>3.300&nbsp;€</td><td>Unter 24.500&nbsp;€: keine Gewerbe&shy;steuer; unter 5.200&nbsp;€: kein IHK-Beitrag</td></tr></table></div>
<p>Die 3.300&nbsp;€ Gewinn werden zu Mias Gehalt addiert. Liegt ihr persönlicher Grenzsteuersatz bei 30&nbsp;%, zahlt sie für 2026 rund <strong>1.000&nbsp;€ Einkommensteuer</strong> nach (ohne Kirchensteuer) – Geld, das sie am besten schon übers Jahr zurücklegt. Zusätzliche Krankenkassenbeiträge zahlt sie nicht, weil sie über ihren Vollzeitjob pflichtversichert ist, keine Mitarbeiter beschäftigt und keine Rente bezieht.</p>

<div class="cta"><h3>Umsatz, Ausgaben und Grenzen im Blick</h3><p>Das Kleinunternehmer-Cockpit ist eine Excel-Vorlage: Einnahmen mit Zahlungsdatum und Ausgaben eintragen – die Umsatzgrenzen-Ampel zeigt, wo du stehst, mit einem Schalter auch für das Gründungsjahr. Dazu Gewinn, EÜR-Übersicht nach 20 Kategorien als Grundlage für die Anlage EÜR und die Steuerrücklage.</p><a class="btn" href="cockpit.html">Kleinunternehmer-Cockpit ansehen</a></div>

<h2 class="serif" id="faq">Häufige Fragen</h2>
<div class="faq" style="max-width:none">{faq_html(NG_FAQ)}</div>

<h2 class="serif">Quellen</h2>
{sources([("§ 14 GewO – Anzeigepflicht (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/gewo/__14.html"),
("§ 146 GewO – Verletzung sonstiger Vorschriften, Bußgeld (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/gewo/__146.html"),
("§ 138 AO – Anzeigen über die Erwerbstätigkeit (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/ao_1977/__138.html"),
("§ 18 EStG – Selbständige Arbeit (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/estg/__18.html"),
("§ 46 EStG – Veranlagung bei Bezug von Einkünften aus nichtselbständiger Arbeit (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/estg/__46.html"),
("§ 70 EStDV – Ausgleich von Härten in bestimmten Fällen (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/estdv_1955/__70.html"),
("§ 11 GewStG – Steuermesszahl und Freibetrag (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/gewstg/__11.html"),
("§ 35 EStG – Steuerermäßigung bei Einkünften aus Gewerbebetrieb (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/estg/__35.html"),
("§ 3 IHKG – Beitragsfreistellung (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/ihkg/__3.html"),
("§ 19 UStG – Besteuerung der Kleinunternehmer (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/ustg_1980/__19.html"),
("§ 5 SGB V – Versicherungspflicht, Abs. 5 hauptberuflich Selbständige (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/sgb_5/__5.html"),
("§ 10 SGB V – Familienversicherung (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/sgb_5/__10.html"),
("§ 226 SGB V – Beitragspflichtige Einnahmen versicherungspflichtig Beschäftigter (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/sgb_5/__226.html"),
("GKV-Spitzenverband: Grundsätzliche Hinweise zum Begriff der hauptberuflich selbstständigen Erwerbstätigkeit (20.03.2019)","https://www.informationsportal.de/wp-content/uploads/document__5294__12-grundsaetzliche-hinweise-hauptberuflichkeit.pdf"),
("§ 2 SGB VI – Selbständig Tätige (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/sgb_6/__2.html"),
("selbststaendigkeit.de: Gewerbe anmelden – Kosten im Überblick","https://selbststaendigkeit.de/gewerbe-anmelden/gewerbe-anmelden-kosten/")])}
{DISCL}
</article></div>"""
ng_head=EXTRA_CSS+ld(article_ld("Nebengewerbe anmelden 2026: Ablauf, Kosten und Steuern",ng_desc,ng_url,NG_ISO))+ld(faq_ld(NG_FAQ))+ld(crumbs([("Solovorlagen","https://solovorlagen.de/"),("Ratgeber","https://solovorlagen.de/ratgeber.html"),("Nebengewerbe anmelden","https://solovorlagen.de/nebengewerbe-anmelden.html")]))
page("Nebengewerbe anmelden 2026: Kosten & Steuern | Solovorlagen",ng_desc,ng_body,"nebengewerbe-anmelden.html",ng_head)

# ---------------- Ratgeber: E-Rechnung für Kleinunternehmer ----------------
ER_ISO="2026-11-16"; ER_STAND="16.11.2026"
ER_BYLINE=f'<p class="byline">Von <a href="impressum.html">Felix Merklinger-Lötzsch</a>, Solovorlagen · Stand: <time datetime="{ER_ISO}">{ER_STAND}</time></p>'
ER_FAQ=[
("Müssen Kleinunternehmer E-Rechnungen ausstellen?","Nein. Rechnungen von Kleinunternehmern dürfen nach § 34a UStDV stets als sonstige Rechnung übermittelt werden, also auf Papier oder zum Beispiel als PDF. Diese Ausnahme ist nicht befristet und gilt auch ab 2027 und 2028, solange du Kleinunternehmer bist."),
("Müssen Kleinunternehmer E-Rechnungen empfangen können?","Ja. Seit dem 1. Januar 2025 müssen alle Unternehmer im Inland E-Rechnungen empfangen können, auch Kleinunternehmer. Dafür reicht ein E-Mail-Postfach; ein eigenes Postfach nur für E-Rechnungen ist nicht nötig. Du brauchst aber ein Programm, mit dem du die Datei lesbar anzeigen kannst."),
("Ist eine PDF-Rechnung eine E-Rechnung?","Nein. Eine E-Rechnung ist eine Rechnung in einem strukturierten elektronischen Format, das sich maschinell verarbeiten lässt, zum Beispiel XRechnung oder ZUGFeRD ab Version 2.0.1 (außer den Profilen MINIMUM und BASIC-WL). Eine einfache PDF-Datei ist eine sonstige Rechnung."),
("Wie lange muss ich E-Rechnungen aufbewahren?","Acht Jahre, gerechnet ab dem Ende des Kalenderjahres, in dem die Rechnung ausgestellt wurde (§ 14b UStG). Aufzubewahren ist mindestens der strukturierte Teil, also die XML-Daten, in unveränderter Form. Ein Ausdruck allein reicht nicht."),
("Was gilt, wenn ich kein Kleinunternehmer mehr bin?","Dann gelten die allgemeinen Regeln: 2027 darfst du Geschäftskunden im Inland weiter Papier- oder PDF-Rechnungen schicken, wenn dein Gesamtumsatz im Vorjahr höchstens 800.000 Euro betrug. Ab 2028 musst du inländischen Geschäftskunden E-Rechnungen ausstellen. Ausgenommen bleiben zum Beispiel Kleinbetragsrechnungen bis 250 Euro."),
("Brauchen Privatkunden eine E-Rechnung?","Nein. Die E-Rechnungspflicht betrifft nur Leistungen an andere Unternehmer für deren Unternehmen. Privatkunden bekommen weiter Papier- oder PDF-Rechnungen; eine E-Rechnung darfst du ihnen nur mit ihrer Zustimmung schicken."),
("Darf ich als Kleinunternehmer freiwillig E-Rechnungen schreiben?","Ja. Auch dann gehören die Pflichtangaben nach § 34a UStDV und der Hinweis auf die Steuerbefreiung für Kleinunternehmer in die Rechnung. Privatkunden müssen einer E-Rechnung zustimmen.")]
er_url="https://solovorlagen.de/e-rechnung-kleinunternehmer.html"
er_desc="E-Rechnung für Kleinunternehmer: Ausstellen ist keine Pflicht, Empfangen schon. Zeitplan 2025–2028, PDF oder XRechnung, Aufbewahrung und Beispiel."
er_body=f"""<div class="wrap" style="padding-top:40px;padding-bottom:64px"><article class="article">
<p class="eyebrow"><a href="ratgeber.html">Ratgeber</a> · Rechnungen</p>
<h1 class="serif">E-Rechnung für Kleinunternehmer: Was 2027 und 2028 gilt</h1>
{ER_BYLINE}
<div class="answer" id="antwort"><p><strong>Die Antwort in Kürze:</strong> Als Kleinunternehmer musst du <strong>keine E-Rechnungen ausstellen</strong> – weder 2027 noch 2028. Deine Rechnungen darfst du weiter auf Papier oder als PDF verschicken (§&nbsp;34a&nbsp;UStDV). <strong>Empfangen</strong> können musst du E-Rechnungen aber schon seit dem 1.&nbsp;Januar&nbsp;2025; dafür reicht ein E-Mail-Postfach. Erhaltene E-Rechnungen bewahrst du <strong>acht Jahre</strong> im Originalformat auf. Erst wenn du kein Kleinunternehmer mehr bist, kann die Pflicht zum Ausstellen greifen – für Geschäftskunden im Inland spätestens ab 2028.</p></div>
<nav class="toc" aria-label="Inhalt"><strong>Inhalt</strong><ol>
<li><a href="#was">Was ist eine E-Rechnung?</a></li><li><a href="#ausstellen">Muss ich E-Rechnungen ausstellen?</a></li><li><a href="#empfangen">E-Rechnungen empfangen</a></li>
<li><a href="#zeitplan">Zeitplan 2025 bis 2028</a></li><li><a href="#grenze">Wenn du kein Kleinunternehmer mehr bist</a></li><li><a href="#aufbewahren">E-Rechnungen aufbewahren</a></li>
<li><a href="#beispiel">Beispiel: Saras Übersetzungsbüro</a></li><li><a href="#faq">Häufige Fragen</a></li></ol></nav>

<h2 class="serif" id="was">Was ist eine E-Rechnung – und was nicht?</h2>
<p>Seit 2025 unterscheidet das Umsatzsteuergesetz zwei Arten von Rechnungen (§&nbsp;14&nbsp;Abs.&nbsp;1&nbsp;UStG):</p>
<ul><li><strong>E-Rechnung:</strong> eine Rechnung in einem <strong>strukturierten elektronischen Format</strong>, das ein Programm automatisch auslesen kann und das der europäischen Norm EN&nbsp;16931 entspricht. Typische Formate sind <strong>XRechnung</strong> (reine XML-Datei) und <strong>ZUGFeRD</strong> ab Version 2.0.1 (PDF mit eingebetteter XML-Datei; die Profile MINIMUM und BASIC-WL reichen nicht).</li>
<li><strong>Sonstige Rechnung:</strong> alles andere – also die Rechnung auf Papier und auch die normale <strong>PDF-Datei</strong> per E-Mail. Eine PDF-Rechnung ist also keine E-Rechnung im Sinne des Gesetzes, auch wenn sie elektronisch verschickt wird.</li></ul>
<p>Für eine sonstige Rechnung, die du elektronisch – etwa als PDF – verschickst, braucht es die Zustimmung des Empfängers. Eine besondere Form ist dafür nicht vorgeschrieben; in der Praxis genügt es, wenn dein Kunde die PDF-Rechnung annimmt.</p>

<h2 class="serif" id="ausstellen">Muss ich als Kleinunternehmer E-Rechnungen ausstellen?</h2>
<p>Nein. §&nbsp;34a&nbsp;UStDV regelt ausdrücklich, dass Rechnungen von Kleinunternehmern <strong>stets als sonstige Rechnung</strong> übermittelt werden dürfen – abweichend von der E-Rechnungspflicht in §&nbsp;14&nbsp;Abs.&nbsp;2&nbsp;UStG. Diese Ausnahme ist nicht befristet: Sie gilt 2027, 2028 und danach, solange du die Kleinunternehmerregelung nutzt. Das gilt auch dann, wenn dein Kunde ein Unternehmen ist.</p>
<p>An den Pflichtangaben ändert sich nichts. Auf jede Kleinunternehmer-Rechnung gehören Name und Anschrift von dir und deinem Kunden, deine Steuernummer, USt-IdNr. oder Kleinunternehmer-Identifikationsnummer, das Ausstellungsdatum, die Leistung, der Betrag und der Hinweis auf die Steuerbefreiung, zum Beispiel <em>„Steuerfreie Kleinunternehmerleistung gemäß §&nbsp;19&nbsp;Abs.&nbsp;1&nbsp;UStG.“</em> Fertige Formulierungen und einen Pflichtangaben-Check gibt es im kostenlosen <a href="rechnungstext-kleinunternehmer.html">Rechnungstext-Generator</a>.</p>
<p>Freiwillig darfst du E-Rechnungen schreiben, zum Beispiel wenn ein großer Geschäftskunde darum bittet. Privatkunden müssen einer E-Rechnung allerdings zustimmen – für sie ist eine Papier- oder PDF-Rechnung ohnehin praktischer.</p>

<h2 class="serif" id="empfangen">Muss ich E-Rechnungen empfangen können?</h2>
<p>Ja. Seit dem <strong>1.&nbsp;Januar&nbsp;2025</strong> müssen alle Unternehmer im Inland E-Rechnungen empfangen können – eine Übergangsfrist gibt es dafür nicht, und die Kleinunternehmerregelung ändert daran nichts. Inländische Geschäftspartner dürfen dir E-Rechnungen in der Regel schicken, ohne vorher zu fragen – annehmen musst du sie.</p>
<ul><li><strong>Postfach:</strong> Ein normales E-Mail-Postfach reicht. Ein eigenes Postfach nur für E-Rechnungen ist nicht nötig.</li>
<li><strong>Lesen:</strong> Eine XRechnung ist eine XML-Datei, die ohne passendes Programm kaum lesbar ist. Du brauchst deshalb einen Viewer, der sie als Rechnung anzeigt – viele Buchhaltungsprogramme können das, es gibt auch kostenlose Anzeigeprogramme.</li>
<li><strong>Vorsteuer spielt keine Rolle:</strong> Als Kleinunternehmer ziehst du keine Vorsteuer ab. Für deine <a href="euer-kleinunternehmer.html">Einnahmen-Überschuss-Rechnung</a> setzt du den Bruttobetrag als Betriebsausgabe an – egal, ob die Rechnung als E-Rechnung oder als PDF kommt.</li></ul>

<h2 class="serif" id="zeitplan">Zeitplan: Was gilt 2025, 2027 und 2028?</h2>
<p>Die E-Rechnungspflicht betrifft nur Rechnungen an andere Unternehmer im Inland. Sie wird in Stufen eingeführt (§&nbsp;27&nbsp;Abs.&nbsp;38&nbsp;UStG):</p>
<div class="tblwrap"><table class="tbl sm"><tr><th>Zeitraum</th><th>Was für Rechnungen an Geschäftskunden gilt</th></tr>
<tr><td><strong>seit 1.1.2025</strong></td><td>Alle Unternehmer müssen E-Rechnungen empfangen können. Ausstellen dürfen sie weiter Papier- und PDF-Rechnungen.</td></tr>
<tr><td><strong>2027</strong></td><td>E-Rechnung Pflicht bei mehr als 800.000&nbsp;€ Gesamtumsatz im Vorjahr; darunter Papier und PDF weiter erlaubt.</td></tr>
<tr><td><strong>ab 2028</strong></td><td>E-Rechnung Pflicht für alle Rechnungen an inländische Geschäftskunden – außer z.&nbsp;B. Kleinbetragsrechnungen bis 250&nbsp;€.</td></tr>
<tr><td><strong>Klein&shy;unternehmer</strong></td><td>Empfangen seit 2025 Pflicht; Ausstellen auf Papier oder als PDF bleibt in allen Jahren erlaubt.</td></tr></table></div>
<p>Rechnungen an <strong>Privatkunden</strong> sind von der E-Rechnungspflicht nicht betroffen – das gilt für alle Unternehmer.</p>

<h2 class="serif" id="grenze">Was gilt, wenn du kein Kleinunternehmer mehr bist?</h2>
<p>Die Ausnahme hängt an deinem Status als Kleinunternehmer. Den verlierst du, wenn dein Umsatz im Vorjahr über <strong>25.000&nbsp;€</strong> lag oder du im laufenden Jahr <strong>100.000&nbsp;€</strong> überschreitest – Details im Ratgeber zur <a href="kleinunternehmerregelung-grenzen.html">Kleinunternehmerregelung</a>. Danach gilt für Rechnungen an inländische Geschäftskunden:</p>
<ul><li><strong>2027:</strong> Lag dein Gesamtumsatz 2026 bei höchstens 800.000&nbsp;€, darfst du weiter Papier- oder PDF-Rechnungen schicken. Für ehemalige Kleinunternehmer ist das praktisch immer der Fall.</li>
<li><strong>Ab 2028:</strong> Du musst Geschäftskunden im Inland E-Rechnungen ausstellen. Ausgenommen bleiben Kleinbetragsrechnungen bis 250&nbsp;€ (brutto) und Fahrausweise.</li></ul>
<p>Liegst du 2026 knapp unter 25.000&nbsp;€ Umsatz, lohnt sich deshalb ein Blick nach vorn: Wer 2027 über die Grenze kommt, ist 2028 kein Kleinunternehmer mehr und braucht dann für Geschäftskunden eine Software, die E-Rechnungen erzeugen kann. Wo du gerade stehst, zeigt der kostenlose <a href="grenzen-check.html">Umsatzgrenzen-Check</a>.</p>

<h2 class="serif" id="aufbewahren">Wie bewahre ich E-Rechnungen auf?</h2>
<p>Rechnungen bewahrst du <strong>acht Jahre</strong> auf; die Frist beginnt mit dem Ende des Kalenderjahres, in dem die Rechnung ausgestellt wurde (§&nbsp;14b&nbsp;Abs.&nbsp;1&nbsp;UStG). Eine im Jahr 2026 ausgestellte Rechnung darfst du also frühestens nach dem 31.&nbsp;Dezember&nbsp;2034 löschen.</p>
<ul><li>Aufzubewahren ist mindestens der <strong>strukturierte Teil</strong> der E-Rechnung, also die XML-Daten, und zwar <strong>unverändert</strong>. Ein Ausdruck oder ein Screenshot allein reicht nicht.</li>
<li>Bei ZUGFeRD-Rechnungen sind die XML-Daten maßgeblich. Am einfachsten bewahrst du die komplette Datei so auf, wie du sie bekommen hast.</li>
<li>Praktisch: ein fester Ordner pro Jahr, Dateien nicht umbenennen oder bearbeiten, regelmäßig sichern.</li></ul>

<h2 class="serif" id="beispiel">Beispiel: Saras Übersetzungsbüro</h2>
<p><strong>Sara</strong> übersetzt freiberuflich Texte für Agenturen und Privatkunden. 2025 hatte sie 18.000&nbsp;€ Umsatz, für 2026 rechnet sie mit 22.500&nbsp;€. Damit ist sie 2026 und auch 2027 Kleinunternehmerin (solange sie 2027 nicht über 100.000&nbsp;€ kommt).</p>
<div class="tblwrap"><table class="tbl sm"><tr><th>Situation</th><th>Was gilt</th></tr>
<tr><td>Sara schreibt 2027 einer Agentur eine Rechnung über 1.200&nbsp;€</td><td>PDF per E-Mail erlaubt – mit Hinweis auf §&nbsp;19&nbsp;UStG, ohne Umsatzsteuer</td></tr>
<tr><td>Sara übersetzt eine Urkunde für eine Privatkundin</td><td>Papier- oder PDF-Rechnung; keine E-Rechnung nötig</td></tr>
<tr><td>Ihr Software-Anbieter schickt ihr eine XRechnung</td><td>Sara muss sie annehmen und die XML-Datei acht Jahre unverändert aufbewahren</td></tr>
<tr><td>Sara macht 2027 überraschend 31.000&nbsp;€ Umsatz</td><td>2028 ist sie keine Kleinunternehmerin mehr: Sie weist Umsatzsteuer aus und stellt Agenturen E-Rechnungen aus</td></tr></table></div>
<p>Für Sara heißt das: Bis Ende 2027 ändert sich bei ihren eigenen Rechnungen nichts. Sie sollte aber ihren Umsatz im Blick behalten, damit sie rechtzeitig weiß, ob sie 2028 eine E-Rechnungs-Software braucht.</p>

<div class="cta"><h3>Rechnungen als Kleinunternehmer – ohne E-Rechnungs-Software</h3><p>Der Rechnungs-Generator ist eine Excel-Vorlage für Kleinunternehmer: Rechnungen mit allen Pflichtangaben nach §&nbsp;34a&nbsp;UStDV und dem Hinweis auf die Steuerbefreiung, druckfertig – zum Drucken oder über Excel als PDF speichern. Dazu Kundenliste, Rechnungsbuch mit offenen Posten und eine fertige Zahlungserinnerung. E-Rechnungen im XML-Format erstellt er nicht – die brauchst du als Kleinunternehmer auch nicht.</p><a class="btn" href="rechnung.html">Rechnungs-Generator ansehen (15&nbsp;€)</a></div>

<h2 class="serif" id="faq">Häufige Fragen</h2>
<div class="faq" style="max-width:none">{faq_html(ER_FAQ)}</div>

<h2 class="serif">Quellen</h2>
{sources([("§ 14 UStG – Ausstellung von Rechnungen (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/ustg_1980/__14.html"),
("§ 14b UStG – Aufbewahrung von Rechnungen (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/ustg_1980/__14b.html"),
("§ 27 UStG – Allgemeine Übergangsvorschriften, Abs. 38 (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/ustg_1980/__27.html"),
("§ 34a UStDV – Rechnungen von Kleinunternehmern (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/ustdv_1980/__34a.html"),
("§ 33 UStDV – Rechnungen über Kleinbeträge (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/ustdv_1980/__33.html"),
("§ 19 UStG – Besteuerung der Kleinunternehmer (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/ustg_1980/__19.html"),
("BMF-Schreiben vom 15.10.2025: Einführung der obligatorischen E-Rechnung (PDF)","https://www.bundesfinanzministerium.de/Content/DE/Downloads/BMF_Schreiben/Steuerarten/Umsatzsteuer/Umsatzsteuer-Anwendungserlass/2025-10-15-einfuehrung-obligatorische-e-rechnung.pdf?__blob=publicationFile&v=3"),
("BMF: Fragen und Antworten zur E-Rechnung","https://www.bundesfinanzministerium.de/Content/DE/FAQ/e-rechnung.html")])}
{DISCL}
</article></div>"""
er_head=EXTRA_CSS+ld(article_ld("E-Rechnung für Kleinunternehmer: Was 2027 und 2028 gilt",er_desc,er_url,ER_ISO))+ld(faq_ld(ER_FAQ))+ld(crumbs([("Solovorlagen","https://solovorlagen.de/"),("Ratgeber","https://solovorlagen.de/ratgeber.html"),("E-Rechnung für Kleinunternehmer","https://solovorlagen.de/e-rechnung-kleinunternehmer.html")]))
page("E-Rechnung für Kleinunternehmer 2027: Was gilt? | Solovorlagen",er_desc,er_body,"e-rechnung-kleinunternehmer.html",er_head)

# ---------------- Ratgeber: Jahresende-Checkliste ----------------
JE_ISO="2026-11-23"; JE_STAND="23.11.2026"
JE_BYLINE=f'<p class="byline">Von <a href="impressum.html">Felix Merklinger-Lötzsch</a>, Solovorlagen · Stand: <time datetime="{JE_ISO}">{JE_STAND}</time></p>'
JE_FAQ=[
("Zählt eine Rechnung vom Dezember, die erst im Januar bezahlt wird, für 2026 oder 2027?","Für 2027. In der Einnahmen-Überschuss-Rechnung zählt das Zahlungsdatum (§ 11 EStG), nicht das Rechnungsdatum. Auch für die Umsatzgrenzen der Kleinunternehmerregelung wird der Umsatz nach vereinnahmten Entgelten berechnet (§ 19 Abs. 2 UStG), also nach dem Geldeingang."),
("Lohnt es sich, Ausgaben noch im Dezember zu bezahlen?","Für eine Ausgabe, die du ohnehin brauchst, kann es sich lohnen: Was du 2026 bezahlst, mindert in der Regel den Gewinn 2026. Ausnahme sind regelmäßig wiederkehrende Ausgaben wie Miete, die innerhalb von 10 Tagen vor oder nach dem Jahreswechsel fällig sind und gezahlt werden; sie zählen in dem Jahr, zu dem sie wirtschaftlich gehören. Eine Ausgabe nur wegen der Steuer lohnt sich nicht, weil du nur den Steueranteil sparst."),
("Kann ich eine Anschaffung im Dezember voll absetzen?","Geringwertige Wirtschaftsgüter bis 800 Euro netto ja, und zwar unabhängig vom Monat. Computer und Software kannst du dank der Nutzungsdauer von einem Jahr ebenfalls im Anschaffungsjahr voll absetzen; bildest du in diesem Jahr einen Sammelposten, gehören Computer von 250,01 bis 1.000 Euro netto allerdings dort hinein. Entscheidend ist jeweils, dass du die Sache noch 2026 geliefert bekommst – das Zahlungsdatum allein reicht bei Anschaffungen nicht. Teurere Anschaffungen, die linear abgeschrieben werden, bringen für Dezember nur ein Zwölftel der Jahresabschreibung."),
("Welche Belege darf ich ab dem 1. Januar 2027 vernichten?","Buchungsbelege wie Rechnungen und Quittungen aus dem Jahr 2018 und früher, weil für sie seit 2025 eine Frist von acht Jahren gilt. Bücher und Aufzeichnungen, zum Beispiel deine Einnahmen- und Ausgabenliste, bewahrst du zehn Jahre auf; ab 2027 dürfen die aus dem Jahr 2016 und früher weg. Das gilt nicht, solange die Unterlagen für Steuern von Bedeutung sind, deren Festsetzungsfrist noch läuft – etwa Kaufbelege für Anschaffungen, die du noch abschreibst."),
("Bin ich 2027 noch Kleinunternehmer?","Ja, wenn dein Umsatz 2026 höchstens 25.000 Euro betragen hat und du 2027 nicht über 100.000 Euro kommst. Liegt dein Umsatz 2026 über 25.000 Euro, gilt ab dem 1. Januar 2027 die Regelbesteuerung, und du weist auf deinen Rechnungen Umsatzsteuer aus."),
("Wann ist die letzte Einkommensteuer-Vorauszahlung 2026 fällig?","Am 10. Dezember 2026, sofern das Finanzamt Vorauszahlungen für dich festgesetzt hat (§ 37 EStG). Die Höhe steht in deinem letzten Steuerbescheid oder einem gesonderten Vorauszahlungsbescheid.")]
je_url="https://solovorlagen.de/jahresende-checkliste-kleinunternehmer.html"
je_desc="Jahresende-Checkliste 2026 für Kleinunternehmer: Umsatzgrenze prüfen, Ausgaben vorziehen, Anschaffungen im Dezember, Vorauszahlung und alte Belege."
je_rows=[("Laptop für 1.190&nbsp;€ (1.000&nbsp;€ netto)","Computer: Nutzungsdauer 1 Jahr","1.190,00&nbsp;€"),
("Stativ und Speicherkarten für 476&nbsp;€ (400&nbsp;€ netto)","GWG bis 800&nbsp;€ netto: voller Betrag","476,00&nbsp;€"),
("Objektiv für 2.380&nbsp;€ (2.000&nbsp;€ netto)","lineare AfA über 7 Jahre, 1/12 für Dezember","28,33&nbsp;€"),
("Bildbearbeitungs-Abo für 2027, bezahlt am 15.12.","Zahlungsdatum zählt","240,00&nbsp;€"),
("Studiomiete Januar 2027 (300&nbsp;€), fällig 1.1., bezahlt am 28.12.","10-Tage-Regel: gehört zu 2027","0,00&nbsp;€")]
je_tbl="".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a,b,c in je_rows)
je_body=f"""<div class="wrap" style="padding-top:40px;padding-bottom:64px"><article class="article">
<p class="eyebrow"><a href="ratgeber.html">Ratgeber</a> · Steuern & Fristen</p>
<h1 class="serif">Jahresende-Checkliste 2026 für Selbstständige und Kleinunternehmer</h1>
{JE_BYLINE}
<div class="answer" id="antwort"><p><strong>Die Antwort in Kürze:</strong> Vor dem 31.&nbsp;Dezember lohnen sich sieben Punkte: <strong>Umsatz 2026 prüfen</strong> (über 25.000&nbsp;€ bist du 2027 kein Kleinunternehmer mehr), offene Rechnungen schreiben, geplante Ausgaben und Anschaffungen gezielt vor oder nach dem Jahreswechsel bezahlen, die <strong>Vorauszahlung am 10.&nbsp;Dezember</strong> einplanen, Homeoffice-Tage und Fahrten zusammentragen und Belege ordnen. Für deine Einnahmen-Überschuss-Rechnung zählt dabei fast immer das <strong>Zahlungsdatum</strong> – nicht das Rechnungsdatum.</p></div>
<nav class="toc" aria-label="Inhalt"><strong>Inhalt</strong><ol>
<li><a href="#checkliste">Die Checkliste auf einen Blick</a></li><li><a href="#umsatz">Umsatz 2026 prüfen</a></li><li><a href="#rechnungen">Offene Rechnungen</a></li>
<li><a href="#ausgaben">Ausgaben vorziehen?</a></li><li><a href="#anschaffungen">Anschaffungen im Dezember</a></li><li><a href="#steuern">Vorauszahlung und Rücklage</a></li>
<li><a href="#nachweise">Homeoffice-Tage und Fahrten</a></li><li><a href="#aufbewahrung">Belege ordnen und aussortieren</a></li><li><a href="#beispiel">Beispiel: Miras Fotostudio</a></li><li><a href="#faq">Häufige Fragen</a></li></ol></nav>

<h2 class="serif" id="checkliste">Die Checkliste auf einen Blick</h2>
<div class="tblwrap"><table class="tbl sm"><tr><th>Was</th><th>Warum</th></tr>
<tr><td><strong>1. Umsatz 2026 prüfen</strong></td><td>Er entscheidet, ob du 2027 Kleinunternehmer bleibst.</td></tr>
<tr><td><strong>2. Offene Rechnungen schreiben</strong></td><td>Für die EÜR zählt der Geldeingang – Zahlungen im Januar gehören zu 2027.</td></tr>
<tr><td><strong>3. Ausgaben planen</strong></td><td>Im Dezember bezahlt heißt meist: Betriebsausgabe 2026.</td></tr>
<tr><td><strong>4. Anschaffungen prüfen</strong></td><td>GWG bis 800&nbsp;€ netto voll absetzbar, teurere Dinge nur anteilig.</td></tr>
<tr><td><strong>5. Vorauszahlung einplanen</strong></td><td>Einkommensteuer-Vorauszahlung am 10.&nbsp;Dezember, Rücklage prüfen.</td></tr>
<tr><td><strong>6. Nachweise sammeln</strong></td><td>Homeoffice-Tage und Fahrten fürs ganze Jahr zusammentragen.</td></tr>
<tr><td><strong>7. Belege ordnen</strong></td><td>Ab 1.1.2027 dürfen Belege aus 2018 und früher weg – mit Ausnahmen.</td></tr></table></div>

<h2 class="serif" id="umsatz">1. Wie viel Umsatz hast du 2026 gemacht?</h2>
<p>Als Kleinunternehmer ist das die wichtigste Zahl zum Jahresende. Du bleibst <strong>2027 Kleinunternehmer</strong>, wenn dein Umsatz 2026 <strong>höchstens 25.000&nbsp;€</strong> betragen hat und du 2027 nicht über 100.000&nbsp;€ kommst (§&nbsp;19&nbsp;Abs.&nbsp;1&nbsp;UStG). Liegst du 2026 auch nur knapp darüber, gilt ab dem <strong>1.&nbsp;Januar&nbsp;2027</strong> die Regelbesteuerung: Du weist Umsatzsteuer auf deinen Rechnungen aus und gibst Umsatzsteuer-Voranmeldungen ab.</p>
<ul><li><strong>Was zählt:</strong> der Gesamtumsatz nach vereinnahmten Entgelten (§&nbsp;19&nbsp;Abs.&nbsp;2&nbsp;UStG) – also das Geld, das 2026 tatsächlich eingegangen ist, auch Anzahlungen.</li>
<li><strong>Was nicht zählt:</strong> zum Beispiel der Verkauf deines alten Laptops, den du im Betrieb genutzt hast – Umsätze mit Wirtschaftsgütern des Anlagevermögens bleiben außen vor.</li>
<li><strong>Gründungsjahr:</strong> Hast du 2026 gegründet, gilt die 25.000-€-Grenze schon im laufenden Jahr – wer sie überschreitet, ist ab diesem Umsatz kein Kleinunternehmer mehr.</li></ul>
<p>Wo du gerade stehst, zeigt der kostenlose <a href="grenzen-check.html">Umsatzgrenzen-Check</a>. Alle Regeln und Beispiele stehen im Ratgeber <a href="kleinunternehmerregelung-grenzen.html">Kleinunternehmerregelung 2026</a>.</p>

<h2 class="serif" id="rechnungen">2. Sind alle Rechnungen für 2026 geschrieben?</h2>
<p>Schreib Rechnungen für erledigte Aufträge zeitnah und prüfe, welche noch offen sind. In der <a href="euer-kleinunternehmer.html">Einnahmen-Überschuss-Rechnung</a> zählt eine Einnahme in dem Jahr, in dem das Geld eingeht (§&nbsp;11&nbsp;Abs.&nbsp;1&nbsp;EStG): Eine Rechnung vom 15.&nbsp;Dezember, die am 8.&nbsp;Januar bezahlt wird, ist eine Einnahme 2027 – und zählt auch erst 2027 für die Umsatzgrenze.</p>
<p>Überfällige Rechnungen solltest du vor den Feiertagen freundlich anmahnen. Das Geld ist dir ohnehin geschuldet, und eine offene Forderung aus 2026 wird nicht dadurch kleiner, dass sie erst im Februar bezahlt wird.</p>

<h2 class="serif" id="ausgaben">3. Lohnt es sich, Ausgaben vorzuziehen?</h2>
<p>Für die EÜR gilt auch bei Ausgaben das Zahlungsdatum: Was du bis zum 31.&nbsp;Dezember bezahlst, ist in der Regel eine <strong>Betriebsausgabe 2026</strong> (§&nbsp;11&nbsp;Abs.&nbsp;2&nbsp;EStG) – auch wenn die Leistung erst 2027 genutzt wird, etwa ein Software-Jahresabo. Wer 2026 einen hohen Gewinn hat, kann geplante Ausgaben deshalb noch im Dezember bezahlen.</p>
<ul><li><strong>Ausnahme – die 10-Tage-Regel:</strong> Regelmäßig wiederkehrende Zahlungen wie Miete, Versicherungsbeiträge oder Abos, die bis zu 10 Tage vor oder nach dem Jahreswechsel fällig sind <em>und</em> gezahlt werden, zählen in dem Jahr, zu dem sie wirtschaftlich gehören. Die Januarmiete, die am 1.&nbsp;Januar fällig ist und am 28.&nbsp;Dezember überwiesen wird, bleibt also eine Ausgabe 2027.</li>
<li><strong>Anschaffungen zählen ab Lieferung:</strong> Für Anlagegüter – auch geringwertige Wirtschaftsgüter und Computer – zählt das Jahr der Anschaffung, also der Lieferung, nicht das Jahr der Zahlung. Ein im Dezember bezahlter Bürostuhl, der erst im Januar kommt, gehört zu 2027.</li>
<li><strong>Nicht nur wegen der Steuer kaufen:</strong> Eine Ausgabe spart nur den Steueranteil. Wer 100&nbsp;€ ausgibt, hat danach weniger Geld als vorher – auch wenn der Gewinn sinkt.</li>
<li><strong>Kleinunternehmer:</strong> Du setzt Ausgaben brutto an, also inklusive Umsatzsteuer, weil du keine Vorsteuer abziehst.</li></ul>

<h2 class="serif" id="anschaffungen">4. Was gilt für Anschaffungen im Dezember?</h2>
<p>Bei Anschaffungen kommt es darauf an, ob du sie sofort absetzen darfst oder abschreiben musst. Maßgeblich ist das Jahr der <strong>Lieferung</strong>: Was bis zum 31.&nbsp;Dezember bei dir ankommt, ist 2026 angeschafft. Die Grenzen gelten immer <strong>netto</strong>; Kleinunternehmer setzen den Bruttobetrag ab. Wirst du ab 2027 regelbesteuert, beachte: Vorsteuer bekommst du nur für Lieferungen ab dem 1.1.2027 – große Anschaffungen können sich deshalb im Januar mehr lohnen – siehe <a href="regelbesteuerung-kleinunternehmer.html#vorsteuer">Regelbesteuerung ab 2027</a>.</p>
<div class="tblwrap"><table class="tbl sm"><tr><th>Anschaffung im Dezember 2026</th><th>Abzug 2026</th></tr>
<tr><td>bis 800&nbsp;€ netto (geringwertiges Wirtschaftsgut)</td><td><strong>voller Betrag</strong> – keine Kürzung nach Monaten (ohne Sammelposten)</td></tr>
<tr><td>Computer, Laptop, Software</td><td><strong>voller Betrag</strong> dank 1 Jahr Nutzungsdauer – bei Sammelposten 2026 gehören Computer von 250,01 bis 1.000&nbsp;€ netto dort hinein</td></tr>
<tr><td>250,01 bis 1.000&nbsp;€ netto im Sammelposten</td><td>ein volles Fünftel</td></tr>
<tr><td>darüber: lineare Abschreibung</td><td>nur <strong>1/12</strong> der Jahresrate (§&nbsp;7&nbsp;Abs.&nbsp;1&nbsp;Satz&nbsp;4&nbsp;EStG)</td></tr></table></div>
<p>Wer sich für den Sammelposten entscheidet, muss ihn für alle Anschaffungen von 250,01 bis 1.000&nbsp;€ netto in diesem Jahr nutzen. Ob sich eine Anschaffung sofort absetzen lässt, rechnet der kostenlose <a href="gwg-rechner.html">GWG- und AfA-Rechner</a> in Sekunden aus.</p>
<p>Für teurere bewegliche Anschaffungen gibt es unter bestimmten Voraussetzungen Alternativen zur linearen Abschreibung: die degressive AfA (bis 30&nbsp;% im Jahr, für Anschaffungen vom 1.&nbsp;Juli&nbsp;2025 bis 31.&nbsp;Dezember&nbsp;2027, im ersten Jahr ebenfalls nur anteilig) oder eine Sonderabschreibung nach §&nbsp;7g&nbsp;EStG. Ob sich das für dich lohnt, klärst du am besten mit einer Steuerberatung.</p>

<h2 class="serif" id="steuern">5. Vorauszahlung am 10.&nbsp;Dezember und Steuerrücklage</h2>
<p>Hat das Finanzamt Einkommensteuer-Vorauszahlungen für dich festgesetzt, ist die letzte Rate für 2026 am <strong>10.&nbsp;Dezember&nbsp;2026</strong> fällig (§&nbsp;37&nbsp;Abs.&nbsp;1&nbsp;EStG). Die Höhe steht in deinem Steuer- oder Vorauszahlungsbescheid.</p>
<p>Prüf außerdem deine Rücklage: Hat dein Gewinn 2026 deutlich über dem Wert gelegen, mit dem das Finanzamt gerechnet hat, folgt mit dem Steuerbescheid eine Nachzahlung. Wie viel Prozent du zurücklegen solltest, steht im Ratgeber <a href="steuerruecklage-berechnen.html">Steuerrücklage berechnen</a>.</p>

<h2 class="serif" id="nachweise">6. Homeoffice-Tage und Fahrten zusammentragen</h2>
<ul><li><strong>Homeoffice:</strong> Für jeden Tag, an dem du überwiegend zu Hause arbeitest und keine erste Betriebsstätte aufsuchst, kannst du 6&nbsp;€ absetzen, höchstens 1.260&nbsp;€ im Jahr. Zähl die Tage jetzt, solange dein Kalender noch frisch ist – Details im Ratgeber <a href="homeoffice-pauschale-selbststaendige.html">Homeoffice-Pauschale 2026</a>.</li>
<li><strong>Fahrten:</strong> Betriebliche Fahrten mit dem Privatauto setzt du mit 0,30&nbsp;€ je gefahrenem Kilometer ab, Fahrten zu einer eigenen Betriebsstätte mit 0,38&nbsp;€ je Entfernungskilometer. Ergänze fehlende Fahrten aus Kalender und Rechnungen; der <a href="fahrtkosten-rechner.html">Fahrtkosten-Rechner</a> rechnet die Summen aus.</li></ul>

<h2 class="serif" id="aufbewahrung">7. Belege ordnen – und was ab 2027 weg darf</h2>
<p>Sortier die Belege 2026 vollständig, solange du dich noch an jede Ausgabe erinnerst. Gleichzeitig kannst du alte Unterlagen aussortieren. Die Frist beginnt mit dem Ende des Kalenderjahres, in dem der Beleg entstanden ist (§&nbsp;147&nbsp;Abs.&nbsp;4&nbsp;AO):</p>
<div class="tblwrap"><table class="tbl sm"><tr><th>Unterlage</th><th>Frist</th><th>Ab 1.1.2027 vernichten</th></tr>
<tr><td>Buchungsbelege (Rechnungen, Quittungen, Kontoauszüge)</td><td>8 Jahre</td><td>2018 und früher</td></tr>
<tr><td>Bücher und Aufzeichnungen (z.&nbsp;B. Einnahmen- und Ausgabenliste)</td><td>10 Jahre</td><td>2016 und früher</td></tr>
<tr><td>Empfangene und versendete Geschäftsbriefe</td><td>6 Jahre</td><td>2020 und früher</td></tr></table></div>
<p>Die kürzere Frist von acht Jahren für Buchungsbelege gilt seit 2025 (§&nbsp;147&nbsp;Abs.&nbsp;3&nbsp;AO). Wichtig: Die Frist läuft nicht ab, solange die Unterlagen für Steuern von Bedeutung sind, deren Festsetzungsfrist noch nicht abgelaufen ist. Das betrifft vor allem <strong>Kaufbelege für Anschaffungen, die du noch abschreibst</strong> – eine 2018 gekaufte Kamera mit 7 Jahren Nutzungsdauer wird noch 2024 abgeschrieben, und für 2024 läuft die Festsetzungsfrist noch –, aber auch Unterlagen zu einem noch offenen Steuerbescheid oder einer laufenden Prüfung. Im Zweifel bewahrst du länger auf.</p>

<h2 class="serif" id="beispiel">Beispiel: Miras Fotostudio</h2>
<p><strong>Mira</strong> ist selbstständige Fotografin und seit 2024 Kleinunternehmerin. 2025 hatte sie 19.500&nbsp;€ Umsatz. Bis Ende November 2026 sind 21.900&nbsp;€ eingegangen, zwei Rechnungen über zusammen 1.600&nbsp;€ sind noch offen. Zahlen beide Kunden im Dezember, kommt sie auf <strong>23.500&nbsp;€</strong> und bleibt 2027 Kleinunternehmerin. Gingen im Dezember zusätzlich mehr als 1.500&nbsp;€ ein, läge sie über 25.000&nbsp;€ – dann müsste sie ab Januar 2027 Umsatzsteuer berechnen.</p>
<p>Im Dezember plant Mira diese Ausgaben; alle Anschaffungen werden noch im Dezember geliefert (als Kleinunternehmerin setzt sie die Bruttobeträge an, die Grenzen prüft sie netto; einen Sammelposten bildet sie 2026 nicht):</p>
<div class="tblwrap"><table class="tbl sm"><tr><th>Ausgabe</th><th>Regel</th><th>Abzug 2026</th></tr>{je_tbl}
<tr><td><strong>Summe Betriebsausgaben 2026</strong></td><td></td><td><strong>1.934,33&nbsp;€</strong></td></tr></table></div>
<p>Das Objektiv kostet 2.380&nbsp;€ ÷ 7 Jahre = 340&nbsp;€ Abschreibung pro Jahr; für Dezember sind es 340&nbsp;€ ÷ 12 = 28,33&nbsp;€. Den Rest schreibt Mira in den folgenden Jahren ab. Die Studiomiete für Januar setzt sie erst 2027 an.</p>

<div class="cta"><h3>Jede Anschaffung richtig einordnen</h3><p>Das Anlagenverzeichnis &amp; der AfA-Rechner ist eine Excel-Vorlage: Anschaffung eintragen – die Vorlage ordnet sie nach den Grenzen 2026 ein (Sofortabzug, GWG oder lineare AfA, Sammelposten wählbar), berücksichtigt die 1-Jahres-Regel für Computer, rechnet monatsgenau mit Restbuchwert zum 31.12. und schreibt bei Kleinunternehmern den Bruttobetrag ab.</p><a class="btn" href="afa.html">AfA-Rechner ansehen (12&nbsp;€)</a></div>

<h2 class="serif" id="faq">Häufige Fragen</h2>
<div class="faq" style="max-width:none">{faq_html(JE_FAQ)}</div>

<h2 class="serif">Quellen</h2>
{sources([("§ 19 UStG – Besteuerung der Kleinunternehmer (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/ustg_1980/__19.html"),
("§ 11 EStG – Zufluss und Abfluss (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/estg/__11.html"),
("§ 6 EStG – Bewertung, Abs. 2 und 2a: GWG und Sammelposten (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/estg/__6.html"),
("§ 7 EStG – Absetzung für Abnutzung (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/estg/__7.html"),
("§ 37 EStG – Einkommensteuer-Vorauszahlung (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/estg/__37.html"),
("§ 147 AO – Ordnungsvorschriften für die Aufbewahrung von Unterlagen (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/ao_1977/__147.html"),
("Art. 97 § 19a EGAO – Übergangsregelung Aufbewahrungsfristen (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/aoeg_1977/art_97__19a.html"),
("BMF-Schreiben vom 22.02.2022: Nutzungsdauer von Computerhardware und Software (Amtliches Einkommensteuer-Handbuch)","https://esth.bundesfinanzministerium.de/esth/2024/C-Anhaenge/Anhang-01/V/anhang-1-V.html")])}
{DISCL}
</article></div>"""
je_head=EXTRA_CSS+ld(article_ld("Jahresende-Checkliste 2026 für Selbstständige und Kleinunternehmer",je_desc,je_url,JE_ISO))+ld(faq_ld(JE_FAQ))+ld(crumbs([("Solovorlagen","https://solovorlagen.de/"),("Ratgeber","https://solovorlagen.de/ratgeber.html"),("Jahresende-Checkliste 2026","https://solovorlagen.de/jahresende-checkliste-kleinunternehmer.html")]))
page("Jahresende 2026: Checkliste für Kleinunternehmer | Solovorlagen",je_desc,je_body,"jahresende-checkliste-kleinunternehmer.html",je_head)

# ---------------- Ratgeber: Fahrtkosten absetzen ----------------
FA_ISO="2026-11-30"; FA_STAND="30.11.2026"
FA_BYLINE=f'<p class="byline">Von <a href="impressum.html">Felix Merklinger-Lötzsch</a>, Solovorlagen · Stand: <time datetime="{FA_ISO}">{FA_STAND}</time></p>'
FA_FAQ=[
("Wie viel kann ich als Selbstständiger pro Kilometer absetzen?","Für betriebliche Fahrten mit deinem privaten Pkw, etwa zu Kunden oder Lieferanten, 0,30 Euro je gefahrenem Kilometer – Hin- und Rückweg zählen. Mit Motorrad oder Motorroller sind es 0,20 Euro. Für den Weg von der Wohnung zu deiner ersten Betriebsstätte gilt dagegen die Entfernungspauschale: 0,38 Euro je vollem Kilometer der einfachen Strecke, einmal pro Arbeitstag."),
("Gilt die Entfernungspauschale auch für Selbstständige?","Ja. Für Wege zwischen Wohnung und Betriebsstätte verweist § 4 Abs. 5 Satz 1 Nr. 6 EStG auf die Entfernungspauschale aus § 9 EStG. Seit dem 1. Januar 2026 beträgt sie 0,38 Euro für jeden vollen Kilometer der einfachen Strecke, ab dem ersten Kilometer."),
("Ist mein Homeoffice eine Betriebsstätte?","Nein. Ein häusliches Arbeitszimmer ist nach Auffassung der Finanzverwaltung keine Betriebsstätte im Sinne dieser Regel. Arbeitest du nur von zu Hause aus und fährst zu wechselnden Kunden, sind diese Fahrten betriebliche Fahrten mit 0,30 Euro je gefahrenem Kilometer."),
("Brauche ich für die Kilometerpauschale ein Fahrtenbuch?","Ein ordnungsgemäßes Fahrtenbuch wie beim Firmenwagen ist nicht nötig. Du musst die betrieblichen Fahrten aber nachweisen oder glaubhaft machen können. Notiere deshalb zu jeder Fahrt Datum, Ziel, Anlass und gefahrene Kilometer."),
("Was gilt, wenn ich mein Auto zu mehr als 50 Prozent betrieblich nutze?","Dann gehört das Auto zwingend zum Betriebsvermögen. Du setzt die tatsächlichen Kosten ab und versteuerst die private Nutzung, zum Beispiel mit der 1-%-Regelung oder per Fahrtenbuch. Die Kilometerpauschale von 0,30 Euro gibt es dann nicht mehr. Bei 10 bis 50 Prozent betrieblicher Nutzung darfst du das Auto wahlweise ins Betriebsvermögen aufnehmen; lässt du es im Privatvermögen, bleibt es bei den Pauschalen."),
("Können Kleinunternehmer Fahrtkosten absetzen?","Ja. Fahrtkosten mindern den Gewinn und damit die Einkommensteuer; die Kleinunternehmerregelung betrifft nur die Umsatzsteuer. Tickets für Bahn oder Bus setzt du als Kleinunternehmer mit dem Bruttobetrag an, weil du keine Vorsteuer abziehst.")]
fa_url="https://solovorlagen.de/fahrtkosten-absetzen-selbststaendige.html"
fa_desc="Fahrtkosten absetzen 2026: 0,30 € je km für Kundenfahrten, 0,38 € Entfernungspauschale zur Betriebsstätte, Homeoffice, Nachweis und Beispiel."
fa_rows=[("Weg zum Atelier (9&nbsp;volle km, 170&nbsp;Tage)","9 × 170 × 0,38&nbsp;€","581,40&nbsp;€"),
("Fahrten zu Kunden, auch vom Atelier aus (2.450&nbsp;km)","2.450 × 0,30&nbsp;€","735,00&nbsp;€"),
("Parkgebühren bei Kundenterminen","laut Belegen","64,00&nbsp;€"),
("Bahnticket zu einer Fachmesse","Bruttobetrag (Kleinunternehmerin)","89,90&nbsp;€")]
fa_tbl="".join(f"<tr><td>{a}<br><small>{b}</small></td><td style=\"white-space:nowrap\">{c}</td></tr>" for a,b,c in fa_rows)
fa_body=f"""<div class="wrap" style="padding-top:40px;padding-bottom:64px"><article class="article">
<p class="eyebrow"><a href="ratgeber.html">Ratgeber</a> · Steuern & Ausgaben</p>
<h1 class="serif">Fahrtkosten absetzen als Selbstständiger: Was 2026 gilt</h1>
{FA_BYLINE}
<div class="answer" id="antwort"><p><strong>Die Antwort in Kürze:</strong> Fährst du mit deinem privaten Auto zu Kunden, Lieferanten oder zur Bank, setzt du <strong>0,30&nbsp;€ je gefahrenem Kilometer</strong> als Betriebsausgabe ab – und zwar für Hin- und Rückweg. Für den Weg von der Wohnung zu deiner <strong>ersten Betriebsstätte</strong> (eigenes Büro, Laden, Atelier) gilt nur die Entfernungspauschale von <strong>0,38&nbsp;€ je vollem Kilometer der einfachen Strecke</strong>. Ein Arbeitszimmer zu Hause ist keine Betriebsstätte. Die Kilometerpauschale von 0,30&nbsp;€ gilt, solange das Auto zum Privatvermögen gehört – bei mehr als 50&nbsp;% betrieblicher Nutzung nicht mehr.</p></div>
<nav class="toc" aria-label="Inhalt"><strong>Inhalt</strong><ol>
<li><a href="#ueberblick">Welche Fahrten kannst du absetzen?</a></li><li><a href="#betriebsstaette">Erste Betriebsstätte oder nur Homeoffice?</a></li>
<li><a href="#kilometer">Betriebliche Fahrten: 0,30&nbsp;€ je&nbsp;km</a></li><li><a href="#entfernung">Weg zur Betriebsstätte: 0,38&nbsp;€</a></li>
<li><a href="#nebenkosten">Parken, Bahn und Verpflegung</a></li><li><a href="#nachweis">Wie weist du die Fahrten nach?</a></li>
<li><a href="#privatvermoegen">Die 50-%-Grenze: Privatauto oder Betriebsvermögen</a></li><li><a href="#beispiel">Beispiel: Kims Grafikatelier</a></li><li><a href="#faq">Häufige Fragen</a></li></ol></nav>

<h2 class="serif" id="ueberblick">Welche Fahrten kannst du absetzen – und mit welchem Satz?</h2>
<p>Entscheidend ist, <strong>wohin</strong> du fährst. Die Sätze gelten für Fahrzeuge, die zu deinem Privatvermögen gehören:</p>
<div class="tblwrap"><table class="tbl sm"><tr><th>Fahrt</th><th>Absetzbar 2026</th></tr>
<tr><td>Zu Kunden, Lieferanten, Bank, Post, Fortbildung – mit dem Pkw</td><td><strong>0,30&nbsp;€ je gefahrenem km</strong> (Hin- und Rückweg)</td></tr>
<tr><td>Dieselben Fahrten mit Motorrad oder Motorroller</td><td>0,20&nbsp;€ je gefahrenem km</td></tr>
<tr><td>Wohnung → erste Betriebsstätte (eigenes Büro, Laden, Atelier)</td><td><strong>0,38&nbsp;€ je vollem km</strong> der einfachen Strecke, einmal pro Tag</td></tr>
<tr><td>Betriebliche Fahrten mit Bahn, Bus oder Taxi</td><td>tatsächliche Kosten laut Ticket oder Quittung</td></tr>
<tr><td>Privatfahrten</td><td>nicht absetzbar</td></tr></table></div>
<p>Der Unterschied ist groß: Liegt ein Kunde 10&nbsp;km entfernt, bringt die Fahrt hin und zurück 20&nbsp;km × 0,30&nbsp;€ = <strong>6,00&nbsp;€</strong>. Liegt dein eigenes Büro 10&nbsp;km entfernt, sind es pro Arbeitstag nur 10&nbsp;km × 0,38&nbsp;€ = <strong>3,80&nbsp;€</strong>, weil die Entfernungspauschale nur die einfache Strecke zählt.</p>

<h2 class="serif" id="betriebsstaette">Hast du eine erste Betriebsstätte – oder nur ein Homeoffice?</h2>
<p>Betriebsstätte ist nach dem BMF-Schreiben vom 23.12.2014 die <strong>von der Wohnung getrennte, dauerhafte Tätigkeitsstätte</strong> – etwa ein gemietetes Büro, ein Laden, eine Praxis oder eine Werkstatt. Ob du dort Eigentümer oder Mieter bist, spielt keine Rolle.</p>
<ul><li><strong>Nur Homeoffice:</strong> Ein häusliches Arbeitszimmer ist <strong>keine Betriebsstätte</strong> in diesem Sinn. Arbeitest du von zu Hause und fährst zu wechselnden Kunden, ist jede dieser Fahrten eine betriebliche Fahrt mit 0,30&nbsp;€ je gefahrenem Kilometer.</li>
<li><strong>Dauerhaft beim selben Kunden:</strong> Arbeitest du unbefristet oder voraussichtlich länger als 48&nbsp;Monate in den Räumen desselben Kunden – maßgeblich ist die Prognose anhand des Auftrags – und das typischerweise arbeitstäglich, an zwei vollen Tagen pro Woche oder zu mindestens einem Drittel deiner Arbeitszeit, liegt dort deine erste Betriebsstätte. Dann gilt für diese Fahrten nur die Entfernungspauschale. Ein Projekt von einigen Monaten reicht dafür nicht.</li>
<li><strong>Mehrere Tätigkeitsstätten:</strong> Erste Betriebsstätte ist höchstens eine. Erfüllen mehrere Tätigkeitsstätten die Kriterien, ist es die, die deiner Wohnung am nächsten liegt; Fahrten zu den anderen und zwischen ihnen sind betriebliche Fahrten.</li></ul>
<p>An Tagen, an denen du überwiegend zu Hause arbeitest, kannst du zusätzlich die <a href="homeoffice-pauschale-selbststaendige.html">Homeoffice-Pauschale</a> von 6&nbsp;€ ansetzen – in der Regel aber nicht an Tagen, an denen du deine erste Betriebsstätte aufsuchst.</p>

<h2 class="serif" id="kilometer">Betriebliche Fahrten: 0,30&nbsp;€ je gefahrenem Kilometer</h2>
<p>Für betriebliche Fahrten mit dem privaten Pkw darfst du ohne Einzelnachweis der Kosten pauschal <strong>0,30&nbsp;€ je gefahrenem Kilometer</strong> ansetzen, für Motorrad oder Motorroller 0,20&nbsp;€. Der Satz entspricht der höchsten Wegstreckenentschädigung nach dem Bundesreisekostengesetz (§&nbsp;9&nbsp;Abs.&nbsp;1 Satz&nbsp;3 Nr.&nbsp;4a EStG, für Selbstständige sinngemäß).</p>
<ul><li>Es zählen <strong>alle gefahrenen Kilometer</strong>, also auch der Rückweg.</li>
<li>Einen <strong>Höchstbetrag gibt es nicht</strong>.</li>
<li>Auch die Fahrt von deiner Betriebsstätte zum Kunden ist eine betriebliche Fahrt mit 0,30&nbsp;€.</li>
<li>Alternativ kannst du die tatsächlichen Kosten des Autos anteilig ansetzen – dafür brauchst du aber alle Belege und den Anteil der betrieblichen Kilometer an der Gesamtfahrleistung. Für die meisten Soloselbstständigen ist die Pauschale einfacher.</li></ul>
<p>Was im Jahr zusammenkommt, rechnet der kostenlose <a href="fahrtkosten-rechner.html">Fahrtkosten-Rechner</a> aus: 250&nbsp;km im Monat ergeben zum Beispiel 250 × 12 × 0,30&nbsp;€ = 900&nbsp;€ im Jahr.</p>

<h2 class="serif" id="entfernung">Weg zur Betriebsstätte: Entfernungspauschale 0,38&nbsp;€</h2>
<p>Für die Wege zwischen Wohnung und erster Betriebsstätte verweist §&nbsp;4&nbsp;Abs.&nbsp;5 Satz&nbsp;1 Nr.&nbsp;6 EStG auf die Entfernungspauschale aus §&nbsp;9 EStG. Seit dem <strong>1.&nbsp;Januar&nbsp;2026</strong> beträgt sie einheitlich <strong>0,38&nbsp;€ ab dem ersten Kilometer</strong>; bis 2025 gab es für die ersten 20&nbsp;km nur 0,30&nbsp;€.</p>
<ul><li>Es zählt nur die <strong>einfache Strecke</strong> und nur <strong>volle Kilometer</strong>: Aus 14,6&nbsp;km werden 14&nbsp;km.</li>
<li>Die Pauschale gibt es <strong>einmal pro Arbeitstag</strong>, an dem du zur Betriebsstätte fährst – auch wenn du mittags zwischendurch nach Hause fährst.</li>
<li>Mit der Pauschale sind alle Kosten dieser Fahrt abgegolten, auch Parkgebühren am Büro.</li>
<li>Höchstens <strong>4.500&nbsp;€ im Jahr</strong> – diese Grenze gilt aber nicht, wenn du mit dem eigenen Pkw fährst. Mit Motorrad oder Roller gilt sie immer.</li>
<li>Ausnahme bei Behinderung: Mit einem Grad der Behinderung von mindestens 70 oder mindestens 50 mit Merkzeichen G kannst du statt der Pauschale die tatsächlichen Kosten ansetzen (§&nbsp;9&nbsp;Abs.&nbsp;2 Satz&nbsp;3 EStG).</li></ul>

<h2 class="serif" id="nebenkosten">Parken, Bahn und Verpflegung</h2>
<ul><li><strong>Parkgebühren und Maut</strong> bei betrieblichen Fahrten kannst du zusätzlich zur Kilometerpauschale als Reisenebenkosten absetzen – nicht aber Parkkosten am eigenen Büro.</li>
<li><strong>Bahn, Bus und Taxi:</strong> Bei betrieblichen Fahrten setzt du die tatsächlichen Kosten an. Für den Weg zur Betriebsstätte mit öffentlichen Verkehrsmitteln gilt die Entfernungspauschale – oder die höheren tatsächlichen Ticketkosten (§&nbsp;9&nbsp;Abs.&nbsp;2 EStG).</li>
<li><strong>Verpflegung:</strong> Bist du wegen eines Termins mehr als 8&nbsp;Stunden von Wohnung und Betriebsstätte weg, kommt eine Verpflegungspauschale von 14&nbsp;€ dazu (§&nbsp;4&nbsp;Abs.&nbsp;5 Satz&nbsp;1 Nr.&nbsp;5 i.&nbsp;V.&nbsp;m. §&nbsp;9&nbsp;Abs.&nbsp;4a&nbsp;EStG) – bei längerer Tätigkeit am selben Ort nur in den ersten drei Monaten.</li></ul>

<h2 class="serif" id="nachweis">Wie weist du die Fahrten nach?</h2>
<p>Für die Kilometerpauschale brauchst du kein ordnungsgemäßes Fahrtenbuch wie beim Firmenwagen. Das Finanzamt kann aber verlangen, dass du die betrieblichen Fahrten <strong>nachweist oder glaubhaft machst</strong>. Halte deshalb für jede Fahrt fest:</p>
<ul><li>Datum</li><li>Start und Ziel</li><li>Anlass, zum Beispiel Kunde und Auftrag</li><li>gefahrene Kilometer (am besten mit Kilometerstand)</li></ul>
<p>Am einfachsten trägst du die Fahrten zeitnah in eine Tabelle ein, statt sie im Dezember aus dem Kalender zu rekonstruieren. Die Aufzeichnungen helfen auch, den betrieblichen Anteil an der Gesamtfahrleistung zu belegen – wichtig für die 50-%-Grenze.</p>

<h2 class="serif" id="privatvermoegen">Die 50-%-Grenze: Privatauto oder Betriebsvermögen?</h2>
<p>Die Kilometerpauschale von 0,30&nbsp;€ gilt nur für Fahrzeuge im <strong>Privatvermögen</strong>. Wie dein Auto einzuordnen ist, hängt vom Anteil der betrieblichen Fahrten an allen gefahrenen Kilometern ab:</p>
<div class="tblwrap"><table class="tbl sm"><tr><th>Betriebliche Nutzung</th><th>Folge</th></tr>
<tr><td>unter 10&nbsp;%</td><td>Privatvermögen – Pauschalen für die betrieblichen Fahrten</td></tr>
<tr><td>10 bis 50&nbsp;%</td><td>Wahlrecht: Privatvermögen (Pauschalen) oder Betriebsvermögen (tatsächliche Kosten)</td></tr>
<tr><td>mehr als 50&nbsp;%</td><td>zwingend Betriebsvermögen – tatsächliche Kosten, private Nutzung versteuern (1-%-Regelung oder Fahrtenbuch, §&nbsp;6&nbsp;Abs.&nbsp;1 Nr.&nbsp;4 EStG)</td></tr></table></div>
<p>Nutzt du dein Auto überwiegend betrieblich, solltest du die Folgen mit einer Steuerberatung durchrechnen – ab dann gelten ganz andere Regeln als in diesem Ratgeber.</p>

<h2 class="serif" id="beispiel">Beispiel: Kims Grafikatelier</h2>
<p><strong>Kim</strong> ist selbstständige Grafikdesignerin und Kleinunternehmerin; 2026 kommt sie auf rund 19.800&nbsp;€ Umsatz. Sie hat ein Atelier gemietet, 9,6&nbsp;km von ihrer Wohnung entfernt, und fährt an 170&nbsp;Tagen mit ihrem privaten Auto hin. Zu Kunden fährt sie teils von zu Hause, teils vom Atelier aus – zusammen 2.450&nbsp;km, Rückwege eingerechnet. Von rund 14.000&nbsp;km im Jahr fährt sie – die Fahrten zum Atelier eingerechnet – rund 40&nbsp;% betrieblich und lässt es im Privatvermögen.</p>
<div class="tblwrap"><table class="tbl sm"><tr><th>Posten und Rechnung</th><th>Betrag</th></tr>{fa_tbl}
<tr><td><strong>Fahrtkosten 2026</strong></td><td style="white-space:nowrap"><strong>1.470,30&nbsp;€</strong></td></tr></table></div>
<p>Die 9,6&nbsp;km zum Atelier zählen als 9 volle Kilometer, und zwar nur einfach. Die Kundenfahrten zählen dagegen mit Hin- und Rückweg. An den 170&nbsp;Atelier-Tagen kann Kim keine Homeoffice-Pauschale ansetzen; an Tagen, an denen sie überwiegend zu Hause arbeitet und nicht ins Atelier fährt, schon.</p>

<div class="cta"><h3>Jede Fahrt sauber aufschreiben</h3><p>Die Excel-Vorlage „Fahrtenbuch &amp; Fahrtkosten-Rechner“ ist für dein Privatfahrzeug gemacht: Datum, Start, Ziel, Zweck und km-Stand eintragen – die Vorlage rechnet mit 0,30&nbsp;€ je km für betriebliche Fahrten und 0,38&nbsp;€ Entfernungspauschale (automatisch nur einmal pro Tag), warnt bei Lücken im km-Stand und liefert Monatsübersicht und Jahressumme für die EÜR.</p><a class="btn" href="fahrtenbuch.html">Fahrtenbuch ansehen (12&nbsp;€)</a></div>

<h2 class="serif" id="faq">Häufige Fragen</h2>
<div class="faq" style="max-width:none">{faq_html(FA_FAQ)}</div>

<h2 class="serif">Quellen</h2>
{sources([("§ 4 EStG – Gewinnbegriff, Abs. 5 Satz 1 Nr. 6: Wege zwischen Wohnung und Betriebsstätte (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/estg/__4.html"),
("§ 9 EStG – Werbungskosten: Entfernungspauschale, Fahrtkosten, Verpflegung (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/estg/__9.html"),
("§ 6 EStG – Bewertung, Abs. 1 Nr. 4: private Kfz-Nutzung (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/estg/__6.html"),
("§ 5 BRKG – Wegstreckenentschädigung (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/brkg_2005/__5.html"),
("BMF-Schreiben vom 23.12.2014: Fahrten zwischen Wohnung und Betriebsstätte und Reisekosten bei Gewinneinkünften (Abdruck der IHK)","https://www.ihk.de/blueprint/servlet/resource/blob/1907906/edb0f3400db61b55a21b5e1c2ecc65ba/bmf-schreiben-reisekosten-bei-gewinnermittlung-data.pdf"),
("Steueränderungsgesetz 2025: Entfernungspauschale 0,38 € ab dem ersten Kilometer (Deutscher Bundestag)","https://www.bundestag.de/dokumente/textarchiv/2025/kw49-de-steueraenderungsgesetz-1128142")])}
{DISCL}
</article></div>"""
fa_head=EXTRA_CSS+ld(article_ld("Fahrtkosten absetzen als Selbstständiger: Was 2026 gilt",fa_desc,fa_url,FA_ISO))+ld(faq_ld(FA_FAQ))+ld(crumbs([("Solovorlagen","https://solovorlagen.de/"),("Ratgeber","https://solovorlagen.de/ratgeber.html"),("Fahrtkosten absetzen","https://solovorlagen.de/fahrtkosten-absetzen-selbststaendige.html")]))
page("Fahrtkosten absetzen als Selbstständiger 2026 | Solovorlagen",fa_desc,fa_body,"fahrtkosten-absetzen-selbststaendige.html",fa_head)

# ---------------- Ratgeber: Regelbesteuerung ab 2027 ----------------
RB_ISO="2026-12-07"; RB_STAND="07.12.2026"
RB_BYLINE=f'<p class="byline">Von <a href="impressum.html">Felix Merklinger-Lötzsch</a>, Solovorlagen · Stand: <time datetime="{RB_ISO}">{RB_STAND}</time></p>'
RB_FAQ=[
("Ab wann muss ich Umsatzsteuer berechnen, wenn mein Umsatz 2026 über 25.000 Euro liegt?","Ab dem 1. Januar 2027, und zwar für alle Leistungen, die du ab diesem Tag ausführst. Im Jahr 2026 bleibst du Kleinunternehmer, sofern dein Umsatz 2025 höchstens 25.000 Euro betrug und dein Umsatz 2026 nicht über 100.000 Euro steigt. Maßgeblich ist der Gesamtumsatz nach § 19 Abs. 2 UStG, also das Geld, das 2026 für in Deutschland steuerbare Umsätze tatsächlich eingegangen ist."),
("Muss ich den Wechsel zur Regelbesteuerung beim Finanzamt beantragen?","Nein. Der Wechsel tritt automatisch ein, wenn der Vorjahresumsatz über 25.000 Euro liegt. Kläre aber mit deinem Finanzamt, ob du deine Umsatzsteuer-Voranmeldungen monatlich oder vierteljährlich abgeben sollst, und beantrage bei Bedarf die Besteuerung nach vereinnahmten Entgelten (Ist-Versteuerung)."),
("Was gilt für eine Leistung aus dem Dezember, die erst im Januar bezahlt wird?","Sie bleibt steuerfrei nach der Kleinunternehmerregelung. Beim Wechsel zum 1. Januar kommt es darauf an, wann du die Leistung ausgeführt hast, nicht wann das Geld eingeht. Die Rechnung schreibst du deshalb noch mit dem Kleinunternehmer-Hinweis."),
("Bekomme ich die Vorsteuer aus Käufen vor dem Wechsel zurück?","In der Regel nicht. Für Lieferungen und Leistungen, die du noch als Kleinunternehmer erhalten hast, ist der direkte Vorsteuerabzug ausgeschlossen – maßgeblich ist der Zeitpunkt der Lieferung, nicht der Zahlung. Nur über § 15a UStG ist anteilig eine Berichtigung möglich, wenn auf das Wirtschaftsgut mehr als 1.000 Euro Umsatzsteuer entfallen (§ 44 UStDV) – ein Laptop für 1.428 Euro brutto mit 228 Euro Umsatzsteuer gehört nicht dazu."),
("Muss ich ab 2027 E-Rechnungen ausstellen?","Noch nicht, wenn dein Gesamtumsatz 2026 höchstens 800.000 Euro betrug. Dann darfst du Geschäftskunden 2027 weiter Papier- oder PDF-Rechnungen schicken; für eine PDF-Rechnung braucht es die Zustimmung des Empfängers, die formlos erteilt werden kann. Ab 2028 musst du inländischen Geschäftskunden E-Rechnungen ausstellen, ausgenommen Kleinbetragsrechnungen bis 250 Euro."),
("Kann ich später wieder Kleinunternehmer werden?","Ja. Liegt dein Gesamtumsatz 2027 – ohne Umsatzsteuer gerechnet – bei höchstens 25.000 Euro und bleibst du 2028 unter 100.000 Euro, bist du 2028 wieder Kleinunternehmer. Das gilt nicht, wenn du freiwillig auf die Kleinunternehmerregelung verzichtet hast: Der Verzicht bindet dich mindestens fünf Kalenderjahre.")]
rb_url="https://solovorlagen.de/regelbesteuerung-kleinunternehmer.html"
rb_desc="Über 25.000 € Umsatz 2026? Ab 1.1.2027 gilt die Regelbesteuerung: Rechnungen mit Umsatzsteuer, Preise, Voranmeldung und Vorsteuer – mit Beispiel."
rb_rows=[("Umsatzsteuer auf Aufträge Januar bis März","7.500&nbsp;€ netto × 19&nbsp;%","1.425,00&nbsp;€"),
("− Vorsteuer Software-Abo","3 × 59,50&nbsp;€ brutto → 3 × 9,50&nbsp;€","− 28,50&nbsp;€"),
("− Vorsteuer neuer Monitor (Februar)","357,00&nbsp;€ brutto → 57,00&nbsp;€","− 57,00&nbsp;€")]
rb_tbl="".join(f"<tr><td>{a}<br><small>{b}</small></td><td style=\"white-space:nowrap\">{c}</td></tr>" for a,b,c in rb_rows)
rb_body=f"""<div class="wrap" style="padding-top:40px;padding-bottom:64px"><article class="article">
<p class="eyebrow"><a href="ratgeber.html">Ratgeber</a> · Umsatzsteuer</p>
<h1 class="serif">Kleinunternehmergrenze überschritten: Was ab 2027 auf dich zukommt</h1>
{RB_BYLINE}
<div class="answer" id="antwort"><p><strong>Die Antwort in Kürze:</strong> Liegt dein Umsatz 2026 über <strong>25.000&nbsp;€</strong>, bist du ab dem <strong>1.&nbsp;Januar&nbsp;2027</strong> kein Kleinunternehmer mehr. Auf Rechnungen für Leistungen, die du ab dann ausführst, weist du in der Regel <strong>Umsatzsteuer</strong> aus (meist 19&nbsp;%), gibst <strong>Umsatzsteuer-Voranmeldungen</strong> ab und darfst im Gegenzug die <strong>Vorsteuer</strong> aus deinen Einkäufen abziehen. Was du im Dezember 2026 noch leistest, bleibt steuerfrei – auch wenn das Geld erst im Januar kommt. Beantragen musst du den Wechsel nicht; er tritt automatisch ein.</p></div>
<nav class="toc" aria-label="Inhalt"><strong>Inhalt</strong><ol>
<li><a href="#wann">Wann endet die Kleinunternehmerregelung?</a></li><li><a href="#stichtag">Dezember-Leistung, Januar-Zahlung</a></li>
<li><a href="#rechnungen">Was muss ab 2027 auf die Rechnung?</a></li><li><a href="#preise">Was passiert mit deinen Preisen?</a></li>
<li><a href="#voranmeldung">Umsatzsteuer-Voranmeldung</a></li><li><a href="#vorsteuer">Vorsteuer: Was du zurückbekommst</a></li>
<li><a href="#euer">EÜR und E-Rechnung</a></li><li><a href="#zurueck">Zurück zur Kleinunternehmerregelung?</a></li>
<li><a href="#checkliste">Checkliste für Dezember und Januar</a></li><li><a href="#beispiel">Beispiel: Maras Webdesign-Studio</a></li><li><a href="#faq">Häufige Fragen</a></li></ol></nav>

<h2 class="serif" id="wann">Wann endet die Kleinunternehmerregelung?</h2>
<p>Kleinunternehmer ist nach §&nbsp;19&nbsp;Abs.&nbsp;1 UStG, wer im <strong>Vorjahr höchstens 25.000&nbsp;€</strong> Umsatz hatte und im <strong>laufenden Jahr nicht über 100.000&nbsp;€</strong> kommt. Für 2027 heißt das:</p>
<div class="tblwrap"><table class="tbl sm"><tr><th>Dein Umsatz 2026</th><th>Folge</th></tr>
<tr><td>bis 25.000&nbsp;€</td><td>2027 weiter Kleinunternehmer, solange du 2027 nicht über 100.000&nbsp;€ kommst</td></tr>
<tr><td>über 25.000&nbsp;€, höchstens 100.000&nbsp;€</td><td>2026 noch Kleinunternehmer, <strong>ab 1.1.2027 Regelbesteuerung</strong></td></tr>
<tr><td>über 100.000&nbsp;€</td><td>Regelbesteuerung schon ab dem Umsatz, mit dem du die Grenze 2026 überschritten hast</td></tr></table></div>
<p>Gezählt wird der <strong>Gesamtumsatz</strong> nach §&nbsp;19&nbsp;Abs.&nbsp;2 UStG: das Geld, das 2026 für in Deutschland steuerbare Umsätze tatsächlich eingegangen ist, ohne Verkäufe von Anlagevermögen. Leistungen an Unternehmen im Ausland zählen meist nicht mit. Im Gründungsjahr gilt eine strengere Regel – Details im Ratgeber <a href="kleinunternehmerregelung-grenzen.html#gruendung">Kleinunternehmerregelung 2026</a>. Wo du gerade stehst, zeigt der kostenlose <a href="grenzen-check.html">Umsatzgrenzen-Check</a>.</p>

<h2 class="serif" id="stichtag">Leistung im Dezember, Geld im Januar: Was gilt?</h2>
<p>Für die Umsatzgrenze zählt das Zahlungsdatum. Für die Frage, ob eine einzelne Leistung schon mit Umsatzsteuer abgerechnet werden muss, zählt dagegen, <strong>wann du sie ausgeführt hast</strong> (Abschnitt&nbsp;19.7 UStAE):</p>
<ul><li><strong>Ausgeführt bis 31.12.2026:</strong> steuerfrei als Kleinunternehmer – auch wenn der Kunde erst 2027 zahlt. Die Rechnung bekommt noch den Kleinunternehmer-Hinweis.</li>
<li><strong>Ausgeführt ab 1.1.2027:</strong> Regelbesteuerung, also Rechnung mit Umsatzsteuer.</li>
<li><strong>Anzahlung 2026 für eine Leistung, die erst 2027 fertig wird:</strong> Die Leistung unterliegt dann grundsätzlich insgesamt der Regelbesteuerung – auch der angezahlte Teil. Lass die Schlussrechnung prüfen.</li></ul>
<p>Schreib deshalb auf jede Rechnung rund um den Jahreswechsel das <strong>Leistungsdatum</strong> oder den Leistungszeitraum. Ab 2027 ist es ohnehin Pflicht.</p>

<h2 class="serif" id="rechnungen">Was muss ab 2027 auf deine Rechnungen?</h2>
<p>Als Kleinunternehmer reichten die vereinfachten Angaben nach §&nbsp;34a UStDV. Ab dem Wechsel gelten die vollen Pflichtangaben nach <strong>§&nbsp;14&nbsp;Abs.&nbsp;4 UStG</strong>:</p>
<ul><li>vollständiger Name und Anschrift von dir und deinem Kunden</li>
<li>deine Steuernummer oder Umsatzsteuer-Identifikationsnummer</li>
<li>Ausstellungsdatum</li>
<li><strong>fortlaufende, einmalig vergebene Rechnungsnummer</strong> – als Kleinunternehmer freiwillig, jetzt Pflicht</li>
<li>Menge und Art der Lieferung bzw. Art und Umfang der Leistung</li>
<li><strong>Zeitpunkt der Leistung</strong> (Leistungsdatum oder -zeitraum)</li>
<li><strong>Nettobetrag</strong>, aufgeschlüsselt nach Steuersätzen</li>
<li><strong>Steuersatz und Steuerbetrag</strong> – meist 19&nbsp;%, für bestimmte Leistungen 7&nbsp;%</li>
<li>im Voraus vereinbarte Entgeltminderungen, zum Beispiel Skonto</li></ul>
<p>Der Hinweis auf die Kleinunternehmerregelung entfällt für Leistungen ab 2027. Bei <strong>Kleinbetragsrechnungen bis 250&nbsp;€</strong> brutto genügen weiter weniger Angaben: Statt Netto- und Steuerbetrag reichen der Bruttobetrag und der Steuersatz, Angaben zum Kunden sind nicht nötig (§&nbsp;33 UStDV). Für Leistungen an Unternehmen im Ausland gelten eigene Regeln – dort weist du meist keine deutsche Umsatzsteuer aus.</p>
<p>Wichtig: Weist du Umsatzsteuer aus, schuldest du sie dem Finanzamt – auch auf einer Rechnung für eine Leistung, die du noch bis 31.12.2026 als Kleinunternehmer ausgeführt hast (§&nbsp;14c&nbsp;Abs.&nbsp;2 UStG). Berichtigen lässt sich das nur mit Zustimmung des Finanzamts, wenn der Kunde keine Vorsteuer daraus abgezogen oder sie zurückgezahlt hat.</p>

<h2 class="serif" id="preise">Was passiert mit deinen Preisen?</h2>
<p>Ab 2027 steckt in jedem Preis Umsatzsteuer, die du ans Finanzamt weitergibst. Wie stark dich das trifft, hängt von deinen Kunden ab:</p>
<div class="tblwrap"><table class="tbl sm"><tr><th>Kunde</th><th>Auftrag, bisher 2.000&nbsp;€</th></tr>
<tr><td><strong>Unternehmen</strong> mit Vorsteuerabzug</td><td>Du berechnest 2.000&nbsp;€ + 380&nbsp;€ Umsatzsteuer = <strong>2.380&nbsp;€</strong>. Der Kunde holt sich die 380&nbsp;€ als Vorsteuer zurück – für ihn ändert sich nichts.</td></tr>
<tr><td><strong>Privatkunde</strong>, Preis wird erhöht</td><td>Er zahlt 2.380&nbsp;€, also 19&nbsp;% mehr als bisher; dir bleiben 2.000&nbsp;€.</td></tr>
<tr><td><strong>Privatkunde</strong>, Preis bleibt bei 2.000&nbsp;€</td><td>Darin stecken 319,33&nbsp;€ Umsatzsteuer; dir bleiben nur <strong>1.680,67&nbsp;€</strong>.</td></tr></table></div>
<p>Prüfe auch laufende Verträge und Abos: Ist dort ein fester Preis ohne den Zusatz „zuzüglich Umsatzsteuer“ vereinbart, gilt er in der Regel als Bruttopreis – dann zahlst du die Umsatzsteuer aus dem bisherigen Betrag. Sprich solche Kunden frühzeitig an. Wie du deinen Preis neu kalkulierst, zeigt der Ratgeber <a href="stundensatz-berechnen.html">Stundensatz berechnen</a>.</p>

<h2 class="serif" id="voranmeldung">Umsatzsteuer-Voranmeldung: monatlich oder vierteljährlich?</h2>
<p>Als Regelunternehmer meldest du die Umsatzsteuer laufend elektronisch über ELSTER an und zahlst sie bis zum <strong>10.&nbsp;Tag nach Ablauf des Voranmeldungszeitraums</strong> (§&nbsp;18&nbsp;Abs.&nbsp;1 UStG). Fällt der 10. auf ein Wochenende oder einen Feiertag, verschiebt sich die Frist auf den nächsten Werktag.</p>
<ul><li><strong>Rhythmus:</strong> Nach §&nbsp;18&nbsp;Abs.&nbsp;2 UStG ist der Voranmeldungszeitraum grundsätzlich das Kalendervierteljahr; lag die Umsatzsteuer des Vorjahres über 9.000&nbsp;€, der Monat. Bei höchstens 2.000&nbsp;€ kann das Finanzamt dich von Voranmeldungen befreien. Weil du 2026 als Kleinunternehmer keine Umsatzsteuer gezahlt hast, kläre mit deinem Finanzamt, welcher Rhythmus für dich gilt.</li>
<li><strong>Dauerfristverlängerung:</strong> Auf Antrag verschiebt sich jede Frist um einen Monat (§&nbsp;46 UStDV). Wer monatlich anmeldet, leistet dafür eine Sondervorauszahlung von einem Elftel der Summe der Vorauszahlungen des Vorjahres (§&nbsp;47 UStDV) – als ehemaliger Kleinunternehmer frag beim Finanzamt nach, wie sie für dich berechnet wird.</li>
<li><strong>Ist-Versteuerung:</strong> Lag dein Gesamtumsatz im Vorjahr bei höchstens 800.000&nbsp;€, kannst du beantragen, die Umsatzsteuer erst abzuführen, wenn der Kunde bezahlt hat (§&nbsp;20 UStG). Sonst entsteht sie schon mit Ablauf des Zeitraums, in dem du die Leistung ausgeführt hast, und ist mit der Voranmeldung zu zahlen – auch wenn das Geld noch fehlt.</li>
<li><strong>Erst 2026 gegründet?</strong> Ab 2027 gilt wieder: Im Gründungsjahr und im Folgejahr ist der Monat der Voranmeldungszeitraum (§&nbsp;18&nbsp;Abs.&nbsp;2 Satz&nbsp;4 UStG).</li>
<li><strong>Jahreserklärung:</strong> Für 2027 gibst du zusätzlich eine Umsatzsteuer-Jahreserklärung ab.</li></ul>
<p>Leg die vereinnahmte Umsatzsteuer am besten sofort auf ein eigenes Konto. Sie gehört nicht dir und kommt zur <a href="steuerruecklage-berechnen.html">Rücklage für die Einkommensteuer</a> noch hinzu.</p>

<h2 class="serif" id="vorsteuer">Vorsteuer: Was du ab 2027 zurückbekommst</h2>
<p>Der Vorteil der Regelbesteuerung: Die Umsatzsteuer auf deine betrieblichen Einkäufe ziehst du als <strong>Vorsteuer</strong> von deiner Umsatzsteuer ab – vorausgesetzt, du hast eine ordnungsgemäße Rechnung. Das gilt aber nur für Lieferungen und Leistungen, die du <strong>nach dem Wechsel</strong> beziehst:</p>
<ul><li>Für Käufe aus deiner Zeit als Kleinunternehmer ist der direkte Vorsteuerabzug ausgeschlossen – auch aus Anzahlungen und auch dann, wenn der Wechsel schon absehbar war (BMF-Schreiben vom 10.11.2025). Maßgeblich ist, wann du die Lieferung oder Leistung erhältst, nicht wann du bezahlst.</li>
<li>Nur über §&nbsp;15a UStG ist anteilig eine Berichtigung möglich, und zwar nur, wenn auf das Wirtschaftsgut <strong>mehr als 1.000&nbsp;€ Umsatzsteuer</strong> entfallen (§&nbsp;44&nbsp;Abs.&nbsp;1 UStDV) – bei 19&nbsp;% also ab einem Kaufpreis von mehr als rund 6.263&nbsp;€ brutto.</li>
<li>Steht eine größere Anschaffung an, kann es sich daher lohnen, sie dir erst ab Januar 2027 liefern zu lassen – nur die Zahlung zu verschieben reicht nicht. Der Betriebsausgabenabzug fällt dann allerdings erst ins Jahr 2027.</li></ul>

<h2 class="serif" id="euer">Was ändert sich in der EÜR – und bei der E-Rechnung?</h2>
<p>In der <a href="euer-kleinunternehmer.html">Einnahmen-Überschuss-Rechnung</a> zählt weiter das Zahlungsdatum. Neu ist: Die Umsatzsteuer, die deine Kunden zahlen, ist eine Betriebseinnahme; die Umsatzsteuer, die du ans Finanzamt überweist, und die Vorsteuer auf deine Einkäufe sind Betriebsausgaben. Über die Jahre gesehen verändert die Umsatzsteuer deinen Gewinn nicht; im einzelnen Jahr kann es durch Zahlungen über den Jahreswechsel Verschiebungen geben. Erstattet dir das Finanzamt Umsatzsteuer, ist das wieder eine Betriebseinnahme.</p>
<p>Bei der <a href="e-rechnung-kleinunternehmer.html#grenze">E-Rechnung</a> entfällt mit dem Wechsel die Ausnahme für Kleinunternehmer. War dein Gesamtumsatz 2026 nicht höher als 800.000&nbsp;€, darfst du Geschäftskunden 2027 aber weiter Papier- oder PDF-Rechnungen schicken (PDF mit Zustimmung des Empfängers). Ab 2028 musst du inländischen Geschäftskunden E-Rechnungen ausstellen; Kleinbetragsrechnungen bis 250&nbsp;€ sind ausgenommen. Rechnungen an Privatkunden betrifft das nicht.</p>

<h2 class="serif" id="zurueck">Kannst du wieder Kleinunternehmer werden?</h2>
<p>Ja. Die Prüfung läuft jedes Jahr neu: Liegt dein Gesamtumsatz 2027 – jetzt <strong>ohne die Umsatzsteuer</strong> gerechnet – bei höchstens 25.000&nbsp;€ und bleibst du 2028 unter 100.000&nbsp;€, bist du 2028 wieder Kleinunternehmer. Das gilt nicht, wenn du freiwillig auf die Regelung verzichtet hast: Der Verzicht bindet dich mindestens fünf Kalenderjahre (§&nbsp;19&nbsp;Abs.&nbsp;3 UStG). Beim Wechsel zurück kann für teure Anlagegüter, bei denen du Vorsteuer abgezogen hast, eine Berichtigung zu deinen Lasten fällig werden (§&nbsp;15a UStG, ab mehr als 1.000&nbsp;€ Vorsteuer).</p>

<h2 class="serif" id="checkliste">Checkliste für Dezember und Januar</h2>
<ol><li><strong>Umsatz 2026 prüfen:</strong> Zahlungseingänge 2026 ohne Anlageverkäufe und ohne nicht in Deutschland steuerbare Auslandsumsätze – liegen sie über 25.000&nbsp;€?</li>
<li><strong>Dezember-Leistungen abschließen:</strong> Rechnungen über Leistungen bis 31.12. noch mit Kleinunternehmer-Hinweis und Leistungsdatum schreiben.</li>
<li><strong>Rechnungsvorlage umstellen:</strong> fortlaufende Nummer, Leistungsdatum, Nettobetrag, Steuersatz und Steuerbetrag.</li>
<li><strong>Preise festlegen</strong> und Stammkunden informieren, vor allem bei laufenden Verträgen.</li>
<li><strong>Mit dem Finanzamt klären:</strong> Voranmeldungsrhythmus, bei Bedarf Ist-Versteuerung und Dauerfristverlängerung beantragen.</li>
<li><strong>Steuerkonto einrichten</strong> und die Umsatzsteuer bei jedem Zahlungseingang beiseitelegen.</li>
<li><strong>Größere Anschaffungen planen:</strong> Vorsteuer gibt es erst für Lieferungen und Leistungen ab 1.1.2027 – nur die Zahlung zu verschieben reicht nicht.</li></ol>

<h2 class="serif" id="beispiel">Beispiel: Maras Webdesign-Studio</h2>
<p><strong>Mara</strong> ist seit 2023 selbstständige Webdesignerin. 2025 lag ihr Umsatz bei 21.300&nbsp;€, 2026 ist sie also Kleinunternehmerin. Bis Ende 2026 gehen 28.400&nbsp;€ auf ihrem Konto ein – damit ist sie ab dem <strong>1.&nbsp;Januar&nbsp;2027</strong> Regelunternehmerin.</p>
<ul><li><strong>Dezember:</strong> Ein Website-Relaunch wird am 14.12.2026 abgenommen, der Kunde zahlt die 1.800&nbsp;€ am 11.1.2027. Die Leistung bleibt steuerfrei; Mara schreibt die Rechnung mit Kleinunternehmer-Hinweis.</li>
<li><strong>Laptop:</strong> Im November 2026 hat sie einen Laptop für 1.428&nbsp;€ brutto gekauft. Die enthaltenen 228&nbsp;€ Umsatzsteuer bekommt sie nicht zurück; für eine Berichtigung liegt der Betrag unter der Grenze von 1.000&nbsp;€.</li>
<li><strong>Preise:</strong> Ihre Kunden sind überwiegend Unternehmen. Ihr Website-Paket kostet weiter 2.000&nbsp;€ netto, auf der Rechnung stehen jetzt 2.380&nbsp;€.</li>
<li><strong>Finanzamt:</strong> Mara beantragt die Ist-Versteuerung; das Finanzamt legt eine vierteljährliche Abgabe fest.</li></ul>
<p>Im ersten Quartal 2027 bezahlen ihre Kunden Aufträge aus 2027 über 7.500&nbsp;€ netto:</p>
<div class="tblwrap"><table class="tbl sm"><tr><th>Posten und Rechnung</th><th>Betrag</th></tr>{rb_tbl}
<tr><td><strong>Zahllast 1.&nbsp;Quartal 2027</strong></td><td style="white-space:nowrap"><strong>1.339,50&nbsp;€</strong></td></tr></table></div>
<p>Die Voranmeldung ist bis 10.&nbsp;April&nbsp;2027 fällig; weil das ein Samstag ist, reicht Montag, der 12.&nbsp;April. Die 1.800&nbsp;€ aus der Dezember-Rechnung gehören nicht in die Voranmeldung, weil die Leistung noch steuerfrei war.</p>

<div class="cta"><h3>Wo stehst du mit deinem Umsatz 2026?</h3><p>Der kostenlose Umsatzgrenzen-Check zeigt in Sekunden, ob du 2027 noch Kleinunternehmer bist. Wer nah an der Grenze arbeitet, behält sie mit dem <a href="cockpit.html" style="color:#fff">Kleinunternehmer-Cockpit</a> laufend im Blick: Die Excel-Vorlage zeigt mit einer Ampel, wie viel der 100.000&#8209;€&#8209;Grenze ausgeschöpft ist, rechnet aufs Jahr hoch und warnt vor der 25.000&#8209;€&#8209;Grenze fürs Folgejahr. Hinweis: Unser Rechnungs-Generator ist für Kleinunternehmer-Rechnungen gemacht und weist keine Umsatzsteuer aus.</p><a class="btn" href="grenzen-check.html">Umsatzgrenzen-Check starten</a></div>

<h2 class="serif" id="faq">Häufige Fragen</h2>
<div class="faq" style="max-width:none">{faq_html(RB_FAQ)}</div>

<h2 class="serif">Quellen</h2>
{sources([("§ 19 UStG – Besteuerung der Kleinunternehmer (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/ustg_1980/__19.html"),
("§ 14 UStG – Ausstellung von Rechnungen (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/ustg_1980/__14.html"),
("§ 18 UStG – Besteuerungsverfahren, Voranmeldung (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/ustg_1980/__18.html"),
("§ 20 UStG – Berechnung der Steuer nach vereinnahmten Entgelten (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/ustg_1980/__20.html"),
("§ 44 UStDV – Vereinfachungen bei der Berichtigung des Vorsteuerabzugs (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/ustdv_1980/__44.html"),
("§ 33 UStDV – Rechnungen über Kleinbeträge (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/ustdv_1980/__33.html"),
("§ 47 UStDV – Sondervorauszahlung (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/ustdv_1980/__47.html"),
("BMF-Schreiben vom 10.11.2025: Vorsteuerabzug beim Übergang zur Regelbesteuerung (Bericht Otto Schmidt Verlag)","https://www.otto-schmidt.de/news/steuerrecht/vorsteuerabzug-aus-einem-leistungsbezug-vor-dem-ubergang-des-unternehmers-zur-regelbesteuerung-bzw-kleinunternehmerregelung-nach-19-ustg-2025-11-13.html"),
("BMF-Schreiben vom 18.03.2025: Sonderregelung für Kleinunternehmer, Abschnitt 19.7 UStAE – Wechsel der Besteuerungsform (bundesfinanzministerium.de)","https://www.bundesfinanzministerium.de/Content/DE/Downloads/BMF_Schreiben/Steuerarten/Umsatzsteuer/Umsatzsteuer-Anwendungserlass/2025-03-18-sonderregelung-kleinunternehmer.pdf?__blob=publicationFile")])}
{DISCL}
</article></div>"""
rb_head=EXTRA_CSS+ld(article_ld("Kleinunternehmergrenze überschritten: Was ab 2027 auf dich zukommt",rb_desc,rb_url,RB_ISO))+ld(faq_ld(RB_FAQ))+ld(crumbs([("Solovorlagen","https://solovorlagen.de/"),("Ratgeber","https://solovorlagen.de/ratgeber.html"),("Regelbesteuerung ab 2027","https://solovorlagen.de/regelbesteuerung-kleinunternehmer.html")]))
page("Über 25.000 € Umsatz? Regelbesteuerung 2027 | Solovorlagen",rb_desc,rb_body,"regelbesteuerung-kleinunternehmer.html",rb_head)

# ---------------- Ratgeber: Zahlungserinnerung, Mahnung, Verzugszinsen ----------------
ZM_ISO="2026-12-14"; ZM_STAND="14.12.2026"
ZM_BYLINE=f'<p class="byline">Von <a href="impressum.html">Felix Merklinger-Lötzsch</a>, Solovorlagen · Stand: <time datetime="{ZM_ISO}">{ZM_STAND}</time></p>'
ZM_FAQ=[
("Ab wann ist ein Kunde mit der Zahlung in Verzug?","Entweder mit Zugang deiner Mahnung nach Fälligkeit (setzt du darin eine Frist, mit deren Ablauf), ohne Mahnung an einem vereinbarten Zahlungstermin oder spätestens 30 Tage nach Fälligkeit und Zugang der Rechnung (§ 286 BGB). Bei Privatkunden gilt die 30-Tage-Regel nur, wenn du in der Rechnung ausdrücklich darauf hingewiesen hast."),
("Muss ich vor einer Mahnung eine Zahlungserinnerung schicken?","Nein. Eine Zahlungserinnerung ist eine Höflichkeit, kein gesetzlicher Schritt. Rechtlich reicht eine einzige eindeutige Zahlungsaufforderung nach Fälligkeit; auch eine freundlich formulierte Erinnerung kann als Mahnung wirken, wenn sie klar zur Zahlung auffordert. Drei Mahnstufen schreibt kein Gesetz vor."),
("Wie hoch sind die Verzugszinsen 2026?","Der Basiszinssatz beträgt seit 1. Juli 2026 1,52 Prozent. Gegenüber Unternehmen sind es 9 Prozentpunkte darüber, also 10,52 Prozent im Jahr, gegenüber Privatkunden 5 Prozentpunkte darüber, also 6,52 Prozent. Der Basiszinssatz wird zum 1. Januar und 1. Juli neu festgelegt."),
("Darf ich Mahngebühren verlangen?","Nur, wenn der Kunde schon in Verzug ist, und nur in Höhe deiner tatsächlichen Kosten wie Porto und Material, nicht für deine Arbeitszeit. Die Mahnung, die den Verzug erst auslöst, bezahlt der Kunde nicht. Gegenüber Unternehmen steht dir ab Verzug zusätzlich eine Pauschale von 40 Euro zu (§ 288 Abs. 5 BGB)."),
("Wann verjährt eine offene Rechnung?","In der Regel nach drei Jahren, gerechnet ab dem Ende des Jahres, in dem die Forderung entstanden ist (§§ 195, 199 BGB). Eine Forderung aus 2023 verjährt also mit Ablauf des 31. Dezember 2026. Eine Mahnung stoppt die Verjährung nicht, ein gerichtlicher Mahnbescheid schon – der Antrag muss bis zum Fristende beim Mahngericht eingehen."),
("Muss ich als Kleinunternehmer auf Verzugszinsen Umsatzsteuer berechnen?","Nein. Verzugszinsen und die 40-Euro-Pauschale sind Schadensersatz und keine Bezahlung einer Leistung, deshalb fällt darauf keine Umsatzsteuer an – auch nicht für Regelunternehmer. In der Einnahmen-Überschuss-Rechnung sind sie aber Betriebseinnahmen, sobald das Geld eingeht.")]
zm_url="https://solovorlagen.de/zahlungserinnerung-mahnung-selbststaendige.html"
zm_desc="Kunde zahlt nicht? Ab wann er in Verzug ist, Muster für Zahlungserinnerung und Mahnung, Verzugszinsen 2026, 40-€-Pauschale und Verjährung."
zm_rows=[("Rechnung, zugegangen am 7.&nbsp;September","fällig sofort, kein Zahlungsziel vereinbart","1.500,00&nbsp;€"),
("+ Verzugszinsen für 60 Tage","1.500&nbsp;€ × 10,52&nbsp;% × 60 ÷ 365","25,94&nbsp;€"),
("+ Pauschale für Firmenkunden","§&nbsp;288&nbsp;Abs.&nbsp;5 BGB","40,00&nbsp;€")]
zm_tbl="".join(f"<tr><td>{a}<br><small>{b}</small></td><td style=\"white-space:nowrap\">{c}</td></tr>" for a,b,c in zm_rows)
zm_body=f"""<div class="wrap" style="padding-top:40px;padding-bottom:64px"><article class="article">
<p class="eyebrow"><a href="ratgeber.html">Ratgeber</a> · Rechnungen</p>
<h1 class="serif">Kunde zahlt nicht: Zahlungserinnerung, Mahnung und Verzugszinsen</h1>
{ZM_BYLINE}
<div class="answer" id="antwort"><p><strong>Die Antwort in Kürze:</strong> Zahlt ein Kunde nicht, schickst du nach Fälligkeit eine <strong>Mahnung</strong> mit klarer Frist – eine Zahlungserinnerung vorab ist freundlich, aber nicht vorgeschrieben. In <strong>Verzug</strong> ist der Kunde mit Zugang der Mahnung (setzt du darin eine Frist, mit deren Ablauf), ohne Mahnung an einem vereinbarten Zahlungstermin oder spätestens <strong>30&nbsp;Tage</strong> nach Fälligkeit und Zugang der Rechnung (bei Privatkunden nur mit Hinweis darauf in der Rechnung). Ab dann kannst du <strong>Verzugszinsen</strong> verlangen: 2026 gegenüber Firmen 10,52&nbsp;%, gegenüber Privatkunden 6,52&nbsp;% im Jahr, bei Firmen zusätzlich <strong>40&nbsp;€ Pauschale</strong>. Wichtig zum Jahresende: Forderungen aus 2023 verjähren in der Regel am <strong>31.&nbsp;Dezember&nbsp;2026</strong>.</p></div>
<nav class="toc" aria-label="Inhalt"><strong>Inhalt</strong><ol>
<li><a href="#faellig">Wann ist die Rechnung fällig?</a></li><li><a href="#verzug">Ab wann ist der Kunde in Verzug?</a></li>
<li><a href="#erinnerung">Zahlungserinnerung oder Mahnung?</a></li><li><a href="#muster">Muster zum Anpassen</a></li>
<li><a href="#zinsen">Verzugszinsen und 40-€-Pauschale</a></li><li><a href="#kosten">Mahngebühren: Was erlaubt ist</a></li>
<li><a href="#mahnbescheid">Wenn gar nichts kommt: Mahnbescheid</a></li><li><a href="#verjaehrung">Verjährung: Rechnungen aus 2023</a></li>
<li><a href="#steuer">Offene Rechnungen in EÜR und Umsatzgrenze</a></li><li><a href="#beispiel">Beispiel: Jonas’ Textauftrag</a></li><li><a href="#faq">Häufige Fragen</a></li></ol></nav>

<h2 class="serif" id="faellig">Wann ist die Rechnung fällig?</h2>
<p>Habt ihr nichts vereinbart, ist dein Geld <strong>sofort fällig</strong>, sobald du geleistet hast (§&nbsp;271 BGB) – bei einem Werk wie einer Website, einem Logo oder einem Text in der Regel mit der Abnahme. Ein Zahlungsziel wie „zahlbar innerhalb von 14&nbsp;Tagen“ ist am wirksamsten, wenn du es vorher mit dem Kunden vereinbarst, etwa im Angebot, in der Auftragsbestätigung oder im Vertrag. Steht es nur auf der Rechnung, bist du selbst daran gebunden: Mahnen kannst du erst nach Ablauf dieser Frist. Automatischen Verzug ohne Mahnung löst ein solches einseitiges Zahlungsziel aber nicht aus.</p>
<p>Ob du Kleinunternehmer bist oder nicht, spielt für Fälligkeit, Verzug und Mahnung keine Rolle – das regelt das Zivilrecht (BGB), nicht das Steuerrecht.</p>

<h2 class="serif" id="verzug">Ab wann ist der Kunde in Verzug?</h2>
<p>Erst ab Verzug kannst du Zinsen und Kosten verlangen. Nach §&nbsp;286 BGB tritt er auf einem von drei Wegen ein:</p>
<div class="tblwrap"><table class="tbl sm"><tr><th>Weg</th><th>Verzug ab</th></tr>
<tr><td><strong>Mahnung</strong> nach Fälligkeit</td><td>Zugang der Mahnung, bei gesetzter Frist deren Ablauf (§&nbsp;286&nbsp;Abs.&nbsp;1)</td></tr>
<tr><td><strong>Vereinbarter Termin</strong>, z.&nbsp;B. „Zahlung bis 15.1.“ oder „14&nbsp;Tage nach Lieferung“</td><td>Ablauf des Termins, ohne Mahnung (§&nbsp;286&nbsp;Abs.&nbsp;2)</td></tr>
<tr><td><strong>30-Tage-Regel</strong></td><td>spätestens 30&nbsp;Tage nach Fälligkeit und Zugang der Rechnung (§&nbsp;286&nbsp;Abs.&nbsp;3) – bei Privatkunden nur, wenn die Rechnung darauf besonders hinweist</td></tr></table></div>
<p>Für Rechnungen an Privatkunden lohnt sich deshalb ein Satz wie: <em>„Zahlen Sie nicht innerhalb von 30&nbsp;Tagen nach Fälligkeit und Zugang dieser Rechnung, kommen Sie ohne weitere Mahnung in Verzug (§&nbsp;286&nbsp;Abs.&nbsp;3 BGB).“</em> (Duzt du deine Kunden, passt du die Anrede an.) Bei Firmenkunden gilt die 30-Tage-Regel auch ohne Hinweis. Eine Mahnung kann den Verzug früher auslösen – aber erst nach Fälligkeit; eine Mahnung vor Fälligkeit wirkt nicht. Setzt du in der Mahnung eine Zahlungsfrist, beginnt der Verzug in der Regel erst mit deren Ablauf.</p>

<h2 class="serif" id="erinnerung">Zahlungserinnerung oder Mahnung?</h2>
<p>Rechtlich gibt es nur die <strong>Mahnung</strong>: eine eindeutige Aufforderung an den Kunden, die fällige Rechnung zu bezahlen. Eine besondere Form oder ein bestimmtes Wort schreibt das Gesetz nicht vor; eine E-Mail genügt, solange du den Zugang belegen kannst. Auch eine höflich formulierte „Zahlungserinnerung“ kann deshalb eine Mahnung sein, wenn sie klar zur Zahlung auffordert.</p>
<p>In der Praxis hat sich ein Ablauf in Stufen bewährt, weil die meisten Kunden einfach etwas übersehen haben:</p>
<ol><li><strong>Zahlungserinnerung</strong> kurz nach Fälligkeit: freundlich, mit Rechnungsnummer, Betrag und neuer Frist von etwa 7 bis 14&nbsp;Tagen.</li>
<li><strong>Mahnung</strong> nach Ablauf der Frist: sachlich, mit Hinweis auf Verzug, Verzugszinsen und – bei Firmen – die 40-€-Pauschale.</li>
<li><strong>Letzte Mahnung</strong> mit kurzer Frist und Ankündigung des gerichtlichen Mahnverfahrens.</li></ol>
<p>Drei Stufen sind keine Pflicht. Du kannst auch direkt nach der ersten erfolglosen Mahnung einen Mahnbescheid beantragen.</p>

<h2 class="serif" id="muster">Muster: Zahlungserinnerung und Mahnung</h2>
<p><strong>Zahlungserinnerung</strong> (Platzhalter in eckigen Klammern anpassen):</p>
<div class="pre" style="white-space:pre-wrap;background:#F6F7F4;border:1px solid var(--line);border-radius:10px;padding:14px 16px;overflow-wrap:anywhere">Betreff: Zahlungserinnerung zu Rechnung [Nr.] vom [Datum]

Hallo [Name],

sicher ist es im Alltag untergegangen: Für meine Rechnung [Nr.] vom [Datum] über [Betrag]&nbsp;€ habe ich noch keinen Zahlungseingang gefunden. Bitte überweise den Betrag bis zum [Datum] auf das in der Rechnung angegebene Konto.

Falls du schon bezahlt hast, betrachte diese Nachricht bitte als gegenstandslos.

Viele Grüße
[Dein Name]</div>
<p><strong>Mahnung</strong> an einen Firmenkunden:</p>
<div class="pre" style="white-space:pre-wrap;background:#F6F7F4;border:1px solid var(--line);border-radius:10px;padding:14px 16px;overflow-wrap:anywhere">Betreff: Mahnung zu Rechnung [Nr.] vom [Datum]

Sehr geehrte Damen und Herren,

meine Rechnung [Nr.] vom [Datum] über [Betrag]&nbsp;€ ist seit dem [Fälligkeitsdatum] fällig und trotz Zahlungserinnerung vom [Datum] noch offen. Bitte zahlen Sie den Betrag bis spätestens [Datum].

Seit dem [Datum] befinden Sie sich in Zahlungsverzug. Ich behalte mir vor, Verzugszinsen in Höhe von 9&nbsp;Prozentpunkten über dem Basiszinssatz sowie die Pauschale von 40&nbsp;€ nach §&nbsp;288&nbsp;Abs.&nbsp;5 BGB geltend zu machen. Geht die Zahlung nicht fristgerecht ein, beantrage ich einen gerichtlichen Mahnbescheid.

Mit freundlichen Grüßen
[Dein Name]</div>
<p>Bei Privatkunden entfällt die 40-€-Pauschale, und die Verzugszinsen betragen 5 statt 9&nbsp;Prozentpunkte über dem Basiszinssatz. Den Satz zum Verzugsbeginn schreibst du nur hinein, wenn der Kunde wirklich schon in Verzug ist (siehe <a href="#verzug">oben</a>).</p>

<h2 class="serif" id="zinsen">Verzugszinsen und 40-€-Pauschale</h2>
<p>Ab Verzug verzinst sich deine Forderung automatisch (§&nbsp;288 BGB). Grundlage ist der <strong>Basiszinssatz</strong> der Bundesbank, der zum 1.&nbsp;Januar und 1.&nbsp;Juli neu festgelegt wird; seit 1.&nbsp;Juli&nbsp;2026 beträgt er 1,52&nbsp;%.</p>
<div class="tblwrap"><table class="tbl sm"><tr><th>Kunde</th><th>Zinssatz</th><th>Stand 2.&nbsp;Halbjahr 2026</th></tr>
<tr><td>Unternehmen, Freiberufler, Vereine (kein Verbraucher beteiligt)</td><td>Basiszinssatz + 9&nbsp;Prozentpunkte</td><td><strong>10,52&nbsp;%</strong> pro Jahr</td></tr>
<tr><td>Privatkunde (Verbraucher)</td><td>Basiszinssatz + 5&nbsp;Prozentpunkte</td><td><strong>6,52&nbsp;%</strong> pro Jahr</td></tr></table></div>
<p><strong>So rechnest du:</strong> Betrag × Zinssatz × Verzugstage ÷ 365. Für 1.000&nbsp;€ und 30&nbsp;Tage Verzug gegenüber einer Firma sind das 1.000&nbsp;€ × 10,52&nbsp;% × 30 ÷ 365 = 8,65&nbsp;€. Ändert sich der Basiszinssatz während des Verzugs, rechnest du die Zeiträume getrennt.</p>
<p>Gegenüber Firmenkunden bekommst du zusätzlich eine <strong>Pauschale von 40&nbsp;€</strong> je verspäteter Rechnung (§&nbsp;288&nbsp;Abs.&nbsp;5 BGB). Sie wird auf spätere Kosten für Anwalt oder Inkasso angerechnet. Bei Privatkunden gibt es keine Pauschale.</p>

<h2 class="serif" id="kosten">Mahngebühren: Was erlaubt ist</h2>
<ul><li>Die Mahnung, die den Verzug erst auslöst, kostet den Kunden nichts.</li>
<li>Für weitere Mahnungen im Verzug darfst du nur deine <strong>tatsächlichen Kosten</strong> verlangen, etwa Porto und Material – nicht deine Arbeitszeit. Pauschalen von 10 oder 15&nbsp;€ pro Mahnung sind regelmäßig zu hoch.</li>
<li>Bei Firmenkunden deckt die 40-€-Pauschale solche Kosten in der Regel ab.</li></ul>

<h2 class="serif" id="mahnbescheid">Wenn gar nichts kommt: der gerichtliche Mahnbescheid</h2>
<p>Bleibt auch die Mahnung ohne Erfolg und bestreitet der Kunde die Forderung nicht, ist das <strong>gerichtliche Mahnverfahren</strong> der übliche nächste Schritt. Du beantragst den Mahnbescheid online über <a href="https://www.online-mahnantrag.de" rel="noopener">online-mahnantrag.de</a> beim für dich zuständigen zentralen Mahngericht, ohne Anwalt und ohne mündliche Verhandlung. Die Gerichtsgebühr ist eine halbe Gebühr nach dem Gerichtskostengesetz, <strong>mindestens 38&nbsp;€</strong>; bei Forderungen bis 1.000&nbsp;€ bleibt es bei 38&nbsp;€. Du streckst sie vor, am Ende trägt sie in der Regel der Schuldner.</p>
<p>Widerspricht der Kunde nicht, beantragst du nach Ablauf der Widerspruchsfrist einen Vollstreckungsbescheid und kannst damit vollstrecken lassen. Widerspricht er, geht es auf Antrag in ein normales Gerichtsverfahren über – spätestens dann lohnt sich rechtlicher Rat.</p>

<h2 class="serif" id="verjaehrung">Verjährung: Rechnungen aus 2023 bis 31.&nbsp;Dezember sichern</h2>
<p>Forderungen aus deinen Aufträgen verjähren in der Regel nach <strong>drei Jahren</strong> (§&nbsp;195 BGB). Die Frist beginnt erst mit dem <strong>Ende des Jahres</strong>, in dem die Forderung entstanden ist und du von Kunde und Anspruch wusstest (§&nbsp;199 BGB):</p>
<div class="tblwrap"><table class="tbl sm"><tr><th>Forderung entstanden</th><th>Verjährt mit Ablauf des</th></tr>
<tr><td>2023</td><td><strong>31.12.2026</strong></td></tr><tr><td>2024</td><td>31.12.2027</td></tr><tr><td>2025</td><td>31.12.2028</td></tr></table></div>
<p>Nach Ablauf darf der Kunde die Zahlung verweigern. <strong>Eine Mahnung oder Zahlungserinnerung hält die Verjährung nicht auf.</strong> Das tun zum Beispiel:</p>
<ul><li>ein <strong>Mahnbescheid</strong> oder eine Klage (§&nbsp;204 BGB) – es genügt, wenn der Antrag spätestens am letzten Tag der Frist beim Gericht eingeht und der Bescheid danach „demnächst“ zugestellt wird (§&nbsp;167 ZPO);</li>
<li>laufende <strong>Verhandlungen</strong> über die Forderung (§&nbsp;203 BGB);</li>
<li>ein <strong>Anerkenntnis</strong> des Kunden, etwa eine Abschlagszahlung oder eine Bitte um Ratenzahlung – dann beginnt die Frist neu (§&nbsp;212 BGB).</li></ul>
<p>Hast du noch offene Rechnungen aus 2023, prüfe sie jetzt: Der Antrag auf einen Mahnbescheid muss spätestens am 31.&nbsp;Dezember beim Mahngericht eingehen. Druckst du den Online-Antrag als Barcode-Formular aus, schick ihn rechtzeitig per Post ab.</p>

<h2 class="serif" id="steuer">Offene Rechnungen in der EÜR und bei der Umsatzgrenze</h2>
<p>In der <a href="euer-kleinunternehmer.html#zahlung">Einnahmen-Überschuss-Rechnung</a> zählt das Zahlungsdatum: Eine offene Rechnung ist noch keine Einnahme, du zahlst darauf also auch noch keine Einkommensteuer. Fällt die Forderung endgültig aus, gibt es entsprechend nichts abzuziehen. Auch für die <a href="kleinunternehmerregelung-grenzen.html#umsatz">Kleinunternehmergrenze</a> zählt der Umsatz erst, wenn das Geld eingeht – eine Dezember-Rechnung, die im Januar bezahlt wird, zählt fürs neue Jahr.</p>
<p>Verzugszinsen und die 40-€-Pauschale sind <strong>Schadensersatz</strong>, keine Bezahlung einer Leistung: Darauf fällt keine Umsatzsteuer an (für Verzugszinsen ausdrücklich Abschnitt&nbsp;1.3&nbsp;Abs.&nbsp;6 UStAE). In der EÜR sind sie Betriebseinnahmen im Jahr, in dem sie eingehen.</p>

<h2 class="serif" id="beispiel">Beispiel: Jonas’ Textauftrag</h2>
<p><strong>Jonas</strong> ist freiberuflicher Texter und Kleinunternehmer: 2025 hatte er 19.600&nbsp;€ Umsatz, 2026 werden es rund 23.000&nbsp;€. Für eine Agentur (GmbH) schreibt er Website-Texte, die Agentur nimmt sie ab. Ein Zahlungsziel haben sie nicht vereinbart. Seine Rechnung über 1.500&nbsp;€ – ohne Umsatzsteuer, mit Kleinunternehmer-Hinweis – geht der Agentur am Montag, 7.&nbsp;September&nbsp;2026, per E-Mail zu.</p>
<ul><li><strong>21. September:</strong> Jonas schickt eine freundliche Zahlungserinnerung mit Frist bis 30.&nbsp;September. Es kommt nichts.</li>
<li><strong>8. Oktober:</strong> Spätestens jetzt ist die Agentur in Verzug – 30&nbsp;Tage nach Zugang der Rechnung sind abgelaufen. (Weil seine Erinnerung klar zur Zahlung aufforderte, kann der Verzug sogar schon ab 1.&nbsp;Oktober (nach Ablauf ihrer Frist) begonnen haben; Jonas rechnet vorsichtig ab dem 8.&nbsp;Oktober.)</li>
<li><strong>12. Oktober:</strong> Mahnung mit Frist bis 26.&nbsp;Oktober und Hinweis auf Zinsen, Pauschale und Mahnbescheid.</li>
<li><strong>7. Dezember:</strong> Die Agentur zahlt endlich – nach 60&nbsp;Tagen Verzug.</li></ul>
<p>Jonas kann von der Agentur verlangen:</p>
<div class="tblwrap"><table class="tbl sm"><tr><th>Posten und Rechnung</th><th>Betrag</th></tr>{zm_tbl}
<tr><td><strong>Forderung insgesamt</strong></td><td style="white-space:nowrap"><strong>1.565,94&nbsp;€</strong></td></tr></table></div>
<p>Auf die 65,94&nbsp;€ Zinsen und Pauschale fällt keine Umsatzsteuer an, und sie zählen nicht zum Umsatz für die Kleinunternehmergrenze. In der EÜR 2026 sind sie Betriebseinnahmen, wenn das Geld noch 2026 eingeht.</p>

<div class="cta"><h3>Offene Rechnungen im Blick behalten</h3><p>Der <a href="rechnung.html" style="color:#fff">Rechnungs-Generator</a> für Kleinunternehmer führt dein Rechnungsbuch: Jede Rechnung bekommt automatisch den Status Offen, Überfällig oder Bezahlt, dazu die Summe der offenen Posten. Für überfällige Rechnungen erstellt die Excel-Vorlage eine fertige, freundliche Zahlungserinnerung mit neuer Frist. Verzugszinsen und Mahnverfahren berechnet sie nicht.</p><a class="btn" href="rechnung.html">Zum Rechnungs-Generator (15&nbsp;€)</a></div>

<h2 class="serif" id="faq">Häufige Fragen</h2>
<div class="faq" style="max-width:none">{faq_html(ZM_FAQ)}</div>

<h2 class="serif">Quellen</h2>
{sources([("§ 286 BGB – Verzug des Schuldners (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/bgb/__286.html"),
("§ 288 BGB – Verzugszinsen und sonstiger Verzugsschaden (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/bgb/__288.html"),
("§ 271 BGB – Leistungszeit (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/bgb/__271.html"),
("§ 195 BGB – Regelmäßige Verjährungsfrist (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/bgb/__195.html"),
("§ 199 BGB – Beginn der regelmäßigen Verjährungsfrist (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/bgb/__199.html"),
("§ 204 BGB – Hemmung der Verjährung durch Rechtsverfolgung (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/bgb/__204.html"),
("Deutsche Bundesbank: Basiszinssatz zum 1. Juli 2026 auf 1,52 %","https://www.bundesbank.de/de/presse/pressemitteilungen/bekanntgabe-des-basiszinssatzes-zum-1-juli-2026-anpassung-auf-1-52--941386"),
("Justiz NRW: Das gerichtliche Mahnverfahren (Kosten, mindestens 38 €)","https://www.justiz.nrw/node/2198")])}
<p class="note">Dieser Ratgeber erklärt die allgemeine Rechtslage verständlich und ersetzt keine Rechts- oder Steuerberatung. Bei Streit über eine Forderung wende dich an eine Anwältin oder einen Anwalt, bei steuerlichen Fragen an eine Steuerberatung.</p>
</article></div>"""
zm_head=EXTRA_CSS+ld(article_ld("Kunde zahlt nicht: Zahlungserinnerung, Mahnung und Verzugszinsen",zm_desc,zm_url,ZM_ISO))+ld(faq_ld(ZM_FAQ))+ld(crumbs([("Solovorlagen","https://solovorlagen.de/"),("Ratgeber","https://solovorlagen.de/ratgeber.html"),("Zahlungserinnerung und Mahnung","https://solovorlagen.de/zahlungserinnerung-mahnung-selbststaendige.html")]))
page("Kunde zahlt nicht? Zahlungserinnerung & Mahnung | Solovorlagen",zm_desc,zm_body,"zahlungserinnerung-mahnung-selbststaendige.html",zm_head)

# ---------------- Ratgeber: AfA-Tabelle / Abschreibung (21.12.2026) ----------------
AT_ISO="2026-12-21"; AT_STAND="21.12.2026"
AT_BYLINE=f'<p class="byline">Von <a href="impressum.html">Felix Merklinger-Lötzsch</a>, Solovorlagen · Stand: <time datetime="{AT_ISO}">{AT_STAND}</time></p>'
AT_FAQ=[
("Wo finde ich die Nutzungsdauer für meine Anschaffung?","In der amtlichen AfA-Tabelle für die allgemein verwendbaren Anlagegüter (AfA-Tabelle AV) des Bundesfinanzministeriums; sie gilt für Anschaffungen ab 2001. Für viele Branchen gibt es eigene Tabellen, die dann vorgehen. Für Computerhardware und Software kannst du abweichend eine Nutzungsdauer von einem Jahr ansetzen (BMF-Schreiben vom 22.02.2022)."),
("Kann ich einen Laptop für 1.500 Euro sofort absetzen?","Ja. Für Computer, Laptops, Tablets, Monitore, Drucker und Software kannst du eine Nutzungsdauer von einem Jahr ansetzen und den Betrag im Jahr der Anschaffung vollständig abziehen – unabhängig vom Preis. Ausnahme: Nutzt du im selben Jahr den Sammelposten, gehören Computer von 250,01 bis 1.000 Euro netto dort hinein."),
("Was bedeutet monatsgenaue Abschreibung?","Im Jahr der Anschaffung bekommst du die Jahresrate nur anteilig: Für jeden vollen Monat vor dem Anschaffungsmonat fällt ein Zwölftel weg (§ 7 Abs. 1 Satz 4 EStG). Der Anschaffungsmonat selbst zählt voll. Eine Kamera, die im Mai geliefert wird, bringt im ersten Jahr also 8/12 der Jahresrate."),
("Lohnt sich die degressive Abschreibung für Kleinunternehmer?","Sie ist für bewegliche Wirtschaftsgüter möglich, die nach dem 30. Juni 2025 und vor dem 1. Januar 2028 angeschafft werden: bis zum Dreifachen der linearen Rate, höchstens 30 Prozent vom Restbuchwert (§ 7 Abs. 2 EStG). Sie verschiebt Abschreibung nach vorn, insgesamt setzt du nicht mehr ab. Das lohnt sich vor allem, wenn dein Gewinn in den ersten Jahren hoch besteuert wird. Liegt dein Einkommen ohnehin unter dem Grundfreibetrag, bringt der Vorzieheffekt kaum etwas."),
("Schreibe ich als Kleinunternehmer brutto oder netto ab?","Die Grenzen für GWG und Sammelposten prüfst du netto. Abgeschrieben wird aber der Bruttobetrag, weil Kleinunternehmer keine Vorsteuer abziehen und die Umsatzsteuer deshalb zu den Anschaffungskosten gehört (§ 9b Abs. 1 EStG)."),
("Was passiert, wenn ich ein abgeschriebenes Gerät verkaufe?","Der Verkaufserlös ist eine Betriebseinnahme, ein noch nicht abgeschriebener Restbuchwert eine Betriebsausgabe im Jahr des Verkaufs. Als Kleinunternehmer stellst du keine Umsatzsteuer in Rechnung, und der Verkauf von Anlagevermögen zählt nicht zum Umsatz für die Kleinunternehmergrenzen (§ 19 Abs. 2 UStG).")]
at_url="https://solovorlagen.de/afa-tabelle-abschreibung-selbststaendige.html"
at_desc="AfA-Tabelle für Selbstständige: Nutzungsdauer von Laptop, Handy, Kamera, Möbeln und Auto, monatsgenaue Abschreibung, degressive AfA bis 2027 und Beispiel."
at_nd=[("Computer, Laptop, Tablet, Monitor, Drucker, Software","1 Jahr","BMF 22.02.2022"),
("Smartphone, Handy (Mobilfunk&shy;endgerät)","5 Jahre","AV 6.13.2.2"),
("Pkw","6 Jahre","AV 4.2.1"),
("Kamera, Video- und Audiotechnik","7 Jahre","AV 6.14.4"),
("Fahrrad, E-Bike, Motorrad","7 Jahre","AV 4.2.2"),
("Kopierer","7 Jahre","AV 6.14.10"),
("Festnetztelefon und andere Kommunikations&shy;endgeräte","8 Jahre","AV 6.13.2.1"),
("Büromöbel (Schreibtisch, Stuhl, Regal)","13 Jahre","AV 6.15")]
at_ndt="".join(f"<tr><td>{a}</td><td><strong>{b}</strong></td><td><small>{c.replace(' ','&nbsp;',1) if c.startswith('AV') else c}</small></td></tr>" for a,b,c in at_nd)
at_rows=[("Laptop, Februar","1.666&nbsp;€ (1.400&nbsp;€ netto)","Computer: 1 Jahr","1.666,00&nbsp;€"),
("Kamera, Mai","2.975&nbsp;€ (2.500&nbsp;€ netto)","7 Jahre linear: 425&nbsp;€ × 8/12","283,33&nbsp;€"),
("Schreibtisch, September","714&nbsp;€ (600&nbsp;€ netto)","GWG, bis 800&nbsp;€ netto","714,00&nbsp;€"),
("Smartphone, Oktober","1.190&nbsp;€ (1.000&nbsp;€ netto)","5 Jahre linear: 238&nbsp;€ × 3/12","59,50&nbsp;€")]
at_tbl="".join(f"<tr><td>{a}<br><small>{b}</small></td><td>{c}</td><td style=\"white-space:nowrap\">{d}</td></tr>" for a,b,c,d in at_rows)
at_body=f"""<div class="wrap" style="padding-top:40px;padding-bottom:64px"><article class="article">
<p class="eyebrow"><a href="ratgeber.html">Ratgeber</a> · Steuern</p>
<h1 class="serif">AfA-Tabelle für Selbstständige: Nutzungsdauer und Abschreibung 2026</h1>
{AT_BYLINE}
<div class="answer" id="antwort"><p><strong>Die Antwort in Kürze:</strong> Was mehr als 800&nbsp;€ netto kostet und länger als ein Jahr genutzt wird, setzt du nicht auf einmal ab, sondern verteilst es über die <strong>Nutzungsdauer</strong> aus der amtlichen AfA-Tabelle: zum Beispiel Smartphone 5&nbsp;Jahre, Pkw 6, Kamera 7, Büromöbel 13. <strong>Computer und Software</strong> sind die Ausnahme: Hier kannst du 1&nbsp;Jahr Nutzungsdauer ansetzen und sie im Anschaffungsjahr voll absetzen. Jahresbetrag = Anschaffungskosten ÷ Nutzungsdauer, im ersten Jahr nur <strong>ab dem Anschaffungsmonat</strong>. Als Kleinunternehmer prüfst du die Grenzen netto und schreibst den <strong>Bruttobetrag</strong> ab. Für Anschaffungen bis Ende 2027 ist alternativ die <strong>degressive AfA</strong> mit bis zu 30&nbsp;% möglich.</p></div>
<nav class="toc" aria-label="Inhalt"><strong>Inhalt</strong><ol>
<li><a href="#wann">Wann muss ich abschreiben?</a></li><li><a href="#tabelle">AfA-Tabelle: Welche Nutzungsdauer gilt?</a></li>
<li><a href="#berechnen">So rechnest du die Abschreibung aus</a></li><li><a href="#degressiv">Degressive AfA bis 30&nbsp;%: Lohnt sie sich?</a></li>
<li><a href="#sonderfaelle">Gebraucht gekauft, privat mitgenutzt, verkauft</a></li><li><a href="#verzeichnis">Anlagenverzeichnis und Anlage AVEÜR</a></li>
<li><a href="#beispiel">Beispiel: Lukas’ Anschaffungen 2026</a></li><li><a href="#faq">Häufige Fragen</a></li></ol></nav>

<h2 class="serif" id="wann">Wann muss ich abschreiben – und wann nicht?</h2>
<p>Abschreiben heißt: Du verteilst die Kosten einer Anschaffung, die du mehrere Jahre im Betrieb nutzt, auf diese Jahre. Das Steuerrecht nennt das <strong>Absetzung für Abnutzung (AfA)</strong>, geregelt in §&nbsp;7 EStG. Ob du abschreiben musst, hängt vom Nettopreis ab:</p>
<div class="tblwrap"><table class="tbl sm"><tr><th>Nettopreis</th><th>Was gilt</th></tr>
<tr><td>bis 250&nbsp;€</td><td>sofort Betriebsausgabe</td></tr>
<tr><td>250,01 bis 800&nbsp;€</td><td>sofort absetzbar als geringwertiges Wirtschaftsgut (GWG) – oder Sammelposten</td></tr>
<tr><td>800,01 bis 1.000&nbsp;€</td><td>Abschreibung über die Nutzungsdauer – oder Sammelposten (5 × 20&nbsp;%)</td></tr>
<tr><td>über 1.000&nbsp;€</td><td>Abschreibung über die Nutzungsdauer</td></tr>
<tr><td>Computer und Software</td><td>Nutzungsdauer 1&nbsp;Jahr möglich – unabhängig vom Preis, im Anschaffungsjahr voll absetzbar (außer im Sammelposten: dann gehört Hardware von 250,01 bis 1.000&nbsp;€ netto dort hinein)</td></tr></table></div>
<p>Der Sammelposten ist eine Wahl fürs ganze Jahr: Nutzt du ihn, gehören alle Anschaffungen von 250,01 bis 1.000&nbsp;€ netto dieses Jahres hinein (§&nbsp;6&nbsp;Abs.&nbsp;2a EStG). Welche Variante für eine einzelne Anschaffung gilt, zeigt der kostenlose <a href="gwg-rechner.html">GWG-Rechner</a>. Dieser Ratgeber kümmert sich um alles, was du über mehrere Jahre abschreibst.</p>

<h2 class="serif" id="tabelle">AfA-Tabelle: Welche Nutzungsdauer gilt?</h2>
<p>Wie viele Jahre ein Wirtschaftsgut „hält“, legt das Bundesfinanzministerium in den <strong>AfA-Tabellen</strong> fest. Für Selbstständige ist meist die Tabelle für die <strong>allgemein verwendbaren Anlagegüter</strong> („AfA-Tabelle AV“) maßgeblich; sie gilt für alles, was nach dem 31.&nbsp;Dezember&nbsp;2000 angeschafft wurde. Die häufigsten Werte:</p>
<div class="tblwrap"><table class="tbl sm"><tr><th>Anschaffung</th><th>Nutzungs&shy;dauer</th><th>Fund&shy;stelle</th></tr>{at_ndt}</table></div>
<p>Die Tabellen sind kein Gesetz, sondern Erfahrungswerte der Betriebsprüfung, an die sich das Finanzamt hält. Eine kürzere Nutzungsdauer kannst du ansetzen, wenn du sie begründen kannst. Gibt es für deine Branche eine eigene AfA-Tabelle, geht sie der AV-Tabelle vor. Smartphones nennt das BMF-Schreiben zur Computerhardware nicht – sie stehen in der AfA-Tabelle als Mobilfunkendgeräte mit 5&nbsp;Jahren. Ein Drucker oder Multifunktionsgerät, das du am Computer nutzt, zählt dagegen als Peripheriegerät (1&nbsp;Jahr); die 7&nbsp;Jahre gelten für eigenständige Kopierer. Die 1-Jahres-Regel ist ein Angebot der Finanzverwaltung: Du darfst sie nutzen, musst aber nicht. Das Finanzamt beanstandet nicht, wenn du Computer und Software im Anschaffungsjahr voll absetzt, statt monatsgenau zu rechnen (BMF-Schreiben vom 22.02.2022).</p>

<h2 class="serif" id="berechnen">So rechnest du die Abschreibung aus</h2>
<p><strong>Lineare AfA pro Jahr = Anschaffungskosten ÷ Nutzungsdauer.</strong> Im Jahr der Anschaffung gibt es die Jahresrate nur anteilig: Für jeden vollen Monat <em>vor</em> dem Anschaffungsmonat fällt ein Zwölftel weg (§&nbsp;7&nbsp;Abs.&nbsp;1&nbsp;Satz&nbsp;4 EStG). Der Anschaffungsmonat zählt also voll mit. Maßgeblich ist, wann du die Sache geliefert bekommst – nicht, wann du bezahlst.</p>
<ul><li><strong>Kamera für 2.975&nbsp;€, geliefert im Mai:</strong> 2.975&nbsp;€ ÷ 7 = 425&nbsp;€ im Jahr. Im ersten Jahr Mai bis Dezember = 8 Monate: 425&nbsp;€ × 8/12 = <strong>283,33&nbsp;€</strong>.</li>
<li><strong>Folgejahre:</strong> je 425&nbsp;€, im letzten Jahr der Rest bis auf 0&nbsp;€ (hier: Januar bis April des achten Jahres, 141,67&nbsp;€).</li>
<li><strong>Restbuchwert:</strong> Anschaffungskosten minus alle bisherigen Abschreibungen – nach dem ersten Jahr 2.691,67&nbsp;€. Er wird wichtig, wenn du die Sache verkaufst.</li></ul>
<p><strong>Anschaffungskosten</strong> sind der Kaufpreis plus Nebenkosten wie Versand oder Montage, abzüglich Rabatt oder Skonto. Als Kleinunternehmer rechnest du mit dem <strong>Bruttobetrag</strong>, weil du keine Vorsteuer abziehst (§&nbsp;9b&nbsp;Abs.&nbsp;1 EStG). Die Grenzen von 250, 800 und 1.000&nbsp;€ prüfst du aber auch dann netto.</p>

<h2 class="serif" id="degressiv">Degressive AfA bis 30&nbsp;%: Lohnt sie sich?</h2>
<p>Für <strong>bewegliche</strong> Wirtschaftsgüter, die du nach dem 30.&nbsp;Juni&nbsp;2025 und vor dem 1.&nbsp;Januar&nbsp;2028 anschaffst, darfst du statt linear auch <strong>degressiv</strong> abschreiben (§&nbsp;7&nbsp;Abs.&nbsp;2 EStG). Dann setzt du jedes Jahr einen festen Prozentsatz vom jeweiligen Restbuchwert ab: höchstens das Dreifache des linearen Satzes und höchstens <strong>30&nbsp;%</strong>. Im ersten Jahr gilt auch hier nur der Anteil ab dem Anschaffungsmonat.</p>
<div class="tblwrap"><table class="tbl sm"><tr><th>Kamera 2.975&nbsp;€, Mai 2026, 7 Jahre</th><th>linear</th><th>degressiv 30&nbsp;%</th></tr>
<tr><td>Abschreibung 2026</td><td>283,33&nbsp;€</td><td><strong>595,00&nbsp;€</strong><br><small>2.975&nbsp;€ × 30&nbsp;% × 8/12</small></td></tr>
<tr><td>Restbuchwert 31.12.2026</td><td>2.691,67&nbsp;€</td><td>2.380,00&nbsp;€</td></tr>
<tr><td>Abschreibung 2027</td><td>425,00&nbsp;€</td><td><strong>714,00&nbsp;€</strong><br><small>2.380&nbsp;€ × 30&nbsp;%</small></td></tr></table></div>
<p>Insgesamt schreibst du degressiv nicht mehr ab – nur früher. Weil die Raten jedes Jahr kleiner werden, darfst du später zur linearen AfA wechseln; dann verteilst du den Restbuchwert auf die restliche Nutzungsdauer (§&nbsp;7&nbsp;Abs.&nbsp;3 EStG). Zurück zur degressiven AfA geht es nicht. Für Computer brauchst du die degressive AfA nicht, weil sie ohnehin im ersten Jahr voll absetzbar sind; Software ist kein bewegliches Wirtschaftsgut im Sinne der Vorschrift.</p>
<p><strong>Als Kleinunternehmer</strong> lohnt sich das Vorziehen für dich vor allem, wenn dein Gewinn schon jetzt spürbar besteuert wird oder später eher sinkt. Liegt dein zu versteuerndes Einkommen ohnehin unter dem Grundfreibetrag, sparst du durch höhere Abschreibungen heute keine Steuer – dann ist die lineare AfA meist die bessere Wahl. Wie viel Steuer bei welchem Gewinn anfällt, zeigt der Ratgeber <a href="steuerruecklage-berechnen.html#tabelle">Steuerrücklage berechnen</a>.</p>

<h2 class="serif" id="sonderfaelle">Gebraucht gekauft, privat mitgenutzt, verkauft</h2>
<ul><li><strong>Gebraucht gekauft:</strong> Statt der vollen Tabellendauer setzt du die <strong>Restnutzungsdauer</strong> an, also wie lange du das Gerät voraussichtlich noch nutzen kannst. Halte fest, wie du sie geschätzt hast (Alter, Zustand).</li>
<li><strong>Auch privat genutzt:</strong> Nutzt du zum Beispiel Smartphone oder Kamera auch privat, wirkt sich im Ergebnis nur der <strong>betriebliche Anteil</strong> der Abschreibung auf deinen Gewinn aus. Schätze den Anteil nachvollziehbar und bleib dabei. Für das Auto gelten eigene Regeln, siehe <a href="fahrtkosten-absetzen-selbststaendige.html#privatvermoegen">Fahrtkosten absetzen</a>.</li>
<li><strong>Verkauft oder entnommen:</strong> Der Verkaufserlös ist eine Betriebseinnahme, der noch nicht abgeschriebene Restbuchwert eine Betriebsausgabe im Jahr des Verkaufs. Nimmst du das Gerät stattdessen ins Privatvermögen, setzt du statt eines Erlöses den Teilwert (Zeitwert) als Entnahme an. Als Kleinunternehmer stellst du keine Umsatzsteuer in Rechnung, und der Verkauf von Anlagevermögen zählt nicht zum Umsatz für die <a href="kleinunternehmerregelung-grenzen.html#umsatz">Kleinunternehmergrenzen</a> (§&nbsp;19&nbsp;Abs.&nbsp;2 UStG).</li></ul>

<h2 class="serif" id="verzeichnis">Anlagenverzeichnis und Anlage AVEÜR</h2>
<p>Damit du über die Jahre den Überblick behältst, führst du ein <strong>Anlagenverzeichnis</strong>: je Wirtschaftsgut Bezeichnung, Anschaffungsdatum, Anschaffungskosten, Nutzungsdauer, Abschreibung des Jahres und Restbuchwert zum 31.&nbsp;Dezember. Geringwertige Wirtschaftsgüter über 250&nbsp;€ netto gehören in ein laufend geführtes Verzeichnis, wenn sich die Angaben nicht schon aus deiner Buchführung ergeben (§&nbsp;6&nbsp;Abs.&nbsp;2 EStG).</p>
<p>Mit der <a href="euer-kleinunternehmer.html">Einnahmen-Überschuss-Rechnung</a> übermittelst du über ELSTER auch die <strong>Anlage AVEÜR</strong>, wenn du Anlagevermögen hast: Dort stehen Anschaffungskosten, Zugänge, Abschreibungen, Abgänge und Buchwerte – die Summen kommen direkt aus deinem Verzeichnis. Die Abschreibungen des Jahres fließen als Betriebsausgaben in die Anlage EÜR.</p>

<h2 class="serif" id="beispiel">Beispiel: Lukas’ Anschaffungen 2026</h2>
<p><strong>Lukas</strong> ist selbstständiger Videograf und Kleinunternehmer: 2025 hatte er 21.000&nbsp;€ Umsatz, 2026 werden es rund 22.500&nbsp;€. Er kauft 2026 vier Dinge, die er ausschließlich beruflich nutzt, und nutzt keinen Sammelposten. Weil er keine Vorsteuer abzieht, rechnet er mit den Bruttopreisen; die Grenzen prüft er netto.</p>
<div class="tblwrap"><table class="tbl sm"><tr><th>Anschaffung (brutto)</th><th>Einordnung</th><th>Abzug 2026</th></tr>{at_tbl}
<tr><td colspan="2"><strong>Abschreibungen und GWG 2026 zusammen</strong></td><td style="white-space:nowrap"><strong>2.722,83&nbsp;€</strong></td></tr></table></div>
<ul><li><strong>Degressiv statt linear:</strong> Schreibt Lukas die Kamera mit 30&nbsp;% ab, sind es 2026 für die Kamera 595,00&nbsp;€ statt 283,33&nbsp;€ – zusammen <strong>3.034,50&nbsp;€</strong>. Auch das Smartphone dürfte er degressiv abschreiben.</li>
<li><strong>Mit Sammelposten:</strong> Dann müssten Schreibtisch und Smartphone (beide 250,01 bis 1.000&nbsp;€ netto) in den Sammelposten: (714&nbsp;€ + 1.190&nbsp;€) ÷ 5 = 380,80&nbsp;€ statt 773,50&nbsp;€ im Jahr 2026. Für Lukas lohnt sich der Sammelposten deshalb nicht.</li>
<li><strong>Ab 2027:</strong> Weiter laufen nur Kamera (linear 425&nbsp;€) und Smartphone (238&nbsp;€) – von 2027 bis 2030 zusammen 663&nbsp;€ pro Jahr. 2031 endet das Smartphone im September, die Kamera läuft bis April 2033.</li></ul>

<div class="cta"><h3>Abschreibungen automatisch berechnen</h3><p>Das <a href="afa.html" style="color:#fff">Anlagenverzeichnis &amp; der AfA-Rechner</a> ist eine Excel-Vorlage: Anschaffung eintragen – sie ordnet nach den Grenzen ein (Sofortabzug, GWG, lineare AfA, auf Wunsch Sammelposten), berücksichtigt die 1-Jahres-Regel für Computer und rechnet monatsgenau inklusive Restbuchwert zum 31.12. – mit Kleinunternehmer-Schalter. Die degressive AfA rechnet die Vorlage nicht.</p><a class="btn" href="afa.html">Zum AfA-Rechner (12&nbsp;€)</a></div>

<h2 class="serif" id="faq">Häufige Fragen</h2>
<div class="faq" style="max-width:none">{faq_html(AT_FAQ)}</div>

<h2 class="serif">Quellen</h2>
{sources([("§ 7 EStG – Absetzung für Abnutzung (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/estg/__7.html"),
("§ 6 EStG – Bewertung, Abs. 2 GWG und Abs. 2a Sammelposten (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/estg/__6.html"),
("§ 9b EStG – Umsatzsteuerrechtlicher Vorsteuerabzug (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/estg/__9b.html"),
("§ 19 UStG – Besteuerung der Kleinunternehmer (gesetze-im-internet.de)","https://www.gesetze-im-internet.de/ustg_1980/__19.html"),
("Bundesfinanzministerium: AfA-Tabellen (u. a. AfA-Tabelle AV)","https://www.bundesfinanzministerium.de/Web/DE/Themen/Steuern/Steuerverwaltungu-Steuerrecht/Betriebspruefung/AfA_Tabellen/afa_tabellen.html"),
("BMF-Schreiben vom 22.02.2022: Nutzungsdauer von Computerhardware und Software (PDF, IHK)","https://www.ihk.de/blueprint/servlet/resource/blob/5503784/477169aa20e2f5afe493340680db64dc/bmf-schreiben-2022-0222-data.pdf")])}
{DISCL}
</article></div>"""
at_head=EXTRA_CSS+ld(article_ld("AfA-Tabelle für Selbstständige: Nutzungsdauer und Abschreibung 2026",at_desc,at_url,AT_ISO))+ld(faq_ld(AT_FAQ))+ld(crumbs([("Solovorlagen","https://solovorlagen.de/"),("Ratgeber","https://solovorlagen.de/ratgeber.html"),("AfA-Tabelle und Abschreibung","https://solovorlagen.de/afa-tabelle-abschreibung-selbststaendige.html")]))
page("AfA-Tabelle 2026: Nutzungsdauer & Abschreibung | Solovorlagen",at_desc,at_body,"afa-tabelle-abschreibung-selbststaendige.html",at_head)

exec(open(os.path.join(HERE,"tools.py")).read())

# ---------------- Ratgeber-Übersicht ----------------
rg_body=f"""<div class="wrap" style="padding-top:40px;padding-bottom:64px"><div class="article">
<h1 class="serif">Ratgeber für Selbstständige und Kleinunternehmer</h1>
<p class="lead">Verständliche Antworten auf die Fragen, die sich Selbstständige wirklich stellen – mit Rechenbeispielen und Quellen.</p>
<div class="grid2">
<a class="pcard" href="kleinunternehmerregelung-grenzen.html"><div class="pbody"><h3>Kleinunternehmerregelung 2026: Die Umsatzgrenzen einfach erklärt</h3><p>25.000 € und 100.000 €, was beim Überschreiten passiert, Gründungsjahr, Rechnung und Beispiele.</p><div class="prow"><span class="more">Lesen →</span></div></div></a>
<a class="pcard" href="stundensatz-berechnen.html"><div class="pbody"><h3>Stundensatz berechnen als Selbstständiger</h3><p>Formel, Rechenbeispiel, abrechenbare Stunden und die 5 häufigsten Fehler.</p><div class="prow"><span class="more">Lesen →</span></div></div></a>
<a class="pcard" href="steuerruecklage-berechnen.html"><div class="pbody"><h3>Steuerrücklage berechnen: Wie viel zurücklegen?</h3><p>Prozentsätze nach dem Tarif 2026, zwei Rechenbeispiele, Vorauszahlungen und die Gründer-Falle.</p><div class="prow"><span class="more">Lesen →</span></div></div></a>
<a class="pcard" href="euer-kleinunternehmer.html"><div class="pbody"><h3>EÜR für Kleinunternehmer: So funktioniert die Einnahmen-Überschuss-Rechnung</h3><p>Zahlungsdatum statt Rechnungsdatum, Ausgaben brutto, was absetzbar ist, Beispielrechnung, Anlage EÜR und Fristen.</p><div class="prow"><span class="more">Lesen →</span></div></div></a>
<a class="pcard" href="homeoffice-pauschale-selbststaendige.html"><div class="pbody"><h3>Homeoffice-Pauschale 2026 für Selbstständige</h3><p>6 € je Tag bis 1.260 €, welche Tage zählen, Kundentermine, Arbeitszimmer und Beispielrechnung.</p><div class="prow"><span class="more">Lesen →</span></div></div></a>
<a class="pcard" href="nebengewerbe-anmelden.html"><div class="pbody"><h3>Nebengewerbe anmelden 2026: Ablauf, Kosten und Steuern</h3><p>Gewerbeamt und Fragebogen, Gewerbe oder freiberuflich, Kleinunternehmerregelung, 410-€-Grenze, Krankenversicherung und Beispiel.</p><div class="prow"><span class="more">Lesen →</span></div></div></a>
<a class="pcard" href="e-rechnung-kleinunternehmer.html"><div class="pbody"><h3>E-Rechnung für Kleinunternehmer: Was 2027 und 2028 gilt</h3><p>Ausstellen keine Pflicht, Empfangen schon: PDF oder XRechnung, Zeitplan bis 2028, Aufbewahrung und Beispiel.</p><div class="prow"><span class="more">Lesen →</span></div></div></a>
<a class="pcard" href="jahresende-checkliste-kleinunternehmer.html"><div class="pbody"><h3>Jahresende-Checkliste 2026 für Selbstständige und Kleinunternehmer</h3><p>Umsatzgrenze prüfen, Ausgaben vorziehen, Anschaffungen im Dezember, Vorauszahlung und welche Belege ab 2027 weg dürfen.</p><div class="prow"><span class="more">Lesen →</span></div></div></a>
<a class="pcard" href="regelbesteuerung-kleinunternehmer.html"><div class="pbody"><h3>Kleinunternehmergrenze überschritten: Was ab 2027 auf dich zukommt</h3><p>Stichtag, Rechnungen mit Umsatzsteuer, Preise, Voranmeldung, Vorsteuer, E-Rechnung, Checkliste und Beispiel.</p><div class="prow"><span class="more">Lesen →</span></div></div></a>
<a class="pcard" href="afa-tabelle-abschreibung-selbststaendige.html"><div class="pbody"><h3>AfA-Tabelle für Selbstständige: Nutzungsdauer und Abschreibung 2026</h3><p>Nutzungsdauer von Laptop, Handy, Kamera, Möbeln und Auto, monatsgenaue Abschreibung, degressive AfA bis 2027, Anlagenverzeichnis und Beispiel.</p><div class="prow"><span class="more">Lesen →</span></div></div></a>
<a class="pcard" href="zahlungserinnerung-mahnung-selbststaendige.html"><div class="pbody"><h3>Kunde zahlt nicht: Zahlungserinnerung, Mahnung und Verzugszinsen</h3><p>Fälligkeit, Verzug durch Mahnung oder nach 30 Tagen, Muster zum Anpassen, Verzugszinsen 2026, 40-€-Pauschale, Mahnbescheid und Verjährung.</p><div class="prow"><span class="more">Lesen →</span></div></div></a>
<a class="pcard" href="fahrtkosten-absetzen-selbststaendige.html"><div class="pbody"><h3>Fahrtkosten absetzen als Selbstständiger: Was 2026 gilt</h3><p>0,30 € je km für Kundenfahrten, 0,38 € Entfernungspauschale zur Betriebsstätte, Homeoffice, Nachweis, 50-%-Grenze und Beispiel.</p><div class="prow"><span class="more">Lesen →</span></div></div></a>
</div>
<h2 class="serif" id="rechner">Kostenlose Rechner</h2>
<div class="grid2">{rc_cards}</div>
</div></div>"""
page("Ratgeber für Selbstständige & Kleinunternehmer | Solovorlagen","Ratgeber für Selbstständige und Kleinunternehmer: Umsatzgrenzen, Regelbesteuerung 2027, EÜR, AfA-Tabelle, Mahnung, Fahrtkosten – plus kostenlose Rechner.",rg_body,"ratgeber.html",EXTRA_CSS)

# ---------------- sitemap, robots, llms.txt ----------------
urls=["","rechner.html","grenzen-check.html","rechnungstext-kleinunternehmer.html","gwg-rechner.html","fahrtkosten-rechner.html","kleinunternehmerregelung-grenzen.html","stundensatz-berechnen.html","steuerruecklage-berechnen.html","euer-kleinunternehmer.html","homeoffice-pauschale-selbststaendige.html","nebengewerbe-anmelden.html","e-rechnung-kleinunternehmer.html","jahresende-checkliste-kleinunternehmer.html","fahrtkosten-absetzen-selbststaendige.html","regelbesteuerung-kleinunternehmer.html","zahlungserinnerung-mahnung-selbststaendige.html","afa-tabelle-abschreibung-selbststaendige.html","ratgeber.html","paket.html","cockpit.html","rechnung.html","stundensatz.html","fahrtenbuch.html","afa.html"]
open(os.path.join(OUT,"sitemap.xml"),"w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f"  <url><loc>https://solovorlagen.de/{u}</loc><lastmod>{AT_ISO if u in ("afa-tabelle-abschreibung-selbststaendige.html","ratgeber.html","gwg-rechner.html") else ZM_ISO if u in ("zahlungserinnerung-mahnung-selbststaendige.html","rechnungstext-kleinunternehmer.html") else RB_ISO if u in ("regelbesteuerung-kleinunternehmer.html","kleinunternehmerregelung-grenzen.html") else FA_ISO if u=="fahrtkosten-absetzen-selbststaendige.html" else JE_ISO if u=="jahresende-checkliste-kleinunternehmer.html" else ER_ISO if u in ("e-rechnung-kleinunternehmer.html","kleinunternehmerregelung-grenzen.html") else NG_ISO if u in ("nebengewerbe-anmelden.html","euer-kleinunternehmer.html") else HO_ISO if u=="homeoffice-pauschale-selbststaendige.html" else EU_ISO if u in ("rechnungstext-kleinunternehmer.html","gwg-rechner.html","fahrtkosten-rechner.html") else SR_ISO if u=="steuerruecklage-berechnen.html" else ISO}</lastmod></url>\n" for u in urls)+"</urlset>\n")
open(os.path.join(OUT,"robots.txt"),"w").write("User-agent: *\nAllow: /\n\nSitemap: https://solovorlagen.de/sitemap.xml\n")
open(os.path.join(OUT,"llms.txt"),"w").write("""# Solovorlagen
> Excel-Vorlagen und Ratgeber für Selbstständige und Kleinunternehmer in Deutschland (Stand 2026). Betreiber: Felix Merklinger-Lötzsch, Aßlar.

## Ratgeber
- [Kleinunternehmerregelung 2026: Umsatzgrenzen einfach erklärt](https://solovorlagen.de/kleinunternehmerregelung-grenzen.html): 25.000 € Vorjahr, 100.000 € laufendes Jahr (netto), sofortiges Ende bei Überschreiten, Gründungsjahr 25.000 € ohne Hochrechnung, Rechnungshinweis, E-Rechnung.
- [Stundensatz berechnen als Selbstständiger](https://solovorlagen.de/stundensatz-berechnen.html): Formel, Rechenbeispiel (2.500 € netto ≈ 65 €/Stunde bei privater KV, mit gesetzlicher KV rund 77 €), abrechenbare Stunden, typische Fehler.
- [Steuerrücklage berechnen](https://solovorlagen.de/steuerruecklage-berechnen.html): Einkommensteuer 2026 nach § 32a EStG (Grundfreibetrag 12.348 €; Durchschnitt ca. 11 % bei 25.000 €, 18 % bei 40.000 €, 24 % bei 60.000 € zvE, Einzelveranlagung), Vorauszahlungen 10.3./10.6./10.9./10.12., Gründer-Falle Nachzahlung + Vorauszahlung, Kleinunternehmer ohne USt-Rücklage.
- [EÜR für Kleinunternehmer](https://solovorlagen.de/euer-kleinunternehmer.html): Einnahmen-Überschuss-Rechnung nach § 4 Abs. 3 EStG, Zufluss-/Abflussprinzip (§ 11 EStG, 10-Tage-Regel), Kleinunternehmer tragen Ausgaben brutto ein, GWG-Grenzen netto, Beispiel (21.600 € Einnahmen, 3.634 € Ausgaben, 17.966 € Gewinn), Anlage EÜR elektronisch (§ 60 Abs. 4 EStDV), Fristen 2026: 02.08.2027 bzw. 29.02.2028 mit Beratung, Belege 8 Jahre / Aufzeichnungen 10 Jahre.
- [Homeoffice-Pauschale 2026 für Selbstständige](https://solovorlagen.de/homeoffice-pauschale-selbststaendige.html): Tagespauschale 6 € je Tag, höchstens 1.260 € (210 Tage), § 4 Abs. 5 Satz 1 Nr. 6c EStG, Betriebsausgabe in der EÜR, kein Arbeitszimmer nötig, Tage überwiegend zu Hause ohne Aufsuchen der ersten Betriebsstätte; ohne anderen Arbeitsplatz auch Tage überwiegend beim Kunden, wenn zum Teil zu Hause gearbeitet wird; pro Tag nur einmal, Höchstbetrag für alle Tätigkeiten; Arbeitszimmer nur als Mittelpunkt (tatsächliche Kosten oder Jahrespauschale 1.260 €), nicht kombinierbar; Arbeitsmittel, Telefon/Internet und Fahrtkosten zusätzlich; Beispiel Kleinunternehmer 220 Tage → 1.260 €.
- [Nebengewerbe anmelden 2026](https://solovorlagen.de/nebengewerbe-anmelden.html): Gewerbeanzeige beim Gewerbeamt gleichzeitig mit Beginn (§ 14 GewO, Bußgeld bis 1.000 €), Gebühr je nach Gemeinde meist ca. 15–65 €, Fragebogen zur steuerlichen Erfassung über ELSTER innerhalb eines Monats (§ 138 AO), Freiberufler nur beim Finanzamt; Kleinunternehmerregelung möglich (Grenzen pro Person, Gehalt zählt nicht); Steuererklärungspflicht ab mehr als 410 € Nebeneinkünften (§ 46 EStG, Härteausgleich bis 820 €), IHK-beitragsfrei bis 5.200 € Gewerbeertrag, Gewerbesteuer-Freibetrag 24.500 €; GKV-Pflichtversicherte: keine Beiträge auf den Nebengewinn (§ 226 SGB V), freiwillig Versicherte schon; Beispiel Vintage-Shop 8.400 € Umsatz, 3.300 € Gewinn.
- [E-Rechnung für Kleinunternehmer](https://solovorlagen.de/e-rechnung-kleinunternehmer.html): Kleinunternehmer müssen keine E-Rechnungen ausstellen (§ 34a UStDV: stets sonstige Rechnung erlaubt, unbefristet), müssen sie aber seit 1.1.2025 empfangen können (E-Mail-Postfach reicht); E-Rechnung = strukturiertes Format nach EN 16931 (XRechnung, ZUGFeRD ab 2.0.1 außer MINIMUM/BASIC-WL), PDF = sonstige Rechnung; Zeitplan § 27 Abs. 38 UStG: 2027 Pflicht bei Vorjahresumsatz über 800.000 €, ab 2028 für alle B2B im Inland (Ausnahme Kleinbetragsrechnungen bis 250 €); Privatkunden nicht betroffen; Aufbewahrung 8 Jahre (§ 14b UStG), strukturierter Teil unverändert; Beispiel Übersetzerin 22.500 € Umsatz.
- [Jahresende-Checkliste 2026 für Kleinunternehmer](https://solovorlagen.de/jahresende-checkliste-kleinunternehmer.html): Umsatz 2026 nach vereinnahmten Entgelten prüfen (über 25.000 € → ab 1.1.2027 Regelbesteuerung, § 19 UStG; Anlagevermögen-Verkäufe zählen nicht); EÜR nach Zahlungsdatum (§ 11 EStG), Ausgaben im Dezember bezahlt = Betriebsausgabe 2026, Ausnahme 10-Tage-Regel für regelmäßig wiederkehrende Zahlungen; Anschaffungen im Dezember: GWG bis 800 € netto voll, Computer/Software voll (bei Sammelposten Computer 250,01–1.000 € netto dort), Jahr der Lieferung zählt, lineare AfA nur 1/12 (§ 7 Abs. 1 Satz 4 EStG); ESt-Vorauszahlung 10.12. (§ 37 EStG); Homeoffice 6 €/Tag max. 1.260 €, Fahrten 0,30 €/km bzw. 0,38 €; Aufbewahrung § 147 AO: Buchungsbelege 8 Jahre (ab 1.1.2027 vernichtbar: 2018 und früher), Aufzeichnungen 10 Jahre (2016 und früher), Geschäftsbriefe 6 Jahre (2020 und früher), nicht solange für Steuern mit offener Festsetzungsfrist von Bedeutung (z. B. Kaufbelege noch abgeschriebener Anlagegüter); Beispiel Fotografin 23.500 € Umsatz, Dezember-Ausgaben 1.934,33 €.
- [Fahrtkosten absetzen als Selbstständiger 2026](https://solovorlagen.de/fahrtkosten-absetzen-selbststaendige.html): betriebliche Fahrten mit Pkw im Privatvermögen 0,30 € je gefahrenem km (Motorrad/Roller 0,20 €), kein Höchstbetrag; Wohnung–erste Betriebsstätte Entfernungspauschale 0,38 € je vollem km einfache Strecke ab km 1, einmal pro Arbeitstag (§ 4 Abs. 5 Satz 1 Nr. 6 i. V. m. § 9 EStG), Höchstbetrag 4.500 € nicht bei eigenem Pkw; häusliches Arbeitszimmer ist keine Betriebsstätte (BMF 23.12.2014) → Kundenfahrten aus dem Homeoffice 0,30 €/km; dauerhafte Tätigkeit beim Kunden kann erste Betriebsstätte sein (unbefristet oder voraussichtlich mehr als 48 Monate); Parkgebühren/Maut bei betrieblichen Fahrten zusätzlich, ÖPNV tatsächliche Kosten, Verpflegung 14 € ab mehr als 8 Stunden; Nachweis Datum/Ziel/Anlass/km; 50-%-Grenze (unter 10 % Privatvermögen, 10–50 % Wahlrecht, über 50 % Betriebsvermögen mit tatsächlichen Kosten); Beispiel Grafikdesignerin 1.470,30 € Fahrtkosten.
- [Kleinunternehmergrenze überschritten: Regelbesteuerung ab 2027](https://solovorlagen.de/regelbesteuerung-kleinunternehmer.html): Umsatz 2026 über 25.000 € (vereinnahmt, § 19 Abs. 2 UStG) → ab 1.1.2027 Regelbesteuerung; über 100.000 € sofort; maßgeblich für die einzelne Leistung ist der Zeitpunkt der Ausführung (Abschnitt 19.7 UStAE): Leistung im Dezember 2026, Zahlung 2027 bleibt steuerfrei; Rechnungen ab 2027 mit Pflichtangaben nach § 14 Abs. 4 UStG (fortlaufende Nummer, Leistungszeitpunkt, Netto, Steuersatz, Steuerbetrag), Kleinbetragsrechnung bis 250 € (§ 33 UStDV), § 14c UStG; Preise B2B netto unverändert, Privatkunden +19 % oder weniger Netto (2.000 € brutto → 1.680,67 €); Voranmeldung bis 10. Tag nach Zeitraum, vierteljährlich/monatlich über 9.000 € Vorjahressteuer, Rhythmus mit Finanzamt klären, Dauerfristverlängerung (§ 46/47 UStDV), Ist-Versteuerung bis 800.000 € (§ 20 UStG); Vorsteuer nur für Leistungen nach dem Wechsel, § 15a-Berichtigung nur bei mehr als 1.000 € Vorsteuer (§ 44 UStDV); EÜR mit Umsatzsteuer als Einnahme/Ausgabe; E-Rechnung 2027 noch Papier/PDF bei Umsatz 2026 bis 800.000 €, ab 2028 Pflicht B2B; Rückkehr zur Kleinunternehmerregelung bei Umsatz 2027 bis 25.000 € netto (Verzicht bindet 5 Jahre); Beispiel Webdesignerin 28.400 € Umsatz 2026, Zahllast Q1 2027 1.339,50 €.
- [Kunde zahlt nicht: Zahlungserinnerung, Mahnung und Verzugszinsen](https://solovorlagen.de/zahlungserinnerung-mahnung-selbststaendige.html): Fälligkeit sofort ohne Vereinbarung (§ 271 BGB), einseitiges Zahlungsziel nur auf der Rechnung bindet den Gläubiger, löst aber keinen Verzug ohne Mahnung aus; Verzug durch Mahnung nach Fälligkeit (bei Fristsetzung mit Fristablauf), vereinbarten Termin oder spätestens 30 Tage nach Fälligkeit und Zugang der Rechnung (§ 286 Abs. 3 BGB, bei Verbrauchern nur mit Hinweis in der Rechnung); Zahlungserinnerung keine Pflicht, Muster für Erinnerung und Mahnung; Verzugszinsen § 288 BGB: Basiszinssatz 1,52 % seit 1.7.2026 → 10,52 % B2B, 6,52 % Verbraucher; 40 € Pauschale nur B2B (§ 288 Abs. 5); Mahngebühren nur tatsächliche Kosten, erste Mahnung nicht; gerichtlicher Mahnbescheid online, Gerichtsgebühr 0,5, mindestens 38 €; Verjährung 3 Jahre ab Jahresende (§§ 195, 199 BGB) → Forderungen aus 2023 verjähren mit Ablauf 31.12.2026, Mahnung hemmt nicht, Mahnbescheid schon, wenn der Antrag bis 31.12. beim Mahngericht eingeht (§ 204 BGB, § 167 ZPO); offene Rechnungen in der EÜR keine Einnahme; Verzugszinsen/Pauschale ohne Umsatzsteuer (Schadensersatz), Betriebseinnahme bei Zufluss; Beispiel Texter 1.500 € + 25,94 € Zinsen (60 Tage) + 40 € = 1.565,94 €.
- [AfA-Tabelle für Selbstständige: Nutzungsdauer und Abschreibung 2026](https://solovorlagen.de/afa-tabelle-abschreibung-selbststaendige.html): Abschreibung (§ 7 EStG) für Anschaffungen über 800 € netto mit mehr als einem Jahr Nutzung; Nutzungsdauer nach AfA-Tabelle AV (Smartphone 5, Pkw 6, Kamera/Video 7, Fahrrad 7, Kopierer 7, Kommunikationsendgeräte 8, Büromöbel 13 Jahre), Computerhardware und Software wahlweise 1 Jahr (BMF 22.02.2022); lineare AfA = Anschaffungskosten ÷ Nutzungsdauer, im ersten Jahr ab Anschaffungsmonat (§ 7 Abs. 1 Satz 4); Kleinunternehmer: Grenzen netto, Abschreibung brutto (§ 9b EStG); degressive AfA für bewegliche Wirtschaftsgüter, angeschafft 1.7.2025–31.12.2027, max. 3-fach linear und 30 % (§ 7 Abs. 2), Wechsel zu linear erlaubt; Restnutzungsdauer bei Gebrauchtem; Verkauf: Erlös Einnahme, Restbuchwert Ausgabe, Anlagevermögen zählt nicht zum Gesamtumsatz (§ 19 Abs. 2 UStG); Anlagenverzeichnis, Anlage AVEÜR; Beispiel Videograf (Kleinunternehmer) 2026: Laptop 1.666 €, Kamera 2.975 € (283,33 € linear / 595 € degressiv), Schreibtisch 714 € GWG, Smartphone 1.190 € (59,50 €) → 2.722,83 €.

## Werkzeuge
- [Umsatzgrenzen-Check 2026](https://solovorlagen.de/grenzen-check.html): kostenloser Online-Rechner zur Kleinunternehmergrenze.
- [Rechnungstext-Generator für Kleinunternehmer](https://solovorlagen.de/rechnungstext-kleinunternehmer.html): Hinweis „Steuerfreie Kleinunternehmerleistung gemäß § 19 Abs. 1 UStG“ zum Kopieren, Pflichtangaben nach § 34a UStDV (Rechnungsnummer nicht Pflicht), Kleinbetragsrechnung bis 250 €.
- [GWG-Rechner 2026](https://solovorlagen.de/gwg-rechner.html): Sofortabzug bis 250 €/800 € netto, Sammelposten 250,01–1.000 € (5 × 20 %), Computer/Software Nutzungsdauer 1 Jahr (außer bei Sammelposten), lineare AfA monatsgenau; Kleinunternehmer setzen brutto ab, Grenze gilt netto.
- [Fahrtkosten-Rechner 2026](https://solovorlagen.de/fahrtkosten-rechner.html): betriebliche Fahrten 0,30 €/km (Motorrad 0,20 €), Entfernungspauschale 0,38 € je vollem km ab dem 1. km, Höchstbetrag 4.500 € (nicht bei eigenem Pkw, bei Motorrad immer); nur für Fahrzeuge im Privatvermögen.

## Vorlagen
- [Kleinunternehmer-Cockpit](https://solovorlagen.de/cockpit.html), [Rechnungs-Generator](https://solovorlagen.de/rechnung.html), [Stundensatz-Rechner](https://solovorlagen.de/stundensatz.html), [Fahrtenbuch](https://solovorlagen.de/fahrtenbuch.html), [AfA-Rechner](https://solovorlagen.de/afa.html), [Paket](https://solovorlagen.de/paket.html)
""")
exec(open(os.path.join(HERE,"feeds.py")).read())
print("content ok")
