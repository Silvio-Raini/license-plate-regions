# Brazil (BR)

**Current:** Mercosur plate `ABC1D23` since September 2018 (first in Rio de Janeiro, nationwide by 2020). Gray RENAVAM plates `ABC·1234` (1990 to about 2020) remain valid. The first three letters indicate the Unidade federativa of first registration; the combination stays with the vehicle. The current Mercosur plate bears `BRASIL`, the Mercosur emblem, the Brazilian flag and `BR`, but no UF abbreviation and no municipality name. Early Mercosur plates (September–November 2018) still bore the state flag and the municipal coat of arms; Resolução 748/2018 abolished this.

`is_active: true` applies only to the three-letter prefixes of the most recently documented series of each UF (as of December 2026). Within a series, prefixes are assigned sequentially; early prefixes may already be exhausted. UF abbreviations and municipality names now appear only on the tarjeta of gray plates and are therefore `false`.

**Historical codes recorded:**
- Abbreviations of the 27 UFs; `GB`, `Distrito Federal` and `Guanabara` for Rio before 1975 or 1960, as applicable.
- All three-letter prefixes assigned from 1990 onward, each listed individually. `SAV` is split: São Paulo only `SAV 0001–1000` (from September 2009), the rest later went to Ceará.
- `RIO` (Rio de Janeiro, from September 2018).
- “Placa paulistinha” (São Paulo, not recognized under federal law): `S`, `SA`, `SB`, `SC`, `SG`, `SJ`, `SO`, `SP`, `SR`, `SS`, `ST`.
- All 5,571 IBGE municipality names that could appear on the tarjeta. The DETRANs were allowed to shorten long names; shortened forms are not recorded, only the official name. 232 names occur in more than one state and are distinguished by `parent_region`.

**Special cases and gaps:**
- `position` is `prefix` because the schema has no top band. This refers to the inscription above or at the start of the combination.
- No nationwide master table of the series was found. The basis is the Spanish Wikipedia (December 2026, with SENATRAN references), checked against the English Wikipedia (January 2026) and vehiclesdb. Paraná `VDB–VGX` is confirmed by SENATRAN Despacho 10438.
- Piauí `VGY–VHJ` is included (alphabetical list with Despacho 11957); the table of states on the same page marks it “cita requerida”, and the text of the Despacho was not read.
- Acre `VHK–VHP` is missing: only an undocumented claim, and the table of states overlaps with Piauí `VHJ`. The last documented Acre series remains `SQQ–SQU`.
- Older lists end earlier for Santa Catarina (`TPI–TQE` instead of `TPI–TQN`), Tocantins (`TVA–TVD` instead of `TVA–TVJ`), Pernambuco (`UHJ–UII` instead of `UHJ–UIU`) and Amapá (`UKO–UKQ` instead of `UKO–UKR`). The December 2026 list is the one included.
- Two-letter prefixes from 1970–1990 were allocated to municipalities, but no complete national list was found. Individual examples (`FS` Itaguaí, `KN` Paracambi, taxi `TA` Rio) are not included as a list.
- 1901–1941 and 1941–1969: municipality names sometimes appeared on the plate, with no standardized codes and no complete list.
- Historical abbreviations `FN` (Fernando de Noronha) and `AR` (Acre) appear only in an erroneous secondary source; not included.
- No special plates (diplomats, authorities, official vehicles).
