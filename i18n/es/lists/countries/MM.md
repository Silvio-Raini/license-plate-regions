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
- Diplomáticos (CD), UN, IO, series religiosas RLG y coches fúnebres HSE.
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
| KCN-1 | prefix | alphanumeric | Kawnglanghpu | Kachin State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ခေါင်လန်ဖူး. |
| KCN-2 | prefix | alphanumeric | Sumprabum | Kachin State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဆွမ်ပရာဘွမ်. |
| KCN-3 | prefix | alphanumeric | Nogmung | Kachin State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: နောင်မွန်း. |
| KCN-4 | prefix | alphanumeric | Putao | Kachin State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ပူတာအို. |
| KCN-5 | prefix | alphanumeric | Machanbaw | Kachin State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မချမ်းဘော. |
| KCN-6 | prefix | alphanumeric | Bhamo | Kachin State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဗန်းမော်. |
| KCN-7 | prefix | alphanumeric | Mansi | Kachin State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မံစီ. |
| KCN-8 | prefix | alphanumeric | Momauk | Kachin State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မိုးမောက်. |
| KCN-9 | prefix | alphanumeric | Shwegu | Kachin State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ရွှေကူ. |
| KCN-10 | prefix | alphanumeric | Hpakant | Kachin State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဖားကန့်. |
| KCN-11 | prefix | alphanumeric | Mogaung | Kachin State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မိုးကောင်း. |
| KCN-12 | prefix | alphanumeric | Mohnyin | Kachin State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မိုးညှင်း. |
| KCN-13 | prefix | alphanumeric | Chipwi | Kachin State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ချီဖွေ. |
| KCN-14 | prefix | alphanumeric | Hsawlaw | Kachin State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဆော့လော်. |
| KCN-15 | prefix | alphanumeric | Tanai | Kachin State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: တနိုင်း. |
| KCN-16 | prefix | alphanumeric | Myitkyina | Kachin State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မြစ်ကြီးနား. |
| KCN-17 | prefix | alphanumeric | Waingmaw | Kachin State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဝိုင်းမော်. |
| KCN-18 | prefix | alphanumeric | Injangyang | Kachin State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: အင်ဂျန်းယန်. |
| KYH-1 | prefix | alphanumeric | Hpasawng | Kayah State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဖားဆောင်း. |
| KYH-2 | prefix | alphanumeric | Bawlakhe | Kayah State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဘောလခဲ့. Forma en la lista: ဘောလခဲ့; nombre administrativo: ဘောလခဲ. |
| KYH-3 | prefix | alphanumeric | Mese | Kayah State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မယ်စဲ. |
| KYH-4 | prefix | alphanumeric | Demoso | Kayah State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဒီးမော့ဆို. |
| KYH-5 | prefix | alphanumeric | Hpruso | Kayah State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဖရူဆို. |
| KYH-6 | prefix | alphanumeric | Shadaw | Kayah State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ရှားတော. |
| KYH-7 | prefix | alphanumeric | Loikaw | Kayah State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: လွိုင်ကော်. |
| KYN-1 | prefix | alphanumeric | Kawkareik | Kayin State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကော့ကရိတ်. |
| KYN-2 | prefix | alphanumeric | Kyainseikgyi | Kayin State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကြာအင်းဆိပ်ကြီး. |
| KYN-3 | prefix | alphanumeric | Hpapun | Kayin State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဖာပွန်. |
| KYN-4 | prefix | alphanumeric | Hpa-An | Kayin State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဘားအံ. |
| KYN-5 | prefix | alphanumeric | Hlaingbwe | Kayin State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: လှိုင်းဘွဲ့. |
| KYN-6 | prefix | alphanumeric | Thandaunggyi | Kayin State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: သံတောင်ကြီး. |
| KYN-7 | prefix | alphanumeric | Myawaddy | Kayin State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မြဝတီ. |
| CHN-1 | prefix | alphanumeric | Tedim | Chin State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: တီးတိန်. |
| CHN-2 | prefix | alphanumeric | Tonzang | Chin State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: တွန်းဇန်. |
| CHN-3 | prefix | alphanumeric | Falam | Chin State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဖလမ်း. |
| CHN-4 | prefix | alphanumeric | Kanpetlet | Chin State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကန်ပက်လက်. |
| CHN-5 | prefix | alphanumeric | Paletwa | Chin State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ပလက်ဝ. |
| CHN-6 | prefix | alphanumeric | Matupi | Chin State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မတူပီ. |
| CHN-7 | prefix | alphanumeric | Mindat | Chin State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မင်းတပ်. |
| CHN-8 | prefix | alphanumeric | Thantlang | Chin State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ထန်တလန်. |
| CHN-9 | prefix | alphanumeric | Hakha | Chin State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဟားခါး. |
| SGG-1 | prefix | alphanumeric | Kale | Sagaing Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကလေး. |
| SGG-2 | prefix | alphanumeric | Kalewa | Sagaing Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကလေးဝ. |
| SGG-3 | prefix | alphanumeric | Mingin | Sagaing Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မင်းကင်း. |
| SGG-4 | prefix | alphanumeric | Katha | Sagaing Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကသာ. |
| SGG-5 | prefix | alphanumeric | Kawlin | Sagaing Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကောလင်း. |
| SGG-6 | prefix | alphanumeric | Tigyaing | Sagaing Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ထီးချိုင့်. |
| SGG-7 | prefix | alphanumeric | Pinlebu | Sagaing Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ပင်လည်ဘူး. |
| SGG-8 | prefix | alphanumeric | Banmauk | Sagaing Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဗန်းမောက်. |
| SGG-9 | prefix | alphanumeric | Wuntho | Sagaing Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဝန်းသို. |
| SGG-10 | prefix | alphanumeric | Indaw | Sagaing Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: အင်းတော်. |
| SGG-11 | prefix | alphanumeric | Kanbalu | Sagaing Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကန့်ဘလူ. |
| SGG-12 | prefix | alphanumeric | Kyunhla | Sagaing Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကျွန်းလှ. |
| SGG-13 | prefix | alphanumeric | Taze | Sagaing Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: တန့်ဆည်. |
| SGG-14 | prefix | alphanumeric | Ye-U | Sagaing Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ရေဦး. |
| SGG-15 | prefix | alphanumeric | Hkamti | Sagaing Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ခန္တီး. |
| SGG-16 | prefix | alphanumeric | Nanyun | Sagaing Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: နန်းယွန်း. |
| SGG-17 | prefix | alphanumeric | Lahe | Sagaing Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: လဟယ်. |
| SGG-18 | prefix | alphanumeric | Leshi | Sagaing Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: လေရှီး. |
| SGG-19 | prefix | alphanumeric | Homalin | Sagaing Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဟုမ္မလင်း. |
| SGG-20 | prefix | alphanumeric | Sagaing | Sagaing Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: စစ်ကိုင်း. |
| SGG-21 | prefix | alphanumeric | Myinmu | Sagaing Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မြင်းမူ. |
| SGG-22 | prefix | alphanumeric | Myaung | Sagaing Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မြောင်. |
| SGG-23 | prefix | alphanumeric | Tamu | Sagaing Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: တမူး. |
| SGG-24 | prefix | alphanumeric | Paungbyin | Sagaing Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဖောင်းပြင်. |
| SGG-25 | prefix | alphanumeric | Mawlaik | Sagaing Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မော်လိုက်. |
| SGG-26 | prefix | alphanumeric | Chaung-U | Sagaing Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ချောင်းဦး. |
| SGG-27 | prefix | alphanumeric | Budalin | Sagaing Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဘုတလင်. |
| SGG-28 | prefix | alphanumeric | Monywa | Sagaing Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မုံရွာ. |
| SGG-29 | prefix | alphanumeric | Ayadaw | Sagaing Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: အရာတော်. |
| SGG-30 | prefix | alphanumeric | Kani | Sagaing Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကနီ. |
| SGG-31 | prefix | alphanumeric | Salingyi | Sagaing Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဆားလင်းကြီး. |
| SGG-32 | prefix | alphanumeric | Pale | Sagaing Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ပုလဲ. |
| SGG-33 | prefix | alphanumeric | Yinmabin | Sagaing Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ယင်းမာပင်. |
| SGG-34 | prefix | alphanumeric | Khin-U | Sagaing Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ခင်ဦး. |
| SGG-35 | prefix | alphanumeric | Tabayin | Sagaing Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဒီပဲယင်း. |
| SGG-36 | prefix | alphanumeric | Shwebo | Sagaing Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ရွှေဘို. |
| SGG-37 | prefix | alphanumeric | Wetlet | Sagaing Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဝက်လက်. |
| TNI-1 | prefix | alphanumeric | Kawthaung | Tanintharyi Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကော့သောင်း. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| TNI-2 | prefix | alphanumeric | Bokpyin | Tanintharyi Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဘုတ်ပြင်း. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| TNI-3 | prefix | alphanumeric | Dawei | Tanintharyi Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ထားဝယ်. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| TNI-4 | prefix | alphanumeric | Yebyu | Tanintharyi Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ရေဖြူ. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| TNI-5 | prefix | alphanumeric | Launglon | Tanintharyi Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: လောင်းလုံး. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| TNI-6 | prefix | alphanumeric | Thayetchaung | Tanintharyi Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: သရက်ချောင်း. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| TNI-7 | prefix | alphanumeric | Kyunsu | Tanintharyi Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကျွန်းစု. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| TNI-8 | prefix | alphanumeric | Tanintharyi | Tanintharyi Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: တနင်္သာရီ. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| TNI-9 | prefix | alphanumeric | Palaw | Tanintharyi Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ပုလော. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| TNI-10 | prefix | alphanumeric | Myeik | Tanintharyi Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မြိတ်. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| BGO-1 | prefix | alphanumeric | Kyaukkyi | Bago Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကျောက်ကြီး. |
| BGO-2 | prefix | alphanumeric | Taungoo | Bago Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: တောင်ငူ. |
| BGO-3 | prefix | alphanumeric | Htantabin | Bago Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ထန်းတပင်. |
| BGO-4 | prefix | alphanumeric | Pyu | Bago Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဖြူး. |
| BGO-5 | prefix | alphanumeric | Yedashe | Bago Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ရေတာရှည်. |
| BGO-6 | prefix | alphanumeric | Oktwin | Bago Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: အုတ်တွင်း. |
| BGO-7 | prefix | alphanumeric | Kawa | Bago Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကဝ. |
| BGO-8 | prefix | alphanumeric | Kyauktaga | Bago Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကျောက်တံခါး. |
| BGO-9 | prefix | alphanumeric | Nyaunglebin | Bago Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ညောင်လေးပင်. |
| BGO-10 | prefix | alphanumeric | Daik-U | Bago Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဒိုက်ဦး. |
| BGO-11 | prefix | alphanumeric | Bago | Bago Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ပဲခူး. |
| BGO-12 | prefix | alphanumeric | Shwegyin | Bago Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ရွှေကျင်. |
| BGO-13 | prefix | alphanumeric | Waw | Bago Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဝေါ. |
| BGO-14 | prefix | alphanumeric | Thanatpin | Bago Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: သနပ်ပင်. |
| BGO-15 | prefix | alphanumeric | Paukkhaung | Bago Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ပေါက်ခေါင်း. |
| BGO-16 | prefix | alphanumeric | Paungde | Bago Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ပေါင်းတည်. |
| BGO-17 | prefix | alphanumeric | Padaung | Bago Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ပန်းတောင်း. |
| BGO-18 | prefix | alphanumeric | Pyay | Bago Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ပြည်. |
| BGO-19 | prefix | alphanumeric | Shwedaung | Bago Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ရွှေတောင်. |
| BGO-20 | prefix | alphanumeric | Thegon | Bago Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: သဲကုန်း. |
| BGO-21 | prefix | alphanumeric | Gyobingauk | Bago Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကြို့ပင်ကောက်. |
| BGO-22 | prefix | alphanumeric | Zigon | Bago Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဇီးကုန်း. |
| BGO-23 | prefix | alphanumeric | Nattalin | Bago Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: နတ်တလင်း. |
| BGO-24 | prefix | alphanumeric | Monyo | Bago Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မိုးညို. |
| BGO-25 | prefix | alphanumeric | Minhla | Bago Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မင်းလှ. |
| BGO-26 | prefix | alphanumeric | Letpadan | Bago Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: လက်ပံတန်း. |
| BGO-27 | prefix | alphanumeric | Thayarwady | Bago Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: သာယာဝတီ. |
| BGO-28 | prefix | alphanumeric | Okpho | Bago Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: အုတ်ဖို. |
| MGY-1 | prefix | alphanumeric | Gangaw | Magway Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဂန့်ဂေါ. |
| MGY-2 | prefix | alphanumeric | Saw | Magway Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဆော. |
| MGY-3 | prefix | alphanumeric | Tilin | Magway Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ထီးလင်း. |
| MGY-4 | prefix | alphanumeric | Seikphyu | Magway Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဆိပ်ဖြူ. |
| MGY-5 | prefix | alphanumeric | Pakokku | Magway Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ပခုက္ကူ. |
| MGY-6 | prefix | alphanumeric | Pauk | Magway Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ပေါက်. |
| MGY-7 | prefix | alphanumeric | Myaing | Magway Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မြိုင်. |
| MGY-8 | prefix | alphanumeric | Yesagyo | Magway Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ရေစကြို. |
| MGY-9 | prefix | alphanumeric | Chauk | Magway Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ချောက်. |
| MGY-10 | prefix | alphanumeric | Taungdwingyi | Magway Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: တောင်တွင်းကြီး. |
| MGY-11 | prefix | alphanumeric | Natmauk | Magway Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: နတ်မောက်. |
| MGY-12 | prefix | alphanumeric | Magway | Magway Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မကွေး. |
| MGY-13 | prefix | alphanumeric | Myothit | Magway Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မြို့သစ်. |
| MGY-14 | prefix | alphanumeric | Yenangyaung | Magway Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ရေနံချောင်း. |
| MGY-15 | prefix | alphanumeric | Ngape | Magway Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ငဖဲ. |
| MGY-16 | prefix | alphanumeric | Salin | Magway Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: စလင်း. Ambas listas indican el número de orden 16, pero imprimen el código como MGY-15; el registro siguiente es MGY-17. La forma adoptada es MGY-16. |
| MGY-17 | prefix | alphanumeric | Sidoktaya | Magway Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: စေတုတ္ထရာ. |
| MGY-18 | prefix | alphanumeric | Pwintbyu | Magway Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ပွင့်ဖြူ. |
| MGY-19 | prefix | alphanumeric | Minbu | Magway Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မင်းဘူး. |
| MGY-20 | prefix | alphanumeric | Kamma | Magway Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကံမ. |
| MGY-21 | prefix | alphanumeric | Sinbaungwe | Magway Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဆင်ပေါင်ဝဲ. |
| MGY-22 | prefix | alphanumeric | Mindon | Magway Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မင်းတုန်း. |
| MGY-23 | prefix | alphanumeric | Minhla | Magway Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မင်းလှ. |
| MGY-24 | prefix | alphanumeric | Thayet | Magway Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: သရက်. |
| MGY-25 | prefix | alphanumeric | Aunglan | Magway Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: အောင်လံ. |
| MDY-1 | prefix | alphanumeric | Kyaukse | Mandalay Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကျောက်ဆည်. |
| MDY-2 | prefix | alphanumeric | Sintgaing | Mandalay Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: စဉ့်ကိုင်. |
| MDY-3 | prefix | alphanumeric | Tada-U | Mandalay Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: တံတားဦး. |
| MDY-4 | prefix | alphanumeric | Myittha | Mandalay Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မြစ်သား. |
| MDY-5 | prefix | alphanumeric | Kyaukpadaung | Mandalay Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကျောက်ပန်းတောင်း. |
| MDY-6 | prefix | alphanumeric | Nyaung-U | Mandalay Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ညောင်ဦး. |
| MDY-7 | prefix | alphanumeric | Singu | Mandalay Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: စဉ့်ကူး. |
| MDY-8 | prefix | alphanumeric | Pyinoolwin | Mandalay Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ပြင်ဦးလွင်. |
| MDY-9 | prefix | alphanumeric | Mogok | Mandalay Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မိုးကုတ်. |
| MDY-10 | prefix | alphanumeric | Madaya | Mandalay Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မတ္တရာ. |
| MDY-11 | prefix | alphanumeric | Thabeikkyin | Mandalay Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: သပိတ်ကျင်း. |
| MDY-12 | prefix | alphanumeric | Chanmyathazi | Mandalay Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ချမ်းမြသာစည်. |
| MDY-13 | prefix | alphanumeric | Chanayethazan | Mandalay Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ချမ်းအေးသာဇံ. Forma en la lista: ချမ်းအေးသာဇံ; nombre administrativo también ချမ်းအေးသာစံ. |
| MDY-14 | prefix | alphanumeric | Pyigyidagun | Mandalay Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ပြည်ကြီးတံခွန်. |
| MDY-15 | prefix | alphanumeric | Mahaaungmyay | Mandalay Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မဟာအောင်မြေ. |
| MDY-16 | prefix | alphanumeric | Aungmyethazan | Mandalay Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: အောင်မြေသာဇံ. Forma en la lista: အောင်မြေသာဇံ; nombre administrativo también အောင်မြေသာစံ. |
| MDY-17 | prefix | alphanumeric | Patheingyi | Mandalay Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ပုသိမ်ကြီး. |
| MDY-18 | prefix | alphanumeric | Amarapura | Mandalay Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: အမရပူရ. |
| MDY-19 | prefix | alphanumeric | Mahlaing | Mandalay Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မလှိုင်. |
| MDY-20 | prefix | alphanumeric | Meiktila | Mandalay Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မိတ္ထီလာ. |
| MDY-21 | prefix | alphanumeric | Wundwin | Mandalay Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဝမ်းတွင်း. |
| MDY-22 | prefix | alphanumeric | Thazi | Mandalay Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: သာစည်. |
| MDY-23 | prefix | alphanumeric | Ngazun | Mandalay Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ငါန်းဇွန်. |
| MDY-24 | prefix | alphanumeric | Taungtha | Mandalay Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: တောင်သာ. |
| MDY-25 | prefix | alphanumeric | Natogyi | Mandalay Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: နွားထိုးကြီး. |
| MDY-26 | prefix | alphanumeric | Myingyan | Mandalay Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မြင်းခြံ. |
| MDY-27 | prefix | alphanumeric | Pyawbwe | Mandalay Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ပျော်ဘွယ်. |
| MDY-28 | prefix | alphanumeric | Yamethin | Mandalay Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ရမည်းသင်း. |
| MON-1 | prefix | alphanumeric | Kyaikmaraw | Mon State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကျိုက်မရော. |
| MON-2 | prefix | alphanumeric | Chaungzon | Mon State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ချောင်းဆုံ. |
| MON-3 | prefix | alphanumeric | Mudon | Mon State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မုဒုံ. |
| MON-4 | prefix | alphanumeric | Mawlamyine | Mon State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မော်လမြိုင်. |
| MON-5 | prefix | alphanumeric | Ye | Mon State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ရေး. |
| MON-6 | prefix | alphanumeric | Thanbyuzayat | Mon State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: သံဖြူဇရပ်. |
| MON-7 | prefix | alphanumeric | Kyaikto | Mon State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကျိုက်ထို. |
| MON-8 | prefix | alphanumeric | Paung | Mon State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ပေါင်. |
| MON-9 | prefix | alphanumeric | Bilin | Mon State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဘီးလင်း. |
| MON-10 | prefix | alphanumeric | Thaton | Mon State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: သထုံ. |
| RKE-1 | prefix | alphanumeric | Kyaukpyu | Rakhine State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကျောက်ဖြူ. |
| RKE-2 | prefix | alphanumeric | Manaung | Rakhine State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မာန်အောင်. |
| RKE-3 | prefix | alphanumeric | Ramree | Rakhine State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ရမ်းဗြဲ. |
| RKE-4 | prefix | alphanumeric | Ann | Rakhine State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: အမ်း. |
| RKE-5 | prefix | alphanumeric | Sittwe | Rakhine State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: စစ်တွေ. |
| RKE-6 | prefix | alphanumeric | Pauktaw | Rakhine State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ပေါက်တော. |
| RKE-7 | prefix | alphanumeric | Ponnagyun | Rakhine State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ပုဏ္ဏားကျွန်း. |
| RKE-8 | prefix | alphanumeric | Rathedaung | Rakhine State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ရသေ့တောင်. |
| RKE-9 | prefix | alphanumeric | Buthidaung | Rakhine State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဘူးသီးတောင်. |
| RKE-10 | prefix | alphanumeric | Maungdaw | Rakhine State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မောင်တော. |
| RKE-11 | prefix | alphanumeric | Kyauktaw | Rakhine State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကျောက်တော်. |
| RKE-12 | prefix | alphanumeric | Minbya | Rakhine State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မင်းပြား. |
| RKE-13 | prefix | alphanumeric | Myebon | Rakhine State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မြေပုံ. |
| RKE-14 | prefix | alphanumeric | Mrauk-U | Rakhine State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မြောက်ဦး. |
| RKE-15 | prefix | alphanumeric | Gwa | Rakhine State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဂွ. |
| RKE-16 | prefix | alphanumeric | Toungup | Rakhine State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: တောင်ကုတ်. |
| RKE-17 | prefix | alphanumeric | Thandwe | Rakhine State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: သံတွဲ. |
| YGN-1 | prefix | alphanumeric | Taikkyi | Yangon Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: တိုက်ကြီး. |
| YGN-2 | prefix | alphanumeric | Htantabin | Yangon Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ထန်းတပင်. |
| YGN-3 | prefix | alphanumeric | Mingaladon | Yangon Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မင်္ဂလာဒုံ. |
| YGN-4 | prefix | alphanumeric | Hmawbi | Yangon Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မှော်ဘီ. |
| YGN-5 | prefix | alphanumeric | Shwepyithar | Yangon Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ရွှေပြည်သာ. |
| YGN-6 | prefix | alphanumeric | Hlaingthaya | Yangon Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: လှိုင်သာယာ. Wikipedia menciona la división del 27 de enero de 2020; City Population recoge East Hlaingtharya y West Hlaingtharya. Las listas de townships de 2021 y 2023 y el sitio web del gobierno de Yangon siguen recogiendo el nombre sin dividir. No hay constancia de códigos de placa propios para East y West. |
| YGN-7 | prefix | alphanumeric | Hlegu | Yangon Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: လှည်းကူး. |
| YGN-8 | prefix | alphanumeric | Insein | Yangon Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: အင်းစိန်. |
| YGN-9 | prefix | alphanumeric | Tamwe | Yangon Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: တာမွေ. |
| YGN-10 | prefix | alphanumeric | South Okkalapa | Yangon Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: တောင်ဥက္ကလာပ. |
| YGN-11 | prefix | alphanumeric | Dagon Seikkan Myothit | Yangon Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဒဂုံမြို့သစ်(ဆိပ်ကမ်း). |
| YGN-12 | prefix | alphanumeric | South Dagon Myothit | Yangon Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဒဂုံမြို့သစ်(တောင်ပိုင်း). |
| YGN-13 | prefix | alphanumeric | North Dagon Myothit | Yangon Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဒဂုံမြို့သစ်(မြောက်ပိုင်း). |
| YGN-14 | prefix | alphanumeric | East Dagon Myothit | Yangon Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဒဂုံမြို့သစ်(အရှေ့ပိုင်း). |
| YGN-15 | prefix | alphanumeric | Dawbon | Yangon Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဒေါပုံ. |
| YGN-16 | prefix | alphanumeric | Pazundaung | Yangon Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ပုဇွန်တောင်. |
| YGN-17 | prefix | alphanumeric | Botahtaung | Yangon Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဗိုလ်တထောင်. |
| YGN-18 | prefix | alphanumeric | Mingala Taungnyunt | Yangon Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မင်္ဂလာတောင်ညွှန့်. Forma en la lista: မင်္ဂလာတောင်ညွှန့်. |
| YGN-19 | prefix | alphanumeric | North Okkalapa | Yangon Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မြောက်ဥက္ကလာပ. |
| YGN-20 | prefix | alphanumeric | Yankin | Yangon Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ရန်ကင်း. |
| YGN-21 | prefix | alphanumeric | Thaketa | Yangon Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: သာကေတ. |
| YGN-22 | prefix | alphanumeric | Thingangyun | Yangon Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: သင်္ဃန်းကျွန်း. |
| YGN-23 | prefix | alphanumeric | Cocokyun | Yangon Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကိုကိုးကျွန်း. |
| YGN-24 | prefix | alphanumeric | Kawhmu | Yangon Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကော့မှူး. |
| YGN-25 | prefix | alphanumeric | Kyauktan | Yangon Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကျောက်တန်း. |
| YGN-26 | prefix | alphanumeric | Kungyangon | Yangon Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကွမ်းခြံကုန်း. |
| YGN-27 | prefix | alphanumeric | Kayan | Yangon Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ခရမ်း. |
| YGN-28 | prefix | alphanumeric | Seikgyi Kanaungto | Yangon Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဆိပ်ကြီး/ ခနောင်တို. |
| YGN-29 | prefix | alphanumeric | Twantay | Yangon Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: တွံတေး. |
| YGN-30 | prefix | alphanumeric | Dala | Yangon Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဒလ. |
| YGN-31 | prefix | alphanumeric | Thanlyin | Yangon Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: သန်လျင်. |
| YGN-32 | prefix | alphanumeric | Thongwa | Yangon Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: သုံးခွ. |
| YGN-33 | prefix | alphanumeric | Kamayut | Yangon Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကမာရွတ်. |
| YGN-34 | prefix | alphanumeric | Kyauktada | Yangon Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကျောက်တံတား. |
| YGN-35 | prefix | alphanumeric | Kyimyindaing | Yangon Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကြည့်မြင်တိုင်. |
| YGN-36 | prefix | alphanumeric | Sanchaung | Yangon Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: စမ်းချောင်း. |
| YGN-37 | prefix | alphanumeric | Seikkan | Yangon Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဆိပ်ကမ်း. Wikipedia menciona su disolución en febrero de 2020 y su reparto entre Botataung y Lanmadaw. Las listas de townships de 2021 y 2023 y el sitio web del gobierno de Yangon siguen recogiendo ဆိပ်ကမ်း. No está documentado específicamente si YGN-37 se sigue asignando. |
| YGN-38 | prefix | alphanumeric | Dagon | Yangon Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဒဂုံ. |
| YGN-39 | prefix | alphanumeric | Pabedan | Yangon Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ပန်းဘဲတန်း. |
| YGN-40 | prefix | alphanumeric | Bahan | Yangon Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဗဟန်း. |
| YGN-41 | prefix | alphanumeric | Mayangon | Yangon Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မရမ်းကုန်း. |
| YGN-42 | prefix | alphanumeric | Latha | Yangon Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: လသာ. |
| YGN-43 | prefix | alphanumeric | Lanmadaw | Yangon Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: လမ်းမတော်. |
| YGN-44 | prefix | alphanumeric | Hlaing | Yangon Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: လှိုင်. |
| YGN-45 | prefix | alphanumeric | Ahlon | Yangon Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: အလုံ. |
| SHN-1 | prefix | alphanumeric | Kyaukme | Shan State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကျောက်မဲ. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-2 | prefix | alphanumeric | Namtu | Shan State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: နမ္မတူ. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-3 | prefix | alphanumeric | Namhsan | Shan State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: နမ့်ဆန်. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-4 | prefix | alphanumeric | SHN-4 | Shan State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ခင်ချို. City Population recoge en el distrito de Kyaukme el township de Nawnghkio con el nombre နောင်ချို. No hay ninguna fuente que equipare ခင်ချို con Nawnghkio. Por eso region_name repite el código. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-5 | prefix | alphanumeric | Mantong | Shan State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မန်တုံ. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-6 | prefix | alphanumeric | Hsipaw | Shan State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: သီပေါ. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-7 | prefix | alphanumeric | Kengtung | Shan State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကျိုင်းတုံ. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-8 | prefix | alphanumeric | Mongkhet | Shan State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မိုင်းခတ်. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-9 | prefix | alphanumeric | Mongyang | Shan State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မိုင်းယန်း. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-10 | prefix | alphanumeric | Mongla | Shan State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မိုင်းလား. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-11 | prefix | alphanumeric | Mongping | Shan State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မိုင်းပျဉ်း. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-12 | prefix | alphanumeric | Tachileik | Shan State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: တာချီလိတ်. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-13 | prefix | alphanumeric | Monghpyak | Shan State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မိုင်းဖြတ်. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-14 | prefix | alphanumeric | Mongyawng | Shan State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မိုင်းယောင်း. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-15 | prefix | alphanumeric | Kalaw | Shan State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကလော. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-16 | prefix | alphanumeric | Hsihseng | Shan State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဆီဆိုင်. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-17 | prefix | alphanumeric | Nyaungshwe | Shan State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ညောင်ရွှေ. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-18 | prefix | alphanumeric | Taunggyi | Shan State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: တောင်ကြီး. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-19 | prefix | alphanumeric | Pindaya | Shan State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ပင်းတယ. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-20 | prefix | alphanumeric | Pinlaung | Shan State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ပင်လောင်း. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-21 | prefix | alphanumeric | Pekon | Shan State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဖယ်ခုံ. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-22 | prefix | alphanumeric | Ywangan | Shan State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ရွာငံ. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-23 | prefix | alphanumeric | Lawksawk | Shan State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ရပ်စောက်. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-24 | prefix | alphanumeric | Hopong | Shan State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဟိုပုံး. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-25 | prefix | alphanumeric | Kutkai | Shan State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကွတ်ခိုင်. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-26 | prefix | alphanumeric | Namhkan | Shan State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: နမ့်ခမ်း. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-27 | prefix | alphanumeric | Muse | Shan State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မူဆယ်. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-28 | prefix | alphanumeric | Mabein | Shan State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မဘိမ်း. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-29 | prefix | alphanumeric | Mongmit | Shan State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မိုးမိတ်. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-30 | prefix | alphanumeric | Namphan | Shan State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: နားဖန်း. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-31 | prefix | alphanumeric | Pangsang | Shan State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ပန်ဆန်း(ပန်ခမ်း). Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-32 | prefix | alphanumeric | Matman | Shan State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မက်မန်း. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-33 | prefix | alphanumeric | Monghsat | Shan State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မိုင်းဆတ်. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-34 | prefix | alphanumeric | Mongton | Shan State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မိုင်းတုံ. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-35 | prefix | alphanumeric | Kunlong | Shan State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကွမ်လုံ. Forma en la lista: ကွမ်လုံ; nombre administrativo: ကွမ်းလုံ. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-36 | prefix | alphanumeric | Tangyan | Shan State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: တန့်ယန်း. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-37 | prefix | alphanumeric | Mongyai | Shan State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မိုင်းရယ်. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-38 | prefix | alphanumeric | Lashio | Shan State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: လားရှိုး. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-39 | prefix | alphanumeric | Hsenwi | Shan State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: သိန္နီ. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-40 | prefix | alphanumeric | Mongnai | Shan State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မိုးနဲ့. Forma en la lista: မိုးနဲ့; nombre administrativo: မိုးနဲ. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-41 | prefix | alphanumeric | Mongpan | Shan State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မိုင်းပန်. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-42 | prefix | alphanumeric | Mawkmai | Shan State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မောက်မယ်. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-43 | prefix | alphanumeric | Langkho | Shan State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: လင်းခေး. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-44 | prefix | alphanumeric | Konkyan | Shan State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကုန်းကြမ်း. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-45 | prefix | alphanumeric | Laukkaing | Shan State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: လောက်ကိုင်. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-46 | prefix | alphanumeric | Kyethi | Shan State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကျေးသီး. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-47 | prefix | alphanumeric | Kunhing | Shan State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကွန်ဟိန်း. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-48 | prefix | alphanumeric | Nansang | Shan State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: နမ့်စန်. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-49 | prefix | alphanumeric | Mongkung | Shan State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မိုင်းကိုင်. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-50 | prefix | alphanumeric | Monghsu | Shan State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မိုင်းရှူး. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-51 | prefix | alphanumeric | Laihka | Shan State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: လဲချား. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-52 | prefix | alphanumeric | Loilem | Shan State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: လွိုင်လင်. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-53 | prefix | alphanumeric | Pangwaun | Shan State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ပန်ဝိုင်. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-54 | prefix | alphanumeric | Mongmao | Shan State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မိုင်းမော. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| SHN-55 | prefix | alphanumeric | Hopang | Shan State | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဟိုပန်. Para Shan y Tanintharyi solo se dispone de la lista del 1 de julio de 2021. |
| AYY-1 | prefix | alphanumeric | Kangyidaunt | Ayeyarwady Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကန်ကြီးထောင့်. |
| AYY-2 | prefix | alphanumeric | Kyaunggon | Ayeyarwady Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကျောင်းကုန်း. |
| AYY-3 | prefix | alphanumeric | Kyonpyaw | Ayeyarwady Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကျုံပျော်. |
| AYY-4 | prefix | alphanumeric | Ngapudaw | Ayeyarwady Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ငပုတော. |
| AYY-5 | prefix | alphanumeric | Pathein | Ayeyarwady Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ပုသိမ်. |
| AYY-6 | prefix | alphanumeric | Yegyi | Ayeyarwady Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ရေကြည်. |
| AYY-7 | prefix | alphanumeric | Thabaung | Ayeyarwady Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: သာပေါင်း. |
| AYY-8 | prefix | alphanumeric | Kyaiklat | Ayeyarwady Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကျိုက်လတ်. |
| AYY-9 | prefix | alphanumeric | Dedaye | Ayeyarwady Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဒေးဒရဲ. |
| AYY-10 | prefix | alphanumeric | Pyapon | Ayeyarwady Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဖျာပုံ. |
| AYY-11 | prefix | alphanumeric | Bogale | Ayeyarwady Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဘိုကလေး. |
| AYY-12 | prefix | alphanumeric | Nyaungdon | Ayeyarwady Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ညောင်တုန်း. |
| AYY-13 | prefix | alphanumeric | Danubyu | Ayeyarwady Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဓနုဖြူ. |
| AYY-14 | prefix | alphanumeric | Pantanaw | Ayeyarwady Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ပန်းတနော်. |
| AYY-15 | prefix | alphanumeric | Maubin | Ayeyarwady Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မအူပင်. |
| AYY-16 | prefix | alphanumeric | Myaungmya | Ayeyarwady Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မြောင်းမြ. |
| AYY-17 | prefix | alphanumeric | Wakema | Ayeyarwady Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဝါးခယ်မ. |
| AYY-18 | prefix | alphanumeric | Einme | Ayeyarwady Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: အိမ်မဲ. |
| AYY-19 | prefix | alphanumeric | Mawlamyinegyun | Ayeyarwady Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မော်လမြိုင်ကျွန်း. |
| AYY-20 | prefix | alphanumeric | Labutta | Ayeyarwady Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: လပ္ပတ္တာ. Forma en la lista: လပ္ပတ္တာ; la segunda lista escribe လပ်ပတ်တာ; nombre administrativo: လပွတ္တာ. |
| AYY-21 | prefix | alphanumeric | Kyangin | Ayeyarwady Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ကြံခင်း. |
| AYY-22 | prefix | alphanumeric | Zalun | Ayeyarwady Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဇလွန်. |
| AYY-23 | prefix | alphanumeric | Myanaung | Ayeyarwady Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: မြန်အောင်. Ambas listas indican el número de orden 23, pero imprimen el código como AYY32; los códigos contiguos son AYY-22 y AYY-24. La forma adoptada es AYY-23. |
| AYY-24 | prefix | alphanumeric | Lemyethna | Ayeyarwady Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: လေးမျက်နှာ. |
| AYY-25 | prefix | alphanumeric | Hinthada | Ayeyarwady Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဟင်္သာတ. |
| AYY-26 | prefix | alphanumeric | Ingapu | Ayeyarwady Region | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: အင်္ဂပူ. |
| NPW-1 | prefix | alphanumeric | Zabuthiri | Naypyidaw Union Territory | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဇမ္ဗူသီရိ. |
| NPW-2 | prefix | alphanumeric | Detkhinathiri | Naypyidaw Union Territory | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဒက္ခိဏသီရိ. |
| NPW-3 | prefix | alphanumeric | Pyinmana | Naypyidaw Union Territory | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ပျဉ်းမနား. |
| NPW-4 | prefix | alphanumeric | Lewe | Naypyidaw Union Territory | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: လယ်ဝေး. |
| NPW-5 | prefix | alphanumeric | Zeyarthiri | Naypyidaw Union Territory | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဇေယျာသီရိ. |
| NPW-6 | prefix | alphanumeric | Tatkon | Naypyidaw Union Territory | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: တပ်ကုန်း. |
| NPW-7 | prefix | alphanumeric | Pobbathiri | Naypyidaw Union Territory | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ပုဗ္ဗသီရိ. |
| NPW-8 | prefix | alphanumeric | Ottarathiri | Naypyidaw Union Territory | sí | Código del township en la línea superior desde el 1 de julio de 2021. Nombre birmano en la lista: ဥတ္တရသီရိ. |
