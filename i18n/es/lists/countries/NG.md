# Nigeria (NG)

- Continente: África
- Registros: 838 (777 activos, 61 inactivos)
- Datos: [`NG.json`](../../data/countries/NG.json)
- Notas: [`NG.md`](../../notes/NG.md)
- Fuentes: [`NG.md`](../../sources/NG.md)

## Información adicional

# Nigeria (NG)

## Sistema actual
Desde 1992, las placas de licencia civil han llevado un código LGA de tres dígitos. Desde 1992 hasta 2011 se encontraba en la parte inferior (`AB123-CDE`, `position: suffix`X). Desde el cambio en 2011, el mismo código ha aparecido en la parte delantera (X`ABC-123DE`X, `position: prefix`X). El estado aparece como un nombre y consigna en la señal, no como su propio código regional en el formato civil actual.

Nigeria tiene 36 estados y el Territorio Federal de Capital, junto con 768 Áreas de Gobierno Local y 6 Consejos de Área. El conjunto de datos contiene estos 774 códigos más otros tres códigos de aprobación de FCT: RSH Karshi, RBC Rubochi y YAB Yaba. Estos tres no son uno de los seis Consejos de Área estatutaria.

`region_name` es el nombre inglés de LGA. `parent_region` es el territorio estatal o federal de capital. Donde las listas asignan el mismo código a diferentes LGAs, la ciudad principal ocupada decide: Agbor = Ika South, Owa-Oyibu = Ika North East, Odo Ere = Yagba West, Isanlu = Yagba East, Eruwa = Ibar East

## Diferentes listas de colección
Una segunda lista de cartas familiares o la asignación para varios LGAs. El código que la lista de placas de la licencia de 2010 y el directorio de 2026 juntos se ha adoptado, siempre y cuando la ciudad principal lo concuerden. Los diferentes códigos no se enumeran como entradas separadas:

- Orsu AWT en lugar de AWD; Bodinga DBN en lugar de BDN; Binji BJN en lugar de BNJ; Uhunmwonde HER en lugar de EHR; Gabasawa DSW en lugar de GSW; Akamkpa RAM en lugar de KAM; Ikole RLEmu en lugar de KLE; Malumfashi MNF en lugar de MLF;
- La misma lista de familia swaps Ika, Yagba, Akure, Akokoko e Ibarapa. Ilaje falta allí; el código GBA está en otro lugar documentado para Ilaje o Igbokoda.

## Histórico
Los códigos Supersededed LGA de la lista 2010 se registran como `is_active: false` si los directorios actuales especifican un código diferente para el mismo LGA. Cuando una lista de 2019 o 2020 todavía tenía el código antiguo como el prefijo actual, dice `position: prefix`; de lo contrario `suffix` para el sistema hasta 2011.

Códigos reutilizados:
- KAT: 2010 Katsina, hoy Kaita. Katsina lleva KTN.
- KRF: 2010 Kurfi en Katsina, hoy Kirfi en Bauchi. Kurfi lleva KUF.
- SHM: 2010 Shomolu en Lagos, hoy Shongom en Gombe. Shomolu lleva SMK.

Antes de 1992 había códigos regionales y municipales. Ocupados y grabados son Los Lagos, ON Onitsha, BYA Jos, WD Ondo, ENC Enugu, OY y YY para Oyo, BD y BB para Bendel o Benin City y D para Ikorodu.

## No registrado
- Placas de licencia de gobierno, militar, policía, diplomática, consular y mercader.
- Placas de licencia personalizadas.
- La indicación BA y LA en una tabla de Wikipedia no se adopta como un código civil separado; el estado aparece como el nombre en el signo en el formato actual.

## Lagunas
- Falta una lista completa de códigos antes de 1992. No adoptado: OO, sólo se supone que es Abuja; Z, sólo porque un vehículo fue fotografiado en Zaria; WAC, descrito como una placa de licencia Oyo pero no resuelto como un código de ubicación; OG...E para Ake Abeokuta, porque la región y las letras de lugar sólo se utilizan juntos; LAB, sin resolución.
- No se extrae de la lista de 2010 porque la ubicación no está clara: AED Ekpe-Atai, APB Adoni/Opobo, AUQ Uquo-Ibeno.
- La lista de 2010 asigna KAA Oka o Akoko Sur y KAK Ikare o Akoko North East. Más tarde las listas Ondo asignan KAA Ikare y KAK Oka. La asignación posterior se adopta como actual; un cambio anterior en el significado no se registra por separado como una entrada histórica.
- Si EKD y DWN todavía se emitieron después de 2011 sólo es probado por listas de 2020, no por una lista oficial de reemplazo. Se enumeran como históricos porque los 2025 y 2026 directorios mencionan AKA y SGD.
- No estaba disponible una lista completa oficial de códigos LGA.

## Fuentes

# Fuentes NG

- https://en.wikipedia.org/wiki/Vehicle_registration_plates_of_Nigeria
- https://en.wikipedia.org/wiki/Local_government_areas_of_Nigeria
- https://en.wikipedia.org/wiki/Ika_South
- https://en.wikipedia.org/wiki/Akoko_North-East
- https://en.wikipedia.org/wiki/Akoko_South-East
- https://en.wikipedia.org/wiki/Akoko_South-West
- https://en.wikipedia.org/wiki/Akure_South
- https://en.wikipedia.org/wiki/Ibarapa_East
- https://en.wikipedia.org/wiki/Ibarapa_Central
- https://en.wikipedia.org/wiki/Ibarapa_North
- https://en.wikipedia.org/wiki/Yagba_East
- https://en.wikipedia.org/wiki/Yagba_West
- https://awoofcarsauction.com/plate-number-codes
- https://awoofcarsauction.com/plate-number-codes/abia
- https://awoofcarsauction.com/plate-number-codes/adamawa
- https://awoofcarsauction.com/plate-number-codes/akwa-ibom
- https://awoofcarsauction.com/plate-number-codes/anambra
- https://awoofcarsauction.com/plate-number-codes/bauchi
- https://awoofcarsauction.com/plate-number-codes/bayelsa
- https://awoofcarsauction.com/plate-number-codes/benue
- https://awoofcarsauction.com/plate-number-codes/borno
- https://awoofcarsauction.com/plate-number-codes/cross-river
- https://awoofcarsauction.com/plate-number-codes/delta
- https://awoofcarsauction.com/plate-number-codes/ebonyi
- https://awoofcarsauction.com/plate-number-codes/edo
- https://awoofcarsauction.com/plate-number-codes/ekiti
- https://awoofcarsauction.com/plate-number-codes/enugu
- https://awoofcarsauction.com/plate-number-codes/gombe
- https://awoofcarsauction.com/plate-number-codes/imo
- https://awoofcarsauction.com/plate-number-codes/jigawa
- https://awoofcarsauction.com/plate-number-codes/kaduna
- https://awoofcarsauction.com/plate-number-codes/kano
- https://awoofcarsauction.com/plate-number-codes/katsina
- https://awoofcarsauction.com/plate-number-codes/kebbi
- https://awoofcarsauction.com/plate-number-codes/kogi
- https://awoofcarsauction.com/plate-number-codes/kwara
- https://awoofcarsauction.com/plate-number-codes/lagos
- https://awoofcarsauction.com/plate-number-codes/nasarawa
- https://awoofcarsauction.com/plate-number-codes/niger
- https://awoofcarsauction.com/plate-number-codes/ogun
- https://awoofcarsauction.com/plate-number-codes/ondo
- https://awoofcarsauction.com/plate-number-codes/osun
- https://awoofcarsauction.com/plate-number-codes/oyo
- https://awoofcarsauction.com/plate-number-codes/plateau
- https://awoofcarsauction.com/plate-number-codes/rivers
- https://awoofcarsauction.com/plate-number-codes/sokoto
- https://awoofcarsauction.com/plate-number-codes/taraba
- https://awoofcarsauction.com/plate-number-codes/yobe
- https://awoofcarsauction.com/plate-number-codes/zamfara
- https://awoofcarsauction.com/plate-number-codes/abuja
- https://www.naira.autos/blog/nigeria-vehicle-plate-number-codes-all-states
- https://www.eduweb.com.ng/nigeria-vehicle-plate-number-codes/
- https://www.eduweb.com.ng/ondo-state-plate-number-codes/
- https://www.eduweb.com.ng/edo-state-plate-number-codes/
- http://www.authorandbookinfo.com/kingkong/where/ngr.htm
- https://web.archive.org/web/20101106024702/www.kingkong.demon.co.uk/where/ngr.htm
- https://uk.wikipedia.org/wiki/Номерні_знаки_Нігерії
- https://autojosh.com/codes-and-colors-on-nigerian-vehicle-registration-number-plates-and-their-meaning/
- https://autojosh.com/alphanumeric-codes-on-lagos-state-license-plate-numbers-and-their-meaning/
- https://autojosh.com/lagos-state-license-plate-number-codes-mean/
- https://autojosh.com/ogun-number-plate-codes/
- https://autojosh.com/alphanumeric-codes-on-ogun-state-license-plate-numbers-and-their-meaning/
- https://autojosh.com/edo-plate-number-codes/
- https://autojosh.com/the-heartbeat-of-nigeria-alphanumeric-codes-on-edo-state-license-plate-numbers-and-their-meaning/
- https://autojosh.com/oyo-plate-number-codes/
- https://autojosh.com/imo-state-plate-number-codes-meaning/
- https://autojosh.com/eastern-heart-land-codes-on-imo-state-license-plate-numbers-and-their-meaning/
- https://autojosh.com/home-of-hospitality-alphanumeric-codes-on-katsina-state-license-plate-numbers-and-their-meaning/
- https://autojosh.com/delta-plate-number-codes/
- https://autojosh.com/the-big-heart-codes-on-delta-state-license-plate-numbers-and-their-meaning/
- https://autojosh.com/abuja-number-plate-codes/
- https://autojosh.com/centre-of-unity-alphanumeric-codes-on-abuja-license-plate-numbers-and-their-meaning/
- https://carpapers.com.ng/2019/10/18/ondo-state-plate-numbers-and-their-local-governments/
- https://carpapers.com.ng/2019/10/13/oyo-state-plate-numbers-and-their-local-governments/
- https://globallicenseplates.com/en/countries/nigeria/
- https://globallicenseplates.com/en/countries/nigeria/old-plates/
- https://www.dna.nl/nigeria.htm
- https://blog.europlate.org.uk/2013/02/17/1044/
- http://www.sdiarticle1.in/prh/JSRR_22/2013/1378465044-9-Revised-manuscript_version2.pdf

