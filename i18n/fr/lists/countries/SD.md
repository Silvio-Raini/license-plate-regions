# Soudan (SD)

- Continent : Afrique
- Entrées : 5 (5 actives, 0 inactive)
- Données : [`SD.json`](../../data/countries/SD.json)
- Notes : [`SD.md`](../../notes/SD.md)
- Sources : [`SD.md`](../../sources/SD.md)

## Informations complémentaires

# Soudan (SD)

## Système actuel
Plaques bilingues depuis 2009. À gauche figurent un chiffre et le code de l'État, en arabe en haut et en caractères latins en dessous ; à droite, le numéro d'ordre. Le code de l'État ne se trouve pas tout au début, d'où `embedded`. Le chiffre qui le précède n'est pas expliqué dans les sources.

## Jeu de données
5 entrées, toutes actives :
- `KH` et `خ` : Khartoum. Attesté à plusieurs reprises ; Wikipédia mentionne explicitement cette paire.
- `G` : Al Jazirah, en caractères latins sur les plaques de la série de 2009.
- `RS` et `ب ح` : État de la mer Rouge.

## Non enregistré
- Gouvernement, police, armée, diplomates, ONU, `GOV`, `C.D.`
- Les codes ISO des États, par exemple `SD-KH`. Ce ne sont pas des codes de plaque.

## Lacunes
- Aucune liste officielle complète des codes d'État pour l'ensemble des 18 États n'a été trouvée. Non inclus, car les seules attestations sont incertaines ou contradictoires :
  - `NS` : Global License Plates indique Northern State, un logiciel de reconnaissance indique River Nile et un autre site indique des lieux contradictoires.
  - `NK`, `WK`, `WN`, `ج`, `ش`, `ش ك`, `غ ك`, `و د` : mentionnés uniquement comme observations d'un logiciel, sans deuxième attribution publiée.
  - `ك` pour Kassala : un seul site de collectionneur.
- Les anciennes lettres arabes des provinces, antérieures à 2009, sont décrites en tant que système, mais, à l'exception de `خ`, leur inscription n'est pas attestée. Une liste sans lettres lisibles cite notamment Bahr al-Ghazal, Blue Nile, Eastern Equatoria, Gezira, Jonglei, Lakes, Upper Nile et Western Equatoria. Les provinces du sud appartiennent à SS depuis 2011.
- Plate Atlas mentionne des codes alphabétiques pour Khartoum, Blue Nile et Red Sea à partir de 1958, sans donner les caractères eux-mêmes.

## Sources

# Sources SD

- https://en.wikipedia.org/wiki/Vehicle_registration_plates_of_Sudan
- https://plateatlas.org/countries/sd/
- https://globallicenseplates.com/en/countries/sudan/
- https://globallicenseplates.com/en/countries/sudan/region-codes/
- https://globallicenseplates.com/en/codes/sudan/خ/
- https://pub.dev/documentation/license_plate/latest/alphabet_src_countries_sudan_alphabets/SudanAlphabets-class.html
- https://github.com/amolood/sudan-alpr-ai
- https://www.plateshack.com/y2k/Sudan/sudany2k.htm
- http://www.authorandbookinfo.com/kingkong/where/sud.htm
- http://www.worldlicenseplates.com/world/AF_SUDA.html

## Codes d'immatriculation

| Code | Position | Type | Région | Région de rattachement | Actif | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| KH | embedded | letters | Khartoum | Soudan | oui | Depuis 2009. Code d'État latin dans le champ de gauche, sous le خ arabe. Il est précédé d'un chiffre dont les sources n'expliquent pas la signification. |
| خ | embedded | letters | Khartoum | Soudan | oui | Depuis 2009. Code d'État arabe dans le champ de gauche, au-dessus du KH latin. Des plaques plus anciennes, entièrement en arabe, portaient elles aussi خ pour Khartoum. |
| G | embedded | letters | Al Jazirah | Soudan | oui | Depuis 2009. Code d'État latin pour Al Jazirah, attesté par worldlicenseplates et Plate Atlas. Ces sources ne reproduisent pas la lettre arabe correspondante comme inscription de plaque. |
| RS | embedded | letters | Mer Rouge | Soudan | oui | Depuis 2009. Code d'État latin pour l'État de la mer Rouge. Sur une plaque photographiée, ب ح figure au-dessus en arabe. |
| ب ح | embedded | letters | Mer Rouge | Soudan | oui | Depuis 2009. Code d'État arabe au-dessus du RS latin, avec un espace entre les lettres sur la plaque. |
