# Deutschland (DE)

- Kontinent: Europa
- Einträge: 769 (714 aktiv, 55 nicht aktiv)
- Daten: [`DE.json`](../../data/countries/DE.json)
- Hinweise: [`DE.md`](../../notes/DE.md)
- Quellen: [`DE.md`](../../sources/DE.md)

## Weitere Informationen

# Deutschland (DE)

## System

- Das Unterscheidungszeichen (1–3 Buchstaben, auch mit Ä, Ö, Ü) steht vorn und bezeichnet den Zulassungsbezirk (Landkreis oder kreisfreie Stadt).
- Seit dem 1. November 2012 kann ein Bezirk mehrere Zeichen ausgeben (Kennzeichenliberalisierung, "Altkennzeichen"). Ein Zeichen kann auch zu mehreren Bezirken gehören.

## Stand der Daten

769 Zeichen: 714 aktiv, 55 nicht aktiv.

- Nicht aktiv: 52 laut KBA auslaufende Zeichen sowie OVP, UER und WBG (laut KBA festgelegt, aber nicht ausgegeben; OVP und UER laufen dadurch faktisch ebenfalls aus).
- 28 aktive Zeichen laufen zusätzlich in einem früheren Kreis aus (z. B. AM, C, L, HZ). Das steht in `notes`.

## Modellierung

- Ein Objekt pro Zeichen. Mehrere Bezirke stehen in `region_name` mit " / " getrennt, bei BK auch zwei Länder in `parent_region`.
- Frühere Aufhebungen eines heute noch aktiven Zeichens in einzelnen Altkreisen (außer den vom KBA genannten) sind nicht erfasst.

## Sonderfälle

- SNH: seit 01.10.2026 wieder aktiv (in der KBA-Liste vom 16.04.2026 noch auslaufend).
- VIB: Landkreis Mühldorf a.Inn ergänzt (Ausgabe seit 02.01.2019 belegt, fehlt in der KBA-Liste).
- MU (Landkreis München, seit 19.01.2026) und MUC (Stadt München) sind neue Kürzel.
- BU, SPR, NRÜ: Rückkehr in der Region Hannover für 2027 angekündigt, noch `is_active: false`.

## Ausgeschlossen

- Bundes-, Landes-, Polizei-, Militär- und Diplomatenkennzeichen (BD, BP, BW, BWL, BYL, BBL, HEL, LSA, LSN, MVL, NL, NRW, RPL, SAL, SH, THL, THW, X, Y, 0).
- ROH (Rotenburg in Hannover): 1995 vollständig umgetauscht.
- Kennzeichen vor 1956 und DDR-Kennzeichen.
- "AG": leerer Eintrag in einer Wikipedia-Liste, ohne Beleg.

## Lücken

- Die neueste KBA-Liste (Stand 05.12.2026) war nicht vollständig abrufbar. Verwendet wurde der Text der Ausgabe vom 16.04.2026; nur der Abschnitt A wurde mit der Fassung vom 05.12.2026 verglichen (identisch).
- Daten zu Wiedereinführung und Aufhebung sowie "Abgeleitet von" stammen nur aus Wikipedia.

## Quellen

# Quellen DE (abgerufen am 30.12.2026)

## Amtlich

- KBA, "Kfz-Kennzeichen und auslaufende Kennzeichen in Deutschland", Stand 16.04.2026: https://www.kba.de/SharedDocs/Downloads/DE/Presse/kfz_kennzeichenliste_faltblatt.pdf?__blob=publicationFile&v=24
- KBA, Übersicht A bis Z, Stand 05.12.2026 (nur Abschnitt A abrufbar): https://www.kba.de/DE/Service/Kennzeichen/kennzeichen_node.html
- Bundesanzeiger, DT und LE (Suchauszug): https://www.bundesanzeiger.de/pub/publication/f3Kk9pI19sEw8ShV1dx/content/f3Kk9pI19sEw8ShV1dx/BAnz%20AT%2004.05.2026%20B3.pdf
- Rhein-Neckar-Kreis, SNH: https://www.rhein-neckar-kreis.de/altkennzeichen-snh-ist-zurueck
- Landkreis München, MU: https://www.landkreis-muenchen.de/artikel/start-fuer-mu-neues-kfz-kennzeichen-ab-januar/

## Wikipedia (de)

- https://de.wikipedia.org/wiki/Liste_der_Kfz-Kennzeichen_in_Deutschland
- https://de.wikipedia.org/wiki/Liste_aller_Kfz-Kennzeichen_der_Bundesrepublik_Deutschland
- https://de.wikipedia.org/wiki/Liste_der_deutschen_Kfz-Kennzeichen,_die_nicht_mehr_ausgegeben_werden
- https://de.wikipedia.org/wiki/G%C3%BCltigkeitsbeginn_der_deutschen_Kfz-Kennzeichen
- https://de.wikipedia.org/wiki/Kennzeichenliberalisierung

## Presse

- VIB im Landkreis Mühldorf: https://news.muehldorf-tv.de/Newsarchiv/news2019/201901/MT_G0119001.html
- BU, SPR, NRÜ: https://www.radio-hannover.de/hannover-news/springe-neustadt-burgdorf-gruenes-licht-fuer-altkennzeichen

## Kennzeichen

