# Thaïlande (TH)

## Système actuel
Immatriculation assurée par le Department of Land Transport. Voitures particulières : lettres de série et jusqu'à quatre chiffres, avec en dessous le nom de la province écrit en toutes lettres en écriture thaïe ; sur les motos, il figure sur la ligne du milieu. Les plaques des bus et des camions portent en outre « THAILAND » et un code numérique de la province.

## Jeu de données
- 77 noms de provinces (76 provinces et Bangkok) plus Betong (district situé à Yala), `position: suffix` (sous le numéro ; les quatre valeurs autorisées ne prévoient pas « en dessous »).
- 77 codes numériques pour les bus/camions, `position: embedded`. Betong n'a pas de code numérique.
- 3 abréviations historiques attestées.
- `parent_region` vaut « Thaïlande » (aucun niveau administratif au-dessus de la province) ; pour Betong, c'est la province de Yala.

## Cas particuliers
- Les lettres de série désignent la catégorie du véhicule et non la région ; elles ne sont pas enregistrées.
- Les codes numériques ne sont identiques ni à ISO 3166-2:TH ni aux codes du ministère de l'Intérieur.
- Les plaques destinées à l'étranger (translittération latine avec « THAILAND ») affichent le code numérique de la province en bas à droite.

## Lacunes
- Abréviations des provinces avant 1975 : seule ก.ท. est attestée ; aucune liste complète des abréviations alors utilisées sur les plaques n'a été trouvée.
- De 1997 à 1998, des noms de provinces abrégés étaient en usage ; seuls les exemples กทม et ชม sont attestés.
- Codes numériques : la deuxième source est une observation de 2009 (Fuller). Pour Bueng Kan (38, depuis 2011), il n'existe qu'une seule source relative aux plaques ; le système GPS du DLT utilise une autre numérotation, à trois chiffres (309 dans ce système).
