# Nigeria (NG)

- Continente: África
- Registros: 838 (777 activos, 61 inactivos)
- Datos: [`NG.json`](../../data/countries/NG.json)
- Notas: [`NG.md`](../../notes/NG.md)
- Fuentes: [`NG.md`](../../sources/NG.md)

## Información adicional

# Nigeria (NG)

## Sistema actual
Desde 1992, las placas civiles llevan un código LGA de tres letras. De 1992 a 2011 figuraba al final (`AB123-CDE`, `position: suffix`). Desde el cambio de 2011, ese mismo código figura al principio (`ABC-123DE`, `position: prefix`). El estado aparece en la placa con su nombre y su lema, no como un código regional propio en el formato civil actual.

Nigeria tiene 36 estados y el Federal Capital Territory, que suman en total 768 Local Government Areas y 6 Area Councils. El conjunto de datos contiene estos 774 códigos más otros tres códigos de matriculación del FCT: RSH Karshi, RBC Rubochi y YAB Yaba. Ninguno de estos tres corresponde a uno de los seis Area Councils establecidos por ley.

`region_name` es el nombre en inglés de la LGA. `parent_region` es el estado o el Federal Capital Territory. Cuando las listas asignan el mismo código a distintas LGA, el criterio decisivo es la cabecera documentada: Agbor = Ika South, Owa-Oyibu = Ika North East, Odo Ere = Yagba West, Isanlu = Yagba East, Eruwa = Ibarapa East, Igbo-Ora = Ibarapa Central, Ayete = Ibarapa North, Akure = Akure South, Ikare = Akoko North-East, Oka Akoko = Akoko South-West, Isua = Akoko South-East.

## Listas recopilatorias divergentes
Una segunda familia de listas intercambia letras o la asignación en varias LGA. Se ha adoptado el código que recogen tanto la lista de placas de 2010 como el directorio de 2026, siempre que la cabecera concuerde. Los códigos divergentes no figuran como registros independientes:

- Orsu AWT en lugar de AWD; Bodinga DBN en lugar de BDN; Binji BJN en lugar de BNJ; Uhunmwonde HER en lugar de EHR; Gabasawa DSW en lugar de GSW; Akamkpa RAM en lugar de KAM; Ikole RLE en lugar de KLE; Malumfashi MNF en lugar de MLF; Ibadan North-West MRK en lugar de NRK; Odigbo REF en lugar de REE; Shagamu SMG en lugar de SGM; Remo North JRM en lugar de SRA; Tofa TEA en lugar de TFA; Ado-Odo/Ota OTA en lugar de TTD; Ijebu North East JNE en lugar de TTN; Wushishi WSU en lugar de WSH.
- La misma familia de listas intercambia Ika, Yagba, Akure, Akoko e Ibarapa. Ilaje no figura allí; el código GBA está documentado en otras fuentes para Ilaje o Igbokoda.

## Histórico
Los códigos LGA sustituidos de la lista de 2010 se registran con `is_active: false` cuando los directorios actuales indican otro código para la misma LGA. Cuando una lista de 2019 o 2020 aún recogía el código antiguo como prefijo actual, figura `position: prefix`; en los demás casos, `suffix`, correspondiente al sistema vigente hasta 2011.

Códigos reutilizados:
- KAT: Katsina en 2010, hoy Kaita. Katsina lleva el código KTN.
- KRF: Kurfi en Katsina en 2010, hoy Kirfi en Bauchi. Kurfi lleva el código KUF.
- SHM: Shomolu en Lagos en 2010, hoy Shongom en Gombe. Shomolu lleva el código SMK.

Antes de 1992 existían códigos regionales y municipales. Están documentados e incluidos LA Lagos, ON Onitsha, BYA Jos, WD Ondo, ENC Enugu, OY e YY para Oyo, BD y BB para Bendel y Benin City respectivamente, así como D para Ikorodu.

## No registrado
- Placas gubernamentales, militares, policiales, diplomáticas, consulares y de concesionario.
- Placas personalizadas.
- Las indicaciones BA y LA de una tabla de Wikipedia no se han adoptado como códigos civiles propios; en el formato actual, el estado figura en la placa con su nombre.

## Lagunas
- No existe una lista completa de códigos para el periodo anterior a 1992. No adoptados: OO, cuya atribución a Abuja es solo una suposición; Z, documentado solo por la foto de un vehículo en Zaria; WAC, descrito como placa de Oyo pero no identificado como código de localidad; OG…E para Ake Abeokuta, porque la letra de región y la de localidad solo están documentadas juntas; LAB, sin identificar.
- Códigos de la lista de 2010 no adoptados porque la indicación del lugar es ambigua: AED Ekpe-Atai, APB Adoni/Opobo, AUQ Uquo-Ibeno.
- La lista de 2010 asigna KAA a Oka o Akoko South y KAK a Ikare o Akoko North East. Listas posteriores de Ondo asignan KAA a Ikare y KAK a Oka. Se ha adoptado como actual la asignación posterior; un posible cambio de significado anterior no figura por separado como registro histórico.
- La asignación continuada de EKD y DWN después de 2011 solo está documentada en listas de 2020 y no en una lista oficial de sustituciones. Figuran como históricos porque los directorios de 2025 y 2026 indican AKA y SGD.
- No fue posible consultar ninguna lista oficial completa del FRSC con los códigos LGA.

## Fuentes

# Fuentes NG (consultadas en diciembre de 2026)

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
- https://deltastate.gov.ng/about-delta/

## Códigos de matrícula

