# Algérie (DZ)

- Continent : Afrique
- Entrées : 104 (58 actives, 46 inactives)
- Données : [`DZ.json`](../../data/countries/DZ.json)
- Notes : [`DZ.md`](../../notes/DZ.md)
- Sources : [`DZ.md`](../../sources/DZ.md)

## Informations complémentaires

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

## Sources

# Sources DZ

- https://en.wikipedia.org/wiki/Vehicle_registration_plates_of_Algeria
- https://fr.wikipedia.org/wiki/Plaque_d%27immatriculation_alg%C3%A9rienne
- https://de.wikipedia.org/wiki/Kfz-Kennzeichen_(Algerien)
- https://www.joradp.dz/FTP/jo-francais/2026/F2026050.pdf
- https://www.algerie360.com/plaques-dimmatriculation-ce-qui-change-des-le-1er-janvier-2027-journal-officiel/
- https://algerie-eco.com/2026/07/20/immatriculation-des-vehicules-voici-les-codes-des-11-nouvelles-wilayas-qui-entreront-en-vigueur-le-1er-janvier-2027/
- https://francoplaque.fr/site_html/ressources/DZ_F.pdf
- https://www.cockpitdz.com/post/histoire-des-plaques-d-immatriculation-alg%C3%A9riennes
- https://alger-roi.afn-sitesmemoriels.fr/Alger/voirie/pages/91_voirie_plus_al_mais_91_17_5_1951_echo.html

## Codes d'immatriculation

