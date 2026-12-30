# Germany (DE)

## System

- The distinguishing code (1–3 letters, which may include Ä, Ö, Ü) comes first and denotes the registration district (rural district or independent city).
- Since 1 November 2012, a district has been allowed to issue several codes (license plate liberalization, “former plate codes”). A code may also belong to several districts.

## State of the data

769 codes: 714 active, 55 inactive.

- Inactive: 52 codes listed by the KBA as being phased out, plus OVP, UER and WBG (according to the KBA, designated but not issued; as a result, OVP and UER are in practice also being phased out).
- 28 active codes are additionally being phased out in a former district (e.g. AM, C, L, HZ). This is noted in `notes`.

## Modelling

- One object per code. Multiple districts are listed in `region_name` separated by “ / ”; for BK, two federal states are also listed in `parent_region`.
- Past abolitions of a still-active code in individual former districts (apart from those listed by the KBA) are not recorded.

## Special cases

- SNH: active again since 1 October 2026 (still listed as being phased out in the KBA list of 16 April 2026).
- VIB: district of Mühldorf a.Inn added (documented as having been issued since 2 January 2019; missing from the KBA list).
- MU (district of Munich, since 19 January 2026) and MUC (city of Munich) are new codes.
- BU, SPR, NRÜ: return in the Hanover Region announced for 2027; still `is_active: false`.

## Excluded

- Federal, state, police, military and diplomatic plates (BD, BP, BW, BWL, BYL, BBL, HEL, LSA, LSN, MVL, NL, NRW, RPL, SAL, SH, THL, THW, X, Y, 0).
- ROH (Rotenburg in Hannover): all plates exchanged in 1995.
- Pre-1956 plates and GDR plates.
- “AG”: empty record in a Wikipedia list, with no evidence.

## Gaps

- The latest KBA list (as of 5 December 2026) could not be retrieved in full. The text of the edition of 16 April 2026 was used; only section A was compared with the version of 5 December 2026 (identical).
- Data on reintroduction and abolition, as well as “Derived from”, come solely from Wikipedia.
