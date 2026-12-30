# Nigeria (NG)

- Continente: África
- Registros: 838 (777 activos, 61 inactivos)
- Datos: [`NG.json`](../../data/countries/NG.json)
- Notas: [`NG.md`](../../notes/NG.md)
- Fuentes: [`NG.md`](../../sources/NG.md)

## Información adicional

# Nigeria (NG)

## Sistema actual
Desde 1992, las placas de licencia civil han llevado un código LGA de tres dígitos. Desde 1992 hasta 2011 se encontraba en la parte inferior (`AB123-CDE`, `position: suffix`). Desde el cambio en 2011, el mismo código ha aparecido en la parte delantera (`ABC-123DE`, `position: prefix`). El estado aparece como un nombre y consigna en la señal, no como su propio código regional en el formato civil actual.

Nigeria tiene 36 estados y el Territorio Federal de Capital, junto con 768 Áreas de Gobierno Local y 6 Consejos de Área. El conjunto de datos contiene estos 774 códigos más otros tres códigos de matriculación de FCT: RSH Karshi, RBC Rubochi y YAB Yaba. Estos tres no son uno de los seis Consejos de Área estatutaria.

`region_name` es el nombre en inglés de la LGA. `parent_region` es el estado federado o el Federal Capital Territory. Cuando las listas asignan el mismo código a distintas LGA, decide la localidad principal documentada: Agbor = Ika South, Owa-Oyibu = Ika North East, Odo Ere = Yagba West, Isanlu = Yagba East, Eruwa = Ibarapa East, Igbo-Ora = Ibarapa Central, Ayete = Ibarapa North, Akure = Akure South, Ikare = Akoko North-East, Oka Akoko = Akoko South-West, Isua = Akoko South-East.

## Diferentes listas de colección
Una segunda lista de letras familiares o la asignación para varios LGAs. El código que la lista de placas de la licencia de 2010 y el directorio de 2026 juntos se ha adoptado, siempre y cuando la ciudad principal lo concuerden. Los diferentes códigos no se enumeran como entradas separadas:

- Orsu AWT en lugar de AWD; Bodinga DBN en lugar de BDN; Binji BJN en lugar de BNJ; Uhunmwonde HER en lugar de EHR; Gabasawa DSW en lugar de GSW; Akamkpa RAM en lugar de KAM; Ikole RLE en lugar de KLE; Malumfashi MNF en lugar de MLF; Ibadan North-West MRK en lugar de NRK; Odigbo REF en lugar de REE; Shagamu SMG en lugar de SGM; Remo North JRM en lugar de SRA; Tofa TEA en lugar de TFA; Ado-Odo/Ota OTA en lugar de TTD; Ijebu North East JNE en lugar de TTN; Wushishi WSU en lugar de WSH.
- La misma lista de familia swaps Ika, Yagba, Akure, Akokoko e Ibarapa. Ilaje falta allí; el código GBA está en otro lugar documentado para Ilaje o Igbokoda.

## Histórico
Los códigos LGA sustituidos de la lista de 2010 se registran con `is_active: false` cuando los directorios actuales indican otro código para la misma LGA. Donde una lista de 2019 o 2020 todavía recogía el código antiguo como prefijo actual, figura `position: prefix`; en caso contrario, `suffix` para el sistema vigente hasta 2011.

Códigos reutilizados:
- KAT: 2010 Katsina, hoy Kaita. Katsina lleva KTN.
- KRF: 2010 Kurfi en Katsina, hoy Kirfi en Bauchi. Kurfi lleva KUF.
- SHM: 2010 Shomolu en Lagos, hoy Shongom en Gombe. Shomolu lleva SMK.

Antes de 1992 existían códigos regionales y urbanos. Están documentados e incluidos LA Lagos, ON Onitsha, BYA Jos, WD Ondo, ENC Enugu, OY y YY para Oyo, BD y BB para Bendel y Benin City respectivamente, así como D para Ikorodu.

## No registrado
- Placas de licencia de gobierno, militar, policía, diplomática, consular y concesionario.
- Placas de licencia personalizadas.
- La indicación BA y LA en una tabla de Wikipedia no se adopta como un código civil separado; el estado aparece como el nombre en la placa en el formato actual.

