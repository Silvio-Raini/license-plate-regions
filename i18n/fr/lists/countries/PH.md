# Philippines (PH)

- Continent: Asie
- Entrées: 77 (67 actifs, 10 inactifs)
- Données: [`PH.json`](../../data/countries/PH.json)
- Notes: [`PH.md`](../../notes/PH.md)
- Sources: [`PH.md`](../../sources/PH.md)

## Informations complémentaires

# Philippines (PH)

## Système actuel
Depuis la série 2018, la première lettre des voitures particulières indique la région de première immatriculation. Sur les motos, c'est la première lettre, quel que soit son emplacement. Metro Manila utilise N, P, Q, T, U et X. S est le code gouvernemental et non un code régional. Depuis 2024, la deuxième lettre des plaques gouvernementales porte la même lettre de région.

## Jeu de données
- Lettres de la région actuelle vérifiées par rapport à Wikipedia anglais et AutoIndustriya (2023). Sur les motos, la lettre de région est la première lettre, même si elle n'est pas à l'avant.

- Significations historiques des mêmes lettres comme objets séparés avec `is_active: false`.
- Plaques gouvernementales : deuxième lettre, `position: embedded`.
- Mentions légales de la série 2014, dans la mesure où elles sont lisibles sur les photos : `NCR` et `REGION 12`.
- Début à deux chiffres du numéro de dossier MV, qui servait parfois de numéro temporaire.
- Indicatif régional `1` pour Manille, 1933-1960.

## Non enregistré
- S comme lettre gouvernementale, numéros diplomatiques, numéros de protocole, bandes de couleur des plaques de moto depuis 2020 (pas une ficelle).
- Lettres de classe de véhicule des deuxième et troisième chiffres.
- Autocollants de conduction.

## Lacunes
- La série 2014 a imprimé la région ci-dessous ; Seules NCR et REGION 12 sont documentées photographiquement. L'orthographe exacte des autres régions (par exemple RÉGION 1, CAR, RÉGION 4A) n'a pas été vérifiée sur une photo de plaque et n'est donc pas incluse.
- La liste complète des indicatifs régionaux 1933-1960 est manquante ; Seule Manille = 1 est attestée.
- Les noms de lieux au bas des plaques jusqu'en 1976 et les préfixes de lieux tels que PS pour Pasay ne sont pas entièrement documentés.
- Les sources formulent différemment si W s'applique actuellement également aux voitures dans le centre de Luzon. AutoIndustriya (2023) mentionne W aux côtés de C et R pour la région 3 ; le Wikipedia anglais décrit la nouvelle allocation pour les motos. L'inscription est active, la classe de véhicule reste ouverte.
- Pour les motos, la lettre de région n'est pas toujours au début (formats comme 123ABC). Les entrées sont répertoriées comme `prefix` car le format de voiture ABC 1234 a la lettre à l'avant ; Wikipédia dit que sur les motos, la première lettre compte quelle que soit sa position.

## Sources

# Sources PH

- https://en.wikipedia.org/wiki/Vehicle_registration_plates_of_the_Philippines
- https://en.wikipedia.org/wiki/History_of_vehicle_registration_plates_of_the_Philippines
- https://www.autoindustriya.com/features/new-lto-license-plate-series-all-you-need-to-know.html
- https://commons.wikimedia.org/wiki/File:Private_vehicle_plates_of_the_Philippines_ABV-1463_(2015_Series).jpg
- https://commons.wikimedia.org/wiki/File:Private_vehicle_plates_of_the_Philippines_ZKY-932_(2015_Series).jpg
- https://commons.wikimedia.org/wiki/File:Private_vheicle_plates_of_the_Philippines_(2015_Series).jpg
- https://commons.wikimedia.org/wiki/File:2014_Philippines_Plate.png

## Codes

