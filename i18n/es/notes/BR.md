# Brasil (BR)

**Actual:** Placa Mercosur `ABC1D23` desde septiembre de 2018 (primero en Rio de Janeiro y en todo el país a más tardar en 2020). Las placas grises RENAVAM `ABC·1234` (de 1990 a 2020 aproximadamente) siguen siendo válidas. Las tres primeras letras indican la Unidade federativa de la primera matriculación; la combinación permanece con el vehículo. La placa Mercosur actual lleva `BRASIL`, el emblema del Mercosur, la bandera de Brasil y `BR`, pero ninguna sigla de UF ni nombre de municipio. Las primeras placas Mercosur (septiembre–noviembre de 2018) todavía llevaban la bandera del estado y el escudo municipal; la Resolução 748/2018 los suprimió.

`is_active: true` se aplica solo a los prefijos de tres letras de la última serie documentada de cada UF (datos de diciembre de 2026). Dentro de la serie, la asignación es consecutiva; los primeros prefijos pueden estar ya agotados. Las siglas de UF y los nombres de municipios ya solo figuran en la tarjeta de las placas grises y por eso están en `false`.

**Códigos históricos registrados:**
- Siglas de las 27 UF; `GB`, `Distrito Federal` y `Guanabara` para Rio antes de 1975 o de 1960, según el caso.
- Todos los prefijos de tres letras asignados desde 1990, enumerados uno por uno. `SAV` está dividido: São Paulo solo `SAV 0001–1000` (desde septiembre de 2009), el resto más tarde para Ceará.
- `RIO` (Rio de Janeiro, desde septiembre de 2018).
- «Placa paulistinha» (São Paulo, no reconocida por la legislación federal): `S`, `SA`, `SB`, `SC`, `SG`, `SJ`, `SO`, `SP`, `SR`, `SS`, `ST`.
- La totalidad de los 5.571 nombres de municipios del IBGE que podían figurar en la tarjeta. Los DETRAN podían acortar los nombres largos; las formas acortadas no están registradas, solo el nombre oficial. 232 nombres existen en más de un estado y se distinguen mediante `parent_region`.

**Casos especiales y lagunas:**
- `position` es `prefix` porque el esquema no contempla una banda superior. Se refiere a la inscripción situada encima o al principio de la combinación.
- No se encontró ninguna tabla maestra nacional de las series. La base es la Wikipedia en español (diciembre de 2026, con referencias a la SENATRAN), cotejada con la Wikipedia en inglés (enero de 2026) y vehiclesdb. Paraná `VDB–VGX` está confirmado por el Despacho 10438 de la SENATRAN.
- Piauí `VGY–VHJ` está incluido (lista alfabética con el Despacho 11957); la tabla de estados de la misma página lleva la marca «cita requerida» y el texto del Despacho no se leyó.
- Falta Acre `VHK–VHP`: solo hay un dato no documentado y la tabla de estados se solapa con Piauí `VHJ`. La última serie documentada de Acre sigue siendo `SQQ–SQU`.
- Las listas más antiguas terminan antes en Santa Catarina (`TPI–TQE` en lugar de `TPI–TQN`), Tocantins (`TVA–TVD` en lugar de `TVA–TVJ`), Pernambuco (`UHJ–UII` en lugar de `UHJ–UIU`) y Amapá (`UKO–UKQ` en lugar de `UKO–UKR`). Se incluye la lista de diciembre de 2026.
- Los prefijos de dos letras de 1970–1990 se asignaban a municipios, pero no se encontró ninguna lista nacional completa. Los ejemplos aislados (`FS` Itaguaí, `KN` Paracambi, taxi `TA` Rio) no se incluyen como lista.
- 1901–1941 y 1941–1969: los nombres de municipios figuraban en algunos casos en la placa, sin códigos normalizados ni lista completa.
- Las siglas históricas `FN` (Fernando de Noronha) y `AR` (Acre) solo aparecen en una fuente secundaria errónea; no incluidas.
- Sin placas especiales (diplomáticos, organismos públicos, vehículos oficiales).
