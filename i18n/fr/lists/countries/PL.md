# Pologne (PL)

- Continent : Europe
- Entrées : 1 094 (703 actives, 391 inactives)
- Données : [`PL.json`](../../data/countries/PL.json)
- Notes : [`PL.md`](../../notes/PL.md)
- Sources : [`PL.md`](../../sources/PL.md)

## Informations complémentaires

# Pologne (PL)

**Actuel :** Les deux ou trois premiers caractères désignent la voïvodie (1re lettre) et le powiat ou la ville à statut de powiat. La base juridique est l'annexe 13 du règlement Dz.U. 2024 poz. 1709, avec les modifications 2025 poz. 939 et 2026 poz. 891. Les plaques de format réduit ne portent que la lettre de la voïvodie ; les plaques individuelles et temporaires portent une lettre suivie d'un chiffre (0–9).

**Contenu :** Lettres des voïvodies, codes lettre-chiffre, tous les codes des powiats (380 powiats), STY, NOG, DB (retirés) et les codes du système 1976–2000 (`Pologne` comme région de rattachement).

**À propos de la règle pour `is_active` :** Sont actifs la lettre principale avec le premier code d'un powiat, ainsi que d'autres codes pour lesquels wptr.pl indique une attribution. Les autres codes alloués dans le règlement (surtout ceux comportant la deuxième lettre de voïvodie) figurent en réserve avec la valeur `false`. Il s'agit d'une interprétation de l'auteur. LVB, ICZ, JNT, MGN, MKA et MOS sont actifs et ont été créés sur wptr.pl, mais aucune plaque n'a encore été enregistrée pour eux.

**Cas particuliers**
- Certains codes d'époques différentes apparaissent en double (p. ex. PL : Płock jusqu'en 2000, aujourd'hui Leszno).
- Varsovie possède de nombreux codes W ; les arrondissements figurent dans `notes`.
- Wikipédia en anglais cite XD, VW, MO, YZ, IK, JR, AE pour des villes. wptr.pl n'indique aucune attribution (lien apparent avec les plaques de format réduit) ; ces codes figurent donc en réserve.

