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
- Plaques gouvernementales, militaires, de police, diplomatiques, consulaires et de garage (concessionnaire).
- Plaques personnalisées.
- Les mentions BA et LA figurant dans un tableau de Wikipédia n'ont pas été retenues comme codes civils distincts ; dans le format actuel, l'État figure sur la plaque par son nom.

## Lacunes
- Il n'existe pas de liste complète des codes pour la période antérieure à 1992. Non retenus : OO, dont l'attribution à Abuja n'est que supposée ; Z, uniquement parce qu'un véhicule a été photographié à Zaria ; WAC, décrit comme une plaque d'Oyo mais non identifié comme code de localité ; OG…E pour Ake Abeokuta, car la lettre de région et la lettre de localité ne sont attestées qu'ensemble ; LAB, non identifié.
- Codes de la liste de 2010 non retenus, car l'indication du lieu est ambiguë : AED Ekpe-Atai, APB Adoni/Opobo, AUQ Uquo-Ibeno.
- La liste de 2010 attribue KAA à Oka ou Akoko South et KAK à Ikare ou Akoko North East. Des listes plus récentes d'Ondo attribuent KAA à Ikare et KAK à Oka. C'est l'attribution la plus récente qui a été retenue comme actuelle ; un éventuel changement de signification antérieur n'est pas répertorié séparément comme entrée historique.
- Pour savoir si EKD et DWN ont encore été attribués après 2011, on ne dispose que d'attestations dans des listes de 2020, et non d'une liste officielle des remplacements. Ils sont répertoriés comme historiques, car les répertoires de 2025 et de 2026 indiquent AKA et SGD.
- Aucune liste officielle complète des codes LGA établie par le FRSC n'a pu être consultée.
