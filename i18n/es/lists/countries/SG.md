# Singapur (SG)

- Continente: Asia
- Registros: 2 (1 activos, 1 inactivos)
- Datos: [`SG.json`](../../data/countries/SG.json)
- Notas: [`SG.md`](../../notes/SG.md)
- Fuentes: [`SG.md`](../../sources/SG.md)

## Información adicional

# Singapur (SG)

## Sistema actual
Sistema nacional sin referencia regional: La primera letra indica la clase de vehículo (`S` privado, `F` motocicleta, `G` vehículos comerciales ligeros, `X`/`Y` camiones pesados, etc.), seguida del número de serie y la letra de prueba.

## Conjunto de datos
- `PU`: código geográfico único (Pulau Ubin), documentado oficialmente (LTA).
- `S`: históricamente como la letra de identificación de Singapur dentro de los Asentamientos del Estrecho (allí junto a `P` Penang, `M` Melaka, `W` Provincia de Wellesley, `L` Labuan; ver MY).

## No registrado
- Prefijos de clases de vehículos, series gubernamentales, militares y diplomáticas.
- `RU` (Uso restringido, incluidos Sentosa y el aeropuerto de Changi) se aplica a múltiples áreas permitidas y no es un código de región único; también el antiguo `SDC` de los autobuses Sentosa (abreviatura del operador).

## Fuentes

# Fuentes SG

- https://en.wikipedia.org/wiki/Vehicle_registration_plates_of_Singapore
- https://onemotoring.lta.gov.sg/content/dam/onemotoring/Forms/TC_PulauUbin_Veh.pdf
- https://en.wikipedia.org/wiki/Vehicle_registration_plates_of_Malaysia

## Códigos

| Código | Posición | Tipo | Región | Región superior | Activo | Notas |
| --- | --- | --- | --- | --- | --- | --- |
| PU | prefix | letters | Pulau Ubin | Singapur | sí | Obligatorio para todos los vehículos en la isla de Pulau Ubin desde el 1 de febrero de 2001 (placa verde, escritura blanca). |
| S | prefix | letters | Singapore | Straits Settlements | no | Históricamente: S originalmente significaba Singapur. Hoy en día S sólo se refiere a la clase de vehículo (vehículo privado). |
