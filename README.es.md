# Regiones de las placas de matrícula

Códigos regionales de las placas de matrícula de vehículos, enumerados por país, por continente y a escala mundial.

Idioma principal: **inglés**. Traducciones: [English](README.md), [Deutsch](README.de.md), [Français](README.fr.md).

Los campos `code`, `country_code`, `position`, `code_type` e `is_active`, así como el orden de los registros, son idénticos en todos los idiomas. `region_name`, `parent_region` y `notes` pueden variar. En `region_name` y `parent_region`, los nombres de países, los textos descriptivos en alemán y los exónimos habituales de lugares de Alemania, Austria y Suiza se localizan mediante una tabla de correspondencias fija por idioma. Las mismas tablas traducen al francés y al español los textos descriptivos y las denominaciones administrativas genéricas en inglés de estos campos, por ejemplo `Southern Province` o `Nakuru Registration District`. Los nombres locales como `województwo łódzkie` o `Innlandet` conservan la grafía de los datos de origen. Las notas, las fuentes y los textos explicativos están traducidos, con los números y las fechas escritos según el uso de cada idioma.

## Contenido

Este repositorio contiene 250 paquetes de países y territorios con un total de 122.277 registros. Cada paquete consta de un array JSON válido con los ocho campos de datos, además de notas y fuentes.

La Antártida está incluida con `AQ`, `TF`, `GS`, `BV` y `HM`.

Cada registro conserva estos campos:

- `country_code`
- `code`
- `position` (`prefix`, `suffix`, `blue_band_right`, `embedded`)
- `code_type` (`letters`, `numbers`, `alphanumeric`)
- `region_name`
- `parent_region`
- `is_active`
- `notes`

## Estructura

- [`data/countries/`](data/countries/) — archivos JSON en inglés por territorio
- [`data/continents/`](data/continents/) — JSON combinado por continente
- [`data/world.json`](data/world.json) — JSON mundial
- [`lists/countries/`](lists/countries/) — listas por país en inglés, con notas y fuentes
- [`lists/continents/`](lists/continents/) — listas por continente en inglés, con notas y fuentes
- [`lists/world.md`](lists/world.md) — lista mundial en inglés, con notas y fuentes
- [`notes/`](notes/) y [`sources/`](sources/) — notas y fuentes en inglés
- [`i18n/es/`](i18n/es/) — versión en español de los registros, las listas, las notas por país y las fuentes
- [`i18n/localization/`](i18n/localization/) — tablas de correspondencias fijas de los valores de origen en alemán al inglés, al francés y al español
- [`coverage.json`](coverage.json) — códigos incluidos y número de registros por territorio

## Listas

Cada lista por país, por continente y mundial contiene la tabla de códigos, información adicional cuando la hay y las fuentes.

## Cobertura

Códigos incluidos: AD, AE, AF, AG, AI, AL, AM, AO, AQ, AR, AS, AT, AU, AW, AX, AZ, BA, BB, BD, BE, BF, BG, BH, BI, BJ, BL, BM, BN, BO, BQ, BR, BS, BT, BV, BW, BY, BZ, CA, CC, CD, CF, CG, CH, CI, CK, CL, CM, CN, CO, CR, CU, CV, CW, CX, CY, CZ, DE, DJ, DK, DM, DO, DZ, EC, EE, EG, EH, ER, ES, ET, FI, FJ, FK, FM, FO, FR, GA, GB, GD, GE, GF, GG, GH, GI, GL, GM, GN, GP, GQ, GR, GS, GT, GU, GW, GY, HK, HM, HN, HR, HT, HU, ID, IE, IL, IM, IN, IO, IQ, IR, IS, IT, JE, JM, JO, JP, KE, KG, KH, KI, KM, KN, KP, KR, KW, KY, KZ, LA, LB, LC, LI, LK, LR, LS, LT, LU, LV, LY, MA, MC, MD, ME, MF, MG, MH, MK, ML, MM, MN, MO, MP, MQ, MR, MS, MT, MU, MV, MW, MX, MY, MZ, NA, NC, NE, NF, NG, NI, NL, NO, NP, NR, NU, NZ, OM, PA, PE, PF, PG, PH, PK, PL, PM, PN, PR, PS, PT, PW, PY, QA, RE, RO, RS, RU, RW, SA, SB, SC, SD, SE, SG, SH, SI, SJ, SK, SL, SM, SN, SO, SR, SS, ST, SV, SX, SY, SZ, TC, TD, TF, TG, TH, TJ, TK, TL, TM, TN, TO, TR, TT, TV, TW, TZ, UA, UG, UM, US, UY, UZ, VA, VC, VE, VG, VI, VN, VU, WF, WS, XK, YE, YT, ZA, ZM, ZW
