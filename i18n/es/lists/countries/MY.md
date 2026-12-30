# Malasia (MY)

- Continente: Asia
- Registros: 99 (46 activos, 53 inactivos)
- Datos: [`MY.json`](../../data/countries/MY.json)
- Notas: [`MY.md`](../../notes/MY.md)
- Fuentes: [`MY.md`](../../sources/MY.md)

## Información adicional

# Malasia (MY)

## Sistema actual
Península: letra del estado + letras de serie + número. Sarawak: `Q` + letra de la división. Sabah: `S` + letra de la división. Desde mayo de 2014 rige la «borderless registration»: los vehículos pueden matricularse con el código de cualquier estado, independientemente del lugar de residencia.

## Conjunto de datos
- Códigos actuales de la península, Sarawak, Sabah y Labuan (en curso de asignación a 25.12.2026, según jpj.my); series agotadas marcadas como `is_active: false`.
- Prefijos de taxi `H…`.
- Histórico: códigos anteriores a 1948, Sarawak hasta 1991, Sabah antes de aproximadamente 1980.
- Hay caracteres idénticos que aparecen varias veces (por ejemplo, `SL`, `P`, `K`, `B`, `S`, `W`), cada vez con otra región u otra época.

## No registrado
- La `S` histórica de Singapur (Straits Settlements) figura en el archivo SG.
- Series gubernamentales (`SG`, `QSG`, `SMJ`), militares (`Z…`), diplomáticas y conmemorativas (por ejemplo, `PUTRA`, series universitarias).
- Remolques (`T/…`) y placas de concesionario; limusinas de aeropuerto `LIMO #### W/B` (el sufijo usa las letras de los estados).

## Lagunas
- Los códigos históricos de Sabah se basan en fuentes de aficionados (Platehaus, Europlate); los años exactos no están confirmados.
- No está documentado si todos los prefijos de taxi se siguen asignando en paralelo a las nuevas placas de taxi disponibles desde 2026.

## Fuentes

# Fuentes MY

- https://en.wikipedia.org/wiki/Vehicle_registration_plates_of_Malaysia
- https://ms.wikipedia.org/wiki/Plat_pendaftaran_kenderaan_Malaysia
- https://jpj.my/JPJ_Latest_Number_Plates.htm
- https://globallicenseplates.com/en/countries/malaysia/region-codes/
- https://www.platehaus.my/special-series
- https://web.archive.org/web/20140714223756/https:/europlate.vit.ua/countries/lao-mya/mly/sab-curr.htm
- https://blog.europlate.org.uk/2014/05/01/malaysia-2014/

## Códigos de matrícula

