# Brasilien (BR)

**Aktuell:** Seit September 2018 Mercosur-Platte `ABC1D23` (zuerst Rio de Janeiro, landesweit bis 2020). Graue RENAVAM-Platten `ABC·1234` (1990 bis etwa 2020) bleiben gültig. Die ersten drei Buchstaben zeigen die Unidade federativa der Erstzulassung; die Kombination bleibt beim Fahrzeug. Auf der aktuellen Mercosur-Platte stehen `BRASIL`, Mercosur-Zeichen, Brasilienflagge und `BR`, aber keine UF-Sigla und kein Gemeindename. Frühe Mercosur-Platten (Sep.–Nov. 2018) trugen noch Staatsflagge und Gemeindewappen; Resolução 748/2018 hat das gestrichen.

`is_active: true` gilt nur für die Dreibuchstaben-Präfixe der zuletzt belegten Serie jeder UF (Stand Dezember 2026). Innerhalb der Serie wird fortlaufend vergeben; frühe Präfixe können schon erschöpft sein. UF-Siglas und Gemeindenamen stehen nur noch auf der Tarjeta grauer Platten und sind deshalb `false`.

**Historisch erfasst:**
- Siglen der 27 UFs; `GB`, `Distrito Federal` und `Guanabara` für Rio vor 1975 bzw. 1960.
- Alle vergebenen Dreibuchstaben-Präfixe ab 1990, einzeln ausgeschrieben. `SAV` ist geteilt: São Paulo nur `SAV 0001–1000` (ab 09/2009), der Rest später Ceará.
- `RIO` (Rio de Janeiro, ab 09/2018).
- „Placa paulistinha“ (São Paulo, bundesrechtlich nicht anerkannt): `S`, `SA`, `SB`, `SC`, `SG`, `SJ`, `SO`, `SP`, `SR`, `SS`, `ST`.
- Alle 5571 IBGE-Gemeindenamen, die auf der Tarjeta stehen konnten. Lange Namen durften die DETRANs kürzen; Kürzungen sind nicht erfasst, nur der amtliche Name. 232 Namen kommen in mehr als einem Staat vor und sind über `parent_region` unterschieden.

**Sonderfälle und Lücken:**
- `position` ist `prefix`, weil das Schema kein oberes Band kennt. Gemeint ist die Aufschrift über bzw. am Anfang der Kombination.
- Keine bundesweite Mastertabelle der Serien gefunden. Grundlage ist die spanische Wikipedia (Dezember 2026, mit SENATRAN-Verweisen), gegen die englische Wikipedia (Januar 2026) und vehiclesdb geprüft. Paraná `VDB–VGX` ist durch SENATRAN-Despacho 10438 bestätigt.
- Piauí `VGY–VHJ` ist aufgenommen (alphabetische Liste mit Despacho 11957); die Staatentabelle derselben Seite setzt „cita requerida“, der Despacho-Text wurde nicht gelesen.
- Acre `VHK–VHP` fehlt: nur unbelegte Angabe, und die Staatentabelle überschneidet sich mit Piauí `VHJ`. Letzte belegte Acre-Serie bleibt `SQQ–SQU`.
- Ältere Listen enden kürzer bei Santa Catarina (`TPI–TQE` statt `TPI–TQN`), Tocantins (`TVA–TVD` statt `TVA–TVJ`), Pernambuco (`UHJ–UII` statt `UHJ–UIU`) und Amapá (`UKO–UKQ` statt `UKO–UKR`). Aufgenommen ist die Dezember-2026-Liste.
- Zwei-Buchstaben-Präfixe 1970–1990 wurden Gemeinden zugeteilt, aber keine vollständige nationale Liste gefunden. Einzelbeispiele (`FS` Itaguaí, `KN` Paracambi, Taxi `TA` Rio) sind nicht als Liste aufgenommen.
- 1901–1941 und 1941–1969: Gemeindenamen standen teils auf der Platte, ohne standardisierte Codes und ohne vollständige Liste.
- Historische Siglen `FN` (Fernando de Noronha) und `AR` (Acre) nur in einer fehlerhaften Sekundärquelle; nicht aufgenommen.
- Keine Sonderkennzeichen (Diplomaten, Behörden, offizielle Fahrzeuge).