| Código | Posición | Tipo | Región | Región superior | Activo | Notas |
| --- | --- | --- | --- | --- | --- | --- |
| EZA | prefix | letters | Aba North | Abia | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| ABA | prefix | letters | Aba South | Abia | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| ACH | prefix | letters | Arochukwu | Abia | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BND | prefix | letters | Bende | Abia | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KWU | prefix | letters | Ikwuano | Abia | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KPU | prefix | letters | Isiala Ngwa North | Abia | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| MBA | prefix | letters | Isiala Ngwa South | Abia | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| MBL | prefix | letters | Isuikwuato | Abia | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| NGK | prefix | letters | Obi Ngwa | Abia | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| HAF | prefix | letters | Ohafia | Abia | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| SSM | prefix | letters | Osisioma Ngwa | Abia | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GWB | prefix | letters | Ugwunagbo | Abia | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KEK | prefix | letters | Ukwa East | Abia | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KKE | prefix | letters | Ukwa West | Abia | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| UNC | prefix | letters | Umu Nneochi | Abia | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| UMA | prefix | letters | Umuahia North | Abia | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| APR | prefix | letters | Umuahia South | Abia | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| DSA | prefix | letters | Demsa | Adamawa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| FUR | prefix | letters | Fufore | Adamawa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GAN | prefix | letters | Ganye | Adamawa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GRE | prefix | letters | Girei | Adamawa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GMB | prefix | letters | Gombi | Adamawa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GUY | prefix | letters | Guyuk | Adamawa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| HNG | prefix | letters | Hong | Adamawa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| JAD | prefix | letters | Jada | Adamawa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| LMR | prefix | letters | Lamurde | Adamawa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| MDG | prefix | letters | Madagali | Adamawa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| MAH | prefix | letters | Maiha | Adamawa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| MWA | prefix | letters | Mayo-Belwa | Adamawa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| MCH | prefix | letters | Michika | Adamawa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| MUB | prefix | letters | Mubi North | Adamawa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GYL | prefix | letters | Mubi South | Adamawa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| NUM | prefix | letters | Numan | Adamawa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| SHG | prefix | letters | Shelleng | Adamawa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| SNG | prefix | letters | Song | Adamawa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| TNG | prefix | letters | Toungo | Adamawa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| JMT | prefix | letters | Yola North | Adamawa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| YLA | prefix | letters | Yola South | Adamawa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| ABK | prefix | letters | Abak | Akwa Ibom | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KRT | prefix | letters | Eastern Obolo | Akwa Ibom | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KET | prefix | letters | Eket | Akwa Ibom | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KST | prefix | letters | Esit Eket | Akwa Ibom | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| AFH | prefix | letters | Essien Udim | Akwa Ibom | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| AEE | prefix | letters | Etim Ekpo | Akwa Ibom | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| ETN | prefix | letters | Etinan | Akwa Ibom | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| PNG | prefix | letters | Ibeno | Akwa Ibom | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| NGD | prefix | letters | Ibesikpo Asutan | Akwa Ibom | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BMT | prefix | letters | Ibiono-Ibom | Akwa Ibom | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| NYA | prefix | letters | Ika | Akwa Ibom | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KKN | prefix | letters | Ikono | Akwa Ibom | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KTS | prefix | letters | Ikot Abasi | Akwa Ibom | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KTE | prefix | letters | Ikot Ekpene | Akwa Ibom | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| DRK | prefix | letters | Ini | Akwa Ibom | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| TTU | prefix | letters | Itu | Akwa Ibom | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| ENW | prefix | letters | Mbo | Akwa Ibom | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| MKP | prefix | letters | Mkpat-Enin | Akwa Ibom | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| TAI | prefix | letters | Nsit-Atai | Akwa Ibom | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| AFG | prefix | letters | Nsit-Ibom | Akwa Ibom | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KTD | prefix | letters | Nsit-Ubium | Akwa Ibom | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| NTE | prefix | letters | Obot Akara | Akwa Ibom | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KPD | prefix | letters | Okobo | Akwa Ibom | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| ABT | prefix | letters | Onna | Akwa Ibom | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| RNN | prefix | letters | Oron | Akwa Ibom | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KTM | prefix | letters | Oruk Anam | Akwa Ibom | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| EYF | prefix | letters | Udung-Uko | Akwa Ibom | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KPK | prefix | letters | Ukanafun | Akwa Ibom | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| DUU | prefix | letters | Uruan | Akwa Ibom | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| UFG | prefix | letters | Urue-Offong/Oruko | Akwa Ibom | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| UYY | prefix | letters | Uyo | Akwa Ibom | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KTK | suffix | letters | Ukanafun | Akwa Ibom | no | Histórico. Documentado para Ukanafun (Ikot Akpa Nkuk) en 2010. Las listas actuales indican KPK. |
| AGU | prefix | letters | Aguata | Anambra | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| AAH | prefix | letters | Anambra East | Anambra | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| NZM | prefix | letters | Anambra West | Anambra | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| NEN | prefix | letters | Anaocha | Anambra | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| ACA | prefix | letters | Awka North | Anambra | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| AWK | prefix | letters | Awka South | Anambra | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| NKK | prefix | letters | Ayamelum | Anambra | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KPP | prefix | letters | Dunukofia | Anambra | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| ZBL | prefix | letters | Ekwusigo | Anambra | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GDD | prefix | letters | Idemili North | Anambra | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| JJT | prefix | letters | Idemili South | Anambra | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| HAL | prefix | letters | Ihiala | Anambra | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| ABN | prefix | letters | Njikoka | Anambra | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| NNE | prefix | letters | Nnewi North | Anambra | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| UKP | prefix | letters | Nnewi South | Anambra | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| ATN | prefix | letters | Ogbaru | Anambra | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| NSH | prefix | letters | Onitsha North | Anambra | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| FGG | prefix | letters | Onitsha South | Anambra | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| AJL | prefix | letters | Orumba North | Anambra | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| UMZ | prefix | letters | Orumba South | Anambra | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| HTE | prefix | letters | Oyi | Anambra | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| ANU | suffix | letters | Nnewi South | Anambra | no | Histórico. Documentado para Nnewi South (Ukpor) en 2010. Las listas actuales indican UKP. |
| ALK | prefix | letters | Alkaleri | Bauchi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BAU | prefix | letters | Bauchi | Bauchi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BGR | prefix | letters | Bogoro | Bauchi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| DBM | prefix | letters | Damban | Bauchi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| DRZ | prefix | letters | Darazo | Bauchi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| DAS | prefix | letters | Dass | Bauchi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GAM | prefix | letters | Gamawa | Bauchi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GJW | prefix | letters | Ganjuwa | Bauchi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GYD | prefix | letters | Giade | Bauchi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| TSG | prefix | letters | Itas/Gadau | Bauchi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| JMA | prefix | letters | Jama'are | Bauchi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KTG | prefix | letters | Katagum | Bauchi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KRF | prefix | letters | Kirfi | Bauchi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. Hoy Kirfi en Bauchi. Una lista de 2010 asigna KRF a Kurfi en Katsina; Kurfi lleva hoy el código KUF. |
| MSA | prefix | letters | Misau | Bauchi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| NNG | prefix | letters | Ningi | Bauchi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| SHR | prefix | letters | Shira | Bauchi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| TFB | prefix | letters | Tafawa Balewa | Bauchi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| TRR | prefix | letters | Toro | Bauchi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| WRJ | prefix | letters | Warji | Bauchi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| ZAK | prefix | letters | Zaki | Bauchi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KFM | suffix | letters | Ganjuwa | Bauchi | no | Histórico. Documentado para Ganjuwa (Kafin Madaki) en 2010. Las listas actuales indican GJW. |
| KGA | suffix | letters | Katagum | Bauchi | no | Histórico. Documentado para Katagum (Azare) en 2010. Las listas actuales indican KTG. |
| YAN | suffix | letters | Shira | Bauchi | no | Histórico. Documentado para Shira (Yana) en 2010. Las listas actuales indican SHR. |
| BRS | prefix | letters | Brass | Bayelsa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KMR | prefix | letters | Ekeremor | Bayelsa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KMK | prefix | letters | Kolokuma/Opokuma | Bayelsa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| NEM | prefix | letters | Nembe | Bayelsa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GBB | prefix | letters | Ogbia | Bayelsa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| SAG | prefix | letters | Sagbama | Bayelsa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| SPR | prefix | letters | Southern Ijaw | Bayelsa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| YEN | prefix | letters | Yenagoa | Bayelsa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BB | suffix | letters | Benin City | Bendel | no | Histórico. Código de ciudad de Benin City en el antiguo Bendel, por ejemplo BD 6662 BB. |
| GMU | prefix | letters | Ado | Benue | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GTU | prefix | letters | Agatu | Benue | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GKP | prefix | letters | Apa | Benue | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BKB | prefix | letters | Buruku | Benue | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GBK | prefix | letters | Gboko | Benue | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| YGJ | prefix | letters | Guma | Benue | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| ALD | prefix | letters | Gwer East | Benue | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| NAK | prefix | letters | Gwer West | Benue | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KAL | prefix | letters | Katsina-Ala | Benue | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| TSE | prefix | letters | Konshisha | Benue | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| WDP | prefix | letters | Kwande | Benue | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GBG | prefix | letters | Logo | Benue | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| MKD | prefix | letters | Makurdi | Benue | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BRT | prefix | letters | Obi | Benue | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BGT | prefix | letters | Ogbadibo | Benue | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| DKP | prefix | letters | Ohimini | Benue | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| JUX | prefix | letters | Oju | Benue | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| PKG | prefix | letters | Okpokwu | Benue | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| TKP | prefix | letters | Otukpo | Benue | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| WNN | prefix | letters | Tarka | Benue | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| UKM | prefix | letters | Ukum | Benue | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| SEL | prefix | letters | Ushongo | Benue | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| VDY | prefix | letters | Vandeikya | Benue | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| ADM | prefix | letters | Abadam | Borno | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| ASU | prefix | letters | Askira/Uba | Borno | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BAM | prefix | letters | Bama | Borno | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BAY | prefix | letters | Bayo | Borno | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BBU | prefix | letters | Biu | Borno | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| CBK | prefix | letters | Chibok | Borno | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| DAM | prefix | letters | Damboa | Borno | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| DKW | prefix | letters | Dikwa | Borno | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GUB | prefix | letters | Gubio | Borno | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GZM | prefix | letters | Guzamala | Borno | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GZA | prefix | letters | Gwoza | Borno | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| HWL | prefix | letters | Hawul | Borno | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| JRE | prefix | letters | Jere | Borno | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KGG | prefix | letters | Kaga | Borno | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KBG | prefix | letters | Kala/Balge | Borno | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KDG | prefix | letters | Konduga | Borno | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KWA | prefix | letters | Kukawa | Borno | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KWY | prefix | letters | Kwaya Kusar | Borno | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| MAF | prefix | letters | Mafa | Borno | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| MGM | prefix | letters | Magumeri | Borno | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| MAG | prefix | letters | Maiduguri | Borno | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| MAR | prefix | letters | Marte | Borno | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| MBR | prefix | letters | Mobbar | Borno | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| MNG | prefix | letters | Monguno | Borno | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| NGL | prefix | letters | Ngala | Borno | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| NGZ | prefix | letters | Nganzai | Borno | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| SHN | prefix | letters | Shani | Borno | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| ASK | suffix | letters | Askira/Uba | Borno | no | Histórico. Documentado para Askira/Uba en 2010. Las listas actuales indican ASU. |
| TGD | prefix | letters | Abi | Cross River | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KAM | prefix | letters | Akamkpa | Cross River | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. Listas recopilatorias divergentes indican el código RAM para Akamkpa. |
| KTA | prefix | letters | Akpabuyo | Cross River | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BKS | prefix | letters | Bakassi | Cross River | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| ABE | prefix | letters | Bekwarra | Cross River | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| AKP | prefix | letters | Biase | Cross River | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BJE | prefix | letters | Boki | Cross River | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| CAL | prefix | letters | Calabar Municipal | Cross River | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| ANA | prefix | letters | Calabar South | Cross River | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| EFE | prefix | letters | Etung | Cross River | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KMM | prefix | letters | Ikom | Cross River | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BNS | prefix | letters | Obanliku | Cross River | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BRA | prefix | letters | Obubra | Cross River | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| UDU | prefix | letters | Obudu | Cross River | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| DUK | prefix | letters | Odukpani | Cross River | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GGJ | prefix | letters | Ogoja | Cross River | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GEP | prefix | letters | Yakurr | Cross River | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| CKK | prefix | letters | Yala | Cross River | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| SLK | prefix | letters | Aniocha North | Delta | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GWK | prefix | letters | Aniocha South | Delta | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BMA | prefix | letters | Bomadi | Delta | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BUR | prefix | letters | Burutu | Delta | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| SKL | prefix | letters | Ethiope East | Delta | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GRA | prefix | letters | Ethiope West | Delta | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| AYB | prefix | letters | Ika North East | Delta | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. La cabecera, Owa-Oyibu, pertenece a Ika North East. Varias listas intercambian las dos LGA de Ika. |
| AGB | prefix | letters | Ika South | Delta | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. La cabecera, Agbor, pertenece a Ika South. Varias listas intercambian Ika South e Ika North East. |
| DSZ | prefix | letters | Isoko North | Delta | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| LEH | prefix | letters | Isoko South | Delta | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| ABH | prefix | letters | Ndokwa East | Delta | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KWC | prefix | letters | Ndokwa West | Delta | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KPE | prefix | letters | Okpe | Delta | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| AKU | prefix | letters | Oshimili North | Delta | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| ASB | prefix | letters | Oshimili South | Delta | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| PTN | prefix | letters | Patani | Delta | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| SAP | prefix | letters | Sapele | Delta | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| ALA | prefix | letters | Udu | Delta | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| UGH | prefix | letters | Ughelli North | Delta | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| JRT | prefix | letters | Ughelli South | Delta | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BKW | prefix | letters | Ukwuani | Delta | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| EFR | prefix | letters | Uvwie | Delta | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KLK | prefix | letters | Warri North | Delta | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| WWR | prefix | letters | Warri South | Delta | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GBJ | prefix | letters | Warri South West | Delta | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| DET | prefix | letters | Ethiope West | Delta | no | Histórico. Documentado en 2010 y 2020 para Ethiope West (Oghara). Las listas actuales indican GRA. |
| DNB | prefix | letters | Ika North East | Delta | no | Histórico. Documentado en 2010 y 2020 para Ika North East (Owa-Oyibu). Las listas actuales indican AYB. |
| WAR | suffix | letters | Warri South | Delta | no | Histórico. Documentado para Warri South en 2010. Las listas actuales indican WWR. |
| ENC | prefix | letters | Enugu | Centro-Este | no | Histórico. Documentado para vehículos de Enugu en la antigua East Central Region, por ejemplo ENC 162. |
| AKL | prefix | letters | Abakaliki | Ebonyi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| AFK | prefix | letters | Afikpo North | Ebonyi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| EDA | prefix | letters | Afikpo South | Ebonyi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| UGB | prefix | letters | Ebonyi | Ebonyi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| EBJ | prefix | letters | Ezza North | Ebonyi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| NKE | prefix | letters | Ezza South | Ebonyi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| CHR | prefix | letters | Ikwo | Ebonyi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| ZLL | prefix | letters | Ishielu | Ebonyi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| SKA | prefix | letters | Ivo | Ebonyi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BKL | prefix | letters | Izzi | Ebonyi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BZR | prefix | letters | Ohaozara | Ebonyi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| HKW | prefix | letters | Ohaukwu | Ebonyi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| NCA | prefix | letters | Onicha | Ebonyi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GAR | prefix | letters | Akoko-Edo | Edo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| USL | prefix | letters | Egor | Edo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| RRU | prefix | letters | Esan Central | Edo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| URM | prefix | letters | Esan North-East | Edo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| UBJ | prefix | letters | Esan South-East | Edo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| EKP | prefix | letters | Esan West | Edo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| FUG | prefix | letters | Etsako Central | Edo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| AGD | prefix | letters | Etsako East | Edo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| AUC | prefix | letters | Etsako West | Edo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GUE | prefix | letters | Igueben | Edo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| DGE | prefix | letters | Ikpoba Okha | Edo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BEN | prefix | letters | Oredo | Edo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| ABD | prefix | letters | Orhionmwon | Edo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| AKA | prefix | letters | Ovia North-East | Edo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GBZ | prefix | letters | Ovia South-West | Edo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| AFZ | prefix | letters | Owan East | Edo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| SGD | prefix | letters | Owan West | Edo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| EHR | prefix | letters | Uhunmwonde | Edo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. Listas recopilatorias divergentes indican el código HER para Uhunmwonde. |
| EKD | prefix | letters | Ovia North-East | Edo | no | Histórico. Documentado en 2010 y 2020 pour Ovia North-East (Okada). Las listas actuales indican AKA. |
| DWN | prefix | letters | Owan West | Edo | no | Histórico. Documentado en 2010 y 2020 para Owan West (Sabongida Ora). Las listas actuales indican SGD. |
| ADK | prefix | letters | Ado Ekiti | Ekiti | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| EFY | prefix | letters | Efon | Ekiti | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| MUE | prefix | letters | Ekiti East | Ekiti | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| LAW | prefix | letters | Ekiti South-West | Ekiti | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| AMK | prefix | letters | Ekiti West | Ekiti | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| EMR | prefix | letters | Emure | Ekiti | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| DEA | prefix | letters | Gbonyin | Ekiti | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| DEK | prefix | letters | Ido Osi | Ekiti | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| JER | prefix | letters | Ijero | Ekiti | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KER | prefix | letters | Ikere | Ekiti | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KLE | prefix | letters | Ikole | Ekiti | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. Listas recopilatorias divergentes indican el código RLE para Ikole. |
| YEK | prefix | letters | Ilejemeje | Ekiti | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GED | prefix | letters | Irepodun/Ifelodun | Ekiti | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| SSE | prefix | letters | Ise/Orun | Ekiti | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| TUN | prefix | letters | Moba | Ekiti | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| YEE | prefix | letters | Oye | Ekiti | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| NDM | suffix | letters | Ekiti East | Ekiti | no | Histórico. En 2010 figuraba bajo Ondo para Ekiti East (Omuo-Ekiti); Ekiti East se encuentra hoy en Ekiti. Las listas actuales indican MUE. |
| DBR | prefix | letters | Aninri | Enugu | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| AWG | prefix | letters | Awgu | Enugu | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| NKW | prefix | letters | Enugu East | Enugu | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| ENU | prefix | letters | Enugu North | Enugu | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| UWN | prefix | letters | Enugu South | Enugu | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| AGW | prefix | letters | Ezeagu | Enugu | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GBD | prefix | letters | Igbo Etiti | Enugu | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| ENZ | prefix | letters | Igbo Eze North | Enugu | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BBG | prefix | letters | Igbo Eze South | Enugu | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KEM | prefix | letters | Isi Uzo | Enugu | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| MGL | prefix | letters | Nkanu East | Enugu | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| AGN | prefix | letters | Nkanu West | Enugu | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| NSK | prefix | letters | Nsukka | Enugu | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| JRV | prefix | letters | Oji River | Enugu | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BLF | prefix | letters | Udenu | Enugu | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| UDD | prefix | letters | Udi | Enugu | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| UMU | prefix | letters | Uzo-Uwani | Enugu | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| ABJ | prefix | letters | Abaji | Territorio de la Capital Federal | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| ABC | prefix | letters | Abuja Municipal Area Council | Territorio de la Capital Federal | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BWR | prefix | letters | Bwari | Territorio de la Capital Federal | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GWA | prefix | letters | Gwagwalada | Territorio de la Capital Federal | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| RSH | prefix | letters | Karshi | Territorio de la Capital Federal | sí | Oficina de matriculación en el Federal Capital Territory; no es uno de los seis Area Councils. Prefijo desde 2011; al final en 1992–2011. |
| KUJ | prefix | letters | Kuje | Territorio de la Capital Federal | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KWL | prefix | letters | Kwali | Territorio de la Capital Federal | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| RBC | prefix | letters | Rubochi | Territorio de la Capital Federal | sí | Oficina de matriculación en el Federal Capital Territory; no es uno de los seis Area Councils. Prefijo desde 2011; al final en 1992–2011. |
| YAB | prefix | letters | Yaba | Territorio de la Capital Federal | sí | Oficina de matriculación en el Federal Capital Territory; no es uno de los seis Area Councils. Prefijo desde 2011; al final en 1992–2011. |
| AKK | prefix | letters | Akko | Gombe | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BLG | prefix | letters | Balanga | Gombe | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BLR | prefix | letters | Billiri | Gombe | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| DKU | prefix | letters | Dukku | Gombe | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| FKY | prefix | letters | Funakaye | Gombe | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GME | prefix | letters | Gombe | Gombe | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KLT | prefix | letters | Kaltungo | Gombe | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KWM | prefix | letters | Kwami | Gombe | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| NFD | prefix | letters | Nafada | Gombe | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| SHM | prefix | letters | Shongom | Gombe | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. Hoy Shongom en Gombe. Una lista de 2010 asigna SHM a Somolu en Lagos; Somolu lleva hoy el código SMK. |
| YDB | prefix | letters | Yamaltu/Deba | Gombe | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BTA | suffix | letters | Balanga | Gombe | no | Histórico. En 2010 figuraba bajo Bauchi para Balanga (Talasse); Balanga se encuentra hoy en Gombe. Las listas actuales indican BLG. |
| NFB | suffix | letters | Nafada | Gombe | no | Histórico. En 2010 figuraba bajo Bauchi para Nafada (Bajoga); Nafada se encuentra hoy en Gombe. Las listas actuales indican NFD. |
| ABB | prefix | letters | Aboh Mbaise | Imo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| AFR | prefix | letters | Ahiazu Mbaise | Imo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| EHM | prefix | letters | Ehime Mbano | Imo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| ETU | prefix | letters | Ezinihitte | Imo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| URU | prefix | letters | Ideato North | Imo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| DFB | prefix | letters | Ideato South | Imo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| EKE | prefix | letters | Ihitte/Uboma | Imo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KED | prefix | letters | Ikeduru | Imo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| UML | prefix | letters | Isiala Mbano | Imo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| UMD | prefix | letters | Isu | Imo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| NWA | prefix | letters | Mbaitoli | Imo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| NGN | prefix | letters | Ngor Okpala | Imo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| UMK | prefix | letters | Njaba | Imo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| NKR | prefix | letters | Nkwerre | Imo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| AMG | prefix | letters | Nwangele | Imo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| TTK | prefix | letters | Obowo | Imo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GUA | prefix | letters | Oguta | Imo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| EBM | prefix | letters | Ohaji/Egbema | Imo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KGE | prefix | letters | Okigwe | Imo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KWE | prefix | letters | Onuimo | Imo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| RLU | prefix | letters | Orlu | Imo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| AWD | prefix | letters | Orsu | Imo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. Listas recopilatorias divergentes indican el código AWT para Orsu. |
| MMA | prefix | letters | Oru East | Imo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| NGB | prefix | letters | Oru West | Imo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| WER | prefix | letters | Owerri Municipal | Imo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| RRT | prefix | letters | Owerri North | Imo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| UMG | prefix | letters | Owerri West | Imo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KGF | prefix | letters | Okigwe | Imo | no | Histórico. Documentado en 2010 y 2019 para Okigwe. Las listas actuales indican KGE. |
| MGD | prefix | letters | Oru | Imo | no | Histórico. Documentado en 2010 y 2019 para el antiguo Oru (Mgbidi). Oru está hoy dividido en Oru East y Oru West. |
| AUY | prefix | letters | Auyo | Jigawa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BBR | prefix | letters | Babura | Jigawa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BKD | prefix | letters | Birnin Kudu | Jigawa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BNW | prefix | letters | Birniwa | Jigawa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BUJ | prefix | letters | Buji | Jigawa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| DUT | prefix | letters | Dutse | Jigawa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GGW | prefix | letters | Gagarawa | Jigawa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GRK | prefix | letters | Garki | Jigawa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GML | prefix | letters | Gumel | Jigawa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GRR | prefix | letters | Guri | Jigawa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GRM | prefix | letters | Gwaram | Jigawa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GWW | prefix | letters | Gwiwa | Jigawa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| HJA | prefix | letters | Hadejia | Jigawa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| JHN | prefix | letters | Jahun | Jigawa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KHS | prefix | letters | Kafin Hausa | Jigawa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KGM | prefix | letters | Kaugama | Jigawa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KZR | prefix | letters | Kazaure | Jigawa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KKM | prefix | letters | Kiri Kasama | Jigawa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KYW | prefix | letters | Kiyawa | Jigawa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| MGR | prefix | letters | Maigatari | Jigawa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| MMR | prefix | letters | Malam Madori | Jigawa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| MGA | prefix | letters | Miga | Jigawa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| RNG | prefix | letters | Ringim | Jigawa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| RRN | prefix | letters | Roni | Jigawa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| STK | prefix | letters | Sule Tankarkar | Jigawa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| TAR | prefix | letters | Taura | Jigawa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| YKS | prefix | letters | Yankwashi | Jigawa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BMW | suffix | letters | Birniwa | Jigawa | no | Histórico. Documentado para Birniwa en 2010. Las listas actuales indican BNW. |
| DTU | suffix | letters | Dutse | Jigawa | no | Histórico. Documentado para Dutse en 2010. Las listas actuales indican DUT. |
| WWA | suffix | letters | Gwiwa | Jigawa | no | Histórico. Documentado para Gwiwa en 2010. Las listas actuales indican GWW. |
| RNM | suffix | letters | Ringim | Jigawa | no | Histórico. Documentado para Ringim en 2010. Las listas actuales indican RNG. |
| RNJ | suffix | letters | Roni | Jigawa | no | Histórico. Documentado para Roni en 2010. Las listas actuales indican RRN. |
| BNG | prefix | letters | Birnin Gwari | Kaduna | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KJM | prefix | letters | Chikun | Kaduna | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GKW | prefix | letters | Giwa | Kaduna | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| TRK | prefix | letters | Igabi | Kaduna | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KAR | prefix | letters | Ikara | Kaduna | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KWB | prefix | letters | Jaba | Kaduna | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KAF | prefix | letters | Jema'a | Kaduna | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KCH | prefix | letters | Kachia | Kaduna | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| DKA | prefix | letters | Kaduna North | Kaduna | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| MKA | prefix | letters | Kaduna South | Kaduna | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KGK | prefix | letters | Kagarko | Kaduna | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KJR | prefix | letters | Kajuru | Kaduna | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KRA | prefix | letters | Kaura | Kaduna | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KRU | prefix | letters | Kauru | Kaduna | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| ANC | prefix | letters | Kubau | Kaduna | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| HKY | prefix | letters | Kudan | Kaduna | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| SNK | prefix | letters | Lere | Kaduna | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| MKR | prefix | letters | Makarfi | Kaduna | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| SBG | prefix | letters | Sabon Gari | Kaduna | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GWT | prefix | letters | Sanga | Kaduna | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| MGN | prefix | letters | Soba | Kaduna | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| ZKW | prefix | letters | Zangon Kataf | Kaduna | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| ZAR | prefix | letters | Zaria | Kaduna | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| AJG | prefix | letters | Ajingi | Kano | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| ABS | prefix | letters | Albasu | Kano | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BGW | prefix | letters | Bagwai | Kano | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BBJ | prefix | letters | Bebeji | Kano | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BCH | prefix | letters | Bichi | Kano | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BNK | prefix | letters | Bunkure | Kano | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| DAL | prefix | letters | Dala | Kano | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| DBT | prefix | letters | Dambatta | Kano | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| DKD | prefix | letters | Dawakin Kudu | Kano | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| DTF | prefix | letters | Dawakin Tofa | Kano | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| DGW | prefix | letters | Doguwa | Kano | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| FGE | prefix | letters | Fagge | Kano | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GSW | prefix | letters | Gabasawa | Kano | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. Listas recopilatorias divergentes indican el código DSW para Gabasawa. |
| GAK | prefix | letters | Garko | Kano | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GNM | prefix | letters | Garun Mallam | Kano | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GYA | prefix | letters | Gaya | Kano | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GZW | prefix | letters | Gezawa | Kano | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GWL | prefix | letters | Gwale | Kano | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GRZ | prefix | letters | Gwarzo | Kano | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KBK | prefix | letters | Kabo | Kano | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KMC | prefix | letters | Kano Municipal | Kano | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KRY | prefix | letters | Karaye | Kano | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KBY | prefix | letters | Kibiya | Kano | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KKU | prefix | letters | Kiru | Kano | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KBT | prefix | letters | Kumbotso | Kano | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KNC | prefix | letters | Kunchi | Kano | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KUR | prefix | letters | Kura | Kano | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| MDB | prefix | letters | Madobi | Kano | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| MKK | prefix | letters | Makoda | Kano | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| MJB | prefix | letters | Minjibir | Kano | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| NSR | prefix | letters | Nasarawa | Kano | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| RAN | prefix | letters | Rano | Kano | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| RMG | prefix | letters | Rimin Gado | Kano | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| RGG | prefix | letters | Rogo | Kano | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| SNN | prefix | letters | Shanono | Kano | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| SML | prefix | letters | Sumaila | Kano | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| TAK | prefix | letters | Takai | Kano | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| TRN | prefix | letters | Tarauni | Kano | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| TFA | prefix | letters | Tofa | Kano | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. Listas recopilatorias divergentes indican el código TEA para Tofa. |
| TYW | prefix | letters | Tsanyawa | Kano | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| TWD | prefix | letters | Tudun Wada | Kano | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| UGG | prefix | letters | Ungogo | Kano | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| WRA | prefix | letters | Warawa | Kano | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| WDL | prefix | letters | Wudil | Kano | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| DTA | suffix | letters | Dambatta | Kano | no | Histórico. Documentado para Dambatta en 2010. Las listas actuales indican DBT. |
| KYR | suffix | letters | Karaye | Kano | no | Histórico. Documentado para Karaye en 2010. Las listas actuales indican KRY. |
| BKR | prefix | letters | Bakori | Katsina | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BAT | prefix | letters | Batagarawa | Katsina | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BTR | prefix | letters | Batsari | Katsina | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BRE | prefix | letters | Baure | Katsina | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BDW | prefix | letters | Bindawa | Katsina | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| CRC | prefix | letters | Charanchi | Katsina | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| DMS | prefix | letters | Dan Musa | Katsina | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| DDM | prefix | letters | Dandume | Katsina | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| DJA | prefix | letters | Danja | Katsina | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| DRA | prefix | letters | Daura | Katsina | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| DTS | prefix | letters | Dutsi | Katsina | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| DTM | prefix | letters | Dutsin-Ma | Katsina | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| FSK | prefix | letters | Faskari | Katsina | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| FTA | prefix | letters | Funtua | Katsina | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| NGW | prefix | letters | Ingawa | Katsina | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| JBY | prefix | letters | Jibia | Katsina | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KFR | prefix | letters | Kafur | Katsina | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KAT | prefix | letters | Kaita | Katsina | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. Hoy Kaita. Una lista de 2010 todavía asigna KAT a Katsina; Katsina lleva hoy el código KTN. |
| KKR | prefix | letters | Kankara | Katsina | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KNK | prefix | letters | Kankia | Katsina | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KTN | prefix | letters | Katsina | Katsina | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KUF | prefix | letters | Kurfi | Katsina | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KSD | prefix | letters | Kusada | Katsina | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| MDW | prefix | letters | Mai'Adua | Katsina | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| MLF | prefix | letters | Malumfashi | Katsina | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. Listas recopilatorias divergentes indican el código MNF para Malumfashi. |
| MAN | prefix | letters | Mani | Katsina | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| MSH | prefix | letters | Mashi | Katsina | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| MTZ | prefix | letters | Matazu | Katsina | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| MSW | prefix | letters | Musawa | Katsina | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| RMY | prefix | letters | Rimi | Katsina | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| SBA | prefix | letters | Sabuwa | Katsina | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| SFN | prefix | letters | Safana | Katsina | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| SDM | prefix | letters | Sandamu | Katsina | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| ZNG | prefix | letters | Zango | Katsina | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BSR | suffix | letters | Batsari | Katsina | no | Histórico. Documentado para Batsari en 2010. Las listas actuales indican BTR. |
| DNJ | suffix | letters | Danja | Katsina | no | Histórico. Documentado para Danja en 2010. Las listas actuales indican DJA. |
| DSM | suffix | letters | Dutsin-Ma | Katsina | no | Histórico. Documentado para Dutsin Ma en 2010. Las listas actuales indican DTM. |
| KTB | suffix | letters | Kaita | Katsina | no | Histórico. Documentado para Kaita en 2010. Las listas actuales indican KAT; en 2010, KAT todavía designaba a Katsina. |
| KAT | suffix | letters | Katsina | Katsina | no | Histórico. Documentado para Katsina en 2010. Hoy KAT designa a Kaita; Katsina lleva el código KTN. |
| KRF | suffix | letters | Kurfi | Katsina | no | Histórico. Documentado para Kurfi (Kufi) en 2010. Hoy KRF designa a Kirfi en Bauchi; Kurfi lleva el código KUF. |
| MAZ | suffix | letters | Matazu | Katsina | no | Histórico. Documentado para Matazu en 2010. Las listas actuales indican MTZ. |
| RRM | suffix | letters | Rimi | Katsina | no | Histórico. Documentado para Rimi en 2010. Las listas actuales indican RMY. |
| ZAN | suffix | letters | Zango | Katsina | no | Histórico. Documentado para Zango en 2010. Las listas actuales indican ZNG. |
| ALR | prefix | letters | Aleiro | Kebbi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KGW | prefix | letters | Arewa-Dandi | Kebbi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| ARG | prefix | letters | Argungu | Kebbi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| AUG | prefix | letters | Augie | Kebbi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BGD | prefix | letters | Bagudo | Kebbi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BRK | prefix | letters | Birnin Kebbi | Kebbi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BNZ | prefix | letters | Bunza | Kebbi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KMB | prefix | letters | Dandi | Kebbi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| MHT | prefix | letters | Fakai | Kebbi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GWN | prefix | letters | Gwandu | Kebbi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| JEG | prefix | letters | Jega | Kebbi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KLG | prefix | letters | Kalgo | Kebbi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BES | prefix | letters | Koko/Besse | Kebbi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| MYM | prefix | letters | Maiyama | Kebbi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| WRR | prefix | letters | Ngaski | Kebbi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| DRD | prefix | letters | Sakaba | Kebbi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| SNA | prefix | letters | Shanga | Kebbi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| DKG | prefix | letters | Suru | Kebbi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| RBH | prefix | letters | Wasagu/Danko | Kebbi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| YLW | prefix | letters | Yauri | Kebbi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| ZUR | prefix | letters | Zuru | Kebbi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| SKB | suffix | letters | Sakaba | Kebbi | no | Histórico. Documentado para Sakaba en 2010. Las listas actuales indican DRD. |
| DAV | prefix | letters | Adavi | Kogi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| AJA | prefix | letters | Ajaokuta | Kogi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KPA | prefix | letters | Ankpa | Kogi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BAS | prefix | letters | Bassa | Kogi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KNA | prefix | letters | Dekina | Kogi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| NDG | prefix | letters | Ibaji | Kogi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| DAH | prefix | letters | Idah | Kogi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| AJK | prefix | letters | Igalamela-Odolu | Kogi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| JMU | prefix | letters | Ijumu | Kogi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KAB | prefix | letters | Kabba/Bunu | Kogi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KKF | prefix | letters | Kogi | Kogi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| LKJ | prefix | letters | Lokoja | Kogi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| MPA | prefix | letters | Mopa-Muro | Kogi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KFU | prefix | letters | Ofu | Kogi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KPF | prefix | letters | Ogori/Magongo | Kogi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KKH | prefix | letters | Okehi | Kogi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KNE | prefix | letters | Okene | Kogi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| LAM | prefix | letters | Olamaboro | Kogi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BJK | prefix | letters | Omala | Kogi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| SAN | prefix | letters | Yagba East | Kogi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. La cabecera, Isanlu, pertenece a Yagba East. Varias listas intercambian las dos LGA de Yagba. |
| ERE | prefix | letters | Yagba West | Kogi | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. La cabecera, Odo Ere, pertenece a Yagba West. Varias listas intercambian Yagba West y Yagba East. |
| GMN | suffix | letters | Adavi | Kogi | no | Histórico. Documentado para Adavi (Ogaminana) en 2010. Las listas actuales indican DAV. |
| DKN | suffix | letters | Dekina | Kogi | no | Histórico. Documentado para Dekina en 2010. Las listas actuales indican KNA. |
| YAR | suffix | letters | Ijumu | Kogi | no | Histórico. Documentado para Ijumu (Iyara) en 2010. Las listas actuales indican JMU. |
| KHK | suffix | letters | Okehi | Kogi | no | Histórico. Documentado para Okehi (Obangede) en 2010. Las listas actuales indican KKH. |
| AFN | prefix | letters | Asa | Kwara | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KSB | prefix | letters | Baruten | Kwara | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| LAF | prefix | letters | Edu | Kwara | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| ARP | prefix | letters | Ekiti | Kwara | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| SHA | prefix | letters | Ifelodun | Kwara | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KEY | prefix | letters | Ilorin East | Kwara | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| FUF | prefix | letters | Ilorin South | Kwara | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| LRN | prefix | letters | Ilorin West | Kwara | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| MUN | prefix | letters | Irepodun | Kwara | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| WSN | prefix | letters | Isin | Kwara | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KMA | prefix | letters | Kaiama | Kwara | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BDU | prefix | letters | Moro | Kwara | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| FFA | prefix | letters | Offa | Kwara | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| LFF | prefix | letters | Oke Ero | Kwara | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| LEM | prefix | letters | Oyun | Kwara | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| PTG | prefix | letters | Pategi | Kwara | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GGE | prefix | letters | Agege | Lagos | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| AGL | prefix | letters | Ajeromi-Ifelodun | Lagos | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KTU | prefix | letters | Alimosho | Lagos | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| FST | prefix | letters | Amuwo-Odofin | Lagos | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| APP | prefix | letters | Apapa | Lagos | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BDG | prefix | letters | Badagry | Lagos | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| EPE | prefix | letters | Epe | Lagos | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| EKY | prefix | letters | Eti-Osa | Lagos | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| AKD | prefix | letters | Ibeju-Lekki | Lagos | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| FKJ | prefix | letters | Ifako-Ijaiye | Lagos | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KJA | prefix | letters | Ikeja | Lagos | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KRD | prefix | letters | Ikorodu | Lagos | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KSF | prefix | letters | Kosofe | Lagos | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| AAA | prefix | letters | Lagos Island | Lagos | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| LND | prefix | letters | Lagos Mainland | Lagos | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| MUS | prefix | letters | Mushin | Lagos | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| JJJ | prefix | letters | Ojo | Lagos | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| LSD | prefix | letters | Oshodi-Isolo | Lagos | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| SMK | prefix | letters | Shomolu | Lagos | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| LSR | prefix | letters | Surulere | Lagos | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| D | suffix | letters | Ikorodu | Lagos | no | Histórico. Código de localidad de Ikorodu en el sistema anterior a 1992, por ejemplo LA 1570 D. |
| LGS | suffix | letters | Lagos Island | Lagos | no | Histórico. Documentado para Lagos Island en 2010. Las listas posteriores y actuales indican AAA. |
| LBA | suffix | letters | Ojo | Lagos | no | Histórico. Documentado para Ojo en 2010. Las listas posteriores y actuales indican JJJ. |
| SHM | suffix | letters | Shomolu | Lagos | no | Histórico. Documentado para Somolu o Shomolu en 2010. Hoy SHM designa a Shongom en Gombe; Shomolu lleva el código SMK. |
| AKW | prefix | letters | Akwanga | Nasarawa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| AWE | prefix | letters | Awe | Nasarawa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| DMA | prefix | letters | Doma | Nasarawa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KRV | prefix | letters | Karu | Nasarawa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KEN | prefix | letters | Keana | Nasarawa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KEF | prefix | letters | Keffi | Nasarawa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GRU | prefix | letters | Kokona | Nasarawa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| LFA | prefix | letters | Lafia | Nasarawa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| NSW | prefix | letters | Nasarawa | Nasarawa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| NEG | prefix | letters | Nasarawa Eggon | Nasarawa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| NBB | prefix | letters | Obi | Nasarawa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| NTT | prefix | letters | Toto | Nasarawa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| WAM | prefix | letters | Wamba | Nasarawa | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| PBB | suffix | letters | Obi | Nasarawa | no | Histórico. En 2010 figuraba bajo Plateau para Obi; Obi se encuentra hoy en Nasarawa. Las listas actuales indican NBB. |
| PTT | suffix | letters | Toto | Nasarawa | no | Histórico. En 2010 figuraba bajo Plateau para Toto; Toto se encuentra hoy en Nasarawa. Las listas actuales indican NTT. |
| AGA | prefix | letters | Agaie | Niger | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| AGR | prefix | letters | Agwara | Niger | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BDA | prefix | letters | Bida | Niger | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| NBS | prefix | letters | Borgu | Niger | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| MAK | prefix | letters | Bosso | Niger | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| MNA | prefix | letters | Chanchaga | Niger | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| ENG | prefix | letters | Edati | Niger | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| LMU | prefix | letters | Gbako | Niger | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GWU | prefix | letters | Gurara | Niger | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KHA | prefix | letters | Katcha | Niger | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KNT | prefix | letters | Kontagora | Niger | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| LAP | prefix | letters | Lapai | Niger | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KUG | prefix | letters | Lavun | Niger | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| NAS | prefix | letters | Magama | Niger | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BMG | prefix | letters | Mariga | Niger | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| MSG | prefix | letters | Mashegu | Niger | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| MKW | prefix | letters | Mokwa | Niger | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| SRP | prefix | letters | Munya | Niger | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| PAK | prefix | letters | Paikoro | Niger | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KAG | prefix | letters | Rafi | Niger | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| RJA | prefix | letters | Rijau | Niger | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KUT | prefix | letters | Shiroro | Niger | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| SUL | prefix | letters | Suleja | Niger | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| WSE | prefix | letters | Tafa | Niger | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| WSH | prefix | letters | Wushishi | Niger | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. Listas recopilatorias divergentes indican el código WSU para Wushishi. |
| BKY | suffix | letters | Bosso | Niger | no | Histórico. Documentado para Bosso (Maikunkele) en 2010. Las listas actuales indican MAK. |
| LGM | suffix | letters | Gbako | Niger | no | Histórico. Documentado para Gbako (Lemu) en 2010. Las listas actuales indican LMU. |
| BD | prefix | letters | Bendel | Nigeria | no | Histórico. Código de estado del antiguo Bendel, por ejemplo BD 6662 BB. |
| BYA | prefix | letters | Jos | Nigeria | no | Histórico. Documentado a principios de los años 1960 como código de la ciudad de Jos. |
| LA | prefix | letters | Lagos | Nigeria | no | Histórico. Documentado en los años 1950 como matrícula de Lagos; más tarde, código de estado de Lagos, por ejemplo LA 1570 D. |
| ON | prefix | letters | Onitsha | Nigeria | no | Histórico. Documentado en los años 1940 como matrícula de Onitsha. |
| AKM | prefix | letters | Abeokuta North | Ogun | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| AAB | prefix | letters | Abeokuta South | Ogun | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| TTD | prefix | letters | Ado-Odo/Ota | Ogun | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. Listas recopilatorias divergentes indican el código OTA para Ado-Odo/Ota. |
| TRE | prefix | letters | Ewekoro | Ogun | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| FFF | prefix | letters | Ifo | Ogun | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GBE | prefix | letters | Ijebu East | Ogun | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| JGB | prefix | letters | Ijebu North | Ogun | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| TTN | prefix | letters | Ijebu North East | Ogun | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. Listas recopilatorias divergentes indican el código JNE para Ijebu North East. |
| JBD | prefix | letters | Ijebu Ode | Ogun | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KNN | prefix | letters | Ikenne | Ogun | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| MEK | prefix | letters | Imeko Afon | Ogun | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| PKA | prefix | letters | Ipokia | Ogun | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| WDE | prefix | letters | Obafemi Owode | Ogun | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| DED | prefix | letters | Odeda | Ogun | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| DGB | prefix | letters | Odogbolu | Ogun | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| ABG | prefix | letters | Ogun Waterside | Ogun | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| SRA | prefix | letters | Remo North | Ogun | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. Listas recopilatorias divergentes indican el código JRM para Remo North. |
| SGM | prefix | letters | Shagamu | Ogun | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. Listas recopilatorias divergentes indican el código SMG para Shagamu. |
| AYE | prefix | letters | Yewa North | Ogun | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| LAR | prefix | letters | Yewa South | Ogun | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KAA | prefix | letters | Akoko North-East | Ondo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. Según las listas actuales de Ondo y la cabecera, Ikare: Akoko North-East. Una lista de 2010 asigna KAA a Akoko South u Oka. |
| ANG | prefix | letters | Akoko North-West | Ondo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| SUA | prefix | letters | Akoko South-East | Ondo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. La cabecera, Isua, pertenece a Akoko South-East. Otras listas indican SUA para Akoko South o Akoko South-West. |
| KAK | prefix | letters | Akoko South-West | Ondo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. La cabecera, Oka Akoko, pertenece a Akoko South-West. Otras listas indican KAK para Akoko North-East o Akoko North. |
| JTA | prefix | letters | Akure North | Ondo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. La cabecera, Ita Ogbolu, pertenece a Akure North. Varias listas intercambian las dos LGA de Akure. |
| AKR | prefix | letters | Akure South | Ondo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. La cabecera, Akure, pertenece a Akure South. Varias listas intercambian Akure South y Akure North. |
| GKB | prefix | letters | Ese Odo | Ondo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| WEN | prefix | letters | Idanre | Ondo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| FGB | prefix | letters | Ifedore | Ondo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GBA | prefix | letters | Ilaje | Ondo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. Ilaje, denominado también en una lista Igbokoda o, erróneamente, Ijaye. Una lista recopilatoria de 2026 omite Ilaje. |
| LEL | prefix | letters | Ile-Oluji/Okeigbo | Ondo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| REL | prefix | letters | Irele | Ondo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| REE | prefix | letters | Odigbo | Ondo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. Listas recopilatorias divergentes indican el código REF para Odigbo. |
| KTP | prefix | letters | Okitipupa | Ondo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BDR | prefix | letters | Ondo East | Ondo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| NND | prefix | letters | Ondo West | Ondo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| FFN | prefix | letters | Ose | Ondo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| WWW | prefix | letters | Owo | Ondo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GBN | prefix | letters | Aiyedaade | Osun | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| LGB | prefix | letters | Aiyedire | Osun | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| PRN | prefix | letters | Atakunmosa East | Osun | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| SSU | prefix | letters | Atakunmosa West | Osun | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| TAN | prefix | letters | Boluwaduro | Osun | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| RGB | prefix | letters | Boripe | Osun | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| EDT | prefix | letters | Ede North | Osun | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| EDE | prefix | letters | Ede South | Osun | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| AAW | prefix | letters | Egbedore | Osun | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| EJG | prefix | letters | Ejigbo | Osun | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| FFE | prefix | letters | Ife Central | Osun | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| FEE | prefix | letters | Ife East | Osun | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| PMD | prefix | letters | Ife North | Osun | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| FTD | prefix | letters | Ife South | Osun | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| FDY | prefix | letters | Ifedayo | Osun | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KNR | prefix | letters | Ifelodun | Osun | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| LRG | prefix | letters | Ila | Osun | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| LES | prefix | letters | Ilesa East | Osun | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| LEW | prefix | letters | Ilesa West | Osun | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| RLG | prefix | letters | Irepodun | Osun | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KRE | prefix | letters | Irewole | Osun | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| APM | prefix | letters | Isokan | Osun | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| WWD | prefix | letters | Iwo | Osun | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BKN | prefix | letters | Obokun | Osun | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| DTN | prefix | letters | Odo-Otin | Osun | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BDS | prefix | letters | Ola-Oluwa | Osun | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GNN | prefix | letters | Olorunda | Osun | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| JJS | prefix | letters | Oriade | Osun | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| FNN | prefix | letters | Orolu | Osun | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| SGB | prefix | letters | Osogbo | Osun | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| LEF | suffix | letters | Ife Central | Osun | no | Histórico. Documentado para Ife Central (Ile-Ife) en 2010. Las listas actuales indican FFE. |
| JBL | prefix | letters | Afijio | Oyo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| MNY | prefix | letters | Akinyele | Oyo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| FMT | prefix | letters | Atiba | Oyo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| TDE | prefix | letters | Atisbo | Oyo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| EGB | prefix | letters | Egbeda | Oyo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BDJ | prefix | letters | Ibadan North | Oyo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| AGG | prefix | letters | Ibadan North-East | Oyo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| NRK | prefix | letters | Ibadan North-West | Oyo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. Listas recopilatorias divergentes indican el código MRK para Ibadan North-West. |
| MAP | prefix | letters | Ibadan South-East | Oyo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| LUY | prefix | letters | Ibadan South-West | Oyo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| IRP | prefix | letters | Ibarapa Central | Oyo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. La cabecera, Igbo-Ora, pertenece a Ibarapa Central. Varias listas permutan los tres códigos de Ibarapa. |
| RUW | prefix | letters | Ibarapa East | Oyo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. La cabecera, Eruwa, pertenece a Ibarapa East. Varias listas permutan los tres códigos de Ibarapa. |
| AYT | prefix | letters | Ibarapa North | Oyo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. La cabecera, Ayete, pertenece a Ibarapa North. Varias listas permutan los tres códigos de Ibarapa. |
| DDA | prefix | letters | Ido | Oyo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KSH | prefix | letters | Irepo | Oyo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| SEY | prefix | letters | Iseyin | Oyo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| TUT | prefix | letters | Itesiwaju | Oyo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| WEL | prefix | letters | Iwajowa | Oyo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KEH | prefix | letters | Kajola | Oyo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| YNF | prefix | letters | Lagelu | Oyo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KNH | prefix | letters | Ogbomosho North | Oyo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| AME | prefix | letters | Ogbomosho South | Oyo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| AJW | prefix | letters | Ogo Oluwa | Oyo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GBY | prefix | letters | Olorunsogo | Oyo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| YRE | prefix | letters | Oluyole | Oyo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| AKN | prefix | letters | Ona Ara | Oyo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GBH | prefix | letters | Orelope | Oyo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KKY | prefix | letters | Orire | Oyo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| YYY | prefix | letters | Oyo East | Oyo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| JND | prefix | letters | Oyo West | Oyo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GMD | prefix | letters | Saki East | Oyo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| SHK | prefix | letters | Saki West | Oyo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| RSD | prefix | letters | Surulere | Oyo | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GBR | prefix | letters | Ifeloju | Oyo | no | Histórico. Documentado en 2010 como Ifeloju (Igbo-Ora); en 2019 y 2020 todavía Igbo-Ora. Ibarapa North se creó en 1996 a partir del antiguo Ifeloju. Los directorios actuales recogen el código IRP para Igbo-Ora o Ibarapa Central. |
| SAB | suffix | letters | Ogbomosho North | Oyo | no | Histórico. Documentado para Ogbomoso North (Sabo) en 2010. Las listas actuales indican KNH. |
| OY | prefix | letters | Oyo | Oyo | no | Histórico. Código de estado de Oyo en el sistema anterior a 1992, por ejemplo OY 7744 YY. |
| YY | suffix | letters | Oyo | Oyo | no | Histórico. Código de ciudad de Oyo en el sistema anterior a 1992, por ejemplo OY 7744 YY. |
| BLD | prefix | letters | Barkin Ladi | Plateau | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BSA | prefix | letters | Bassa | Plateau | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BKK | prefix | letters | Bokkos | Plateau | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| ANW | prefix | letters | Jos East | Plateau | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| JJN | prefix | letters | Jos North | Plateau | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BUU | prefix | letters | Jos South | Plateau | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| DNG | prefix | letters | Kanam | Plateau | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KWK | prefix | letters | Kanke | Plateau | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| LGT | prefix | letters | Langtang North | Plateau | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| MBD | prefix | letters | Langtang South | Plateau | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| MGU | prefix | letters | Mangu | Plateau | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| TNK | prefix | letters | Mikang | Plateau | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| PKN | prefix | letters | Pankshin | Plateau | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| QAP | prefix | letters | Qua'an-Pan | Plateau | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| RYM | prefix | letters | Riyom | Plateau | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| SHD | prefix | letters | Shendam | Plateau | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| WAS | prefix | letters | Wase | Plateau | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| ABU | prefix | letters | Abua-Odual | Rivers | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| AHD | prefix | letters | Ahoada East | Rivers | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KNM | prefix | letters | Ahoada West | Rivers | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| ABM | prefix | letters | Akuku Toru | Rivers | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| NDN | prefix | letters | Andoni | Rivers | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BGM | prefix | letters | Asari Toru | Rivers | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BNY | prefix | letters | Bonny | Rivers | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| DEG | prefix | letters | Degema | Rivers | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| NCH | prefix | letters | Eleme | Rivers | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| MHA | prefix | letters | Emohua | Rivers | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KHE | prefix | letters | Etche | Rivers | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KPR | prefix | letters | Gokana | Rivers | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| SKP | prefix | letters | Ikwerre | Rivers | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BRR | prefix | letters | Khana | Rivers | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| RUM | prefix | letters | Obio-Akpor | Rivers | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| RGM | prefix | letters | Ogba-Egbema-Ndoni | Rivers | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GGU | prefix | letters | Ogu-Bolo | Rivers | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KRK | prefix | letters | Okrika | Rivers | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BER | prefix | letters | Omuma | Rivers | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| PBT | prefix | letters | Opobo-Nkoro | Rivers | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| AFM | prefix | letters | Oyigbo | Rivers | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| PHC | prefix | letters | Port Harcourt | Rivers | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| SKN | prefix | letters | Tai | Rivers | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| DBU | suffix | letters | Diobu | Rivers | no | Histórico. En 2010 figuraba como distrito de matriculación de Diobu en Rivers. Diobu es un barrio de Port Harcourt, no una LGA independiente. |
| BNJ | prefix | letters | Binji | Sokoto | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. Listas recopilatorias divergentes indican el código BJN para Binji. |
| BDN | prefix | letters | Bodinga | Sokoto | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. Listas recopilatorias divergentes indican el código DBN para Bodinga. |
| DGS | prefix | letters | Dange Shuni | Sokoto | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GAD | prefix | letters | Gada | Sokoto | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GRY | prefix | letters | Goronyo | Sokoto | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BLE | prefix | letters | Gudu | Sokoto | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GWD | prefix | letters | Gwadabawa | Sokoto | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| LLA | prefix | letters | Illela | Sokoto | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| SAA | prefix | letters | Isa | Sokoto | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KBE | prefix | letters | Kebbe | Sokoto | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KWR | prefix | letters | Kware | Sokoto | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| RBA | prefix | letters | Rabah | Sokoto | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| SBN | prefix | letters | Sabon Birni | Sokoto | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| SGR | prefix | letters | Shagari | Sokoto | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| SLM | prefix | letters | Silame | Sokoto | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| SKK | prefix | letters | Sokoto North | Sokoto | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| SRZ | prefix | letters | Sokoto South | Sokoto | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| TBW | prefix | letters | Tambuwal | Sokoto | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| TGZ | prefix | letters | Tangaza | Sokoto | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| TRT | prefix | letters | Tureta | Sokoto | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| WMK | prefix | letters | Wamakko | Sokoto | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| WRN | prefix | letters | Wurno | Sokoto | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| YYB | prefix | letters | Yabo | Sokoto | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| TSW | suffix | letters | Tambuwal | Sokoto | no | Histórico. Documentado para Tambuwal en 2010. Las listas actuales indican TBW. |
| ARD | prefix | letters | Ardo Kola | Taraba | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BAL | prefix | letters | Bali | Taraba | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| DGA | prefix | letters | Donga | Taraba | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GKA | prefix | letters | Gashaka | Taraba | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GAS | prefix | letters | Gassol | Taraba | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BBB | prefix | letters | Ibi | Taraba | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| JAL | prefix | letters | Jalingo | Taraba | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KLD | prefix | letters | Karim Lamido | Taraba | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KRM | prefix | letters | Kurmi | Taraba | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| LAU | prefix | letters | Lau | Taraba | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| SDA | prefix | letters | Sardauna | Taraba | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| TTM | prefix | letters | Takum | Taraba | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| USS | prefix | letters | Ussa | Taraba | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| WKR | prefix | letters | Wukari | Taraba | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| YRR | prefix | letters | Yorro | Taraba | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| TZG | prefix | letters | Zing | Taraba | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GBU | suffix | letters | Sardauna | Taraba | no | Histórico. Documentado para Sardauna (Gembu) en 2010. Las listas actuales indican SDA. |
| WD | prefix | letters | Ondo | Región Occidental | no | Histórico. Documentado para vehículos de Ondo en la antigua Western Region, por ejemplo WD 124. |
| GSH | prefix | letters | Bade | Yobe | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| DPH | prefix | letters | Bursari | Yobe | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| DTR | prefix | letters | Damaturu | Yobe | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| FKA | prefix | letters | Fika | Yobe | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| FUN | prefix | letters | Fune | Yobe | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GDM | prefix | letters | Geidam | Yobe | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GJB | prefix | letters | Gujba | Yobe | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GLN | prefix | letters | Gulani | Yobe | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| JAK | prefix | letters | Jakusko | Yobe | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KRS | prefix | letters | Karasuwa | Yobe | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| MCN | prefix | letters | Machina | Yobe | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| NNR | prefix | letters | Nangere | Yobe | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| NGU | prefix | letters | Nguru | Yobe | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| PKM | prefix | letters | Potiskum | Yobe | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| TMW | prefix | letters | Tarmuwa | Yobe | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| YUN | prefix | letters | Yunusari | Yobe | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| YSF | prefix | letters | Yusufari | Yobe | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| ANK | prefix | letters | Anka | Zamfara | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BKA | prefix | letters | Bakura | Zamfara | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BMJ | prefix | letters | Birnin Magaji/Kiyawa | Zamfara | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BKM | prefix | letters | Bukkuyum | Zamfara | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| BUG | prefix | letters | Bungudu | Zamfara | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GMM | prefix | letters | Gummi | Zamfara | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| GUS | prefix | letters | Gusau | Zamfara | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| KRN | prefix | letters | Kaura-Namoda | Zamfara | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| MRD | prefix | letters | Maradun | Zamfara | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| MRR | prefix | letters | Maru | Zamfara | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| SKF | prefix | letters | Shinkafi | Zamfara | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| TMA | prefix | letters | Talata-Mafara | Zamfara | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| TSF | prefix | letters | Tsafe | Zamfara | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| ZRM | prefix | letters | Zurmi | Zamfara | sí | Prefijo desde 2011; de 1992 a 2011, el mismo código LGA figuraba al final. |
| STS | suffix | letters | Tsafe | Zamfara | no | Histórico. En 2010 figuraba bajo Sokoto para Tsafe; Tsafe se encuentra hoy en Zamfara. Las listas actuales indican TSF. |
