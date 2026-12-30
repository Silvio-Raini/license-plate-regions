# Poland (PL)

- Continent: Europe
- Records: 1094 (703 active, 391 inactive)
- Data: [`PL.json`](../../data/countries/PL.json)
- Notes: [`PL.md`](../../notes/PL.md)
- Sources: [`PL.md`](../../sources/PL.md)

## Further information

# Poland (PL)

**Current:** The first two or three characters indicate Voivodeship (1st letter) and Powiat or independent city. The legal basis is Appendix 13 of the Dz.U regulation. 2024 pos. 1709 with the changes 2025 poz. 939 and 2026 pos. 891. Reduced license plates only have the voivodeship letter, individual and temporary license plates have the letter plus number (0-9).

**Contents:** Voivodeship letters, letter-digit codes, all powiat codes (380 powiats), STY, NOG, DB (expired) and the codes of the 1976-2000 system (`Polen` as parent region).

**About the rule for `is_active`:** The main letter with the first code of a county as well as other codes for which wptr.pl produces an output are active. The remaining codes assigned in the regulation (especially with the second voivodeship letter) are in reserve with `false`. This is my own interpretation. LVB, ICZ, JNT, MGN, MKA and MOS are active, created at wptr.pl, but still without a recorded plate.

**Special cases:**
- Codes from different eras appear twice (e.g. PL: Płock until 2000, today Leszno).
- Warsaw has many W codes; the city districts are in `notes`.
- The English Wikipedia names XD, VW, MO, YZ, IK, JR, AE for cities. wptr.pl does not show any output (apparently related to reduced panels), therefore listed as a reserve.

**Gaps:**
- Systems before 1976 (including 1956–1976, invalid since 1983) are missing.
- Temporary codes from 1976 (letter + number) are missing.
- Combinations that were never used in 1976 (BS, CO, EB, GR, KF, KY, PE, TE, TW, SB, SF, SO, ZC, OR, WM, WV) are omitted.
- Service and authority license plates (H…) are excluded as specified.

## Sources

# Sources PL (retrieved 30.12.2026)

- Regulation Dz.U. 2024 pos. 1709, Appendix 13 (official): https://api.sejm.gov.pl/eli/acts/DU/2024/1709/text.html
- Change 2025 pos. 939: https://api.sejm.gov.pl/eli/acts/DU/2025/939/text.pdf
- Change 2026 pos. 891: https://api.sejm.gov.pl/eli/acts/DU/2026/891/text.pdf
- Change 2026 pos. 1582 (Appendix 13 unchanged): https://api.sejm.gov.pl/eli/acts/DU/2026/1582/text.pdf
- https://pl.wikipedia.org/wiki/Tablice_rejestracyjne_w_Polsce
- https://pl.wikipedia.org/wiki/Historyczne_tablice_rejestracyjne_w_Polsce
- https://en.wikipedia.org/wiki/Vehicle_registration_plates_of_Poland
- Issue statuses per code: https://wptr.pl/index.php?dz=praktyka&pdz=numery&sekcja=zo&ps=<Buchstabe>&powiat=1
- https://tvn24.pl/tvnwarszawa/najnowsze/nowe-tablice-rejestracyjne-7172120

## Codes

