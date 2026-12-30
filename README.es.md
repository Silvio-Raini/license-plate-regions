# Regiones de matrículas

Códigos regionales en las matrículas de vehículos, listados por país, continente y a escala mundial.

Idioma principal: **inglés**. Traducciones: [English](README.md), [Deutsch](README.de.md), [Français](README.fr.md).

Los códigos de las matrículas permanecen iguales en todos los idiomas. Los nombres, notas, fuentes y textos explicativos están traducidos.

## Contenido

Este repositorio contiene los paquetes nacionales terminados en el momento de la publicación: un arreglo JSON válido con los ocho campos, además de notas y fuentes. Los continentes o países que aún se estaban investigando se omiten y figuran en la cobertura.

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

- [`data/countries/`](data/countries/) — archivos JSON en inglés por jurisdicción
- [`data/continents/`](data/continents/) — JSON combinado por continente
- [`data/world.json`](data/world.json) — JSON mundial
- [`i18n/es/`](i18n/es/) — traducción al español de las notas de datos, listas, notas y fuentes
- [`coverage.json`](coverage.json) — códigos incluidos y faltantes

Las listas en español están en [`i18n/es/lists/`](i18n/es/lists/).

## Listas

Cada lista por país, continente y mundial incluye la tabla de códigos, información adicional cuando existe y las fuentes.

## Cobertura

Códigos incluidos: AD, AE, AF, AG, AI, AL, AM, AO, AQ, AR, AS, AT, AU, AW, AX, AZ, BA, BB, BD, BE, BF, BG, BH, BI, BJ, BL, BM, BN, BO, BQ, BR, BS, BT, BV, BW, BY, BZ, CA, CC, CD, CF, CG, CH, CI, CK, CL, CM, CN, CO, CR, CU, CV, CW, CX, CY, CZ, DE, DJ, DK, DM, DO, DZ, EC, EE, EG, EH, ER, ES, ET, FI, FJ, FK, FM, FO, FR, GA, GB, GD, GE, GG, GH, GI, GL, GM, GN, GQ, GR, GS, GT, GU, GW, GY, HK, HM, HN, HR, HT, HU, ID, IE, IL, IM, IN, IQ, IR, IS, IT, JE, JM, JO, JP, KE, KG, KH, KI, KM, KN, KP, KR, KW, KY, KZ, LA, LB, LC, LI, LK, LR, LS, LT, LU, LV, LY, MA, MC, MD, ME, MF, MG, MH, MK, ML, MM, MN, MO, MP, MR, MS, MT, MU, MV, MW, MX, MY, MZ, NA, NC, NE, NF, NG, NI, NL, NO, NP, NR, NU, NZ, OM, PA, PE, PF, PG, PH, PK, PL, PM, PN, PR, PS, PT, PW, PY, QA, RO, RS, RU, RW, SA, SB, SC, SD, SE, SG, SH, SI, SK, SL, SM, SN, SO, SR, SS, ST, SV, SX, SY, SZ, TC, TD, TF, TG, TH, TJ, TK, TL, TM, TN, TO, TR, TT, TV, TW, TZ, UA, UG, UY, UZ, VA, VC, VE, VG, VI, VN, VU, WF, WS, XK, YE, ZA, ZM, ZW

Aún no incluidos: GF, GP, IO, MQ, RE, SJ, UM, US, YT

El archivo de Estados Unidos sigue incompleto: el JSON existe, pero las notas y las fuentes no están terminadas, por eso se omite `US`.