## Códigos

| Código | Posición | Tipo | Región | Región superior | Activo | Notas |
| --- | --- | --- | --- | --- | --- | --- |
| EZA | prefix | letters | Aba North | Abia | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| ABA | prefix | letters | Aba South | Abia | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| ACH | prefix | letters | Arochukwu | Abia | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BND | prefix | letters | Bende | Abia | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KWU | prefix | letters | Ikwuano | Abia | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KPU | prefix | letters | Isiala Ngwa North | Abia | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| MBA | prefix | letters | Isiala Ngwa South | Abia | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| MBL | prefix | letters | Isuikwuato | Abia | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| NGK | prefix | letters | Obi Ngwa | Abia | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| HAF | prefix | letters | Ohafia | Abia | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| SSM | prefix | letters | Osisioma Ngwa | Abia | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GWB | prefix | letters | Ugwunagbo | Abia | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KEK | prefix | letters | Ukwa East | Abia | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KKE | prefix | letters | Ukwa West | Abia | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| UNC | prefix | letters | Umu Nneochi | Abia | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| UMA | prefix | letters | Umuahia North | Abia | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| APR | prefix | letters | Umuahia South | Abia | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| DSA | prefix | letters | Demsa | Adamawa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| FUR | prefix | letters | Fufore | Adamawa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GAN | prefix | letters | Ganye | Adamawa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GRE | prefix | letters | Girei | Adamawa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GMB | prefix | letters | Gombi | Adamawa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GUY | prefix | letters | Guyuk | Adamawa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| HNG | prefix | letters | Hong | Adamawa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| JAD | prefix | letters | Jada | Adamawa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| LMR | prefix | letters | Lamurde | Adamawa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| MDG | prefix | letters | Madagali | Adamawa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| MAH | prefix | letters | Maiha | Adamawa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| MWA | prefix | letters | Mayo-Belwa | Adamawa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| MCH | prefix | letters | Michika | Adamawa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| MUB | prefix | letters | Mubi North | Adamawa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GYL | prefix | letters | Mubi South | Adamawa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| NUM | prefix | letters | Numan | Adamawa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| SHG | prefix | letters | Shelleng | Adamawa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| SNG | prefix | letters | Song | Adamawa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| TNG | prefix | letters | Toungo | Adamawa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| JMT | prefix | letters | Yola North | Adamawa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| YLA | prefix | letters | Yola South | Adamawa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| ABK | prefix | letters | Abak | Akwa Ibom | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KRT | prefix | letters | Eastern Obolo | Akwa Ibom | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KET | prefix | letters | Eket | Akwa Ibom | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KST | prefix | letters | Esit Eket | Akwa Ibom | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| AFH | prefix | letters | Essien Udim | Akwa Ibom | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| AEE | prefix | letters | Etim Ekpo | Akwa Ibom | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| ETN | prefix | letters | Etinan | Akwa Ibom | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| PNG | prefix | letters | Ibeno | Akwa Ibom | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| NGD | prefix | letters | Ibesikpo Asutan | Akwa Ibom | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BMT | prefix | letters | Ibiono-Ibom | Akwa Ibom | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| NYA | prefix | letters | Ika | Akwa Ibom | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KKN | prefix | letters | Ikono | Akwa Ibom | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KTS | prefix | letters | Ikot Abasi | Akwa Ibom | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KTE | prefix | letters | Ikot Ekpene | Akwa Ibom | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| DRK | prefix | letters | Ini | Akwa Ibom | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| TTU | prefix | letters | Itu | Akwa Ibom | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| ENW | prefix | letters | Mbo | Akwa Ibom | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| MKP | prefix | letters | Mkpat-Enin | Akwa Ibom | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| TAI | prefix | letters | Nsit-Atai | Akwa Ibom | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| AFG | prefix | letters | Nsit-Ibom | Akwa Ibom | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KTD | prefix | letters | Nsit-Ubium | Akwa Ibom | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| NTE | prefix | letters | Obot Akara | Akwa Ibom | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KPD | prefix | letters | Okobo | Akwa Ibom | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| ABT | prefix | letters | Onna | Akwa Ibom | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| RNN | prefix | letters | Oron | Akwa Ibom | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KTM | prefix | letters | Oruk Anam | Akwa Ibom | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| EYF | prefix | letters | Udung-Uko | Akwa Ibom | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KPK | prefix | letters | Ukanafun | Akwa Ibom | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| DUU | prefix | letters | Uruan | Akwa Ibom | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| UFG | prefix | letters | Urue-Offong/Oruko | Akwa Ibom | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| UYY | prefix | letters | Uyo | Akwa Ibom | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KTK | suffix | letters | Ukanafun | Akwa Ibom | no | Histórico. 2010 para Ukanafun (Ikot Akpa Nkuk). Las listas actuales llaman a KPK. |
| AGU | prefix | letters | Aguata | Anambra | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| AAH | prefix | letters | Anambra East | Anambra | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| NZM | prefix | letters | Anambra West | Anambra | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| NEN | prefix | letters | Anaocha | Anambra | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| ACA | prefix | letters | Awka North | Anambra | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| AWK | prefix | letters | Awka South | Anambra | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| NKK | prefix | letters | Ayamelum | Anambra | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KPP | prefix | letters | Dunukofia | Anambra | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| ZBL | prefix | letters | Ekwusigo | Anambra | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GDD | prefix | letters | Idemili North | Anambra | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| JJT | prefix | letters | Idemili South | Anambra | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| HAL | prefix | letters | Ihiala | Anambra | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| ABN | prefix | letters | Njikoka | Anambra | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| NNE | prefix | letters | Nnewi North | Anambra | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| UKP | prefix | letters | Nnewi South | Anambra | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| ATN | prefix | letters | Ogbaru | Anambra | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| NSH | prefix | letters | Onitsha North | Anambra | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| FGG | prefix | letters | Onitsha South | Anambra | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| AJL | prefix | letters | Orumba North | Anambra | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| UMZ | prefix | letters | Orumba South | Anambra | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| HTE | prefix | letters | Oyi | Anambra | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| ANU | suffix | letters | Nnewi South | Anambra | no | Histórico. 2010 para Nnewi Sur (Ukpor). Las listas actuales llaman al UKP. |
| ALK | prefix | letters | Alkaleri | Bauchi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BAU | prefix | letters | Bauchi | Bauchi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BGR | prefix | letters | Bogoro | Bauchi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| DBM | prefix | letters | Damban | Bauchi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| DRZ | prefix | letters | Darazo | Bauchi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| DAS | prefix | letters | Dass | Bauchi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GAM | prefix | letters | Gamawa | Bauchi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GJW | prefix | letters | Ganjuwa | Bauchi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GYD | prefix | letters | Giade | Bauchi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| TSG | prefix | letters | Itas/Gadau | Bauchi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| JMA | prefix | letters | Jama'are | Bauchi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KTG | prefix | letters | Katagum | Bauchi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KRF | prefix | letters | Kirfi | Bauchi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. Hoy Kirfi en Bauchi. Una lista de 2010 asigna al KRF a Kurfi en Katsina; Kurfi lleva KUF hoy. |
| MSA | prefix | letters | Misau | Bauchi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| NNG | prefix | letters | Ningi | Bauchi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| SHR | prefix | letters | Shira | Bauchi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| TFB | prefix | letters | Tafawa Balewa | Bauchi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| TRR | prefix | letters | Toro | Bauchi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| WRJ | prefix | letters | Warji | Bauchi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| ZAK | prefix | letters | Zaki | Bauchi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KFM | suffix | letters | Ganjuwa | Bauchi | no | Histórico. 2010 para Ganjuwa (Kafin Madaki). Listas actuales nombre GJW. |
| KGA | suffix | letters | Katagum | Bauchi | no | Histórico. 2010 documentado para Katagum (Azare). Las listas actuales mencionan a KTG. |
| YAN | suffix | letters | Shira | Bauchi | no | Histórico. 2010 para Shira (Yana). Las listas actuales llaman a SHR. |
| BRS | prefix | letters | Brass | Bayelsa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KMR | prefix | letters | Ekeremor | Bayelsa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KMK | prefix | letters | Kolokuma/Opokuma | Bayelsa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| NEM | prefix | letters | Nembe | Bayelsa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GBB | prefix | letters | Ogbia | Bayelsa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| SAG | prefix | letters | Sagbama | Bayelsa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| SPR | prefix | letters | Southern Ijaw | Bayelsa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| YEN | prefix | letters | Yenagoa | Bayelsa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BB | suffix | letters | Benin City | Bendel | no | Histórico. Código de ciudad de la ciudad de Benin en el antiguo Bendel, ejemplo BD 6662 BB. |
| GMU | prefix | letters | Ado | Benue | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GTU | prefix | letters | Agatu | Benue | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GKP | prefix | letters | Apa | Benue | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BKB | prefix | letters | Buruku | Benue | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GBK | prefix | letters | Gboko | Benue | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| YGJ | prefix | letters | Guma | Benue | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| ALD | prefix | letters | Gwer East | Benue | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| NAK | prefix | letters | Gwer West | Benue | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KAL | prefix | letters | Katsina-Ala | Benue | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| TSE | prefix | letters | Konshisha | Benue | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| WDP | prefix | letters | Kwande | Benue | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GBG | prefix | letters | Logo | Benue | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| MKD | prefix | letters | Makurdi | Benue | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BRT | prefix | letters | Obi | Benue | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BGT | prefix | letters | Ogbadibo | Benue | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| DKP | prefix | letters | Ohimini | Benue | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| JUX | prefix | letters | Oju | Benue | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| PKG | prefix | letters | Okpokwu | Benue | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| TKP | prefix | letters | Otukpo | Benue | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| WNN | prefix | letters | Tarka | Benue | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| UKM | prefix | letters | Ukum | Benue | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| SEL | prefix | letters | Ushongo | Benue | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| VDY | prefix | letters | Vandeikya | Benue | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| ADM | prefix | letters | Abadam | Borno | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| ASU | prefix | letters | Askira/Uba | Borno | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BAM | prefix | letters | Bama | Borno | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BAY | prefix | letters | Bayo | Borno | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BBU | prefix | letters | Biu | Borno | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| CBK | prefix | letters | Chibok | Borno | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| DAM | prefix | letters | Damboa | Borno | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| DKW | prefix | letters | Dikwa | Borno | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GUB | prefix | letters | Gubio | Borno | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GZM | prefix | letters | Guzamala | Borno | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GZA | prefix | letters | Gwoza | Borno | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| HWL | prefix | letters | Hawul | Borno | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| JRE | prefix | letters | Jere | Borno | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KGG | prefix | letters | Kaga | Borno | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KBG | prefix | letters | Kala/Balge | Borno | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KDG | prefix | letters | Konduga | Borno | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KWA | prefix | letters | Kukawa | Borno | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KWY | prefix | letters | Kwaya Kusar | Borno | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| MAF | prefix | letters | Mafa | Borno | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| MGM | prefix | letters | Magumeri | Borno | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| MAG | prefix | letters | Maiduguri | Borno | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| MAR | prefix | letters | Marte | Borno | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| MBR | prefix | letters | Mobbar | Borno | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| MNG | prefix | letters | Monguno | Borno | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| NGL | prefix | letters | Ngala | Borno | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| NGZ | prefix | letters | Nganzai | Borno | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| SHN | prefix | letters | Shani | Borno | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| ASK | suffix | letters | Askira/Uba | Borno | no | Histórico. 2010 para Askira/Uba. Las listas actuales nombran ASU. |
| TGD | prefix | letters | Abi | Cross River | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KAM | prefix | letters | Akamkpa | Cross River | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. Diferentes listas de recopilación llaman al código RAM de Akamkpa. |
| KTA | prefix | letters | Akpabuyo | Cross River | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BKS | prefix | letters | Bakassi | Cross River | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| ABE | prefix | letters | Bekwarra | Cross River | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| AKP | prefix | letters | Biase | Cross River | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BJE | prefix | letters | Boki | Cross River | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| CAL | prefix | letters | Calabar Municipal | Cross River | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| ANA | prefix | letters | Calabar South | Cross River | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| EFE | prefix | letters | Etung | Cross River | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KMM | prefix | letters | Ikom | Cross River | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BNS | prefix | letters | Obanliku | Cross River | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BRA | prefix | letters | Obubra | Cross River | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| UDU | prefix | letters | Obudu | Cross River | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| DUK | prefix | letters | Odukpani | Cross River | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GGJ | prefix | letters | Ogoja | Cross River | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GEP | prefix | letters | Yakurr | Cross River | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| CKK | prefix | letters | Yala | Cross River | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| SLK | prefix | letters | Aniocha North | Delta | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GWK | prefix | letters | Aniocha South | Delta | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BMA | prefix | letters | Bomadi | Delta | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BUR | prefix | letters | Burutu | Delta | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| SKL | prefix | letters | Ethiope East | Delta | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GRA | prefix | letters | Ethiope West | Delta | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| AYB | prefix | letters | Ika North East | Delta | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. La ciudad principal, Owa-Oyibu, pertenece al noreste de Ika. Varias listas intercambian las dos LGA de Ika. |
| AGB | prefix | letters | Ika South | Delta | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. La ciudad principal de Agbor pertenece a Ika Sur. Varias listas intercambian Ika Sur e Ika Noreste. |
| DSZ | prefix | letters | Isoko North | Delta | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| LEH | prefix | letters | Isoko South | Delta | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| ABH | prefix | letters | Ndokwa East | Delta | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KWC | prefix | letters | Ndokwa West | Delta | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KPE | prefix | letters | Okpe | Delta | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| AKU | prefix | letters | Oshimili North | Delta | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| ASB | prefix | letters | Oshimili South | Delta | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| PTN | prefix | letters | Patani | Delta | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| SAP | prefix | letters | Sapele | Delta | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| ALA | prefix | letters | Udu | Delta | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| UGH | prefix | letters | Ughelli North | Delta | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| JRT | prefix | letters | Ughelli South | Delta | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BKW | prefix | letters | Ukwuani | Delta | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| EFR | prefix | letters | Uvwie | Delta | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KLK | prefix | letters | Warri North | Delta | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| WWR | prefix | letters | Warri South | Delta | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GBJ | prefix | letters | Warri South West | Delta | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| DET | prefix | letters | Ethiope West | Delta | no | Histórico. 2010 y 2020 para Ethiope West (Oghara). Las listas actuales mencionan GRA. |
| DNB | prefix | letters | Ika North East | Delta | no | Histórico. 2010 y 2020 para Ika Noreste (Owa-Oyibo). Las listas actuales llaman AYB. |
| WAR | suffix | letters | Warri South | Delta | no | Histórico. Grabado para Warri South en 2010. Las listas actuales mencionan WWR. |
| ENC | prefix | letters | Enugu | East Central | no | Histórico. Documentado para vehículos de Enugu en la antigua Región Centro Este, ejemplo ENC 162. |
| AKL | prefix | letters | Abakaliki | Ebonyi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| AFK | prefix | letters | Afikpo North | Ebonyi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| EDA | prefix | letters | Afikpo South | Ebonyi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| UGB | prefix | letters | Ebonyi | Ebonyi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| EBJ | prefix | letters | Ezza North | Ebonyi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| NKE | prefix | letters | Ezza South | Ebonyi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| CHR | prefix | letters | Ikwo | Ebonyi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| ZLL | prefix | letters | Ishielu | Ebonyi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| SKA | prefix | letters | Ivo | Ebonyi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BKL | prefix | letters | Izzi | Ebonyi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BZR | prefix | letters | Ohaozara | Ebonyi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| HKW | prefix | letters | Ohaukwu | Ebonyi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| NCA | prefix | letters | Onicha | Ebonyi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GAR | prefix | letters | Akoko-Edo | Edo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| USL | prefix | letters | Egor | Edo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| RRU | prefix | letters | Esan Central | Edo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| URM | prefix | letters | Esan North-East | Edo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| UBJ | prefix | letters | Esan South-East | Edo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| EKP | prefix | letters | Esan West | Edo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| FUG | prefix | letters | Etsako Central | Edo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| AGD | prefix | letters | Etsako East | Edo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| AUC | prefix | letters | Etsako West | Edo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GUE | prefix | letters | Igueben | Edo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| DGE | prefix | letters | Ikpoba Okha | Edo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BEN | prefix | letters | Oredo | Edo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| ABD | prefix | letters | Orhionmwon | Edo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| AKA | prefix | letters | Ovia North-East | Edo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GBZ | prefix | letters | Ovia South-West | Edo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| AFZ | prefix | letters | Owan East | Edo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| SGD | prefix | letters | Owan West | Edo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| EHR | prefix | letters | Uhunmwonde | Edo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. Diferentes listas de colecciones dan el código HER para Uhunmwonde. |
| EKD | prefix | letters | Ovia North-East | Edo | no | Histórico. 2010 y 2020 para Ovia Noreste (Okada). Las listas actuales mencionan AKA. |
| DWN | prefix | letters | Owan West | Edo | no | Histórico. 2010 y 2020 para Owan West (Sabongida Ora). Las listas actuales mencionan los SGD. |
| ADK | prefix | letters | Ado Ekiti | Ekiti | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| EFY | prefix | letters | Efon | Ekiti | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| MUE | prefix | letters | Ekiti East | Ekiti | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| LAW | prefix | letters | Ekiti South-West | Ekiti | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| AMK | prefix | letters | Ekiti West | Ekiti | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| EMR | prefix | letters | Emure | Ekiti | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| DEA | prefix | letters | Gbonyin | Ekiti | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| DEK | prefix | letters | Ido Osi | Ekiti | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| JER | prefix | letters | Ijero | Ekiti | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KER | prefix | letters | Ikere | Ekiti | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KLE | prefix | letters | Ikole | Ekiti | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. Diferentes listas de colecciones dan el código RLE para Ikole. |
| YEK | prefix | letters | Ilejemeje | Ekiti | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GED | prefix | letters | Irepodun/Ifelodun | Ekiti | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| SSE | prefix | letters | Ise/Orun | Ekiti | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| TUN | prefix | letters | Moba | Ekiti | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| YEE | prefix | letters | Oye | Ekiti | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| NDM | suffix | letters | Ekiti East | Ekiti | no | Histórico. Ejecutar bajo Ondo para Ekiti East (Omuo-Ekiti) en 2010; Ekiti East ahora se encuentra en Ekiti. Las listas actuales mencionan MUE. |
| DBR | prefix | letters | Aninri | Enugu | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| AWG | prefix | letters | Awgu | Enugu | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| NKW | prefix | letters | Enugu East | Enugu | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| ENU | prefix | letters | Enugu North | Enugu | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| UWN | prefix | letters | Enugu South | Enugu | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| AGW | prefix | letters | Ezeagu | Enugu | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GBD | prefix | letters | Igbo Etiti | Enugu | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| ENZ | prefix | letters | Igbo Eze North | Enugu | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BBG | prefix | letters | Igbo Eze South | Enugu | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KEM | prefix | letters | Isi Uzo | Enugu | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| MGL | prefix | letters | Nkanu East | Enugu | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| AGN | prefix | letters | Nkanu West | Enugu | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| NSK | prefix | letters | Nsukka | Enugu | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| JRV | prefix | letters | Oji River | Enugu | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BLF | prefix | letters | Udenu | Enugu | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| UDD | prefix | letters | Udi | Enugu | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| UMU | prefix | letters | Uzo-Uwani | Enugu | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| ABJ | prefix | letters | Abaji | Federal Capital Territory | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| ABC | prefix | letters | Abuja Municipal Area Council | Federal Capital Territory | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BWR | prefix | letters | Bwari | Federal Capital Territory | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GWA | prefix | letters | Gwagwalada | Federal Capital Territory | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| RSH | prefix | letters | Karshi | Federal Capital Territory | sí | Oficina de admisiones en el Territorio de la Capital Federal, ninguno de los seis consejos de área. Desde 2011 prefijo; 1992-2011 al final. |
| KUJ | prefix | letters | Kuje | Federal Capital Territory | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KWL | prefix | letters | Kwali | Federal Capital Territory | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| RBC | prefix | letters | Rubochi | Federal Capital Territory | sí | Oficina de admisiones en el Territorio de la Capital Federal, ninguno de los seis consejos de área. Desde 2011 prefijo; 1992-2011 al final. |
| YAB | prefix | letters | Yaba | Federal Capital Territory | sí | Oficina de admisiones en el Territorio de la Capital Federal, ninguno de los seis consejos de área. Desde 2011 prefijo; 1992-2011 al final. |
| AKK | prefix | letters | Akko | Gombe | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BLG | prefix | letters | Balanga | Gombe | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BLR | prefix | letters | Billiri | Gombe | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| DKU | prefix | letters | Dukku | Gombe | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| FKY | prefix | letters | Funakaye | Gombe | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GME | prefix | letters | Gombe | Gombe | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KLT | prefix | letters | Kaltungo | Gombe | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KWM | prefix | letters | Kwami | Gombe | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| NFD | prefix | letters | Nafada | Gombe | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| SHM | prefix | letters | Shongom | Gombe | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. Hoy Shongom en Gombe. Una lista de 2010 asigna a SHM Somolu en Lagos; Somolu lleva puesto SMK hoy. |
| YDB | prefix | letters | Yamaltu/Deba | Gombe | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BTA | suffix | letters | Balanga | Gombe | no | Histórico. Incluido en Bauchi para Balanga (Talasse) en 2010; Balanga está ahora en Gombe. Las listas actuales mencionan BLG. |
| NFB | suffix | letters | Nafada | Gombe | no | Histórico. 2010 dirigió con Bauchi por Nafada (Bajoga); Nafada está ahora en Gombe. Las listas actuales llaman NFD. |
| ABB | prefix | letters | Aboh Mbaise | Imo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| AFR | prefix | letters | Ahiazu Mbaise | Imo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| EHM | prefix | letters | Ehime Mbano | Imo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| ETU | prefix | letters | Ezinihitte | Imo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| URU | prefix | letters | Ideato North | Imo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| DFB | prefix | letters | Ideato South | Imo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| EKE | prefix | letters | Ihitte/Uboma | Imo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KED | prefix | letters | Ikeduru | Imo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| UML | prefix | letters | Isiala Mbano | Imo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| UMD | prefix | letters | Isu | Imo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| NWA | prefix | letters | Mbaitoli | Imo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| NGN | prefix | letters | Ngor Okpala | Imo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| UMK | prefix | letters | Njaba | Imo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| NKR | prefix | letters | Nkwerre | Imo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| AMG | prefix | letters | Nwangele | Imo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| TTK | prefix | letters | Obowo | Imo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GUA | prefix | letters | Oguta | Imo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| EBM | prefix | letters | Ohaji/Egbema | Imo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KGE | prefix | letters | Okigwe | Imo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KWE | prefix | letters | Onuimo | Imo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| RLU | prefix | letters | Orlu | Imo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| AWD | prefix | letters | Orsu | Imo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. Diferentes listas de colecciones dan el código AWT para Orsu. |
| MMA | prefix | letters | Oru East | Imo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| NGB | prefix | letters | Oru West | Imo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| WER | prefix | letters | Owerri Municipal | Imo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| RRT | prefix | letters | Owerri North | Imo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| UMG | prefix | letters | Owerri West | Imo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KGF | prefix | letters | Okigwe | Imo | no | Histórico. Ocupado por Okigwe en 2010 y 2019. Las listas actuales mencionan a KGE. |
| MGD | prefix | letters | Oru | Imo | no | Histórico. 2010 y 2019 para el ex Oru (Mgbidi). Oru ahora está dividido en Oru East y Oru West. |
| AUY | prefix | letters | Auyo | Jigawa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BBR | prefix | letters | Babura | Jigawa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BKD | prefix | letters | Birnin Kudu | Jigawa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BNW | prefix | letters | Birniwa | Jigawa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BUJ | prefix | letters | Buji | Jigawa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| DUT | prefix | letters | Dutse | Jigawa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GGW | prefix | letters | Gagarawa | Jigawa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GRK | prefix | letters | Garki | Jigawa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GML | prefix | letters | Gumel | Jigawa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GRR | prefix | letters | Guri | Jigawa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GRM | prefix | letters | Gwaram | Jigawa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GWW | prefix | letters | Gwiwa | Jigawa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| HJA | prefix | letters | Hadejia | Jigawa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| JHN | prefix | letters | Jahun | Jigawa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KHS | prefix | letters | Kafin Hausa | Jigawa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KGM | prefix | letters | Kaugama | Jigawa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KZR | prefix | letters | Kazaure | Jigawa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KKM | prefix | letters | Kiri Kasama | Jigawa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KYW | prefix | letters | Kiyawa | Jigawa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| MGR | prefix | letters | Maigatari | Jigawa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| MMR | prefix | letters | Malam Madori | Jigawa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| MGA | prefix | letters | Miga | Jigawa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| RNG | prefix | letters | Ringim | Jigawa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| RRN | prefix | letters | Roni | Jigawa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| STK | prefix | letters | Sule Tankarkar | Jigawa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| TAR | prefix | letters | Taura | Jigawa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| YKS | prefix | letters | Yankwashi | Jigawa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BMW | suffix | letters | Birniwa | Jigawa | no | Histórico. Documentado para Birniwa en 2010. Las listas actuales llaman BNW. |
| DTU | suffix | letters | Dutse | Jigawa | no | Histórico. 2010 documentado para Dutse. Las listas actuales mencionan el DUT. |
| WWA | suffix | letters | Gwiwa | Jigawa | no | Histórico. Documentado para Gwiwa en 2010. Las listas actuales mencionan a GWW. |
| RNM | suffix | letters | Ringim | Jigawa | no | Histórico. Grabado para Ringim en 2010. Las listas actuales llaman RNG. |
| RNJ | suffix | letters | Roni | Jigawa | no | Histórico. Grabado para Roni en 2010. Las listas actuales llaman RRN. |
| BNG | prefix | letters | Birnin Gwari | Kaduna | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KJM | prefix | letters | Chikun | Kaduna | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GKW | prefix | letters | Giwa | Kaduna | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| TRK | prefix | letters | Igabi | Kaduna | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KAR | prefix | letters | Ikara | Kaduna | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KWB | prefix | letters | Jaba | Kaduna | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KAF | prefix | letters | Jema'a | Kaduna | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KCH | prefix | letters | Kachia | Kaduna | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| DKA | prefix | letters | Kaduna North | Kaduna | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| MKA | prefix | letters | Kaduna South | Kaduna | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KGK | prefix | letters | Kagarko | Kaduna | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KJR | prefix | letters | Kajuru | Kaduna | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KRA | prefix | letters | Kaura | Kaduna | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KRU | prefix | letters | Kauru | Kaduna | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| ANC | prefix | letters | Kubau | Kaduna | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| HKY | prefix | letters | Kudan | Kaduna | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| SNK | prefix | letters | Lere | Kaduna | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| MKR | prefix | letters | Makarfi | Kaduna | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| SBG | prefix | letters | Sabon Gari | Kaduna | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GWT | prefix | letters | Sanga | Kaduna | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| MGN | prefix | letters | Soba | Kaduna | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| ZKW | prefix | letters | Zangon Kataf | Kaduna | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| ZAR | prefix | letters | Zaria | Kaduna | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| AJG | prefix | letters | Ajingi | Kano | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| ABS | prefix | letters | Albasu | Kano | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BGW | prefix | letters | Bagwai | Kano | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BBJ | prefix | letters | Bebeji | Kano | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BCH | prefix | letters | Bichi | Kano | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BNK | prefix | letters | Bunkure | Kano | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| DAL | prefix | letters | Dala | Kano | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| DBT | prefix | letters | Dambatta | Kano | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| DKD | prefix | letters | Dawakin Kudu | Kano | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| DTF | prefix | letters | Dawakin Tofa | Kano | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| DGW | prefix | letters | Doguwa | Kano | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| FGE | prefix | letters | Fagge | Kano | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GSW | prefix | letters | Gabasawa | Kano | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. Diferentes listas de colecciones dan el código DSW para Gabasawa. |
| GAK | prefix | letters | Garko | Kano | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GNM | prefix | letters | Garun Mallam | Kano | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GYA | prefix | letters | Gaya | Kano | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GZW | prefix | letters | Gezawa | Kano | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GWL | prefix | letters | Gwale | Kano | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GRZ | prefix | letters | Gwarzo | Kano | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KBK | prefix | letters | Kabo | Kano | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KMC | prefix | letters | Kano Municipal | Kano | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KRY | prefix | letters | Karaye | Kano | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KBY | prefix | letters | Kibiya | Kano | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KKU | prefix | letters | Kiru | Kano | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KBT | prefix | letters | Kumbotso | Kano | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KNC | prefix | letters | Kunchi | Kano | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KUR | prefix | letters | Kura | Kano | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| MDB | prefix | letters | Madobi | Kano | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| MKK | prefix | letters | Makoda | Kano | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| MJB | prefix | letters | Minjibir | Kano | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| NSR | prefix | letters | Nasarawa | Kano | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| RAN | prefix | letters | Rano | Kano | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| RMG | prefix | letters | Rimin Gado | Kano | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| RGG | prefix | letters | Rogo | Kano | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| SNN | prefix | letters | Shanono | Kano | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| SML | prefix | letters | Sumaila | Kano | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| TAK | prefix | letters | Takai | Kano | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| TRN | prefix | letters | Tarauni | Kano | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| TFA | prefix | letters | Tofa | Kano | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. Diferentes listas de colecciones dan el código TEA para Tofa. |
| TYW | prefix | letters | Tsanyawa | Kano | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| TWD | prefix | letters | Tudun Wada | Kano | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| UGG | prefix | letters | Ungogo | Kano | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| WRA | prefix | letters | Warawa | Kano | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| WDL | prefix | letters | Wudil | Kano | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| DTA | suffix | letters | Dambatta | Kano | no | Histórico. 2010 documentado para Dambatta. Las listas actuales mencionan DBT. |
| KYR | suffix | letters | Karaye | Kano | no | Histórico. 2010 documentado para Karaye. Las listas actuales llaman KRY. |
| BKR | prefix | letters | Bakori | Katsina | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BAT | prefix | letters | Batagarawa | Katsina | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BTR | prefix | letters | Batsari | Katsina | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BRE | prefix | letters | Baure | Katsina | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BDW | prefix | letters | Bindawa | Katsina | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| CRC | prefix | letters | Charanchi | Katsina | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| DMS | prefix | letters | Dan Musa | Katsina | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| DDM | prefix | letters | Dandume | Katsina | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| DJA | prefix | letters | Danja | Katsina | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| DRA | prefix | letters | Daura | Katsina | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| DTS | prefix | letters | Dutsi | Katsina | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| DTM | prefix | letters | Dutsin-Ma | Katsina | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| FSK | prefix | letters | Faskari | Katsina | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| FTA | prefix | letters | Funtua | Katsina | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| NGW | prefix | letters | Ingawa | Katsina | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| JBY | prefix | letters | Jibia | Katsina | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KFR | prefix | letters | Kafur | Katsina | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KAT | prefix | letters | Kaita | Katsina | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. Kaita hoy. Una lista de 2010 todavía asigna KAT a Katsina; Katsina lleva KTN hoy. |
| KKR | prefix | letters | Kankara | Katsina | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KNK | prefix | letters | Kankia | Katsina | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KTN | prefix | letters | Katsina | Katsina | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KUF | prefix | letters | Kurfi | Katsina | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KSD | prefix | letters | Kusada | Katsina | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| MDW | prefix | letters | Mai'Adua | Katsina | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| MLF | prefix | letters | Malumfashi | Katsina | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. Diferentes listas de colecciones dan el código MNF para Malumfashi. |
| MAN | prefix | letters | Mani | Katsina | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| MSH | prefix | letters | Mashi | Katsina | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| MTZ | prefix | letters | Matazu | Katsina | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| MSW | prefix | letters | Musawa | Katsina | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| RMY | prefix | letters | Rimi | Katsina | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| SBA | prefix | letters | Sabuwa | Katsina | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| SFN | prefix | letters | Safana | Katsina | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| SDM | prefix | letters | Sandamu | Katsina | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| ZNG | prefix | letters | Zango | Katsina | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BSR | suffix | letters | Batsari | Katsina | no | Histórico. Grabado para Batsari en 2010. Las listas actuales llaman BTR. |
| DNJ | suffix | letters | Danja | Katsina | no | Histórico. 2010 documentado para Danja. Las listas actuales mencionan a DJA. |
| DSM | suffix | letters | Dutsin-Ma | Katsina | no | Histórico. 2010 para Dutsin Ma. Las listas actuales mencionan DTM. |
| KTB | suffix | letters | Kaita | Katsina | no | Histórico. 2010 documentado para Kaita. Las listas actuales mencionan KAT; KAT todavía se llamaba Katsina en 2010. |
| KAT | suffix | letters | Katsina | Katsina | no | Histórico. 2010 documentado para Katsina. Hoy KAT se refiere a Kaita; Katsina lleva KTN. |
| KRF | suffix | letters | Kurfi | Katsina | no | Histórico. Documentado en 2010 para Kurfi (Kufi). Hoy, el KRF se refiere a Kirfi en Bauchi; Kurfi viste KUF. |
| MAZ | suffix | letters | Matazu | Katsina | no | Histórico. Grabado para Matazu en 2010. Las listas actuales llaman a MTZ. |
| RRM | suffix | letters | Rimi | Katsina | no | Histórico. Grabado para Rimi en 2010. Las listas actuales dicen RMY. |
| ZAN | suffix | letters | Zango | Katsina | no | Histórico. Documentado para Zango en 2010. Las listas actuales mencionan ZNG. |
| ALR | prefix | letters | Aleiro | Kebbi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KGW | prefix | letters | Arewa-Dandi | Kebbi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| ARG | prefix | letters | Argungu | Kebbi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| AUG | prefix | letters | Augie | Kebbi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BGD | prefix | letters | Bagudo | Kebbi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BRK | prefix | letters | Birnin Kebbi | Kebbi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BNZ | prefix | letters | Bunza | Kebbi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KMB | prefix | letters | Dandi | Kebbi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| MHT | prefix | letters | Fakai | Kebbi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GWN | prefix | letters | Gwandu | Kebbi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| JEG | prefix | letters | Jega | Kebbi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KLG | prefix | letters | Kalgo | Kebbi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BES | prefix | letters | Koko/Besse | Kebbi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| MYM | prefix | letters | Maiyama | Kebbi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| WRR | prefix | letters | Ngaski | Kebbi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| DRD | prefix | letters | Sakaba | Kebbi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| SNA | prefix | letters | Shanga | Kebbi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| DKG | prefix | letters | Suru | Kebbi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| RBH | prefix | letters | Wasagu/Danko | Kebbi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| YLW | prefix | letters | Yauri | Kebbi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| ZUR | prefix | letters | Zuru | Kebbi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| SKB | suffix | letters | Sakaba | Kebbi | no | Histórico. Documentado para Sakaba en 2010. Las listas actuales mencionan DRD. |
| DAV | prefix | letters | Adavi | Kogi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| AJA | prefix | letters | Ajaokuta | Kogi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KPA | prefix | letters | Ankpa | Kogi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BAS | prefix | letters | Bassa | Kogi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KNA | prefix | letters | Dekina | Kogi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| NDG | prefix | letters | Ibaji | Kogi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| DAH | prefix | letters | Idah | Kogi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| AJK | prefix | letters | Igalamela-Odolu | Kogi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| JMU | prefix | letters | Ijumu | Kogi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KAB | prefix | letters | Kabba/Bunu | Kogi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KKF | prefix | letters | Kogi | Kogi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| LKJ | prefix | letters | Lokoja | Kogi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| MPA | prefix | letters | Mopa-Muro | Kogi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KFU | prefix | letters | Ofu | Kogi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KPF | prefix | letters | Ogori/Magongo | Kogi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KKH | prefix | letters | Okehi | Kogi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KNE | prefix | letters | Okene | Kogi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| LAM | prefix | letters | Olamaboro | Kogi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BJK | prefix | letters | Omala | Kogi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| SAN | prefix | letters | Yagba East | Kogi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. La ciudad principal, Isanlu, pertenece a Yagba East. Varias listas intercambian las dos LGA de Yagba. |
| ERE | prefix | letters | Yagba West | Kogi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. La ciudad principal, Odo Ere, pertenece a Yagba West. Varias listas intercambian Yagba West y Yagba East. |
| GMN | suffix | letters | Adavi | Kogi | no | Histórico. Grabado en 2010 para Adavi (Ogaminana). Las listas actuales mencionan DAV. |
| DKN | suffix | letters | Dekina | Kogi | no | Histórico. 2010 documentado para Dekina. Las listas actuales llaman a KNA. |
| YAR | suffix | letters | Ijumu | Kogi | no | Histórico. Grabado en 2010 para Ijumu (Iyara). Las listas actuales mencionan a JMU. |
| KHK | suffix | letters | Okehi | Kogi | no | Histórico. Ocupado por Okehi (Obangede) en 2010. Las listas actuales llaman KKH. |
| AFN | prefix | letters | Asa | Kwara | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KSB | prefix | letters | Baruten | Kwara | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| LAF | prefix | letters | Edu | Kwara | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| ARP | prefix | letters | Ekiti | Kwara | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| SHA | prefix | letters | Ifelodun | Kwara | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KEY | prefix | letters | Ilorin East | Kwara | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| FUF | prefix | letters | Ilorin South | Kwara | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| LRN | prefix | letters | Ilorin West | Kwara | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| MUN | prefix | letters | Irepodun | Kwara | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| WSN | prefix | letters | Isin | Kwara | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KMA | prefix | letters | Kaiama | Kwara | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BDU | prefix | letters | Moro | Kwara | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| FFA | prefix | letters | Offa | Kwara | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| LFF | prefix | letters | Oke Ero | Kwara | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| LEM | prefix | letters | Oyun | Kwara | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| PTG | prefix | letters | Pategi | Kwara | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GGE | prefix | letters | Agege | Lagos | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| AGL | prefix | letters | Ajeromi-Ifelodun | Lagos | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KTU | prefix | letters | Alimosho | Lagos | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| FST | prefix | letters | Amuwo-Odofin | Lagos | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| APP | prefix | letters | Apapa | Lagos | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BDG | prefix | letters | Badagry | Lagos | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| EPE | prefix | letters | Epe | Lagos | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| EKY | prefix | letters | Eti-Osa | Lagos | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| AKD | prefix | letters | Ibeju-Lekki | Lagos | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| FKJ | prefix | letters | Ifako-Ijaiye | Lagos | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KJA | prefix | letters | Ikeja | Lagos | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KRD | prefix | letters | Ikorodu | Lagos | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KSF | prefix | letters | Kosofe | Lagos | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| AAA | prefix | letters | Lagos Island | Lagos | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| LND | prefix | letters | Lagos Mainland | Lagos | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| MUS | prefix | letters | Mushin | Lagos | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| JJJ | prefix | letters | Ojo | Lagos | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| LSD | prefix | letters | Oshodi-Isolo | Lagos | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| SMK | prefix | letters | Shomolu | Lagos | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| LSR | prefix | letters | Surulere | Lagos | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| D | suffix | letters | Ikorodu | Lagos | no | Histórico. Código de ubicación de Ikorodu en el sistema anterior a 1992, ejemplo LA 1570 D. |
| LGS | suffix | letters | Lagos Island | Lagos | no | Histórico. Grabado para la isla de Lagos en 2010. Las listas posteriores y actuales nombran AAA. |
| LBA | suffix | letters | Ojo | Lagos | no | Histórico. Grabado para Ojo en 2010. Las listas posteriores y actuales dicen YJJ. |
| SHM | suffix | letters | Shomolu | Lagos | no | Histórico. 2010 documentado para Somolu o Shomolu. Hoy SHM se refiere a Shongom en Gombe; Shomolu usa SMK. |
| AKW | prefix | letters | Akwanga | Nasarawa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| AWE | prefix | letters | Awe | Nasarawa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| DMA | prefix | letters | Doma | Nasarawa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KRV | prefix | letters | Karu | Nasarawa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KEN | prefix | letters | Keana | Nasarawa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KEF | prefix | letters | Keffi | Nasarawa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GRU | prefix | letters | Kokona | Nasarawa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| LFA | prefix | letters | Lafia | Nasarawa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| NSW | prefix | letters | Nasarawa | Nasarawa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| NEG | prefix | letters | Nasarawa Eggon | Nasarawa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| NBB | prefix | letters | Obi | Nasarawa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| NTT | prefix | letters | Toto | Nasarawa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| WAM | prefix | letters | Wamba | Nasarawa | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| PBB | suffix | letters | Obi | Nasarawa | no | Histórico. 2010 fue liderado por Plateau para Obi; Obi está ahora en Nasarawa. Las listas actuales mencionan a NBB. |
| PTT | suffix | letters | Toto | Nasarawa | no | Histórico. 2010 por debajo del nivel normal para Toto; Toto está ahora en Nasarawa. Las listas actuales llaman a NTT. |
| AGA | prefix | letters | Agaie | Niger | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| AGR | prefix | letters | Agwara | Niger | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BDA | prefix | letters | Bida | Niger | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| NBS | prefix | letters | Borgu | Niger | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| MAK | prefix | letters | Bosso | Niger | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| MNA | prefix | letters | Chanchaga | Niger | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| ENG | prefix | letters | Edati | Niger | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| LMU | prefix | letters | Gbako | Niger | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GWU | prefix | letters | Gurara | Niger | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KHA | prefix | letters | Katcha | Niger | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KNT | prefix | letters | Kontagora | Niger | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| LAP | prefix | letters | Lapai | Niger | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KUG | prefix | letters | Lavun | Niger | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| NAS | prefix | letters | Magama | Niger | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BMG | prefix | letters | Mariga | Niger | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| MSG | prefix | letters | Mashegu | Niger | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| MKW | prefix | letters | Mokwa | Niger | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| SRP | prefix | letters | Munya | Niger | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| PAK | prefix | letters | Paikoro | Niger | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KAG | prefix | letters | Rafi | Niger | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| RJA | prefix | letters | Rijau | Niger | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KUT | prefix | letters | Shiroro | Niger | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| SUL | prefix | letters | Suleja | Niger | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| WSE | prefix | letters | Tafa | Niger | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| WSH | prefix | letters | Wushishi | Niger | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. Diferentes listas de colecciones dan el código WSU para Wushishi. |
| BKY | suffix | letters | Bosso | Niger | no | Histórico. Grabado en 2010 para Bosso (Maikunkele). Las listas actuales mencionan MAK. |
| LGM | suffix | letters | Gbako | Niger | no | Histórico. 2010 para Gbako (Lemu). Las listas actuales mencionan LMU. |
| BD | prefix | letters | Bendel | Nigeria | no | Histórico. Código estatal del antiguo Bendel, ejemplo BD 6662 BB. |
| BYA | prefix | letters | Jos | Nigeria | no | Histórico. Atestiguado como Código de la ciudad de Jos a principios de la década de 1960. |
| LA | prefix | letters | Lagos | Nigeria | no | Histórico. Registrado como registro de Lagos en la década de 1950; posterior código del estado de Lagos, aproximadamente LA 1570 D. |
| ON | prefix | letters | Onitsha | Nigeria | no | Histórico. Registrado como registro de Onitsha en la década de 1940. |
| AKM | prefix | letters | Abeokuta North | Ogun | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| AAB | prefix | letters | Abeokuta South | Ogun | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| TTD | prefix | letters | Ado-Odo/Ota | Ogun | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. Diferentes listas de colección llaman al código OTA para Ado-Odo/Ota. |
| TRE | prefix | letters | Ewekoro | Ogun | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| FFF | prefix | letters | Ifo | Ogun | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GBE | prefix | letters | Ijebu East | Ogun | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| JGB | prefix | letters | Ijebu North | Ogun | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| TTN | prefix | letters | Ijebu North East | Ogun | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. Diferentes listas de recolección dan el código JNE para Ijebu North East. |
| JBD | prefix | letters | Ijebu Ode | Ogun | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KNN | prefix | letters | Ikenne | Ogun | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| MEK | prefix | letters | Imeko Afon | Ogun | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| PKA | prefix | letters | Ipokia | Ogun | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| WDE | prefix | letters | Obafemi Owode | Ogun | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| DED | prefix | letters | Odeda | Ogun | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| DGB | prefix | letters | Odogbolu | Ogun | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| ABG | prefix | letters | Ogun Waterside | Ogun | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| SRA | prefix | letters | Remo North | Ogun | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. Diferentes listas de recogida dan el código JRM para Remo Norte. |
| SGM | prefix | letters | Shagamu | Ogun | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. Diferentes listas de colecciones dan el código SMG para Shagamu. |
| AYE | prefix | letters | Yewa North | Ogun | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| LAR | prefix | letters | Yewa South | Ogun | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KAA | prefix | letters | Akoko North-East | Ondo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. Listas actuales de Ondo y la ciudad principal de Ikare: Akoko Noreste. Una lista de 2010 asigna KAA a Akoko South y Oka respectivamente. |
| ANG | prefix | letters | Akoko North-West | Ondo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| SUA | prefix | letters | Akoko South-East | Ondo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. La ciudad principal, Isua, pertenece al sureste de Akoko. Otras listas mencionan SUA para Akoko South o Akoko South-West. |
| KAK | prefix | letters | Akoko South-West | Ondo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. La ciudad principal, Oka Akoko, pertenece al suroeste de Akoko. Otras listas mencionan KAK para Akoko Noreste o Akoko Norte. |
| JTA | prefix | letters | Akure North | Ondo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. La ciudad principal, Ita Ogbolu, pertenece a Akure North. Varias listas intercambian las dos LGA de Akure. |
| AKR | prefix | letters | Akure South | Ondo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. La capital, Akure, pertenece a Akure Sur. Varias listas intercambian Akure South y Akure North. |
| GKB | prefix | letters | Ese Odo | Ondo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| WEN | prefix | letters | Idanre | Ondo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| FGB | prefix | letters | Ifedore | Ondo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GBA | prefix | letters | Ilaje | Ondo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. Ilaje, también conocido como Igbokoda o incorrectamente Ijaye en una lista. Una lista de colección de 2026 omite a Ilaje. |
| LEL | prefix | letters | Ile-Oluji/Okeigbo | Ondo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| REL | prefix | letters | Irele | Ondo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| REE | prefix | letters | Odigbo | Ondo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. Diferentes listas de colecciones dan el código REF para Odigbo. |
| KTP | prefix | letters | Okitipupa | Ondo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BDR | prefix | letters | Ondo East | Ondo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| NND | prefix | letters | Ondo West | Ondo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| FFN | prefix | letters | Ose | Ondo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| WWW | prefix | letters | Owo | Ondo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GBN | prefix | letters | Aiyedaade | Osun | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| LGB | prefix | letters | Aiyedire | Osun | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| PRN | prefix | letters | Atakunmosa East | Osun | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| SSU | prefix | letters | Atakunmosa West | Osun | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| TAN | prefix | letters | Boluwaduro | Osun | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| RGB | prefix | letters | Boripe | Osun | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| EDT | prefix | letters | Ede North | Osun | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| EDE | prefix | letters | Ede South | Osun | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| AAW | prefix | letters | Egbedore | Osun | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| EJG | prefix | letters | Ejigbo | Osun | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| FFE | prefix | letters | Ife Central | Osun | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| FEE | prefix | letters | Ife East | Osun | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| PMD | prefix | letters | Ife North | Osun | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| FTD | prefix | letters | Ife South | Osun | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| FDY | prefix | letters | Ifedayo | Osun | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KNR | prefix | letters | Ifelodun | Osun | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| LRG | prefix | letters | Ila | Osun | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| LES | prefix | letters | Ilesa East | Osun | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| LEW | prefix | letters | Ilesa West | Osun | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| RLG | prefix | letters | Irepodun | Osun | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KRE | prefix | letters | Irewole | Osun | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| APM | prefix | letters | Isokan | Osun | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| WWD | prefix | letters | Iwo | Osun | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BKN | prefix | letters | Obokun | Osun | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| DTN | prefix | letters | Odo-Otin | Osun | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BDS | prefix | letters | Ola-Oluwa | Osun | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GNN | prefix | letters | Olorunda | Osun | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| JJS | prefix | letters | Oriade | Osun | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| FNN | prefix | letters | Orolu | Osun | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| SGB | prefix | letters | Osogbo | Osun | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| LEF | suffix | letters | Ife Central | Osun | no | Histórico. 2010 para Ife Central (Ile-Ife). Listas actuales llaman a FFE. |
| JBL | prefix | letters | Afijio | Oyo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| MNY | prefix | letters | Akinyele | Oyo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| FMT | prefix | letters | Atiba | Oyo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| TDE | prefix | letters | Atisbo | Oyo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| EGB | prefix | letters | Egbeda | Oyo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BDJ | prefix | letters | Ibadan North | Oyo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| AGG | prefix | letters | Ibadan North-East | Oyo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| NRK | prefix | letters | Ibadan North-West | Oyo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. Diferentes listas de recopilación dan el código MRK para Ibadan North-West. |
| MAP | prefix | letters | Ibadan South-East | Oyo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| LUY | prefix | letters | Ibadan South-West | Oyo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| IRP | prefix | letters | Ibarapa Central | Oyo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. La capital Igbo-Ora pertenece a Ibarapa Central. Varias listas mueven los tres códigos de Ibarapa. |
| RUW | prefix | letters | Ibarapa East | Oyo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. La ciudad principal, Eruwa, pertenece al este de Ibarapa. Varias listas mueven los tres códigos de Ibarapa. |
| AYT | prefix | letters | Ibarapa North | Oyo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. El pueblo principal de Ayete pertenece a Ibarapa Norte. Varias listas mueven los tres códigos de Ibarapa. |
| DDA | prefix | letters | Ido | Oyo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KSH | prefix | letters | Irepo | Oyo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| SEY | prefix | letters | Iseyin | Oyo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| TUT | prefix | letters | Itesiwaju | Oyo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| WEL | prefix | letters | Iwajowa | Oyo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KEH | prefix | letters | Kajola | Oyo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| YNF | prefix | letters | Lagelu | Oyo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KNH | prefix | letters | Ogbomosho North | Oyo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| AME | prefix | letters | Ogbomosho South | Oyo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| AJW | prefix | letters | Ogo Oluwa | Oyo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GBY | prefix | letters | Olorunsogo | Oyo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| YRE | prefix | letters | Oluyole | Oyo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| AKN | prefix | letters | Ona Ara | Oyo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GBH | prefix | letters | Orelope | Oyo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KKY | prefix | letters | Orire | Oyo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| YYY | prefix | letters | Oyo East | Oyo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| JND | prefix | letters | Oyo West | Oyo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GMD | prefix | letters | Saki East | Oyo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| SHK | prefix | letters | Saki West | Oyo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| RSD | prefix | letters | Surulere | Oyo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GBR | prefix | letters | Ifeloju | Oyo | no | Histórico. documentado como Ifeloju (Igbo-Ora) en 2010; 2019 y 2020 siguen siendo igbo-ora. Ibarapa Norte fue creado en 1996 a partir del antiguo Ifeloju. Los directorios actuales tienen el código IRP para Igbo-Ora o Ibarapa Central. |
| SAB | suffix | letters | Ogbomosho North | Oyo | no | Histórico. 2010 para Ogbomoso Norte (Sabo). Las listas actuales mencionan KNH. |
| OY | prefix | letters | Oyo | Oyo | no | Histórico. Código de estado de Oyo en el sistema anterior a 1992, ejemplo OY 7744 YY. |
| YY | suffix | letters | Oyo | Oyo | no | Histórico. Código de ciudad de Oyo en el sistema anterior a 1992, ejemplo OY 7744 YY. |
| BLD | prefix | letters | Barkin Ladi | Plateau | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BSA | prefix | letters | Bassa | Plateau | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BKK | prefix | letters | Bokkos | Plateau | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| ANW | prefix | letters | Jos East | Plateau | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| JJN | prefix | letters | Jos North | Plateau | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BUU | prefix | letters | Jos South | Plateau | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| DNG | prefix | letters | Kanam | Plateau | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KWK | prefix | letters | Kanke | Plateau | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| LGT | prefix | letters | Langtang North | Plateau | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| MBD | prefix | letters | Langtang South | Plateau | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| MGU | prefix | letters | Mangu | Plateau | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| TNK | prefix | letters | Mikang | Plateau | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| PKN | prefix | letters | Pankshin | Plateau | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| QAP | prefix | letters | Qua'an-Pan | Plateau | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| RYM | prefix | letters | Riyom | Plateau | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| SHD | prefix | letters | Shendam | Plateau | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| WAS | prefix | letters | Wase | Plateau | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| ABU | prefix | letters | Abua-Odual | Rivers | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| AHD | prefix | letters | Ahoada East | Rivers | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KNM | prefix | letters | Ahoada West | Rivers | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| ABM | prefix | letters | Akuku Toru | Rivers | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| NDN | prefix | letters | Andoni | Rivers | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BGM | prefix | letters | Asari Toru | Rivers | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BNY | prefix | letters | Bonny | Rivers | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| DEG | prefix | letters | Degema | Rivers | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| NCH | prefix | letters | Eleme | Rivers | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| MHA | prefix | letters | Emohua | Rivers | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KHE | prefix | letters | Etche | Rivers | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KPR | prefix | letters | Gokana | Rivers | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| SKP | prefix | letters | Ikwerre | Rivers | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BRR | prefix | letters | Khana | Rivers | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| RUM | prefix | letters | Obio-Akpor | Rivers | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| RGM | prefix | letters | Ogba-Egbema-Ndoni | Rivers | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GGU | prefix | letters | Ogu-Bolo | Rivers | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KRK | prefix | letters | Okrika | Rivers | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BER | prefix | letters | Omuma | Rivers | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| PBT | prefix | letters | Opobo-Nkoro | Rivers | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| AFM | prefix | letters | Oyigbo | Rivers | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| PHC | prefix | letters | Port Harcourt | Rivers | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| SKN | prefix | letters | Tai | Rivers | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| DBU | suffix | letters | Diobu | Rivers | no | Histórico. Incluido en 2010 como distrito de aprobación de Diobu en Rivers. Diobu es un distrito de Port Harcourt, no una LGA separada. |
| BNJ | prefix | letters | Binji | Sokoto | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. Diferentes listas de colecciones dan el código BJN para Binji. |
| BDN | prefix | letters | Bodinga | Sokoto | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. Diferentes listas de recogida dan el código DBN para Bodinga. |
| DGS | prefix | letters | Dange Shuni | Sokoto | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GAD | prefix | letters | Gada | Sokoto | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GRY | prefix | letters | Goronyo | Sokoto | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BLE | prefix | letters | Gudu | Sokoto | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GWD | prefix | letters | Gwadabawa | Sokoto | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| LLA | prefix | letters | Illela | Sokoto | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| SAA | prefix | letters | Isa | Sokoto | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KBE | prefix | letters | Kebbe | Sokoto | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KWR | prefix | letters | Kware | Sokoto | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| RBA | prefix | letters | Rabah | Sokoto | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| SBN | prefix | letters | Sabon Birni | Sokoto | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| SGR | prefix | letters | Shagari | Sokoto | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| SLM | prefix | letters | Silame | Sokoto | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| SKK | prefix | letters | Sokoto North | Sokoto | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| SRZ | prefix | letters | Sokoto South | Sokoto | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| TBW | prefix | letters | Tambuwal | Sokoto | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| TGZ | prefix | letters | Tangaza | Sokoto | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| TRT | prefix | letters | Tureta | Sokoto | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| WMK | prefix | letters | Wamakko | Sokoto | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| WRN | prefix | letters | Wurno | Sokoto | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| YYB | prefix | letters | Yabo | Sokoto | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| TSW | suffix | letters | Tambuwal | Sokoto | no | Histórico. Documentado para Tambuwal en 2010. Las listas actuales dicen TBW. |
| ARD | prefix | letters | Ardo Kola | Taraba | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BAL | prefix | letters | Bali | Taraba | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| DGA | prefix | letters | Donga | Taraba | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GKA | prefix | letters | Gashaka | Taraba | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GAS | prefix | letters | Gassol | Taraba | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BBB | prefix | letters | Ibi | Taraba | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| JAL | prefix | letters | Jalingo | Taraba | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KLD | prefix | letters | Karim Lamido | Taraba | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KRM | prefix | letters | Kurmi | Taraba | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| LAU | prefix | letters | Lau | Taraba | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| SDA | prefix | letters | Sardauna | Taraba | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| TTM | prefix | letters | Takum | Taraba | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| USS | prefix | letters | Ussa | Taraba | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| WKR | prefix | letters | Wukari | Taraba | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| YRR | prefix | letters | Yorro | Taraba | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| TZG | prefix | letters | Zing | Taraba | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GBU | suffix | letters | Sardauna | Taraba | no | Histórico. Documentado para Sardauna (Gembu) en 2010. Las listas actuales llaman SDA. |
| WD | prefix | letters | Ondo | Western Region | no | Histórico. Documentado para vehículos de Ondo en la antigua Región Occidental, ejemplo WD 124. |
| GSH | prefix | letters | Bade | Yobe | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| DPH | prefix | letters | Bursari | Yobe | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| DTR | prefix | letters | Damaturu | Yobe | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| FKA | prefix | letters | Fika | Yobe | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| FUN | prefix | letters | Fune | Yobe | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GDM | prefix | letters | Geidam | Yobe | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GJB | prefix | letters | Gujba | Yobe | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GLN | prefix | letters | Gulani | Yobe | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| JAK | prefix | letters | Jakusko | Yobe | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KRS | prefix | letters | Karasuwa | Yobe | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| MCN | prefix | letters | Machina | Yobe | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| NNR | prefix | letters | Nangere | Yobe | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| NGU | prefix | letters | Nguru | Yobe | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| PKM | prefix | letters | Potiskum | Yobe | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| TMW | prefix | letters | Tarmuwa | Yobe | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| YUN | prefix | letters | Yunusari | Yobe | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| YSF | prefix | letters | Yusufari | Yobe | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| ANK | prefix | letters | Anka | Zamfara | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BKA | prefix | letters | Bakura | Zamfara | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BMJ | prefix | letters | Birnin Magaji/Kiyawa | Zamfara | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BKM | prefix | letters | Bukkuyum | Zamfara | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| BUG | prefix | letters | Bungudu | Zamfara | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GMM | prefix | letters | Gummi | Zamfara | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| GUS | prefix | letters | Gusau | Zamfara | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| KRN | prefix | letters | Kaura-Namoda | Zamfara | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| MRD | prefix | letters | Maradun | Zamfara | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| MRR | prefix | letters | Maru | Zamfara | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| SKF | prefix | letters | Shinkafi | Zamfara | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| TMA | prefix | letters | Talata-Mafara | Zamfara | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| TSF | prefix | letters | Tsafe | Zamfara | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| ZRM | prefix | letters | Zurmi | Zamfara | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. |
| STS | suffix | letters | Tsafe | Zamfara | no | Histórico. Dirigió a Sokoto para Tsafe en 2010; Tsafe está ahora en Zamfara. Las listas actuales llaman TSF. |
