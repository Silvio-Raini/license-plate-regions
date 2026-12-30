# Malasia (MY)

- Continente: Asia
- Registros: 99 (46 activos, 53 inactivos)
- Datos: [`MY.json`](../../data/countries/MY.json)
- Notas: [`MY.md`](../../notes/MY.md)
- Fuentes: [`MY.md`](../../sources/MY.md)

## Información adicional

# Malasia (MY)

## Sistema actual
Península: carta de estado + carta de serie + número. Sarawak: `Q` + carta de división. Sabah: `S` + carta de división. “Inscripción sin orden” ha estado en vigor desde mayo de 2014: los vehículos pueden ser registrados con cualquier código de estado independientemente de dónde vivan.

## Conjunto de datos
- Abreviaciones actuales de la península, Sarawak, Sabah y Labuan (asignados el 25 de diciembre de 2026 según jpj.my); serie agotada como `is_active: false`.
- Prefijos de taxi `H…`.
- Historia: Abreviaturas antes de 1948, Sarawak hasta 1991, Sabah antes de alrededor de 1980.
- Los mismos caracteres aparecen múltiples veces (por ejemplo, `SL`, `P`, `K`, `B`, `S`X, `W`), cada uno con una región o era diferente.

## No registrado
- El histórico `S` para Singapur (Straits Settlements) está en el archivo SG.
- Gobierno (`SG`X, `QSG`, `SMJ`), militar (`Z…`), serie diplomática y conmemorativa (por ejemplo, `PUTRA`X, serie universitaria).
- Trailer (`T/…`) y placa de licencia de concesionario; limusinas de aeropuerto `LIMO #### W/B` (suffix utiliza letras estatales).

## Lagunas
- Códigos históricos de Sabah basados en fuentes de hobby (Platehaus, Europlate); fechas exactas no son ciertas.
- No se prueba si todos los prefijos de taxis continuarán siendo asignados además de los nuevos carteles de taxis que han sido posibles desde 2026.

## Fuentes

# Fuentes MY

- https://en.wikipedia.org/wiki/Vehicle_registration_plates_of_Malaysia
- https://ms.wikipedia.org/wiki/Plat_pendaftaran_kenderaan_Malaysia
- https://jpj.my/JPJ_Latest_Number_Plates.htm
- https://globallicenseplates.com/en/countries/malaysia/region-codes/
- https://www.platehaus.my/special-series
- https://web.archive.org/web/20140714223756/https:/europlate.vit.ua/countries/lao-mya/mly/sab-curr.htm
- https://blog.europlate.org.uk/2014/05/01/malaysia-2014/

## Códigos

