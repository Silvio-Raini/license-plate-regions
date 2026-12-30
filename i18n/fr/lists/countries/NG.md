# Nigéria (NG)

- Continent: Afrique
- Entrées: 838 (777 actifs, 61 inactifs)
- Données: [`NG.json`](../../data/countries/NG.json)
- Notes: [`NG.md`](../../notes/NG.md)
- Sources: [`NG.md`](../../sources/NG.md)

## Informations complémentaires

# Nigéria (NG)

## Système actuel
Depuis 1992, les plaques d'immatriculation civiles portent un code LGA à trois chiffres. De 1992 à 2011, il était au bas de l’échelle (`AB123-CDE`, `position: suffix`). Depuis le changement en 2011, le même code est apparu à l'avant (`ABC-123DE`, `position: prefix`). L’État apparaît comme un nom et un slogan sur le panneau, et non comme son propre code régional dans le format civil actuel.

Le Nigeria compte 36 États et le Territoire de la capitale fédérale, ainsi que 768 zones de gouvernement local et 6 conseils régionaux. L'ensemble de données contient ces 774 codes ainsi que trois autres codes d'approbation FCT : RSH Karshi, RBC Rubochi et YAB Yaba. Ces trois-là ne font pas partie des six conseils régionaux statutaires.

`region_name` est le nom anglais de la LGA. `parent_region` est l'État ou le territoire de la capitale fédérale. Lorsque les listes attribuent le même code à différentes LGA, la ville principale occupée décide : Agbor = Ika Sud, Owa-Oyibu = Ika Nord-Est, Odo Ere = Yagba Ouest, Isanlu = Yagba Est, Eruwa = Ibarapa Est, Igbo-Ora = Ibarapa Centre, Ayete = Ibarapa Nord, Akure = Akure Sud, Ikare = Akoko Nord-Est, Oka Akoko = Akoko Sud-ouest, Isua = Akoko Sud-Est.

## Différentes listes de collections
Une deuxième famille de liste échange des lettres ou des affectations pour plusieurs LGA. Le code que la liste des plaques d'immatriculation de 2010 et l'annuaire de 2026 utilisent ensemble a été adopté, à condition que la ville principale y corresponde. Les différents codes ne sont pas répertoriés sous forme d'entrées distinctes :

- Orsu AWT au lieu de AWD ; Bodinga DBN au lieu de BDN ; Binji BJN au lieu de BNJ ; Uhunmwonde HER au lieu de DSE ; Gabasawa DSW au lieu de GSW ; Akamkpa RAM au lieu de KAM ; Ikole RLE au lieu de KLE ; Malumfashi MNF au lieu de MLF ; Ibadan Nord-Ouest MRK au lieu de NRK ; Odigbo REF au lieu de REE ; Shagamu SMG au lieu de SGM ; Remo Nord JRM au lieu de SRA ; Tofa TEA au lieu de TFA ; Ado-Odo/Ota OTA au lieu de TTD ; Ijebu Nord-Est JNE au lieu de TTN ; Wushishi WSU au lieu de WSH.
- La même famille de liste échange Ika, Yagba, Akure, Akoko et Ibarapa. Ilaje y manque ; le code GBA est documenté ailleurs pour Ilaje ou Igbokoda.

## Historique
Les codes LGA remplacés de la liste 2010 sont enregistrés sous la forme `is_active: false` si les annuaires actuels spécifient un code différent pour le même LGA. Lorsqu’une liste de 2019 ou 2020 avait encore l’ancien code comme préfixe actuel, elle indique `position: prefix` ; sinon `suffix` pour le système jusqu'en 2011.

Codes réutilisés :
- KAT : 2010 Katsina, aujourd'hui Kaita. Katsina porte KTN.
- KRF : 2010 Kurfi à Katsina, aujourd'hui Kirfi à Bauchi. Kurfi porte du KUF.
- SHM : 2010 Shomolu à Lagos, aujourd'hui Shongom à Gombe. Shomolu porte du SMK.

Avant 1992, il existait des codes régionaux et municipaux. Occupés et enregistrés sont LA Lagos, ON Onitsha, BYA Jos, WD Ondo, ENC Enugu, OY et YY pour Oyo, BD et BB pour Bendel ou Benin City et D pour Ikorodu.

## Non enregistré
- Plaques d'immatriculation gouvernementales, militaires, policières, diplomatiques, consulaires et marchandes.
- Plaques d'immatriculation personnalisées.
- L'indication BA et LA dans un tableau Wikipédia n'est pas adoptée comme code civil distinct ; l'état apparaît comme nom sur le panneau dans le format actuel.

## Lacunes
- Il manque une liste complète des codes avant 1992. Non adopté : OO, supposé uniquement être Abuja ; Z, juste parce qu'un véhicule a été photographié à Zaria ; WAC, décrit comme une plaque d'immatriculation Oyo mais non résolu comme code de localisation ; OG…E pour Ake Abeokuta, car les lettres de région et de lieu ne sont utilisées qu'ensemble ; LAB, sans résolution.
- Non retiré de la liste 2010 car la localisation n'est pas claire : AED Ekpe-Atai, APB Adoni/Opobo, AUQ Uquo-Ibeno.
- La liste 2010 attribue KAA Oka ou Akoko Sud et KAK Ikare ou Akoko Nord Est. Plus tard, les listes d'Ondo attribuent KAA Ikare et KAK Oka. La dernière affectation est adoptée comme actuelle ; un changement de signification antérieur n’est pas enregistré séparément en tant qu’entrée historique.
- Seules les listes de 2020 prouvent que l'EKD et le DWN ont encore été délivrés après 2011, et non par une liste officielle de remplacement. Ils sont répertoriés comme historiques car les annuaires 2025 et 2026 mentionnent AKA et SGD.
- Une liste complète officielle du FRSC des codes LGA n'était pas disponible.

## Sources

# Sources NG

- -https://en.wikipedia.org/wiki/Vehicle_registration_plates_of_Nigeria
- -https://en.wikipedia.org/wiki/Local_government_areas_of_Nigeria
- -https://en.wikipedia.org/wiki/Ika_South
- -https://en.wikipedia.org/wiki/Akoko_North-East
- -https://en.wikipedia.org/wiki/Akoko_South-East
- -https://en.wikipedia.org/wiki/Akoko_South-West
- -https://en.wikipedia.org/wiki/Akure_South
- -https://en.wikipedia.org/wiki/Ibarapa_East
- -https://en.wikipedia.org/wiki/Ibarapa_Central
- -https://en.wikipedia.org/wiki/Ibarapa_North
- -https://en.wikipedia.org/wiki/Yagba_East
- -https://en.wikipedia.org/wiki/Yagba_West
- -https://awoofcarsauction.com/plate-number-codes
- -https://awoofcarsauction.com/plate-number-codes/abia
- -https://awoofcarsauction.com/plate-number-codes/adamawa
- -https://awoofcarsauction.com/plate-number-codes/akwa-ibom
- -https://awoofcarsauction.com/plate-number-codes/anambra
- -https://awoofcarsauction.com/plate-number-codes/bauchi
- -https://awoofcarsauction.com/plate-number-codes/bayelsa
- -https://awoofcarsauction.com/plate-number-codes/benue
- -https://awoofcarsauction.com/plate-number-codes/borno
- -https://awoofcarsauction.com/plate-number-codes/cross-river
- -https://awoofcarsauction.com/plate-number-codes/delta
- -https://awoofcarsauction.com/plate-number-codes/ebonyi
- -https://awoofcarsauction.com/plate-number-codes/edo
- -https://awoofcarsauction.com/plate-number-codes/ekiti
- -https://awoofcarsauction.com/plate-number-codes/enugu
- -https://awoofcarsauction.com/plate-number-codes/gombe
- -https://awoofcarsauction.com/plate-number-codes/imo
- -https://awoofcarsauction.com/plate-number-codes/jigawa
- -https://awoofcarsauction.com/plate-number-codes/kaduna
- -https://awoofcarsauction.com/plate-number-codes/kano
- -https://awoofcarsauction.com/plate-number-codes/katsina
- -https://awoofcarsauction.com/plate-number-codes/kebbi
- -https://awoofcarsauction.com/plate-number-codes/kogi
- -https://awoofcarsauction.com/plate-number-codes/kwara
- -https://awoofcarsauction.com/plate-number-codes/lagos
- -https://awoofcarsauction.com/plate-number-codes/nasarawa
- -https://awoofcarsauction.com/plate-number-codes/niger
- -https://awoofcarsauction.com/plate-number-codes/ogun
- -https://awoofcarsauction.com/plate-number-codes/ondo
- -https://awoofcarsauction.com/plate-number-codes/osun
- -https://awoofcarsauction.com/plate-number-codes/oyo
- -https://awoofcarsauction.com/plate-number-codes/plateau
- -https://awoofcarsauction.com/plate-number-codes/rivers
- -https://awoofcarsauction.com/plate-number-codes/sokoto
- -https://awoofcarsauction.com/plate-number-codes/taraba
- -https://awoofcarsauction.com/plate-number-codes/yobe
- -https://awoofcarsauction.com/plate-number-codes/zamfara
- -https://awoofcarsauction.com/plate-number-codes/abuja
- -https://www.naira.autos/blog/nigeria-vehicle-plate-number-codes-all-states
- -https://www.eduweb.com.ng/nigeria-vehicle-plate-number-codes/
- -https://www.eduweb.com.ng/ondo-state-plate-number-codes/
- -https://www.eduweb.com.ng/edo-state-plate-number-codes/
- -http://www.authorandbookinfo.com/kingkong/where/ngr.htm
- -https://web.archive.org/web/20101106024702/www.kingkong.demon.co.uk/where/ngr.htm
- -https://uk.wikipedia.org/wiki/Номерні_знаки_Нігерії
- -https://autojosh.com/codes-and-colors-on-nigerian-vehicle-registration-number-plates-and-their-meaning/
- -https://autojosh.com/alphanumeric-codes-on-lagos-state-license-plate-numbers-and-their-meaning/
- -https://autojosh.com/lagos-state-license-plate-number-codes-mean/
- -https://autojosh.com/ogun-number-plate-codes/
- -https://autojosh.com/alphanumeric-codes-on-ogun-state-license-plate-numbers-and-their-meaning/
- -https://autojosh.com/edo-plate-number-codes/
- -https://autojosh.com/the-heartbeat-of-nigeria-alphanumeric-codes-on-edo-state-license-plate-numbers-and-their-meaning/
- -https://autojosh.com/oyo-plate-number-codes/
- -https://autojosh.com/imo-state-plate-number-codes-meaning/
- -https://autojosh.com/eastern-heart-land-codes-on-imo-state-license-plate-numbers-and-their-meaning/
- -https://autojosh.com/home-of-hospitality-alphanumeric-codes-on-katsina-state-license-plate-numbers-and-their-meaning/
- -https://autojosh.com/delta-plate-number-codes/
- -https://autojosh.com/the-big-heart-codes-on-delta-state-license-plate-numbers-and-their-meaning/
- -https://autojosh.com/abuja-number-plate-codes/
- -https://autojosh.com/centre-of-unity-alphanumeric-codes-on-abuja-license-plate-numbers-and-their-meaning/
- -https://carpapers.com.ng/2019/10/18/ondo-state-plate-numbers-and-their-local-governments/
- -https://carpapers.com.ng/2019/10/13/oyo-state-plate-numbers-and-their-local-governments/
- -https://globallicenseplates.com/en/countries/nigeria/
- -https://globallicenseplates.com/en/countries/nigeria/old-plates/
- -https://www.dna.nl/nigeria.htm
- -https://blog.europlate.org.uk/2013/02/17/1044/
- -http://www.sdiarticle1.in/prh/JSRR_22/2013/1378465044-9-Revised-manuscript_version2.pdf

