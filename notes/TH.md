# Thailand (TH)

## Current system
Registration by the Department of Land Transport. Cars: serial letters and up to four digits, including the full province name in Thai script; on the motorcycle it is in the middle row. Bus and truck plates also have “THAILAND” and a provincial numeric code.

## Dataset
- 77 province names (76 provinces and Bangkok) plus Betong (district in Yala), `position: suffix` (below the number; the four allowed values have no "below").
- 77 number codes for bus/truck, `position: embedded`. Betong does not have a numerical code.
- 3 documented historical abbreviations.
- `parent_region` is "Thailand" (no administrative level above province); near Betong the province of Yala.

## Special cases
- The serial letters indicate the vehicle class, not the region, and are not recorded.
- The numerical codes are not identical to ISO 3166-2:TH or the Ministry of the Interior codes.
- Foreign plates (Latin transliteration with "THAILAND") show the province number code at the bottom right.

## Gaps
- Provincial abbreviations before 1975: only ก.ท. is documented; A complete list of the abbreviations used on plates at the time was not found.
- Abbreviated provincial names were in use in 1997-1998; Only the examples กทม and ชม are documented.
- Numerical codes: second source is an observation from 2009 (Fuller). For Bueng Kan (38, since 2011) there is only one source of plate; the DLT GPS system uses a different, three-digit count (there 309).
