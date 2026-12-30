# Vereinigte Staaten (US)

Diese Hinweise führen die Forschungsnotizen zu Teil 1 und Teil 2 zusammen. Neue Sachangaben sind nicht ergänzt. Die Datensätze beider Teile stehen gemeinsam in der Länderdatei. Puerto Rico und die Amerikanischen Jungferninseln stehen, wie in Teil 2 vermerkt, in den eigenen Dateien zu `PR` und `VI`.

## Teil 1: Alabama bis Montana und District of Columbia

`country_code` ist durchgehend `US`. Erfasst sind sichtbare Ortsmerkmale: County-Nummern, County-Buchstaben, County-Namen, Municipal-Codes, Troop-Buchstaben und belegte Ausgabestellen-Buchstaben. Nicht erfasst sind Regierungs-, Militär- und Diplomatenkennzeichen sowie Gewichts- und Monatsbuchstaben.

County-Namen als Code stehen in der amtlichen Schreibweise der County-Listen. Die genaue Typografie oder Abkürzung auf jedem Schild wurde nicht County für County geprüft.

### Aktuell mit Ortsmerkmal

- **Alabama:** County-Nummer 1–67 am Anfang. 1 Jefferson, 2 Mobile, 3 Montgomery, 4–67 alphabetisch. Seit 1941, Unterbrechung 1976–1981.
- **Connecticut:** 140 Municipal-Codes auf Municipal-Kennzeichen, nicht auf Standard-Personenwagen.
- **Florida:** County-Name unten, wahlweise statt Sunshine State oder In God We Trust. In Miami-Dade County nicht erhältlich. Historischer Name Dade bis etwa 1994.
- **Georgia:** County-Name unten seit 1971, wahlweise In God We Trust.
- **Hawaii:** erster Buchstabe. H/Z Hawaiʻi, K Kauaʻi, M/L Maui, übrige Buchstaben außer I, O, Q Honolulu.
- **Idaho:** County-Code seit 1945, z. B. 1A Ada, 10B Butte, V Valley.
- **Indiana:** County-Nummer 01–92 in der unteren Ecke.
- **Iowa:** County-Name unten seit 1979.
- **Kansas:** Zwei-Buchstaben-County-Code seit 1951, heute vorgedruckt.
- **Kentucky:** County-Name seit 1927, heute Aufkleber.
- **Michigan:** Sheriff-Kennzeichen mit alphabetischer County-Nummer 1–83. Standard-Personenwagen ohne County-Code.
- **Mississippi:** County-Name unten und Zwei-Buchstaben-Präfix. Der dritte Buchstabe gehört zur Seriennummer.
- **Montana:** County-Nummer 1–56 seit 1934, unverändert. Optionale Schilder ohne County-Code.

### Ohne aktuelles County-Merkmal auf Standardkennzeichen

Alaska, Arizona, Arkansas, California, Colorado, Delaware, District of Columbia, Illinois, Louisiana, Maine, Maryland, Massachusetts, Minnesota, Missouri. Historische Codes stehen im JSON, soweit eine Liste belegt ist. Delaware, District of Columbia, Illinois, Maine, Maryland, Massachusetts, Minnesota und Missouri hatten in den geprüften Quellen keine County-Codes. Alaska: keine Borough-Codes gefunden. District of Columbia zeigt den Jurisdiktionsnamen, keine Unterregionen.

### Historisch zusätzlich erfasst

Arizona County-Codes 1922–1944 und County-Namen 1936–1938; Arkansas 1957–1967; California Ausgabestellen 1929–1933; Colorado 1932–1999; Florida-Nummern 1938–1977; Georgia-Nummern 1957–1970; Hawaii 1940 und ältere Honolulu-Buchstaben; Idaho 1934–1944; Indiana Buchstaben 1950–1962, Nummern 1963–2008, Überlauf 93–99, County-Name auf Aufkleber etwa 1987–1993; Iowa Codes 1922–1984; Kansas-Nummern 1930–1950; Louisiana State-Police-Troop 1964–1996; Michigan 1939–1969; Mississippi Nummern und Buchstaben 1961–1973 sowie Buchstabenblöcke ab 1976.

### Lücken

