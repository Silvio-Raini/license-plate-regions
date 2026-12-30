# Myanmar (Burma) (MM)

## Current system
Registration by the Road Transport Administration Department. As of July 1, 2021, the top line includes a three-letter region code, a hyphen and the township number, for example YGN-38, followed by serial number and vehicle designation. Latin region codes have been valid since September 2013; from 2013 to 2021 without township number. There are 15 region codes: seven regions, seven states and Naypyidaw.

## Dataset
- 15 region codes, `position: prefix`, `code_type: letters`.
- 330 township codes, ranges according to Wikipedia and the township lists: AYY 1–26, BGO 1–28, CHN 1–9, KYH 1–7, KCN 1–18, KYN 1–7, MGY 1–25, MDY 1–28, MON 1–10, NPW 1–8, RKE 1–17, SGG 1–37, SHN 1–55, TNI 1–10, YGN 1–45. `position: prefix`, `code_type: alphanumeric`.
- `parent_region` of the region codes is "Myanmar"; for the township codes, the region or the state.
- Naypyidaw: NPW. OpenVan also names NPT; Wikipedia, globallicenseplates and the township lists use NPW.

## List corrections
- BGO was sometimes printed as BG0 in the township lists. BGO is adopted.
- MGY-16 Salin: both lists print MGY-15; the atomic number is 16, the nearest code MGY-17.
- AYY-23 Myanaung: both lists print AYY32; the atomic number is 23, the neighbors are AYY-22 and AYY-24.
- SHN-4 appears in the list as ခင်ချို. City Population names the township Nawnghkio with နောင်ချို. The identification is not documented; `region_name` repeats the code.

## Not recorded
- Diplomats (CD), UN, IO, religious series RLG and hearses HSE.
- Wa-State signs that start with W and have their own design.
- serial letters and colors of the vehicle class.

## Gaps
- 1999–2013: plates in Burmese script. OpenVan says the region name was on the plate. A complete list of the plate characters of that time could not be found.
- The township list of 1.7.2021 is headed as a proposal. The Wikipedia examples and the list of 12.2.2023 agree for the remaining regions. The 2023 list omits Shan and Tanintharyi; for these only the 2021 list exists.
- YGN-6 Hlaingthaya: split into East and West since 2020. The plate lists and the Yangon government website use the undivided name. Separate plate codes are missing.
- YGN-37 Seikkan: Wikipedia calls the 2020 resolution, and the plate lists and the Yangon government site continue the name.
- Some township names differ from the administrative spelling in the plate list; the deviations are in `notes`.
