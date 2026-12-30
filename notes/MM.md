# Myanmar (Burma) (MM)

## Current system
Approval by the Road Transport Administration Department. As of July 1, 2021, the top line includes a three-letter region code, a hyphen and the township number, for example YGN-38, followed by serial number and vehicle designation. Latin region codes have been valid since September 2013; from 2013 to 2021 without township number. There are 15 region codes: seven regions, seven states and Naypyidaw.

## Dataset
- 15 region codes, `position: prefix`, `code_type: letters`.
- BYG 1–26, BGO 1–28, CHN 1–9, KYH 1–7, KCN 1–18, KN 1–7, MGY 1–25, MDY 1–28, MON 1–10, NPW 1–8, RKE 1–17, SGG 1–37, SHN 1–55, TNI 1–10, YGN 1–45. `position: prefix`, `code_type: alphanumeric`.
- `parent_region` of the region codes is "Myanmar"; for the township codes, the region or the state.
- Naypyidaw: NPW. OpenVan also names NPT; Wikipedia, globallicenseplates and the township lists use NPW.

## s ## List corrections
- BGO was printed in the township lists partly as BG0.
- MGY-16 Salin: both lists print MGY-15; the atomic number is 16, the nearest code MGY-17.
- AYY-23 Myanaung: both lists print AYY32; the atomic number is 23, the neighbors are AYY-22 and AYY-24.
- SHN-4 is listed as <0xE1><0x80><0x81><0xE1><0x80><0x84><0xE1><0x80><0xBA><0xE1><0x80><0x81><0xE1><0x80><0xBB><0xE1><0x80><0xAD><0xE1><0x80><0xAF>. City Population refers to the township Nawnghkio as <0xE1><0x80><0x94><0xE1><0x80><0xB1><0xE1><0x80><0xAC><0xE1><0x80><0x84><0xE1><0x80><0xBA><0xE1><0x80><0x81><0xE1><0x80><0xBB><0xE1><0x80><0xAD><0xE1><0x80><0xAF>. The equivalence is not proven; `region_name` repeats the code.

## Not recorded
- Diplomats (CD), UN, IO, religious series RLG and hearses HSE.
- Wa-State signs that start with W and have their own design.
- serial letters and colors of the vehicle class.

## Gaps
- Discovery - 1999-2013: Burmese script signs. OpenVan says the region name was on the sign.
- The Township List dated July 1, 2021 is titled as a proposal; the Wikipedia examples and the list dated March 12, 20023 are the same for the other regions; the 2023 list omits Shan and Tanintharyi; there is only the 2021 list.
- YGN-6 Hlaingthaya: divided in East and West since 2020. The sign lists and the Yangon government site have the undivided name.
- YGN-37 Seikkan: Wikipedia calls the 2020 resolution, and the sign lists and the Yangon government site continue the name.
- Some township names differ from the administrative spelling in the sign list; the deviations are in `notes`.
