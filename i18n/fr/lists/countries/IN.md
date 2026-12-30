# Inde (IN)

- Continent : Asie
- Entrées : 1 789 (1 349 actives, 440 inactives)
- Données : [`IN.json`](../../data/countries/IN.json)
- Notes : [`IN.md`](../../notes/IN.md)
- Sources : [`IN.md`](../../sources/IN.md)

## Informations complémentaires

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

## Sources

# Sources IN

- https://en.wikipedia.org/wiki/Vehicle_registration_plates_of_India
- https://en.wikipedia.org/wiki/List_of_Regional_Transport_Office_districts_in_India
- https://en.wikipedia.org/wiki/List_of_Regional_Transport_Office_districts_in_Kerala
- https://hi.wikipedia.org/wiki/भारत_में_क्षेत्रीय_परिवहन_कार्यालय_जिलों_की_सूची
- https://trafficchallan.com/rto-codes/
- https://trafficchallan.com/api/rto-codes.json
- https://trafficchallan.com/rto-codes/maharashtra/
- https://trafficchallan.com/rto-codes/assam/
- https://trafficchallan.com/rto-codes/meghalaya/
- https://vehiclesdb.com/rto-code
- https://transport.maharashtra.gov.in/1203/Organization-Structure
- https://www.coverfox.com/rto/andaman-and-nicobar-islands/
- http://rtoaifmvd.in/andaman.php
- https://rcmitra.com/rto/telangana
- https://parivahansewa-in.com/number-plates/ts-number-plate/
- https://rcmitra.com/rto/odisha
- https://parivahansewa-in.com/rto/od-33-which-district/
- https://study.odiaportal.in/2016/04/Odisha-RTO-Vehicle-Registration-Number-Codes.html
- https://www.policybazaar.com/rto/uttarakhand/dehradun/
- https://parivahansewa-in.com/rto/rto-office-dehradun/
- https://dailypioneer.com/dehradun/paperless-office-idea-alien-to-doon-rto
- https://timesofindia.indiatimes.com/city/bhubaneswar/new-number-plates-in-odisha-from-today/articleshow/16099553.cms
- https://www.newindianexpress.com/states/odisha/2012/Sep/01/vehicle-registration-number-od-to-replace-or-from-today-402096.html
- https://sambadenglish.com/second-rto-office-inaugurated-city/
- https://www.telegraphindia.com/odisha/transport-office-to-get-new-address-second-rto-to-be-inaugurated-on-jan-17/cid/225186

## Codes d'immatriculation