| Code | Position | Type | Région | Région de rattachement | Actif | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| 01 | suffix | numbers | Adrar | Algérie | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 02 | suffix | numbers | Chlef | Algérie | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 03 | suffix | numbers | Laghouat | Algérie | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 04 | suffix | numbers | Oum El Bouaghi | Algérie | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 05 | suffix | numbers | Batna | Algérie | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 06 | suffix | numbers | Béjaïa | Algérie | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 07 | suffix | numbers | Biskra | Algérie | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 08 | suffix | numbers | Béchar | Algérie | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 09 | suffix | numbers | Blida | Algérie | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 10 | suffix | numbers | Bouira | Algérie | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 11 | suffix | numbers | Tamanrasset | Algérie | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 12 | suffix | numbers | Tébessa | Algérie | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 13 | suffix | numbers | Tlemcen | Algérie | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 14 | suffix | numbers | Tiaret | Algérie | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 15 | suffix | numbers | Tizi Ouzou | Algérie | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 16 | suffix | numbers | Alger | Algérie | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. À Alger, le numéro d'ordre compte six chiffres, ailleurs cinq. |
| 17 | suffix | numbers | Djelfa | Algérie | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 18 | suffix | numbers | Jijel | Algérie | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 19 | suffix | numbers | Sétif | Algérie | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 20 | suffix | numbers | Saïda | Algérie | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 21 | suffix | numbers | Skikda | Algérie | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 22 | suffix | numbers | Sidi Bel Abbès | Algérie | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 23 | suffix | numbers | Annaba | Algérie | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 24 | suffix | numbers | Guelma | Algérie | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 25 | suffix | numbers | Constantine | Algérie | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 26 | suffix | numbers | Médéa | Algérie | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 27 | suffix | numbers | Mostaganem | Algérie | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 28 | suffix | numbers | M'Sila | Algérie | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 29 | suffix | numbers | Mascara | Algérie | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 30 | suffix | numbers | Ouargla | Algérie | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 31 | suffix | numbers | Oran | Algérie | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 32 | suffix | numbers | El Bayadh | Algérie | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 33 | suffix | numbers | Illizi | Algérie | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 34 | suffix | numbers | Bordj Bou Arreridj | Algérie | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 35 | suffix | numbers | Boumerdès | Algérie | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 36 | suffix | numbers | El Tarf | Algérie | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 37 | suffix | numbers | Tindouf | Algérie | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 38 | suffix | numbers | Tissemsilt | Algérie | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 39 | suffix | numbers | El Oued | Algérie | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 40 | suffix | numbers | Khenchela | Algérie | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 41 | suffix | numbers | Souk Ahras | Algérie | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 42 | suffix | numbers | Tipaza | Algérie | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 43 | suffix | numbers | Mila | Algérie | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 44 | suffix | numbers | Aïn Defla | Algérie | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 45 | suffix | numbers | Naâma | Algérie | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 46 | suffix | numbers | Aïn Témouchent | Algérie | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 47 | suffix | numbers | Ghardaïa | Algérie | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 48 | suffix | numbers | Relizane | Algérie | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 49 | suffix | numbers | Timimoun | Algérie | oui | Code propre depuis janvier 2022 ; la wilaya a été créée en décembre 2019. Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 50 | suffix | numbers | Bordj Badji Mokhtar | Algérie | oui | Code propre depuis janvier 2022 ; la wilaya a été créée en décembre 2019. Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 51 | suffix | numbers | Ouled Djellal | Algérie | oui | Code propre depuis janvier 2022 ; la wilaya a été créée en décembre 2019. Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 52 | suffix | numbers | Béni Abbès | Algérie | oui | Code propre depuis janvier 2022 ; la wilaya a été créée en décembre 2019. Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 53 | suffix | numbers | In Salah | Algérie | oui | Code propre depuis janvier 2022 ; la wilaya a été créée en décembre 2019. Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 54 | suffix | numbers | In Guezzam | Algérie | oui | Code propre depuis janvier 2022 ; la wilaya a été créée en décembre 2019. Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 55 | suffix | numbers | Touggourt | Algérie | oui | Code propre depuis janvier 2022 ; la wilaya a été créée en décembre 2019. Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 56 | suffix | numbers | Djanet | Algérie | oui | Code propre depuis janvier 2022 ; la wilaya a été créée en décembre 2019. Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 57 | suffix | numbers | El M'Ghair | Algérie | oui | Code propre depuis janvier 2022 ; la wilaya a été créée en décembre 2019. Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 58 | suffix | numbers | El Meniaa | Algérie | oui | Code propre depuis janvier 2022 ; la wilaya a été créée en décembre 2019. Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 59 | suffix | numbers | Aflou | Algérie | non | Fixé au Journal officiel n° 50 du 15 juillet 2026. L'attribution commence le 1er janvier 2027 ; d'ici là, le code de la wilaya antérieure reste applicable. |
| 60 | suffix | numbers | Barika | Algérie | non | Fixé au Journal officiel n° 50 du 15 juillet 2026. L'attribution commence le 1er janvier 2027 ; d'ici là, le code de la wilaya antérieure reste applicable. |
| 61 | suffix | numbers | El Kantara | Algérie | non | Fixé au Journal officiel n° 50 du 15 juillet 2026. L'attribution commence le 1er janvier 2027 ; d'ici là, le code de la wilaya antérieure reste applicable. |
| 62 | suffix | numbers | Bir El Ater | Algérie | non | Fixé au Journal officiel n° 50 du 15 juillet 2026. L'attribution commence le 1er janvier 2027 ; d'ici là, le code de la wilaya antérieure reste applicable. |
| 63 | suffix | numbers | El Aricha | Algérie | non | Fixé au Journal officiel n° 50 du 15 juillet 2026. L'attribution commence le 1er janvier 2027 ; d'ici là, le code de la wilaya antérieure reste applicable. |
| 64 | suffix | numbers | Ksar Chellala | Algérie | non | Fixé au Journal officiel n° 50 du 15 juillet 2026. L'attribution commence le 1er janvier 2027 ; d'ici là, le code de la wilaya antérieure reste applicable. |
| 65 | suffix | numbers | Aïn Ouessara | Algérie | non | Fixé au Journal officiel n° 50 du 15 juillet 2026. L'attribution commence le 1er janvier 2027 ; d'ici là, le code de la wilaya antérieure reste applicable. |
| 66 | suffix | numbers | Messaad | Algérie | non | Fixé au Journal officiel n° 50 du 15 juillet 2026. L'attribution commence le 1er janvier 2027 ; d'ici là, le code de la wilaya antérieure reste applicable. |
| 67 | suffix | numbers | Ksar El Boukhari | Algérie | non | Fixé au Journal officiel n° 50 du 15 juillet 2026. L'attribution commence le 1er janvier 2027 ; d'ici là, le code de la wilaya antérieure reste applicable. |
| 68 | suffix | numbers | Bou Saâda | Algérie | non | Fixé au Journal officiel n° 50 du 15 juillet 2026. L'attribution commence le 1er janvier 2027 ; d'ici là, le code de la wilaya antérieure reste applicable. |
| 69 | suffix | numbers | El Abiodh Sidi Cheikh | Algérie | non | Fixé au Journal officiel n° 50 du 15 juillet 2026. L'attribution commence le 1er janvier 2027 ; d'ici là, le code de la wilaya antérieure reste applicable. |
| 91 | suffix | numbers | Alger | Algérie | non | Historique, de 1951 à 1957 : système français, code départemental à la fin de la plaque. À partir du 1er juin 1951, en remplacement d'AL. |
| 92 | suffix | numbers | Oran | Algérie | non | Historique, de 1951 à 1957 : système français, code départemental à la fin de la plaque. À partir du 1er juin 1951, en remplacement d'AL. |
| 93 | suffix | numbers | Constantine | Algérie | non | Historique, de 1951 à 1957 : système français, code départemental à la fin de la plaque. À partir du 1er juin 1951, en remplacement d'AL. |
| 94 | suffix | numbers | Territoires du Sud | Algérie | non | Historique, de 1951 à 1957 : système français, code départemental à la fin de la plaque. À partir du 1er juin 1951, en remplacement d'AL. |
| 9A | suffix | alphanumeric | Alger | Algérie | non | Historique, de 1957 à 1963, successeur de 91. |
| 9B | suffix | alphanumeric | Batna | Algérie | non | Historique, de 1957 à 1963. |
| 9C | suffix | alphanumeric | Bône | Algérie | non | Historique, de 1957 à 1963. Aujourd'hui Annaba. |
| 9D | suffix | alphanumeric | Constantine | Algérie | non | Historique, de 1957 à 1963, successeur de 93. |
| 9E | suffix | alphanumeric | Médéa | Algérie | non | Historique, de 1957 à 1963. |
| 9F | suffix | alphanumeric | Mostaganem | Algérie | non | Historique, de 1957 à 1963. |
| 9G | suffix | alphanumeric | Oran | Algérie | non | Historique, de 1957 à 1963, successeur de 92. |
| 9H | suffix | alphanumeric | Orléansville | Algérie | non | Historique, de 1957 à 1963. Plus tard El Asnam, aujourd'hui Chlef. |
| 9J | suffix | alphanumeric | Sétif | Algérie | non | Historique, de 1957 à 1963. |
| 9K | suffix | alphanumeric | Tiaret | Algérie | non | Historique, de 1957 à 1963. |
| 9L | suffix | alphanumeric | Tizi-Ouzou | Algérie | non | Historique, de 1957 à 1963. |
| 9M | suffix | alphanumeric | Tlemcen | Algérie | non | Historique, de 1957 à 1963. |
| 9R | suffix | alphanumeric | Saïda | Algérie | non | Historique, de 1958/1960 à 1963. Selon les sources, l'introduction date de 1958 ou de 1960. |
| 9T | suffix | alphanumeric | Territoires du Sud | Algérie | non | Historique, de 1957 à 1958, successeur de 94. Remplacé en 1958 par 8A et 8B. |
| 8A | suffix | alphanumeric | Oasis | Algérie | non | Historique, de 1958 à 1963. Département méridional, zone autour de Laghouat. |
| 8B | suffix | alphanumeric | Saoura | Algérie | non | Historique, de 1958 à 1963. Département méridional, zone autour de Béchar. |
| A | prefix | letters | Alger | Algérie | non | Historique, de 1963 jusqu'au passage aux numéros de wilaya (arrêté du 23 juin 1975). Lettre au début de la plaque. |
| B | prefix | letters | Batna | Algérie | non | Historique, de 1963 jusqu'au passage aux numéros de wilaya (arrêté du 23 juin 1975). Lettre au début de la plaque. |
| C | prefix | letters | Bône | Algérie | non | Historique, de 1963 jusqu'au passage aux numéros de wilaya (arrêté du 23 juin 1975). Lettre au début de la plaque. Bône s'appelle aujourd'hui Annaba. |
| D | prefix | letters | Constantine | Algérie | non | Historique, de 1963 jusqu'au passage aux numéros de wilaya (arrêté du 23 juin 1975). Lettre au début de la plaque. |
| E | prefix | letters | Médéa | Algérie | non | Historique, de 1963 jusqu'au passage aux numéros de wilaya (arrêté du 23 juin 1975). Lettre au début de la plaque. |
| F | prefix | letters | Mostaganem | Algérie | non | Historique, de 1963 jusqu'au passage aux numéros de wilaya (arrêté du 23 juin 1975). Lettre au début de la plaque. |
| G | prefix | letters | Oasis | Algérie | non | Historique, de 1963 jusqu'au passage aux numéros de wilaya (arrêté du 23 juin 1975). Lettre au début de la plaque. Zone autour de Laghouat. |
| H | prefix | letters | Oran | Algérie | non | Historique, de 1963 jusqu'au passage aux numéros de wilaya (arrêté du 23 juin 1975). Lettre au début de la plaque. |
| J | prefix | letters | Orléansville | Algérie | non | Historique, de 1963 jusqu'au passage aux numéros de wilaya (arrêté du 23 juin 1975). Lettre au début de la plaque. Orléansville s'est ensuite appelée El Asnam et s'appelle aujourd'hui Chlef. |
| K | prefix | letters | Saïda | Algérie | non | Historique, de 1963 jusqu'au passage aux numéros de wilaya (arrêté du 23 juin 1975). Lettre au début de la plaque. |
| L | prefix | letters | Saoura | Algérie | non | Historique, de 1963 jusqu'au passage aux numéros de wilaya (arrêté du 23 juin 1975). Lettre au début de la plaque. Zone autour de Béchar. |
| M | prefix | letters | Sétif | Algérie | non | Historique, de 1963 jusqu'au passage aux numéros de wilaya (arrêté du 23 juin 1975). Lettre au début de la plaque. |
| R | prefix | letters | Tiaret | Algérie | non | Historique, de 1963 jusqu'au passage aux numéros de wilaya (arrêté du 23 juin 1975). Lettre au début de la plaque. |
| S | prefix | letters | Tizi-Ouzou | Algérie | non | Historique, de 1963 jusqu'au passage aux numéros de wilaya (arrêté du 23 juin 1975). Lettre au début de la plaque. |
| T | prefix | letters | Tlemcen | Algérie | non | Historique, de 1963 jusqu'au passage aux numéros de wilaya (arrêté du 23 juin 1975). Lettre au début de la plaque. |
