# Irlande (IE)

91 entrées : 31 actives, 60 historiques.

## Système actuel
- Depuis 2013 `261-D-12345` (année, semestre, abréviation, numéro d'ordre), auparavant à partir de 1987 `87-D-12345`. L'abréviation se trouve au milieu (`embedded`).
- 26 abréviations actuelles. Le nom irlandais figure en outre sur la plaque (dans `notes`).
- LK, TN, TS, WD : supprimés en 2014, mais toujours émis pour les importations dont la première immatriculation date de 2013 au plus tard, d'où `is_active: true`.
- `parent_region` = province historique (Leinster, Munster, Connacht, Ulster).

## Avant 1987
- 60 abréviations historiques selon le schéma britannique (`IF 1234`, `AIF 123`, `123 AIF`). Position `embedded`, `prefix` pour l'abréviation à une lettre Z.
- Base : S.I. 14/1958 (officiel) plus SI, ZG, ZS, IV, IS, GI ajoutés en 1982–1985 (Wikipédia, dereklehane.ie).
- Les années indiquées dans `notes` donnent la date de début approximative.
- Selon le S.I. 14/1958, ZX appartient au Kerry (oldclassiccar.co.uk diverge et indique Kildare).
- ZV peut aujourd'hui être choisi dans tout le pays pour les véhicules de plus de 30 ans (`is_active: true`).

## Non inclus
- ZZ (immatriculation temporaire, sans lien géographique), plaques de concessionnaire, CD.
- Les abréviations d'Irlande du Nord figurent dans GB.json.
