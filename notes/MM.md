# Myanmar (MM)

## Current system
Registration is handled by the Road Transport Administration Department. Since 1 July 2021, the top line has shown a three-letter regional code, a hyphen and the township number, for example YGN-38. The serial number and vehicle designation follow below. Latin regional codes have been in use since September 2013; from 2013 to 2021 without a township number. There are 15 regional codes: seven regions, seven states and Naypyidaw.

## Dataset
- 15 regional codes, `position: prefix`, `code_type: letters`.
- 330 township codes, ranges according to Wikipedia and the township lists: AYY 1–26, BGO 1–28, CHN 1–9, KYH 1–7, KCN 1–18, KYN 1–7, MGY 1–25, MDY 1–28, MON 1–10, NPW 1–8, RKE 1–17, SGG 1–37, SHN 1–55, TNI 1–10, YGN 1–45. `position: prefix`, `code_type: alphanumeric`.
- `parent_region` of the regional codes is “Myanmar”; for the township codes, it is the region or state.
- Naypyidaw: NPW. OpenVan also mentions NPT; Wikipedia, globallicenseplates and the township lists use NPW.

## List corrections
- BGO was sometimes printed as BG0 in the township lists. The form adopted is BGO.
- MGY-16 Salin: both lists print MGY-15; the sequence number is 16 and the next code is MGY-17.
- AYY-23 Myanaung: both lists print AYY32; the sequence number is 23 and the neighboring codes are AYY-22 and AYY-24.
- SHN-4 appears in the list as ခင်ချို. City Population gives the township of Nawnghkio with နောင်ချို. The identification of the two is not documented; `region_name` repeats the code.

## Not recorded
- Diplomats (CD), United Nations (UN), other international organizations (IO), religious series RLG and hearses HSE.
- Wa State plates, which begin with W and have their own design.
- Series letters and colors of the vehicle class.

## Gaps
- 1999–2013: plates in Burmese script. OpenVan says the region name appeared on the plate. No complete list of the plate characters used at the time could be found.
- The township list of 1 July 2021 is titled as a proposal. The Wikipedia examples and the list of 12 February 2023 agree for the remaining regions. The 2023 list omits Shan and Tanintharyi; for these, only the 2021 list is available.
- YGN-6 Hlaingthaya: divided into East and West since 2020. The plate lists and the Yangon government website give the undivided name. Separate plate codes are lacking.
- YGN-37 Seikkan: Wikipedia mentions its dissolution in 2020. The plate lists and the Yangon government website still give the name.
- Some township names in the plate list differ from the administrative spelling; the differences are given in `notes`.
