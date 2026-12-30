# IE (Irlanda)

91 registros: 31 activos, 60 históricos.

## Sistema actual
- Desde 2013, `261-D-12345` (año, semestre, código, número de serie); antes, a partir de 1987, `87-D-12345`. El código va en el centro (`embedded`).
- 26 códigos actuales. La placa lleva además el nombre en irlandés (en `notes`).
- LK, TN, TS, WD: suprimidos en 2014, pero se siguen asignando a vehículos importados con primera matriculación hasta 2013; por eso `is_active: true`.
- `parent_region` = provincia histórica (Leinster, Munster, Connacht, Ulster).

## Antes de 1987
- 60 códigos históricos según el esquema británico (`IF 1234`, `AIF 123`, `123 AIF`). Posición `embedded`; `prefix` en el caso del código de una letra Z.
- Base: S.I. 14/1958 (oficial), más SI, ZG, ZS, IV, IS, GI, añadidos en 1982–1985 (Wikipedia, dereklehane.ie).
- Los años que figuran en `notes` indican el inicio aproximado.
- Según S.I. 14/1958, ZX corresponde a Kerry (oldclassiccar.co.uk discrepa e indica Kildare).
- Hoy se puede elegir ZV en todo el país para vehículos de más de 30 años (`is_active: true`).

## No incluido
- ZZ (matriculación temporal, sin vinculación geográfica), placas de concesionario, CD.
- Los códigos de Irlanda del Norte figuran en GB.json.
