# Régions des plaques d'immatriculation

Codes régionaux figurant sur les plaques d'immatriculation, répertoriés par pays, par continent et à l'échelle mondiale.

Langue principale : **anglais**. Traductions : [English](README.md), [Deutsch](README.de.md), [Español](README.es.md).

Les champs `code`, `country_code`, `position`, `code_type` et `is_active`, ainsi que l'ordre des entrées, sont identiques dans toutes les langues. `region_name`, `parent_region` et `notes` peuvent différer. Dans `region_name` et `parent_region`, les noms de pays, les textes descriptifs en allemand et les exonymes usuels des lieux d'Allemagne, d'Autriche et de Suisse sont localisés au moyen d'une table de correspondance fixe par langue. Les mêmes tables traduisent en français et en espagnol les textes descriptifs et les désignations administratives génériques en anglais présents dans ces champs, par exemple `Southern Province` ou `Nakuru Registration District`. Les noms locaux tels que `województwo łódzkie` ou `Innlandet` conservent la graphie des données sources. Les notes, les sources et les textes explicatifs sont traduits ; les nombres et les dates suivent l'usage de chaque langue.

## Contenu

Ce dépôt contient 250 ensembles consacrés à des pays et territoires, soit 122 277 entrées au total. Chaque ensemble se compose d'un tableau JSON valide comportant les huit champs de données, ainsi que de notes et de sources.

L'Antarctique est inclus avec `AQ`, `TF`, `GS`, `BV` et `HM`.

Chaque entrée conserve les champs suivants :

- `country_code`
- `code`
- `position` (`prefix`, `suffix`, `blue_band_right`, `embedded`)
- `code_type` (`letters`, `numbers`, `alphanumeric`)
- `region_name`
- `parent_region`
- `is_active`
- `notes`

## Structure

- [`data/countries/`](data/countries/) — fichiers JSON en anglais pour chaque territoire
- [`data/continents/`](data/continents/) — JSON regroupé par continent
- [`data/world.json`](data/world.json) — JSON mondial
- [`lists/countries/`](lists/countries/) — listes par pays en anglais, avec notes et sources
- [`lists/continents/`](lists/continents/) — listes par continent en anglais, avec notes et sources
- [`lists/world.md`](lists/world.md) — liste mondiale en anglais, avec notes et sources
- [`notes/`](notes/) et [`sources/`](sources/) — notes et sources en anglais
- [`i18n/fr/`](i18n/fr/) — version française des entrées, des listes, des notes par pays et des sources
- [`i18n/localization/`](i18n/localization/) — tables de correspondance fixes entre les valeurs sources allemandes et l'anglais, le français et l'espagnol
- [`coverage.json`](coverage.json) — codes inclus et nombre d'entrées par territoire

## Listes

Chaque liste par pays, par continent ou mondiale contient le tableau des codes, des informations complémentaires lorsqu'elles existent, ainsi que les sources.

## Couverture

Codes inclus : AD, AE, AF, AG, AI, AL, AM, AO, AQ, AR, AS, AT, AU, AW, AX, AZ, BA, BB, BD, BE, BF, BG, BH, BI, BJ, BL, BM, BN, BO, BQ, BR, BS, BT, BV, BW, BY, BZ, CA, CC, CD, CF, CG, CH, CI, CK, CL, CM, CN, CO, CR, CU, CV, CW, CX, CY, CZ, DE, DJ, DK, DM, DO, DZ, EC, EE, EG, EH, ER, ES, ET, FI, FJ, FK, FM, FO, FR, GA, GB, GD, GE, GF, GG, GH, GI, GL, GM, GN, GP, GQ, GR, GS, GT, GU, GW, GY, HK, HM, HN, HR, HT, HU, ID, IE, IL, IM, IN, IO, IQ, IR, IS, IT, JE, JM, JO, JP, KE, KG, KH, KI, KM, KN, KP, KR, KW, KY, KZ, LA, LB, LC, LI, LK, LR, LS, LT, LU, LV, LY, MA, MC, MD, ME, MF, MG, MH, MK, ML, MM, MN, MO, MP, MQ, MR, MS, MT, MU, MV, MW, MX, MY, MZ, NA, NC, NE, NF, NG, NI, NL, NO, NP, NR, NU, NZ, OM, PA, PE, PF, PG, PH, PK, PL, PM, PN, PR, PS, PT, PW, PY, QA, RE, RO, RS, RU, RW, SA, SB, SC, SD, SE, SG, SH, SI, SJ, SK, SL, SM, SN, SO, SR, SS, ST, SV, SX, SY, SZ, TC, TD, TF, TG, TH, TJ, TK, TL, TM, TN, TO, TR, TT, TV, TW, TZ, UA, UG, UM, US, UY, UZ, VA, VC, VE, VG, VI, VN, VU, WF, WS, XK, YE, YT, ZA, ZM, ZW
