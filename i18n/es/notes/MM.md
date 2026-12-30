# Myanmar (Birmania) (MM)

## Sistema actual
Aprobada por el Departamento de Administración de Transportes por Carretera. A partir del 1 de julio de 2021, la línea superior incluye un código de tres letras, un himno y el número de municipios, por ejemplo YGN-38, seguido de número de serie y designación de vehículos. Los códigos de la región latina han sido válidos desde septiembre de 2013; de 2013 a 2021 sin número de municipios.

## Conjunto de datos
- 15 códigos de región, `position: prefix`, `code_type: letters`.
- 330 códigos de township, rangos según Wikipedia y las listas de townships: AYY 1–26, BGO 1–28, CHN 1–9, KYH 1–7, KCN 1–18, KYN 1–7, MGY 1–25, MDY 1–28, MON 1–10, NPW 1–8, RKE 1–17, SGG 1–37, SHN 1–55, TNI 1–10, YGN 1–45. `position: prefix`, `code_type: alphanumeric`.
- `parent_region` de los códigos de la región es "Myanmar"; para los códigos municipales, la región o el estado.
- Naipyidó: NPW. OpenVan menciona además NPT; Wikipedia, globallicenseplates y las listas de townships usan NPW.

## Correcciones de la lista
- En las listas de townships, BGO se imprimió en parte como BG0. Se adopta BGO.
- MGY-16 Salin: ambas listas imprimen MGY-15; el número atómico es 16, el código más cercano MGY-17.
- AYY-23 Myanaung: ambas listas imprimen AY32; el número atómico es 23, los vecinos son AYY-22 y AYYY-24.
- SHN-4 figura en la lista como ခင်ချို. City Population nombra el township Nawnghkio con နောင်ချို. La equiparación no está documentada; `region_name` repite el código.

## No registrado
- Diplomáticos (CD), UN, IO, series religiosas RLG y coches fúnebres HSE.
- Placas Wa-State que comienzan con W y tienen su propio diseño.
- letras en serie y colores de la clase del vehículo.

## Lagunas
- 1999–2013: placas en escritura birmana. OpenVan dice que el nombre de la región figuraba en la placa. No se encontró una lista completa de los caracteres de las placas de entonces.
- La lista de townships del 1.7.2021 está encabezada como propuesta. Los ejemplos de Wikipedia y la lista del 12.2.2023 coinciden para las demás regiones. La lista de 2023 omite Shan y Tanintharyi; para ellas solo existe la lista de 2021.
- YGN-6 Hlaingthaya: dividido en Oriente y Oeste desde 2020. Las listas de placas y el sitio del gobierno de Yangon tienen el nombre indiviso.
- YGN-37 Seikkan: Wikipedia llama la resolución 2020, y las listas de placas y el sitio del gobierno de Yangon continúan el nombre.
- Algunos nombres de la ciudad difieren de la ortografía administrativa en la lista de placas; las desviaciones están en `notes`.
