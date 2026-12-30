# Irlande (IE)

91sculpt 91 Detectioncritères: 31 actifs, 60 historiques.

## Système actuel
- Depuis 2013 `261-D-12345` (année, demi-année, abréviation, numéro de série), avant 1987 `87-D-12345`. L'abréviation est au milieu (`embedded`).
- Le nom irlandais est également écrit sur le signe (en `notes`).
- LK, TN, TS, WD : aboli en 2014, mais continuera d'être utilisé pour les importations avec enregistrement initial jusqu'en 2013, donc `is_active: true`.
- `parent_region` = province historique (Leinster, Munster, Connacht, Ulster).

## Avant 1987
- 60 abréviations historiques selon le schéma britannique (`IF 1234`, `AIF 123`, `123 AIF`). Position `embedded`, pour l'abréviation à lettre unique Z `prefix`.
- Fondement: S.I. 14/1958 (officiel) plus le SI, ZG, ZS, IV, IS, GI ajouté en 1982-1985 (Wikipedia, dereklehane.ie).
- sculpt Detection - Les numéros de l'année dans `notes` indiquent le début approximatif.
- Selon S.I. 14/1958, ZX appartient à Kerry (l'ancien classiccar.co.uk nomme Kildare différemment).
- -sculpt - Detection- ZV peut maintenant être sélectionné à l'échelle nationale pour les véhicules de plus de 30 ans (`is_active: true`).

## Non inclus
- Zsculpt Z Detection ZZ (enregistrement temporaire, sans référence locale), plaque d'immatriculation de concessionnaire, CD.
- sculpt - Detection - Les abréviations d'Irlande du Nord sont en GB.json.