| Code | Position | Art | Region | Übergeordnete Region | Aktiv | Hinweise |
| --- | --- | --- | --- | --- | --- | --- |
| A | prefix | letters | Stadt Augsburg / Landkreis Augsburg | Bayern | ja | Von Stadt und Landkreis genutzt. |
| AA | prefix | letters | Ostalbkreis | Baden-Württemberg | ja | Abgeleitet von Aalen. |
| AB | prefix | letters | Stadt Aschaffenburg / Landkreis Aschaffenburg | Bayern | ja | Von Stadt und Landkreis genutzt. |
| ABG | prefix | letters | Landkreis Altenburger Land | Thüringen | ja | Aktuell vergeben. |
| ABI | prefix | letters | Landkreis Anhalt-Bitterfeld | Sachsen-Anhalt | ja | Aktuell vergeben. |
| AC | prefix | letters | Städteregion Aachen | Nordrhein-Westfalen | ja | Aktuell vergeben. |
| AE | prefix | letters | Vogtlandkreis | Sachsen | ja | Abgeleitet von Auerbach. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 09.11.2012. |
| AH | prefix | letters | Kreis Borken | Nordrhein-Westfalen | ja | Abgeleitet von Ahaus. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 01.02.2013. |
| AIB | prefix | letters | Landkreis München / Landkreis Rosenheim | Bayern | ja | Abgeleitet von Bad Aibling. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 10.07.2013. Von mehreren Zulassungsbezirken genutzt. |
| AIC | prefix | letters | Landkreis Aichach-Friedberg | Bayern | ja | Aktuell vergeben. |
| AK | prefix | letters | Landkreis Altenkirchen (Westerwald) | Rheinland-Pfalz | ja | Aktuell vergeben. |
| AL | prefix | letters | Landkreis Altena | Nordrhein-Westfalen | nein | Auslaufend (seit 01.01.1969 nicht mehr ausgegeben); Abwicklung: Zulassungsbehörde Märkischer Kreis. |
| ALF | prefix | letters | Landkreis Hildesheim | Niedersachsen | ja | Abgeleitet von Alfeld. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 15.11.2012. |
| ALS | prefix | letters | Landkreis Alsfeld | Hessen | nein | Auslaufend (seit 12.02.1979 nicht mehr ausgegeben); Abwicklung: Zulassungsbehörde Vogelsbergkreis. |
| ALZ | prefix | letters | Landkreis Aschaffenburg | Bayern | ja | Abgeleitet von Alzenau. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 11.07.2013. |
| AM | prefix | letters | Stadt Amberg | Bayern | ja | Für den früheren Landkreis auslaufend (Abwicklung: Zulassungsbehörde Amberg-Sulzbach). |
| AN | prefix | letters | Stadt Ansbach / Landkreis Ansbach | Bayern | ja | Von Stadt und Landkreis genutzt. |
| ANA | prefix | letters | Erzgebirgskreis | Sachsen | ja | Abgeleitet von Annaberg. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 09.11.2012. |
| ANG | prefix | letters | Landkreis Uckermark | Brandenburg | ja | Abgeleitet von Angermünde. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 03.04.2014. |
| ANK | prefix | letters | Landkreis Vorpommern-Greifswald ohne die Stadt Greifswald | Mecklenburg-Vorpommern | ja | Abgeleitet von Anklam. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 14.03.2013. |
| AÖ | prefix | letters | Landkreis Altötting | Bayern | ja | Aktuell vergeben. |
| AP | prefix | letters | Landkreis Weimarer Land | Thüringen | ja | Abgeleitet von Apolda. |
| APD | prefix | letters | Landkreis Weimarer Land | Thüringen | ja | Abgeleitet von Apolda. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 29.11.2012. |
| AR | prefix | letters | Kreis Arnsberg | Nordrhein-Westfalen | nein | Auslaufend (seit 01.01.1975 nicht mehr ausgegeben); Abwicklung: Zulassungsbehörde Hochsauerlandkreis. |
| ARN | prefix | letters | Ilm-Kreis | Thüringen | ja | Abgeleitet von Arnstadt. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 29.11.2012. |
| ART | prefix | letters | Kyffhäuserkreis | Thüringen | ja | Abgeleitet von Artern. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 29.11.2012. |
| AS | prefix | letters | Landkreis Amberg-Sulzbach | Bayern | ja | Aktuell vergeben. |
| ASD | prefix | letters | Landkreis Aschendorf-Hümmling | Niedersachsen | nein | Auslaufend (seit 05.04.1978 nicht mehr ausgegeben); Abwicklung: Zulassungsbehörde Emsland. |
| ASL | prefix | letters | Salzlandkreis | Sachsen-Anhalt | ja | Abgeleitet von Aschersleben. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 27.11.2012. |
| ASZ | prefix | letters | Erzgebirgskreis | Sachsen | ja | Abgeleitet von Aue, Schwarzenberg. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 09.11.2012. |
| AT | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | ja | Abgeleitet von Altentreptow. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 18.03.2013. |
| AU | prefix | letters | Erzgebirgskreis | Sachsen | ja | Abgeleitet von Aue. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 09.11.2012. |
| AUR | prefix | letters | Landkreis Aurich | Niedersachsen | ja | Aktuell vergeben. |
| AW | prefix | letters | Landkreis Ahrweiler | Rheinland-Pfalz | ja | Aktuell vergeben. |
| AZ | prefix | letters | Landkreis Alzey-Worms | Rheinland-Pfalz | ja | Aktuell vergeben. |
| AZE | prefix | letters | Landkreis Anhalt-Bitterfeld | Sachsen-Anhalt | ja | Abgeleitet von Anhalt-Zerbst. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 27.11.2012. |
| B | prefix | letters | Berlin | Berlin | ja | Aktuell vergeben. |
| BA | prefix | letters | Stadt Bamberg / Landkreis Bamberg | Bayern | ja | Von Stadt und Landkreis genutzt. |
| BAD | prefix | letters | Stadt Baden-Baden | Baden-Württemberg | ja | Aktuell vergeben. |
| BAR | prefix | letters | Landkreis Barnim | Brandenburg | ja | Aktuell vergeben. |
| BB | prefix | letters | Landkreis Böblingen | Baden-Württemberg | ja | Aktuell vergeben. |
| BBG | prefix | letters | Salzlandkreis | Sachsen-Anhalt | ja | Abgeleitet von Bernburg. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 27.11.2012. |
| BC | prefix | letters | Landkreis Biberach | Baden-Württemberg | ja | Aktuell vergeben. |
| BCH | prefix | letters | Neckar-Odenwald-Kreis | Baden-Württemberg | ja | Abgeleitet von Buchen. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 25.02.2013. |
| BE | prefix | letters | Kreis Warendorf | Nordrhein-Westfalen | ja | Abgeleitet von Beckum. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 22.04.2014. |
| BED | prefix | letters | Landkreis Mittelsachsen | Sachsen | ja | Abgeleitet von Brand-Erbisdorf. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 09.11.2012. |
| BEI | prefix | letters | Landkreis Beilngries | Bayern | nein | Auslaufend (seit 04.08.1974 nicht mehr ausgegeben); Abwicklung: Zulassungsbehörde Eichstätt. |
| BEL | prefix | letters | Landkreis Potsdam-Mittelmark | Brandenburg | ja | Abgeleitet von Bad Belzig. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 05.11.2025. |
| BER | prefix | letters | Landkreis Barnim | Brandenburg | ja | Abgeleitet von Bernau. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 19.03.2013. |
| BF | prefix | letters | Kreis Steinfurt | Nordrhein-Westfalen | ja | Abgeleitet von Burgsteinfurt. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 03.07.2013. |
| BGD | prefix | letters | Landkreis Berchtesgadener Land | Bayern | ja | Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 15.09.2016. |
| BGL | prefix | letters | Landkreis Berchtesgadener Land | Bayern | ja | Aktuell vergeben. |
| BH | prefix | letters | Ortenaukreis / Landkreis Rastatt | Baden-Württemberg | ja | Abgeleitet von Bühl. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 09.12.2013. Von mehreren Zulassungsbezirken genutzt. |
| BI | prefix | letters | Stadt Bielefeld | Nordrhein-Westfalen | ja | Aktuell vergeben. |
| BID | prefix | letters | Landkreis Marburg-Biedenkopf | Hessen | ja | Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 02.01.2013. |
| BIN | prefix | letters | Landkreis Mainz-Bingen | Rheinland-Pfalz | ja | Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 15.11.2012. |
| BIR | prefix | letters | Landkreis Birkenfeld | Rheinland-Pfalz | ja | Aktuell vergeben. |
| BIT | prefix | letters | Eifelkreis Bitburg-Prüm | Rheinland-Pfalz | ja | Aktuell vergeben. |
| BIW | prefix | letters | Landkreis Bautzen | Sachsen | ja | Abgeleitet von Bischofswerda. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 09.11.2012. |
| BK | prefix | letters | Rems-Murr-Kreis / Landkreis Schwäbisch Hall / Landkreis Börde | Baden-Württemberg / Sachsen-Anhalt | ja | Seit 01.10.2007 Zeichen des Landkreises Börde; als Altkennzeichen Backnang seit 02.12.2013 wieder im Rems-Murr-Kreis und seit 01.09.2018 auch im Landkreis Schwäbisch Hall. |
| BKS | prefix | letters | Landkreis Bernkastel-Wittlich | Rheinland-Pfalz | ja | Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 26.11.2012. |
| BL | prefix | letters | Zollernalbkreis | Baden-Württemberg | ja | Abgeleitet von Balingen. |
| BLB | prefix | letters | Kreis Siegen-Wittgenstein | Nordrhein-Westfalen | ja | Abgeleitet von Bad Berleburg. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 13.11.2012. |
| BLK | prefix | letters | Burgenlandkreis | Sachsen-Anhalt | ja | Aktuell vergeben. |
| BM | prefix | letters | Rhein-Erft-Kreis | Nordrhein-Westfalen | ja | Abgeleitet von Bergheim. |
| BN | prefix | letters | Stadt Bonn | Nordrhein-Westfalen | ja | Aktuell vergeben. |
| BNA | prefix | letters | Landkreis Leipzig | Sachsen | ja | Abgeleitet von Borna. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 09.11.2012. |
| BO | prefix | letters | Stadt Bochum | Nordrhein-Westfalen | ja | Aktuell vergeben. |
| BÖ | prefix | letters | Landkreis Börde | Sachsen-Anhalt | ja | Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 27.11.2012. |
| BOG | prefix | letters | Landkreis Straubing-Bogen | Bayern | ja | Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 02.07.2018. |
| BOH | prefix | letters | Kreis Borken | Nordrhein-Westfalen | ja | Abgeleitet von Bocholt. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 01.02.2013. |
| BOR | prefix | letters | Kreis Borken | Nordrhein-Westfalen | ja | Aktuell vergeben. |
| BOT | prefix | letters | Stadt Bottrop | Nordrhein-Westfalen | ja | Aktuell vergeben. |
| BR | prefix | letters | Landkreis Karlsruhe | Baden-Württemberg | ja | Abgeleitet von Bruchsal. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 03.02.2025. |
| BRA | prefix | letters | Landkreis Wesermarsch | Niedersachsen | ja | Abgeleitet von Brake. |
| BRB | prefix | letters | Stadt Brandenburg an der Havel | Brandenburg | ja | Für den früheren Landkreis auslaufend (Abwicklung: Zulassungsbehörde Potsdam-Mittelmark). |
| BRG | prefix | letters | Landkreis Jerichower Land | Sachsen-Anhalt | ja | Abgeleitet von Burg. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 27.11.2012. |
| BRI | prefix | letters | Kreis Brilon | Nordrhein-Westfalen | nein | Auslaufend (seit 01.01.1975 nicht mehr ausgegeben); Abwicklung: Zulassungsbehörde Hochsauerlandkreis. |
| BRK | prefix | letters | Landkreis Bad Kissingen | Bayern | ja | Abgeleitet von Bad Brückenau. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 10.07.2013. |
| BRL | prefix | letters | Landkreis Goslar | Niedersachsen | ja | Abgeleitet von Braunlage. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 15.11.2012. |
| BRV | prefix | letters | Landkreis Rotenburg (Wümme) | Niedersachsen | ja | Abgeleitet von Bremervörde. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 15.11.2012. |
| BS | prefix | letters | Stadt Braunschweig | Niedersachsen | ja | Aktuell vergeben. |
| BSB | prefix | letters | Landkreis Osnabrück | Niedersachsen | ja | Abgeleitet von Bersenbrück. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 11.06.2018. |
| BSK | prefix | letters | Landkreis Oder-Spree | Brandenburg | ja | Abgeleitet von Beeskow. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 01.09.2017. |
| BT | prefix | letters | Stadt Bayreuth / Landkreis Bayreuth | Bayern | ja | Von Stadt und Landkreis genutzt. |
| BTF | prefix | letters | Landkreis Anhalt-Bitterfeld | Sachsen-Anhalt | ja | Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 27.11.2012. |
| BU | prefix | letters | Landkreis Burgdorf | Niedersachsen | nein | Auslaufend (seit 01.03.1974 nicht mehr ausgegeben); Abwicklung: Zulassungsbehörde Region Hannover. Wiedereinführung in der Region Hannover angekündigt (voraussichtlich 2027), noch nicht ausgegeben. |
| BÜD | prefix | letters | Wetteraukreis | Hessen | ja | Abgeleitet von Büdingen. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 02.01.2013. |
| BUL | prefix | letters | Landkreis Amberg-Sulzbach / Landkreis Schwandorf | Bayern | ja | Abgeleitet von Burglengenfeld. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 10.07.2013. Von mehreren Zulassungsbezirken genutzt. |
| BÜR | prefix | letters | Kreis Paderborn | Nordrhein-Westfalen | ja | Abgeleitet von Büren. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 24.11.2014. |
| BÜS | prefix | letters | Gemeinde Büsingen am Hochrhein | Baden-Württemberg | ja | Nur Gemeinde Büsingen am Hochrhein (deutsche Exklave in der Schweiz). |
| BÜZ | prefix | letters | Landkreis Rostock | Mecklenburg-Vorpommern | ja | Abgeleitet von Bützow. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 18.03.2013. |
| BZ | prefix | letters | Landkreis Bautzen | Sachsen | ja | Aktuell vergeben. |
| BZA | prefix | letters | Landkreis Bergzabern | Rheinland-Pfalz | nein | Auslaufend (seit 07.06.1969 nicht mehr ausgegeben); Abwicklung: Zulassungsbehörde Südliche Weinstraße. |
| C | prefix | letters | Stadt Chemnitz | Sachsen | ja | Für den früheren Landkreis auslaufend (Abwicklung: Zulassungsbehörde Zwickau). |
| CA | prefix | letters | Landkreis Oberspreewald-Lausitz | Brandenburg | ja | Abgeleitet von Calau. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 15.03.2013. |
| CAS | prefix | letters | Kreis Recklinghausen | Nordrhein-Westfalen | ja | Abgeleitet von Castrop. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 13.11.2012. |
| CB | prefix | letters | Stadt Cottbus | Brandenburg | ja | Für den früheren Landkreis auslaufend (Abwicklung: Zulassungsbehörde Spree-Neiße). |
| CE | prefix | letters | Landkreis Celle | Niedersachsen | ja | Aktuell vergeben. |
| CHA | prefix | letters | Landkreis Cham | Bayern | ja | Aktuell vergeben. |
| CLP | prefix | letters | Landkreis Cloppenburg | Niedersachsen | ja | Aktuell vergeben. |
| CLZ | prefix | letters | Landkreis Goslar | Niedersachsen | ja | Abgeleitet von Clausthal-Zellerfeld. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 15.11.2012. |
| CO | prefix | letters | Stadt Coburg / Landkreis Coburg | Bayern | ja | Von Stadt und Landkreis genutzt. Ausgabe durch den Zweckverband Zulassungsstelle Coburg. |
| COC | prefix | letters | Landkreis Cochem-Zell | Rheinland-Pfalz | ja | Aktuell vergeben. |
| COE | prefix | letters | Kreis Coesfeld | Nordrhein-Westfalen | ja | Aktuell vergeben. |
| CR | prefix | letters | Landkreis Schwäbisch Hall | Baden-Württemberg | ja | Abgeleitet von Crailsheim. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 28.03.2014. |
| CUX | prefix | letters | Landkreis Cuxhaven | Niedersachsen | ja | Aktuell vergeben. |
| CW | prefix | letters | Landkreis Calw | Baden-Württemberg | ja | Aktuell vergeben. |
| D | prefix | letters | Stadt Düsseldorf | Nordrhein-Westfalen | ja | Aktuell vergeben. |
| DA | prefix | letters | Stadt Darmstadt / Landkreis Darmstadt-Dieburg | Hessen | ja | Von Stadt und Landkreis genutzt. |
| DAH | prefix | letters | Landkreis Dachau | Bayern | ja | Aktuell vergeben. |
| DAN | prefix | letters | Landkreis Lüchow-Dannenberg | Niedersachsen | ja | Aktuell vergeben. |
| DAU | prefix | letters | Landkreis Vulkaneifel | Rheinland-Pfalz | ja | Abgeleitet von Daun. |
| DBR | prefix | letters | Landkreis Rostock | Mecklenburg-Vorpommern | ja | Abgeleitet von Doberan. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 18.03.2013. |
| DD | prefix | letters | Stadt Dresden | Sachsen | ja | Wird auch von der Polizei Sachsen genutzt. |
| DE | prefix | letters | Stadt Dessau-Roßlau | Sachsen-Anhalt | ja | Aktuell vergeben. |
| DEG | prefix | letters | Landkreis Deggendorf | Bayern | ja | Aktuell vergeben. |
| DEL | prefix | letters | Stadt Delmenhorst | Niedersachsen | ja | Aktuell vergeben. |
| DGF | prefix | letters | Landkreis Dingolfing-Landau | Bayern | ja | Aktuell vergeben. |
| DH | prefix | letters | Landkreis Diepholz | Niedersachsen | ja | Aktuell vergeben. |
| DI | prefix | letters | Landkreis Darmstadt-Dieburg | Hessen | ja | Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 02.01.2013. |
| DIL | prefix | letters | Lahn-Dill-Kreis | Hessen | ja | Abgeleitet von Dillenburg. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 02.05.2014. |
| DIN | prefix | letters | Kreis Wesel | Nordrhein-Westfalen | ja | Abgeleitet von Dinslaken. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 03.12.2012. |
| DIZ | prefix | letters | Rhein-Lahn-Kreis | Rheinland-Pfalz | ja | Abgeleitet von Diez. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 08.07.2013. |
| DKB | prefix | letters | Landkreis Ansbach | Bayern | ja | Abgeleitet von Dinkelsbühl. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 10.07.2013. |
| DL | prefix | letters | Landkreis Mittelsachsen | Sachsen | ja | Abgeleitet von Döbeln. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 09.11.2012. |
| DLG | prefix | letters | Landkreis Dillingen an der Donau | Bayern | ja | Aktuell vergeben. |
| DM | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | ja | Abgeleitet von Demmin. Im Rahmen der Kennzeichenliberalisierung wählbar seit 22.07.2013. |
| DN | prefix | letters | Kreis Düren | Nordrhein-Westfalen | ja | Aktuell vergeben. |
| DO | prefix | letters | Stadt Dortmund | Nordrhein-Westfalen | ja | Aktuell vergeben. |
| DON | prefix | letters | Landkreis Donau-Ries | Bayern | ja | Abgeleitet von Donauwörth. |
| DS | prefix | letters | Schwarzwald-Baar-Kreis | Baden-Württemberg | ja | Abgeleitet von Donaueschingen. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 16.09.2024. |
| DT | prefix | letters | Kreis Lippe | Nordrhein-Westfalen | ja | Abgeleitet von Detmold. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 25.04.2026. |
| DU | prefix | letters | Stadt Duisburg | Nordrhein-Westfalen | ja | Aktuell vergeben. |
| DUD | prefix | letters | Landkreis Göttingen ohne die Stadt Göttingen | Niedersachsen | ja | Abgeleitet von Duderstadt. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 15.11.2012. |
| DÜW | prefix | letters | Landkreis Bad Dürkheim | Rheinland-Pfalz | ja | Aktuell vergeben. |
| DW | prefix | letters | Landkreis Sächsische Schweiz-Osterzgebirge | Sachsen | ja | Abgeleitet von Dippoldiswalde. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 12.11.2012. |
| DZ | prefix | letters | Landkreis Nordsachsen | Sachsen | ja | Abgeleitet von Delitzsch. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 09.11.2012. |
| E | prefix | letters | Stadt Essen | Nordrhein-Westfalen | ja | Aktuell vergeben. |
| EA | prefix | letters | Wartburgkreis | Thüringen | ja | Abgeleitet von Eisenach. Im Rahmen der Kennzeichenliberalisierung wählbar seit 01.07.2021. |
| EB | prefix | letters | Landkreis Nordsachsen | Sachsen | ja | Abgeleitet von Eilenburg. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 09.11.2012. |
| EBE | prefix | letters | Landkreis Ebersberg | Bayern | ja | Aktuell vergeben. |
| EBN | prefix | letters | Landkreis Haßberge | Bayern | ja | Abgeleitet von Ebern. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 01.04.2014. |
| EBS | prefix | letters | Landkreis Bayreuth / Landkreis Forchheim / Landkreis Kulmbach | Bayern | ja | Abgeleitet von Ebermannstadt. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 10.07.2013. Von mehreren Zulassungsbezirken genutzt. |
| ECK | prefix | letters | Kreis Rendsburg-Eckernförde | Schleswig-Holstein | ja | Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 15.11.2012. |
| ED | prefix | letters | Landkreis Erding | Bayern | ja | Aktuell vergeben. |
| EE | prefix | letters | Landkreis Elbe-Elster | Brandenburg | ja | Aktuell vergeben. |
| EF | prefix | letters | Stadt Erfurt | Thüringen | ja | Für den früheren Landkreis auslaufend (Abwicklung: Zulassungsbehörde Sömmerda). |
| EG | prefix | letters | Landkreis Rottal-Inn | Bayern | ja | Abgeleitet von Eggenfelden. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 10.07.2013. |
| EH | prefix | letters | Landkreis Oder-Spree | Brandenburg | ja | Abgeleitet von Eisenhüttenstadt. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 01.09.2017. |
| EHI | prefix | letters | Landkreis Ehingen | Baden-Württemberg | nein | Auslaufend (seit 01.01.1973 nicht mehr ausgegeben); Abwicklung: Zulassungsbehörde Alb-Donau-Kreis. |
| EI | prefix | letters | Landkreis Eichstätt | Bayern | ja | Aktuell vergeben. |
| EIC | prefix | letters | Landkreis Eichsfeld | Thüringen | ja | Aktuell vergeben. |
| EIH | prefix | letters | Stadt Eichstätt / Landkreis Eichstätt | Bayern | nein | Auslaufend (seit 12.02.1979 nicht mehr ausgegeben); Abwicklung: Zulassungsbehörde Eichstätt. |
| EIL | prefix | letters | Landkreis Mansfeld-Südharz | Sachsen-Anhalt | ja | Abgeleitet von Eisleben. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 27.11.2012. |
| EIN | prefix | letters | Landkreis Northeim | Niedersachsen | ja | Abgeleitet von Einbeck. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 15.11.2012. |
| EIS | prefix | letters | Saale-Holzland-Kreis | Thüringen | ja | Abgeleitet von Eisenberg. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 29.11.2012. |
| EL | prefix | letters | Landkreis Emsland | Niedersachsen | ja | Aktuell vergeben. |
| EM | prefix | letters | Landkreis Emmendingen | Baden-Württemberg | ja | Aktuell vergeben. |
| EMD | prefix | letters | Stadt Emden | Niedersachsen | ja | Aktuell vergeben. |
| EMS | prefix | letters | Rhein-Lahn-Kreis | Rheinland-Pfalz | ja | Abgeleitet von Bad Ems. |
| EN | prefix | letters | Ennepe-Ruhr-Kreis | Nordrhein-Westfalen | ja | Aktuell vergeben. |
| ER | prefix | letters | Stadt Erlangen | Bayern | ja | Für den früheren Landkreis auslaufend (Abwicklung: Zulassungsbehörde Erlangen-Höchstadt). |
| ERB | prefix | letters | Odenwaldkreis | Hessen | ja | Abgeleitet von Erbach. |
| ERH | prefix | letters | Landkreis Erlangen-Höchstadt | Bayern | ja | Aktuell vergeben. |
| ERK | prefix | letters | Kreis Heinsberg | Nordrhein-Westfalen | ja | Abgeleitet von Erkelenz. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 02.09.2013. |
| ERZ | prefix | letters | Erzgebirgskreis | Sachsen | ja | Abgeleitet von Erzgebirge. |
| ES | prefix | letters | Landkreis Esslingen | Baden-Württemberg | ja | Aktuell vergeben. |
| ESA | prefix | letters | Landkreis Eisenach | Thüringen | nein | Auslaufend (seit 01.02.1995 nicht mehr ausgegeben); Abwicklung: Zulassungsbehörde Wartburgkreis. |
| ESB | prefix | letters | Landkreis Amberg-Sulzbach / Landkreis Bayreuth / Landkreis Neustadt an der Waldnaab / Landkreis Nürnberger Land | Bayern | ja | Abgeleitet von Eschenbach. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 10.07.2013. Von mehreren Zulassungsbezirken genutzt. |
| ESW | prefix | letters | Werra-Meißner-Kreis | Hessen | ja | Abgeleitet von Eschwege. |
| EU | prefix | letters | Kreis Euskirchen | Nordrhein-Westfalen | ja | Aktuell vergeben. |
| EUT | prefix | letters | Kreis Eutin | Schleswig-Holstein | nein | Auslaufend (seit 26.04.1970 nicht mehr ausgegeben); Abwicklung: Zulassungsbehörde Ostholstein. |
| EW | prefix | letters | Landkreis Barnim | Brandenburg | ja | Abgeleitet von Eberswalde. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 19.03.2013. |
| F | prefix | letters | Stadt Frankfurt am Main | Hessen | ja | Aktuell vergeben. |
| FAL | prefix | letters | Landkreis Fallingbostel / Landkreis Soltau-Fallingbostel | Niedersachsen | nein | Auslaufend (seit 15.01.1981 nicht mehr ausgegeben); Abwicklung: Zulassungsbehörde Heidekreis. |
| FB | prefix | letters | Wetteraukreis | Hessen | ja | Abgeleitet von Friedberg. |
| FD | prefix | letters | Landkreis Fulda | Hessen | ja | Aktuell vergeben. |
| FDB | prefix | letters | Landkreis Aichach-Friedberg | Bayern | ja | Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 11.07.2013. |
| FDS | prefix | letters | Landkreis Freudenstadt | Baden-Württemberg | ja | Aktuell vergeben. |
| FEU | prefix | letters | Landkreis Ansbach | Bayern | ja | Abgeleitet von Feuchtwangen. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 10.07.2013. |
| FF | prefix | letters | Stadt Frankfurt (Oder) | Brandenburg | ja | Aktuell vergeben. |
| FFB | prefix | letters | Landkreis Fürstenfeldbruck | Bayern | ja | Aktuell vergeben. |
| FG | prefix | letters | Landkreis Mittelsachsen | Sachsen | ja | Abgeleitet von Freiberg. |
| FH | prefix | letters | Main-Taunus-Kreis | Hessen | nein | Auslaufend (seit 15.01.1980 nicht mehr ausgegeben); Abwicklung: Zulassungsbehörde Main-Taunus-Kreis. |
| FI | prefix | letters | Landkreis Elbe-Elster | Brandenburg | ja | Abgeleitet von Finsterwalde. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 02.04.2013. |
| FKB | prefix | letters | Landkreis Waldeck-Frankenberg | Hessen | ja | Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 04.11.2013. |
| FL | prefix | letters | Stadt Flensburg | Schleswig-Holstein | ja | Aktuell vergeben. |
| FLÖ | prefix | letters | Landkreis Mittelsachsen | Sachsen | ja | Abgeleitet von Flöha. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 09.11.2012. |
| FN | prefix | letters | Bodenseekreis | Baden-Württemberg | ja | Abgeleitet von Friedrichshafen. |
| FO | prefix | letters | Landkreis Forchheim | Bayern | ja | Aktuell vergeben. |
| FOR | prefix | letters | Landkreis Spree-Neiße | Brandenburg | ja | Abgeleitet von Forst. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 19.03.2013. |
| FR | prefix | letters | Stadt Freiburg im Breisgau / Landkreis Breisgau-Hochschwarzwald | Baden-Württemberg | ja | Von Stadt und Landkreis genutzt. |
| FRG | prefix | letters | Landkreis Freyung-Grafenau | Bayern | ja | Aktuell vergeben. |
| FRI | prefix | letters | Landkreis Friesland | Niedersachsen | ja | Aktuell vergeben. |
| FRW | prefix | letters | Landkreis Märkisch-Oderland | Brandenburg | ja | Abgeleitet von Bad Freienwalde. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 18.03.2013. |
| FS | prefix | letters | Landkreis Freising | Bayern | ja | Aktuell vergeben. |
| FT | prefix | letters | Stadt Frankenthal (Pfalz) | Rheinland-Pfalz | ja | Für den früheren Landkreis auslaufend (Abwicklung: Zulassungsbehörde Bad Dürkheim und Rhein-Pfalz-Kreis). |
| FTL | prefix | letters | Landkreis Sächsische Schweiz-Osterzgebirge | Sachsen | ja | Abgeleitet von Freital. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 12.11.2012. |
| FÜ | prefix | letters | Stadt Fürth / Landkreis Fürth | Bayern | ja | Von Stadt und Landkreis genutzt. |
| FÜS | prefix | letters | Landkreis Ostallgäu | Bayern | ja | Abgeleitet von Füssen. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 10.07.2013. |
| FW | prefix | letters | Landkreis Oder-Spree | Brandenburg | ja | Abgeleitet von Fürstenwalde. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 01.09.2017. |
| FZ | prefix | letters | Schwalm-Eder-Kreis | Hessen | ja | Abgeleitet von Fritzlar. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 16.03.2015. |
| G | prefix | letters | Stadt Gera | Thüringen | ja | Für den früheren Landkreis auslaufend (Abwicklung: Zulassungsbehörde Greiz). |
| GA | prefix | letters | Altmarkkreis Salzwedel | Sachsen-Anhalt | ja | Abgeleitet von Gardelegen. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 27.11.2012. |
| GAN | prefix | letters | Landkreis Northeim | Niedersachsen | ja | Abgeleitet von Gandersheim. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 15.11.2012. |
| GAP | prefix | letters | Landkreis Garmisch-Partenkirchen | Bayern | ja | Aktuell vergeben. |
| GC | prefix | letters | Landkreis Zwickau | Sachsen | ja | Abgeleitet von Glauchau. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 09.11.2012. |
| GD | prefix | letters | Ostalbkreis | Baden-Württemberg | ja | Abgeleitet von Gmünd. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 25.02.2013. |
| GDB | prefix | letters | Landkreis Nordwestmecklenburg ohne die Stadt Wismar | Mecklenburg-Vorpommern | ja | Abgeleitet von Gadebusch. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 02.04.2013. |
| GE | prefix | letters | Stadt Gelsenkirchen | Nordrhein-Westfalen | ja | Aktuell vergeben. |
| GEL | prefix | letters | Kreis Kleve | Nordrhein-Westfalen | ja | Abgeleitet von Geldern. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 10.06.2014. |
| GEM | prefix | letters | Landkreis Gemünden am Main | Bayern | nein | Auslaufend (seit 04.08.1974 nicht mehr ausgegeben); Abwicklung: Zulassungsbehörde Main-Spessart. |
| GEO | prefix | letters | Landkreis Haßberge / Landkreis Schweinfurt | Bayern | ja | Abgeleitet von Gerolzhofen. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 10.07.2013. Von mehreren Zulassungsbezirken genutzt. |
| GER | prefix | letters | Landkreis Germersheim | Rheinland-Pfalz | ja | Aktuell vergeben. |
| GF | prefix | letters | Landkreis Gifhorn | Niedersachsen | ja | Aktuell vergeben. |
| GG | prefix | letters | Kreis Groß-Gerau | Hessen | ja | Aktuell vergeben. |
| GHA | prefix | letters | Landkreis Leipzig | Sachsen | ja | Abgeleitet von Geithain. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 09.11.2012. |
| GHC | prefix | letters | Landkreis Wittenberg | Sachsen-Anhalt | ja | Abgeleitet von Gräfenhainichen. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 27.11.2012. |
| GI | prefix | letters | Landkreis Gießen | Hessen | ja | Aktuell vergeben. |
| GK | prefix | letters | Kreis Heinsberg | Nordrhein-Westfalen | ja | Abgeleitet von Geilenkirchen. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 02.09.2013. |
| GL | prefix | letters | Rheinisch-Bergischer Kreis | Nordrhein-Westfalen | ja | Abgeleitet von Gladbach. |
| GLA | prefix | letters | Kreis Recklinghausen | Nordrhein-Westfalen | ja | Abgeleitet von Gladbeck. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 13.11.2012. |
| GM | prefix | letters | Oberbergischer Kreis | Nordrhein-Westfalen | ja | Abgeleitet von Gummersbach. |
| GMN | prefix | letters | Landkreis Vorpommern-Rügen ohne die Stadt Stralsund | Mecklenburg-Vorpommern | ja | Abgeleitet von Grimmen. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 15.03.2013. |
| GN | prefix | letters | Main-Kinzig-Kreis | Hessen | ja | Abgeleitet von Gelnhausen. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 02.01.2013. |
| GNT | prefix | letters | Landkreis Jerichower Land | Sachsen-Anhalt | ja | Abgeleitet von Genthin. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 27.11.2012. |
| GÖ | prefix | letters | Landkreis Göttingen | Niedersachsen | ja | Gilt für Stadt und Landkreis Göttingen. |
| GOA | prefix | letters | Rhein-Hunsrück-Kreis | Rheinland-Pfalz | ja | Abgeleitet von Sankt Goar. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 15.11.2012. |
| GOH | prefix | letters | Rhein-Lahn-Kreis | Rheinland-Pfalz | ja | Abgeleitet von Sankt Goarshausen. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 08.07.2013. |
| GP | prefix | letters | Landkreis Göppingen | Baden-Württemberg | ja | Aktuell vergeben. |
| GR | prefix | letters | Landkreis Görlitz | Sachsen | ja | Aktuell vergeben. |
| GRA | prefix | letters | Landkreis Freyung-Grafenau | Bayern | ja | Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 10.07.2013. |
| GRH | prefix | letters | Landkreis Meißen | Sachsen | ja | Abgeleitet von Großenhain. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 09.11.2012. |
| GRI | prefix | letters | Landkreis Rottal-Inn | Bayern | ja | Abgeleitet von Griesbach. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 10.07.2013. |
| GRM | prefix | letters | Landkreis Leipzig | Sachsen | ja | Abgeleitet von Grimma. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 09.11.2012. |
| GRS | prefix | letters | Landkreis Gransee | Brandenburg | nein | Auslaufend (seit 01.01.1994 nicht mehr ausgegeben); Abwicklung: Zulassungsbehörde Oberhavel. |
| GRZ | prefix | letters | Landkreis Greiz | Thüringen | ja | Aktuell vergeben. |
| GS | prefix | letters | Landkreis Goslar | Niedersachsen | ja | Aktuell vergeben. |
| GT | prefix | letters | Kreis Gütersloh | Nordrhein-Westfalen | ja | Aktuell vergeben. |
| GTH | prefix | letters | Landkreis Gotha | Thüringen | ja | Aktuell vergeben. |
| GÜ | prefix | letters | Landkreis Rostock | Mecklenburg-Vorpommern | ja | Abgeleitet von Güstrow. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 18.03.2013. |
| GUB | prefix | letters | Landkreis Spree-Neiße | Brandenburg | ja | Abgeleitet von Guben. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 19.03.2013. |
| GUN | prefix | letters | Landkreis Weißenburg-Gunzenhausen | Bayern | ja | Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 10.07.2013. |
| GV | prefix | letters | Rhein-Kreis Neuss | Nordrhein-Westfalen | ja | Abgeleitet von Grevenbroich. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 19.08.2015. |
| GVM | prefix | letters | Landkreis Nordwestmecklenburg ohne die Stadt Wismar | Mecklenburg-Vorpommern | ja | Abgeleitet von Grevesmühlen. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 02.04.2013. |
| GW | prefix | letters | Landkreis Vorpommern-Greifswald ohne die Stadt Greifswald | Mecklenburg-Vorpommern | ja | Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 14.03.2013. |
| GZ | prefix | letters | Landkreis Günzburg | Bayern | ja | Aktuell vergeben. |
| H | prefix | letters | Region Hannover | Niedersachsen | ja | Aktuell vergeben. |
| HA | prefix | letters | Stadt Hagen | Nordrhein-Westfalen | ja | Aktuell vergeben. |
| HAB | prefix | letters | Landkreis Bad Kissingen | Bayern | ja | Abgeleitet von Hammelburg. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 10.07.2013. |
| HAL | prefix | letters | Stadt Halle (Saale) | Sachsen-Anhalt | ja | Aktuell vergeben. |
| HAM | prefix | letters | Stadt Hamm | Nordrhein-Westfalen | ja | Aktuell vergeben. |
| HAS | prefix | letters | Landkreis Haßberge | Bayern | ja | Abgeleitet von Haßfurt. |
| HB | prefix | letters | Stadt Bremen / Stadt Bremerhaven | Bremen | ja | Abgeleitet von Hansestadt Bremen. Von mehreren Zulassungsbezirken genutzt. Bremerhaven nutzt einen eigenen Nummernbereich. |
| HBN | prefix | letters | Landkreis Hildburghausen | Thüringen | ja | Aktuell vergeben. |
| HBS | prefix | letters | Landkreis Harz | Sachsen-Anhalt | ja | Abgeleitet von Halberstadt. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 27.11.2012. |
| HC | prefix | letters | Landkreis Mittelsachsen | Sachsen | ja | Abgeleitet von Hainichen. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 09.11.2012. |
| HCH | prefix | letters | Landkreis Freudenstadt / Zollernalbkreis | Baden-Württemberg | ja | Abgeleitet von Hechingen. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 25.02.2013. Von mehreren Zulassungsbezirken genutzt. |
| HD | prefix | letters | Stadt Heidelberg / Rhein-Neckar-Kreis | Baden-Württemberg | ja | Von Stadt und Landkreis genutzt. |
| HDH | prefix | letters | Landkreis Heidenheim | Baden-Württemberg | ja | Aktuell vergeben. |
| HDL | prefix | letters | Landkreis Börde | Sachsen-Anhalt | ja | Abgeleitet von Haldensleben. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 27.11.2012. |
| HE | prefix | letters | Landkreis Helmstedt | Niedersachsen | ja | Aktuell vergeben. |
| HEB | prefix | letters | Landkreis Nürnberger Land | Bayern | ja | Abgeleitet von Hersbruck. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 15.07.2013. |
| HEF | prefix | letters | Landkreis Hersfeld-Rotenburg | Hessen | ja | Aktuell vergeben. |
| HEI | prefix | letters | Kreis Dithmarschen | Schleswig-Holstein | ja | Abgeleitet von Heide. |
| HER | prefix | letters | Stadt Herne | Nordrhein-Westfalen | ja | Aktuell vergeben. |
| HET | prefix | letters | Landkreis Mansfeld-Südharz | Sachsen-Anhalt | ja | Abgeleitet von Hettstedt. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 27.11.2012. |
| HF | prefix | letters | Kreis Herford | Nordrhein-Westfalen | ja | Aktuell vergeben. |
| HG | prefix | letters | Hochtaunuskreis | Hessen | ja | Abgeleitet von Bad Homburg. |
| HGN | prefix | letters | Landkreis Ludwigslust-Parchim | Mecklenburg-Vorpommern | ja | Abgeleitet von Hagenow. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 01.08.2013. |
| HGW | prefix | letters | Stadt Greifswald | Mecklenburg-Vorpommern | ja | Abgeleitet von Hansestadt Greifswald. |
| HH | prefix | letters | Freie und Hansestadt Hamburg | Hamburg | ja | Aktuell vergeben. |
| HHM | prefix | letters | Burgenlandkreis | Sachsen-Anhalt | ja | Abgeleitet von Hohenmölsen. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 27.11.2012. |
| HI | prefix | letters | Landkreis Hildesheim | Niedersachsen | ja | Aktuell vergeben. |
| HIG | prefix | letters | Landkreis Eichsfeld | Thüringen | ja | Abgeleitet von Heiligenstadt. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 29.11.2012. |
| HIP | prefix | letters | Landkreis Roth | Bayern | ja | Abgeleitet von Hilpoltstein. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 11.07.2013. |
| HK | prefix | letters | Landkreis Heidekreis | Niedersachsen | ja | Aktuell vergeben. |
| HL | prefix | letters | Stadt Lübeck | Schleswig-Holstein | ja | Abgeleitet von Hansestadt Lübeck. |
| HM | prefix | letters | Landkreis Hameln-Pyrmont | Niedersachsen | ja | Aktuell vergeben. |
| HMÜ | prefix | letters | Landkreis Göttingen ohne die Stadt Göttingen | Niedersachsen | ja | Abgeleitet von Hann. Münden. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 15.11.2012. |
| HN | prefix | letters | Stadt Heilbronn / Landkreis Heilbronn | Baden-Württemberg | ja | Von Stadt und Landkreis genutzt. |
| HO | prefix | letters | Stadt Hof / Landkreis Hof | Bayern | ja | Von Stadt und Landkreis genutzt. |
| HOG | prefix | letters | Landkreis Kassel | Hessen | ja | Abgeleitet von Hofgeismar. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 02.01.2013. |
| HOH | prefix | letters | Landkreis Haßberge | Bayern | ja | Abgeleitet von Hofheim. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 01.04.2014. |
| HOL | prefix | letters | Landkreis Holzminden | Niedersachsen | ja | Aktuell vergeben. |
| HOM | prefix | letters | Saarpfalz-Kreis ohne die Stadt St. Ingbert | Saarland | ja | Abgeleitet von Homburg. |
| HOR | prefix | letters | Landkreis Freudenstadt | Baden-Württemberg | ja | Abgeleitet von Horb. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 02.12.2013. |
| HÖS | prefix | letters | Landkreis Erlangen-Höchstadt | Bayern | ja | Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 02.02.2015. |
| HOT | prefix | letters | Landkreis Zwickau | Sachsen | ja | Abgeleitet von Hohenstein. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 09.11.2012. |
| HP | prefix | letters | Landkreis Bergstraße | Hessen | ja | Abgeleitet von Heppenheim. |
| HR | prefix | letters | Schwalm-Eder-Kreis | Hessen | ja | Abgeleitet von Homberg. |
| HRO | prefix | letters | Stadt Rostock | Mecklenburg-Vorpommern | ja | Abgeleitet von Hansestadt Rostock. |
| HS | prefix | letters | Kreis Heinsberg | Nordrhein-Westfalen | ja | Aktuell vergeben. |
| HSK | prefix | letters | Hochsauerlandkreis | Nordrhein-Westfalen | ja | Aktuell vergeben. |
| HST | prefix | letters | Stadt Stralsund | Mecklenburg-Vorpommern | ja | Abgeleitet von Hansestadt Stralsund. Für den früheren Landkreis auslaufend (Abwicklung: Zulassungsbehörde Vorpommern-Rügen). |
| HU | prefix | letters | Stadt Hanau / Main-Kinzig-Kreis | Hessen | ja | Von Stadt und Landkreis genutzt. Hanau ist seit 01.01.2026 kreisfrei. |
| HÜN | prefix | letters | Landkreis Hünfeld | Hessen | nein | Auslaufend (seit 01.08.1972 nicht mehr ausgegeben); Abwicklung: Zulassungsbehörde Fulda. |
| HUS | prefix | letters | Kreis Husum | Schleswig-Holstein | nein | Auslaufend (seit 26.04.1970 nicht mehr ausgegeben); Abwicklung: Zulassungsbehörde Nordfriesland. |
| HV | prefix | letters | Landkreis Stendal | Sachsen-Anhalt | ja | Abgeleitet von Havelberg. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 27.11.2012. |
| HVL | prefix | letters | Landkreis Havelland | Brandenburg | ja | Aktuell vergeben. |
| HW | prefix | letters | Kreis Halle (Westfalen) | Nordrhein-Westfalen | nein | Auslaufend (seit 01.01.1973 nicht mehr ausgegeben); Abwicklung: Zulassungsbehörde Gütersloh. |
| HWI | prefix | letters | Stadt Wismar | Mecklenburg-Vorpommern | ja | Abgeleitet von Hansestadt Wismar. |
| HX | prefix | letters | Kreis Höxter | Nordrhein-Westfalen | ja | Aktuell vergeben. |
| HY | prefix | letters | Landkreis Bautzen | Sachsen | ja | Abgeleitet von Hoyerswerda. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 09.11.2012. |
| HZ | prefix | letters | Landkreis Harz | Sachsen-Anhalt | ja | Daneben auslaufend für den früheren Landkreis Herzberg (Abwicklung: Elbe-Elster). |
| IGB | prefix | letters | Stadt St. Ingbert | Saarland | ja | Aktuell vergeben. |
| IK | prefix | letters | Ilm-Kreis | Thüringen | ja | Aktuell vergeben. |
| IL | prefix | letters | Ilm-Kreis | Thüringen | ja | Abgeleitet von Ilmenau. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 29.11.2012. |
| ILL | prefix | letters | Landkreis Neu-Ulm | Bayern | ja | Abgeleitet von Illertissen. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 10.07.2013. |
| IN | prefix | letters | Stadt Ingolstadt | Bayern | ja | Für den früheren Landkreis auslaufend (Abwicklung: Zulassungsbehörde Eichstätt). |
| IS | prefix | letters | Stadt Iserlohn / Kreis Iserlohn | Nordrhein-Westfalen | nein | Auslaufend (seit 01.01.1975 nicht mehr ausgegeben); Abwicklung: Zulassungsbehörde Märkischer Kreis. |
| IZ | prefix | letters | Kreis Steinburg | Schleswig-Holstein | ja | Abgeleitet von Itzehoe. |
| J | prefix | letters | Stadt Jena | Thüringen | ja | Für den früheren Landkreis auslaufend (Abwicklung: Zulassungsbehörde Saale-Holzland-Kreis). |
| JB | prefix | letters | Landkreis Teltow-Fläming | Brandenburg | ja | Abgeleitet von Jüterbog. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 03.03.2025. |
| JE | prefix | letters | Landkreis Wittenberg | Sachsen-Anhalt | ja | Abgeleitet von Jessen. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 27.11.2012. |
| JEV | prefix | letters | Landkreis Friesland (Jever) | Niedersachsen | nein | Auslaufend (seit 05.04.1978 nicht mehr ausgegeben); Abwicklung: Zulassungsbehörde Friesland. |
| JL | prefix | letters | Landkreis Jerichower Land | Sachsen-Anhalt | ja | Aktuell vergeben. |
| JÜL | prefix | letters | Kreis Düren | Nordrhein-Westfalen | ja | Abgeleitet von Jülich. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 17.11.2012. |
| K | prefix | letters | Stadt Köln | Nordrhein-Westfalen | ja | Aktuell vergeben. |
| KA | prefix | letters | Stadt Karlsruhe / Landkreis Karlsruhe | Baden-Württemberg | ja | Von Stadt und Landkreis genutzt. |
| KAR | prefix | letters | Landkreis Karlstadt / Landkreis Main-Spessart | Bayern | nein | Auslaufend (seit 12.02.1979 nicht mehr ausgegeben); Abwicklung: Zulassungsbehörde Main-Spessart. |
| KB | prefix | letters | Landkreis Waldeck-Frankenberg | Hessen | ja | Abgeleitet von Korbach. |
| KC | prefix | letters | Landkreis Kronach | Bayern | ja | Aktuell vergeben. |
| KE | prefix | letters | Stadt Kempten (Allgäu) | Bayern | ja | Für den früheren Landkreis auslaufend (Abwicklung: Zulassungsbehörde Oberallgäu). |
| KEH | prefix | letters | Landkreis Kelheim | Bayern | ja | Aktuell vergeben. |
| KEL | prefix | letters | Ortenaukreis | Baden-Württemberg | ja | Abgeleitet von Kehl. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 31.03.2014. |
| KEM | prefix | letters | Landkreis Bayreuth / Landkreis Tirschenreuth | Bayern | ja | Abgeleitet von Kemnath. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 10.07.2013. Von mehreren Zulassungsbezirken genutzt. |
| KF | prefix | letters | Stadt Kaufbeuren | Bayern | ja | Für den früheren Landkreis auslaufend (Abwicklung: Zulassungsbehörde Ostallgäu). |
| KG | prefix | letters | Landkreis Bad Kissingen | Bayern | ja | Aktuell vergeben. |
| KH | prefix | letters | Landkreis Bad Kreuznach | Rheinland-Pfalz | ja | Aktuell vergeben. |
| KI | prefix | letters | Stadt Kiel | Schleswig-Holstein | ja | Aktuell vergeben. |
| KIB | prefix | letters | Donnersbergkreis | Rheinland-Pfalz | ja | Abgeleitet von Kirchheimbolanden. |
| KK | prefix | letters | Kreis Viersen | Nordrhein-Westfalen | ja | Abgeleitet von Kempen, Krefeld. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 02.03.2015. |
| KL | prefix | letters | Stadt Kaiserslautern / Landkreis Kaiserslautern | Rheinland-Pfalz | ja | Von Stadt und Landkreis genutzt. |
| KLE | prefix | letters | Kreis Kleve | Nordrhein-Westfalen | ja | Aktuell vergeben. |
| KLZ | prefix | letters | Altmarkkreis Salzwedel | Sachsen-Anhalt | ja | Abgeleitet von Klötze. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 27.11.2012. |
| KM | prefix | letters | Landkreis Bautzen | Sachsen | ja | Abgeleitet von Kamenz. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 09.11.2012. |
| KN | prefix | letters | Landkreis Konstanz ohne die Gemeinde Büsingen am Hochrhein | Baden-Württemberg | ja | Aktuell vergeben. |
| KO | prefix | letters | Stadt Koblenz | Rheinland-Pfalz | ja | Für den früheren Landkreis auslaufend (Abwicklung: Zulassungsbehörde Mayen-Koblenz). |
| KÖN | prefix | letters | Landkreis Rhön-Grabfeld | Bayern | ja | Abgeleitet von Bad Königshofen. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 10.07.2013. |
| KÖT | prefix | letters | Landkreis Anhalt-Bitterfeld | Sachsen-Anhalt | ja | Abgeleitet von Köthen. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 27.11.2012. |
| KÖZ | prefix | letters | Landkreis Cham | Bayern | ja | Abgeleitet von Kötzting. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 10.07.2013. |
| KR | prefix | letters | Stadt Krefeld | Nordrhein-Westfalen | ja | Aktuell vergeben. |
| KRU | prefix | letters | Landkreis Günzburg | Bayern | ja | Abgeleitet von Krumbach. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 13.07.2013. |
| KS | prefix | letters | Stadt Kassel / Landkreis Kassel | Hessen | ja | Von Stadt und Landkreis genutzt. |
| KT | prefix | letters | Landkreis Kitzingen | Bayern | ja | Aktuell vergeben. |
| KU | prefix | letters | Landkreis Kulmbach | Bayern | ja | Aktuell vergeben. |
| KÜN | prefix | letters | Hohenlohekreis | Baden-Württemberg | ja | Abgeleitet von Künzelsau. |
| KUS | prefix | letters | Landkreis Kusel | Rheinland-Pfalz | ja | Aktuell vergeben. |
| KW | prefix | letters | Landkreis Dahme-Spreewald | Brandenburg | ja | Abgeleitet von Königs Wusterhausen. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 02.07.2015. |
| KY | prefix | letters | Landkreis Ostprignitz-Ruppin | Brandenburg | ja | Abgeleitet von Kyritz. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 18.03.2013. |
| KYF | prefix | letters | Kyffhäuserkreis | Thüringen | ja | Aktuell vergeben. |
| L | prefix | letters | Stadt Leipzig / Landkreis Leipzig | Sachsen | ja | Von Stadt und Landkreis genutzt. Daneben auslaufend als früheres Zeichen des Lahn-Dill-Kreises (Abwicklung: Gießen und Lahn-Dill-Kreis). |
| LA | prefix | letters | Stadt Landshut / Landkreis Landshut | Bayern | ja | Von Stadt und Landkreis genutzt. |
| LAN | prefix | letters | Landkreis Dingolfing-Landau | Bayern | ja | Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 01.03.2017. |
| LAT | prefix | letters | Landkreis Lauterbach | Hessen | nein | Auslaufend (seit 12.02.1979 nicht mehr ausgegeben); Abwicklung: Zulassungsbehörde Vogelsbergkreis. |
| LAU | prefix | letters | Landkreis Nürnberger Land | Bayern | ja | Abgeleitet von Lauf. |
| LB | prefix | letters | Landkreis Ludwigsburg | Baden-Württemberg | ja | Aktuell vergeben. |
| LBS | prefix | letters | Saale-Orla-Kreis | Thüringen | ja | Abgeleitet von Lobenstein. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 29.11.2012. |
| LBZ | prefix | letters | Landkreis Ludwigslust-Parchim | Mecklenburg-Vorpommern | ja | Abgeleitet von Lübz. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 01.08.2013. |
| LC | prefix | letters | Landkreis Dahme-Spreewald | Brandenburg | ja | Abgeleitet von Luckau. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 02.07.2015. |
| LD | prefix | letters | Stadt Landau in der Pfalz | Rheinland-Pfalz | ja | Für den früheren Landkreis auslaufend (Abwicklung: Zulassungsbehörde Südliche Weinstraße). |
| LDK | prefix | letters | Lahn-Dill-Kreis | Hessen | ja | Aktuell vergeben. |
| LDS | prefix | letters | Landkreis Dahme-Spreewald | Brandenburg | ja | Aktuell vergeben. |
| LE | prefix | letters | Kreis Lippe | Nordrhein-Westfalen | ja | Abgeleitet von Lemgo. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 25.04.2026. |
| LEO | prefix | letters | Landkreis Böblingen | Baden-Württemberg | ja | Abgeleitet von Leonberg. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 25.02.2013. |
| LER | prefix | letters | Landkreis Leer | Niedersachsen | ja | Aktuell vergeben. |
| LEV | prefix | letters | Stadt Leverkusen | Nordrhein-Westfalen | ja | Aktuell vergeben. |
| LF | prefix | letters | Landkreis Altötting / Landkreis Berchtesgadener Land / Landkreis Traunstein | Bayern | ja | Abgeleitet von Laufen. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 15.09.2016. Von mehreren Zulassungsbezirken genutzt. |
| LG | prefix | letters | Landkreis Lüneburg | Niedersachsen | ja | Aktuell vergeben. |
| LH | prefix | letters | Kreis Coesfeld / Kreis Unna | Nordrhein-Westfalen | ja | Abgeleitet von Lüdinghausen. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 16.05.2014. Von mehreren Zulassungsbezirken genutzt. |
| LI | prefix | letters | Landkreis Lindau (Bodensee) | Bayern | ja | Aktuell vergeben. |
| LIB | prefix | letters | Landkreis Elbe-Elster | Brandenburg | ja | Abgeleitet von Bad Liebenwerda. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 29.05.2013. |
| LIF | prefix | letters | Landkreis Lichtenfels | Bayern | ja | Aktuell vergeben. |
| LIN | prefix | letters | Landkreis Lingen | Niedersachsen | nein | Auslaufend (seit 05.04.1978 nicht mehr ausgegeben); Abwicklung: Zulassungsbehörde Emsland. |
| LIP | prefix | letters | Kreis Lippe | Nordrhein-Westfalen | ja | Aktuell vergeben. |
| LK | prefix | letters | Kreis Minden-Lübbecke | Nordrhein-Westfalen | ja | Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 10.05.2025. |
| LL | prefix | letters | Landkreis Landsberg am Lech | Bayern | ja | Aktuell vergeben. |
| LM | prefix | letters | Landkreis Limburg-Weilburg | Hessen | ja | Aktuell vergeben. |
| LN | prefix | letters | Landkreis Dahme-Spreewald | Brandenburg | ja | Abgeleitet von Lübben. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 02.07.2015. |
| LÖ | prefix | letters | Landkreis Lörrach | Baden-Württemberg | ja | Aktuell vergeben. |
| LÖB | prefix | letters | Landkreis Görlitz | Sachsen | ja | Abgeleitet von Löbau. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 09.11.2012. |
| LOH | prefix | letters | Landkreis Lohr am Main | Bayern | nein | Auslaufend (seit 04.08.1974 nicht mehr ausgegeben); Abwicklung: Zulassungsbehörde Main-Spessart. |
| LOS | prefix | letters | Landkreis Oder-Spree | Brandenburg | ja | Aktuell vergeben. |
| LP | prefix | letters | Kreis Soest | Nordrhein-Westfalen | ja | Abgeleitet von Lippstadt. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 03.12.2012. |
| LR | prefix | letters | Ortenaukreis | Baden-Württemberg | ja | Abgeleitet von Lahr. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 31.03.2014. |
| LRO | prefix | letters | Landkreis Rostock | Mecklenburg-Vorpommern | ja | Aktuell vergeben. |
| LS | prefix | letters | Märkischer Kreis | Nordrhein-Westfalen | nein | Auslaufend (seit 12.02.1979 nicht mehr ausgegeben); Abwicklung: Zulassungsbehörde Märkischer Kreis. |
| LSZ | prefix | letters | Unstrut-Hainich-Kreis | Thüringen | ja | Abgeleitet von Bad Langensalza. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 29.11.2012. |
| LU | prefix | letters | Stadt Ludwigshafen am Rhein | Rheinland-Pfalz | ja | Für den früheren Landkreis auslaufend (Abwicklung: Zulassungsbehörde Rhein-Pfalz-Kreis). |
| LÜD | prefix | letters | Stadt Lüdenscheid / Kreis Lüdenscheid | Nordrhein-Westfalen | nein | Auslaufend (seit 01.01.1975 nicht mehr ausgegeben); Abwicklung: Zulassungsbehörde Märkischer Kreis. |
| LUK | prefix | letters | Landkreis Teltow-Fläming | Brandenburg | ja | Abgeleitet von Luckenwalde. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 03.03.2025. |
| LÜN | prefix | letters | Kreis Unna | Nordrhein-Westfalen | ja | Abgeleitet von Lünen. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 24.11.2012. |
| LUP | prefix | letters | Landkreis Ludwigslust-Parchim | Mecklenburg-Vorpommern | ja | Aktuell vergeben. |
| LWL | prefix | letters | Landkreis Ludwigslust-Parchim | Mecklenburg-Vorpommern | ja | Im Rahmen der Kennzeichenliberalisierung wählbar seit 01.08.2013. |
| M | prefix | letters | Stadt München / Landkreis München | Bayern | ja | Von Stadt und Landkreis genutzt. |
| MA | prefix | letters | Stadt Mannheim | Baden-Württemberg | ja | Für den früheren Landkreis auslaufend (Abwicklung: Zulassungsbehörde Rhein-Neckar-Kreis). |
| MAB | prefix | letters | Erzgebirgskreis | Sachsen | ja | Abgeleitet von Marienberg. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 09.11.2012. |
| MAI | prefix | letters | Landkreis Kelheim / Landkreis Landshut | Bayern | ja | Abgeleitet von Mainburg. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 10.07.2013. Von mehreren Zulassungsbezirken genutzt. |
| MAK | prefix | letters | Landkreis Wunsiedel im Fichtelgebirge | Bayern | ja | Abgeleitet von Marktredwitz. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 10.07.2013. |
| MAL | prefix | letters | Landkreis Landshut / Landkreis Straubing-Bogen | Bayern | ja | Abgeleitet von Mallersdorf. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 25.07.2014. Von mehreren Zulassungsbezirken genutzt. |
| MAR | prefix | letters | Landkreis Marktheidenfeld | Bayern | nein | Auslaufend (seit 04.08.1974 nicht mehr ausgegeben); Abwicklung: Zulassungsbehörde Main-Spessart. |
| MB | prefix | letters | Landkreis Miesbach | Bayern | ja | Aktuell vergeben. |
| MC | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | ja | Abgeleitet von Malchin. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 18.03.2013. |
| MD | prefix | letters | Stadt Magdeburg | Sachsen-Anhalt | ja | Aktuell vergeben. |
| ME | prefix | letters | Kreis Mettmann | Nordrhein-Westfalen | ja | Aktuell vergeben. |
| MED | prefix | letters | Kreis Dithmarschen | Schleswig-Holstein | ja | Abgeleitet von Meldorf. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 20.04.2015. |
| MEG | prefix | letters | Schwalm-Eder-Kreis | Hessen | ja | Abgeleitet von Melsungen. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 16.03.2015. |
| MEI | prefix | letters | Landkreis Meißen | Sachsen | ja | Aktuell vergeben. |
| MEK | prefix | letters | Erzgebirgskreis | Sachsen | ja | Abgeleitet von Mittlerer Erzgebirgskreis. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 09.11.2012. |
| MEL | prefix | letters | Landkreis Osnabrück | Niedersachsen | ja | Abgeleitet von Melle. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 11.06.2018. |
| MEP | prefix | letters | Landkreis Meppen | Niedersachsen | nein | Auslaufend (seit 05.04.1978 nicht mehr ausgegeben); Abwicklung: Zulassungsbehörde Emsland. |
| MER | prefix | letters | Saalekreis | Sachsen-Anhalt | ja | Abgeleitet von Merseburg. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 27.11.2012. |
| MES | prefix | letters | Kreis Meschede / Hochsauerlandkreis | Nordrhein-Westfalen | nein | Auslaufend (seit 12.02.1979 nicht mehr ausgegeben); Abwicklung: Zulassungsbehörde Hochsauerlandkreis. |
| MET | prefix | letters | Landkreis Rhön-Grabfeld | Bayern | ja | Abgeleitet von Mellrichstadt. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 10.07.2013. |
| MG | prefix | letters | Stadt Mönchengladbach | Nordrhein-Westfalen | ja | Aktuell vergeben. |
| MGH | prefix | letters | Main-Tauber-Kreis | Baden-Württemberg | ja | Abgeleitet von Bad Mergentheim. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 07.01.2014. |
| MGN | prefix | letters | Landkreis Schmalkalden-Meiningen | Thüringen | ja | Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 29.11.2012. |
| MH | prefix | letters | Stadt Mülheim an der Ruhr | Nordrhein-Westfalen | ja | Aktuell vergeben. |
| MHL | prefix | letters | Unstrut-Hainich-Kreis | Thüringen | ja | Abgeleitet von Mühlhausen. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 29.11.2012. |
| MI | prefix | letters | Kreis Minden-Lübbecke | Nordrhein-Westfalen | ja | Aktuell vergeben. |
| MIL | prefix | letters | Landkreis Miltenberg | Bayern | ja | Aktuell vergeben. |
| MK | prefix | letters | Märkischer Kreis | Nordrhein-Westfalen | ja | Aktuell vergeben. |
| MKK | prefix | letters | Main-Kinzig-Kreis | Hessen | ja | Aktuell vergeben. |
| ML | prefix | letters | Landkreis Mansfeld-Südharz | Sachsen-Anhalt | ja | Abgeleitet von Mansfelder Land. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 27.11.2012. |
| MM | prefix | letters | Stadt Memmingen | Bayern | ja | Für den früheren Landkreis auslaufend (Abwicklung: Zulassungsbehörde Unterallgäu). |
| MN | prefix | letters | Landkreis Unterallgäu | Bayern | ja | Abgeleitet von Mindelheim. |
| MO | prefix | letters | Kreis Wesel | Nordrhein-Westfalen | ja | Abgeleitet von Moers. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 03.12.2012. |
| MOD | prefix | letters | Landkreis Ostallgäu | Bayern | ja | Abgeleitet von Marktoberdorf. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 10.07.2013. |
| MOL | prefix | letters | Landkreis Märkisch-Oderland | Brandenburg | ja | Aktuell vergeben. |
| MON | prefix | letters | Städteregion Aachen / Kreis Düren | Nordrhein-Westfalen | ja | Abgeleitet von Monschau. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 02.07.2013. Von mehreren Zulassungsbezirken genutzt. |
| MOS | prefix | letters | Neckar-Odenwald-Kreis | Baden-Württemberg | ja | Abgeleitet von Mosbach. |
| MQ | prefix | letters | Saalekreis | Sachsen-Anhalt | ja | Abgeleitet von Merseburg, Querfurt. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 27.11.2012. |
| MR | prefix | letters | Landkreis Marburg-Biedenkopf | Hessen | ja | Aktuell vergeben. |
| MS | prefix | letters | Stadt Münster | Nordrhein-Westfalen | ja | Aktuell vergeben. |
| MSE | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | ja | Aktuell vergeben. |
| MSH | prefix | letters | Landkreis Mansfeld-Südharz | Sachsen-Anhalt | ja | Aktuell vergeben. |
| MSP | prefix | letters | Landkreis Main-Spessart | Bayern | ja | Aktuell vergeben. |
| MST | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | ja | Abgeleitet von Mecklenburg-Strelitz. Im Rahmen der Kennzeichenliberalisierung wählbar seit 22.07.2013. |
| MT | prefix | letters | Unterwesterwaldkreis (Montabaur) / Westerwaldkreis | Rheinland-Pfalz | nein | Auslaufend (seit 12.02.1979 nicht mehr ausgegeben); Abwicklung: Zulassungsbehörde Westerwaldkreis. |
| MTK | prefix | letters | Main-Taunus-Kreis | Hessen | ja | Aktuell vergeben. |
| MTL | prefix | letters | Landkreis Leipzig | Sachsen | ja | Abgeleitet von Muldental. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 09.11.2012. |
| MU | prefix | letters | Landkreis München | Bayern | ja | Neues Kürzel („Münchner Umland“), seit 19.01.2026 als Wunschkennzeichen ausgegeben. |
| MÜ | prefix | letters | Landkreis Mühldorf am Inn | Bayern | ja | Aktuell vergeben. |
| MÜB | prefix | letters | Landkreis Bayreuth / Landkreis Hof | Bayern | ja | Abgeleitet von Münchberg. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 10.07.2013. Von mehreren Zulassungsbezirken genutzt. |
| MUC | prefix | letters | Stadt München | Bayern | ja | Zweites Kürzel der Stadt München, seit Dezember 2023 ausgegeben. |
| MÜL | prefix | letters | Landkreis Breisgau-Hochschwarzwald | Baden-Württemberg | ja | Abgeleitet von Müllheim. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 02.10.2023. |
| MÜN | prefix | letters | Landkreis Münsingen | Baden-Württemberg | nein | Auslaufend (seit 01.01.1973 nicht mehr ausgegeben); Abwicklung: Zulassungsbehörde Reutlingen. |
| MÜR | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | ja | Abgeleitet von Müritz. Im Rahmen der Kennzeichenliberalisierung wählbar seit 22.07.2013. |
| MW | prefix | letters | Landkreis Mittelsachsen | Sachsen | ja | Abgeleitet von Mittweida. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 09.11.2012. |
| MY | prefix | letters | Landkreis Mayen-Koblenz | Rheinland-Pfalz | ja | Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 06.05.2013. |
| MYK | prefix | letters | Landkreis Mayen-Koblenz | Rheinland-Pfalz | ja | Aktuell vergeben. |
| MZ | prefix | letters | Stadt Mainz / Landkreis Mainz-Bingen | Rheinland-Pfalz | ja | Von Stadt und Landkreis genutzt. |
| MZG | prefix | letters | Landkreis Merzig-Wadern | Saarland | ja | Aktuell vergeben. |
| N | prefix | letters | Stadt Nürnberg / Landkreis Nürnberger Land | Bayern | ja | Von Stadt und Landkreis genutzt. |
| NAB | prefix | letters | Landkreis Amberg-Sulzbach / Landkreis Schwandorf | Bayern | ja | Abgeleitet von Nabburg. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 12.07.2013. Von mehreren Zulassungsbezirken genutzt. |
| NAI | prefix | letters | Landkreis Hof | Bayern | ja | Abgeleitet von Naila. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 04.08.2014. |
| NAU | prefix | letters | Landkreis Havelland | Brandenburg | ja | Abgeleitet von Nauen. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 04.01.2016. |
| NB | prefix | letters | Stadt Neubrandenburg | Mecklenburg-Vorpommern | ja | Für den früheren Landkreis auslaufend (Abwicklung: Zulassungsbehörde Mecklenburg-Strelitz). |
| ND | prefix | letters | Landkreis Neuburg-Schrobenhausen | Bayern | ja | Abgeleitet von Neuburg an der Donau. |
| NDH | prefix | letters | Landkreis Nordhausen | Thüringen | ja | Aktuell vergeben. |
| NE | prefix | letters | Rhein-Kreis Neuss | Nordrhein-Westfalen | ja | Aktuell vergeben. |
| NEA | prefix | letters | Landkreis Neustadt an der Aisch-Bad Windsheim | Bayern | ja | Aktuell vergeben. |
| NEB | prefix | letters | Burgenlandkreis | Sachsen-Anhalt | ja | Abgeleitet von Nebra. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 27.11.2012. |
| NEC | prefix | letters | Stadt Coburg / Landkreis Coburg | Bayern | ja | Abgeleitet von Neustadt bei Coburg. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 10.07.2013. Von Stadt und Landkreis genutzt. Ausgabe durch den Zweckverband Zulassungsstelle Coburg. |
| NEN | prefix | letters | Landkreis Schwandorf | Bayern | ja | Abgeleitet von Neunburg. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 10.07.2013. |
| NES | prefix | letters | Landkreis Rhön-Grabfeld | Bayern | ja | Abgeleitet von Neustadt an der Saale. |
| NEU | prefix | letters | Landkreis Breisgau-Hochschwarzwald | Baden-Württemberg | ja | Abgeleitet von Neustadt. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 02.10.2023. |
| NEW | prefix | letters | Landkreis Neustadt an der Waldnaab | Bayern | ja | Aktuell vergeben. |
| NF | prefix | letters | Kreis Nordfriesland | Schleswig-Holstein | ja | Aktuell vergeben. |
| NH | prefix | letters | Landkreis Sonneberg | Thüringen | ja | Abgeleitet von Neuhaus. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 29.11.2012. |
| NI | prefix | letters | Landkreis Nienburg/Weser | Niedersachsen | ja | Aktuell vergeben. |
| NIB | prefix | letters | Kreis Südtondern | Schleswig-Holstein | nein | Auslaufend (seit 26.04.1970 nicht mehr ausgegeben); Abwicklung: Zulassungsbehörde Nordfriesland. |
| NK | prefix | letters | Landkreis Neunkirchen | Saarland | ja | Aktuell vergeben. |
| NM | prefix | letters | Landkreis Neumarkt in der Oberpfalz | Bayern | ja | Aktuell vergeben. |
| NMB | prefix | letters | Burgenlandkreis | Sachsen-Anhalt | ja | Abgeleitet von Naumburg. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 27.11.2012. |
| NMS | prefix | letters | Stadt Neumünster | Schleswig-Holstein | ja | Aktuell vergeben. |
| NÖ | prefix | letters | Landkreis Donau-Ries | Bayern | ja | Abgeleitet von Nördlingen. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 10.07.2013. |
| NOH | prefix | letters | Landkreis Grafschaft Bentheim | Niedersachsen | ja | Abgeleitet von Nordhorn. |
| NOL | prefix | letters | Landkreis Görlitz | Sachsen | ja | Abgeleitet von Niederschlesische Oberlausitz. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 09.11.2012. |
| NOM | prefix | letters | Landkreis Northeim | Niedersachsen | ja | Aktuell vergeben. |
| NOR | prefix | letters | Landkreis Aurich | Niedersachsen | ja | Abgeleitet von Norden. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 15.11.2012. |
| NP | prefix | letters | Landkreis Ostprignitz-Ruppin | Brandenburg | ja | Abgeleitet von Neuruppin. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 18.03.2013. |
| NR | prefix | letters | Landkreis Neuwied | Rheinland-Pfalz | ja | Abgeleitet von Neuwied am Rhein. |
| NRÜ | prefix | letters | Landkreis Neustadt am Rübenberge | Niedersachsen | nein | Auslaufend (seit 01.03.1974 nicht mehr ausgegeben); Abwicklung: Zulassungsbehörde Region Hannover. Wiedereinführung in der Region Hannover angekündigt (voraussichtlich 2027), noch nicht ausgegeben. |
| NT | prefix | letters | Landkreis Esslingen | Baden-Württemberg | ja | Abgeleitet von Nürtingen. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 10.11.2014. |
| NU | prefix | letters | Landkreis Neu-Ulm | Bayern | ja | Aktuell vergeben. |
| NVP | prefix | letters | Landkreis Vorpommern-Rügen ohne die Stadt Stralsund | Mecklenburg-Vorpommern | ja | Abgeleitet von Nordvorpommern. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 15.03.2013. |
| NW | prefix | letters | Stadt Neustadt an der Weinstraße | Rheinland-Pfalz | ja | Für den früheren Landkreis auslaufend (Abwicklung: Zulassungsbehörde Bad Dürkheim). |
| NWM | prefix | letters | Landkreis Nordwestmecklenburg ohne die Stadt Wismar | Mecklenburg-Vorpommern | ja | Aktuell vergeben. |
| NY | prefix | letters | Landkreis Görlitz | Sachsen | ja | Abgeleitet von Niesky. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 09.11.2012. |
| NZ | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | ja | Abgeleitet von Neustrelitz. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 18.03.2013. |
| OA | prefix | letters | Landkreis Oberallgäu | Bayern | ja | Aktuell vergeben. |
| OAL | prefix | letters | Landkreis Ostallgäu | Bayern | ja | Aktuell vergeben. |
| OB | prefix | letters | Stadt Oberhausen | Nordrhein-Westfalen | ja | Aktuell vergeben. |
| OBB | prefix | letters | Landkreis Miltenberg | Bayern | ja | Abgeleitet von Obernburg. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 15.01.2018. |
| OBG | prefix | letters | Landkreis Stendal | Sachsen-Anhalt | ja | Abgeleitet von Osterburg. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 27.11.2012. |
| OC | prefix | letters | Landkreis Börde | Sachsen-Anhalt | ja | Abgeleitet von Oschersleben. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 27.11.2012. |
| OCH | prefix | letters | Landkreis Würzburg | Bayern | ja | Abgeleitet von Ochsenfurt. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 10.07.2013. |
| OD | prefix | letters | Kreis Stormarn | Schleswig-Holstein | ja | Abgeleitet von Bad Oldesloe. |
| OE | prefix | letters | Kreis Olpe | Nordrhein-Westfalen | ja | Aktuell vergeben. |
| OF | prefix | letters | Stadt Offenbach am Main / Landkreis Offenbach | Hessen | ja | Von Stadt und Landkreis genutzt. |
| OG | prefix | letters | Ortenaukreis | Baden-Württemberg | ja | Abgeleitet von Offenburg. |
| OH | prefix | letters | Kreis Ostholstein | Schleswig-Holstein | ja | Aktuell vergeben. |
| OHA | prefix | letters | Landkreis Göttingen ohne die Stadt Göttingen | Niedersachsen | ja | Abgeleitet von Osterode am Harz. Im Rahmen der Kennzeichenliberalisierung wählbar seit 01.11.2016. |
| ÖHR | prefix | letters | Hohenlohekreis | Baden-Württemberg | ja | Abgeleitet von Öhringen. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 10.02.2015. |
| OHV | prefix | letters | Landkreis Oberhavel | Brandenburg | ja | Aktuell vergeben. |
| OHZ | prefix | letters | Landkreis Osterholz | Niedersachsen | ja | Aktuell vergeben. |
| OK | prefix | letters | Landkreis Börde | Sachsen-Anhalt | ja | Abgeleitet von Ohrekreis. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 27.11.2012. |
| OL | prefix | letters | Stadt Oldenburg / Landkreis Oldenburg | Niedersachsen | ja | Von Stadt und Landkreis genutzt. |
| OLD | prefix | letters | Kreis Oldenburg in Holstein | Schleswig-Holstein | nein | Auslaufend (seit 26.04.1970 nicht mehr ausgegeben); Abwicklung: Zulassungsbehörde Ostholstein. |
| OP | prefix | letters | Stadt Leverkusen | Nordrhein-Westfalen | ja | Abgeleitet von Opladen. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 03.08.2015. |
| OPR | prefix | letters | Landkreis Ostprignitz-Ruppin | Brandenburg | ja | Aktuell vergeben. |
| OR | prefix | letters | Landkreis Oranienburg | Brandenburg | nein | Auslaufend (seit 01.01.1994 nicht mehr ausgegeben); Abwicklung: Zulassungsbehörde Oberhavel. |
| OS | prefix | letters | Stadt Osnabrück / Landkreis Osnabrück | Niedersachsen | ja | Von Stadt und Landkreis genutzt. |
| OSL | prefix | letters | Landkreis Oberspreewald-Lausitz | Brandenburg | ja | Aktuell vergeben. |
| OTT | prefix | letters | Landkreis Land Hadeln | Niedersachsen | nein | Auslaufend (seit 05.04.1978 nicht mehr ausgegeben); Abwicklung: Zulassungsbehörde Cuxhaven. |
| OTW | prefix | letters | Landkreis Neunkirchen | Saarland | ja | Abgeleitet von Ottweiler. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 18.10.2021. |
| OVI | prefix | letters | Landkreis Schwandorf | Bayern | ja | Abgeleitet von Oberviechtach. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 10.07.2013. |
| OVL | prefix | letters | Vogtlandkreis | Sachsen | ja | Abgeleitet von Obervogtland. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 09.11.2012. |
| OVP | prefix | letters | Landkreis Vorpommern-Greifswald | Mecklenburg-Vorpommern | nein | Laut KBA noch festgelegt, wird aber nicht ausgegeben. Früheres Zeichen des Landkreises Ostvorpommern, auslaufend. |
| OZ | prefix | letters | Landkreis Nordsachsen | Sachsen | ja | Abgeleitet von Oschatz. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 09.11.2012. |
| P | prefix | letters | Stadt Potsdam | Brandenburg | ja | Für den früheren Landkreis auslaufend (Abwicklung: Zulassungsbehörde Potsdam-Mittelmark). |
| PA | prefix | letters | Stadt Passau / Landkreis Passau | Bayern | ja | Von Stadt und Landkreis genutzt. |
| PAF | prefix | letters | Landkreis Pfaffenhofen an der Ilm | Bayern | ja | Aktuell vergeben. |
| PAN | prefix | letters | Landkreis Rottal-Inn | Bayern | ja | Abgeleitet von Pfarrkirchen. |
| PAR | prefix | letters | Landkreis Kelheim / Landkreis Neumarkt in der Oberpfalz | Bayern | ja | Abgeleitet von Parsberg. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 10.07.2013. Von mehreren Zulassungsbezirken genutzt. |
| PB | prefix | letters | Kreis Paderborn | Nordrhein-Westfalen | ja | Aktuell vergeben. |
| PCH | prefix | letters | Landkreis Ludwigslust-Parchim | Mecklenburg-Vorpommern | ja | Im Rahmen der Kennzeichenliberalisierung wählbar seit 01.08.2013. |
| PE | prefix | letters | Landkreis Peine | Niedersachsen | ja | Aktuell vergeben. |
| PEG | prefix | letters | Landkreis Bayreuth / Landkreis Forchheim / Landkreis Nürnberger Land | Bayern | ja | Abgeleitet von Pegnitz. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 10.07.2013. Von mehreren Zulassungsbezirken genutzt. |
| PER | prefix | letters | Landkreis Perleberg | Brandenburg | nein | Auslaufend (seit 01.01.1994 nicht mehr ausgegeben); Abwicklung: Zulassungsbehörde Prignitz. |
| PF | prefix | letters | Stadt Pforzheim / Enzkreis | Baden-Württemberg | ja | Von Stadt und Landkreis genutzt. |
| PI | prefix | letters | Kreis Pinneberg | Schleswig-Holstein | ja | Aktuell vergeben. |
| PIR | prefix | letters | Landkreis Sächsische Schweiz-Osterzgebirge | Sachsen | ja | Abgeleitet von Pirna. |
| PK | prefix | letters | Landkreis Pritzwalk | Brandenburg | nein | Auslaufend (seit 01.01.1994 nicht mehr ausgegeben); Abwicklung: Zulassungsbehörde Prignitz. |
| PL | prefix | letters | Vogtlandkreis | Sachsen | ja | Abgeleitet von Plauen. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 09.11.2012. |
| PLÖ | prefix | letters | Kreis Plön | Schleswig-Holstein | ja | Aktuell vergeben. |
| PM | prefix | letters | Landkreis Potsdam-Mittelmark | Brandenburg | ja | Aktuell vergeben. |
| PN | prefix | letters | Saale-Orla-Kreis | Thüringen | ja | Abgeleitet von Pößneck. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 29.11.2012. |
| PR | prefix | letters | Landkreis Prignitz | Brandenburg | ja | Aktuell vergeben. |
| PRÜ | prefix | letters | Eifelkreis Bitburg-Prüm | Rheinland-Pfalz | ja | Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 14.11.2012. |
| PS | prefix | letters | Stadt Pirmasens / Landkreis Südwestpfalz | Rheinland-Pfalz | ja | Von Stadt und Landkreis genutzt. |
| PW | prefix | letters | Landkreis Vorpommern-Greifswald ohne die Stadt Greifswald | Mecklenburg-Vorpommern | ja | Abgeleitet von Pasewalk. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 14.03.2013. |
| PZ | prefix | letters | Landkreis Uckermark | Brandenburg | ja | Abgeleitet von Prenzlau. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 03.04.2014. |
| QFT | prefix | letters | Saalekreis | Sachsen-Anhalt | ja | Abgeleitet von Querfurt. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 27.11.2012. |
| QLB | prefix | letters | Landkreis Harz | Sachsen-Anhalt | ja | Abgeleitet von Quedlinburg. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 27.11.2012. |
| R | prefix | letters | Stadt Regensburg / Landkreis Regensburg | Bayern | ja | Von Stadt und Landkreis genutzt. |
| RA | prefix | letters | Landkreis Rastatt | Baden-Württemberg | ja | Aktuell vergeben. |
| RC | prefix | letters | Vogtlandkreis | Sachsen | ja | Abgeleitet von Reichenbach. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 09.11.2012. |
| RD | prefix | letters | Kreis Rendsburg-Eckernförde | Schleswig-Holstein | ja | Aktuell vergeben. |
| RDG | prefix | letters | Landkreis Vorpommern-Rügen ohne die Stadt Stralsund | Mecklenburg-Vorpommern | ja | Abgeleitet von Ribnitz-Damgarten. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 15.03.2013. |
| RE | prefix | letters | Kreis Recklinghausen | Nordrhein-Westfalen | ja | Aktuell vergeben. |
| REG | prefix | letters | Landkreis Regen | Bayern | ja | Aktuell vergeben. |
| REH | prefix | letters | Landkreis Hof / Landkreis Wunsiedel im Fichtelgebirge | Bayern | ja | Abgeleitet von Rehau. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 10.07.2013. Von mehreren Zulassungsbezirken genutzt. |
| REI | prefix | letters | Landkreis Berchtesgadener Land | Bayern | ja | Abgeleitet von Bad Reichenhall. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 15.09.2016. |
| RG | prefix | letters | Landkreis Meißen | Sachsen | ja | Abgeleitet von Riesa, Großenhain. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 09.11.2012. |
| RH | prefix | letters | Landkreis Roth | Bayern | ja | Aktuell vergeben. |
| RI | prefix | letters | Landkreis Schaumburg | Niedersachsen | ja | Abgeleitet von Rinteln. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 15.11.2012. |
| RID | prefix | letters | Landkreis Kelheim | Bayern | ja | Abgeleitet von Riedenburg. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 10.07.2013. |
| RIE | prefix | letters | Landkreis Meißen | Sachsen | ja | Abgeleitet von Riesa. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 09.11.2012. |
| RL | prefix | letters | Landkreis Mittelsachsen | Sachsen | ja | Abgeleitet von Rochlitz. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 09.11.2012. |
| RM | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | ja | Abgeleitet von Röbel/Müritz. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 18.03.2013. |
| RN | prefix | letters | Landkreis Havelland | Brandenburg | ja | Abgeleitet von Rathenow. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 04.01.2016. |
| RO | prefix | letters | Stadt Rosenheim / Landkreis Rosenheim | Bayern | ja | Von Stadt und Landkreis genutzt. |
| ROD | prefix | letters | Landkreis Cham / Landkreis Schwandorf | Bayern | ja | Abgeleitet von Roding. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 10.07.2013. Von mehreren Zulassungsbezirken genutzt. |
| ROF | prefix | letters | Landkreis Hersfeld-Rotenburg | Hessen | ja | Abgeleitet von Rotenburg an der Fulda. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 01.08.2013. |
| ROK | prefix | letters | Donnersbergkreis | Rheinland-Pfalz | ja | Abgeleitet von Rockenhausen. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 15.07.2013. |
| ROL | prefix | letters | Landkreis Kelheim / Landkreis Landshut | Bayern | ja | Abgeleitet von Rottenburg an der Laaber. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 10.07.2013. Von mehreren Zulassungsbezirken genutzt. |
| ROS | prefix | letters | Landkreis Rostock | Mecklenburg-Vorpommern | ja | Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 18.03.2013. |
| ROT | prefix | letters | Landkreis Ansbach | Bayern | ja | Abgeleitet von Rothenburg ob der Tauber. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 10.07.2013. |
| ROW | prefix | letters | Landkreis Rotenburg (Wümme) | Niedersachsen | ja | Aktuell vergeben. |
| RP | prefix | letters | Rhein-Pfalz-Kreis | Rheinland-Pfalz | ja | Aktuell vergeben. |
| RS | prefix | letters | Stadt Remscheid | Nordrhein-Westfalen | ja | Aktuell vergeben. |
| RSL | prefix | letters | Stadt Dessau-Roßlau | Sachsen-Anhalt | ja | Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 27.11.2012. |
| RT | prefix | letters | Landkreis Reutlingen | Baden-Württemberg | ja | Aktuell vergeben. |
| RU | prefix | letters | Landkreis Saalfeld-Rudolstadt | Thüringen | ja | Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 29.11.2012. |
| RÜD | prefix | letters | Rheingau-Taunus-Kreis | Hessen | ja | Abgeleitet von Rüdesheim. |
| RÜG | prefix | letters | Landkreis Vorpommern-Rügen ohne die Stadt Stralsund | Mecklenburg-Vorpommern | ja | Im Rahmen der Kennzeichenliberalisierung wählbar seit 15.03.2013. |
| RV | prefix | letters | Landkreis Ravensburg | Baden-Württemberg | ja | Aktuell vergeben. |
| RW | prefix | letters | Landkreis Rottweil | Baden-Württemberg | ja | Aktuell vergeben. |
| RY | prefix | letters | Stadt Rheydt | Nordrhein-Westfalen | nein | Auslaufend (seit 01.01.1975 nicht mehr ausgegeben); Abwicklung: Zulassungsbehörde Stadt Mönchengladbach. |
| RZ | prefix | letters | Kreis Herzogtum Lauenburg | Schleswig-Holstein | ja | Abgeleitet von Ratzeburg. |
| S | prefix | letters | Stadt Stuttgart | Baden-Württemberg | ja | Aktuell vergeben. |
| SAB | prefix | letters | Landkreis Trier-Saarburg | Rheinland-Pfalz | ja | Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 19.11.2012. |
| SAD | prefix | letters | Landkreis Schwandorf | Bayern | ja | Aktuell vergeben. |
| SÄK | prefix | letters | Landkreis Waldshut | Baden-Württemberg | ja | Abgeleitet von Bad Säckingen. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 15.03.2021. |
| SAN | prefix | letters | Landkreis Hof / Landkreis Kronach / Landkreis Kulmbach | Bayern | ja | Abgeleitet von Stadtsteinach. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 10.07.2013. Von mehreren Zulassungsbezirken genutzt. |
| SAW | prefix | letters | Altmarkkreis Salzwedel | Sachsen-Anhalt | ja | Aktuell vergeben. |
| SB | prefix | letters | Regionalverband Saarbrücken ohne die Stadt Völklingen | Saarland | ja | Aktuell vergeben. |
| SBG | prefix | letters | Landkreis Vorpommern-Greifswald ohne die Stadt Greifswald | Mecklenburg-Vorpommern | ja | Abgeleitet von Strasburg. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 10.07.2013. |
| SBK | prefix | letters | Salzlandkreis | Sachsen-Anhalt | ja | Abgeleitet von Schönebeck. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 27.11.2012. |
| SC | prefix | letters | Stadt Schwabach | Bayern | ja | Für den früheren Landkreis auslaufend (Abwicklung: Zulassungsbehörde Roth). |
| SCZ | prefix | letters | Saale-Orla-Kreis | Thüringen | ja | Abgeleitet von Schleiz. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 29.11.2012. |
| SDH | prefix | letters | Kyffhäuserkreis | Thüringen | ja | Abgeleitet von Sondershausen. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 29.11.2012. |
| SDL | prefix | letters | Landkreis Stendal | Sachsen-Anhalt | ja | Aktuell vergeben. |
| SDT | prefix | letters | Landkreis Uckermark | Brandenburg | ja | Abgeleitet von Schwedt. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 03.04.2014. |
| SE | prefix | letters | Kreis Segeberg | Schleswig-Holstein | ja | Aktuell vergeben. |
| SEB | prefix | letters | Landkreis Sächsische Schweiz-Osterzgebirge | Sachsen | ja | Abgeleitet von Sebnitz. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 12.11.2012. |
| SEE | prefix | letters | Landkreis Märkisch-Oderland | Brandenburg | ja | Abgeleitet von Seelow. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 18.03.2013. |
| SEF | prefix | letters | Landkreis Neustadt an der Aisch-Bad Windsheim | Bayern | ja | Abgeleitet von Scheinfeld. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 10.07.2013. |
| SEL | prefix | letters | Landkreis Wunsiedel im Fichtelgebirge | Bayern | ja | Abgeleitet von Selb. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 10.07.2013. |
| SF | prefix | letters | Landkreis Sonthofen / Landkreis Oberallgäu | Bayern | nein | Auslaufend (seit 12.02.1979 nicht mehr ausgegeben); Abwicklung: Zulassungsbehörde Oberallgäu. |
| SFA | prefix | letters | Landkreis Soltau-Fallingbostel | Niedersachsen | nein | Auslaufend (seit 01.08.2011 nicht mehr ausgegeben); Abwicklung: Zulassungsbehörde Heidekreis. |
| SFB | prefix | letters | Landkreis Oberspreewald-Lausitz | Brandenburg | ja | Abgeleitet von Senftenberg. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 15.03.2013. |
| SFT | prefix | letters | Salzlandkreis | Sachsen-Anhalt | ja | Abgeleitet von Staßfurt. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 27.11.2012. |
| SG | prefix | letters | Stadt Solingen | Nordrhein-Westfalen | ja | Aktuell vergeben. |
| SGH | prefix | letters | Landkreis Mansfeld-Südharz | Sachsen-Anhalt | ja | Abgeleitet von Sangerhausen. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 27.11.2012. |
| SHA | prefix | letters | Landkreis Schwäbisch Hall | Baden-Württemberg | ja | Aktuell vergeben. |
| SHG | prefix | letters | Landkreis Schaumburg | Niedersachsen | ja | Abgeleitet von Stadthagen. |
| SHK | prefix | letters | Saale-Holzland-Kreis | Thüringen | ja | Aktuell vergeben. |
| SHL | prefix | letters | Stadt Suhl | Thüringen | ja | Für den früheren Landkreis auslaufend (Abwicklung: Zulassungsbehörde Hildburghausen). |
| SI | prefix | letters | Kreis Siegen-Wittgenstein | Nordrhein-Westfalen | ja | Aktuell vergeben. |
| SIG | prefix | letters | Landkreis Sigmaringen | Baden-Württemberg | ja | Aktuell vergeben. |
| SIM | prefix | letters | Rhein-Hunsrück-Kreis | Rheinland-Pfalz | ja | Abgeleitet von Simmern. |
| SK | prefix | letters | Saalekreis | Sachsen-Anhalt | ja | Aktuell vergeben. |
| SL | prefix | letters | Kreis Schleswig-Flensburg | Schleswig-Holstein | ja | Aktuell vergeben. |
| SLE | prefix | letters | Kreis Düren / Kreis Euskirchen | Nordrhein-Westfalen | ja | Abgeleitet von Schleiden. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 20.02.2013. Von mehreren Zulassungsbezirken genutzt. |
| SLF | prefix | letters | Landkreis Saalfeld-Rudolstadt | Thüringen | ja | Aktuell vergeben. |
| SLG | prefix | letters | Landkreis Ravensburg / Landkreis Sigmaringen | Baden-Württemberg | ja | Abgeleitet von Saulgau. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 22.07.2020. Von mehreren Zulassungsbezirken genutzt. |
| SLK | prefix | letters | Salzlandkreis | Sachsen-Anhalt | ja | Aktuell vergeben. |
| SLN | prefix | letters | Landkreis Altenburger Land | Thüringen | ja | Abgeleitet von Schmölln. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 29.11.2012. |
| SLS | prefix | letters | Landkreis Saarlouis | Saarland | ja | Aktuell vergeben. |
| SLÜ | prefix | letters | Main-Kinzig-Kreis | Hessen | ja | Abgeleitet von Schlüchtern. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 02.01.2013. |
| SLZ | prefix | letters | Wartburgkreis | Thüringen | ja | Abgeleitet von Bad Salzungen. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 29.11.2012. |
| SM | prefix | letters | Landkreis Schmalkalden-Meiningen | Thüringen | ja | Aktuell vergeben. |
| SMÜ | prefix | letters | Landkreis Augsburg | Bayern | ja | Abgeleitet von Schwabmünchen. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 01.03.2017. |
| SN | prefix | letters | Stadt Schwerin | Mecklenburg-Vorpommern | ja | Für den früheren Landkreis auslaufend (Abwicklung: Zulassungsbehörde Ludwigslust-Parchim). |
| SNH | prefix | letters | Rhein-Neckar-Kreis | Baden-Württemberg | ja | Abgeleitet von Sinsheim. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 01.10.2026. |
| SO | prefix | letters | Kreis Soest | Nordrhein-Westfalen | ja | Aktuell vergeben. |
| SOB | prefix | letters | Landkreis Neuburg-Schrobenhausen | Bayern | ja | Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 10.07.2013. |
| SOG | prefix | letters | Landkreis Weilheim-Schongau | Bayern | ja | Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 16.09.2013. |
| SOK | prefix | letters | Saale-Orla-Kreis | Thüringen | ja | Aktuell vergeben. |
| SOL | prefix | letters | Landkreis Soltau | Niedersachsen | nein | Auslaufend (seit 05.04.1978 nicht mehr ausgegeben); Abwicklung: Zulassungsbehörde Heidekreis. |
| SÖM | prefix | letters | Landkreis Sömmerda | Thüringen | ja | Aktuell vergeben. |
| SON | prefix | letters | Landkreis Sonneberg | Thüringen | ja | Aktuell vergeben. |
| SP | prefix | letters | Stadt Speyer | Rheinland-Pfalz | ja | Für den früheren Landkreis auslaufend (Abwicklung: Zulassungsbehörde Rhein-Pfalz-Kreis). |
| SPB | prefix | letters | Landkreis Spree-Neiße | Brandenburg | ja | Abgeleitet von Spremberg. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 19.03.2013. |
| SPN | prefix | letters | Landkreis Spree-Neiße | Brandenburg | ja | Aktuell vergeben. |
| SPR | prefix | letters | Landkreis Springe | Niedersachsen | nein | Auslaufend (seit 01.03.1974 nicht mehr ausgegeben); Abwicklung: Zulassungsbehörde Region Hannover. Wiedereinführung in der Region Hannover angekündigt (voraussichtlich 2027), noch nicht ausgegeben. |
| SR | prefix | letters | Landkreis Straubing-Bogen / Stadt Straubing | Bayern | ja | Von Stadt und Landkreis genutzt. |
| SRB | prefix | letters | Landkreis Märkisch-Oderland | Brandenburg | ja | Abgeleitet von Strausberg. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 18.03.2013. |
| SRO | prefix | letters | Saale-Holzland-Kreis | Thüringen | ja | Abgeleitet von Stadtroda. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 29.11.2012. |
| ST | prefix | letters | Kreis Steinfurt | Nordrhein-Westfalen | ja | Aktuell vergeben. |
| STA | prefix | letters | Landkreis Starnberg | Bayern | ja | Aktuell vergeben. |
| STB | prefix | letters | Landkreis Ludwigslust-Parchim | Mecklenburg-Vorpommern | ja | Abgeleitet von Sternberg. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 01.08.2013. |
| STD | prefix | letters | Landkreis Stade | Niedersachsen | ja | Aktuell vergeben. |
| STE | prefix | letters | Landkreis Lichtenfels | Bayern | ja | Abgeleitet von Staffelstein. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 16.07.2013. |
| STH | prefix | letters | Landkreis Schaumburg-Lippe | Niedersachsen | nein | Auslaufend (seit 05.04.1978 nicht mehr ausgegeben); Abwicklung: Zulassungsbehörde Schaumburg. |
| STL | prefix | letters | Erzgebirgskreis | Sachsen | ja | Abgeleitet von Stollberg. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 09.11.2012. |
| STO | prefix | letters | Landkreis Konstanz / Landkreis Sigmaringen | Baden-Württemberg | ja | Abgeleitet von Stockach. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 01.03.2021. Von mehreren Zulassungsbezirken genutzt. |
| SU | prefix | letters | Rhein-Sieg-Kreis | Nordrhein-Westfalen | ja | Abgeleitet von Siegburg. |
| SUL | prefix | letters | Landkreis Amberg-Sulzbach | Bayern | ja | Abgeleitet von Sulzbach-Rosenberg. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 12.07.2013. |
| SÜW | prefix | letters | Landkreis Südliche Weinstraße | Rheinland-Pfalz | ja | Aktuell vergeben. |
| SW | prefix | letters | Stadt Schweinfurt / Landkreis Schweinfurt | Bayern | ja | Von Stadt und Landkreis genutzt. |
| SWA | prefix | letters | Rheingau-Taunus-Kreis | Hessen | ja | Abgeleitet von Schwalbach. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 15.08.2013. |
| SY | prefix | letters | Landkreis Diepholz | Niedersachsen | ja | Abgeleitet von Syke. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 23.04.2018. |
| SZ | prefix | letters | Stadt Salzgitter | Niedersachsen | ja | Aktuell vergeben. |
| SZB | prefix | letters | Erzgebirgskreis | Sachsen | ja | Abgeleitet von Schwarzenberg. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 09.11.2012. |
| TBB | prefix | letters | Main-Tauber-Kreis | Baden-Württemberg | ja | Abgeleitet von Tauberbischofsheim. |
| TDO | prefix | letters | Landkreis Nordsachsen | Sachsen | ja | Abgeleitet von Torgau, Delitzsch, Oschatz. |
| TE | prefix | letters | Kreis Steinfurt | Nordrhein-Westfalen | ja | Abgeleitet von Tecklenburg. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 03.07.2013. |
| TET | prefix | letters | Landkreis Rostock | Mecklenburg-Vorpommern | ja | Abgeleitet von Teterow. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 18.03.2013. |
| TF | prefix | letters | Landkreis Teltow-Fläming | Brandenburg | ja | Aktuell vergeben. |
| TG | prefix | letters | Landkreis Nordsachsen | Sachsen | ja | Abgeleitet von Torgau. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 09.11.2012. |
| TIR | prefix | letters | Landkreis Tirschenreuth | Bayern | ja | Aktuell vergeben. |
| TO | prefix | letters | Landkreis Nordsachsen | Sachsen | ja | Abgeleitet von Torgau, Oschatz. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 09.11.2012. |
| TÖL | prefix | letters | Landkreis Bad Tölz-Wolfratshausen | Bayern | ja | Aktuell vergeben. |
| TÖN | prefix | letters | Kreis Eiderstedt | Schleswig-Holstein | nein | Auslaufend (seit 26.04.1970 nicht mehr ausgegeben); Abwicklung: Zulassungsbehörde Nordfriesland. |
| TP | prefix | letters | Landkreis Uckermark | Brandenburg | ja | Abgeleitet von Templin. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 03.04.2014. |
| TR | prefix | letters | Stadt Trier / Landkreis Trier-Saarburg | Rheinland-Pfalz | ja | Von Stadt und Landkreis genutzt. |
| TS | prefix | letters | Landkreis Traunstein | Bayern | ja | Aktuell vergeben. |
| TT | prefix | letters | Bodenseekreis | Baden-Württemberg | ja | Abgeleitet von Tettnang. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 03.02.2020. |
| TÜ | prefix | letters | Landkreis Tübingen | Baden-Württemberg | ja | Aktuell vergeben. |
| TUT | prefix | letters | Landkreis Tuttlingen | Baden-Württemberg | ja | Aktuell vergeben. |
| ÜB | prefix | letters | Bodenseekreis / Landkreis Ravensburg / Landkreis Sigmaringen | Baden-Württemberg | ja | Abgeleitet von Überlingen. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 03.02.2020. Von mehreren Zulassungsbezirken genutzt. |
| UE | prefix | letters | Landkreis Uelzen | Niedersachsen | ja | Aktuell vergeben. |
| UEM | prefix | letters | Landkreis Vorpommern-Greifswald ohne die Stadt Greifswald | Mecklenburg-Vorpommern | ja | Abgeleitet von Ueckermünde. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 14.03.2013. |
| UER | prefix | letters | Landkreis Vorpommern-Greifswald | Mecklenburg-Vorpommern | nein | Laut KBA noch festgelegt, wird aber nicht ausgegeben. Früheres Zeichen des Landkreises Uecker-Randow, auslaufend. |
| UFF | prefix | letters | Landkreis Neustadt an der Aisch-Bad Windsheim | Bayern | ja | Abgeleitet von Uffenheim. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 10.07.2013. |
| UH | prefix | letters | Unstrut-Hainich-Kreis | Thüringen | ja | Aktuell vergeben. |
| UL | prefix | letters | Stadt Ulm / Alb-Donau-Kreis | Baden-Württemberg | ja | Von Stadt und Landkreis genutzt. |
| UM | prefix | letters | Landkreis Uckermark | Brandenburg | ja | Aktuell vergeben. |
| UN | prefix | letters | Kreis Unna | Nordrhein-Westfalen | ja | Aktuell vergeben. |
| USI | prefix | letters | Hochtaunuskreis | Hessen | ja | Abgeleitet von Usingen. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 02.01.2013. |
| V | prefix | letters | Vogtlandkreis | Sachsen | ja | Aktuell vergeben. |
| VAI | prefix | letters | Landkreis Ludwigsburg | Baden-Württemberg | ja | Abgeleitet von Vaihingen. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 14.07.2014. |
| VB | prefix | letters | Vogelsbergkreis | Hessen | ja | Aktuell vergeben. |
| VEC | prefix | letters | Landkreis Vechta | Niedersachsen | ja | Aktuell vergeben. |
| VER | prefix | letters | Landkreis Verden | Niedersachsen | ja | Aktuell vergeben. |
| VG | prefix | letters | Landkreis Vorpommern-Greifswald | Mecklenburg-Vorpommern | ja | Aktuell vergeben. |
| VIB | prefix | letters | Landkreis Landshut / Landkreis Mühldorf a.Inn / Landkreis Rottal-Inn | Bayern | ja | Abgeleitet von Vilsbiburg. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 10.07.2013. Von mehreren Zulassungsbezirken genutzt. |
| VIE | prefix | letters | Kreis Viersen | Nordrhein-Westfalen | ja | Aktuell vergeben. |
| VIT | prefix | letters | Landkreis Regen | Bayern | ja | Abgeleitet von Viechtach. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 01.03.2018. |
| VK | prefix | letters | Stadt Völklingen | Saarland | ja | Aktuell vergeben. |
| VL | prefix | letters | Landkreis Villingen | Baden-Württemberg | nein | Auslaufend (seit 01.01.1972 nicht mehr ausgegeben); Abwicklung: Zulassungsbehörde Schwarzwald-Baar-Kreis. |
| VOF | prefix | letters | Landkreis Vilshofen | Bayern | nein | Auslaufend (seit 01.05.1973 nicht mehr ausgegeben); Abwicklung: Zulassungsbehörde Passau und Deggendorf. |
| VOH | prefix | letters | Landkreis Neustadt an der Waldnaab | Bayern | ja | Abgeleitet von Vohenstrauß. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 10.07.2013. |
| VR | prefix | letters | Landkreis Vorpommern-Rügen ohne die Stadt Stralsund | Mecklenburg-Vorpommern | ja | Aktuell vergeben. |
| VS | prefix | letters | Schwarzwald-Baar-Kreis | Baden-Württemberg | ja | Abgeleitet von Villingen-Schwenningen. |
| W | prefix | letters | Stadt Wuppertal | Nordrhein-Westfalen | ja | Aktuell vergeben. |
| WA | prefix | letters | Landkreis Waldeck-Frankenberg | Hessen | ja | Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 04.11.2013. |
| WAF | prefix | letters | Kreis Warendorf | Nordrhein-Westfalen | ja | Aktuell vergeben. |
| WAK | prefix | letters | Wartburgkreis | Thüringen | ja | Aktuell vergeben. |
| WAN | prefix | letters | Stadt Herne | Nordrhein-Westfalen | ja | Abgeleitet von Wanne. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 12.12.2012. |
| WAR | prefix | letters | Kreis Höxter | Nordrhein-Westfalen | ja | Abgeleitet von Warburg. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 08.11.2019. |
| WAT | prefix | letters | Stadt Bochum | Nordrhein-Westfalen | ja | Abgeleitet von Wattenscheid. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 14.11.2012. |
| WB | prefix | letters | Landkreis Wittenberg | Sachsen-Anhalt | ja | Aktuell vergeben. |
| WBG | prefix | letters | Stadt Wolfsburg | Niedersachsen | nein | Laut KBA festgelegt, wird aber nicht ausgegeben (Wolfsburg nutzt WOB). |
| WBS | prefix | letters | Landkreis Eichsfeld | Thüringen | ja | Abgeleitet von Worbis. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 29.11.2012. |
| WD | prefix | letters | Kreis Wiedenbrück | Nordrhein-Westfalen | nein | Auslaufend (seit 01.01.1973 nicht mehr ausgegeben); Abwicklung: Zulassungsbehörde Gütersloh. |
| WDA | prefix | letters | Landkreis Zwickau | Sachsen | ja | Abgeleitet von Werdau. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 09.11.2012. |
| WE | prefix | letters | Stadt Weimar | Thüringen | ja | Für den früheren Landkreis auslaufend (Abwicklung: Zulassungsbehörde Weimarer Land). |
| WEB | prefix | letters | Oberwesterwaldkreis | Rheinland-Pfalz | nein | Auslaufend (seit 16.03.1974 nicht mehr ausgegeben); Abwicklung: Zulassungsbehörde Westerwaldkreis. |
| WEG | prefix | letters | Landkreis Wegscheid | Bayern | nein | Auslaufend (seit 01.05.1973 nicht mehr ausgegeben); Abwicklung: Zulassungsbehörde Passau. |
| WEL | prefix | letters | Landkreis Limburg-Weilburg | Hessen | ja | Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 02.01.2013. |
| WEM | prefix | letters | Landkreis Wesermünde | Niedersachsen | nein | Auslaufend (seit 05.04.1978 nicht mehr ausgegeben); Abwicklung: Zulassungsbehörde Cuxhaven. |
| WEN | prefix | letters | Stadt Weiden in der Oberpfalz | Bayern | ja | Aktuell vergeben. |
| WER | prefix | letters | Landkreis Augsburg / Landkreis Dillingen an der Donau | Bayern | ja | Abgeleitet von Wertingen. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 10.07.2013. Von mehreren Zulassungsbezirken genutzt. |
| WES | prefix | letters | Kreis Wesel | Nordrhein-Westfalen | ja | Aktuell vergeben. |
| WF | prefix | letters | Landkreis Wolfenbüttel | Niedersachsen | ja | Aktuell vergeben. |
| WG | prefix | letters | Landkreis Ravensburg | Baden-Württemberg | ja | Abgeleitet von Wangen. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 22.07.2020. |
| WHV | prefix | letters | Stadt Wilhelmshaven | Niedersachsen | ja | Aktuell vergeben. |
| WI | prefix | letters | Stadt Wiesbaden | Hessen | ja | Aktuell vergeben. |
| WIL | prefix | letters | Landkreis Bernkastel-Wittlich | Rheinland-Pfalz | ja | Aktuell vergeben. |
| WIS | prefix | letters | Landkreis Nordwestmecklenburg ohne die Stadt Wismar | Mecklenburg-Vorpommern | ja | Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 02.04.2013. |
| WIT | prefix | letters | Ennepe-Ruhr-Kreis | Nordrhein-Westfalen | ja | Abgeleitet von Witten. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 14.11.2012. |
| WIZ | prefix | letters | Werra-Meißner-Kreis | Hessen | ja | Abgeleitet von Witzenhausen. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 16.09.2013. |
| WK | prefix | letters | Landkreis Ostprignitz-Ruppin | Brandenburg | ja | Abgeleitet von Wittstock. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 18.03.2013. |
| WL | prefix | letters | Landkreis Harburg | Niedersachsen | ja | Abgeleitet von Winsen (Luhe). |
| WLG | prefix | letters | Landkreis Vorpommern-Greifswald ohne die Stadt Greifswald | Mecklenburg-Vorpommern | ja | Abgeleitet von Wolgast. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 14.03.2013. |
| WM | prefix | letters | Landkreis Weilheim-Schongau | Bayern | ja | Aktuell vergeben. |
| WMS | prefix | letters | Landkreis Börde | Sachsen-Anhalt | ja | Abgeleitet von Wolmirstedt. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 27.11.2012. |
| WN | prefix | letters | Rems-Murr-Kreis | Baden-Württemberg | ja | Abgeleitet von Waiblingen. |
| WND | prefix | letters | Landkreis St. Wendel | Saarland | ja | Aktuell vergeben. |
| WO | prefix | letters | Stadt Worms | Rheinland-Pfalz | ja | Aktuell vergeben. |
| WOB | prefix | letters | Stadt Wolfsburg | Niedersachsen | ja | Aktuell vergeben. |
| WOH | prefix | letters | Landkreis Kassel | Hessen | ja | Abgeleitet von Wolfhagen. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 02.01.2013. |
| WOL | prefix | letters | Landkreis Freudenstadt / Ortenaukreis | Baden-Württemberg | ja | Abgeleitet von Wolfach. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 31.03.2014. Von mehreren Zulassungsbezirken genutzt. |
| WOR | prefix | letters | Landkreis Bad Tölz-Wolfratshausen / Landkreis München / Landkreis Starnberg | Bayern | ja | Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 10.07.2013. Von mehreren Zulassungsbezirken genutzt. |
| WOS | prefix | letters | Landkreis Freyung-Grafenau | Bayern | ja | Abgeleitet von Wolfstein. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 10.07.2013. |
| WR | prefix | letters | Landkreis Harz | Sachsen-Anhalt | ja | Abgeleitet von Wernigerode. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 27.11.2012. |
| WRN | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | ja | Abgeleitet von Waren. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 18.03.2013. |
| WS | prefix | letters | Landkreis Mühldorf a.Inn / Landkreis Rosenheim | Bayern | ja | Abgeleitet von Wasserburg. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 10.07.2013. Von mehreren Zulassungsbezirken genutzt. |
| WSF | prefix | letters | Burgenlandkreis | Sachsen-Anhalt | ja | Abgeleitet von Weißenfels. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 27.11.2012. |
| WST | prefix | letters | Landkreis Ammerland | Niedersachsen | ja | Abgeleitet von Westerstede. |
| WSW | prefix | letters | Landkreis Görlitz | Sachsen | ja | Abgeleitet von Weißwasser. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 09.11.2012. |
| WT | prefix | letters | Landkreis Waldshut | Baden-Württemberg | ja | Aktuell vergeben. |
| WTL | prefix | letters | Landkreis Osnabrück | Niedersachsen | ja | Abgeleitet von Wittlage. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 11.06.2018. |
| WTM | prefix | letters | Landkreis Wittmund | Niedersachsen | ja | Aktuell vergeben. |
| WÜ | prefix | letters | Stadt Würzburg / Landkreis Würzburg | Bayern | ja | Von Stadt und Landkreis genutzt. |
| WUG | prefix | letters | Landkreis Weißenburg-Gunzenhausen | Bayern | ja | Aktuell vergeben. |
| WÜM | prefix | letters | Landkreis Cham | Bayern | ja | Abgeleitet von Waldmünchen. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 10.07.2013. |
| WUN | prefix | letters | Landkreis Wunsiedel im Fichtelgebirge | Bayern | ja | Aktuell vergeben. |
| WUR | prefix | letters | Landkreis Leipzig | Sachsen | ja | Abgeleitet von Wurzen. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 09.11.2012. |
| WW | prefix | letters | Westerwaldkreis | Rheinland-Pfalz | ja | Aktuell vergeben. |
| WZ | prefix | letters | Lahn-Dill-Kreis | Hessen | ja | Abgeleitet von Wetzlar. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 01.07.2012. |
| WZL | prefix | letters | Landkreis Börde | Sachsen-Anhalt | ja | Abgeleitet von Wanzleben. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 27.11.2012. |
| Z | prefix | letters | Landkreis Zwickau | Sachsen | ja | Aktuell vergeben. |
| ZE | prefix | letters | Landkreis Anhalt-Bitterfeld | Sachsen-Anhalt | ja | Abgeleitet von Zerbst. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 27.11.2012. |
| ZEL | prefix | letters | Landkreis Cochem-Zell | Rheinland-Pfalz | ja | Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 15.11.2012. |
| ZI | prefix | letters | Landkreis Görlitz | Sachsen | ja | Abgeleitet von Zittau. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 09.11.2012. |
| ZIG | prefix | letters | Schwalm-Eder-Kreis | Hessen | ja | Abgeleitet von Ziegenhain. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 16.03.2015. |
| ZP | prefix | letters | Erzgebirgskreis | Sachsen | ja | Abgeleitet von Zschopau. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 09.11.2012. |
| ZR | prefix | letters | Landkreis Greiz | Thüringen | ja | Abgeleitet von Zeulenroda. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 29.11.2012. |
| ZS | prefix | letters | Landkreis Teltow-Fläming | Brandenburg | ja | Abgeleitet von Zossen. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 03.03.2025. |
| ZW | prefix | letters | Stadt Zweibrücken / Landkreis Südwestpfalz | Rheinland-Pfalz | ja | Von Stadt und Landkreis genutzt. |
| ZZ | prefix | letters | Burgenlandkreis | Sachsen-Anhalt | ja | Abgeleitet von Zeitz. Reaktiviertes Altkennzeichen (Kennzeichenliberalisierung), wieder ausgegeben seit 27.11.2012. |
