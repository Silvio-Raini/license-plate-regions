# South Korea (KR)

**Current:** Private vehicles have not had any regional information since 2004. Only yellow plates on commercial vehicles (excluding rental cars) continue to bear one of the 17 provincial and city codes (`is_active: true`). Older private plates with the region are still on the road.

**Motorcycles:** Province and district plates (e.g. 서울 강남; unit 시/군/구 omitted). Since March 20, 2026, nationwide plates without a region; the old format only exists in exceptional cases. That's why all `is_active: false`. 세종 has no district suffix and is only available as a province abbreviation in the JSON. The list of 229 districts is checked against Namuwiki and the Korean Wikipedia.

**Special cases:**
- Gwangju and South Jeolla have formed Jeonnam-Gwangju since July 1, 2026. The license plate announcement continues 광주 and 전남; a new abbreviation has not been specified.
- For commercial trucks, a nationwide plate without a region is being considered but has not yet been decided.
- Construction equipment used the same provincial abbreviations until November 25, 2022.

**Gaps:**
- Historical district names: The renamings from 1984 to 1994 (except through city surveys from 1986 to 1989) are not completely recorded, e.g. E.g. 춘성, 원성, 천원, 의창.
- For historical motorcycle plates, the spelling is derived from today's rule. Some old plates also had 시/군/구.
- Plates before 1973 are not evaluated.
- Military (including US armed forces) and diplomats are left out.
