# Vietnam (VN)

## Système actuel
L'immatriculation relève du ministère de la Sécurité publique. Les deux premiers chiffres de l'identifiant constituent le code de la province ou de la ville (`position: prefix`, `code_type: numbers`). Depuis le 1er juillet 2025, on compte 34 provinces et villes relevant de l'administration centrale ; les codes des unités fusionnées restent valables et continuent d'être attribués (Thông tư 51/2025/TT-BCA). Le code de l'unité qui a conservé son nom est attribué en premier, puis les autres codes par ordre croissant. Exception : An Giang attribue d'abord le 68.

## Jeu de données
- 80 codes géographiques actifs (11–99 sauf 13, 42, 44, 45, 46, 80, 87, 91, 96).
- 30 correspondances historiques entre ces mêmes codes et les provinces d'avant le 1er juillet 2025 (`is_active: false`).
- 13 : historiquement Hà Bắc jusqu'en 1997 ; n'est plus attribué depuis.
- 33 : historiquement Hà Tây jusqu'à son rattachement à Hà Nội en 2008 ; le code reste actif pour Hà Nội.
- 75 : le communiqué gouvernemental du 9 juillet 2025 indique encore Thừa Thiên Huế. La reproduction ultérieure de Thông tư 51/2025/TT-BCA indique TP Huế. Dans le jeu de données, le code actif est associé à Huế ; l'entrée historique reste Thừa Thiên Huế.

## Non enregistré
- 80 : autorités centrales, code non géographique.
- Plaques militaires (paires de lettres comme AA, KA), plaques diplomatiques et plaques pour étrangers (NG, QT, NN, CV), ainsi que les séries spéciales LD, DA, HC et KT.
- Codes réservés et jamais attribués : 42, 44, 45, 46, 87, 91, 96.

## Lacunes
- Période coloniale française : codes régionaux à une ou deux lettres ; aucune liste complète n'a été trouvée.
- 1978–1984 : plaques comportant des chiffres et trois lettres du nom de la ville ; aucune liste complète des codes alphabétiques n'a été trouvée.
- L'hypothèse selon laquelle le 48 désignait déjà Bình Thuận avant la création de Đắk Nông (2004) et le 27 appartenait à Lai Châu avant la création de Điện Biên n'est qu'évoquée dans une liste de collectionneur plus ancienne et n'a pas été retenue.
- L'indication selon laquelle le code 40, attribué à Hà Nội depuis 2014, aurait auparavant été un code de Hà Tây contredit l'attribution officielle du 33 à Hà Tây et n'a pas été retenue.
