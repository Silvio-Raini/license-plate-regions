# Soudan (SD)

- Continent: Afrique
- Entrées: 5 (5 actifs, 0 inactifs)
- Données: [`SD.json`](../../data/countries/SD.json)
- Notes: [`SD.md`](../../notes/SD.md)
- Sources: [`SD.md`](../../sources/SD.md)

## Informations complémentaires

# Soudan (SD)

## Système actuel
Plaques bilingues depuis 2009. A gauche il y a un numéro et le code de l'état, arabe en haut et latin en bas, et à droite le numéro de séquence. Le code d'état n'est pas au tout début, donc `embedded`. Le numéro qui le précède n'est pas expliqué dans les sources.

## Jeu de données
5 entrées, toutes actives :
- `KH` et `خ` : Khartoum. Documenté à plusieurs reprises, Wikipédia mentionne spécifiquement ce couple.
- `G` : Al Jazirah, latin sur planches de la série 2009.
- `RS` et `ب ح` : État de la Mer Rouge.

## Non enregistré
- Gouvernement, police, armée, diplomates, ONU, `GOV`, `C.D.`
- Indiquez les abréviations ISO, telles que `SD-KH`. Ce ne sont pas des codes de protection.

## Lacunes
- Une liste officielle complète des codes d'État pour les 18 États n'a pas été trouvée. Non inclus car seules des preuves incertaines ou contradictoires :
- `NS` : Global License Plates nomme Northern State, un logiciel de reconnaissance nomme River Nile, un autre site nomme des lieux contradictoires.
- `NK`, `WK`, `WN`, `ج`, `ش`, `ش ك`, `غ ك`, `و د` : mentionnés uniquement comme observation d'un logiciel, sans seconde attribution publiée.
- `ك` pour Kassala : juste une page collector.
- Les anciennes lettres provinciales arabes antérieures à 2009 sont décrites comme un système, mais à part `خ`, elles ne sont pas étiquetées. Une liste sans lettres lisibles des noms, entre autres, Bahr al-Ghazal, Nil Bleu, Équatoria oriental, Gezira, Jonglei, Lacs, Haut-Nil et Équatoria occidental. Les provinces du sud font partie du SS depuis 2011.
- A partir de 1958, Plate Atlas donne les codes lettres de Khartoum, du Nil Bleu et de la Mer Rouge, sans les caractères eux-mêmes.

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

## Codes

| Code | Position | Type | Région | Région parente | Actif | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| KH | embedded | letters | Khartoum | Sudan | oui | Depuis 2009. Code latin de l'État dans le champ de gauche, sous le خ arabe. Il est précédé d'un chiffre dont les sources n'expliquent pas la signification. |
| خ | embedded | letters | Khartoum | Sudan | oui | Depuis 2009. Code arabe de l'État dans le champ de gauche, au-dessus du KH latin. Les anciennes plaques entièrement en arabe portaient également خ pour Khartoum. |
| G | embedded | letters | Al Jazirah | Sudan | oui | Depuis 2009. Code d'État latin pour Al Jazirah, attesté par worldlicenseplates et Plate Atlas. La lettre arabe correspondante n'est pas reproduite comme inscription de plaque dans ces sources. |
| RS | embedded | letters | Red Sea | Sudan | oui | Depuis 2009. Code d'État latin pour l'État fédéré de la mer Rouge. Sur une plaque photographiée, ب ح figure au-dessus en arabe. |
| ب ح | embedded | letters | Red Sea | Sudan | oui | Depuis 2009. Code d'État arabe au-dessus du RS latin, sur la plaque avec un espacement entre les lettres. |
