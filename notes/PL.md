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