## Lagunas
- Falta una lista completa de códigos antes de 1992. No adoptado: OO, sólo se supone que es Abuja; Z, sólo porque un vehículo fue fotografiado en Zaria; WAC, descrito como una placa de licencia Oyo pero no resuelto como un código de ubicación; OG...E para Ake Abeokuta, porque la región y las letras de lugar sólo se utilizan juntos; LAB, sin resolución.
- No se extrae de la lista de 2010 porque la ubicación no está clara: AED Ekpe-Atai, APB Adoni/Opobo, AUQ Uquo-Ibeno.
- La lista de 2010 asigna KAA Oka o Akoko Sur y KAK Ikare o Akoko North East. Más tarde las listas Ondo asignan KAA Ikare y KAK Oka. La asignación posterior se adopta como actual; un cambio anterior en el significado no se registra por separado como una entrada histórica.
- Si EKD y DWN todavía se emitieron después de 2011 sólo es probado por listas de 2020, no por una lista oficial de reemplazo. Se enumeran como históricos porque los 2025 y 2026 directorios mencionan AKA y SGD.
- No fue posible consultar una lista oficial completa de la FRSC con los códigos LGA.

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
| EZA | prefix | letters | Aba North | Abia | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| ABA | prefix | letters | Aba South | Abia | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| ACH | prefix | letters | Arochukwu | Abia | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BND | prefix | letters | Bende | Abia | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KWU | prefix | letters | Ikwuano | Abia | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KPU | prefix | letters | Isiala Ngwa North | Abia | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| MBA | prefix | letters | Isiala Ngwa South | Abia | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| MBL | prefix | letters | Isuikwuato | Abia | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| NGK | prefix | letters | Obi Ngwa | Abia | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| HAF | prefix | letters | Ohafia | Abia | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| SSM | prefix | letters | Osisioma Ngwa | Abia | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GWB | prefix | letters | Ugwunagbo | Abia | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KEK | prefix | letters | Ukwa East | Abia | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KKE | prefix | letters | Ukwa West | Abia | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| UNC | prefix | letters | Umu Nneochi | Abia | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| UMA | prefix | letters | Umuahia North | Abia | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| APR | prefix | letters | Umuahia South | Abia | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| DSA | prefix | letters | Demsa | Adamawa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| FUR | prefix | letters | Fufore | Adamawa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GAN | prefix | letters | Ganye | Adamawa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GRE | prefix | letters | Girei | Adamawa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GMB | prefix | letters | Gombi | Adamawa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GUY | prefix | letters | Guyuk | Adamawa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| HNG | prefix | letters | Hong | Adamawa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| JAD | prefix | letters | Jada | Adamawa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| LMR | prefix | letters | Lamurde | Adamawa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| MDG | prefix | letters | Madagali | Adamawa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| MAH | prefix | letters | Maiha | Adamawa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| MWA | prefix | letters | Mayo-Belwa | Adamawa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| MCH | prefix | letters | Michika | Adamawa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| MUB | prefix | letters | Mubi North | Adamawa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GYL | prefix | letters | Mubi South | Adamawa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| NUM | prefix | letters | Numan | Adamawa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| SHG | prefix | letters | Shelleng | Adamawa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| SNG | prefix | letters | Song | Adamawa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| TNG | prefix | letters | Toungo | Adamawa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| JMT | prefix | letters | Yola North | Adamawa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| YLA | prefix | letters | Yola South | Adamawa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| ABK | prefix | letters | Abak | Akwa Ibom | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KRT | prefix | letters | Eastern Obolo | Akwa Ibom | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KET | prefix | letters | Eket | Akwa Ibom | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KST | prefix | letters | Esit Eket | Akwa Ibom | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| AFH | prefix | letters | Essien Udim | Akwa Ibom | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| AEE | prefix | letters | Etim Ekpo | Akwa Ibom | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| ETN | prefix | letters | Etinan | Akwa Ibom | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| PNG | prefix | letters | Ibeno | Akwa Ibom | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| NGD | prefix | letters | Ibesikpo Asutan | Akwa Ibom | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BMT | prefix | letters | Ibiono-Ibom | Akwa Ibom | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| NYA | prefix | letters | Ika | Akwa Ibom | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KKN | prefix | letters | Ikono | Akwa Ibom | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KTS | prefix | letters | Ikot Abasi | Akwa Ibom | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KTE | prefix | letters | Ikot Ekpene | Akwa Ibom | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| DRK | prefix | letters | Ini | Akwa Ibom | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| TTU | prefix | letters | Itu | Akwa Ibom | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| ENW | prefix | letters | Mbo | Akwa Ibom | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| MKP | prefix | letters | Mkpat-Enin | Akwa Ibom | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| TAI | prefix | letters | Nsit-Atai | Akwa Ibom | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| AFG | prefix | letters | Nsit-Ibom | Akwa Ibom | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KTD | prefix | letters | Nsit-Ubium | Akwa Ibom | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| NTE | prefix | letters | Obot Akara | Akwa Ibom | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KPD | prefix | letters | Okobo | Akwa Ibom | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| ABT | prefix | letters | Onna | Akwa Ibom | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| RNN | prefix | letters | Oron | Akwa Ibom | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KTM | prefix | letters | Oruk Anam | Akwa Ibom | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| EYF | prefix | letters | Udung-Uko | Akwa Ibom | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KPK | prefix | letters | Ukanafun | Akwa Ibom | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| DUU | prefix | letters | Uruan | Akwa Ibom | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| UFG | prefix | letters | Urue-Offong/Oruko | Akwa Ibom | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| UYY | prefix | letters | Uyo | Akwa Ibom | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KTK | suffix | letters | Ukanafun | Akwa Ibom | no | Histórico. Documentado para Ukanafun (Ikot Akpa Nkuk) en 2010. Las listas actuales indican KPK. |
| AGU | prefix | letters | Aguata | Anambra | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| AAH | prefix | letters | Anambra East | Anambra | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| NZM | prefix | letters | Anambra West | Anambra | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| NEN | prefix | letters | Anaocha | Anambra | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| ACA | prefix | letters | Awka North | Anambra | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| AWK | prefix | letters | Awka South | Anambra | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| NKK | prefix | letters | Ayamelum | Anambra | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KPP | prefix | letters | Dunukofia | Anambra | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| ZBL | prefix | letters | Ekwusigo | Anambra | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GDD | prefix | letters | Idemili North | Anambra | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| JJT | prefix | letters | Idemili South | Anambra | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| HAL | prefix | letters | Ihiala | Anambra | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| ABN | prefix | letters | Njikoka | Anambra | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| NNE | prefix | letters | Nnewi North | Anambra | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| UKP | prefix | letters | Nnewi South | Anambra | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| ATN | prefix | letters | Ogbaru | Anambra | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| NSH | prefix | letters | Onitsha North | Anambra | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| FGG | prefix | letters | Onitsha South | Anambra | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| AJL | prefix | letters | Orumba North | Anambra | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| UMZ | prefix | letters | Orumba South | Anambra | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| HTE | prefix | letters | Oyi | Anambra | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| ANU | suffix | letters | Nnewi South | Anambra | no | Histórico. Documentado para Nnewi South (Ukpor) en 2010. Las listas actuales indican UKP. |
| ALK | prefix | letters | Alkaleri | Bauchi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BAU | prefix | letters | Bauchi | Bauchi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BGR | prefix | letters | Bogoro | Bauchi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| DBM | prefix | letters | Damban | Bauchi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| DRZ | prefix | letters | Darazo | Bauchi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| DAS | prefix | letters | Dass | Bauchi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GAM | prefix | letters | Gamawa | Bauchi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GJW | prefix | letters | Ganjuwa | Bauchi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GYD | prefix | letters | Giade | Bauchi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| TSG | prefix | letters | Itas/Gadau | Bauchi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| JMA | prefix | letters | Jama'are | Bauchi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KTG | prefix | letters | Katagum | Bauchi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KRF | prefix | letters | Kirfi | Bauchi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. Hoy Kirfi en Bauchi. Una lista de 2010 asigna al KRF a Kurfi en Katsina; Kurfi lleva KUF hoy. |
| MSA | prefix | letters | Misau | Bauchi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| NNG | prefix | letters | Ningi | Bauchi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| SHR | prefix | letters | Shira | Bauchi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| TFB | prefix | letters | Tafawa Balewa | Bauchi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| TRR | prefix | letters | Toro | Bauchi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| WRJ | prefix | letters | Warji | Bauchi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| ZAK | prefix | letters | Zaki | Bauchi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KFM | suffix | letters | Ganjuwa | Bauchi | no | Histórico. Documentado para Ganjuwa (Kafin Madaki) en 2010. Las listas actuales indican GJW. |
| KGA | suffix | letters | Katagum | Bauchi | no | Histórico. Documentado para Katagum (Azare) en 2010. Las listas actuales indican KTG. |
| YAN | suffix | letters | Shira | Bauchi | no | Histórico. Documentado para Shira (Yana) en 2010. Las listas actuales indican SHR. |
| BRS | prefix | letters | Brass | Bayelsa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KMR | prefix | letters | Ekeremor | Bayelsa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KMK | prefix | letters | Kolokuma/Opokuma | Bayelsa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| NEM | prefix | letters | Nembe | Bayelsa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GBB | prefix | letters | Ogbia | Bayelsa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| SAG | prefix | letters | Sagbama | Bayelsa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| SPR | prefix | letters | Southern Ijaw | Bayelsa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| YEN | prefix | letters | Yenagoa | Bayelsa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BB | suffix | letters | Benin City | Bendel | no | Histórico. Código de ciudad de la ciudad de Benin en el antiguo Bendel, ejemplo BD 6662 BB. |
| GMU | prefix | letters | Ado | Benue | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GTU | prefix | letters | Agatu | Benue | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GKP | prefix | letters | Apa | Benue | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BKB | prefix | letters | Buruku | Benue | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GBK | prefix | letters | Gboko | Benue | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| YGJ | prefix | letters | Guma | Benue | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| ALD | prefix | letters | Gwer East | Benue | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| NAK | prefix | letters | Gwer West | Benue | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KAL | prefix | letters | Katsina-Ala | Benue | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| TSE | prefix | letters | Konshisha | Benue | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| WDP | prefix | letters | Kwande | Benue | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GBG | prefix | letters | Logo | Benue | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| MKD | prefix | letters | Makurdi | Benue | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BRT | prefix | letters | Obi | Benue | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BGT | prefix | letters | Ogbadibo | Benue | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| DKP | prefix | letters | Ohimini | Benue | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| JUX | prefix | letters | Oju | Benue | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| PKG | prefix | letters | Okpokwu | Benue | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| TKP | prefix | letters | Otukpo | Benue | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| WNN | prefix | letters | Tarka | Benue | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| UKM | prefix | letters | Ukum | Benue | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| SEL | prefix | letters | Ushongo | Benue | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| VDY | prefix | letters | Vandeikya | Benue | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| ADM | prefix | letters | Abadam | Borno | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| ASU | prefix | letters | Askira/Uba | Borno | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BAM | prefix | letters | Bama | Borno | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BAY | prefix | letters | Bayo | Borno | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BBU | prefix | letters | Biu | Borno | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| CBK | prefix | letters | Chibok | Borno | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| DAM | prefix | letters | Damboa | Borno | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| DKW | prefix | letters | Dikwa | Borno | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GUB | prefix | letters | Gubio | Borno | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GZM | prefix | letters | Guzamala | Borno | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GZA | prefix | letters | Gwoza | Borno | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| HWL | prefix | letters | Hawul | Borno | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| JRE | prefix | letters | Jere | Borno | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KGG | prefix | letters | Kaga | Borno | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KBG | prefix | letters | Kala/Balge | Borno | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KDG | prefix | letters | Konduga | Borno | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KWA | prefix | letters | Kukawa | Borno | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KWY | prefix | letters | Kwaya Kusar | Borno | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| MAF | prefix | letters | Mafa | Borno | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| MGM | prefix | letters | Magumeri | Borno | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| MAG | prefix | letters | Maiduguri | Borno | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| MAR | prefix | letters | Marte | Borno | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| MBR | prefix | letters | Mobbar | Borno | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| MNG | prefix | letters | Monguno | Borno | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| NGL | prefix | letters | Ngala | Borno | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| NGZ | prefix | letters | Nganzai | Borno | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| SHN | prefix | letters | Shani | Borno | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| ASK | suffix | letters | Askira/Uba | Borno | no | Histórico. Documentado para Askira/Uba en 2010. Las listas actuales indican ASU. |
| TGD | prefix | letters | Abi | Cross River | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KAM | prefix | letters | Akamkpa | Cross River | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. Diferentes listas de recopilación llaman al código RAM de Akamkpa. |
| KTA | prefix | letters | Akpabuyo | Cross River | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BKS | prefix | letters | Bakassi | Cross River | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| ABE | prefix | letters | Bekwarra | Cross River | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| AKP | prefix | letters | Biase | Cross River | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BJE | prefix | letters | Boki | Cross River | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| CAL | prefix | letters | Calabar Municipal | Cross River | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| ANA | prefix | letters | Calabar South | Cross River | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| EFE | prefix | letters | Etung | Cross River | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KMM | prefix | letters | Ikom | Cross River | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BNS | prefix | letters | Obanliku | Cross River | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BRA | prefix | letters | Obubra | Cross River | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| UDU | prefix | letters | Obudu | Cross River | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| DUK | prefix | letters | Odukpani | Cross River | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GGJ | prefix | letters | Ogoja | Cross River | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GEP | prefix | letters | Yakurr | Cross River | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| CKK | prefix | letters | Yala | Cross River | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| SLK | prefix | letters | Aniocha North | Delta | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GWK | prefix | letters | Aniocha South | Delta | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BMA | prefix | letters | Bomadi | Delta | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BUR | prefix | letters | Burutu | Delta | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| SKL | prefix | letters | Ethiope East | Delta | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GRA | prefix | letters | Ethiope West | Delta | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| AYB | prefix | letters | Ika North East | Delta | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. La ciudad principal, Owa-Oyibu, pertenece al noreste de Ika. Varias listas intercambian las dos LGA de Ika. |
| AGB | prefix | letters | Ika South | Delta | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. La ciudad principal de Agbor pertenece a Ika Sur. Varias listas intercambian Ika Sur e Ika Noreste. |
| DSZ | prefix | letters | Isoko North | Delta | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| LEH | prefix | letters | Isoko South | Delta | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| ABH | prefix | letters | Ndokwa East | Delta | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KWC | prefix | letters | Ndokwa West | Delta | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KPE | prefix | letters | Okpe | Delta | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| AKU | prefix | letters | Oshimili North | Delta | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| ASB | prefix | letters | Oshimili South | Delta | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| PTN | prefix | letters | Patani | Delta | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| SAP | prefix | letters | Sapele | Delta | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| ALA | prefix | letters | Udu | Delta | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| UGH | prefix | letters | Ughelli North | Delta | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| JRT | prefix | letters | Ughelli South | Delta | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BKW | prefix | letters | Ukwuani | Delta | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| EFR | prefix | letters | Uvwie | Delta | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KLK | prefix | letters | Warri North | Delta | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| WWR | prefix | letters | Warri South | Delta | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GBJ | prefix | letters | Warri South West | Delta | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| DET | prefix | letters | Ethiope West | Delta | no | Histórico. 2010 y 2020 para Ethiope West (Oghara). Las listas actuales mencionan GRA. |
| DNB | prefix | letters | Ika North East | Delta | no | Histórico. 2010 y 2020 para Ika Noreste (Owa-Oyibo). Las listas actuales llaman AYB. |
| WAR | suffix | letters | Warri South | Delta | no | Histórico. Documentado para Warri South en 2010. Las listas actuales indican WWR. |
| ENC | prefix | letters | Enugu | East Central | no | Histórico. Documentado para vehículos de Enugu en la antigua Región Centro Este, ejemplo ENC 162. |
| AKL | prefix | letters | Abakaliki | Ebonyi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| AFK | prefix | letters | Afikpo North | Ebonyi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| EDA | prefix | letters | Afikpo South | Ebonyi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| UGB | prefix | letters | Ebonyi | Ebonyi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| EBJ | prefix | letters | Ezza North | Ebonyi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| NKE | prefix | letters | Ezza South | Ebonyi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| CHR | prefix | letters | Ikwo | Ebonyi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| ZLL | prefix | letters | Ishielu | Ebonyi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| SKA | prefix | letters | Ivo | Ebonyi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BKL | prefix | letters | Izzi | Ebonyi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BZR | prefix | letters | Ohaozara | Ebonyi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| HKW | prefix | letters | Ohaukwu | Ebonyi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| NCA | prefix | letters | Onicha | Ebonyi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GAR | prefix | letters | Akoko-Edo | Edo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| USL | prefix | letters | Egor | Edo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| RRU | prefix | letters | Esan Central | Edo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| URM | prefix | letters | Esan North-East | Edo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| UBJ | prefix | letters | Esan South-East | Edo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| EKP | prefix | letters | Esan West | Edo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| FUG | prefix | letters | Etsako Central | Edo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| AGD | prefix | letters | Etsako East | Edo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| AUC | prefix | letters | Etsako West | Edo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GUE | prefix | letters | Igueben | Edo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| DGE | prefix | letters | Ikpoba Okha | Edo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BEN | prefix | letters | Oredo | Edo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| ABD | prefix | letters | Orhionmwon | Edo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| AKA | prefix | letters | Ovia North-East | Edo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GBZ | prefix | letters | Ovia South-West | Edo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| AFZ | prefix | letters | Owan East | Edo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| SGD | prefix | letters | Owan West | Edo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| EHR | prefix | letters | Uhunmwonde | Edo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. Diferentes listas de colecciones dan el código HER para Uhunmwonde. |
| EKD | prefix | letters | Ovia North-East | Edo | no | Histórico. 2010 y 2020 para Ovia Noreste (Okada). Las listas actuales mencionan AKA. |
| DWN | prefix | letters | Owan West | Edo | no | Histórico. 2010 y 2020 para Owan West (Sabongida Ora). Las listas actuales mencionan los SGD. |
| ADK | prefix | letters | Ado Ekiti | Ekiti | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| EFY | prefix | letters | Efon | Ekiti | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| MUE | prefix | letters | Ekiti East | Ekiti | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| LAW | prefix | letters | Ekiti South-West | Ekiti | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| AMK | prefix | letters | Ekiti West | Ekiti | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| EMR | prefix | letters | Emure | Ekiti | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| DEA | prefix | letters | Gbonyin | Ekiti | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| DEK | prefix | letters | Ido Osi | Ekiti | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| JER | prefix | letters | Ijero | Ekiti | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KER | prefix | letters | Ikere | Ekiti | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KLE | prefix | letters | Ikole | Ekiti | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. Diferentes listas de colecciones dan el código RLE para Ikole. |
| YEK | prefix | letters | Ilejemeje | Ekiti | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GED | prefix | letters | Irepodun/Ifelodun | Ekiti | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| SSE | prefix | letters | Ise/Orun | Ekiti | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| TUN | prefix | letters | Moba | Ekiti | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| YEE | prefix | letters | Oye | Ekiti | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| NDM | suffix | letters | Ekiti East | Ekiti | no | Histórico. Ejecutar bajo Ondo para Ekiti East (Omuo-Ekiti) en 2010; Ekiti East ahora se encuentra en Ekiti. Las listas actuales mencionan MUE. |
| DBR | prefix | letters | Aninri | Enugu | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| AWG | prefix | letters | Awgu | Enugu | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| NKW | prefix | letters | Enugu East | Enugu | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| ENU | prefix | letters | Enugu North | Enugu | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| UWN | prefix | letters | Enugu South | Enugu | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| AGW | prefix | letters | Ezeagu | Enugu | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GBD | prefix | letters | Igbo Etiti | Enugu | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| ENZ | prefix | letters | Igbo Eze North | Enugu | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BBG | prefix | letters | Igbo Eze South | Enugu | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KEM | prefix | letters | Isi Uzo | Enugu | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| MGL | prefix | letters | Nkanu East | Enugu | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| AGN | prefix | letters | Nkanu West | Enugu | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| NSK | prefix | letters | Nsukka | Enugu | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| JRV | prefix | letters | Oji River | Enugu | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BLF | prefix | letters | Udenu | Enugu | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| UDD | prefix | letters | Udi | Enugu | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| UMU | prefix | letters | Uzo-Uwani | Enugu | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| ABJ | prefix | letters | Abaji | Federal Capital Territory | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| ABC | prefix | letters | Abuja Municipal Area Council | Federal Capital Territory | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BWR | prefix | letters | Bwari | Federal Capital Territory | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GWA | prefix | letters | Gwagwalada | Federal Capital Territory | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| RSH | prefix | letters | Karshi | Federal Capital Territory | sí | Oficina de matriculaciones en el Territorio de la Capital Federal, ninguno de los seis consejos de área. Desde 2011 prefijo; 1992-2011 al final. |
| KUJ | prefix | letters | Kuje | Federal Capital Territory | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KWL | prefix | letters | Kwali | Federal Capital Territory | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| RBC | prefix | letters | Rubochi | Federal Capital Territory | sí | Oficina de matriculaciones en el Territorio de la Capital Federal, ninguno de los seis consejos de área. Desde 2011 prefijo; 1992-2011 al final. |
| YAB | prefix | letters | Yaba | Federal Capital Territory | sí | Oficina de matriculaciones en el Territorio de la Capital Federal, ninguno de los seis consejos de área. Desde 2011 prefijo; 1992-2011 al final. |
| AKK | prefix | letters | Akko | Gombe | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BLG | prefix | letters | Balanga | Gombe | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BLR | prefix | letters | Billiri | Gombe | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| DKU | prefix | letters | Dukku | Gombe | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| FKY | prefix | letters | Funakaye | Gombe | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GME | prefix | letters | Gombe | Gombe | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KLT | prefix | letters | Kaltungo | Gombe | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KWM | prefix | letters | Kwami | Gombe | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| NFD | prefix | letters | Nafada | Gombe | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| SHM | prefix | letters | Shongom | Gombe | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. Hoy Shongom en Gombe. Una lista de 2010 asigna a SHM Somolu en Lagos; Somolu lleva puesto SMK hoy. |
| YDB | prefix | letters | Yamaltu/Deba | Gombe | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BTA | suffix | letters | Balanga | Gombe | no | Histórico. Incluido en Bauchi para Balanga (Talasse) en 2010; Balanga está ahora en Gombe. Las listas actuales mencionan BLG. |
| NFB | suffix | letters | Nafada | Gombe | no | Histórico. 2010 dirigió con Bauchi por Nafada (Bajoga); Nafada está ahora en Gombe. Las listas actuales llaman NFD. |
| ABB | prefix | letters | Aboh Mbaise | Imo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| AFR | prefix | letters | Ahiazu Mbaise | Imo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| EHM | prefix | letters | Ehime Mbano | Imo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| ETU | prefix | letters | Ezinihitte | Imo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| URU | prefix | letters | Ideato North | Imo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| DFB | prefix | letters | Ideato South | Imo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| EKE | prefix | letters | Ihitte/Uboma | Imo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KED | prefix | letters | Ikeduru | Imo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| UML | prefix | letters | Isiala Mbano | Imo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| UMD | prefix | letters | Isu | Imo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| NWA | prefix | letters | Mbaitoli | Imo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| NGN | prefix | letters | Ngor Okpala | Imo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| UMK | prefix | letters | Njaba | Imo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| NKR | prefix | letters | Nkwerre | Imo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| AMG | prefix | letters | Nwangele | Imo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| TTK | prefix | letters | Obowo | Imo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GUA | prefix | letters | Oguta | Imo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| EBM | prefix | letters | Ohaji/Egbema | Imo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KGE | prefix | letters | Okigwe | Imo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KWE | prefix | letters | Onuimo | Imo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| RLU | prefix | letters | Orlu | Imo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| AWD | prefix | letters | Orsu | Imo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. Diferentes listas de colecciones dan el código AWT para Orsu. |
| MMA | prefix | letters | Oru East | Imo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| NGB | prefix | letters | Oru West | Imo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| WER | prefix | letters | Owerri Municipal | Imo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| RRT | prefix | letters | Owerri North | Imo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| UMG | prefix | letters | Owerri West | Imo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KGF | prefix | letters | Okigwe | Imo | no | Histórico. Documentado por Okigwe en 2010 y 2019. Las listas actuales mencionan a KGE. |
| MGD | prefix | letters | Oru | Imo | no | Histórico. 2010 y 2019 para el ex Oru (Mgbidi). Oru ahora está dividido en Oru East y Oru West. |
| AUY | prefix | letters | Auyo | Jigawa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BBR | prefix | letters | Babura | Jigawa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BKD | prefix | letters | Birnin Kudu | Jigawa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BNW | prefix | letters | Birniwa | Jigawa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BUJ | prefix | letters | Buji | Jigawa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| DUT | prefix | letters | Dutse | Jigawa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GGW | prefix | letters | Gagarawa | Jigawa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GRK | prefix | letters | Garki | Jigawa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GML | prefix | letters | Gumel | Jigawa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GRR | prefix | letters | Guri | Jigawa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GRM | prefix | letters | Gwaram | Jigawa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GWW | prefix | letters | Gwiwa | Jigawa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| HJA | prefix | letters | Hadejia | Jigawa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| JHN | prefix | letters | Jahun | Jigawa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KHS | prefix | letters | Kafin Hausa | Jigawa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KGM | prefix | letters | Kaugama | Jigawa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KZR | prefix | letters | Kazaure | Jigawa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KKM | prefix | letters | Kiri Kasama | Jigawa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KYW | prefix | letters | Kiyawa | Jigawa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| MGR | prefix | letters | Maigatari | Jigawa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| MMR | prefix | letters | Malam Madori | Jigawa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| MGA | prefix | letters | Miga | Jigawa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| RNG | prefix | letters | Ringim | Jigawa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| RRN | prefix | letters | Roni | Jigawa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| STK | prefix | letters | Sule Tankarkar | Jigawa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| TAR | prefix | letters | Taura | Jigawa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| YKS | prefix | letters | Yankwashi | Jigawa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BMW | suffix | letters | Birniwa | Jigawa | no | Histórico. Documentado para Birniwa en 2010. Las listas actuales indican BNW. |
| DTU | suffix | letters | Dutse | Jigawa | no | Histórico. Documentado para Dutse en 2010. Las listas actuales indican DUT. |
| WWA | suffix | letters | Gwiwa | Jigawa | no | Histórico. Documentado para Gwiwa en 2010. Las listas actuales indican GWW. |
| RNM | suffix | letters | Ringim | Jigawa | no | Histórico. Documentado para Ringim en 2010. Las listas actuales indican RNG. |
| RNJ | suffix | letters | Roni | Jigawa | no | Histórico. Documentado para Roni en 2010. Las listas actuales indican RRN. |
| BNG | prefix | letters | Birnin Gwari | Kaduna | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KJM | prefix | letters | Chikun | Kaduna | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GKW | prefix | letters | Giwa | Kaduna | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| TRK | prefix | letters | Igabi | Kaduna | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KAR | prefix | letters | Ikara | Kaduna | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KWB | prefix | letters | Jaba | Kaduna | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KAF | prefix | letters | Jema'a | Kaduna | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KCH | prefix | letters | Kachia | Kaduna | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| DKA | prefix | letters | Kaduna North | Kaduna | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| MKA | prefix | letters | Kaduna South | Kaduna | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KGK | prefix | letters | Kagarko | Kaduna | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KJR | prefix | letters | Kajuru | Kaduna | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KRA | prefix | letters | Kaura | Kaduna | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KRU | prefix | letters | Kauru | Kaduna | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| ANC | prefix | letters | Kubau | Kaduna | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| HKY | prefix | letters | Kudan | Kaduna | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| SNK | prefix | letters | Lere | Kaduna | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| MKR | prefix | letters | Makarfi | Kaduna | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| SBG | prefix | letters | Sabon Gari | Kaduna | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GWT | prefix | letters | Sanga | Kaduna | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| MGN | prefix | letters | Soba | Kaduna | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| ZKW | prefix | letters | Zangon Kataf | Kaduna | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| ZAR | prefix | letters | Zaria | Kaduna | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| AJG | prefix | letters | Ajingi | Kano | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| ABS | prefix | letters | Albasu | Kano | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BGW | prefix | letters | Bagwai | Kano | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BBJ | prefix | letters | Bebeji | Kano | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BCH | prefix | letters | Bichi | Kano | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BNK | prefix | letters | Bunkure | Kano | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| DAL | prefix | letters | Dala | Kano | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| DBT | prefix | letters | Dambatta | Kano | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| DKD | prefix | letters | Dawakin Kudu | Kano | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| DTF | prefix | letters | Dawakin Tofa | Kano | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| DGW | prefix | letters | Doguwa | Kano | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| FGE | prefix | letters | Fagge | Kano | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GSW | prefix | letters | Gabasawa | Kano | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. Diferentes listas de colecciones dan el código DSW para Gabasawa. |
| GAK | prefix | letters | Garko | Kano | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GNM | prefix | letters | Garun Mallam | Kano | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GYA | prefix | letters | Gaya | Kano | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GZW | prefix | letters | Gezawa | Kano | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GWL | prefix | letters | Gwale | Kano | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GRZ | prefix | letters | Gwarzo | Kano | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KBK | prefix | letters | Kabo | Kano | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KMC | prefix | letters | Kano Municipal | Kano | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KRY | prefix | letters | Karaye | Kano | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KBY | prefix | letters | Kibiya | Kano | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KKU | prefix | letters | Kiru | Kano | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KBT | prefix | letters | Kumbotso | Kano | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KNC | prefix | letters | Kunchi | Kano | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KUR | prefix | letters | Kura | Kano | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| MDB | prefix | letters | Madobi | Kano | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| MKK | prefix | letters | Makoda | Kano | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| MJB | prefix | letters | Minjibir | Kano | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| NSR | prefix | letters | Nasarawa | Kano | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| RAN | prefix | letters | Rano | Kano | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| RMG | prefix | letters | Rimin Gado | Kano | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| RGG | prefix | letters | Rogo | Kano | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| SNN | prefix | letters | Shanono | Kano | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| SML | prefix | letters | Sumaila | Kano | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| TAK | prefix | letters | Takai | Kano | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| TRN | prefix | letters | Tarauni | Kano | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| TFA | prefix | letters | Tofa | Kano | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. Diferentes listas de colecciones dan el código TEA para Tofa. |
| TYW | prefix | letters | Tsanyawa | Kano | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| TWD | prefix | letters | Tudun Wada | Kano | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| UGG | prefix | letters | Ungogo | Kano | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| WRA | prefix | letters | Warawa | Kano | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| WDL | prefix | letters | Wudil | Kano | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| DTA | suffix | letters | Dambatta | Kano | no | Histórico. Documentado para Dambatta en 2010. Las listas actuales indican DBT. |
| KYR | suffix | letters | Karaye | Kano | no | Histórico. Documentado para Karaye en 2010. Las listas actuales indican KRY. |
| BKR | prefix | letters | Bakori | Katsina | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BAT | prefix | letters | Batagarawa | Katsina | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BTR | prefix | letters | Batsari | Katsina | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BRE | prefix | letters | Baure | Katsina | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BDW | prefix | letters | Bindawa | Katsina | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| CRC | prefix | letters | Charanchi | Katsina | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| DMS | prefix | letters | Dan Musa | Katsina | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| DDM | prefix | letters | Dandume | Katsina | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| DJA | prefix | letters | Danja | Katsina | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| DRA | prefix | letters | Daura | Katsina | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| DTS | prefix | letters | Dutsi | Katsina | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| DTM | prefix | letters | Dutsin-Ma | Katsina | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| FSK | prefix | letters | Faskari | Katsina | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| FTA | prefix | letters | Funtua | Katsina | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| NGW | prefix | letters | Ingawa | Katsina | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| JBY | prefix | letters | Jibia | Katsina | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KFR | prefix | letters | Kafur | Katsina | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KAT | prefix | letters | Kaita | Katsina | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. Kaita hoy. Una lista de 2010 todavía asigna KAT a Katsina; Katsina lleva KTN hoy. |
| KKR | prefix | letters | Kankara | Katsina | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KNK | prefix | letters | Kankia | Katsina | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KTN | prefix | letters | Katsina | Katsina | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KUF | prefix | letters | Kurfi | Katsina | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KSD | prefix | letters | Kusada | Katsina | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| MDW | prefix | letters | Mai'Adua | Katsina | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| MLF | prefix | letters | Malumfashi | Katsina | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. Diferentes listas de colecciones dan el código MNF para Malumfashi. |
| MAN | prefix | letters | Mani | Katsina | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| MSH | prefix | letters | Mashi | Katsina | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| MTZ | prefix | letters | Matazu | Katsina | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| MSW | prefix | letters | Musawa | Katsina | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| RMY | prefix | letters | Rimi | Katsina | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| SBA | prefix | letters | Sabuwa | Katsina | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| SFN | prefix | letters | Safana | Katsina | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| SDM | prefix | letters | Sandamu | Katsina | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| ZNG | prefix | letters | Zango | Katsina | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BSR | suffix | letters | Batsari | Katsina | no | Histórico. Documentado para Batsari en 2010. Las listas actuales indican BTR. |
| DNJ | suffix | letters | Danja | Katsina | no | Histórico. Documentado para Danja en 2010. Las listas actuales indican DJA. |
| DSM | suffix | letters | Dutsin-Ma | Katsina | no | Histórico. Documentado para Dutsin Ma en 2010. Las listas actuales indican DTM. |
| KTB | suffix | letters | Kaita | Katsina | no | Histórico. 2010 documentado para Kaita. Las listas actuales mencionan KAT; KAT todavía se llamaba Katsina en 2010. |
| KAT | suffix | letters | Katsina | Katsina | no | Histórico. 2010 documentado para Katsina. Hoy KAT se refiere a Kaita; Katsina lleva KTN. |
| KRF | suffix | letters | Kurfi | Katsina | no | Histórico. Documentado en 2010 para Kurfi (Kufi). Hoy, el KRF se refiere a Kirfi en Bauchi; Kurfi viste KUF. |
| MAZ | suffix | letters | Matazu | Katsina | no | Histórico. Documentado para Matazu en 2010. Las listas actuales indican MTZ. |
| RRM | suffix | letters | Rimi | Katsina | no | Histórico. Documentado para Rimi en 2010. Las listas actuales indican RMY. |
| ZAN | suffix | letters | Zango | Katsina | no | Histórico. Documentado para Zango en 2010. Las listas actuales indican ZNG. |
| ALR | prefix | letters | Aleiro | Kebbi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KGW | prefix | letters | Arewa-Dandi | Kebbi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| ARG | prefix | letters | Argungu | Kebbi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| AUG | prefix | letters | Augie | Kebbi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BGD | prefix | letters | Bagudo | Kebbi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BRK | prefix | letters | Birnin Kebbi | Kebbi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BNZ | prefix | letters | Bunza | Kebbi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KMB | prefix | letters | Dandi | Kebbi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| MHT | prefix | letters | Fakai | Kebbi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GWN | prefix | letters | Gwandu | Kebbi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| JEG | prefix | letters | Jega | Kebbi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KLG | prefix | letters | Kalgo | Kebbi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BES | prefix | letters | Koko/Besse | Kebbi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| MYM | prefix | letters | Maiyama | Kebbi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| WRR | prefix | letters | Ngaski | Kebbi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| DRD | prefix | letters | Sakaba | Kebbi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| SNA | prefix | letters | Shanga | Kebbi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| DKG | prefix | letters | Suru | Kebbi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| RBH | prefix | letters | Wasagu/Danko | Kebbi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| YLW | prefix | letters | Yauri | Kebbi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| ZUR | prefix | letters | Zuru | Kebbi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| SKB | suffix | letters | Sakaba | Kebbi | no | Histórico. Documentado para Sakaba en 2010. Las listas actuales indican DRD. |
| DAV | prefix | letters | Adavi | Kogi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| AJA | prefix | letters | Ajaokuta | Kogi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KPA | prefix | letters | Ankpa | Kogi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BAS | prefix | letters | Bassa | Kogi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KNA | prefix | letters | Dekina | Kogi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| NDG | prefix | letters | Ibaji | Kogi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| DAH | prefix | letters | Idah | Kogi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| AJK | prefix | letters | Igalamela-Odolu | Kogi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| JMU | prefix | letters | Ijumu | Kogi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KAB | prefix | letters | Kabba/Bunu | Kogi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KKF | prefix | letters | Kogi | Kogi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| LKJ | prefix | letters | Lokoja | Kogi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| MPA | prefix | letters | Mopa-Muro | Kogi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KFU | prefix | letters | Ofu | Kogi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KPF | prefix | letters | Ogori/Magongo | Kogi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KKH | prefix | letters | Okehi | Kogi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KNE | prefix | letters | Okene | Kogi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| LAM | prefix | letters | Olamaboro | Kogi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BJK | prefix | letters | Omala | Kogi | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| SAN | prefix | letters | Yagba East | Kogi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. La ciudad principal, Isanlu, pertenece a Yagba East. Varias listas intercambian las dos LGA de Yagba. |
| ERE | prefix | letters | Yagba West | Kogi | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. La ciudad principal, Odo Ere, pertenece a Yagba West. Varias listas intercambian Yagba West y Yagba East. |
| GMN | suffix | letters | Adavi | Kogi | no | Histórico. Documentado para Adavi (Ogaminana) en 2010. Las listas actuales indican DAV. |
| DKN | suffix | letters | Dekina | Kogi | no | Histórico. Documentado para Dekina en 2010. Las listas actuales indican KNA. |
| YAR | suffix | letters | Ijumu | Kogi | no | Histórico. Documentado para Ijumu (Iyara) en 2010. Las listas actuales indican JMU. |
| KHK | suffix | letters | Okehi | Kogi | no | Histórico. Documentado para Okehi (Obangede) en 2010. Las listas actuales indican KKH. |
| AFN | prefix | letters | Asa | Kwara | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KSB | prefix | letters | Baruten | Kwara | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| LAF | prefix | letters | Edu | Kwara | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| ARP | prefix | letters | Ekiti | Kwara | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| SHA | prefix | letters | Ifelodun | Kwara | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KEY | prefix | letters | Ilorin East | Kwara | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| FUF | prefix | letters | Ilorin South | Kwara | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| LRN | prefix | letters | Ilorin West | Kwara | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| MUN | prefix | letters | Irepodun | Kwara | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| WSN | prefix | letters | Isin | Kwara | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KMA | prefix | letters | Kaiama | Kwara | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BDU | prefix | letters | Moro | Kwara | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| FFA | prefix | letters | Offa | Kwara | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| LFF | prefix | letters | Oke Ero | Kwara | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| LEM | prefix | letters | Oyun | Kwara | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| PTG | prefix | letters | Pategi | Kwara | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GGE | prefix | letters | Agege | Lagos | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| AGL | prefix | letters | Ajeromi-Ifelodun | Lagos | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KTU | prefix | letters | Alimosho | Lagos | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| FST | prefix | letters | Amuwo-Odofin | Lagos | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| APP | prefix | letters | Apapa | Lagos | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BDG | prefix | letters | Badagry | Lagos | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| EPE | prefix | letters | Epe | Lagos | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| EKY | prefix | letters | Eti-Osa | Lagos | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| AKD | prefix | letters | Ibeju-Lekki | Lagos | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| FKJ | prefix | letters | Ifako-Ijaiye | Lagos | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KJA | prefix | letters | Ikeja | Lagos | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KRD | prefix | letters | Ikorodu | Lagos | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KSF | prefix | letters | Kosofe | Lagos | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| AAA | prefix | letters | Lagos Island | Lagos | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| LND | prefix | letters | Lagos Mainland | Lagos | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| MUS | prefix | letters | Mushin | Lagos | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| JJJ | prefix | letters | Ojo | Lagos | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| LSD | prefix | letters | Oshodi-Isolo | Lagos | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| SMK | prefix | letters | Shomolu | Lagos | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| LSR | prefix | letters | Surulere | Lagos | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| D | suffix | letters | Ikorodu | Lagos | no | Histórico. Código de ubicación de Ikorodu en el sistema anterior a 1992, ejemplo LA 1570 D. |
| LGS | suffix | letters | Lagos Island | Lagos | no | Histórico. Documentado para Lagos Island en 2010. Las listas posteriores y actuales indican AAA. |
| LBA | suffix | letters | Ojo | Lagos | no | Histórico. Documentado para Ojo en 2010. Las listas posteriores y actuales indican JJJ. |
| SHM | suffix | letters | Shomolu | Lagos | no | Histórico. 2010 documentado para Somolu o Shomolu. Hoy SHM se refiere a Shongom en Gombe; Shomolu usa SMK. |
| AKW | prefix | letters | Akwanga | Nasarawa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| AWE | prefix | letters | Awe | Nasarawa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| DMA | prefix | letters | Doma | Nasarawa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KRV | prefix | letters | Karu | Nasarawa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KEN | prefix | letters | Keana | Nasarawa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KEF | prefix | letters | Keffi | Nasarawa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GRU | prefix | letters | Kokona | Nasarawa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| LFA | prefix | letters | Lafia | Nasarawa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| NSW | prefix | letters | Nasarawa | Nasarawa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| NEG | prefix | letters | Nasarawa Eggon | Nasarawa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| NBB | prefix | letters | Obi | Nasarawa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| NTT | prefix | letters | Toto | Nasarawa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| WAM | prefix | letters | Wamba | Nasarawa | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| PBB | suffix | letters | Obi | Nasarawa | no | Histórico. 2010 fue liderado por Plateau para Obi; Obi está ahora en Nasarawa. Las listas actuales mencionan a NBB. |
| PTT | suffix | letters | Toto | Nasarawa | no | Histórico. 2010 por debajo del nivel normal para Toto; Toto está ahora en Nasarawa. Las listas actuales llaman a NTT. |
| AGA | prefix | letters | Agaie | Niger | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| AGR | prefix | letters | Agwara | Niger | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BDA | prefix | letters | Bida | Niger | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| NBS | prefix | letters | Borgu | Niger | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| MAK | prefix | letters | Bosso | Niger | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| MNA | prefix | letters | Chanchaga | Niger | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| ENG | prefix | letters | Edati | Niger | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| LMU | prefix | letters | Gbako | Niger | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GWU | prefix | letters | Gurara | Niger | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KHA | prefix | letters | Katcha | Niger | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KNT | prefix | letters | Kontagora | Niger | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| LAP | prefix | letters | Lapai | Niger | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KUG | prefix | letters | Lavun | Niger | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| NAS | prefix | letters | Magama | Niger | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BMG | prefix | letters | Mariga | Niger | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| MSG | prefix | letters | Mashegu | Niger | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| MKW | prefix | letters | Mokwa | Niger | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| SRP | prefix | letters | Munya | Niger | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| PAK | prefix | letters | Paikoro | Niger | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KAG | prefix | letters | Rafi | Niger | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| RJA | prefix | letters | Rijau | Niger | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KUT | prefix | letters | Shiroro | Niger | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| SUL | prefix | letters | Suleja | Niger | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| WSE | prefix | letters | Tafa | Niger | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| WSH | prefix | letters | Wushishi | Niger | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. Diferentes listas de colecciones dan el código WSU para Wushishi. |
| BKY | suffix | letters | Bosso | Niger | no | Histórico. Documentado para Bosso (Maikunkele) en 2010. Las listas actuales indican MAK. |
| LGM | suffix | letters | Gbako | Niger | no | Histórico. Documentado para Gbako (Lemu) en 2010. Las listas actuales indican LMU. |
| BD | prefix | letters | Bendel | Nigeria | no | Histórico. Código estatal del antiguo Bendel, ejemplo BD 6662 BB. |
| BYA | prefix | letters | Jos | Nigeria | no | Histórico. Atestiguado como Código de la ciudad de Jos a principios de la década de 1960. |
| LA | prefix | letters | Lagos | Nigeria | no | Histórico. Registrado como registro de Lagos en la década de 1950; posterior código del estado de Lagos, aproximadamente LA 1570 D. |
| ON | prefix | letters | Onitsha | Nigeria | no | Histórico. Registrado como registro de Onitsha en la década de 1940. |
| AKM | prefix | letters | Abeokuta North | Ogun | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| AAB | prefix | letters | Abeokuta South | Ogun | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| TTD | prefix | letters | Ado-Odo/Ota | Ogun | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. Diferentes listas de colección llaman al código OTA para Ado-Odo/Ota. |
| TRE | prefix | letters | Ewekoro | Ogun | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| FFF | prefix | letters | Ifo | Ogun | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GBE | prefix | letters | Ijebu East | Ogun | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| JGB | prefix | letters | Ijebu North | Ogun | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| TTN | prefix | letters | Ijebu North East | Ogun | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. Diferentes listas de recolección dan el código JNE para Ijebu North East. |
| JBD | prefix | letters | Ijebu Ode | Ogun | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KNN | prefix | letters | Ikenne | Ogun | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| MEK | prefix | letters | Imeko Afon | Ogun | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| PKA | prefix | letters | Ipokia | Ogun | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| WDE | prefix | letters | Obafemi Owode | Ogun | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| DED | prefix | letters | Odeda | Ogun | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| DGB | prefix | letters | Odogbolu | Ogun | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| ABG | prefix | letters | Ogun Waterside | Ogun | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| SRA | prefix | letters | Remo North | Ogun | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. Diferentes listas de recogida dan el código JRM para Remo Norte. |
| SGM | prefix | letters | Shagamu | Ogun | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. Diferentes listas de colecciones dan el código SMG para Shagamu. |
| AYE | prefix | letters | Yewa North | Ogun | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| LAR | prefix | letters | Yewa South | Ogun | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KAA | prefix | letters | Akoko North-East | Ondo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. Listas actuales de Ondo y la ciudad principal de Ikare: Akoko Noreste. Una lista de 2010 asigna KAA a Akoko South y Oka respectivamente. |
| ANG | prefix | letters | Akoko North-West | Ondo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| SUA | prefix | letters | Akoko South-East | Ondo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. La ciudad principal, Isua, pertenece al sureste de Akoko. Otras listas mencionan SUA para Akoko South o Akoko South-West. |
| KAK | prefix | letters | Akoko South-West | Ondo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. La ciudad principal, Oka Akoko, pertenece al suroeste de Akoko. Otras listas mencionan KAK para Akoko Noreste o Akoko Norte. |
| JTA | prefix | letters | Akure North | Ondo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. La ciudad principal, Ita Ogbolu, pertenece a Akure North. Varias listas intercambian las dos LGA de Akure. |
| AKR | prefix | letters | Akure South | Ondo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. La capital, Akure, pertenece a Akure Sur. Varias listas intercambian Akure South y Akure North. |
| GKB | prefix | letters | Ese Odo | Ondo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| WEN | prefix | letters | Idanre | Ondo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| FGB | prefix | letters | Ifedore | Ondo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GBA | prefix | letters | Ilaje | Ondo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. Ilaje, también conocido como Igbokoda o incorrectamente Ijaye en una lista. Una lista de colección de 2026 omite a Ilaje. |
| LEL | prefix | letters | Ile-Oluji/Okeigbo | Ondo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| REL | prefix | letters | Irele | Ondo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| REE | prefix | letters | Odigbo | Ondo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. Diferentes listas de colecciones dan el código REF para Odigbo. |
| KTP | prefix | letters | Okitipupa | Ondo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BDR | prefix | letters | Ondo East | Ondo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| NND | prefix | letters | Ondo West | Ondo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| FFN | prefix | letters | Ose | Ondo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| WWW | prefix | letters | Owo | Ondo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GBN | prefix | letters | Aiyedaade | Osun | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| LGB | prefix | letters | Aiyedire | Osun | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| PRN | prefix | letters | Atakunmosa East | Osun | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| SSU | prefix | letters | Atakunmosa West | Osun | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| TAN | prefix | letters | Boluwaduro | Osun | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| RGB | prefix | letters | Boripe | Osun | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| EDT | prefix | letters | Ede North | Osun | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| EDE | prefix | letters | Ede South | Osun | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| AAW | prefix | letters | Egbedore | Osun | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| EJG | prefix | letters | Ejigbo | Osun | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| FFE | prefix | letters | Ife Central | Osun | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| FEE | prefix | letters | Ife East | Osun | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| PMD | prefix | letters | Ife North | Osun | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| FTD | prefix | letters | Ife South | Osun | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| FDY | prefix | letters | Ifedayo | Osun | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KNR | prefix | letters | Ifelodun | Osun | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| LRG | prefix | letters | Ila | Osun | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| LES | prefix | letters | Ilesa East | Osun | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| LEW | prefix | letters | Ilesa West | Osun | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| RLG | prefix | letters | Irepodun | Osun | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KRE | prefix | letters | Irewole | Osun | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| APM | prefix | letters | Isokan | Osun | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| WWD | prefix | letters | Iwo | Osun | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BKN | prefix | letters | Obokun | Osun | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| DTN | prefix | letters | Odo-Otin | Osun | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BDS | prefix | letters | Ola-Oluwa | Osun | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GNN | prefix | letters | Olorunda | Osun | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| JJS | prefix | letters | Oriade | Osun | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| FNN | prefix | letters | Orolu | Osun | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| SGB | prefix | letters | Osogbo | Osun | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| LEF | suffix | letters | Ife Central | Osun | no | Histórico. Documentado para Ife Central (Ile-Ife) en 2010. Las listas actuales indican FFE. |
| JBL | prefix | letters | Afijio | Oyo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| MNY | prefix | letters | Akinyele | Oyo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| FMT | prefix | letters | Atiba | Oyo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| TDE | prefix | letters | Atisbo | Oyo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| EGB | prefix | letters | Egbeda | Oyo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BDJ | prefix | letters | Ibadan North | Oyo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| AGG | prefix | letters | Ibadan North-East | Oyo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| NRK | prefix | letters | Ibadan North-West | Oyo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. Diferentes listas de recopilación dan el código MRK para Ibadan North-West. |
| MAP | prefix | letters | Ibadan South-East | Oyo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| LUY | prefix | letters | Ibadan South-West | Oyo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| IRP | prefix | letters | Ibarapa Central | Oyo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. La capital Igbo-Ora pertenece a Ibarapa Central. Varias listas mueven los tres códigos de Ibarapa. |
| RUW | prefix | letters | Ibarapa East | Oyo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. La ciudad principal, Eruwa, pertenece al este de Ibarapa. Varias listas mueven los tres códigos de Ibarapa. |
| AYT | prefix | letters | Ibarapa North | Oyo | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. El pueblo principal de Ayete pertenece a Ibarapa Norte. Varias listas mueven los tres códigos de Ibarapa. |
| DDA | prefix | letters | Ido | Oyo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KSH | prefix | letters | Irepo | Oyo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| SEY | prefix | letters | Iseyin | Oyo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| TUT | prefix | letters | Itesiwaju | Oyo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| WEL | prefix | letters | Iwajowa | Oyo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KEH | prefix | letters | Kajola | Oyo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| YNF | prefix | letters | Lagelu | Oyo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KNH | prefix | letters | Ogbomosho North | Oyo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| AME | prefix | letters | Ogbomosho South | Oyo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| AJW | prefix | letters | Ogo Oluwa | Oyo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GBY | prefix | letters | Olorunsogo | Oyo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| YRE | prefix | letters | Oluyole | Oyo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| AKN | prefix | letters | Ona Ara | Oyo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GBH | prefix | letters | Orelope | Oyo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KKY | prefix | letters | Orire | Oyo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| YYY | prefix | letters | Oyo East | Oyo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| JND | prefix | letters | Oyo West | Oyo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GMD | prefix | letters | Saki East | Oyo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| SHK | prefix | letters | Saki West | Oyo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| RSD | prefix | letters | Surulere | Oyo | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GBR | prefix | letters | Ifeloju | Oyo | no | Histórico. documentado como Ifeloju (Igbo-Ora) en 2010; 2019 y 2020 siguen siendo igbo-ora. Ibarapa Norte fue creado en 1996 a partir del antiguo Ifeloju. Los directorios actuales tienen el código IRP para Igbo-Ora o Ibarapa Central. |
| SAB | suffix | letters | Ogbomosho North | Oyo | no | Histórico. Documentado para Ogbomoso North (Sabo) en 2010. Las listas actuales indican KNH. |
| OY | prefix | letters | Oyo | Oyo | no | Histórico. Código de estado de Oyo en el sistema anterior a 1992, ejemplo OY 7744 YY. |
| YY | suffix | letters | Oyo | Oyo | no | Histórico. Código de ciudad de Oyo en el sistema anterior a 1992, ejemplo OY 7744 YY. |
| BLD | prefix | letters | Barkin Ladi | Plateau | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BSA | prefix | letters | Bassa | Plateau | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BKK | prefix | letters | Bokkos | Plateau | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| ANW | prefix | letters | Jos East | Plateau | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| JJN | prefix | letters | Jos North | Plateau | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BUU | prefix | letters | Jos South | Plateau | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| DNG | prefix | letters | Kanam | Plateau | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KWK | prefix | letters | Kanke | Plateau | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| LGT | prefix | letters | Langtang North | Plateau | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| MBD | prefix | letters | Langtang South | Plateau | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| MGU | prefix | letters | Mangu | Plateau | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| TNK | prefix | letters | Mikang | Plateau | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| PKN | prefix | letters | Pankshin | Plateau | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| QAP | prefix | letters | Qua'an-Pan | Plateau | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| RYM | prefix | letters | Riyom | Plateau | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| SHD | prefix | letters | Shendam | Plateau | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| WAS | prefix | letters | Wase | Plateau | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| ABU | prefix | letters | Abua-Odual | Rivers | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| AHD | prefix | letters | Ahoada East | Rivers | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KNM | prefix | letters | Ahoada West | Rivers | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| ABM | prefix | letters | Akuku Toru | Rivers | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| NDN | prefix | letters | Andoni | Rivers | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BGM | prefix | letters | Asari Toru | Rivers | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BNY | prefix | letters | Bonny | Rivers | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| DEG | prefix | letters | Degema | Rivers | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| NCH | prefix | letters | Eleme | Rivers | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| MHA | prefix | letters | Emohua | Rivers | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KHE | prefix | letters | Etche | Rivers | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KPR | prefix | letters | Gokana | Rivers | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| SKP | prefix | letters | Ikwerre | Rivers | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BRR | prefix | letters | Khana | Rivers | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| RUM | prefix | letters | Obio-Akpor | Rivers | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| RGM | prefix | letters | Ogba-Egbema-Ndoni | Rivers | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GGU | prefix | letters | Ogu-Bolo | Rivers | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KRK | prefix | letters | Okrika | Rivers | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BER | prefix | letters | Omuma | Rivers | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| PBT | prefix | letters | Opobo-Nkoro | Rivers | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| AFM | prefix | letters | Oyigbo | Rivers | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| PHC | prefix | letters | Port Harcourt | Rivers | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| SKN | prefix | letters | Tai | Rivers | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| DBU | suffix | letters | Diobu | Rivers | no | Histórico. Incluido en 2010 como distrito de matriculación de Diobu en Rivers. Diobu es un distrito de Port Harcourt, no una LGA separada. |
| BNJ | prefix | letters | Binji | Sokoto | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. Diferentes listas de colecciones dan el código BJN para Binji. |
| BDN | prefix | letters | Bodinga | Sokoto | sí | Desde 2011 prefijo; de 1992 a 2011 el mismo código LGA estuvo al final. Diferentes listas de recogida dan el código DBN para Bodinga. |
| DGS | prefix | letters | Dange Shuni | Sokoto | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GAD | prefix | letters | Gada | Sokoto | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GRY | prefix | letters | Goronyo | Sokoto | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BLE | prefix | letters | Gudu | Sokoto | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GWD | prefix | letters | Gwadabawa | Sokoto | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| LLA | prefix | letters | Illela | Sokoto | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| SAA | prefix | letters | Isa | Sokoto | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KBE | prefix | letters | Kebbe | Sokoto | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KWR | prefix | letters | Kware | Sokoto | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| RBA | prefix | letters | Rabah | Sokoto | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| SBN | prefix | letters | Sabon Birni | Sokoto | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| SGR | prefix | letters | Shagari | Sokoto | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| SLM | prefix | letters | Silame | Sokoto | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| SKK | prefix | letters | Sokoto North | Sokoto | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| SRZ | prefix | letters | Sokoto South | Sokoto | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| TBW | prefix | letters | Tambuwal | Sokoto | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| TGZ | prefix | letters | Tangaza | Sokoto | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| TRT | prefix | letters | Tureta | Sokoto | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| WMK | prefix | letters | Wamakko | Sokoto | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| WRN | prefix | letters | Wurno | Sokoto | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| YYB | prefix | letters | Yabo | Sokoto | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| TSW | suffix | letters | Tambuwal | Sokoto | no | Histórico. Documentado para Tambuwal en 2010. Las listas actuales indican TBW. |
| ARD | prefix | letters | Ardo Kola | Taraba | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BAL | prefix | letters | Bali | Taraba | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| DGA | prefix | letters | Donga | Taraba | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GKA | prefix | letters | Gashaka | Taraba | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GAS | prefix | letters | Gassol | Taraba | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BBB | prefix | letters | Ibi | Taraba | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| JAL | prefix | letters | Jalingo | Taraba | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KLD | prefix | letters | Karim Lamido | Taraba | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KRM | prefix | letters | Kurmi | Taraba | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| LAU | prefix | letters | Lau | Taraba | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| SDA | prefix | letters | Sardauna | Taraba | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| TTM | prefix | letters | Takum | Taraba | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| USS | prefix | letters | Ussa | Taraba | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| WKR | prefix | letters | Wukari | Taraba | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| YRR | prefix | letters | Yorro | Taraba | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| TZG | prefix | letters | Zing | Taraba | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GBU | suffix | letters | Sardauna | Taraba | no | Histórico. Documentado para Sardauna (Gembu) en 2010. Las listas actuales indican SDA. |
| WD | prefix | letters | Ondo | Western Region | no | Histórico. Documentado para vehículos de Ondo en la antigua Región Occidental, ejemplo WD 124. |
| GSH | prefix | letters | Bade | Yobe | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| DPH | prefix | letters | Bursari | Yobe | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| DTR | prefix | letters | Damaturu | Yobe | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| FKA | prefix | letters | Fika | Yobe | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| FUN | prefix | letters | Fune | Yobe | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GDM | prefix | letters | Geidam | Yobe | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GJB | prefix | letters | Gujba | Yobe | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GLN | prefix | letters | Gulani | Yobe | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| JAK | prefix | letters | Jakusko | Yobe | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KRS | prefix | letters | Karasuwa | Yobe | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| MCN | prefix | letters | Machina | Yobe | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| NNR | prefix | letters | Nangere | Yobe | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| NGU | prefix | letters | Nguru | Yobe | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| PKM | prefix | letters | Potiskum | Yobe | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| TMW | prefix | letters | Tarmuwa | Yobe | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| YUN | prefix | letters | Yunusari | Yobe | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| YSF | prefix | letters | Yusufari | Yobe | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| ANK | prefix | letters | Anka | Zamfara | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BKA | prefix | letters | Bakura | Zamfara | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BMJ | prefix | letters | Birnin Magaji/Kiyawa | Zamfara | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BKM | prefix | letters | Bukkuyum | Zamfara | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| BUG | prefix | letters | Bungudu | Zamfara | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GMM | prefix | letters | Gummi | Zamfara | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| GUS | prefix | letters | Gusau | Zamfara | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| KRN | prefix | letters | Kaura-Namoda | Zamfara | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| MRD | prefix | letters | Maradun | Zamfara | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| MRR | prefix | letters | Maru | Zamfara | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| SKF | prefix | letters | Shinkafi | Zamfara | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| TMA | prefix | letters | Talata-Mafara | Zamfara | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| TSF | prefix | letters | Tsafe | Zamfara | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| ZRM | prefix | letters | Zurmi | Zamfara | sí | Prefijo desde 2011; de 1992 a 2011 el mismo código LGA iba al final. |
| STS | suffix | letters | Tsafe | Zamfara | no | Histórico. Dirigió a Sokoto para Tsafe en 2010; Tsafe está ahora en Zamfara. Las listas actuales llaman TSF. |