**Lacunes**
- Les systèmes antérieurs à 1976 (entre autres celui de 1956–1976, qui n'est plus valable depuis 1983) manquent.
- Les codes temporaires de 1976 (lettre + chiffre) manquent.
- Les combinaisons de 1976 jamais utilisées (BS, CO, EB, GR, KF, KY, PE, TE, TW, SB, SF, SO, ZC, OR, WM, WV) ont été omises.
- Les plaques de service et des autorités (H…) sont exclues conformément aux consignes.

## Sources

# Sources PL (consultées le 30 décembre 2026)

- Règlement Dz.U. 2024 poz. 1709, annexe 13 (officiel) : https://api.sejm.gov.pl/eli/acts/DU/2024/1709/text.html
- Modification 2025 poz. 939 : https://api.sejm.gov.pl/eli/acts/DU/2025/939/text.pdf
- Modification 2026 poz. 891 : https://api.sejm.gov.pl/eli/acts/DU/2026/891/text.pdf
- Modification 2026 poz. 1582 (annexe 13 inchangée) : https://api.sejm.gov.pl/eli/acts/DU/2026/1582/text.pdf
- https://pl.wikipedia.org/wiki/Tablice_rejestracyjne_w_Polsce
- https://pl.wikipedia.org/wiki/Historyczne_tablice_rejestracyjne_w_Polsce
- https://en.wikipedia.org/wiki/Vehicle_registration_plates_of_Poland
- État d'attribution pour chaque code : https://wptr.pl/index.php?dz=praktyka&pdz=numery&sekcja=zo&ps=<lettre>&powiat=1
- https://tvn24.pl/tvnwarszawa/najnowsze/nowe-tablice-rejestracyjne-7172120

## Codes d'immatriculation

| Code | Position | Type | Région | Région de rattachement | Actif | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| D | prefix | letters | województwo dolnośląskie | Pologne | oui | Lettre de voïvodie (première lettre de chaque plaque) ; seule sur les plaques de format réduit |
| D0 | prefix | alphanumeric | województwo dolnośląskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| D1 | prefix | alphanumeric | województwo dolnośląskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| D2 | prefix | alphanumeric | województwo dolnośląskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| D3 | prefix | alphanumeric | województwo dolnośląskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| D4 | prefix | alphanumeric | województwo dolnośląskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| D5 | prefix | alphanumeric | województwo dolnośląskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| D6 | prefix | alphanumeric | województwo dolnośląskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| D7 | prefix | alphanumeric | województwo dolnośląskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| D8 | prefix | alphanumeric | województwo dolnośląskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| D9 | prefix | alphanumeric | województwo dolnośląskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| V | prefix | letters | województwo dolnośląskie | Pologne | oui | Deuxième lettre de voïvodie ; entre autres sur les plaques de format réduit |
| V0 | prefix | alphanumeric | województwo dolnośląskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| V1 | prefix | alphanumeric | województwo dolnośląskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| V2 | prefix | alphanumeric | województwo dolnośląskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| V3 | prefix | alphanumeric | województwo dolnośląskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| V4 | prefix | alphanumeric | województwo dolnośląskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| V5 | prefix | alphanumeric | województwo dolnośląskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| V6 | prefix | alphanumeric | województwo dolnośląskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| V7 | prefix | alphanumeric | województwo dolnośląskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| V8 | prefix | alphanumeric | województwo dolnośląskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| V9 | prefix | alphanumeric | województwo dolnośląskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| C | prefix | letters | województwo kujawsko-pomorskie | Pologne | oui | Lettre de voïvodie (première lettre de chaque plaque) ; seule sur les plaques de format réduit |
| C0 | prefix | alphanumeric | województwo kujawsko-pomorskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| C1 | prefix | alphanumeric | województwo kujawsko-pomorskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| C2 | prefix | alphanumeric | województwo kujawsko-pomorskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| C3 | prefix | alphanumeric | województwo kujawsko-pomorskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| C4 | prefix | alphanumeric | województwo kujawsko-pomorskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| C5 | prefix | alphanumeric | województwo kujawsko-pomorskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| C6 | prefix | alphanumeric | województwo kujawsko-pomorskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| C7 | prefix | alphanumeric | województwo kujawsko-pomorskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| C8 | prefix | alphanumeric | województwo kujawsko-pomorskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| C9 | prefix | alphanumeric | województwo kujawsko-pomorskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| L | prefix | letters | województwo lubelskie | Pologne | oui | Lettre de voïvodie (première lettre de chaque plaque) ; seule sur les plaques de format réduit |
| L0 | prefix | alphanumeric | województwo lubelskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| L1 | prefix | alphanumeric | województwo lubelskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| L2 | prefix | alphanumeric | województwo lubelskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| L3 | prefix | alphanumeric | województwo lubelskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| L4 | prefix | alphanumeric | województwo lubelskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| L5 | prefix | alphanumeric | województwo lubelskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| L6 | prefix | alphanumeric | województwo lubelskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| L7 | prefix | alphanumeric | województwo lubelskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| L8 | prefix | alphanumeric | województwo lubelskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| L9 | prefix | alphanumeric | województwo lubelskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| F | prefix | letters | województwo lubuskie | Pologne | oui | Lettre de voïvodie (première lettre de chaque plaque) ; seule sur les plaques de format réduit |
| F0 | prefix | alphanumeric | województwo lubuskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| F1 | prefix | alphanumeric | województwo lubuskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| F2 | prefix | alphanumeric | województwo lubuskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| F3 | prefix | alphanumeric | województwo lubuskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| F4 | prefix | alphanumeric | województwo lubuskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| F5 | prefix | alphanumeric | województwo lubuskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| F6 | prefix | alphanumeric | województwo lubuskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| F7 | prefix | alphanumeric | województwo lubuskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| F8 | prefix | alphanumeric | województwo lubuskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| F9 | prefix | alphanumeric | województwo lubuskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| E | prefix | letters | województwo łódzkie | Pologne | oui | Lettre de voïvodie (première lettre de chaque plaque) ; seule sur les plaques de format réduit |
| E0 | prefix | alphanumeric | województwo łódzkie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| E1 | prefix | alphanumeric | województwo łódzkie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| E2 | prefix | alphanumeric | województwo łódzkie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| E3 | prefix | alphanumeric | województwo łódzkie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| E4 | prefix | alphanumeric | województwo łódzkie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| E5 | prefix | alphanumeric | województwo łódzkie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| E6 | prefix | alphanumeric | województwo łódzkie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| E7 | prefix | alphanumeric | województwo łódzkie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| E8 | prefix | alphanumeric | województwo łódzkie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| E9 | prefix | alphanumeric | województwo łódzkie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| K | prefix | letters | województwo małopolskie | Pologne | oui | Lettre de voïvodie (première lettre de chaque plaque) ; seule sur les plaques de format réduit |
| K0 | prefix | alphanumeric | województwo małopolskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| K1 | prefix | alphanumeric | województwo małopolskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| K2 | prefix | alphanumeric | województwo małopolskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| K3 | prefix | alphanumeric | województwo małopolskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| K4 | prefix | alphanumeric | województwo małopolskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| K5 | prefix | alphanumeric | województwo małopolskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| K6 | prefix | alphanumeric | województwo małopolskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| K7 | prefix | alphanumeric | województwo małopolskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| K8 | prefix | alphanumeric | województwo małopolskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| K9 | prefix | alphanumeric | województwo małopolskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| J | prefix | letters | województwo małopolskie | Pologne | oui | Deuxième lettre de voïvodie ; entre autres sur les plaques de format réduit |
| J0 | prefix | alphanumeric | województwo małopolskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| J1 | prefix | alphanumeric | województwo małopolskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| J2 | prefix | alphanumeric | województwo małopolskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| J3 | prefix | alphanumeric | województwo małopolskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| J4 | prefix | alphanumeric | województwo małopolskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| J5 | prefix | alphanumeric | województwo małopolskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| J6 | prefix | alphanumeric | województwo małopolskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| J7 | prefix | alphanumeric | województwo małopolskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| J8 | prefix | alphanumeric | województwo małopolskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| J9 | prefix | alphanumeric | województwo małopolskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| W | prefix | letters | województwo mazowieckie | Pologne | oui | Lettre de voïvodie (première lettre de chaque plaque) ; seule sur les plaques de format réduit |
| W0 | prefix | alphanumeric | województwo mazowieckie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| W1 | prefix | alphanumeric | województwo mazowieckie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| W2 | prefix | alphanumeric | województwo mazowieckie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| W3 | prefix | alphanumeric | województwo mazowieckie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| W4 | prefix | alphanumeric | województwo mazowieckie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| W5 | prefix | alphanumeric | województwo mazowieckie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| W6 | prefix | alphanumeric | województwo mazowieckie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| W7 | prefix | alphanumeric | województwo mazowieckie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| W8 | prefix | alphanumeric | województwo mazowieckie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| W9 | prefix | alphanumeric | województwo mazowieckie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| A | prefix | letters | województwo mazowieckie | Pologne | oui | Deuxième lettre de voïvodie ; entre autres sur les plaques de format réduit |
| A0 | prefix | alphanumeric | województwo mazowieckie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| A1 | prefix | alphanumeric | województwo mazowieckie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| A2 | prefix | alphanumeric | województwo mazowieckie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| A3 | prefix | alphanumeric | województwo mazowieckie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| A4 | prefix | alphanumeric | województwo mazowieckie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| A5 | prefix | alphanumeric | województwo mazowieckie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| A6 | prefix | alphanumeric | województwo mazowieckie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| A7 | prefix | alphanumeric | województwo mazowieckie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| A8 | prefix | alphanumeric | województwo mazowieckie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| A9 | prefix | alphanumeric | województwo mazowieckie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| O | prefix | letters | województwo opolskie | Pologne | oui | Lettre de voïvodie (première lettre de chaque plaque) ; seule sur les plaques de format réduit |
| O0 | prefix | alphanumeric | województwo opolskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| O1 | prefix | alphanumeric | województwo opolskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| O2 | prefix | alphanumeric | województwo opolskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| O3 | prefix | alphanumeric | województwo opolskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| O4 | prefix | alphanumeric | województwo opolskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| O5 | prefix | alphanumeric | województwo opolskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| O6 | prefix | alphanumeric | województwo opolskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| O7 | prefix | alphanumeric | województwo opolskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| O8 | prefix | alphanumeric | województwo opolskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| O9 | prefix | alphanumeric | województwo opolskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| R | prefix | letters | województwo podkarpackie | Pologne | oui | Lettre de voïvodie (première lettre de chaque plaque) ; seule sur les plaques de format réduit |
| R0 | prefix | alphanumeric | województwo podkarpackie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| R1 | prefix | alphanumeric | województwo podkarpackie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| R2 | prefix | alphanumeric | województwo podkarpackie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| R3 | prefix | alphanumeric | województwo podkarpackie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| R4 | prefix | alphanumeric | województwo podkarpackie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| R5 | prefix | alphanumeric | województwo podkarpackie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| R6 | prefix | alphanumeric | województwo podkarpackie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| R7 | prefix | alphanumeric | województwo podkarpackie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| R8 | prefix | alphanumeric | województwo podkarpackie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| R9 | prefix | alphanumeric | województwo podkarpackie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| Y | prefix | letters | województwo podkarpackie | Pologne | oui | Deuxième lettre de voïvodie ; entre autres sur les plaques de format réduit |
| Y0 | prefix | alphanumeric | województwo podkarpackie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| Y1 | prefix | alphanumeric | województwo podkarpackie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| Y2 | prefix | alphanumeric | województwo podkarpackie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| Y3 | prefix | alphanumeric | województwo podkarpackie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| Y4 | prefix | alphanumeric | województwo podkarpackie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| Y5 | prefix | alphanumeric | województwo podkarpackie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| Y6 | prefix | alphanumeric | województwo podkarpackie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| Y7 | prefix | alphanumeric | województwo podkarpackie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| Y8 | prefix | alphanumeric | województwo podkarpackie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| Y9 | prefix | alphanumeric | województwo podkarpackie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| B | prefix | letters | województwo podlaskie | Pologne | oui | Lettre de voïvodie (première lettre de chaque plaque) ; seule sur les plaques de format réduit |
| B0 | prefix | alphanumeric | województwo podlaskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| B1 | prefix | alphanumeric | województwo podlaskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| B2 | prefix | alphanumeric | województwo podlaskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| B3 | prefix | alphanumeric | województwo podlaskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| B4 | prefix | alphanumeric | województwo podlaskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| B5 | prefix | alphanumeric | województwo podlaskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| B6 | prefix | alphanumeric | województwo podlaskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| B7 | prefix | alphanumeric | województwo podlaskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| B8 | prefix | alphanumeric | województwo podlaskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| B9 | prefix | alphanumeric | województwo podlaskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| G | prefix | letters | województwo pomorskie | Pologne | oui | Lettre de voïvodie (première lettre de chaque plaque) ; seule sur les plaques de format réduit |
| G0 | prefix | alphanumeric | województwo pomorskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| G1 | prefix | alphanumeric | województwo pomorskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| G2 | prefix | alphanumeric | województwo pomorskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| G3 | prefix | alphanumeric | województwo pomorskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| G4 | prefix | alphanumeric | województwo pomorskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| G5 | prefix | alphanumeric | województwo pomorskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| G6 | prefix | alphanumeric | województwo pomorskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| G7 | prefix | alphanumeric | województwo pomorskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| G8 | prefix | alphanumeric | województwo pomorskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| G9 | prefix | alphanumeric | województwo pomorskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| X | prefix | letters | województwo pomorskie | Pologne | oui | Deuxième lettre de voïvodie ; entre autres sur les plaques de format réduit |
| X0 | prefix | alphanumeric | województwo pomorskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| X1 | prefix | alphanumeric | województwo pomorskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| X2 | prefix | alphanumeric | województwo pomorskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| X3 | prefix | alphanumeric | województwo pomorskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| X4 | prefix | alphanumeric | województwo pomorskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| X5 | prefix | alphanumeric | województwo pomorskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| X6 | prefix | alphanumeric | województwo pomorskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| X7 | prefix | alphanumeric | województwo pomorskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| X8 | prefix | alphanumeric | województwo pomorskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| X9 | prefix | alphanumeric | województwo pomorskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| S | prefix | letters | województwo śląskie | Pologne | oui | Lettre de voïvodie (première lettre de chaque plaque) ; seule sur les plaques de format réduit |
| S0 | prefix | alphanumeric | województwo śląskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| S1 | prefix | alphanumeric | województwo śląskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| S2 | prefix | alphanumeric | województwo śląskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| S3 | prefix | alphanumeric | województwo śląskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| S4 | prefix | alphanumeric | województwo śląskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| S5 | prefix | alphanumeric | województwo śląskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| S6 | prefix | alphanumeric | województwo śląskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| S7 | prefix | alphanumeric | województwo śląskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| S8 | prefix | alphanumeric | województwo śląskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| S9 | prefix | alphanumeric | województwo śląskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| I | prefix | letters | województwo śląskie | Pologne | oui | Deuxième lettre de voïvodie ; entre autres sur les plaques de format réduit |
| I0 | prefix | alphanumeric | województwo śląskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| I1 | prefix | alphanumeric | województwo śląskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| I2 | prefix | alphanumeric | województwo śląskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| I3 | prefix | alphanumeric | województwo śląskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| I4 | prefix | alphanumeric | województwo śląskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| I5 | prefix | alphanumeric | województwo śląskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| I6 | prefix | alphanumeric | województwo śląskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| I7 | prefix | alphanumeric | województwo śląskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| I8 | prefix | alphanumeric | województwo śląskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| I9 | prefix | alphanumeric | województwo śląskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| T | prefix | letters | województwo świętokrzyskie | Pologne | oui | Lettre de voïvodie (première lettre de chaque plaque) ; seule sur les plaques de format réduit |
| T0 | prefix | alphanumeric | województwo świętokrzyskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| T1 | prefix | alphanumeric | województwo świętokrzyskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| T2 | prefix | alphanumeric | województwo świętokrzyskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| T3 | prefix | alphanumeric | województwo świętokrzyskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| T4 | prefix | alphanumeric | województwo świętokrzyskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| T5 | prefix | alphanumeric | województwo świętokrzyskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| T6 | prefix | alphanumeric | województwo świętokrzyskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| T7 | prefix | alphanumeric | województwo świętokrzyskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| T8 | prefix | alphanumeric | województwo świętokrzyskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| T9 | prefix | alphanumeric | województwo świętokrzyskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| N | prefix | letters | województwo warmińsko-mazurskie | Pologne | oui | Lettre de voïvodie (première lettre de chaque plaque) ; seule sur les plaques de format réduit |
| N0 | prefix | alphanumeric | województwo warmińsko-mazurskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| N1 | prefix | alphanumeric | województwo warmińsko-mazurskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| N2 | prefix | alphanumeric | województwo warmińsko-mazurskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| N3 | prefix | alphanumeric | województwo warmińsko-mazurskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| N4 | prefix | alphanumeric | województwo warmińsko-mazurskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| N5 | prefix | alphanumeric | województwo warmińsko-mazurskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| N6 | prefix | alphanumeric | województwo warmińsko-mazurskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| N7 | prefix | alphanumeric | województwo warmińsko-mazurskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| N8 | prefix | alphanumeric | województwo warmińsko-mazurskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| N9 | prefix | alphanumeric | województwo warmińsko-mazurskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| P | prefix | letters | województwo wielkopolskie | Pologne | oui | Lettre de voïvodie (première lettre de chaque plaque) ; seule sur les plaques de format réduit |
| P0 | prefix | alphanumeric | województwo wielkopolskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| P1 | prefix | alphanumeric | województwo wielkopolskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| P2 | prefix | alphanumeric | województwo wielkopolskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| P3 | prefix | alphanumeric | województwo wielkopolskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| P4 | prefix | alphanumeric | województwo wielkopolskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| P5 | prefix | alphanumeric | województwo wielkopolskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| P6 | prefix | alphanumeric | województwo wielkopolskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| P7 | prefix | alphanumeric | województwo wielkopolskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| P8 | prefix | alphanumeric | województwo wielkopolskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| P9 | prefix | alphanumeric | województwo wielkopolskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| M | prefix | letters | województwo wielkopolskie | Pologne | oui | Deuxième lettre de voïvodie ; entre autres sur les plaques de format réduit |
| M0 | prefix | alphanumeric | województwo wielkopolskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| M1 | prefix | alphanumeric | województwo wielkopolskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| M2 | prefix | alphanumeric | województwo wielkopolskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| M3 | prefix | alphanumeric | województwo wielkopolskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| M4 | prefix | alphanumeric | województwo wielkopolskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| M5 | prefix | alphanumeric | województwo wielkopolskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| M6 | prefix | alphanumeric | województwo wielkopolskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| M7 | prefix | alphanumeric | województwo wielkopolskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| M8 | prefix | alphanumeric | województwo wielkopolskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| M9 | prefix | alphanumeric | województwo wielkopolskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| Z | prefix | letters | województwo zachodniopomorskie | Pologne | oui | Lettre de voïvodie (première lettre de chaque plaque) ; seule sur les plaques de format réduit |
| Z0 | prefix | alphanumeric | województwo zachodniopomorskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| Z1 | prefix | alphanumeric | województwo zachodniopomorskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| Z2 | prefix | alphanumeric | województwo zachodniopomorskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| Z3 | prefix | alphanumeric | województwo zachodniopomorskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| Z4 | prefix | alphanumeric | województwo zachodniopomorskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| Z5 | prefix | alphanumeric | województwo zachodniopomorskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| Z6 | prefix | alphanumeric | województwo zachodniopomorskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| Z7 | prefix | alphanumeric | województwo zachodniopomorskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| Z8 | prefix | alphanumeric | województwo zachodniopomorskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| Z9 | prefix | alphanumeric | województwo zachodniopomorskie | Pologne | oui | Identifiant de voïvodie sur les plaques personnalisées et les plaques temporaires |
| DJ | prefix | letters | Jelenia Góra | województwo dolnośląskie | oui |  |
| VJ | prefix | letters | Jelenia Góra | województwo dolnośląskie | non | Réserve avec la deuxième lettre de voïvodie V selon le règlement ; aucune attribution enregistrée à ce jour |
| DL | prefix | letters | Legnica | województwo dolnośląskie | oui |  |
| VL | prefix | letters | Legnica | województwo dolnośląskie | non | Réserve avec la deuxième lettre de voïvodie V selon le règlement ; aucune attribution enregistrée à ce jour |
| DB | prefix | letters | Wałbrzych | województwo dolnośląskie | oui |  |
| VB | prefix | letters | Wałbrzych | województwo dolnośląskie | non | Réserve avec la deuxième lettre de voïvodie V selon le règlement ; aucune attribution enregistrée à ce jour |
| DW | prefix | letters | Wrocław | województwo dolnośląskie | oui |  |
| VW | prefix | letters | Wrocław | województwo dolnośląskie | non | Réserve avec la deuxième lettre de voïvodie V selon le règlement ; aucune attribution enregistrée à ce jour |
| DX | prefix | letters | Wrocław | województwo dolnośląskie | oui | Depuis mai 2024 pour tous les types de véhicules |
| VX | prefix | letters | Wrocław | województwo dolnośląskie | non | Réserve avec la deuxième lettre de voïvodie V selon le règlement ; aucune attribution enregistrée à ce jour |
| DBL | prefix | letters | powiat bolesławiecki | województwo dolnośląskie | oui |  |
| VBL | prefix | letters | powiat bolesławiecki | województwo dolnośląskie | non | Réserve avec la deuxième lettre de voïvodie V selon le règlement ; aucune attribution enregistrée à ce jour |
| DDZ | prefix | letters | powiat dzierżoniowski | województwo dolnośląskie | oui |  |
| VDZ | prefix | letters | powiat dzierżoniowski | województwo dolnośląskie | non | Réserve avec la deuxième lettre de voïvodie V selon le règlement ; aucune attribution enregistrée à ce jour |
| DGL | prefix | letters | powiat głogowski | województwo dolnośląskie | oui |  |
| VGL | prefix | letters | powiat głogowski | województwo dolnośląskie | non | Réserve avec la deuxième lettre de voïvodie V selon le règlement ; aucune attribution enregistrée à ce jour |
| DGR | prefix | letters | powiat górowski | województwo dolnośląskie | oui |  |
| VGR | prefix | letters | powiat górowski | województwo dolnośląskie | oui | Depuis 2026 ; seules quelques plaques observées à ce jour |
| DJA | prefix | letters | powiat jaworski | województwo dolnośląskie | oui |  |
| VJA | prefix | letters | powiat jaworski | województwo dolnośląskie | non | Réserve avec la deuxième lettre de voïvodie V selon le règlement ; aucune attribution enregistrée à ce jour |
| DJE | prefix | letters | powiat karkonoski | województwo dolnośląskie | oui |  |
| VJE | prefix | letters | powiat karkonoski | województwo dolnośląskie | non | Réserve avec la deuxième lettre de voïvodie V selon le règlement ; aucune attribution enregistrée à ce jour |
| DKA | prefix | letters | powiat kamiennogórski | województwo dolnośląskie | oui |  |
| VKA | prefix | letters | powiat kamiennogórski | województwo dolnośląskie | non | Réserve avec la deuxième lettre de voïvodie V selon le règlement ; aucune attribution enregistrée à ce jour |
| DKL | prefix | letters | powiat kłodzki | województwo dolnośląskie | oui |  |
| VKL | prefix | letters | powiat kłodzki | województwo dolnośląskie | non | Réserve avec la deuxième lettre de voïvodie V selon le règlement ; aucune attribution enregistrée à ce jour |
| DLE | prefix | letters | powiat legnicki | województwo dolnośląskie | oui |  |
| VLE | prefix | letters | powiat legnicki | województwo dolnośląskie | non | Réserve avec la deuxième lettre de voïvodie V selon le règlement ; aucune attribution enregistrée à ce jour |
| DLB | prefix | letters | powiat lubański | województwo dolnośląskie | oui |  |
| VLB | prefix | letters | powiat lubański | województwo dolnośląskie | non | Réserve avec la deuxième lettre de voïvodie V selon le règlement ; aucune attribution enregistrée à ce jour |
| DLU | prefix | letters | powiat lubiński | województwo dolnośląskie | oui |  |
| VLU | prefix | letters | powiat lubiński | województwo dolnośląskie | non | Réserve avec la deuxième lettre de voïvodie V selon le règlement ; aucune attribution enregistrée à ce jour |
| DLW | prefix | letters | powiat lwówecki | województwo dolnośląskie | oui |  |
| VLW | prefix | letters | powiat lwówecki | województwo dolnośląskie | non | Réserve avec la deuxième lettre de voïvodie V selon le règlement ; aucune attribution enregistrée à ce jour |
| DMI | prefix | letters | powiat milicki | województwo dolnośląskie | oui |  |
| VMI | prefix | letters | powiat milicki | województwo dolnośląskie | non | Réserve avec la deuxième lettre de voïvodie V selon le règlement ; aucune attribution enregistrée à ce jour |
| DOL | prefix | letters | powiat oleśnicki | województwo dolnośląskie | oui |  |
| VOL | prefix | letters | powiat oleśnicki | województwo dolnośląskie | non | Réserve avec la deuxième lettre de voïvodie V selon le règlement ; aucune attribution enregistrée à ce jour |
| DOA | prefix | letters | powiat oławski | województwo dolnośląskie | oui |  |
| VOA | prefix | letters | powiat oławski | województwo dolnośląskie | oui | Jusqu'ici uniquement sur des plaques de véhicules de collection |
| DPL | prefix | letters | powiat polkowicki | województwo dolnośląskie | oui |  |
| VPL | prefix | letters | powiat polkowicki | województwo dolnośląskie | non | Réserve avec la deuxième lettre de voïvodie V selon le règlement ; aucune attribution enregistrée à ce jour |
| DST | prefix | letters | powiat strzeliński | województwo dolnośląskie | oui |  |
| VST | prefix | letters | powiat strzeliński | województwo dolnośląskie | non | Réserve avec la deuxième lettre de voïvodie V selon le règlement ; aucune attribution enregistrée à ce jour |
| DSR | prefix | letters | powiat średzki | województwo dolnośląskie | oui |  |
| VSR | prefix | letters | powiat średzki | województwo dolnośląskie | non | Réserve avec la deuxième lettre de voïvodie V selon le règlement ; aucune attribution enregistrée à ce jour |
| DSW | prefix | letters | powiat świdnicki | województwo dolnośląskie | oui |  |
| VSW | prefix | letters | powiat świdnicki | województwo dolnośląskie | non | Réserve avec la deuxième lettre de voïvodie V selon le règlement ; aucune attribution enregistrée à ce jour |
| DTR | prefix | letters | powiat trzebnicki | województwo dolnośląskie | oui |  |
| VTR | prefix | letters | powiat trzebnicki | województwo dolnośląskie | non | Réserve avec la deuxième lettre de voïvodie V selon le règlement ; aucune attribution enregistrée à ce jour |
| DBA | prefix | letters | powiat wałbrzyski | województwo dolnośląskie | oui |  |
| VBA | prefix | letters | powiat wałbrzyski | województwo dolnośląskie | non | Réserve avec la deuxième lettre de voïvodie V selon le règlement ; aucune attribution enregistrée à ce jour |
| DWL | prefix | letters | powiat wołowski | województwo dolnośląskie | oui |  |
| VWL | prefix | letters | powiat wołowski | województwo dolnośląskie | non | Réserve avec la deuxième lettre de voïvodie V selon le règlement ; aucune attribution enregistrée à ce jour |
| DWR | prefix | letters | powiat wrocławski | województwo dolnośląskie | oui |  |
| VWR | prefix | letters | powiat wrocławski | województwo dolnośląskie | oui | Jusqu'ici uniquement sur des plaques de véhicules de collection |
| DWW | prefix | letters | powiat wrocławski | województwo dolnośląskie | oui | Jusqu'ici uniquement sur des plaques de véhicules de collection |
| VWW | prefix | letters | powiat wrocławski | województwo dolnośląskie | non | Réserve avec la deuxième lettre de voïvodie V selon le règlement ; aucune attribution enregistrée à ce jour |
| DZA | prefix | letters | powiat ząbkowicki | województwo dolnośląskie | oui |  |
| VZA | prefix | letters | powiat ząbkowicki | województwo dolnośląskie | non | Réserve avec la deuxième lettre de voïvodie V selon le règlement ; aucune attribution enregistrée à ce jour |
| DZG | prefix | letters | powiat zgorzelecki | województwo dolnośląskie | oui |  |
| VZG | prefix | letters | powiat zgorzelecki | województwo dolnośląskie | non | Réserve avec la deuxième lettre de voïvodie V selon le règlement ; aucune attribution enregistrée à ce jour |
| DZL | prefix | letters | powiat złotoryjski | województwo dolnośląskie | oui |  |
| VZL | prefix | letters | powiat złotoryjski | województwo dolnośląskie | non | Réserve avec la deuxième lettre de voïvodie V selon le règlement ; aucune attribution enregistrée à ce jour |
| CB | prefix | letters | Bydgoszcz | województwo kujawsko-pomorskie | oui |  |
| CG | prefix | letters | Grudziądz | województwo kujawsko-pomorskie | oui |  |
| CT | prefix | letters | Toruń | województwo kujawsko-pomorskie | oui |  |
| CW | prefix | letters | Włocławek | województwo kujawsko-pomorskie | oui |  |
| CAL | prefix | letters | powiat aleksandrowski | województwo kujawsko-pomorskie | oui |  |
| CBR | prefix | letters | powiat brodnicki | województwo kujawsko-pomorskie | oui |  |
| CBY | prefix | letters | powiat bydgoski | województwo kujawsko-pomorskie | oui |  |
| CBC | prefix | letters | powiat bydgoski | województwo kujawsko-pomorskie | oui | Jusqu'ici uniquement sur des plaques de véhicules de collection |
| CCH | prefix | letters | powiat chełmiński | województwo kujawsko-pomorskie | oui |  |
| CCE | prefix | letters | powiat chełmiński | województwo kujawsko-pomorskie | non | Code supplémentaire selon le règlement ; aucune attribution enregistrée à ce jour (réserve) |
| CCM | prefix | letters | powiat chełmiński | województwo kujawsko-pomorskie | non | Code supplémentaire selon le règlement ; aucune attribution enregistrée à ce jour (réserve) |
| CGD | prefix | letters | powiat golubsko-dobrzyński | województwo kujawsko-pomorskie | oui |  |
| CGR | prefix | letters | powiat grudziądzki | województwo kujawsko-pomorskie | oui |  |
| CIN | prefix | letters | powiat inowrocławski | województwo kujawsko-pomorskie | oui |  |
| CLI | prefix | letters | powiat lipnowski | województwo kujawsko-pomorskie | oui |  |
| CMG | prefix | letters | powiat mogileński | województwo kujawsko-pomorskie | oui |  |
| CNA | prefix | letters | powiat nakielski | województwo kujawsko-pomorskie | oui |  |
| CRA | prefix | letters | powiat radziejowski | województwo kujawsko-pomorskie | oui |  |
| CRY | prefix | letters | powiat rypiński | województwo kujawsko-pomorskie | oui |  |
| CSE | prefix | letters | powiat sępoleński | województwo kujawsko-pomorskie | oui |  |
| CSW | prefix | letters | powiat świecki | województwo kujawsko-pomorskie | oui |  |
| CTR | prefix | letters | powiat toruński | województwo kujawsko-pomorskie | oui |  |
| CTU | prefix | letters | powiat tucholski | województwo kujawsko-pomorskie | oui |  |
| CWA | prefix | letters | powiat wąbrzeski | województwo kujawsko-pomorskie | oui |  |
| CWL | prefix | letters | powiat włocławski | województwo kujawsko-pomorskie | oui |  |
| CZN | prefix | letters | powiat żniński | województwo kujawsko-pomorskie | oui |  |
| LB | prefix | letters | Biała Podlaska | województwo lubelskie | oui |  |
| LC | prefix | letters | Chełm | województwo lubelskie | oui |  |
| LU | prefix | letters | Lublin | województwo lubelskie | oui |  |
| LZ | prefix | letters | Zamość | województwo lubelskie | oui |  |
| LBI | prefix | letters | powiat bialski | województwo lubelskie | oui |  |
| LBL | prefix | letters | powiat biłgorajski | województwo lubelskie | oui |  |
| LCH | prefix | letters | powiat chełmski | województwo lubelskie | oui |  |
| LHR | prefix | letters | powiat hrubieszowski | województwo lubelskie | oui |  |
| LJA | prefix | letters | powiat janowski | województwo lubelskie | oui |  |
| LKS | prefix | letters | powiat krasnostawski | województwo lubelskie | oui |  |
| LKR | prefix | letters | powiat kraśnicki | województwo lubelskie | oui |  |
| LLB | prefix | letters | powiat lubartowski | województwo lubelskie | oui |  |
| LUB | prefix | letters | powiat lubelski | województwo lubelskie | oui |  |
| LVB | prefix | letters | powiat lubelski | województwo lubelskie | oui | Créé sur wptr.pl ; aucune plaque délivrée enregistrée à ce jour |
| LLE | prefix | letters | powiat łęczyński | województwo lubelskie | oui |  |
| LLU | prefix | letters | powiat łukowski | województwo lubelskie | oui |  |
| LOP | prefix | letters | powiat opolski | województwo lubelskie | oui |  |
| LPA | prefix | letters | powiat parczewski | województwo lubelskie | oui |  |
| LPU | prefix | letters | powiat puławski | województwo lubelskie | oui |  |
| LRA | prefix | letters | powiat radzyński | województwo lubelskie | oui |  |
| LRY | prefix | letters | powiat rycki | województwo lubelskie | oui |  |
| LSW | prefix | letters | powiat świdnicki | województwo lubelskie | oui |  |
| LTM | prefix | letters | powiat tomaszowski | województwo lubelskie | oui |  |
| LWL | prefix | letters | powiat włodawski | województwo lubelskie | oui |  |
| LZA | prefix | letters | powiat zamojski | województwo lubelskie | oui |  |
| FG | prefix | letters | Gorzów Wielkopolski | województwo lubuskie | oui |  |
| FZ | prefix | letters | Zielona Góra | województwo lubuskie | oui |  |
| FGW | prefix | letters | powiat gorzowski | województwo lubuskie | oui |  |
| FKR | prefix | letters | powiat krośnieński | województwo lubuskie | oui |  |
| FMI | prefix | letters | powiat międzyrzecki | województwo lubuskie | oui |  |
| FNW | prefix | letters | powiat nowosolski | województwo lubuskie | oui |  |
| FSL | prefix | letters | powiat słubicki | województwo lubuskie | oui |  |
| FSD | prefix | letters | powiat strzelecko-drezdenecki | województwo lubuskie | oui |  |
| FSU | prefix | letters | powiat sulęciński | województwo lubuskie | oui |  |
| FSW | prefix | letters | powiat świebodziński | województwo lubuskie | oui |  |
| FWS | prefix | letters | powiat wschowski | województwo lubuskie | oui |  |
| FZI | prefix | letters | powiat zielonogórski | województwo lubuskie | oui |  |
| FZG | prefix | letters | powiat żagański | województwo lubuskie | oui |  |
| FZA | prefix | letters | powiat żarski | województwo lubuskie | oui |  |
| EL | prefix | letters | Łódź | województwo łódzkie | oui |  |
| ED | prefix | letters | Łódź | województwo łódzkie | oui | Pour les motos, les tracteurs et les cyclomoteurs |
| EP | prefix | letters | Piotrków Trybunalski | województwo łódzkie | oui |  |
| ES | prefix | letters | Skierniewice | województwo łódzkie | oui |  |
| EBR | prefix | letters | powiat brzeziński | województwo łódzkie | oui |  |
| EBE | prefix | letters | powiat bełchatowski | województwo łódzkie | oui |  |
| EKU | prefix | letters | powiat kutnowski | województwo łódzkie | oui |  |
| ELA | prefix | letters | powiat łaski | województwo łódzkie | oui |  |
| ELE | prefix | letters | powiat łęczycki | województwo łódzkie | oui |  |
| ELC | prefix | letters | powiat łowicki | województwo łódzkie | oui |  |
| ELW | prefix | letters | powiat łódzki wschodni | województwo łódzkie | oui |  |
| EOP | prefix | letters | powiat opoczyński | województwo łódzkie | oui |  |
| EPA | prefix | letters | powiat pabianicki | województwo łódzkie | oui |  |
| EPJ | prefix | letters | powiat pajęczański | województwo łódzkie | oui |  |
| EPI | prefix | letters | powiat piotrkowski | województwo łódzkie | oui |  |
| EPD | prefix | letters | powiat poddębicki | województwo łódzkie | oui |  |
| ERA | prefix | letters | powiat radomszczański | województwo łódzkie | oui |  |
| ERW | prefix | letters | powiat rawski | województwo łódzkie | oui |  |
| ESI | prefix | letters | powiat sieradzki | województwo łódzkie | oui |  |
| ESK | prefix | letters | powiat skierniewicki | województwo łódzkie | oui |  |
| ETM | prefix | letters | powiat tomaszowski | województwo łódzkie | oui |  |
| EWI | prefix | letters | powiat wieluński | województwo łódzkie | oui |  |
| EWE | prefix | letters | powiat wieruszowski | województwo łódzkie | oui |  |
| EZD | prefix | letters | powiat zduńskowolski | województwo łódzkie | oui |  |
| EZG | prefix | letters | powiat zgierski | województwo łódzkie | oui |  |
| KR | prefix | letters | Kraków | województwo małopolskie | oui |  |
| JR | prefix | letters | Kraków | województwo małopolskie | non | Réserve avec la deuxième lettre de voïvodie J selon le règlement ; aucune attribution enregistrée à ce jour |
| KK | prefix | letters | Kraków | województwo małopolskie | oui | Depuis mars 2022 pour tous les types de véhicules |
| JK | prefix | letters | Kraków | województwo małopolskie | non | Réserve avec la deuxième lettre de voïvodie J selon le règlement ; aucune attribution enregistrée à ce jour |
| KN | prefix | letters | Nowy Sącz | województwo małopolskie | oui |  |
| JN | prefix | letters | Nowy Sącz | województwo małopolskie | non | Réserve avec la deuxième lettre de voïvodie J selon le règlement ; aucune attribution enregistrée à ce jour |
| KT | prefix | letters | Tarnów | województwo małopolskie | oui |  |
| JT | prefix | letters | Tarnów | województwo małopolskie | non | Réserve avec la deuxième lettre de voïvodie J selon le règlement ; aucune attribution enregistrée à ce jour |
| KBC | prefix | letters | powiat bocheński | województwo małopolskie | oui |  |
| JBC | prefix | letters | powiat bocheński | województwo małopolskie | non | Réserve avec la deuxième lettre de voïvodie J selon le règlement ; aucune attribution enregistrée à ce jour |
| KBA | prefix | letters | powiat bocheński | województwo małopolskie | non | Code supplémentaire selon le règlement ; aucune attribution enregistrée à ce jour (réserve) |
| JBA | prefix | letters | powiat bocheński | województwo małopolskie | non | Réserve avec la deuxième lettre de voïvodie J selon le règlement ; aucune attribution enregistrée à ce jour |
| KBR | prefix | letters | powiat brzeski | województwo małopolskie | oui |  |
| JBR | prefix | letters | powiat brzeski | województwo małopolskie | non | Réserve avec la deuxième lettre de voïvodie J selon le règlement ; aucune attribution enregistrée à ce jour |
| KCH | prefix | letters | powiat chrzanowski | województwo małopolskie | oui |  |
| JCH | prefix | letters | powiat chrzanowski | województwo małopolskie | non | Réserve avec la deuxième lettre de voïvodie J selon le règlement ; aucune attribution enregistrée à ce jour |
| KDA | prefix | letters | powiat dąbrowski | województwo małopolskie | oui |  |
| JDA | prefix | letters | powiat dąbrowski | województwo małopolskie | non | Réserve avec la deuxième lettre de voïvodie J selon le règlement ; aucune attribution enregistrée à ce jour |
| KGR | prefix | letters | powiat gorlicki | województwo małopolskie | oui |  |
| JGR | prefix | letters | powiat gorlicki | województwo małopolskie | non | Réserve avec la deuxième lettre de voïvodie J selon le règlement ; aucune attribution enregistrée à ce jour |
| KRA | prefix | letters | powiat krakowski | województwo małopolskie | oui |  |
| JRA | prefix | letters | powiat krakowski | województwo małopolskie | non | Réserve avec la deuxième lettre de voïvodie J selon le règlement ; aucune attribution enregistrée à ce jour |
| KRK | prefix | letters | powiat krakowski | województwo małopolskie | oui | Jusqu'ici uniquement sur des plaques de véhicules de collection |
| JRK | prefix | letters | powiat krakowski | województwo małopolskie | non | Réserve avec la deuxième lettre de voïvodie J selon le règlement ; aucune attribution enregistrée à ce jour |
| KLI | prefix | letters | powiat limanowski | województwo małopolskie | oui |  |
| JLI | prefix | letters | powiat limanowski | województwo małopolskie | non | Réserve avec la deuxième lettre de voïvodie J selon le règlement ; aucune attribution enregistrée à ce jour |
| KMI | prefix | letters | powiat miechowski | województwo małopolskie | oui |  |
| JMI | prefix | letters | powiat miechowski | województwo małopolskie | non | Réserve avec la deuxième lettre de voïvodie J selon le règlement ; aucune attribution enregistrée à ce jour |
| KMY | prefix | letters | powiat myślenicki | województwo małopolskie | oui |  |
| JMY | prefix | letters | powiat myślenicki | województwo małopolskie | non | Réserve avec la deuxième lettre de voïvodie J selon le règlement ; aucune attribution enregistrée à ce jour |
| KNS | prefix | letters | powiat nowosądecki | województwo małopolskie | oui |  |
| JNS | prefix | letters | powiat nowosądecki | województwo małopolskie | oui | Jusqu'ici uniquement sur des plaques de véhicules de collection |
| KNT | prefix | letters | powiat nowotarski | województwo małopolskie | oui |  |
| JNT | prefix | letters | powiat nowotarski | województwo małopolskie | oui | Créé sur wptr.pl ; aucune plaque délivrée enregistrée à ce jour |
| KOL | prefix | letters | powiat olkuski | województwo małopolskie | oui |  |
| JOL | prefix | letters | powiat olkuski | województwo małopolskie | non | Réserve avec la deuxième lettre de voïvodie J selon le règlement ; aucune attribution enregistrée à ce jour |
| KOS | prefix | letters | powiat oświęcimski | województwo małopolskie | oui |  |
| JOS | prefix | letters | powiat oświęcimski | województwo małopolskie | non | Réserve avec la deuxième lettre de voïvodie J selon le règlement ; aucune attribution enregistrée à ce jour |
| KPR | prefix | letters | powiat proszowicki | województwo małopolskie | oui |  |
| JPR | prefix | letters | powiat proszowicki | województwo małopolskie | non | Réserve avec la deuxième lettre de voïvodie J selon le règlement ; aucune attribution enregistrée à ce jour |
| KSU | prefix | letters | powiat suski | województwo małopolskie | oui |  |
| JSU | prefix | letters | powiat suski | województwo małopolskie | non | Réserve avec la deuxième lettre de voïvodie J selon le règlement ; aucune attribution enregistrée à ce jour |
| KTA | prefix | letters | powiat tarnowski | województwo małopolskie | oui |  |
| JTA | prefix | letters | powiat tarnowski | województwo małopolskie | oui | Jusqu'ici uniquement sur des plaques de véhicules de collection |
| KTT | prefix | letters | powiat tatrzański | województwo małopolskie | oui |  |
| JTT | prefix | letters | powiat tatrzański | województwo małopolskie | non | Réserve avec la deuxième lettre de voïvodie J selon le règlement ; aucune attribution enregistrée à ce jour |
| KWA | prefix | letters | powiat wadowicki | województwo małopolskie | oui |  |
| JWA | prefix | letters | powiat wadowicki | województwo małopolskie | oui | Jusqu'ici uniquement sur des plaques de véhicules de collection |
| KWI | prefix | letters | powiat wielicki | województwo małopolskie | oui |  |
| JWI | prefix | letters | powiat wielicki | województwo małopolskie | non | Réserve avec la deuxième lettre de voïvodie J selon le règlement ; aucune attribution enregistrée à ce jour |
| WO | prefix | letters | Ostrołęka | województwo mazowieckie | oui |  |
| AO | prefix | letters | Ostrołęka | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement ; aucune attribution enregistrée à ce jour |
| WP | prefix | letters | Płock | województwo mazowieckie | oui |  |
| AP | prefix | letters | Płock | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement ; aucune attribution enregistrée à ce jour |
| WR | prefix | letters | Radom | województwo mazowieckie | oui |  |
| AR | prefix | letters | Radom | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement ; aucune attribution enregistrée à ce jour |
| WS | prefix | letters | Siedlce | województwo mazowieckie | oui |  |
| AS | prefix | letters | Siedlce | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement ; aucune attribution enregistrée à ce jour |
| WBR | prefix | letters | powiat białobrzeski | województwo mazowieckie | oui |  |
| ABR | prefix | letters | powiat białobrzeski | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement ; aucune attribution enregistrée à ce jour |
| WCI | prefix | letters | powiat ciechanowski | województwo mazowieckie | oui |  |
| ACI | prefix | letters | powiat ciechanowski | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement ; aucune attribution enregistrée à ce jour |
| WG | prefix | letters | powiat garwoliński | województwo mazowieckie | oui |  |
| AG | prefix | letters | powiat garwoliński | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement ; aucune attribution enregistrée à ce jour |
| WGS | prefix | letters | powiat gostyniński | województwo mazowieckie | oui |  |
| AGS | prefix | letters | powiat gostyniński | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement ; aucune attribution enregistrée à ce jour |
| WGM | prefix | letters | powiat grodziski | województwo mazowieckie | oui |  |
| AGM | prefix | letters | powiat grodziski | województwo mazowieckie | oui | Jusqu'ici uniquement sur des plaques de véhicules de collection |
| WGR | prefix | letters | powiat grójecki | województwo mazowieckie | oui |  |
| AGR | prefix | letters | powiat grójecki | województwo mazowieckie | oui | Jusqu'ici uniquement sur des plaques de véhicules de collection |
| WKZ | prefix | letters | powiat kozienicki | województwo mazowieckie | oui |  |
| AKZ | prefix | letters | powiat kozienicki | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement ; aucune attribution enregistrée à ce jour |
| WL | prefix | letters | powiat legionowski | województwo mazowieckie | oui |  |
| AL | prefix | letters | powiat legionowski | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement ; aucune attribution enregistrée à ce jour |
| WLI | prefix | letters | powiat lipski | województwo mazowieckie | oui |  |
| ALI | prefix | letters | powiat lipski | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement ; aucune attribution enregistrée à ce jour |
| WLS | prefix | letters | powiat łosicki | województwo mazowieckie | oui |  |
| ALS | prefix | letters | powiat łosicki | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement ; aucune attribution enregistrée à ce jour |
| WMA | prefix | letters | powiat makowski | województwo mazowieckie | oui |  |
| AMA | prefix | letters | powiat makowski | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement ; aucune attribution enregistrée à ce jour |
| WM | prefix | letters | powiat miński | województwo mazowieckie | oui |  |
| AM | prefix | letters | powiat miński | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement ; aucune attribution enregistrée à ce jour |
| WML | prefix | letters | powiat mławski | województwo mazowieckie | oui |  |
| AML | prefix | letters | powiat mławski | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement ; aucune attribution enregistrée à ce jour |
| WND | prefix | letters | powiat nowodworski | województwo mazowieckie | oui |  |
| AND | prefix | letters | powiat nowodworski | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement ; aucune attribution enregistrée à ce jour |
| WOS | prefix | letters | powiat ostrołęcki | województwo mazowieckie | oui |  |
| AOS | prefix | letters | powiat ostrołęcki | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement ; aucune attribution enregistrée à ce jour |
| WOR | prefix | letters | powiat ostrowski | województwo mazowieckie | oui |  |
| AOR | prefix | letters | powiat ostrowski | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement ; aucune attribution enregistrée à ce jour |
| WOT | prefix | letters | powiat otwocki | województwo mazowieckie | oui |  |
| AOT | prefix | letters | powiat otwocki | województwo mazowieckie | oui | Jusqu'ici uniquement sur des plaques de véhicules de collection |
| WPI | prefix | letters | powiat piaseczyński | województwo mazowieckie | oui |  |
| API | prefix | letters | powiat piaseczyński | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement ; aucune attribution enregistrée à ce jour |
| WPA | prefix | letters | powiat piaseczyński | województwo mazowieckie | oui | Jusqu'ici uniquement sur des plaques de véhicules de collection |
| APA | prefix | letters | powiat piaseczyński | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement ; aucune attribution enregistrée à ce jour |
| WPW | prefix | letters | powiat piaseczyński | województwo mazowieckie | oui | Jusqu'ici uniquement sur des plaques de véhicules de collection |
| APW | prefix | letters | powiat piaseczyński | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement ; aucune attribution enregistrée à ce jour |
| WPX | prefix | letters | powiat piaseczyński | województwo mazowieckie | oui | Jusqu'ici uniquement sur des plaques de véhicules de collection |
| APX | prefix | letters | powiat piaseczyński | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement ; aucune attribution enregistrée à ce jour |
| WPL | prefix | letters | powiat płocki | województwo mazowieckie | oui |  |
| APL | prefix | letters | powiat płocki | województwo mazowieckie | oui | Jusqu'ici uniquement sur des plaques de véhicules de collection |
| WPN | prefix | letters | powiat płoński | województwo mazowieckie | oui |  |
| APN | prefix | letters | powiat płoński | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement ; aucune attribution enregistrée à ce jour |
| WPR | prefix | letters | powiat pruszkowski | województwo mazowieckie | oui |  |
| APR | prefix | letters | powiat pruszkowski | województwo mazowieckie | oui | Jusqu'ici uniquement sur des plaques de véhicules de collection |
| WPP | prefix | letters | powiat pruszkowski | województwo mazowieckie | oui | Jusqu'ici uniquement sur des plaques de véhicules de collection |
| APP | prefix | letters | powiat pruszkowski | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement ; aucune attribution enregistrée à ce jour |
| WPS | prefix | letters | powiat pruszkowski | województwo mazowieckie | oui | Jusqu'ici uniquement sur des plaques de véhicules de collection |
| APS | prefix | letters | powiat pruszkowski | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement ; aucune attribution enregistrée à ce jour |
| WPZ | prefix | letters | powiat przasnyski | województwo mazowieckie | oui |  |
| APZ | prefix | letters | powiat przasnyski | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement ; aucune attribution enregistrée à ce jour |
| WPY | prefix | letters | powiat przysuski | województwo mazowieckie | oui |  |
| APY | prefix | letters | powiat przysuski | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement ; aucune attribution enregistrée à ce jour |
| WPU | prefix | letters | powiat pułtuski | województwo mazowieckie | oui |  |
| APU | prefix | letters | powiat pułtuski | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement ; aucune attribution enregistrée à ce jour |
| WRA | prefix | letters | powiat radomski | województwo mazowieckie | oui |  |
| ARA | prefix | letters | powiat radomski | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement ; aucune attribution enregistrée à ce jour |
| WSI | prefix | letters | powiat siedlecki | województwo mazowieckie | oui |  |
| ASI | prefix | letters | powiat siedlecki | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement ; aucune attribution enregistrée à ce jour |
| WSE | prefix | letters | powiat sierpecki | województwo mazowieckie | oui |  |
| ASE | prefix | letters | powiat sierpecki | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement ; aucune attribution enregistrée à ce jour |
| WSC | prefix | letters | powiat sochaczewski | województwo mazowieckie | oui |  |
| ASC | prefix | letters | powiat sochaczewski | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement ; aucune attribution enregistrée à ce jour |
| WSK | prefix | letters | powiat sokołowski | województwo mazowieckie | oui |  |
| ASK | prefix | letters | powiat sokołowski | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement ; aucune attribution enregistrée à ce jour |
| WSZ | prefix | letters | powiat szydłowiecki | województwo mazowieckie | oui |  |
| ASZ | prefix | letters | powiat szydłowiecki | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement ; aucune attribution enregistrée à ce jour |
| WA | prefix | letters | m.st. Warszawa | województwo mazowieckie | oui | Utilisé à : Bemowo, Białołęka |
| AA | prefix | letters | m.st. Warszawa | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement ; aucune attribution enregistrée sur des plaques standard |
| WB | prefix | letters | m.st. Warszawa | województwo mazowieckie | oui | Utilisé à : Bemowo, Białołęka, Bielany, Mokotów |
| AB | prefix | letters | m.st. Warszawa | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement ; aucune attribution enregistrée sur des plaques standard |
| WD | prefix | letters | m.st. Warszawa | województwo mazowieckie | oui | Utilisé à : Bielany, Ochota, Śródmieście |
| AD | prefix | letters | m.st. Warszawa | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement ; aucune attribution enregistrée sur des plaques standard |
| WE | prefix | letters | m.st. Warszawa | województwo mazowieckie | oui | Utilisé à : Mokotów, Praga-Południe, Praga-Północ |
| AE | prefix | letters | m.st. Warszawa | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement ; aucune attribution enregistrée sur des plaques standard |
| WF | prefix | letters | m.st. Warszawa | województwo mazowieckie | oui | Utilisé à : Praga-Południe, Wola, Żoliborz, Biuro Administracji i Spraw Obywatelskich |
| AF | prefix | letters | m.st. Warszawa | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement ; aucune attribution enregistrée sur des plaques standard |
| WH | prefix | letters | m.st. Warszawa | województwo mazowieckie | oui | Utilisé à : Praga-Południe, Praga-Północ, Targówek, Ursus |
| AH | prefix | letters | m.st. Warszawa | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement ; aucune attribution enregistrée sur des plaques standard |
| WI | prefix | letters | m.st. Warszawa | województwo mazowieckie | oui | Utilisé à : Mokotów, Praga-Północ, Śródmieście |
| AI | prefix | letters | m.st. Warszawa | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement ; aucune attribution enregistrée sur des plaques standard |
| WJ | prefix | letters | m.st. Warszawa | województwo mazowieckie | oui | Utilisé à : Bemowo, Mokotów, Praga-Południe, Śródmieście, Targówek |
| AJ | prefix | letters | m.st. Warszawa | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement ; aucune attribution enregistrée sur des plaques standard |
| WK | prefix | letters | m.st. Warszawa | województwo mazowieckie | oui | Utilisé à : Ursus, Ursynów, Wawer, Wola |
| AK | prefix | letters | m.st. Warszawa | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement ; aucune attribution enregistrée sur des plaques standard |
| WN | prefix | letters | m.st. Warszawa | województwo mazowieckie | oui | Utilisé à : Ochota, Ursynów, Żoliborz |
| AN | prefix | letters | m.st. Warszawa | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement ; aucune attribution enregistrée sur des plaques standard |
| WT | prefix | letters | m.st. Warszawa | województwo mazowieckie | oui | Utilisé à : Targówek, Wawer, Wilanów |
| AT | prefix | letters | m.st. Warszawa | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement ; aucune attribution enregistrée sur des plaques standard |
| WU | prefix | letters | m.st. Warszawa | województwo mazowieckie | oui | Utilisé à : Ochota, Praga-Południe, Ursynów, Wola, Sulejówek |
| AU | prefix | letters | m.st. Warszawa | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement ; aucune attribution enregistrée sur des plaques standard |
| WW | prefix | letters | m.st. Warszawa | województwo mazowieckie | oui | Utilisé à : Białołęka, Bielany, Rembertów, Wilanów, Włochy |
| AW | prefix | letters | m.st. Warszawa | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement ; aucune attribution enregistrée sur des plaques standard |
| WX | prefix | letters | m.st. Warszawa | województwo mazowieckie | oui | Utilisé à : Ursus, Wawer, Wesoła, Wilanów, Żoliborz |
| AX | prefix | letters | m.st. Warszawa | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement ; aucune attribution enregistrée sur des plaques standard |
| WY | prefix | letters | m.st. Warszawa | województwo mazowieckie | oui | Utilisé à : Rembertów, Wesoła, Wilanów, Włochy, Wola, Sulejówek, Biuro Administracji i Spraw Obywatelskich |
| AY | prefix | letters | m.st. Warszawa | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement ; aucune attribution enregistrée sur des plaques standard |
| WZ | prefix | letters | powiat warszawski zachodni | województwo mazowieckie | oui |  |
| AZ | prefix | letters | powiat warszawski zachodni | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement ; aucune attribution enregistrée à ce jour |
| WWE | prefix | letters | powiat węgrowski | województwo mazowieckie | oui |  |
| AWE | prefix | letters | powiat węgrowski | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement ; aucune attribution enregistrée à ce jour |
| WWL | prefix | letters | powiat wołomiński | województwo mazowieckie | oui |  |
| AWL | prefix | letters | powiat wołomiński | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement ; aucune attribution enregistrée à ce jour |
| WV | prefix | letters | powiat wołomiński | województwo mazowieckie | oui | Jusqu'ici uniquement sur des plaques de véhicules de collection |
| AV | prefix | letters | powiat wołomiński | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement ; aucune attribution enregistrée à ce jour |
| WWY | prefix | letters | powiat wyszkowski | województwo mazowieckie | oui |  |
| AWY | prefix | letters | powiat wyszkowski | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement ; aucune attribution enregistrée à ce jour |
| WZW | prefix | letters | powiat zwoleński | województwo mazowieckie | oui |  |
| AZW | prefix | letters | powiat zwoleński | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement ; aucune attribution enregistrée à ce jour |
| WZU | prefix | letters | powiat żuromiński | województwo mazowieckie | oui |  |
| AZU | prefix | letters | powiat żuromiński | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement ; aucune attribution enregistrée à ce jour |
| WZY | prefix | letters | powiat żyrardowski | województwo mazowieckie | oui |  |
| AZY | prefix | letters | powiat żyrardowski | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement ; aucune attribution enregistrée à ce jour |
| OP | prefix | letters | Opole | województwo opolskie | oui |  |
| OB | prefix | letters | powiat brzeski | województwo opolskie | oui |  |
| OGL | prefix | letters | powiat głubczycki | województwo opolskie | oui |  |
| OK | prefix | letters | powiat kędzierzyńsko-kozielski | województwo opolskie | oui |  |
| OKL | prefix | letters | powiat kluczborski | województwo opolskie | oui |  |
| OKR | prefix | letters | powiat krapkowicki | województwo opolskie | oui |  |
| ONA | prefix | letters | powiat namysłowski | województwo opolskie | oui |  |
| ONY | prefix | letters | powiat nyski | województwo opolskie | oui |  |
| ONX | prefix | letters | powiat nyski | województwo opolskie | oui | Jusqu'ici uniquement sur des plaques de véhicules de collection |
| OOL | prefix | letters | powiat oleski | województwo opolskie | oui |  |
| OPO | prefix | letters | powiat opolski | województwo opolskie | oui |  |
| OPR | prefix | letters | powiat prudnicki | województwo opolskie | oui |  |
| OST | prefix | letters | powiat strzelecki | województwo opolskie | oui |  |
| RK | prefix | letters | Krosno | województwo podkarpackie | oui |  |
| YK | prefix | letters | Krosno | województwo podkarpackie | non | Réserve avec la deuxième lettre de voïvodie Y selon le règlement ; aucune attribution enregistrée à ce jour |
| RP | prefix | letters | Przemyśl | województwo podkarpackie | oui |  |
| YP | prefix | letters | Przemyśl | województwo podkarpackie | non | Réserve avec la deuxième lettre de voïvodie Y selon le règlement ; aucune attribution enregistrée à ce jour |
| RZ | prefix | letters | Rzeszów | województwo podkarpackie | oui |  |
| YZ | prefix | letters | Rzeszów | województwo podkarpackie | non | Réserve avec la deuxième lettre de voïvodie Y selon le règlement ; aucune attribution enregistrée à ce jour |
| RT | prefix | letters | Tarnobrzeg | województwo podkarpackie | oui |  |
| YT | prefix | letters | Tarnobrzeg | województwo podkarpackie | non | Réserve avec la deuxième lettre de voïvodie Y selon le règlement ; aucune attribution enregistrée à ce jour |
| RBI | prefix | letters | powiat bieszczadzki | województwo podkarpackie | oui |  |
| YBI | prefix | letters | powiat bieszczadzki | województwo podkarpackie | non | Réserve avec la deuxième lettre de voïvodie Y selon le règlement ; aucune attribution enregistrée à ce jour |
| RBR | prefix | letters | powiat brzozowski | województwo podkarpackie | oui |  |
| YBR | prefix | letters | powiat brzozowski | województwo podkarpackie | non | Réserve avec la deuxième lettre de voïvodie Y selon le règlement ; aucune attribution enregistrée à ce jour |
| RDE | prefix | letters | powiat dębicki | województwo podkarpackie | oui |  |
| YDE | prefix | letters | powiat dębicki | województwo podkarpackie | non | Réserve avec la deuxième lettre de voïvodie Y selon le règlement ; aucune attribution enregistrée à ce jour |
| RJA | prefix | letters | powiat jarosławski | województwo podkarpackie | oui |  |
| YJA | prefix | letters | powiat jarosławski | województwo podkarpackie | non | Réserve avec la deuxième lettre de voïvodie Y selon le règlement ; aucune attribution enregistrée à ce jour |
| RJS | prefix | letters | powiat jasielski | województwo podkarpackie | oui |  |
| YJS | prefix | letters | powiat jasielski | województwo podkarpackie | oui | Jusqu'ici uniquement sur des plaques de véhicules de collection |
| RKL | prefix | letters | powiat kolbuszowski | województwo podkarpackie | oui |  |
| YKL | prefix | letters | powiat kolbuszowski | województwo podkarpackie | non | Réserve avec la deuxième lettre de voïvodie Y selon le règlement ; aucune attribution enregistrée à ce jour |
| RKR | prefix | letters | powiat krośnieński | województwo podkarpackie | oui |  |
| YKR | prefix | letters | powiat krośnieński | województwo podkarpackie | oui | Jusqu'ici uniquement sur des plaques de véhicules de collection |
| RLS | prefix | letters | powiat leski | województwo podkarpackie | oui |  |
| YLS | prefix | letters | powiat leski | województwo podkarpackie | non | Réserve avec la deuxième lettre de voïvodie Y selon le règlement ; aucune attribution enregistrée à ce jour |
| RLE | prefix | letters | powiat leżajski | województwo podkarpackie | oui |  |
| YLE | prefix | letters | powiat leżajski | województwo podkarpackie | non | Réserve avec la deuxième lettre de voïvodie Y selon le règlement ; aucune attribution enregistrée à ce jour |
| RLU | prefix | letters | powiat lubaczowski | województwo podkarpackie | oui |  |
| YLU | prefix | letters | powiat lubaczowski | województwo podkarpackie | non | Réserve avec la deuxième lettre de voïvodie Y selon le règlement ; aucune attribution enregistrée à ce jour |
| RLA | prefix | letters | powiat łańcucki | województwo podkarpackie | oui |  |
| YLA | prefix | letters | powiat łańcucki | województwo podkarpackie | non | Réserve avec la deuxième lettre de voïvodie Y selon le règlement ; aucune attribution enregistrée à ce jour |
| RMI | prefix | letters | powiat mielecki | województwo podkarpackie | oui |  |
| YMI | prefix | letters | powiat mielecki | województwo podkarpackie | non | Réserve avec la deuxième lettre de voïvodie Y selon le règlement ; aucune attribution enregistrée à ce jour |
| RNI | prefix | letters | powiat niżański | województwo podkarpackie | oui |  |
| YNI | prefix | letters | powiat niżański | województwo podkarpackie | non | Réserve avec la deuxième lettre de voïvodie Y selon le règlement ; aucune attribution enregistrée à ce jour |
| RPR | prefix | letters | powiat przemyski | województwo podkarpackie | oui |  |
| YPR | prefix | letters | powiat przemyski | województwo podkarpackie | non | Réserve avec la deuxième lettre de voïvodie Y selon le règlement ; aucune attribution enregistrée à ce jour |
| RPZ | prefix | letters | powiat przeworski | województwo podkarpackie | oui |  |
| YPZ | prefix | letters | powiat przeworski | województwo podkarpackie | non | Réserve avec la deuxième lettre de voïvodie Y selon le règlement ; aucune attribution enregistrée à ce jour |
| RRS | prefix | letters | powiat ropczycko-sędziszowski | województwo podkarpackie | oui |  |
| YRS | prefix | letters | powiat ropczycko-sędziszowski | województwo podkarpackie | non | Réserve avec la deuxième lettre de voïvodie Y selon le règlement ; aucune attribution enregistrée à ce jour |
| RZE | prefix | letters | powiat rzeszowski | województwo podkarpackie | oui |  |
| YZE | prefix | letters | powiat rzeszowski | województwo podkarpackie | non | Réserve avec la deuxième lettre de voïvodie Y selon le règlement ; aucune attribution enregistrée à ce jour |
| RZZ | prefix | letters | powiat rzeszowski | województwo podkarpackie | oui | Jusqu'ici uniquement sur des plaques de véhicules de collection |
| YZZ | prefix | letters | powiat rzeszowski | województwo podkarpackie | non | Réserve avec la deuxième lettre de voïvodie Y selon le règlement ; aucune attribution enregistrée à ce jour |
| RZR | prefix | letters | powiat rzeszowski | województwo podkarpackie | non | Code supplémentaire selon le règlement ; aucune attribution enregistrée à ce jour (réserve) |
| YZR | prefix | letters | powiat rzeszowski | województwo podkarpackie | non | Réserve avec la deuxième lettre de voïvodie Y selon le règlement ; aucune attribution enregistrée à ce jour |
| RSA | prefix | letters | powiat sanocki | województwo podkarpackie | oui |  |
| YSA | prefix | letters | powiat sanocki | województwo podkarpackie | non | Réserve avec la deuxième lettre de voïvodie Y selon le règlement ; aucune attribution enregistrée à ce jour |
| RST | prefix | letters | powiat stalowowolski | województwo podkarpackie | oui |  |
| YST | prefix | letters | powiat stalowowolski | województwo podkarpackie | non | Réserve avec la deuxième lettre de voïvodie Y selon le règlement ; aucune attribution enregistrée à ce jour |
| RSR | prefix | letters | powiat strzyżowski | województwo podkarpackie | oui |  |
| YSR | prefix | letters | powiat strzyżowski | województwo podkarpackie | non | Réserve avec la deuxième lettre de voïvodie Y selon le règlement ; aucune attribution enregistrée à ce jour |
| RTA | prefix | letters | powiat tarnobrzeski | województwo podkarpackie | oui |  |
| YTA | prefix | letters | powiat tarnobrzeski | województwo podkarpackie | non | Réserve avec la deuxième lettre de voïvodie Y selon le règlement ; aucune attribution enregistrée à ce jour |
| BI | prefix | letters | Białystok | województwo podlaskie | oui |  |
| BL | prefix | letters | Łomża | województwo podlaskie | oui |  |
| BS | prefix | letters | Suwałki | województwo podlaskie | oui |  |
| BAU | prefix | letters | powiat augustowski | województwo podlaskie | oui |  |
| BIA | prefix | letters | powiat białostocki | województwo podlaskie | oui |  |
| BIB | prefix | letters | powiat białostocki | województwo podlaskie | oui | Jusqu'ici uniquement sur des plaques de véhicules de collection |
| BBI | prefix | letters | powiat bielski | województwo podlaskie | oui |  |
| BGR | prefix | letters | powiat grajewski | województwo podlaskie | oui |  |
| BHA | prefix | letters | powiat hajnowski | województwo podlaskie | oui |  |
| BKL | prefix | letters | powiat kolneński | województwo podlaskie | oui |  |
| BLM | prefix | letters | powiat łomżyński | województwo podlaskie | oui |  |
| BMN | prefix | letters | powiat moniecki | województwo podlaskie | oui |  |
| BSE | prefix | letters | powiat sejneński | województwo podlaskie | oui |  |
| BSI | prefix | letters | powiat siemiatycki | województwo podlaskie | oui |  |
| BSK | prefix | letters | powiat sokólski | województwo podlaskie | oui |  |
| BSU | prefix | letters | powiat suwalski | województwo podlaskie | oui |  |
| BWM | prefix | letters | powiat wysokomazowiecki | województwo podlaskie | oui |  |
| BZA | prefix | letters | powiat zambrowski | województwo podlaskie | oui |  |
| GD | prefix | letters | Gdańsk | województwo pomorskie | oui |  |
| XD | prefix | letters | Gdańsk | województwo pomorskie | non | Réserve avec la deuxième lettre de voïvodie X selon le règlement ; aucune attribution enregistrée à ce jour |
| GA | prefix | letters | Gdynia | województwo pomorskie | oui |  |
| XA | prefix | letters | Gdynia | województwo pomorskie | non | Réserve avec la deuxième lettre de voïvodie X selon le règlement ; aucune attribution enregistrée à ce jour |
| GS | prefix | letters | Słupsk | województwo pomorskie | oui |  |
| XS | prefix | letters | Słupsk | województwo pomorskie | non | Réserve avec la deuxième lettre de voïvodie X selon le règlement ; aucune attribution enregistrée à ce jour |
| GSP | prefix | letters | Sopot | województwo pomorskie | oui | Ville à statut de powiat dotée d'un code à trois lettres |
| XSP | prefix | letters | Sopot | województwo pomorskie | non | Réserve avec la deuxième lettre de voïvodie X selon le règlement ; aucune attribution enregistrée à ce jour |
| GBY | prefix | letters | powiat bytowski | województwo pomorskie | oui |  |
| XBY | prefix | letters | powiat bytowski | województwo pomorskie | non | Réserve avec la deuxième lettre de voïvodie X selon le règlement ; aucune attribution enregistrée à ce jour |
| GCH | prefix | letters | powiat chojnicki | województwo pomorskie | oui |  |
| XCH | prefix | letters | powiat chojnicki | województwo pomorskie | non | Réserve avec la deuxième lettre de voïvodie X selon le règlement ; aucune attribution enregistrée à ce jour |
| GCZ | prefix | letters | powiat człuchowski | województwo pomorskie | oui |  |
| XCZ | prefix | letters | powiat człuchowski | województwo pomorskie | non | Réserve avec la deuxième lettre de voïvodie X selon le règlement ; aucune attribution enregistrée à ce jour |
| GDA | prefix | letters | powiat gdański | województwo pomorskie | oui |  |
| XDA | prefix | letters | powiat gdański | województwo pomorskie | oui | Jusqu'ici uniquement sur des plaques de véhicules de collection |
| GKA | prefix | letters | powiat kartuski | województwo pomorskie | oui |  |
| XKA | prefix | letters | powiat kartuski | województwo pomorskie | non | Réserve avec la deuxième lettre de voïvodie X selon le règlement ; aucune attribution enregistrée à ce jour |
| GKY | prefix | letters | powiat kartuski | województwo pomorskie | oui | Jusqu'ici uniquement sur des plaques de véhicules de collection |
| XKY | prefix | letters | powiat kartuski | województwo pomorskie | non | Réserve avec la deuxième lettre de voïvodie X selon le règlement ; aucune attribution enregistrée à ce jour |
| GKZ | prefix | letters | powiat kartuski | województwo pomorskie | oui | Jusqu'ici uniquement sur des plaques de véhicules de collection |
| XKZ | prefix | letters | powiat kartuski | województwo pomorskie | non | Réserve avec la deuxième lettre de voïvodie X selon le règlement ; aucune attribution enregistrée à ce jour |
| GKS | prefix | letters | powiat kościerski | województwo pomorskie | oui |  |
| XKS | prefix | letters | powiat kościerski | województwo pomorskie | non | Réserve avec la deuxième lettre de voïvodie X selon le règlement ; aucune attribution enregistrée à ce jour |
| GKW | prefix | letters | powiat kwidzyński | województwo pomorskie | oui |  |
| XKW | prefix | letters | powiat kwidzyński | województwo pomorskie | non | Réserve avec la deuxième lettre de voïvodie X selon le règlement ; aucune attribution enregistrée à ce jour |
| GLE | prefix | letters | powiat lęborski | województwo pomorskie | oui |  |
| XLE | prefix | letters | powiat lęborski | województwo pomorskie | non | Réserve avec la deuxième lettre de voïvodie X selon le règlement ; aucune attribution enregistrée à ce jour |
| GMB | prefix | letters | powiat malborski | województwo pomorskie | oui |  |
| XMB | prefix | letters | powiat malborski | województwo pomorskie | non | Réserve avec la deuxième lettre de voïvodie X selon le règlement ; aucune attribution enregistrée à ce jour |
| GND | prefix | letters | powiat nowodworski | województwo pomorskie | oui |  |
| XND | prefix | letters | powiat nowodworski | województwo pomorskie | non | Réserve avec la deuxième lettre de voïvodie X selon le règlement ; aucune attribution enregistrée à ce jour |
| GPU | prefix | letters | powiat pucki | województwo pomorskie | oui |  |
| XPU | prefix | letters | powiat pucki | województwo pomorskie | non | Réserve avec la deuxième lettre de voïvodie X selon le règlement ; aucune attribution enregistrée à ce jour |
| GSL | prefix | letters | powiat słupski | województwo pomorskie | oui |  |
| XSL | prefix | letters | powiat słupski | województwo pomorskie | non | Réserve avec la deuxième lettre de voïvodie X selon le règlement ; aucune attribution enregistrée à ce jour |
| GST | prefix | letters | powiat starogardzki | województwo pomorskie | oui |  |
| XST | prefix | letters | powiat starogardzki | województwo pomorskie | oui | Jusqu'ici uniquement sur des plaques de véhicules de collection |
| GSZ | prefix | letters | powiat sztumski | województwo pomorskie | oui |  |
| XSZ | prefix | letters | powiat sztumski | województwo pomorskie | non | Réserve avec la deuxième lettre de voïvodie X selon le règlement ; aucune attribution enregistrée à ce jour |
| GTC | prefix | letters | powiat tczewski | województwo pomorskie | oui |  |
| XTC | prefix | letters | powiat tczewski | województwo pomorskie | non | Réserve avec la deuxième lettre de voïvodie X selon le règlement ; aucune attribution enregistrée à ce jour |
| GWE | prefix | letters | powiat wejherowski | województwo pomorskie | oui |  |
| XWE | prefix | letters | powiat wejherowski | województwo pomorskie | oui | Jusqu'ici uniquement sur des plaques de véhicules de collection |
| GWO | prefix | letters | powiat wejherowski | województwo pomorskie | oui | Jusqu'ici uniquement sur des plaques de véhicules de collection |
| XWO | prefix | letters | powiat wejherowski | województwo pomorskie | non | Réserve avec la deuxième lettre de voïvodie X selon le règlement ; aucune attribution enregistrée à ce jour |
| SB | prefix | letters | Bielsko-Biała | województwo śląskie | oui |  |
| IB | prefix | letters | Bielsko-Biała | województwo śląskie | non | Réserve avec la deuxième lettre de voïvodie I selon le règlement ; aucune attribution enregistrée à ce jour |
| SY | prefix | letters | Bytom | województwo śląskie | oui |  |
| IY | prefix | letters | Bytom | województwo śląskie | non | Réserve avec la deuxième lettre de voïvodie I selon le règlement ; aucune attribution enregistrée à ce jour |
| SH | prefix | letters | Chorzów | województwo śląskie | oui |  |
| IH | prefix | letters | Chorzów | województwo śląskie | non | Réserve avec la deuxième lettre de voïvodie I selon le règlement ; aucune attribution enregistrée à ce jour |
| SC | prefix | letters | Częstochowa | województwo śląskie | oui |  |
| IC | prefix | letters | Częstochowa | województwo śląskie | non | Réserve avec la deuxième lettre de voïvodie I selon le règlement ; aucune attribution enregistrée à ce jour |
| SD | prefix | letters | Dąbrowa Górnicza | województwo śląskie | oui |  |
| ID | prefix | letters | Dąbrowa Górnicza | województwo śląskie | non | Réserve avec la deuxième lettre de voïvodie I selon le règlement ; aucune attribution enregistrée à ce jour |
| SG | prefix | letters | Gliwice | województwo śląskie | oui |  |
| IG | prefix | letters | Gliwice | województwo śląskie | non | Réserve avec la deuxième lettre de voïvodie I selon le règlement ; aucune attribution enregistrée à ce jour |
| SJZ | prefix | letters | Jastrzębie-Zdrój | województwo śląskie | oui | Ville à statut de powiat dotée d'un code à trois lettres |
| IJZ | prefix | letters | Jastrzębie-Zdrój | województwo śląskie | non | Réserve avec la deuxième lettre de voïvodie I selon le règlement ; aucune attribution enregistrée à ce jour |
| SJ | prefix | letters | Jaworzno | województwo śląskie | oui |  |
| IJ | prefix | letters | Jaworzno | województwo śląskie | non | Réserve avec la deuxième lettre de voïvodie I selon le règlement ; aucune attribution enregistrée à ce jour |
| SK | prefix | letters | Katowice | województwo śląskie | oui |  |
| IK | prefix | letters | Katowice | województwo śląskie | non | Réserve avec la deuxième lettre de voïvodie I selon le règlement ; aucune attribution enregistrée à ce jour |
| SM | prefix | letters | Mysłowice | województwo śląskie | oui |  |
| IM | prefix | letters | Mysłowice | województwo śląskie | non | Réserve avec la deuxième lettre de voïvodie I selon le règlement ; aucune attribution enregistrée à ce jour |
| SPI | prefix | letters | Piekary Śląskie | województwo śląskie | oui | Ville à statut de powiat dotée d'un code à trois lettres |
| IPI | prefix | letters | Piekary Śląskie | województwo śląskie | non | Réserve avec la deuxième lettre de voïvodie I selon le règlement ; aucune attribution enregistrée à ce jour |
| SRS | prefix | letters | Ruda Śląska | województwo śląskie | oui | Depuis l'introduction de SL, seulement pour les remorques, les cyclomoteurs et les véhicules de collection |
| IRS | prefix | letters | Ruda Śląska | województwo śląskie | non | Réserve avec la deuxième lettre de voïvodie I selon le règlement ; aucune attribution enregistrée à ce jour |
| SL | prefix | letters | Ruda Śląska | województwo śląskie | oui | Depuis 2001 pour les voitures particulières, les motos et les tracteurs |
| IL | prefix | letters | Ruda Śląska | województwo śląskie | non | Réserve avec la deuxième lettre de voïvodie I selon le règlement ; aucune attribution enregistrée à ce jour |
| SR | prefix | letters | Rybnik | województwo śląskie | oui |  |
| IR | prefix | letters | Rybnik | województwo śląskie | non | Réserve avec la deuxième lettre de voïvodie I selon le règlement ; aucune attribution enregistrée à ce jour |
| SI | prefix | letters | Siemianowice Śląskie | województwo śląskie | oui |  |
| II | prefix | letters | Siemianowice Śląskie | województwo śląskie | non | Réserve avec la deuxième lettre de voïvodie I selon le règlement ; aucune attribution enregistrée à ce jour |
| SO | prefix | letters | Sosnowiec | województwo śląskie | oui |  |
| IO | prefix | letters | Sosnowiec | województwo śląskie | non | Réserve avec la deuxième lettre de voïvodie I selon le règlement ; aucune attribution enregistrée à ce jour |
| SW | prefix | letters | Świętochłowice | województwo śląskie | oui |  |
| IW | prefix | letters | Świętochłowice | województwo śląskie | non | Réserve avec la deuxième lettre de voïvodie I selon le règlement ; aucune attribution enregistrée à ce jour |
| ST | prefix | letters | Tychy | województwo śląskie | oui |  |
| IT | prefix | letters | Tychy | województwo śląskie | non | Réserve avec la deuxième lettre de voïvodie I selon le règlement ; aucune attribution enregistrée à ce jour |
| SZ | prefix | letters | Zabrze | województwo śląskie | oui |  |
| IZ | prefix | letters | Zabrze | województwo śląskie | non | Réserve avec la deuxième lettre de voïvodie I selon le règlement ; aucune attribution enregistrée à ce jour |
| SZO | prefix | letters | Żory | województwo śląskie | oui | Ville à statut de powiat dotée d'un code à trois lettres |
| IZO | prefix | letters | Żory | województwo śląskie | non | Réserve avec la deuxième lettre de voïvodie I selon le règlement ; aucune attribution enregistrée à ce jour |
| SBE | prefix | letters | powiat będziński | województwo śląskie | oui |  |
| IBE | prefix | letters | powiat będziński | województwo śląskie | non | Réserve avec la deuxième lettre de voïvodie I selon le règlement ; aucune attribution enregistrée à ce jour |
| SE | prefix | letters | powiat będziński | województwo śląskie | oui | Jusqu'ici uniquement sur des plaques de véhicules de collection |
| IE | prefix | letters | powiat będziński | województwo śląskie | non | Réserve avec la deuxième lettre de voïvodie I selon le règlement ; aucune attribution enregistrée à ce jour |
| SBN | prefix | letters | powiat będziński | województwo śląskie | non | Code supplémentaire selon le règlement ; aucune attribution enregistrée à ce jour (réserve) |
| IBN | prefix | letters | powiat będziński | województwo śląskie | non | Réserve avec la deuxième lettre de voïvodie I selon le règlement ; aucune attribution enregistrée à ce jour |
| SBI | prefix | letters | powiat bielski | województwo śląskie | oui |  |
| IBI | prefix | letters | powiat bielski | województwo śląskie | oui | Jusqu'ici uniquement sur des plaques de véhicules de collection |
| SCI | prefix | letters | powiat cieszyński | województwo śląskie | oui |  |
| ICI | prefix | letters | powiat cieszyński | województwo śląskie | oui | Jusqu'ici uniquement sur des plaques de véhicules de collection |
| SCN | prefix | letters | powiat cieszyński | województwo śląskie | oui | Jusqu'ici uniquement sur des plaques de véhicules de collection |
| ICN | prefix | letters | powiat cieszyński | województwo śląskie | non | Réserve avec la deuxième lettre de voïvodie I selon le règlement ; aucune attribution enregistrée à ce jour |
| SCZ | prefix | letters | powiat częstochowski | województwo śląskie | oui |  |
| ICZ | prefix | letters | powiat częstochowski | województwo śląskie | oui | Créé sur wptr.pl ; aucune plaque délivrée enregistrée à ce jour |
| SGL | prefix | letters | powiat gliwicki | województwo śląskie | oui |  |
| IGL | prefix | letters | powiat gliwicki | województwo śląskie | oui | Depuis juillet 2025 sur les plaques de moto |
| SKL | prefix | letters | powiat kłobucki | województwo śląskie | oui |  |
| IKL | prefix | letters | powiat kłobucki | województwo śląskie | non | Réserve avec la deuxième lettre de voïvodie I selon le règlement ; aucune attribution enregistrée à ce jour |
| SLU | prefix | letters | powiat lubliniecki | województwo śląskie | oui |  |
| ILU | prefix | letters | powiat lubliniecki | województwo śląskie | non | Réserve avec la deuxième lettre de voïvodie I selon le règlement ; aucune attribution enregistrée à ce jour |
| SMI | prefix | letters | powiat mikołowski | województwo śląskie | oui |  |
| IMI | prefix | letters | powiat mikołowski | województwo śląskie | non | Réserve avec la deuxième lettre de voïvodie I selon le règlement ; aucune attribution enregistrée à ce jour |
| SMY | prefix | letters | powiat myszkowski | województwo śląskie | oui |  |
| IMY | prefix | letters | powiat myszkowski | województwo śląskie | non | Réserve avec la deuxième lettre de voïvodie I selon le règlement ; aucune attribution enregistrée à ce jour |
| SPS | prefix | letters | powiat pszczyński | województwo śląskie | oui |  |
| IPS | prefix | letters | powiat pszczyński | województwo śląskie | oui | Jusqu'ici uniquement sur des plaques de véhicules de collection |
| SRC | prefix | letters | powiat raciborski | województwo śląskie | oui |  |
| IRC | prefix | letters | powiat raciborski | województwo śląskie | oui | Uniquement pour les motos historiques |
| SRB | prefix | letters | powiat rybnicki | województwo śląskie | oui |  |
| IRB | prefix | letters | powiat rybnicki | województwo śląskie | non | Réserve avec la deuxième lettre de voïvodie I selon le règlement ; aucune attribution enregistrée à ce jour |
| STA | prefix | letters | powiat tarnogórski | województwo śląskie | oui |  |
| ITA | prefix | letters | powiat tarnogórski | województwo śląskie | oui | Jusqu'ici uniquement sur des plaques de véhicules de collection |
| STR | prefix | letters | powiat tarnogórski | województwo śląskie | non | Code supplémentaire selon le règlement ; aucune attribution enregistrée à ce jour (réserve) |
| ITR | prefix | letters | powiat tarnogórski | województwo śląskie | non | Réserve avec la deuxième lettre de voïvodie I selon le règlement ; aucune attribution enregistrée à ce jour |
| STN | prefix | letters | powiat tarnogórski | województwo śląskie | non | Code supplémentaire selon le règlement ; aucune attribution enregistrée à ce jour (réserve) |
| ITN | prefix | letters | powiat tarnogórski | województwo śląskie | non | Réserve avec la deuxième lettre de voïvodie I selon le règlement ; aucune attribution enregistrée à ce jour |
| SBL | prefix | letters | powiat bieruńsko-lędziński | województwo śląskie | oui |  |
| IBL | prefix | letters | powiat bieruńsko-lędziński | województwo śląskie | non | Réserve avec la deuxième lettre de voïvodie I selon le règlement ; aucune attribution enregistrée à ce jour |
| SWD | prefix | letters | powiat wodzisławski | województwo śląskie | oui |  |
| IWD | prefix | letters | powiat wodzisławski | województwo śląskie | non | Réserve avec la deuxième lettre de voïvodie I selon le règlement ; aucune attribution enregistrée à ce jour |
| SWZ | prefix | letters | powiat wodzisławski | województwo śląskie | non | Code supplémentaire selon le règlement ; aucune attribution enregistrée à ce jour (réserve) |
| IWZ | prefix | letters | powiat wodzisławski | województwo śląskie | non | Réserve avec la deuxième lettre de voïvodie I selon le règlement ; aucune attribution enregistrée à ce jour |
| SZA | prefix | letters | powiat zawierciański | województwo śląskie | oui |  |
| IZA | prefix | letters | powiat zawierciański | województwo śląskie | non | Réserve avec la deuxième lettre de voïvodie I selon le règlement ; aucune attribution enregistrée à ce jour |
| SZY | prefix | letters | powiat żywiecki | województwo śląskie | oui |  |
| IZY | prefix | letters | powiat żywiecki | województwo śląskie | non | Réserve avec la deuxième lettre de voïvodie I selon le règlement ; aucune attribution enregistrée à ce jour |
| TK | prefix | letters | Kielce | województwo świętokrzyskie | oui |  |
| TBU | prefix | letters | powiat buski | województwo świętokrzyskie | oui |  |
| TJE | prefix | letters | powiat jędrzejowski | województwo świętokrzyskie | oui |  |
| TKA | prefix | letters | powiat kazimierski | województwo świętokrzyskie | oui |  |
| TKI | prefix | letters | powiat kielecki | województwo świętokrzyskie | oui |  |
| TKC | prefix | letters | powiat kielecki | województwo świętokrzyskie | oui | Jusqu'ici uniquement sur des plaques de véhicules de collection |
| TKM | prefix | letters | powiat kielecki | województwo świętokrzyskie | non | Code supplémentaire selon le règlement ; aucune attribution enregistrée à ce jour (réserve) |
| TKP | prefix | letters | powiat kielecki | województwo świętokrzyskie | non | Code supplémentaire selon le règlement ; aucune attribution enregistrée à ce jour (réserve) |
| TKN | prefix | letters | powiat konecki | województwo świętokrzyskie | oui |  |
| TOP | prefix | letters | powiat opatowski | województwo świętokrzyskie | oui |  |
| TOS | prefix | letters | powiat ostrowiecki | województwo świętokrzyskie | oui |  |
| TPI | prefix | letters | powiat pińczowski | województwo świętokrzyskie | oui |  |
| TSA | prefix | letters | powiat sandomierski | województwo świętokrzyskie | oui |  |
| TSK | prefix | letters | powiat skarżyski | województwo świętokrzyskie | oui |  |
| TST | prefix | letters | powiat starachowicki | województwo świętokrzyskie | oui |  |
| TSZ | prefix | letters | powiat staszowski | województwo świętokrzyskie | oui |  |
| TLW | prefix | letters | powiat włoszczowski | województwo świętokrzyskie | oui |  |
| NE | prefix | letters | Elbląg | województwo warmińsko-mazurskie | oui |  |
| NO | prefix | letters | Olsztyn | województwo warmińsko-mazurskie | oui |  |
| NBA | prefix | letters | powiat bartoszycki | województwo warmińsko-mazurskie | oui |  |
| NBR | prefix | letters | powiat braniewski | województwo warmińsko-mazurskie | oui |  |
| NDZ | prefix | letters | powiat działdowski | województwo warmińsko-mazurskie | oui |  |
| NEB | prefix | letters | powiat elbląski | województwo warmińsko-mazurskie | oui |  |
| NEL | prefix | letters | powiat ełcki | województwo warmińsko-mazurskie | oui |  |
| NGI | prefix | letters | powiat giżycki | województwo warmińsko-mazurskie | oui |  |
| NIL | prefix | letters | powiat iławski | województwo warmińsko-mazurskie | oui |  |
| NKE | prefix | letters | powiat kętrzyński | województwo warmińsko-mazurskie | oui |  |
| NLI | prefix | letters | powiat lidzbarski | województwo warmińsko-mazurskie | oui |  |
| NMR | prefix | letters | powiat mrągowski | województwo warmińsko-mazurskie | oui |  |
| NNI | prefix | letters | powiat nidzicki | województwo warmińsko-mazurskie | oui |  |
| NNM | prefix | letters | powiat nowomiejski | województwo warmińsko-mazurskie | oui |  |
| NOE | prefix | letters | powiat olecki | województwo warmińsko-mazurskie | oui |  |
| NGO | prefix | letters | powiat gołdapski | województwo warmińsko-mazurskie | oui |  |
| NOL | prefix | letters | powiat olsztyński | województwo warmińsko-mazurskie | oui |  |
| NOZ | prefix | letters | powiat olsztyński | województwo warmińsko-mazurskie | oui | Jusqu'ici uniquement sur des plaques de véhicules de collection |
| NOP | prefix | letters | powiat olsztyński | województwo warmińsko-mazurskie | non | Code supplémentaire selon le règlement ; aucune attribution enregistrée à ce jour (réserve) |
| NOS | prefix | letters | powiat ostródzki | województwo warmińsko-mazurskie | oui |  |
| NOT | prefix | letters | powiat ostródzki | województwo warmińsko-mazurskie | oui | Uniquement pour les cyclomoteurs historiques |
| NOX | prefix | letters | powiat ostródzki | województwo warmińsko-mazurskie | non | Code supplémentaire selon le règlement ; aucune attribution enregistrée à ce jour (réserve) |
| NPI | prefix | letters | powiat piski | województwo warmińsko-mazurskie | oui |  |
| NSZ | prefix | letters | powiat szczycieński | województwo warmińsko-mazurskie | oui |  |
| NWE | prefix | letters | powiat węgorzewski | województwo warmińsko-mazurskie | oui |  |
| PK | prefix | letters | Kalisz | województwo wielkopolskie | oui |  |
| MK | prefix | letters | Kalisz | województwo wielkopolskie | non | Réserve avec la deuxième lettre de voïvodie M selon le règlement ; aucune attribution enregistrée à ce jour |
| PA | prefix | letters | Kalisz | województwo wielkopolskie | non | Code supplémentaire selon le règlement ; aucune attribution enregistrée à ce jour (réserve) |
| MA | prefix | letters | Kalisz | województwo wielkopolskie | non | Réserve avec la deuxième lettre de voïvodie M selon le règlement ; aucune attribution enregistrée à ce jour |
| PKO | prefix | letters | Konin | województwo wielkopolskie | oui | Code plus ancien de Konin, parallèlement à PN |
| MKO | prefix | letters | Konin | województwo wielkopolskie | non | Réserve avec la deuxième lettre de voïvodie M selon le règlement ; aucune attribution enregistrée à ce jour |
| PN | prefix | letters | Konin | województwo wielkopolskie | oui |  |
| MN | prefix | letters | Konin | województwo wielkopolskie | non | Réserve avec la deuxième lettre de voïvodie M selon le règlement ; aucune attribution enregistrée à ce jour |
| PL | prefix | letters | Leszno | województwo wielkopolskie | oui |  |
| ML | prefix | letters | Leszno | województwo wielkopolskie | non | Réserve avec la deuxième lettre de voïvodie M selon le règlement ; aucune attribution enregistrée à ce jour |
| PO | prefix | letters | Poznań | województwo wielkopolskie | oui |  |
| MO | prefix | letters | Poznań | województwo wielkopolskie | non | Réserve avec la deuxième lettre de voïvodie M selon le règlement ; aucune attribution enregistrée à ce jour |
| PY | prefix | letters | Poznań | województwo wielkopolskie | oui | Possible pour tous les types de véhicules depuis mars 2022 |
| MY | prefix | letters | Poznań | województwo wielkopolskie | non | Réserve avec la deuxième lettre de voïvodie M selon le règlement ; aucune attribution enregistrée à ce jour |
| PX | prefix | letters | Poznań | województwo wielkopolskie | non | Code supplémentaire selon le règlement ; aucune attribution enregistrée à ce jour (réserve) |
| MX | prefix | letters | Poznań | województwo wielkopolskie | non | Réserve avec la deuxième lettre de voïvodie M selon le règlement ; aucune attribution enregistrée à ce jour |
| PCH | prefix | letters | powiat chodzieski | województwo wielkopolskie | oui |  |
| MCH | prefix | letters | powiat chodzieski | województwo wielkopolskie | non | Réserve avec la deuxième lettre de voïvodie M selon le règlement ; aucune attribution enregistrée à ce jour |
| PCT | prefix | letters | powiat czarnkowsko-trzcianecki | województwo wielkopolskie | oui |  |
| MCT | prefix | letters | powiat czarnkowsko-trzcianecki | województwo wielkopolskie | non | Réserve avec la deuxième lettre de voïvodie M selon le règlement ; aucune attribution enregistrée à ce jour |
| PGN | prefix | letters | powiat gnieźnieński | województwo wielkopolskie | oui |  |
| MGN | prefix | letters | powiat gnieźnieński | województwo wielkopolskie | oui | Créé sur wptr.pl ; aucune plaque délivrée enregistrée à ce jour |
| PGS | prefix | letters | powiat gostyński | województwo wielkopolskie | oui |  |
| MGS | prefix | letters | powiat gostyński | województwo wielkopolskie | non | Réserve avec la deuxième lettre de voïvodie M selon le règlement ; aucune attribution enregistrée à ce jour |
| PGO | prefix | letters | powiat grodziski | województwo wielkopolskie | oui |  |
| MGO | prefix | letters | powiat grodziski | województwo wielkopolskie | non | Réserve avec la deuxième lettre de voïvodie M selon le règlement ; aucune attribution enregistrée à ce jour |
| PJA | prefix | letters | powiat jarociński | województwo wielkopolskie | oui |  |
| MJA | prefix | letters | powiat jarociński | województwo wielkopolskie | non | Réserve avec la deuxième lettre de voïvodie M selon le règlement ; aucune attribution enregistrée à ce jour |
| PKA | prefix | letters | powiat kaliski | województwo wielkopolskie | oui |  |
| MKA | prefix | letters | powiat kaliski | województwo wielkopolskie | oui | Créé sur wptr.pl ; aucune plaque délivrée enregistrée à ce jour |
| PKE | prefix | letters | powiat kępiński | województwo wielkopolskie | oui |  |
| MKE | prefix | letters | powiat kępiński | województwo wielkopolskie | non | Réserve avec la deuxième lettre de voïvodie M selon le règlement ; aucune attribution enregistrée à ce jour |
| PKL | prefix | letters | powiat kolski | województwo wielkopolskie | oui |  |
| MKL | prefix | letters | powiat kolski | województwo wielkopolskie | non | Réserve avec la deuxième lettre de voïvodie M selon le règlement ; aucune attribution enregistrée à ce jour |
| PKN | prefix | letters | powiat koniński | województwo wielkopolskie | oui |  |
| MKN | prefix | letters | powiat koniński | województwo wielkopolskie | non | Réserve avec la deuxième lettre de voïvodie M selon le règlement ; aucune attribution enregistrée à ce jour |
| PKS | prefix | letters | powiat kościański | województwo wielkopolskie | oui |  |
| MKS | prefix | letters | powiat kościański | województwo wielkopolskie | non | Réserve avec la deuxième lettre de voïvodie M selon le règlement ; aucune attribution enregistrée à ce jour |
| PKR | prefix | letters | powiat krotoszyński | województwo wielkopolskie | oui |  |
| MKR | prefix | letters | powiat krotoszyński | województwo wielkopolskie | non | Réserve avec la deuxième lettre de voïvodie M selon le règlement ; aucune attribution enregistrée à ce jour |
| PLE | prefix | letters | powiat leszczyński | województwo wielkopolskie | oui |  |
| MLE | prefix | letters | powiat leszczyński | województwo wielkopolskie | non | Réserve avec la deuxième lettre de voïvodie M selon le règlement ; aucune attribution enregistrée à ce jour |
| PMI | prefix | letters | powiat międzychodzki | województwo wielkopolskie | oui |  |
| MMI | prefix | letters | powiat międzychodzki | województwo wielkopolskie | non | Réserve avec la deuxième lettre de voïvodie M selon le règlement ; aucune attribution enregistrée à ce jour |
| PNT | prefix | letters | powiat nowotomyski | województwo wielkopolskie | oui |  |
| MNT | prefix | letters | powiat nowotomyski | województwo wielkopolskie | non | Réserve avec la deuxième lettre de voïvodie M selon le règlement ; aucune attribution enregistrée à ce jour |
| POB | prefix | letters | powiat obornicki | województwo wielkopolskie | oui |  |
| MOB | prefix | letters | powiat obornicki | województwo wielkopolskie | non | Réserve avec la deuxième lettre de voïvodie M selon le règlement ; aucune attribution enregistrée à ce jour |
| POS | prefix | letters | powiat ostrowski | województwo wielkopolskie | oui |  |
| MOS | prefix | letters | powiat ostrowski | województwo wielkopolskie | oui | Créé sur wptr.pl ; aucune plaque délivrée enregistrée à ce jour |
| POT | prefix | letters | powiat ostrzeszowski | województwo wielkopolskie | oui |  |
| MOT | prefix | letters | powiat ostrzeszowski | województwo wielkopolskie | non | Réserve avec la deuxième lettre de voïvodie M selon le règlement ; aucune attribution enregistrée à ce jour |
| PP | prefix | letters | powiat pilski | województwo wielkopolskie | oui |  |
| MP | prefix | letters | powiat pilski | województwo wielkopolskie | non | Réserve avec la deuxième lettre de voïvodie M selon le règlement ; aucune attribution enregistrée à ce jour |
| PPL | prefix | letters | powiat pleszewski | województwo wielkopolskie | oui |  |
| MPL | prefix | letters | powiat pleszewski | województwo wielkopolskie | non | Réserve avec la deuxième lettre de voïvodie M selon le règlement ; aucune attribution enregistrée à ce jour |
| POZ | prefix | letters | powiat poznański | województwo wielkopolskie | oui | Parallèlement à PZ ; désormais uniquement pour les cyclomoteurs et les véhicules de collection |
| MOZ | prefix | letters | powiat poznański | województwo wielkopolskie | non | Réserve avec la deuxième lettre de voïvodie M selon le règlement ; aucune attribution enregistrée à ce jour |
| PZ | prefix | letters | powiat poznański | województwo wielkopolskie | oui |  |
| MZ | prefix | letters | powiat poznański | województwo wielkopolskie | non | Réserve avec la deuxième lettre de voïvodie M selon le règlement ; aucune attribution enregistrée à ce jour |
| PRA | prefix | letters | powiat rawicki | województwo wielkopolskie | oui |  |
| MRA | prefix | letters | powiat rawicki | województwo wielkopolskie | non | Réserve avec la deuxième lettre de voïvodie M selon le règlement ; aucune attribution enregistrée à ce jour |
| PSL | prefix | letters | powiat słupecki | województwo wielkopolskie | oui |  |
| MSL | prefix | letters | powiat słupecki | województwo wielkopolskie | non | Réserve avec la deuxième lettre de voïvodie M selon le règlement ; aucune attribution enregistrée à ce jour |
| PSZ | prefix | letters | powiat szamotulski | województwo wielkopolskie | oui |  |
| MSZ | prefix | letters | powiat szamotulski | województwo wielkopolskie | non | Réserve avec la deuxième lettre de voïvodie M selon le règlement ; aucune attribution enregistrée à ce jour |
| PSR | prefix | letters | powiat średzki | województwo wielkopolskie | oui |  |
| MSR | prefix | letters | powiat średzki | województwo wielkopolskie | non | Réserve avec la deuxième lettre de voïvodie M selon le règlement ; aucune attribution enregistrée à ce jour |
| PSE | prefix | letters | powiat śremski | województwo wielkopolskie | oui |  |
| MSE | prefix | letters | powiat śremski | województwo wielkopolskie | non | Réserve avec la deuxième lettre de voïvodie M selon le règlement ; aucune attribution enregistrée à ce jour |
| PTU | prefix | letters | powiat turecki | województwo wielkopolskie | oui |  |
| MTU | prefix | letters | powiat turecki | województwo wielkopolskie | oui | Depuis 2023 pour les motos et les cyclomoteurs |
| PWA | prefix | letters | powiat wągrowiecki | województwo wielkopolskie | oui |  |
| MWA | prefix | letters | powiat wągrowiecki | województwo wielkopolskie | non | Réserve avec la deuxième lettre de voïvodie M selon le règlement ; aucune attribution enregistrée à ce jour |
| PWL | prefix | letters | powiat wolsztyński | województwo wielkopolskie | oui |  |
| MWL | prefix | letters | powiat wolsztyński | województwo wielkopolskie | non | Réserve avec la deuxième lettre de voïvodie M selon le règlement ; aucune attribution enregistrée à ce jour |
| PWR | prefix | letters | powiat wrzesiński | województwo wielkopolskie | oui |  |
| MWR | prefix | letters | powiat wrzesiński | województwo wielkopolskie | non | Réserve avec la deuxième lettre de voïvodie M selon le règlement ; aucune attribution enregistrée à ce jour |
| PZL | prefix | letters | powiat złotowski | województwo wielkopolskie | oui |  |
| MZL | prefix | letters | powiat złotowski | województwo wielkopolskie | non | Réserve avec la deuxième lettre de voïvodie M selon le règlement ; aucune attribution enregistrée à ce jour |
| ZK | prefix | letters | Koszalin | województwo zachodniopomorskie | oui |  |
| ZS | prefix | letters | Szczecin | województwo zachodniopomorskie | oui |  |
| ZZ | prefix | letters | Szczecin | województwo zachodniopomorskie | non | Code supplémentaire selon le règlement ; aucune attribution enregistrée à ce jour (réserve) |
| ZSW | prefix | letters | Świnoujście | województwo zachodniopomorskie | oui | Ville à statut de powiat dotée d'un code à trois lettres |
| ZBI | prefix | letters | powiat białogardzki | województwo zachodniopomorskie | oui |  |
| ZCH | prefix | letters | powiat choszczeński | województwo zachodniopomorskie | oui |  |
| ZDR | prefix | letters | powiat drawski | województwo zachodniopomorskie | oui |  |
| ZGL | prefix | letters | powiat goleniowski | województwo zachodniopomorskie | oui |  |
| ZGY | prefix | letters | powiat gryficki | województwo zachodniopomorskie | oui |  |
| ZGR | prefix | letters | powiat gryfiński | województwo zachodniopomorskie | oui |  |
| ZKA | prefix | letters | powiat kamieński | województwo zachodniopomorskie | oui |  |
| ZKL | prefix | letters | powiat kołobrzeski | województwo zachodniopomorskie | oui |  |
| ZKO | prefix | letters | powiat koszaliński | województwo zachodniopomorskie | oui |  |
| ZLO | prefix | letters | powiat łobeski | województwo zachodniopomorskie | oui |  |
| ZMY | prefix | letters | powiat myśliborski | województwo zachodniopomorskie | oui |  |
| ZPL | prefix | letters | powiat policki | województwo zachodniopomorskie | oui |  |
| ZPY | prefix | letters | powiat pyrzycki | województwo zachodniopomorskie | oui |  |
| ZSL | prefix | letters | powiat sławieński | województwo zachodniopomorskie | oui |  |
| ZST | prefix | letters | powiat stargardzki | województwo zachodniopomorskie | oui |  |
| ZSZ | prefix | letters | powiat szczecinecki | województwo zachodniopomorskie | oui |  |
| ZSD | prefix | letters | powiat świdwiński | województwo zachodniopomorskie | oui |  |
| ZWA | prefix | letters | powiat wałecki | województwo zachodniopomorskie | oui |  |
| STY | prefix | letters | powiat tyski | województwo śląskie | non | Historique, jusqu'en 2001 ; successeur : powiat bieruńsko-lędziński (SBL) |
| NOG | prefix | letters | powiat olecko-gołdapski | województwo warmińsko-mazurskie | non | Historique, 1999–2001 ; powiat divisé en olecki (NOE) et gołdapski (NGO) |
| DB | prefix | letters | powiat wałbrzyski | województwo dolnośląskie | non | Historique, 2003–2012, lorsque Wałbrzych faisait partie du powiat ; DB correspond aujourd'hui à la ville de Wałbrzych |
| BP | prefix | letters | województwo bialskopodlaskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| BA | prefix | letters | województwo bialskopodlaskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| BK | prefix | letters | województwo białostockie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| BT | prefix | letters | województwo białostockie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| BI | prefix | letters | województwo białostockie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| BB | prefix | letters | województwo bielskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| BL | prefix | letters | województwo bielskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| BO | prefix | letters | województwo bielskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| BY | prefix | letters | województwo bydgoskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| BG | prefix | letters | województwo bydgoskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| BD | prefix | letters | województwo bydgoskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| BC | prefix | letters | województwo bydgoskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| CH | prefix | letters | województwo chełmskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| CM | prefix | letters | województwo chełmskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| CU | prefix | letters | województwo chełmskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| CI | prefix | letters | województwo ciechanowskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| CN | prefix | letters | województwo ciechanowskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| CA | prefix | letters | województwo ciechanowskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| CZ | prefix | letters | województwo częstochowskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| CE | prefix | letters | województwo częstochowskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| EL | prefix | letters | województwo elbląskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| EG | prefix | letters | województwo elbląskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| GD | prefix | letters | województwo gdańskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| GK | prefix | letters | województwo gdańskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| GA | prefix | letters | województwo gdańskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| GN | prefix | letters | województwo gdańskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| GO | prefix | letters | województwo gorzowskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| GW | prefix | letters | województwo gorzowskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| JG | prefix | letters | województwo jeleniogórskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| JE | prefix | letters | województwo jeleniogórskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| JA | prefix | letters | województwo jeleniogórskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| KL | prefix | letters | województwo kaliskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| KZ | prefix | letters | województwo kaliskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| KP | prefix | letters | województwo kaliskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| KA | prefix | letters | województwo katowickie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| KT | prefix | letters | województwo katowickie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| KB | prefix | letters | województwo katowickie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| KC | prefix | letters | województwo katowickie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| KD | prefix | letters | województwo katowickie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| KX | prefix | letters | województwo katowickie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| KI | prefix | letters | województwo kieleckie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| KE | prefix | letters | województwo kieleckie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| KJ | prefix | letters | województwo kieleckie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| KN | prefix | letters | województwo konińskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| KM | prefix | letters | województwo konińskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| KO | prefix | letters | województwo koszalińskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| KG | prefix | letters | województwo koszalińskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| KR | prefix | letters | województwo krakowskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| KK | prefix | letters | województwo krakowskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| KW | prefix | letters | województwo krakowskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| KV | prefix | letters | województwo krakowskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| KS | prefix | letters | województwo krośnieńskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| KU | prefix | letters | województwo krośnieńskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| KH | prefix | letters | województwo krośnieńskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| LG | prefix | letters | województwo legnickie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| LC | prefix | letters | województwo legnickie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| LI | prefix | letters | województwo legnickie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| LE | prefix | letters | województwo leszczyńskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| LS | prefix | letters | województwo leszczyńskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| LN | prefix | letters | województwo leszczyńskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| LU | prefix | letters | województwo lubelskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| LL | prefix | letters | województwo lubelskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| LB | prefix | letters | województwo lubelskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| LO | prefix | letters | województwo łomżyńskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| LM | prefix | letters | województwo łomżyńskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| LA | prefix | letters | województwo łomżyńskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| LD | prefix | letters | województwo łódzkie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| LZ | prefix | letters | województwo łódzkie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| LF | prefix | letters | województwo łódzkie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| LW | prefix | letters | województwo łódzkie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| NS | prefix | letters | województwo nowosądeckie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| NO | prefix | letters | województwo nowosądeckie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| NA | prefix | letters | województwo nowosądeckie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| OL | prefix | letters | województwo olsztyńskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| ON | prefix | letters | województwo olsztyńskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| OT | prefix | letters | województwo olsztyńskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| OP | prefix | letters | województwo opolskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| OE | prefix | letters | województwo opolskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| OD | prefix | letters | województwo opolskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| OS | prefix | letters | województwo ostrołęckie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| OK | prefix | letters | województwo ostrołęckie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| PI | prefix | letters | województwo pilskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| PA | prefix | letters | województwo pilskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| PY | prefix | letters | województwo pilskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| PT | prefix | letters | województwo piotrkowskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| PK | prefix | letters | województwo piotrkowskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| PU | prefix | letters | województwo piotrkowskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| PL | prefix | letters | województwo płockie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| PC | prefix | letters | województwo płockie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| PB | prefix | letters | województwo płockie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| PO | prefix | letters | województwo poznańskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| PN | prefix | letters | województwo poznańskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| PZ | prefix | letters | województwo poznańskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| PW | prefix | letters | województwo poznańskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| PR | prefix | letters | województwo przemyskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| PM | prefix | letters | województwo przemyskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| RA | prefix | letters | województwo radomskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| RO | prefix | letters | województwo radomskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| RD | prefix | letters | województwo radomskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| RZ | prefix | letters | województwo rzeszowskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| RE | prefix | letters | województwo rzeszowskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| RW | prefix | letters | województwo rzeszowskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| SE | prefix | letters | województwo siedleckie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| SD | prefix | letters | województwo siedleckie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| ST | prefix | letters | województwo siedleckie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| SI | prefix | letters | województwo sieradzkie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| SA | prefix | letters | województwo sieradzkie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| SK | prefix | letters | województwo skierniewickie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| SN | prefix | letters | województwo skierniewickie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| SL | prefix | letters | województwo słupskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| SP | prefix | letters | województwo słupskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| SG | prefix | letters | województwo słupskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| SU | prefix | letters | województwo suwalskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| SW | prefix | letters | województwo suwalskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| SZ | prefix | letters | województwo szczecińskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| SC | prefix | letters | województwo szczecińskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| SM | prefix | letters | województwo szczecińskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| TG | prefix | letters | województwo tarnobrzeskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| TB | prefix | letters | województwo tarnobrzeskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| TA | prefix | letters | województwo tarnowskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| TN | prefix | letters | województwo tarnowskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| TO | prefix | letters | województwo toruńskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| TU | prefix | letters | województwo toruńskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| TY | prefix | letters | województwo toruńskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| WB | prefix | letters | województwo wałbrzyskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| WY | prefix | letters | województwo wałbrzyskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| WH | prefix | letters | województwo wałbrzyskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| WA | prefix | letters | województwo warszawskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| WS | prefix | letters | województwo warszawskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| WI | prefix | letters | województwo warszawskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| WU | prefix | letters | województwo warszawskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| WG | prefix | letters | województwo warszawskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| WF | prefix | letters | województwo warszawskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| WX | prefix | letters | województwo warszawskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| WZ | prefix | letters | województwo warszawskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| WT | prefix | letters | województwo warszawskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| WP | prefix | letters | województwo warszawskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| WL | prefix | letters | województwo włocławskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| WK | prefix | letters | województwo włocławskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| WE | prefix | letters | województwo włocławskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| WR | prefix | letters | województwo wrocławskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| WO | prefix | letters | województwo wrocławskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| WC | prefix | letters | województwo wrocławskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| WW | prefix | letters | województwo wrocławskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| ZA | prefix | letters | województwo zamojskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| ZM | prefix | letters | województwo zamojskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| ZG | prefix | letters | województwo zielonogórskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| ZE | prefix | letters | województwo zielonogórskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
| ZN | prefix | letters | województwo zielonogórskie | Pologne | non | Historique 1976–2000 (plaque noire, toujours valable) : les deux premières des trois lettres |
