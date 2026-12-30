# Myanmar (MM)

## Sistema actual
La matriculación corre a cargo del Road Transport Administration Department. Desde el 1 de julio de 2021, la línea superior muestra un código regional de tres letras, un guion y el número del township, por ejemplo YGN-38. Debajo figuran el número de serie y la denominación del vehículo. Los códigos regionales en caracteres latinos están vigentes desde septiembre de 2013; de 2013 a 2021, sin número de township. Hay 15 códigos regionales: siete regiones, siete estados y Naypyidaw.

## Conjunto de datos
- 15 códigos regionales, `position: prefix`, `code_type: letters`.
- 330 códigos de township, rangos según Wikipedia y las listas de townships: AYY 1–26, BGO 1–28, CHN 1–9, KYH 1–7, KCN 1–18, KYN 1–7, MGY 1–25, MDY 1–28, MON 1–10, NPW 1–8, RKE 1–17, SGG 1–37, SHN 1–55, TNI 1–10, YGN 1–45. `position: prefix`, `code_type: alphanumeric`.
- `parent_region` de los códigos regionales es «Myanmar»; en los códigos de township, es la región o el estado.
- Naypyidaw: NPW. OpenVan menciona además NPT; Wikipedia, globallicenseplates y las listas de townships usan NPW.

## Correcciones de las listas
- En las listas de townships, BGO aparece a veces impreso como BG0. La forma adoptada es BGO.
- MGY-16 Salin: ambas listas imprimen MGY-15; el número de orden es 16 y el código siguiente es MGY-17.
- AYY-23 Myanaung: ambas listas imprimen AYY32; el número de orden es 23 y los códigos contiguos son AYY-22 y AYY-24.
- SHN-4 figura en la lista como ခင်ချို. City Population menciona el township de Nawnghkio con နောင်ချို. La equiparación de ambos no está documentada; `region_name` repite el código.

## No registrado
- Diplomáticos (CD), Naciones Unidas (UN), otras organizaciones internacionales (IO), series religiosas RLG y coches fúnebres HSE.
- Placas de Wa State, que empiezan por W y tienen un diseño propio.
- Letras de serie y colores de la clase de vehículo.

## Lagunas
- 1999–2013: placas en escritura birmana. Según OpenVan, el nombre de la región figuraba en la placa. No se ha encontrado ninguna lista completa de los caracteres usados entonces en las placas.
- La lista de townships del 1 de julio de 2021 lleva un encabezado que la presenta como propuesta. Los ejemplos de Wikipedia y la lista del 12 de febrero de 2023 coinciden para las demás regiones. La lista de 2023 omite Shan y Tanintharyi; para estos solo se dispone de la lista de 2021.
- YGN-6 Hlaingthaya: dividido en East y West desde 2020. Las listas de placas y el sitio web del gobierno de Yangon recogen el nombre sin dividir. Faltan códigos de placa propios.
- YGN-37 Seikkan: Wikipedia menciona su disolución en 2020. Las listas de placas y el sitio web del gobierno de Yangon siguen recogiendo el nombre.
- En la lista de placas, algunos nombres de townships difieren de la grafía administrativa; las diferencias figuran en `notes`.
