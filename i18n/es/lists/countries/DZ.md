# Argelia (DZ)

- Continente: África
- Registros: 104 (58 activos, 46 inactivos)
- Datos: [`DZ.json`](../../data/countries/DZ.json)
- Notas: [`DZ.md`](../../notes/DZ.md)
- Fuentes: [`DZ.md`](../../sources/DZ.md)

## Información adicional

# Argelia (DZ)

## Sistema actual
Desde 1975 puramente numérico: número de serie, grupo de tres dígitos (clase de vehículo y año), al final la Wilaya de dos dígitos. La wilaya aparece como `suffix`. Se asignan los códigos `01` a `58`. Desde enero de 2022, los códigos `49` a `58` se aplican a las wilayas creadas en 2019.

## Conjunto de datos
104 entradas: 58 activas, 46 no activas.

- `01`–`58`: wilayas actuales.
- `59`–`69`: especificado en el diario oficial del 15 de julio de 2026, asignación a partir del 1 de enero de 2027. Aún no en uso el 30 de diciembre de 2026, por lo tanto `is_active: false`.
- `91`–`94`: códigos departamentales franceses 1951–1957.
- `9A`–`9M`, `9R`, `9T`, `8A`, `8B`: códigos departamentales 1957–1963.
- `A`–`T` sin `I`, `N`, `O`, `P`, `Q`, `U`: Prefijos de letras desde 1963 hasta el cambio en 1975.

## No registrado
- `AL`: Código de país hasta 1951, sin código de región. El número detrás se refería a series, no a los tres departamentos.
- Diplomáticos, Militares, Presidencia, `WW`, Tránsito.
- Clase de vehículo y año de fabricación en el grupo medio.

## Lagunas
- `9N` (Aumale) y `9P` (Bougie): una fuente proporciona los códigos para 1958-1959, la Wikipedia alemana dice que no fueron asignados. No grabado.
- Las fuentes no coinciden en si la serie de letras terminó en 1975 o sólo en 1976. El registro de datos contiene el decreto del 23 de junio de 1975.
- A finales de 2022 y nuevamente en 2025 se estaba preparando un número unificado anunciado a nivel nacional sin wilaya; Una fecha de introducción no está documentada en las fuentes consultadas.

## Fuentes

# Fuentes DZ

- https://en.wikipedia.org/wiki/Vehicle_registration_plates_of_Algeria
- https://fr.wikipedia.org/wiki/Plaque_d%27immatriculation_alg%C3%A9rienne
- https://de.wikipedia.org/wiki/Kfz-Kennzeichen_(Algerien)
- https://www.joradp.dz/FTP/jo-francais/2026/F2026050.pdf
- https://www.algerie360.com/plaques-dimmatriculation-ce-qui-change-des-le-1er-janvier-2027-journal-officiel/
- https://algerie-eco.com/2026/07/20/immatriculation-des-vehicules-voici-les-codes-des-11-nouvelles-wilayas-qui-entreront-en-vigueur-le-1er-janvier-2027/
- https://francoplaque.fr/site_html/ressources/DZ_F.pdf
- https://www.cockpitdz.com/post/histoire-des-plaques-d-immatriculation-alg%C3%A9riennes
- https://alger-roi.afn-sitesmemoriels.fr/Alger/voirie/pages/91_voirie_plus_al_mais_91_17_5_1951_echo.html

## Códigos

