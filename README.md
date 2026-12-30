# License plate regions

Regional codes on vehicle registration plates, listed by country, continent, and worldwide.

Primary language: **English**. Translations: [Deutsch](README.de.md), [Français](README.fr.md), [Español](README.es.md).

Plate codes themselves stay unchanged in every language. Names, notes, sources, and the explanatory texts are translated.

## What is included

This repository contains the completed country packages available at publication: a valid JSON array with the eight dataset fields, plus notes and sources. Continents or countries that were still being researched are omitted and listed under coverage.

Antarctica is included as `AQ`, `TF`, `GS`, `BV`, and `HM`.

Each record keeps these fields:

- `country_code`
- `code`
- `position` (`prefix`, `suffix`, `blue_band_right`, `embedded`)
- `code_type` (`letters`, `numbers`, `alphanumeric`)
- `region_name`
- `parent_region`
- `is_active`
- `notes`

## Layout

- [`data/countries/`](data/countries/) — one JSON file per jurisdiction
- [`data/continents/`](data/continents/) — combined JSON per continent
- [`data/world.json`](data/world.json) — worldwide JSON
- [`lists/countries/`](lists/countries/) — country lists with notes and sources
- [`lists/continents/`](lists/continents/) — continent lists with notes and sources
- [`lists/world.md`](lists/world.md) — world list with notes and sources
- [`notes/`](notes/) and [`sources/`](sources/) — English notes and sources
- [`i18n/de/`](i18n/de/), [`i18n/fr/`](i18n/fr/), [`i18n/es/`](i18n/es/) — German, French, and Spanish translations of data notes, lists, notes, and sources
- [`coverage.json`](coverage.json) — included and missing codes

## Lists

Every country, continent, and world list includes the code table, further information where available, and sources.

## Coverage

Included codes: AD, AE, AF, AG, AI, AL, AM, AO, AQ, AR, AS, AT, AU, AW, AX, AZ, BA, BB, BD, BE, BF, BG, BH, BI, BJ, BL, BM, BN, BO, BQ, BR, BS, BT, BV, BW, BY, BZ, CA, CC, CD, CF, CG, CH, CI, CK, CL, CM, CN, CO, CR, CU, CV, CW, CX, CY, CZ, DE, DJ, DK, DM, DO, DZ, EC, EE, EG, EH, ER, ES, ET, FI, FJ, FK, FM, FO, FR, GA, GB, GD, GE, GG, GH, GI, GL, GM, GN, GQ, GR, GS, GT, GU, GW, GY, HK, HM, HN, HR, HT, HU, ID, IE, IL, IM, IN, IQ, IR, IS, IT, JE, JM, JO, JP, KE, KG, KH, KI, KM, KN, KP, KR, KW, KY, KZ, LA, LB, LC, LI, LK, LR, LS, LT, LU, LV, LY, MA, MC, MD, ME, MF, MG, MH, MK, ML, MM, MN, MO, MP, MR, MS, MT, MU, MV, MW, MX, MY, MZ, NA, NC, NE, NF, NG, NI, NL, NO, NP, NR, NU, NZ, OM, PA, PE, PF, PG, PH, PK, PL, PM, PN, PR, PS, PT, PW, PY, QA, RO, RS, RU, RW, SA, SB, SC, SD, SE, SG, SH, SI, SK, SL, SM, SN, SO, SR, SS, ST, SV, SX, SY, SZ, TC, TD, TF, TG, TH, TJ, TK, TL, TM, TN, TO, TR, TT, TV, TW, TZ, UA, UG, UY, UZ, VA, VC, VE, VG, VI, VN, VU, WF, WS, XK, YE, ZA, ZM, ZW

Not yet included: GF, GP, IO, MQ, RE, SJ, UM, US, YT

The United States file is still incomplete: the JSON exists, but notes and sources are not finished, so `US` is omitted.