## Codes

| Code | Position | Type | Région | Région parente | Actif | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| EZA | prefix | letters | Aba North | Abia | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| ABA | prefix | letters | Aba South | Abia | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| ACH | prefix | letters | Arochukwu | Abia | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BND | prefix | letters | Bende | Abia | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KWU | prefix | letters | Ikwuano | Abia | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KPU | prefix | letters | Isiala Ngwa North | Abia | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| MBA | prefix | letters | Isiala Ngwa South | Abia | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| MBL | prefix | letters | Isuikwuato | Abia | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| NGK | prefix | letters | Obi Ngwa | Abia | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| HAF | prefix | letters | Ohafia | Abia | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| SSM | prefix | letters | Osisioma Ngwa | Abia | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GWB | prefix | letters | Ugwunagbo | Abia | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KEK | prefix | letters | Ukwa East | Abia | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KKE | prefix | letters | Ukwa West | Abia | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| UNC | prefix | letters | Umu Nneochi | Abia | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| UMA | prefix | letters | Umuahia North | Abia | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| APR | prefix | letters | Umuahia South | Abia | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| DSA | prefix | letters | Demsa | Adamawa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| FUR | prefix | letters | Fufore | Adamawa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GAN | prefix | letters | Ganye | Adamawa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GRE | prefix | letters | Girei | Adamawa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GMB | prefix | letters | Gombi | Adamawa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GUY | prefix | letters | Guyuk | Adamawa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| HNG | prefix | letters | Hong | Adamawa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| JAD | prefix | letters | Jada | Adamawa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| LMR | prefix | letters | Lamurde | Adamawa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| MDG | prefix | letters | Madagali | Adamawa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| MAH | prefix | letters | Maiha | Adamawa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| MWA | prefix | letters | Mayo-Belwa | Adamawa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| MCH | prefix | letters | Michika | Adamawa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| MUB | prefix | letters | Mubi North | Adamawa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GYL | prefix | letters | Mubi South | Adamawa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| NUM | prefix | letters | Numan | Adamawa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| SHG | prefix | letters | Shelleng | Adamawa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| SNG | prefix | letters | Song | Adamawa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| TNG | prefix | letters | Toungo | Adamawa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| JMT | prefix | letters | Yola North | Adamawa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| YLA | prefix | letters | Yola South | Adamawa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| ABK | prefix | letters | Abak | Akwa Ibom | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KRT | prefix | letters | Eastern Obolo | Akwa Ibom | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KET | prefix | letters | Eket | Akwa Ibom | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KST | prefix | letters | Esit Eket | Akwa Ibom | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| AFH | prefix | letters | Essien Udim | Akwa Ibom | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| AEE | prefix | letters | Etim Ekpo | Akwa Ibom | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| ETN | prefix | letters | Etinan | Akwa Ibom | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| PNG | prefix | letters | Ibeno | Akwa Ibom | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| NGD | prefix | letters | Ibesikpo Asutan | Akwa Ibom | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BMT | prefix | letters | Ibiono-Ibom | Akwa Ibom | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| NYA | prefix | letters | Ika | Akwa Ibom | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KKN | prefix | letters | Ikono | Akwa Ibom | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KTS | prefix | letters | Ikot Abasi | Akwa Ibom | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KTE | prefix | letters | Ikot Ekpene | Akwa Ibom | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| DRK | prefix | letters | Ini | Akwa Ibom | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| TTU | prefix | letters | Itu | Akwa Ibom | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| ENW | prefix | letters | Mbo | Akwa Ibom | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| MKP | prefix | letters | Mkpat-Enin | Akwa Ibom | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| TAI | prefix | letters | Nsit-Atai | Akwa Ibom | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| AFG | prefix | letters | Nsit-Ibom | Akwa Ibom | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KTD | prefix | letters | Nsit-Ubium | Akwa Ibom | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| NTE | prefix | letters | Obot Akara | Akwa Ibom | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KPD | prefix | letters | Okobo | Akwa Ibom | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| ABT | prefix | letters | Onna | Akwa Ibom | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| RNN | prefix | letters | Oron | Akwa Ibom | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KTM | prefix | letters | Oruk Anam | Akwa Ibom | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| EYF | prefix | letters | Udung-Uko | Akwa Ibom | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KPK | prefix | letters | Ukanafun | Akwa Ibom | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| DUU | prefix | letters | Uruan | Akwa Ibom | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| UFG | prefix | letters | Urue-Offong/Oruko | Akwa Ibom | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| UYY | prefix | letters | Uyo | Akwa Ibom | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KTK | suffix | letters | Ukanafun | Akwa Ibom | non | Historique. amendment.ght 2010 pour Ukanafun (Ikot Akpa Nkuk). Les listes actuelles appellent KPK. |
| AGU | prefix | letters | Aguata | Anambra | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| AAH | prefix | letters | Anambra East | Anambra | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| NZM | prefix | letters | Anambra West | Anambra | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| NEN | prefix | letters | Anaocha | Anambra | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| ACA | prefix | letters | Awka North | Anambra | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| AWK | prefix | letters | Awka South | Anambra | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| NKK | prefix | letters | Ayamelum | Anambra | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KPP | prefix | letters | Dunukofia | Anambra | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| ZBL | prefix | letters | Ekwusigo | Anambra | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GDD | prefix | letters | Idemili North | Anambra | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| JJT | prefix | letters | Idemili South | Anambra | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| HAL | prefix | letters | Ihiala | Anambra | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| ABN | prefix | letters | Njikoka | Anambra | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| NNE | prefix | letters | Nnewi North | Anambra | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| UKP | prefix | letters | Nnewi South | Anambra | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| ATN | prefix | letters | Ogbaru | Anambra | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| NSH | prefix | letters | Onitsha North | Anambra | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| FGG | prefix | letters | Onitsha South | Anambra | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| AJL | prefix | letters | Orumba North | Anambra | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| UMZ | prefix | letters | Orumba South | Anambra | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| HTE | prefix | letters | Oyi | Anambra | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| ANU | suffix | letters | Nnewi South | Anambra | non | Historique. amendment 2010 pour Nnewi South (UAUTO). Les listes actuelles appellent UKP. |
| ALK | prefix | letters | Alkaleri | Bauchi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BAU | prefix | letters | Bauchi | Bauchi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BGR | prefix | letters | Bogoro | Bauchi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| DBM | prefix | letters | Damban | Bauchi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| DRZ | prefix | letters | Darazo | Bauchi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| DAS | prefix | letters | Dass | Bauchi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GAM | prefix | letters | Gamawa | Bauchi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GJW | prefix | letters | Ganjuwa | Bauchi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GYD | prefix | letters | Giade | Bauchi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| TSG | prefix | letters | Itas/Gadau | Bauchi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| JMA | prefix | letters | Jama'are | Bauchi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KTG | prefix | letters | Katagum | Bauchi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KRF | prefix | letters | Kirfi | Bauchi | oui | Depuis 2011 supported; d'ici 1992 à 2011, le même code LGA était à la fin. Aujourd'hui Kirfi dans Bauchi. Une liste 2010 assigne KRF à Kurfi dans Katsina; Kurfi porte KUF aujourd'hui. |
| MSA | prefix | letters | Misau | Bauchi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| NNG | prefix | letters | Ningi | Bauchi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| SHR | prefix | letters | Shira | Bauchi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| TFB | prefix | letters | Tafawa Balewa | Bauchi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| TRR | prefix | letters | Toro | Bauchi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| WRJ | prefix | letters | Warji | Bauchi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| ZAK | prefix | letters | Zaki | Bauchi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KFM | suffix | letters | Ganjuwa | Bauchi | non | Historique. amendment pour Ganjuwa (KaAUT Madaki). Listes actuelles nom GJW. |
| KGA | suffix | letters | Katagum | Bauchi | non | Historique. amendment 2010 documenté pour Katagum expectedAUTO (Azare). |
| YAN | suffix | letters | Shira | Bauchi | non | Historique. amendment pour Shira (Yana). completeAUT. |
| BRS | prefix | letters | Brass | Bayelsa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KMR | prefix | letters | Ekeremor | Bayelsa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KMK | prefix | letters | Kolokuma/Opokuma | Bayelsa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| NEM | prefix | letters | Nembe | Bayelsa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GBB | prefix | letters | Ogbia | Bayelsa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| SAG | prefix | letters | Sagbama | Bayelsa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| SPR | prefix | letters | Southern Ijaw | Bayelsa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| YEN | prefix | letters | Yenagoa | Bayelsa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BB | suffix | letters | Benin City | Bendel | non | Historique. amendmenteght. Code de la ville de Bénin dans l'ancien Bendel, exemple BD 6662 BB. |
| GMU | prefix | letters | Ado | Benue | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GTU | prefix | letters | Agatu | Benue | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GKP | prefix | letters | Apa | Benue | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BKB | prefix | letters | Buruku | Benue | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GBK | prefix | letters | Gboko | Benue | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| YGJ | prefix | letters | Guma | Benue | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| ALD | prefix | letters | Gwer East | Benue | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| NAK | prefix | letters | Gwer West | Benue | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KAL | prefix | letters | Katsina-Ala | Benue | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| TSE | prefix | letters | Konshisha | Benue | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| WDP | prefix | letters | Kwande | Benue | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GBG | prefix | letters | Logo | Benue | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| MKD | prefix | letters | Makurdi | Benue | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BRT | prefix | letters | Obi | Benue | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BGT | prefix | letters | Ogbadibo | Benue | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| DKP | prefix | letters | Ohimini | Benue | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| JUX | prefix | letters | Oju | Benue | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| PKG | prefix | letters | Okpokwu | Benue | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| TKP | prefix | letters | Otukpo | Benue | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| WNN | prefix | letters | Tarka | Benue | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| UKM | prefix | letters | Ukum | Benue | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| SEL | prefix | letters | Ushongo | Benue | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| VDY | prefix | letters | Vandeikya | Benue | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| ADM | prefix | letters | Abadam | Borno | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| ASU | prefix | letters | Askira/Uba | Borno | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BAM | prefix | letters | Bama | Borno | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BAY | prefix | letters | Bayo | Borno | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BBU | prefix | letters | Biu | Borno | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| CBK | prefix | letters | Chibok | Borno | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| DAM | prefix | letters | Damboa | Borno | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| DKW | prefix | letters | Dikwa | Borno | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GUB | prefix | letters | Gubio | Borno | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GZM | prefix | letters | Guzamala | Borno | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GZA | prefix | letters | Gwoza | Borno | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| HWL | prefix | letters | Hawul | Borno | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| JRE | prefix | letters | Jere | Borno | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KGG | prefix | letters | Kaga | Borno | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KBG | prefix | letters | Kala/Balge | Borno | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KDG | prefix | letters | Konduga | Borno | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KWA | prefix | letters | Kukawa | Borno | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KWY | prefix | letters | Kwaya Kusar | Borno | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| MAF | prefix | letters | Mafa | Borno | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| MGM | prefix | letters | Magumeri | Borno | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| MAG | prefix | letters | Maiduguri | Borno | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| MAR | prefix | letters | Marte | Borno | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| MBR | prefix | letters | Mobbar | Borno | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| MNG | prefix | letters | Monguno | Borno | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| NGL | prefix | letters | Ngala | Borno | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| NGZ | prefix | letters | Nganzai | Borno | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| SHN | prefix | letters | Shani | Borno | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| ASK | suffix | letters | Askira/Uba | Borno | non | 2010 pour amendment/Uba. Listes actuelles expectedAUTO. |
| TGD | prefix | letters | Abi | Cross River | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KAM | prefix | letters | Akamkpa | Cross River | oui | Depuis le amendment deght 2011 ; de 1992 à expected 2011 le même code LGA était à la fin. Différentes listes de collecte appellent le code RAM pour Akamkpa. |
| KTA | prefix | letters | Akpabuyo | Cross River | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BKS | prefix | letters | Bakassi | Cross River | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| ABE | prefix | letters | Bekwarra | Cross River | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| AKP | prefix | letters | Biase | Cross River | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BJE | prefix | letters | Boki | Cross River | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| CAL | prefix | letters | Calabar Municipal | Cross River | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| ANA | prefix | letters | Calabar South | Cross River | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| EFE | prefix | letters | Etung | Cross River | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KMM | prefix | letters | Ikom | Cross River | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BNS | prefix | letters | Obanliku | Cross River | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BRA | prefix | letters | Obubra | Cross River | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| UDU | prefix | letters | Obudu | Cross River | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| DUK | prefix | letters | Odukpani | Cross River | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GGJ | prefix | letters | Ogoja | Cross River | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GEP | prefix | letters | Yakurr | Cross River | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| CKK | prefix | letters | Yala | Cross River | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| SLK | prefix | letters | Aniocha North | Delta | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GWK | prefix | letters | Aniocha South | Delta | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BMA | prefix | letters | Bomadi | Delta | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BUR | prefix | letters | Burutu | Delta | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| SKL | prefix | letters | Ethiope East | Delta | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GRA | prefix | letters | Ethiope West | Delta | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| AYB | prefix | letters | Ika North East | Delta | oui | Depuis 2011 supported ; d'ici 1992 à 2011 le même code LGA était à la fin. La ville principale Owa-Oyibu appartient à Ika Nord-Est. Plusieurs listes échangent les deux Ika LGA. |
| AGB | prefix | letters | Ika South | Delta | oui | Depuis 2011 supported ; d'ici 1992 à 2011, le même code LGA était à la fin. La ville principale d'Agbor appartient à Ika South. Plusieurs listes échangent Ika South et Ika North East. |
| DSZ | prefix | letters | Isoko North | Delta | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| LEH | prefix | letters | Isoko South | Delta | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| ABH | prefix | letters | Ndokwa East | Delta | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KWC | prefix | letters | Ndokwa West | Delta | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KPE | prefix | letters | Okpe | Delta | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| AKU | prefix | letters | Oshimili North | Delta | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| ASB | prefix | letters | Oshimili South | Delta | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| PTN | prefix | letters | Patani | Delta | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| SAP | prefix | letters | Sapele | Delta | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| ALA | prefix | letters | Udu | Delta | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| UGH | prefix | letters | Ughelli North | Delta | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| JRT | prefix | letters | Ughelli South | Delta | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BKW | prefix | letters | Ukwuani | Delta | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| EFR | prefix | letters | Uvwie | Delta | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KLK | prefix | letters | Warri North | Delta | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| WWR | prefix | letters | Warri South | Delta | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GBJ | prefix | letters | Warri South West | Delta | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| DET | prefix | letters | Ethiope West | Delta | non | Historique. amendment 2010 et 2020 pour Ethiope expectedAUT (Oghara). |
| DNB | prefix | letters | Ika North East | Delta | non | Historique. amendment 2010ght 2020 pour Ika North East (Owa-Oyibo). |
| WAR | suffix | letters | Warri South | Delta | non | Historique. amendment enregistré pour Warri South en 2010. |
| ENC | prefix | letters | Enugu | East Central | non | Historique. amendmentéght. Documenté pour les véhicules d'Enugu dans l'ancienne région du Centre Est, par exemple ENC 162. |
| AKL | prefix | letters | Abakaliki | Ebonyi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| AFK | prefix | letters | Afikpo North | Ebonyi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| EDA | prefix | letters | Afikpo South | Ebonyi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| UGB | prefix | letters | Ebonyi | Ebonyi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| EBJ | prefix | letters | Ezza North | Ebonyi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| NKE | prefix | letters | Ezza South | Ebonyi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| CHR | prefix | letters | Ikwo | Ebonyi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| ZLL | prefix | letters | Ishielu | Ebonyi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| SKA | prefix | letters | Ivo | Ebonyi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BKL | prefix | letters | Izzi | Ebonyi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BZR | prefix | letters | Ohaozara | Ebonyi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| HKW | prefix | letters | Ohaukwu | Ebonyi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| NCA | prefix | letters | Onicha | Ebonyi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GAR | prefix | letters | Akoko-Edo | Edo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| USL | prefix | letters | Egor | Edo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| RRU | prefix | letters | Esan Central | Edo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| URM | prefix | letters | Esan North-East | Edo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| UBJ | prefix | letters | Esan South-East | Edo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| EKP | prefix | letters | Esan West | Edo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| FUG | prefix | letters | Etsako Central | Edo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| AGD | prefix | letters | Etsako East | Edo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| AUC | prefix | letters | Etsako West | Edo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GUE | prefix | letters | Igueben | Edo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| DGE | prefix | letters | Ikpoba Okha | Edo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BEN | prefix | letters | Oredo | Edo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| ABD | prefix | letters | Orhionmwon | Edo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| AKA | prefix | letters | Ovia North-East | Edo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GBZ | prefix | letters | Ovia South-West | Edo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| AFZ | prefix | letters | Owan East | Edo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| SGD | prefix | letters | Owan West | Edo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| EHR | prefix | letters | Uhunmwonde | Edo | oui | Depuis lend 2011 préfixe; de 1992 à 2011 le même code LGA était à la fin. Différentes listes de collecte donnent le code HER pour Uhunmwonde. |
| EKD | prefix | letters | Ovia North-East | Edo | non | Historique. amendment.ght. 2010 et 2020 pour Ovia Nord-Est (Okada). Les listes actuelles mentionnent AKA. |
| DWN | prefix | letters | Owan West | Edo | non | Historique. amendment 2010ght 2020 pour Owan West expected (Sabongida Ora). Les listes actuelles mentionnent SGD. |
| ADK | prefix | letters | Ado Ekiti | Ekiti | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| EFY | prefix | letters | Efon | Ekiti | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| MUE | prefix | letters | Ekiti East | Ekiti | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| LAW | prefix | letters | Ekiti South-West | Ekiti | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| AMK | prefix | letters | Ekiti West | Ekiti | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| EMR | prefix | letters | Emure | Ekiti | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| DEA | prefix | letters | Gbonyin | Ekiti | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| DEK | prefix | letters | Ido Osi | Ekiti | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| JER | prefix | letters | Ijero | Ekiti | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KER | prefix | letters | Ikere | Ekiti | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KLE | prefix | letters | Ikole | Ekiti | oui | Depuis lend 2011 préfixe; de 1992 à 2011 le même code LGA était à la fin. Différentes listes de collecte donnent le code RLE pour Ikole. |
| YEK | prefix | letters | Ilejemeje | Ekiti | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GED | prefix | letters | Irepodun/Ifelodun | Ekiti | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| SSE | prefix | letters | Ise/Orun | Ekiti | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| TUN | prefix | letters | Moba | Ekiti | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| YEE | prefix | letters | Oye | Ekiti | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| NDM | suffix | letters | Ekiti East | Ekiti | non | Historique. supported Ekiti East (Omuo-Ekiti) en 2010; Ekiti East est maintenant situé à Ekiti. Les listes actuelles mentionnent MUE. |
| DBR | prefix | letters | Aninri | Enugu | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| AWG | prefix | letters | Awgu | Enugu | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| NKW | prefix | letters | Enugu East | Enugu | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| ENU | prefix | letters | Enugu North | Enugu | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| UWN | prefix | letters | Enugu South | Enugu | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| AGW | prefix | letters | Ezeagu | Enugu | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GBD | prefix | letters | Igbo Etiti | Enugu | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| ENZ | prefix | letters | Igbo Eze North | Enugu | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BBG | prefix | letters | Igbo Eze South | Enugu | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KEM | prefix | letters | Isi Uzo | Enugu | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| MGL | prefix | letters | Nkanu East | Enugu | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| AGN | prefix | letters | Nkanu West | Enugu | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| NSK | prefix | letters | Nsukka | Enugu | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| JRV | prefix | letters | Oji River | Enugu | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BLF | prefix | letters | Udenu | Enugu | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| UDD | prefix | letters | Udi | Enugu | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| UMU | prefix | letters | Uzo-Uwani | Enugu | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| ABJ | prefix | letters | Abaji | Federal Capital Territory | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| ABC | prefix | letters | Abuja Municipal Area Council | Federal Capital Territory | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BWR | prefix | letters | Bwari | Federal Capital Territory | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GWA | prefix | letters | Gwagwalada | Federal Capital Territory | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| RSH | prefix | letters | Karshi | Federal Capital Territory | oui | Depuis 2011, le bureau des admissions dans le territoire de la capitale fédérale, aucun des six conseils régionaux, depuis le préfixe, 1992-2011 à la fin. |
| KUJ | prefix | letters | Kuje | Federal Capital Territory | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KWL | prefix | letters | Kwali | Federal Capital Territory | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| RBC | prefix | letters | Rubochi | Federal Capital Territory | oui | Depuis 2011, le bureau des admissions dans le territoire de la capitale fédérale, aucun des six conseils régionaux, depuis le préfixe, 1992-2011 à la fin. |
| YAB | prefix | letters | Yaba | Federal Capital Territory | oui | Depuis 2011, le bureau des admissions dans le territoire de la capitale fédérale, aucun des six conseils régionaux, depuis le préfixe, 1992-2011 à la fin. |
| AKK | prefix | letters | Akko | Gombe | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BLG | prefix | letters | Balanga | Gombe | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BLR | prefix | letters | Billiri | Gombe | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| DKU | prefix | letters | Dukku | Gombe | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| FKY | prefix | letters | Funakaye | Gombe | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GME | prefix | letters | Gombe | Gombe | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KLT | prefix | letters | Kaltungo | Gombe | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KWM | prefix | letters | Kwami | Gombe | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| NFD | prefix | letters | Nafada | Gombe | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| SHM | prefix | letters | Shongom | Gombe | oui | Depuis 2011hoe; de 1992 à 2011 le même code LGA était à la fin. Aujourd'hui Shongom à Gombe. Une liste 2010 assigne SHM Somolu à Lagos; Somolu porte SMK aujourd'hui. |
| YDB | prefix | letters | Yamaltu/Deba | Gombe | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BTA | suffix | letters | Balanga | Gombe | non | Historique.hoe Inscrit sous Bauchi pour Balanga (Talasse) en 2010; Balanga est maintenant à Gombe. Les listes actuelles mentionnent BLG. |
| NFB | suffix | letters | Nafada | Gombe | non | 2010 dirigé par Bauchi pour Nafada (Bajoga); Nafada est maintenant à Gombe. Les listes actuelles appellent NFD. |
| ABB | prefix | letters | Aboh Mbaise | Imo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| AFR | prefix | letters | Ahiazu Mbaise | Imo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| EHM | prefix | letters | Ehime Mbano | Imo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| ETU | prefix | letters | Ezinihitte | Imo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| URU | prefix | letters | Ideato North | Imo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| DFB | prefix | letters | Ideato South | Imo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| EKE | prefix | letters | Ihitte/Uboma | Imo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KED | prefix | letters | Ikeduru | Imo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| UML | prefix | letters | Isiala Mbano | Imo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| UMD | prefix | letters | Isu | Imo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| NWA | prefix | letters | Mbaitoli | Imo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| NGN | prefix | letters | Ngor Okpala | Imo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| UMK | prefix | letters | Njaba | Imo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| NKR | prefix | letters | Nkwerre | Imo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| AMG | prefix | letters | Nwangele | Imo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| TTK | prefix | letters | Obowo | Imo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GUA | prefix | letters | Oguta | Imo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| EBM | prefix | letters | Ohaji/Egbema | Imo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KGE | prefix | letters | Okigwe | Imo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KWE | prefix | letters | Onuimo | Imo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| RLU | prefix | letters | Orlu | Imo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| AWD | prefix | letters | Orsu | Imo | oui | Depuis 2011 préfixe; de 1992 à 2011 le même code LGA était à la fin. Différentes listes de collecte donnent le code AWT pour Orsu. |
| MMA | prefix | letters | Oru East | Imo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| NGB | prefix | letters | Oru West | Imo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| WER | prefix | letters | Owerri Municipal | Imo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| RRT | prefix | letters | Owerri North | Imo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| UMG | prefix | letters | Owerri West | Imo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KGF | prefix | letters | Okigwe | Imo | non | Historique. Occupé pour Okigwe en 2010 et 2019. Les listes actuelles mentionnent KGE. |
| MGD | prefix | letters | Oru | Imo | non | Historique. 2010 et 2019 pour l'ancien Oru (Mgbidi). Oru est maintenant divisé en Oru Est et Oru Ouest. |
| AUY | prefix | letters | Auyo | Jigawa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BBR | prefix | letters | Babura | Jigawa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BKD | prefix | letters | Birnin Kudu | Jigawa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BNW | prefix | letters | Birniwa | Jigawa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BUJ | prefix | letters | Buji | Jigawa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| DUT | prefix | letters | Dutse | Jigawa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GGW | prefix | letters | Gagarawa | Jigawa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GRK | prefix | letters | Garki | Jigawa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GML | prefix | letters | Gumel | Jigawa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GRR | prefix | letters | Guri | Jigawa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GRM | prefix | letters | Gwaram | Jigawa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GWW | prefix | letters | Gwiwa | Jigawa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| HJA | prefix | letters | Hadejia | Jigawa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| JHN | prefix | letters | Jahun | Jigawa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KHS | prefix | letters | Kafin Hausa | Jigawa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KGM | prefix | letters | Kaugama | Jigawa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KZR | prefix | letters | Kazaure | Jigawa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KKM | prefix | letters | Kiri Kasama | Jigawa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KYW | prefix | letters | Kiyawa | Jigawa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| MGR | prefix | letters | Maigatari | Jigawa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| MMR | prefix | letters | Malam Madori | Jigawa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| MGA | prefix | letters | Miga | Jigawa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| RNG | prefix | letters | Ringim | Jigawa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| RRN | prefix | letters | Roni | Jigawa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| STK | prefix | letters | Sule Tankarkar | Jigawa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| TAR | prefix | letters | Taura | Jigawa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| YKS | prefix | letters | Yankwashi | Jigawa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BMW | suffix | letters | Birniwa | Jigawa | non | Historique. Documenté pour Birniwa en 2010. Les listes actuelles appellent BNW. |
| DTU | suffix | letters | Dutse | Jigawa | non | Historique. 2010 documenté pour Dutse. Les listes actuelles mentionnent DUT. |
| WWA | suffix | letters | Gwiwa | Jigawa | non | Documenté pour Gwiwa en 2010. Les listes actuelles mentionnent GWW. |
| RNM | suffix | letters | Ringim | Jigawa | non | Historique. Enregistré pour Ringim en 2010. Les listes actuelles appellent RNG. |
| RNJ | suffix | letters | Roni | Jigawa | non | Historique. Enregistré pour Roni en 2010. Les listes actuelles appellent RRN. |
| BNG | prefix | letters | Birnin Gwari | Kaduna | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KJM | prefix | letters | Chikun | Kaduna | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GKW | prefix | letters | Giwa | Kaduna | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| TRK | prefix | letters | Igabi | Kaduna | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KAR | prefix | letters | Ikara | Kaduna | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KWB | prefix | letters | Jaba | Kaduna | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KAF | prefix | letters | Jema'a | Kaduna | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KCH | prefix | letters | Kachia | Kaduna | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| DKA | prefix | letters | Kaduna North | Kaduna | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| MKA | prefix | letters | Kaduna South | Kaduna | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KGK | prefix | letters | Kagarko | Kaduna | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KJR | prefix | letters | Kajuru | Kaduna | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KRA | prefix | letters | Kaura | Kaduna | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KRU | prefix | letters | Kauru | Kaduna | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| ANC | prefix | letters | Kubau | Kaduna | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| HKY | prefix | letters | Kudan | Kaduna | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| SNK | prefix | letters | Lere | Kaduna | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| MKR | prefix | letters | Makarfi | Kaduna | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| SBG | prefix | letters | Sabon Gari | Kaduna | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GWT | prefix | letters | Sanga | Kaduna | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| MGN | prefix | letters | Soba | Kaduna | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| ZKW | prefix | letters | Zangon Kataf | Kaduna | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| ZAR | prefix | letters | Zaria | Kaduna | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| AJG | prefix | letters | Ajingi | Kano | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| ABS | prefix | letters | Albasu | Kano | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BGW | prefix | letters | Bagwai | Kano | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BBJ | prefix | letters | Bebeji | Kano | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BCH | prefix | letters | Bichi | Kano | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BNK | prefix | letters | Bunkure | Kano | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| DAL | prefix | letters | Dala | Kano | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| DBT | prefix | letters | Dambatta | Kano | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| DKD | prefix | letters | Dawakin Kudu | Kano | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| DTF | prefix | letters | Dawakin Tofa | Kano | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| DGW | prefix | letters | Doguwa | Kano | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| FGE | prefix | letters | Fagge | Kano | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GSW | prefix | letters | Gabasawa | Kano | oui | Depuis 2011,hoetre préfixe; de 1992 à 2011 le même code LGA était à la fin. Différentes listes de collecte donnent le code DSW pour Gabasawa. |
| GAK | prefix | letters | Garko | Kano | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GNM | prefix | letters | Garun Mallam | Kano | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GYA | prefix | letters | Gaya | Kano | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GZW | prefix | letters | Gezawa | Kano | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GWL | prefix | letters | Gwale | Kano | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GRZ | prefix | letters | Gwarzo | Kano | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KBK | prefix | letters | Kabo | Kano | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KMC | prefix | letters | Kano Municipal | Kano | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KRY | prefix | letters | Karaye | Kano | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KBY | prefix | letters | Kibiya | Kano | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KKU | prefix | letters | Kiru | Kano | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KBT | prefix | letters | Kumbotso | Kano | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KNC | prefix | letters | Kunchi | Kano | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KUR | prefix | letters | Kura | Kano | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| MDB | prefix | letters | Madobi | Kano | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| MKK | prefix | letters | Makoda | Kano | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| MJB | prefix | letters | Minjibir | Kano | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| NSR | prefix | letters | Nasarawa | Kano | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| RAN | prefix | letters | Rano | Kano | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| RMG | prefix | letters | Rimin Gado | Kano | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| RGG | prefix | letters | Rogo | Kano | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| SNN | prefix | letters | Shanono | Kano | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| SML | prefix | letters | Sumaila | Kano | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| TAK | prefix | letters | Takai | Kano | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| TRN | prefix | letters | Tarauni | Kano | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| TFA | prefix | letters | Tofa | Kano | oui | Depuis 2011 préfixe; de 1992 à 2011 le même code LGA était à la fin. Différentes listes de collecte donnent le code TEA pour Tofa. |
| TYW | prefix | letters | Tsanyawa | Kano | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| TWD | prefix | letters | Tudun Wada | Kano | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| UGG | prefix | letters | Ungogo | Kano | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| WRA | prefix | letters | Warawa | Kano | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| WDL | prefix | letters | Wudil | Kano | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| DTA | suffix | letters | Dambatta | Kano | non | Historique. 2010 documenté pour Dambatta. Les listes actuelles mentionnent DBT. |
| KYR | suffix | letters | Karaye | Kano | non | Historique. 2010 documenté pour Karaye. Les listes actuelles appellent KRY. |
| BKR | prefix | letters | Bakori | Katsina | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BAT | prefix | letters | Batagarawa | Katsina | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BTR | prefix | letters | Batsari | Katsina | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BRE | prefix | letters | Baure | Katsina | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BDW | prefix | letters | Bindawa | Katsina | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| CRC | prefix | letters | Charanchi | Katsina | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| DMS | prefix | letters | Dan Musa | Katsina | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| DDM | prefix | letters | Dandume | Katsina | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| DJA | prefix | letters | Danja | Katsina | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| DRA | prefix | letters | Daura | Katsina | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| DTS | prefix | letters | Dutsi | Katsina | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| DTM | prefix | letters | Dutsin-Ma | Katsina | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| FSK | prefix | letters | Faskari | Katsina | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| FTA | prefix | letters | Funtua | Katsina | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| NGW | prefix | letters | Ingawa | Katsina | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| JBY | prefix | letters | Jibia | Katsina | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KFR | prefix | letters | Kafur | Katsina | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KAT | prefix | letters | Kaita | Katsina | oui | Depuis 2011hoe; de 1992 à 2011 le même code LGA était à la fin. Kaita aujourd'hui. Une liste de 2010 assigne toujours KAT à Katsina; Katsina porte KTN aujourd'hui. |
| KKR | prefix | letters | Kankara | Katsina | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KNK | prefix | letters | Kankia | Katsina | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KTN | prefix | letters | Katsina | Katsina | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KUF | prefix | letters | Kurfi | Katsina | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KSD | prefix | letters | Kusada | Katsina | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| MDW | prefix | letters | Mai'Adua | Katsina | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| MLF | prefix | letters | Malumfashi | Katsina | oui | Depuis 2011,hoetrefix; de 1992 à 2011 le même code LGA était à la fin. Différentes listes de collecte donnent le code MNF pour Malumfashi. |
| MAN | prefix | letters | Mani | Katsina | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| MSH | prefix | letters | Mashi | Katsina | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| MTZ | prefix | letters | Matazu | Katsina | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| MSW | prefix | letters | Musawa | Katsina | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| RMY | prefix | letters | Rimi | Katsina | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| SBA | prefix | letters | Sabuwa | Katsina | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| SFN | prefix | letters | Safana | Katsina | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| SDM | prefix | letters | Sandamu | Katsina | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| ZNG | prefix | letters | Zango | Katsina | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BSR | suffix | letters | Batsari | Katsina | non | Historique. Enregistré pour Batsari en 2010. Les listes actuelles appellent BTR. |
| DNJ | suffix | letters | Danja | Katsina | non | 2010 documenté pour Danja. Les listes actuelles mentionnent DJA. |
| DSM | suffix | letters | Dutsin-Ma | Katsina | non | 2010 pour Dutsin Ma. Les listes actuelles mentionnent DTM. |
| KTB | suffix | letters | Kaita | Katsina | non | Historique. 2010 documenté pour Kaita. Les listes actuelles mentionnent KAT; KAT toujours appelé Katsina en 2010. |
| KAT | suffix | letters | Katsina | Katsina | non | 2010 documenté pour Katsina. Aujourd'hui KAT se réfère à Kaita; Katsina porte KTN. |
| KRF | suffix | letters | Kurfi | Katsina | non | Historique.hoe Documenté en 2010 pour Kurfi (Kufi). Aujourd'hui, KRF se réfère à Kirfi à Bauchi; Kurfi porte KUF. |
| MAZ | suffix | letters | Matazu | Katsina | non | Historique. Enregistré pour Matazu en 2010. Les listes actuelles appellent MTZ. |
| RRM | suffix | letters | Rimi | Katsina | non | Historique. Enregistré pour Rimi en 2010. Les listes actuelles disent RRY. |
| ZAN | suffix | letters | Zango | Katsina | non | Documenté pour Zango en 2010. Les listes actuelles mentionnent ZNG. |
| ALR | prefix | letters | Aleiro | Kebbi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KGW | prefix | letters | Arewa-Dandi | Kebbi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| ARG | prefix | letters | Argungu | Kebbi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| AUG | prefix | letters | Augie | Kebbi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BGD | prefix | letters | Bagudo | Kebbi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BRK | prefix | letters | Birnin Kebbi | Kebbi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BNZ | prefix | letters | Bunza | Kebbi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KMB | prefix | letters | Dandi | Kebbi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| MHT | prefix | letters | Fakai | Kebbi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GWN | prefix | letters | Gwandu | Kebbi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| JEG | prefix | letters | Jega | Kebbi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KLG | prefix | letters | Kalgo | Kebbi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BES | prefix | letters | Koko/Besse | Kebbi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| MYM | prefix | letters | Maiyama | Kebbi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| WRR | prefix | letters | Ngaski | Kebbi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| DRD | prefix | letters | Sakaba | Kebbi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| SNA | prefix | letters | Shanga | Kebbi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| DKG | prefix | letters | Suru | Kebbi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| RBH | prefix | letters | Wasagu/Danko | Kebbi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| YLW | prefix | letters | Yauri | Kebbi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| ZUR | prefix | letters | Zuru | Kebbi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| SKB | suffix | letters | Sakaba | Kebbi | non | Historique. Documenté pour Sakaba en 2010. Les listes actuelles mentionnent DRD. |
| DAV | prefix | letters | Adavi | Kogi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| AJA | prefix | letters | Ajaokuta | Kogi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KPA | prefix | letters | Ankpa | Kogi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BAS | prefix | letters | Bassa | Kogi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KNA | prefix | letters | Dekina | Kogi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| NDG | prefix | letters | Ibaji | Kogi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| DAH | prefix | letters | Idah | Kogi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| AJK | prefix | letters | Igalamela-Odolu | Kogi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| JMU | prefix | letters | Ijumu | Kogi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KAB | prefix | letters | Kabba/Bunu | Kogi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KKF | prefix | letters | Kogi | Kogi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| LKJ | prefix | letters | Lokoja | Kogi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| MPA | prefix | letters | Mopa-Muro | Kogi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KFU | prefix | letters | Ofu | Kogi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KPF | prefix | letters | Ogori/Magongo | Kogi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KKH | prefix | letters | Okehi | Kogi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KNE | prefix | letters | Okene | Kogi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| LAM | prefix | letters | Olamaboro | Kogi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BJK | prefix | letters | Omala | Kogi | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| SAN | prefix | letters | Yagba East | Kogi | oui | Depuis 2011hoe; de 1992 à 2011 le même code LGA était à la fin. La ville principale Isanlu appartient à Yagba East. Plusieurs listes échangent les deux Yagba LGA. |
| ERE | prefix | letters | Yagba West | Kogi | oui | Depuis 2011hoe; de 1992 à 2011 le même code LGA était à la fin. La ville principale Odo Ere appartient à Yagba Ouest. Plusieurs listes échangent Yagba Ouest et Yagba Est. |
| GMN | suffix | letters | Adavi | Kogi | non | Historique. Enregistré en 2010 pour Adavi (Ogaminana). Les listes actuelles mentionnent DAV. |
| DKN | suffix | letters | Dekina | Kogi | non | Historique. 2010 documenté pour Dekina. Les listes actuelles appellent KNA. |
| YAR | suffix | letters | Ijumu | Kogi | non | Historique. Enregistré en 2010 pour Ijumu (Iyara). Les listes actuelles mentionnent JMU. |
| KHK | suffix | letters | Okehi | Kogi | non | Historique. Occupé pour Okehi (Obangede) en 2010. Les listes actuelles appellent KKH. |
| AFN | prefix | letters | Asa | Kwara | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KSB | prefix | letters | Baruten | Kwara | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| LAF | prefix | letters | Edu | Kwara | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| ARP | prefix | letters | Ekiti | Kwara | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| SHA | prefix | letters | Ifelodun | Kwara | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KEY | prefix | letters | Ilorin East | Kwara | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| FUF | prefix | letters | Ilorin South | Kwara | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| LRN | prefix | letters | Ilorin West | Kwara | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| MUN | prefix | letters | Irepodun | Kwara | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| WSN | prefix | letters | Isin | Kwara | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KMA | prefix | letters | Kaiama | Kwara | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BDU | prefix | letters | Moro | Kwara | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| FFA | prefix | letters | Offa | Kwara | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| LFF | prefix | letters | Oke Ero | Kwara | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| LEM | prefix | letters | Oyun | Kwara | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| PTG | prefix | letters | Pategi | Kwara | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GGE | prefix | letters | Agege | Lagos | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| AGL | prefix | letters | Ajeromi-Ifelodun | Lagos | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KTU | prefix | letters | Alimosho | Lagos | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| FST | prefix | letters | Amuwo-Odofin | Lagos | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| APP | prefix | letters | Apapa | Lagos | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BDG | prefix | letters | Badagry | Lagos | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| EPE | prefix | letters | Epe | Lagos | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| EKY | prefix | letters | Eti-Osa | Lagos | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| AKD | prefix | letters | Ibeju-Lekki | Lagos | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| FKJ | prefix | letters | Ifako-Ijaiye | Lagos | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KJA | prefix | letters | Ikeja | Lagos | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KRD | prefix | letters | Ikorodu | Lagos | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KSF | prefix | letters | Kosofe | Lagos | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| AAA | prefix | letters | Lagos Island | Lagos | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| LND | prefix | letters | Lagos Mainland | Lagos | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| MUS | prefix | letters | Mushin | Lagos | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| JJJ | prefix | letters | Ojo | Lagos | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| LSD | prefix | letters | Oshodi-Isolo | Lagos | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| SMK | prefix | letters | Shomolu | Lagos | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| LSR | prefix | letters | Surulere | Lagos | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| D | suffix | letters | Ikorodu | Lagos | non | Historique. Code de localisation d'Ikorodu dans le système d'avant 1992, exemple LA 1570 D. |
| LGS | suffix | letters | Lagos Island | Lagos | non | Historique. Enregistré pour l'île Lagos en 2010. Plus tard et les listes actuelles nom AAA. |
| LBA | suffix | letters | Ojo | Lagos | non | Historique. Enregistré pour Ojo en 2010. Plus tard et les listes actuelles disent YJJ. |
| SHM | suffix | letters | Shomolu | Lagos | non | 2010 documenté pour Somolu ou Shomolu. Aujourd'hui SHM se réfère à Shongom à Gombe; Shomolu porte SMK. |
| AKW | prefix | letters | Akwanga | Nasarawa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| AWE | prefix | letters | Awe | Nasarawa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| DMA | prefix | letters | Doma | Nasarawa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KRV | prefix | letters | Karu | Nasarawa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KEN | prefix | letters | Keana | Nasarawa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KEF | prefix | letters | Keffi | Nasarawa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GRU | prefix | letters | Kokona | Nasarawa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| LFA | prefix | letters | Lafia | Nasarawa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| NSW | prefix | letters | Nasarawa | Nasarawa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| NEG | prefix | letters | Nasarawa Eggon | Nasarawa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| NBB | prefix | letters | Obi | Nasarawa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| NTT | prefix | letters | Toto | Nasarawa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| WAM | prefix | letters | Wamba | Nasarawa | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| PBB | suffix | letters | Obi | Nasarawa | non | 2010 conduit sous Plateau pour Obi; Obi est maintenant à Nasarawa. Les listes actuelles mentionnent NBB. |
| PTT | suffix | letters | Toto | Nasarawa | non | Historique. 2010 sous le plateau de Toto; Toto est maintenant à Nasarawa. Les listes actuelles appellent NTT. |
| AGA | prefix | letters | Agaie | Niger | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| AGR | prefix | letters | Agwara | Niger | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BDA | prefix | letters | Bida | Niger | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| NBS | prefix | letters | Borgu | Niger | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| MAK | prefix | letters | Bosso | Niger | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| MNA | prefix | letters | Chanchaga | Niger | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| ENG | prefix | letters | Edati | Niger | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| LMU | prefix | letters | Gbako | Niger | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GWU | prefix | letters | Gurara | Niger | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KHA | prefix | letters | Katcha | Niger | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KNT | prefix | letters | Kontagora | Niger | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| LAP | prefix | letters | Lapai | Niger | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KUG | prefix | letters | Lavun | Niger | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| NAS | prefix | letters | Magama | Niger | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BMG | prefix | letters | Mariga | Niger | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| MSG | prefix | letters | Mashegu | Niger | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| MKW | prefix | letters | Mokwa | Niger | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| SRP | prefix | letters | Munya | Niger | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| PAK | prefix | letters | Paikoro | Niger | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KAG | prefix | letters | Rafi | Niger | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| RJA | prefix | letters | Rijau | Niger | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KUT | prefix | letters | Shiroro | Niger | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| SUL | prefix | letters | Suleja | Niger | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| WSE | prefix | letters | Tafa | Niger | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| WSH | prefix | letters | Wushishi | Niger | oui | Depuis le préfixe de 2011 ; de 1992 à 2011 le même code LGA était à la fin. Différentes listes de collecte donnent le code WSU pour Wushishi. |
| BKY | suffix | letters | Bosso | Niger | non | Historique. Enregistré en 2010 pour Bosso (Maikunkele). Les listes actuelles mentionnent MAK. |
| LGM | suffix | letters | Gbako | Niger | non | Historique. 2010 pour Gbako (Lemu). Les listes actuelles mentionnent LMU. |
| BD | prefix | letters | Bendel | Nigeria | non | Historique. Code d'État de l'ancien Bendel, exemple BD 6662 BB. |
| BYA | prefix | letters | Jos | Nigeria | non | Historique. Attesté en tant que code de la ville de Jos au début des années 1960. |
| LA | prefix | letters | Lagos | Nigeria | non | Historique. Enregistrement Lagos dans les années 1950; plus tard code d'état Lagos, environ LA 1570 D. |
| ON | prefix | letters | Onitsha | Nigeria | non | Historique. Enregistré comme l'enregistrement d'Onitsha dans les années 1940. |
| AKM | prefix | letters | Abeokuta North | Ogun | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| AAB | prefix | letters | Abeokuta South | Ogun | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| TTD | prefix | letters | Ado-Odo/Ota | Ogun | oui | Depuis le préfixe de 2011 ; de 1992 à 2011, le même code LGA était à la fin. Différentes listes de collecte appellent le code OTA pour Ado-Odo/Ota. |
| TRE | prefix | letters | Ewekoro | Ogun | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| FFF | prefix | letters | Ifo | Ogun | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GBE | prefix | letters | Ijebu East | Ogun | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| JGB | prefix | letters | Ijebu North | Ogun | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| TTN | prefix | letters | Ijebu North East | Ogun | oui | Depuis 2011 préfixe; de 1992 à 2011 le même code LGA était à la fin. Différentes listes de collecte donnent le code JNE pour Ijebu Nord-Est. |
| JBD | prefix | letters | Ijebu Ode | Ogun | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KNN | prefix | letters | Ikenne | Ogun | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| MEK | prefix | letters | Imeko Afon | Ogun | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| PKA | prefix | letters | Ipokia | Ogun | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| WDE | prefix | letters | Obafemi Owode | Ogun | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| DED | prefix | letters | Odeda | Ogun | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| DGB | prefix | letters | Odogbolu | Ogun | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| ABG | prefix | letters | Ogun Waterside | Ogun | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| SRA | prefix | letters | Remo North | Ogun | oui | Depuis 2011 préfixe; de 1992 à 2011 le même code LGA était à la fin. Différentes listes de collecte donnent le code JRM pour Remo North. |
| SGM | prefix | letters | Shagamu | Ogun | oui | Depuis 2011 préfixe; de 1992 à 2011 le même code LGA était à la fin. Différentes listes de collecte donnent le code SMG pour Shagamu. |
| AYE | prefix | letters | Yewa North | Ogun | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| LAR | prefix | letters | Yewa South | Ogun | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KAA | prefix | letters | Akoko North-East | Ondo | oui | Depuis 2011 préfixe; de 1992 à 2011 le même code LGA était à la fin. Les listes Ondo actuelles et la ville principale d'Ikare: Akoko Nord-Est. Une liste 2010 attribue KAA à Akoko Sud et Oka respectivement. |
| ANG | prefix | letters | Akoko North-West | Ondo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| SUA | prefix | letters | Akoko South-East | Ondo | oui | Depuis 2011 préfixe; de 1992 à 2011 le même code LGA était à la fin. La ville principale Isua appartient à Akoko Sud-Est. D'autres listes mentionnent SUA pour Akoko Sud ou Akoko Sud-Ouest. |
| KAK | prefix | letters | Akoko South-West | Ondo | oui | Depuis 2011 préfixe; de 1992 à 2011 le même code LGA était à la fin. La ville principale Oka Akoko appartient à Akoko Sud-Ouest. D'autres listes mentionnent KAK pour Akoko Nord-Est ou Akoko Nord. |
| JTA | prefix | letters | Akure North | Ondo | oui | Depuis 2011 préfixe; de 1992 à 2011 le même code LGA était à la fin. La ville principale Ita Ogbolu appartient à Akure North. Plusieurs listes échangent les deux LGA Akure. |
| AKR | prefix | letters | Akure South | Ondo | oui | Depuis 2011 préfixe; de 1992 à 2011 le même code LGA était à la fin. Le capital, Akure, appartient à Akure South. Plusieurs listes échangent Akure South et Akure North. |
| GKB | prefix | letters | Ese Odo | Ondo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| WEN | prefix | letters | Idanre | Ondo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| FGB | prefix | letters | Ifedore | Ondo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GBA | prefix | letters | Ilaje | Ondo | oui | Depuis 2011 préfixe; de 1992 à 2011 le même code LGA était à la fin. Ilaje, également appelé Igbokoda ou incorrectement Ijaye dans une liste. Une liste de 2026 de collection omet Ilaje. |
| LEL | prefix | letters | Ile-Oluji/Okeigbo | Ondo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| REL | prefix | letters | Irele | Ondo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| REE | prefix | letters | Odigbo | Ondo | oui | Depuis le préfixe de 2011 ; de 1992 à 2011 le même code LGA était à la fin. Différentes listes de collecte donnent le code REF pour Odigbo. |
| KTP | prefix | letters | Okitipupa | Ondo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BDR | prefix | letters | Ondo East | Ondo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| NND | prefix | letters | Ondo West | Ondo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| FFN | prefix | letters | Ose | Ondo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| WWW | prefix | letters | Owo | Ondo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GBN | prefix | letters | Aiyedaade | Osun | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| LGB | prefix | letters | Aiyedire | Osun | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| PRN | prefix | letters | Atakunmosa East | Osun | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| SSU | prefix | letters | Atakunmosa West | Osun | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| TAN | prefix | letters | Boluwaduro | Osun | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| RGB | prefix | letters | Boripe | Osun | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| EDT | prefix | letters | Ede North | Osun | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| EDE | prefix | letters | Ede South | Osun | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| AAW | prefix | letters | Egbedore | Osun | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| EJG | prefix | letters | Ejigbo | Osun | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| FFE | prefix | letters | Ife Central | Osun | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| FEE | prefix | letters | Ife East | Osun | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| PMD | prefix | letters | Ife North | Osun | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| FTD | prefix | letters | Ife South | Osun | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| FDY | prefix | letters | Ifedayo | Osun | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KNR | prefix | letters | Ifelodun | Osun | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| LRG | prefix | letters | Ila | Osun | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| LES | prefix | letters | Ilesa East | Osun | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| LEW | prefix | letters | Ilesa West | Osun | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| RLG | prefix | letters | Irepodun | Osun | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KRE | prefix | letters | Irewole | Osun | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| APM | prefix | letters | Isokan | Osun | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| WWD | prefix | letters | Iwo | Osun | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BKN | prefix | letters | Obokun | Osun | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| DTN | prefix | letters | Odo-Otin | Osun | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BDS | prefix | letters | Ola-Oluwa | Osun | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GNN | prefix | letters | Olorunda | Osun | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| JJS | prefix | letters | Oriade | Osun | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| FNN | prefix | letters | Orolu | Osun | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| SGB | prefix | letters | Osogbo | Osun | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| LEF | suffix | letters | Ife Central | Osun | non | Historique. 2010 pour Ife Central (Ile-Ife). Les listes actuelles appellent FFE. |
| JBL | prefix | letters | Afijio | Oyo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| MNY | prefix | letters | Akinyele | Oyo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| FMT | prefix | letters | Atiba | Oyo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| TDE | prefix | letters | Atisbo | Oyo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| EGB | prefix | letters | Egbeda | Oyo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BDJ | prefix | letters | Ibadan North | Oyo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| AGG | prefix | letters | Ibadan North-East | Oyo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| NRK | prefix | letters | Ibadan North-West | Oyo | oui | Depuis 2011 préfixe; de 1992 à 2011 le même code LGA était à la fin. Différentes listes de collecte donnent le code MRK pour Ibadan Nord-Ouest. |
| MAP | prefix | letters | Ibadan South-East | Oyo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| LUY | prefix | letters | Ibadan South-West | Oyo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| IRP | prefix | letters | Ibarapa Central | Oyo | oui | Depuis 2011 préfixe; de 1992 à 2011 le même code LGA était à la fin. La capitale Igbo-Ora appartient à Ibarapa Central. Plusieurs listes déplacent les trois codes Ibarapa. |
| RUW | prefix | letters | Ibarapa East | Oyo | oui | Depuis 2011 préfixe; de 1992 à 2011 le même code LGA était à la fin. Eruwa ville principale appartient à Ibarapa Est. Plusieurs listes déplacent les trois codes Ibarapa. |
| AYT | prefix | letters | Ibarapa North | Oyo | oui | Depuis 2011 préfixe; de 1992 à 2011 le même code LGA était à la fin. La ville principale d'Ayete appartient à Ibarapa Nord. Plusieurs listes déplacent les trois codes Ibarapa. |
| DDA | prefix | letters | Ido | Oyo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KSH | prefix | letters | Irepo | Oyo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| SEY | prefix | letters | Iseyin | Oyo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| TUT | prefix | letters | Itesiwaju | Oyo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| WEL | prefix | letters | Iwajowa | Oyo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KEH | prefix | letters | Kajola | Oyo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| YNF | prefix | letters | Lagelu | Oyo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KNH | prefix | letters | Ogbomosho North | Oyo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| AME | prefix | letters | Ogbomosho South | Oyo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| AJW | prefix | letters | Ogo Oluwa | Oyo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GBY | prefix | letters | Olorunsogo | Oyo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| YRE | prefix | letters | Oluyole | Oyo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| AKN | prefix | letters | Ona Ara | Oyo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GBH | prefix | letters | Orelope | Oyo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KKY | prefix | letters | Orire | Oyo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| YYY | prefix | letters | Oyo East | Oyo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| JND | prefix | letters | Oyo West | Oyo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GMD | prefix | letters | Saki East | Oyo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| SHK | prefix | letters | Saki West | Oyo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| RSD | prefix | letters | Surulere | Oyo | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GBR | prefix | letters | Ifeloju | Oyo | non | Historique. documenté comme Ipeloju (Igbo-Ora) en 2010; 2019 et 2020 toujours Igbo-Ora. Ibarapa North a été créé en 1996 à partir de l'ancien Ipeloju. Les répertoires actuels ont le code IRP pour Igbo-Ora ou Ibarapa Central. |
| SAB | suffix | letters | Ogbomosho North | Oyo | non | Historique. 2010 pour Ogbomoso Nord (Sabo). Les listes actuelles mentionnent KNH. |
| OY | prefix | letters | Oyo | Oyo | non | Historique. Code d'État d'Oyo dans le système d'avant 1992, exemple OY 7744 YY. |
| YY | suffix | letters | Oyo | Oyo | non | Historique. Code de ville de Oyo dans le système d'avant 1992, exemple OY 7744 YY. |
| BLD | prefix | letters | Barkin Ladi | Plateau | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BSA | prefix | letters | Bassa | Plateau | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BKK | prefix | letters | Bokkos | Plateau | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| ANW | prefix | letters | Jos East | Plateau | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| JJN | prefix | letters | Jos North | Plateau | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BUU | prefix | letters | Jos South | Plateau | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| DNG | prefix | letters | Kanam | Plateau | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KWK | prefix | letters | Kanke | Plateau | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| LGT | prefix | letters | Langtang North | Plateau | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| MBD | prefix | letters | Langtang South | Plateau | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| MGU | prefix | letters | Mangu | Plateau | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| TNK | prefix | letters | Mikang | Plateau | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| PKN | prefix | letters | Pankshin | Plateau | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| QAP | prefix | letters | Qua'an-Pan | Plateau | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| RYM | prefix | letters | Riyom | Plateau | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| SHD | prefix | letters | Shendam | Plateau | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| WAS | prefix | letters | Wase | Plateau | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| ABU | prefix | letters | Abua-Odual | Rivers | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| AHD | prefix | letters | Ahoada East | Rivers | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KNM | prefix | letters | Ahoada West | Rivers | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| ABM | prefix | letters | Akuku Toru | Rivers | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| NDN | prefix | letters | Andoni | Rivers | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BGM | prefix | letters | Asari Toru | Rivers | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BNY | prefix | letters | Bonny | Rivers | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| DEG | prefix | letters | Degema | Rivers | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| NCH | prefix | letters | Eleme | Rivers | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| MHA | prefix | letters | Emohua | Rivers | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KHE | prefix | letters | Etche | Rivers | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KPR | prefix | letters | Gokana | Rivers | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| SKP | prefix | letters | Ikwerre | Rivers | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BRR | prefix | letters | Khana | Rivers | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| RUM | prefix | letters | Obio-Akpor | Rivers | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| RGM | prefix | letters | Ogba-Egbema-Ndoni | Rivers | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GGU | prefix | letters | Ogu-Bolo | Rivers | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KRK | prefix | letters | Okrika | Rivers | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BER | prefix | letters | Omuma | Rivers | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| PBT | prefix | letters | Opobo-Nkoro | Rivers | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| AFM | prefix | letters | Oyigbo | Rivers | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| PHC | prefix | letters | Port Harcourt | Rivers | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| SKN | prefix | letters | Tai | Rivers | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| DBU | suffix | letters | Diobu | Rivers | non | Historique. Classé en 2010 comme district d'approbation de Diobu dans Rivers. Diobu est un district de Port Harcourt, pas un LGA séparé. |
| BNJ | prefix | letters | Binji | Sokoto | oui | Depuis 2011 préfixe; de 1992 à 2011 le même code LGA était à la fin. Différentes listes de collecte donnent le code BJN pour Binji. |
| BDN | prefix | letters | Bodinga | Sokoto | oui | Depuis 2011 préfixe; de 1992 à 2011 le même code LGA était à la fin. Différentes listes de collecte donnent le code DBN pour Bodinga. |
| DGS | prefix | letters | Dange Shuni | Sokoto | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GAD | prefix | letters | Gada | Sokoto | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GRY | prefix | letters | Goronyo | Sokoto | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BLE | prefix | letters | Gudu | Sokoto | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GWD | prefix | letters | Gwadabawa | Sokoto | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| LLA | prefix | letters | Illela | Sokoto | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| SAA | prefix | letters | Isa | Sokoto | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KBE | prefix | letters | Kebbe | Sokoto | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KWR | prefix | letters | Kware | Sokoto | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| RBA | prefix | letters | Rabah | Sokoto | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| SBN | prefix | letters | Sabon Birni | Sokoto | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| SGR | prefix | letters | Shagari | Sokoto | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| SLM | prefix | letters | Silame | Sokoto | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| SKK | prefix | letters | Sokoto North | Sokoto | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| SRZ | prefix | letters | Sokoto South | Sokoto | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| TBW | prefix | letters | Tambuwal | Sokoto | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| TGZ | prefix | letters | Tangaza | Sokoto | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| TRT | prefix | letters | Tureta | Sokoto | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| WMK | prefix | letters | Wamakko | Sokoto | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| WRN | prefix | letters | Wurno | Sokoto | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| YYB | prefix | letters | Yabo | Sokoto | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| TSW | suffix | letters | Tambuwal | Sokoto | non | Historique. Documenté pour Tambuwal en 2010. Les listes actuelles disent TBW. |
| ARD | prefix | letters | Ardo Kola | Taraba | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BAL | prefix | letters | Bali | Taraba | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| DGA | prefix | letters | Donga | Taraba | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GKA | prefix | letters | Gashaka | Taraba | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GAS | prefix | letters | Gassol | Taraba | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BBB | prefix | letters | Ibi | Taraba | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| JAL | prefix | letters | Jalingo | Taraba | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KLD | prefix | letters | Karim Lamido | Taraba | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KRM | prefix | letters | Kurmi | Taraba | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| LAU | prefix | letters | Lau | Taraba | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| SDA | prefix | letters | Sardauna | Taraba | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| TTM | prefix | letters | Takum | Taraba | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| USS | prefix | letters | Ussa | Taraba | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| WKR | prefix | letters | Wukari | Taraba | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| YRR | prefix | letters | Yorro | Taraba | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| TZG | prefix | letters | Zing | Taraba | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GBU | suffix | letters | Sardauna | Taraba | non | Historique. Documenté pour Sardauna (Gembu) en 2010. Les listes actuelles appellent SDA. |
| WD | prefix | letters | Ondo | Western Region | non | Historique. Documenté pour les véhicules d'Ondo dans l'ancienne région de l'Ouest, par exemple WD 124. |
| GSH | prefix | letters | Bade | Yobe | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| DPH | prefix | letters | Bursari | Yobe | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| DTR | prefix | letters | Damaturu | Yobe | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| FKA | prefix | letters | Fika | Yobe | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| FUN | prefix | letters | Fune | Yobe | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GDM | prefix | letters | Geidam | Yobe | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GJB | prefix | letters | Gujba | Yobe | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GLN | prefix | letters | Gulani | Yobe | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| JAK | prefix | letters | Jakusko | Yobe | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KRS | prefix | letters | Karasuwa | Yobe | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| MCN | prefix | letters | Machina | Yobe | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| NNR | prefix | letters | Nangere | Yobe | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| NGU | prefix | letters | Nguru | Yobe | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| PKM | prefix | letters | Potiskum | Yobe | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| TMW | prefix | letters | Tarmuwa | Yobe | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| YUN | prefix | letters | Yunusari | Yobe | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| YSF | prefix | letters | Yusufari | Yobe | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| ANK | prefix | letters | Anka | Zamfara | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BKA | prefix | letters | Bakura | Zamfara | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BMJ | prefix | letters | Birnin Magaji/Kiyawa | Zamfara | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BKM | prefix | letters | Bukkuyum | Zamfara | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| BUG | prefix | letters | Bungudu | Zamfara | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GMM | prefix | letters | Gummi | Zamfara | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| GUS | prefix | letters | Gusau | Zamfara | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| KRN | prefix | letters | Kaura-Namoda | Zamfara | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| MRD | prefix | letters | Maradun | Zamfara | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| MRR | prefix | letters | Maru | Zamfara | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| SKF | prefix | letters | Shinkafi | Zamfara | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| TMA | prefix | letters | Talata-Mafara | Zamfara | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| TSF | prefix | letters | Tsafe | Zamfara | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| ZRM | prefix | letters | Zurmi | Zamfara | oui | Depuis 2011 amendment; de 1992 à 2011 le même codeAUT était à la fin. |
| STS | suffix | letters | Tsafe | Zamfara | non | Historique. Dirigé sous Sokoto pour Tsafe en 2010; Tsafe est maintenant à Zamfara. Les listes actuelles appellent TSF. Croatian |
