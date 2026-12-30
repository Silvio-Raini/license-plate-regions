# Myanmar (MM)

- Continente: Asia
- Registros: 345 (345 activos, 0 inactivos)
- Datos: [`MM.json`](../../data/countries/MM.json)
- Notas: [`MM.md`](../../notes/MM.md)
- Fuentes: [`MM.md`](../../sources/MM.md)

## Información adicional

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

## Fuentes

# Fuentes MM

- https://en.wikipedia.org/wiki/Vehicle_registration_plates_of_Myanmar
- https://globallicenseplates.com/en/countries/myanmar/region-codes/
- https://www.automobiledirectory.com.mm/article/car-number-plate-by-township.html
- https://achawlaymyar.com/archives/85513
- https://www.citypopulation.de/en/myanmar/mun/admin/
- https://openvan.camp/en/license-plates/myanmar
- https://www.yangon.gov.mm/township-list/
- https://en.wikipedia.org/wiki/Seikkan_Township
- https://en.wikipedia.org/wiki/Hlaingthaya_East_Township
- https://en.wikipedia.org/wiki/Nawnghkio_Township

## Códigos de matrícula

| Código | Posición | Tipo | Región | Región superior | Activo | Notas |
| --- | --- | --- | --- | --- | --- | --- |
| AYY | prefix | letters | Ayeyarwady | Myanmar | sí | Código regional de tres letras en la línea superior. En escritura latina desde septiembre de 2013; desde el 1 de julio de 2021 le sigue el número del township. |
| BGO | prefix | letters | Bago | Myanmar | sí | Código regional de tres letras en la línea superior. En escritura latina desde septiembre de 2013; desde el 1 de julio de 2021 le sigue el número del township. |
| CHN | prefix | letters | Chin | Myanmar | sí | Código regional de tres letras en la línea superior. En escritura latina desde septiembre de 2013; desde el 1 de julio de 2021 le sigue el número del township. |
| KYH | prefix | letters | Kayah | Myanmar | sí | Código regional de tres letras en la línea superior. En escritura latina desde septiembre de 2013; desde el 1 de julio de 2021 le sigue el número del township. |
| KCN | prefix | letters | Kachin | Myanmar | sí | Código regional de tres letras en la línea superior. En escritura latina desde septiembre de 2013; desde el 1 de julio de 2021 le sigue el número del township. |
| KYN | prefix | letters | Kayin | Myanmar | sí | Código regional de tres letras en la línea superior. En escritura latina desde septiembre de 2013; desde el 1 de julio de 2021 le sigue el número del township. |
| MGY | prefix | letters | Magway | Myanmar | sí | Código regional de tres letras en la línea superior. En escritura latina desde septiembre de 2013; desde el 1 de julio de 2021 le sigue el número del township. |
| MDY | prefix | letters | Mandalay | Myanmar | sí | Código regional de tres letras en la línea superior. En escritura latina desde septiembre de 2013; desde el 1 de julio de 2021 le sigue el número del township. |
| MON | prefix | letters | Mon | Myanmar | sí | Código regional de tres letras en la línea superior. En escritura latina desde septiembre de 2013; desde el 1 de julio de 2021 le sigue el número del township. |
| NPW | prefix | letters | Naypyidaw | Myanmar | sí | Código regional de tres letras en la línea superior. En escritura latina desde septiembre de 2013; desde el 1 de julio de 2021 le sigue el número del township. |
| RKE | prefix | letters | Rakhine | Myanmar | sí | Código regional de tres letras en la línea superior. En escritura latina desde septiembre de 2013; desde el 1 de julio de 2021 le sigue el número del township. |
| SGG | prefix | letters | Sagaing | Myanmar | sí | Código regional de tres letras en la línea superior. En escritura latina desde septiembre de 2013; desde el 1 de julio de 2021 le sigue el número del township. |
| SHN | prefix | letters | Shan | Myanmar | sí | Código regional de tres letras en la línea superior. En escritura latina desde septiembre de 2013; desde el 1 de julio de 2021 le sigue el número del township. |
| TNI | prefix | letters | Tanintharyi | Myanmar | sí | Código regional de tres letras en la línea superior. En escritura latina desde septiembre de 2013; desde el 1 de julio de 2021 le sigue el número del township. |
| YGN | prefix | letters | Yangon | Myanmar | sí | Código regional de tres letras en la línea superior. En escritura latina desde septiembre de 2013; desde el 1 de julio de 2021 le sigue el número del township. |
| KCN-1 | prefix | alphanumeric | Kawnglanghpu | Estado de Kachin | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ခေါင်လန်ဖူး. |
| KCN-2 | prefix | alphanumeric | Sumprabum | Estado de Kachin | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဆွမ်ပရာဘွမ်. |
| KCN-3 | prefix | alphanumeric | Nogmung | Estado de Kachin | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: နောင်မွန်း. |
| KCN-4 | prefix | alphanumeric | Putao | Estado de Kachin | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ပူတာအို. |
| KCN-5 | prefix | alphanumeric | Machanbaw | Estado de Kachin | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မချမ်းဘော. |
| KCN-6 | prefix | alphanumeric | Bhamo | Estado de Kachin | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဗန်းမော်. |
| KCN-7 | prefix | alphanumeric | Mansi | Estado de Kachin | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မံစီ. |
| KCN-8 | prefix | alphanumeric | Momauk | Estado de Kachin | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မိုးမောက်. |
| KCN-9 | prefix | alphanumeric | Shwegu | Estado de Kachin | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ရွှေကူ. |
| KCN-10 | prefix | alphanumeric | Hpakant | Estado de Kachin | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဖားကန့်. |
| KCN-11 | prefix | alphanumeric | Mogaung | Estado de Kachin | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မိုးကောင်း. |
| KCN-12 | prefix | alphanumeric | Mohnyin | Estado de Kachin | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မိုးညှင်း. |
| KCN-13 | prefix | alphanumeric | Chipwi | Estado de Kachin | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ချီဖွေ. |
| KCN-14 | prefix | alphanumeric | Hsawlaw | Estado de Kachin | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဆော့လော်. |
| KCN-15 | prefix | alphanumeric | Tanai | Estado de Kachin | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: တနိုင်း. |
| KCN-16 | prefix | alphanumeric | Myitkyina | Estado de Kachin | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မြစ်ကြီးနား. |
| KCN-17 | prefix | alphanumeric | Waingmaw | Estado de Kachin | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဝိုင်းမော်. |
| KCN-18 | prefix | alphanumeric | Injangyang | Estado de Kachin | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: အင်ဂျန်းယန်. |
| KYH-1 | prefix | alphanumeric | Hpasawng | Estado de Kayah | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဖားဆောင်း. |
| KYH-2 | prefix | alphanumeric | Bawlakhe | Estado de Kayah | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဘောလခဲ့. Forma en la lista: ဘောလခဲ့; nombre administrativo: ဘောလခဲ. |
| KYH-3 | prefix | alphanumeric | Mese | Estado de Kayah | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မယ်စဲ. |
| KYH-4 | prefix | alphanumeric | Demoso | Estado de Kayah | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဒီးမော့ဆို. |
| KYH-5 | prefix | alphanumeric | Hpruso | Estado de Kayah | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဖရူဆို. |
| KYH-6 | prefix | alphanumeric | Shadaw | Estado de Kayah | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ရှားတော. |
| KYH-7 | prefix | alphanumeric | Loikaw | Estado de Kayah | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: လွိုင်ကော်. |
| KYN-1 | prefix | alphanumeric | Kawkareik | Estado de Kayin | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကော့ကရိတ်. |
| KYN-2 | prefix | alphanumeric | Kyainseikgyi | Estado de Kayin | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကြာအင်းဆိပ်ကြီး. |
| KYN-3 | prefix | alphanumeric | Hpapun | Estado de Kayin | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဖာပွန်. |
| KYN-4 | prefix | alphanumeric | Hpa-An | Estado de Kayin | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဘားအံ. |
| KYN-5 | prefix | alphanumeric | Hlaingbwe | Estado de Kayin | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: လှိုင်းဘွဲ့. |
| KYN-6 | prefix | alphanumeric | Thandaunggyi | Estado de Kayin | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: သံတောင်ကြီး. |
| KYN-7 | prefix | alphanumeric | Myawaddy | Estado de Kayin | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မြဝတီ. |
| CHN-1 | prefix | alphanumeric | Tedim | Estado Chin | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: တီးတိန်. |
| CHN-2 | prefix | alphanumeric | Tonzang | Estado Chin | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: တွန်းဇန်. |
| CHN-3 | prefix | alphanumeric | Falam | Estado Chin | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဖလမ်း. |
| CHN-4 | prefix | alphanumeric | Kanpetlet | Estado Chin | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကန်ပက်လက်. |
| CHN-5 | prefix | alphanumeric | Paletwa | Estado Chin | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ပလက်ဝ. |
| CHN-6 | prefix | alphanumeric | Matupi | Estado Chin | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မတူပီ. |
| CHN-7 | prefix | alphanumeric | Mindat | Estado Chin | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မင်းတပ်. |
| CHN-8 | prefix | alphanumeric | Thantlang | Estado Chin | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ထန်တလန်. |
| CHN-9 | prefix | alphanumeric | Hakha | Estado Chin | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဟားခါး. |
| SGG-1 | prefix | alphanumeric | Kale | Región de Sagaing | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကလေး. |
| SGG-2 | prefix | alphanumeric | Kalewa | Región de Sagaing | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကလေးဝ. |
| SGG-3 | prefix | alphanumeric | Mingin | Región de Sagaing | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မင်းကင်း. |
| SGG-4 | prefix | alphanumeric | Katha | Región de Sagaing | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကသာ. |
| SGG-5 | prefix | alphanumeric | Kawlin | Región de Sagaing | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကောလင်း. |
| SGG-6 | prefix | alphanumeric | Tigyaing | Región de Sagaing | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ထီးချိုင့်. |
| SGG-7 | prefix | alphanumeric | Pinlebu | Región de Sagaing | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ပင်လည်ဘူး. |
| SGG-8 | prefix | alphanumeric | Banmauk | Región de Sagaing | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဗန်းမောက်. |
| SGG-9 | prefix | alphanumeric | Wuntho | Región de Sagaing | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဝန်းသို. |
| SGG-10 | prefix | alphanumeric | Indaw | Región de Sagaing | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: အင်းတော်. |
| SGG-11 | prefix | alphanumeric | Kanbalu | Región de Sagaing | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကန့်ဘလူ. |
| SGG-12 | prefix | alphanumeric | Kyunhla | Región de Sagaing | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကျွန်းလှ. |
| SGG-13 | prefix | alphanumeric | Taze | Región de Sagaing | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: တန့်ဆည်. |
| SGG-14 | prefix | alphanumeric | Ye-U | Región de Sagaing | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ရေဦး. |
| SGG-15 | prefix | alphanumeric | Hkamti | Región de Sagaing | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ခန္တီး. |
| SGG-16 | prefix | alphanumeric | Nanyun | Región de Sagaing | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: နန်းယွန်း. |
| SGG-17 | prefix | alphanumeric | Lahe | Región de Sagaing | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: လဟယ်. |
| SGG-18 | prefix | alphanumeric | Leshi | Región de Sagaing | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: လေရှီး. |
| SGG-19 | prefix | alphanumeric | Homalin | Región de Sagaing | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဟုမ္မလင်း. |
| SGG-20 | prefix | alphanumeric | Sagaing | Región de Sagaing | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: စစ်ကိုင်း. |
| SGG-21 | prefix | alphanumeric | Myinmu | Región de Sagaing | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မြင်းမူ. |
| SGG-22 | prefix | alphanumeric | Myaung | Región de Sagaing | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မြောင်. |
| SGG-23 | prefix | alphanumeric | Tamu | Región de Sagaing | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: တမူး. |
| SGG-24 | prefix | alphanumeric | Paungbyin | Región de Sagaing | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဖောင်းပြင်. |
| SGG-25 | prefix | alphanumeric | Mawlaik | Región de Sagaing | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မော်လိုက်. |
| SGG-26 | prefix | alphanumeric | Chaung-U | Región de Sagaing | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ချောင်းဦး. |
| SGG-27 | prefix | alphanumeric | Budalin | Región de Sagaing | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဘုတလင်. |
| SGG-28 | prefix | alphanumeric | Monywa | Región de Sagaing | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မုံရွာ. |
| SGG-29 | prefix | alphanumeric | Ayadaw | Región de Sagaing | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: အရာတော်. |
| SGG-30 | prefix | alphanumeric | Kani | Región de Sagaing | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကနီ. |
| SGG-31 | prefix | alphanumeric | Salingyi | Región de Sagaing | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဆားလင်းကြီး. |
| SGG-32 | prefix | alphanumeric | Pale | Región de Sagaing | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ပုလဲ. |
| SGG-33 | prefix | alphanumeric | Yinmabin | Región de Sagaing | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ယင်းမာပင်. |
| SGG-34 | prefix | alphanumeric | Khin-U | Región de Sagaing | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ခင်ဦး. |
| SGG-35 | prefix | alphanumeric | Tabayin | Región de Sagaing | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဒီပဲယင်း. |
| SGG-36 | prefix | alphanumeric | Shwebo | Región de Sagaing | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ရွှေဘို. |
| SGG-37 | prefix | alphanumeric | Wetlet | Región de Sagaing | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဝက်လက်. |
| TNI-1 | prefix | alphanumeric | Kawthaung | Región de Tanintharyi | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကော့သောင်း. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| TNI-2 | prefix | alphanumeric | Bokpyin | Región de Tanintharyi | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဘုတ်ပြင်း. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| TNI-3 | prefix | alphanumeric | Dawei | Región de Tanintharyi | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ထားဝယ်. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| TNI-4 | prefix | alphanumeric | Yebyu | Región de Tanintharyi | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ရေဖြူ. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| TNI-5 | prefix | alphanumeric | Launglon | Región de Tanintharyi | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: လောင်းလုံး. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| TNI-6 | prefix | alphanumeric | Thayetchaung | Región de Tanintharyi | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: သရက်ချောင်း. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| TNI-7 | prefix | alphanumeric | Kyunsu | Región de Tanintharyi | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကျွန်းစု. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| TNI-8 | prefix | alphanumeric | Tanintharyi | Región de Tanintharyi | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: တနင်္သာရီ. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| TNI-9 | prefix | alphanumeric | Palaw | Región de Tanintharyi | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ပုလော. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| TNI-10 | prefix | alphanumeric | Myeik | Región de Tanintharyi | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မြိတ်. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| BGO-1 | prefix | alphanumeric | Kyaukkyi | Región de Bago | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကျောက်ကြီး. |
| BGO-2 | prefix | alphanumeric | Taungoo | Región de Bago | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: တောင်ငူ. |
| BGO-3 | prefix | alphanumeric | Htantabin | Región de Bago | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ထန်းတပင်. |
| BGO-4 | prefix | alphanumeric | Pyu | Región de Bago | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဖြူး. |
| BGO-5 | prefix | alphanumeric | Yedashe | Región de Bago | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ရေတာရှည်. |
| BGO-6 | prefix | alphanumeric | Oktwin | Región de Bago | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: အုတ်တွင်း. |
| BGO-7 | prefix | alphanumeric | Kawa | Región de Bago | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကဝ. |
| BGO-8 | prefix | alphanumeric | Kyauktaga | Región de Bago | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကျောက်တံခါး. |
| BGO-9 | prefix | alphanumeric | Nyaunglebin | Región de Bago | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ညောင်လေးပင်. |
| BGO-10 | prefix | alphanumeric | Daik-U | Región de Bago | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဒိုက်ဦး. |
| BGO-11 | prefix | alphanumeric | Bago | Región de Bago | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ပဲခူး. |
| BGO-12 | prefix | alphanumeric | Shwegyin | Región de Bago | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ရွှေကျင်. |
| BGO-13 | prefix | alphanumeric | Waw | Región de Bago | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဝေါ. |
| BGO-14 | prefix | alphanumeric | Thanatpin | Región de Bago | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: သနပ်ပင်. |
| BGO-15 | prefix | alphanumeric | Paukkhaung | Región de Bago | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ပေါက်ခေါင်း. |
| BGO-16 | prefix | alphanumeric | Paungde | Región de Bago | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ပေါင်းတည်. |
| BGO-17 | prefix | alphanumeric | Padaung | Región de Bago | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ပန်းတောင်း. |
| BGO-18 | prefix | alphanumeric | Pyay | Región de Bago | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ပြည်. |
| BGO-19 | prefix | alphanumeric | Shwedaung | Región de Bago | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ရွှေတောင်. |
| BGO-20 | prefix | alphanumeric | Thegon | Región de Bago | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: သဲကုန်း. |
| BGO-21 | prefix | alphanumeric | Gyobingauk | Región de Bago | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကြို့ပင်ကောက်. |
| BGO-22 | prefix | alphanumeric | Zigon | Región de Bago | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဇီးကုန်း. |
| BGO-23 | prefix | alphanumeric | Nattalin | Región de Bago | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: နတ်တလင်း. |
| BGO-24 | prefix | alphanumeric | Monyo | Región de Bago | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မိုးညို. |
| BGO-25 | prefix | alphanumeric | Minhla | Región de Bago | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မင်းလှ. |
| BGO-26 | prefix | alphanumeric | Letpadan | Región de Bago | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: လက်ပံတန်း. |
| BGO-27 | prefix | alphanumeric | Thayarwady | Región de Bago | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: သာယာဝတီ. |
| BGO-28 | prefix | alphanumeric | Okpho | Región de Bago | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: အုတ်ဖို. |
| MGY-1 | prefix | alphanumeric | Gangaw | Región de Magway | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဂန့်ဂေါ. |
| MGY-2 | prefix | alphanumeric | Saw | Región de Magway | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဆော. |
| MGY-3 | prefix | alphanumeric | Tilin | Región de Magway | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ထီးလင်း. |
| MGY-4 | prefix | alphanumeric | Seikphyu | Región de Magway | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဆိပ်ဖြူ. |
| MGY-5 | prefix | alphanumeric | Pakokku | Región de Magway | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ပခုက္ကူ. |
| MGY-6 | prefix | alphanumeric | Pauk | Región de Magway | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ပေါက်. |
| MGY-7 | prefix | alphanumeric | Myaing | Región de Magway | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မြိုင်. |
| MGY-8 | prefix | alphanumeric | Yesagyo | Región de Magway | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ရေစကြို. |
| MGY-9 | prefix | alphanumeric | Chauk | Región de Magway | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ချောက်. |
| MGY-10 | prefix | alphanumeric | Taungdwingyi | Región de Magway | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: တောင်တွင်းကြီး. |
| MGY-11 | prefix | alphanumeric | Natmauk | Región de Magway | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: နတ်မောက်. |
| MGY-12 | prefix | alphanumeric | Magway | Región de Magway | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မကွေး. |
| MGY-13 | prefix | alphanumeric | Myothit | Región de Magway | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မြို့သစ်. |
| MGY-14 | prefix | alphanumeric | Yenangyaung | Región de Magway | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ရေနံချောင်း. |
| MGY-15 | prefix | alphanumeric | Ngape | Región de Magway | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ငဖဲ. |
| MGY-16 | prefix | alphanumeric | Salin | Región de Magway | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: စလင်း. Ambas listas indican el número de orden 16, pero imprimen el código como MGY-15; el registro siguiente es MGY-17. La forma adoptada es MGY-16. |
| MGY-17 | prefix | alphanumeric | Sidoktaya | Región de Magway | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: စေတုတ္ထရာ. |
| MGY-18 | prefix | alphanumeric | Pwintbyu | Región de Magway | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ပွင့်ဖြူ. |
| MGY-19 | prefix | alphanumeric | Minbu | Región de Magway | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မင်းဘူး. |
| MGY-20 | prefix | alphanumeric | Kamma | Región de Magway | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကံမ. |
| MGY-21 | prefix | alphanumeric | Sinbaungwe | Región de Magway | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဆင်ပေါင်ဝဲ. |
| MGY-22 | prefix | alphanumeric | Mindon | Región de Magway | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မင်းတုန်း. |
| MGY-23 | prefix | alphanumeric | Minhla | Región de Magway | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မင်းလှ. |
| MGY-24 | prefix | alphanumeric | Thayet | Región de Magway | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: သရက်. |
| MGY-25 | prefix | alphanumeric | Aunglan | Región de Magway | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: အောင်လံ. |
| MDY-1 | prefix | alphanumeric | Kyaukse | Región de Mandalay | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကျောက်ဆည်. |
| MDY-2 | prefix | alphanumeric | Sintgaing | Región de Mandalay | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: စဉ့်ကိုင်. |
| MDY-3 | prefix | alphanumeric | Tada-U | Región de Mandalay | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: တံတားဦး. |
| MDY-4 | prefix | alphanumeric | Myittha | Región de Mandalay | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မြစ်သား. |
| MDY-5 | prefix | alphanumeric | Kyaukpadaung | Región de Mandalay | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကျောက်ပန်းတောင်း. |
| MDY-6 | prefix | alphanumeric | Nyaung-U | Región de Mandalay | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ညောင်ဦး. |
| MDY-7 | prefix | alphanumeric | Singu | Región de Mandalay | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: စဉ့်ကူး. |
| MDY-8 | prefix | alphanumeric | Pyinoolwin | Región de Mandalay | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ပြင်ဦးလွင်. |
| MDY-9 | prefix | alphanumeric | Mogok | Región de Mandalay | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မိုးကုတ်. |
| MDY-10 | prefix | alphanumeric | Madaya | Región de Mandalay | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မတ္တရာ. |
| MDY-11 | prefix | alphanumeric | Thabeikkyin | Región de Mandalay | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: သပိတ်ကျင်း. |
| MDY-12 | prefix | alphanumeric | Chanmyathazi | Región de Mandalay | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ချမ်းမြသာစည်. |
| MDY-13 | prefix | alphanumeric | Chanayethazan | Región de Mandalay | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ချမ်းအေးသာဇံ. Forma en la lista: ချမ်းအေးသာဇံ; nombre administrativo también ချမ်းအေးသာစံ. |
| MDY-14 | prefix | alphanumeric | Pyigyidagun | Región de Mandalay | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ပြည်ကြီးတံခွန်. |
| MDY-15 | prefix | alphanumeric | Mahaaungmyay | Región de Mandalay | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မဟာအောင်မြေ. |
| MDY-16 | prefix | alphanumeric | Aungmyethazan | Región de Mandalay | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: အောင်မြေသာဇံ. Forma en la lista: အောင်မြေသာဇံ; nombre administrativo también အောင်မြေသာစံ. |
| MDY-17 | prefix | alphanumeric | Patheingyi | Región de Mandalay | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ပုသိမ်ကြီး. |
| MDY-18 | prefix | alphanumeric | Amarapura | Región de Mandalay | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: အမရပူရ. |
| MDY-19 | prefix | alphanumeric | Mahlaing | Región de Mandalay | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မလှိုင်. |
| MDY-20 | prefix | alphanumeric | Meiktila | Región de Mandalay | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မိတ္ထီလာ. |
| MDY-21 | prefix | alphanumeric | Wundwin | Región de Mandalay | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဝမ်းတွင်း. |
| MDY-22 | prefix | alphanumeric | Thazi | Región de Mandalay | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: သာစည်. |
| MDY-23 | prefix | alphanumeric | Ngazun | Región de Mandalay | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ငါန်းဇွန်. |
| MDY-24 | prefix | alphanumeric | Taungtha | Región de Mandalay | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: တောင်သာ. |
| MDY-25 | prefix | alphanumeric | Natogyi | Región de Mandalay | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: နွားထိုးကြီး. |
| MDY-26 | prefix | alphanumeric | Myingyan | Región de Mandalay | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မြင်းခြံ. |
| MDY-27 | prefix | alphanumeric | Pyawbwe | Región de Mandalay | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ပျော်ဘွယ်. |
| MDY-28 | prefix | alphanumeric | Yamethin | Región de Mandalay | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ရမည်းသင်း. |
| MON-1 | prefix | alphanumeric | Kyaikmaraw | Estado Mon | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကျိုက်မရော. |
| MON-2 | prefix | alphanumeric | Chaungzon | Estado Mon | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ချောင်းဆုံ. |
| MON-3 | prefix | alphanumeric | Mudon | Estado Mon | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မုဒုံ. |
| MON-4 | prefix | alphanumeric | Mawlamyine | Estado Mon | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မော်လမြိုင်. |
| MON-5 | prefix | alphanumeric | Ye | Estado Mon | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ရေး. |
| MON-6 | prefix | alphanumeric | Thanbyuzayat | Estado Mon | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: သံဖြူဇရပ်. |
| MON-7 | prefix | alphanumeric | Kyaikto | Estado Mon | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကျိုက်ထို. |
| MON-8 | prefix | alphanumeric | Paung | Estado Mon | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ပေါင်. |
| MON-9 | prefix | alphanumeric | Bilin | Estado Mon | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဘီးလင်း. |
| MON-10 | prefix | alphanumeric | Thaton | Estado Mon | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: သထုံ. |
| RKE-1 | prefix | alphanumeric | Kyaukpyu | Estado de Rakáin | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကျောက်ဖြူ. |
| RKE-2 | prefix | alphanumeric | Manaung | Estado de Rakáin | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မာန်အောင်. |
| RKE-3 | prefix | alphanumeric | Ramree | Estado de Rakáin | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ရမ်းဗြဲ. |
| RKE-4 | prefix | alphanumeric | Ann | Estado de Rakáin | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: အမ်း. |
| RKE-5 | prefix | alphanumeric | Sittwe | Estado de Rakáin | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: စစ်တွေ. |
| RKE-6 | prefix | alphanumeric | Pauktaw | Estado de Rakáin | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ပေါက်တော. |
| RKE-7 | prefix | alphanumeric | Ponnagyun | Estado de Rakáin | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ပုဏ္ဏားကျွန်း. |
| RKE-8 | prefix | alphanumeric | Rathedaung | Estado de Rakáin | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ရသေ့တောင်. |
| RKE-9 | prefix | alphanumeric | Buthidaung | Estado de Rakáin | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဘူးသီးတောင်. |
| RKE-10 | prefix | alphanumeric | Maungdaw | Estado de Rakáin | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မောင်တော. |
| RKE-11 | prefix | alphanumeric | Kyauktaw | Estado de Rakáin | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကျောက်တော်. |
| RKE-12 | prefix | alphanumeric | Minbya | Estado de Rakáin | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မင်းပြား. |
| RKE-13 | prefix | alphanumeric | Myebon | Estado de Rakáin | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မြေပုံ. |
| RKE-14 | prefix | alphanumeric | Mrauk-U | Estado de Rakáin | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မြောက်ဦး. |
| RKE-15 | prefix | alphanumeric | Gwa | Estado de Rakáin | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဂွ. |
| RKE-16 | prefix | alphanumeric | Toungup | Estado de Rakáin | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: တောင်ကုတ်. |
| RKE-17 | prefix | alphanumeric | Thandwe | Estado de Rakáin | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: သံတွဲ. |
| YGN-1 | prefix | alphanumeric | Taikkyi | Región de Yangon | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: တိုက်ကြီး. |
| YGN-2 | prefix | alphanumeric | Htantabin | Región de Yangon | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ထန်းတပင်. |
| YGN-3 | prefix | alphanumeric | Mingaladon | Región de Yangon | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မင်္ဂလာဒုံ. |
| YGN-4 | prefix | alphanumeric | Hmawbi | Región de Yangon | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မှော်ဘီ. |
| YGN-5 | prefix | alphanumeric | Shwepyithar | Región de Yangon | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ရွှေပြည်သာ. |
| YGN-6 | prefix | alphanumeric | Hlaingthaya | Región de Yangon | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: လှိုင်သာယာ. Wikipedia menciona la división del 27 de enero de 2020; City Population recoge East Hlaingtharya y West Hlaingtharya. Las listas de townships de 2021 y 2023 y el sitio web del gobierno de Yangon siguen recogiendo el nombre sin dividir. No hay constancia de códigos de placa propios para East y West. |
| YGN-7 | prefix | alphanumeric | Hlegu | Región de Yangon | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: လှည်းကူး. |
| YGN-8 | prefix | alphanumeric | Insein | Región de Yangon | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: အင်းစိန်. |
| YGN-9 | prefix | alphanumeric | Tamwe | Región de Yangon | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: တာမွေ. |
| YGN-10 | prefix | alphanumeric | Okkalapa Sur | Región de Yangon | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: တောင်ဥက္ကလာပ. |
| YGN-11 | prefix | alphanumeric | Dagon Seikkan Myothit | Región de Yangon | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဒဂုံမြို့သစ်(ဆိပ်ကမ်း). |
| YGN-12 | prefix | alphanumeric | Dagon Myothit Sur | Región de Yangon | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဒဂုံမြို့သစ်(တောင်ပိုင်း). |
| YGN-13 | prefix | alphanumeric | Dagon Myothit Norte | Región de Yangon | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဒဂုံမြို့သစ်(မြောက်ပိုင်း). |
| YGN-14 | prefix | alphanumeric | Dagon Myothit Este | Región de Yangon | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဒဂုံမြို့သစ်(အရှေ့ပိုင်း). |
| YGN-15 | prefix | alphanumeric | Dawbon | Región de Yangon | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဒေါပုံ. |
| YGN-16 | prefix | alphanumeric | Pazundaung | Región de Yangon | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ပုဇွန်တောင်. |
| YGN-17 | prefix | alphanumeric | Botahtaung | Región de Yangon | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဗိုလ်တထောင်. |
| YGN-18 | prefix | alphanumeric | Mingala Taungnyunt | Región de Yangon | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မင်္ဂလာတောင်ညွှန့်. Forma en la lista: မင်္ဂလာတောင်ညွှန့်. |
| YGN-19 | prefix | alphanumeric | Okkalapa Norte | Región de Yangon | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မြောက်ဥက္ကလာပ. |
| YGN-20 | prefix | alphanumeric | Yankin | Región de Yangon | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ရန်ကင်း. |
| YGN-21 | prefix | alphanumeric | Thaketa | Región de Yangon | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: သာကေတ. |
| YGN-22 | prefix | alphanumeric | Thingangyun | Región de Yangon | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: သင်္ဃန်းကျွန်း. |
| YGN-23 | prefix | alphanumeric | Cocokyun | Región de Yangon | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကိုကိုးကျွန်း. |
| YGN-24 | prefix | alphanumeric | Kawhmu | Región de Yangon | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကော့မှူး. |
| YGN-25 | prefix | alphanumeric | Kyauktan | Región de Yangon | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကျောက်တန်း. |
| YGN-26 | prefix | alphanumeric | Kungyangon | Región de Yangon | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကွမ်းခြံကုန်း. |
| YGN-27 | prefix | alphanumeric | Kayan | Región de Yangon | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ခရမ်း. |
| YGN-28 | prefix | alphanumeric | Seikgyi Kanaungto | Región de Yangon | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဆိပ်ကြီး/ ခနောင်တို. |
| YGN-29 | prefix | alphanumeric | Twantay | Región de Yangon | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: တွံတေး. |
| YGN-30 | prefix | alphanumeric | Dala | Región de Yangon | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဒလ. |
| YGN-31 | prefix | alphanumeric | Thanlyin | Región de Yangon | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: သန်လျင်. |
| YGN-32 | prefix | alphanumeric | Thongwa | Región de Yangon | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: သုံးခွ. |
| YGN-33 | prefix | alphanumeric | Kamayut | Región de Yangon | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကမာရွတ်. |
| YGN-34 | prefix | alphanumeric | Kyauktada | Región de Yangon | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကျောက်တံတား. |
| YGN-35 | prefix | alphanumeric | Kyimyindaing | Región de Yangon | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကြည့်မြင်တိုင်. |
| YGN-36 | prefix | alphanumeric | Sanchaung | Región de Yangon | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: စမ်းချောင်း. |
| YGN-37 | prefix | alphanumeric | Seikkan | Región de Yangon | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဆိပ်ကမ်း. Wikipedia menciona su disolución en febrero de 2020 y su reparto entre Botataung y Lanmadaw. Las listas de townships de 2021 y 2023 y el sitio web del gobierno de Yangon siguen recogiendo ဆိပ်ကမ်း. No está documentado específicamente si YGN-37 se sigue asignando. |
| YGN-38 | prefix | alphanumeric | Dagon | Región de Yangon | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဒဂုံ. |
| YGN-39 | prefix | alphanumeric | Pabedan | Región de Yangon | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ပန်းဘဲတန်း. |
| YGN-40 | prefix | alphanumeric | Bahan | Región de Yangon | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဗဟန်း. |
| YGN-41 | prefix | alphanumeric | Mayangon | Región de Yangon | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မရမ်းကုန်း. |
| YGN-42 | prefix | alphanumeric | Latha | Región de Yangon | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: လသာ. |
| YGN-43 | prefix | alphanumeric | Lanmadaw | Región de Yangon | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: လမ်းမတော်. |
| YGN-44 | prefix | alphanumeric | Hlaing | Región de Yangon | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: လှိုင်. |
| YGN-45 | prefix | alphanumeric | Ahlon | Región de Yangon | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: အလုံ. |
| SHN-1 | prefix | alphanumeric | Kyaukme | Estado Shan | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကျောက်မဲ. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-2 | prefix | alphanumeric | Namtu | Estado Shan | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: နမ္မတူ. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-3 | prefix | alphanumeric | Namhsan | Estado Shan | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: နမ့်ဆန်. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-4 | prefix | alphanumeric | SHN-4 | Estado Shan | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ခင်ချို. City Population recoge en el distrito de Kyaukme el township de Nawnghkio con el nombre နောင်ချို. No hay ninguna fuente que equipare ခင်ချို con Nawnghkio. Por eso region_name repite el código. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-5 | prefix | alphanumeric | Mantong | Estado Shan | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မန်တုံ. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-6 | prefix | alphanumeric | Hsipaw | Estado Shan | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: သီပေါ. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-7 | prefix | alphanumeric | Kengtung | Estado Shan | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကျိုင်းတုံ. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-8 | prefix | alphanumeric | Mongkhet | Estado Shan | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မိုင်းခတ်. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-9 | prefix | alphanumeric | Mongyang | Estado Shan | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မိုင်းယန်း. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-10 | prefix | alphanumeric | Mongla | Estado Shan | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မိုင်းလား. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-11 | prefix | alphanumeric | Mongping | Estado Shan | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မိုင်းပျဉ်း. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-12 | prefix | alphanumeric | Tachileik | Estado Shan | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: တာချီလိတ်. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-13 | prefix | alphanumeric | Monghpyak | Estado Shan | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မိုင်းဖြတ်. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-14 | prefix | alphanumeric | Mongyawng | Estado Shan | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မိုင်းယောင်း. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-15 | prefix | alphanumeric | Kalaw | Estado Shan | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကလော. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-16 | prefix | alphanumeric | Hsihseng | Estado Shan | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဆီဆိုင်. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-17 | prefix | alphanumeric | Nyaungshwe | Estado Shan | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ညောင်ရွှေ. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-18 | prefix | alphanumeric | Taunggyi | Estado Shan | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: တောင်ကြီး. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-19 | prefix | alphanumeric | Pindaya | Estado Shan | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ပင်းတယ. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-20 | prefix | alphanumeric | Pinlaung | Estado Shan | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ပင်လောင်း. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-21 | prefix | alphanumeric | Pekon | Estado Shan | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဖယ်ခုံ. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-22 | prefix | alphanumeric | Ywangan | Estado Shan | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ရွာငံ. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-23 | prefix | alphanumeric | Lawksawk | Estado Shan | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ရပ်စောက်. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-24 | prefix | alphanumeric | Hopong | Estado Shan | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဟိုပုံး. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-25 | prefix | alphanumeric | Kutkai | Estado Shan | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကွတ်ခိုင်. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-26 | prefix | alphanumeric | Namhkan | Estado Shan | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: နမ့်ခမ်း. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-27 | prefix | alphanumeric | Muse | Estado Shan | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မူဆယ်. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-28 | prefix | alphanumeric | Mabein | Estado Shan | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မဘိမ်း. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-29 | prefix | alphanumeric | Mongmit | Estado Shan | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မိုးမိတ်. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-30 | prefix | alphanumeric | Namphan | Estado Shan | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: နားဖန်း. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-31 | prefix | alphanumeric | Pangsang | Estado Shan | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ပန်ဆန်း(ပန်ခမ်း). Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-32 | prefix | alphanumeric | Matman | Estado Shan | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မက်မန်း. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-33 | prefix | alphanumeric | Monghsat | Estado Shan | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မိုင်းဆတ်. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-34 | prefix | alphanumeric | Mongton | Estado Shan | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မိုင်းတုံ. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-35 | prefix | alphanumeric | Kunlong | Estado Shan | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကွမ်လုံ. Forma en la lista: ကွမ်လုံ; nombre administrativo: ကွမ်းလုံ. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-36 | prefix | alphanumeric | Tangyan | Estado Shan | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: တန့်ယန်း. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-37 | prefix | alphanumeric | Mongyai | Estado Shan | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မိုင်းရယ်. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-38 | prefix | alphanumeric | Lashio | Estado Shan | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: လားရှိုး. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-39 | prefix | alphanumeric | Hsenwi | Estado Shan | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: သိန္နီ. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-40 | prefix | alphanumeric | Mongnai | Estado Shan | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မိုးနဲ့. Forma en la lista: မိုးနဲ့; nombre administrativo: မိုးနဲ. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-41 | prefix | alphanumeric | Mongpan | Estado Shan | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မိုင်းပန်. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-42 | prefix | alphanumeric | Mawkmai | Estado Shan | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မောက်မယ်. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-43 | prefix | alphanumeric | Langkho | Estado Shan | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: လင်းခေး. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-44 | prefix | alphanumeric | Konkyan | Estado Shan | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကုန်းကြမ်း. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-45 | prefix | alphanumeric | Laukkaing | Estado Shan | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: လောက်ကိုင်. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-46 | prefix | alphanumeric | Kyethi | Estado Shan | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကျေးသီး. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-47 | prefix | alphanumeric | Kunhing | Estado Shan | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကွန်ဟိန်း. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-48 | prefix | alphanumeric | Nansang | Estado Shan | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: နမ့်စန်. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-49 | prefix | alphanumeric | Mongkung | Estado Shan | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မိုင်းကိုင်. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-50 | prefix | alphanumeric | Monghsu | Estado Shan | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မိုင်းရှူး. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-51 | prefix | alphanumeric | Laihka | Estado Shan | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: လဲချား. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-52 | prefix | alphanumeric | Loilem | Estado Shan | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: လွိုင်လင်. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-53 | prefix | alphanumeric | Pangwaun | Estado Shan | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ပန်ဝိုင်. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-54 | prefix | alphanumeric | Mongmao | Estado Shan | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မိုင်းမော. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-55 | prefix | alphanumeric | Hopang | Estado Shan | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဟိုပန်. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| AYY-1 | prefix | alphanumeric | Kangyidaunt | Región de Ayeyarwady | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကန်ကြီးထောင့်. |
| AYY-2 | prefix | alphanumeric | Kyaunggon | Región de Ayeyarwady | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကျောင်းကုန်း. |
| AYY-3 | prefix | alphanumeric | Kyonpyaw | Región de Ayeyarwady | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကျုံပျော်. |
| AYY-4 | prefix | alphanumeric | Ngapudaw | Región de Ayeyarwady | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ငပုတော. |
| AYY-5 | prefix | alphanumeric | Pathein | Región de Ayeyarwady | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ပုသိမ်. |
| AYY-6 | prefix | alphanumeric | Yegyi | Región de Ayeyarwady | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ရေကြည်. |
| AYY-7 | prefix | alphanumeric | Thabaung | Región de Ayeyarwady | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: သာပေါင်း. |
| AYY-8 | prefix | alphanumeric | Kyaiklat | Región de Ayeyarwady | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကျိုက်လတ်. |
| AYY-9 | prefix | alphanumeric | Dedaye | Región de Ayeyarwady | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဒေးဒရဲ. |
| AYY-10 | prefix | alphanumeric | Pyapon | Región de Ayeyarwady | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဖျာပုံ. |
| AYY-11 | prefix | alphanumeric | Bogale | Región de Ayeyarwady | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဘိုကလေး. |
| AYY-12 | prefix | alphanumeric | Nyaungdon | Región de Ayeyarwady | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ညောင်တုန်း. |
| AYY-13 | prefix | alphanumeric | Danubyu | Región de Ayeyarwady | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဓနုဖြူ. |
| AYY-14 | prefix | alphanumeric | Pantanaw | Región de Ayeyarwady | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ပန်းတနော်. |
| AYY-15 | prefix | alphanumeric | Maubin | Región de Ayeyarwady | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မအူပင်. |
| AYY-16 | prefix | alphanumeric | Myaungmya | Región de Ayeyarwady | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မြောင်းမြ. |
| AYY-17 | prefix | alphanumeric | Wakema | Región de Ayeyarwady | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဝါးခယ်မ. |
| AYY-18 | prefix | alphanumeric | Einme | Región de Ayeyarwady | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: အိမ်မဲ. |
| AYY-19 | prefix | alphanumeric | Mawlamyinegyun | Región de Ayeyarwady | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မော်လမြိုင်ကျွန်း. |
| AYY-20 | prefix | alphanumeric | Labutta | Región de Ayeyarwady | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: လပ္ပတ္တာ. Forma en la lista: လပ္ပတ္တာ; la segunda lista escribe လပ်ပတ်တာ; nombre administrativo: လပွတ္တာ. |
| AYY-21 | prefix | alphanumeric | Kyangin | Región de Ayeyarwady | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကြံခင်း. |
| AYY-22 | prefix | alphanumeric | Zalun | Región de Ayeyarwady | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဇလွန်. |
| AYY-23 | prefix | alphanumeric | Myanaung | Región de Ayeyarwady | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မြန်အောင်. Ambas listas indican el número de orden 23, pero imprimen el código como AYY32; los códigos contiguos son AYY-22 y AYY-24. La forma adoptada es AYY-23. |
| AYY-24 | prefix | alphanumeric | Lemyethna | Región de Ayeyarwady | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: လေးမျက်နှာ. |
| AYY-25 | prefix | alphanumeric | Hinthada | Región de Ayeyarwady | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဟင်္သာတ. |
| AYY-26 | prefix | alphanumeric | Ingapu | Región de Ayeyarwady | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: အင်္ဂပူ. |
| NPW-1 | prefix | alphanumeric | Zabuthiri | Territorio de la Unión de Naipyidó | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဇမ္ဗူသီရိ. |
| NPW-2 | prefix | alphanumeric | Detkhinathiri | Territorio de la Unión de Naipyidó | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဒက္ခိဏသီရိ. |
| NPW-3 | prefix | alphanumeric | Pyinmana | Territorio de la Unión de Naipyidó | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ပျဉ်းမနား. |
| NPW-4 | prefix | alphanumeric | Lewe | Territorio de la Unión de Naipyidó | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: လယ်ဝေး. |
| NPW-5 | prefix | alphanumeric | Zeyarthiri | Territorio de la Unión de Naipyidó | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဇေယျာသီရိ. |
| NPW-6 | prefix | alphanumeric | Tatkon | Territorio de la Unión de Naipyidó | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: တပ်ကုန်း. |
| NPW-7 | prefix | alphanumeric | Pobbathiri | Territorio de la Unión de Naipyidó | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ပုဗ္ဗသီရိ. |
| NPW-8 | prefix | alphanumeric | Ottarathiri | Territorio de la Unión de Naipyidó | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဥတ္တရသီရိ. |
