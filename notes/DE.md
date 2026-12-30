# Germany (DE)

## System

- The distinguishing symbol (1-3 letters, also with Ä, Ö, Ü) is at the front and indicates the registration district (district or independent city).
- Since November 1, 2012, a district can issue several characters (license plate liberalization, "old license plates"). A character can also belong to several districts.

## Status of data

769 characters: 714 active, 55 not active.

- Not active: 52 expiring characters as well as OVP, UER and WBG (defined according to KBA, but not output).
- 28 active characters also expire in an earlier circle (e.g. AM, C, L, HZ). This is in `notes`.

## Modeling

- One object per character. Several districts are separated by " / " in `region_name`, and in BK there are also two countries in `parent_region`.
- Previous cancellations of a sign that is still active today in individual old districts (apart from those mentioned by the KBA) are not recorded.

## Special cases

- SNH: active again since October 1st, 2026 (still expiring in the KBA list from April 16th, 2026).
- VIB: District of Mühldorf a.Inn added (issue documented since January 2nd, 2019, missing from the KBA list).
- MU (Munich district, since January 19, 2026) and MUC (City of Munich) are new abbreviations.
- BU, SPR, NRÜ: Return to the Hanover region announced for 2027, still `is_active: false`.

## Excluded

- Federal, state, police, military and diplomatic license plates (BD, BP, BW, BWL, BYL, BBL, HEL, LSA, LSN, MVL, NL, NRW, RPL, SAL, SH, THL, THW, X, Y, 0).
- ROH (Rotenburg in Hanover): completely exchanged in 1995.
- License plates before 1956 and GDR license plates.
- "AG": empty entry in a Wikipedia list, without evidence.

## Gaps

- The latest KBA list (as of December 5th, 2026) was not available. The text from the issue dated April 16, 2026 was used; only section A was compared with the version dated December 5, 2026 (identical).
- Reintroduction and repeal data and "Derived from" data come from Wikipedia only.
