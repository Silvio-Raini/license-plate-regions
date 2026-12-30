# Brésil (BR)

**Actuel :** Plaque Mercosur `ABC1D23` depuis septembre 2018 (d'abord à Rio de Janeiro, puis dans tout le pays au plus tard en 2020). Les plaques grises RENAVAM `ABC·1234` (de 1990 à 2020 environ) restent valables. Les trois premières lettres indiquent l'Unidade federativa de première immatriculation ; la combinaison reste attachée au véhicule. La plaque Mercosur actuelle porte `BRASIL`, l'emblème du Mercosur, le drapeau brésilien et `BR`, mais ni sigle d'UF ni nom de commune. Les premières plaques Mercosur (septembre–novembre 2018) portaient encore le drapeau de l'État et les armoiries de la commune ; la Resolução 748/2018 les a supprimés.

`is_active: true` ne s'applique qu'aux préfixes à trois lettres de la dernière série attestée de chaque UF (état en décembre 2026). Au sein de la série, l'attribution se fait dans l'ordre ; les premiers préfixes peuvent déjà être épuisés. Les sigles d'UF et les noms de communes ne figurent plus que sur la tarjeta des plaques grises et sont donc à `false`.

**Codes historiques enregistrés :**
- Sigles des 27 UF ; `GB`, `Distrito Federal` et `Guanabara` pour Rio avant 1975 ou 1960, selon le cas.
- Tous les préfixes à trois lettres attribués à partir de 1990, énumérés un par un. `SAV` est partagé : São Paulo seulement `SAV 0001–1000` (à partir de septembre 2009), le reste plus tard au Ceará.
- `RIO` (Rio de Janeiro, à partir de septembre 2018).
- « Placa paulistinha » (São Paulo, non reconnue par le droit fédéral) : `S`, `SA`, `SB`, `SC`, `SG`, `SJ`, `SO`, `SP`, `SR`, `SS`, `ST`.
- L'ensemble des 5 571 noms de communes de l'IBGE qui pouvaient figurer sur la tarjeta. Les DETRAN pouvaient raccourcir les noms longs ; les formes raccourcies ne sont pas enregistrées, seul le nom officiel l'est. 232 noms existent dans plus d'un État et sont distingués au moyen de `parent_region`.

**Cas particuliers et lacunes :**
- `position` vaut `prefix`, car le schéma ne prévoit pas de bande supérieure. Il s'agit de l'inscription placée au-dessus ou au début de la combinaison.
- Aucun tableau de référence national des séries n'a été trouvé. La base est Wikipédia en espagnol (décembre 2026, avec des renvois à la SENATRAN), vérifiée par rapport à Wikipédia en anglais (janvier 2026) et à vehiclesdb. Paraná `VDB–VGX` est confirmé par le Despacho 10438 de la SENATRAN.
- Piauí `VGY–VHJ` est inclus (liste alphabétique avec le Despacho 11957) ; le tableau des États de la même page porte la mention « cita requerida », et le texte du Despacho n'a pas été lu.
- Acre `VHK–VHP` manque : simple indication non attestée, et le tableau des États chevauche Piauí `VHJ`. La dernière série attestée de l'Acre reste `SQQ–SQU`.
- Les listes plus anciennes s'arrêtent plus tôt pour Santa Catarina (`TPI–TQE` au lieu de `TPI–TQN`), Tocantins (`TVA–TVD` au lieu de `TVA–TVJ`), Pernambuco (`UHJ–UII` au lieu de `UHJ–UIU`) et Amapá (`UKO–UKQ` au lieu de `UKO–UKR`). C'est la liste de décembre 2026 qui est incluse.
- Les préfixes à deux lettres de 1970–1990 étaient attribués aux communes, mais aucune liste nationale complète n'a été trouvée. Les exemples isolés (`FS` Itaguaí, `KN` Paracambi, taxi `TA` Rio) ne sont pas inclus sous forme de liste.
- 1901–1941 et 1941–1969 : les noms de communes figuraient parfois sur la plaque, sans codes normalisés ni liste complète.
- Sigles historiques `FN` (Fernando de Noronha) et `AR` (Acre) présents uniquement dans une source secondaire erronée ; non inclus.
- Pas de plaques spéciales (diplomates, administrations, véhicules officiels).
