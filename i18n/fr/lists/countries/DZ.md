# Algérie (DZ)

- Continent: Afrique
- Entrées: 104 (58 actifs, 46 inactifs)
- Données: [`DZ.json`](../../data/countries/DZ.json)
- Notes: [`DZ.md`](../../notes/DZ.md)
- Sources: [`DZ.md`](../../sources/DZ.md)

## Informations complémentaires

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

## Codes

| Code | Position | Type | Région | Région parente | Actif | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| 01 | suffix | numbers | Adrar | Algerien | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 02 | suffix | numbers | Chlef | Algerien | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 03 | suffix | numbers | Laghouat | Algerien | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 04 | suffix | numbers | Oum El Bouaghi | Algerien | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 05 | suffix | numbers | Batna | Algerien | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 06 | suffix | numbers | Béjaïa | Algerien | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 07 | suffix | numbers | Biskra | Algerien | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 08 | suffix | numbers | Béchar | Algerien | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 09 | suffix | numbers | Blida | Algerien | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 10 | suffix | numbers | Bouira | Algerien | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 11 | suffix | numbers | Tamanrasset | Algerien | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 12 | suffix | numbers | Tébessa | Algerien | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 13 | suffix | numbers | Tlemcen | Algerien | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 14 | suffix | numbers | Tiaret | Algerien | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 15 | suffix | numbers | Tizi Ouzou | Algerien | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 16 | suffix | numbers | Alger | Algerien | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. À Alger, le numéro d'ordre compte six chiffres, ailleurs cinq. |
| 17 | suffix | numbers | Djelfa | Algerien | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 18 | suffix | numbers | Jijel | Algerien | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 19 | suffix | numbers | Sétif | Algerien | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 20 | suffix | numbers | Saïda | Algerien | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 21 | suffix | numbers | Skikda | Algerien | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 22 | suffix | numbers | Sidi Bel Abbès | Algerien | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 23 | suffix | numbers | Annaba | Algerien | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 24 | suffix | numbers | Guelma | Algerien | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 25 | suffix | numbers | Constantine | Algerien | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 26 | suffix | numbers | Médéa | Algerien | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 27 | suffix | numbers | Mostaganem | Algerien | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 28 | suffix | numbers | M'Sila | Algerien | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 29 | suffix | numbers | Mascara | Algerien | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 30 | suffix | numbers | Ouargla | Algerien | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 31 | suffix | numbers | Oran | Algerien | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 32 | suffix | numbers | El Bayadh | Algerien | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 33 | suffix | numbers | Illizi | Algerien | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 34 | suffix | numbers | Bordj Bou Arreridj | Algerien | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 35 | suffix | numbers | Boumerdès | Algerien | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 36 | suffix | numbers | El Tarf | Algerien | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 37 | suffix | numbers | Tindouf | Algerien | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 38 | suffix | numbers | Tissemsilt | Algerien | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 39 | suffix | numbers | El Oued | Algerien | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 40 | suffix | numbers | Khenchela | Algerien | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 41 | suffix | numbers | Souk Ahras | Algerien | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 42 | suffix | numbers | Tipaza | Algerien | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 43 | suffix | numbers | Mila | Algerien | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 44 | suffix | numbers | Aïn Defla | Algerien | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 45 | suffix | numbers | Naâma | Algerien | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 46 | suffix | numbers | Aïn Témouchent | Algerien | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 47 | suffix | numbers | Ghardaïa | Algerien | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 48 | suffix | numbers | Relizane | Algerien | oui | Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 49 | suffix | numbers | Timimoun | Algerien | oui | Code propre depuis janvier 2022 ; la wilaya a été créée en décembre 2019. Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 50 | suffix | numbers | Bordj Badji Mokhtar | Algerien | oui | Code propre depuis janvier 2022 ; la wilaya a été créée en décembre 2019. Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 51 | suffix | numbers | Ouled Djellal | Algerien | oui | Code propre depuis janvier 2022 ; la wilaya a été créée en décembre 2019. Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 52 | suffix | numbers | Béni Abbès | Algerien | oui | Code propre depuis janvier 2022 ; la wilaya a été créée en décembre 2019. Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 53 | suffix | numbers | In Salah | Algerien | oui | Code propre depuis janvier 2022 ; la wilaya a été créée en décembre 2019. Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 54 | suffix | numbers | In Guezzam | Algerien | oui | Code propre depuis janvier 2022 ; la wilaya a été créée en décembre 2019. Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 55 | suffix | numbers | Touggourt | Algerien | oui | Code propre depuis janvier 2022 ; la wilaya a été créée en décembre 2019. Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 56 | suffix | numbers | Djanet | Algerien | oui | Code propre depuis janvier 2022 ; la wilaya a été créée en décembre 2019. Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 57 | suffix | numbers | El M'Ghair | Algerien | oui | Code propre depuis janvier 2022 ; la wilaya a été créée en décembre 2019. Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 58 | suffix | numbers | El Meniaa | Algerien | oui | Code propre depuis janvier 2022 ; la wilaya a été créée en décembre 2019. Numéro de wilaya à la fin de la plaque, système en vigueur depuis 1975. |
| 59 | suffix | numbers | Aflou | Algerien | non | Fixé dans le Journal officiel n° 50 du 15 juillet 2026. L'émission commence le 1er janvier 2027 ; d'ici là, le code de l'ancienne wilaya s'applique. |
| 60 | suffix | numbers | Barika | Algerien | non | Fixé dans le Journal officiel n° 50 du 15 juillet 2026. L'émission commence le 1er janvier 2027 ; d'ici là, le code de l'ancienne wilaya s'applique. |
| 61 | suffix | numbers | El Kantara | Algerien | non | Fixé dans le Journal officiel n° 50 du 15 juillet 2026. L'émission commence le 1er janvier 2027 ; d'ici là, le code de l'ancienne wilaya s'applique. |
| 62 | suffix | numbers | Bir El Ater | Algerien | non | Fixé dans le Journal officiel n° 50 du 15 juillet 2026. L'émission commence le 1er janvier 2027 ; d'ici là, le code de l'ancienne wilaya s'applique. |
| 63 | suffix | numbers | El Aricha | Algerien | non | Fixé dans le Journal officiel n° 50 du 15 juillet 2026. L'émission commence le 1er janvier 2027 ; d'ici là, le code de l'ancienne wilaya s'applique. |
| 64 | suffix | numbers | Ksar Chellala | Algerien | non | Fixé dans le Journal officiel n° 50 du 15 juillet 2026. L'émission commence le 1er janvier 2027 ; d'ici là, le code de l'ancienne wilaya s'applique. |
| 65 | suffix | numbers | Aïn Ouessara | Algerien | non | Fixé dans le Journal officiel n° 50 du 15 juillet 2026. L'émission commence le 1er janvier 2027 ; d'ici là, le code de l'ancienne wilaya s'applique. |
| 66 | suffix | numbers | Messaad | Algerien | non | Fixé dans le Journal officiel n° 50 du 15 juillet 2026. L'émission commence le 1er janvier 2027 ; d'ici là, le code de l'ancienne wilaya s'applique. |
| 67 | suffix | numbers | Ksar El Boukhari | Algerien | non | Fixé dans le Journal officiel n° 50 du 15 juillet 2026. L'émission commence le 1er janvier 2027 ; d'ici là, le code de l'ancienne wilaya s'applique. |
| 68 | suffix | numbers | Bou Saâda | Algerien | non | Fixé dans le Journal officiel n° 50 du 15 juillet 2026. L'émission commence le 1er janvier 2027 ; d'ici là, le code de l'ancienne wilaya s'applique. |
| 69 | suffix | numbers | El Abiodh Sidi Cheikh | Algerien | non | Fixé dans le Journal officiel n° 50 du 15 juillet 2026. L'émission commence le 1er janvier 2027 ; d'ici là, le code de l'ancienne wilaya s'applique. |
| 91 | suffix | numbers | Alger | Algerien | non | Historique de 1951 à 1957 : système français, code de département à la fin de la plaque. À partir du 1er juin 1951 au lieu de AL. |
| 92 | suffix | numbers | Oran | Algerien | non | Historique de 1951 à 1957 : système français, code de département à la fin de la plaque. À partir du 1er juin 1951 au lieu de AL. |
| 93 | suffix | numbers | Constantine | Algerien | non | Historique de 1951 à 1957 : système français, code de département à la fin de la plaque. À partir du 1er juin 1951 au lieu de AL. |
| 94 | suffix | numbers | Territoires du Sud | Algerien | non | Historique de 1951 à 1957 : système français, code de département à la fin de la plaque. À partir du 1er juin 1951 au lieu de AL. |
| 9A | suffix | alphanumeric | Alger | Algerien | non | Historique de 1957 à 1963, successeur de 91. |
| 9B | suffix | alphanumeric | Batna | Algerien | non | Historique de 1957 à 1963. |
| 9C | suffix | alphanumeric | Bône | Algerien | non | Historique de 1957 à 1963. Aujourd'hui Annaba. |
| 9D | suffix | alphanumeric | Constantine | Algerien | non | Historique de 1957 à 1963, successeur de 93. |
| 9E | suffix | alphanumeric | Médéa | Algerien | non | Historique de 1957 à 1963. |
| 9F | suffix | alphanumeric | Mostaganem | Algerien | non | Historique de 1957 à 1963. |
| 9G | suffix | alphanumeric | Oran | Algerien | non | Historique de 1957 à 1963, successeur de 92. |
| 9H | suffix | alphanumeric | Orléansville | Algerien | non | Historique de 1957 à 1963. Plus tard El Asnam, aujourd'hui Chlef. |
| 9J | suffix | alphanumeric | Sétif | Algerien | non | Historique de 1957 à 1963. |
| 9K | suffix | alphanumeric | Tiaret | Algerien | non | Historique de 1957 à 1963. |
| 9L | suffix | alphanumeric | Tizi-Ouzou | Algerien | non | Historique de 1957 à 1963. |
| 9M | suffix | alphanumeric | Tlemcen | Algerien | non | Historique de 1957 à 1963. |
| 9R | suffix | alphanumeric | Saïda | Algerien | non | Historique de 1958/1960 à 1963. Les sources datent l'introduction de 1958 ou de 1960. |
| 9T | suffix | alphanumeric | Territoires du Sud | Algerien | non | Historique de 1957 à 1958, successeur de 94. Remplacé en 1958 par 8A et 8B. |
| 8A | suffix | alphanumeric | Oasis | Algerien | non | Historique de 1958 à 1963. Département du Sud, région autour de Laghouat. |
| 8B | suffix | alphanumeric | Saoura | Algerien | non | Historique de 1958 à 1963. Département du Sud, région autour de Béchar. |
| A | prefix | letters | Alger | Algerien | non | Historique de 1963 jusqu'au passage aux numéros de wilaya (arrêté du 23 juin 1975). Lettre au début de la plaque. |
| B | prefix | letters | Batna | Algerien | non | Historique de 1963 jusqu'au passage aux numéros de wilaya (arrêté du 23 juin 1975). Lettre au début de la plaque. |
| C | prefix | letters | Bône | Algerien | non | Historique de 1963 jusqu'au passage aux numéros de wilaya (arrêté du 23 juin 1975). Lettre au début de la plaque. Bône s'appelle aujourd'hui Annaba. |
| D | prefix | letters | Constantine | Algerien | non | Historique de 1963 jusqu'au passage aux numéros de wilaya (arrêté du 23 juin 1975). Lettre au début de la plaque. |
| E | prefix | letters | Médéa | Algerien | non | Historique de 1963 jusqu'au passage aux numéros de wilaya (arrêté du 23 juin 1975). Lettre au début de la plaque. |
| F | prefix | letters | Mostaganem | Algerien | non | Historique de 1963 jusqu'au passage aux numéros de wilaya (arrêté du 23 juin 1975). Lettre au début de la plaque. |
| G | prefix | letters | Oasis | Algerien | non | Historique de 1963 jusqu'au passage aux numéros de wilaya (arrêté du 23 juin 1975). Lettre au début de la plaque. Région autour de Laghouat. |
| H | prefix | letters | Oran | Algerien | non | Historique de 1963 jusqu'au passage aux numéros de wilaya (arrêté du 23 juin 1975). Lettre au début de la plaque. |
| J | prefix | letters | Orléansville | Algerien | non | Historique de 1963 jusqu'au passage aux numéros de wilaya (arrêté du 23 juin 1975). Lettre au début de la plaque. Orléansville s'appelle plus tard El Asnam, aujourd'hui Chlef. |
| K | prefix | letters | Saïda | Algerien | non | Historique de 1963 jusqu'au passage aux numéros de wilaya (arrêté du 23 juin 1975). Lettre au début de la plaque. |
| L | prefix | letters | Saoura | Algerien | non | Historique de 1963 jusqu'au passage aux numéros de wilaya (arrêté du 23 juin 1975). Lettre au début de la plaque. Région autour de Béchar. |
| M | prefix | letters | Sétif | Algerien | non | Historique de 1963 jusqu'au passage aux numéros de wilaya (arrêté du 23 juin 1975). Lettre au début de la plaque. |
| R | prefix | letters | Tiaret | Algerien | non | Historique de 1963 jusqu'au passage aux numéros de wilaya (arrêté du 23 juin 1975). Lettre au début de la plaque. |
| S | prefix | letters | Tizi-Ouzou | Algerien | non | Historique de 1963 jusqu'au passage aux numéros de wilaya (arrêté du 23 juin 1975). Lettre au début de la plaque. |
| T | prefix | letters | Tlemcen | Algerien | non | Historique de 1963 jusqu'au passage aux numéros de wilaya (arrêté du 23 juin 1975). Lettre au début de la plaque. |
