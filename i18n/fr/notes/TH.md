# Thaïlande (TH)

## Système actuel
Immatriculation par le Department of Land Transport. Voitures particulières : lettres de série et jusqu'à quatre chiffres, en dessous le nom complet de la province en écriture thaïe ; pour les motos, il figure sur la ligne du milieu. Les plaques des bus et des camions portent en plus "THAILAND" et un code numérique de la province.

## Jeu de données
- 77 noms de provinces (76 provinces et Bangkok) plus Betong (district de Yala), `position: suffix` (en dessous du numéro ; les quatre valeurs autorisées n'ont pas de « dessous »).
- 77 codes numériques pour bus/camion, `position: embedded`. Betong n'a pas de code numérique.
- 3 abréviations historiques documentées.
- `parent_region` est « Thaïlande » (pas de niveau administratif au-dessus de la province) ; près de Betong la province de Yala.

## Cas particuliers
- Les lettres de série indiquent la classe du véhicule, et non la région, et ne sont pas enregistrées.
- Les codes numériques ne sont pas identiques à la norme ISO 3166-2:TH ou aux codes du Ministère de l'Intérieur.
- Les plaques pour l'étranger (translittération latine avec "THAILAND") affichent le code numérique de la province en bas à droite.

## Lacunes
- Abréviations provinciales avant 1975 : seulement ก.ท. est documenté ; Une liste complète des abréviations utilisées sur les plaques à l’époque n’a pas été trouvée.
- Des noms provinciaux abrégés étaient utilisés en 1997-1998; Seuls les exemples กทม et ชม sont documentés.
- Codes numériques : la deuxième source est une observation de 2009 (Fuller). Pour Bueng Kan (38 ans, depuis 2011), il n’existe qu’une seule source de plaque ; le système GPS DLT utilise un compte différent à trois chiffres (là 309).