| Código | Posición | Tipo | Región | Región superior | Activo | Notas |
| --- | --- | --- | --- | --- | --- | --- |
| A | prefix | letters | Perak | Malaysia | sí |  |
| B | prefix | letters | Selangor | Malaysia | sí | Los vehículos matriculados en Kuala Lumpur antes de 1974 también llevan B. |
| C | prefix | letters | Pahang | Malaysia | sí | Desde 1948 (antes P). |
| D | prefix | letters | Kelantan | Malaysia | sí |  |
| F | prefix | letters | Putrajaya | Malaysia | sí | Desde 2016; cada año se asignan nuevas series. |
| J | prefix | letters | Johor | Malaysia | sí | Desde junio de 2026, formato ampliado con una letra al final (J 1 J). |
| K | prefix | letters | Kedah | Malaysia | sí |  |
| L | prefix | letters | Labuan | Malaysia | sí | Hasta 1963 y de nuevo desde mediados de los años 1990. |
| M | prefix | letters | Melaka | Malaysia | sí |  |
| N | prefix | letters | Negeri Sembilan | Malaysia | sí |  |
| P | prefix | letters | Pulau Pinang | Malaysia | sí | Penang. |
| R | prefix | letters | Perlis | Malaysia | sí |  |
| T | prefix | letters | Terengganu | Malaysia | sí |  |
| V | prefix | letters | Kuala Lumpur | Malaysia | sí | Desde octubre de 2016. |
| KV | prefix | letters | Langkawi | Kedah | sí | Archipiélago libre de impuestos; formato KV #### X. |
| W | prefix | letters | Kuala Lumpur | Malaysia | no | En proceso de retirada: de 1974 a 2016, sustituido por V. |
| Putrajaya | prefix | letters | Putrajaya | Malaysia | no | Histórico, de 1995 a 2016: nombre del territorio escrito completo como prefijo. |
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
| QS | prefix | letters | Sibu und Mukah | Sarawak | no | Agotado en 2026, sucesor QE. |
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
| SL | prefix | letters | Labuan | Malaysia | no | Histórico, desde aproximadamente 1980 hasta mediados de los años 1990 (SLx #### S), sustituido por L. |
| HA | prefix | letters | Perak | Malaysia | sí | Prefijo de taxi (H = Hire, segunda letra = estado o territorio). |
| HB | prefix | letters | Selangor | Malaysia | sí | Prefijo de taxi (H = Hire, segunda letra = estado o territorio). |
| HC | prefix | letters | Pahang | Malaysia | sí | Prefijo de taxi (H = Hire, segunda letra = estado o territorio). |
| HD | prefix | letters | Kelantan | Malaysia | sí | Prefijo de taxi (H = Hire, segunda letra = estado o territorio). |
| HE | prefix | letters | Sabah | Malaysia | no | Prefijo de taxi (H = Hire, segunda letra = estado o territorio). Sustituido por HS. |
| HJ | prefix | letters | Johor | Malaysia | sí | Prefijo de taxi (H = Hire, segunda letra = estado o territorio). |
| HK | prefix | letters | Kedah | Malaysia | sí | Prefijo de taxi (H = Hire, segunda letra = estado o territorio). |
| HL | prefix | letters | Labuan | Malaysia | sí | Prefijo de taxi (H = Hire, segunda letra = estado o territorio). |
| HM | prefix | letters | Melaka | Malaysia | sí | Prefijo de taxi (H = Hire, segunda letra = estado o territorio). |
| HN | prefix | letters | Negeri Sembilan | Malaysia | sí | Prefijo de taxi (H = Hire, segunda letra = estado o territorio). |
| HP | prefix | letters | Pulau Pinang | Malaysia | sí | Prefijo de taxi (H = Hire, segunda letra = estado o territorio). |
| HQ | prefix | letters | Sarawak | Malaysia | sí | Prefijo de taxi (H = Hire, segunda letra = estado o territorio). |
| HR | prefix | letters | Perlis | Malaysia | sí | Prefijo de taxi (H = Hire, segunda letra = estado o territorio). |
| HS | prefix | letters | Sabah | Malaysia | sí | Prefijo de taxi (H = Hire, segunda letra = estado o territorio). |
| HT | prefix | letters | Terengganu | Malaysia | sí | Prefijo de taxi (H = Hire, segunda letra = estado o territorio). |
| HW | prefix | letters | Kuala Lumpur | Malaysia | sí | Prefijo de taxi (H = Hire, segunda letra = estado o territorio). |
| PK | prefix | letters | Perak | Malaysia | no | Histórico. Antes de 1948, después A. |
| SL | prefix | letters | Selangor | Malaysia | no | Histórico. Antes de 1948, después B. Más tarde se volvió a asignar para Labuan. |
| NS | prefix | letters | Negeri Sembilan | Malaysia | no | Histórico. Antes de 1948, después N. |
| P | prefix | letters | Pahang | Malaysia | no | Histórico. Usado en paralelo con Penang antes de 1948, después C. |
| JB | prefix | letters | Johor | Malaysia | no | Histórico. Antes de 1948, después J. |
| KN | prefix | letters | Kelantan | Malaysia | no | Histórico. Antes de 1948, después D. |
| W | prefix | letters | Province Wellesley | Pulau Pinang | no | Histórico. Parte continental de Penang, hasta 1957, después P. |
| 1D | prefix | alphanumeric | Kuching und Samarahan | Sarawak | no | Histórico. 1st Division. |
| 2D | prefix | alphanumeric | Sri Aman und Betong | Sarawak | no | Histórico. 2nd Division. |
| 3D | prefix | alphanumeric | Sibu, Bintulu, Kapit und Sarikei | Sarawak | no | Histórico. 3rd Division. |
| 4D | prefix | alphanumeric | Miri | Sarawak | no | Histórico. 4th Division. |
| 5D | prefix | alphanumeric | Limbang | Sarawak | no | Histórico. 5th Division. |
| 6D | prefix | alphanumeric | Sarikei | Sarawak | no | Histórico. 6th Division, desde los años 1970 hasta 1991. |
| 7D | prefix | alphanumeric | Kapit | Sarawak | no | Histórico. 7th Division, desde los años 1970 hasta 1991. |
| B | prefix | letters | Sri Aman | Sarawak | no | Histórico. Desde aproximadamente los años 1980 hasta 1991. |
| K | prefix | letters | Kuching | Sarawak | no | Histórico. Desde aproximadamente los años 1980 hasta 1991. |
| L | prefix | letters | Limbang | Sarawak | no | Histórico. Desde aproximadamente los años 1980 hasta 1991. |
| M | prefix | letters | Miri | Sarawak | no | Histórico. Desde aproximadamente los años 1980 hasta 1991. |
| S | prefix | letters | Sibu | Sarawak | no | Histórico. Desde aproximadamente los años 1980 hasta 1991. |
| A | prefix | letters | West Coast (Kota Kinabalu) | Sabah | no | Histórico: una sola letra de Borneo del Norte, más tarde con el sufijo S (por ejemplo, J 214S). Sucesor de J. |
| B | prefix | letters | Beaufort | Sabah | no | Histórico: una sola letra de Borneo del Norte, más tarde con el sufijo S (por ejemplo, J 214S). |
| D | prefix | letters | Lahad Datu | Sabah | no | Histórico: una sola letra de Borneo del Norte, más tarde con el sufijo S (por ejemplo, J 214S). |
| J | prefix | letters | Jesselton (Kota Kinabalu) | Sabah | no | Histórico: una sola letra de Borneo del Norte, más tarde con el sufijo S (por ejemplo, J 214S). La ciudad pasó a llamarse Kota Kinabalu en 1967/68. |
| K | prefix | letters | Kudat | Sabah | no | Histórico: una sola letra de Borneo del Norte, más tarde con el sufijo S (por ejemplo, J 214S). |
| L | prefix | letters | Labuan | Sabah | no | Histórico: una sola letra de Borneo del Norte, más tarde con el sufijo S (por ejemplo, J 214S). |
| S | prefix | letters | Sandakan | Sabah | no | Histórico: una sola letra de Borneo del Norte, más tarde con el sufijo S (por ejemplo, J 214S). |
| T | prefix | letters | Tawau | Sabah | no | Histórico: una sola letra de Borneo del Norte, más tarde con el sufijo S (por ejemplo, J 214S). |
| U | prefix | letters | Keningau | Sabah | no | Histórico: una sola letra de Borneo del Norte, más tarde con el sufijo S (por ejemplo, J 214S). |
| EB | prefix | letters | Beaufort | Sabah | no | Histórico, desde aproximadamente los años 1960 hasta los años 1980 (E = East Malaysia). |
| ED | prefix | letters | Lahad Datu | Sabah | no | Histórico, desde aproximadamente los años 1960 hasta los años 1980 (E = East Malaysia). |
| EJ | prefix | letters | Jesselton (Kota Kinabalu) | Sabah | no | Histórico, desde aproximadamente los años 1960 hasta los años 1980 (E = East Malaysia). |
| EJA | prefix | letters | Jesselton (Kota Kinabalu) | Sabah | no | Histórico, desde aproximadamente los años 1960 hasta los años 1980 (E = East Malaysia). Serie siguiente. |
| EJB | prefix | letters | Jesselton (Kota Kinabalu) | Sabah | no | Histórico, desde aproximadamente los años 1960 hasta los años 1980 (E = East Malaysia). Serie siguiente. |
| EK | prefix | letters | Kudat | Sabah | no | Histórico, desde aproximadamente los años 1960 hasta los años 1980 (E = East Malaysia). |
| EL | prefix | letters | Labuan | Sabah | no | Histórico, desde aproximadamente los años 1960 hasta los años 1980 (E = East Malaysia). |
| ES | prefix | letters | Sandakan | Sabah | no | Histórico, desde aproximadamente los años 1960 hasta los años 1980 (E = East Malaysia). |
| ESA | prefix | letters | Sandakan | Sabah | no | Histórico, desde aproximadamente los años 1960 hasta los años 1980 (E = East Malaysia). Serie siguiente. |
| ET | prefix | letters | Tawau | Sabah | no | Histórico, desde aproximadamente los años 1960 hasta los años 1980 (E = East Malaysia). |
| ETA | prefix | letters | Tawau | Sabah | no | Histórico, desde aproximadamente los años 1960 hasta los años 1980 (E = East Malaysia). Serie siguiente. |
| EU | prefix | letters | Keningau | Sabah | no | Histórico, desde aproximadamente los años 1960 hasta los años 1980 (E = East Malaysia). |
