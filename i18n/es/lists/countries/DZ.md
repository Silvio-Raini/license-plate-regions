# Argelia (DZ)

- Continente: África
- Registros: 104 (58 activos, 46 inactivos)
- Datos: [`DZ.json`](../../data/countries/DZ.json)
- Notas: [`DZ.md`](../../notes/DZ.md)
- Fuentes: [`DZ.md`](../../sources/DZ.md)

## Información adicional

# Argelia (DZ)

## Sistema actual
Puramente numérico desde 1975: número de serie, grupo de tres dígitos (clase de vehículo y año) y, al final, la wilaya de dos dígitos. La wilaya figura como `suffix`. Se asignan los códigos del `01` al `58`. Desde enero de 2022, los códigos del `49` al `58` se aplican a las wilayas creadas en 2019.

## Conjunto de datos
104 registros: 58 activos, 46 inactivos.

- `01`–`58`: wilayas actuales.
- `59`–`69`: establecidos en el Journal officiel del 15 de julio de 2026; asignación a partir del 1 de enero de 2027. A 30 de diciembre de 2026 aún no estaban en uso, de ahí `is_active: false`.
- `91`–`94`: códigos franceses de département, 1951–1957.
- `9A`–`9M`, `9R`, `9T`, `8A`, `8B`: códigos de département, 1957–1963.
- `A`–`T`, excepto `I`, `N`, `O`, `P`, `Q`, `U`: prefijos alfabéticos desde 1963 hasta el cambio de sistema en 1975.

## No registrado
- `AL`: identificador nacional hasta 1951, no un código regional. El dígito que lo seguía designaba series, no los tres départements.
- Diplomáticos, fuerzas armadas, presidencia, `WW`, tránsito.
- Clase de vehículo y año de fabricación en el grupo central.

## Lagunas
- `9N` (Aumale) y `9P` (Bougie): una fuente indica estos códigos para 1958–1959, mientras que Wikipedia en alemán afirma que no se asignaron. No incluidos.
- Las fuentes no coinciden sobre si la serie alfabética terminó ya en 1975 o solo en 1976. En el conjunto de datos figura el decreto del 23 de junio de 1975.
- A finales de 2022 y de nuevo en 2025 se estaba preparando un número único de ámbito nacional, sin wilaya, que había sido anunciado; en las fuentes consultadas no está documentada ninguna fecha de introducción.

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

## Códigos de matrícula

