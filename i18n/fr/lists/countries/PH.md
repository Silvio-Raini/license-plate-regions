# Philippines (PH)

- Continent : Asie
- Entrées : 77 (67 actives, 10 inactives)
- Données : [`PH.json`](../../data/countries/PH.json)
- Notes : [`PH.md`](../../notes/PH.md)
- Sources : [`PH.md`](../../sources/PH.md)

## Informations complémentaires

# Philippines (PH)

## Système actuel
Depuis la série 2018, la première lettre des voitures particulières indique la région de première immatriculation. Pour les motos, c'est la première lettre, quelle que soit sa position. Metro Manila utilise N, P, Q, T, U et X. S désigne le gouvernement et n'est pas un code régional. Depuis 2024, la deuxième lettre des plaques gouvernementales indique la région, avec les mêmes lettres régionales.

## Jeu de données
- Lettres régionales actuelles, vérifiées par rapport à Wikipédia en anglais et à AutoIndustriya (2023). Pour les motos, la lettre régionale est la première lettre, même si elle ne se trouve pas au début.

- Significations historiques des mêmes lettres sous forme d'objets distincts avec `is_active: false`.
- Plaques gouvernementales : deuxième lettre, `position: embedded`.
- Inscriptions de la série 2014, dans la mesure où elles sont lisibles sur des photos : `NCR` et `REGION 12`.
- Deux premiers chiffres du numéro de dossier MV, qui ont servi pendant un temps de numéro provisoire.
- Code territorial `1` pour Manille, 1933–1960.

## Non enregistré
- S comme lettre gouvernementale, numéros diplomatiques, numéros protocolaires, bandes de couleur des plaques de moto depuis 2020 (aucune suite de caractères).
- Lettres de catégorie de véhicule en deuxième et troisième position.
- Conduction stickers.

## Lacunes
- La série 2014 portait la région imprimée en bas ; seuls NCR et REGION 12 sont attestés par des photos. La graphie exacte des autres régions (par exemple REGION 1, CAR, REGION 4A) n'a pas été vérifiée sur une photo de plaque et n'est donc pas incluse.
- La liste complète des codes territoriaux de 1933–1960 manque ; seul Manille = 1 est attesté.
- Les noms de lieux figurant en bas des plaques jusqu'en 1976 et les préfixes de lieux comme PS pour Pasay ne sont pas entièrement attestés.
- Les sources s'expriment différemment sur la question de savoir si W s'applique actuellement aussi aux voitures particulières dans la région de Central Luzon. AutoIndustriya (2023) mentionne W à côté de C et R pour la région 3 ; Wikipédia en anglais décrit la nouvelle attribution pour les motos. L'entrée est active, la catégorie de véhicule reste indéterminée.
- Sur les motos, la lettre régionale ne se trouve pas toujours au début (formats comme 123ABC). Les entrées sont classées comme `prefix` parce que le format ABC 1234 des voitures particulières place la lettre au début ; selon Wikipédia, pour les motos, c'est la première lettre qui compte, quelle que soit sa position.

## Sources

# Sources PH

- https://en.wikipedia.org/wiki/Vehicle_registration_plates_of_the_Philippines
- https://en.wikipedia.org/wiki/History_of_vehicle_registration_plates_of_the_Philippines
- https://www.autoindustriya.com/features/new-lto-license-plate-series-all-you-need-to-know.html
- https://commons.wikimedia.org/wiki/File:Private_vehicle_plates_of_the_Philippines_ABV-1463_(2015_Series).jpg
- https://commons.wikimedia.org/wiki/File:Private_vehicle_plates_of_the_Philippines_ZKY-932_(2015_Series).jpg
- https://commons.wikimedia.org/wiki/File:Private_vheicle_plates_of_the_Philippines_(2015_Series).jpg
- https://commons.wikimedia.org/wiki/File:2014_Philippines_Plate.png

## Codes d'immatriculation