| Code | Position | Type | Région | Région parente | Actif | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| A | prefix | letters | Ilocos Region | Philippinen | oui | Depuis 2018, uniquement des motos ; les voitures particulières de la région d'Ilocos utilisent I. |
| A | prefix | letters | Ilocos Region und Cordillera Administrative Region | Philippinen | non | Historique 1981–2014 comme première lettre. |
| B | prefix | letters | Cagayan Valley | Philippinen | oui | Depuis 1981. |
| C | prefix | letters | Central Luzon | Philippinen | oui | 1981–2003 et de nouveau depuis 2016/2018. |
| D | prefix | letters | Calabarzon | Philippinen | oui | Depuis 2016/2018 ; auparavant partie de Southern Tagalog. |
| D | prefix | letters | Calabarzon und Mimaropa | Philippinen | non | Historique 1981–1999 : Southern Tagalog non divisé. |
| E | prefix | letters | Bicol Region | Philippinen | oui | Depuis 1981. |
| F | prefix | letters | Western Visayas | Philippinen | oui | Depuis 1981. Negros Occidental reste sous F ; la Negros Island Region, rétablie en 2024, n'a pas de code propre. |
| G | prefix | letters | Central Visayas | Philippinen | oui | 1981–2004 et de nouveau depuis 2016/2018. Negros Oriental et Siquijor restent sous G. |
| H | prefix | letters | Eastern Visayas | Philippinen | oui | Depuis 1981. |
| I | prefix | letters | Ilocos Region | Philippinen | oui | Depuis 2016/2018, surtout des voitures particulières. |
| J | prefix | letters | Zamboanga Peninsula und Bangsamoro | Philippinen | oui | Depuis 1981. Le Bangsamoro (BARMM) n'a pas de code propre et utilise J. |
| K | prefix | letters | Northern Mindanao | Philippinen | oui | Depuis 1981. |
| L | prefix | letters | Davao Region | Philippinen | oui | Depuis 2016/2018, uniquement Davao ; Caraga a Z. |
| L | prefix | letters | Davao Region und Caraga | Philippinen | non | Historique 1981–2014. |
| M | prefix | letters | Soccsksargen | Philippinen | oui | Depuis 1981. |
| N | prefix | letters | Metro Manila | Philippinen | oui | National Capital Region. 1981–1985, 2009–2010 et depuis 2016/2018. |
| O | prefix | letters | Calabarzon | Philippinen | oui | Depuis 2016/2018, surtout des motos, après que les séries D se sont raréfiées. |
| P | prefix | letters | Metro Manila | Philippinen | oui | 1985–1991, 2010–2011 et depuis 2016/2018. |
| Q | prefix | letters | Metro Manila | Philippinen | oui | Depuis 2016/2018. Dans la série de 1981, Q n'était pas une lettre régionale. |
| R | prefix | letters | Central Luzon | Philippinen | oui | Depuis 2003. |
| T | prefix | letters | Metro Manila | Philippinen | oui | 1991–1995, 2011–2012 et depuis 2016/2018. |
| U | prefix | letters | Metro Manila | Philippinen | oui | 1995–1997, 2012–2013 et depuis 2016/2018. |
| V | prefix | letters | Mimaropa | Philippinen | oui | Depuis 2016/2018. |
| V | prefix | letters | Calabarzon und Mimaropa | Philippinen | non | Historique 1999–2014. |
| W | prefix | letters | Central Luzon | Philippinen | oui | Actuellement Central Luzon. AutoIndustriya (2023) mentionne W à côté de C et R ; la Wikipédia en anglais décrit la réattribution pour les motos à bande bleue. |
| W | prefix | letters | Metro Manila | Philippinen | non | Historique 1997–2001 et 2013–2014. |
| X | prefix | letters | Metro Manila | Philippinen | oui | 2001–2005 et depuis 2016/2018. |
| Y | prefix | letters | Cordillera Administrative Region | Philippinen | oui | Depuis 2016/2018. |
| Y | prefix | letters | Central Visayas | Philippinen | non | Historique 2004–2014. |
| Z | prefix | letters | Caraga | Philippinen | oui | Depuis 2016/2018. |
| Z | prefix | letters | Metro Manila | Philippinen | non | Historique 2005–2009. |
| A | embedded | letters | Ilocos Region | Philippinen | oui | Depuis 2024, deuxième lettre sur les plaques gouvernementales ; première lettre S. |
| B | embedded | letters | Cagayan Valley | Philippinen | oui | Depuis 2024, deuxième lettre sur les plaques gouvernementales ; première lettre S. |
| C | embedded | letters | Central Luzon | Philippinen | oui | Depuis 2024, deuxième lettre sur les plaques gouvernementales ; première lettre S. |
| D | embedded | letters | Calabarzon | Philippinen | oui | Depuis 2024, deuxième lettre sur les plaques gouvernementales ; première lettre S. |
| E | embedded | letters | Bicol Region | Philippinen | oui | Depuis 2024, deuxième lettre sur les plaques gouvernementales ; première lettre S. |
| F | embedded | letters | Western Visayas | Philippinen | oui | Depuis 2024, deuxième lettre sur les plaques gouvernementales ; première lettre S. |
| G | embedded | letters | Central Visayas | Philippinen | oui | Depuis 2024, deuxième lettre sur les plaques gouvernementales ; première lettre S. |
| H | embedded | letters | Eastern Visayas | Philippinen | oui | Depuis 2024, deuxième lettre sur les plaques gouvernementales ; première lettre S. |
| I | embedded | letters | Ilocos Region | Philippinen | oui | Depuis 2024, deuxième lettre sur les plaques gouvernementales ; première lettre S. |
| J | embedded | letters | Zamboanga Peninsula und Bangsamoro | Philippinen | oui | Depuis 2024, deuxième lettre sur les plaques gouvernementales ; première lettre S. |
| K | embedded | letters | Northern Mindanao | Philippinen | oui | Depuis 2024, deuxième lettre sur les plaques gouvernementales ; première lettre S. |
| L | embedded | letters | Davao Region | Philippinen | oui | Depuis 2024, deuxième lettre sur les plaques gouvernementales ; première lettre S. |
| M | embedded | letters | Soccsksargen | Philippinen | oui | Depuis 2024, deuxième lettre sur les plaques gouvernementales ; première lettre S. |
| N | embedded | letters | Metro Manila | Philippinen | oui | Depuis 2024, deuxième lettre sur les plaques gouvernementales, exemple SNA ; première lettre S. |
| O | embedded | letters | Calabarzon | Philippinen | oui | Depuis 2024, deuxième lettre sur les plaques gouvernementales ; première lettre S. |
| P | embedded | letters | Metro Manila | Philippinen | oui | Depuis 2024, deuxième lettre sur les plaques gouvernementales ; première lettre S. |
| Q | embedded | letters | Metro Manila | Philippinen | oui | Depuis 2024, deuxième lettre sur les plaques gouvernementales ; première lettre S. |
| R | embedded | letters | Central Luzon | Philippinen | oui | Depuis 2024, deuxième lettre sur les plaques gouvernementales ; première lettre S. |
| T | embedded | letters | Metro Manila | Philippinen | oui | Depuis 2024, deuxième lettre sur les plaques gouvernementales ; première lettre S. |
| U | embedded | letters | Metro Manila | Philippinen | oui | Depuis 2024, deuxième lettre sur les plaques gouvernementales ; première lettre S. |
| V | embedded | letters | Mimaropa | Philippinen | oui | Depuis 2024, deuxième lettre sur les plaques gouvernementales ; première lettre S. |
| W | embedded | letters | Central Luzon | Philippinen | oui | Depuis 2024, deuxième lettre sur les plaques gouvernementales ; première lettre S. |
| X | embedded | letters | Metro Manila | Philippinen | oui | Depuis 2024, deuxième lettre sur les plaques gouvernementales ; première lettre S. |
| Y | embedded | letters | Cordillera Administrative Region | Philippinen | oui | Depuis 2024, deuxième lettre sur les plaques gouvernementales ; première lettre S. |
| Z | embedded | letters | Caraga | Philippinen | oui | Depuis 2024, deuxième lettre sur les plaques gouvernementales ; première lettre S. |
| NCR | suffix | letters | Metro Manila | Philippinen | non | Historique, série 2014 : code régional sous le numéro. Photo ZKY 932 et TGM 803. |
| REGION 12 | suffix | alphanumeric | Soccsksargen | Philippinen | non | Historique, série 2014 : inscription sous le numéro. Photo ABV 1463. |
| 01 | prefix | numbers | Ilocos Region | Philippinen | oui | Deux premiers chiffres du numéro de dossier MV ; temporairement utilisé comme numéro provisoire des véhicules utilitaires publics. |
| 02 | prefix | numbers | Cagayan Valley | Philippinen | oui | Deux premiers chiffres du numéro de dossier MV ; temporairement utilisé comme numéro provisoire des véhicules utilitaires publics. |
| 03 | prefix | numbers | Central Luzon | Philippinen | oui | Deux premiers chiffres du numéro de dossier MV ; temporairement utilisé comme numéro provisoire des véhicules utilitaires publics. |
| 04 | prefix | numbers | Calabarzon und Mimaropa | Philippinen | oui | Deux premiers chiffres du numéro de dossier MV ; temporairement utilisé comme numéro provisoire des véhicules utilitaires publics. |
| 05 | prefix | numbers | Bicol Region | Philippinen | oui | Deux premiers chiffres du numéro de dossier MV ; temporairement utilisé comme numéro provisoire des véhicules utilitaires publics. |
| 06 | prefix | numbers | Western Visayas und Negros Occidental | Philippinen | oui | Deux premiers chiffres du numéro de dossier MV ; temporairement utilisé comme numéro provisoire des véhicules utilitaires publics. |
| 07 | prefix | numbers | Central Visayas, Negros Oriental und Siquijor | Philippinen | oui | Deux premiers chiffres du numéro de dossier MV ; temporairement utilisé comme numéro provisoire des véhicules utilitaires publics. |
| 08 | prefix | numbers | Eastern Visayas | Philippinen | oui | Deux premiers chiffres du numéro de dossier MV ; temporairement utilisé comme numéro provisoire des véhicules utilitaires publics. |
| 09 | prefix | numbers | Zamboanga Peninsula | Philippinen | oui | Deux premiers chiffres du numéro de dossier MV ; temporairement utilisé comme numéro provisoire des véhicules utilitaires publics. |
| 10 | prefix | numbers | Northern Mindanao | Philippinen | oui | Deux premiers chiffres du numéro de dossier MV ; temporairement utilisé comme numéro provisoire des véhicules utilitaires publics. |
| 11 | prefix | numbers | Davao Region | Philippinen | oui | Deux premiers chiffres du numéro de dossier MV ; temporairement utilisé comme numéro provisoire des véhicules utilitaires publics. |
| 12 | prefix | numbers | Soccsksargen | Philippinen | oui | Deux premiers chiffres du numéro de dossier MV ; temporairement utilisé comme numéro provisoire des véhicules utilitaires publics. |
| 13 | prefix | numbers | Metro Manila | Philippinen | oui | Deux premiers chiffres du numéro de dossier MV ; temporairement utilisé comme numéro provisoire des véhicules utilitaires publics. |
| 14 | prefix | numbers | Cordillera Administrative Region | Philippinen | oui | Deux premiers chiffres du numéro de dossier MV ; temporairement utilisé comme numéro provisoire des véhicules utilitaires publics. |
| 15 | prefix | numbers | Caraga | Philippinen | oui | Deux premiers chiffres du numéro de dossier MV ; temporairement utilisé comme numéro provisoire des véhicules utilitaires publics. |
| 17 | prefix | numbers | Bangsamoro | Philippinen | oui | Deux premiers chiffres du numéro de dossier MV ; temporairement utilisé comme numéro provisoire des véhicules utilitaires publics. |
| 18 | prefix | numbers | Metro Manila | Philippinen | oui | Deux premiers chiffres du numéro de dossier MV à côté de 13 ; temporairement utilisé comme numéro provisoire des véhicules utilitaires publics. |
| 1 | prefix | numbers | Manila | Philippinen | non | Historique 1933–1960 : code territorial. Manille a supprimé le 1 à partir de 1942. |