| Código | Posición | Tipo | Región | Región superior | Activo | Notas |
| --- | --- | --- | --- | --- | --- | --- |
| 01 | suffix | numbers | Adrar | Argelia | sí | Número de wilaya al final de la placa, sistema vigente desde 1975. |
| 02 | suffix | numbers | Chlef | Argelia | sí | Número de wilaya al final de la placa, sistema vigente desde 1975. |
| 03 | suffix | numbers | Laghouat | Argelia | sí | Número de wilaya al final de la placa, sistema vigente desde 1975. |
| 04 | suffix | numbers | Oum El Bouaghi | Argelia | sí | Número de wilaya al final de la placa, sistema vigente desde 1975. |
| 05 | suffix | numbers | Batna | Argelia | sí | Número de wilaya al final de la placa, sistema vigente desde 1975. |
| 06 | suffix | numbers | Béjaïa | Argelia | sí | Número de wilaya al final de la placa, sistema vigente desde 1975. |
| 07 | suffix | numbers | Biskra | Argelia | sí | Número de wilaya al final de la placa, sistema vigente desde 1975. |
| 08 | suffix | numbers | Béchar | Argelia | sí | Número de wilaya al final de la placa, sistema vigente desde 1975. |
| 09 | suffix | numbers | Blida | Argelia | sí | Número de wilaya al final de la placa, sistema vigente desde 1975. |
| 10 | suffix | numbers | Bouira | Argelia | sí | Número de wilaya al final de la placa, sistema vigente desde 1975. |
| 11 | suffix | numbers | Tamanrasset | Argelia | sí | Número de wilaya al final de la placa, sistema vigente desde 1975. |
| 12 | suffix | numbers | Tébessa | Argelia | sí | Número de wilaya al final de la placa, sistema vigente desde 1975. |
| 13 | suffix | numbers | Tlemcen | Argelia | sí | Número de wilaya al final de la placa, sistema vigente desde 1975. |
| 14 | suffix | numbers | Tiaret | Argelia | sí | Número de wilaya al final de la placa, sistema vigente desde 1975. |
| 15 | suffix | numbers | Tizi Ouzou | Argelia | sí | Número de wilaya al final de la placa, sistema vigente desde 1975. |
| 16 | suffix | numbers | Alger | Argelia | sí | Número de wilaya al final de la placa, sistema vigente desde 1975. En Alger, el número de serie tiene seis dígitos; en los demás casos, cinco. |
| 17 | suffix | numbers | Djelfa | Argelia | sí | Número de wilaya al final de la placa, sistema vigente desde 1975. |
| 18 | suffix | numbers | Jijel | Argelia | sí | Número de wilaya al final de la placa, sistema vigente desde 1975. |
| 19 | suffix | numbers | Sétif | Argelia | sí | Número de wilaya al final de la placa, sistema vigente desde 1975. |
| 20 | suffix | numbers | Saïda | Argelia | sí | Número de wilaya al final de la placa, sistema vigente desde 1975. |
| 21 | suffix | numbers | Skikda | Argelia | sí | Número de wilaya al final de la placa, sistema vigente desde 1975. |
| 22 | suffix | numbers | Sidi Bel Abbès | Argelia | sí | Número de wilaya al final de la placa, sistema vigente desde 1975. |
| 23 | suffix | numbers | Annaba | Argelia | sí | Número de wilaya al final de la placa, sistema vigente desde 1975. |
| 24 | suffix | numbers | Guelma | Argelia | sí | Número de wilaya al final de la placa, sistema vigente desde 1975. |
| 25 | suffix | numbers | Constantine | Argelia | sí | Número de wilaya al final de la placa, sistema vigente desde 1975. |
| 26 | suffix | numbers | Médéa | Argelia | sí | Número de wilaya al final de la placa, sistema vigente desde 1975. |
| 27 | suffix | numbers | Mostaganem | Argelia | sí | Número de wilaya al final de la placa, sistema vigente desde 1975. |
| 28 | suffix | numbers | M'Sila | Argelia | sí | Número de wilaya al final de la placa, sistema vigente desde 1975. |
| 29 | suffix | numbers | Mascara | Argelia | sí | Número de wilaya al final de la placa, sistema vigente desde 1975. |
| 30 | suffix | numbers | Ouargla | Argelia | sí | Número de wilaya al final de la placa, sistema vigente desde 1975. |
| 31 | suffix | numbers | Oran | Argelia | sí | Número de wilaya al final de la placa, sistema vigente desde 1975. |
| 32 | suffix | numbers | El Bayadh | Argelia | sí | Número de wilaya al final de la placa, sistema vigente desde 1975. |
| 33 | suffix | numbers | Illizi | Argelia | sí | Número de wilaya al final de la placa, sistema vigente desde 1975. |
| 34 | suffix | numbers | Bordj Bou Arreridj | Argelia | sí | Número de wilaya al final de la placa, sistema vigente desde 1975. |
| 35 | suffix | numbers | Boumerdès | Argelia | sí | Número de wilaya al final de la placa, sistema vigente desde 1975. |
| 36 | suffix | numbers | El Tarf | Argelia | sí | Número de wilaya al final de la placa, sistema vigente desde 1975. |
| 37 | suffix | numbers | Tindouf | Argelia | sí | Número de wilaya al final de la placa, sistema vigente desde 1975. |
| 38 | suffix | numbers | Tissemsilt | Argelia | sí | Número de wilaya al final de la placa, sistema vigente desde 1975. |
| 39 | suffix | numbers | El Oued | Argelia | sí | Número de wilaya al final de la placa, sistema vigente desde 1975. |
| 40 | suffix | numbers | Khenchela | Argelia | sí | Número de wilaya al final de la placa, sistema vigente desde 1975. |
| 41 | suffix | numbers | Souk Ahras | Argelia | sí | Número de wilaya al final de la placa, sistema vigente desde 1975. |
| 42 | suffix | numbers | Tipaza | Argelia | sí | Número de wilaya al final de la placa, sistema vigente desde 1975. |
| 43 | suffix | numbers | Mila | Argelia | sí | Número de wilaya al final de la placa, sistema vigente desde 1975. |
| 44 | suffix | numbers | Aïn Defla | Argelia | sí | Número de wilaya al final de la placa, sistema vigente desde 1975. |
| 45 | suffix | numbers | Naâma | Argelia | sí | Número de wilaya al final de la placa, sistema vigente desde 1975. |
| 46 | suffix | numbers | Aïn Témouchent | Argelia | sí | Número de wilaya al final de la placa, sistema vigente desde 1975. |
| 47 | suffix | numbers | Ghardaïa | Argelia | sí | Número de wilaya al final de la placa, sistema vigente desde 1975. |
| 48 | suffix | numbers | Relizane | Argelia | sí | Número de wilaya al final de la placa, sistema vigente desde 1975. |
| 49 | suffix | numbers | Timimoun | Argelia | sí | Código propio desde enero de 2022; la wilaya se creó en diciembre de 2019. Número de wilaya al final de la placa, sistema vigente desde 1975. |
| 50 | suffix | numbers | Bordj Badji Mokhtar | Argelia | sí | Código propio desde enero de 2022; la wilaya se creó en diciembre de 2019. Número de wilaya al final de la placa, sistema vigente desde 1975. |
| 51 | suffix | numbers | Ouled Djellal | Argelia | sí | Código propio desde enero de 2022; la wilaya se creó en diciembre de 2019. Número de wilaya al final de la placa, sistema vigente desde 1975. |
| 52 | suffix | numbers | Béni Abbès | Argelia | sí | Código propio desde enero de 2022; la wilaya se creó en diciembre de 2019. Número de wilaya al final de la placa, sistema vigente desde 1975. |
| 53 | suffix | numbers | In Salah | Argelia | sí | Código propio desde enero de 2022; la wilaya se creó en diciembre de 2019. Número de wilaya al final de la placa, sistema vigente desde 1975. |
| 54 | suffix | numbers | In Guezzam | Argelia | sí | Código propio desde enero de 2022; la wilaya se creó en diciembre de 2019. Número de wilaya al final de la placa, sistema vigente desde 1975. |
| 55 | suffix | numbers | Touggourt | Argelia | sí | Código propio desde enero de 2022; la wilaya se creó en diciembre de 2019. Número de wilaya al final de la placa, sistema vigente desde 1975. |
| 56 | suffix | numbers | Djanet | Argelia | sí | Código propio desde enero de 2022; la wilaya se creó en diciembre de 2019. Número de wilaya al final de la placa, sistema vigente desde 1975. |
| 57 | suffix | numbers | El M'Ghair | Argelia | sí | Código propio desde enero de 2022; la wilaya se creó en diciembre de 2019. Número de wilaya al final de la placa, sistema vigente desde 1975. |
| 58 | suffix | numbers | El Meniaa | Argelia | sí | Código propio desde enero de 2022; la wilaya se creó en diciembre de 2019. Número de wilaya al final de la placa, sistema vigente desde 1975. |
| 59 | suffix | numbers | Aflou | Argelia | no | Establecido en el Journal officiel n.º 50 del 15 de julio de 2026. La asignación comienza el 1 de enero de 2027; hasta entonces se aplica el código de la wilaya anterior. |
| 60 | suffix | numbers | Barika | Argelia | no | Establecido en el Journal officiel n.º 50 del 15 de julio de 2026. La asignación comienza el 1 de enero de 2027; hasta entonces se aplica el código de la wilaya anterior. |
| 61 | suffix | numbers | El Kantara | Argelia | no | Establecido en el Journal officiel n.º 50 del 15 de julio de 2026. La asignación comienza el 1 de enero de 2027; hasta entonces se aplica el código de la wilaya anterior. |
| 62 | suffix | numbers | Bir El Ater | Argelia | no | Establecido en el Journal officiel n.º 50 del 15 de julio de 2026. La asignación comienza el 1 de enero de 2027; hasta entonces se aplica el código de la wilaya anterior. |
| 63 | suffix | numbers | El Aricha | Argelia | no | Establecido en el Journal officiel n.º 50 del 15 de julio de 2026. La asignación comienza el 1 de enero de 2027; hasta entonces se aplica el código de la wilaya anterior. |
| 64 | suffix | numbers | Ksar Chellala | Argelia | no | Establecido en el Journal officiel n.º 50 del 15 de julio de 2026. La asignación comienza el 1 de enero de 2027; hasta entonces se aplica el código de la wilaya anterior. |
| 65 | suffix | numbers | Aïn Ouessara | Argelia | no | Establecido en el Journal officiel n.º 50 del 15 de julio de 2026. La asignación comienza el 1 de enero de 2027; hasta entonces se aplica el código de la wilaya anterior. |
| 66 | suffix | numbers | Messaad | Argelia | no | Establecido en el Journal officiel n.º 50 del 15 de julio de 2026. La asignación comienza el 1 de enero de 2027; hasta entonces se aplica el código de la wilaya anterior. |
| 67 | suffix | numbers | Ksar El Boukhari | Argelia | no | Establecido en el Journal officiel n.º 50 del 15 de julio de 2026. La asignación comienza el 1 de enero de 2027; hasta entonces se aplica el código de la wilaya anterior. |
| 68 | suffix | numbers | Bou Saâda | Argelia | no | Establecido en el Journal officiel n.º 50 del 15 de julio de 2026. La asignación comienza el 1 de enero de 2027; hasta entonces se aplica el código de la wilaya anterior. |
| 69 | suffix | numbers | El Abiodh Sidi Cheikh | Argelia | no | Establecido en el Journal officiel n.º 50 del 15 de julio de 2026. La asignación comienza el 1 de enero de 2027; hasta entonces se aplica el código de la wilaya anterior. |
| 91 | suffix | numbers | Alger | Argelia | no | Histórico, de 1951 a 1957: sistema francés, código de département al final de la placa. A partir del 1 de junio de 1951, en lugar de AL. |
| 92 | suffix | numbers | Oran | Argelia | no | Histórico, de 1951 a 1957: sistema francés, código de département al final de la placa. A partir del 1 de junio de 1951, en lugar de AL. |
| 93 | suffix | numbers | Constantine | Argelia | no | Histórico, de 1951 a 1957: sistema francés, código de département al final de la placa. A partir del 1 de junio de 1951, en lugar de AL. |
| 94 | suffix | numbers | Territoires du Sud | Argelia | no | Histórico, de 1951 a 1957: sistema francés, código de département al final de la placa. A partir del 1 de junio de 1951, en lugar de AL. |
| 9A | suffix | alphanumeric | Alger | Argelia | no | Histórico, de 1957 a 1963, sucesor del 91. |
| 9B | suffix | alphanumeric | Batna | Argelia | no | Histórico, de 1957 a 1963. |
| 9C | suffix | alphanumeric | Bône | Argelia | no | Histórico, de 1957 a 1963. Hoy Annaba. |
| 9D | suffix | alphanumeric | Constantine | Argelia | no | Histórico, de 1957 a 1963, sucesor del 93. |
| 9E | suffix | alphanumeric | Médéa | Argelia | no | Histórico, de 1957 a 1963. |
| 9F | suffix | alphanumeric | Mostaganem | Argelia | no | Histórico, de 1957 a 1963. |
| 9G | suffix | alphanumeric | Oran | Argelia | no | Histórico, de 1957 a 1963, sucesor del 92. |
| 9H | suffix | alphanumeric | Orléansville | Argelia | no | Histórico, de 1957 a 1963. Más tarde El Asnam, hoy Chlef. |
| 9J | suffix | alphanumeric | Sétif | Argelia | no | Histórico, de 1957 a 1963. |
| 9K | suffix | alphanumeric | Tiaret | Argelia | no | Histórico, de 1957 a 1963. |
| 9L | suffix | alphanumeric | Tizi-Ouzou | Argelia | no | Histórico, de 1957 a 1963. |
| 9M | suffix | alphanumeric | Tlemcen | Argelia | no | Histórico, de 1957 a 1963. |
| 9R | suffix | alphanumeric | Saïda | Argelia | no | Histórico, desde 1958/1960 hasta 1963. Según la fuente, la introducción se fecha en 1958 o en 1960. |
| 9T | suffix | alphanumeric | Territoires du Sud | Argelia | no | Histórico, de 1957 a 1958, sucesor del 94. Sustituido en 1958 por 8A y 8B. |
| 8A | suffix | alphanumeric | Oasis | Argelia | no | Histórico, desde 1958 hasta 1963. Département meridional, zona en torno a Laghouat. |
| 8B | suffix | alphanumeric | Saoura | Argelia | no | Histórico, desde 1958 hasta 1963. Département meridional, zona en torno a Béchar. |
| A | prefix | letters | Alger | Argelia | no | Histórico, desde 1963 hasta el cambio a los números de wilaya (decreto del 23 de junio de 1975). Letra al principio de la placa. |
| B | prefix | letters | Batna | Argelia | no | Histórico, desde 1963 hasta el cambio a los números de wilaya (decreto del 23 de junio de 1975). Letra al principio de la placa. |
| C | prefix | letters | Bône | Argelia | no | Histórico, desde 1963 hasta el cambio a los números de wilaya (decreto del 23 de junio de 1975). Letra al principio de la placa. Bône se llama hoy Annaba. |
| D | prefix | letters | Constantine | Argelia | no | Histórico, desde 1963 hasta el cambio a los números de wilaya (decreto del 23 de junio de 1975). Letra al principio de la placa. |
| E | prefix | letters | Médéa | Argelia | no | Histórico, desde 1963 hasta el cambio a los números de wilaya (decreto del 23 de junio de 1975). Letra al principio de la placa. |
| F | prefix | letters | Mostaganem | Argelia | no | Histórico, desde 1963 hasta el cambio a los números de wilaya (decreto del 23 de junio de 1975). Letra al principio de la placa. |
| G | prefix | letters | Oasis | Argelia | no | Histórico, desde 1963 hasta el cambio a los números de wilaya (decreto del 23 de junio de 1975). Letra al principio de la placa. Zona en torno a Laghouat. |
| H | prefix | letters | Oran | Argelia | no | Histórico, desde 1963 hasta el cambio a los números de wilaya (decreto del 23 de junio de 1975). Letra al principio de la placa. |
| J | prefix | letters | Orléansville | Argelia | no | Histórico, desde 1963 hasta el cambio a los números de wilaya (decreto del 23 de junio de 1975). Letra al principio de la placa. Orléansville pasó a llamarse más tarde El Asnam y hoy se llama Chlef. |
| K | prefix | letters | Saïda | Argelia | no | Histórico, desde 1963 hasta el cambio a los números de wilaya (decreto del 23 de junio de 1975). Letra al principio de la placa. |
| L | prefix | letters | Saoura | Argelia | no | Histórico, desde 1963 hasta el cambio a los números de wilaya (decreto del 23 de junio de 1975). Letra al principio de la placa. Zona en torno a Béchar. |
| M | prefix | letters | Sétif | Argelia | no | Histórico, desde 1963 hasta el cambio a los números de wilaya (decreto del 23 de junio de 1975). Letra al principio de la placa. |
| R | prefix | letters | Tiaret | Argelia | no | Histórico, desde 1963 hasta el cambio a los números de wilaya (decreto del 23 de junio de 1975). Letra al principio de la placa. |
| S | prefix | letters | Tizi-Ouzou | Argelia | no | Histórico, desde 1963 hasta el cambio a los números de wilaya (decreto del 23 de junio de 1975). Letra al principio de la placa. |
| T | prefix | letters | Tlemcen | Argelia | no | Histórico, desde 1963 hasta el cambio a los números de wilaya (decreto del 23 de junio de 1975). Letra al principio de la placa. |
