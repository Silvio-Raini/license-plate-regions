# Algérie (DZ)

## Système actuel
Depuis 1975 purement numérique: numéro de série, groupe à trois chiffres (classe et année du véhicule), à la fin de la Wilaya à deux chiffres. La wilaya est listée comme `suffix`. Les codes `01` à `58` sont attribués. Depuis janvier 2022, les codes `49` à `58` s'appliquent aux wilayas créées en 2019.

## Jeu de données
104 entrées: 58 actives, 46 non actives.

- `01`–`58`: wilayas courantes.
- `59`–`69`: spécifié dans le journal officiel du 15 juillet 2026, attribution à partir du 1er janvier 2027. Non encore en usage le 30 décembre 2026, donc `is_active: false`.
- `91`–`94`: Codes départementaux français 1951-1957.
- `9A`–`9M`, `9R`, `9T`, `8A`, `8B`: codes départementaux 1957-1963.
- `A`–`T` sans `I`, `N`, `O`, `P`, `Q`, `U`: Préfixes de la lettre de 1963 jusqu'au passage en 1975.

## Non enregistré
- `AL`: Code pays jusqu'en 1951, pas de code régional. Le numéro derrière il faisait référence à des séries, pas aux trois départements.
- Diplomates, Militaires, Présidence, `WW`, Transit.
- Classe de véhicule et année de fabrication dans le groupe intermédiaire.

## Lacunes
- `9N` (Aumale) et `9P` (Bougie) : une source mentionne ces codes pour 1958–1959, Wikipédia en allemand dit qu'ils n'ont pas été émis. Non inclus.
- Que la série de lettres ait pris fin en 1975 ou seulement en 1976 n'est pas cohérente dans les sources. Le dossier contient le décret du 23 juin 1975.
- Un numéro unifié national sans wilaya annoncé était en préparation fin 2022 et de nouveau en 2025 ; Une date d’introduction n’est pas documentée dans les sources consultées.
