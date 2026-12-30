# Kennzeichenregionen

Regionale Codes auf Kfz-Kennzeichen, gelistet nach Land, Kontinent und weltweit.

Hauptsprache: **Englisch**. Übersetzungen: [English](README.md), [Français](README.fr.md), [Español](README.es.md).

Die Kennzeichencodes selbst bleiben in jeder Sprache unverändert. Namen, Hinweise, Quellen und die erklärenden Texte sind übersetzt.

## Inhalt

Dieses Repository enthält die zum Veröffentlichungszeitpunkt abgeschlossenen Länderpakete: ein gültiges JSON-Array mit den acht Datenfeldern sowie Hinweise und Quellen. Kontinente oder Länder, die noch recherchiert wurden, fehlen und stehen unter Abdeckung.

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
- [`i18n/de/`](i18n/de/) — deutsche Übersetzung von Datenhinweisen, Listen, Notizen und Quellen
- [`coverage.json`](coverage.json) — enthaltene und fehlende Codes

## Listen

Jede Länder-, Kontinent- und Weltliste enthält die Codetabelle, weitere Informationen soweit vorhanden und Quellen.

## Abdeckung

Enthaltene Codes: AD, AE, AF, AG, AI, AL, AM, AO, AQ, AR, AS, AT, AU, AW, AX, AZ, BA, BB, BD, BE, BF, BG, BH, BI, BJ, BL, BM, BN, BO, BQ, BR, BS, BT, BV, BW, BY, BZ, CA, CC, CD, CF, CG, CH, CI, CK, CL, CM, CN, CO, CR, CU, CV, CW, CX, CY, CZ, DE, DJ, DK, DM, DO, DZ, EC, EE, EG, EH, ER, ES, ET, FI, FJ, FK, FM, FO, FR, GA, GB, GD, GE, GG, GH, GI, GL, GM, GN, GQ, GR, GS, GT, GU, GW, GY, HK, HM, HN, HR, HT, HU, ID, IE, IL, IM, IN, IQ, IR, IS, IT, JE, JM, JO, JP, KE, KG, KH, KI, KM, KN, KP, KR, KW, KY, KZ, LA, LB, LC, LI, LK, LR, LS, LT, LU, LV, LY, MA, MC, MD, ME, MF, MG, MH, MK, ML, MM, MN, MO, MP, MR, MS, MT, MU, MV, MW, MX, MY, MZ, NA, NC, NE, NF, NG, NI, NL, NO, NP, NR, NU, NZ, OM, PA, PE, PF, PG, PH, PK, PL, PM, PN, PR, PS, PT, PW, PY, QA, RO, RS, RU, RW, SA, SB, SC, SD, SE, SG, SH, SI, SK, SL, SM, SN, SO, SR, SS, ST, SV, SX, SY, SZ, TC, TD, TF, TG, TH, TJ, TK, TL, TM, TN, TO, TR, TT, TV, TW, TZ, UA, UG, UY, UZ, VA, VC, VE, VG, VI, VN, VU, WF, WS, XK, YE, ZA, ZM, ZW

Noch nicht enthalten: GF, GP, IO, MQ, RE, SJ, UM, US, YT

Die Datei der Vereinigten Staaten ist noch unvollständig: Das JSON liegt vor, Hinweise und Quellen fehlen noch, deshalb ist `US` nicht aufgenommen.
