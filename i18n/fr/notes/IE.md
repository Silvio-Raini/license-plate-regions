# IE (Irlande)

91 entrées : 31 actives, 60 historiques.

## Système actuel
- Depuis 2013, `261-D-12345` (année, semestre, code, numéro d'ordre) ; auparavant, à partir de 1987, `87-D-12345`. Le code se trouve au milieu (`embedded`).
- 26 codes actuels. La plaque porte en outre le nom irlandais (dans `notes`).
- LK, TN, TS, WD : supprimés en 2014, mais toujours attribués aux véhicules importés dont la première immatriculation remonte à 2013 ou avant, d'où `is_active: true`.
- `parent_region` = province historique (Leinster, Munster, Connacht, Ulster).

## Avant 1987
- 60 codes historiques suivant le modèle britannique (`IF 1234`, `AIF 123`, `123 AIF`). Position `embedded` ; `prefix` pour le code à une lettre Z.
- Base : S.I. 14/1958 (officiel), plus SI, ZG, ZS, IV, IS, GI, ajoutés en 1982–1985 (Wikipédia, dereklehane.ie).
- Les années figurant dans `notes` indiquent le début approximatif.
- Selon le S.I. 14/1958, ZX appartient à Kerry (oldclassiccar.co.uk diverge et indique Kildare).
- ZV peut aujourd'hui être choisi dans tout le pays pour les véhicules de plus de 30 ans (`is_active: true`).

## Non inclus
- ZZ (immatriculation temporaire, sans lien géographique), plaques de garage (concessionnaire), CD.
- Les codes d'Irlande du Nord figurent dans GB.json.
