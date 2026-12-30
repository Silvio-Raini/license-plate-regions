# Allemagne (DE)

## Système

- Le symbole distinctif (1 à 3 lettres, également avec Ä, Ö, Ü) se trouve à l'avant et indique la circonscription d'enregistrement (district ou ville indépendante).
- Depuis le 1er novembre 2012, une commune peut délivrer plusieurs caractères (libéralisation des plaques d'immatriculation, "anciennes plaques d'immatriculation"). Un caractère peut aussi appartenir à plusieurs quartiers.

## Statut des données

769 caractères : 714 actifs, 55 non actifs.

- Non actif : 52 caractères expirants ainsi que OVP, UER et WBG (définis selon KBA, mais pas de sortie).
- 28 caractères actifs expirent également dans un district antérieur (par exemple AM, C, L, HZ). C'est dans `notes`.

## Modélisation

- Un objet par caractère. Plusieurs districts sont séparés par des « / » dans `region_name`, et en BK il y a aussi deux pays dans `parent_region`.
- Les annulations antérieures d'une enseigne encore active aujourd'hui dans certains quartiers anciens (à l'exception de ceux mentionnés par la KBA) ne sont pas enregistrées.

## Cas particuliers

- SNH : de nouveau actif depuis le 1er octobre 2026 (expirant toujours dans la liste KBA à partir du 16 avril 2026).
- VIB : ajout du district de Mühldorf a.Inn (problème documenté depuis le 2 janvier 2019, absent de la liste KBA).
- MU (arrondissement de Munich, depuis le 19 janvier 2026) et MUC (Ville de Munich) sont de nouvelles abréviations.
- BU, SPR, NRÜ : Retour dans la région de Hanovre annoncé pour 2027, toujours `is_active: false`.

## Exclus

- Plaques d'immatriculation fédérales, étatiques, policières, militaires et diplomatiques (BD, BP, BW, BWL, BYL, BBL, HEL, LSA, LSN, MVL, NL, NRW, RPL, SAL, SH, THL, THW, X, Y, 0).
- ROH (Rotenburg à Hanovre) : entièrement échangé en 1995.
- Plaques d'immatriculation avant 1956 et plaques d'immatriculation de la RDA.
- "AG" : entrée vide dans une liste Wikipédia, sans preuve.

## Lacunes

- La dernière liste KBA (au 5 décembre 2026) n'était pas disponible. Le texte du numéro du 16 avril 2026 a été utilisé ; seule la section A a été comparée à la version du 5 décembre 2026 (identique).
- Les données de réintroduction et d'abrogation et les données « Dérivées de » proviennent uniquement de Wikipédia.
