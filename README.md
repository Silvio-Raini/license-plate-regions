# License plate regions

Regional codes on vehicle license plates, listed by country, by continent and worldwide.

Primary language: **English**. Translations: [Deutsch](README.de.md), [Français](README.fr.md), [Español](README.es.md).

The fields `code`, `country_code`, `position`, `code_type` and `is_active`, as well as the order of the records, are identical in every language. `region_name`, `parent_region` and `notes` may differ. Country names, German descriptive text and common exonyms for places in Germany, Austria and Switzerland in `region_name` and `parent_region` are localized through a fixed mapping table per language. The same tables translate English descriptive text and generic administrative designations in these fields into French and Spanish, for example `Southern Province` or `Nakuru Registration District`. Local names such as `województwo łódzkie` or `Innlandet` keep the spelling used in the source data. Notes, sources and the explanatory texts are translated, with numbers and dates written in the usual form of each language.

## Contents

This repository contains 250 country and territory packages with a total of 122,277 records. Each package consists of a valid JSON array with the eight data fields, plus notes and sources.

Antarctica is included with `AQ`, `TF`, `GS`, `BV` and `HM`.

Each record keeps these fields:

- `country_code`
- `code`
- `position` (`prefix`, `suffix`, `blue_band_right`, `embedded`)
- `code_type` (`letters`, `numbers`, `alphanumeric`)
- `region_name`
- `parent_region`
- `is_active`
- `notes`

## Structure

- [`data/countries/`](data/countries/) — English JSON files per territory
- [`data/continents/`](data/continents/) — combined JSON per continent
- [`data/world.json`](data/world.json) — worldwide JSON
- [`lists/countries/`](lists/countries/) — English country lists with notes and sources
- [`lists/continents/`](lists/continents/) — English continent lists with notes and sources
- [`lists/world.md`](lists/world.md) — English world list with notes and sources
- [`notes/`](notes/) and [`sources/`](sources/) — English notes and sources
- [`i18n/de/`](i18n/de/), [`i18n/fr/`](i18n/fr/) and [`i18n/es/`](i18n/es/) — German, French and Spanish versions of the records, lists, country notes and sources
- [`i18n/localization/`](i18n/localization/) — fixed mapping tables from the German source values to English, French and Spanish
- [`coverage.json`](coverage.json) — included codes and record counts per territory

## Lists

Every country, continent and world list contains the code table, further information where available, and sources.

## Coverage

Included codes: AD, AE, AF, AG, AI, AL, AM, AO, AQ, AR, AS, AT, AU, AW, AX, AZ, BA, BB, BD, BE, BF, BG, BH, BI, BJ, BL, BM, BN, BO, BQ, BR, BS, BT, BV, BW, BY, BZ, CA, CC, CD, CF, CG, CH, CI, CK, CL, CM, CN, CO, CR, CU, CV, CW, CX, CY, CZ, DE, DJ, DK, DM, DO, DZ, EC, EE, EG, EH, ER, ES, ET, FI, FJ, FK, FM, FO, FR, GA, GB, GD, GE, GF, GG, GH, GI, GL, GM, GN, GP, GQ, GR, GS, GT, GU, GW, GY, HK, HM, HN, HR, HT, HU, ID, IE, IL, IM, IN, IO, IQ, IR, IS, IT, JE, JM, JO, JP, KE, KG, KH, KI, KM, KN, KP, KR, KW, KY, KZ, LA, LB, LC, LI, LK, LR, LS, LT, LU, LV, LY, MA, MC, MD, ME, MF, MG, MH, MK, ML, MM, MN, MO, MP, MQ, MR, MS, MT, MU, MV, MW, MX, MY, MZ, NA, NC, NE, NF, NG, NI, NL, NO, NP, NR, NU, NZ, OM, PA, PE, PF, PG, PH, PK, PL, PM, PN, PR, PS, PT, PW, PY, QA, RE, RO, RS, RU, RW, SA, SB, SC, SD, SE, SG, SH, SI, SJ, SK, SL, SM, SN, SO, SR, SS, ST, SV, SX, SY, SZ, TC, TD, TF, TG, TH, TJ, TK, TL, TM, TN, TO, TR, TT, TV, TW, TZ, UA, UG, UM, US, UY, UZ, VA, VC, VE, VG, VI, VN, VU, WF, WS, XK, YE, YT, ZA, ZM, ZW
