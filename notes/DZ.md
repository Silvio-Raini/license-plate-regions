# Algeria (DZ)

## Current system
Purely numeric since 1975: serial number, three-digit group (vehicle class and year), and the two-digit wilaya at the end. The wilaya appears as `suffix`. Codes `01` to `58` are assigned. Since January 2022, codes `49` to `58` have applied to the wilayas created in 2019.

## Dataset
104 records: 58 active, 46 inactive.

- `01`–`58`: current wilayas.
- `59`–`69`: laid down in the Journal officiel of 15 July 2026, to be assigned from 1 January 2027. Not yet in use on 30 December 2026, hence `is_active: false`.
- `91`–`94`: French département codes, 1951–1957.
- `9A`–`9M`, `9R`, `9T`, `8A`, `8B`: département codes, 1957–1963.
- `A`–`T`, excluding `I`, `N`, `O`, `P`, `Q`, `U`: letter prefixes from 1963 until the changeover in 1975.

## Not recorded
- `AL`: country identifier until 1951, not a regional code. The digit following it denoted series, not the three départements.
- Diplomats, military, presidency, `WW`, transit.
- Vehicle class and year of manufacture in the middle group.

## Gaps
- `9N` (Aumale) and `9P` (Bougie): one source gives these codes for 1958–1959, while the German Wikipedia says they were not assigned. Not included.
- The sources disagree on whether the letter series ended as early as 1975 or only in 1976. The dataset cites the decree of 23 June 1975.
- An announced uniform nationwide number without a wilaya was in preparation in late 2022 and again in 2025; no introduction date is documented in the sources retrieved.