| Code | Position | Type | Region | Parent region | Active | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| D | prefix | letters | województwo dolnośląskie | Polen | yes | Voivodeship letter (first letter of each license plate); only on reduced plates |
| D0 | prefix | alphanumeric | województwo dolnośląskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| D1 | prefix | alphanumeric | województwo dolnośląskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| D2 | prefix | alphanumeric | województwo dolnośląskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| D3 | prefix | alphanumeric | województwo dolnośląskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| D4 | prefix | alphanumeric | województwo dolnośląskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| D5 | prefix | alphanumeric | województwo dolnośląskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| D6 | prefix | alphanumeric | województwo dolnośląskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| D7 | prefix | alphanumeric | województwo dolnośląskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| D8 | prefix | alphanumeric | województwo dolnośląskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| D9 | prefix | alphanumeric | województwo dolnośląskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| V | prefix | letters | województwo dolnośląskie | Polen | yes | Second voivodeship letter; among other things on reduced plates |
| V0 | prefix | alphanumeric | województwo dolnośląskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| V1 | prefix | alphanumeric | województwo dolnośląskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| V2 | prefix | alphanumeric | województwo dolnośląskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| V3 | prefix | alphanumeric | województwo dolnośląskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| V4 | prefix | alphanumeric | województwo dolnośląskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| V5 | prefix | alphanumeric | województwo dolnośląskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| V6 | prefix | alphanumeric | województwo dolnośląskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| V7 | prefix | alphanumeric | województwo dolnośląskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| V8 | prefix | alphanumeric | województwo dolnośląskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| V9 | prefix | alphanumeric | województwo dolnośląskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| C | prefix | letters | województwo kujawsko-pomorskie | Polen | yes | Voivodeship letter (first letter of each license plate); only on reduced plates |
| C0 | prefix | alphanumeric | województwo kujawsko-pomorskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| C1 | prefix | alphanumeric | województwo kujawsko-pomorskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| C2 | prefix | alphanumeric | województwo kujawsko-pomorskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| C3 | prefix | alphanumeric | województwo kujawsko-pomorskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| C4 | prefix | alphanumeric | województwo kujawsko-pomorskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| C5 | prefix | alphanumeric | województwo kujawsko-pomorskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| C6 | prefix | alphanumeric | województwo kujawsko-pomorskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| C7 | prefix | alphanumeric | województwo kujawsko-pomorskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| C8 | prefix | alphanumeric | województwo kujawsko-pomorskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| C9 | prefix | alphanumeric | województwo kujawsko-pomorskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| L | prefix | letters | województwo lubelskie | Polen | yes | Voivodeship letter (first letter of each license plate); only on reduced plates |
| L0 | prefix | alphanumeric | województwo lubelskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| L1 | prefix | alphanumeric | województwo lubelskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| L2 | prefix | alphanumeric | województwo lubelskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| L3 | prefix | alphanumeric | województwo lubelskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| L4 | prefix | alphanumeric | województwo lubelskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| L5 | prefix | alphanumeric | województwo lubelskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| L6 | prefix | alphanumeric | województwo lubelskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| L7 | prefix | alphanumeric | województwo lubelskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| L8 | prefix | alphanumeric | województwo lubelskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| L9 | prefix | alphanumeric | województwo lubelskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| F | prefix | letters | województwo lubuskie | Polen | yes | Voivodeship letter (first letter of each license plate); only on reduced plates |
| F0 | prefix | alphanumeric | województwo lubuskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| F1 | prefix | alphanumeric | województwo lubuskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| F2 | prefix | alphanumeric | województwo lubuskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| F3 | prefix | alphanumeric | województwo lubuskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| F4 | prefix | alphanumeric | województwo lubuskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| F5 | prefix | alphanumeric | województwo lubuskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| F6 | prefix | alphanumeric | województwo lubuskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| F7 | prefix | alphanumeric | województwo lubuskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| F8 | prefix | alphanumeric | województwo lubuskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| F9 | prefix | alphanumeric | województwo lubuskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| E | prefix | letters | województwo łódzkie | Polen | yes | Voivodeship letter (first letter of each license plate); only on reduced plates |
| E0 | prefix | alphanumeric | województwo łódzkie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| E1 | prefix | alphanumeric | województwo łódzkie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| E2 | prefix | alphanumeric | województwo łódzkie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| E3 | prefix | alphanumeric | województwo łódzkie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| E4 | prefix | alphanumeric | województwo łódzkie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| E5 | prefix | alphanumeric | województwo łódzkie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| E6 | prefix | alphanumeric | województwo łódzkie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| E7 | prefix | alphanumeric | województwo łódzkie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| E8 | prefix | alphanumeric | województwo łódzkie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| E9 | prefix | alphanumeric | województwo łódzkie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| K | prefix | letters | województwo małopolskie | Polen | yes | Voivodeship letter (first letter of each license plate); only on reduced plates |
| K0 | prefix | alphanumeric | województwo małopolskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| K1 | prefix | alphanumeric | województwo małopolskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| K2 | prefix | alphanumeric | województwo małopolskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| K3 | prefix | alphanumeric | województwo małopolskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| K4 | prefix | alphanumeric | województwo małopolskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| K5 | prefix | alphanumeric | województwo małopolskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| K6 | prefix | alphanumeric | województwo małopolskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| K7 | prefix | alphanumeric | województwo małopolskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| K8 | prefix | alphanumeric | województwo małopolskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| K9 | prefix | alphanumeric | województwo małopolskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| J | prefix | letters | województwo małopolskie | Polen | yes | Second voivodeship letter; among other things on reduced plates |
| J0 | prefix | alphanumeric | województwo małopolskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| J1 | prefix | alphanumeric | województwo małopolskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| J2 | prefix | alphanumeric | województwo małopolskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| J3 | prefix | alphanumeric | województwo małopolskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| J4 | prefix | alphanumeric | województwo małopolskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| J5 | prefix | alphanumeric | województwo małopolskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| J6 | prefix | alphanumeric | województwo małopolskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| J7 | prefix | alphanumeric | województwo małopolskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| J8 | prefix | alphanumeric | województwo małopolskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| J9 | prefix | alphanumeric | województwo małopolskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| W | prefix | letters | województwo mazowieckie | Polen | yes | Voivodeship letter (first letter of each license plate); only on reduced plates |
| W0 | prefix | alphanumeric | województwo mazowieckie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| W1 | prefix | alphanumeric | województwo mazowieckie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| W2 | prefix | alphanumeric | województwo mazowieckie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| W3 | prefix | alphanumeric | województwo mazowieckie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| W4 | prefix | alphanumeric | województwo mazowieckie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| W5 | prefix | alphanumeric | województwo mazowieckie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| W6 | prefix | alphanumeric | województwo mazowieckie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| W7 | prefix | alphanumeric | województwo mazowieckie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| W8 | prefix | alphanumeric | województwo mazowieckie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| W9 | prefix | alphanumeric | województwo mazowieckie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| A | prefix | letters | województwo mazowieckie | Polen | yes | Second voivodeship letter; among other things on reduced plates |
| A0 | prefix | alphanumeric | województwo mazowieckie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| A1 | prefix | alphanumeric | województwo mazowieckie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| A2 | prefix | alphanumeric | województwo mazowieckie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| A3 | prefix | alphanumeric | województwo mazowieckie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| A4 | prefix | alphanumeric | województwo mazowieckie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| A5 | prefix | alphanumeric | województwo mazowieckie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| A6 | prefix | alphanumeric | województwo mazowieckie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| A7 | prefix | alphanumeric | województwo mazowieckie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| A8 | prefix | alphanumeric | województwo mazowieckie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| A9 | prefix | alphanumeric | województwo mazowieckie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| O | prefix | letters | województwo opolskie | Polen | yes | Voivodeship letter (first letter of each license plate); only on reduced plates |
| O0 | prefix | alphanumeric | województwo opolskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| O1 | prefix | alphanumeric | województwo opolskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| O2 | prefix | alphanumeric | województwo opolskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| O3 | prefix | alphanumeric | województwo opolskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| O4 | prefix | alphanumeric | województwo opolskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| O5 | prefix | alphanumeric | województwo opolskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| O6 | prefix | alphanumeric | województwo opolskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| O7 | prefix | alphanumeric | województwo opolskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| O8 | prefix | alphanumeric | województwo opolskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| O9 | prefix | alphanumeric | województwo opolskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| R | prefix | letters | województwo podkarpackie | Polen | yes | Voivodeship letter (first letter of each license plate); only on reduced plates |
| R0 | prefix | alphanumeric | województwo podkarpackie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| R1 | prefix | alphanumeric | województwo podkarpackie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| R2 | prefix | alphanumeric | województwo podkarpackie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| R3 | prefix | alphanumeric | województwo podkarpackie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| R4 | prefix | alphanumeric | województwo podkarpackie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| R5 | prefix | alphanumeric | województwo podkarpackie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| R6 | prefix | alphanumeric | województwo podkarpackie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| R7 | prefix | alphanumeric | województwo podkarpackie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| R8 | prefix | alphanumeric | województwo podkarpackie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| R9 | prefix | alphanumeric | województwo podkarpackie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| Y | prefix | letters | województwo podkarpackie | Polen | yes | Second voivodeship letter; among other things on reduced plates |
| Y0 | prefix | alphanumeric | województwo podkarpackie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| Y1 | prefix | alphanumeric | województwo podkarpackie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| Y2 | prefix | alphanumeric | województwo podkarpackie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| Y3 | prefix | alphanumeric | województwo podkarpackie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| Y4 | prefix | alphanumeric | województwo podkarpackie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| Y5 | prefix | alphanumeric | województwo podkarpackie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| Y6 | prefix | alphanumeric | województwo podkarpackie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| Y7 | prefix | alphanumeric | województwo podkarpackie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| Y8 | prefix | alphanumeric | województwo podkarpackie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| Y9 | prefix | alphanumeric | województwo podkarpackie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| B | prefix | letters | województwo podlaskie | Polen | yes | Voivodeship letter (first letter of each license plate); only on reduced plates |
| B0 | prefix | alphanumeric | województwo podlaskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| B1 | prefix | alphanumeric | województwo podlaskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| B2 | prefix | alphanumeric | województwo podlaskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| B3 | prefix | alphanumeric | województwo podlaskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| B4 | prefix | alphanumeric | województwo podlaskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| B5 | prefix | alphanumeric | województwo podlaskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| B6 | prefix | alphanumeric | województwo podlaskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| B7 | prefix | alphanumeric | województwo podlaskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| B8 | prefix | alphanumeric | województwo podlaskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| B9 | prefix | alphanumeric | województwo podlaskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| G | prefix | letters | województwo pomorskie | Polen | yes | Voivodeship letter (first letter of each license plate); only on reduced plates |
| G0 | prefix | alphanumeric | województwo pomorskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| G1 | prefix | alphanumeric | województwo pomorskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| G2 | prefix | alphanumeric | województwo pomorskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| G3 | prefix | alphanumeric | województwo pomorskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| G4 | prefix | alphanumeric | województwo pomorskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| G5 | prefix | alphanumeric | województwo pomorskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| G6 | prefix | alphanumeric | województwo pomorskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| G7 | prefix | alphanumeric | województwo pomorskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| G8 | prefix | alphanumeric | województwo pomorskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| G9 | prefix | alphanumeric | województwo pomorskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| X | prefix | letters | województwo pomorskie | Polen | yes | Second voivodeship letter; among other things on reduced plates |
| X0 | prefix | alphanumeric | województwo pomorskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| X1 | prefix | alphanumeric | województwo pomorskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| X2 | prefix | alphanumeric | województwo pomorskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| X3 | prefix | alphanumeric | województwo pomorskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| X4 | prefix | alphanumeric | województwo pomorskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| X5 | prefix | alphanumeric | województwo pomorskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| X6 | prefix | alphanumeric | województwo pomorskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| X7 | prefix | alphanumeric | województwo pomorskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| X8 | prefix | alphanumeric | województwo pomorskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| X9 | prefix | alphanumeric | województwo pomorskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| S | prefix | letters | województwo śląskie | Polen | yes | Voivodeship letter (first letter of each license plate); only on reduced plates |
| S0 | prefix | alphanumeric | województwo śląskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| S1 | prefix | alphanumeric | województwo śląskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| S2 | prefix | alphanumeric | województwo śląskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| S3 | prefix | alphanumeric | województwo śląskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| S4 | prefix | alphanumeric | województwo śląskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| S5 | prefix | alphanumeric | województwo śląskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| S6 | prefix | alphanumeric | województwo śląskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| S7 | prefix | alphanumeric | województwo śląskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| S8 | prefix | alphanumeric | województwo śląskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| S9 | prefix | alphanumeric | województwo śląskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| I | prefix | letters | województwo śląskie | Polen | yes | Second voivodeship letter; among other things on reduced plates |
| I0 | prefix | alphanumeric | województwo śląskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| I1 | prefix | alphanumeric | województwo śląskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| I2 | prefix | alphanumeric | województwo śląskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| I3 | prefix | alphanumeric | województwo śląskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| I4 | prefix | alphanumeric | województwo śląskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| I5 | prefix | alphanumeric | województwo śląskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| I6 | prefix | alphanumeric | województwo śląskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| I7 | prefix | alphanumeric | województwo śląskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| I8 | prefix | alphanumeric | województwo śląskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| I9 | prefix | alphanumeric | województwo śląskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| T | prefix | letters | województwo świętokrzyskie | Polen | yes | Voivodeship letter (first letter of each license plate); only on reduced plates |
| T0 | prefix | alphanumeric | województwo świętokrzyskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| T1 | prefix | alphanumeric | województwo świętokrzyskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| T2 | prefix | alphanumeric | województwo świętokrzyskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| T3 | prefix | alphanumeric | województwo świętokrzyskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| T4 | prefix | alphanumeric | województwo świętokrzyskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| T5 | prefix | alphanumeric | województwo świętokrzyskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| T6 | prefix | alphanumeric | województwo świętokrzyskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| T7 | prefix | alphanumeric | województwo świętokrzyskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| T8 | prefix | alphanumeric | województwo świętokrzyskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| T9 | prefix | alphanumeric | województwo świętokrzyskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| N | prefix | letters | województwo warmińsko-mazurskie | Polen | yes | Voivodeship letter (first letter of each license plate); only on reduced plates |
| N0 | prefix | alphanumeric | województwo warmińsko-mazurskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| N1 | prefix | alphanumeric | województwo warmińsko-mazurskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| N2 | prefix | alphanumeric | województwo warmińsko-mazurskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| N3 | prefix | alphanumeric | województwo warmińsko-mazurskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| N4 | prefix | alphanumeric | województwo warmińsko-mazurskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| N5 | prefix | alphanumeric | województwo warmińsko-mazurskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| N6 | prefix | alphanumeric | województwo warmińsko-mazurskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| N7 | prefix | alphanumeric | województwo warmińsko-mazurskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| N8 | prefix | alphanumeric | województwo warmińsko-mazurskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| N9 | prefix | alphanumeric | województwo warmińsko-mazurskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| P | prefix | letters | województwo wielkopolskie | Polen | yes | Voivodeship letter (first letter of each license plate); only on reduced plates |
| P0 | prefix | alphanumeric | województwo wielkopolskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| P1 | prefix | alphanumeric | województwo wielkopolskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| P2 | prefix | alphanumeric | województwo wielkopolskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| P3 | prefix | alphanumeric | województwo wielkopolskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| P4 | prefix | alphanumeric | województwo wielkopolskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| P5 | prefix | alphanumeric | województwo wielkopolskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| P6 | prefix | alphanumeric | województwo wielkopolskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| P7 | prefix | alphanumeric | województwo wielkopolskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| P8 | prefix | alphanumeric | województwo wielkopolskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| P9 | prefix | alphanumeric | województwo wielkopolskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| M | prefix | letters | województwo wielkopolskie | Polen | yes | Second voivodeship letter; among other things on reduced plates |
| M0 | prefix | alphanumeric | województwo wielkopolskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| M1 | prefix | alphanumeric | województwo wielkopolskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| M2 | prefix | alphanumeric | województwo wielkopolskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| M3 | prefix | alphanumeric | województwo wielkopolskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| M4 | prefix | alphanumeric | województwo wielkopolskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| M5 | prefix | alphanumeric | województwo wielkopolskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| M6 | prefix | alphanumeric | województwo wielkopolskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| M7 | prefix | alphanumeric | województwo wielkopolskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| M8 | prefix | alphanumeric | województwo wielkopolskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| M9 | prefix | alphanumeric | województwo wielkopolskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| Z | prefix | letters | województwo zachodniopomorskie | Polen | yes | Voivodeship letter (first letter of each license plate); only on reduced plates |
| Z0 | prefix | alphanumeric | województwo zachodniopomorskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| Z1 | prefix | alphanumeric | województwo zachodniopomorskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| Z2 | prefix | alphanumeric | województwo zachodniopomorskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| Z3 | prefix | alphanumeric | województwo zachodniopomorskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| Z4 | prefix | alphanumeric | województwo zachodniopomorskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| Z5 | prefix | alphanumeric | województwo zachodniopomorskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| Z6 | prefix | alphanumeric | województwo zachodniopomorskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| Z7 | prefix | alphanumeric | województwo zachodniopomorskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| Z8 | prefix | alphanumeric | województwo zachodniopomorskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| Z9 | prefix | alphanumeric | województwo zachodniopomorskie | Polen | yes | Voivodeship identifier on personalized license plates and temporary license plates |
| DJ | prefix | letters | Jelenia Góra | województwo dolnośląskie | yes |  |
| VJ | prefix | letters | Jelenia Góra | województwo dolnośląskie | no | Reserve with second voivodship letter V according to the regulation; no output recorded yet |
| DL | prefix | letters | Legnica | województwo dolnośląskie | yes |  |
| VL | prefix | letters | Legnica | województwo dolnośląskie | no | Reserve with second voivodship letter V according to the regulation; no output recorded yet |
| DB | prefix | letters | Wałbrzych | województwo dolnośląskie | yes |  |
| VB | prefix | letters | Wałbrzych | województwo dolnośląskie | no | Reserve with second voivodship letter V according to the regulation; no output recorded yet |
| DW | prefix | letters | Wrocław | województwo dolnośląskie | yes |  |
| VW | prefix | letters | Wrocław | województwo dolnośląskie | no | Reserve with second voivodship letter V according to the regulation; no output recorded yet |
| DX | prefix | letters | Wrocław | województwo dolnośląskie | yes | Since May 2024 for all types of vehicles |
| VX | prefix | letters | Wrocław | województwo dolnośląskie | no | Reserve with second voivodship letter V according to the regulation; no output recorded yet |
| DBL | prefix | letters | powiat bolesławiecki | województwo dolnośląskie | yes |  |
| VBL | prefix | letters | powiat bolesławiecki | województwo dolnośląskie | no | Reserve with second voivodship letter V according to the regulation; no output recorded yet |
| DDZ | prefix | letters | powiat dzierżoniowski | województwo dolnośląskie | yes |  |
| VDZ | prefix | letters | powiat dzierżoniowski | województwo dolnośląskie | no | Reserve with second voivodship letter V according to the regulation; no output recorded yet |
| DGL | prefix | letters | powiat głogowski | województwo dolnośląskie | yes |  |
| VGL | prefix | letters | powiat głogowski | województwo dolnośląskie | no | Reserve with second voivodship letter V according to the regulation; no output recorded yet |
| DGR | prefix | letters | powiat górowski | województwo dolnośląskie | yes |  |
| VGR | prefix | letters | powiat górowski | województwo dolnośląskie | yes | Since 2026, so far only individual panels have been observed |
| DJA | prefix | letters | powiat jaworski | województwo dolnośląskie | yes |  |
| VJA | prefix | letters | powiat jaworski | województwo dolnośląskie | no | Reserve with second voivodship letter V according to the regulation; no output recorded yet |
| DJE | prefix | letters | powiat karkonoski | województwo dolnośląskie | yes |  |
| VJE | prefix | letters | powiat karkonoski | województwo dolnośląskie | no | Reserve with second voivodship letter V according to the regulation; no output recorded yet |
| DKA | prefix | letters | powiat kamiennogórski | województwo dolnośląskie | yes |  |
| VKA | prefix | letters | powiat kamiennogórski | województwo dolnośląskie | no | Reserve with second voivodship letter V according to the regulation; no output recorded yet |
| DKL | prefix | letters | powiat kłodzki | województwo dolnośląskie | yes |  |
| VKL | prefix | letters | powiat kłodzki | województwo dolnośląskie | no | Reserve with second voivodship letter V according to the regulation; no output recorded yet |
| DLE | prefix | letters | powiat legnicki | województwo dolnośląskie | yes |  |
| VLE | prefix | letters | powiat legnicki | województwo dolnośląskie | no | Reserve with second voivodship letter V according to the regulation; no output recorded yet |
| DLB | prefix | letters | powiat lubański | województwo dolnośląskie | yes |  |
| VLB | prefix | letters | powiat lubański | województwo dolnośląskie | no | Reserve with second voivodship letter V according to the regulation; no output recorded yet |
| DLU | prefix | letters | powiat lubiński | województwo dolnośląskie | yes |  |
| VLU | prefix | letters | powiat lubiński | województwo dolnośląskie | no | Reserve with second voivodship letter V according to the regulation; no output recorded yet |
| DLW | prefix | letters | powiat lwówecki | województwo dolnośląskie | yes |  |
| VLW | prefix | letters | powiat lwówecki | województwo dolnośląskie | no | Reserve with second voivodship letter V according to the regulation; no output recorded yet |
| DMI | prefix | letters | powiat milicki | województwo dolnośląskie | yes |  |
| VMI | prefix | letters | powiat milicki | województwo dolnośląskie | no | Reserve with second voivodship letter V according to the regulation; no output recorded yet |
| DOL | prefix | letters | powiat oleśnicki | województwo dolnośląskie | yes |  |
| VOL | prefix | letters | powiat oleśnicki | województwo dolnośląskie | no | Reserve with second voivodship letter V according to the regulation; no output recorded yet |
| DOA | prefix | letters | powiat oławski | województwo dolnośląskie | yes |  |
| VOA | prefix | letters | powiat oławski | województwo dolnośląskie | yes | So far only on vintage license plates |
| DPL | prefix | letters | powiat polkowicki | województwo dolnośląskie | yes |  |
| VPL | prefix | letters | powiat polkowicki | województwo dolnośląskie | no | Reserve with second voivodship letter V according to the regulation; no output recorded yet |
| DST | prefix | letters | powiat strzeliński | województwo dolnośląskie | yes |  |
| VST | prefix | letters | powiat strzeliński | województwo dolnośląskie | no | Reserve with second voivodship letter V according to the regulation; no output recorded yet |
| DSR | prefix | letters | powiat średzki | województwo dolnośląskie | yes |  |
| VSR | prefix | letters | powiat średzki | województwo dolnośląskie | no | Reserve with second voivodship letter V according to the regulation; no output recorded yet |
| DSW | prefix | letters | powiat świdnicki | województwo dolnośląskie | yes |  |
| VSW | prefix | letters | powiat świdnicki | województwo dolnośląskie | no | Reserve with second voivodship letter V according to the regulation; no output recorded yet |
| DTR | prefix | letters | powiat trzebnicki | województwo dolnośląskie | yes |  |
| VTR | prefix | letters | powiat trzebnicki | województwo dolnośląskie | no | Reserve with second voivodship letter V according to the regulation; no output recorded yet |
| DBA | prefix | letters | powiat wałbrzyski | województwo dolnośląskie | yes |  |
| VBA | prefix | letters | powiat wałbrzyski | województwo dolnośląskie | no | Reserve with second voivodship letter V according to the regulation; no output recorded yet |
| DWL | prefix | letters | powiat wołowski | województwo dolnośląskie | yes |  |
| VWL | prefix | letters | powiat wołowski | województwo dolnośląskie | no | Reserve with second voivodship letter V according to the regulation; no output recorded yet |
| DWR | prefix | letters | powiat wrocławski | województwo dolnośląskie | yes |  |
| VWR | prefix | letters | powiat wrocławski | województwo dolnośląskie | yes | So far only on vintage license plates |
| DWW | prefix | letters | powiat wrocławski | województwo dolnośląskie | yes | So far only on vintage license plates |
| VWW | prefix | letters | powiat wrocławski | województwo dolnośląskie | no | Reserve with second voivodship letter V according to the regulation; no output recorded yet |
| DZA | prefix | letters | powiat ząbkowicki | województwo dolnośląskie | yes |  |
| VZA | prefix | letters | powiat ząbkowicki | województwo dolnośląskie | no | Reserve with second voivodship letter V according to the regulation; no output recorded yet |
| DZG | prefix | letters | powiat zgorzelecki | województwo dolnośląskie | yes |  |
| VZG | prefix | letters | powiat zgorzelecki | województwo dolnośląskie | no | Reserve with second voivodship letter V according to the regulation; no output recorded yet |
| DZL | prefix | letters | powiat złotoryjski | województwo dolnośląskie | yes |  |
| VZL | prefix | letters | powiat złotoryjski | województwo dolnośląskie | no | Reserve with second voivodship letter V according to the regulation; no output recorded yet |
| CB | prefix | letters | Bydgoszcz | województwo kujawsko-pomorskie | yes |  |
| CG | prefix | letters | Grudziądz | województwo kujawsko-pomorskie | yes |  |
| CT | prefix | letters | Toruń | województwo kujawsko-pomorskie | yes |  |
| CW | prefix | letters | Włocławek | województwo kujawsko-pomorskie | yes |  |
| CAL | prefix | letters | powiat aleksandrowski | województwo kujawsko-pomorskie | yes |  |
| CBR | prefix | letters | powiat brodnicki | województwo kujawsko-pomorskie | yes |  |
| CBY | prefix | letters | powiat bydgoski | województwo kujawsko-pomorskie | yes |  |
| CBC | prefix | letters | powiat bydgoski | województwo kujawsko-pomorskie | yes | So far only on vintage license plates |
| CCH | prefix | letters | powiat chełmiński | województwo kujawsko-pomorskie | yes |  |
| CCE | prefix | letters | powiat chełmiński | województwo kujawsko-pomorskie | no | Additional code according to regulation; no output recorded yet (reserve) |
| CCM | prefix | letters | powiat chełmiński | województwo kujawsko-pomorskie | no | Additional code according to regulation; no output recorded yet (reserve) |
| CGD | prefix | letters | powiat golubsko-dobrzyński | województwo kujawsko-pomorskie | yes |  |
| CGR | prefix | letters | powiat grudziądzki | województwo kujawsko-pomorskie | yes |  |
| CIN | prefix | letters | powiat inowrocławski | województwo kujawsko-pomorskie | yes |  |
| CLI | prefix | letters | powiat lipnowski | województwo kujawsko-pomorskie | yes |  |
| CMG | prefix | letters | powiat mogileński | województwo kujawsko-pomorskie | yes |  |
| CNA | prefix | letters | powiat nakielski | województwo kujawsko-pomorskie | yes |  |
| CRA | prefix | letters | powiat radziejowski | województwo kujawsko-pomorskie | yes |  |
| CRY | prefix | letters | powiat rypiński | województwo kujawsko-pomorskie | yes |  |
| CSE | prefix | letters | powiat sępoleński | województwo kujawsko-pomorskie | yes |  |
| CSW | prefix | letters | powiat świecki | województwo kujawsko-pomorskie | yes |  |
| CTR | prefix | letters | powiat toruński | województwo kujawsko-pomorskie | yes |  |
| CTU | prefix | letters | powiat tucholski | województwo kujawsko-pomorskie | yes |  |
| CWA | prefix | letters | powiat wąbrzeski | województwo kujawsko-pomorskie | yes |  |
| CWL | prefix | letters | powiat włocławski | województwo kujawsko-pomorskie | yes |  |
| CZN | prefix | letters | powiat żniński | województwo kujawsko-pomorskie | yes |  |
| LB | prefix | letters | Biała Podlaska | województwo lubelskie | yes |  |
| LC | prefix | letters | Chełm | województwo lubelskie | yes |  |
| LU | prefix | letters | Lublin | województwo lubelskie | yes |  |
| LZ | prefix | letters | Zamość | województwo lubelskie | yes |  |
| LBI | prefix | letters | powiat bialski | województwo lubelskie | yes |  |
| LBL | prefix | letters | powiat biłgorajski | województwo lubelskie | yes |  |
| LCH | prefix | letters | powiat chełmski | województwo lubelskie | yes |  |
| LHR | prefix | letters | powiat hrubieszowski | województwo lubelskie | yes |  |
| LJA | prefix | letters | powiat janowski | województwo lubelskie | yes |  |
| LKS | prefix | letters | powiat krasnostawski | województwo lubelskie | yes |  |
| LKR | prefix | letters | powiat kraśnicki | województwo lubelskie | yes |  |
| LLB | prefix | letters | powiat lubartowski | województwo lubelskie | yes |  |
| LUB | prefix | letters | powiat lubelski | województwo lubelskie | yes |  |
| LVB | prefix | letters | powiat lubelski | województwo lubelskie | yes | Created in wptr.pl, no issued plate recorded yet |
| LLE | prefix | letters | powiat łęczyński | województwo lubelskie | yes |  |
| LLU | prefix | letters | powiat łukowski | województwo lubelskie | yes |  |
| LOP | prefix | letters | powiat opolski | województwo lubelskie | yes |  |
| LPA | prefix | letters | powiat parczewski | województwo lubelskie | yes |  |
| LPU | prefix | letters | powiat puławski | województwo lubelskie | yes |  |
| LRA | prefix | letters | powiat radzyński | województwo lubelskie | yes |  |
| LRY | prefix | letters | powiat rycki | województwo lubelskie | yes |  |
| LSW | prefix | letters | powiat świdnicki | województwo lubelskie | yes |  |
| LTM | prefix | letters | powiat tomaszowski | województwo lubelskie | yes |  |
| LWL | prefix | letters | powiat włodawski | województwo lubelskie | yes |  |
| LZA | prefix | letters | powiat zamojski | województwo lubelskie | yes |  |
| FG | prefix | letters | Gorzów Wielkopolski | województwo lubuskie | yes |  |
| FZ | prefix | letters | Zielona Góra | województwo lubuskie | yes |  |
| FGW | prefix | letters | powiat gorzowski | województwo lubuskie | yes |  |
| FKR | prefix | letters | powiat krośnieński | województwo lubuskie | yes |  |
| FMI | prefix | letters | powiat międzyrzecki | województwo lubuskie | yes |  |
| FNW | prefix | letters | powiat nowosolski | województwo lubuskie | yes |  |
| FSL | prefix | letters | powiat słubicki | województwo lubuskie | yes |  |
| FSD | prefix | letters | powiat strzelecko-drezdenecki | województwo lubuskie | yes |  |
| FSU | prefix | letters | powiat sulęciński | województwo lubuskie | yes |  |
| FSW | prefix | letters | powiat świebodziński | województwo lubuskie | yes |  |
| FWS | prefix | letters | powiat wschowski | województwo lubuskie | yes |  |
| FZI | prefix | letters | powiat zielonogórski | województwo lubuskie | yes |  |
| FZG | prefix | letters | powiat żagański | województwo lubuskie | yes |  |
| FZA | prefix | letters | powiat żarski | województwo lubuskie | yes |  |
| EL | prefix | letters | Łódź | województwo łódzkie | yes |  |
| ED | prefix | letters | Łódź | województwo łódzkie | yes | For motorcycles, tractors and mopeds |
| EP | prefix | letters | Piotrków Trybunalski | województwo łódzkie | yes |  |
| ES | prefix | letters | Skierniewice | województwo łódzkie | yes |  |
| EBR | prefix | letters | powiat brzeziński | województwo łódzkie | yes |  |
| EBE | prefix | letters | powiat bełchatowski | województwo łódzkie | yes |  |
| EKU | prefix | letters | powiat kutnowski | województwo łódzkie | yes |  |
| ELA | prefix | letters | powiat łaski | województwo łódzkie | yes |  |
| ELE | prefix | letters | powiat łęczycki | województwo łódzkie | yes |  |
| ELC | prefix | letters | powiat łowicki | województwo łódzkie | yes |  |
| ELW | prefix | letters | powiat łódzki wschodni | województwo łódzkie | yes |  |
| EOP | prefix | letters | powiat opoczyński | województwo łódzkie | yes |  |
| EPA | prefix | letters | powiat pabianicki | województwo łódzkie | yes |  |
| EPJ | prefix | letters | powiat pajęczański | województwo łódzkie | yes |  |
| EPI | prefix | letters | powiat piotrkowski | województwo łódzkie | yes |  |
| EPD | prefix | letters | powiat poddębicki | województwo łódzkie | yes |  |
| ERA | prefix | letters | powiat radomszczański | województwo łódzkie | yes |  |
| ERW | prefix | letters | powiat rawski | województwo łódzkie | yes |  |
| ESI | prefix | letters | powiat sieradzki | województwo łódzkie | yes |  |
| ESK | prefix | letters | powiat skierniewicki | województwo łódzkie | yes |  |
| ETM | prefix | letters | powiat tomaszowski | województwo łódzkie | yes |  |
| EWI | prefix | letters | powiat wieluński | województwo łódzkie | yes |  |
| EWE | prefix | letters | powiat wieruszowski | województwo łódzkie | yes |  |
| EZD | prefix | letters | powiat zduńskowolski | województwo łódzkie | yes |  |
| EZG | prefix | letters | powiat zgierski | województwo łódzkie | yes |  |
| KR | prefix | letters | Kraków | województwo małopolskie | yes |  |
| JR | prefix | letters | Kraków | województwo małopolskie | no | Reserve with second voivodship letter J according to regulation; no output recorded yet |
| KK | prefix | letters | Kraków | województwo małopolskie | yes | Since March 2022 for all types of vehicles |
| JK | prefix | letters | Kraków | województwo małopolskie | no | Reserve with second voivodship letter J according to regulation; no output recorded yet |
| KN | prefix | letters | Nowy Sącz | województwo małopolskie | yes |  |
| JN | prefix | letters | Nowy Sącz | województwo małopolskie | no | Reserve with second voivodship letter J according to regulation; no output recorded yet |
| KT | prefix | letters | Tarnów | województwo małopolskie | yes |  |
| JT | prefix | letters | Tarnów | województwo małopolskie | no | Reserve with second voivodship letter J according to regulation; no output recorded yet |
| KBC | prefix | letters | powiat bocheński | województwo małopolskie | yes |  |
| JBC | prefix | letters | powiat bocheński | województwo małopolskie | no | Reserve with second voivodship letter J according to regulation; no output recorded yet |
| KBA | prefix | letters | powiat bocheński | województwo małopolskie | no | Additional code according to regulation; no output recorded yet (reserve) |
| JBA | prefix | letters | powiat bocheński | województwo małopolskie | no | Reserve with second voivodship letter J according to regulation; no output recorded yet |
| KBR | prefix | letters | powiat brzeski | województwo małopolskie | yes |  |
| JBR | prefix | letters | powiat brzeski | województwo małopolskie | no | Reserve with second voivodship letter J according to regulation; no output recorded yet |
| KCH | prefix | letters | powiat chrzanowski | województwo małopolskie | yes |  |
| JCH | prefix | letters | powiat chrzanowski | województwo małopolskie | no | Reserve with second voivodship letter J according to regulation; no output recorded yet |
| KDA | prefix | letters | powiat dąbrowski | województwo małopolskie | yes |  |
| JDA | prefix | letters | powiat dąbrowski | województwo małopolskie | no | Reserve with second voivodship letter J according to regulation; no output recorded yet |
| KGR | prefix | letters | powiat gorlicki | województwo małopolskie | yes |  |
| JGR | prefix | letters | powiat gorlicki | województwo małopolskie | no | Reserve with second voivodship letter J according to regulation; no output recorded yet |
| KRA | prefix | letters | powiat krakowski | województwo małopolskie | yes |  |
| JRA | prefix | letters | powiat krakowski | województwo małopolskie | no | Reserve with second voivodship letter J according to regulation; no output recorded yet |
| KRK | prefix | letters | powiat krakowski | województwo małopolskie | yes | So far only on vintage license plates |
| JRK | prefix | letters | powiat krakowski | województwo małopolskie | no | Reserve with second voivodship letter J according to regulation; no output recorded yet |
| KLI | prefix | letters | powiat limanowski | województwo małopolskie | yes |  |
| JLI | prefix | letters | powiat limanowski | województwo małopolskie | no | Reserve with second voivodship letter J according to regulation; no output recorded yet |
| KMI | prefix | letters | powiat miechowski | województwo małopolskie | yes |  |
| JMI | prefix | letters | powiat miechowski | województwo małopolskie | no | Reserve with second voivodship letter J according to regulation; no output recorded yet |
| KMY | prefix | letters | powiat myślenicki | województwo małopolskie | yes |  |
| JMY | prefix | letters | powiat myślenicki | województwo małopolskie | no | Reserve with second voivodship letter J according to regulation; no output recorded yet |
| KNS | prefix | letters | powiat nowosądecki | województwo małopolskie | yes |  |
| JNS | prefix | letters | powiat nowosądecki | województwo małopolskie | yes | So far only on vintage license plates |
| KNT | prefix | letters | powiat nowotarski | województwo małopolskie | yes |  |
| JNT | prefix | letters | powiat nowotarski | województwo małopolskie | yes | Created in wptr.pl, no issued plate recorded yet |
| KOL | prefix | letters | powiat olkuski | województwo małopolskie | yes |  |
| JOL | prefix | letters | powiat olkuski | województwo małopolskie | no | Reserve with second voivodship letter J according to regulation; no output recorded yet |
| KOS | prefix | letters | powiat oświęcimski | województwo małopolskie | yes |  |
| JOS | prefix | letters | powiat oświęcimski | województwo małopolskie | no | Reserve with second voivodship letter J according to regulation; no output recorded yet |
| KPR | prefix | letters | powiat proszowicki | województwo małopolskie | yes |  |
| JPR | prefix | letters | powiat proszowicki | województwo małopolskie | no | Reserve with second voivodship letter J according to regulation; no output recorded yet |
| KSU | prefix | letters | powiat suski | województwo małopolskie | yes |  |
| JSU | prefix | letters | powiat suski | województwo małopolskie | no | Reserve with second voivodship letter J according to regulation; no output recorded yet |
| KTA | prefix | letters | powiat tarnowski | województwo małopolskie | yes |  |
| JTA | prefix | letters | powiat tarnowski | województwo małopolskie | yes | So far only on vintage license plates |
| KTT | prefix | letters | powiat tatrzański | województwo małopolskie | yes |  |
| JTT | prefix | letters | powiat tatrzański | województwo małopolskie | no | Reserve with second voivodship letter J according to regulation; no output recorded yet |
| KWA | prefix | letters | powiat wadowicki | województwo małopolskie | yes |  |
| JWA | prefix | letters | powiat wadowicki | województwo małopolskie | yes | So far only on vintage license plates |
| KWI | prefix | letters | powiat wielicki | województwo małopolskie | yes |  |
| JWI | prefix | letters | powiat wielicki | województwo małopolskie | no | Reserve with second voivodship letter J according to regulation; no output recorded yet |
| WO | prefix | letters | Ostrołęka | województwo mazowieckie | yes |  |
| AO | prefix | letters | Ostrołęka | województwo mazowieckie | no | Reserve with second voivodship letter A according to the regulation; no output recorded yet |
| WP | prefix | letters | Płock | województwo mazowieckie | yes |  |
| AP | prefix | letters | Płock | województwo mazowieckie | no | Reserve with second voivodship letter A according to the regulation; no output recorded yet |
| WR | prefix | letters | Radom | województwo mazowieckie | yes |  |
| AR | prefix | letters | Radom | województwo mazowieckie | no | Reserve with second voivodship letter A according to the regulation; no output recorded yet |
| WS | prefix | letters | Siedlce | województwo mazowieckie | yes |  |
| AS | prefix | letters | Siedlce | województwo mazowieckie | no | Reserve with second voivodship letter A according to the regulation; no output recorded yet |
| WBR | prefix | letters | powiat białobrzeski | województwo mazowieckie | yes |  |
| ABR | prefix | letters | powiat białobrzeski | województwo mazowieckie | no | Reserve with second voivodship letter A according to the regulation; no output recorded yet |
| WCI | prefix | letters | powiat ciechanowski | województwo mazowieckie | yes |  |
| ACI | prefix | letters | powiat ciechanowski | województwo mazowieckie | no | Reserve with second voivodship letter A according to the regulation; no output recorded yet |
| WG | prefix | letters | powiat garwoliński | województwo mazowieckie | yes |  |
| AG | prefix | letters | powiat garwoliński | województwo mazowieckie | no | Reserve with second voivodship letter A according to the regulation; no output recorded yet |
| WGS | prefix | letters | powiat gostyniński | województwo mazowieckie | yes |  |
| AGS | prefix | letters | powiat gostyniński | województwo mazowieckie | no | Reserve with second voivodship letter A according to the regulation; no output recorded yet |
| WGM | prefix | letters | powiat grodziski | województwo mazowieckie | yes |  |
| AGM | prefix | letters | powiat grodziski | województwo mazowieckie | yes | So far only on vintage license plates |
| WGR | prefix | letters | powiat grójecki | województwo mazowieckie | yes |  |
| AGR | prefix | letters | powiat grójecki | województwo mazowieckie | yes | So far only on vintage license plates |
| WKZ | prefix | letters | powiat kozienicki | województwo mazowieckie | yes |  |
| AKZ | prefix | letters | powiat kozienicki | województwo mazowieckie | no | Reserve with second voivodship letter A according to the regulation; no output recorded yet |
| WL | prefix | letters | powiat legionowski | województwo mazowieckie | yes |  |
| AL | prefix | letters | powiat legionowski | województwo mazowieckie | no | Reserve with second voivodship letter A according to the regulation; no output recorded yet |
| WLI | prefix | letters | powiat lipski | województwo mazowieckie | yes |  |
| ALI | prefix | letters | powiat lipski | województwo mazowieckie | no | Reserve with second voivodship letter A according to the regulation; no output recorded yet |
| WLS | prefix | letters | powiat łosicki | województwo mazowieckie | yes |  |
| ALS | prefix | letters | powiat łosicki | województwo mazowieckie | no | Reserve with second voivodship letter A according to the regulation; no output recorded yet |
| WMA | prefix | letters | powiat makowski | województwo mazowieckie | yes |  |
| AMA | prefix | letters | powiat makowski | województwo mazowieckie | no | Reserve with second voivodship letter A according to the regulation; no output recorded yet |
| WM | prefix | letters | powiat miński | województwo mazowieckie | yes |  |
| AM | prefix | letters | powiat miński | województwo mazowieckie | no | Reserve with second voivodship letter A according to the regulation; no output recorded yet |
| WML | prefix | letters | powiat mławski | województwo mazowieckie | yes |  |
| AML | prefix | letters | powiat mławski | województwo mazowieckie | no | Reserve with second voivodship letter A according to the regulation; no output recorded yet |
| WND | prefix | letters | powiat nowodworski | województwo mazowieckie | yes |  |
| AND | prefix | letters | powiat nowodworski | województwo mazowieckie | no | Reserve with second voivodship letter A according to the regulation; no output recorded yet |
| WOS | prefix | letters | powiat ostrołęcki | województwo mazowieckie | yes |  |
| AOS | prefix | letters | powiat ostrołęcki | województwo mazowieckie | no | Reserve with second voivodship letter A according to the regulation; no output recorded yet |
| WOR | prefix | letters | powiat ostrowski | województwo mazowieckie | yes |  |
| AOR | prefix | letters | powiat ostrowski | województwo mazowieckie | no | Reserve with second voivodship letter A according to the regulation; no output recorded yet |
| WOT | prefix | letters | powiat otwocki | województwo mazowieckie | yes |  |
| AOT | prefix | letters | powiat otwocki | województwo mazowieckie | yes | So far only on vintage license plates |
| WPI | prefix | letters | powiat piaseczyński | województwo mazowieckie | yes |  |
| API | prefix | letters | powiat piaseczyński | województwo mazowieckie | no | Reserve with second voivodship letter A according to the regulation; no output recorded yet |
| WPA | prefix | letters | powiat piaseczyński | województwo mazowieckie | yes | So far only on vintage license plates |
| APA | prefix | letters | powiat piaseczyński | województwo mazowieckie | no | Reserve with second voivodship letter A according to the regulation; no output recorded yet |
| WPW | prefix | letters | powiat piaseczyński | województwo mazowieckie | yes | So far only on vintage license plates |
| APW | prefix | letters | powiat piaseczyński | województwo mazowieckie | no | Reserve with second voivodship letter A according to the regulation; no output recorded yet |
| WPX | prefix | letters | powiat piaseczyński | województwo mazowieckie | yes | So far only on vintage license plates |
| APX | prefix | letters | powiat piaseczyński | województwo mazowieckie | no | Reserve with second voivodship letter A according to the regulation; no output recorded yet |
| WPL | prefix | letters | powiat płocki | województwo mazowieckie | yes |  |
| APL | prefix | letters | powiat płocki | województwo mazowieckie | yes | So far only on vintage license plates |
| WPN | prefix | letters | powiat płoński | województwo mazowieckie | yes |  |
| APN | prefix | letters | powiat płoński | województwo mazowieckie | no | Reserve with second voivodship letter A according to the regulation; no output recorded yet |
| WPR | prefix | letters | powiat pruszkowski | województwo mazowieckie | yes |  |
| APR | prefix | letters | powiat pruszkowski | województwo mazowieckie | yes | So far only on vintage license plates |
| WPP | prefix | letters | powiat pruszkowski | województwo mazowieckie | yes | So far only on vintage license plates |
| APP | prefix | letters | powiat pruszkowski | województwo mazowieckie | no | Reserve with second voivodship letter A according to the regulation; no output recorded yet |
| WPS | prefix | letters | powiat pruszkowski | województwo mazowieckie | yes | So far only on vintage license plates |
| APS | prefix | letters | powiat pruszkowski | województwo mazowieckie | no | Reserve with second voivodship letter A according to the regulation; no output recorded yet |
| WPZ | prefix | letters | powiat przasnyski | województwo mazowieckie | yes |  |
| APZ | prefix | letters | powiat przasnyski | województwo mazowieckie | no | Reserve with second voivodship letter A according to the regulation; no output recorded yet |
| WPY | prefix | letters | powiat przysuski | województwo mazowieckie | yes |  |
| APY | prefix | letters | powiat przysuski | województwo mazowieckie | no | Reserve with second voivodship letter A according to the regulation; no output recorded yet |
| WPU | prefix | letters | powiat pułtuski | województwo mazowieckie | yes |  |
| APU | prefix | letters | powiat pułtuski | województwo mazowieckie | no | Reserve with second voivodship letter A according to the regulation; no output recorded yet |
| WRA | prefix | letters | powiat radomski | województwo mazowieckie | yes |  |
| ARA | prefix | letters | powiat radomski | województwo mazowieckie | no | Reserve with second voivodship letter A according to the regulation; no output recorded yet |
| WSI | prefix | letters | powiat siedlecki | województwo mazowieckie | yes |  |
| ASI | prefix | letters | powiat siedlecki | województwo mazowieckie | no | Reserve with second voivodship letter A according to the regulation; no output recorded yet |
| WSE | prefix | letters | powiat sierpecki | województwo mazowieckie | yes |  |
| ASE | prefix | letters | powiat sierpecki | województwo mazowieckie | no | Reserve with second voivodship letter A according to the regulation; no output recorded yet |
| WSC | prefix | letters | powiat sochaczewski | województwo mazowieckie | yes |  |
| ASC | prefix | letters | powiat sochaczewski | województwo mazowieckie | no | Reserve with second voivodship letter A according to the regulation; no output recorded yet |
| WSK | prefix | letters | powiat sokołowski | województwo mazowieckie | yes |  |
| ASK | prefix | letters | powiat sokołowski | województwo mazowieckie | no | Reserve with second voivodship letter A according to the regulation; no output recorded yet |
| WSZ | prefix | letters | powiat szydłowiecki | województwo mazowieckie | yes |  |
| ASZ | prefix | letters | powiat szydłowiecki | województwo mazowieckie | no | Reserve with second voivodship letter A according to the regulation; no output recorded yet |
| WA | prefix | letters | m.st. Warszawa | województwo mazowieckie | yes | Used in: Bemowo, Białołęka |
| AA | prefix | letters | m.st. Warszawa | województwo mazowieckie | no | Reserve with second voivodship letter A according to the regulation; no output recorded on standard plates |
| WB | prefix | letters | m.st. Warszawa | województwo mazowieckie | yes | Used in: Bemowo, Białołęka, Bielany, Mokotów |
| AB | prefix | letters | m.st. Warszawa | województwo mazowieckie | no | Reserve with second voivodship letter A according to the regulation; no output recorded on standard plates |
| WD | prefix | letters | m.st. Warszawa | województwo mazowieckie | yes | Used in: Bielany, Ochota, Śródmieście |
| AD | prefix | letters | m.st. Warszawa | województwo mazowieckie | no | Reserve with second voivodship letter A according to the regulation; no output recorded on standard plates |
| WE | prefix | letters | m.st. Warszawa | województwo mazowieckie | yes | Used in: Mokotów, Praga-Południe, Praga-Północ |
| AE | prefix | letters | m.st. Warszawa | województwo mazowieckie | no | Reserve with second voivodship letter A according to the regulation; no output recorded on standard plates |
| WF | prefix | letters | m.st. Warszawa | województwo mazowieckie | yes | Used in: Praga-Południe, Wola, Żoliborz, Biuro Administracji i Spraw Obywatelskich |
| AF | prefix | letters | m.st. Warszawa | województwo mazowieckie | no | Reserve with second voivodship letter A according to the regulation; no output recorded on standard plates |
| WH | prefix | letters | m.st. Warszawa | województwo mazowieckie | yes | Used in: Praga-Południe, Praga-Północ, Targówek, Ursus |
| AH | prefix | letters | m.st. Warszawa | województwo mazowieckie | no | Reserve with second voivodship letter A according to the regulation; no output recorded on standard plates |
| WI | prefix | letters | m.st. Warszawa | województwo mazowieckie | yes | Used in: Mokotów, Praga-Północ, Śródmieście |
| AI | prefix | letters | m.st. Warszawa | województwo mazowieckie | no | Reserve with second voivodship letter A according to the regulation; no output recorded on standard plates |
| WJ | prefix | letters | m.st. Warszawa | województwo mazowieckie | yes | Used in: Bemowo, Mokotów, Praga-Południe, Śródmieście, Targówek |
| AJ | prefix | letters | m.st. Warszawa | województwo mazowieckie | no | Reserve with second voivodship letter A according to the regulation; no output recorded on standard plates |
| WK | prefix | letters | m.st. Warszawa | województwo mazowieckie | yes | Used in: Ursus, Ursynów, Wawer, Wola |
| AK | prefix | letters | m.st. Warszawa | województwo mazowieckie | no | Reserve with second voivodship letter A according to the regulation; no output recorded on standard plates |
| WN | prefix | letters | m.st. Warszawa | województwo mazowieckie | yes | Used in: Ochota, Ursynów, Żoliborz |
| AN | prefix | letters | m.st. Warszawa | województwo mazowieckie | no | Reserve with second voivodship letter A according to the regulation; no output recorded on standard plates |
| WT | prefix | letters | m.st. Warszawa | województwo mazowieckie | yes | Used in: Targówek, Wawer, Wilanów |
| AT | prefix | letters | m.st. Warszawa | województwo mazowieckie | no | Reserve with second voivodship letter A according to the regulation; no output recorded on standard plates |
| WU | prefix | letters | m.st. Warszawa | województwo mazowieckie | yes | Used in: Ochota, Praga-Południe, Ursynów, Wola, Sulejówek |
| AU | prefix | letters | m.st. Warszawa | województwo mazowieckie | no | Reserve with second voivodship letter A according to the regulation; no output recorded on standard plates |
| WW | prefix | letters | m.st. Warszawa | województwo mazowieckie | yes | Used in: Białołęka, Bielany, Rembertów, Wilanów, Włochy |
| AW | prefix | letters | m.st. Warszawa | województwo mazowieckie | no | Reserve with second voivodship letter A according to the regulation; no output recorded on standard plates |
| WX | prefix | letters | m.st. Warszawa | województwo mazowieckie | yes | Used in: Ursus, Wawer, Wesoła, Wilanów, Żoliborz |
| AX | prefix | letters | m.st. Warszawa | województwo mazowieckie | no | Reserve with second voivodship letter A according to the regulation; no output recorded on standard plates |
| WY | prefix | letters | m.st. Warszawa | województwo mazowieckie | yes | Used in: Rembertów, Wesoła, Wilanów, Włochy, Wola, Sulejówek, Biuro Administracji i Spraw Obywatelskich |
| AY | prefix | letters | m.st. Warszawa | województwo mazowieckie | no | Reserve with second voivodship letter A according to the regulation; no output recorded on standard plates |
| WZ | prefix | letters | powiat warszawski zachodni | województwo mazowieckie | yes |  |
| AZ | prefix | letters | powiat warszawski zachodni | województwo mazowieckie | no | Reserve with second voivodship letter A according to the regulation; no output recorded yet |
| WWE | prefix | letters | powiat węgrowski | województwo mazowieckie | yes |  |
| AWE | prefix | letters | powiat węgrowski | województwo mazowieckie | no | Reserve with second voivodship letter A according to the regulation; no output recorded yet |
| WWL | prefix | letters | powiat wołomiński | województwo mazowieckie | yes |  |
| AWL | prefix | letters | powiat wołomiński | województwo mazowieckie | no | Reserve with second voivodship letter A according to the regulation; no output recorded yet |
| WV | prefix | letters | powiat wołomiński | województwo mazowieckie | yes | So far only on vintage license plates |
| AV | prefix | letters | powiat wołomiński | województwo mazowieckie | no | Reserve with second voivodship letter A according to the regulation; no output recorded yet |
| WWY | prefix | letters | powiat wyszkowski | województwo mazowieckie | yes |  |
| AWY | prefix | letters | powiat wyszkowski | województwo mazowieckie | no | Reserve with second voivodship letter A according to the regulation; no output recorded yet |
| WZW | prefix | letters | powiat zwoleński | województwo mazowieckie | yes |  |
| AZW | prefix | letters | powiat zwoleński | województwo mazowieckie | no | Reserve with second voivodship letter A according to the regulation; no output recorded yet |
| WZU | prefix | letters | powiat żuromiński | województwo mazowieckie | yes |  |
| AZU | prefix | letters | powiat żuromiński | województwo mazowieckie | no | Reserve with second voivodship letter A according to the regulation; no output recorded yet |
| WZY | prefix | letters | powiat żyrardowski | województwo mazowieckie | yes |  |
| AZY | prefix | letters | powiat żyrardowski | województwo mazowieckie | no | Reserve with second voivodship letter A according to the regulation; no output recorded yet |
| OP | prefix | letters | Opole | województwo opolskie | yes |  |
| OB | prefix | letters | powiat brzeski | województwo opolskie | yes |  |
| OGL | prefix | letters | powiat głubczycki | województwo opolskie | yes |  |
| OK | prefix | letters | powiat kędzierzyńsko-kozielski | województwo opolskie | yes |  |
| OKL | prefix | letters | powiat kluczborski | województwo opolskie | yes |  |
| OKR | prefix | letters | powiat krapkowicki | województwo opolskie | yes |  |
| ONA | prefix | letters | powiat namysłowski | województwo opolskie | yes |  |
| ONY | prefix | letters | powiat nyski | województwo opolskie | yes |  |
| ONX | prefix | letters | powiat nyski | województwo opolskie | yes | So far only on vintage license plates |
| OOL | prefix | letters | powiat oleski | województwo opolskie | yes |  |
| OPO | prefix | letters | powiat opolski | województwo opolskie | yes |  |
| OPR | prefix | letters | powiat prudnicki | województwo opolskie | yes |  |
| OST | prefix | letters | powiat strzelecki | województwo opolskie | yes |  |
| RK | prefix | letters | Krosno | województwo podkarpackie | yes |  |
| YK | prefix | letters | Krosno | województwo podkarpackie | no | Reserve with second voivodship letter Y according to regulation; no output recorded yet |
| RP | prefix | letters | Przemyśl | województwo podkarpackie | yes |  |
| YP | prefix | letters | Przemyśl | województwo podkarpackie | no | Reserve with second voivodship letter Y according to regulation; no output recorded yet |
| RZ | prefix | letters | Rzeszów | województwo podkarpackie | yes |  |
| YZ | prefix | letters | Rzeszów | województwo podkarpackie | no | Reserve with second voivodship letter Y according to regulation; no output recorded yet |
| RT | prefix | letters | Tarnobrzeg | województwo podkarpackie | yes |  |
| YT | prefix | letters | Tarnobrzeg | województwo podkarpackie | no | Reserve with second voivodship letter Y according to regulation; no output recorded yet |
| RBI | prefix | letters | powiat bieszczadzki | województwo podkarpackie | yes |  |
| YBI | prefix | letters | powiat bieszczadzki | województwo podkarpackie | no | Reserve with second voivodship letter Y according to regulation; no output recorded yet |
| RBR | prefix | letters | powiat brzozowski | województwo podkarpackie | yes |  |
| YBR | prefix | letters | powiat brzozowski | województwo podkarpackie | no | Reserve with second voivodship letter Y according to regulation; no output recorded yet |
| RDE | prefix | letters | powiat dębicki | województwo podkarpackie | yes |  |
| YDE | prefix | letters | powiat dębicki | województwo podkarpackie | no | Reserve with second voivodship letter Y according to regulation; no output recorded yet |
| RJA | prefix | letters | powiat jarosławski | województwo podkarpackie | yes |  |
| YJA | prefix | letters | powiat jarosławski | województwo podkarpackie | no | Reserve with second voivodship letter Y according to regulation; no output recorded yet |
| RJS | prefix | letters | powiat jasielski | województwo podkarpackie | yes |  |
| YJS | prefix | letters | powiat jasielski | województwo podkarpackie | yes | So far only on vintage license plates |
| RKL | prefix | letters | powiat kolbuszowski | województwo podkarpackie | yes |  |
| YKL | prefix | letters | powiat kolbuszowski | województwo podkarpackie | no | Reserve with second voivodship letter Y according to regulation; no output recorded yet |
| RKR | prefix | letters | powiat krośnieński | województwo podkarpackie | yes |  |
| YKR | prefix | letters | powiat krośnieński | województwo podkarpackie | yes | So far only on vintage license plates |
| RLS | prefix | letters | powiat leski | województwo podkarpackie | yes |  |
| YLS | prefix | letters | powiat leski | województwo podkarpackie | no | Reserve with second voivodship letter Y according to regulation; no output recorded yet |
| RLE | prefix | letters | powiat leżajski | województwo podkarpackie | yes |  |
| YLE | prefix | letters | powiat leżajski | województwo podkarpackie | no | Reserve with second voivodship letter Y according to regulation; no output recorded yet |
| RLU | prefix | letters | powiat lubaczowski | województwo podkarpackie | yes |  |
| YLU | prefix | letters | powiat lubaczowski | województwo podkarpackie | no | Reserve with second voivodship letter Y according to regulation; no output recorded yet |
| RLA | prefix | letters | powiat łańcucki | województwo podkarpackie | yes |  |
| YLA | prefix | letters | powiat łańcucki | województwo podkarpackie | no | Reserve with second voivodship letter Y according to regulation; no output recorded yet |
| RMI | prefix | letters | powiat mielecki | województwo podkarpackie | yes |  |
| YMI | prefix | letters | powiat mielecki | województwo podkarpackie | no | Reserve with second voivodship letter Y according to regulation; no output recorded yet |
| RNI | prefix | letters | powiat niżański | województwo podkarpackie | yes |  |
| YNI | prefix | letters | powiat niżański | województwo podkarpackie | no | Reserve with second voivodship letter Y according to regulation; no output recorded yet |
| RPR | prefix | letters | powiat przemyski | województwo podkarpackie | yes |  |
| YPR | prefix | letters | powiat przemyski | województwo podkarpackie | no | Reserve with second voivodship letter Y according to regulation; no output recorded yet |
| RPZ | prefix | letters | powiat przeworski | województwo podkarpackie | yes |  |
| YPZ | prefix | letters | powiat przeworski | województwo podkarpackie | no | Reserve with second voivodship letter Y according to regulation; no output recorded yet |
| RRS | prefix | letters | powiat ropczycko-sędziszowski | województwo podkarpackie | yes |  |
| YRS | prefix | letters | powiat ropczycko-sędziszowski | województwo podkarpackie | no | Reserve with second voivodship letter Y according to regulation; no output recorded yet |
| RZE | prefix | letters | powiat rzeszowski | województwo podkarpackie | yes |  |
| YZE | prefix | letters | powiat rzeszowski | województwo podkarpackie | no | Reserve with second voivodship letter Y according to regulation; no output recorded yet |
| RZZ | prefix | letters | powiat rzeszowski | województwo podkarpackie | yes | So far only on vintage license plates |
| YZZ | prefix | letters | powiat rzeszowski | województwo podkarpackie | no | Reserve with second voivodship letter Y according to regulation; no output recorded yet |
| RZR | prefix | letters | powiat rzeszowski | województwo podkarpackie | no | Additional code according to regulation; no output recorded yet (reserve) |
| YZR | prefix | letters | powiat rzeszowski | województwo podkarpackie | no | Reserve with second voivodship letter Y according to regulation; no output recorded yet |
| RSA | prefix | letters | powiat sanocki | województwo podkarpackie | yes |  |
| YSA | prefix | letters | powiat sanocki | województwo podkarpackie | no | Reserve with second voivodship letter Y according to regulation; no output recorded yet |
| RST | prefix | letters | powiat stalowowolski | województwo podkarpackie | yes |  |
| YST | prefix | letters | powiat stalowowolski | województwo podkarpackie | no | Reserve with second voivodship letter Y according to regulation; no output recorded yet |
| RSR | prefix | letters | powiat strzyżowski | województwo podkarpackie | yes |  |
| YSR | prefix | letters | powiat strzyżowski | województwo podkarpackie | no | Reserve with second voivodship letter Y according to regulation; no output recorded yet |
| RTA | prefix | letters | powiat tarnobrzeski | województwo podkarpackie | yes |  |
| YTA | prefix | letters | powiat tarnobrzeski | województwo podkarpackie | no | Reserve with second voivodship letter Y according to regulation; no output recorded yet |
| BI | prefix | letters | Białystok | województwo podlaskie | yes |  |
| BL | prefix | letters | Łomża | województwo podlaskie | yes |  |
| BS | prefix | letters | Suwałki | województwo podlaskie | yes |  |
| BAU | prefix | letters | powiat augustowski | województwo podlaskie | yes |  |
| BIA | prefix | letters | powiat białostocki | województwo podlaskie | yes |  |
| BIB | prefix | letters | powiat białostocki | województwo podlaskie | yes | So far only on vintage license plates |
| BBI | prefix | letters | powiat bielski | województwo podlaskie | yes |  |
| BGR | prefix | letters | powiat grajewski | województwo podlaskie | yes |  |
| BHA | prefix | letters | powiat hajnowski | województwo podlaskie | yes |  |
| BKL | prefix | letters | powiat kolneński | województwo podlaskie | yes |  |
| BLM | prefix | letters | powiat łomżyński | województwo podlaskie | yes |  |
| BMN | prefix | letters | powiat moniecki | województwo podlaskie | yes |  |
| BSE | prefix | letters | powiat sejneński | województwo podlaskie | yes |  |
| BSI | prefix | letters | powiat siemiatycki | województwo podlaskie | yes |  |
| BSK | prefix | letters | powiat sokólski | województwo podlaskie | yes |  |
| BSU | prefix | letters | powiat suwalski | województwo podlaskie | yes |  |
| BWM | prefix | letters | powiat wysokomazowiecki | województwo podlaskie | yes |  |
| BZA | prefix | letters | powiat zambrowski | województwo podlaskie | yes |  |
| GD | prefix | letters | Gdańsk | województwo pomorskie | yes |  |
| XD | prefix | letters | Gdańsk | województwo pomorskie | no | Reserve with the second voivodship letter X according to the regulation; no output recorded yet |
| GA | prefix | letters | Gdynia | województwo pomorskie | yes |  |
| XA | prefix | letters | Gdynia | województwo pomorskie | no | Reserve with the second voivodship letter X according to the regulation; no output recorded yet |
| GS | prefix | letters | Słupsk | województwo pomorskie | yes |  |
| XS | prefix | letters | Słupsk | województwo pomorskie | no | Reserve with the second voivodship letter X according to the regulation; no output recorded yet |
| GSP | prefix | letters | Sopot | województwo pomorskie | yes | Independent city with three-digit code |
| XSP | prefix | letters | Sopot | województwo pomorskie | no | Reserve with the second voivodship letter X according to the regulation; no output recorded yet |
| GBY | prefix | letters | powiat bytowski | województwo pomorskie | yes |  |
| XBY | prefix | letters | powiat bytowski | województwo pomorskie | no | Reserve with the second voivodship letter X according to the regulation; no output recorded yet |
| GCH | prefix | letters | powiat chojnicki | województwo pomorskie | yes |  |
| XCH | prefix | letters | powiat chojnicki | województwo pomorskie | no | Reserve with the second voivodship letter X according to the regulation; no output recorded yet |
| GCZ | prefix | letters | powiat człuchowski | województwo pomorskie | yes |  |
| XCZ | prefix | letters | powiat człuchowski | województwo pomorskie | no | Reserve with the second voivodship letter X according to the regulation; no output recorded yet |
| GDA | prefix | letters | powiat gdański | województwo pomorskie | yes |  |
| XDA | prefix | letters | powiat gdański | województwo pomorskie | yes | So far only on vintage license plates |
| GKA | prefix | letters | powiat kartuski | województwo pomorskie | yes |  |
| XKA | prefix | letters | powiat kartuski | województwo pomorskie | no | Reserve with the second voivodship letter X according to the regulation; no output recorded yet |
| GKY | prefix | letters | powiat kartuski | województwo pomorskie | yes | So far only on vintage license plates |
| XKY | prefix | letters | powiat kartuski | województwo pomorskie | no | Reserve with the second voivodship letter X according to the regulation; no output recorded yet |
| GKZ | prefix | letters | powiat kartuski | województwo pomorskie | yes | So far only on vintage license plates |
| XKZ | prefix | letters | powiat kartuski | województwo pomorskie | no | Reserve with the second voivodship letter X according to the regulation; no output recorded yet |
| GKS | prefix | letters | powiat kościerski | województwo pomorskie | yes |  |
| XKS | prefix | letters | powiat kościerski | województwo pomorskie | no | Reserve with the second voivodship letter X according to the regulation; no output recorded yet |
| GKW | prefix | letters | powiat kwidzyński | województwo pomorskie | yes |  |
| XKW | prefix | letters | powiat kwidzyński | województwo pomorskie | no | Reserve with the second voivodship letter X according to the regulation; no output recorded yet |
| GLE | prefix | letters | powiat lęborski | województwo pomorskie | yes |  |
| XLE | prefix | letters | powiat lęborski | województwo pomorskie | no | Reserve with the second voivodship letter X according to the regulation; no output recorded yet |
| GMB | prefix | letters | powiat malborski | województwo pomorskie | yes |  |
| XMB | prefix | letters | powiat malborski | województwo pomorskie | no | Reserve with the second voivodship letter X according to the regulation; no output recorded yet |
| GND | prefix | letters | powiat nowodworski | województwo pomorskie | yes |  |
| XND | prefix | letters | powiat nowodworski | województwo pomorskie | no | Reserve with the second voivodship letter X according to the regulation; no output recorded yet |
| GPU | prefix | letters | powiat pucki | województwo pomorskie | yes |  |
| XPU | prefix | letters | powiat pucki | województwo pomorskie | no | Reserve with the second voivodship letter X according to the regulation; no output recorded yet |
| GSL | prefix | letters | powiat słupski | województwo pomorskie | yes |  |
| XSL | prefix | letters | powiat słupski | województwo pomorskie | no | Reserve with the second voivodship letter X according to the regulation; no output recorded yet |
| GST | prefix | letters | powiat starogardzki | województwo pomorskie | yes |  |
| XST | prefix | letters | powiat starogardzki | województwo pomorskie | yes | So far only on vintage license plates |
| GSZ | prefix | letters | powiat sztumski | województwo pomorskie | yes |  |
| XSZ | prefix | letters | powiat sztumski | województwo pomorskie | no | Reserve with the second voivodship letter X according to the regulation; no output recorded yet |
| GTC | prefix | letters | powiat tczewski | województwo pomorskie | yes |  |
| XTC | prefix | letters | powiat tczewski | województwo pomorskie | no | Reserve with the second voivodship letter X according to the regulation; no output recorded yet |
| GWE | prefix | letters | powiat wejherowski | województwo pomorskie | yes |  |
| XWE | prefix | letters | powiat wejherowski | województwo pomorskie | yes | So far only on vintage license plates |
| GWO | prefix | letters | powiat wejherowski | województwo pomorskie | yes | So far only on vintage license plates |
| XWO | prefix | letters | powiat wejherowski | województwo pomorskie | no | Reserve with the second voivodship letter X according to the regulation; no output recorded yet |
| SB | prefix | letters | Bielsko-Biała | województwo śląskie | yes |  |
| IB | prefix | letters | Bielsko-Biała | województwo śląskie | no | Reserve with second voivodeship letter I according to regulation; no output recorded yet |
| SY | prefix | letters | Bytom | województwo śląskie | yes |  |
| IY | prefix | letters | Bytom | województwo śląskie | no | Reserve with second voivodeship letter I according to regulation; no output recorded yet |
| SH | prefix | letters | Chorzów | województwo śląskie | yes |  |
| IH | prefix | letters | Chorzów | województwo śląskie | no | Reserve with second voivodeship letter I according to regulation; no output recorded yet |
| SC | prefix | letters | Częstochowa | województwo śląskie | yes |  |
| IC | prefix | letters | Częstochowa | województwo śląskie | no | Reserve with second voivodeship letter I according to regulation; no output recorded yet |
| SD | prefix | letters | Dąbrowa Górnicza | województwo śląskie | yes |  |
| ID | prefix | letters | Dąbrowa Górnicza | województwo śląskie | no | Reserve with second voivodeship letter I according to regulation; no output recorded yet |
| SG | prefix | letters | Gliwice | województwo śląskie | yes |  |
| IG | prefix | letters | Gliwice | województwo śląskie | no | Reserve with second voivodeship letter I according to regulation; no output recorded yet |
| SJZ | prefix | letters | Jastrzębie-Zdrój | województwo śląskie | yes | Independent city with three-digit code |
| IJZ | prefix | letters | Jastrzębie-Zdrój | województwo śląskie | no | Reserve with second voivodeship letter I according to regulation; no output recorded yet |
| SJ | prefix | letters | Jaworzno | województwo śląskie | yes |  |
| IJ | prefix | letters | Jaworzno | województwo śląskie | no | Reserve with second voivodeship letter I according to regulation; no output recorded yet |
| SK | prefix | letters | Katowice | województwo śląskie | yes |  |
| IK | prefix | letters | Katowice | województwo śląskie | no | Reserve with second voivodeship letter I according to regulation; no output recorded yet |
| SM | prefix | letters | Mysłowice | województwo śląskie | yes |  |
| IM | prefix | letters | Mysłowice | województwo śląskie | no | Reserve with second voivodeship letter I according to regulation; no output recorded yet |
| SPI | prefix | letters | Piekary Śląskie | województwo śląskie | yes | Independent city with three-digit code |
| IPI | prefix | letters | Piekary Śląskie | województwo śląskie | no | Reserve with second voivodeship letter I according to regulation; no output recorded yet |
| SRS | prefix | letters | Ruda Śląska | województwo śląskie | yes | After the introduction of SL, only trailers, mopeds and vintage cars |
| IRS | prefix | letters | Ruda Śląska | województwo śląskie | no | Reserve with second voivodeship letter I according to regulation; no output recorded yet |
| SL | prefix | letters | Ruda Śląska | województwo śląskie | yes | Since 2001 for cars, motorcycles and tractors |
| IL | prefix | letters | Ruda Śląska | województwo śląskie | no | Reserve with second voivodeship letter I according to regulation; no output recorded yet |
| SR | prefix | letters | Rybnik | województwo śląskie | yes |  |
| IR | prefix | letters | Rybnik | województwo śląskie | no | Reserve with second voivodeship letter I according to regulation; no output recorded yet |
| SI | prefix | letters | Siemianowice Śląskie | województwo śląskie | yes |  |
| II | prefix | letters | Siemianowice Śląskie | województwo śląskie | no | Reserve with second voivodeship letter I according to regulation; no output recorded yet |
| SO | prefix | letters | Sosnowiec | województwo śląskie | yes |  |
| IO | prefix | letters | Sosnowiec | województwo śląskie | no | Reserve with second voivodeship letter I according to regulation; no output recorded yet |
| SW | prefix | letters | Świętochłowice | województwo śląskie | yes |  |
| IW | prefix | letters | Świętochłowice | województwo śląskie | no | Reserve with second voivodeship letter I according to regulation; no output recorded yet |
| ST | prefix | letters | Tychy | województwo śląskie | yes |  |
| IT | prefix | letters | Tychy | województwo śląskie | no | Reserve with second voivodeship letter I according to regulation; no output recorded yet |
| SZ | prefix | letters | Zabrze | województwo śląskie | yes |  |
| IZ | prefix | letters | Zabrze | województwo śląskie | no | Reserve with second voivodeship letter I according to regulation; no output recorded yet |
| SZO | prefix | letters | Żory | województwo śląskie | yes | Independent city with three-digit code |
| IZO | prefix | letters | Żory | województwo śląskie | no | Reserve with second voivodeship letter I according to regulation; no output recorded yet |
| SBE | prefix | letters | powiat będziński | województwo śląskie | yes |  |
| IBE | prefix | letters | powiat będziński | województwo śląskie | no | Reserve with second voivodeship letter I according to regulation; no output recorded yet |
| SE | prefix | letters | powiat będziński | województwo śląskie | yes | So far only on vintage license plates |
| IE | prefix | letters | powiat będziński | województwo śląskie | no | Reserve with second voivodeship letter I according to regulation; no output recorded yet |
| SBN | prefix | letters | powiat będziński | województwo śląskie | no | Additional code according to regulation; no output recorded yet (reserve) |
| IBN | prefix | letters | powiat będziński | województwo śląskie | no | Reserve with second voivodeship letter I according to regulation; no output recorded yet |
| SBI | prefix | letters | powiat bielski | województwo śląskie | yes |  |
| IBI | prefix | letters | powiat bielski | województwo śląskie | yes | So far only on vintage license plates |
| SCI | prefix | letters | powiat cieszyński | województwo śląskie | yes |  |
| ICI | prefix | letters | powiat cieszyński | województwo śląskie | yes | So far only on vintage license plates |
| SCN | prefix | letters | powiat cieszyński | województwo śląskie | yes | So far only on vintage license plates |
| ICN | prefix | letters | powiat cieszyński | województwo śląskie | no | Reserve with second voivodeship letter I according to regulation; no output recorded yet |
| SCZ | prefix | letters | powiat częstochowski | województwo śląskie | yes |  |
| ICZ | prefix | letters | powiat częstochowski | województwo śląskie | yes | Created in wptr.pl, no issued plate recorded yet |
| SGL | prefix | letters | powiat gliwicki | województwo śląskie | yes |  |
| IGL | prefix | letters | powiat gliwicki | województwo śląskie | yes | On motorcycle plates since July 2025 |
| SKL | prefix | letters | powiat kłobucki | województwo śląskie | yes |  |
| IKL | prefix | letters | powiat kłobucki | województwo śląskie | no | Reserve with second voivodeship letter I according to regulation; no output recorded yet |
| SLU | prefix | letters | powiat lubliniecki | województwo śląskie | yes |  |
| ILU | prefix | letters | powiat lubliniecki | województwo śląskie | no | Reserve with second voivodeship letter I according to regulation; no output recorded yet |
| SMI | prefix | letters | powiat mikołowski | województwo śląskie | yes |  |
| IMI | prefix | letters | powiat mikołowski | województwo śląskie | no | Reserve with second voivodeship letter I according to regulation; no output recorded yet |
| SMY | prefix | letters | powiat myszkowski | województwo śląskie | yes |  |
| IMY | prefix | letters | powiat myszkowski | województwo śląskie | no | Reserve with second voivodeship letter I according to regulation; no output recorded yet |
| SPS | prefix | letters | powiat pszczyński | województwo śląskie | yes |  |
| IPS | prefix | letters | powiat pszczyński | województwo śląskie | yes | So far only on vintage license plates |
| SRC | prefix | letters | powiat raciborski | województwo śląskie | yes |  |
| IRC | prefix | letters | powiat raciborski | województwo śląskie | yes | Only for historical motorcycles |
| SRB | prefix | letters | powiat rybnicki | województwo śląskie | yes |  |
| IRB | prefix | letters | powiat rybnicki | województwo śląskie | no | Reserve with second voivodeship letter I according to regulation; no output recorded yet |
| STA | prefix | letters | powiat tarnogórski | województwo śląskie | yes |  |
| ITA | prefix | letters | powiat tarnogórski | województwo śląskie | yes | So far only on vintage license plates |
| STR | prefix | letters | powiat tarnogórski | województwo śląskie | no | Additional code according to regulation; no output recorded yet (reserve) |
| ITR | prefix | letters | powiat tarnogórski | województwo śląskie | no | Reserve with second voivodeship letter I according to regulation; no output recorded yet |
| STN | prefix | letters | powiat tarnogórski | województwo śląskie | no | Additional code according to regulation; no output recorded yet (reserve) |
| ITN | prefix | letters | powiat tarnogórski | województwo śląskie | no | Reserve with second voivodeship letter I according to regulation; no output recorded yet |
| SBL | prefix | letters | powiat bieruńsko-lędziński | województwo śląskie | yes |  |
| IBL | prefix | letters | powiat bieruńsko-lędziński | województwo śląskie | no | Reserve with second voivodeship letter I according to regulation; no output recorded yet |
| SWD | prefix | letters | powiat wodzisławski | województwo śląskie | yes |  |
| IWD | prefix | letters | powiat wodzisławski | województwo śląskie | no | Reserve with second voivodeship letter I according to regulation; no output recorded yet |
| SWZ | prefix | letters | powiat wodzisławski | województwo śląskie | no | Additional code according to regulation; no output recorded yet (reserve) |
| IWZ | prefix | letters | powiat wodzisławski | województwo śląskie | no | Reserve with second voivodeship letter I according to regulation; no output recorded yet |
| SZA | prefix | letters | powiat zawierciański | województwo śląskie | yes |  |
| IZA | prefix | letters | powiat zawierciański | województwo śląskie | no | Reserve with second voivodeship letter I according to regulation; no output recorded yet |
| SZY | prefix | letters | powiat żywiecki | województwo śląskie | yes |  |
| IZY | prefix | letters | powiat żywiecki | województwo śląskie | no | Reserve with second voivodeship letter I according to regulation; no output recorded yet |
| TK | prefix | letters | Kielce | województwo świętokrzyskie | yes |  |
| TBU | prefix | letters | powiat buski | województwo świętokrzyskie | yes |  |
| TJE | prefix | letters | powiat jędrzejowski | województwo świętokrzyskie | yes |  |
| TKA | prefix | letters | powiat kazimierski | województwo świętokrzyskie | yes |  |
| TKI | prefix | letters | powiat kielecki | województwo świętokrzyskie | yes |  |
| TKC | prefix | letters | powiat kielecki | województwo świętokrzyskie | yes | So far only on vintage license plates |
| TKM | prefix | letters | powiat kielecki | województwo świętokrzyskie | no | Additional code according to regulation; no output recorded yet (reserve) |
| TKP | prefix | letters | powiat kielecki | województwo świętokrzyskie | no | Additional code according to regulation; no output recorded yet (reserve) |
| TKN | prefix | letters | powiat konecki | województwo świętokrzyskie | yes |  |
| TOP | prefix | letters | powiat opatowski | województwo świętokrzyskie | yes |  |
| TOS | prefix | letters | powiat ostrowiecki | województwo świętokrzyskie | yes |  |
| TPI | prefix | letters | powiat pińczowski | województwo świętokrzyskie | yes |  |
| TSA | prefix | letters | powiat sandomierski | województwo świętokrzyskie | yes |  |
| TSK | prefix | letters | powiat skarżyski | województwo świętokrzyskie | yes |  |
| TST | prefix | letters | powiat starachowicki | województwo świętokrzyskie | yes |  |
| TSZ | prefix | letters | powiat staszowski | województwo świętokrzyskie | yes |  |
| TLW | prefix | letters | powiat włoszczowski | województwo świętokrzyskie | yes |  |
| NE | prefix | letters | Elbląg | województwo warmińsko-mazurskie | yes |  |
| NO | prefix | letters | Olsztyn | województwo warmińsko-mazurskie | yes |  |
| NBA | prefix | letters | powiat bartoszycki | województwo warmińsko-mazurskie | yes |  |
| NBR | prefix | letters | powiat braniewski | województwo warmińsko-mazurskie | yes |  |
| NDZ | prefix | letters | powiat działdowski | województwo warmińsko-mazurskie | yes |  |
| NEB | prefix | letters | powiat elbląski | województwo warmińsko-mazurskie | yes |  |
| NEL | prefix | letters | powiat ełcki | województwo warmińsko-mazurskie | yes |  |
| NGI | prefix | letters | powiat giżycki | województwo warmińsko-mazurskie | yes |  |
| NIL | prefix | letters | powiat iławski | województwo warmińsko-mazurskie | yes |  |
| NKE | prefix | letters | powiat kętrzyński | województwo warmińsko-mazurskie | yes |  |
| NLI | prefix | letters | powiat lidzbarski | województwo warmińsko-mazurskie | yes |  |
| NMR | prefix | letters | powiat mrągowski | województwo warmińsko-mazurskie | yes |  |
| NNI | prefix | letters | powiat nidzicki | województwo warmińsko-mazurskie | yes |  |
| NNM | prefix | letters | powiat nowomiejski | województwo warmińsko-mazurskie | yes |  |
| NOE | prefix | letters | powiat olecki | województwo warmińsko-mazurskie | yes |  |
| NGO | prefix | letters | powiat gołdapski | województwo warmińsko-mazurskie | yes |  |
| NOL | prefix | letters | powiat olsztyński | województwo warmińsko-mazurskie | yes |  |
| NOZ | prefix | letters | powiat olsztyński | województwo warmińsko-mazurskie | yes | So far only on vintage license plates |
| NOP | prefix | letters | powiat olsztyński | województwo warmińsko-mazurskie | no | Additional code according to regulation; no output recorded yet (reserve) |
| NOS | prefix | letters | powiat ostródzki | województwo warmińsko-mazurskie | yes |  |
| NOT | prefix | letters | powiat ostródzki | województwo warmińsko-mazurskie | yes | Only for historic mopeds |
| NOX | prefix | letters | powiat ostródzki | województwo warmińsko-mazurskie | no | Additional code according to regulation; no output recorded yet (reserve) |
| NPI | prefix | letters | powiat piski | województwo warmińsko-mazurskie | yes |  |
| NSZ | prefix | letters | powiat szczycieński | województwo warmińsko-mazurskie | yes |  |
| NWE | prefix | letters | powiat węgorzewski | województwo warmińsko-mazurskie | yes |  |
| PK | prefix | letters | Kalisz | województwo wielkopolskie | yes |  |
| MK | prefix | letters | Kalisz | województwo wielkopolskie | no | Reserve with second voivodeship letter M according to regulation; no output recorded yet |
| PA | prefix | letters | Kalisz | województwo wielkopolskie | no | Additional code according to regulation; no output recorded yet (reserve) |
| MA | prefix | letters | Kalisz | województwo wielkopolskie | no | Reserve with second voivodeship letter M according to regulation; no output recorded yet |
| PKO | prefix | letters | Konin | województwo wielkopolskie | yes | Older code from Konin, next to PN |
| MKO | prefix | letters | Konin | województwo wielkopolskie | no | Reserve with second voivodeship letter M according to regulation; no output recorded yet |
| PN | prefix | letters | Konin | województwo wielkopolskie | yes |  |
| MN | prefix | letters | Konin | województwo wielkopolskie | no | Reserve with second voivodeship letter M according to regulation; no output recorded yet |
| PL | prefix | letters | Leszno | województwo wielkopolskie | yes |  |
| ML | prefix | letters | Leszno | województwo wielkopolskie | no | Reserve with second voivodeship letter M according to regulation; no output recorded yet |
| PO | prefix | letters | Poznań | województwo wielkopolskie | yes |  |
| MO | prefix | letters | Poznań | województwo wielkopolskie | no | Reserve with second voivodeship letter M according to regulation; no output recorded yet |
| PY | prefix | letters | Poznań | województwo wielkopolskie | yes | Possible for all types of vehicles since March 2022 |
| MY | prefix | letters | Poznań | województwo wielkopolskie | no | Reserve with second voivodeship letter M according to regulation; no output recorded yet |
| PX | prefix | letters | Poznań | województwo wielkopolskie | no | Additional code according to regulation; no output recorded yet (reserve) |
| MX | prefix | letters | Poznań | województwo wielkopolskie | no | Reserve with second voivodeship letter M according to regulation; no output recorded yet |
| PCH | prefix | letters | powiat chodzieski | województwo wielkopolskie | yes |  |
| MCH | prefix | letters | powiat chodzieski | województwo wielkopolskie | no | Reserve with second voivodeship letter M according to regulation; no output recorded yet |
| PCT | prefix | letters | powiat czarnkowsko-trzcianecki | województwo wielkopolskie | yes |  |
| MCT | prefix | letters | powiat czarnkowsko-trzcianecki | województwo wielkopolskie | no | Reserve with second voivodeship letter M according to regulation; no output recorded yet |
| PGN | prefix | letters | powiat gnieźnieński | województwo wielkopolskie | yes |  |
| MGN | prefix | letters | powiat gnieźnieński | województwo wielkopolskie | yes | Created in wptr.pl, no issued plate recorded yet |
| PGS | prefix | letters | powiat gostyński | województwo wielkopolskie | yes |  |
| MGS | prefix | letters | powiat gostyński | województwo wielkopolskie | no | Reserve with second voivodeship letter M according to regulation; no output recorded yet |
| PGO | prefix | letters | powiat grodziski | województwo wielkopolskie | yes |  |
| MGO | prefix | letters | powiat grodziski | województwo wielkopolskie | no | Reserve with second voivodeship letter M according to regulation; no output recorded yet |
| PJA | prefix | letters | powiat jarociński | województwo wielkopolskie | yes |  |
| MJA | prefix | letters | powiat jarociński | województwo wielkopolskie | no | Reserve with second voivodeship letter M according to regulation; no output recorded yet |
| PKA | prefix | letters | powiat kaliski | województwo wielkopolskie | yes |  |
| MKA | prefix | letters | powiat kaliski | województwo wielkopolskie | yes | Created in wptr.pl, no issued plate recorded yet |
| PKE | prefix | letters | powiat kępiński | województwo wielkopolskie | yes |  |
| MKE | prefix | letters | powiat kępiński | województwo wielkopolskie | no | Reserve with second voivodeship letter M according to regulation; no output recorded yet |
| PKL | prefix | letters | powiat kolski | województwo wielkopolskie | yes |  |
| MKL | prefix | letters | powiat kolski | województwo wielkopolskie | no | Reserve with second voivodeship letter M according to regulation; no output recorded yet |
| PKN | prefix | letters | powiat koniński | województwo wielkopolskie | yes |  |
| MKN | prefix | letters | powiat koniński | województwo wielkopolskie | no | Reserve with second voivodeship letter M according to regulation; no output recorded yet |
| PKS | prefix | letters | powiat kościański | województwo wielkopolskie | yes |  |
| MKS | prefix | letters | powiat kościański | województwo wielkopolskie | no | Reserve with second voivodeship letter M according to regulation; no output recorded yet |
| PKR | prefix | letters | powiat krotoszyński | województwo wielkopolskie | yes |  |
| MKR | prefix | letters | powiat krotoszyński | województwo wielkopolskie | no | Reserve with second voivodeship letter M according to regulation; no output recorded yet |
| PLE | prefix | letters | powiat leszczyński | województwo wielkopolskie | yes |  |
| MLE | prefix | letters | powiat leszczyński | województwo wielkopolskie | no | Reserve with second voivodeship letter M according to regulation; no output recorded yet |
| PMI | prefix | letters | powiat międzychodzki | województwo wielkopolskie | yes |  |
| MMI | prefix | letters | powiat międzychodzki | województwo wielkopolskie | no | Reserve with second voivodeship letter M according to regulation; no output recorded yet |
| PNT | prefix | letters | powiat nowotomyski | województwo wielkopolskie | yes |  |
| MNT | prefix | letters | powiat nowotomyski | województwo wielkopolskie | no | Reserve with second voivodeship letter M according to regulation; no output recorded yet |
| POB | prefix | letters | powiat obornicki | województwo wielkopolskie | yes |  |
| MOB | prefix | letters | powiat obornicki | województwo wielkopolskie | no | Reserve with second voivodeship letter M according to regulation; no output recorded yet |
| POS | prefix | letters | powiat ostrowski | województwo wielkopolskie | yes |  |
| MOS | prefix | letters | powiat ostrowski | województwo wielkopolskie | yes | Created in wptr.pl, no issued plate recorded yet |
| POT | prefix | letters | powiat ostrzeszowski | województwo wielkopolskie | yes |  |
| MOT | prefix | letters | powiat ostrzeszowski | województwo wielkopolskie | no | Reserve with second voivodeship letter M according to regulation; no output recorded yet |
| PP | prefix | letters | powiat pilski | województwo wielkopolskie | yes |  |
| MP | prefix | letters | powiat pilski | województwo wielkopolskie | no | Reserve with second voivodeship letter M according to regulation; no output recorded yet |
| PPL | prefix | letters | powiat pleszewski | województwo wielkopolskie | yes |  |
| MPL | prefix | letters | powiat pleszewski | województwo wielkopolskie | no | Reserve with second voivodeship letter M according to regulation; no output recorded yet |
| POZ | prefix | letters | powiat poznański | województwo wielkopolskie | yes | In addition to PZ; only mopeds and vintage cars |
| MOZ | prefix | letters | powiat poznański | województwo wielkopolskie | no | Reserve with second voivodeship letter M according to regulation; no output recorded yet |
| PZ | prefix | letters | powiat poznański | województwo wielkopolskie | yes |  |
| MZ | prefix | letters | powiat poznański | województwo wielkopolskie | no | Reserve with second voivodeship letter M according to regulation; no output recorded yet |
| PRA | prefix | letters | powiat rawicki | województwo wielkopolskie | yes |  |
| MRA | prefix | letters | powiat rawicki | województwo wielkopolskie | no | Reserve with second voivodeship letter M according to regulation; no output recorded yet |
| PSL | prefix | letters | powiat słupecki | województwo wielkopolskie | yes |  |
| MSL | prefix | letters | powiat słupecki | województwo wielkopolskie | no | Reserve with second voivodeship letter M according to regulation; no output recorded yet |
| PSZ | prefix | letters | powiat szamotulski | województwo wielkopolskie | yes |  |
| MSZ | prefix | letters | powiat szamotulski | województwo wielkopolskie | no | Reserve with second voivodeship letter M according to regulation; no output recorded yet |
| PSR | prefix | letters | powiat średzki | województwo wielkopolskie | yes |  |
| MSR | prefix | letters | powiat średzki | województwo wielkopolskie | no | Reserve with second voivodeship letter M according to regulation; no output recorded yet |
| PSE | prefix | letters | powiat śremski | województwo wielkopolskie | yes |  |
| MSE | prefix | letters | powiat śremski | województwo wielkopolskie | no | Reserve with second voivodeship letter M according to regulation; no output recorded yet |
| PTU | prefix | letters | powiat turecki | województwo wielkopolskie | yes |  |
| MTU | prefix | letters | powiat turecki | województwo wielkopolskie | yes | Since 2023 for motorcycles and mopeds |
| PWA | prefix | letters | powiat wągrowiecki | województwo wielkopolskie | yes |  |
| MWA | prefix | letters | powiat wągrowiecki | województwo wielkopolskie | no | Reserve with second voivodeship letter M according to regulation; no output recorded yet |
| PWL | prefix | letters | powiat wolsztyński | województwo wielkopolskie | yes |  |
| MWL | prefix | letters | powiat wolsztyński | województwo wielkopolskie | no | Reserve with second voivodeship letter M according to regulation; no output recorded yet |
| PWR | prefix | letters | powiat wrzesiński | województwo wielkopolskie | yes |  |
| MWR | prefix | letters | powiat wrzesiński | województwo wielkopolskie | no | Reserve with second voivodeship letter M according to regulation; no output recorded yet |
| PZL | prefix | letters | powiat złotowski | województwo wielkopolskie | yes |  |
| MZL | prefix | letters | powiat złotowski | województwo wielkopolskie | no | Reserve with second voivodeship letter M according to regulation; no output recorded yet |
| ZK | prefix | letters | Koszalin | województwo zachodniopomorskie | yes |  |
| ZS | prefix | letters | Szczecin | województwo zachodniopomorskie | yes |  |
| ZZ | prefix | letters | Szczecin | województwo zachodniopomorskie | no | Additional code according to regulation; no output recorded yet (reserve) |
| ZSW | prefix | letters | Świnoujście | województwo zachodniopomorskie | yes | Independent city with three-digit code |
| ZBI | prefix | letters | powiat białogardzki | województwo zachodniopomorskie | yes |  |
| ZCH | prefix | letters | powiat choszczeński | województwo zachodniopomorskie | yes |  |
| ZDR | prefix | letters | powiat drawski | województwo zachodniopomorskie | yes |  |
| ZGL | prefix | letters | powiat goleniowski | województwo zachodniopomorskie | yes |  |
| ZGY | prefix | letters | powiat gryficki | województwo zachodniopomorskie | yes |  |
| ZGR | prefix | letters | powiat gryfiński | województwo zachodniopomorskie | yes |  |
| ZKA | prefix | letters | powiat kamieński | województwo zachodniopomorskie | yes |  |
| ZKL | prefix | letters | powiat kołobrzeski | województwo zachodniopomorskie | yes |  |
| ZKO | prefix | letters | powiat koszaliński | województwo zachodniopomorskie | yes |  |
| ZLO | prefix | letters | powiat łobeski | województwo zachodniopomorskie | yes |  |
| ZMY | prefix | letters | powiat myśliborski | województwo zachodniopomorskie | yes |  |
| ZPL | prefix | letters | powiat policki | województwo zachodniopomorskie | yes |  |
| ZPY | prefix | letters | powiat pyrzycki | województwo zachodniopomorskie | yes |  |
| ZSL | prefix | letters | powiat sławieński | województwo zachodniopomorskie | yes |  |
| ZST | prefix | letters | powiat stargardzki | województwo zachodniopomorskie | yes |  |
| ZSZ | prefix | letters | powiat szczecinecki | województwo zachodniopomorskie | yes |  |
| ZSD | prefix | letters | powiat świdwiński | województwo zachodniopomorskie | yes |  |
| ZWA | prefix | letters | powiat wałecki | województwo zachodniopomorskie | yes |  |
| STY | prefix | letters | powiat tyski | województwo śląskie | no | Historically until 2001; Successor powiat bieruńsko-lędziński (SBL) |
| NOG | prefix | letters | powiat olecko-gołdapski | województwo warmińsko-mazurskie | no | Historical 1999–2001; County divided into olecki (NOE) and gołdapski (NGO). |
| DB | prefix | letters | powiat wałbrzyski | województwo dolnośląskie | no | Historically 2003–2012, when Wałbrzych belonged to the powiat; DB today city of Wałbrzych |
| BP | prefix | letters | województwo bialskopodlaskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| BA | prefix | letters | województwo bialskopodlaskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| BK | prefix | letters | województwo białostockie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| BT | prefix | letters | województwo białostockie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| BI | prefix | letters | województwo białostockie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| BB | prefix | letters | województwo bielskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| BL | prefix | letters | województwo bielskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| BO | prefix | letters | województwo bielskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| BY | prefix | letters | województwo bydgoskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| BG | prefix | letters | województwo bydgoskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| BD | prefix | letters | województwo bydgoskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| BC | prefix | letters | województwo bydgoskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| CH | prefix | letters | województwo chełmskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| CM | prefix | letters | województwo chełmskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| CU | prefix | letters | województwo chełmskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| CI | prefix | letters | województwo ciechanowskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| CN | prefix | letters | województwo ciechanowskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| CA | prefix | letters | województwo ciechanowskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| CZ | prefix | letters | województwo częstochowskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| CE | prefix | letters | województwo częstochowskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| EL | prefix | letters | województwo elbląskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| EG | prefix | letters | województwo elbląskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| GD | prefix | letters | województwo gdańskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| GK | prefix | letters | województwo gdańskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| GA | prefix | letters | województwo gdańskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| GN | prefix | letters | województwo gdańskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| GO | prefix | letters | województwo gorzowskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| GW | prefix | letters | województwo gorzowskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| JG | prefix | letters | województwo jeleniogórskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| JE | prefix | letters | województwo jeleniogórskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| JA | prefix | letters | województwo jeleniogórskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| KL | prefix | letters | województwo kaliskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| KZ | prefix | letters | województwo kaliskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| KP | prefix | letters | województwo kaliskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| KA | prefix | letters | województwo katowickie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| KT | prefix | letters | województwo katowickie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| KB | prefix | letters | województwo katowickie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| KC | prefix | letters | województwo katowickie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| KD | prefix | letters | województwo katowickie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| KX | prefix | letters | województwo katowickie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| KI | prefix | letters | województwo kieleckie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| KE | prefix | letters | województwo kieleckie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| KJ | prefix | letters | województwo kieleckie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| KN | prefix | letters | województwo konińskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| KM | prefix | letters | województwo konińskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| KO | prefix | letters | województwo koszalińskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| KG | prefix | letters | województwo koszalińskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| KR | prefix | letters | województwo krakowskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| KK | prefix | letters | województwo krakowskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| KW | prefix | letters | województwo krakowskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| KV | prefix | letters | województwo krakowskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| KS | prefix | letters | województwo krośnieńskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| KU | prefix | letters | województwo krośnieńskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| KH | prefix | letters | województwo krośnieńskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| LG | prefix | letters | województwo legnickie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| LC | prefix | letters | województwo legnickie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| LI | prefix | letters | województwo legnickie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| LE | prefix | letters | województwo leszczyńskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| LS | prefix | letters | województwo leszczyńskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| LN | prefix | letters | województwo leszczyńskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| LU | prefix | letters | województwo lubelskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| LL | prefix | letters | województwo lubelskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| LB | prefix | letters | województwo lubelskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| LO | prefix | letters | województwo łomżyńskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| LM | prefix | letters | województwo łomżyńskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| LA | prefix | letters | województwo łomżyńskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| LD | prefix | letters | województwo łódzkie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| LZ | prefix | letters | województwo łódzkie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| LF | prefix | letters | województwo łódzkie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| LW | prefix | letters | województwo łódzkie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| NS | prefix | letters | województwo nowosądeckie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| NO | prefix | letters | województwo nowosądeckie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| NA | prefix | letters | województwo nowosądeckie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| OL | prefix | letters | województwo olsztyńskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| ON | prefix | letters | województwo olsztyńskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| OT | prefix | letters | województwo olsztyńskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| OP | prefix | letters | województwo opolskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| OE | prefix | letters | województwo opolskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| OD | prefix | letters | województwo opolskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| OS | prefix | letters | województwo ostrołęckie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| OK | prefix | letters | województwo ostrołęckie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| PI | prefix | letters | województwo pilskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| PA | prefix | letters | województwo pilskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| PY | prefix | letters | województwo pilskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| PT | prefix | letters | województwo piotrkowskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| PK | prefix | letters | województwo piotrkowskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| PU | prefix | letters | województwo piotrkowskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| PL | prefix | letters | województwo płockie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| PC | prefix | letters | województwo płockie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| PB | prefix | letters | województwo płockie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| PO | prefix | letters | województwo poznańskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| PN | prefix | letters | województwo poznańskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| PZ | prefix | letters | województwo poznańskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| PW | prefix | letters | województwo poznańskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| PR | prefix | letters | województwo przemyskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| PM | prefix | letters | województwo przemyskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| RA | prefix | letters | województwo radomskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| RO | prefix | letters | województwo radomskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| RD | prefix | letters | województwo radomskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| RZ | prefix | letters | województwo rzeszowskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| RE | prefix | letters | województwo rzeszowskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| RW | prefix | letters | województwo rzeszowskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| SE | prefix | letters | województwo siedleckie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| SD | prefix | letters | województwo siedleckie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| ST | prefix | letters | województwo siedleckie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| SI | prefix | letters | województwo sieradzkie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| SA | prefix | letters | województwo sieradzkie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| SK | prefix | letters | województwo skierniewickie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| SN | prefix | letters | województwo skierniewickie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| SL | prefix | letters | województwo słupskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| SP | prefix | letters | województwo słupskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| SG | prefix | letters | województwo słupskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| SU | prefix | letters | województwo suwalskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| SW | prefix | letters | województwo suwalskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| SZ | prefix | letters | województwo szczecińskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| SC | prefix | letters | województwo szczecińskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| SM | prefix | letters | województwo szczecińskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| TG | prefix | letters | województwo tarnobrzeskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| TB | prefix | letters | województwo tarnobrzeskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| TA | prefix | letters | województwo tarnowskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| TN | prefix | letters | województwo tarnowskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| TO | prefix | letters | województwo toruńskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| TU | prefix | letters | województwo toruńskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| TY | prefix | letters | województwo toruńskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| WB | prefix | letters | województwo wałbrzyskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| WY | prefix | letters | województwo wałbrzyskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| WH | prefix | letters | województwo wałbrzyskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| WA | prefix | letters | województwo warszawskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| WS | prefix | letters | województwo warszawskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| WI | prefix | letters | województwo warszawskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| WU | prefix | letters | województwo warszawskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| WG | prefix | letters | województwo warszawskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| WF | prefix | letters | województwo warszawskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| WX | prefix | letters | województwo warszawskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| WZ | prefix | letters | województwo warszawskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| WT | prefix | letters | województwo warszawskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| WP | prefix | letters | województwo warszawskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| WL | prefix | letters | województwo włocławskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| WK | prefix | letters | województwo włocławskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| WE | prefix | letters | województwo włocławskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| WR | prefix | letters | województwo wrocławskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| WO | prefix | letters | województwo wrocławskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| WC | prefix | letters | województwo wrocławskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| WW | prefix | letters | województwo wrocławskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| ZA | prefix | letters | województwo zamojskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| ZM | prefix | letters | województwo zamojskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| ZG | prefix | letters | województwo zielonogórskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| ZE | prefix | letters | województwo zielonogórskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
| ZN | prefix | letters | województwo zielonogórskie | Polen | no | Historical 1976–2000 (black plate, still valid): first two of three letters |