- Alabama 1976–1981: County auf einem Aufkleber, Wortlaut nicht belegt.
- Arizona 1929 Nummernblöcke ohne Codeliste; 1930–31 Buchstabe oben links ist erfasst; 1945–1946 county-codiert, aber ohne Liste; 1947–1958 nur allaboutlicenseplates.
- Arkansas: Nummernzuordnung stimmt zwischen ShopLicensePlates und allaboutlicenseplates, das Jahr der Umstellung nicht (1961 bzw. 1963).
- California: 1921–1928 nur Nummernblöcke, nicht als Code erfasst. 1930 aus California Highways and Public Works. 1932–1933 nur allaboutlicenseplates. 1934–1940 und spätere Büros nur lückenhaft, deshalb nicht aufgenommen. allaboutlicenseplates schreibt zugleich, California habe nie County-Codes verwendet; die Büro-Buchstaben sind keine County-Codes.
- Colorado: Wikipedia-Tabelle der tatsächlich ausgegebenen Blöcke enthält kein I, O, Q. Ob einzelne I/O-Kombinationen ab Juli 1992 vorkamen, ist nicht gesondert gelistet.
- Iowa 1922–1927 nur allaboutlicenseplates. Die Wikipedia-County-Liste behauptet, die alphabetische Nummer habe schon 1922–1978 gegolten; die Kennzeichen-Tabelle widerspricht dem für die frühen Jahre. Iowa-Buchstabenblöcke 1985–1996 nicht aufgenommen, weil die Sammlerlisten widersprüchlich sind.
- Michigan 1933–1939 Nummernblöcke ohne vollständige Zuordnung, außer den Buchstabencodes 1939. 1979–1982 Serien countyweise, ohne Codeliste. Wikipedia 1942–1943 Macomb als HJ-HH; verwendet wurde die allabout-Spanne.
- Mississippi: Buchstabenzuordnung 1963–1968 nur allaboutlicenseplates. Die Wikipedia-Blocktabelle ist als unvollständig markiert; die Spalte 2018–heute nennt alle 82 Counties.
- Kentucky: sichtbares Merkmal ist der County-Name. Eine aufgedruckte County-Nummer ist nicht belegt.
- Louisiana vor 1964: Ausgabe in Büroblöcken, sichtbarer Code nicht belegt.
- Genaue Schilderschreibweise der County-Namen in Florida, Georgia, Iowa, Kentucky und Mississippi nicht einzeln geprüft.

## Teil 2: Nebraska bis Wyoming

Stand der Daten: 30. Dezember 2026. 26 043 Einträge, davon 729 aktiv und 25 314 historisch.

Staaten ohne eigenen Eintrag in der JSON-Datei haben weder aktuelle noch historisch belegte County-Codes auf Standardschildern. Das gilt für North Dakota, Oregon, Pennsylvania, Rhode Island, South Carolina, Utah, Vermont, Virginia, West Virginia und Wisconsin. West Virginia codiert den Ablaufmonat, nicht den County. Wisconsin codierte früher Gewichtsklassen.

### Aktuelle Systeme

- **Nebraska:** County-Nummer vor dem Bindestrich in 90 Counties. Douglas (1), Lancaster (2) und Sarpy (59) nutzen seit 2002 das Format ABC 123. Dieselben Nummern bleiben auf County-Message-Plates aktiv.
- **Wyoming:** County-Nummer 1–23 am linken Rand, weiter vergeben. 99 ist ein Mietwagenkennzeichen und nicht aufgenommen.
- **South Dakota:** County-Nummer seit 1987, Schema von 1956. 66 aktive Nummern. Washabaugh (66) endete 1983.
- **Ohio:** County-Name auf dem unteren Aufkleber ist die Regel. Die Nummer 01–88 bleibt auf Wunsch und auf Sonderschildern erhältlich. Beide Formen sind aktiv.
- **Tennessee:** County-Name auf dem unteren Aufkleber, aktuell.
- **Texas:** County-Name auf dem Zulassungsaufkleber, nicht in der Schildserie. 254 Counties. Beim Pkw sitzt der Aufkleber an der Windschutzscheibe, sonst auf dem hinteren Kennzeichen.
- **New Jersey:** Standardschilder seit 1959 ohne Countycode. Der erste Buchstabe der Courtesy-Plates ist weiter ein Countycode.
- **North Carolina:** Sonderserie OBX für Dare County seit 1999.

### Historische Systeme