| Code | Position | Type | Région | Région de rattachement | Actif | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| AA | prefix | letters | Andhra Pradesh | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| AB | prefix | letters | Andhra Pradesh | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| AD | prefix | letters | État d'Andhra | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| AI | prefix | letters | Andhra Pradesh | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| AJ | prefix | letters | État d'Ajmer | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| AN | prefix | letters | Îles Andaman-et-Nicobar | Inde | oui | Code du territoire de l'Union depuis le 1er juillet 1989. |
| AP | prefix | letters | Andhra Pradesh | Inde | oui | Code d'État depuis le 1er juillet 1989. |
| AR | prefix | letters | Arunachal Pradesh | Inde | oui | Code d'État depuis le 1er juillet 1989. L'Arunachal Pradesh est administré par l'Inde ; la Chine revendique le territoire. |
| AS | prefix | letters | Assam | Inde | oui | Code d'État depuis le 1er juillet 1989. |
| AT | prefix | letters | Andhra Pradesh | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| BE | prefix | letters | Bihar | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| BH | prefix | letters | Bihar | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| BI | prefix | letters | Bihar | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| BL | prefix | letters | Maharashtra | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. Ville de Bombay ; exception à la règle de la lettre initiale uniforme. |
| BM | prefix | letters | Province de Bombay / État de Bombay | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. Ville de Bombay. |
| BP | prefix | letters | Bihar | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| BR | prefix | letters | Bihar | Inde | oui | Code d'État depuis le 1er juillet 1989. |
| BY | prefix | letters | Province de Bombay / État de Bombay | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. Reste de l'État, hors ville de Bombay. |
| CA | prefix | letters | Karnataka | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| CG | prefix | letters | Chhattisgarh | Inde | oui | Code d'État depuis 2000, après la partition du Madhya Pradesh. |
| CG | prefix | letters | État de Coorg | Inde | non | Code provincial historique antérieur à 1989 pour Coorg. Depuis 2000, CG est le code du Chhattisgarh. |
| CH | prefix | letters | Chandigarh | Inde | oui | Code du territoire de l'Union depuis le 1er juillet 1989. |
| CK | prefix | letters | Karnataka | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| CM | prefix | letters | Karnataka | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| CN | prefix | letters | Karnataka | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| CP | prefix | letters | Provinces centrales | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. Est resté en usage par la suite, également au Madhya Pradesh. |
| CR | prefix | letters | Karnataka | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| CT | prefix | letters | Karnataka | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| DA | prefix | letters | Delhi | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| DB | prefix | letters | Delhi | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| DD | prefix | letters | Dadra et Nagar Haveli et Daman et Diu | Inde | oui | Depuis le 26 janvier 2020, code du territoire de l'Union fusionné ; auparavant Daman et Diu. |
| DD | prefix | letters | Delhi | Inde | non | Retiré. |
| DE | prefix | letters | Delhi | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| DH | prefix | letters | Delhi | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| DI | prefix | letters | Delhi | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| DL | prefix | letters | Delhi | Inde | oui | Code du National Capital Territory depuis le 1er juillet 1989. Le numéro de bureau s'écrit sans zéro initial. |
| DM | prefix | letters | Daman et Diu | Inde | non | Retiré. |
| DN | prefix | letters | Dadra et Nagar Haveli | Inde | non | Historique, du 1er juillet 1989 au 25 janvier 2020 ; remplacé par DD après la fusion. |
| DN | prefix | letters | Delhi | Inde | non | Retiré. |
| GA | prefix | letters | Goa | Inde | oui | Code d'État depuis le 1er juillet 1989. |
| GA | prefix | letters | Gujarat | Inde | non | Code historique du Gujarat antérieur à 1989. Aujourd'hui, GA est le code de Goa. |
| GB | prefix | letters | Gujarat | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| GC | prefix | letters | Gujarat | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| GD | prefix | letters | Goa, Daman et Diu | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| GJ | prefix | letters | Gujarat | Inde | oui | Code d'État depuis le 1er juillet 1989. |
| GR | prefix | letters | Gujarat | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| HD | prefix | letters | État d'Hyderabad | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| HN | prefix | letters | Haryana | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| HP | prefix | letters | Himachal Pradesh | Inde | oui | Code d'État depuis le 1er juillet 1989. |
| HR | prefix | letters | Haryana | Inde | oui | Code d'État depuis le 1er juillet 1989. |
| HT | prefix | letters | État d'Hyderabad | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| HY | prefix | letters | État d'Hyderabad | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| JH | prefix | letters | Jharkhand | Inde | oui | Code d'État depuis 2001. |
| JK | prefix | letters | Jammu-et-Cachemire | Inde | oui | Le Jammu-et-Cachemire est administré par l'Inde en tant que territoire de l'Union ; le Pakistan et la Chine revendiquent des parties du territoire. |
| KA | prefix | letters | Karnataka | Inde | oui | Code d'État depuis le 1er juillet 1989. |
| KB | prefix | letters | Kerala | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| KBE | prefix | letters | Ernakulam | Kerala | non | Code historique à trois lettres du Kerala antérieur à 1989 ; la troisième lettre désignait le district. |
| KBF | prefix | letters | Ernakulam | Kerala | non | Code historique à trois lettres du Kerala antérieur à 1989 ; la troisième lettre désignait le district. |
| KBR | prefix | letters | Thrissur | Kerala | non | Code historique à trois lettres du Kerala antérieur à 1989 ; la troisième lettre désignait le district. |
| KBT | prefix | letters | Thiruvananthapuram | Kerala | non | Code historique à trois lettres du Kerala antérieur à 1989 ; la troisième lettre désignait le district. |
| KBV | prefix | letters | Thiruvananthapuram | Kerala | non | Code historique à trois lettres du Kerala antérieur à 1989 ; la troisième lettre désignait le district. |
| KC | prefix | letters | Kerala | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| KCE | prefix | letters | Ernakulam | Kerala | non | Code historique à trois lettres du Kerala antérieur à 1989 ; la troisième lettre désignait le district. |
| KCF | prefix | letters | Ernakulam | Kerala | non | Code historique à trois lettres du Kerala antérieur à 1989 ; la troisième lettre désignait le district. |
| KCT | prefix | letters | Thiruvananthapuram | Kerala | non | Code historique à trois lettres du Kerala antérieur à 1989 ; la troisième lettre désignait le district. |
| KCV | prefix | letters | Thiruvananthapuram | Kerala | non | Code historique à trois lettres du Kerala antérieur à 1989 ; la troisième lettre désignait le district. |
| KD | prefix | letters | Kerala | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| KDE | prefix | letters | Ernakulam | Kerala | non | Code historique à trois lettres du Kerala antérieur à 1989 ; la troisième lettre désignait le district. |
| KE | prefix | letters | Kerala | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| KED | prefix | letters | Kozhikode | Kerala | non | Code historique à trois lettres du Kerala antérieur à 1989 ; la troisième lettre désignait le district. |
| KEE | prefix | letters | Ernakulam | Kerala | non | Code historique à trois lettres du Kerala antérieur à 1989 ; la troisième lettre désignait le district. |
| KEF | prefix | letters | Ernakulam | Kerala | non | Code historique à trois lettres du Kerala antérieur à 1989 ; la troisième lettre désignait le district. |
| KEH | prefix | letters | Thrissur | Kerala | non | Code historique à trois lettres du Kerala antérieur à 1989 ; la troisième lettre désignait le district. |
| KEK | prefix | letters | Kottayam | Kerala | non | Code historique à trois lettres du Kerala antérieur à 1989 ; la troisième lettre désignait le district. |
| KEO | prefix | letters | Kottayam | Kerala | non | Code historique à trois lettres du Kerala antérieur à 1989 ; la troisième lettre désignait le district. |
| KEQ | prefix | letters | Kollam | Kerala | non | Code historique à trois lettres du Kerala antérieur à 1989 ; la troisième lettre désignait le district. |
| KER | prefix | letters | Thrissur | Kerala | non | Code historique à trois lettres du Kerala antérieur à 1989 ; la troisième lettre désignait le district. |
| KET | prefix | letters | Thiruvananthapuram | Kerala | non | Code historique à trois lettres du Kerala antérieur à 1989 ; la troisième lettre désignait le district. |
| KEV | prefix | letters | Thiruvananthapuram | Kerala | non | Code historique à trois lettres du Kerala antérieur à 1989 ; la troisième lettre désignait le district. |
| KEZ | prefix | letters | Kozhikode | Kerala | non | Code historique à trois lettres du Kerala antérieur à 1989 ; la troisième lettre désignait le district. |
| KH | prefix | letters | État de Kutch | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| KL | prefix | letters | Kerala | Inde | oui | Code d'État depuis le 1er juillet 1989. |
| KLA | prefix | letters | Alappuzha | Kerala | non | Code historique à trois lettres du Kerala antérieur à 1989 ; la troisième lettre désignait le district. |
| KLB | prefix | letters | Pathanamthitta | Kerala | non | Code historique à trois lettres du Kerala antérieur à 1989 ; la troisième lettre désignait le district. |
| KLC | prefix | letters | Kannur | Kerala | non | Code historique à trois lettres du Kerala antérieur à 1989 ; la troisième lettre désignait le district. |
| KLD | prefix | letters | Kozhikode | Kerala | non | Code historique à trois lettres du Kerala antérieur à 1989 ; la troisième lettre désignait le district. |
| KLE | prefix | letters | Ernakulam | Kerala | non | Code historique à trois lettres du Kerala antérieur à 1989 ; la troisième lettre désignait le district. |
| KLF | prefix | letters | Ernakulam | Kerala | non | Code historique à trois lettres du Kerala antérieur à 1989 ; la troisième lettre désignait le district. |
| KLG | prefix | letters | Palakkad | Kerala | non | Code historique à trois lettres du Kerala antérieur à 1989 ; la troisième lettre désignait le district. |
| KLH | prefix | letters | Thrissur | Kerala | non | Code historique à trois lettres du Kerala antérieur à 1989 ; la troisième lettre désignait le district. |
| KLI | prefix | letters | Idukki | Kerala | non | Code historique à trois lettres du Kerala antérieur à 1989 ; la troisième lettre désignait le district. |
| KLK | prefix | letters | Kottayam | Kerala | non | Code historique à trois lettres du Kerala antérieur à 1989 ; la troisième lettre désignait le district. |
| KLL | prefix | letters | Malappuram | Kerala | non | Code historique à trois lettres du Kerala antérieur à 1989 ; la troisième lettre désignait le district. |
| KLM | prefix | letters | Malappuram | Kerala | non | Code historique à trois lettres du Kerala antérieur à 1989 ; la troisième lettre désignait le district. |
| KLN | prefix | letters | Kannur | Kerala | non | Code historique à trois lettres du Kerala antérieur à 1989 ; la troisième lettre désignait le district. |
| KLO | prefix | letters | Kottayam | Kerala | non | Code historique à trois lettres du Kerala antérieur à 1989 ; la troisième lettre désignait le district. |
| KLP | prefix | letters | Palakkad | Kerala | non | Code historique à trois lettres du Kerala antérieur à 1989 ; la troisième lettre désignait le district. |
| KLQ | prefix | letters | Kollam | Kerala | non | Code historique à trois lettres du Kerala antérieur à 1989 ; la troisième lettre désignait le district. |
| KLR | prefix | letters | Thrissur | Kerala | non | Code historique à trois lettres du Kerala antérieur à 1989 ; la troisième lettre désignait le district. |
| KLS | prefix | letters | Kasaragod | Kerala | non | Code historique à trois lettres du Kerala antérieur à 1989 ; la troisième lettre désignait le district. |
| KLT | prefix | letters | Thiruvananthapuram | Kerala | non | Code historique à trois lettres du Kerala antérieur à 1989 ; la troisième lettre désignait le district. |
| KLU | prefix | letters | Kollam | Kerala | non | Code historique à trois lettres du Kerala antérieur à 1989 ; la troisième lettre désignait le district. |
| KLV | prefix | letters | Thiruvananthapuram | Kerala | non | Code historique à trois lettres du Kerala antérieur à 1989 ; la troisième lettre désignait le district. |
| KLW | prefix | letters | Wayanad | Kerala | non | Code historique à trois lettres du Kerala antérieur à 1989 ; la troisième lettre désignait le district. |
| KLY | prefix | letters | Alappuzha | Kerala | non | Code historique à trois lettres du Kerala antérieur à 1989 ; la troisième lettre désignait le district. |
| KLZ | prefix | letters | Kozhikode | Kerala | non | Code historique à trois lettres du Kerala antérieur à 1989 ; la troisième lettre désignait le district. |
| KR | prefix | letters | Kerala | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| KRA | prefix | letters | Alappuzha | Kerala | non | Code historique à trois lettres du Kerala antérieur à 1989 ; la troisième lettre désignait le district. |
| KRB | prefix | letters | Pathanamthitta | Kerala | non | Code historique à trois lettres du Kerala antérieur à 1989 ; la troisième lettre désignait le district. |
| KRC | prefix | letters | Kannur | Kerala | non | Code historique à trois lettres du Kerala antérieur à 1989 ; la troisième lettre désignait le district. |
| KRD | prefix | letters | Kozhikode | Kerala | non | Code historique à trois lettres du Kerala antérieur à 1989 ; la troisième lettre désignait le district. |
| KRE | prefix | letters | Ernakulam | Kerala | non | Code historique à trois lettres du Kerala antérieur à 1989 ; la troisième lettre désignait le district. |
| KRF | prefix | letters | Ernakulam | Kerala | non | Code historique à trois lettres du Kerala antérieur à 1989 ; la troisième lettre désignait le district. |
| KRG | prefix | letters | Palakkad | Kerala | non | Code historique à trois lettres du Kerala antérieur à 1989 ; la troisième lettre désignait le district. |
| KRH | prefix | letters | Thrissur | Kerala | non | Code historique à trois lettres du Kerala antérieur à 1989 ; la troisième lettre désignait le district. |
| KRK | prefix | letters | Kottayam | Kerala | non | Code historique à trois lettres du Kerala antérieur à 1989 ; la troisième lettre désignait le district. |
| KRM | prefix | letters | Malappuram | Kerala | non | Code historique à trois lettres du Kerala antérieur à 1989 ; la troisième lettre désignait le district. |
| KRN | prefix | letters | Kannur | Kerala | non | Code historique à trois lettres du Kerala antérieur à 1989 ; la troisième lettre désignait le district. |
| KRO | prefix | letters | Kottayam | Kerala | non | Code historique à trois lettres du Kerala antérieur à 1989 ; la troisième lettre désignait le district. |
| KRP | prefix | letters | Palakkad | Kerala | non | Code historique à trois lettres du Kerala antérieur à 1989 ; la troisième lettre désignait le district. |
| KRQ | prefix | letters | Kollam | Kerala | non | Code historique à trois lettres du Kerala antérieur à 1989 ; la troisième lettre désignait le district. |
| KRR | prefix | letters | Thrissur | Kerala | non | Code historique à trois lettres du Kerala antérieur à 1989 ; la troisième lettre désignait le district. |
| KRT | prefix | letters | Thiruvananthapuram | Kerala | non | Code historique à trois lettres du Kerala antérieur à 1989 ; la troisième lettre désignait le district. |
| KRU | prefix | letters | Kollam | Kerala | non | Code historique à trois lettres du Kerala antérieur à 1989 ; la troisième lettre désignait le district. |
| KRV | prefix | letters | Thiruvananthapuram | Kerala | non | Code historique à trois lettres du Kerala antérieur à 1989 ; la troisième lettre désignait le district. |
| KRY | prefix | letters | Alappuzha | Kerala | non | Code historique à trois lettres du Kerala antérieur à 1989 ; la troisième lettre désignait le district. |
| KRZ | prefix | letters | Kozhikode | Kerala | non | Code historique à trois lettres du Kerala antérieur à 1989 ; la troisième lettre désignait le district. |
| LA | prefix | letters | Ladakh | Inde | oui | Le Ladakh est administré par l'Inde en tant que territoire de l'Union ; le Pakistan et la Chine revendiquent des parties du territoire. |
| LD | prefix | letters | Lakshadweep | Inde | oui | Code du territoire de l'Union depuis le 1er juillet 1989. |
| MA | prefix | letters | Maharashtra | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| MB | prefix | letters | Madhya Bharat / Madhya Pradesh | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| MD | prefix | letters | État de Madras | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| ME | prefix | letters | État de Mysore | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| MF | prefix | letters | Maharashtra | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| MG | prefix | letters | Maharashtra | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| MH | prefix | letters | Maharashtra | Inde | oui | Code d'État depuis le 1er juillet 1989. |
| MI | prefix | letters | Madhya Bharat / Madhya Pradesh | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| MJ | prefix | letters | Maharashtra | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| MK | prefix | letters | Madhya Bharat / Madhya Pradesh | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| ML | prefix | letters | Meghalaya | Inde | oui | Code d'État depuis le 1er juillet 1989. |
| MM | prefix | letters | Maharashtra | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| MN | prefix | letters | Manipur | Inde | oui | Code d'État depuis le 1er juillet 1989. |
| MO | prefix | letters | Madhya Bharat / Madhya Pradesh | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| MP | prefix | letters | Madhya Pradesh | Inde | oui | Code d'État depuis le 1er juillet 1989. |
| MR | prefix | letters | Maharashtra | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| MS | prefix | letters | État de Madras | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| MT | prefix | letters | Maharashtra | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| MU | prefix | letters | Madhya Bharat / Madhya Pradesh | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| MV | prefix | letters | Maharashtra | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| MW | prefix | letters | Maharashtra | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| MX | prefix | letters | Maharashtra | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| MY | prefix | letters | État de Mysore | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| MZ | prefix | letters | Maharashtra | Inde | non | Code historique du Maharashtra antérieur à 1989. Aujourd'hui, MZ est le code du Mizoram. |
| MZ | prefix | letters | Mizoram | Inde | oui | Code d'État depuis le 1er juillet 1989. |
| NL | prefix | letters | Nagaland | Inde | oui | Code d'État depuis le 1er juillet 1989. |
| OD | prefix | letters | Odisha | Inde | oui | Code d'État depuis le 1er septembre 2012, remplace OR. |
| OR | prefix | letters | Orissa | Inde | non | Historique, du 1er juillet 1989 au 31 août 2012 ; le nom de l'État et le code sont devenus Odisha/OD. |
| PB | prefix | letters | Punjab | Inde | oui | Code d'État depuis le 1er juillet 1989. |
| PC | prefix | letters | Punjab | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| PJ | prefix | letters | Punjab | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| PN | prefix | letters | Punjab | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| PU | prefix | letters | Punjab | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| PY | prefix | letters | Puducherry | Inde | oui | Code du territoire de l'Union depuis le 1er juillet 1989. |
| RJ | prefix | letters | Rajasthan | Inde | oui | Code d'État depuis le 1er juillet 1989. |
| RJA | prefix | letters | Alwar | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Alwar (aujourd'hui RJ 02). |
| RJB | prefix | letters | Banswara | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Banswara (aujourd'hui RJ 03). |
| RJB | prefix | letters | Sikar | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Sikar (aujourd'hui RJ 23). |
| RJC | prefix | letters | Barmer | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Barmer (aujourd'hui RJ 04). |
| RJD | prefix | letters | Bharatpur | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Bharatpur (aujourd'hui RJ 05). |
| RJE | prefix | letters | Bhilwara | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Bhilwara (aujourd'hui RJ 06). |
| RJF | prefix | letters | Bikaner | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Bikaner (aujourd'hui RJ 07). |
| RJG | prefix | letters | Bundi | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Bundi (aujourd'hui RJ 08). |
| RJH | prefix | letters | Chittorgarh | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Chittorgarh (aujourd'hui RJ 09). |
| RJI | prefix | letters | Churu | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Churu (aujourd'hui RJ 10). |
| RJJ | prefix | letters | Dungarpur | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Dungarpur (aujourd'hui RJ 12). |
| RJK | prefix | letters | Sri Ganganagar | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Sri Ganganagar (aujourd'hui RJ 13). |
| RJL | prefix | letters | Jaipur (Sud) | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Jaipur (South) (aujourd'hui RJ 14). |
| RJM | prefix | letters | Jaisalmer | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Jaisalmer (aujourd'hui RJ 15). |
| RJN | prefix | letters | Jalore | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Jalore (aujourd'hui RJ 16). |
| RJO | prefix | letters | Jhalawar | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Jhalawar (aujourd'hui RJ 17). |
| RJP | prefix | letters | Jhunjhunu | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Jhunjhunu (aujourd'hui RJ 18). |
| RJQ | prefix | letters | Jodhpur | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Jodhpur (aujourd'hui RJ 19). |
| RJR | prefix | letters | Kota | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Kota (aujourd'hui RJ 20). |
| RJS | prefix | letters | Nagaur | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Nagaur (aujourd'hui RJ 21). |
| RJT | prefix | letters | Pali | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Pali (aujourd'hui RJ 22). |
| RJU | prefix | letters | Sawai Madhopur | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Sawai Madhopur (aujourd'hui RJ 25). |
| RJW | prefix | letters | Sirohi | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Sirohi (aujourd'hui RJ 24). |
| RJX | prefix | letters | Tonk | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Tonk (aujourd'hui RJ 26). |
| RJY | prefix | letters | Udaipur | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Udaipur (aujourd'hui RJ 27). |
| RJZ | prefix | letters | Ajmer | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Ajmer (aujourd'hui RJ 01). |
| RN | prefix | letters | Rajasthan | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| RNA | prefix | letters | Alwar | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Alwar (aujourd'hui RJ 02). |
| RNB | prefix | letters | Jaipur (Sud) | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Jaipur (South) (aujourd'hui RJ 14). |
| RNC | prefix | letters | Sri Ganganagar | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Sri Ganganagar (aujourd'hui RJ 13). |
| RND | prefix | letters | Jaipur (Sud) | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Jaipur (South) (aujourd'hui RJ 14). |
| RNE | prefix | letters | Jaipur (Sud) | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Jaipur (South) (aujourd'hui RJ 14). |
| RNG | prefix | letters | Jaipur (Sud) | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Jaipur (South) (aujourd'hui RJ 14). |
| RNH | prefix | letters | Jaipur (Sud) | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Jaipur (South) (aujourd'hui RJ 14). |
| RNI | prefix | letters | Jaipur (Sud) | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Jaipur (South) (aujourd'hui RJ 14). |
| RNJ | prefix | letters | Jodhpur | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Jodhpur (aujourd'hui RJ 19). |
| RNK | prefix | letters | Sri Ganganagar | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Sri Ganganagar (aujourd'hui RJ 13). |
| RNL | prefix | letters | Jaipur (Sud) | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Jaipur (South) (aujourd'hui RJ 14). |
| RNM | prefix | letters | Jodhpur | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Jodhpur (aujourd'hui RJ 19). |
| RNN | prefix | letters | Jodhpur | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Jodhpur (aujourd'hui RJ 19). |
| RNO | prefix | letters | Kota | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Kota (aujourd'hui RJ 20). |
| RNP | prefix | letters | Jaipur (Sud) | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Jaipur (South) (aujourd'hui RJ 14). |
| RNQ | prefix | letters | Jodhpur | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Jodhpur (aujourd'hui RJ 19). |
| RNR | prefix | letters | Kota | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Kota (aujourd'hui RJ 20). |
| RNS | prefix | letters | Jodhpur | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Jodhpur (aujourd'hui RJ 19). |
| RNT | prefix | letters | Dholpur | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Dholpur (aujourd'hui RJ 11). |
| RNU | prefix | letters | Sri Ganganagar | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Sri Ganganagar (aujourd'hui RJ 13). |
| RNV | prefix | letters | Jaipur (Sud) | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Jaipur (South) (aujourd'hui RJ 14). |
| RNW | prefix | letters | Ajmer | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Ajmer (aujourd'hui RJ 01). |
| RNX | prefix | letters | Jaipur (Sud) | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Jaipur (South) (aujourd'hui RJ 14). |
| RNY | prefix | letters | Udaipur | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Udaipur (aujourd'hui RJ 27). |
| RNZ | prefix | letters | Ajmer | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Ajmer (aujourd'hui RJ 01). |
| RP | prefix | letters | Rajasthan | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| RPA | prefix | letters | Pali | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Pali (aujourd'hui RJ 22). |
| RPB | prefix | letters | Banswara | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Banswara (aujourd'hui RJ 03). |
| RPC | prefix | letters | Pali | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Pali (aujourd'hui RJ 22). |
| RPD | prefix | letters | Alwar | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Alwar (aujourd'hui RJ 02). |
| RPE | prefix | letters | Jaipur (Sud) | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Jaipur (South) (aujourd'hui RJ 14). |
| RPF | prefix | letters | Kota | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Kota (aujourd'hui RJ 20). |
| RPH | prefix | letters | Jaipur (Sud) | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Jaipur (South) (aujourd'hui RJ 14). |
| RPI | prefix | letters | Churu | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Churu (aujourd'hui RJ 10). |
| RPI | prefix | letters | Jaipur (Sud) | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Jaipur (South) (aujourd'hui RJ 14). |
| RPJ | prefix | letters | Udaipur | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Udaipur (aujourd'hui RJ 27). |
| RPK | prefix | letters | Jodhpur | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Jodhpur (aujourd'hui RJ 19). |
| RPL | prefix | letters | Jodhpur | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Jodhpur (aujourd'hui RJ 19). |
| RPM | prefix | letters | Kota | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Kota (aujourd'hui RJ 20). |
| RPN | prefix | letters | Kota | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Kota (aujourd'hui RJ 20). |
| RPO | prefix | letters | Udaipur | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Udaipur (aujourd'hui RJ 27). |
| RPP | prefix | letters | Jaipur (Sud) | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Jaipur (South) (aujourd'hui RJ 14). |
| RPZ | prefix | letters | Ajmer | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Ajmer (aujourd'hui RJ 01). |
| RR | prefix | letters | Rajasthan | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| RRA | prefix | letters | Alwar | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Alwar (aujourd'hui RJ 02). |
| RRB | prefix | letters | Jaipur (Sud) | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Jaipur (South) (aujourd'hui RJ 14). |
| RRB | prefix | letters | Sikar | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Sikar (aujourd'hui RJ 23). |
| RRC | prefix | letters | Sri Ganganagar | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Sri Ganganagar (aujourd'hui RJ 13). |
| RRD | prefix | letters | Bharatpur | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Bharatpur (aujourd'hui RJ 05). |
| RRE | prefix | letters | Bhilwara | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Bhilwara (aujourd'hui RJ 06). |
| RRF | prefix | letters | Bikaner | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Bikaner (aujourd'hui RJ 07). |
| RRG | prefix | letters | Jaipur (Sud) | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Jaipur (South) (aujourd'hui RJ 14). |
| RRH | prefix | letters | Chittorgarh | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Chittorgarh (aujourd'hui RJ 09). |
| RRJ | prefix | letters | Udaipur | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Udaipur (aujourd'hui RJ 27). |
| RRK | prefix | letters | Sri Ganganagar | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Sri Ganganagar (aujourd'hui RJ 13). |
| RRL | prefix | letters | Jaipur (Sud) | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Jaipur (South) (aujourd'hui RJ 14). |
| RRM | prefix | letters | Jaipur (Sud) | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Jaipur (South) (aujourd'hui RJ 14). |
| RRN | prefix | letters | Jodhpur | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Jodhpur (aujourd'hui RJ 19). |
| RRP | prefix | letters | Jhunjhunu | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Jhunjhunu (aujourd'hui RJ 18). |
| RRQ | prefix | letters | Jodhpur | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Jodhpur (aujourd'hui RJ 19). |
| RRQ | prefix | letters | Kota | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Kota (aujourd'hui RJ 20). |
| RRR | prefix | letters | Kota | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Kota (aujourd'hui RJ 20). |
| RRU | prefix | letters | Sawai Madhopur | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Sawai Madhopur (aujourd'hui RJ 25). |
| RRW | prefix | letters | Sirohi | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Sirohi (aujourd'hui RJ 24). |
| RRY | prefix | letters | Udaipur | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Udaipur (aujourd'hui RJ 27). |
| RRZ | prefix | letters | Ajmer | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Ajmer (aujourd'hui RJ 01). |
| RS | prefix | letters | Rajasthan | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| RSA | prefix | letters | Alwar | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Alwar (aujourd'hui RJ 02). |
| RSB | prefix | letters | Jaipur (Sud) | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Jaipur (South) (aujourd'hui RJ 14). |
| RSB | prefix | letters | Sikar | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Sikar (aujourd'hui RJ 23). |
| RSC | prefix | letters | Sri Ganganagar | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Sri Ganganagar (aujourd'hui RJ 13). |
| RSD | prefix | letters | Bharatpur | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Bharatpur (aujourd'hui RJ 05). |
| RSE | prefix | letters | Bhilwara | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Bhilwara (aujourd'hui RJ 06). |
| RSF | prefix | letters | Bikaner | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Bikaner (aujourd'hui RJ 07). |
| RSG | prefix | letters | Jaipur (Sud) | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Jaipur (South) (aujourd'hui RJ 14). |
| RSH | prefix | letters | Chittorgarh | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Chittorgarh (aujourd'hui RJ 09). |
| RSI | prefix | letters | Churu | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Churu (aujourd'hui RJ 10). |
| RSJ | prefix | letters | Udaipur | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Udaipur (aujourd'hui RJ 27). |
| RSK | prefix | letters | Sri Ganganagar | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Sri Ganganagar (aujourd'hui RJ 13). |
| RSL | prefix | letters | Jaipur (Sud) | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Jaipur (South) (aujourd'hui RJ 14). |
| RSM | prefix | letters | Jaipur (Sud) | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Jaipur (South) (aujourd'hui RJ 14). |
| RSN | prefix | letters | Jodhpur | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Jodhpur (aujourd'hui RJ 19). |
| RSO | prefix | letters | Kota | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Kota (aujourd'hui RJ 20). |
| RSP | prefix | letters | Jhunjhunu | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Jhunjhunu (aujourd'hui RJ 18). |
| RSQ | prefix | letters | Jodhpur | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Jodhpur (aujourd'hui RJ 19). |
| RSR | prefix | letters | Kota | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Kota (aujourd'hui RJ 20). |
| RSS | prefix | letters | Nagaur | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Nagaur (aujourd'hui RJ 21). |
| RSU | prefix | letters | Sawai Madhopur | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Sawai Madhopur (aujourd'hui RJ 25). |
| RSW | prefix | letters | Sirohi | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Sirohi (aujourd'hui RJ 24). |
| RSX | prefix | letters | Tonk | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Tonk (aujourd'hui RJ 26). |
| RSY | prefix | letters | Udaipur | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Udaipur (aujourd'hui RJ 27). |
| RSZ | prefix | letters | Ajmer | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Ajmer (aujourd'hui RJ 01). |
| SK | prefix | letters | Sikkim | Inde | oui | Code d'État depuis le 1er juillet 1989. |
| SS | prefix | letters | État de Saurashtra | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| TA | prefix | letters | Tamil Nadu | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| TC | prefix | letters | Tamil Nadu | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| TC | prefix | letters | Travancore / Travancore-Cochin | Inde | non | Code historique jusqu'en 1956. TC apparaît également comme code historique du Tamil Nadu. |
| TD | prefix | letters | Tamil Nadu | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| TG | prefix | letters | Telangana | Inde | oui | Code d'État depuis le 12 mars 2024 ; auparavant attribué brièvement en 2014 et remplacé par TS. |
| TL | prefix | letters | Tamil Nadu | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| TM | prefix | letters | Tamil Nadu | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| TN | prefix | letters | Tamil Nadu | Inde | oui | Code d'État depuis le 1er juillet 1989. |
| TPG | prefix | letters | Jaipur (Sud) | Rajasthan | non | Code historique à trois lettres antérieur à 1989, attribué à Jaipur (South) (aujourd'hui RJ 14). |
| TR | prefix | letters | Tripura | Inde | oui | Code d'État depuis le 1er juillet 1989. |
| TS | prefix | letters | Tamil Nadu | Inde | non | Code historique du Tamil Nadu antérieur à 1989. De 2014 à 2024, TS était le code du Telangana. |
| TS | prefix | letters | Telangana | Inde | non | Historique, du 18 juin 2014 au 14 mars 2024 ; les nouvelles immatriculations portent de nouveau TG. Les numéros de bureau sont restés les mêmes. |
| UA | prefix | letters | Provinces unies / Uttar Pradesh | Inde | non | Code historique des United Provinces ou de l'Uttar Pradesh, antérieur à 1989. De 2000 à 2007, UA était le code de l'Uttaranchal. |
| UA | prefix | letters | Uttaranchal | Inde | non | Historique, du 22 novembre 2000 au 31 octobre 2007 ; remplacé par UK après le changement de nom. |
| UG | prefix | letters | Provinces unies / Uttar Pradesh | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| UH | prefix | letters | Provinces unies / Uttar Pradesh | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| UK | prefix | letters | Uttarakhand | Inde | oui | Code d'État depuis le 1er novembre 2007, remplace UA. |
| UP | prefix | letters | Uttar Pradesh | Inde | oui | Code d'État depuis le 1er juillet 1989. |
| UR | prefix | letters | Provinces unies / Uttar Pradesh | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| US | prefix | letters | Provinces unies / Uttar Pradesh | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| UT | prefix | letters | Provinces unies / Uttar Pradesh | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| VP | prefix | letters | Vindhya Pradesh | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| WB | prefix | letters | Bengale-Occidental | Inde | oui | Code d'État depuis le 1er juillet 1989. |
| WG | prefix | letters | Bengale-Occidental | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| WM | prefix | letters | Bengale-Occidental | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| WN | prefix | letters | Bengale-Occidental | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| WR | prefix | letters | Bengale-Occidental | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| ZR | prefix | letters | Mizoram | Inde | non | Code historique à deux lettres antérieur au 1er juillet 1989. |
| AN 01 | prefix | alphanumeric | Port Blair | Îles Andaman-et-Nicobar | oui | Regional Transport Office de Port Blair (Sri Vijaya Puram), Andaman du Sud. La liste des districts RTO de Wikipédia en anglais ne mentionne pas Andaman ; attesté par Wikipédia en hindi et Coverfox. |
| AN 02 | prefix | alphanumeric | Car Nicobar | Îles Andaman-et-Nicobar | oui | District de Nicobar. Figure dans des répertoires (Coverfox, vehiclesdb) ; Wikipédia en hindi ne mentionne que AN 01. |
| AP 01 | prefix | alphanumeric | Adilabad | Andhra Pradesh | non | Historique dans l'Andhra Pradesh non divisé jusqu'en 2014 ; le territoire se trouve aujourd'hui au Telangana. |
| AP 02 | prefix | alphanumeric | Ananthapur | Andhra Pradesh | non | Historique jusqu'en 2019 ou, selon le cas, jusqu'à la partition de 2014 ; aucune nouvelle immatriculation sous ce code de district. |
| AP 03 | prefix | alphanumeric | Chittoor | Andhra Pradesh | non | Historique jusqu'en 2019 ou, selon le cas, jusqu'à la partition de 2014 ; aucune nouvelle immatriculation sous ce code de district. |
| AP 04 | prefix | alphanumeric | Kadapa | Andhra Pradesh | non | Historique jusqu'en 2019 ou, selon le cas, jusqu'à la partition de 2014 ; aucune nouvelle immatriculation sous ce code de district. |
| AP 05 | prefix | alphanumeric | Godavari oriental | Andhra Pradesh | non | Historique jusqu'en 2019 ou, selon le cas, jusqu'à la partition de 2014 ; aucune nouvelle immatriculation sous ce code de district. |
| AP 06 | prefix | alphanumeric | Godavari oriental | Andhra Pradesh | non | Historique jusqu'en 2019 ou, selon le cas, jusqu'à la partition de 2014 ; aucune nouvelle immatriculation sous ce code de district. |
| AP 07 | prefix | alphanumeric | Guntur | Andhra Pradesh | non | Historique jusqu'en 2019 ou, selon le cas, jusqu'à la partition de 2014 ; aucune nouvelle immatriculation sous ce code de district. |
| AP 08 | prefix | alphanumeric | Guntur | Andhra Pradesh | non | Historique jusqu'en 2019 ou, selon le cas, jusqu'à la partition de 2014 ; aucune nouvelle immatriculation sous ce code de district. |
| AP 09 | prefix | alphanumeric | Hyderabad | Andhra Pradesh | non | Historique dans l'Andhra Pradesh non divisé jusqu'en 2014 ; le territoire se trouve aujourd'hui au Telangana. |
| AP 10 | prefix | alphanumeric | Hyderabad | Andhra Pradesh | non | Historique dans l'Andhra Pradesh non divisé jusqu'en 2014 ; le territoire se trouve aujourd'hui au Telangana. |
| AP 11 | prefix | alphanumeric | Hyderabad | Andhra Pradesh | non | Historique dans l'Andhra Pradesh non divisé jusqu'en 2014 ; le territoire se trouve aujourd'hui au Telangana. |
| AP 12 | prefix | alphanumeric | Hyderabad | Andhra Pradesh | non | Historique dans l'Andhra Pradesh non divisé jusqu'en 2014 ; le territoire se trouve aujourd'hui au Telangana. |
| AP 13 | prefix | alphanumeric | Hyderabad | Andhra Pradesh | non | Historique dans l'Andhra Pradesh non divisé jusqu'en 2014 ; le territoire se trouve aujourd'hui au Telangana. |
| AP 14 | prefix | alphanumeric | Hyderabad | Andhra Pradesh | non | Historique dans l'Andhra Pradesh non divisé jusqu'en 2014 ; le territoire se trouve aujourd'hui au Telangana. |
| AP 15 | prefix | alphanumeric | Karimnagar | Andhra Pradesh | non | Historique dans l'Andhra Pradesh non divisé jusqu'en 2014 ; le territoire se trouve aujourd'hui au Telangana. |
| AP 16 | prefix | alphanumeric | Krishna | Andhra Pradesh | non | Historique jusqu'en 2019 ou, selon le cas, jusqu'à la partition de 2014 ; aucune nouvelle immatriculation sous ce code de district. |
| AP 17 | prefix | alphanumeric | Krishna | Andhra Pradesh | non | Historique jusqu'en 2019 ou, selon le cas, jusqu'à la partition de 2014 ; aucune nouvelle immatriculation sous ce code de district. |
| AP 18 | prefix | alphanumeric | Krishna | Andhra Pradesh | non | Historique jusqu'en 2019 ou, selon le cas, jusqu'à la partition de 2014 ; aucune nouvelle immatriculation sous ce code de district. |
| AP 19 | prefix | alphanumeric | Krishna | Andhra Pradesh | non | Historique jusqu'en 2019 ou, selon le cas, jusqu'à la partition de 2014 ; aucune nouvelle immatriculation sous ce code de district. |
| AP 20 | prefix | alphanumeric | Khammam | Andhra Pradesh | non | Historique dans l'Andhra Pradesh non divisé jusqu'en 2014 ; le territoire se trouve aujourd'hui au Telangana. |
| AP 21 | prefix | alphanumeric | Kurnool | Andhra Pradesh | non | Historique jusqu'en 2019 ou, selon le cas, jusqu'à la partition de 2014 ; aucune nouvelle immatriculation sous ce code de district. |
| AP 22 | prefix | alphanumeric | Mahaboobnagar | Andhra Pradesh | non | Historique dans l'Andhra Pradesh non divisé jusqu'en 2014 ; le territoire se trouve aujourd'hui au Telangana. |
| AP 23 | prefix | alphanumeric | Medak | Andhra Pradesh | non | Historique dans l'Andhra Pradesh non divisé jusqu'en 2014 ; le territoire se trouve aujourd'hui au Telangana. |
| AP 24 | prefix | alphanumeric | Nalgonda | Andhra Pradesh | non | Historique dans l'Andhra Pradesh non divisé jusqu'en 2014 ; le territoire se trouve aujourd'hui au Telangana. |
| AP 25 | prefix | alphanumeric | Nizamabad | Andhra Pradesh | non | Historique dans l'Andhra Pradesh non divisé jusqu'en 2014 ; le territoire se trouve aujourd'hui au Telangana. |
| AP 26 | prefix | alphanumeric | Nellore | Andhra Pradesh | non | Historique jusqu'en 2019 ou, selon le cas, jusqu'à la partition de 2014 ; aucune nouvelle immatriculation sous ce code de district. |
| AP 27 | prefix | alphanumeric | Prakasam | Andhra Pradesh | non | Historique jusqu'en 2019 ou, selon le cas, jusqu'à la partition de 2014 ; aucune nouvelle immatriculation sous ce code de district. |
| AP 28 | prefix | alphanumeric | Rangareddy | Andhra Pradesh | non | Historique dans l'Andhra Pradesh non divisé jusqu'en 2014 ; le territoire se trouve aujourd'hui au Telangana. |
| AP 29 | prefix | alphanumeric | Rangareddy | Andhra Pradesh | non | Historique dans l'Andhra Pradesh non divisé jusqu'en 2014 ; le territoire se trouve aujourd'hui au Telangana. |
| AP 30 | prefix | alphanumeric | Srikakulam | Andhra Pradesh | non | Historique jusqu'en 2019 ou, selon le cas, jusqu'à la partition de 2014 ; aucune nouvelle immatriculation sous ce code de district. |
| AP 31 | prefix | alphanumeric | Visakhapatnam | Andhra Pradesh | non | Historique jusqu'en 2019 ou, selon le cas, jusqu'à la partition de 2014 ; aucune nouvelle immatriculation sous ce code de district. |
| AP 32 | prefix | alphanumeric | Visakhapatnam | Andhra Pradesh | non | Historiquement réservé à Visakhapatnam ; Wikipédia : seuls quelques véhicules ont reçu ces numéros. Aucune nouvelle immatriculation depuis 2019. |
| AP 33 | prefix | alphanumeric | Visakhapatnam | Andhra Pradesh | non | Historiquement réservé à Visakhapatnam ; Wikipédia : seuls quelques véhicules ont reçu ces numéros. Aucune nouvelle immatriculation depuis 2019. |
| AP 34 | prefix | alphanumeric | Visakhapatnam | Andhra Pradesh | non | Historiquement réservé à Visakhapatnam ; Wikipédia : seuls quelques véhicules ont reçu ces numéros. Aucune nouvelle immatriculation depuis 2019. |
| AP 35 | prefix | alphanumeric | Vizianagaram | Andhra Pradesh | non | Historique jusqu'en 2019 ou, selon le cas, jusqu'à la partition de 2014 ; aucune nouvelle immatriculation sous ce code de district. |
| AP 36 | prefix | alphanumeric | Warangal | Andhra Pradesh | non | Historique dans l'Andhra Pradesh non divisé jusqu'en 2014 ; le territoire se trouve aujourd'hui au Telangana. |
| AP 37 | prefix | alphanumeric | Godavari occidental | Andhra Pradesh | non | Historique jusqu'en 2019 ou, selon le cas, jusqu'à la partition de 2014 ; aucune nouvelle immatriculation sous ce code de district. |
| AP 38 | prefix | alphanumeric | Godavari occidental | Andhra Pradesh | non | Historique jusqu'en 2019 ou, selon le cas, jusqu'à la partition de 2014 ; aucune nouvelle immatriculation sous ce code de district. |
| AP 39 | prefix | alphanumeric | Andhra Pradesh | Andhra Pradesh | oui | Depuis février 2019, code valable dans tout l'État pour les nouvelles immatriculations ; l'Andhra Pradesh n'attribue plus de numéros par district. |
| AP 40 | prefix | alphanumeric | Andhra Pradesh | Andhra Pradesh | oui | Autre série valable dans tout l'État depuis 2023. Wikipédia mentionne son introduction ; l'attribution aux bureaux est la même que pour AP 39. |
| AR 01 | prefix | alphanumeric | Itanagar | Arunachal Pradesh | oui | L'Arunachal Pradesh est administré par l'Inde ; la Chine revendique le territoire. |
| AR 02 | prefix | alphanumeric | Itanagar | Arunachal Pradesh | oui | L'Arunachal Pradesh est administré par l'Inde ; la Chine revendique le territoire. |
| AR 03 | prefix | alphanumeric | Tawang | Arunachal Pradesh | oui | L'Arunachal Pradesh est administré par l'Inde ; la Chine revendique le territoire. |
| AR 04 | prefix | alphanumeric | Bomdila | Arunachal Pradesh | oui | L'Arunachal Pradesh est administré par l'Inde ; la Chine revendique le territoire. |
| AR 05 | prefix | alphanumeric | Seppa | Arunachal Pradesh | oui | L'Arunachal Pradesh est administré par l'Inde ; la Chine revendique le territoire. |
| AR 06 | prefix | alphanumeric | Ziro | Arunachal Pradesh | oui | L'Arunachal Pradesh est administré par l'Inde ; la Chine revendique le territoire. |
| AR 07 | prefix | alphanumeric | Daporijo | Arunachal Pradesh | oui | L'Arunachal Pradesh est administré par l'Inde ; la Chine revendique le territoire. |
| AR 08 | prefix | alphanumeric | Along | Arunachal Pradesh | oui | L'Arunachal Pradesh est administré par l'Inde ; la Chine revendique le territoire. |
| AR 09 | prefix | alphanumeric | Pasighat | Arunachal Pradesh | oui | L'Arunachal Pradesh est administré par l'Inde ; la Chine revendique le territoire. |
| AR 10 | prefix | alphanumeric | Anini | Arunachal Pradesh | oui | L'Arunachal Pradesh est administré par l'Inde ; la Chine revendique le territoire. |
| AR 11 | prefix | alphanumeric | Tezu | Arunachal Pradesh | oui | L'Arunachal Pradesh est administré par l'Inde ; la Chine revendique le territoire. |
| AR 12 | prefix | alphanumeric | Changlang | Arunachal Pradesh | oui | L'Arunachal Pradesh est administré par l'Inde ; la Chine revendique le territoire. |
| AR 13 | prefix | alphanumeric | Khonsa | Arunachal Pradesh | oui | L'Arunachal Pradesh est administré par l'Inde ; la Chine revendique le territoire. |
| AR 14 | prefix | alphanumeric | Yingkiong | Arunachal Pradesh | oui | L'Arunachal Pradesh est administré par l'Inde ; la Chine revendique le territoire. |
| AR 15 | prefix | alphanumeric | Koloriang | Arunachal Pradesh | oui | L'Arunachal Pradesh est administré par l'Inde ; la Chine revendique le territoire. |
| AR 16 | prefix | alphanumeric | Roing | Arunachal Pradesh | oui | L'Arunachal Pradesh est administré par l'Inde ; la Chine revendique le territoire. |
| AR 17 | prefix | alphanumeric | Hawai | Arunachal Pradesh | oui | L'Arunachal Pradesh est administré par l'Inde ; la Chine revendique le territoire. |
| AR 19 | prefix | alphanumeric | Palin | Arunachal Pradesh | oui | L'Arunachal Pradesh est administré par l'Inde ; la Chine revendique le territoire. |
| AR 20 | prefix | alphanumeric | Namsai | Arunachal Pradesh | oui | L'Arunachal Pradesh est administré par l'Inde ; la Chine revendique le territoire. |
| AR 22 | prefix | alphanumeric | Siji | Arunachal Pradesh | oui | L'Arunachal Pradesh est administré par l'Inde ; la Chine revendique le territoire. |
| AS 01 | prefix | alphanumeric | Guwahati | Assam | oui |  |
| AS 02 | prefix | alphanumeric | Nagaon | Assam | oui |  |
| AS 03 | prefix | alphanumeric | Jorhat | Assam | oui |  |
| AS 04 | prefix | alphanumeric | Sivasagar | Assam | oui |  |
| AS 05 | prefix | alphanumeric | Golaghat | Assam | oui |  |
| AS 06 | prefix | alphanumeric | Dibrugarh | Assam | oui |  |
| AS 07 | prefix | alphanumeric | Lakhimpur | Assam | oui |  |
| AS 08 | prefix | alphanumeric | Haflong | Assam | oui |  |
| AS 09 | prefix | alphanumeric | Karbi Anglong | Assam | oui |  |
| AS 10 | prefix | alphanumeric | Karimganj | Assam | oui |  |
| AS 11 | prefix | alphanumeric | Silchar | Assam | oui |  |
| AS 12 | prefix | alphanumeric | Tezpur | Assam | oui |  |
| AS 13 | prefix | alphanumeric | Darrang | Assam | oui |  |
| AS 14 | prefix | alphanumeric | Nalbari | Assam | oui |  |
| AS 15 | prefix | alphanumeric | Barpeta | Assam | oui |  |
| AS 16 | prefix | alphanumeric | Kokrajhar | Assam | oui |  |
| AS 17 | prefix | alphanumeric | Dhubri | Assam | oui |  |
| AS 18 | prefix | alphanumeric | Goalpara | Assam | oui |  |
| AS 19 | prefix | alphanumeric | Bongaigaon | Assam | oui |  |
| AS 21 | prefix | alphanumeric | Morigaon | Assam | oui |  |
| AS 22 | prefix | alphanumeric | Dhemaji | Assam | oui |  |
| AS 23 | prefix | alphanumeric | Tinsukia | Assam | oui |  |
| AS 24 | prefix | alphanumeric | Hailakandi | Assam | oui |  |
| AS 25 | prefix | alphanumeric | Kamrup | Assam | oui |  |
| AS 26 | prefix | alphanumeric | Kajalgaon | Assam | oui |  |
| AS 27 | prefix | alphanumeric | Udalguri | Assam | oui |  |
| AS 28 | prefix | alphanumeric | Mushalpur | Assam | oui | District de Baksa. Absent de la liste de Wikipédia en anglais ; trafficchallan et vehiclesdb concordent. |
| AS 29 | prefix | alphanumeric | Majuli | Assam | oui |  |
| AS 31 | prefix | alphanumeric | Hojai | Assam | oui |  |
| AS 32 | prefix | alphanumeric | Biswanath Chariali | Assam | oui |  |
| AS 33 | prefix | alphanumeric | Charaideo | Assam | oui |  |
| AS 34 | prefix | alphanumeric | Hatsingimari | Assam | oui |  |
| BR 01 | prefix | alphanumeric | Patna | Bihar | oui |  |
| BR 02 | prefix | alphanumeric | Gaya | Bihar | oui |  |
| BR 03 | prefix | alphanumeric | Arrah | Bihar | oui |  |
| BR 04 | prefix | alphanumeric | Chhapra | Bihar | oui |  |
| BR 05 | prefix | alphanumeric | Motihari | Bihar | oui |  |
| BR 06 | prefix | alphanumeric | Muzaffarpur | Bihar | oui |  |
| BR 07 | prefix | alphanumeric | Darbhanga | Bihar | oui |  |
| BR 08 | prefix | alphanumeric | Munger | Bihar | oui |  |
| BR 09 | prefix | alphanumeric | Begusarai | Bihar | oui |  |
| BR 10 | prefix | alphanumeric | Bhagalpur | Bihar | oui |  |
| BR 11 | prefix | alphanumeric | Purnia | Bihar | oui |  |
| BR 19 | prefix | alphanumeric | Saharsa | Bihar | oui |  |
| BR 21 | prefix | alphanumeric | Bihar Sharif | Bihar | oui |  |
| BR 22 | prefix | alphanumeric | Bettiah | Bihar | oui |  |
| BR 24 | prefix | alphanumeric | Dehri | Bihar | oui |  |
| BR 25 | prefix | alphanumeric | Jehanabad | Bihar | oui |  |
| BR 26 | prefix | alphanumeric | Aurangabad | Bihar | oui |  |
| BR 27 | prefix | alphanumeric | Nawada | Bihar | oui |  |
| BR 28 | prefix | alphanumeric | Gopalganj | Bihar | oui |  |
| BR 29 | prefix | alphanumeric | Siwan | Bihar | oui |  |
| BR 30 | prefix | alphanumeric | Sitamarhi | Bihar | oui |  |
| BR 31 | prefix | alphanumeric | Hajipur | Bihar | oui |  |
| BR 32 | prefix | alphanumeric | Madhubani | Bihar | oui |  |
| BR 33 | prefix | alphanumeric | Samastipur | Bihar | oui |  |
| BR 34 | prefix | alphanumeric | Khagaria | Bihar | oui |  |
| BR 37 | prefix | alphanumeric | Kishanganj | Bihar | oui |  |
| BR 38 | prefix | alphanumeric | Araria | Bihar | oui |  |
| BR 39 | prefix | alphanumeric | Katihar | Bihar | oui |  |
| BR 43 | prefix | alphanumeric | Madhepura | Bihar | oui |  |
| BR 44 | prefix | alphanumeric | Buxar | Bihar | oui |  |
| BR 45 | prefix | alphanumeric | Bhabua | Bihar | oui |  |
| BR 46 | prefix | alphanumeric | Jamui | Bihar | oui |  |
| BR 50 | prefix | alphanumeric | Supaul | Bihar | oui |  |
| BR 51 | prefix | alphanumeric | Banka | Bihar | oui |  |
| BR 52 | prefix | alphanumeric | Sheikhpura | Bihar | oui |  |
| BR 53 | prefix | alphanumeric | Lakhisarai | Bihar | oui |  |
| BR 55 | prefix | alphanumeric | Sheohar | Bihar | oui |  |
| BR 56 | prefix | alphanumeric | Arwal | Bihar | oui |  |
| CG 04 | prefix | alphanumeric | Raipur | Chhattisgarh | oui |  |
| CG 05 | prefix | alphanumeric | Dhamtari | Chhattisgarh | oui |  |
| CG 06 | prefix | alphanumeric | Mahasamund | Chhattisgarh | oui |  |
| CG 07 | prefix | alphanumeric | Durg | Chhattisgarh | oui |  |
| CG 08 | prefix | alphanumeric | Rajnandgaon | Chhattisgarh | oui |  |
| CG 09 | prefix | alphanumeric | Kawardha | Chhattisgarh | oui |  |
| CG 10 | prefix | alphanumeric | Bilaspur | Chhattisgarh | oui |  |
| CG 11 | prefix | alphanumeric | Janjgir | Chhattisgarh | oui |  |
| CG 12 | prefix | alphanumeric | Korba | Chhattisgarh | oui |  |
| CG 13 | prefix | alphanumeric | Raigarh | Chhattisgarh | oui |  |
| CG 14 | prefix | alphanumeric | Jashpur Nagar | Chhattisgarh | oui |  |
| CG 15 | prefix | alphanumeric | Ambikapur | Chhattisgarh | oui |  |
| CG 16 | prefix | alphanumeric | Baikunthpur | Chhattisgarh | oui |  |
| CG 17 | prefix | alphanumeric | Jagdalpur | Chhattisgarh | oui |  |
| CG 18 | prefix | alphanumeric | Dantewada | Chhattisgarh | oui |  |
| CG 19 | prefix | alphanumeric | Kanker | Chhattisgarh | oui |  |
| CG 20 | prefix | alphanumeric | Bijapur | Chhattisgarh | oui |  |
| CG 21 | prefix | alphanumeric | Narayanpur | Chhattisgarh | oui |  |
| CG 22 | prefix | alphanumeric | Baloda Bazar | Chhattisgarh | oui |  |
| CG 23 | prefix | alphanumeric | Gariaband | Chhattisgarh | oui |  |
| CG 24 | prefix | alphanumeric | Balod | Chhattisgarh | oui |  |
| CG 25 | prefix | alphanumeric | Bemetara | Chhattisgarh | oui |  |
| CG 26 | prefix | alphanumeric | Sukma | Chhattisgarh | oui |  |
| CG 27 | prefix | alphanumeric | Kondagaon | Chhattisgarh | oui |  |
| CG 28 | prefix | alphanumeric | Mungeli | Chhattisgarh | oui |  |
| CG 29 | prefix | alphanumeric | Surajpur | Chhattisgarh | oui |  |
| CG 30 | prefix | alphanumeric | Balrampur | Chhattisgarh | oui |  |
| CH 01 | prefix | alphanumeric | Chandigarh | Chandigarh | oui |  |
| CH 02 | prefix | alphanumeric | Chandigarh | Chandigarh | oui |  |
| CH 03 | prefix | alphanumeric | Chandigarh | Chandigarh | oui |  |
| CH 04 | prefix | alphanumeric | Chandigarh | Chandigarh | oui |  |
| DD 01 | prefix | alphanumeric | Silvassa | Dadra et Nagar Haveli et Daman et Diu | oui | Successeur de DN 09 après la fusion des territoires de l'Union. |
| DD 02 | prefix | alphanumeric | Diu | Dadra et Nagar Haveli et Daman et Diu | oui |  |
| DD 03 | prefix | alphanumeric | Daman | Dadra et Nagar Haveli et Daman et Diu | oui |  |
| DL 1 | prefix | alphanumeric | Mall Road, Vishwavidyalaya | Delhi | oui | Delhi écrit le numéro de bureau sans zéro initial. |
| DL 10 | prefix | alphanumeric | Raja Garden | Delhi | oui | Delhi écrit le numéro de bureau sans zéro initial. |
| DL 11 | prefix | alphanumeric | Dépôt DTC, Rohini | Delhi | oui | Delhi écrit le numéro de bureau sans zéro initial. Également DL-8CE à DL-8CX, DL-8SAA à DL-8SAY. |
| DL 12 | prefix | alphanumeric | Dépôt DTC, Vasant Vihar | Delhi | oui | Delhi écrit le numéro de bureau sans zéro initial. |
| DL 13 | prefix | alphanumeric | CBD Ground, Surajmal Vihar | Delhi | oui | Delhi écrit le numéro de bureau sans zéro initial. Également DL-7C (jusqu'à 8705), DL-7CH (à partir de 0632), DL-7CG, DL-7CF (à partir de 3543), DL-7S à DL-7SQ, DL-7SY (jusqu'à 7773), DL-7SAF (jusqu'à 5122), DL-7SAG, DL-7SAY (jusqu'à 1494). |
| DL 14 | prefix | alphanumeric | Surajmal Vihar | Delhi | oui | East Delhi District-II, même zone que DL 13. Attesté par le répertoire des transports de Delhi (vehiclesdb, service des transports) et trafficchallan ; la liste de Wikipédia en anglais s'arrête à DL 13. |
| DL 2 | prefix | alphanumeric | Dépôt d'Indraprastha | Delhi | oui | Delhi écrit le numéro de bureau sans zéro initial. |
| DL 3 | prefix | alphanumeric | DDA Market, Sheikh Sarai | Delhi | oui | Delhi écrit le numéro de bureau sans zéro initial. |
| DL 4 | prefix | alphanumeric | Janakpuri | Delhi | oui | Delhi écrit le numéro de bureau sans zéro initial. |
| DL 5 | prefix | alphanumeric | Loni Road, Shahdara | Delhi | oui | Delhi écrit le numéro de bureau sans zéro initial. |
| DL 6 | prefix | alphanumeric | ISBT Sarai Kale Khan | Delhi | oui | Delhi écrit le numéro de bureau sans zéro initial. |
| DL 7 | prefix | alphanumeric | Dépôt DTC, Mayur Vihar | Delhi | oui | Delhi écrit le numéro de bureau sans zéro initial. |
| DL 8 | prefix | alphanumeric | Dépôt DTC, Wazirpur | Delhi | oui | Delhi écrit le numéro de bureau sans zéro initial. |
| DL 9 | prefix | alphanumeric | Sector-10, Dwarka | Delhi | oui | Delhi écrit le numéro de bureau sans zéro initial. |
| DN 09 | prefix | alphanumeric | Silvassa | Dadra et Nagar Haveli | non | Historique jusqu'à la fusion de 2020 ; successeur DD 01. |
| GA 01 | prefix | alphanumeric | Panaji | Goa | non | N'est plus utilisé. |
| GA 02 | prefix | alphanumeric | Margao | Goa | non | N'est plus utilisé. |
| GA 03 | prefix | alphanumeric | Mapusa | Goa | oui |  |
| GA 04 | prefix | alphanumeric | Bicholim | Goa | oui |  |
| GA 05 | prefix | alphanumeric | Ponda | Goa | oui |  |
| GA 06 | prefix | alphanumeric | Vasco da Gama | Goa | oui |  |
| GA 07 | prefix | alphanumeric | Panaji | Goa | oui |  |
| GA 08 | prefix | alphanumeric | Margao | Goa | oui |  |
| GA 09 | prefix | alphanumeric | Quepem | Goa | oui |  |
| GA 10 | prefix | alphanumeric | Canacona | Goa | oui |  |
| GA 11 | prefix | alphanumeric | Pernem | Goa | oui |  |
| GA 12 | prefix | alphanumeric | Dharbandora | Goa | oui |  |
| GJ 01 | prefix | alphanumeric | Ahmedabad (Ouest), Subhash Bridge | Gujarat | oui |  |
| GJ 02 | prefix | alphanumeric | Mehsana | Gujarat | oui |  |
| GJ 03 | prefix | alphanumeric | Rajkot | Gujarat | oui |  |
| GJ 04 | prefix | alphanumeric | Bhavnagar | Gujarat | oui |  |
| GJ 05 | prefix | alphanumeric | Surat | Gujarat | oui |  |
| GJ 06 | prefix | alphanumeric | Vadodara | Gujarat | oui |  |
| GJ 07 | prefix | alphanumeric | Nadiad, district de Kheda | Gujarat | oui |  |
| GJ 08 | prefix | alphanumeric | Palanpur, district de Banaskantha | Gujarat | oui |  |
| GJ 09 | prefix | alphanumeric | Himmatnagar, district de Sabarkantha | Gujarat | oui |  |
| GJ 10 | prefix | alphanumeric | Jamnagar | Gujarat | oui |  |
| GJ 11 | prefix | alphanumeric | Junagadh | Gujarat | oui |  |
| GJ 12 | prefix | alphanumeric | Bhuj, district de Kutch (Ouest) | Gujarat | oui |  |
| GJ 13 | prefix | alphanumeric | Surendranagar | Gujarat | oui |  |
| GJ 14 | prefix | alphanumeric | Amreli | Gujarat | oui |  |
| GJ 15 | prefix | alphanumeric | Valsad | Gujarat | oui |  |
| GJ 16 | prefix | alphanumeric | Bharuch | Gujarat | oui |  |
| GJ 17 | prefix | alphanumeric | Godhra, district de Panchmahal | Gujarat | oui |  |
| GJ 18 | prefix | alphanumeric | Gandhinagar | Gujarat | oui |  |
| GJ 19 | prefix | alphanumeric | Bardoli, district de Surat (Est) | Gujarat | oui |  |
| GJ 20 | prefix | alphanumeric | Dahod | Gujarat | oui |  |
| GJ 21 | prefix | alphanumeric | Navsari | Gujarat | oui |  |
| GJ 22 | prefix | alphanumeric | Rajpipla, district de Narmada | Gujarat | oui |  |
| GJ 23 | prefix | alphanumeric | Anand | Gujarat | oui |  |
| GJ 24 | prefix | alphanumeric | Patan | Gujarat | oui |  |
| GJ 25 | prefix | alphanumeric | Porbandar | Gujarat | oui |  |
| GJ 26 | prefix | alphanumeric | Vyara, district de Tapi | Gujarat | oui |  |
| GJ 27 | prefix | alphanumeric | Ahmedabad (Est), Vastral | Gujarat | oui |  |
| GJ 30 | prefix | alphanumeric | Ahwa, district de Dang | Gujarat | oui |  |
| GJ 31 | prefix | alphanumeric | Modasa, district d'Aravalli | Gujarat | oui |  |
| GJ 32 | prefix | alphanumeric | Veraval, district de Gir Somnath | Gujarat | oui |  |
| GJ 33 | prefix | alphanumeric | Botad | Gujarat | oui |  |
| GJ 34 | prefix | alphanumeric | Chhota Udaipur | Gujarat | oui |  |
| GJ 35 | prefix | alphanumeric | Lunawada, district de Mahisagar | Gujarat | oui |  |
| GJ 36 | prefix | alphanumeric | Morbi | Gujarat | oui |  |
| GJ 37 | prefix | alphanumeric | Khambhaliya, district de Devbhoomi Dwarka | Gujarat | oui |  |
| GJ 38 | prefix | alphanumeric | Bavla, district d'Ahmedabad (rural) | Gujarat | oui |  |
| GJ 39 | prefix | alphanumeric | Anjar, district de Kutch (Est) | Gujarat | oui |  |
| GJ 40 | prefix | alphanumeric | Tharad | Gujarat | oui |  |
| HP 01 | prefix | alphanumeric | Himachal Pradesh | Himachal Pradesh | oui | Série valable dans tout l'État pour les autocars de tourisme et les taxis. |
| HP 02 | prefix | alphanumeric | Himachal Pradesh | Himachal Pradesh | oui | Série valable dans tout l'État pour les autocars de tourisme et les taxis. |
| HP 03 | prefix | alphanumeric | Shimla (urbain) | Himachal Pradesh | oui |  |
| HP 04 | prefix | alphanumeric | Kangra, Dharamsala | Himachal Pradesh | oui |  |
| HP 05 | prefix | alphanumeric | Mandi | Himachal Pradesh | oui |  |
| HP 06 | prefix | alphanumeric | Rampur Bushahr | Himachal Pradesh | oui |  |
| HP 07 | prefix | alphanumeric | Shimla (urbain) | Himachal Pradesh | oui |  |
| HP 08 | prefix | alphanumeric | Chaupal | Himachal Pradesh | oui |  |
| HP 08AA | prefix | alphanumeric | Kupvi | Himachal Pradesh | oui |  |
| HP 09 | prefix | alphanumeric | Theog | Himachal Pradesh | oui |  |
| HP 10 | prefix | alphanumeric | Rohru | Himachal Pradesh | oui |  |
| HP 11 | prefix | alphanumeric | Arki | Himachal Pradesh | oui |  |
| HP 12 | prefix | alphanumeric | Nalagarh | Himachal Pradesh | oui |  |
| HP 12AA | prefix | alphanumeric | Baddi | Himachal Pradesh | oui |  |
| HP 13 | prefix | alphanumeric | Kandaghat | Himachal Pradesh | oui |  |
| HP 14 | prefix | alphanumeric | Solan | Himachal Pradesh | oui |  |
| HP 15 | prefix | alphanumeric | Parwanoo | Himachal Pradesh | oui |  |
| HP 16 | prefix | alphanumeric | Rajgarh | Himachal Pradesh | oui |  |
| HP 16AA | prefix | alphanumeric | Pachhad, Sirmaur | Himachal Pradesh | oui |  |
| HP 17 | prefix | alphanumeric | Paonta Sahib | Himachal Pradesh | oui |  |
| HP 18 | prefix | alphanumeric | Nahan | Himachal Pradesh | oui |  |
| HP 19 | prefix | alphanumeric | Amb | Himachal Pradesh | oui |  |
| HP 19AA | prefix | alphanumeric | Gagret, Una | Himachal Pradesh | oui |  |
| HP 20 | prefix | alphanumeric | Una | Himachal Pradesh | oui |  |
| HP 21 | prefix | alphanumeric | Barsar, Hamirpur | Himachal Pradesh | oui |  |
| HP 22 | prefix | alphanumeric | Hamirpur | Himachal Pradesh | oui |  |
| HP 23 | prefix | alphanumeric | Ghumarwin | Himachal Pradesh | oui |  |
| HP 24 | prefix | alphanumeric | Bilaspur | Himachal Pradesh | oui |  |
| HP 25 | prefix | alphanumeric | Kalpa | Himachal Pradesh | oui |  |
| HP 26 | prefix | alphanumeric | Nichar, Bhaba Nagar | Himachal Pradesh | oui |  |
| HP 27 | prefix | alphanumeric | Pooh | Himachal Pradesh | oui |  |
| HP 28 | prefix | alphanumeric | Sarkaghat | Himachal Pradesh | oui |  |
| HP 29 | prefix | alphanumeric | Jogindernagar | Himachal Pradesh | oui |  |
| HP 30 | prefix | alphanumeric | Karsog | Himachal Pradesh | oui |  |
| HP 31 | prefix | alphanumeric | Sundernagar | Himachal Pradesh | oui |  |
| HP 32 | prefix | alphanumeric | Gohar, Mandi | Himachal Pradesh | oui |  |
| HP 33 | prefix | alphanumeric | Mandi | Himachal Pradesh | oui |  |
| HP 33AA | prefix | alphanumeric | Kotli | Himachal Pradesh | oui |  |
| HP 34 | prefix | alphanumeric | Kullu | Himachal Pradesh | oui |  |
| HP 35 | prefix | alphanumeric | Anni, Kullu | Himachal Pradesh | oui |  |
| HP 35AA | prefix | alphanumeric | Nirmand | Himachal Pradesh | oui |  |
| HP 36 | prefix | alphanumeric | Dehra | Himachal Pradesh | oui |  |
| HP 37 | prefix | alphanumeric | Palampur | Himachal Pradesh | oui |  |
| HP 38 | prefix | alphanumeric | Nurpur | Himachal Pradesh | oui |  |
| HP 39 | prefix | alphanumeric | Dharamshala | Himachal Pradesh | oui |  |
| HP 40 | prefix | alphanumeric | Kangra | Himachal Pradesh | oui |  |
| HP 41 | prefix | alphanumeric | Kaza | Himachal Pradesh | oui |  |
| HP 42 | prefix | alphanumeric | Keylong | Himachal Pradesh | oui |  |
| HP 43 | prefix | alphanumeric | Udaipur, Lahaul et Spiti | Himachal Pradesh | oui |  |
| HP 44 | prefix | alphanumeric | Churah, Chamba | Himachal Pradesh | oui |  |
| HP 45 | prefix | alphanumeric | Pangi | Himachal Pradesh | oui |  |
| HP 46 | prefix | alphanumeric | Bharmour | Himachal Pradesh | oui |  |
| HP 47 | prefix | alphanumeric | Dalhousie | Himachal Pradesh | oui |  |
| HP 48 | prefix | alphanumeric | Chamba | Himachal Pradesh | oui |  |
| HP 49 | prefix | alphanumeric | Banjar | Himachal Pradesh | oui |  |
| HP 50 | prefix | alphanumeric | Shimla | Himachal Pradesh | oui |  |
| HP 51 | prefix | alphanumeric | Shimla (rural) | Himachal Pradesh | oui |  |
| HP 52 | prefix | alphanumeric | Shimla (rural) | Himachal Pradesh | oui |  |
| HP 52AA | prefix | alphanumeric | Sunni Shimla | Himachal Pradesh | oui |  |
| HP 53 | prefix | alphanumeric | Baijnath | Himachal Pradesh | oui |  |
| HP 54 | prefix | alphanumeric | Jawali | Himachal Pradesh | oui |  |
| HP 55 | prefix | alphanumeric | Nadaun | Himachal Pradesh | oui |  |
| HP 56 | prefix | alphanumeric | Jaisinghpur | Himachal Pradesh | oui |  |
| HP 57 | prefix | alphanumeric | Chowari | Himachal Pradesh | oui |  |
| HP 58 | prefix | alphanumeric | Manali | Himachal Pradesh | oui |  |
| HP 59 | prefix | alphanumeric | Solan | Himachal Pradesh | oui |  |
| HP 60 | prefix | alphanumeric | Hamirpur | Himachal Pradesh | oui |  |
| HP 61 | prefix | alphanumeric | Kullu | Himachal Pradesh | oui |  |
| HP 62 | prefix | alphanumeric | Shimla | Himachal Pradesh | oui |  |
| HP 63 | prefix | alphanumeric | Shimla | Himachal Pradesh | oui |  |
| HP 64 | prefix | alphanumeric | Solan | Himachal Pradesh | oui |  |
| HP 65 | prefix | alphanumeric | Mandi | Himachal Pradesh | oui |  |
| HP 66 | prefix | alphanumeric | Kullu | Himachal Pradesh | oui |  |
| HP 67 | prefix | alphanumeric | Hamirpur | Himachal Pradesh | oui |  |
| HP 68 | prefix | alphanumeric | Kangra, Dharmsala | Himachal Pradesh | oui |  |
| HP 69 | prefix | alphanumeric | Bilaspur | Himachal Pradesh | oui |  |
| HP 70 | prefix | alphanumeric | Bilaspur | Himachal Pradesh | oui |  |
| HP 71 | prefix | alphanumeric | Nahan | Himachal Pradesh | oui |  |
| HP 72 | prefix | alphanumeric | Una | Himachal Pradesh | oui |  |
| HP 73 | prefix | alphanumeric | Chamba | Himachal Pradesh | oui |  |
| HP 74 | prefix | alphanumeric | Bhoranj, Hamirpur | Himachal Pradesh | oui |  |
| HP 75 | prefix | alphanumeric | Jubbal | Himachal Pradesh | oui |  |
| HP 76 | prefix | alphanumeric | Paddhar, Mandi | Himachal Pradesh | oui |  |
| HP 77 | prefix | alphanumeric | Dodra Kawar, Shimla | Himachal Pradesh | oui |  |
| HP 78 | prefix | alphanumeric | Bangana, Una | Himachal Pradesh | oui |  |
| HP 79 | prefix | alphanumeric | Sangrah, Sirmaur | Himachal Pradesh | oui |  |
| HP 80 | prefix | alphanumeric | Haroli, Una | Himachal Pradesh | oui |  |
| HP 81 | prefix | alphanumeric | Salooni | Himachal Pradesh | oui |  |
| HP 82 | prefix | alphanumeric | Balh, Mandi | Himachal Pradesh | oui |  |
| HP 83 | prefix | alphanumeric | Jawalaji, Kangra | Himachal Pradesh | oui |  |
| HP 84 | prefix | alphanumeric | Sujanpur Tihra, Hamirpur | Himachal Pradesh | oui |  |
| HP 85 | prefix | alphanumeric | Shillai, Sirmaur | Himachal Pradesh | oui |  |
| HP 85AA | prefix | alphanumeric | Kaffota, Sirmaur | Himachal Pradesh | oui |  |
| HP 86 | prefix | alphanumeric | Dharampur, Mandi | Himachal Pradesh | oui |  |
| HP 87 | prefix | alphanumeric | Janjehli, Mandi | Himachal Pradesh | oui |  |
| HP 87AA | prefix | alphanumeric | Bali Chowki, Mandi | Himachal Pradesh | oui |  |
| HP 88 | prefix | alphanumeric | Fatehpur, Kangra | Himachal Pradesh | oui |  |
| HP 89 | prefix | alphanumeric | Jhandutta, Bilaspur | Himachal Pradesh | oui |  |
| HP 90 | prefix | alphanumeric | Shahpur, Kangra | Himachal Pradesh | oui |  |
| HP 91 | prefix | alphanumeric | Naina Devi, Swarghat, Bilaspur | Himachal Pradesh | oui |  |
| HP 92 | prefix | alphanumeric | Rampur Bushahr | Himachal Pradesh | oui |  |
| HP 93 | prefix | alphanumeric | Nalagarh | Himachal Pradesh | oui |  |
| HP 94 | prefix | alphanumeric | Nagrota Bagwan | Himachal Pradesh | oui |  |
| HP 95 | prefix | alphanumeric | Kumarsain | Himachal Pradesh | oui |  |
| HP 96 | prefix | alphanumeric | Dheera, Kangra | Himachal Pradesh | oui |  |
| HP 97 | prefix | alphanumeric | Indora | Himachal Pradesh | oui |  |
| HP 98 | prefix | alphanumeric | Kasauli | Himachal Pradesh | oui |  |
| HP 99 | prefix | alphanumeric | Kotkhai | Himachal Pradesh | oui |  |
| HR 01 | prefix | alphanumeric | Ambala | Haryana | oui |  |
| HR 02 | prefix | alphanumeric | Jagadhari | Haryana | oui |  |
| HR 03 | prefix | alphanumeric | Panchkula | Haryana | oui |  |
| HR 04 | prefix | alphanumeric | Naraingarh | Haryana | oui |  |
| HR 05 | prefix | alphanumeric | Karnal | Haryana | oui |  |
| HR 06 | prefix | alphanumeric | Panipat | Haryana | oui |  |
| HR 07 | prefix | alphanumeric | Thanesar | Haryana | oui |  |
| HR 08 | prefix | alphanumeric | Kaithal | Haryana | oui |  |
| HR 09 | prefix | alphanumeric | Guhla | Haryana | oui |  |
| HR 10 | prefix | alphanumeric | Sonipat | Haryana | oui |  |
| HR 11 | prefix | alphanumeric | Gohana | Haryana | oui |  |
| HR 12 | prefix | alphanumeric | Rohtak | Haryana | oui |  |
| HR 13 | prefix | alphanumeric | Bahadurgarh | Haryana | oui |  |
| HR 14 | prefix | alphanumeric | Jhajjar | Haryana | oui |  |
| HR 15 | prefix | alphanumeric | Meham | Haryana | oui |  |
| HR 16 | prefix | alphanumeric | Bhiwani | Haryana | oui |  |
| HR 17 | prefix | alphanumeric | Siwani | Haryana | oui |  |
| HR 18 | prefix | alphanumeric | Loharu | Haryana | oui |  |
| HR 19 | prefix | alphanumeric | Charkhi Dadri | Haryana | oui |  |
| HR 20 | prefix | alphanumeric | Hisar | Haryana | oui |  |
| HR 21 | prefix | alphanumeric | Hansi | Haryana | oui |  |
| HR 22 | prefix | alphanumeric | Fatehabad | Haryana | oui |  |
| HR 23 | prefix | alphanumeric | Tohana, Jakhal Mandi | Haryana | oui |  |
| HR 24 | prefix | alphanumeric | Sirsa | Haryana | oui |  |
| HR 25 | prefix | alphanumeric | Mandi Dabwali | Haryana | oui |  |
| HR 26 | prefix | alphanumeric | Gurugram (Gurugram Nord) | Haryana | oui |  |
| HR 27 | prefix | alphanumeric | Nuh | Haryana | oui |  |
| HR 28 | prefix | alphanumeric | Ferozepur Jhirka | Haryana | oui |  |
| HR 29 | prefix | alphanumeric | Ballabgarh (Faridabad Sud) | Haryana | oui |  |
| HR 30 | prefix | alphanumeric | Palwal | Haryana | oui |  |
| HR 31 | prefix | alphanumeric | Jind | Haryana | oui |  |
| HR 32 | prefix | alphanumeric | Narwana | Haryana | oui |  |
| HR 33 | prefix | alphanumeric | Safidon | Haryana | oui |  |
| HR 34 | prefix | alphanumeric | Mahendragarh | Haryana | oui |  |
| HR 35 | prefix | alphanumeric | Narnaul | Haryana | oui |  |
| HR 36 | prefix | alphanumeric | Rewari | Haryana | oui |  |
| HR 37 | prefix | alphanumeric | Ambala | Haryana | oui |  |
| HR 38 | prefix | alphanumeric | Faridabad | Haryana | oui |  |
| HR 39 | prefix | alphanumeric | Hisar | Haryana | oui |  |
| HR 40 | prefix | alphanumeric | Assandh | Haryana | oui |  |
| HR 41 | prefix | alphanumeric | Pehowa | Haryana | oui |  |
| HR 42 | prefix | alphanumeric | Ganaur | Haryana | oui |  |
| HR 43 | prefix | alphanumeric | Kosli | Haryana | oui |  |
| HR 44 | prefix | alphanumeric | Ellenabad | Haryana | oui |  |
| HR 45 | prefix | alphanumeric | Karnal | Haryana | oui |  |
| HR 46 | prefix | alphanumeric | Rohtak | Haryana | oui |  |
| HR 47 | prefix | alphanumeric | Rewari | Haryana | oui |  |
| HR 48 | prefix | alphanumeric | Tosham | Haryana | oui |  |
| HR 49 | prefix | alphanumeric | Kalka | Haryana | oui |  |
| HR 50 | prefix | alphanumeric | Hodal | Haryana | oui |  |
| HR 51 | prefix | alphanumeric | Faridabad (Faridabad Nord) | Haryana | oui |  |
| HR 52 | prefix | alphanumeric | Hathin | Haryana | oui |  |
| HR 53 | prefix | alphanumeric | Adampur | Haryana | oui |  |
| HR 54 | prefix | alphanumeric | Barara | Haryana | oui |  |
| HR 55 | prefix | alphanumeric | Gurugram | Haryana | oui |  |
| HR 56 | prefix | alphanumeric | Jind | Haryana | oui |  |
| HR 57 | prefix | alphanumeric | Sirsa | Haryana | oui |  |
| HR 58 | prefix | alphanumeric | Yamunanagar | Haryana | oui |  |
| HR 59 | prefix | alphanumeric | Ratia | Haryana | oui |  |
| HR 60 | prefix | alphanumeric | Samalkha | Haryana | oui |  |
| HR 61 | prefix | alphanumeric | Bhiwani | Haryana | oui |  |
| HR 62 | prefix | alphanumeric | Fatehabad | Haryana | oui |  |
| HR 63 | prefix | alphanumeric | Jhajjar | Haryana | oui |  |
| HR 64 | prefix | alphanumeric | Kaithal | Haryana | oui |  |
| HR 65 | prefix | alphanumeric | Kurukshetra | Haryana | oui |  |
| HR 66 | prefix | alphanumeric | Narnaul | Haryana | oui |  |
| HR 67 | prefix | alphanumeric | Panipat | Haryana | oui |  |
| HR 68 | prefix | alphanumeric | Panchkula | Haryana | oui |  |
| HR 69 | prefix | alphanumeric | Sonipat | Haryana | oui |  |
| HR 71 | prefix | alphanumeric | Bilaspur | Haryana | oui |  |
| HR 72 | prefix | alphanumeric | Sohna | Haryana | oui |  |
| HR 73 | prefix | alphanumeric | Palwal | Haryana | oui |  |
| HR 74 | prefix | alphanumeric | Nuh | Haryana | oui |  |
| HR 75 | prefix | alphanumeric | Indri | Haryana | oui |  |
| HR 76 | prefix | alphanumeric | Pataudi | Haryana | oui |  |
| HR 77 | prefix | alphanumeric | Beri | Haryana | oui |  |
| HR 78 | prefix | alphanumeric | Shahabad Markanda | Haryana | oui |  |
| HR 79 | prefix | alphanumeric | Kharkhoda | Haryana | oui |  |
| HR 80 | prefix | alphanumeric | Barwala | Haryana | oui |  |
| HR 81 | prefix | alphanumeric | Bawal | Haryana | oui |  |
| HR 82 | prefix | alphanumeric | Kanina | Haryana | oui |  |
| HR 83 | prefix | alphanumeric | Kalayat | Haryana | oui |  |
| HR 84 | prefix | alphanumeric | Charkhi Dadri | Haryana | oui |  |
| HR 85 | prefix | alphanumeric | Ambala Cantt | Haryana | oui |  |
| HR 86 | prefix | alphanumeric | Narnaund | Haryana | oui |  |
| HR 87 | prefix | alphanumeric | Badkhal (Faridabad Ouest) | Haryana | oui |  |
| HR 88 | prefix | alphanumeric | Badhra | Haryana | oui |  |
| HR 89 | prefix | alphanumeric | Badli | Haryana | oui |  |
| HR 90 | prefix | alphanumeric | Uchana | Haryana | oui |  |
| HR 91 | prefix | alphanumeric | Gharaunda | Haryana | oui |  |
| HR 92 | prefix | alphanumeric | Radaur | Haryana | oui |  |
| HR 93 | prefix | alphanumeric | Punhana | Haryana | oui |  |
| HR 94 | prefix | alphanumeric | Kalanwali | Haryana | oui |  |
| HR 95 | prefix | alphanumeric | Sampla | Haryana | oui |  |
| HR 96 | prefix | alphanumeric | Taoru | Haryana | oui |  |
| HR 97 | prefix | alphanumeric | Ladwa | Haryana | oui |  |
| HR 98 | prefix | alphanumeric | Badshahpur (Gurugram Sud) | Haryana | oui |  |
| JH 01 | prefix | alphanumeric | Ranchi | Jharkhand | oui |  |
| JH 02 | prefix | alphanumeric | Hazaribagh | Jharkhand | oui |  |
| JH 03 | prefix | alphanumeric | Daltonganj | Jharkhand | oui |  |
| JH 04 | prefix | alphanumeric | Dumka | Jharkhand | oui |  |
| JH 05 | prefix | alphanumeric | Jamshedpur | Jharkhand | oui |  |
| JH 06 | prefix | alphanumeric | Chaibasa | Jharkhand | oui |  |
| JH 07 | prefix | alphanumeric | Gumla | Jharkhand | oui |  |
| JH 08 | prefix | alphanumeric | Lohardaga | Jharkhand | oui |  |
| JH 09 | prefix | alphanumeric | Bokaro | Jharkhand | oui |  |
| JH 10 | prefix | alphanumeric | Dhanbad | Jharkhand | oui |  |
| JH 11 | prefix | alphanumeric | Giridih | Jharkhand | oui |  |
| JH 12 | prefix | alphanumeric | Koderma | Jharkhand | oui |  |
| JH 13 | prefix | alphanumeric | Chatra | Jharkhand | oui |  |
| JH 14 | prefix | alphanumeric | Garhwa | Jharkhand | oui |  |
| JH 15 | prefix | alphanumeric | Deoghar | Jharkhand | oui |  |
| JH 16 | prefix | alphanumeric | Pakur | Jharkhand | oui |  |
| JH 17 | prefix | alphanumeric | Godda | Jharkhand | oui |  |
| JH 18 | prefix | alphanumeric | Sahibganj | Jharkhand | oui |  |
| JH 19 | prefix | alphanumeric | Latehar | Jharkhand | oui |  |
| JH 20 | prefix | alphanumeric | Simdega | Jharkhand | oui |  |
| JH 21 | prefix | alphanumeric | Jamtara | Jharkhand | oui |  |
| JH 22 | prefix | alphanumeric | Seraikela Kharsawan | Jharkhand | oui |  |
| JH 23 | prefix | alphanumeric | Khunti | Jharkhand | oui |  |
| JH 24 | prefix | alphanumeric | Ramgarh | Jharkhand | oui |  |
| JK 01 | prefix | alphanumeric | Srinagar | Jammu-et-Cachemire | oui | Le Jammu-et-Cachemire est administré par l'Inde en tant que territoire de l'Union ; le Pakistan et la Chine revendiquent des parties du territoire. |
| JK 02 | prefix | alphanumeric | Jammu | Jammu-et-Cachemire | oui | Le Jammu-et-Cachemire est administré par l'Inde en tant que territoire de l'Union ; le Pakistan et la Chine revendiquent des parties du territoire. |
| JK 03 | prefix | alphanumeric | Anantnag | Jammu-et-Cachemire | oui | Le Jammu-et-Cachemire est administré par l'Inde en tant que territoire de l'Union ; le Pakistan et la Chine revendiquent des parties du territoire. |
| JK 04 | prefix | alphanumeric | Budgam | Jammu-et-Cachemire | oui | Le Jammu-et-Cachemire est administré par l'Inde en tant que territoire de l'Union ; le Pakistan et la Chine revendiquent des parties du territoire. |
| JK 05 | prefix | alphanumeric | Baramulla | Jammu-et-Cachemire | oui | Le Jammu-et-Cachemire est administré par l'Inde en tant que territoire de l'Union ; le Pakistan et la Chine revendiquent des parties du territoire. |
| JK 06 | prefix | alphanumeric | Doda | Jammu-et-Cachemire | oui | Le Jammu-et-Cachemire est administré par l'Inde en tant que territoire de l'Union ; le Pakistan et la Chine revendiquent des parties du territoire. |
| JK 07 | prefix | alphanumeric | Kargil | Jammu-et-Cachemire | non | Historique jusqu'à la création du territoire de l'Union du Ladakh ; successeur LA 01. Le Jammu-et-Cachemire est administré par l'Inde en tant que territoire de l'Union ; le Pakistan et la Chine revendiquent des parties du territoire. |
| JK 08 | prefix | alphanumeric | Lakhanpur, Kathua | Jammu-et-Cachemire | oui | Le Jammu-et-Cachemire est administré par l'Inde en tant que territoire de l'Union ; le Pakistan et la Chine revendiquent des parties du territoire. |
| JK 09 | prefix | alphanumeric | Kupwara | Jammu-et-Cachemire | oui | Le Jammu-et-Cachemire est administré par l'Inde en tant que territoire de l'Union ; le Pakistan et la Chine revendiquent des parties du territoire. |
| JK 10 | prefix | alphanumeric | Leh | Jammu-et-Cachemire | non | Historique jusqu'à la création du territoire de l'Union du Ladakh ; successeur LA 02. Le Jammu-et-Cachemire est administré par l'Inde en tant que territoire de l'Union ; le Pakistan et la Chine revendiquent des parties du territoire. |
| JK 11 | prefix | alphanumeric | Rajouri | Jammu-et-Cachemire | oui | Le Jammu-et-Cachemire est administré par l'Inde en tant que territoire de l'Union ; le Pakistan et la Chine revendiquent des parties du territoire. |
| JK 12 | prefix | alphanumeric | Poonch | Jammu-et-Cachemire | oui | Le Jammu-et-Cachemire est administré par l'Inde en tant que territoire de l'Union ; le Pakistan et la Chine revendiquent des parties du territoire. |
| JK 13 | prefix | alphanumeric | Pulwama | Jammu-et-Cachemire | oui | Le Jammu-et-Cachemire est administré par l'Inde en tant que territoire de l'Union ; le Pakistan et la Chine revendiquent des parties du territoire. |
| JK 14 | prefix | alphanumeric | Udhampur | Jammu-et-Cachemire | oui | Le Jammu-et-Cachemire est administré par l'Inde en tant que territoire de l'Union ; le Pakistan et la Chine revendiquent des parties du territoire. |
| JK 15 | prefix | alphanumeric | Bandipora | Jammu-et-Cachemire | oui | Le Jammu-et-Cachemire est administré par l'Inde en tant que territoire de l'Union ; le Pakistan et la Chine revendiquent des parties du territoire. |
| JK 16 | prefix | alphanumeric | Ganderbal | Jammu-et-Cachemire | oui | Le Jammu-et-Cachemire est administré par l'Inde en tant que territoire de l'Union ; le Pakistan et la Chine revendiquent des parties du territoire. |
| JK 17 | prefix | alphanumeric | Kishtwar | Jammu-et-Cachemire | oui | Le Jammu-et-Cachemire est administré par l'Inde en tant que territoire de l'Union ; le Pakistan et la Chine revendiquent des parties du territoire. |
| JK 18 | prefix | alphanumeric | Kulgam | Jammu-et-Cachemire | oui | Le Jammu-et-Cachemire est administré par l'Inde en tant que territoire de l'Union ; le Pakistan et la Chine revendiquent des parties du territoire. |
| JK 19 | prefix | alphanumeric | Ramban | Jammu-et-Cachemire | oui | Le Jammu-et-Cachemire est administré par l'Inde en tant que territoire de l'Union ; le Pakistan et la Chine revendiquent des parties du territoire. |
| JK 20 | prefix | alphanumeric | Reasi | Jammu-et-Cachemire | oui | Le Jammu-et-Cachemire est administré par l'Inde en tant que territoire de l'Union ; le Pakistan et la Chine revendiquent des parties du territoire. |
| JK 21 | prefix | alphanumeric | Samba | Jammu-et-Cachemire | oui | Le Jammu-et-Cachemire est administré par l'Inde en tant que territoire de l'Union ; le Pakistan et la Chine revendiquent des parties du territoire. |
| JK 22 | prefix | alphanumeric | Shopian | Jammu-et-Cachemire | oui | Le Jammu-et-Cachemire est administré par l'Inde en tant que territoire de l'Union ; le Pakistan et la Chine revendiquent des parties du territoire. |
| KA 01 | prefix | alphanumeric | Bengaluru Centre, HSR Layout (anciennement situé à Koramangala) | Karnataka | oui |  |
| KA 02 | prefix | alphanumeric | Bengaluru Ouest, Rajajinagar | Karnataka | oui |  |
| KA 03 | prefix | alphanumeric | Bengaluru Est, Kasturinagar (anciennement situé à Indiranagar) | Karnataka | oui |  |
| KA 04 | prefix | alphanumeric | Bengaluru Nord, Yeshwantpur | Karnataka | oui |  |
| KA 05 | prefix | alphanumeric | Bengaluru Sud, Jayaprakash Nagara (anciennement situé à Jayanagar) | Karnataka | oui |  |
| KA 06 | prefix | alphanumeric | Tumakuru | Karnataka | oui |  |
| KA 07 | prefix | alphanumeric | Kolar | Karnataka | oui |  |
| KA 08 | prefix | alphanumeric | Kolar (région de KGF) | Karnataka | oui |  |
| KA 10 | prefix | alphanumeric | Chamarajanagar | Karnataka | oui |  |
| KA 11 | prefix | alphanumeric | Mandya | Karnataka | oui |  |
| KA 12 | prefix | alphanumeric | Madikeri | Karnataka | oui |  |
| KA 13 | prefix | alphanumeric | Hassan | Karnataka | oui |  |
| KA 14 | prefix | alphanumeric | Shivamogga | Karnataka | oui |  |
| KA 15 | prefix | alphanumeric | Sagara | Karnataka | oui |  |
| KA 16 | prefix | alphanumeric | Chitradurga | Karnataka | oui |  |
| KA 17 | prefix | alphanumeric | Davanagere | Karnataka | oui |  |
| KA 18 | prefix | alphanumeric | Chikkamagaluru | Karnataka | oui |  |
| KA 19 | prefix | alphanumeric | Mangaluru | Karnataka | oui |  |
| KA 20 | prefix | alphanumeric | Udupi | Karnataka | oui |  |
| KA 21 | prefix | alphanumeric | Puttur | Karnataka | oui |  |
| KA 22 | prefix | alphanumeric | Belagavi | Karnataka | oui |  |
| KA 23 | prefix | alphanumeric | Chikkodi | Karnataka | oui |  |
| KA 24 | prefix | alphanumeric | Bailhongal | Karnataka | oui |  |
| KA 25 | prefix | alphanumeric | Dharwad | Karnataka | oui |  |
| KA 26 | prefix | alphanumeric | Gadag | Karnataka | oui |  |
| KA 27 | prefix | alphanumeric | Haveri | Karnataka | oui |  |
| KA 28 | prefix | alphanumeric | Vijayapura | Karnataka | oui |  |
| KA 29 | prefix | alphanumeric | Bagalkote | Karnataka | oui |  |
| KA 30 | prefix | alphanumeric | Karwar | Karnataka | oui |  |
| KA 31 | prefix | alphanumeric | Sirsi | Karnataka | oui |  |
| KA 32 | prefix | alphanumeric | Kalaburagi | Karnataka | oui |  |
| KA 33 | prefix | alphanumeric | Yadgir | Karnataka | oui |  |
| KA 34 | prefix | alphanumeric | Ballari | Karnataka | oui |  |
| KA 35 | prefix | alphanumeric | Hosapete | Karnataka | oui |  |
| KA 36 | prefix | alphanumeric | Raichur | Karnataka | oui |  |
| KA 37 | prefix | alphanumeric | Koppal | Karnataka | oui |  |
| KA 38 | prefix | alphanumeric | Bidar | Karnataka | oui |  |
| KA 39 | prefix | alphanumeric | Bhalki | Karnataka | oui |  |
| KA 40 | prefix | alphanumeric | Chikkaballapura | Karnataka | oui |  |
| KA 41 | prefix | alphanumeric | Jnana Bharathi (banlieue ouest de Bengaluru) | Karnataka | oui |  |
| KA 42 | prefix | alphanumeric | Ramanagara | Karnataka | oui |  |
| KA 43 | prefix | alphanumeric | Devanahalli | Karnataka | oui |  |
| KA 44 | prefix | alphanumeric | Tiptur | Karnataka | oui |  |
| KA 45 | prefix | alphanumeric | Hunsur | Karnataka | oui |  |
| KA 46 | prefix | alphanumeric | Sakleshpura, district de Hassan | Karnataka | oui |  |
| KA 47 | prefix | alphanumeric | Honnavar, district d'Uttara Kannada | Karnataka | oui |  |
| KA 48 | prefix | alphanumeric | Jamkhandi, district de Bagalkote | Karnataka | oui |  |
| KA 49 | prefix | alphanumeric | Gokak, district de Belagavi | Karnataka | oui |  |
| KA 50 | prefix | alphanumeric | Yelahanka, Bengaluru (banlieue nord de Bengaluru) | Karnataka | oui |  |
| KA 51 | prefix | alphanumeric | Electronic City, Bengaluru (banlieue sud de Bengaluru) | Karnataka | oui |  |
| KA 52 | prefix | alphanumeric | Nelamangala, district de Bengaluru Rural | Karnataka | oui |  |
| KA 53 | prefix | alphanumeric | Krishnarajapuram, Bengaluru (banlieue est de Bengaluru) | Karnataka | oui |  |
| KA 54 | prefix | alphanumeric | Nagamangala, district de Mandya | Karnataka | oui |  |
| KA 55 | prefix | alphanumeric | Mysuru Est | Karnataka | oui |  |
| KA 56 | prefix | alphanumeric | Basavakalyan, district de Bidar | Karnataka | oui |  |
| KA 57 | prefix | alphanumeric | Shantinagara, bus de la KSRTC et de la BMTC | Karnataka | oui |  |
| KA 59 | prefix | alphanumeric | Chandapura, district de Bengaluru Urban | Karnataka | oui |  |
| KA 63 | prefix | alphanumeric | Dharwad Est | Karnataka | oui |  |
| KA 64 | prefix | alphanumeric | Madhugiri, district de Tumkur | Karnataka | oui |  |
| KA 65 | prefix | alphanumeric | Dandeli, district d'Uttara Kannada | Karnataka | oui |  |
| KA 66 | prefix | alphanumeric | Tarikere, district de Chikkamagaluru | Karnataka | oui |  |
| KA 67 | prefix | alphanumeric | Chintamani, district de Chikkaballapura | Karnataka | oui |  |
| KA 68 | prefix | alphanumeric | Ranebennur, district de Haveri | Karnataka | oui |  |
| KA 69 | prefix | alphanumeric | Ramdurg, district de Belagavi | Karnataka | oui |  |
| KA 70 | prefix | alphanumeric | Bantwal, district de Dakshina Kannada | Karnataka | oui |  |
| KA 71 | prefix | alphanumeric | Athani, district de Belagavi | Karnataka | oui |  |
| KL 01 | prefix | alphanumeric | Thiruvananthapuram | Kerala | oui |  |
| KL 02 | prefix | alphanumeric | Kollam | Kerala | oui |  |
| KL 03 | prefix | alphanumeric | Pathanamthitta | Kerala | oui |  |
| KL 04 | prefix | alphanumeric | Alappuzha | Kerala | oui |  |
| KL 05 | prefix | alphanumeric | Kottayam | Kerala | oui |  |
| KL 06 | prefix | alphanumeric | Idukki | Kerala | oui |  |
| KL 07 | prefix | alphanumeric | Kochi, district d'Ernakulam | Kerala | oui |  |
| KL 08 | prefix | alphanumeric | Thrissur | Kerala | oui |  |
| KL 09 | prefix | alphanumeric | Palakkad | Kerala | oui |  |
| KL 10 | prefix | alphanumeric | Malappuram (partie des taluks d'Ernad, de Perintalmanna et de Tirur) | Kerala | oui |  |
| KL 11 | prefix | alphanumeric | Kozhikode | Kerala | oui |  |
| KL 12 | prefix | alphanumeric | Kalpetta, district de Wayanad | Kerala | oui |  |
| KL 13 | prefix | alphanumeric | Kannur | Kerala | oui |  |
| KL 14 | prefix | alphanumeric | Kasaragod | Kerala | oui |  |
| KL 16 | prefix | alphanumeric | Attingal, district de Thiruvananthapuram | Kerala | oui |  |
| KL 17 | prefix | alphanumeric | Muvattupuzha, district d'Ernakulam | Kerala | oui |  |
| KL 18 | prefix | alphanumeric | Vadakara, district de Kozhikode | Kerala | oui |  |
| KL 19 | prefix | alphanumeric | Parassala, district de Thiruvananthapuram | Kerala | oui |  |
| KL 20 | prefix | alphanumeric | Neyyattinkara, district de Thiruvananthapuram | Kerala | oui |  |
| KL 21 | prefix | alphanumeric | Nedumangad, district de Thiruvananthapuram | Kerala | oui |  |
| KL 22 | prefix | alphanumeric | Kazhakkoottam, Thiruvananthapuram | Kerala | oui |  |
| KL 23 | prefix | alphanumeric | Karunagappalli, district de Kollam | Kerala | oui |  |
| KL 24 | prefix | alphanumeric | Kottarakkara, district de Kollam | Kerala | oui |  |
| KL 25 | prefix | alphanumeric | Punalur, district de Kollam | Kerala | oui |  |
| KL 26 | prefix | alphanumeric | Adoor, district de Pathanamthitta | Kerala | oui |  |
| KL 27 | prefix | alphanumeric | Tiruvalla, district de Pathanamthitta | Kerala | oui |  |
| KL 28 | prefix | alphanumeric | Mallappally, district de Pathanamthitta | Kerala | oui |  |
| KL 29 | prefix | alphanumeric | Kayamkulam, district d'Alappuzha | Kerala | oui |  |
| KL 30 | prefix | alphanumeric | Chengannur, district d'Alappuzha | Kerala | oui |  |
| KL 31 | prefix | alphanumeric | Mavelikkara, district d'Alappuzha | Kerala | oui |  |
| KL 32 | prefix | alphanumeric | Cherthala, district d'Alappuzha | Kerala | oui |  |
| KL 33 | prefix | alphanumeric | Changanassery, district de Kottayam | Kerala | oui |  |
| KL 34 | prefix | alphanumeric | Kanjirapalli, district de Kottayam | Kerala | oui |  |
| KL 35 | prefix | alphanumeric | Pala, district de Kottayam | Kerala | oui |  |
| KL 36 | prefix | alphanumeric | Vaikom, district de Kottayam | Kerala | oui |  |
| KL 37 | prefix | alphanumeric | Vandiperiyar, district d'Idukki | Kerala | oui |  |
| KL 38 | prefix | alphanumeric | Thodupuzha, district d'Idukki | Kerala | oui |  |
| KL 39 | prefix | alphanumeric | Thripunithura, district d'Ernakulam | Kerala | oui |  |
| KL 40 | prefix | alphanumeric | Perumbavoor, district d'Ernakulam | Kerala | oui |  |
| KL 41 | prefix | alphanumeric | Aluva, district d'Ernakulam | Kerala | oui |  |
| KL 42 | prefix | alphanumeric | North Paravur, district d'Ernakulam | Kerala | oui |  |
| KL 43 | prefix | alphanumeric | Fort Kochi et Mattancherry, district d'Ernakulam | Kerala | oui |  |
| KL 44 | prefix | alphanumeric | Kothamangalam, district d'Ernakulam | Kerala | oui |  |
| KL 45 | prefix | alphanumeric | Irinjalakuda, district de Thrissur | Kerala | oui |  |
| KL 46 | prefix | alphanumeric | Guruvayur, district de Thrissur | Kerala | oui |  |
| KL 47 | prefix | alphanumeric | Kodungallur, district de Thrissur | Kerala | oui |  |
| KL 48 | prefix | alphanumeric | Wadakkancherry, district de Thrissur | Kerala | oui |  |
| KL 49 | prefix | alphanumeric | Alathur, district de Palakkad | Kerala | oui |  |
| KL 50 | prefix | alphanumeric | Mannarkkad, district de Palakkad | Kerala | oui |  |
| KL 51 | prefix | alphanumeric | Ottapalam, district de Palakkad | Kerala | oui |  |
| KL 52 | prefix | alphanumeric | Pattambi, district de Palakkad | Kerala | oui |  |
| KL 53 | prefix | alphanumeric | Perinthalmanna, district de Malappuram | Kerala | oui |  |
| KL 54 | prefix | alphanumeric | Ponnani, district de Malappuram | Kerala | oui |  |
| KL 55 | prefix | alphanumeric | Tirur, district de Malappuram | Kerala | oui |  |
| KL 56 | prefix | alphanumeric | Koyilandy, district de Kozhikode | Kerala | oui |  |
| KL 57 | prefix | alphanumeric | Koduvally, district de Kozhikode | Kerala | oui |  |
| KL 58 | prefix | alphanumeric | Thalassery, district de Kannur | Kerala | oui |  |
| KL 59 | prefix | alphanumeric | Taliparamba, district de Kannur | Kerala | oui |  |
| KL 60 | prefix | alphanumeric | Kanhangad, district de Kasargod | Kerala | oui |  |
| KL 61 | prefix | alphanumeric | Kunnathur, district de Kollam | Kerala | oui |  |
| KL 62 | prefix | alphanumeric | Ranni, district de Pathanamthitta | Kerala | oui |  |
| KL 63 | prefix | alphanumeric | Angamaly, district d'Ernakulam | Kerala | oui |  |
| KL 64 | prefix | alphanumeric | Chalakkudy, district de Thrissur | Kerala | oui |  |
| KL 65 | prefix | alphanumeric | Tirurangadi, district de Malappuram | Kerala | oui |  |
| KL 66 | prefix | alphanumeric | Kuttanad, district d'Alappuzha | Kerala | oui |  |
| KL 67 | prefix | alphanumeric | Uzhavoor, district de Kottayam | Kerala | oui |  |
| KL 68 | prefix | alphanumeric | Devikulam, district d'Idukki | Kerala | oui |  |
| KL 69 | prefix | alphanumeric | Udumbanchola, district d'Idukki | Kerala | oui |  |
| KL 70 | prefix | alphanumeric | Chittur, district de Palakkad | Kerala | oui |  |
| KL 71 | prefix | alphanumeric | Nilambur, district de Malappuram | Kerala | oui |  |
| KL 72 | prefix | alphanumeric | Mananthavady, district de Wayanad | Kerala | oui |  |
| KL 73 | prefix | alphanumeric | Sulthan Bathery, district de Wayanad | Kerala | oui |  |
| KL 74 | prefix | alphanumeric | Kattakada, district de Thiruvananthapuram | Kerala | oui |  |
| KL 75 | prefix | alphanumeric | Thriprayar, district de Thrissur | Kerala | oui |  |
| KL 76 | prefix | alphanumeric | Nanmanda, district de Kozhikode | Kerala | oui |  |
| KL 77 | prefix | alphanumeric | Perambra, district de Kozhikode | Kerala | oui |  |
| KL 78 | prefix | alphanumeric | Iritty, district de Kannur | Kerala | oui |  |
| KL 79 | prefix | alphanumeric | Vellarikundu, district de Kasargod | Kerala | oui |  |
| KL 80 | prefix | alphanumeric | Pathanapuram, district de Kollam | Kerala | oui |  |
| KL 81 | prefix | alphanumeric | Varkala, district de Thiruvananthapuram | Kerala | oui |  |
| KL 82 | prefix | alphanumeric | Chadayamangalam, district de Kollam | Kerala | oui |  |
| KL 83 | prefix | alphanumeric | Konni, district de Pathanamthitta | Kerala | oui |  |
| KL 84 | prefix | alphanumeric | Kondotty, district de Malappuram | Kerala | oui |  |
| KL 85 | prefix | alphanumeric | Ramanattukara-Feroke, district de Kozhikode | Kerala | oui |  |
| KL 86 | prefix | alphanumeric | Payyannur, district de Kannur | Kerala | oui |  |
| LA 01 | prefix | alphanumeric | Kargil, Padum et Dras | Ladakh | oui | Auparavant JK 07 pour Kargil. Le Ladakh est administré par l'Inde en tant que territoire de l'Union ; le Pakistan et la Chine revendiquent des parties du territoire. |
| LA 02 | prefix | alphanumeric | Leh, Nyoma, Diskit et Khalatse | Ladakh | oui | Auparavant JK 10 pour Leh. Le Ladakh est administré par l'Inde en tant que territoire de l'Union ; le Pakistan et la Chine revendiquent des parties du territoire. |
| LD 01 | prefix | alphanumeric | Kavaratti | Lakshadweep | oui |  |
| LD 02 | prefix | alphanumeric | Agatti | Lakshadweep | oui |  |
| LD 03 | prefix | alphanumeric | Amini | Lakshadweep | oui |  |
| LD 04 | prefix | alphanumeric | Androth | Lakshadweep | oui |  |
| LD 05 | prefix | alphanumeric | Kadmat | Lakshadweep | oui |  |
| LD 06 | prefix | alphanumeric | Kiltan | Lakshadweep | oui |  |
| LD 07 | prefix | alphanumeric | Kalpeni | Lakshadweep | oui |  |
| LD 08 | prefix | alphanumeric | Kalpeni | Lakshadweep | oui |  |
| LD 09 | prefix | alphanumeric | Minicoy | Lakshadweep | oui |  |
| MH 01 | prefix | alphanumeric | Mumbai Centre (Tardeo) | Maharashtra | oui |  |
| MH 02 | prefix | alphanumeric | Mumbai Ouest (Andheri) | Maharashtra | oui |  |
| MH 03 | prefix | alphanumeric | Mumbai Est (Wadala) | Maharashtra | oui |  |
| MH 04 | prefix | alphanumeric | Thane | Maharashtra | oui |  |
| MH 05 | prefix | alphanumeric | Kalyan | Maharashtra | oui |  |
| MH 06 | prefix | alphanumeric | Raigad | Maharashtra | oui |  |
| MH 07 | prefix | alphanumeric | Sindhudurg | Maharashtra | oui |  |
| MH 08 | prefix | alphanumeric | Ratnagiri | Maharashtra | oui |  |
| MH 09 | prefix | alphanumeric | Kolhapur | Maharashtra | oui |  |
| MH 10 | prefix | alphanumeric | Sangli | Maharashtra | oui |  |
| MH 11 | prefix | alphanumeric | Satara | Maharashtra | oui |  |
| MH 12 | prefix | alphanumeric | Pune | Maharashtra | oui | Série épuisée ; MH 61 a été attribué pour la même circonscription. |
| MH 13 | prefix | alphanumeric | Solapur | Maharashtra | oui |  |
| MH 14 | prefix | alphanumeric | Pimpri-Chinchwad | Maharashtra | oui |  |
| MH 15 | prefix | alphanumeric | Nashik | Maharashtra | oui |  |
| MH 16 | prefix | alphanumeric | Ahmednagar | Maharashtra | oui |  |
| MH 17 | prefix | alphanumeric | Shrirampur | Maharashtra | oui |  |
| MH 18 | prefix | alphanumeric | Dhule | Maharashtra | oui |  |
| MH 19 | prefix | alphanumeric | Jalgaon | Maharashtra | oui |  |
| MH 20 | prefix | alphanumeric | Chhatrapati Sambhajinagar | Maharashtra | oui |  |
| MH 21 | prefix | alphanumeric | Jalna | Maharashtra | oui |  |
| MH 22 | prefix | alphanumeric | Parbhani | Maharashtra | oui |  |
| MH 23 | prefix | alphanumeric | Beed | Maharashtra | oui |  |
| MH 24 | prefix | alphanumeric | Latur | Maharashtra | oui |  |
| MH 25 | prefix | alphanumeric | Dharashiv | Maharashtra | oui |  |
| MH 26 | prefix | alphanumeric | Nanded | Maharashtra | oui |  |
| MH 27 | prefix | alphanumeric | Amravati | Maharashtra | oui |  |
| MH 28 | prefix | alphanumeric | Buldhana | Maharashtra | oui |  |
| MH 29 | prefix | alphanumeric | Yavatmal | Maharashtra | oui |  |
| MH 30 | prefix | alphanumeric | Akola | Maharashtra | oui |  |
| MH 31 | prefix | alphanumeric | Nagpur Ouest | Maharashtra | oui |  |
| MH 32 | prefix | alphanumeric | Wardha | Maharashtra | oui |  |
| MH 33 | prefix | alphanumeric | Gadchiroli | Maharashtra | oui |  |
| MH 34 | prefix | alphanumeric | Chandrapur | Maharashtra | oui |  |
| MH 35 | prefix | alphanumeric | Gondia | Maharashtra | oui |  |
| MH 36 | prefix | alphanumeric | Bhandara | Maharashtra | oui |  |
| MH 37 | prefix | alphanumeric | Washim | Maharashtra | oui |  |
| MH 38 | prefix | alphanumeric | Hingoli | Maharashtra | oui |  |
| MH 39 | prefix | alphanumeric | Nandurbar | Maharashtra | oui |  |
| MH 40 | prefix | alphanumeric | Nagpur rural | Maharashtra | oui |  |
| MH 41 | prefix | alphanumeric | Malegaon | Maharashtra | oui |  |
| MH 42 | prefix | alphanumeric | Baramati | Maharashtra | oui |  |
| MH 43 | prefix | alphanumeric | Navi Mumbai | Maharashtra | oui |  |
| MH 44 | prefix | alphanumeric | Ambajogai | Maharashtra | oui |  |
| MH 45 | prefix | alphanumeric | Akluj | Maharashtra | oui |  |
| MH 46 | prefix | alphanumeric | Panvel | Maharashtra | oui |  |
| MH 47 | prefix | alphanumeric | Mumbai Nord (Borivali) | Maharashtra | oui |  |
| MH 48 | prefix | alphanumeric | Vasai | Maharashtra | oui |  |
| MH 49 | prefix | alphanumeric | Nagpur Est | Maharashtra | oui |  |
| MH 50 | prefix | alphanumeric | Karad | Maharashtra | oui |  |
| MH 51 | prefix | alphanumeric | Ichalkaranji | Maharashtra | oui |  |
| MH 52 | prefix | alphanumeric | Chalisgaon | Maharashtra | oui |  |
| MH 53 | prefix | alphanumeric | Phaltan | Maharashtra | oui |  |
| MH 54 | prefix | alphanumeric | Bhadgaon | Maharashtra | oui |  |
| MH 55 | prefix | alphanumeric | Udgir | Maharashtra | oui |  |
| MH 56 | prefix | alphanumeric | Khamgaon | Maharashtra | oui |  |
| MH 57 | prefix | alphanumeric | Vaijapur | Maharashtra | oui |  |
| MH 58 | prefix | alphanumeric | Mira-Bhayandar | Maharashtra | oui |  |
| MH 59 | prefix | alphanumeric | Jat | Maharashtra | oui |  |
| MH 60 | prefix | alphanumeric | Palghar | Maharashtra | oui |  |
| MH 61 | prefix | alphanumeric | Pune (nouveau) | Maharashtra | oui |  |
| ML 04 | prefix | alphanumeric | Jowai | Meghalaya | oui |  |
| ML 05 | prefix | alphanumeric | Shillong | Meghalaya | oui |  |
| ML 06 | prefix | alphanumeric | Nongstoin | Meghalaya | oui |  |
| ML 07 | prefix | alphanumeric | William Nagar | Meghalaya | oui |  |
| ML 08 | prefix | alphanumeric | Tura | Meghalaya | oui |  |
| ML 09 | prefix | alphanumeric | Baghmara | Meghalaya | oui |  |
| ML 10 | prefix | alphanumeric | Nongpoh | Meghalaya | oui |  |
| ML 11 | prefix | alphanumeric | Khliehriat | Meghalaya | oui | East Jaintia Hills. Absent de la liste de Wikipédia en anglais ; trafficchallan renvoie à megtransport.gov.in, vehiclesdb à une source administrative. |
| MN 01 | prefix | alphanumeric | Imphal Ouest | Manipur | oui |  |
| MN 02 | prefix | alphanumeric | Churachandpur | Manipur | oui |  |
| MN 03 | prefix | alphanumeric | Kangpokpi | Manipur | oui |  |
| MN 04 | prefix | alphanumeric | Thoubal | Manipur | oui |  |
| MN 05 | prefix | alphanumeric | Bishnupur | Manipur | oui |  |
| MN 06 | prefix | alphanumeric | Imphal Est | Manipur | oui |  |
| MN 07 | prefix | alphanumeric | Ukhrul | Manipur | oui |  |
| MN 08 | prefix | alphanumeric | Senapati | Manipur | oui |  |
| MP 04 | prefix | alphanumeric | Bhopal | Madhya Pradesh | oui |  |
| MP 05 | prefix | alphanumeric | Hoshangabad | Madhya Pradesh | oui |  |
| MP 06 | prefix | alphanumeric | Morena | Madhya Pradesh | oui |  |
| MP 07 | prefix | alphanumeric | Gwalior | Madhya Pradesh | oui |  |
| MP 08 | prefix | alphanumeric | Guna | Madhya Pradesh | oui |  |
| MP 09 | prefix | alphanumeric | Indore | Madhya Pradesh | oui |  |
| MP 10 | prefix | alphanumeric | Khargone | Madhya Pradesh | oui |  |
| MP 11 | prefix | alphanumeric | Dhar | Madhya Pradesh | oui |  |
| MP 12 | prefix | alphanumeric | Khandwa | Madhya Pradesh | oui |  |
| MP 13 | prefix | alphanumeric | Ujjain | Madhya Pradesh | oui |  |
| MP 14 | prefix | alphanumeric | Mandsaur | Madhya Pradesh | oui |  |
| MP 15 | prefix | alphanumeric | Sagar | Madhya Pradesh | oui |  |
| MP 16 | prefix | alphanumeric | Chhatarpur | Madhya Pradesh | oui |  |
| MP 17 | prefix | alphanumeric | Rewa | Madhya Pradesh | oui |  |
| MP 18 | prefix | alphanumeric | Shahdol | Madhya Pradesh | oui |  |
| MP 19 | prefix | alphanumeric | Satna | Madhya Pradesh | oui |  |
| MP 20 | prefix | alphanumeric | Jabalpur | Madhya Pradesh | oui |  |
| MP 21 | prefix | alphanumeric | Katni | Madhya Pradesh | oui |  |
| MP 22 | prefix | alphanumeric | Seoni | Madhya Pradesh | oui |  |
| MP 28 | prefix | alphanumeric | Chhindwara | Madhya Pradesh | oui |  |
| MP 30 | prefix | alphanumeric | Bhind | Madhya Pradesh | oui |  |
| MP 31 | prefix | alphanumeric | Sheopur | Madhya Pradesh | oui |  |
| MP 32 | prefix | alphanumeric | Datia | Madhya Pradesh | oui |  |
| MP 33 | prefix | alphanumeric | Shivpuri | Madhya Pradesh | oui |  |
| MP 34 | prefix | alphanumeric | Damoh | Madhya Pradesh | oui |  |
| MP 35 | prefix | alphanumeric | Panna | Madhya Pradesh | oui |  |
| MP 36 | prefix | alphanumeric | Tikamgarh | Madhya Pradesh | oui |  |
| MP 37 | prefix | alphanumeric | Sehore | Madhya Pradesh | oui |  |
| MP 38 | prefix | alphanumeric | Raisen | Madhya Pradesh | oui |  |
| MP 39 | prefix | alphanumeric | Rajgarh | Madhya Pradesh | oui |  |
| MP 40 | prefix | alphanumeric | Vidisha | Madhya Pradesh | oui |  |
| MP 41 | prefix | alphanumeric | Dewas | Madhya Pradesh | oui |  |
| MP 42 | prefix | alphanumeric | Shajapur | Madhya Pradesh | oui |  |
| MP 43 | prefix | alphanumeric | Ratlam | Madhya Pradesh | oui |  |
| MP 44 | prefix | alphanumeric | Neemuch | Madhya Pradesh | oui |  |
| MP 45 | prefix | alphanumeric | Jhabua | Madhya Pradesh | oui |  |
| MP 46 | prefix | alphanumeric | Barwani | Madhya Pradesh | oui |  |
| MP 47 | prefix | alphanumeric | Harda | Madhya Pradesh | oui |  |
| MP 48 | prefix | alphanumeric | Betul | Madhya Pradesh | oui |  |
| MP 49 | prefix | alphanumeric | Narsinghpur | Madhya Pradesh | oui |  |
| MP 50 | prefix | alphanumeric | Balaghat | Madhya Pradesh | oui |  |
| MP 51 | prefix | alphanumeric | Mandla | Madhya Pradesh | oui |  |
| MP 52 | prefix | alphanumeric | Dindori | Madhya Pradesh | oui |  |
| MP 53 | prefix | alphanumeric | Sidhi | Madhya Pradesh | oui |  |
| MP 54 | prefix | alphanumeric | Umaria | Madhya Pradesh | oui |  |
| MP 65 | prefix | alphanumeric | Anuppur | Madhya Pradesh | oui |  |
| MP 66 | prefix | alphanumeric | Singrauli | Madhya Pradesh | oui |  |
| MP 67 | prefix | alphanumeric | Ashoknagar | Madhya Pradesh | oui |  |
| MP 68 | prefix | alphanumeric | Burhanpur | Madhya Pradesh | oui |  |
| MP 69 | prefix | alphanumeric | Alirajpur | Madhya Pradesh | oui |  |
| MP 70 | prefix | alphanumeric | Agar | Madhya Pradesh | oui |  |
| MP 71 | prefix | alphanumeric | Niwari | Madhya Pradesh | oui |  |
| MP 73 | prefix | alphanumeric | Maihar | Madhya Pradesh | oui |  |
| MP 74 | prefix | alphanumeric | Pandhurna | Madhya Pradesh | oui |  |
| MP 79 | prefix | alphanumeric | Mauganj | Madhya Pradesh | oui |  |
| MZ 01 | prefix | alphanumeric | Aizawl | Mizoram | oui |  |
| MZ 02 | prefix | alphanumeric | Lunglei | Mizoram | oui |  |
| MZ 03 | prefix | alphanumeric | Saiha | Mizoram | oui |  |
| MZ 04 | prefix | alphanumeric | Champhai | Mizoram | oui |  |
| MZ 05 | prefix | alphanumeric | Kolasib | Mizoram | oui |  |
| MZ 06 | prefix | alphanumeric | Serchhip | Mizoram | oui |  |
| MZ 07 | prefix | alphanumeric | Lawngtlai | Mizoram | oui |  |
| MZ 08 | prefix | alphanumeric | Mamit | Mizoram | oui |  |
| NL 01 | prefix | alphanumeric | Kohima | Nagaland | oui |  |
| NL 02 | prefix | alphanumeric | District de Mokokchung | Nagaland | oui |  |
| NL 03 | prefix | alphanumeric | District de Tuensang | Nagaland | oui |  |
| NL 04 | prefix | alphanumeric | District de Mon | Nagaland | oui |  |
| NL 05 | prefix | alphanumeric | District de Wokha | Nagaland | oui |  |
| NL 06 | prefix | alphanumeric | District de Zünheboto | Nagaland | oui |  |
| NL 07 | prefix | alphanumeric | District de Chümoukedima, district de Dimapur, district de Niuland | Nagaland | oui |  |
| NL 08 | prefix | alphanumeric | District de Phek | Nagaland | oui |  |
| OD 01 | prefix | alphanumeric | Balasore | Odisha | oui |  |
| OD 02 | prefix | alphanumeric | Bhubaneswar | Odisha | oui |  |
| OD 03 | prefix | alphanumeric | Bolangir | Odisha | oui |  |
| OD 04 | prefix | alphanumeric | Chandikhol | Odisha | oui |  |
| OD 05 | prefix | alphanumeric | Cuttack | Odisha | oui |  |
| OD 06 | prefix | alphanumeric | Dhenkanal | Odisha | oui |  |
| OD 07 | prefix | alphanumeric | Chatrapur | Odisha | oui |  |
| OD 08 | prefix | alphanumeric | Bhawanipatna | Odisha | oui |  |
| OD 09 | prefix | alphanumeric | Keonjhar | Odisha | oui |  |
| OD 10 | prefix | alphanumeric | Koraput | Odisha | oui |  |
| OD 11 | prefix | alphanumeric | Baripada | Odisha | oui |  |
| OD 12 | prefix | alphanumeric | Phulbani | Odisha | oui |  |
| OD 13 | prefix | alphanumeric | Puri | Odisha | oui |  |
| OD 14 | prefix | alphanumeric | Rourkela | Odisha | oui |  |
| OD 15 | prefix | alphanumeric | Sambalpur | Odisha | oui |  |
| OD 16 | prefix | alphanumeric | Sundargarh | Odisha | oui |  |
| OD 17 | prefix | alphanumeric | Bargarh | Odisha | oui |  |
| OD 18 | prefix | alphanumeric | Rayagada | Odisha | oui |  |
| OD 19 | prefix | alphanumeric | Angul | Odisha | oui |  |
| OD 20 | prefix | alphanumeric | Paralakhemundi | Odisha | oui |  |
| OD 21 | prefix | alphanumeric | Jagatsinghpur | Odisha | oui |  |
| OD 22 | prefix | alphanumeric | Bhadrak | Odisha | oui |  |
| OD 23 | prefix | alphanumeric | Jharsuguda | Odisha | oui |  |
| OD 24 | prefix | alphanumeric | Nabarangpur | Odisha | oui |  |
| OD 25 | prefix | alphanumeric | Nayagarh | Odisha | oui |  |
| OD 26 | prefix | alphanumeric | Nuapada | Odisha | oui |  |
| OD 27 | prefix | alphanumeric | Boudh | Odisha | oui |  |
| OD 28 | prefix | alphanumeric | Debagarh | Odisha | oui |  |
| OD 29 | prefix | alphanumeric | Kendrapara | Odisha | oui |  |
| OD 30 | prefix | alphanumeric | Malkangiri | Odisha | oui |  |
| OD 31 | prefix | alphanumeric | Subarnapur | Odisha | oui |  |
| OD 32 | prefix | alphanumeric | Bhanjanagar | Odisha | oui |  |
| OD 33 | prefix | alphanumeric | Bhubaneswar-II | Odisha | oui |  |
| OD 34 | prefix | alphanumeric | Jajpur | Odisha | oui |  |
| OD 35 | prefix | alphanumeric | Talcher | Odisha | oui |  |
| OR 01 | prefix | alphanumeric | Balasore | Odisha | non | Historique jusqu'au 31 août 2012 ; le numéro de bureau est resté le même lors du passage de OR à OD. |
| OR 02 | prefix | alphanumeric | Bhubaneswar | Odisha | non | Historique jusqu'au 31 août 2012 ; le numéro de bureau est resté le même lors du passage de OR à OD. |
| OR 03 | prefix | alphanumeric | Bolangir | Odisha | non | Historique jusqu'au 31 août 2012 ; le numéro de bureau est resté le même lors du passage de OR à OD. |
| OR 04 | prefix | alphanumeric | Chandikhol | Odisha | non | Historique jusqu'au 31 août 2012 ; le numéro de bureau est resté le même lors du passage de OR à OD. |
| OR 05 | prefix | alphanumeric | Cuttack | Odisha | non | Historique jusqu'au 31 août 2012 ; le numéro de bureau est resté le même lors du passage de OR à OD. |
| OR 06 | prefix | alphanumeric | Dhenkanal | Odisha | non | Historique jusqu'au 31 août 2012 ; le numéro de bureau est resté le même lors du passage de OR à OD. |
| OR 07 | prefix | alphanumeric | Chatrapur | Odisha | non | Historique jusqu'au 31 août 2012 ; le numéro de bureau est resté le même lors du passage de OR à OD. |
| OR 08 | prefix | alphanumeric | Bhawanipatna | Odisha | non | Historique jusqu'au 31 août 2012 ; le numéro de bureau est resté le même lors du passage de OR à OD. |
| OR 09 | prefix | alphanumeric | Keonjhar | Odisha | non | Historique jusqu'au 31 août 2012 ; le numéro de bureau est resté le même lors du passage de OR à OD. |
| OR 10 | prefix | alphanumeric | Koraput | Odisha | non | Historique jusqu'au 31 août 2012 ; le numéro de bureau est resté le même lors du passage de OR à OD. |
| OR 11 | prefix | alphanumeric | Baripada | Odisha | non | Historique jusqu'au 31 août 2012 ; le numéro de bureau est resté le même lors du passage de OR à OD. |
| OR 12 | prefix | alphanumeric | Phulbani | Odisha | non | Historique jusqu'au 31 août 2012 ; le numéro de bureau est resté le même lors du passage de OR à OD. |
| OR 13 | prefix | alphanumeric | Puri | Odisha | non | Historique jusqu'au 31 août 2012 ; le numéro de bureau est resté le même lors du passage de OR à OD. |
| OR 14 | prefix | alphanumeric | Rourkela | Odisha | non | Historique jusqu'au 31 août 2012 ; le numéro de bureau est resté le même lors du passage de OR à OD. |
| OR 15 | prefix | alphanumeric | Sambalpur | Odisha | non | Historique jusqu'au 31 août 2012 ; le numéro de bureau est resté le même lors du passage de OR à OD. |
| OR 16 | prefix | alphanumeric | Sundargarh | Odisha | non | Historique jusqu'au 31 août 2012 ; le numéro de bureau est resté le même lors du passage de OR à OD. |
| OR 17 | prefix | alphanumeric | Bargarh | Odisha | non | Historique jusqu'au 31 août 2012 ; le numéro de bureau est resté le même lors du passage de OR à OD. |
| OR 18 | prefix | alphanumeric | Rayagada | Odisha | non | Historique jusqu'au 31 août 2012 ; le numéro de bureau est resté le même lors du passage de OR à OD. |
| OR 19 | prefix | alphanumeric | Angul | Odisha | non | Historique jusqu'au 31 août 2012 ; le numéro de bureau est resté le même lors du passage de OR à OD. |
| OR 20 | prefix | alphanumeric | Paralakhemundi | Odisha | non | Historique jusqu'au 31 août 2012 ; le numéro de bureau est resté le même lors du passage de OR à OD. |
| OR 21 | prefix | alphanumeric | Jagatsinghpur | Odisha | non | Historique jusqu'au 31 août 2012 ; le numéro de bureau est resté le même lors du passage de OR à OD. |
| OR 22 | prefix | alphanumeric | Bhadrak | Odisha | non | Historique jusqu'au 31 août 2012 ; le numéro de bureau est resté le même lors du passage de OR à OD. |
| OR 23 | prefix | alphanumeric | Jharsuguda | Odisha | non | Historique jusqu'au 31 août 2012 ; le numéro de bureau est resté le même lors du passage de OR à OD. |
| OR 24 | prefix | alphanumeric | Nabarangpur | Odisha | non | Historique jusqu'au 31 août 2012 ; le numéro de bureau est resté le même lors du passage de OR à OD. |
| OR 25 | prefix | alphanumeric | Nayagarh | Odisha | non | Historique jusqu'au 31 août 2012 ; le numéro de bureau est resté le même lors du passage de OR à OD. |
| OR 26 | prefix | alphanumeric | Nuapada | Odisha | non | Historique jusqu'au 31 août 2012 ; le numéro de bureau est resté le même lors du passage de OR à OD. |
| OR 27 | prefix | alphanumeric | Boudh | Odisha | non | Historique jusqu'au 31 août 2012 ; le numéro de bureau est resté le même lors du passage de OR à OD. |
| OR 28 | prefix | alphanumeric | Debagarh | Odisha | non | Historique jusqu'au 31 août 2012 ; le numéro de bureau est resté le même lors du passage de OR à OD. |
| OR 29 | prefix | alphanumeric | Kendrapara | Odisha | non | Historique jusqu'au 31 août 2012 ; le numéro de bureau est resté le même lors du passage de OR à OD. |
| OR 30 | prefix | alphanumeric | Malkangiri | Odisha | non | Historique jusqu'au 31 août 2012 ; le numéro de bureau est resté le même lors du passage de OR à OD. |
| OR 31 | prefix | alphanumeric | Subarnapur | Odisha | non | Historique jusqu'au 31 août 2012 ; le numéro de bureau est resté le même lors du passage de OR à OD. |
| PB 02 | prefix | alphanumeric | Amritsar (1) | Punjab | oui |  |
| PB 03 | prefix | alphanumeric | Bathinda | Punjab | oui |  |
| PB 04 | prefix | alphanumeric | Faridkot | Punjab | oui |  |
| PB 05 | prefix | alphanumeric | Ferozpur | Punjab | oui |  |
| PB 06 | prefix | alphanumeric | Gurdaspur | Punjab | oui |  |
| PB 07 | prefix | alphanumeric | Hoshiarpur | Punjab | oui |  |
| PB 08 | prefix | alphanumeric | Jalandhar (1) | Punjab | oui |  |
| PB 09 | prefix | alphanumeric | Kapurthala | Punjab | oui |  |
| PB 10 | prefix | alphanumeric | Ludhiana (Ouest) | Punjab | oui |  |
| PB 11 | prefix | alphanumeric | Patiala | Punjab | oui |  |
| PB 12 | prefix | alphanumeric | Rupnagar | Punjab | oui |  |
| PB 13 | prefix | alphanumeric | Sangrur | Punjab | oui |  |
| PB 14 | prefix | alphanumeric | Ajnala | Punjab | oui |  |
| PB 15 | prefix | alphanumeric | Abohar | Punjab | oui |  |
| PB 16 | prefix | alphanumeric | Anandpur Sahib | Punjab | oui |  |
| PB 17 | prefix | alphanumeric | Baba Bakala | Punjab | oui |  |
| PB 18 | prefix | alphanumeric | Batala | Punjab | oui |  |
| PB 19 | prefix | alphanumeric | Barnala | Punjab | oui |  |
| PB 20 | prefix | alphanumeric | Balachaur | Punjab | oui |  |
| PB 21 | prefix | alphanumeric | Dasuya | Punjab | oui |  |
| PB 22 | prefix | alphanumeric | Fazilka | Punjab | oui |  |
| PB 23 | prefix | alphanumeric | Fatehgarh Sahib | Punjab | oui |  |
| PB 24 | prefix | alphanumeric | Garhshankar | Punjab | oui |  |
| PB 25 | prefix | alphanumeric | Jagraon | Punjab | oui |  |
| PB 26 | prefix | alphanumeric | Khanna | Punjab | oui |  |
| PB 27 | prefix | alphanumeric | Kharar | Punjab | oui |  |
| PB 28 | prefix | alphanumeric | Malerkotla | Punjab | oui |  |
| PB 29 | prefix | alphanumeric | Moga | Punjab | oui |  |
| PB 30 | prefix | alphanumeric | Muktsar | Punjab | oui |  |
| PB 31 | prefix | alphanumeric | Mansa | Punjab | oui |  |
| PB 32 | prefix | alphanumeric | Nawanshahar | Punjab | oui |  |
| PB 33 | prefix | alphanumeric | Nakodar | Punjab | oui |  |
| PB 34 | prefix | alphanumeric | Nabha | Punjab | oui |  |
| PB 35 | prefix | alphanumeric | Pathankot | Punjab | oui |  |
| PB 36 | prefix | alphanumeric | Phagwara | Punjab | oui |  |
| PB 37 | prefix | alphanumeric | Phillaur | Punjab | oui |  |
| PB 38 | prefix | alphanumeric | Patti | Punjab | oui |  |
| PB 39 | prefix | alphanumeric | Rajpura | Punjab | oui |  |
| PB 40 | prefix | alphanumeric | Rampura Phul | Punjab | oui |  |
| PB 41 | prefix | alphanumeric | Sultanpur Lodhi | Punjab | oui |  |
| PB 42 | prefix | alphanumeric | Samana | Punjab | oui |  |
| PB 43 | prefix | alphanumeric | Samrala | Punjab | oui |  |
| PB 44 | prefix | alphanumeric | Sunam | Punjab | oui |  |
| PB 45 | prefix | alphanumeric | Talwandi Sabo | Punjab | oui |  |
| PB 46 | prefix | alphanumeric | Tarn Taran | Punjab | oui |  |
| PB 47 | prefix | alphanumeric | Zira | Punjab | oui |  |
| PB 48 | prefix | alphanumeric | Amloh | Punjab | oui |  |
| PB 49 | prefix | alphanumeric | Khamanon | Punjab | oui |  |
| PB 50 | prefix | alphanumeric | Budhlada | Punjab | oui |  |
| PB 51 | prefix | alphanumeric | Sardulgarh | Punjab | oui |  |
| PB 52 | prefix | alphanumeric | Bassi Pathana | Punjab | oui |  |
| PB 53 | prefix | alphanumeric | Malout | Punjab | oui |  |
| PB 54 | prefix | alphanumeric | Mukerian | Punjab | oui |  |
| PB 55 | prefix | alphanumeric | Payal | Punjab | oui |  |
| PB 56 | prefix | alphanumeric | Raikot | Punjab | oui |  |
| PB 57 | prefix | alphanumeric | Bhulath | Punjab | oui |  |
| PB 58 | prefix | alphanumeric | Dera Baba Nanak | Punjab | oui |  |
| PB 59 | prefix | alphanumeric | Dhuri | Punjab | oui |  |
| PB 60 | prefix | alphanumeric | Gidderbaha | Punjab | oui |  |
| PB 61 | prefix | alphanumeric | Jalalabad | Punjab | oui |  |
| PB 62 | prefix | alphanumeric | Jaitu | Punjab | oui |  |
| PB 63 | prefix | alphanumeric | Khadoor Sahib | Punjab | oui |  |
| PB 64 | prefix | alphanumeric | Moonak | Punjab | oui |  |
| PB 65 | prefix | alphanumeric | Mohali | Punjab | oui |  |
| PB 66 | prefix | alphanumeric | Nihal Singh Wala | Punjab | oui |  |
| PB 67 | prefix | alphanumeric | Shahkot | Punjab | oui |  |
| PB 68 | prefix | alphanumeric | Dhar Kalan | Punjab | oui |  |
| PB 69 | prefix | alphanumeric | Bagha Purana | Punjab | oui |  |
| PB 70 | prefix | alphanumeric | Dera Bassi | Punjab | oui |  |
| PB 71 | prefix | alphanumeric | Chamkaur Sahib | Punjab | oui |  |
| PB 72 | prefix | alphanumeric | Pattran | Punjab | oui |  |
| PB 73 | prefix | alphanumeric | Tappa Mandi | Punjab | oui |  |
| PB 74 | prefix | alphanumeric | Nangal | Punjab | oui |  |
| PB 75 | prefix | alphanumeric | Lehragaga | Punjab | oui |  |
| PB 76 | prefix | alphanumeric | Dharamkot | Punjab | oui |  |
| PB 77 | prefix | alphanumeric | Guru Har Sahai | Punjab | oui |  |
| PB 78 | prefix | alphanumeric | Banga | Punjab | oui |  |
| PB 79 | prefix | alphanumeric | Kotkapura | Punjab | oui |  |
| PB 80 | prefix | alphanumeric | Maur | Punjab | oui |  |
| PB 81 | prefix | alphanumeric | Majitha | Punjab | oui |  |
| PB 82 | prefix | alphanumeric | Ahmedgarh | Punjab | oui |  |
| PB 83 | prefix | alphanumeric | Dudhan Sadhan | Punjab | oui |  |
| PB 84 | prefix | alphanumeric | Bhawanigarh | Punjab | oui |  |
| PB 85 | prefix | alphanumeric | Kalanaur | Punjab | oui |  |
| PB 86 | prefix | alphanumeric | Dirba | Punjab | oui |  |
| PB 87 | prefix | alphanumeric | Morinda | Punjab | oui |  |
| PB 88 | prefix | alphanumeric | Bhikhiwind | Punjab | oui |  |
| PB 89 | prefix | alphanumeric | Amritsar (2) | Punjab | oui |  |
| PB 90 | prefix | alphanumeric | Jalandhar (2) | Punjab | oui |  |
| PB 91 | prefix | alphanumeric | Ludhiana (Est) | Punjab | oui |  |
| PB 92 | prefix | alphanumeric | Amargarh | Punjab | oui |  |
| PB 93 | prefix | alphanumeric | Lopoke | Punjab | oui |  |
| PB 99 | prefix | alphanumeric | Dinanagar | Punjab | oui |  |
| PY 01 | prefix | alphanumeric | Puducherry | Puducherry | oui |  |
| PY 02 | prefix | alphanumeric | Karaikal | Puducherry | oui |  |
| PY 03 | prefix | alphanumeric | Mahe | Puducherry | oui |  |
| PY 04 | prefix | alphanumeric | Yanam | Puducherry | oui |  |
| PY 05 | prefix | alphanumeric | Oulgaret | Puducherry | oui |  |
| RJ 01 | prefix | alphanumeric | Ajmer | Rajasthan | oui |  |
| RJ 02 | prefix | alphanumeric | Alwar | Rajasthan | oui |  |
| RJ 03 | prefix | alphanumeric | Banswara | Rajasthan | oui |  |
| RJ 04 | prefix | alphanumeric | Barmer | Rajasthan | oui |  |
| RJ 05 | prefix | alphanumeric | Bharatpur | Rajasthan | oui |  |
| RJ 06 | prefix | alphanumeric | Bhilwara | Rajasthan | oui |  |
| RJ 07 | prefix | alphanumeric | Bikaner | Rajasthan | oui |  |
| RJ 08 | prefix | alphanumeric | Bundi | Rajasthan | oui |  |
| RJ 09 | prefix | alphanumeric | Chittorgarh | Rajasthan | oui |  |
| RJ 10 | prefix | alphanumeric | Churu | Rajasthan | oui |  |
| RJ 11 | prefix | alphanumeric | Dholpur | Rajasthan | oui |  |
| RJ 12 | prefix | alphanumeric | Dungarpur | Rajasthan | oui |  |
| RJ 13 | prefix | alphanumeric | Sri Ganganagar | Rajasthan | oui |  |
| RJ 14 | prefix | alphanumeric | Jaipur (Sud) | Rajasthan | oui |  |
| RJ 15 | prefix | alphanumeric | Jaisalmer | Rajasthan | oui |  |
| RJ 16 | prefix | alphanumeric | Jalore | Rajasthan | oui |  |
| RJ 17 | prefix | alphanumeric | Jhalawar | Rajasthan | oui |  |
| RJ 18 | prefix | alphanumeric | Jhunjhunu | Rajasthan | oui |  |
| RJ 19 | prefix | alphanumeric | Jodhpur | Rajasthan | oui |  |
| RJ 20 | prefix | alphanumeric | Kota | Rajasthan | oui |  |
| RJ 21 | prefix | alphanumeric | Nagaur | Rajasthan | oui |  |
| RJ 22 | prefix | alphanumeric | Pali | Rajasthan | oui |  |
| RJ 23 | prefix | alphanumeric | Sikar | Rajasthan | oui |  |
| RJ 24 | prefix | alphanumeric | Sirohi | Rajasthan | oui |  |
| RJ 25 | prefix | alphanumeric | Sawai Madhopur | Rajasthan | oui |  |
| RJ 26 | prefix | alphanumeric | Tonk | Rajasthan | oui |  |
| RJ 27 | prefix | alphanumeric | Udaipur | Rajasthan | oui |  |
| RJ 28 | prefix | alphanumeric | Baran | Rajasthan | oui |  |
| RJ 29 | prefix | alphanumeric | Dausa | Rajasthan | oui |  |
| RJ 30 | prefix | alphanumeric | Rajsamand | Rajasthan | oui |  |
| RJ 31 | prefix | alphanumeric | Hanumangarh | Rajasthan | oui |  |
| RJ 32 | prefix | alphanumeric | Kotputli | Rajasthan | oui |  |
| RJ 33 | prefix | alphanumeric | Ramganj Mandi | Rajasthan | oui |  |
| RJ 34 | prefix | alphanumeric | Karauli | Rajasthan | oui |  |
| RJ 35 | prefix | alphanumeric | Pratapgarh | Rajasthan | oui |  |
| RJ 36 | prefix | alphanumeric | Beawar | Rajasthan | oui |  |
| RJ 37 | prefix | alphanumeric | Didwana | Rajasthan | oui |  |
| RJ 38 | prefix | alphanumeric | Abu Road | Rajasthan | oui |  |
| RJ 39 | prefix | alphanumeric | Balotra | Rajasthan | oui |  |
| RJ 40 | prefix | alphanumeric | Bhiwadi | Rajasthan | oui |  |
| RJ 41 | prefix | alphanumeric | Chomu | Rajasthan | oui |  |
| RJ 42 | prefix | alphanumeric | Kishangarh | Rajasthan | oui |  |
| RJ 43 | prefix | alphanumeric | Phalodi | Rajasthan | oui |  |
| RJ 44 | prefix | alphanumeric | Sujangarh | Rajasthan | oui |  |
| RJ 45 | prefix | alphanumeric | Jaipur (Nord) | Rajasthan | oui |  |
| RJ 46 | prefix | alphanumeric | Bhinmal | Rajasthan | oui |  |
| RJ 47 | prefix | alphanumeric | Dudu | Rajasthan | oui |  |
| RJ 48 | prefix | alphanumeric | Kekri | Rajasthan | oui |  |
| RJ 49 | prefix | alphanumeric | Nohar | Rajasthan | oui |  |
| RJ 50 | prefix | alphanumeric | Nokha | Rajasthan | oui |  |
| RJ 51 | prefix | alphanumeric | Shahpura | Rajasthan | oui |  |
| RJ 52 | prefix | alphanumeric | Shahpura | Rajasthan | oui |  |
| RJ 53 | prefix | alphanumeric | Khetri | Rajasthan | oui |  |
| RJ 54 | prefix | alphanumeric | Piparcity | Rajasthan | oui |  |
| RJ 55 | prefix | alphanumeric | Pokhran | Rajasthan | oui |  |
| RJ 56 | prefix | alphanumeric | Sadulshahar | Rajasthan | oui |  |
| RJ 57 | prefix | alphanumeric | Sumerpur | Rajasthan | oui |  |
| RJ 58 | prefix | alphanumeric | Salumbar | Rajasthan | oui |  |
| RJ 59 | prefix | alphanumeric | Shahpura | Rajasthan | oui |  |
| RJ 60 | prefix | alphanumeric | Jaipur (supplémentaire) | Rajasthan | oui |  |
| SK 01 | prefix | alphanumeric | Gangtok | Sikkim | oui |  |
| SK 02 | prefix | alphanumeric | Gyalshing | Sikkim | oui |  |
| SK 03 | prefix | alphanumeric | Mangan | Sikkim | oui |  |
| SK 04 | prefix | alphanumeric | Jorethang | Sikkim | oui |  |
| SK 05 | prefix | alphanumeric | Namchi | Sikkim | oui |  |
| SK 06 | prefix | alphanumeric | Soreng | Sikkim | oui |  |
| SK 07 | prefix | alphanumeric | Pakyong | Sikkim | oui |  |
| SK 08 | prefix | alphanumeric | Singtam | Sikkim | oui |  |
| TG 01 | prefix | alphanumeric | Adilabad | Telangana | oui |  |
| TG 02 | prefix | alphanumeric | Karimnagar | Telangana | oui |  |
| TG 03 | prefix | alphanumeric | Warangal | Telangana | oui |  |
| TG 04 | prefix | alphanumeric | Khammam | Telangana | oui |  |
| TG 05 | prefix | alphanumeric | Nalgonda | Telangana | oui |  |
| TG 06 | prefix | alphanumeric | Mahbubnagar | Telangana | oui |  |
| TG 07 | prefix | alphanumeric | Attapur (Hyderabad)* | Telangana | oui |  |
| TG 08 | prefix | alphanumeric | Medchal (Hyderabad)* | Telangana | oui |  |
| TG 09 | prefix | alphanumeric | Khairatabad (Hyderabad) | Telangana | oui |  |
| TG 10 | prefix | alphanumeric | Secunderabad (Hyderabad) | Telangana | oui |  |
| TG 11 | prefix | alphanumeric | Malakpet (Hyderabad) | Telangana | oui |  |
| TG 12 | prefix | alphanumeric | Kishanbagh (Hyderabad) | Telangana | oui |  |
| TG 13 | prefix | alphanumeric | Tolichowki (Hyderabad) | Telangana | oui |  |
| TG 15 | prefix | alphanumeric | Sangareddy | Telangana | oui |  |
| TG 16 | prefix | alphanumeric | Nizamabad | Telangana | oui |  |
| TG 17 | prefix | alphanumeric | Kamareddy | Telangana | oui |  |
| TG 18 | prefix | alphanumeric | Nirmal | Telangana | oui |  |
| TG 19 | prefix | alphanumeric | Mancherial | Telangana | oui |  |
| TG 20 | prefix | alphanumeric | Asifabad | Telangana | oui |  |
| TG 21 | prefix | alphanumeric | Jagtial | Telangana | oui |  |
| TG 22 | prefix | alphanumeric | Peddapalli | Telangana | oui |  |
| TG 23 | prefix | alphanumeric | Sircilla | Telangana | oui |  |
| TG 24 | prefix | alphanumeric | Warangal | Telangana | oui |  |
| TG 25 | prefix | alphanumeric | Bhupalpalle | Telangana | oui |  |
| TG 26 | prefix | alphanumeric | Mahabubabad | Telangana | oui |  |
| TG 27 | prefix | alphanumeric | Jangaon | Telangana | oui |  |
| TG 28 | prefix | alphanumeric | Kothagudem | Telangana | oui |  |
| TG 29 | prefix | alphanumeric | Suryapet | Telangana | oui |  |
| TG 30 | prefix | alphanumeric | Bhuvanagiri | Telangana | oui |  |
| TG 31 | prefix | alphanumeric | Nagarkurnool | Telangana | oui |  |
| TG 32 | prefix | alphanumeric | Wanaparthy | Telangana | oui |  |
| TG 33 | prefix | alphanumeric | Gadwal | Telangana | oui |  |
| TG 34 | prefix | alphanumeric | Vikarabad | Telangana | oui |  |
| TG 35 | prefix | alphanumeric | Medak | Telangana | oui |  |
| TG 36 | prefix | alphanumeric | Siddipet | Telangana | oui |  |
| TG 37 | prefix | alphanumeric | Mulugu | Telangana | oui |  |
| TG 38 | prefix | alphanumeric | Narayanpet | Telangana | oui |  |
| TN 01 | prefix | alphanumeric | Chennai (Centre) : Ayanavaram | Tamil Nadu | oui |  |
| TN 02 | prefix | alphanumeric | Chennai (Nord-Ouest) : Anna Nagar | Tamil Nadu | oui |  |
| TN 03 | prefix | alphanumeric | Chennai (Nord-Est) : Tondiarpet | Tamil Nadu | oui |  |
| TN 04 | prefix | alphanumeric | Chennai (Est) : Royapuram | Tamil Nadu | oui |  |
| TN 05 | prefix | alphanumeric | Chennai (Nord) : Kolathur | Tamil Nadu | oui |  |
| TN 06 | prefix | alphanumeric | Chennai (Sud-Est) : Mandavelli | Tamil Nadu | oui |  |
| TN 07 | prefix | alphanumeric | Chennai (Sud) : Adyar | Tamil Nadu | oui |  |
| TN 09 | prefix | alphanumeric | Chennai (Ouest) : K. K. Nagar | Tamil Nadu | oui |  |
| TN 10 | prefix | alphanumeric | Chennai (Sud-Ouest) : Virugambakkam | Tamil Nadu | oui |  |
| TN 11 | prefix | alphanumeric | Tambaram | Tamil Nadu | oui |  |
| TN 12 | prefix | alphanumeric | Poonamallee | Tamil Nadu | oui |  |
| TN 13 | prefix | alphanumeric | Ambattur | Tamil Nadu | oui |  |
| TN 14 | prefix | alphanumeric | Sholinganallur | Tamil Nadu | oui |  |
| TN 15 | prefix | alphanumeric | Ulundurpet | Tamil Nadu | oui |  |
| TN 15M | prefix | alphanumeric | Kallakurichi | Tamil Nadu | oui |  |
| TN 16 | prefix | alphanumeric | Tindivanam | Tamil Nadu | oui |  |
| TN 16Z | prefix | alphanumeric | Gingee | Tamil Nadu | oui |  |
| TN 18 | prefix | alphanumeric | Red Hills | Tamil Nadu | oui |  |
| TN 18Y | prefix | alphanumeric | Gummidipoondi | Tamil Nadu | oui |  |
| TN 19 | prefix | alphanumeric | Chengalpattu | Tamil Nadu | oui |  |
| TN 19Y | prefix | alphanumeric | Thirukazhugundram | Tamil Nadu | oui |  |
| TN 19Z | prefix | alphanumeric | Madurantakam | Tamil Nadu | oui |  |
| TN 20 | prefix | alphanumeric | Tiruvallur | Tamil Nadu | oui |  |
| TN 20X | prefix | alphanumeric | Thiruthani | Tamil Nadu | oui |  |
| TN 21 | prefix | alphanumeric | Kanchipuram | Tamil Nadu | oui |  |
| TN 22 | prefix | alphanumeric | Meenambakkam | Tamil Nadu | oui |  |
| TN 23 | prefix | alphanumeric | Vellore | Tamil Nadu | oui |  |
| TN 23T | prefix | alphanumeric | Gudiyatham | Tamil Nadu | oui |  |
| TN 24 | prefix | alphanumeric | Krishnagiri | Tamil Nadu | oui |  |
| TN 25 | prefix | alphanumeric | Thiruvannamalai | Tamil Nadu | oui |  |
| TN 27 | prefix | alphanumeric | Salem | Tamil Nadu | non | N'est plus utilisé. |
| TN 28 | prefix | alphanumeric | Namakkal (Nord) | Tamil Nadu | oui |  |
| TN 28Z | prefix | alphanumeric | Rasipuram | Tamil Nadu | oui |  |
| TN 29 | prefix | alphanumeric | Dharmapuri | Tamil Nadu | oui |  |
| TN 29W | prefix | alphanumeric | Palacode | Tamil Nadu | oui |  |
| TN 29Z | prefix | alphanumeric | Harur | Tamil Nadu | oui |  |
| TN 30 | prefix | alphanumeric | Salem (Ouest) | Tamil Nadu | oui |  |
| TN 30W | prefix | alphanumeric | Omalur | Tamil Nadu | oui |  |
| TN 31 | prefix | alphanumeric | Cuddalore | Tamil Nadu | oui |  |
| TN 31Y | prefix | alphanumeric | Neyveli | Tamil Nadu | oui |  |
| TN 31Z | prefix | alphanumeric | Panruti | Tamil Nadu | oui |  |
| TN 32 | prefix | alphanumeric | Villupuram | Tamil Nadu | oui |  |
| TN 33 | prefix | alphanumeric | Erode (Est) | Tamil Nadu | oui |  |
| TN 34 | prefix | alphanumeric | Tiruchengode | Tamil Nadu | oui |  |
| TN 34M | prefix | alphanumeric | Kumarapalayam | Tamil Nadu | oui |  |
| TN 36 | prefix | alphanumeric | Gobichettipalayam | Tamil Nadu | oui |  |
| TN 36W | prefix | alphanumeric | Bhavani | Tamil Nadu | oui |  |
| TN 36Z | prefix | alphanumeric | Sathyamangalam | Tamil Nadu | oui |  |
| TN 37 | prefix | alphanumeric | Coimbatore (Sud) | Tamil Nadu | oui |  |
| TN 37Z | prefix | alphanumeric | Sulur | Tamil Nadu | oui |  |
| TN 38 | prefix | alphanumeric | Coimbatore (Nord) | Tamil Nadu | oui |  |
| TN 39 | prefix | alphanumeric | Tirupur (Nord) | Tamil Nadu | oui |  |
| TN 39Z | prefix | alphanumeric | Avinashi | Tamil Nadu | oui |  |
| TN 40 | prefix | alphanumeric | Mettupalayam | Tamil Nadu | oui |  |
| TN 41 | prefix | alphanumeric | Pollachi | Tamil Nadu | oui |  |
| TN 41W | prefix | alphanumeric | Valparai | Tamil Nadu | oui |  |
| TN 42 | prefix | alphanumeric | Tirupur (Sud) | Tamil Nadu | oui |  |
| TN 42Y | prefix | alphanumeric | Kangayam | Tamil Nadu | oui |  |
| TN 43 | prefix | alphanumeric | Ooty | Tamil Nadu | oui |  |
| TN 43Z | prefix | alphanumeric | Gudalur | Tamil Nadu | oui |  |
| TN 45 | prefix | alphanumeric | Tiruchirapalli (Ouest) | Tamil Nadu | oui |  |
| TN 45Z | prefix | alphanumeric | Manapparai | Tamil Nadu | oui |  |
| TN 46 | prefix | alphanumeric | Perambalur | Tamil Nadu | oui |  |
| TN 47 | prefix | alphanumeric | Karur | Tamil Nadu | oui |  |
| TN 47X | prefix | alphanumeric | Manmangalam | Tamil Nadu | oui |  |
| TN 47Y | prefix | alphanumeric | Aravakurichi | Tamil Nadu | oui |  |
| TN 47Z | prefix | alphanumeric | Kulithalai | Tamil Nadu | oui |  |
| TN 48 | prefix | alphanumeric | Srirangam | Tamil Nadu | oui |  |
| TN 48X | prefix | alphanumeric | Lalgudi | Tamil Nadu | oui |  |
| TN 48Y | prefix | alphanumeric | Musiri | Tamil Nadu | oui |  |
| TN 48Z | prefix | alphanumeric | Thuraiyur | Tamil Nadu | oui |  |
| TN 49 | prefix | alphanumeric | Thanjavur | Tamil Nadu | oui |  |
| TN 49Y | prefix | alphanumeric | Pattukottai | Tamil Nadu | oui |  |
| TN 50 | prefix | alphanumeric | Tiruvarur | Tamil Nadu | oui |  |
| TN 50Y | prefix | alphanumeric | Thiruthuraipoondi | Tamil Nadu | oui |  |
| TN 50Z | prefix | alphanumeric | Mannargudi | Tamil Nadu | oui |  |
| TN 51 | prefix | alphanumeric | Nagapattinam | Tamil Nadu | oui |  |
| TN 52 | prefix | alphanumeric | Sankagiri | Tamil Nadu | oui |  |
| TN 54 | prefix | alphanumeric | Salem (Est) | Tamil Nadu | oui |  |
| TN 55 | prefix | alphanumeric | Pudukottai | Tamil Nadu | oui |  |
| TN 55BQ | prefix | alphanumeric | Alangudi | Tamil Nadu | oui |  |
| TN 55Y | prefix | alphanumeric | Iluppur | Tamil Nadu | oui |  |
| TN 55Z | prefix | alphanumeric | Aranthangi | Tamil Nadu | oui |  |
| TN 56 | prefix | alphanumeric | Perundurai | Tamil Nadu | oui |  |
| TN 57 | prefix | alphanumeric | Dindigul | Tamil Nadu | oui |  |
| TN 57V | prefix | alphanumeric | Vedasandur | Tamil Nadu | oui |  |
| TN 57W | prefix | alphanumeric | Batlagundu | Tamil Nadu | oui |  |
| TN 58 | prefix | alphanumeric | Madurai (Sud) | Tamil Nadu | oui |  |
| TN 58Y | prefix | alphanumeric | Usilampatti | Tamil Nadu | oui |  |
| TN 58Z | prefix | alphanumeric | Thirumangalam | Tamil Nadu | oui |  |
| TN 59 | prefix | alphanumeric | Madurai (Nord) | Tamil Nadu | oui |  |
| TN 59V | prefix | alphanumeric | Vadipatti | Tamil Nadu | oui |  |
| TN 59Z | prefix | alphanumeric | Melur | Tamil Nadu | oui |  |
| TN 60 | prefix | alphanumeric | Theni | Tamil Nadu | oui |  |
| TN 60Z | prefix | alphanumeric | Uthamapalayam | Tamil Nadu | oui |  |
| TN 61 | prefix | alphanumeric | Ariyalur | Tamil Nadu | oui |  |
| TN 63 | prefix | alphanumeric | Sivaganga | Tamil Nadu | oui |  |
| TN 63Z | prefix | alphanumeric | Karaikudi | Tamil Nadu | oui |  |
| TN 64 | prefix | alphanumeric | Madurai (Centre) | Tamil Nadu | oui |  |
| TN 65 | prefix | alphanumeric | Ramanathapuram | Tamil Nadu | oui |  |
| TN 65Z | prefix | alphanumeric | Paramakudi | Tamil Nadu | oui |  |
| TN 66 | prefix | alphanumeric | Coimbatore (Centre) | Tamil Nadu | oui |  |
| TN 67 | prefix | alphanumeric | Virudhunagar | Tamil Nadu | oui |  |
| TN 67W | prefix | alphanumeric | Aruppukottai | Tamil Nadu | oui |  |
| TN 68 | prefix | alphanumeric | Kumbakonam | Tamil Nadu | oui |  |
| TN 69 | prefix | alphanumeric | Thoothukudi | Tamil Nadu | oui |  |
| TN 70 | prefix | alphanumeric | Hosur | Tamil Nadu | oui |  |
| TN 72 | prefix | alphanumeric | Tirunelveli | Tamil Nadu | oui |  |
| TN 72V | prefix | alphanumeric | Valliyur | Tamil Nadu | oui |  |
| TN 73 | prefix | alphanumeric | Ranipet | Tamil Nadu | oui |  |
| TN 73Z | prefix | alphanumeric | Arakkonam | Tamil Nadu | oui |  |
| TN 74 | prefix | alphanumeric | Nagercoil | Tamil Nadu | oui |  |
| TN 75 | prefix | alphanumeric | Marthandam | Tamil Nadu | oui |  |
| TN 76 | prefix | alphanumeric | Tenkasi | Tamil Nadu | oui |  |
| TN 76Y | prefix | alphanumeric | Ambasamudram | Tamil Nadu | oui |  |
| TN 77 | prefix | alphanumeric | Attur | Tamil Nadu | oui |  |
| TN 77Z | prefix | alphanumeric | Vazhapadi | Tamil Nadu | oui |  |
| TN 78 | prefix | alphanumeric | Dharapuram | Tamil Nadu | oui |  |
| TN 78M | prefix | alphanumeric | Udumalpet | Tamil Nadu | oui |  |
| TN 79 | prefix | alphanumeric | Sankarankovil | Tamil Nadu | oui |  |
| TN 81 | prefix | alphanumeric | Tiruchirapalli (Est) | Tamil Nadu | oui |  |
| TN 81Z | prefix | alphanumeric | Thiruverumbur | Tamil Nadu | oui |  |
| TN 82 | prefix | alphanumeric | Mayiladuthurai | Tamil Nadu | oui |  |
| TN 82Z | prefix | alphanumeric | Sirkazhi | Tamil Nadu | oui |  |
| TN 83 | prefix | alphanumeric | Vaniyambadi | Tamil Nadu | oui |  |
| TN 83M | prefix | alphanumeric | Thirupattur | Tamil Nadu | oui |  |
| TN 83Y | prefix | alphanumeric | Ambur | Tamil Nadu | oui |  |
| TN 84 | prefix | alphanumeric | Srivilliputhur | Tamil Nadu | oui |  |
| TN 84U | prefix | alphanumeric | Rajapalayam | Tamil Nadu | oui |  |
| TN 85 | prefix | alphanumeric | Kundrathur | Tamil Nadu | oui |  |
| TN 86 | prefix | alphanumeric | Erode (Ouest) | Tamil Nadu | oui |  |
| TN 87 | prefix | alphanumeric | Sriperumbudur | Tamil Nadu | oui |  |
| TN 88 | prefix | alphanumeric | Namakkal (Sud) | Tamil Nadu | oui |  |
| TN 88Z | prefix | alphanumeric | Paramathi Velur | Tamil Nadu | oui |  |
| TN 90 | prefix | alphanumeric | Salem (Sud) | Tamil Nadu | oui |  |
| TN 91 | prefix | alphanumeric | Chidambaram | Tamil Nadu | oui |  |
| TN 91Z | prefix | alphanumeric | Virudhachalam | Tamil Nadu | oui |  |
| TN 92 | prefix | alphanumeric | Thiruchendur | Tamil Nadu | oui |  |
| TN 93 | prefix | alphanumeric | Mettur | Tamil Nadu | oui |  |
| TN 94 | prefix | alphanumeric | Palani | Tamil Nadu | oui |  |
| TN 94Z | prefix | alphanumeric | Oddanchatram | Tamil Nadu | oui |  |
| TN 95 | prefix | alphanumeric | Sivakasi | Tamil Nadu | oui |  |
| TN 96 | prefix | alphanumeric | Kovilpatti | Tamil Nadu | oui |  |
| TN 97 | prefix | alphanumeric | Arani | Tamil Nadu | oui |  |
| TN 97Z | prefix | alphanumeric | Cheyyar | Tamil Nadu | oui |  |
| TN 99 | prefix | alphanumeric | Coimbatore (Ouest) | Tamil Nadu | oui |  |
| TR 01 | prefix | alphanumeric | Agartala | Tripura | oui |  |
| TR 02 | prefix | alphanumeric | Kailasahar | Tripura | oui |  |
| TR 03 | prefix | alphanumeric | Udaipur | Tripura | oui |  |
| TR 04 | prefix | alphanumeric | Ambassa | Tripura | oui |  |
| TR 05 | prefix | alphanumeric | Dharmanagar | Tripura | oui |  |
| TR 06 | prefix | alphanumeric | Teliamura | Tripura | oui |  |
| TR 07 | prefix | alphanumeric | Bishramganj | Tripura | oui |  |
| TR 08 | prefix | alphanumeric | Santirbazar | Tripura | oui |  |
| TS 01 | prefix | alphanumeric | Adilabad | Telangana | non | Historique jusqu'au 14 mars 2024 ; même numéro de bureau que TG 01. Les plaques TS existantes restent valables. |
| TS 02 | prefix | alphanumeric | Karimnagar | Telangana | non | Historique jusqu'au 14 mars 2024 ; même numéro de bureau que TG 02. Les plaques TS existantes restent valables. |
| TS 03 | prefix | alphanumeric | Warangal | Telangana | non | Historique jusqu'au 14 mars 2024 ; même numéro de bureau que TG 03. Les plaques TS existantes restent valables. |
| TS 04 | prefix | alphanumeric | Khammam | Telangana | non | Historique jusqu'au 14 mars 2024 ; même numéro de bureau que TG 04. Les plaques TS existantes restent valables. |
| TS 05 | prefix | alphanumeric | Nalgonda | Telangana | non | Historique jusqu'au 14 mars 2024 ; même numéro de bureau que TG 05. Les plaques TS existantes restent valables. |
| TS 06 | prefix | alphanumeric | Mahbubnagar | Telangana | non | Historique jusqu'au 14 mars 2024 ; même numéro de bureau que TG 06. Les plaques TS existantes restent valables. |
| TS 07 | prefix | alphanumeric | Attapur (Hyderabad)* | Telangana | non | Historique jusqu'au 14 mars 2024 ; même numéro de bureau que TG 07. Les plaques TS existantes restent valables. |
| TS 08 | prefix | alphanumeric | Medchal (Hyderabad)* | Telangana | non | Historique jusqu'au 14 mars 2024 ; même numéro de bureau que TG 08. Les plaques TS existantes restent valables. |
| TS 09 | prefix | alphanumeric | Khairatabad (Hyderabad) | Telangana | non | Historique jusqu'au 14 mars 2024 ; même numéro de bureau que TG 09. Les plaques TS existantes restent valables. |
| TS 10 | prefix | alphanumeric | Secunderabad (Hyderabad) | Telangana | non | Historique jusqu'au 14 mars 2024 ; même numéro de bureau que TG 10. Les plaques TS existantes restent valables. |
| TS 11 | prefix | alphanumeric | Malakpet (Hyderabad) | Telangana | non | Historique jusqu'au 14 mars 2024 ; même numéro de bureau que TG 11. Les plaques TS existantes restent valables. |
| TS 12 | prefix | alphanumeric | Kishanbagh (Hyderabad) | Telangana | non | Historique jusqu'au 14 mars 2024 ; même numéro de bureau que TG 12. Les plaques TS existantes restent valables. |
| TS 13 | prefix | alphanumeric | Tolichowki (Hyderabad) | Telangana | non | Historique jusqu'au 14 mars 2024 ; même numéro de bureau que TG 13. Les plaques TS existantes restent valables. |
| TS 15 | prefix | alphanumeric | Sangareddy | Telangana | non | Historique jusqu'au 14 mars 2024 ; même numéro de bureau que TG 15. Les plaques TS existantes restent valables. |
| TS 16 | prefix | alphanumeric | Nizamabad | Telangana | non | Historique jusqu'au 14 mars 2024 ; même numéro de bureau que TG 16. Les plaques TS existantes restent valables. |
| TS 17 | prefix | alphanumeric | Kamareddy | Telangana | non | Historique jusqu'au 14 mars 2024 ; même numéro de bureau que TG 17. Les plaques TS existantes restent valables. |
| TS 18 | prefix | alphanumeric | Nirmal | Telangana | non | Historique jusqu'au 14 mars 2024 ; même numéro de bureau que TG 18. Les plaques TS existantes restent valables. |
| TS 19 | prefix | alphanumeric | Mancherial | Telangana | non | Historique jusqu'au 14 mars 2024 ; même numéro de bureau que TG 19. Les plaques TS existantes restent valables. |
| TS 20 | prefix | alphanumeric | Asifabad | Telangana | non | Historique jusqu'au 14 mars 2024 ; même numéro de bureau que TG 20. Les plaques TS existantes restent valables. |
| TS 21 | prefix | alphanumeric | Jagtial | Telangana | non | Historique jusqu'au 14 mars 2024 ; même numéro de bureau que TG 21. Les plaques TS existantes restent valables. |
| TS 22 | prefix | alphanumeric | Peddapalli | Telangana | non | Historique jusqu'au 14 mars 2024 ; même numéro de bureau que TG 22. Les plaques TS existantes restent valables. |
| TS 23 | prefix | alphanumeric | Sircilla | Telangana | non | Historique jusqu'au 14 mars 2024 ; même numéro de bureau que TG 23. Les plaques TS existantes restent valables. |
| TS 24 | prefix | alphanumeric | Warangal | Telangana | non | Historique jusqu'au 14 mars 2024 ; même numéro de bureau que TG 24. Les plaques TS existantes restent valables. |
| TS 25 | prefix | alphanumeric | Bhupalpalle | Telangana | non | Historique jusqu'au 14 mars 2024 ; même numéro de bureau que TG 25. Les plaques TS existantes restent valables. |
| TS 26 | prefix | alphanumeric | Mahabubabad | Telangana | non | Historique jusqu'au 14 mars 2024 ; même numéro de bureau que TG 26. Les plaques TS existantes restent valables. |
| TS 27 | prefix | alphanumeric | Jangaon | Telangana | non | Historique jusqu'au 14 mars 2024 ; même numéro de bureau que TG 27. Les plaques TS existantes restent valables. |
| TS 28 | prefix | alphanumeric | Kothagudem | Telangana | non | Historique jusqu'au 14 mars 2024 ; même numéro de bureau que TG 28. Les plaques TS existantes restent valables. |
| TS 29 | prefix | alphanumeric | Suryapet | Telangana | non | Historique jusqu'au 14 mars 2024 ; même numéro de bureau que TG 29. Les plaques TS existantes restent valables. |
| TS 30 | prefix | alphanumeric | Bhuvanagiri | Telangana | non | Historique jusqu'au 14 mars 2024 ; même numéro de bureau que TG 30. Les plaques TS existantes restent valables. |
| TS 31 | prefix | alphanumeric | Nagarkurnool | Telangana | non | Historique jusqu'au 14 mars 2024 ; même numéro de bureau que TG 31. Les plaques TS existantes restent valables. |
| TS 32 | prefix | alphanumeric | Wanaparthy | Telangana | non | Historique jusqu'au 14 mars 2024 ; même numéro de bureau que TG 32. Les plaques TS existantes restent valables. |
| TS 33 | prefix | alphanumeric | Gadwal | Telangana | non | Historique jusqu'au 14 mars 2024 ; même numéro de bureau que TG 33. Les plaques TS existantes restent valables. |
| TS 34 | prefix | alphanumeric | Vikarabad | Telangana | non | Historique jusqu'au 14 mars 2024 ; même numéro de bureau que TG 34. Les plaques TS existantes restent valables. |
| TS 35 | prefix | alphanumeric | Medak | Telangana | non | Historique jusqu'au 14 mars 2024 ; même numéro de bureau que TG 35. Les plaques TS existantes restent valables. |
| TS 36 | prefix | alphanumeric | Siddipet | Telangana | non | Historique jusqu'au 14 mars 2024 ; même numéro de bureau que TG 36. Les plaques TS existantes restent valables. |
| TS 37 | prefix | alphanumeric | Mulugu | Telangana | non | Historique jusqu'au 14 mars 2024 ; même numéro de bureau que TG 37. Les plaques TS existantes restent valables. |
| TS 38 | prefix | alphanumeric | Narayanpet | Telangana | non | Historique jusqu'au 14 mars 2024 ; même numéro de bureau que TG 38. Les plaques TS existantes restent valables. |
| UA 01 | prefix | alphanumeric | Almora | Uttarakhand | non | Historique dans l'Uttaranchal jusqu'au 31 octobre 2007 ; le numéro de bureau est resté le même lors du passage de UA à UK. |
| UA 02 | prefix | alphanumeric | Bageshwar | Uttarakhand | non | Historique dans l'Uttaranchal jusqu'au 31 octobre 2007 ; le numéro de bureau est resté le même lors du passage de UA à UK. |
| UA 03 | prefix | alphanumeric | Champawat | Uttarakhand | non | Historique dans l'Uttaranchal jusqu'au 31 octobre 2007 ; le numéro de bureau est resté le même lors du passage de UA à UK. |
| UA 04 | prefix | alphanumeric | Haldwani | Uttarakhand | non | Historique dans l'Uttaranchal jusqu'au 31 octobre 2007 ; le numéro de bureau est resté le même lors du passage de UA à UK. |
| UA 05 | prefix | alphanumeric | Pithoragarh | Uttarakhand | non | Historique dans l'Uttaranchal jusqu'au 31 octobre 2007 ; le numéro de bureau est resté le même lors du passage de UA à UK. |
| UA 06 | prefix | alphanumeric | Rudrapur | Uttarakhand | non | Historique dans l'Uttaranchal jusqu'au 31 octobre 2007 ; le numéro de bureau est resté le même lors du passage de UA à UK. |
| UA 07 | prefix | alphanumeric | Dehradun | Uttarakhand | non | Historique dans l'Uttaranchal jusqu'au 31 octobre 2007 ; le numéro de bureau est resté le même lors du passage de UA à UK. |
| UA 08 | prefix | alphanumeric | Haridwar | Uttarakhand | non | Historique dans l'Uttaranchal jusqu'au 31 octobre 2007 ; le numéro de bureau est resté le même lors du passage de UA à UK. |
| UA 09 | prefix | alphanumeric | Tehri | Uttarakhand | non | Historique dans l'Uttaranchal jusqu'au 31 octobre 2007 ; le numéro de bureau est resté le même lors du passage de UA à UK. |
| UA 10 | prefix | alphanumeric | Uttarkashi | Uttarakhand | non | Historique dans l'Uttaranchal jusqu'au 31 octobre 2007 ; le numéro de bureau est resté le même lors du passage de UA à UK. |
| UA 11 | prefix | alphanumeric | Gopeshwar | Uttarakhand | non | Historique dans l'Uttaranchal jusqu'au 31 octobre 2007 ; le numéro de bureau est resté le même lors du passage de UA à UK. |
| UA 12 | prefix | alphanumeric | Pauri | Uttarakhand | non | Historique dans l'Uttaranchal jusqu'au 31 octobre 2007 ; le numéro de bureau est resté le même lors du passage de UA à UK. |
| UA 13 | prefix | alphanumeric | Rudraprayag | Uttarakhand | non | Historique dans l'Uttaranchal jusqu'au 31 octobre 2007 ; le numéro de bureau est resté le même lors du passage de UA à UK. |
| UA 14 | prefix | alphanumeric | Rishikesh | Uttarakhand | non | Historique dans l'Uttaranchal jusqu'au 31 octobre 2007 ; le numéro de bureau est resté le même lors du passage de UA à UK. |
| UA 15 | prefix | alphanumeric | Kotdwar | Uttarakhand | non | Historique dans l'Uttaranchal jusqu'au 31 octobre 2007 ; le numéro de bureau est resté le même lors du passage de UA à UK. |
| UA 16 | prefix | alphanumeric | Vikasnagar | Uttarakhand | non | Historique dans l'Uttaranchal jusqu'au 31 octobre 2007 ; le numéro de bureau est resté le même lors du passage de UA à UK. |
| UA 17 | prefix | alphanumeric | Roorkee | Uttarakhand | non | Historique dans l'Uttaranchal jusqu'au 31 octobre 2007 ; le numéro de bureau est resté le même lors du passage de UA à UK. |
| UA 18 | prefix | alphanumeric | Kashipur | Uttarakhand | non | Historique dans l'Uttaranchal jusqu'au 31 octobre 2007 ; le numéro de bureau est resté le même lors du passage de UA à UK. |
| UA 19 | prefix | alphanumeric | Ramnagar | Uttarakhand | non | Historique dans l'Uttaranchal jusqu'au 31 octobre 2007 ; le numéro de bureau est resté le même lors du passage de UA à UK. |
| UA 20 | prefix | alphanumeric | Ranikhet | Uttarakhand | non | Historique dans l'Uttaranchal jusqu'au 31 octobre 2007 ; le numéro de bureau est resté le même lors du passage de UA à UK. |
| UK 01 | prefix | alphanumeric | Almora | Uttarakhand | oui |  |
| UK 02 | prefix | alphanumeric | Bageshwar | Uttarakhand | oui |  |
| UK 03 | prefix | alphanumeric | Champawat | Uttarakhand | oui |  |
| UK 04 | prefix | alphanumeric | Haldwani | Uttarakhand | oui |  |
| UK 05 | prefix | alphanumeric | Pithoragarh | Uttarakhand | oui |  |
| UK 06 | prefix | alphanumeric | Rudrapur | Uttarakhand | oui |  |
| UK 07 | prefix | alphanumeric | Dehradun | Uttarakhand | oui |  |
| UK 08 | prefix | alphanumeric | Haridwar | Uttarakhand | oui |  |
| UK 09 | prefix | alphanumeric | Tehri | Uttarakhand | oui |  |
| UK 10 | prefix | alphanumeric | Uttarkashi | Uttarakhand | oui |  |
| UK 11 | prefix | alphanumeric | Gopeshwar | Uttarakhand | oui |  |
| UK 12 | prefix | alphanumeric | Pauri | Uttarakhand | oui |  |
| UK 13 | prefix | alphanumeric | Rudraprayag | Uttarakhand | oui |  |
| UK 14 | prefix | alphanumeric | Rishikesh | Uttarakhand | oui |  |
| UK 15 | prefix | alphanumeric | Kotdwar | Uttarakhand | oui |  |
| UK 16 | prefix | alphanumeric | Vikasnagar | Uttarakhand | oui |  |
| UK 17 | prefix | alphanumeric | Roorkee | Uttarakhand | oui |  |
| UK 18 | prefix | alphanumeric | Kashipur | Uttarakhand | oui |  |
| UK 19 | prefix | alphanumeric | Ramnagar | Uttarakhand | oui |  |
| UK 20 | prefix | alphanumeric | Ranikhet | Uttarakhand | oui |  |
| UP 01 | prefix | alphanumeric | Almora | Uttar Pradesh | non | Retiré. Wikipédia : les codes UP-1 à UP-10 appartenaient à des districts qui se trouvent aujourd'hui dans l'Uttarakhand. |
| UP 02 | prefix | alphanumeric | Nainital | Uttar Pradesh | non | Retiré. Wikipédia : les codes UP-1 à UP-10 appartenaient à des districts qui se trouvent aujourd'hui dans l'Uttarakhand. |
| UP 03 | prefix | alphanumeric | Pithoragarh | Uttar Pradesh | non | Retiré. Wikipédia : les codes UP-1 à UP-10 appartenaient à des districts qui se trouvent aujourd'hui dans l'Uttarakhand. |
| UP 04 | prefix | alphanumeric | Udham Singh Nagar | Uttar Pradesh | non | Retiré. Wikipédia : les codes UP-1 à UP-10 appartenaient à des districts qui se trouvent aujourd'hui dans l'Uttarakhand. |
| UP 05 | prefix | alphanumeric | Chamoli | Uttar Pradesh | non | Retiré. Wikipédia : les codes UP-1 à UP-10 appartenaient à des districts qui se trouvent aujourd'hui dans l'Uttarakhand. |
| UP 06 | prefix | alphanumeric | Pauri | Uttar Pradesh | non | Retiré. Wikipédia : les codes UP-1 à UP-10 appartenaient à des districts qui se trouvent aujourd'hui dans l'Uttarakhand. |
| UP 07 | prefix | alphanumeric | Dehradun | Uttar Pradesh | non | Retiré. Wikipédia : les codes UP-1 à UP-10 appartenaient à des districts qui se trouvent aujourd'hui dans l'Uttarakhand. |
| UP 08 | prefix | alphanumeric | Tehri | Uttar Pradesh | non | Retiré. Wikipédia : les codes UP-1 à UP-10 appartenaient à des districts qui se trouvent aujourd'hui dans l'Uttarakhand. |
| UP 09 | prefix | alphanumeric | Uttarkashi | Uttar Pradesh | non | Retiré. Wikipédia : les codes UP-1 à UP-10 appartenaient à des districts qui se trouvent aujourd'hui dans l'Uttarakhand. |
| UP 10 | prefix | alphanumeric | Haridwar | Uttar Pradesh | non | Retiré. Wikipédia : les codes UP-1 à UP-10 appartenaient à des districts qui se trouvent aujourd'hui dans l'Uttarakhand. |
| UP 11 | prefix | alphanumeric | Saharanpur | Uttar Pradesh | oui |  |
| UP 12 | prefix | alphanumeric | Muzaffarnagar | Uttar Pradesh | oui |  |
| UP 13 | prefix | alphanumeric | Bulandshahr | Uttar Pradesh | oui |  |
| UP 14 | prefix | alphanumeric | Ghaziabad | Uttar Pradesh | oui |  |
| UP 15 | prefix | alphanumeric | Meerut | Uttar Pradesh | oui |  |
| UP 16 | prefix | alphanumeric | Noida | Uttar Pradesh | oui |  |
| UP 17 | prefix | alphanumeric | Baghpat | Uttar Pradesh | oui |  |
| UP 19 | prefix | alphanumeric | Shamli | Uttar Pradesh | oui |  |
| UP 20 | prefix | alphanumeric | Bijnor | Uttar Pradesh | oui |  |
| UP 21 | prefix | alphanumeric | Moradabad | Uttar Pradesh | oui |  |
| UP 22 | prefix | alphanumeric | Rampur | Uttar Pradesh | oui |  |
| UP 23 | prefix | alphanumeric | Amroha | Uttar Pradesh | oui |  |
| UP 24 | prefix | alphanumeric | Badaun | Uttar Pradesh | oui |  |
| UP 25 | prefix | alphanumeric | Bareilly | Uttar Pradesh | oui |  |
| UP 26 | prefix | alphanumeric | Pilibhit | Uttar Pradesh | oui |  |
| UP 27 | prefix | alphanumeric | Shahjahanpur | Uttar Pradesh | oui |  |
| UP 30 | prefix | alphanumeric | Hardoi | Uttar Pradesh | oui |  |
| UP 31 | prefix | alphanumeric | Lakhimpur | Uttar Pradesh | oui |  |
| UP 32 | prefix | alphanumeric | Lucknow | Uttar Pradesh | oui |  |
| UP 33 | prefix | alphanumeric | Raebareli | Uttar Pradesh | oui |  |
| UP 34 | prefix | alphanumeric | Sitapur | Uttar Pradesh | oui |  |
| UP 35 | prefix | alphanumeric | Unnao | Uttar Pradesh | oui |  |
| UP 36 | prefix | alphanumeric | Amethi | Uttar Pradesh | oui |  |
| UP 37 | prefix | alphanumeric | Hapur | Uttar Pradesh | oui |  |
| UP 38 | prefix | alphanumeric | Bahjoi | Uttar Pradesh | oui |  |
| UP 40 | prefix | alphanumeric | Bahraich | Uttar Pradesh | oui |  |
| UP 41 | prefix | alphanumeric | Barabanki | Uttar Pradesh | oui |  |
| UP 42 | prefix | alphanumeric | Ayodhya | Uttar Pradesh | oui |  |
| UP 43 | prefix | alphanumeric | Gonda | Uttar Pradesh | oui |  |
| UP 44 | prefix | alphanumeric | Sultanpur | Uttar Pradesh | oui |  |
| UP 45 | prefix | alphanumeric | Akbarpur | Uttar Pradesh | oui |  |
| UP 46 | prefix | alphanumeric | Shravasti | Uttar Pradesh | oui |  |
| UP 47 | prefix | alphanumeric | Balrampur | Uttar Pradesh | oui |  |
| UP 50 | prefix | alphanumeric | Azamgarh | Uttar Pradesh | oui |  |
| UP 51 | prefix | alphanumeric | Basti | Uttar Pradesh | oui |  |
| UP 52 | prefix | alphanumeric | Deoria | Uttar Pradesh | oui |  |
| UP 53 | prefix | alphanumeric | Gorakhpur | Uttar Pradesh | oui |  |
| UP 54 | prefix | alphanumeric | Mau | Uttar Pradesh | oui |  |
| UP 55 | prefix | alphanumeric | Siddharthnagar | Uttar Pradesh | oui |  |
| UP 56 | prefix | alphanumeric | Maharajganj | Uttar Pradesh | oui |  |
| UP 57 | prefix | alphanumeric | Padrauna | Uttar Pradesh | oui |  |
| UP 58 | prefix | alphanumeric | Khalilabad | Uttar Pradesh | oui |  |
| UP 60 | prefix | alphanumeric | Ballia | Uttar Pradesh | oui |  |
| UP 61 | prefix | alphanumeric | Ghazipur | Uttar Pradesh | oui |  |
| UP 62 | prefix | alphanumeric | Jaunpur | Uttar Pradesh | oui |  |
| UP 63 | prefix | alphanumeric | Mirzapur | Uttar Pradesh | oui |  |
| UP 64 | prefix | alphanumeric | Robertsganj | Uttar Pradesh | oui |  |
| UP 65 | prefix | alphanumeric | Varanasi | Uttar Pradesh | oui |  |
| UP 66 | prefix | alphanumeric | Gyanpur | Uttar Pradesh | oui |  |
| UP 67 | prefix | alphanumeric | Chandauli | Uttar Pradesh | oui |  |
| UP 70 | prefix | alphanumeric | Prayagraj | Uttar Pradesh | oui |  |
| UP 71 | prefix | alphanumeric | Fatehpur | Uttar Pradesh | oui |  |
| UP 72 | prefix | alphanumeric | Pratapgarh | Uttar Pradesh | oui |  |
| UP 73 | prefix | alphanumeric | Manjhanpur | Uttar Pradesh | oui |  |
| UP 74 | prefix | alphanumeric | Kannauj | Uttar Pradesh | oui |  |
| UP 75 | prefix | alphanumeric | Etawah | Uttar Pradesh | oui |  |
| UP 76 | prefix | alphanumeric | Farrukhabad | Uttar Pradesh | oui |  |
| UP 77 | prefix | alphanumeric | Akbarpur | Uttar Pradesh | oui |  |
| UP 78 | prefix | alphanumeric | Kanpur | Uttar Pradesh | oui |  |
| UP 79 | prefix | alphanumeric | Auraiya | Uttar Pradesh | oui |  |
| UP 80 | prefix | alphanumeric | Agra | Uttar Pradesh | oui |  |
| UP 81 | prefix | alphanumeric | Aligarh | Uttar Pradesh | oui |  |
| UP 82 | prefix | alphanumeric | Etah | Uttar Pradesh | oui |  |
| UP 83 | prefix | alphanumeric | Firozabad | Uttar Pradesh | oui |  |
| UP 84 | prefix | alphanumeric | Mainpuri | Uttar Pradesh | oui |  |
| UP 85 | prefix | alphanumeric | Mathura | Uttar Pradesh | oui |  |
| UP 86 | prefix | alphanumeric | Hathras | Uttar Pradesh | oui |  |
| UP 87 | prefix | alphanumeric | Kasganj | Uttar Pradesh | oui |  |
| UP 90 | prefix | alphanumeric | Banda | Uttar Pradesh | oui |  |
| UP 91 | prefix | alphanumeric | Hamirpur | Uttar Pradesh | oui |  |
| UP 92 | prefix | alphanumeric | Jalaun | Uttar Pradesh | oui |  |
| UP 93 | prefix | alphanumeric | Jhansi | Uttar Pradesh | oui |  |
| UP 94 | prefix | alphanumeric | Lalitpur | Uttar Pradesh | oui |  |
| UP 95 | prefix | alphanumeric | Mahoba | Uttar Pradesh | oui |  |
| UP 96 | prefix | alphanumeric | Chitrakoot Dham | Uttar Pradesh | oui |  |
| WB 01 | prefix | alphanumeric | Beltala (deux-roues) | Bengale-Occidental | oui |  |
| WB 02 | prefix | alphanumeric | Beltala (véhicules privés à quatre roues) | Bengale-Occidental | non | Retiré ; la liste de Wikipédia signale l'abandon ou le remplacement de cette série. |
| WB 03 | prefix | alphanumeric | Beltala (véhicules commerciaux de transport de marchandises) | Bengale-Occidental | non | Retiré ; la liste de Wikipédia signale l'abandon ou le remplacement de cette série. |
| WB 04 | prefix | alphanumeric | Beltala (véhicules commerciaux de transport de passagers) | Bengale-Occidental | oui |  |
| WB 05 | prefix | alphanumeric | Kasba (véhicules commerciaux) | Bengale-Occidental | oui |  |
| WB 06 | prefix | alphanumeric | Kasba (véhicules privés) | Bengale-Occidental | non | Retiré ; la liste de Wikipédia signale l'abandon ou le remplacement de cette série. |
| WB 07 | prefix | alphanumeric | Salt Lake (véhicules commerciaux) | Bengale-Occidental | non | Retiré ; la liste de Wikipédia signale l'abandon ou le remplacement de cette série. |
| WB 08 | prefix | alphanumeric | Salt Lake (véhicules privés) | Bengale-Occidental | non | Retiré ; la liste de Wikipédia signale l'abandon ou le remplacement de cette série. |
| WB 09 | prefix | alphanumeric | Behala (véhicules commerciaux) | Bengale-Occidental | non | Retiré ; la liste de Wikipédia signale l'abandon ou le remplacement de cette série. |
| WB 10 | prefix | alphanumeric | Behala (véhicules privés) | Bengale-Occidental | non | Retiré ; la liste de Wikipédia signale l'abandon ou le remplacement de cette série. |
| WB 11 | prefix | alphanumeric | Howrah (véhicules commerciaux) | Bengale-Occidental | non | Retiré ; la liste de Wikipédia signale l'abandon ou le remplacement de cette série. |
| WB 12 | prefix | alphanumeric | Howrah (véhicules privés) | Bengale-Occidental | non | Retiré ; la liste de Wikipédia signale l'abandon ou le remplacement de cette série. |
| WB 13 | prefix | alphanumeric | Uluberia (véhicules commerciaux) | Bengale-Occidental | non | Retiré ; la liste de Wikipédia signale l'abandon ou le remplacement de cette série. |
| WB 14 | prefix | alphanumeric | Uluberia (véhicules privés) | Bengale-Occidental | non | Retiré ; la liste de Wikipédia signale l'abandon ou le remplacement de cette série. |
| WB 15 | prefix | alphanumeric | Chinsurah (véhicules commerciaux) | Bengale-Occidental | non | Retiré ; la liste de Wikipédia signale l'abandon ou le remplacement de cette série. |
| WB 16 | prefix | alphanumeric | Chinsurah (véhicules privés) | Bengale-Occidental | non | Retiré ; la liste de Wikipédia signale l'abandon ou le remplacement de cette série. |
| WB 17 | prefix | alphanumeric | Serampore (véhicules commerciaux) | Bengale-Occidental | oui |  |
| WB 18 | prefix | alphanumeric | Serampore (véhicules privés) | Bengale-Occidental | non | Retiré ; la liste de Wikipédia signale l'abandon ou le remplacement de cette série. |
| WB 19 | prefix | alphanumeric | Alipore (véhicules commerciaux) | Bengale-Occidental | oui |  |
| WB 20 | prefix | alphanumeric | Alipore (véhicules privés) | Bengale-Occidental | non | Retiré ; la liste de Wikipédia signale l'abandon ou le remplacement de cette série. |
| WB 21 | prefix | alphanumeric | Basirhat (véhicules commerciaux) | Bengale-Occidental | oui |  |
| WB 22 | prefix | alphanumeric | Basirhat (véhicules privés) | Bengale-Occidental | oui |  |
| WB 23 | prefix | alphanumeric | Barrackpore (véhicules commerciaux) | Bengale-Occidental | oui |  |
| WB 24 | prefix | alphanumeric | Barrackpore (véhicules privés) | Bengale-Occidental | non | Retiré ; la liste de Wikipédia signale l'abandon ou le remplacement de cette série. |
| WB 25 | prefix | alphanumeric | Barasat (véhicules commerciaux) | Bengale-Occidental | non | Retiré ; la liste de Wikipédia signale l'abandon ou le remplacement de cette série. |
| WB 26 | prefix | alphanumeric | Barasat (véhicules privés) | Bengale-Occidental | non | Retiré ; la liste de Wikipédia signale l'abandon ou le remplacement de cette série. |
| WB 27 | prefix | alphanumeric | Bangaon (véhicules commerciaux) | Bengale-Occidental | oui |  |
| WB 28 | prefix | alphanumeric | Bangaon (véhicules privés) | Bengale-Occidental | oui |  |
| WB 29 | prefix | alphanumeric | Tamluk (véhicules commerciaux) | Bengale-Occidental | oui |  |
| WB 30 | prefix | alphanumeric | Tamluk (véhicules privés) | Bengale-Occidental | oui |  |
| WB 31 | prefix | alphanumeric | Contai (véhicules commerciaux) | Bengale-Occidental | non | Retiré ; la liste de Wikipédia signale l'abandon ou le remplacement de cette série. |
| WB 32 | prefix | alphanumeric | Contai (véhicules privés) | Bengale-Occidental | oui |  |
| WB 33 | prefix | alphanumeric | Medinipur (véhicules commerciaux) | Bengale-Occidental | oui |  |
| WB 34 | prefix | alphanumeric | Medinipur (véhicules privés) | Bengale-Occidental | oui |  |
| WB 35 | prefix | alphanumeric | Kharagpur (véhicules commerciaux) | Bengale-Occidental | oui |  |
| WB 36 | prefix | alphanumeric | Kharagpur (véhicules privés) | Bengale-Occidental | oui |  |
| WB 37 | prefix | alphanumeric | Asansol (véhicules commerciaux) | Bengale-Occidental | oui |  |
| WB 38 | prefix | alphanumeric | Asansol (véhicules privés) | Bengale-Occidental | oui |  |
| WB 39 | prefix | alphanumeric | Durgapur (véhicules commerciaux) ; les bus de la SBSTC y sont également immatriculés. | Bengale-Occidental | oui |  |
| WB 40 | prefix | alphanumeric | Durgapur (véhicules privés) | Bengale-Occidental | oui |  |
| WB 41 | prefix | alphanumeric | Bardhaman (véhicules commerciaux) | Bengale-Occidental | oui |  |
| WB 42 | prefix | alphanumeric | Bardhaman (véhicules privés) | Bengale-Occidental | oui |  |
| WB 43 | prefix | alphanumeric | Kalna (véhicules commerciaux) | Bengale-Occidental | oui |  |
| WB 44 | prefix | alphanumeric | Kalna (véhicules privés) | Bengale-Occidental | oui |  |
| WB 45 | prefix | alphanumeric | Rampurhat (véhicules commerciaux) | Bengale-Occidental | oui |  |
| WB 46 | prefix | alphanumeric | Rampurhat (véhicules privés) | Bengale-Occidental | oui |  |
| WB 47 | prefix | alphanumeric | Bolpur (véhicules commerciaux) | Bengale-Occidental | oui |  |
| WB 48 | prefix | alphanumeric | Bolpur (véhicules privés) | Bengale-Occidental | oui |  |
| WB 49 | prefix | alphanumeric | Jhargram (véhicules commerciaux) | Bengale-Occidental | oui |  |
| WB 50 | prefix | alphanumeric | Jhargram (véhicules privés) | Bengale-Occidental | oui |  |
| WB 51 | prefix | alphanumeric | Krishnanagar (véhicules commerciaux) | Bengale-Occidental | oui |  |
| WB 52 | prefix | alphanumeric | Krishnanagar (véhicules privés) | Bengale-Occidental | oui |  |
| WB 53 | prefix | alphanumeric | Birbhum (véhicules commerciaux) | Bengale-Occidental | oui |  |
| WB 54 | prefix | alphanumeric | Birbhum (véhicules privés) | Bengale-Occidental | oui |  |
| WB 55 | prefix | alphanumeric | Purulia (véhicules commerciaux) | Bengale-Occidental | oui |  |
| WB 56 | prefix | alphanumeric | Purulia (véhicules privés) | Bengale-Occidental | oui |  |
| WB 57 | prefix | alphanumeric | Murshidabad (véhicules commerciaux) | Bengale-Occidental | oui |  |
| WB 58 | prefix | alphanumeric | Murshidabad (véhicules privés) | Bengale-Occidental | oui |  |
| WB 59 | prefix | alphanumeric | Raiganj (véhicules commerciaux) | Bengale-Occidental | oui |  |
| WB 60 | prefix | alphanumeric | Raiganj (véhicules privés) | Bengale-Occidental | oui |  |
| WB 61 | prefix | alphanumeric | Balurghat (véhicules commerciaux) | Bengale-Occidental | oui |  |
| WB 62 | prefix | alphanumeric | Balurghat (véhicules privés) | Bengale-Occidental | oui |  |
| WB 63 | prefix | alphanumeric | Cooch Behar (véhicules commerciaux) ; les bus de la NBSTC y sont également immatriculés. | Bengale-Occidental | oui |  |
| WB 64 | prefix | alphanumeric | Cooch Behar (véhicules privés) | Bengale-Occidental | oui |  |
| WB 65 | prefix | alphanumeric | Ville de Malda (véhicules commerciaux) | Bengale-Occidental | oui |  |
| WB 66 | prefix | alphanumeric | Ville de Malda (véhicules privés) | Bengale-Occidental | oui |  |
| WB 67 | prefix | alphanumeric | Bankura (véhicules commerciaux) | Bengale-Occidental | oui |  |
| WB 68 | prefix | alphanumeric | Bankura (véhicules privés) | Bengale-Occidental | oui |  |
| WB 69 | prefix | alphanumeric | Alipurduar (véhicules commerciaux) | Bengale-Occidental | oui |  |
| WB 70 | prefix | alphanumeric | Alipurduar (véhicules privés) | Bengale-Occidental | oui |  |
| WB 71 | prefix | alphanumeric | Jalpaiguri (véhicules commerciaux) | Bengale-Occidental | oui |  |
| WB 72 | prefix | alphanumeric | Jalpaiguri (véhicules privés) | Bengale-Occidental | oui |  |
| WB 73 | prefix | alphanumeric | Siliguri (véhicules commerciaux) | Bengale-Occidental | non | Retiré ; la liste de Wikipédia signale l'abandon ou le remplacement de cette série. |
| WB 74 | prefix | alphanumeric | Siliguri (véhicules privés) | Bengale-Occidental | non | Retiré ; la liste de Wikipédia signale l'abandon ou le remplacement de cette série. |
| WB 75 | prefix | alphanumeric | Katwa (véhicules privés et commerciaux) | Bengale-Occidental | oui |  |
| WB 76 | prefix | alphanumeric | Darjeeling (véhicules commerciaux) | Bengale-Occidental | oui |  |
| WB 77 | prefix | alphanumeric | Darjeeling (véhicules privés) | Bengale-Occidental | oui |  |
| WB 78 | prefix | alphanumeric | Kalimpong (véhicules commerciaux) | Bengale-Occidental | oui |  |
| WB 79 | prefix | alphanumeric | Kalimpong (véhicules privés) | Bengale-Occidental | oui |  |
| WB 80 | prefix | alphanumeric | Manbazar (véhicules privés et commerciaux) | Bengale-Occidental | oui |  |
| WB 81 | prefix | alphanumeric | Raghunathpur (véhicules commerciaux) | Bengale-Occidental | oui |  |
| WB 82 | prefix | alphanumeric | Raghunathpur (véhicules privés) | Bengale-Occidental | oui |  |
| WB 83 | prefix | alphanumeric | Chanchal (véhicules commerciaux) | Bengale-Occidental | oui |  |
| WB 84 | prefix | alphanumeric | Chanchal (véhicules privés) | Bengale-Occidental | oui |  |
| WB 85 | prefix | alphanumeric | Mathabhanga (véhicules commerciaux) | Bengale-Occidental | oui |  |
| WB 86 | prefix | alphanumeric | Mathabhanga (véhicules privés) | Bengale-Occidental | oui |  |
| WB 87 | prefix | alphanumeric | Bishnupur (véhicules commerciaux) | Bengale-Occidental | oui |  |
| WB 88 | prefix | alphanumeric | Bishnupur (véhicules privés) | Bengale-Occidental | oui |  |
| WB 89 | prefix | alphanumeric | Kalyani (véhicules commerciaux) | Bengale-Occidental | oui |  |
| WB 90 | prefix | alphanumeric | Kalyani (véhicules privés) | Bengale-Occidental | oui |  |
| WB 91 | prefix | alphanumeric | Islampur (véhicules commerciaux) | Bengale-Occidental | oui |  |
| WB 92 | prefix | alphanumeric | Islampur (véhicules privés) | Bengale-Occidental | oui |  |
| WB 93 | prefix | alphanumeric | Jangipur (véhicules commerciaux) | Bengale-Occidental | oui |  |
| WB 94 | prefix | alphanumeric | Jangipur (véhicules privés) | Bengale-Occidental | oui |  |
| WB 95 | prefix | alphanumeric | Baruipur (véhicules commerciaux) | Bengale-Occidental | oui |  |
| WB 96 | prefix | alphanumeric | Baruipur (véhicules privés) | Bengale-Occidental | oui |  |
| WB 97 | prefix | alphanumeric | Diamond Harbour (véhicules commerciaux) | Bengale-Occidental | oui |  |
| WB 98 | prefix | alphanumeric | Canning (tous véhicules) | Bengale-Occidental | oui |  |
| WB 99 | prefix | alphanumeric | Kandi (véhicules privés et commerciaux) | Bengale-Occidental | oui |  |
