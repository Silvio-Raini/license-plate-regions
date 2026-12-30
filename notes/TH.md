# Thailand (TH)

## Current system
Registration is handled by the Department of Land Transport. Passenger cars: series letters and up to four digits, with the province name written out in full in Thai script below; on motorcycles it appears on the middle line. Bus and truck plates additionally bear “THAILAND” and a numeric code for the province.

## Dataset
- 77 province names (76 provinces and Bangkok) plus Betong (a district in Yala), `position: suffix` (below the number; the four permitted values do not include “below”).
- 77 numeric codes for buses/trucks, `position: embedded`. Betong has no numeric code.
- 3 documented historical abbreviations.
- `parent_region` is “Thailand” (no administrative level above the province); for Betong, it is Yala Province.

## Special cases
- The series letters denote the vehicle class, not the region, and are not recorded.
- The numeric codes are identical neither to ISO 3166-2:TH nor to the codes of the Ministry of Interior.
- Plates for use abroad (Latin transliteration with “THAILAND”) show the province's numeric code at the bottom right.

## Gaps
- Province abbreviations before 1975: only ก.ท. is documented; no complete list of the abbreviations used on plates at the time could be found.
- Abbreviated province names were in use from 1997 to 1998; only the examples กทม and ชม are documented.
- Numeric codes: the second source is an observation from 2009 (Fuller). For Bueng Kan (38, since 2011) there is only one plate source; the DLT's GPS system uses a different, three-digit numbering (309 there).