- Nebraska: 1951 Buchstabencodes, danach wieder Nummern. Später gestapelte County-Nummern: 5/9 für Sarpy (ab der Basis 1972–75 bis 2001) und 2/1 für Scotts Bluff (nur 1976–83).
- Nevada 1954–1981, New Hampshire 1949–1979, Washington 1935–1981: Buchstabencodes, Bereiche ausgeschrieben.
- New Jersey 1926–1938 Einzelbuchstaben, 1939–1958 Zweibuchstabenblöcke.
- New Mexico: Nummern 1947–1974, danach County-Name auf dem oberen Aufkleber bis nach 1996. Cibola entstand erst 1981.
- New York: County steckte 1922–1970 in zugeteilten Serien mit vielen Ausnahmen. Ausgeschrieben ist die Erstzuteilung 1973.
- Oklahoma: Nummern 1940–1962, zwei Buchstaben 1963–1982, drei Buchstaben bis 2009, County-Kürzel auf dem Monatsaufkleber bis 2024. 1939 waren Serienblöcke nach County und Zweigstelle vergeben.
- Tennessee: County-Nummern 1939–1965 und 1971–1988, dazwischen County-Name auf dem Aufkleber.
- South Dakota: Nummern 1925–1955, Buchstaben 1976–1980, County-Name auf dem oberen Aufkleber 1981–1986.

### Sonderfälle

- Dieselbe Nummer kann in Oklahoma, Tennessee und South Dakota je nach Zeitraum verschiedene Counties meinen. Jeder Zeitraum steht in `notes`.
- New Jersey 1939: allaboutlicenseplates und die Moini-Liste weichen bei mehreren Blockgrenzen ab. Beide Zuordnungen sind aufgenommen und in `notes` gekennzeichnet.
- South Dakota: Wikipedia führt Shannon / Oglala Lakota. allaboutlicenseplates datiert die Umbenennung auf 2023 und nennt Zusatzcodes HG, LC und UO für 1976–1980.
- Oklahoma-Aufkleber: Laut Wikipedia standen County-Kürzel ab 2010 auf dem Aufkleber; seit 2024 werden sie nicht mehr ausgegeben. allaboutlicenseplates datiert die Aufkleber ab 2011. `is_active` ist false, weil die Kürzel nicht mehr neu ausgegeben werden.
- Tennessee: Wikipedia datiert die späteren Nummernblöcke 1976–1983 und 1983–1988, allaboutlicenseplates 1977–1983 und 1984–1988. Die Nummern selbst stimmen überein; verwendet sind die Wikipedia-Jahre.
- New York: CTT steht in der Wikipedia-Tabelle sowohl bei Cattaraugus als auch bei St. Lawrence.

### Lücken

- New York vor 1973: keine vollständige County-Serienliste abgerufen. allaboutlicenseplates nennt unzählige Ausnahmen und nur Beispielzuteilungen.
- Oklahoma 1981–2009: Sternchen- und Doppelsternchen-Angaben der Wikipedia-Tabelle (`AI*`, `Q**`, `I**`, `T**`) sind nicht ausgeschrieben, weil die Tabelle das Sternchen nicht definiert. Ausgeschrieben sind die Zweibuchstabencodes, die mit „…“ bezeichnete Anhängung eines weiteren Buchstabens und ausdrücklich genannte Bereiche.
- Oklahoma 1939: Oklahoma County, Osage, Washington, Nowata und Rogers nutzten gemischte Serien mit Ziffern, keine reinen Zweibuchstabenpräfixe. Diese Blöcke sind nicht als Codes aufgenommen.
- New Mexico und South Dakota: der genaue Aufdruck des County-Namens auf dem Aufkleber (mit oder ohne „County“) ist nicht aus einem Schildfoto belegt. Aufgenommen ist der County-Name.
- Virginia: die abgerufene Typcodeliste nennt unter anderem CH für Chesterfield County und CK für Chesapeake City. Das ist eine Sonderschildliste, kein vollständiges County-System, und deshalb nicht als County-Codes übernommen.
- Wisconsin: Stammeskennzeichen, darunter Menominee, sind keine County-Codes der Standardserie. Eine vollständige Stammesliste wurde nicht übernommen.
- South Dakota: Armstrong County und Washington County hatten keine eigenen Nummern; ihre Kennzeichen wurden aus anderen Counties ausgegeben. allaboutlicenseplates nennt außerdem ungeklärte Codes BB, MB, MF, MG, MK und MM.
- Ohio vor 1983: Serien wurden countyweise in Blöcken vergeben, ohne abgerufene Blockliste.
