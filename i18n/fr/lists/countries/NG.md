# Nigéria (NG)

- Continent : Afrique
- Entrées : 838 (777 actives, 61 inactives)
- Données : [`NG.json`](../../data/countries/NG.json)
- Notes : [`NG.md`](../../notes/NG.md)
- Sources : [`NG.md`](../../sources/NG.md)

## Informations complémentaires

# Nigéria (NG)

## Système actuel
Depuis 1992, les plaques civiles portent un code LGA à trois lettres. De 1992 à 2011, il figurait à la fin (`AB123-CDE`, `position: suffix`). Depuis le changement de 2011, ce même code figure au début (`ABC-123DE`, `position: prefix`). L'État apparaît sur la plaque sous la forme de son nom et de son slogan, et non comme un code régional distinct dans le format civil actuel.

Le Nigeria compte 36 États et le Federal Capital Territory, qui regroupent au total 768 Local Government Areas et 6 Area Councils. Le jeu de données contient ces 774 codes, plus trois autres codes d'immatriculation du FCT : RSH Karshi, RBC Rubochi et YAB Yaba. Aucun de ces trois codes ne correspond à l'un des six Area Councils prévus par la loi.

`region_name` est le nom anglais de la LGA. `parent_region` est l'État ou le Federal Capital Territory. Lorsque des listes attribuent le même code à des LGA différentes, le chef-lieu attesté est déterminant : Agbor = Ika South, Owa-Oyibu = Ika North East, Odo Ere = Yagba West, Isanlu = Yagba East, Eruwa = Ibarapa East, Igbo-Ora = Ibarapa Central, Ayete = Ibarapa North, Akure = Akure South, Ikare = Akoko North-East, Oka Akoko = Akoko South-West, Isua = Akoko South-East.

## Listes compilées divergentes
Une seconde famille de listes intervertit, pour plusieurs LGA, des lettres ou l'attribution. Le code retenu est celui que donnent à la fois la liste de plaques de 2010 et le répertoire de 2026, pour autant que le chef-lieu concorde. Les codes divergents ne sont pas répertoriés comme des entrées distinctes :

- Orsu AWT au lieu d'AWD ; Bodinga DBN au lieu de BDN ; Binji BJN au lieu de BNJ ; Uhunmwonde HER au lieu d'EHR ; Gabasawa DSW au lieu de GSW ; Akamkpa RAM au lieu de KAM ; Ikole RLE au lieu de KLE ; Malumfashi MNF au lieu de MLF ; Ibadan North-West MRK au lieu de NRK ; Odigbo REF au lieu de REE ; Shagamu SMG au lieu de SGM ; Remo North JRM au lieu de SRA ; Tofa TEA au lieu de TFA ; Ado-Odo/Ota OTA au lieu de TTD ; Ijebu North East JNE au lieu de TTN ; Wushishi WSU au lieu de WSH.
- La même famille de listes intervertit Ika, Yagba, Akure, Akoko et Ibarapa. Ilaje y manque ; le code GBA est attesté ailleurs pour Ilaje ou Igbokoda.

## Historique
Les codes LGA remplacés de la liste de 2010 sont enregistrés avec `is_active: false` lorsque les répertoires actuels indiquent un autre code pour la même LGA. Lorsqu'une liste de 2019 ou de 2020 donnait encore l'ancien code comme préfixe actuel, la valeur est `position: prefix` ; sinon, c'est `suffix`, pour le système en vigueur jusqu'en 2011.

Codes réutilisés :
- KAT : Katsina en 2010, aujourd'hui Kaita. Katsina porte le code KTN.
- KRF : Kurfi dans l'État de Katsina en 2010, aujourd'hui Kirfi dans l'État de Bauchi. Kurfi porte le code KUF.
- SHM : Shomolu dans l'État de Lagos en 2010, aujourd'hui Shongom dans l'État de Gombe. Shomolu porte le code SMK.

Avant 1992, il existait des codes régionaux et municipaux. Sont attestés et inclus : LA Lagos, ON Onitsha, BYA Jos, WD Ondo, ENC Enugu, OY et YY pour Oyo, BD et BB pour Bendel et Benin City respectivement, ainsi que D pour Ikorodu.

## Non enregistré
- Plaques gouvernementales, militaires, de police, diplomatiques, consulaires et de concessionnaire.
- Plaques personnalisées.
- Les mentions BA et LA figurant dans un tableau de Wikipédia n'ont pas été retenues comme codes civils distincts ; dans le format actuel, l'État figure sur la plaque sous son nom.

## Lacunes
- Il n'existe pas de liste complète des codes pour la période antérieure à 1992. Non retenus : OO, dont l'attribution à Abuja n'est que supposée ; Z, attesté uniquement par la photo d'un véhicule à Zaria ; WAC, décrit comme une plaque d'Oyo mais non identifié comme code de localité ; OG…E pour Ake Abeokuta, car la lettre de région et la lettre de localité ne sont attestées qu'ensemble ; LAB, non identifié.
- Codes de la liste de 2010 non retenus, car l'indication du lieu est ambiguë : AED Ekpe-Atai, APB Adoni/Opobo, AUQ Uquo-Ibeno.
- La liste de 2010 attribue KAA à Oka ou Akoko South et KAK à Ikare ou Akoko North East. Des listes plus récentes d'Ondo attribuent KAA à Ikare et KAK à Oka. C'est l'attribution la plus récente qui a été retenue comme actuelle ; un éventuel changement de signification antérieur n'est pas répertorié séparément comme entrée historique.
- Le maintien de l'attribution d'EKD et de DWN après 2011 n'est attesté que par des listes de 2020, et non par une liste officielle des remplacements. Ils sont répertoriés comme historiques, car les répertoires de 2025 et de 2026 indiquent AKA et SGD.
- Aucune liste officielle complète des codes LGA établie par le FRSC n'a pu être consultée.

## Sources

# Sources NG (consultées en décembre 2026)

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

## Codes d'immatriculation

