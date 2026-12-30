# Inde (IN)

## Système actuel
Depuis le 1er juillet 1989 : deux lettres pour l'État ou le territoire de l'Union, puis le numéro du Regional Transport Office, des lettres de série et un nombre à quatre chiffres. Exemple sur la plaque : `MH 12 AB 1234`. Delhi écrit le numéro de bureau sans zéro initial (`DL 1`). L'Andhra Pradesh attribue `AP 39` dans tout l'État depuis 2019 et, en plus, `AP 40` depuis 2023.

`code` est la chaîne de caractères figurant sur la plaque, avec une espace entre les lettres et le numéro de bureau. Pour les codes d'État, `parent_region` vaut « Inde » ; pour les codes de bureau, c'est l'État ou le territoire de l'Union.

## Jeu de données
- Codes à deux lettres actuels et anciens des États et des territoires de l'Union.
- Codes RTO tirés de la liste de Wikipédia en anglais, recoupés avec trafficchallan et vehiclesdb.
- Codes retirés, entre autres : codes de district de l'Andhra Pradesh jusqu'en 2019, bureaux `TS` jusqu'en mars 2024, bureaux `OR` jusqu'en 2012, bureaux `UA` jusqu'en 2007, `DN 09`, `JK 07` et `JK 10`, `GA 01`/`GA 02`, `TN 27`, séries abandonnées du Bengale-Occidental, `UP 01` à `UP 10`.
- Codes historiques à deux lettres antérieurs à 1989. Codes historiques à trois lettres uniquement pour le Rajasthan et le Kerala, dans la mesure où Wikipédia les énumère intégralement.

## Non enregistré
Série Bharat (`BH`), série Vintage (`VA`), armée, diplomates, police, gouverneur et séries réservées exclusivement au gouvernement ou aux transports de l'État (`CG 01`–`CG 03`, `MP 01`–`MP 03`, `ML 01`/`ML 02`, `AS 20`/`AS 30`, `KL 15`/`KL 90`/`KL 99`, `NL 09`/`NL 10`, `AP 18`). Également omis : `HR 70` (numéros VIP et spéciaux), `HR 99` (numéros provisoires), `PB 01` (voitures de location et taxis), `KA 09` (véhicules utilitaires uniquement), `GJ 28`/`GJ 29` non attribués, `TG 14` réservé.

## Lacunes
- La liste des districts RTO de Wikipédia en anglais ne comprend pas Andaman et Nicobar. `AN 01` et `AN 02` proviennent respectivement de Wikipédia en hindi et de répertoires.
- `DL 14`, `AS 28` et `ML 11` manquent dans la liste de Wikipédia en anglais et ont été inclus sur la base de sources secondaires.
- Présents uniquement sur vehiclesdb avec la mention « status not known », non repris : entre autres `AR 18`, `AR 21`, `AR 23`–`AR 26`, `AS 35`–`AS 37`, `ML 03` et d'autres codes du Manipur.
- Madhya Pradesh : Wikipédia ne répertorie ni `MP 23`–`MP 27` ni `MP 29` ni `MP 55`–`MP 59`.
- Les sous-codes de l'Himachal de la forme `HP 08AA` sont inclus, car Wikipédia les répertorie comme des codes de bureau distincts.
- Les codes de district complets à trois lettres antérieurs à 1989 manquent, sauf pour le Rajasthan et le Kerala.
- Lors du passage de `OR` à `OD` le 1er septembre 2012, l'Odisha comptait 31 régions RTO. Les bureaux portant les numéros 32 à 35 n'ont été créés que plus tard ; les codes `OR 32` à `OR 35` ne figurent que dans des listes non officielles et n'ont jamais été attribués ; ils ne sont donc pas enregistrés.
- Le Jammu-et-Cachemire, le Ladakh et l'Arunachal Pradesh sont contestés ; la remarque figure dans `notes`.
