# Régions des plaques d'immatriculation

Codes régionaux sur les plaques d'immatriculation, listés par pays, par continent et pour le monde entier.

Langue principale : **anglais**. Traductions : [English](README.md), [Deutsch](README.de.md), [Español](README.es.md).

Les codes des plaques restent inchangés dans chaque langue. Les noms, notes, sources et textes explicatifs sont traduits.

## Contenu

Ce dépôt contient les lots nationaux achevés au moment de la publication : un tableau JSON valide avec les huit champs, ainsi que les notes et les sources. Les continents ou pays encore en cours de recherche sont omis et indiqués dans la couverture.

L'Antarctique est inclus avec `AQ`, `TF`, `GS`, `BV` et `HM`.

Chaque enregistrement conserve ces champs :

- `country_code`
- `code`
- `position` (`prefix`, `suffix`, `blue_band_right`, `embedded`)
- `code_type` (`letters`, `numbers`, `alphanumeric`)
- `region_name`
- `parent_region`
- `is_active`
- `notes`

## Organisation

- [`data/countries/`](data/countries/) — fichiers JSON anglais par territoire
- [`data/continents/`](data/continents/) — JSON combiné par continent
- [`data/world.json`](data/world.json) — JSON mondial
- [`i18n/fr/`](i18n/fr/) — traduction française des notes de données, listes, notes et sources
- [`coverage.json`](coverage.json) — codes inclus et manquants

Les listes françaises se trouvent dans [`i18n/fr/lists/`](i18n/fr/lists/).

## Listes

Chaque liste par pays, continent et mondiale contient le tableau des codes, des informations complémentaires lorsqu'elles existent, et les sources.

## Couverture

Codes inclus : AD, AE, AF, AG, AI, AL, AM, AO, AQ, AR, AS, AT, AU, AW, AX, AZ, BA, BB, BD, BE, BF, BG, BH, BI, BJ, BL, BM, BN, BO, BQ, BR, BS, BT, BV, BW, BY, BZ, CA, CC, CD, CF, CG, CH, CI, CK, CL, CM, CN, CO, CR, CU, CV, CW, CX, CY, CZ, DE, DJ, DK, DM, DO, DZ, EC, EE, EG, EH, ER, ES, ET, FI, FJ, FK, FM, FO, FR, GA, GB, GD, GE, GG, GH, GI, GL, GM, GN, GQ, GR, GS, GT, GU, GW, GY, HK, HM, HN, HR, HT, HU, ID, IE, IL, IM, IN, IQ, IR, IS, IT, JE, JM, JO, JP, KE, KG, KH, KI, KM, KN, KP, KR, KW, KY, KZ, LA, LB, LC, LI, LK, LR, LS, LT, LU, LV, LY, MA, MC, MD, ME, MF, MG, MH, MK, ML, MM, MN, MO, MP, MR, MS, MT, MU, MV, MW, MX, MY, MZ, NA, NC, NE, NF, NG, NI, NL, NO, NP, NR, NU, NZ, OM, PA, PE, PF, PG, PH, PK, PL, PM, PN, PR, PS, PT, PW, PY, QA, RO, RS, RU, RW, SA, SB, SC, SD, SE, SG, SH, SI, SK, SL, SM, SN, SO, SR, SS, ST, SV, SX, SY, SZ, TC, TD, TF, TG, TH, TJ, TK, TL, TM, TN, TO, TR, TT, TV, TW, TZ, UA, UG, UY, UZ, VA, VC, VE, VG, VI, VN, VU, WF, WS, XK, YE, ZA, ZM, ZW

Pas encore inclus : GF, GP, IO, MQ, RE, SJ, UM, US, YT

Le fichier des États-Unis est encore incomplet : le JSON existe, mais les notes et les sources ne sont pas terminées, donc `US` est omis.