| Code | Position | Type | Région | Région de rattachement | Actif | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| A | prefix | letters | Région d'Ilocos | Philippines | oui | Depuis 2018, motos uniquement ; les voitures particulières de la région d'Ilocos utilisent I. |
| A | prefix | letters | Région d'Ilocos et région administrative de la Cordillère | Philippines | non | Historique, 1981–2014, comme première lettre. |
| B | prefix | letters | Vallée de Cagayan | Philippines | oui | Depuis 1981. |
| C | prefix | letters | Luçon centrale | Philippines | oui | 1981–2003 et de nouveau depuis 2016/2018. |
| D | prefix | letters | Calabarzon | Philippines | oui | Depuis 2016/2018 ; faisait auparavant partie de Southern Tagalog. |
| D | prefix | letters | Calabarzon et Mimaropa | Philippines | non | Historique, 1981–1999 : Southern Tagalog non divisé. |
| E | prefix | letters | Région de Bicol | Philippines | oui | Depuis 1981. |
| F | prefix | letters | Visayas occidentales | Philippines | oui | Depuis 1981. Negros Occidental reste sous F ; la Negros Island Region, rétablie en 2024, n'a pas de code propre. |
| G | prefix | letters | Visayas centrales | Philippines | oui | 1981–2004 et de nouveau depuis 2016/2018. Negros Oriental et Siquijor restent sous G. |
| H | prefix | letters | Visayas orientales | Philippines | oui | Depuis 1981. |
| I | prefix | letters | Région d'Ilocos | Philippines | oui | Depuis 2016/2018, principalement des voitures particulières. |
| J | prefix | letters | Péninsule de Zamboanga et Bangsamoro | Philippines | oui | Depuis 1981. Bangsamoro (BARMM) n'a pas de code propre et utilise J. |
| K | prefix | letters | Mindanao du Nord | Philippines | oui | Depuis 1981. |
| L | prefix | letters | Région de Davao | Philippines | oui | Depuis 2016/2018, Davao uniquement ; Caraga a Z. |
| L | prefix | letters | Région de Davao et Caraga | Philippines | non | Historique 1981–2014. |
| M | prefix | letters | Soccsksargen | Philippines | oui | Depuis 1981. |
| N | prefix | letters | Grand Manille | Philippines | oui | National Capital Region. 1981–1985, 2009–2010 et depuis 2016/2018. |
| O | prefix | letters | Calabarzon | Philippines | oui | Depuis 2016/2018, principalement des motos, les séries D ayant commencé à manquer. |
| P | prefix | letters | Grand Manille | Philippines | oui | 1985–1991, 2010–2011 et depuis 2016/2018. |
| Q | prefix | letters | Grand Manille | Philippines | oui | Depuis 2016/2018. Dans la série 1981, Q n'était pas une lettre régionale. |
| R | prefix | letters | Luçon centrale | Philippines | oui | Depuis 2003. |
| T | prefix | letters | Grand Manille | Philippines | oui | 1991–1995, 2011–2012 et depuis 2016/2018. |
| U | prefix | letters | Grand Manille | Philippines | oui | 1995–1997, 2012–2013 et depuis 2016/2018. |
| V | prefix | letters | Mimaropa | Philippines | oui | Depuis 2016/2018. |
| V | prefix | letters | Calabarzon et Mimaropa | Philippines | non | Historique 1999–2014. |
| W | prefix | letters | Luçon centrale | Philippines | oui | Actuellement Central Luzon. AutoIndustriya (2023) mentionne W à côté de C et R ; Wikipédia en anglais décrit la nouvelle attribution pour les motos à bande bleue. |
| W | prefix | letters | Grand Manille | Philippines | non | Historique, 1997–2001 et 2013–2014. |
| X | prefix | letters | Grand Manille | Philippines | oui | 2001–2005 et depuis 2016/2018. |
| Y | prefix | letters | Région administrative de la Cordillère | Philippines | oui | Depuis 2016/2018. |
| Y | prefix | letters | Visayas centrales | Philippines | non | Historique 2004–2014. |
| Z | prefix | letters | Caraga | Philippines | oui | Depuis 2016/2018. |
| Z | prefix | letters | Grand Manille | Philippines | non | Historique 2005–2009. |
| A | embedded | letters | Région d'Ilocos | Philippines | oui | Depuis 2024, deuxième lettre sur les plaques gouvernementales ; première lettre S. |
| B | embedded | letters | Vallée de Cagayan | Philippines | oui | Depuis 2024, deuxième lettre sur les plaques gouvernementales ; première lettre S. |
| C | embedded | letters | Luçon centrale | Philippines | oui | Depuis 2024, deuxième lettre sur les plaques gouvernementales ; première lettre S. |
| D | embedded | letters | Calabarzon | Philippines | oui | Depuis 2024, deuxième lettre sur les plaques gouvernementales ; première lettre S. |
| E | embedded | letters | Région de Bicol | Philippines | oui | Depuis 2024, deuxième lettre sur les plaques gouvernementales ; première lettre S. |
| F | embedded | letters | Visayas occidentales | Philippines | oui | Depuis 2024, deuxième lettre sur les plaques gouvernementales ; première lettre S. |
| G | embedded | letters | Visayas centrales | Philippines | oui | Depuis 2024, deuxième lettre sur les plaques gouvernementales ; première lettre S. |
| H | embedded | letters | Visayas orientales | Philippines | oui | Depuis 2024, deuxième lettre sur les plaques gouvernementales ; première lettre S. |
| I | embedded | letters | Région d'Ilocos | Philippines | oui | Depuis 2024, deuxième lettre sur les plaques gouvernementales ; première lettre S. |
| J | embedded | letters | Péninsule de Zamboanga et Bangsamoro | Philippines | oui | Depuis 2024, deuxième lettre sur les plaques gouvernementales ; première lettre S. |
| K | embedded | letters | Mindanao du Nord | Philippines | oui | Depuis 2024, deuxième lettre sur les plaques gouvernementales ; première lettre S. |
| L | embedded | letters | Région de Davao | Philippines | oui | Depuis 2024, deuxième lettre sur les plaques gouvernementales ; première lettre S. |
| M | embedded | letters | Soccsksargen | Philippines | oui | Depuis 2024, deuxième lettre sur les plaques gouvernementales ; première lettre S. |
| N | embedded | letters | Grand Manille | Philippines | oui | Depuis 2024, deuxième lettre sur les plaques gouvernementales, exemple SNA ; première lettre S. |
| O | embedded | letters | Calabarzon | Philippines | oui | Depuis 2024, deuxième lettre sur les plaques gouvernementales ; première lettre S. |
| P | embedded | letters | Grand Manille | Philippines | oui | Depuis 2024, deuxième lettre sur les plaques gouvernementales ; première lettre S. |
| Q | embedded | letters | Grand Manille | Philippines | oui | Depuis 2024, deuxième lettre sur les plaques gouvernementales ; première lettre S. |
| R | embedded | letters | Luçon centrale | Philippines | oui | Depuis 2024, deuxième lettre sur les plaques gouvernementales ; première lettre S. |
| T | embedded | letters | Grand Manille | Philippines | oui | Depuis 2024, deuxième lettre sur les plaques gouvernementales ; première lettre S. |
| U | embedded | letters | Grand Manille | Philippines | oui | Depuis 2024, deuxième lettre sur les plaques gouvernementales ; première lettre S. |
| V | embedded | letters | Mimaropa | Philippines | oui | Depuis 2024, deuxième lettre sur les plaques gouvernementales ; première lettre S. |
| W | embedded | letters | Luçon centrale | Philippines | oui | Depuis 2024, deuxième lettre sur les plaques gouvernementales ; première lettre S. |
| X | embedded | letters | Grand Manille | Philippines | oui | Depuis 2024, deuxième lettre sur les plaques gouvernementales ; première lettre S. |
| Y | embedded | letters | Région administrative de la Cordillère | Philippines | oui | Depuis 2024, deuxième lettre sur les plaques gouvernementales ; première lettre S. |
| Z | embedded | letters | Caraga | Philippines | oui | Depuis 2024, deuxième lettre sur les plaques gouvernementales ; première lettre S. |
| NCR | suffix | letters | Grand Manille | Philippines | non | Historique, série 2014 : code régional sous le numéro. Photos ZKY 932 et TGM 803. |
| REGION 12 | suffix | alphanumeric | Soccsksargen | Philippines | non | Historique, série 2014 : inscription sous le numéro. Photo ABV 1463. |
| 01 | prefix | numbers | Région d'Ilocos | Philippines | oui | Deux premiers chiffres du numéro de dossier MV ; utilisés pendant un temps comme numéro provisoire des véhicules de transport public. |
| 02 | prefix | numbers | Vallée de Cagayan | Philippines | oui | Deux premiers chiffres du numéro de dossier MV ; utilisés pendant un temps comme numéro provisoire des véhicules de transport public. |
| 03 | prefix | numbers | Luçon centrale | Philippines | oui | Deux premiers chiffres du numéro de dossier MV ; utilisés pendant un temps comme numéro provisoire des véhicules de transport public. |
| 04 | prefix | numbers | Calabarzon et Mimaropa | Philippines | oui | Deux premiers chiffres du numéro de dossier MV ; utilisés pendant un temps comme numéro provisoire des véhicules de transport public. |
| 05 | prefix | numbers | Région de Bicol | Philippines | oui | Deux premiers chiffres du numéro de dossier MV ; utilisés pendant un temps comme numéro provisoire des véhicules de transport public. |
| 06 | prefix | numbers | Visayas occidentales et Negros Occidental | Philippines | oui | Deux premiers chiffres du numéro de dossier MV ; utilisés pendant un temps comme numéro provisoire des véhicules de transport public. |
| 07 | prefix | numbers | Visayas centrales, Negros Oriental et Siquijor | Philippines | oui | Deux premiers chiffres du numéro de dossier MV ; utilisés pendant un temps comme numéro provisoire des véhicules de transport public. |
| 08 | prefix | numbers | Visayas orientales | Philippines | oui | Deux premiers chiffres du numéro de dossier MV ; utilisés pendant un temps comme numéro provisoire des véhicules de transport public. |
| 09 | prefix | numbers | Péninsule de Zamboanga | Philippines | oui | Deux premiers chiffres du numéro de dossier MV ; utilisés pendant un temps comme numéro provisoire des véhicules de transport public. |
| 10 | prefix | numbers | Mindanao du Nord | Philippines | oui | Deux premiers chiffres du numéro de dossier MV ; utilisés pendant un temps comme numéro provisoire des véhicules de transport public. |
| 11 | prefix | numbers | Région de Davao | Philippines | oui | Deux premiers chiffres du numéro de dossier MV ; utilisés pendant un temps comme numéro provisoire des véhicules de transport public. |
| 12 | prefix | numbers | Soccsksargen | Philippines | oui | Deux premiers chiffres du numéro de dossier MV ; utilisés pendant un temps comme numéro provisoire des véhicules de transport public. |
| 13 | prefix | numbers | Grand Manille | Philippines | oui | Deux premiers chiffres du numéro de dossier MV ; utilisés pendant un temps comme numéro provisoire des véhicules de transport public. |
| 14 | prefix | numbers | Région administrative de la Cordillère | Philippines | oui | Deux premiers chiffres du numéro de dossier MV ; utilisés pendant un temps comme numéro provisoire des véhicules de transport public. |
| 15 | prefix | numbers | Caraga | Philippines | oui | Deux premiers chiffres du numéro de dossier MV ; utilisés pendant un temps comme numéro provisoire des véhicules de transport public. |
| 17 | prefix | numbers | Bangsamoro | Philippines | oui | Deux premiers chiffres du numéro de dossier MV ; utilisés pendant un temps comme numéro provisoire des véhicules de transport public. |
| 18 | prefix | numbers | Grand Manille | Philippines | oui | Deux premiers chiffres du numéro de dossier MV, en plus de 13 ; utilisés pendant un temps comme numéro provisoire des véhicules de transport public. |
| 1 | prefix | numbers | Manila | Philippines | non | Historique, 1933–1960 : code territorial. Manille a supprimé le 1 à partir de 1942. |