| Code | Position | Type | Région | Région de rattachement | Actif | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| EZA | prefix | letters | Aba North | Abia | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| ABA | prefix | letters | Aba South | Abia | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| ACH | prefix | letters | Arochukwu | Abia | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BND | prefix | letters | Bende | Abia | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KWU | prefix | letters | Ikwuano | Abia | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KPU | prefix | letters | Isiala Ngwa North | Abia | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| MBA | prefix | letters | Isiala Ngwa South | Abia | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| MBL | prefix | letters | Isuikwuato | Abia | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| NGK | prefix | letters | Obi Ngwa | Abia | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| HAF | prefix | letters | Ohafia | Abia | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| SSM | prefix | letters | Osisioma Ngwa | Abia | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GWB | prefix | letters | Ugwunagbo | Abia | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KEK | prefix | letters | Ukwa East | Abia | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KKE | prefix | letters | Ukwa West | Abia | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| UNC | prefix | letters | Umu Nneochi | Abia | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| UMA | prefix | letters | Umuahia North | Abia | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| APR | prefix | letters | Umuahia South | Abia | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| DSA | prefix | letters | Demsa | Adamawa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| FUR | prefix | letters | Fufore | Adamawa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GAN | prefix | letters | Ganye | Adamawa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GRE | prefix | letters | Girei | Adamawa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GMB | prefix | letters | Gombi | Adamawa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GUY | prefix | letters | Guyuk | Adamawa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| HNG | prefix | letters | Hong | Adamawa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| JAD | prefix | letters | Jada | Adamawa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| LMR | prefix | letters | Lamurde | Adamawa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| MDG | prefix | letters | Madagali | Adamawa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| MAH | prefix | letters | Maiha | Adamawa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| MWA | prefix | letters | Mayo-Belwa | Adamawa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| MCH | prefix | letters | Michika | Adamawa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| MUB | prefix | letters | Mubi North | Adamawa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GYL | prefix | letters | Mubi South | Adamawa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| NUM | prefix | letters | Numan | Adamawa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| SHG | prefix | letters | Shelleng | Adamawa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| SNG | prefix | letters | Song | Adamawa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| TNG | prefix | letters | Toungo | Adamawa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| JMT | prefix | letters | Yola North | Adamawa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| YLA | prefix | letters | Yola South | Adamawa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| ABK | prefix | letters | Abak | Akwa Ibom | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KRT | prefix | letters | Eastern Obolo | Akwa Ibom | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KET | prefix | letters | Eket | Akwa Ibom | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KST | prefix | letters | Esit Eket | Akwa Ibom | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| AFH | prefix | letters | Essien Udim | Akwa Ibom | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| AEE | prefix | letters | Etim Ekpo | Akwa Ibom | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| ETN | prefix | letters | Etinan | Akwa Ibom | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| PNG | prefix | letters | Ibeno | Akwa Ibom | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| NGD | prefix | letters | Ibesikpo Asutan | Akwa Ibom | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BMT | prefix | letters | Ibiono-Ibom | Akwa Ibom | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| NYA | prefix | letters | Ika | Akwa Ibom | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KKN | prefix | letters | Ikono | Akwa Ibom | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KTS | prefix | letters | Ikot Abasi | Akwa Ibom | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KTE | prefix | letters | Ikot Ekpene | Akwa Ibom | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| DRK | prefix | letters | Ini | Akwa Ibom | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| TTU | prefix | letters | Itu | Akwa Ibom | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| ENW | prefix | letters | Mbo | Akwa Ibom | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| MKP | prefix | letters | Mkpat-Enin | Akwa Ibom | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| TAI | prefix | letters | Nsit-Atai | Akwa Ibom | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| AFG | prefix | letters | Nsit-Ibom | Akwa Ibom | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KTD | prefix | letters | Nsit-Ubium | Akwa Ibom | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| NTE | prefix | letters | Obot Akara | Akwa Ibom | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KPD | prefix | letters | Okobo | Akwa Ibom | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| ABT | prefix | letters | Onna | Akwa Ibom | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| RNN | prefix | letters | Oron | Akwa Ibom | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KTM | prefix | letters | Oruk Anam | Akwa Ibom | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| EYF | prefix | letters | Udung-Uko | Akwa Ibom | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KPK | prefix | letters | Ukanafun | Akwa Ibom | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| DUU | prefix | letters | Uruan | Akwa Ibom | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| UFG | prefix | letters | Urue-Offong/Oruko | Akwa Ibom | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| UYY | prefix | letters | Uyo | Akwa Ibom | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KTK | suffix | letters | Ukanafun | Akwa Ibom | non | Historique. Attesté pour Ukanafun (Ikot Akpa Nkuk) en 2010. Les listes actuelles indiquent KPK. |
| AGU | prefix | letters | Aguata | Anambra | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| AAH | prefix | letters | Anambra East | Anambra | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| NZM | prefix | letters | Anambra West | Anambra | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| NEN | prefix | letters | Anaocha | Anambra | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| ACA | prefix | letters | Awka North | Anambra | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| AWK | prefix | letters | Awka South | Anambra | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| NKK | prefix | letters | Ayamelum | Anambra | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KPP | prefix | letters | Dunukofia | Anambra | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| ZBL | prefix | letters | Ekwusigo | Anambra | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GDD | prefix | letters | Idemili North | Anambra | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| JJT | prefix | letters | Idemili South | Anambra | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| HAL | prefix | letters | Ihiala | Anambra | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| ABN | prefix | letters | Njikoka | Anambra | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| NNE | prefix | letters | Nnewi North | Anambra | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| UKP | prefix | letters | Nnewi South | Anambra | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| ATN | prefix | letters | Ogbaru | Anambra | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| NSH | prefix | letters | Onitsha North | Anambra | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| FGG | prefix | letters | Onitsha South | Anambra | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| AJL | prefix | letters | Orumba North | Anambra | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| UMZ | prefix | letters | Orumba South | Anambra | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| HTE | prefix | letters | Oyi | Anambra | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| ANU | suffix | letters | Nnewi South | Anambra | non | Historique. Attesté pour Nnewi South (Ukpor) en 2010. Les listes actuelles indiquent UKP. |
| ALK | prefix | letters | Alkaleri | Bauchi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BAU | prefix | letters | Bauchi | Bauchi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BGR | prefix | letters | Bogoro | Bauchi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| DBM | prefix | letters | Damban | Bauchi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| DRZ | prefix | letters | Darazo | Bauchi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| DAS | prefix | letters | Dass | Bauchi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GAM | prefix | letters | Gamawa | Bauchi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GJW | prefix | letters | Ganjuwa | Bauchi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GYD | prefix | letters | Giade | Bauchi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| TSG | prefix | letters | Itas/Gadau | Bauchi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| JMA | prefix | letters | Jama'are | Bauchi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KTG | prefix | letters | Katagum | Bauchi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KRF | prefix | letters | Kirfi | Bauchi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. Aujourd'hui Kirfi dans l'État de Bauchi. Une liste de 2010 attribue KRF à Kurfi dans l'État de Katsina ; Kurfi porte aujourd'hui le code KUF. |
| MSA | prefix | letters | Misau | Bauchi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| NNG | prefix | letters | Ningi | Bauchi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| SHR | prefix | letters | Shira | Bauchi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| TFB | prefix | letters | Tafawa Balewa | Bauchi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| TRR | prefix | letters | Toro | Bauchi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| WRJ | prefix | letters | Warji | Bauchi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| ZAK | prefix | letters | Zaki | Bauchi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KFM | suffix | letters | Ganjuwa | Bauchi | non | Historique. Attesté pour Ganjuwa (Kafin Madaki) en 2010. Les listes actuelles indiquent GJW. |
| KGA | suffix | letters | Katagum | Bauchi | non | Historique. Attesté pour Katagum (Azare) en 2010. Les listes actuelles indiquent KTG. |
| YAN | suffix | letters | Shira | Bauchi | non | Historique. Attesté pour Shira (Yana) en 2010. Les listes actuelles indiquent SHR. |
| BRS | prefix | letters | Brass | Bayelsa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KMR | prefix | letters | Ekeremor | Bayelsa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KMK | prefix | letters | Kolokuma/Opokuma | Bayelsa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| NEM | prefix | letters | Nembe | Bayelsa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GBB | prefix | letters | Ogbia | Bayelsa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| SAG | prefix | letters | Sagbama | Bayelsa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| SPR | prefix | letters | Southern Ijaw | Bayelsa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| YEN | prefix | letters | Yenagoa | Bayelsa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BB | suffix | letters | Benin City | Bendel | non | Historique. Code de ville de Benin City dans l'ancien Bendel, par exemple BD 6662 BB. |
| GMU | prefix | letters | Ado | Benue | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GTU | prefix | letters | Agatu | Benue | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GKP | prefix | letters | Apa | Benue | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BKB | prefix | letters | Buruku | Benue | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GBK | prefix | letters | Gboko | Benue | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| YGJ | prefix | letters | Guma | Benue | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| ALD | prefix | letters | Gwer East | Benue | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| NAK | prefix | letters | Gwer West | Benue | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KAL | prefix | letters | Katsina-Ala | Benue | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| TSE | prefix | letters | Konshisha | Benue | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| WDP | prefix | letters | Kwande | Benue | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GBG | prefix | letters | Logo | Benue | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| MKD | prefix | letters | Makurdi | Benue | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BRT | prefix | letters | Obi | Benue | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BGT | prefix | letters | Ogbadibo | Benue | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| DKP | prefix | letters | Ohimini | Benue | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| JUX | prefix | letters | Oju | Benue | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| PKG | prefix | letters | Okpokwu | Benue | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| TKP | prefix | letters | Otukpo | Benue | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| WNN | prefix | letters | Tarka | Benue | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| UKM | prefix | letters | Ukum | Benue | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| SEL | prefix | letters | Ushongo | Benue | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| VDY | prefix | letters | Vandeikya | Benue | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| ADM | prefix | letters | Abadam | Borno | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| ASU | prefix | letters | Askira/Uba | Borno | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BAM | prefix | letters | Bama | Borno | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BAY | prefix | letters | Bayo | Borno | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BBU | prefix | letters | Biu | Borno | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| CBK | prefix | letters | Chibok | Borno | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| DAM | prefix | letters | Damboa | Borno | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| DKW | prefix | letters | Dikwa | Borno | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GUB | prefix | letters | Gubio | Borno | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GZM | prefix | letters | Guzamala | Borno | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GZA | prefix | letters | Gwoza | Borno | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| HWL | prefix | letters | Hawul | Borno | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| JRE | prefix | letters | Jere | Borno | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KGG | prefix | letters | Kaga | Borno | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KBG | prefix | letters | Kala/Balge | Borno | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KDG | prefix | letters | Konduga | Borno | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KWA | prefix | letters | Kukawa | Borno | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KWY | prefix | letters | Kwaya Kusar | Borno | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| MAF | prefix | letters | Mafa | Borno | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| MGM | prefix | letters | Magumeri | Borno | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| MAG | prefix | letters | Maiduguri | Borno | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| MAR | prefix | letters | Marte | Borno | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| MBR | prefix | letters | Mobbar | Borno | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| MNG | prefix | letters | Monguno | Borno | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| NGL | prefix | letters | Ngala | Borno | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| NGZ | prefix | letters | Nganzai | Borno | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| SHN | prefix | letters | Shani | Borno | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| ASK | suffix | letters | Askira/Uba | Borno | non | Historique. Attesté pour Askira/Uba en 2010. Les listes actuelles indiquent ASU. |
| TGD | prefix | letters | Abi | Cross River | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KAM | prefix | letters | Akamkpa | Cross River | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. Des listes compilées divergentes indiquent le code RAM pour Akamkpa. |
| KTA | prefix | letters | Akpabuyo | Cross River | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BKS | prefix | letters | Bakassi | Cross River | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| ABE | prefix | letters | Bekwarra | Cross River | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| AKP | prefix | letters | Biase | Cross River | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BJE | prefix | letters | Boki | Cross River | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| CAL | prefix | letters | Calabar Municipal | Cross River | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| ANA | prefix | letters | Calabar South | Cross River | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| EFE | prefix | letters | Etung | Cross River | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KMM | prefix | letters | Ikom | Cross River | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BNS | prefix | letters | Obanliku | Cross River | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BRA | prefix | letters | Obubra | Cross River | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| UDU | prefix | letters | Obudu | Cross River | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| DUK | prefix | letters | Odukpani | Cross River | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GGJ | prefix | letters | Ogoja | Cross River | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GEP | prefix | letters | Yakurr | Cross River | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| CKK | prefix | letters | Yala | Cross River | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| SLK | prefix | letters | Aniocha North | Delta | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GWK | prefix | letters | Aniocha South | Delta | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BMA | prefix | letters | Bomadi | Delta | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BUR | prefix | letters | Burutu | Delta | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| SKL | prefix | letters | Ethiope East | Delta | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GRA | prefix | letters | Ethiope West | Delta | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| AYB | prefix | letters | Ika North East | Delta | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. Le chef-lieu Owa-Oyibu appartient à Ika North East. Plusieurs listes intervertissent les deux LGA d'Ika. |
| AGB | prefix | letters | Ika South | Delta | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. Le chef-lieu Agbor appartient à Ika South. Plusieurs listes intervertissent Ika South et Ika North East. |
| DSZ | prefix | letters | Isoko North | Delta | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| LEH | prefix | letters | Isoko South | Delta | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| ABH | prefix | letters | Ndokwa East | Delta | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KWC | prefix | letters | Ndokwa West | Delta | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KPE | prefix | letters | Okpe | Delta | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| AKU | prefix | letters | Oshimili North | Delta | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| ASB | prefix | letters | Oshimili South | Delta | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| PTN | prefix | letters | Patani | Delta | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| SAP | prefix | letters | Sapele | Delta | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| ALA | prefix | letters | Udu | Delta | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| UGH | prefix | letters | Ughelli North | Delta | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| JRT | prefix | letters | Ughelli South | Delta | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BKW | prefix | letters | Ukwuani | Delta | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| EFR | prefix | letters | Uvwie | Delta | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KLK | prefix | letters | Warri North | Delta | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| WWR | prefix | letters | Warri South | Delta | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GBJ | prefix | letters | Warri South West | Delta | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| DET | prefix | letters | Ethiope West | Delta | non | Historique. Attesté en 2010 et 2020 pour Ethiope West (Oghara). Les listes actuelles indiquent GRA. |
| DNB | prefix | letters | Ika North East | Delta | non | Historique. Attesté en 2010 et 2020 pour Ika North East (Owa-Oyibu). Les listes actuelles indiquent AYB. |
| WAR | suffix | letters | Warri South | Delta | non | Historique. Attesté pour Warri South en 2010. Les listes actuelles indiquent WWR. |
| ENC | prefix | letters | Enugu | Centre-Est | non | Historique. Attesté pour des véhicules d'Enugu dans l'ancienne East Central Region, par exemple ENC 162. |
| AKL | prefix | letters | Abakaliki | Ebonyi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| AFK | prefix | letters | Afikpo North | Ebonyi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| EDA | prefix | letters | Afikpo South | Ebonyi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| UGB | prefix | letters | Ebonyi | Ebonyi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| EBJ | prefix | letters | Ezza North | Ebonyi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| NKE | prefix | letters | Ezza South | Ebonyi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| CHR | prefix | letters | Ikwo | Ebonyi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| ZLL | prefix | letters | Ishielu | Ebonyi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| SKA | prefix | letters | Ivo | Ebonyi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BKL | prefix | letters | Izzi | Ebonyi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BZR | prefix | letters | Ohaozara | Ebonyi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| HKW | prefix | letters | Ohaukwu | Ebonyi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| NCA | prefix | letters | Onicha | Ebonyi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GAR | prefix | letters | Akoko-Edo | Edo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| USL | prefix | letters | Egor | Edo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| RRU | prefix | letters | Esan Central | Edo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| URM | prefix | letters | Esan North-East | Edo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| UBJ | prefix | letters | Esan South-East | Edo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| EKP | prefix | letters | Esan West | Edo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| FUG | prefix | letters | Etsako Central | Edo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| AGD | prefix | letters | Etsako East | Edo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| AUC | prefix | letters | Etsako West | Edo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GUE | prefix | letters | Igueben | Edo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| DGE | prefix | letters | Ikpoba Okha | Edo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BEN | prefix | letters | Oredo | Edo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| ABD | prefix | letters | Orhionmwon | Edo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| AKA | prefix | letters | Ovia North-East | Edo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GBZ | prefix | letters | Ovia South-West | Edo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| AFZ | prefix | letters | Owan East | Edo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| SGD | prefix | letters | Owan West | Edo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| EHR | prefix | letters | Uhunmwonde | Edo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. Des listes compilées divergentes indiquent le code HER pour Uhunmwonde. |
| EKD | prefix | letters | Ovia North-East | Edo | non | Historique. Attesté en 2010 et 2020 pour Ovia North-East (Okada). Les listes actuelles indiquent AKA. |
| DWN | prefix | letters | Owan West | Edo | non | Historique. Attesté en 2010 et 2020 pour Owan West (Sabongida Ora). Les listes actuelles indiquent SGD. |
| ADK | prefix | letters | Ado Ekiti | Ekiti | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| EFY | prefix | letters | Efon | Ekiti | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| MUE | prefix | letters | Ekiti East | Ekiti | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| LAW | prefix | letters | Ekiti South-West | Ekiti | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| AMK | prefix | letters | Ekiti West | Ekiti | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| EMR | prefix | letters | Emure | Ekiti | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| DEA | prefix | letters | Gbonyin | Ekiti | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| DEK | prefix | letters | Ido Osi | Ekiti | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| JER | prefix | letters | Ijero | Ekiti | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KER | prefix | letters | Ikere | Ekiti | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KLE | prefix | letters | Ikole | Ekiti | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. Des listes compilées divergentes indiquent le code RLE pour Ikole. |
| YEK | prefix | letters | Ilejemeje | Ekiti | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GED | prefix | letters | Irepodun/Ifelodun | Ekiti | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| SSE | prefix | letters | Ise/Orun | Ekiti | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| TUN | prefix | letters | Moba | Ekiti | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| YEE | prefix | letters | Oye | Ekiti | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| NDM | suffix | letters | Ekiti East | Ekiti | non | Historique. Répertorié en 2010 sous Ondo pour Ekiti East (Omuo-Ekiti) ; Ekiti East se trouve aujourd'hui dans l'État d'Ekiti. Les listes actuelles indiquent MUE. |
| DBR | prefix | letters | Aninri | Enugu | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| AWG | prefix | letters | Awgu | Enugu | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| NKW | prefix | letters | Enugu East | Enugu | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| ENU | prefix | letters | Enugu North | Enugu | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| UWN | prefix | letters | Enugu South | Enugu | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| AGW | prefix | letters | Ezeagu | Enugu | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GBD | prefix | letters | Igbo Etiti | Enugu | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| ENZ | prefix | letters | Igbo Eze North | Enugu | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BBG | prefix | letters | Igbo Eze South | Enugu | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KEM | prefix | letters | Isi Uzo | Enugu | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| MGL | prefix | letters | Nkanu East | Enugu | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| AGN | prefix | letters | Nkanu West | Enugu | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| NSK | prefix | letters | Nsukka | Enugu | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| JRV | prefix | letters | Oji River | Enugu | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BLF | prefix | letters | Udenu | Enugu | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| UDD | prefix | letters | Udi | Enugu | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| UMU | prefix | letters | Uzo-Uwani | Enugu | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| ABJ | prefix | letters | Abaji | Territoire de la capitale fédérale | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| ABC | prefix | letters | Abuja Municipal Area Council | Territoire de la capitale fédérale | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BWR | prefix | letters | Bwari | Territoire de la capitale fédérale | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GWA | prefix | letters | Gwagwalada | Territoire de la capitale fédérale | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| RSH | prefix | letters | Karshi | Territoire de la capitale fédérale | oui | Bureau d'immatriculation dans le Federal Capital Territory ; ne fait pas partie des six Area Councils. Préfixe depuis 2011 ; en fin de numéro sur la période 1992–2011. |
| KUJ | prefix | letters | Kuje | Territoire de la capitale fédérale | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KWL | prefix | letters | Kwali | Territoire de la capitale fédérale | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| RBC | prefix | letters | Rubochi | Territoire de la capitale fédérale | oui | Bureau d'immatriculation dans le Federal Capital Territory ; ne fait pas partie des six Area Councils. Préfixe depuis 2011 ; en fin de numéro sur la période 1992–2011. |
| YAB | prefix | letters | Yaba | Territoire de la capitale fédérale | oui | Bureau d'immatriculation dans le Federal Capital Territory ; ne fait pas partie des six Area Councils. Préfixe depuis 2011 ; en fin de numéro sur la période 1992–2011. |
| AKK | prefix | letters | Akko | Gombe | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BLG | prefix | letters | Balanga | Gombe | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BLR | prefix | letters | Billiri | Gombe | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| DKU | prefix | letters | Dukku | Gombe | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| FKY | prefix | letters | Funakaye | Gombe | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GME | prefix | letters | Gombe | Gombe | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KLT | prefix | letters | Kaltungo | Gombe | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KWM | prefix | letters | Kwami | Gombe | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| NFD | prefix | letters | Nafada | Gombe | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| SHM | prefix | letters | Shongom | Gombe | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. Aujourd'hui Shongom dans l'État de Gombe. Une liste de 2010 attribue SHM à Somolu dans l'État de Lagos ; Somolu porte aujourd'hui le code SMK. |
| YDB | prefix | letters | Yamaltu/Deba | Gombe | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BTA | suffix | letters | Balanga | Gombe | non | Historique. Répertorié en 2010 sous Bauchi pour Balanga (Talasse) ; Balanga se trouve aujourd'hui dans l'État de Gombe. Les listes actuelles indiquent BLG. |
| NFB | suffix | letters | Nafada | Gombe | non | Historique. Répertorié en 2010 sous Bauchi pour Nafada (Bajoga) ; Nafada se trouve aujourd'hui dans l'État de Gombe. Les listes actuelles indiquent NFD. |
| ABB | prefix | letters | Aboh Mbaise | Imo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| AFR | prefix | letters | Ahiazu Mbaise | Imo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| EHM | prefix | letters | Ehime Mbano | Imo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| ETU | prefix | letters | Ezinihitte | Imo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| URU | prefix | letters | Ideato North | Imo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| DFB | prefix | letters | Ideato South | Imo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| EKE | prefix | letters | Ihitte/Uboma | Imo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KED | prefix | letters | Ikeduru | Imo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| UML | prefix | letters | Isiala Mbano | Imo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| UMD | prefix | letters | Isu | Imo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| NWA | prefix | letters | Mbaitoli | Imo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| NGN | prefix | letters | Ngor Okpala | Imo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| UMK | prefix | letters | Njaba | Imo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| NKR | prefix | letters | Nkwerre | Imo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| AMG | prefix | letters | Nwangele | Imo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| TTK | prefix | letters | Obowo | Imo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GUA | prefix | letters | Oguta | Imo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| EBM | prefix | letters | Ohaji/Egbema | Imo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KGE | prefix | letters | Okigwe | Imo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KWE | prefix | letters | Onuimo | Imo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| RLU | prefix | letters | Orlu | Imo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| AWD | prefix | letters | Orsu | Imo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. Des listes compilées divergentes indiquent le code AWT pour Orsu. |
| MMA | prefix | letters | Oru East | Imo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| NGB | prefix | letters | Oru West | Imo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| WER | prefix | letters | Owerri Municipal | Imo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| RRT | prefix | letters | Owerri North | Imo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| UMG | prefix | letters | Owerri West | Imo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KGF | prefix | letters | Okigwe | Imo | non | Historique. Attesté en 2010 et 2019 pour Okigwe. Les listes actuelles indiquent KGE. |
| MGD | prefix | letters | Oru | Imo | non | Historique. Attesté en 2010 et 2019 pour l'ancien Oru (Mgbidi). Oru est aujourd'hui divisé en Oru East et Oru West. |
| AUY | prefix | letters | Auyo | Jigawa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BBR | prefix | letters | Babura | Jigawa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BKD | prefix | letters | Birnin Kudu | Jigawa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BNW | prefix | letters | Birniwa | Jigawa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BUJ | prefix | letters | Buji | Jigawa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| DUT | prefix | letters | Dutse | Jigawa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GGW | prefix | letters | Gagarawa | Jigawa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GRK | prefix | letters | Garki | Jigawa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GML | prefix | letters | Gumel | Jigawa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GRR | prefix | letters | Guri | Jigawa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GRM | prefix | letters | Gwaram | Jigawa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GWW | prefix | letters | Gwiwa | Jigawa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| HJA | prefix | letters | Hadejia | Jigawa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| JHN | prefix | letters | Jahun | Jigawa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KHS | prefix | letters | Kafin Hausa | Jigawa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KGM | prefix | letters | Kaugama | Jigawa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KZR | prefix | letters | Kazaure | Jigawa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KKM | prefix | letters | Kiri Kasama | Jigawa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KYW | prefix | letters | Kiyawa | Jigawa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| MGR | prefix | letters | Maigatari | Jigawa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| MMR | prefix | letters | Malam Madori | Jigawa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| MGA | prefix | letters | Miga | Jigawa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| RNG | prefix | letters | Ringim | Jigawa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| RRN | prefix | letters | Roni | Jigawa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| STK | prefix | letters | Sule Tankarkar | Jigawa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| TAR | prefix | letters | Taura | Jigawa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| YKS | prefix | letters | Yankwashi | Jigawa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BMW | suffix | letters | Birniwa | Jigawa | non | Historique. Attesté pour Birniwa en 2010. Les listes actuelles indiquent BNW. |
| DTU | suffix | letters | Dutse | Jigawa | non | Historique. Attesté pour Dutse en 2010. Les listes actuelles indiquent DUT. |
| WWA | suffix | letters | Gwiwa | Jigawa | non | Historique. Attesté pour Gwiwa en 2010. Les listes actuelles indiquent GWW. |
| RNM | suffix | letters | Ringim | Jigawa | non | Historique. Attesté pour Ringim en 2010. Les listes actuelles indiquent RNG. |
| RNJ | suffix | letters | Roni | Jigawa | non | Historique. Attesté pour Roni en 2010. Les listes actuelles indiquent RRN. |
| BNG | prefix | letters | Birnin Gwari | Kaduna | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KJM | prefix | letters | Chikun | Kaduna | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GKW | prefix | letters | Giwa | Kaduna | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| TRK | prefix | letters | Igabi | Kaduna | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KAR | prefix | letters | Ikara | Kaduna | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KWB | prefix | letters | Jaba | Kaduna | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KAF | prefix | letters | Jema'a | Kaduna | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KCH | prefix | letters | Kachia | Kaduna | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| DKA | prefix | letters | Kaduna North | Kaduna | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| MKA | prefix | letters | Kaduna South | Kaduna | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KGK | prefix | letters | Kagarko | Kaduna | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KJR | prefix | letters | Kajuru | Kaduna | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KRA | prefix | letters | Kaura | Kaduna | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KRU | prefix | letters | Kauru | Kaduna | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| ANC | prefix | letters | Kubau | Kaduna | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| HKY | prefix | letters | Kudan | Kaduna | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| SNK | prefix | letters | Lere | Kaduna | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| MKR | prefix | letters | Makarfi | Kaduna | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| SBG | prefix | letters | Sabon Gari | Kaduna | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GWT | prefix | letters | Sanga | Kaduna | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| MGN | prefix | letters | Soba | Kaduna | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| ZKW | prefix | letters | Zangon Kataf | Kaduna | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| ZAR | prefix | letters | Zaria | Kaduna | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| AJG | prefix | letters | Ajingi | Kano | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| ABS | prefix | letters | Albasu | Kano | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BGW | prefix | letters | Bagwai | Kano | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BBJ | prefix | letters | Bebeji | Kano | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BCH | prefix | letters | Bichi | Kano | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BNK | prefix | letters | Bunkure | Kano | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| DAL | prefix | letters | Dala | Kano | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| DBT | prefix | letters | Dambatta | Kano | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| DKD | prefix | letters | Dawakin Kudu | Kano | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| DTF | prefix | letters | Dawakin Tofa | Kano | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| DGW | prefix | letters | Doguwa | Kano | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| FGE | prefix | letters | Fagge | Kano | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GSW | prefix | letters | Gabasawa | Kano | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. Des listes compilées divergentes indiquent le code DSW pour Gabasawa. |
| GAK | prefix | letters | Garko | Kano | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GNM | prefix | letters | Garun Mallam | Kano | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GYA | prefix | letters | Gaya | Kano | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GZW | prefix | letters | Gezawa | Kano | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GWL | prefix | letters | Gwale | Kano | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GRZ | prefix | letters | Gwarzo | Kano | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KBK | prefix | letters | Kabo | Kano | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KMC | prefix | letters | Kano Municipal | Kano | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KRY | prefix | letters | Karaye | Kano | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KBY | prefix | letters | Kibiya | Kano | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KKU | prefix | letters | Kiru | Kano | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KBT | prefix | letters | Kumbotso | Kano | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KNC | prefix | letters | Kunchi | Kano | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KUR | prefix | letters | Kura | Kano | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| MDB | prefix | letters | Madobi | Kano | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| MKK | prefix | letters | Makoda | Kano | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| MJB | prefix | letters | Minjibir | Kano | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| NSR | prefix | letters | Nasarawa | Kano | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| RAN | prefix | letters | Rano | Kano | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| RMG | prefix | letters | Rimin Gado | Kano | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| RGG | prefix | letters | Rogo | Kano | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| SNN | prefix | letters | Shanono | Kano | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| SML | prefix | letters | Sumaila | Kano | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| TAK | prefix | letters | Takai | Kano | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| TRN | prefix | letters | Tarauni | Kano | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| TFA | prefix | letters | Tofa | Kano | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. Des listes compilées divergentes indiquent le code TEA pour Tofa. |
| TYW | prefix | letters | Tsanyawa | Kano | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| TWD | prefix | letters | Tudun Wada | Kano | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| UGG | prefix | letters | Ungogo | Kano | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| WRA | prefix | letters | Warawa | Kano | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| WDL | prefix | letters | Wudil | Kano | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| DTA | suffix | letters | Dambatta | Kano | non | Historique. Attesté pour Dambatta en 2010. Les listes actuelles indiquent DBT. |
| KYR | suffix | letters | Karaye | Kano | non | Historique. Attesté pour Karaye en 2010. Les listes actuelles indiquent KRY. |
| BKR | prefix | letters | Bakori | Katsina | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BAT | prefix | letters | Batagarawa | Katsina | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BTR | prefix | letters | Batsari | Katsina | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BRE | prefix | letters | Baure | Katsina | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BDW | prefix | letters | Bindawa | Katsina | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| CRC | prefix | letters | Charanchi | Katsina | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| DMS | prefix | letters | Dan Musa | Katsina | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| DDM | prefix | letters | Dandume | Katsina | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| DJA | prefix | letters | Danja | Katsina | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| DRA | prefix | letters | Daura | Katsina | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| DTS | prefix | letters | Dutsi | Katsina | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| DTM | prefix | letters | Dutsin-Ma | Katsina | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| FSK | prefix | letters | Faskari | Katsina | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| FTA | prefix | letters | Funtua | Katsina | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| NGW | prefix | letters | Ingawa | Katsina | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| JBY | prefix | letters | Jibia | Katsina | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KFR | prefix | letters | Kafur | Katsina | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KAT | prefix | letters | Kaita | Katsina | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. Aujourd'hui Kaita. Une liste de 2010 attribue encore KAT à Katsina ; Katsina porte aujourd'hui le code KTN. |
| KKR | prefix | letters | Kankara | Katsina | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KNK | prefix | letters | Kankia | Katsina | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KTN | prefix | letters | Katsina | Katsina | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KUF | prefix | letters | Kurfi | Katsina | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KSD | prefix | letters | Kusada | Katsina | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| MDW | prefix | letters | Mai'Adua | Katsina | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| MLF | prefix | letters | Malumfashi | Katsina | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. Des listes compilées divergentes indiquent le code MNF pour Malumfashi. |
| MAN | prefix | letters | Mani | Katsina | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| MSH | prefix | letters | Mashi | Katsina | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| MTZ | prefix | letters | Matazu | Katsina | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| MSW | prefix | letters | Musawa | Katsina | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| RMY | prefix | letters | Rimi | Katsina | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| SBA | prefix | letters | Sabuwa | Katsina | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| SFN | prefix | letters | Safana | Katsina | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| SDM | prefix | letters | Sandamu | Katsina | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| ZNG | prefix | letters | Zango | Katsina | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BSR | suffix | letters | Batsari | Katsina | non | Historique. Attesté pour Batsari en 2010. Les listes actuelles indiquent BTR. |
| DNJ | suffix | letters | Danja | Katsina | non | Historique. Attesté pour Danja en 2010. Les listes actuelles indiquent DJA. |
| DSM | suffix | letters | Dutsin-Ma | Katsina | non | Historique. Attesté pour Dutsin Ma en 2010. Les listes actuelles indiquent DTM. |
| KTB | suffix | letters | Kaita | Katsina | non | Historique. Attesté pour Kaita en 2010. Les listes actuelles indiquent KAT ; en 2010, KAT désignait encore Katsina. |
| KAT | suffix | letters | Katsina | Katsina | non | Historique. Attesté pour Katsina en 2010. KAT désigne aujourd'hui Kaita ; Katsina porte le code KTN. |
| KRF | suffix | letters | Kurfi | Katsina | non | Historique. Attesté pour Kurfi (Kufi) en 2010. KRF désigne aujourd'hui Kirfi dans l'État de Bauchi ; Kurfi porte le code KUF. |
| MAZ | suffix | letters | Matazu | Katsina | non | Historique. Attesté pour Matazu en 2010. Les listes actuelles indiquent MTZ. |
| RRM | suffix | letters | Rimi | Katsina | non | Historique. Attesté pour Rimi en 2010. Les listes actuelles indiquent RMY. |
| ZAN | suffix | letters | Zango | Katsina | non | Historique. Attesté pour Zango en 2010. Les listes actuelles indiquent ZNG. |
| ALR | prefix | letters | Aleiro | Kebbi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KGW | prefix | letters | Arewa-Dandi | Kebbi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| ARG | prefix | letters | Argungu | Kebbi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| AUG | prefix | letters | Augie | Kebbi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BGD | prefix | letters | Bagudo | Kebbi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BRK | prefix | letters | Birnin Kebbi | Kebbi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BNZ | prefix | letters | Bunza | Kebbi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KMB | prefix | letters | Dandi | Kebbi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| MHT | prefix | letters | Fakai | Kebbi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GWN | prefix | letters | Gwandu | Kebbi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| JEG | prefix | letters | Jega | Kebbi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KLG | prefix | letters | Kalgo | Kebbi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BES | prefix | letters | Koko/Besse | Kebbi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| MYM | prefix | letters | Maiyama | Kebbi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| WRR | prefix | letters | Ngaski | Kebbi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| DRD | prefix | letters | Sakaba | Kebbi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| SNA | prefix | letters | Shanga | Kebbi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| DKG | prefix | letters | Suru | Kebbi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| RBH | prefix | letters | Wasagu/Danko | Kebbi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| YLW | prefix | letters | Yauri | Kebbi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| ZUR | prefix | letters | Zuru | Kebbi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| SKB | suffix | letters | Sakaba | Kebbi | non | Historique. Attesté pour Sakaba en 2010. Les listes actuelles indiquent DRD. |
| DAV | prefix | letters | Adavi | Kogi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| AJA | prefix | letters | Ajaokuta | Kogi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KPA | prefix | letters | Ankpa | Kogi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BAS | prefix | letters | Bassa | Kogi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KNA | prefix | letters | Dekina | Kogi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| NDG | prefix | letters | Ibaji | Kogi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| DAH | prefix | letters | Idah | Kogi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| AJK | prefix | letters | Igalamela-Odolu | Kogi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| JMU | prefix | letters | Ijumu | Kogi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KAB | prefix | letters | Kabba/Bunu | Kogi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KKF | prefix | letters | Kogi | Kogi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| LKJ | prefix | letters | Lokoja | Kogi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| MPA | prefix | letters | Mopa-Muro | Kogi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KFU | prefix | letters | Ofu | Kogi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KPF | prefix | letters | Ogori/Magongo | Kogi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KKH | prefix | letters | Okehi | Kogi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KNE | prefix | letters | Okene | Kogi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| LAM | prefix | letters | Olamaboro | Kogi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BJK | prefix | letters | Omala | Kogi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| SAN | prefix | letters | Yagba East | Kogi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. Le chef-lieu Isanlu appartient à Yagba East. Plusieurs listes intervertissent les deux LGA de Yagba. |
| ERE | prefix | letters | Yagba West | Kogi | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. Le chef-lieu Odo Ere appartient à Yagba West. Plusieurs listes intervertissent Yagba West et Yagba East. |
| GMN | suffix | letters | Adavi | Kogi | non | Historique. Attesté pour Adavi (Ogaminana) en 2010. Les listes actuelles indiquent DAV. |
| DKN | suffix | letters | Dekina | Kogi | non | Historique. Attesté pour Dekina en 2010. Les listes actuelles indiquent KNA. |
| YAR | suffix | letters | Ijumu | Kogi | non | Historique. Attesté pour Ijumu (Iyara) en 2010. Les listes actuelles indiquent JMU. |
| KHK | suffix | letters | Okehi | Kogi | non | Historique. Attesté pour Okehi (Obangede) en 2010. Les listes actuelles indiquent KKH. |
| AFN | prefix | letters | Asa | Kwara | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KSB | prefix | letters | Baruten | Kwara | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| LAF | prefix | letters | Edu | Kwara | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| ARP | prefix | letters | Ekiti | Kwara | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| SHA | prefix | letters | Ifelodun | Kwara | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KEY | prefix | letters | Ilorin East | Kwara | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| FUF | prefix | letters | Ilorin South | Kwara | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| LRN | prefix | letters | Ilorin West | Kwara | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| MUN | prefix | letters | Irepodun | Kwara | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| WSN | prefix | letters | Isin | Kwara | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KMA | prefix | letters | Kaiama | Kwara | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BDU | prefix | letters | Moro | Kwara | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| FFA | prefix | letters | Offa | Kwara | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| LFF | prefix | letters | Oke Ero | Kwara | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| LEM | prefix | letters | Oyun | Kwara | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| PTG | prefix | letters | Pategi | Kwara | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GGE | prefix | letters | Agege | Lagos | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| AGL | prefix | letters | Ajeromi-Ifelodun | Lagos | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KTU | prefix | letters | Alimosho | Lagos | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| FST | prefix | letters | Amuwo-Odofin | Lagos | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| APP | prefix | letters | Apapa | Lagos | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BDG | prefix | letters | Badagry | Lagos | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| EPE | prefix | letters | Epe | Lagos | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| EKY | prefix | letters | Eti-Osa | Lagos | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| AKD | prefix | letters | Ibeju-Lekki | Lagos | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| FKJ | prefix | letters | Ifako-Ijaiye | Lagos | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KJA | prefix | letters | Ikeja | Lagos | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KRD | prefix | letters | Ikorodu | Lagos | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KSF | prefix | letters | Kosofe | Lagos | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| AAA | prefix | letters | Lagos Island | Lagos | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| LND | prefix | letters | Lagos Mainland | Lagos | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| MUS | prefix | letters | Mushin | Lagos | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| JJJ | prefix | letters | Ojo | Lagos | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| LSD | prefix | letters | Oshodi-Isolo | Lagos | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| SMK | prefix | letters | Shomolu | Lagos | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| LSR | prefix | letters | Surulere | Lagos | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| D | suffix | letters | Ikorodu | Lagos | non | Historique. Code de localité d'Ikorodu dans le système antérieur à 1992, par exemple LA 1570 D. |
| LGS | suffix | letters | Lagos Island | Lagos | non | Historique. Attesté pour Lagos Island en 2010. Les listes ultérieures et actuelles indiquent AAA. |
| LBA | suffix | letters | Ojo | Lagos | non | Historique. Attesté pour Ojo en 2010. Les listes ultérieures et actuelles indiquent JJJ. |
| SHM | suffix | letters | Shomolu | Lagos | non | Historique. Attesté pour Somolu ou Shomolu en 2010. SHM désigne aujourd'hui Shongom dans l'État de Gombe ; Shomolu porte le code SMK. |
| AKW | prefix | letters | Akwanga | Nasarawa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| AWE | prefix | letters | Awe | Nasarawa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| DMA | prefix | letters | Doma | Nasarawa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KRV | prefix | letters | Karu | Nasarawa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KEN | prefix | letters | Keana | Nasarawa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KEF | prefix | letters | Keffi | Nasarawa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GRU | prefix | letters | Kokona | Nasarawa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| LFA | prefix | letters | Lafia | Nasarawa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| NSW | prefix | letters | Nasarawa | Nasarawa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| NEG | prefix | letters | Nasarawa Eggon | Nasarawa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| NBB | prefix | letters | Obi | Nasarawa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| NTT | prefix | letters | Toto | Nasarawa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| WAM | prefix | letters | Wamba | Nasarawa | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| PBB | suffix | letters | Obi | Nasarawa | non | Historique. Répertorié en 2010 sous Plateau pour Obi ; Obi se trouve aujourd'hui dans l'État de Nasarawa. Les listes actuelles indiquent NBB. |
| PTT | suffix | letters | Toto | Nasarawa | non | Historique. Répertorié en 2010 sous Plateau pour Toto ; Toto se trouve aujourd'hui dans l'État de Nasarawa. Les listes actuelles indiquent NTT. |
| AGA | prefix | letters | Agaie | Niger | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| AGR | prefix | letters | Agwara | Niger | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BDA | prefix | letters | Bida | Niger | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| NBS | prefix | letters | Borgu | Niger | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| MAK | prefix | letters | Bosso | Niger | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| MNA | prefix | letters | Chanchaga | Niger | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| ENG | prefix | letters | Edati | Niger | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| LMU | prefix | letters | Gbako | Niger | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GWU | prefix | letters | Gurara | Niger | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KHA | prefix | letters | Katcha | Niger | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KNT | prefix | letters | Kontagora | Niger | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| LAP | prefix | letters | Lapai | Niger | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KUG | prefix | letters | Lavun | Niger | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| NAS | prefix | letters | Magama | Niger | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BMG | prefix | letters | Mariga | Niger | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| MSG | prefix | letters | Mashegu | Niger | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| MKW | prefix | letters | Mokwa | Niger | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| SRP | prefix | letters | Munya | Niger | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| PAK | prefix | letters | Paikoro | Niger | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KAG | prefix | letters | Rafi | Niger | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| RJA | prefix | letters | Rijau | Niger | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KUT | prefix | letters | Shiroro | Niger | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| SUL | prefix | letters | Suleja | Niger | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| WSE | prefix | letters | Tafa | Niger | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| WSH | prefix | letters | Wushishi | Niger | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. Des listes compilées divergentes indiquent le code WSU pour Wushishi. |
| BKY | suffix | letters | Bosso | Niger | non | Historique. Attesté pour Bosso (Maikunkele) en 2010. Les listes actuelles indiquent MAK. |
| LGM | suffix | letters | Gbako | Niger | non | Historique. Attesté pour Gbako (Lemu) en 2010. Les listes actuelles indiquent LMU. |
| BD | prefix | letters | Bendel | Nigéria | non | Historique. Code d'État de l'ancien Bendel, par exemple BD 6662 BB. |
| BYA | prefix | letters | Jos | Nigéria | non | Historique. Attesté au début des années 1960 comme code de la ville de Jos. |
| LA | prefix | letters | Lagos | Nigéria | non | Historique. Attesté dans les années 1950 comme immatriculation de Lagos ; plus tard code d'État de Lagos, par exemple LA 1570 D. |
| ON | prefix | letters | Onitsha | Nigéria | non | Historique. Attesté dans les années 1940 comme immatriculation d'Onitsha. |
| AKM | prefix | letters | Abeokuta North | Ogun | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| AAB | prefix | letters | Abeokuta South | Ogun | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| TTD | prefix | letters | Ado-Odo/Ota | Ogun | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. Des listes compilées divergentes indiquent le code OTA pour Ado-Odo/Ota. |
| TRE | prefix | letters | Ewekoro | Ogun | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| FFF | prefix | letters | Ifo | Ogun | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GBE | prefix | letters | Ijebu East | Ogun | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| JGB | prefix | letters | Ijebu North | Ogun | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| TTN | prefix | letters | Ijebu North East | Ogun | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. Des listes compilées divergentes indiquent le code JNE pour Ijebu North East. |
| JBD | prefix | letters | Ijebu Ode | Ogun | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KNN | prefix | letters | Ikenne | Ogun | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| MEK | prefix | letters | Imeko Afon | Ogun | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| PKA | prefix | letters | Ipokia | Ogun | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| WDE | prefix | letters | Obafemi Owode | Ogun | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| DED | prefix | letters | Odeda | Ogun | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| DGB | prefix | letters | Odogbolu | Ogun | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| ABG | prefix | letters | Ogun Waterside | Ogun | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| SRA | prefix | letters | Remo North | Ogun | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. Des listes compilées divergentes indiquent le code JRM pour Remo North. |
| SGM | prefix | letters | Shagamu | Ogun | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. Des listes compilées divergentes indiquent le code SMG pour Shagamu. |
| AYE | prefix | letters | Yewa North | Ogun | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| LAR | prefix | letters | Yewa South | Ogun | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KAA | prefix | letters | Akoko North-East | Ondo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. Selon les listes actuelles d'Ondo et le chef-lieu Ikare : Akoko North-East. Une liste de 2010 attribue KAA à Akoko South ou Oka. |
| ANG | prefix | letters | Akoko North-West | Ondo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| SUA | prefix | letters | Akoko South-East | Ondo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. Le chef-lieu Isua appartient à Akoko South-East. D'autres listes indiquent SUA pour Akoko South ou Akoko South-West. |
| KAK | prefix | letters | Akoko South-West | Ondo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. Le chef-lieu Oka Akoko appartient à Akoko South-West. D'autres listes indiquent KAK pour Akoko North-East ou Akoko North. |
| JTA | prefix | letters | Akure North | Ondo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. Le chef-lieu Ita Ogbolu appartient à Akure North. Plusieurs listes intervertissent les deux LGA d'Akure. |
| AKR | prefix | letters | Akure South | Ondo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. Le chef-lieu Akure appartient à Akure South. Plusieurs listes intervertissent Akure South et Akure North. |
| GKB | prefix | letters | Ese Odo | Ondo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| WEN | prefix | letters | Idanre | Ondo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| FGB | prefix | letters | Ifedore | Ondo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GBA | prefix | letters | Ilaje | Ondo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. Ilaje, également désigné dans une liste sous le nom d'Igbokoda ou, à tort, d'Ijaye. Une liste compilée de 2026 omet Ilaje. |
| LEL | prefix | letters | Ile-Oluji/Okeigbo | Ondo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| REL | prefix | letters | Irele | Ondo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| REE | prefix | letters | Odigbo | Ondo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. Des listes compilées divergentes indiquent le code REF pour Odigbo. |
| KTP | prefix | letters | Okitipupa | Ondo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BDR | prefix | letters | Ondo East | Ondo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| NND | prefix | letters | Ondo West | Ondo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| FFN | prefix | letters | Ose | Ondo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| WWW | prefix | letters | Owo | Ondo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GBN | prefix | letters | Aiyedaade | Osun | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| LGB | prefix | letters | Aiyedire | Osun | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| PRN | prefix | letters | Atakunmosa East | Osun | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| SSU | prefix | letters | Atakunmosa West | Osun | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| TAN | prefix | letters | Boluwaduro | Osun | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| RGB | prefix | letters | Boripe | Osun | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| EDT | prefix | letters | Ede North | Osun | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| EDE | prefix | letters | Ede South | Osun | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| AAW | prefix | letters | Egbedore | Osun | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| EJG | prefix | letters | Ejigbo | Osun | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| FFE | prefix | letters | Ife Central | Osun | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| FEE | prefix | letters | Ife East | Osun | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| PMD | prefix | letters | Ife North | Osun | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| FTD | prefix | letters | Ife South | Osun | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| FDY | prefix | letters | Ifedayo | Osun | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KNR | prefix | letters | Ifelodun | Osun | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| LRG | prefix | letters | Ila | Osun | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| LES | prefix | letters | Ilesa East | Osun | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| LEW | prefix | letters | Ilesa West | Osun | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| RLG | prefix | letters | Irepodun | Osun | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KRE | prefix | letters | Irewole | Osun | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| APM | prefix | letters | Isokan | Osun | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| WWD | prefix | letters | Iwo | Osun | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BKN | prefix | letters | Obokun | Osun | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| DTN | prefix | letters | Odo-Otin | Osun | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BDS | prefix | letters | Ola-Oluwa | Osun | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GNN | prefix | letters | Olorunda | Osun | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| JJS | prefix | letters | Oriade | Osun | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| FNN | prefix | letters | Orolu | Osun | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| SGB | prefix | letters | Osogbo | Osun | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| LEF | suffix | letters | Ife Central | Osun | non | Historique. Attesté pour Ife Central (Ile-Ife) en 2010. Les listes actuelles indiquent FFE. |
| JBL | prefix | letters | Afijio | Oyo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| MNY | prefix | letters | Akinyele | Oyo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| FMT | prefix | letters | Atiba | Oyo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| TDE | prefix | letters | Atisbo | Oyo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| EGB | prefix | letters | Egbeda | Oyo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BDJ | prefix | letters | Ibadan North | Oyo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| AGG | prefix | letters | Ibadan North-East | Oyo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| NRK | prefix | letters | Ibadan North-West | Oyo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. Des listes compilées divergentes indiquent le code MRK pour Ibadan North-West. |
| MAP | prefix | letters | Ibadan South-East | Oyo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| LUY | prefix | letters | Ibadan South-West | Oyo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| IRP | prefix | letters | Ibarapa Central | Oyo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. Le chef-lieu Igbo-Ora appartient à Ibarapa Central. Plusieurs listes permutent les trois codes d'Ibarapa. |
| RUW | prefix | letters | Ibarapa East | Oyo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. Le chef-lieu Eruwa appartient à Ibarapa East. Plusieurs listes permutent les trois codes d'Ibarapa. |
| AYT | prefix | letters | Ibarapa North | Oyo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. Le chef-lieu Ayete appartient à Ibarapa North. Plusieurs listes permutent les trois codes d'Ibarapa. |
| DDA | prefix | letters | Ido | Oyo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KSH | prefix | letters | Irepo | Oyo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| SEY | prefix | letters | Iseyin | Oyo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| TUT | prefix | letters | Itesiwaju | Oyo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| WEL | prefix | letters | Iwajowa | Oyo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KEH | prefix | letters | Kajola | Oyo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| YNF | prefix | letters | Lagelu | Oyo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KNH | prefix | letters | Ogbomosho North | Oyo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| AME | prefix | letters | Ogbomosho South | Oyo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| AJW | prefix | letters | Ogo Oluwa | Oyo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GBY | prefix | letters | Olorunsogo | Oyo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| YRE | prefix | letters | Oluyole | Oyo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| AKN | prefix | letters | Ona Ara | Oyo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GBH | prefix | letters | Orelope | Oyo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KKY | prefix | letters | Orire | Oyo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| YYY | prefix | letters | Oyo East | Oyo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| JND | prefix | letters | Oyo West | Oyo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GMD | prefix | letters | Saki East | Oyo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| SHK | prefix | letters | Saki West | Oyo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| RSD | prefix | letters | Surulere | Oyo | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GBR | prefix | letters | Ifeloju | Oyo | non | Historique. Attesté en 2010 sous le nom d'Ifeloju (Igbo-Ora) ; encore Igbo-Ora en 2019 et 2020. Ibarapa North a été créé en 1996 à partir de l'ancien Ifeloju. Les répertoires actuels donnent le code IRP pour Igbo-Ora ou Ibarapa Central. |
| SAB | suffix | letters | Ogbomosho North | Oyo | non | Historique. Attesté pour Ogbomoso North (Sabo) en 2010. Les listes actuelles indiquent KNH. |
| OY | prefix | letters | Oyo | Oyo | non | Historique. Code d'État d'Oyo dans le système antérieur à 1992, par exemple OY 7744 YY. |
| YY | suffix | letters | Oyo | Oyo | non | Historique. Code de ville d'Oyo dans le système antérieur à 1992, par exemple OY 7744 YY. |
| BLD | prefix | letters | Barkin Ladi | Plateau | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BSA | prefix | letters | Bassa | Plateau | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BKK | prefix | letters | Bokkos | Plateau | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| ANW | prefix | letters | Jos East | Plateau | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| JJN | prefix | letters | Jos North | Plateau | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BUU | prefix | letters | Jos South | Plateau | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| DNG | prefix | letters | Kanam | Plateau | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KWK | prefix | letters | Kanke | Plateau | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| LGT | prefix | letters | Langtang North | Plateau | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| MBD | prefix | letters | Langtang South | Plateau | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| MGU | prefix | letters | Mangu | Plateau | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| TNK | prefix | letters | Mikang | Plateau | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| PKN | prefix | letters | Pankshin | Plateau | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| QAP | prefix | letters | Qua'an-Pan | Plateau | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| RYM | prefix | letters | Riyom | Plateau | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| SHD | prefix | letters | Shendam | Plateau | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| WAS | prefix | letters | Wase | Plateau | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| ABU | prefix | letters | Abua-Odual | Rivers | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| AHD | prefix | letters | Ahoada East | Rivers | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KNM | prefix | letters | Ahoada West | Rivers | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| ABM | prefix | letters | Akuku Toru | Rivers | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| NDN | prefix | letters | Andoni | Rivers | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BGM | prefix | letters | Asari Toru | Rivers | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BNY | prefix | letters | Bonny | Rivers | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| DEG | prefix | letters | Degema | Rivers | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| NCH | prefix | letters | Eleme | Rivers | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| MHA | prefix | letters | Emohua | Rivers | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KHE | prefix | letters | Etche | Rivers | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KPR | prefix | letters | Gokana | Rivers | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| SKP | prefix | letters | Ikwerre | Rivers | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BRR | prefix | letters | Khana | Rivers | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| RUM | prefix | letters | Obio-Akpor | Rivers | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| RGM | prefix | letters | Ogba-Egbema-Ndoni | Rivers | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GGU | prefix | letters | Ogu-Bolo | Rivers | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KRK | prefix | letters | Okrika | Rivers | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BER | prefix | letters | Omuma | Rivers | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| PBT | prefix | letters | Opobo-Nkoro | Rivers | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| AFM | prefix | letters | Oyigbo | Rivers | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| PHC | prefix | letters | Port Harcourt | Rivers | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| SKN | prefix | letters | Tai | Rivers | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| DBU | suffix | letters | Diobu | Rivers | non | Historique. Répertorié en 2010 comme district d'immatriculation de Diobu dans l'État de Rivers. Diobu est un quartier de Port Harcourt, et non une LGA distincte. |
| BNJ | prefix | letters | Binji | Sokoto | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. Des listes compilées divergentes indiquent le code BJN pour Binji. |
| BDN | prefix | letters | Bodinga | Sokoto | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. Des listes compilées divergentes indiquent le code DBN pour Bodinga. |
| DGS | prefix | letters | Dange Shuni | Sokoto | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GAD | prefix | letters | Gada | Sokoto | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GRY | prefix | letters | Goronyo | Sokoto | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BLE | prefix | letters | Gudu | Sokoto | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GWD | prefix | letters | Gwadabawa | Sokoto | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| LLA | prefix | letters | Illela | Sokoto | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| SAA | prefix | letters | Isa | Sokoto | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KBE | prefix | letters | Kebbe | Sokoto | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KWR | prefix | letters | Kware | Sokoto | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| RBA | prefix | letters | Rabah | Sokoto | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| SBN | prefix | letters | Sabon Birni | Sokoto | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| SGR | prefix | letters | Shagari | Sokoto | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| SLM | prefix | letters | Silame | Sokoto | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| SKK | prefix | letters | Sokoto North | Sokoto | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| SRZ | prefix | letters | Sokoto South | Sokoto | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| TBW | prefix | letters | Tambuwal | Sokoto | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| TGZ | prefix | letters | Tangaza | Sokoto | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| TRT | prefix | letters | Tureta | Sokoto | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| WMK | prefix | letters | Wamakko | Sokoto | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| WRN | prefix | letters | Wurno | Sokoto | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| YYB | prefix | letters | Yabo | Sokoto | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| TSW | suffix | letters | Tambuwal | Sokoto | non | Historique. Attesté pour Tambuwal en 2010. Les listes actuelles indiquent TBW. |
| ARD | prefix | letters | Ardo Kola | Taraba | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BAL | prefix | letters | Bali | Taraba | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| DGA | prefix | letters | Donga | Taraba | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GKA | prefix | letters | Gashaka | Taraba | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GAS | prefix | letters | Gassol | Taraba | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BBB | prefix | letters | Ibi | Taraba | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| JAL | prefix | letters | Jalingo | Taraba | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KLD | prefix | letters | Karim Lamido | Taraba | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KRM | prefix | letters | Kurmi | Taraba | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| LAU | prefix | letters | Lau | Taraba | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| SDA | prefix | letters | Sardauna | Taraba | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| TTM | prefix | letters | Takum | Taraba | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| USS | prefix | letters | Ussa | Taraba | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| WKR | prefix | letters | Wukari | Taraba | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| YRR | prefix | letters | Yorro | Taraba | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| TZG | prefix | letters | Zing | Taraba | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GBU | suffix | letters | Sardauna | Taraba | non | Historique. Attesté pour Sardauna (Gembu) en 2010. Les listes actuelles indiquent SDA. |
| WD | prefix | letters | Ondo | Région occidentale | non | Historique. Attesté pour des véhicules d'Ondo dans l'ancienne Western Region, par exemple WD 124. |
| GSH | prefix | letters | Bade | Yobe | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| DPH | prefix | letters | Bursari | Yobe | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| DTR | prefix | letters | Damaturu | Yobe | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| FKA | prefix | letters | Fika | Yobe | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| FUN | prefix | letters | Fune | Yobe | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GDM | prefix | letters | Geidam | Yobe | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GJB | prefix | letters | Gujba | Yobe | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GLN | prefix | letters | Gulani | Yobe | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| JAK | prefix | letters | Jakusko | Yobe | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KRS | prefix | letters | Karasuwa | Yobe | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| MCN | prefix | letters | Machina | Yobe | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| NNR | prefix | letters | Nangere | Yobe | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| NGU | prefix | letters | Nguru | Yobe | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| PKM | prefix | letters | Potiskum | Yobe | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| TMW | prefix | letters | Tarmuwa | Yobe | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| YUN | prefix | letters | Yunusari | Yobe | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| YSF | prefix | letters | Yusufari | Yobe | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| ANK | prefix | letters | Anka | Zamfara | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BKA | prefix | letters | Bakura | Zamfara | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BMJ | prefix | letters | Birnin Magaji/Kiyawa | Zamfara | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BKM | prefix | letters | Bukkuyum | Zamfara | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| BUG | prefix | letters | Bungudu | Zamfara | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GMM | prefix | letters | Gummi | Zamfara | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| GUS | prefix | letters | Gusau | Zamfara | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| KRN | prefix | letters | Kaura-Namoda | Zamfara | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| MRD | prefix | letters | Maradun | Zamfara | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| MRR | prefix | letters | Maru | Zamfara | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| SKF | prefix | letters | Shinkafi | Zamfara | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| TMA | prefix | letters | Talata-Mafara | Zamfara | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| TSF | prefix | letters | Tsafe | Zamfara | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| ZRM | prefix | letters | Zurmi | Zamfara | oui | Préfixe depuis 2011 ; de 1992 à 2011, le même code LGA figurait à la fin. |
| STS | suffix | letters | Tsafe | Zamfara | non | Historique. Répertorié en 2010 sous Sokoto pour Tsafe ; Tsafe se trouve aujourd'hui dans l'État de Zamfara. Les listes actuelles indiquent TSF. |
