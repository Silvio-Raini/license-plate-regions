# Algérie (DZ)

## Système actuel
Purement numérique depuis 1975 : numéro d'ordre, groupe de trois chiffres (catégorie de véhicule et année), puis la wilaya à deux chiffres à la fin. La wilaya figure comme `suffix`. Les codes `01` à `58` sont attribués. Depuis janvier 2022, les codes `49` à `58` s'appliquent aux wilayas créées en 2019.

## Jeu de données
104 entrées : 58 actives, 46 inactives.

- `01`–`58` : wilayas actuelles.
- `59`–`69` : fixés au Journal officiel du 15 juillet 2026, attribution à partir du 1er janvier 2027. Pas encore en usage au 30 décembre 2026, d'où `is_active: false`.
- `91`–`94` : codes départementaux français, 1951–1957.
- `9A`–`9M`, `9R`, `9T`, `8A`, `8B` : codes départementaux, 1957–1963.
- `A`–`T`, sauf `I`, `N`, `O`, `P`, `Q`, `U` : préfixes alphabétiques de 1963 jusqu'au changement de système en 1975.

## Non enregistré
- `AL` : identifiant national jusqu'en 1951, et non un code régional. Le chiffre qui le suivait désignait des séries, et non les trois départements.
- Diplomates, armée, présidence, `WW`, transit.
- Catégorie de véhicule et année de construction dans le groupe central.

## Lacunes
- `9N` (Aumale) et `9P` (Bougie) : une source indique ces codes pour 1958–1959, tandis que Wikipédia en allemand affirme qu'ils n'ont pas été attribués. Non inclus.
- Les sources divergent sur la fin de la série alphabétique, dès 1975 ou seulement en 1976. Le jeu de données mentionne l'arrêté du 23 juin 1975.
- Un numéro national unique sans wilaya, qui avait été annoncé, était en préparation fin 2022 puis de nouveau en 2025 ; aucune date d'introduction n'est attestée dans les sources consultées.
