# Kennzeichenregionen

Regionale Codes auf Kfz-Kennzeichen, gelistet nach Land, Kontinent und weltweit.

Hauptsprache: **Englisch**. Übersetzungen: [English](README.md), [Français](README.fr.md), [Español](README.es.md).

Die Felder `code`, `country_code`, `position`, `code_type` und `is_active` sowie die Reihenfolge der Datensätze sind in jeder Sprache identisch. `region_name`, `parent_region` und `notes` dürfen abweichen. Ländernamen, deutsche beschreibende Texte und gängige Exonyme für Orte in Deutschland, Österreich und der Schweiz in `region_name` und `parent_region` werden über eine feste Zuordnungstabelle je Sprache lokalisiert. Dieselben Tabellen übersetzen englische beschreibende Texte und allgemeine Verwaltungsbezeichnungen in diesen Feldern ins Französische und Spanische, etwa `Southern Province` oder `Nakuru Registration District`. Ortsübliche Namen wie `województwo łódzkie` oder `Innlandet` behalten die Schreibweise der Quelldaten. Hinweise, Quellen und die erklärenden Texte sind übersetzt; Zahlen und Datumsangaben stehen in der jeweils sprachüblichen Form.

## Inhalt

Dieses Repository enthält 250 Länder- und Gebietspakete mit insgesamt 122.277 Einträgen. Jedes Paket besteht aus einem gültigen JSON-Array mit den acht Datenfeldern sowie Hinweisen und Quellen.

Die Antarktis ist mit `AQ`, `TF`, `GS`, `BV` und `HM` enthalten.

Jeder Datensatz behält diese Felder:

- `country_code`
- `code`
- `position` (`prefix`, `suffix`, `blue_band_right`, `embedded`)
- `code_type` (`letters`, `numbers`, `alphanumeric`)
- `region_name`
- `parent_region`
- `is_active`
- `notes`

## Aufbau

- [`data/countries/`](data/countries/) — englische JSON-Dateien je Gebiet
- [`data/continents/`](data/continents/) — zusammengeführtes JSON je Kontinent
- [`data/world.json`](data/world.json) — weltweites JSON
- [`lists/countries/`](lists/countries/) — englische Länderlisten mit Hinweisen und Quellen
- [`lists/continents/`](lists/continents/) — englische Kontinentlisten mit Hinweisen und Quellen
- [`lists/world.md`](lists/world.md) — englische Weltliste mit Hinweisen und Quellen
- [`notes/`](notes/) und [`sources/`](sources/) — englische Hinweise und Quellen
- [`i18n/de/`](i18n/de/) — deutsche Fassung der Datensätze, Listen, Notizen und Quellen
- [`i18n/localization/`](i18n/localization/) — feste Zuordnungstabellen von den deutschen Quellwerten ins Englische, Französische und Spanische
- [`coverage.json`](coverage.json) — enthaltene Codes und Eintragszahlen je Gebiet

## Listen

Jede Länder-, Kontinent- und Weltliste enthält die Codetabelle, weitere Informationen soweit vorhanden und Quellen.

## Abdeckung

Enthaltene Codes: AD, AE, AF, AG, AI, AL, AM, AO, AQ, AR, AS, AT, AU, AW, AX, AZ, BA, BB, BD, BE, BF, BG, BH, BI, BJ, BL, BM, BN, BO, BQ, BR, BS, BT, BV, BW, BY, BZ, CA, CC, CD, CF, CG, CH, CI, CK, CL, CM, CN, CO, CR, CU, CV, CW, CX, CY, CZ, DE, DJ, DK, DM, DO, DZ, EC, EE, EG, EH, ER, ES, ET, FI, FJ, FK, FM, FO, FR, GA, GB, GD, GE, GF, GG, GH, GI, GL, GM, GN, GP, GQ, GR, GS, GT, GU, GW, GY, HK, HM, HN, HR, HT, HU, ID, IE, IL, IM, IN, IO, IQ, IR, IS, IT, JE, JM, JO, JP, KE, KG, KH, KI, KM, KN, KP, KR, KW, KY, KZ, LA, LB, LC, LI, LK, LR, LS, LT, LU, LV, LY, MA, MC, MD, ME, MF, MG, MH, MK, ML, MM, MN, MO, MP, MQ, MR, MS, MT, MU, MV, MW, MX, MY, MZ, NA, NC, NE, NF, NG, NI, NL, NO, NP, NR, NU, NZ, OM, PA, PE, PF, PG, PH, PK, PL, PM, PN, PR, PS, PT, PW, PY, QA, RE, RO, RS, RU, RW, SA, SB, SC, SD, SE, SG, SH, SI, SJ, SK, SL, SM, SN, SO, SR, SS, ST, SV, SX, SY, SZ, TC, TD, TF, TG, TH, TJ, TK, TL, TM, TN, TO, TR, TT, TV, TW, TZ, UA, UG, UM, US, UY, UZ, VA, VC, VE, VG, VI, VN, VU, WF, WS, XK, YE, YT, ZA, ZM, ZW
