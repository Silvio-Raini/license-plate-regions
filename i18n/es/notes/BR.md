# Brasil (BR)

**Actual:** Desde septiembre de 2018 Placa Mercosur `ABC1D23` (primera Río de Janeiro, a nivel nacional hasta 2020). Las placas grises RENAVAM `ABC·1234` (1990 hasta aproximadamente 2020) siguen siendo válidas. Las tres primeras letras muestran la Unidade federativa de la primera aprobación; la combinación permanece con el vehículo. La placa del Mercosur actual tiene `BRASIL`, símbolo del Mercosur, bandera de Brasil y `BR`, pero ningún signo de UF ni nombre de comunidad. Las primeras placas del Mercosur (septiembre-noviembre de 2018) todavía llevaban la bandera nacional y el escudo municipal; La Resolución 748/2018 eliminó eso.

`is_active: true` solo aplica para los prefijos de tres letras de la serie ocupada más recientemente de cada UF (a diciembre de 2026). Los premios se otorgan de forma continua dentro de la serie; Es posible que los primeros prefijos ya estén agotados. UF Siglas y nombres de comunidades sólo están en la tarjeta de placas grises y por lo tanto son `false`.

**Registrado históricamente:**
- Signos de las 27 UF; `GB`, `Distrito Federal` y `Guanabara` para Río antes de 1975 y 1960, respectivamente.
- Todos los prefijos de tres letras asignados desde 1990, deletreados individualmente. `SAV` se divide: São Paulo sólo `SAV 0001–1000` (desde 09/2009), el resto después Ceará.
- `RIO` (Río de Janeiro, desde el 09/2018).
- “Placa paulistinha” (São Paulo, no reconocida por la ley federal): `S`, `SA`, `SB`, `SC`, `SG`, `SJ`, `SO`, `SP`, `SR`, `SS`, `ST`.
- Los 5571 nombres de comunidades del IBGE que puedan aparecer en la tarjeta. A los DETRAN se les permitió acortar nombres largos; No se registran reducciones, sólo el nombre oficial. 232 nombres aparecen en más de un estado y se diferencian por `parent_region`.

**Casos especiales y lagunas jurídicas:**
- `position` es `prefix` porque el esquema no reconoce una banda superior. Esto se refiere a la inscripción arriba o al comienzo de la combinación.
- No se encontró ninguna tabla maestra de series a nivel nacional. La base es la Wikipedia en español (diciembre de 2026, con referencias del SENATRAN), cotejada con la Wikipedia en inglés (enero de 2026) y vehículosdb. Paraná `VDB–VGX` está confirmado por SENATRAN-Despacho 10438.
- Se incluye Piauí `VGY–VHJ` (lista alfabética con Despacho 11957); la tabla de estados en la misma página dice “cita requerida”, el texto del Despacho no fue leído.
- Falta Acre `VHK–VHP`: sólo información sin fundamento, y la tabla estatal se superpone con Piauí `VHJ`. La última serie de acres ocupados sigue siendo `SQQ–SQU`.
- Las listas más antiguas terminan más cortas en Santa Catarina (`TPI–TQE` en lugar de `TPI–TQN`), Tocantins (`TVA–TVD` en lugar de `TVA–TVJ`), Pernambuco (`UHJ–UII` en lugar de `UHJ–UIU`) y Amapá (`UKO–UKQ` en lugar de `UKO–UKR`). Se incluye la lista de diciembre de 2026.
- Se asignaron prefijos de dos letras 1970–1990 a los municipios, pero no se encontró una lista nacional completa. Los ejemplos individuales (`FS` Itaguaí, `KN` Paracambi, Taxi `TA` Rio) no se incluyen como lista.
- 1901–1941 y 1941–1969: Algunos nombres de comunidades aparecían en la placa, sin códigos estandarizados y sin una lista completa.
- Símbolos históricos `FN` (Fernando de Noronha) y `AR` (Acre) sólo en una fuente secundaria incorrecta; no incluido.
- No matrículas especiales (diplomáticos, autoridades, vehículos oficiales).
