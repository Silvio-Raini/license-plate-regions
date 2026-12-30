# Poland (PL)

**Current:** The first two or three characters indicate the voivodeship (1st letter) and the powiat or city with powiat status. The legal basis is Annex 13 to Regulation Dz.U. 2024 poz. 1709, with the amendments 2025 poz. 939 and 2026 poz. 891. Reduced-size plates bear only the voivodeship letter; individual and temporary plates bear a letter plus a digit (0–9).

**Contents:** Voivodeship letters, letter-digit codes, all powiat codes (380 powiats), STY, NOG, DB (discontinued) and the codes of the 1976–2000 system (`Poland` as parent region).

**On the rule for `is_active`:** The main letter with the first code of a powiat is active, as are further codes for which wptr.pl lists an issue. The remaining codes allocated in the regulation (mainly those with the second voivodeship letter) are held in reserve with `false`. This is the compiler's own interpretation. LVB, ICZ, JNT, MGN, MKA and MOS are active and have been set up on wptr.pl, but no plate has been recorded for them yet.

**Special cases**
- Codes from different eras occur twice (e.g. PL: Płock until 2000, today Leszno).
- Warsaw has many W codes; the city districts are given in `notes`.
- The English Wikipedia lists XD, VW, MO, YZ, IK, JR, AE for cities. wptr.pl shows no issue (apparently connected with reduced-size plates), so they are listed as reserve.

**Gaps**
- Systems before 1976 (including 1956–1976, invalid since 1983) are missing.
- Temporary codes from 1976 (letter + digit) are missing.
- Never-used 1976 combinations (BS, CO, EB, GR, KF, KY, PE, TE, TW, SB, SF, SO, ZC, OR, WM, WV) have been omitted.
- Service and government authority plates (H…) are excluded as specified.