| Código | Posición | Tipo | Región | Región superior | Activo | Notas |
| --- | --- | --- | --- | --- | --- | --- |
| A | prefix | letters | Perak | Malaysia | sí |  |
| B | prefix | letters | Selangor | Malaysia | sí | Los vehículos matriculados en Kuala Lumpur antes de 1974 también llevan B. |
| C | prefix | letters | Pahang | Malaysia | sí | Desde 1948 (anteriormente P). |
| D | prefix | letters | Kelantan | Malaysia | sí |  |
| F | prefix | letters | Putrajaya | Malaysia | sí | Desde 2016; Las series se reeditan anualmente. |
| J | prefix | letters | Johor | Malaysia | sí | Desde junio de 2026, formato ampliado con una letra al final (J 1 J). |
| K | prefix | letters | Kedah | Malaysia | sí |  |
| L | prefix | letters | Labuan | Malaysia | sí | Hasta 1963 y nuevamente desde mediados de los años 1990. |
| M | prefix | letters | Melaka | Malaysia | sí |  |
| N | prefix | letters | Negeri Sembilan | Malaysia | sí |  |
| P | prefix | letters | Pulau Pinang | Malaysia | sí | Penang. |
| R | prefix | letters | Perlis | Malaysia | sí |  |
| T | prefix | letters | Terengganu | Malaysia | sí |  |
| V | prefix | letters | Kuala Lumpur | Malaysia | sí | Desde octubre de 2016. |
| KV | prefix | letters | Langkawi | Kedah | sí | archipiélago libre de impuestos; Formato KV #### X |
| W | prefix | letters | Kuala Lumpur | Malaysia | no | Discontinuado: 1974 a 2016, reemplazado por V. |
| Putrajaya | prefix | letters | Putrajaya | Malaysia | no | Históricamente, de 1995 a 2016: el nombre del área se deletrea como prefijo. |
| QA | prefix | letters | Kuching | Sarawak | sí |  |
| QB | prefix | letters | Sri Aman und Betong | Sarawak | sí |  |
| QC | prefix | letters | Samarahan und Serian | Sarawak | sí |  |
| QD | prefix | letters | Bintulu | Sarawak | sí | Desde diciembre de 2023, sucesor de QT. |
| QE | prefix | letters | Sibu und Mukah | Sarawak | sí | Desde 2026, sucesor de QS. |
| QF | prefix | letters | Sarikei | Sarawak | sí | Desde diciembre de 2026, sucesor de QR. |
| QL | prefix | letters | Limbang | Sarawak | sí |  |
| QM | prefix | letters | Miri | Sarawak | sí |  |
| QP | prefix | letters | Kapit | Sarawak | sí |  |
| QK | prefix | letters | Kuching | Sarawak | no | Agotado en 2004, sucesor QA. |
| QR | prefix | letters | Sarikei | Sarawak | no | Agotado en 2026, sucesor QF. |
| QS | prefix | letters | Sibu und Mukah | Sarawak | no | Agotado en 2026, sucesor de QE. |
| QT | prefix | letters | Bintulu | Sarawak | no | Agotado en 2023, sucesor QD. |
| SB | prefix | letters | Beaufort | Sabah | sí |  |
| SJ | prefix | letters | West Coast (Kota Kinabalu) | Sabah | sí | Desde julio de 2023, sucesor de SY. |
| SK | prefix | letters | Kudat | Sabah | sí |  |
| SM | prefix | letters | Sandakan | Sabah | sí |  |
| SP | prefix | letters | Lahad Datu | Sabah | sí | Desde 2026, sucesor de SD. |
| SU | prefix | letters | Keningau | Sabah | sí |  |
| SW | prefix | letters | Tawau | Sabah | sí | Desde 2019, sucesor de ST. |
| SA | prefix | letters | West Coast (Kota Kinabalu) | Sabah | no | Agotado en 2018. |
| SD | prefix | letters | Lahad Datu | Sabah | no | Agotado en 2026. |
| SS | prefix | letters | Sandakan | Sabah | no | Agotado en 2018. |
| ST | prefix | letters | Tawau | Sabah | no | Agotado en 2018. |
| SY | prefix | letters | West Coast (Kota Kinabalu) | Sabah | no | Agotado en 2023. |
| SL | prefix | letters | Labuan | Malaysia | no | Históricamente, entre 1980 y mediados de 1990 (SLx #### S), reemplazado por L. |
| HA | prefix | letters | Perak | Malaysia | sí | Prefijo de taxi (H = Contratar, segunda letra = estado o territorio). |
| HB | prefix | letters | Selangor | Malaysia | sí | Prefijo de taxi (H = Contratar, segunda letra = estado o territorio). |
| HC | prefix | letters | Pahang | Malaysia | sí | Prefijo de taxi (H = Contratar, segunda letra = estado o territorio). |
| HD | prefix | letters | Kelantan | Malaysia | sí | Prefijo de taxi (H = Contratar, segunda letra = estado o territorio). |
| HE | prefix | letters | Sabah | Malaysia | no | Prefijo de taxi (H = Contratar, segunda letra = estado o territorio). Reemplazado por HS. |
| HJ | prefix | letters | Johor | Malaysia | sí | Prefijo de taxi (H = Contratar, segunda letra = estado o territorio). |
| HK | prefix | letters | Kedah | Malaysia | sí | Prefijo de taxi (H = Contratar, segunda letra = estado o territorio). |
| HL | prefix | letters | Labuan | Malaysia | sí | Prefijo de taxi (H = Contratar, segunda letra = estado o territorio). |
| HM | prefix | letters | Melaka | Malaysia | sí | Prefijo de taxi (H = Contratar, segunda letra = estado o territorio). |
| HN | prefix | letters | Negeri Sembilan | Malaysia | sí | Prefijo de taxi (H = Contratar, segunda letra = estado o territorio). |
| HP | prefix | letters | Pulau Pinang | Malaysia | sí | Prefijo de taxi (H = Contratar, segunda letra = estado o territorio). |
| HQ | prefix | letters | Sarawak | Malaysia | sí | Prefijo de taxi (H = Contratar, segunda letra = estado o territorio). |
| HR | prefix | letters | Perlis | Malaysia | sí | Prefijo de taxi (H = Contratar, segunda letra = estado o territorio). |
| HS | prefix | letters | Sabah | Malaysia | sí | Prefijo de taxi (H = Contratar, segunda letra = estado o territorio). |
| HT | prefix | letters | Terengganu | Malaysia | sí | Prefijo de taxi (H = Contratar, segunda letra = estado o territorio). |
| HW | prefix | letters | Kuala Lumpur | Malaysia | sí | Prefijo de taxi (H = Contratar, segunda letra = estado o territorio). |
| PK | prefix | letters | Perak | Malaysia | no | Histórico. Antes de 1948, después de A. |
| SL | prefix | letters | Selangor | Malaysia | no | Histórico. Antes de 1948, luego B. Posteriormente fue premiado nuevamente por Labuan. |
| NS | prefix | letters | Negeri Sembilan | Malaysia | no | Histórico. Antes de 1948, después de N. |
| P | prefix | letters | Pahang | Malaysia | no | Histórico. Utilizado en paralelo a Penang antes de 1948, luego C. |
| JB | prefix | letters | Johor | Malaysia | no | Histórico. Antes de 1948, después de J. |
| KN | prefix | letters | Kelantan | Malaysia | no | Histórico. Antes de 1948, después de D. |
| W | prefix | letters | Province Wellesley | Pulau Pinang | no | Histórico. Parte continental de Penang, hasta 1957, luego P. |
| 1D | prefix | alphanumeric | Kuching und Samarahan | Sarawak | no | Histórico. 1ª División. |
| 2D | prefix | alphanumeric | Sri Aman und Betong | Sarawak | no | Histórico. 2da División. |
| 3D | prefix | alphanumeric | Sibu, Bintulu, Kapit und Sarikei | Sarawak | no | Histórico. 3ª División. |
| 4D | prefix | alphanumeric | Miri | Sarawak | no | Histórico. 4ta División. |
| 5D | prefix | alphanumeric | Limbang | Sarawak | no | Histórico. 5ta División. |
| 6D | prefix | alphanumeric | Sarikei | Sarawak | no | Histórico. 6.ª División, de los años 1970 a 1991. |
| 7D | prefix | alphanumeric | Kapit | Sarawak | no | Histórico. 7.ª División, de los años 1970 a 1991. |
| B | prefix | letters | Sri Aman | Sarawak | no | Histórico. aprox. Década de 1980 a 1991. |
| K | prefix | letters | Kuching | Sarawak | no | Histórico. aprox. Década de 1980 a 1991. |
| L | prefix | letters | Limbang | Sarawak | no | Histórico. aprox. Década de 1980 a 1991. |
| M | prefix | letters | Miri | Sarawak | no | Histórico. aprox. Década de 1980 a 1991. |
| S | prefix | letters | Sibu | Sarawak | no | Histórico. aprox. Década de 1980 a 1991. |
| A | prefix | letters | West Coast (Kota Kinabalu) | Sabah | no | Histórico: Letra única del norte de Borneo, posteriormente con sufijo S (p. ej. J 214S). Sucesor de J. |
| B | prefix | letters | Beaufort | Sabah | no | Histórico: Letra única del norte de Borneo, posteriormente con sufijo S (p. ej. J 214S). |
| D | prefix | letters | Lahad Datu | Sabah | no | Histórico: Letra única del norte de Borneo, posteriormente con sufijo S (p. ej. J 214S). |
| J | prefix | letters | Jesselton (Kota Kinabalu) | Sabah | no | Histórico: Letra única del norte de Borneo, posteriormente con sufijo S (p. ej. J 214S). La ciudad pasó a llamarse Kota Kinabalu en 1967/68. |
| K | prefix | letters | Kudat | Sabah | no | Histórico: Letra única del norte de Borneo, posteriormente con sufijo S (p. ej. J 214S). |
| L | prefix | letters | Labuan | Sabah | no | Histórico: Letra única del norte de Borneo, posteriormente con sufijo S (p. ej. J 214S). |
| S | prefix | letters | Sandakan | Sabah | no | Histórico: Letra única del norte de Borneo, posteriormente con sufijo S (p. ej. J 214S). |
| T | prefix | letters | Tawau | Sabah | no | Histórico: Letra única del norte de Borneo, posteriormente con sufijo S (p. ej. J 214S). |
| U | prefix | letters | Keningau | Sabah | no | Histórico: Letra única del norte de Borneo, posteriormente con sufijo S (p. ej. J 214S). |
| EB | prefix | letters | Beaufort | Sabah | no | Históricamente, entre los años 1960 y 1980 (E = Malasia Oriental). |
| ED | prefix | letters | Lahad Datu | Sabah | no | Históricamente, entre los años 1960 y 1980 (E = Malasia Oriental). |
| EJ | prefix | letters | Jesselton (Kota Kinabalu) | Sabah | no | Históricamente, entre los años 1960 y 1980 (E = Malasia Oriental). |
| EJA | prefix | letters | Jesselton (Kota Kinabalu) | Sabah | no | Históricamente, entre los años 1960 y 1980 (E = Malasia Oriental). Serie de seguimiento. |
| EJB | prefix | letters | Jesselton (Kota Kinabalu) | Sabah | no | Históricamente, entre los años 1960 y 1980 (E = Malasia Oriental). Serie de seguimiento. |
| EK | prefix | letters | Kudat | Sabah | no | Históricamente, entre los años 1960 y 1980 (E = Malasia Oriental). |
| EL | prefix | letters | Labuan | Sabah | no | Históricamente, entre los años 1960 y 1980 (E = Malasia Oriental). |
| ES | prefix | letters | Sandakan | Sabah | no | Históricamente, entre los años 1960 y 1980 (E = Malasia Oriental). |
| ESA | prefix | letters | Sandakan | Sabah | no | Históricamente, entre los años 1960 y 1980 (E = Malasia Oriental). Serie de seguimiento. |
| ET | prefix | letters | Tawau | Sabah | no | Históricamente, entre los años 1960 y 1980 (E = Malasia Oriental). |
| ETA | prefix | letters | Tawau | Sabah | no | Históricamente, entre los años 1960 y 1980 (E = Malasia Oriental). Serie de seguimiento. |
| EU | prefix | letters | Keningau | Sabah | no | Históricamente, entre los años 1960 y 1980 (E = Malasia Oriental). |