| Código | Posición | Tipo | Región | Región superior | Activo | Notas |
| --- | --- | --- | --- | --- | --- | --- |
| 01 | suffix | numbers | Adrar | Algerien | sí | Número wilaya al final de la matrícula, sistema desde 1975. |
| 02 | suffix | numbers | Chlef | Algerien | sí | Número wilaya al final de la matrícula, sistema desde 1975. |
| 03 | suffix | numbers | Laghouat | Algerien | sí | Número wilaya al final de la matrícula, sistema desde 1975. |
| 04 | suffix | numbers | Oum El Bouaghi | Algerien | sí | Número wilaya al final de la matrícula, sistema desde 1975. |
| 05 | suffix | numbers | Batna | Algerien | sí | Número wilaya al final de la matrícula, sistema desde 1975. |
| 06 | suffix | numbers | Béjaïa | Algerien | sí | Número wilaya al final de la matrícula, sistema desde 1975. |
| 07 | suffix | numbers | Biskra | Algerien | sí | Número wilaya al final de la matrícula, sistema desde 1975. |
| 08 | suffix | numbers | Béchar | Algerien | sí | Número wilaya al final de la matrícula, sistema desde 1975. |
| 09 | suffix | numbers | Blida | Algerien | sí | Número wilaya al final de la matrícula, sistema desde 1975. |
| 10 | suffix | numbers | Bouira | Algerien | sí | Número wilaya al final de la matrícula, sistema desde 1975. |
| 11 | suffix | numbers | Tamanrasset | Algerien | sí | Número wilaya al final de la matrícula, sistema desde 1975. |
| 12 | suffix | numbers | Tébessa | Algerien | sí | Número wilaya al final de la matrícula, sistema desde 1975. |
| 13 | suffix | numbers | Tlemcen | Algerien | sí | Número wilaya al final de la matrícula, sistema desde 1975. |
| 14 | suffix | numbers | Tiaret | Algerien | sí | Número wilaya al final de la matrícula, sistema desde 1975. |
| 15 | suffix | numbers | Tizi Ouzou | Algerien | sí | Número wilaya al final de la matrícula, sistema desde 1975. |
| 16 | suffix | numbers | Alger | Algerien | sí | Número Wilaya al final de la matrícula, sistema desde 1975. En Argel el número de serie es de seis dígitos, en caso contrario de cinco dígitos. |
| 17 | suffix | numbers | Djelfa | Algerien | sí | Número wilaya al final de la matrícula, sistema desde 1975. |
| 18 | suffix | numbers | Jijel | Algerien | sí | Número wilaya al final de la matrícula, sistema desde 1975. |
| 19 | suffix | numbers | Sétif | Algerien | sí | Número wilaya al final de la matrícula, sistema desde 1975. |
| 20 | suffix | numbers | Saïda | Algerien | sí | Número wilaya al final de la matrícula, sistema desde 1975. |
| 21 | suffix | numbers | Skikda | Algerien | sí | Número wilaya al final de la matrícula, sistema desde 1975. |
| 22 | suffix | numbers | Sidi Bel Abbès | Algerien | sí | Número wilaya al final de la matrícula, sistema desde 1975. |
| 23 | suffix | numbers | Annaba | Algerien | sí | Número wilaya al final de la matrícula, sistema desde 1975. |
| 24 | suffix | numbers | Guelma | Algerien | sí | Número wilaya al final de la matrícula, sistema desde 1975. |
| 25 | suffix | numbers | Constantine | Algerien | sí | Número wilaya al final de la matrícula, sistema desde 1975. |
| 26 | suffix | numbers | Médéa | Algerien | sí | Número wilaya al final de la matrícula, sistema desde 1975. |
| 27 | suffix | numbers | Mostaganem | Algerien | sí | Número wilaya al final de la matrícula, sistema desde 1975. |
| 28 | suffix | numbers | M'Sila | Algerien | sí | Número wilaya al final de la matrícula, sistema desde 1975. |
| 29 | suffix | numbers | Mascara | Algerien | sí | Número wilaya al final de la matrícula, sistema desde 1975. |
| 30 | suffix | numbers | Ouargla | Algerien | sí | Número wilaya al final de la matrícula, sistema desde 1975. |
| 31 | suffix | numbers | Oran | Algerien | sí | Número wilaya al final de la matrícula, sistema desde 1975. |
| 32 | suffix | numbers | El Bayadh | Algerien | sí | Número wilaya al final de la matrícula, sistema desde 1975. |
| 33 | suffix | numbers | Illizi | Algerien | sí | Número wilaya al final de la matrícula, sistema desde 1975. |
| 34 | suffix | numbers | Bordj Bou Arreridj | Algerien | sí | Número wilaya al final de la matrícula, sistema desde 1975. |
| 35 | suffix | numbers | Boumerdès | Algerien | sí | Número wilaya al final de la matrícula, sistema desde 1975. |
| 36 | suffix | numbers | El Tarf | Algerien | sí | Número wilaya al final de la matrícula, sistema desde 1975. |
| 37 | suffix | numbers | Tindouf | Algerien | sí | Número wilaya al final de la matrícula, sistema desde 1975. |
| 38 | suffix | numbers | Tissemsilt | Algerien | sí | Número wilaya al final de la matrícula, sistema desde 1975. |
| 39 | suffix | numbers | El Oued | Algerien | sí | Número wilaya al final de la matrícula, sistema desde 1975. |
| 40 | suffix | numbers | Khenchela | Algerien | sí | Número wilaya al final de la matrícula, sistema desde 1975. |
| 41 | suffix | numbers | Souk Ahras | Algerien | sí | Número wilaya al final de la matrícula, sistema desde 1975. |
| 42 | suffix | numbers | Tipaza | Algerien | sí | Número wilaya al final de la matrícula, sistema desde 1975. |
| 43 | suffix | numbers | Mila | Algerien | sí | Número wilaya al final de la matrícula, sistema desde 1975. |
| 44 | suffix | numbers | Aïn Defla | Algerien | sí | Número wilaya al final de la matrícula, sistema desde 1975. |
| 45 | suffix | numbers | Naâma | Algerien | sí | Número wilaya al final de la matrícula, sistema desde 1975. |
| 46 | suffix | numbers | Aïn Témouchent | Algerien | sí | Número wilaya al final de la matrícula, sistema desde 1975. |
| 47 | suffix | numbers | Ghardaïa | Algerien | sí | Número wilaya al final de la matrícula, sistema desde 1975. |
| 48 | suffix | numbers | Relizane | Algerien | sí | Número wilaya al final de la matrícula, sistema desde 1975. |
| 49 | suffix | numbers | Timimoun | Algerien | sí | Código propio desde enero de 2022; la wilaya fue creada en diciembre de 2019. Número de wilaya al final de la matrícula, sistema desde 1975. |
| 50 | suffix | numbers | Bordj Badji Mokhtar | Algerien | sí | Código propio desde enero de 2022; la wilaya fue creada en diciembre de 2019. Número de wilaya al final de la matrícula, sistema desde 1975. |
| 51 | suffix | numbers | Ouled Djellal | Algerien | sí | Código propio desde enero de 2022; la wilaya fue creada en diciembre de 2019. Número de wilaya al final de la matrícula, sistema desde 1975. |
| 52 | suffix | numbers | Béni Abbès | Algerien | sí | Código propio desde enero de 2022; la wilaya fue creada en diciembre de 2019. Número de wilaya al final de la matrícula, sistema desde 1975. |
| 53 | suffix | numbers | In Salah | Algerien | sí | Código propio desde enero de 2022; la wilaya fue creada en diciembre de 2019. Número de wilaya al final de la matrícula, sistema desde 1975. |
| 54 | suffix | numbers | In Guezzam | Algerien | sí | Código propio desde enero de 2022; la wilaya fue creada en diciembre de 2019. Número de wilaya al final de la matrícula, sistema desde 1975. |
| 55 | suffix | numbers | Touggourt | Algerien | sí | Código propio desde enero de 2022; la wilaya fue creada en diciembre de 2019. Número de wilaya al final de la matrícula, sistema desde 1975. |
| 56 | suffix | numbers | Djanet | Algerien | sí | Código propio desde enero de 2022; la wilaya fue creada en diciembre de 2019. Número de wilaya al final de la matrícula, sistema desde 1975. |
| 57 | suffix | numbers | El M'Ghair | Algerien | sí | Código propio desde enero de 2022; la wilaya fue creada en diciembre de 2019. Número de wilaya al final de la matrícula, sistema desde 1975. |
| 58 | suffix | numbers | El Meniaa | Algerien | sí | Código propio desde enero de 2022; la wilaya fue creada en diciembre de 2019. Número de wilaya al final de la matrícula, sistema desde 1975. |
| 59 | suffix | numbers | Aflou | Algerien | no | Constituido en el Diario Oficial N° 50 del 15 de julio de 2026. La adjudicación comienza el 1 de enero de 2027; Hasta entonces, se aplica el código de la Wilaya anterior. |
| 60 | suffix | numbers | Barika | Algerien | no | Constituido en el Diario Oficial N° 50 del 15 de julio de 2026. La adjudicación comienza el 1 de enero de 2027; Hasta entonces, se aplica el código de la Wilaya anterior. |
| 61 | suffix | numbers | El Kantara | Algerien | no | Constituido en el Diario Oficial N° 50 del 15 de julio de 2026. La adjudicación comienza el 1 de enero de 2027; Hasta entonces, se aplica el código de la Wilaya anterior. |
| 62 | suffix | numbers | Bir El Ater | Algerien | no | Constituido en el Diario Oficial N° 50 del 15 de julio de 2026. La adjudicación comienza el 1 de enero de 2027; Hasta entonces, se aplica el código de la Wilaya anterior. |
| 63 | suffix | numbers | El Aricha | Algerien | no | Constituido en el Diario Oficial N° 50 del 15 de julio de 2026. La adjudicación comienza el 1 de enero de 2027; Hasta entonces, se aplica el código de la Wilaya anterior. |
| 64 | suffix | numbers | Ksar Chellala | Algerien | no | Constituido en el Diario Oficial N° 50 del 15 de julio de 2026. La adjudicación comienza el 1 de enero de 2027; Hasta entonces, se aplica el código de la Wilaya anterior. |
| 65 | suffix | numbers | Aïn Ouessara | Algerien | no | Constituido en el Diario Oficial N° 50 del 15 de julio de 2026. La adjudicación comienza el 1 de enero de 2027; Hasta entonces, se aplica el código de la Wilaya anterior. |
| 66 | suffix | numbers | Messaad | Algerien | no | Constituido en el Diario Oficial N° 50 del 15 de julio de 2026. La adjudicación comienza el 1 de enero de 2027; Hasta entonces, se aplica el código de la Wilaya anterior. |
| 67 | suffix | numbers | Ksar El Boukhari | Algerien | no | Constituido en el Diario Oficial N° 50 del 15 de julio de 2026. La adjudicación comienza el 1 de enero de 2027; Hasta entonces, se aplica el código de la Wilaya anterior. |
| 68 | suffix | numbers | Bou Saâda | Algerien | no | Constituido en el Diario Oficial N° 50 del 15 de julio de 2026. La adjudicación comienza el 1 de enero de 2027; Hasta entonces, se aplica el código de la Wilaya anterior. |
| 69 | suffix | numbers | El Abiodh Sidi Cheikh | Algerien | no | Constituido en el Diario Oficial N° 50 del 15 de julio de 2026. La adjudicación comienza el 1 de enero de 2027; Hasta entonces, se aplica el código de la Wilaya anterior. |
| 91 | suffix | numbers | Alger | Algerien | no | Histórico 1951 a 1957: sistema francés, código departamental al final de la placa. Desde el 1 de junio de 1951 en lugar de AL. |
| 92 | suffix | numbers | Oran | Algerien | no | Histórico 1951 a 1957: sistema francés, código departamental al final de la placa. Desde el 1 de junio de 1951 en lugar de AL. |
| 93 | suffix | numbers | Constantine | Algerien | no | Histórico 1951 a 1957: sistema francés, código departamental al final de la placa. Desde el 1 de junio de 1951 en lugar de AL. |
| 94 | suffix | numbers | Territoires du Sud | Algerien | no | Histórico 1951 a 1957: sistema francés, código departamental al final de la placa. Desde el 1 de junio de 1951 en lugar de AL. |
| 9A | suffix | alphanumeric | Alger | Algerien | no | Históricamente 1957 a 1963, sucesor del 91. |
| 9B | suffix | alphanumeric | Batna | Algerien | no | Históricamente 1957 a 1963. |
| 9C | suffix | alphanumeric | Bône | Algerien | no | Históricamente de 1957 a 1963. Hoy Annaba. |
| 9D | suffix | alphanumeric | Constantine | Algerien | no | Históricamente 1957 a 1963, sucesor del 93. |
| 9E | suffix | alphanumeric | Médéa | Algerien | no | Históricamente 1957 a 1963. |
| 9F | suffix | alphanumeric | Mostaganem | Algerien | no | Históricamente 1957 a 1963. |
| 9G | suffix | alphanumeric | Oran | Algerien | no | Históricamente 1957 a 1963, sucesor del 92. |
| 9H | suffix | alphanumeric | Orléansville | Algerien | no | Históricamente de 1957 a 1963. Más tarde El Asnam, hoy Chlef. |
| 9J | suffix | alphanumeric | Sétif | Algerien | no | Históricamente 1957 a 1963. |
| 9K | suffix | alphanumeric | Tiaret | Algerien | no | Históricamente 1957 a 1963. |
| 9L | suffix | alphanumeric | Tizi-Ouzou | Algerien | no | Históricamente 1957 a 1963. |
| 9M | suffix | alphanumeric | Tlemcen | Algerien | no | Históricamente 1957 a 1963. |
| 9R | suffix | alphanumeric | Saïda | Algerien | no | Históricamente desde 1958/1960 hasta 1963. Las fuentes fechan la introducción en 1958 o 1960. |
| 9T | suffix | alphanumeric | Territoires du Sud | Algerien | no | Histórico de 1957 a 1958, sucesor del 94. Reemplazado por 8A y 8B en 1958. |
| 8A | suffix | alphanumeric | Oasis | Algerien | no | Históricamente de 1958 a 1963. Departamento del Sur, zona alrededor de Laghouat. |
| 8B | suffix | alphanumeric | Saoura | Algerien | no | Históricamente de 1958 a 1963. Departamento del Sur, entorno de Béchar. |
| A | prefix | letters | Alger | Algerien | no | Históricamente 1963 hasta la conversión a números Wilaya (Decreto del 23 de junio de 1975). Letra al inicio de la placa. |
| B | prefix | letters | Batna | Algerien | no | Históricamente 1963 hasta la conversión a números Wilaya (Decreto del 23 de junio de 1975). Letra al inicio de la placa. |
| C | prefix | letters | Bône | Algerien | no | Históricamente 1963 hasta la conversión a números Wilaya (Decreto del 23 de junio de 1975). Letra al inicio de la placa. Bône ahora se llama Annaba. |
| D | prefix | letters | Constantine | Algerien | no | Históricamente 1963 hasta la conversión a números Wilaya (Decreto del 23 de junio de 1975). Letra al inicio de la placa. |
| E | prefix | letters | Médéa | Algerien | no | Históricamente 1963 hasta la conversión a números Wilaya (Decreto del 23 de junio de 1975). Letra al inicio de la placa. |
| F | prefix | letters | Mostaganem | Algerien | no | Históricamente 1963 hasta la conversión a números Wilaya (Decreto del 23 de junio de 1975). Letra al inicio de la placa. |
| G | prefix | letters | Oasis | Algerien | no | Históricamente 1963 hasta la conversión a números Wilaya (Decreto del 23 de junio de 1975). Letra al inicio de la placa. Zona de Laghouat. |
| H | prefix | letters | Oran | Algerien | no | Históricamente 1963 hasta la conversión a números Wilaya (Decreto del 23 de junio de 1975). Letra al inicio de la placa. |
| J | prefix | letters | Orléansville | Algerien | no | Históricamente 1963 hasta la conversión a números Wilaya (Decreto del 23 de junio de 1975). Letra al inicio de la placa. Orleansville se llamó más tarde El Asnam, hoy Chlef. |
| K | prefix | letters | Saïda | Algerien | no | Históricamente 1963 hasta la conversión a números Wilaya (Decreto del 23 de junio de 1975). Letra al inicio de la placa. |
| L | prefix | letters | Saoura | Algerien | no | Históricamente 1963 hasta la conversión a números Wilaya (Decreto del 23 de junio de 1975). Letra al inicio de la placa. Zona de Béchar. |
| M | prefix | letters | Sétif | Algerien | no | Históricamente 1963 hasta la conversión a números Wilaya (Decreto del 23 de junio de 1975). Letra al inicio de la placa. |
| R | prefix | letters | Tiaret | Algerien | no | Históricamente 1963 hasta la conversión a números Wilaya (Decreto del 23 de junio de 1975). Letra al inicio de la placa. |
| S | prefix | letters | Tizi-Ouzou | Algerien | no | Históricamente 1963 hasta la conversión a números Wilaya (Decreto del 23 de junio de 1975). Letra al inicio de la placa. |
| T | prefix | letters | Tlemcen | Algerien | no | Históricamente 1963 hasta la conversión a números Wilaya (Decreto del 23 de junio de 1975). Letra al inicio de la placa. |
