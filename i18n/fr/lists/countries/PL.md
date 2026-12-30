# Pologne (PL)

- Continent: Europe
- Entrées: 1094 (703 actifs, 391 inactifs)
- Données: [`PL.json`](../../data/countries/PL.json)
- Notes: [`PL.md`](../../notes/PL.md)
- Sources: [`PL.md`](../../sources/PL.md)

## Informations complémentaires

# Pologne (PL)

**Actuellement:** Les deux ou trois premiers caractères indiquent la voïvodie (1ère lettre) et le Powiat ou ville indépendante. La base juridique est l'annexe 13 du règlement Dz.U. 2024 pos. 1709 avec les changements 2025 poz. 939 et 2026 pos. 891. Les plaques d'immatriculation réduites portent uniquement la lettre de la voïvodie, les plaques d'immatriculation individuelles et temporaires portent la lettre plus un chiffre (0-9).

**Contenu :** Lettres de voïvodie, codes lettres-chiffres, tous les codes de powiat (380 powiats), STY, NOG, DB (expirés) et les codes du système 1976-2000 (`Polen` comme région mère).

**À propos de la règle pour `is_active` :** La lettre principale avec le premier code d'un comté ainsi que les autres codes pour lesquels wptr.pl produit une sortie sont actifs. Les codes restants attribués dans le règlement (notamment avec la deuxième lettre de voïvodie) sont en réserve chez `false`. C'est ma propre interprétation. LVB, ICZ, JNT, MGN, MKA et MOS sont actifs, créés sur wptr.pl, mais toujours sans carte enregistrée.

**Cas particuliers**
- Des codes de différentes époques apparaissent deux fois (par exemple PL : Płock jusqu'en 2000, aujourd'hui Leszno).
- Varsovie possède de nombreux codes W ; les quartiers de la ville sont en `notes`.
- Le Wikipédia anglais nomme XD, VW, MO, YZ, IK, JR, AE pour les villes. wptr.pl n'affiche aucune sortie (apparemment liée à des panneaux réduits), donc répertoriée en réserve.

**lacunes**
- Les systèmes antérieurs à 1976 (y compris 1956-1976, invalides depuis 1983) sont manquants.
- Les codes temporaires de 1976 (lettre + chiffre) sont manquants.
- Les combinaisons qui n'ont jamais été utilisées en 1976 (BS, CO, EB, GR, KF, KY, PE, TE, TW, SB, SF, SO, ZC, OR, WM, WV) sont omises.
- Les plaques d'immatriculation de service et d'autorité (H…) sont exclues comme précisé.

## Sources

# Sources PL (consulté le 30.12.2026)

- Règlement Dz.U. 2024 pos. 1709, Annexe 13 (officiel) : https://api.sejm.gov.pl/eli/acts/DU/2024/1709/text.html
- Changer 2025 pos. 939 : https://api.sejm.gov.pl/eli/acts/DU/2025/939/text.pdf
- Changer 2026 pos. 891 : https://api.sejm.gov.pl/eli/acts/DU/2026/891/text.pdf
- Changer 2026 pos. 1582 (Annexe 13 inchangée) : https://api.sejm.gov.pl/eli/acts/DU/2026/1582/text.pdf
- -https://pl.wikipedia.org/wiki/Tablice_rejestracyjne_w_Polsce
- -https://pl.wikipedia.org/wiki/Historyczne_tablice_rejestracyjne_w_Polsce
- -https://en.wikipedia.org/wiki/Vehicle_registration_plates_of_Poland
- Statuts d'émission par code : https://wptr.pl/index.php?dz=praktyka&pdz=numery&sekcja=zo&ps=<Buchstabe>&powiat=1
- -https://tvn24.pl/tvnwarszawa/najnowsze/nowe-tablice-rejestracyjne-7172120

## Codes

| Code | Position | Type | Région | Région parente | Actif | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| D | prefix | letters | województwo dolnośląskie | Polen | oui | La lettre de voïvodie (première lettre de chaque plaque d'immatriculation); seulement sur les panneaux réduits |
| D0 | prefix | alphanumeric | województwo dolnośląskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| D1 | prefix | alphanumeric | województwo dolnośląskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| D2 | prefix | alphanumeric | województwo dolnośląskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| D3 | prefix | alphanumeric | województwo dolnośląskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| D4 | prefix | alphanumeric | województwo dolnośląskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| D5 | prefix | alphanumeric | województwo dolnośląskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| D6 | prefix | alphanumeric | województwo dolnośląskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| D7 | prefix | alphanumeric | województwo dolnośląskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| D8 | prefix | alphanumeric | województwo dolnośląskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| D9 | prefix | alphanumeric | województwo dolnośląskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| V | prefix | letters | województwo dolnośląskie | Polen | oui | Deuxième lettre de voïvodie; entre autres sur les planches réduites |
| V0 | prefix | alphanumeric | województwo dolnośląskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| V1 | prefix | alphanumeric | województwo dolnośląskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| V2 | prefix | alphanumeric | województwo dolnośląskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| V3 | prefix | alphanumeric | województwo dolnośląskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| V4 | prefix | alphanumeric | województwo dolnośląskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| V5 | prefix | alphanumeric | województwo dolnośląskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| V6 | prefix | alphanumeric | województwo dolnośląskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| V7 | prefix | alphanumeric | województwo dolnośląskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| V8 | prefix | alphanumeric | województwo dolnośląskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| V9 | prefix | alphanumeric | województwo dolnośląskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| C | prefix | letters | województwo kujawsko-pomorskie | Polen | oui | La lettre de voïvodie (première lettre de chaque plaque d'immatriculation); seulement sur les panneaux réduits |
| C0 | prefix | alphanumeric | województwo kujawsko-pomorskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| C1 | prefix | alphanumeric | województwo kujawsko-pomorskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| C2 | prefix | alphanumeric | województwo kujawsko-pomorskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| C3 | prefix | alphanumeric | województwo kujawsko-pomorskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| C4 | prefix | alphanumeric | województwo kujawsko-pomorskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| C5 | prefix | alphanumeric | województwo kujawsko-pomorskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| C6 | prefix | alphanumeric | województwo kujawsko-pomorskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| C7 | prefix | alphanumeric | województwo kujawsko-pomorskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| C8 | prefix | alphanumeric | województwo kujawsko-pomorskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| C9 | prefix | alphanumeric | województwo kujawsko-pomorskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| L | prefix | letters | województwo lubelskie | Polen | oui | La lettre de voïvodie (première lettre de chaque plaque d'immatriculation); seulement sur les panneaux réduits |
| L0 | prefix | alphanumeric | województwo lubelskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| L1 | prefix | alphanumeric | województwo lubelskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| L2 | prefix | alphanumeric | województwo lubelskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| L3 | prefix | alphanumeric | województwo lubelskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| L4 | prefix | alphanumeric | województwo lubelskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| L5 | prefix | alphanumeric | województwo lubelskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| L6 | prefix | alphanumeric | województwo lubelskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| L7 | prefix | alphanumeric | województwo lubelskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| L8 | prefix | alphanumeric | województwo lubelskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| L9 | prefix | alphanumeric | województwo lubelskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| F | prefix | letters | województwo lubuskie | Polen | oui | La lettre de voïvodie (première lettre de chaque plaque d'immatriculation); seulement sur les panneaux réduits |
| F0 | prefix | alphanumeric | województwo lubuskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| F1 | prefix | alphanumeric | województwo lubuskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| F2 | prefix | alphanumeric | województwo lubuskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| F3 | prefix | alphanumeric | województwo lubuskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| F4 | prefix | alphanumeric | województwo lubuskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| F5 | prefix | alphanumeric | województwo lubuskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| F6 | prefix | alphanumeric | województwo lubuskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| F7 | prefix | alphanumeric | województwo lubuskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| F8 | prefix | alphanumeric | województwo lubuskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| F9 | prefix | alphanumeric | województwo lubuskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| E | prefix | letters | województwo łódzkie | Polen | oui | La lettre de voïvodie (première lettre de chaque plaque d'immatriculation); seulement sur les panneaux réduits |
| E0 | prefix | alphanumeric | województwo łódzkie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| E1 | prefix | alphanumeric | województwo łódzkie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| E2 | prefix | alphanumeric | województwo łódzkie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| E3 | prefix | alphanumeric | województwo łódzkie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| E4 | prefix | alphanumeric | województwo łódzkie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| E5 | prefix | alphanumeric | województwo łódzkie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| E6 | prefix | alphanumeric | województwo łódzkie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| E7 | prefix | alphanumeric | województwo łódzkie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| E8 | prefix | alphanumeric | województwo łódzkie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| E9 | prefix | alphanumeric | województwo łódzkie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| K | prefix | letters | województwo małopolskie | Polen | oui | La lettre de voïvodie (première lettre de chaque plaque d'immatriculation); seulement sur les panneaux réduits |
| K0 | prefix | alphanumeric | województwo małopolskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| K1 | prefix | alphanumeric | województwo małopolskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| K2 | prefix | alphanumeric | województwo małopolskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| K3 | prefix | alphanumeric | województwo małopolskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| K4 | prefix | alphanumeric | województwo małopolskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| K5 | prefix | alphanumeric | województwo małopolskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| K6 | prefix | alphanumeric | województwo małopolskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| K7 | prefix | alphanumeric | województwo małopolskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| K8 | prefix | alphanumeric | województwo małopolskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| K9 | prefix | alphanumeric | województwo małopolskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| J | prefix | letters | województwo małopolskie | Polen | oui | Deuxième lettre de voïvodie; entre autres sur les planches réduites |
| J0 | prefix | alphanumeric | województwo małopolskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| J1 | prefix | alphanumeric | województwo małopolskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| J2 | prefix | alphanumeric | województwo małopolskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| J3 | prefix | alphanumeric | województwo małopolskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| J4 | prefix | alphanumeric | województwo małopolskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| J5 | prefix | alphanumeric | województwo małopolskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| J6 | prefix | alphanumeric | województwo małopolskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| J7 | prefix | alphanumeric | województwo małopolskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| J8 | prefix | alphanumeric | województwo małopolskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| J9 | prefix | alphanumeric | województwo małopolskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| W | prefix | letters | województwo mazowieckie | Polen | oui | La lettre de voïvodie (première lettre de chaque plaque d'immatriculation); seulement sur les panneaux réduits |
| W0 | prefix | alphanumeric | województwo mazowieckie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| W1 | prefix | alphanumeric | województwo mazowieckie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| W2 | prefix | alphanumeric | województwo mazowieckie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| W3 | prefix | alphanumeric | województwo mazowieckie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| W4 | prefix | alphanumeric | województwo mazowieckie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| W5 | prefix | alphanumeric | województwo mazowieckie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| W6 | prefix | alphanumeric | województwo mazowieckie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| W7 | prefix | alphanumeric | województwo mazowieckie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| W8 | prefix | alphanumeric | województwo mazowieckie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| W9 | prefix | alphanumeric | województwo mazowieckie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| A | prefix | letters | województwo mazowieckie | Polen | oui | Deuxième lettre de voïvodie; entre autres sur les planches réduites |
| A0 | prefix | alphanumeric | województwo mazowieckie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| A1 | prefix | alphanumeric | województwo mazowieckie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| A2 | prefix | alphanumeric | województwo mazowieckie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| A3 | prefix | alphanumeric | województwo mazowieckie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| A4 | prefix | alphanumeric | województwo mazowieckie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| A5 | prefix | alphanumeric | województwo mazowieckie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| A6 | prefix | alphanumeric | województwo mazowieckie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| A7 | prefix | alphanumeric | województwo mazowieckie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| A8 | prefix | alphanumeric | województwo mazowieckie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| A9 | prefix | alphanumeric | województwo mazowieckie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| O | prefix | letters | województwo opolskie | Polen | oui | La lettre de voïvodie (première lettre de chaque plaque d'immatriculation); seulement sur les panneaux réduits |
| O0 | prefix | alphanumeric | województwo opolskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| O1 | prefix | alphanumeric | województwo opolskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| O2 | prefix | alphanumeric | województwo opolskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| O3 | prefix | alphanumeric | województwo opolskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| O4 | prefix | alphanumeric | województwo opolskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| O5 | prefix | alphanumeric | województwo opolskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| O6 | prefix | alphanumeric | województwo opolskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| O7 | prefix | alphanumeric | województwo opolskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| O8 | prefix | alphanumeric | województwo opolskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| O9 | prefix | alphanumeric | województwo opolskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| R | prefix | letters | województwo podkarpackie | Polen | oui | La lettre de voïvodie (première lettre de chaque plaque d'immatriculation); seulement sur les panneaux réduits |
| R0 | prefix | alphanumeric | województwo podkarpackie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| R1 | prefix | alphanumeric | województwo podkarpackie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| R2 | prefix | alphanumeric | województwo podkarpackie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| R3 | prefix | alphanumeric | województwo podkarpackie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| R4 | prefix | alphanumeric | województwo podkarpackie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| R5 | prefix | alphanumeric | województwo podkarpackie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| R6 | prefix | alphanumeric | województwo podkarpackie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| R7 | prefix | alphanumeric | województwo podkarpackie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| R8 | prefix | alphanumeric | województwo podkarpackie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| R9 | prefix | alphanumeric | województwo podkarpackie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| Y | prefix | letters | województwo podkarpackie | Polen | oui | Deuxième lettre de voïvodie; entre autres sur les planches réduites |
| Y0 | prefix | alphanumeric | województwo podkarpackie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| Y1 | prefix | alphanumeric | województwo podkarpackie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| Y2 | prefix | alphanumeric | województwo podkarpackie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| Y3 | prefix | alphanumeric | województwo podkarpackie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| Y4 | prefix | alphanumeric | województwo podkarpackie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| Y5 | prefix | alphanumeric | województwo podkarpackie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| Y6 | prefix | alphanumeric | województwo podkarpackie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| Y7 | prefix | alphanumeric | województwo podkarpackie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| Y8 | prefix | alphanumeric | województwo podkarpackie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| Y9 | prefix | alphanumeric | województwo podkarpackie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| B | prefix | letters | województwo podlaskie | Polen | oui | La lettre de voïvodie (première lettre de chaque plaque d'immatriculation); seulement sur les panneaux réduits |
| B0 | prefix | alphanumeric | województwo podlaskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| B1 | prefix | alphanumeric | województwo podlaskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| B2 | prefix | alphanumeric | województwo podlaskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| B3 | prefix | alphanumeric | województwo podlaskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| B4 | prefix | alphanumeric | województwo podlaskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| B5 | prefix | alphanumeric | województwo podlaskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| B6 | prefix | alphanumeric | województwo podlaskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| B7 | prefix | alphanumeric | województwo podlaskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| B8 | prefix | alphanumeric | województwo podlaskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| B9 | prefix | alphanumeric | województwo podlaskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| G | prefix | letters | województwo pomorskie | Polen | oui | La lettre de voïvodie (première lettre de chaque plaque d'immatriculation); seulement sur les panneaux réduits |
| G0 | prefix | alphanumeric | województwo pomorskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| G1 | prefix | alphanumeric | województwo pomorskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| G2 | prefix | alphanumeric | województwo pomorskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| G3 | prefix | alphanumeric | województwo pomorskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| G4 | prefix | alphanumeric | województwo pomorskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| G5 | prefix | alphanumeric | województwo pomorskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| G6 | prefix | alphanumeric | województwo pomorskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| G7 | prefix | alphanumeric | województwo pomorskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| G8 | prefix | alphanumeric | województwo pomorskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| G9 | prefix | alphanumeric | województwo pomorskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| X | prefix | letters | województwo pomorskie | Polen | oui | Deuxième lettre de voïvodie; entre autres sur les planches réduites |
| X0 | prefix | alphanumeric | województwo pomorskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| X1 | prefix | alphanumeric | województwo pomorskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| X2 | prefix | alphanumeric | województwo pomorskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| X3 | prefix | alphanumeric | województwo pomorskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| X4 | prefix | alphanumeric | województwo pomorskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| X5 | prefix | alphanumeric | województwo pomorskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| X6 | prefix | alphanumeric | województwo pomorskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| X7 | prefix | alphanumeric | województwo pomorskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| X8 | prefix | alphanumeric | województwo pomorskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| X9 | prefix | alphanumeric | województwo pomorskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| S | prefix | letters | województwo śląskie | Polen | oui | La lettre de voïvodie (première lettre de chaque plaque d'immatriculation); seulement sur les panneaux réduits |
| S0 | prefix | alphanumeric | województwo śląskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| S1 | prefix | alphanumeric | województwo śląskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| S2 | prefix | alphanumeric | województwo śląskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| S3 | prefix | alphanumeric | województwo śląskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| S4 | prefix | alphanumeric | województwo śląskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| S5 | prefix | alphanumeric | województwo śląskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| S6 | prefix | alphanumeric | województwo śląskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| S7 | prefix | alphanumeric | województwo śląskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| S8 | prefix | alphanumeric | województwo śląskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| S9 | prefix | alphanumeric | województwo śląskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| I | prefix | letters | województwo śląskie | Polen | oui | Deuxième lettre de voïvodie; entre autres sur les planches réduites |
| I0 | prefix | alphanumeric | województwo śląskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| I1 | prefix | alphanumeric | województwo śląskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| I2 | prefix | alphanumeric | województwo śląskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| I3 | prefix | alphanumeric | województwo śląskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| I4 | prefix | alphanumeric | województwo śląskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| I5 | prefix | alphanumeric | województwo śląskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| I6 | prefix | alphanumeric | województwo śląskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| I7 | prefix | alphanumeric | województwo śląskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| I8 | prefix | alphanumeric | województwo śląskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| I9 | prefix | alphanumeric | województwo śląskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| T | prefix | letters | województwo świętokrzyskie | Polen | oui | La lettre de voïvodie (première lettre de chaque plaque d'immatriculation); seulement sur les panneaux réduits |
| T0 | prefix | alphanumeric | województwo świętokrzyskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| T1 | prefix | alphanumeric | województwo świętokrzyskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| T2 | prefix | alphanumeric | województwo świętokrzyskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| T3 | prefix | alphanumeric | województwo świętokrzyskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| T4 | prefix | alphanumeric | województwo świętokrzyskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| T5 | prefix | alphanumeric | województwo świętokrzyskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| T6 | prefix | alphanumeric | województwo świętokrzyskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| T7 | prefix | alphanumeric | województwo świętokrzyskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| T8 | prefix | alphanumeric | województwo świętokrzyskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| T9 | prefix | alphanumeric | województwo świętokrzyskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| N | prefix | letters | województwo warmińsko-mazurskie | Polen | oui | La lettre de voïvodie (première lettre de chaque plaque d'immatriculation); seulement sur les panneaux réduits |
| N0 | prefix | alphanumeric | województwo warmińsko-mazurskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| N1 | prefix | alphanumeric | województwo warmińsko-mazurskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| N2 | prefix | alphanumeric | województwo warmińsko-mazurskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| N3 | prefix | alphanumeric | województwo warmińsko-mazurskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| N4 | prefix | alphanumeric | województwo warmińsko-mazurskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| N5 | prefix | alphanumeric | województwo warmińsko-mazurskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| N6 | prefix | alphanumeric | województwo warmińsko-mazurskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| N7 | prefix | alphanumeric | województwo warmińsko-mazurskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| N8 | prefix | alphanumeric | województwo warmińsko-mazurskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| N9 | prefix | alphanumeric | województwo warmińsko-mazurskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| P | prefix | letters | województwo wielkopolskie | Polen | oui | La lettre de voïvodie (première lettre de chaque plaque d'immatriculation); seulement sur les panneaux réduits |
| P0 | prefix | alphanumeric | województwo wielkopolskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| P1 | prefix | alphanumeric | województwo wielkopolskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| P2 | prefix | alphanumeric | województwo wielkopolskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| P3 | prefix | alphanumeric | województwo wielkopolskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| P4 | prefix | alphanumeric | województwo wielkopolskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| P5 | prefix | alphanumeric | województwo wielkopolskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| P6 | prefix | alphanumeric | województwo wielkopolskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| P7 | prefix | alphanumeric | województwo wielkopolskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| P8 | prefix | alphanumeric | województwo wielkopolskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| P9 | prefix | alphanumeric | województwo wielkopolskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| M | prefix | letters | województwo wielkopolskie | Polen | oui | Deuxième lettre de voïvodie; entre autres sur les planches réduites |
| M0 | prefix | alphanumeric | województwo wielkopolskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| M1 | prefix | alphanumeric | województwo wielkopolskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| M2 | prefix | alphanumeric | województwo wielkopolskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| M3 | prefix | alphanumeric | województwo wielkopolskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| M4 | prefix | alphanumeric | województwo wielkopolskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| M5 | prefix | alphanumeric | województwo wielkopolskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| M6 | prefix | alphanumeric | województwo wielkopolskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| M7 | prefix | alphanumeric | województwo wielkopolskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| M8 | prefix | alphanumeric | województwo wielkopolskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| M9 | prefix | alphanumeric | województwo wielkopolskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| Z | prefix | letters | województwo zachodniopomorskie | Polen | oui | La lettre de voïvodie (première lettre de chaque plaque d'immatriculation); seulement sur les panneaux réduits |
| Z0 | prefix | alphanumeric | województwo zachodniopomorskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| Z1 | prefix | alphanumeric | województwo zachodniopomorskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| Z2 | prefix | alphanumeric | województwo zachodniopomorskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| Z3 | prefix | alphanumeric | województwo zachodniopomorskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| Z4 | prefix | alphanumeric | województwo zachodniopomorskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| Z5 | prefix | alphanumeric | województwo zachodniopomorskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| Z6 | prefix | alphanumeric | województwo zachodniopomorskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| Z7 | prefix | alphanumeric | województwo zachodniopomorskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| Z8 | prefix | alphanumeric | województwo zachodniopomorskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| Z9 | prefix | alphanumeric | województwo zachodniopomorskie | Polen | oui | Identifiant de voïvodie sur les plaques d'immatriculation souhaitées et les plaques d'immatriculation temporaires |
| DJ | prefix | letters | Jelenia Góra | województwo dolnośląskie | oui |  |
| VJ | prefix | letters | Jelenia Góra | województwo dolnośląskie | non | Réserve avec la deuxième lettre de voïvodie V selon le règlement; aucun résultat enregistré Seminars |
| DL | prefix | letters | Legnica | województwo dolnośląskie | oui |  |
| VL | prefix | letters | Legnica | województwo dolnośląskie | non | Réserve avec la deuxième lettre de voïvodie V selon le règlement; aucun résultat enregistré Seminars |
| DB | prefix | letters | Wałbrzych | województwo dolnośląskie | oui |  |
| VB | prefix | letters | Wałbrzych | województwo dolnośląskie | non | Réserve avec la deuxième lettre de voïvodie V selon le règlement; aucun résultat enregistré Seminars |
| DW | prefix | letters | Wrocław | województwo dolnośląskie | oui |  |
| VW | prefix | letters | Wrocław | województwo dolnośląskie | non | Réserve avec la deuxième lettre de voïvodie V selon le règlement; aucun résultat enregistré Seminars |
| DX | prefix | letters | Wrocław | województwo dolnośląskie | oui | Depuis mai 2024 pour tous les types de véhicules |
| VX | prefix | letters | Wrocław | województwo dolnośląskie | non | Réserve avec la deuxième lettre de voïvodie V selon le règlement; aucun résultat enregistré Seminars |
| DBL | prefix | letters | powiat bolesławiecki | województwo dolnośląskie | oui |  |
| VBL | prefix | letters | powiat bolesławiecki | województwo dolnośląskie | non | Réserve avec la deuxième lettre de voïvodie V selon le règlement; aucun résultat enregistré Seminars |
| DDZ | prefix | letters | powiat dzierżoniowski | województwo dolnośląskie | oui |  |
| VDZ | prefix | letters | powiat dzierżoniowski | województwo dolnośląskie | non | Réserve avec la deuxième lettre de voïvodie V selon le règlement; aucun résultat enregistré Seminars |
| DGL | prefix | letters | powiat głogowski | województwo dolnośląskie | oui |  |
| VGL | prefix | letters | powiat głogowski | województwo dolnośląskie | non | Réserve avec la deuxième lettre de voïvodie V selon le règlement; aucun résultat enregistré Seminars |
| DGR | prefix | letters | powiat górowski | województwo dolnośląskie | oui |  |
| VGR | prefix | letters | powiat górowski | województwo dolnośląskie | oui | Depuis 2026, seuls des panneaux individuels ont été observés. |
| DJA | prefix | letters | powiat jaworski | województwo dolnośląskie | oui |  |
| VJA | prefix | letters | powiat jaworski | województwo dolnośląskie | non | Réserve avec la deuxième lettre de voïvodie V selon le règlement; aucun résultat enregistré Seminars |
| DJE | prefix | letters | powiat karkonoski | województwo dolnośląskie | oui |  |
| VJE | prefix | letters | powiat karkonoski | województwo dolnośląskie | non | Réserve avec la deuxième lettre de voïvodie V selon le règlement; aucun résultat enregistré Seminars |
| DKA | prefix | letters | powiat kamiennogórski | województwo dolnośląskie | oui |  |
| VKA | prefix | letters | powiat kamiennogórski | województwo dolnośląskie | non | Réserve avec la deuxième lettre de voïvodie V selon le règlement; aucun résultat enregistré Seminars |
| DKL | prefix | letters | powiat kłodzki | województwo dolnośląskie | oui |  |
| VKL | prefix | letters | powiat kłodzki | województwo dolnośląskie | non | Réserve avec la deuxième lettre de voïvodie V selon le règlement; aucun résultat enregistré Seminars |
| DLE | prefix | letters | powiat legnicki | województwo dolnośląskie | oui |  |
| VLE | prefix | letters | powiat legnicki | województwo dolnośląskie | non | Réserve avec la deuxième lettre de voïvodie V selon le règlement; aucun résultat enregistré Seminars |
| DLB | prefix | letters | powiat lubański | województwo dolnośląskie | oui |  |
| VLB | prefix | letters | powiat lubański | województwo dolnośląskie | non | Réserve avec la deuxième lettre de voïvodie V selon le règlement; aucun résultat enregistré Seminars |
| DLU | prefix | letters | powiat lubiński | województwo dolnośląskie | oui |  |
| VLU | prefix | letters | powiat lubiński | województwo dolnośląskie | non | Réserve avec la deuxième lettre de voïvodie V selon le règlement; aucun résultat enregistré Seminars |
| DLW | prefix | letters | powiat lwówecki | województwo dolnośląskie | oui |  |
| VLW | prefix | letters | powiat lwówecki | województwo dolnośląskie | non | Réserve avec la deuxième lettre de voïvodie V selon le règlement; aucun résultat enregistré Seminars |
| DMI | prefix | letters | powiat milicki | województwo dolnośląskie | oui |  |
| VMI | prefix | letters | powiat milicki | województwo dolnośląskie | non | Réserve avec la deuxième lettre de voïvodie V selon le règlement; aucun résultat enregistré Seminars |
| DOL | prefix | letters | powiat oleśnicki | województwo dolnośląskie | oui |  |
| VOL | prefix | letters | powiat oleśnicki | województwo dolnośląskie | non | Réserve avec la deuxième lettre de voïvodie V selon le règlement; aucun résultat enregistré Seminars |
| DOA | prefix | letters | powiat oławski | województwo dolnośląskie | oui |  |
| VOA | prefix | letters | powiat oławski | województwo dolnośląskie | oui | Jusqu'à présent seulement sur les plaques d'immatriculation vintage |
| DPL | prefix | letters | powiat polkowicki | województwo dolnośląskie | oui |  |
| VPL | prefix | letters | powiat polkowicki | województwo dolnośląskie | non | Réserve avec la deuxième lettre de voïvodie V selon le règlement; aucun résultat enregistré Seminars |
| DST | prefix | letters | powiat strzeliński | województwo dolnośląskie | oui |  |
| VST | prefix | letters | powiat strzeliński | województwo dolnośląskie | non | Réserve avec la deuxième lettre de voïvodie V selon le règlement; aucun résultat enregistré Seminars |
| DSR | prefix | letters | powiat średzki | województwo dolnośląskie | oui |  |
| VSR | prefix | letters | powiat średzki | województwo dolnośląskie | non | Réserve avec la deuxième lettre de voïvodie V selon le règlement; aucun résultat enregistré Seminars |
| DSW | prefix | letters | powiat świdnicki | województwo dolnośląskie | oui |  |
| VSW | prefix | letters | powiat świdnicki | województwo dolnośląskie | non | Réserve avec la deuxième lettre de voïvodie V selon le règlement; aucun résultat enregistré Seminars |
| DTR | prefix | letters | powiat trzebnicki | województwo dolnośląskie | oui |  |
| VTR | prefix | letters | powiat trzebnicki | województwo dolnośląskie | non | Réserve avec la deuxième lettre de voïvodie V selon le règlement; aucun résultat enregistré Seminars |
| DBA | prefix | letters | powiat wałbrzyski | województwo dolnośląskie | oui |  |
| VBA | prefix | letters | powiat wałbrzyski | województwo dolnośląskie | non | Réserve avec la deuxième lettre de voïvodie V selon le règlement; aucun résultat enregistré Seminars |
| DWL | prefix | letters | powiat wołowski | województwo dolnośląskie | oui |  |
| VWL | prefix | letters | powiat wołowski | województwo dolnośląskie | non | Réserve avec la deuxième lettre de voïvodie V selon le règlement; aucun résultat enregistré Seminars |
| DWR | prefix | letters | powiat wrocławski | województwo dolnośląskie | oui |  |
| VWR | prefix | letters | powiat wrocławski | województwo dolnośląskie | oui | Jusqu'à présent seulement sur les plaques d'immatriculation vintage |
| DWW | prefix | letters | powiat wrocławski | województwo dolnośląskie | oui | Jusqu'à présent seulement sur les plaques d'immatriculation vintage |
| VWW | prefix | letters | powiat wrocławski | województwo dolnośląskie | non | Réserve avec la deuxième lettre de voïvodie V selon le règlement; aucun résultat enregistré Seminars |
| DZA | prefix | letters | powiat ząbkowicki | województwo dolnośląskie | oui |  |
| VZA | prefix | letters | powiat ząbkowicki | województwo dolnośląskie | non | Réserve avec la deuxième lettre de voïvodie V selon le règlement; aucun résultat enregistré Seminars |
| DZG | prefix | letters | powiat zgorzelecki | województwo dolnośląskie | oui |  |
| VZG | prefix | letters | powiat zgorzelecki | województwo dolnośląskie | non | Réserve avec la deuxième lettre de voïvodie V selon le règlement; aucun résultat enregistré Seminars |
| DZL | prefix | letters | powiat złotoryjski | województwo dolnośląskie | oui |  |
| VZL | prefix | letters | powiat złotoryjski | województwo dolnośląskie | non | Réserve avec la deuxième lettre de voïvodie V selon le règlement; aucun résultat enregistré Seminars |
| CB | prefix | letters | Bydgoszcz | województwo kujawsko-pomorskie | oui |  |
| CG | prefix | letters | Grudziądz | województwo kujawsko-pomorskie | oui |  |
| CT | prefix | letters | Toruń | województwo kujawsko-pomorskie | oui |  |
| CW | prefix | letters | Włocławek | województwo kujawsko-pomorskie | oui |  |
| CAL | prefix | letters | powiat aleksandrowski | województwo kujawsko-pomorskie | oui |  |
| CBR | prefix | letters | powiat brodnicki | województwo kujawsko-pomorskie | oui |  |
| CBY | prefix | letters | powiat bydgoski | województwo kujawsko-pomorskie | oui |  |
| CBC | prefix | letters | powiat bydgoski | województwo kujawsko-pomorskie | oui | Jusqu'à présent seulement sur les plaques d'immatriculation vintage |
| CCH | prefix | letters | powiat chełmiński | województwo kujawsko-pomorskie | oui |  |
| CCE | prefix | letters | powiat chełmiński | województwo kujawsko-pomorskie | non | Code additionnel selon le règlement; aucun résultat n'a encore été enregistré (réserve) |
| CCM | prefix | letters | powiat chełmiński | województwo kujawsko-pomorskie | non | Code additionnel selon le règlement; aucun résultat n'a encore été enregistré (réserve) |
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
| LVB | prefix | letters | powiat lubelski | województwo lubelskie | oui | Création dans wptr.pl, pas de tableau émis enregistré pour le moment |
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
| ED | prefix | letters | Łódź | województwo łódzkie | oui | Pour motocycles, tracteurs et cyclomoteurs |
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
| JR | prefix | letters | Kraków | województwo małopolskie | non | Réserve avec deuxième lettre de voïvodie J selon le règlement; pas de sortie enregistrée encore |
| KK | prefix | letters | Kraków | województwo małopolskie | oui | Depuis mars 2022 pour tous les types de véhicules |
| JK | prefix | letters | Kraków | województwo małopolskie | non | Réserve avec deuxième lettre de voïvodie J selon le règlement; pas de sortie enregistrée encore |
| KN | prefix | letters | Nowy Sącz | województwo małopolskie | oui |  |
| JN | prefix | letters | Nowy Sącz | województwo małopolskie | non | Réserve avec deuxième lettre de voïvodie J selon le règlement; pas de sortie enregistrée encore |
| KT | prefix | letters | Tarnów | województwo małopolskie | oui |  |
| JT | prefix | letters | Tarnów | województwo małopolskie | non | Réserve avec deuxième lettre de voïvodie J selon le règlement; pas de sortie enregistrée encore |
| KBC | prefix | letters | powiat bocheński | województwo małopolskie | oui |  |
| JBC | prefix | letters | powiat bocheński | województwo małopolskie | non | Réserve avec deuxième lettre de voïvodie J selon le règlement; pas de sortie enregistrée encore |
| KBA | prefix | letters | powiat bocheński | województwo małopolskie | non | Code additionnel selon le règlement; aucun résultat n'a encore été enregistré (réserve) |
| JBA | prefix | letters | powiat bocheński | województwo małopolskie | non | Réserve avec deuxième lettre de voïvodie J selon le règlement; pas de sortie enregistrée encore |
| KBR | prefix | letters | powiat brzeski | województwo małopolskie | oui |  |
| JBR | prefix | letters | powiat brzeski | województwo małopolskie | non | Réserve avec deuxième lettre de voïvodie J selon le règlement; pas de sortie enregistrée encore |
| KCH | prefix | letters | powiat chrzanowski | województwo małopolskie | oui |  |
| JCH | prefix | letters | powiat chrzanowski | województwo małopolskie | non | Réserve avec deuxième lettre de voïvodie J selon le règlement; pas de sortie enregistrée encore |
| KDA | prefix | letters | powiat dąbrowski | województwo małopolskie | oui |  |
| JDA | prefix | letters | powiat dąbrowski | województwo małopolskie | non | Réserve avec deuxième lettre de voïvodie J selon le règlement; pas de sortie enregistrée encore |
| KGR | prefix | letters | powiat gorlicki | województwo małopolskie | oui |  |
| JGR | prefix | letters | powiat gorlicki | województwo małopolskie | non | Réserve avec deuxième lettre de voïvodie J selon le règlement; pas de sortie enregistrée encore |
| KRA | prefix | letters | powiat krakowski | województwo małopolskie | oui |  |
| JRA | prefix | letters | powiat krakowski | województwo małopolskie | non | Réserve avec deuxième lettre de voïvodie J selon le règlement; pas de sortie enregistrée encore |
| KRK | prefix | letters | powiat krakowski | województwo małopolskie | oui | Jusqu'à présent seulement sur les plaques d'immatriculation vintage |
| JRK | prefix | letters | powiat krakowski | województwo małopolskie | non | Réserve avec deuxième lettre de voïvodie J selon le règlement; pas de sortie enregistrée encore |
| KLI | prefix | letters | powiat limanowski | województwo małopolskie | oui |  |
| JLI | prefix | letters | powiat limanowski | województwo małopolskie | non | Réserve avec deuxième lettre de voïvodie J selon le règlement; pas de sortie enregistrée encore |
| KMI | prefix | letters | powiat miechowski | województwo małopolskie | oui |  |
| JMI | prefix | letters | powiat miechowski | województwo małopolskie | non | Réserve avec deuxième lettre de voïvodie J selon le règlement; pas de sortie enregistrée encore |
| KMY | prefix | letters | powiat myślenicki | województwo małopolskie | oui |  |
| JMY | prefix | letters | powiat myślenicki | województwo małopolskie | non | Réserve avec deuxième lettre de voïvodie J selon le règlement; pas de sortie enregistrée encore |
| KNS | prefix | letters | powiat nowosądecki | województwo małopolskie | oui |  |
| JNS | prefix | letters | powiat nowosądecki | województwo małopolskie | oui | Jusqu'à présent seulement sur les plaques d'immatriculation vintage |
| KNT | prefix | letters | powiat nowotarski | województwo małopolskie | oui |  |
| JNT | prefix | letters | powiat nowotarski | województwo małopolskie | oui | Création dans wptr.pl, pas de tableau émis enregistré pour le moment |
| KOL | prefix | letters | powiat olkuski | województwo małopolskie | oui |  |
| JOL | prefix | letters | powiat olkuski | województwo małopolskie | non | Réserve avec deuxième lettre de voïvodie J selon le règlement; pas de sortie enregistrée encore |
| KOS | prefix | letters | powiat oświęcimski | województwo małopolskie | oui |  |
| JOS | prefix | letters | powiat oświęcimski | województwo małopolskie | non | Réserve avec deuxième lettre de voïvodie J selon le règlement; pas de sortie enregistrée encore |
| KPR | prefix | letters | powiat proszowicki | województwo małopolskie | oui |  |
| JPR | prefix | letters | powiat proszowicki | województwo małopolskie | non | Réserve avec deuxième lettre de voïvodie J selon le règlement; pas de sortie enregistrée encore |
| KSU | prefix | letters | powiat suski | województwo małopolskie | oui |  |
| JSU | prefix | letters | powiat suski | województwo małopolskie | non | Réserve avec deuxième lettre de voïvodie J selon le règlement; pas de sortie enregistrée encore |
| KTA | prefix | letters | powiat tarnowski | województwo małopolskie | oui |  |
| JTA | prefix | letters | powiat tarnowski | województwo małopolskie | oui | Jusqu'à présent seulement sur les plaques d'immatriculation vintage |
| KTT | prefix | letters | powiat tatrzański | województwo małopolskie | oui |  |
| JTT | prefix | letters | powiat tatrzański | województwo małopolskie | non | Réserve avec deuxième lettre de voïvodie J selon le règlement; pas de sortie enregistrée encore |
| KWA | prefix | letters | powiat wadowicki | województwo małopolskie | oui |  |
| JWA | prefix | letters | powiat wadowicki | województwo małopolskie | oui | Jusqu'à présent seulement sur les plaques d'immatriculation vintage |
| KWI | prefix | letters | powiat wielicki | województwo małopolskie | oui |  |
| JWI | prefix | letters | powiat wielicki | województwo małopolskie | non | Réserve avec deuxième lettre de voïvodie J selon le règlement; pas de sortie enregistrée encore |
| WO | prefix | letters | Ostrołęka | województwo mazowieckie | oui |  |
| AO | prefix | letters | Ostrołęka | województwo mazowieckie | non | Réserve avec deuxième lettre de voïvodie A selon le règlement; pas de sortie enregistrée encore |
| WP | prefix | letters | Płock | województwo mazowieckie | oui |  |
| AP | prefix | letters | Płock | województwo mazowieckie | non | Réserve avec deuxième lettre de voïvodie A selon le règlement; pas de sortie enregistrée encore |
| WR | prefix | letters | Radom | województwo mazowieckie | oui |  |
| AR | prefix | letters | Radom | województwo mazowieckie | non | Réserve avec deuxième lettre de voïvodie A selon le règlement; pas de sortie enregistrée encore |
| WS | prefix | letters | Siedlce | województwo mazowieckie | oui |  |
| AS | prefix | letters | Siedlce | województwo mazowieckie | non | Réserve avec deuxième lettre de voïvodie A selon le règlement; pas de sortie enregistrée encore |
| WBR | prefix | letters | powiat białobrzeski | województwo mazowieckie | oui |  |
| ABR | prefix | letters | powiat białobrzeski | województwo mazowieckie | non | Réserve avec deuxième lettre de voïvodie A selon le règlement; pas de sortie enregistrée encore |
| WCI | prefix | letters | powiat ciechanowski | województwo mazowieckie | oui |  |
| ACI | prefix | letters | powiat ciechanowski | województwo mazowieckie | non | Réserve avec deuxième lettre de voïvodie A selon le règlement; pas de sortie enregistrée encore |
| WG | prefix | letters | powiat garwoliński | województwo mazowieckie | oui |  |
| AG | prefix | letters | powiat garwoliński | województwo mazowieckie | non | Réserve avec deuxième lettre de voïvodie A selon le règlement; pas de sortie enregistrée encore |
| WGS | prefix | letters | powiat gostyniński | województwo mazowieckie | oui |  |
| AGS | prefix | letters | powiat gostyniński | województwo mazowieckie | non | Réserve avec deuxième lettre de voïvodie A selon le règlement; pas de sortie enregistrée encore |
| WGM | prefix | letters | powiat grodziski | województwo mazowieckie | oui |  |
| AGM | prefix | letters | powiat grodziski | województwo mazowieckie | oui | Jusqu'à présent seulement sur les plaques d'immatriculation vintage |
| WGR | prefix | letters | powiat grójecki | województwo mazowieckie | oui |  |
| AGR | prefix | letters | powiat grójecki | województwo mazowieckie | oui | Jusqu'à présent seulement sur les plaques d'immatriculation vintage |
| WKZ | prefix | letters | powiat kozienicki | województwo mazowieckie | oui |  |
| AKZ | prefix | letters | powiat kozienicki | województwo mazowieckie | non | Réserve avec deuxième lettre de voïvodie A selon le règlement; pas de sortie enregistrée encore |
| WL | prefix | letters | powiat legionowski | województwo mazowieckie | oui |  |
| AL | prefix | letters | powiat legionowski | województwo mazowieckie | non | Réserve avec deuxième lettre de voïvodie A selon le règlement; pas de sortie enregistrée encore |
| WLI | prefix | letters | powiat lipski | województwo mazowieckie | oui |  |
| ALI | prefix | letters | powiat lipski | województwo mazowieckie | non | Réserve avec deuxième lettre de voïvodie A selon le règlement; pas de sortie enregistrée encore |
| WLS | prefix | letters | powiat łosicki | województwo mazowieckie | oui |  |
| ALS | prefix | letters | powiat łosicki | województwo mazowieckie | non | Réserve avec deuxième lettre de voïvodie A selon le règlement; pas de sortie enregistrée encore |
| WMA | prefix | letters | powiat makowski | województwo mazowieckie | oui |  |
| AMA | prefix | letters | powiat makowski | województwo mazowieckie | non | Réserve avec deuxième lettre de voïvodie A selon le règlement; pas de sortie enregistrée encore |
| WM | prefix | letters | powiat miński | województwo mazowieckie | oui |  |
| AM | prefix | letters | powiat miński | województwo mazowieckie | non | Réserve avec deuxième lettre de voïvodie A selon le règlement; pas de sortie enregistrée encore |
| WML | prefix | letters | powiat mławski | województwo mazowieckie | oui |  |
| AML | prefix | letters | powiat mławski | województwo mazowieckie | non | Réserve avec deuxième lettre de voïvodie A selon le règlement; pas de sortie enregistrée encore |
| WND | prefix | letters | powiat nowodworski | województwo mazowieckie | oui |  |
| AND | prefix | letters | powiat nowodworski | województwo mazowieckie | non | Réserve avec deuxième lettre de voïvodie A selon le règlement; pas de sortie enregistrée encore |
| WOS | prefix | letters | powiat ostrołęcki | województwo mazowieckie | oui |  |
| AOS | prefix | letters | powiat ostrołęcki | województwo mazowieckie | non | Réserve avec deuxième lettre de voïvodie A selon le règlement; pas de sortie enregistrée encore |
| WOR | prefix | letters | powiat ostrowski | województwo mazowieckie | oui |  |
| AOR | prefix | letters | powiat ostrowski | województwo mazowieckie | non | Réserve avec deuxième lettre de voïvodie A selon le règlement; pas de sortie enregistrée encore |
| WOT | prefix | letters | powiat otwocki | województwo mazowieckie | oui |  |
| AOT | prefix | letters | powiat otwocki | województwo mazowieckie | oui | Jusqu'à présent seulement sur les plaques d'immatriculation vintage |
| WPI | prefix | letters | powiat piaseczyński | województwo mazowieckie | oui |  |
| API | prefix | letters | powiat piaseczyński | województwo mazowieckie | non | Réserve avec deuxième lettre de voïvodie A selon le règlement; pas de sortie enregistrée encore |
| WPA | prefix | letters | powiat piaseczyński | województwo mazowieckie | oui | Jusqu'à présent seulement sur les plaques d'immatriculation vintage |
| APA | prefix | letters | powiat piaseczyński | województwo mazowieckie | non | Réserve avec deuxième lettre de voïvodie A selon le règlement; pas de sortie enregistrée encore |
| WPW | prefix | letters | powiat piaseczyński | województwo mazowieckie | oui | Jusqu'à présent seulement sur les plaques d'immatriculation vintage |
| APW | prefix | letters | powiat piaseczyński | województwo mazowieckie | non | Réserve avec deuxième lettre de voïvodie A selon le règlement; pas de sortie enregistrée encore |
| WPX | prefix | letters | powiat piaseczyński | województwo mazowieckie | oui | Jusqu'à présent seulement sur les plaques d'immatriculation vintage |
| APX | prefix | letters | powiat piaseczyński | województwo mazowieckie | non | Réserve avec deuxième lettre de voïvodie A selon le règlement; pas de sortie enregistrée encore |
| WPL | prefix | letters | powiat płocki | województwo mazowieckie | oui |  |
| APL | prefix | letters | powiat płocki | województwo mazowieckie | oui | Jusqu'à présent seulement sur les plaques d'immatriculation vintage |
| WPN | prefix | letters | powiat płoński | województwo mazowieckie | oui |  |
| APN | prefix | letters | powiat płoński | województwo mazowieckie | non | Réserve avec deuxième lettre de voïvodie A selon le règlement; pas de sortie enregistrée encore |
| WPR | prefix | letters | powiat pruszkowski | województwo mazowieckie | oui |  |
| APR | prefix | letters | powiat pruszkowski | województwo mazowieckie | oui | Jusqu'à présent seulement sur les plaques d'immatriculation vintage |
| WPP | prefix | letters | powiat pruszkowski | województwo mazowieckie | oui | Jusqu'à présent seulement sur les plaques d'immatriculation vintage |
| APP | prefix | letters | powiat pruszkowski | województwo mazowieckie | non | Réserve avec deuxième lettre de voïvodie A selon le règlement; pas de sortie enregistrée encore |
| WPS | prefix | letters | powiat pruszkowski | województwo mazowieckie | oui | Jusqu'à présent seulement sur les plaques d'immatriculation vintage |
| APS | prefix | letters | powiat pruszkowski | województwo mazowieckie | non | Réserve avec deuxième lettre de voïvodie A selon le règlement; pas de sortie enregistrée encore |
| WPZ | prefix | letters | powiat przasnyski | województwo mazowieckie | oui |  |
| APZ | prefix | letters | powiat przasnyski | województwo mazowieckie | non | Réserve avec deuxième lettre de voïvodie A selon le règlement; pas de sortie enregistrée encore |
| WPY | prefix | letters | powiat przysuski | województwo mazowieckie | oui |  |
| APY | prefix | letters | powiat przysuski | województwo mazowieckie | non | Réserve avec deuxième lettre de voïvodie A selon le règlement; pas de sortie enregistrée encore |
| WPU | prefix | letters | powiat pułtuski | województwo mazowieckie | oui |  |
| APU | prefix | letters | powiat pułtuski | województwo mazowieckie | non | Réserve avec deuxième lettre de voïvodie A selon le règlement; pas de sortie enregistrée encore |
| WRA | prefix | letters | powiat radomski | województwo mazowieckie | oui |  |
| ARA | prefix | letters | powiat radomski | województwo mazowieckie | non | Réserve avec deuxième lettre de voïvodie A selon le règlement; pas de sortie enregistrée encore |
| WSI | prefix | letters | powiat siedlecki | województwo mazowieckie | oui |  |
| ASI | prefix | letters | powiat siedlecki | województwo mazowieckie | non | Réserve avec deuxième lettre de voïvodie A selon le règlement; pas de sortie enregistrée encore |
| WSE | prefix | letters | powiat sierpecki | województwo mazowieckie | oui |  |
| ASE | prefix | letters | powiat sierpecki | województwo mazowieckie | non | Réserve avec deuxième lettre de voïvodie A selon le règlement; pas de sortie enregistrée encore |
| WSC | prefix | letters | powiat sochaczewski | województwo mazowieckie | oui |  |
| ASC | prefix | letters | powiat sochaczewski | województwo mazowieckie | non | Réserve avec deuxième lettre de voïvodie A selon le règlement; pas de sortie enregistrée encore |
| WSK | prefix | letters | powiat sokołowski | województwo mazowieckie | oui |  |
| ASK | prefix | letters | powiat sokołowski | województwo mazowieckie | non | Réserve avec deuxième lettre de voïvodie A selon le règlement; pas de sortie enregistrée encore |
| WSZ | prefix | letters | powiat szydłowiecki | województwo mazowieckie | oui |  |
| ASZ | prefix | letters | powiat szydłowiecki | województwo mazowieckie | non | Réserve avec deuxième lettre de voïvodie A selon le règlement; pas de sortie enregistrée encore |
| WA | prefix | letters | m.st. Warszawa | województwo mazowieckie | oui | Utilisé dans: Bemowo, Białołęka |
| AA | prefix | letters | m.st. Warszawa | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement; aucune sortie enregistrée Seminars |
| WB | prefix | letters | m.st. Warszawa | województwo mazowieckie | oui | Utilisé dans: Bemowo, Białołęka, Bielany Seminars, Mokotów |
| AB | prefix | letters | m.st. Warszawa | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement; aucune sortie enregistrée Seminars |
| WD | prefix | letters | m.st. Warszawa | województwo mazowieckie | oui | Utilisé dans: Bielany, Ochota, - |
| AD | prefix | letters | m.st. Warszawa | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement; aucune sortie enregistrée Seminars |
| WE | prefix | letters | m.st. Warszawa | województwo mazowieckie | oui | Utilisé dans: Mokotów, Praga-Południe, Pra Seminars-Północ |
| AE | prefix | letters | m.st. Warszawa | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement; aucune sortie enregistrée Seminars |
| WF | prefix | letters | m.st. Warszawa | województwo mazowieckie | oui | Utilisé dans: Praga-Południe, Wola, шoliborz, Biuro Administristracji i Spraw Obywatelskich |
| AF | prefix | letters | m.st. Warszawa | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement; aucune sortie enregistrée Seminars |
| WH | prefix | letters | m.st. Warszawa | województwo mazowieckie | oui | Utilisé dans: Praga-Południe, Praga-Półno Seminars, Targówek, Ursus |
| AH | prefix | letters | m.st. Warszawa | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement; aucune sortie enregistrée Seminars |
| WI | prefix | letters | m.st. Warszawa | województwo mazowieckie | oui | Utilisé dans: Mokotów, Praga-Północ, Seminars |
| AI | prefix | letters | m.st. Warszawa | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement; aucune sortie enregistrée Seminars |
| WJ | prefix | letters | m.st. Warszawa | województwo mazowieckie | oui | Utilisé dans: Bemowo, Mokotów, Praga-Południe, шródmieście, Targówek |
| AJ | prefix | letters | m.st. Warszawa | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement; aucune sortie enregistrée Seminars |
| WK | prefix | letters | m.st. Warszawa | województwo mazowieckie | oui | Utilisé dans: Ursus, Ursynów, Wawer, Wola |
| AK | prefix | letters | m.st. Warszawa | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement; aucune sortie enregistrée Seminars |
| WN | prefix | letters | m.st. Warszawa | województwo mazowieckie | oui | Utilisé dans: Ochota, Ursynów, шoliborz Seminars |
| AN | prefix | letters | m.st. Warszawa | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement; aucune sortie enregistrée Seminars |
| WT | prefix | letters | m.st. Warszawa | województwo mazowieckie | oui | Utilisé dans: Targówek, Wawer, Wilanów |
| AT | prefix | letters | m.st. Warszawa | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement; aucune sortie enregistrée Seminars |
| WU | prefix | letters | m.st. Warszawa | województwo mazowieckie | oui | Utilisé dans: Ochota, Praga-Południe, Ursynów, Wola, Sulejówek |
| AU | prefix | letters | m.st. Warszawa | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement; aucune sortie enregistrée Seminars |
| WW | prefix | letters | m.st. Warszawa | województwo mazowieckie | oui | Utilisé dans: Białołęka, Bielany, Rembertów, Wilanów, Włochy |
| AW | prefix | letters | m.st. Warszawa | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement; aucune sortie enregistrée Seminars |
| WX | prefix | letters | m.st. Warszawa | województwo mazowieckie | oui | Utilisé dans: Ursus, Wawer, Wesoła, Wilanów, шoliborz |
| AX | prefix | letters | m.st. Warszawa | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement; aucune sortie enregistrée Seminars |
| WY | prefix | letters | m.st. Warszawa | województwo mazowieckie | oui | Utilisé dans: Rembertów, Wesoła, Wilanów, Włochy, Wola, Sulejówek, Biuro Administracji i Spraw Obywatelskich |
| AY | prefix | letters | m.st. Warszawa | województwo mazowieckie | non | Réserve avec la deuxième lettre de voïvodie A selon le règlement; aucune sortie enregistrée Seminars |
| WZ | prefix | letters | powiat warszawski zachodni | województwo mazowieckie | oui |  |
| AZ | prefix | letters | powiat warszawski zachodni | województwo mazowieckie | non | Réserve avec deuxième lettre de voïvodie A selon le règlement; pas de sortie enregistrée encore |
| WWE | prefix | letters | powiat węgrowski | województwo mazowieckie | oui |  |
| AWE | prefix | letters | powiat węgrowski | województwo mazowieckie | non | Réserve avec deuxième lettre de voïvodie A selon le règlement; pas de sortie enregistrée encore |
| WWL | prefix | letters | powiat wołomiński | województwo mazowieckie | oui |  |
| AWL | prefix | letters | powiat wołomiński | województwo mazowieckie | non | Réserve avec deuxième lettre de voïvodie A selon le règlement; pas de sortie enregistrée encore |
| WV | prefix | letters | powiat wołomiński | województwo mazowieckie | oui | Jusqu'à présent seulement sur les plaques d'immatriculation vintage |
| AV | prefix | letters | powiat wołomiński | województwo mazowieckie | non | Réserve avec deuxième lettre de voïvodie A selon le règlement; pas de sortie enregistrée encore |
| WWY | prefix | letters | powiat wyszkowski | województwo mazowieckie | oui |  |
| AWY | prefix | letters | powiat wyszkowski | województwo mazowieckie | non | Réserve avec deuxième lettre de voïvodie A selon le règlement; pas de sortie enregistrée encore |
| WZW | prefix | letters | powiat zwoleński | województwo mazowieckie | oui |  |
| AZW | prefix | letters | powiat zwoleński | województwo mazowieckie | non | Réserve avec deuxième lettre de voïvodie A selon le règlement; pas de sortie enregistrée encore |
| WZU | prefix | letters | powiat żuromiński | województwo mazowieckie | oui |  |
| AZU | prefix | letters | powiat żuromiński | województwo mazowieckie | non | Réserve avec deuxième lettre de voïvodie A selon le règlement; pas de sortie enregistrée encore |
| WZY | prefix | letters | powiat żyrardowski | województwo mazowieckie | oui |  |
| AZY | prefix | letters | powiat żyrardowski | województwo mazowieckie | non | Réserve avec deuxième lettre de voïvodie A selon le règlement; pas de sortie enregistrée encore |
| OP | prefix | letters | Opole | województwo opolskie | oui |  |
| OB | prefix | letters | powiat brzeski | województwo opolskie | oui |  |
| OGL | prefix | letters | powiat głubczycki | województwo opolskie | oui |  |
| OK | prefix | letters | powiat kędzierzyńsko-kozielski | województwo opolskie | oui |  |
| OKL | prefix | letters | powiat kluczborski | województwo opolskie | oui |  |
| OKR | prefix | letters | powiat krapkowicki | województwo opolskie | oui |  |
| ONA | prefix | letters | powiat namysłowski | województwo opolskie | oui |  |
| ONY | prefix | letters | powiat nyski | województwo opolskie | oui |  |
| ONX | prefix | letters | powiat nyski | województwo opolskie | oui | Jusqu'à présent seulement sur les plaques d'immatriculation vintage |
| OOL | prefix | letters | powiat oleski | województwo opolskie | oui |  |
| OPO | prefix | letters | powiat opolski | województwo opolskie | oui |  |
| OPR | prefix | letters | powiat prudnicki | województwo opolskie | oui |  |
| OST | prefix | letters | powiat strzelecki | województwo opolskie | oui |  |
| RK | prefix | letters | Krosno | województwo podkarpackie | oui |  |
| YK | prefix | letters | Krosno | województwo podkarpackie | non | Réserve avec deuxième lettre de voïvodie Y selon le règlement; pas de sortie enregistrée encore |
| RP | prefix | letters | Przemyśl | województwo podkarpackie | oui |  |
| YP | prefix | letters | Przemyśl | województwo podkarpackie | non | Réserve avec deuxième lettre de voïvodie Y selon le règlement; pas de sortie enregistrée encore |
| RZ | prefix | letters | Rzeszów | województwo podkarpackie | oui |  |
| YZ | prefix | letters | Rzeszów | województwo podkarpackie | non | Réserve avec deuxième lettre de voïvodie Y selon le règlement; pas de sortie enregistrée encore |
| RT | prefix | letters | Tarnobrzeg | województwo podkarpackie | oui |  |
| YT | prefix | letters | Tarnobrzeg | województwo podkarpackie | non | Réserve avec deuxième lettre de voïvodie Y selon le règlement; pas de sortie enregistrée encore |
| RBI | prefix | letters | powiat bieszczadzki | województwo podkarpackie | oui |  |
| YBI | prefix | letters | powiat bieszczadzki | województwo podkarpackie | non | Réserve avec deuxième lettre de voïvodie Y selon le règlement; pas de sortie enregistrée encore |
| RBR | prefix | letters | powiat brzozowski | województwo podkarpackie | oui |  |
| YBR | prefix | letters | powiat brzozowski | województwo podkarpackie | non | Réserve avec deuxième lettre de voïvodie Y selon le règlement; pas de sortie enregistrée encore |
| RDE | prefix | letters | powiat dębicki | województwo podkarpackie | oui |  |
| YDE | prefix | letters | powiat dębicki | województwo podkarpackie | non | Réserve avec deuxième lettre de voïvodie Y selon le règlement; pas de sortie enregistrée encore |
| RJA | prefix | letters | powiat jarosławski | województwo podkarpackie | oui |  |
| YJA | prefix | letters | powiat jarosławski | województwo podkarpackie | non | Réserve avec deuxième lettre de voïvodie Y selon le règlement; pas de sortie enregistrée encore |
| RJS | prefix | letters | powiat jasielski | województwo podkarpackie | oui |  |
| YJS | prefix | letters | powiat jasielski | województwo podkarpackie | oui | Jusqu'à présent seulement sur les plaques d'immatriculation vintage |
| RKL | prefix | letters | powiat kolbuszowski | województwo podkarpackie | oui |  |
| YKL | prefix | letters | powiat kolbuszowski | województwo podkarpackie | non | Réserve avec deuxième lettre de voïvodie Y selon le règlement; pas de sortie enregistrée encore |
| RKR | prefix | letters | powiat krośnieński | województwo podkarpackie | oui |  |
| YKR | prefix | letters | powiat krośnieński | województwo podkarpackie | oui | Jusqu'à présent seulement sur les plaques d'immatriculation vintage |
| RLS | prefix | letters | powiat leski | województwo podkarpackie | oui |  |
| YLS | prefix | letters | powiat leski | województwo podkarpackie | non | Réserve avec deuxième lettre de voïvodie Y selon le règlement; pas de sortie enregistrée encore |
| RLE | prefix | letters | powiat leżajski | województwo podkarpackie | oui |  |
| YLE | prefix | letters | powiat leżajski | województwo podkarpackie | non | Réserve avec deuxième lettre de voïvodie Y selon le règlement; pas de sortie enregistrée encore |
| RLU | prefix | letters | powiat lubaczowski | województwo podkarpackie | oui |  |
| YLU | prefix | letters | powiat lubaczowski | województwo podkarpackie | non | Réserve avec deuxième lettre de voïvodie Y selon le règlement; pas de sortie enregistrée encore |
| RLA | prefix | letters | powiat łańcucki | województwo podkarpackie | oui |  |
| YLA | prefix | letters | powiat łańcucki | województwo podkarpackie | non | Réserve avec deuxième lettre de voïvodie Y selon le règlement; pas de sortie enregistrée encore |
| RMI | prefix | letters | powiat mielecki | województwo podkarpackie | oui |  |
| YMI | prefix | letters | powiat mielecki | województwo podkarpackie | non | Réserve avec deuxième lettre de voïvodie Y selon le règlement; pas de sortie enregistrée encore |
| RNI | prefix | letters | powiat niżański | województwo podkarpackie | oui |  |
| YNI | prefix | letters | powiat niżański | województwo podkarpackie | non | Réserve avec deuxième lettre de voïvodie Y selon le règlement; pas de sortie enregistrée encore |
| RPR | prefix | letters | powiat przemyski | województwo podkarpackie | oui |  |
| YPR | prefix | letters | powiat przemyski | województwo podkarpackie | non | Réserve avec deuxième lettre de voïvodie Y selon le règlement; pas de sortie enregistrée encore |
| RPZ | prefix | letters | powiat przeworski | województwo podkarpackie | oui |  |
| YPZ | prefix | letters | powiat przeworski | województwo podkarpackie | non | Réserve avec deuxième lettre de voïvodie Y selon le règlement; pas de sortie enregistrée encore |
| RRS | prefix | letters | powiat ropczycko-sędziszowski | województwo podkarpackie | oui |  |
| YRS | prefix | letters | powiat ropczycko-sędziszowski | województwo podkarpackie | non | Réserve avec deuxième lettre de voïvodie Y selon le règlement; pas de sortie enregistrée encore |
| RZE | prefix | letters | powiat rzeszowski | województwo podkarpackie | oui |  |
| YZE | prefix | letters | powiat rzeszowski | województwo podkarpackie | non | Réserve avec deuxième lettre de voïvodie Y selon le règlement; pas de sortie enregistrée encore |
| RZZ | prefix | letters | powiat rzeszowski | województwo podkarpackie | oui | Jusqu'à présent seulement sur les plaques d'immatriculation vintage |
| YZZ | prefix | letters | powiat rzeszowski | województwo podkarpackie | non | Réserve avec deuxième lettre de voïvodie Y selon le règlement; pas de sortie enregistrée encore |
| RZR | prefix | letters | powiat rzeszowski | województwo podkarpackie | non | Code additionnel selon le règlement; aucun résultat n'a encore été enregistré (réserve) |
| YZR | prefix | letters | powiat rzeszowski | województwo podkarpackie | non | Réserve avec deuxième lettre de voïvodie Y selon le règlement; pas de sortie enregistrée encore |
| RSA | prefix | letters | powiat sanocki | województwo podkarpackie | oui |  |
| YSA | prefix | letters | powiat sanocki | województwo podkarpackie | non | Réserve avec deuxième lettre de voïvodie Y selon le règlement; pas de sortie enregistrée encore |
| RST | prefix | letters | powiat stalowowolski | województwo podkarpackie | oui |  |
| YST | prefix | letters | powiat stalowowolski | województwo podkarpackie | non | Réserve avec deuxième lettre de voïvodie Y selon le règlement; pas de sortie enregistrée encore |
| RSR | prefix | letters | powiat strzyżowski | województwo podkarpackie | oui |  |
| YSR | prefix | letters | powiat strzyżowski | województwo podkarpackie | non | Réserve avec deuxième lettre de voïvodie Y selon le règlement; pas de sortie enregistrée encore |
| RTA | prefix | letters | powiat tarnobrzeski | województwo podkarpackie | oui |  |
| YTA | prefix | letters | powiat tarnobrzeski | województwo podkarpackie | non | Réserve avec deuxième lettre de voïvodie Y selon le règlement; pas de sortie enregistrée encore |
| BI | prefix | letters | Białystok | województwo podlaskie | oui |  |
| BL | prefix | letters | Łomża | województwo podlaskie | oui |  |
| BS | prefix | letters | Suwałki | województwo podlaskie | oui |  |
| BAU | prefix | letters | powiat augustowski | województwo podlaskie | oui |  |
| BIA | prefix | letters | powiat białostocki | województwo podlaskie | oui |  |
| BIB | prefix | letters | powiat białostocki | województwo podlaskie | oui | Jusqu'à présent seulement sur les plaques d'immatriculation vintage |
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
| XD | prefix | letters | Gdańsk | województwo pomorskie | non | Réserve avec la deuxième lettre de voïvodie X selon le règlement; pas de sortie enregistrée à ce jour |
| GA | prefix | letters | Gdynia | województwo pomorskie | oui |  |
| XA | prefix | letters | Gdynia | województwo pomorskie | non | Réserve avec la deuxième lettre de voïvodie X selon le règlement; pas de sortie enregistrée à ce jour |
| GS | prefix | letters | Słupsk | województwo pomorskie | oui |  |
| XS | prefix | letters | Słupsk | województwo pomorskie | non | Réserve avec la deuxième lettre de voïvodie X selon le règlement; pas de sortie enregistrée à ce jour |
| GSP | prefix | letters | Sopot | województwo pomorskie | oui | Ville indépendante avec code à trois chiffres |
| XSP | prefix | letters | Sopot | województwo pomorskie | non | Réserve avec la deuxième lettre de voïvodie X selon le règlement; pas de sortie enregistrée à ce jour |
| GBY | prefix | letters | powiat bytowski | województwo pomorskie | oui |  |
| XBY | prefix | letters | powiat bytowski | województwo pomorskie | non | Réserve avec la deuxième lettre de voïvodie X selon le règlement; pas de sortie enregistrée à ce jour |
| GCH | prefix | letters | powiat chojnicki | województwo pomorskie | oui |  |
| XCH | prefix | letters | powiat chojnicki | województwo pomorskie | non | Réserve avec la deuxième lettre de voïvodie X selon le règlement; pas de sortie enregistrée à ce jour |
| GCZ | prefix | letters | powiat człuchowski | województwo pomorskie | oui |  |
| XCZ | prefix | letters | powiat człuchowski | województwo pomorskie | non | Réserve avec la deuxième lettre de voïvodie X selon le règlement; pas de sortie enregistrée à ce jour |
| GDA | prefix | letters | powiat gdański | województwo pomorskie | oui |  |
| XDA | prefix | letters | powiat gdański | województwo pomorskie | oui | Jusqu'à présent seulement sur les plaques d'immatriculation vintage |
| GKA | prefix | letters | powiat kartuski | województwo pomorskie | oui |  |
| XKA | prefix | letters | powiat kartuski | województwo pomorskie | non | Réserve avec la deuxième lettre de voïvodie X selon le règlement; pas de sortie enregistrée à ce jour |
| GKY | prefix | letters | powiat kartuski | województwo pomorskie | oui | Jusqu'à présent seulement sur les plaques d'immatriculation vintage |
| XKY | prefix | letters | powiat kartuski | województwo pomorskie | non | Réserve avec la deuxième lettre de voïvodie X selon le règlement; pas de sortie enregistrée à ce jour |
| GKZ | prefix | letters | powiat kartuski | województwo pomorskie | oui | Jusqu'à présent seulement sur les plaques d'immatriculation vintage |
| XKZ | prefix | letters | powiat kartuski | województwo pomorskie | non | Réserve avec la deuxième lettre de voïvodie X selon le règlement; pas de sortie enregistrée à ce jour |
| GKS | prefix | letters | powiat kościerski | województwo pomorskie | oui |  |
| XKS | prefix | letters | powiat kościerski | województwo pomorskie | non | Réserve avec la deuxième lettre de voïvodie X selon le règlement; pas de sortie enregistrée à ce jour |
| GKW | prefix | letters | powiat kwidzyński | województwo pomorskie | oui |  |
| XKW | prefix | letters | powiat kwidzyński | województwo pomorskie | non | Réserve avec la deuxième lettre de voïvodie X selon le règlement; pas de sortie enregistrée à ce jour |
| GLE | prefix | letters | powiat lęborski | województwo pomorskie | oui |  |
| XLE | prefix | letters | powiat lęborski | województwo pomorskie | non | Réserve avec la deuxième lettre de voïvodie X selon le règlement; pas de sortie enregistrée à ce jour |
| GMB | prefix | letters | powiat malborski | województwo pomorskie | oui |  |
| XMB | prefix | letters | powiat malborski | województwo pomorskie | non | Réserve avec la deuxième lettre de voïvodie X selon le règlement; pas de sortie enregistrée à ce jour |
| GND | prefix | letters | powiat nowodworski | województwo pomorskie | oui |  |
| XND | prefix | letters | powiat nowodworski | województwo pomorskie | non | Réserve avec la deuxième lettre de voïvodie X selon le règlement; pas de sortie enregistrée à ce jour |
| GPU | prefix | letters | powiat pucki | województwo pomorskie | oui |  |
| XPU | prefix | letters | powiat pucki | województwo pomorskie | non | Réserve avec la deuxième lettre de voïvodie X selon le règlement; pas de sortie enregistrée à ce jour |
| GSL | prefix | letters | powiat słupski | województwo pomorskie | oui |  |
| XSL | prefix | letters | powiat słupski | województwo pomorskie | non | Réserve avec la deuxième lettre de voïvodie X selon le règlement; pas de sortie enregistrée à ce jour |
| GST | prefix | letters | powiat starogardzki | województwo pomorskie | oui |  |
| XST | prefix | letters | powiat starogardzki | województwo pomorskie | oui | Jusqu'à présent seulement sur les plaques d'immatriculation vintage |
| GSZ | prefix | letters | powiat sztumski | województwo pomorskie | oui |  |
| XSZ | prefix | letters | powiat sztumski | województwo pomorskie | non | Réserve avec la deuxième lettre de voïvodie X selon le règlement; pas de sortie enregistrée à ce jour |
| GTC | prefix | letters | powiat tczewski | województwo pomorskie | oui |  |
| XTC | prefix | letters | powiat tczewski | województwo pomorskie | non | Réserve avec la deuxième lettre de voïvodie X selon le règlement; pas de sortie enregistrée à ce jour |
| GWE | prefix | letters | powiat wejherowski | województwo pomorskie | oui |  |
| XWE | prefix | letters | powiat wejherowski | województwo pomorskie | oui | Jusqu'à présent seulement sur les plaques d'immatriculation vintage |
| GWO | prefix | letters | powiat wejherowski | województwo pomorskie | oui | Jusqu'à présent seulement sur les plaques d'immatriculation vintage |
| XWO | prefix | letters | powiat wejherowski | województwo pomorskie | non | Réserve avec la deuxième lettre de voïvodie X selon le règlement; pas de sortie enregistrée à ce jour |
| SB | prefix | letters | Bielsko-Biała | województwo śląskie | oui |  |
| IB | prefix | letters | Bielsko-Biała | województwo śląskie | non | Réserve avec deuxième lettre de voïvodie I selon le règlement; pas de sortie enregistrée encore |
| SY | prefix | letters | Bytom | województwo śląskie | oui |  |
| IY | prefix | letters | Bytom | województwo śląskie | non | Réserve avec deuxième lettre de voïvodie I selon le règlement; pas de sortie enregistrée encore |
| SH | prefix | letters | Chorzów | województwo śląskie | oui |  |
| IH | prefix | letters | Chorzów | województwo śląskie | non | Réserve avec deuxième lettre de voïvodie I selon le règlement; pas de sortie enregistrée encore |
| SC | prefix | letters | Częstochowa | województwo śląskie | oui |  |
| IC | prefix | letters | Częstochowa | województwo śląskie | non | Réserve avec deuxième lettre de voïvodie I selon le règlement; pas de sortie enregistrée encore |
| SD | prefix | letters | Dąbrowa Górnicza | województwo śląskie | oui |  |
| ID | prefix | letters | Dąbrowa Górnicza | województwo śląskie | non | Réserve avec deuxième lettre de voïvodie I selon le règlement; pas de sortie enregistrée encore |
| SG | prefix | letters | Gliwice | województwo śląskie | oui |  |
| IG | prefix | letters | Gliwice | województwo śląskie | non | Réserve avec deuxième lettre de voïvodie I selon le règlement; pas de sortie enregistrée encore |
| SJZ | prefix | letters | Jastrzębie-Zdrój | województwo śląskie | oui | Ville indépendante avec code à trois chiffres |
| IJZ | prefix | letters | Jastrzębie-Zdrój | województwo śląskie | non | Réserve avec deuxième lettre de voïvodie I selon le règlement; pas de sortie enregistrée encore |
| SJ | prefix | letters | Jaworzno | województwo śląskie | oui |  |
| IJ | prefix | letters | Jaworzno | województwo śląskie | non | Réserve avec deuxième lettre de voïvodie I selon le règlement; pas de sortie enregistrée encore |
| SK | prefix | letters | Katowice | województwo śląskie | oui |  |
| IK | prefix | letters | Katowice | województwo śląskie | non | Réserve avec deuxième lettre de voïvodie I selon le règlement; pas de sortie enregistrée encore |
| SM | prefix | letters | Mysłowice | województwo śląskie | oui |  |
| IM | prefix | letters | Mysłowice | województwo śląskie | non | Réserve avec deuxième lettre de voïvodie I selon le règlement; pas de sortie enregistrée encore |
| SPI | prefix | letters | Piekary Śląskie | województwo śląskie | oui | Ville indépendante avec code à trois chiffres |
| IPI | prefix | letters | Piekary Śląskie | województwo śląskie | non | Réserve avec deuxième lettre de voïvodie I selon le règlement; pas de sortie enregistrée encore |
| SRS | prefix | letters | Ruda Śląska | województwo śląskie | oui | Après l'introduction de SL, seules les remorques, cyclomoteurs et voitures vintage |
| IRS | prefix | letters | Ruda Śląska | województwo śląskie | non | Réserve avec deuxième lettre de voïvodie I selon le règlement; pas de sortie enregistrée encore |
| SL | prefix | letters | Ruda Śląska | województwo śląskie | oui | Depuis 2001 pour les voitures, motocyclettes et tracteurs |
| IL | prefix | letters | Ruda Śląska | województwo śląskie | non | Réserve avec deuxième lettre de voïvodie I selon le règlement; pas de sortie enregistrée encore |
| SR | prefix | letters | Rybnik | województwo śląskie | oui |  |
| IR | prefix | letters | Rybnik | województwo śląskie | non | Réserve avec deuxième lettre de voïvodie I selon le règlement; pas de sortie enregistrée encore |
| SI | prefix | letters | Siemianowice Śląskie | województwo śląskie | oui |  |
| II | prefix | letters | Siemianowice Śląskie | województwo śląskie | non | Réserve avec deuxième lettre de voïvodie I selon le règlement; pas de sortie enregistrée encore |
| SO | prefix | letters | Sosnowiec | województwo śląskie | oui |  |
| IO | prefix | letters | Sosnowiec | województwo śląskie | non | Réserve avec deuxième lettre de voïvodie I selon le règlement; pas de sortie enregistrée encore |
| SW | prefix | letters | Świętochłowice | województwo śląskie | oui |  |
| IW | prefix | letters | Świętochłowice | województwo śląskie | non | Réserve avec deuxième lettre de voïvodie I selon le règlement; pas de sortie enregistrée encore |
| ST | prefix | letters | Tychy | województwo śląskie | oui |  |
| IT | prefix | letters | Tychy | województwo śląskie | non | Réserve avec deuxième lettre de voïvodie I selon le règlement; pas de sortie enregistrée encore |
| SZ | prefix | letters | Zabrze | województwo śląskie | oui |  |
| IZ | prefix | letters | Zabrze | województwo śląskie | non | Réserve avec deuxième lettre de voïvodie I selon le règlement; pas de sortie enregistrée encore |
| SZO | prefix | letters | Żory | województwo śląskie | oui | Ville indépendante avec code à trois chiffres |
| IZO | prefix | letters | Żory | województwo śląskie | non | Réserve avec deuxième lettre de voïvodie I selon le règlement; pas de sortie enregistrée encore |
| SBE | prefix | letters | powiat będziński | województwo śląskie | oui |  |
| IBE | prefix | letters | powiat będziński | województwo śląskie | non | Réserve avec deuxième lettre de voïvodie I selon le règlement; pas de sortie enregistrée encore |
| SE | prefix | letters | powiat będziński | województwo śląskie | oui | Jusqu'à présent seulement sur les plaques d'immatriculation vintage |
| IE | prefix | letters | powiat będziński | województwo śląskie | non | Réserve avec deuxième lettre de voïvodie I selon le règlement; pas de sortie enregistrée encore |
| SBN | prefix | letters | powiat będziński | województwo śląskie | non | Code additionnel selon le règlement; aucun résultat n'a encore été enregistré (réserve) |
| IBN | prefix | letters | powiat będziński | województwo śląskie | non | Réserve avec deuxième lettre de voïvodie I selon le règlement; pas de sortie enregistrée encore |
| SBI | prefix | letters | powiat bielski | województwo śląskie | oui |  |
| IBI | prefix | letters | powiat bielski | województwo śląskie | oui | Jusqu'à présent seulement sur les plaques d'immatriculation vintage |
| SCI | prefix | letters | powiat cieszyński | województwo śląskie | oui |  |
| ICI | prefix | letters | powiat cieszyński | województwo śląskie | oui | Jusqu'à présent seulement sur les plaques d'immatriculation vintage |
| SCN | prefix | letters | powiat cieszyński | województwo śląskie | oui | Jusqu'à présent seulement sur les plaques d'immatriculation vintage |
| ICN | prefix | letters | powiat cieszyński | województwo śląskie | non | Réserve avec deuxième lettre de voïvodie I selon le règlement; pas de sortie enregistrée encore |
| SCZ | prefix | letters | powiat częstochowski | województwo śląskie | oui |  |
| ICZ | prefix | letters | powiat częstochowski | województwo śląskie | oui | Création dans wptr.pl, pas de tableau émis enregistré pour le moment |
| SGL | prefix | letters | powiat gliwicki | województwo śląskie | oui |  |
| IGL | prefix | letters | powiat gliwicki | województwo śląskie | oui | Sur les planches à moto depuis juillet 2025 |
| SKL | prefix | letters | powiat kłobucki | województwo śląskie | oui |  |
| IKL | prefix | letters | powiat kłobucki | województwo śląskie | non | Réserve avec deuxième lettre de voïvodie I selon le règlement; pas de sortie enregistrée encore |
| SLU | prefix | letters | powiat lubliniecki | województwo śląskie | oui |  |
| ILU | prefix | letters | powiat lubliniecki | województwo śląskie | non | Réserve avec deuxième lettre de voïvodie I selon le règlement; pas de sortie enregistrée encore |
| SMI | prefix | letters | powiat mikołowski | województwo śląskie | oui |  |
| IMI | prefix | letters | powiat mikołowski | województwo śląskie | non | Réserve avec deuxième lettre de voïvodie I selon le règlement; pas de sortie enregistrée encore |
| SMY | prefix | letters | powiat myszkowski | województwo śląskie | oui |  |
| IMY | prefix | letters | powiat myszkowski | województwo śląskie | non | Réserve avec deuxième lettre de voïvodie I selon le règlement; pas de sortie enregistrée encore |
| SPS | prefix | letters | powiat pszczyński | województwo śląskie | oui |  |
| IPS | prefix | letters | powiat pszczyński | województwo śląskie | oui | Jusqu'à présent seulement sur les plaques d'immatriculation vintage |
| SRC | prefix | letters | powiat raciborski | województwo śląskie | oui |  |
| IRC | prefix | letters | powiat raciborski | województwo śląskie | oui | Seulement pour les motos historiques |
| SRB | prefix | letters | powiat rybnicki | województwo śląskie | oui |  |
| IRB | prefix | letters | powiat rybnicki | województwo śląskie | non | Réserve avec deuxième lettre de voïvodie I selon le règlement; pas de sortie enregistrée encore |
| STA | prefix | letters | powiat tarnogórski | województwo śląskie | oui |  |
| ITA | prefix | letters | powiat tarnogórski | województwo śląskie | oui | Jusqu'à présent seulement sur les plaques d'immatriculation vintage |
| STR | prefix | letters | powiat tarnogórski | województwo śląskie | non | Code additionnel selon le règlement; aucun résultat n'a encore été enregistré (réserve) |
| ITR | prefix | letters | powiat tarnogórski | województwo śląskie | non | Réserve avec deuxième lettre de voïvodie I selon le règlement; pas de sortie enregistrée encore |
| STN | prefix | letters | powiat tarnogórski | województwo śląskie | non | Code additionnel selon le règlement; aucun résultat n'a encore été enregistré (réserve) |
| ITN | prefix | letters | powiat tarnogórski | województwo śląskie | non | Réserve avec deuxième lettre de voïvodie I selon le règlement; pas de sortie enregistrée encore |
| SBL | prefix | letters | powiat bieruńsko-lędziński | województwo śląskie | oui |  |
| IBL | prefix | letters | powiat bieruńsko-lędziński | województwo śląskie | non | Réserve avec deuxième lettre de voïvodie I selon le règlement; pas de sortie enregistrée encore |
| SWD | prefix | letters | powiat wodzisławski | województwo śląskie | oui |  |
| IWD | prefix | letters | powiat wodzisławski | województwo śląskie | non | Réserve avec deuxième lettre de voïvodie I selon le règlement; pas de sortie enregistrée encore |
| SWZ | prefix | letters | powiat wodzisławski | województwo śląskie | non | Code additionnel selon le règlement; aucun résultat n'a encore été enregistré (réserve) |
| IWZ | prefix | letters | powiat wodzisławski | województwo śląskie | non | Réserve avec deuxième lettre de voïvodie I selon le règlement; pas de sortie enregistrée encore |
| SZA | prefix | letters | powiat zawierciański | województwo śląskie | oui |  |
| IZA | prefix | letters | powiat zawierciański | województwo śląskie | non | Réserve avec deuxième lettre de voïvodie I selon le règlement; pas de sortie enregistrée encore |
| SZY | prefix | letters | powiat żywiecki | województwo śląskie | oui |  |
| IZY | prefix | letters | powiat żywiecki | województwo śląskie | non | Réserve avec deuxième lettre de voïvodie I selon le règlement; pas de sortie enregistrée encore |
| TK | prefix | letters | Kielce | województwo świętokrzyskie | oui |  |
| TBU | prefix | letters | powiat buski | województwo świętokrzyskie | oui |  |
| TJE | prefix | letters | powiat jędrzejowski | województwo świętokrzyskie | oui |  |
| TKA | prefix | letters | powiat kazimierski | województwo świętokrzyskie | oui |  |
| TKI | prefix | letters | powiat kielecki | województwo świętokrzyskie | oui |  |
| TKC | prefix | letters | powiat kielecki | województwo świętokrzyskie | oui | Jusqu'à présent seulement sur les plaques d'immatriculation vintage |
| TKM | prefix | letters | powiat kielecki | województwo świętokrzyskie | non | Code additionnel selon le règlement; aucun résultat n'a encore été enregistré (réserve) |
| TKP | prefix | letters | powiat kielecki | województwo świętokrzyskie | non | Code additionnel selon le règlement; aucun résultat n'a encore été enregistré (réserve) |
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
| NOZ | prefix | letters | powiat olsztyński | województwo warmińsko-mazurskie | oui | Jusqu'à présent seulement sur les plaques d'immatriculation vintage |
| NOP | prefix | letters | powiat olsztyński | województwo warmińsko-mazurskie | non | Code additionnel selon le règlement; aucun résultat n'a encore été enregistré (réserve) |
| NOS | prefix | letters | powiat ostródzki | województwo warmińsko-mazurskie | oui |  |
| NOT | prefix | letters | powiat ostródzki | województwo warmińsko-mazurskie | oui | Seulement pour les cyclomoteurs historiques |
| NOX | prefix | letters | powiat ostródzki | województwo warmińsko-mazurskie | non | Code additionnel selon le règlement; aucun résultat n'a encore été enregistré (réserve) |
| NPI | prefix | letters | powiat piski | województwo warmińsko-mazurskie | oui |  |
| NSZ | prefix | letters | powiat szczycieński | województwo warmińsko-mazurskie | oui |  |
| NWE | prefix | letters | powiat węgorzewski | województwo warmińsko-mazurskie | oui |  |
| PK | prefix | letters | Kalisz | województwo wielkopolskie | oui |  |
| MK | prefix | letters | Kalisz | województwo wielkopolskie | non | Réserve avec deuxième lettre de voïvodie M selon le règlement; pas de sortie enregistrée pour l'instant |
| PA | prefix | letters | Kalisz | województwo wielkopolskie | non | Code additionnel selon le règlement; aucun résultat n'a encore été enregistré (réserve) |
| MA | prefix | letters | Kalisz | województwo wielkopolskie | non | Réserve avec deuxième lettre de voïvodie M selon le règlement; pas de sortie enregistrée pour l'instant |
| PKO | prefix | letters | Konin | województwo wielkopolskie | oui | Code plus ancien de Konin, à côté de PN |
| MKO | prefix | letters | Konin | województwo wielkopolskie | non | Réserve avec deuxième lettre de voïvodie M selon le règlement; pas de sortie enregistrée pour l'instant |
| PN | prefix | letters | Konin | województwo wielkopolskie | oui |  |
| MN | prefix | letters | Konin | województwo wielkopolskie | non | Réserve avec deuxième lettre de voïvodie M selon le règlement; pas de sortie enregistrée pour l'instant |
| PL | prefix | letters | Leszno | województwo wielkopolskie | oui |  |
| ML | prefix | letters | Leszno | województwo wielkopolskie | non | Réserve avec deuxième lettre de voïvodie M selon le règlement; pas de sortie enregistrée pour l'instant |
| PO | prefix | letters | Poznań | województwo wielkopolskie | oui |  |
| MO | prefix | letters | Poznań | województwo wielkopolskie | non | Réserve avec deuxième lettre de voïvodie M selon le règlement; pas de sortie enregistrée pour l'instant |
| PY | prefix | letters | Poznań | województwo wielkopolskie | oui | Possibilité pour tous les types de véhicules depuis mars 2022 |
| MY | prefix | letters | Poznań | województwo wielkopolskie | non | Réserve avec deuxième lettre de voïvodie M selon le règlement; pas de sortie enregistrée pour l'instant |
| PX | prefix | letters | Poznań | województwo wielkopolskie | non | Code additionnel selon le règlement; aucun résultat n'a encore été enregistré (réserve) |
| MX | prefix | letters | Poznań | województwo wielkopolskie | non | Réserve avec deuxième lettre de voïvodie M selon le règlement; pas de sortie enregistrée pour l'instant |
| PCH | prefix | letters | powiat chodzieski | województwo wielkopolskie | oui |  |
| MCH | prefix | letters | powiat chodzieski | województwo wielkopolskie | non | Réserve avec deuxième lettre de voïvodie M selon le règlement; pas de sortie enregistrée pour l'instant |
| PCT | prefix | letters | powiat czarnkowsko-trzcianecki | województwo wielkopolskie | oui |  |
| MCT | prefix | letters | powiat czarnkowsko-trzcianecki | województwo wielkopolskie | non | Réserve avec deuxième lettre de voïvodie M selon le règlement; pas de sortie enregistrée pour l'instant |
| PGN | prefix | letters | powiat gnieźnieński | województwo wielkopolskie | oui |  |
| MGN | prefix | letters | powiat gnieźnieński | województwo wielkopolskie | oui | Création dans wptr.pl, pas de tableau émis enregistré pour le moment |
| PGS | prefix | letters | powiat gostyński | województwo wielkopolskie | oui |  |
| MGS | prefix | letters | powiat gostyński | województwo wielkopolskie | non | Réserve avec deuxième lettre de voïvodie M selon le règlement; pas de sortie enregistrée pour l'instant |
| PGO | prefix | letters | powiat grodziski | województwo wielkopolskie | oui |  |
| MGO | prefix | letters | powiat grodziski | województwo wielkopolskie | non | Réserve avec deuxième lettre de voïvodie M selon le règlement; pas de sortie enregistrée pour l'instant |
| PJA | prefix | letters | powiat jarociński | województwo wielkopolskie | oui |  |
| MJA | prefix | letters | powiat jarociński | województwo wielkopolskie | non | Réserve avec deuxième lettre de voïvodie M selon le règlement; pas de sortie enregistrée pour l'instant |
| PKA | prefix | letters | powiat kaliski | województwo wielkopolskie | oui |  |
| MKA | prefix | letters | powiat kaliski | województwo wielkopolskie | oui | Création dans wptr.pl, pas de tableau émis enregistré pour le moment |
| PKE | prefix | letters | powiat kępiński | województwo wielkopolskie | oui |  |
| MKE | prefix | letters | powiat kępiński | województwo wielkopolskie | non | Réserve avec deuxième lettre de voïvodie M selon le règlement; pas de sortie enregistrée pour l'instant |
| PKL | prefix | letters | powiat kolski | województwo wielkopolskie | oui |  |
| MKL | prefix | letters | powiat kolski | województwo wielkopolskie | non | Réserve avec deuxième lettre de voïvodie M selon le règlement; pas de sortie enregistrée pour l'instant |
| PKN | prefix | letters | powiat koniński | województwo wielkopolskie | oui |  |
| MKN | prefix | letters | powiat koniński | województwo wielkopolskie | non | Réserve avec deuxième lettre de voïvodie M selon le règlement; pas de sortie enregistrée pour l'instant |
| PKS | prefix | letters | powiat kościański | województwo wielkopolskie | oui |  |
| MKS | prefix | letters | powiat kościański | województwo wielkopolskie | non | Réserve avec deuxième lettre de voïvodie M selon le règlement; pas de sortie enregistrée pour l'instant |
| PKR | prefix | letters | powiat krotoszyński | województwo wielkopolskie | oui |  |
| MKR | prefix | letters | powiat krotoszyński | województwo wielkopolskie | non | Réserve avec deuxième lettre de voïvodie M selon le règlement; pas de sortie enregistrée pour l'instant |
| PLE | prefix | letters | powiat leszczyński | województwo wielkopolskie | oui |  |
| MLE | prefix | letters | powiat leszczyński | województwo wielkopolskie | non | Réserve avec deuxième lettre de voïvodie M selon le règlement; pas de sortie enregistrée pour l'instant |
| PMI | prefix | letters | powiat międzychodzki | województwo wielkopolskie | oui |  |
| MMI | prefix | letters | powiat międzychodzki | województwo wielkopolskie | non | Réserve avec deuxième lettre de voïvodie M selon le règlement; pas de sortie enregistrée pour l'instant |
| PNT | prefix | letters | powiat nowotomyski | województwo wielkopolskie | oui |  |
| MNT | prefix | letters | powiat nowotomyski | województwo wielkopolskie | non | Réserve avec deuxième lettre de voïvodie M selon le règlement; pas de sortie enregistrée pour l'instant |
| POB | prefix | letters | powiat obornicki | województwo wielkopolskie | oui |  |
| MOB | prefix | letters | powiat obornicki | województwo wielkopolskie | non | Réserve avec deuxième lettre de voïvodie M selon le règlement; pas de sortie enregistrée pour l'instant |
| POS | prefix | letters | powiat ostrowski | województwo wielkopolskie | oui |  |
| MOS | prefix | letters | powiat ostrowski | województwo wielkopolskie | oui | Création dans wptr.pl, pas de tableau émis enregistré pour le moment |
| POT | prefix | letters | powiat ostrzeszowski | województwo wielkopolskie | oui |  |
| MOT | prefix | letters | powiat ostrzeszowski | województwo wielkopolskie | non | Réserve avec deuxième lettre de voïvodie M selon le règlement; pas de sortie enregistrée pour l'instant |
| PP | prefix | letters | powiat pilski | województwo wielkopolskie | oui |  |
| MP | prefix | letters | powiat pilski | województwo wielkopolskie | non | Réserve avec deuxième lettre de voïvodie M selon le règlement; pas de sortie enregistrée pour l'instant |
| PPL | prefix | letters | powiat pleszewski | województwo wielkopolskie | oui |  |
| MPL | prefix | letters | powiat pleszewski | województwo wielkopolskie | non | Réserve avec deuxième lettre de voïvodie M selon le règlement; pas de sortie enregistrée pour l'instant |
| POZ | prefix | letters | powiat poznański | województwo wielkopolskie | oui | En plus de la ZP; seulement les cyclomoteurs et les voitures anciennes |
| MOZ | prefix | letters | powiat poznański | województwo wielkopolskie | non | Réserve avec deuxième lettre de voïvodie M selon le règlement; pas de sortie enregistrée pour l'instant |
| PZ | prefix | letters | powiat poznański | województwo wielkopolskie | oui |  |
| MZ | prefix | letters | powiat poznański | województwo wielkopolskie | non | Réserve avec deuxième lettre de voïvodie M selon le règlement; pas de sortie enregistrée pour l'instant |
| PRA | prefix | letters | powiat rawicki | województwo wielkopolskie | oui |  |
| MRA | prefix | letters | powiat rawicki | województwo wielkopolskie | non | Réserve avec deuxième lettre de voïvodie M selon le règlement; pas de sortie enregistrée pour l'instant |
| PSL | prefix | letters | powiat słupecki | województwo wielkopolskie | oui |  |
| MSL | prefix | letters | powiat słupecki | województwo wielkopolskie | non | Réserve avec deuxième lettre de voïvodie M selon le règlement; pas de sortie enregistrée pour l'instant |
| PSZ | prefix | letters | powiat szamotulski | województwo wielkopolskie | oui |  |
| MSZ | prefix | letters | powiat szamotulski | województwo wielkopolskie | non | Réserve avec deuxième lettre de voïvodie M selon le règlement; pas de sortie enregistrée pour l'instant |
| PSR | prefix | letters | powiat średzki | województwo wielkopolskie | oui |  |
| MSR | prefix | letters | powiat średzki | województwo wielkopolskie | non | Réserve avec deuxième lettre de voïvodie M selon le règlement; pas de sortie enregistrée pour l'instant |
| PSE | prefix | letters | powiat śremski | województwo wielkopolskie | oui |  |
| MSE | prefix | letters | powiat śremski | województwo wielkopolskie | non | Réserve avec deuxième lettre de voïvodie M selon le règlement; pas de sortie enregistrée pour l'instant |
| PTU | prefix | letters | powiat turecki | województwo wielkopolskie | oui |  |
| MTU | prefix | letters | powiat turecki | województwo wielkopolskie | oui | Depuis 2023 pour les motocycles et cyclomoteurs |
| PWA | prefix | letters | powiat wągrowiecki | województwo wielkopolskie | oui |  |
| MWA | prefix | letters | powiat wągrowiecki | województwo wielkopolskie | non | Réserve avec deuxième lettre de voïvodie M selon le règlement; pas de sortie enregistrée pour l'instant |
| PWL | prefix | letters | powiat wolsztyński | województwo wielkopolskie | oui |  |
| MWL | prefix | letters | powiat wolsztyński | województwo wielkopolskie | non | Réserve avec deuxième lettre de voïvodie M selon le règlement; pas de sortie enregistrée pour l'instant |
| PWR | prefix | letters | powiat wrzesiński | województwo wielkopolskie | oui |  |
| MWR | prefix | letters | powiat wrzesiński | województwo wielkopolskie | non | Réserve avec deuxième lettre de voïvodie M selon le règlement; pas de sortie enregistrée pour l'instant |
| PZL | prefix | letters | powiat złotowski | województwo wielkopolskie | oui |  |
| MZL | prefix | letters | powiat złotowski | województwo wielkopolskie | non | Réserve avec deuxième lettre de voïvodie M selon le règlement; pas de sortie enregistrée pour l'instant |
| ZK | prefix | letters | Koszalin | województwo zachodniopomorskie | oui |  |
| ZS | prefix | letters | Szczecin | województwo zachodniopomorskie | oui |  |
| ZZ | prefix | letters | Szczecin | województwo zachodniopomorskie | non | Code additionnel selon le règlement; aucun résultat n'a encore été enregistré (réserve) |
| ZSW | prefix | letters | Świnoujście | województwo zachodniopomorskie | oui | Ville indépendante avec code à trois chiffres |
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
| STY | prefix | letters | powiat tyski | województwo śląskie | non | Historiquement jusqu'en 2001; Successeur powiat bieruńsko-lędziński (SBL) |
| NOG | prefix | letters | powiat olecko-gołdapski | województwo warmińsko-mazurskie | non | Historique 1999-2001; comté divisé en olécki (NOE) et gołdapski (ONG). |
| DB | prefix | letters | powiat wałbrzyski | województwo dolnośląskie | non | Historiquement 2003–2012, lorsque Wałbrzych appartenait au powiat; DB aujourd'hui ville de Wałbrzych |
| BP | prefix | letters | województwo bialskopodlaskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| BA | prefix | letters | województwo bialskopodlaskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| BK | prefix | letters | województwo białostockie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| BT | prefix | letters | województwo białostockie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| BI | prefix | letters | województwo białostockie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| BB | prefix | letters | województwo bielskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| BL | prefix | letters | województwo bielskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| BO | prefix | letters | województwo bielskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| BY | prefix | letters | województwo bydgoskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| BG | prefix | letters | województwo bydgoskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| BD | prefix | letters | województwo bydgoskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| BC | prefix | letters | województwo bydgoskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| CH | prefix | letters | województwo chełmskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| CM | prefix | letters | województwo chełmskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| CU | prefix | letters | województwo chełmskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| CI | prefix | letters | województwo ciechanowskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| CN | prefix | letters | województwo ciechanowskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| CA | prefix | letters | województwo ciechanowskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| CZ | prefix | letters | województwo częstochowskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| CE | prefix | letters | województwo częstochowskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| EL | prefix | letters | województwo elbląskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| EG | prefix | letters | województwo elbląskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| GD | prefix | letters | województwo gdańskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| GK | prefix | letters | województwo gdańskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| GA | prefix | letters | województwo gdańskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| GN | prefix | letters | województwo gdańskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| GO | prefix | letters | województwo gorzowskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| GW | prefix | letters | województwo gorzowskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| JG | prefix | letters | województwo jeleniogórskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| JE | prefix | letters | województwo jeleniogórskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| JA | prefix | letters | województwo jeleniogórskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| KL | prefix | letters | województwo kaliskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| KZ | prefix | letters | województwo kaliskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| KP | prefix | letters | województwo kaliskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| KA | prefix | letters | województwo katowickie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| KT | prefix | letters | województwo katowickie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| KB | prefix | letters | województwo katowickie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| KC | prefix | letters | województwo katowickie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| KD | prefix | letters | województwo katowickie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| KX | prefix | letters | województwo katowickie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| KI | prefix | letters | województwo kieleckie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| KE | prefix | letters | województwo kieleckie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| KJ | prefix | letters | województwo kieleckie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| KN | prefix | letters | województwo konińskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| KM | prefix | letters | województwo konińskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| KO | prefix | letters | województwo koszalińskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| KG | prefix | letters | województwo koszalińskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| KR | prefix | letters | województwo krakowskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| KK | prefix | letters | województwo krakowskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| KW | prefix | letters | województwo krakowskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| KV | prefix | letters | województwo krakowskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| KS | prefix | letters | województwo krośnieńskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| KU | prefix | letters | województwo krośnieńskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| KH | prefix | letters | województwo krośnieńskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| LG | prefix | letters | województwo legnickie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| LC | prefix | letters | województwo legnickie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| LI | prefix | letters | województwo legnickie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| LE | prefix | letters | województwo leszczyńskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| LS | prefix | letters | województwo leszczyńskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| LN | prefix | letters | województwo leszczyńskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| LU | prefix | letters | województwo lubelskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| LL | prefix | letters | województwo lubelskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| LB | prefix | letters | województwo lubelskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| LO | prefix | letters | województwo łomżyńskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| LM | prefix | letters | województwo łomżyńskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| LA | prefix | letters | województwo łomżyńskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| LD | prefix | letters | województwo łódzkie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| LZ | prefix | letters | województwo łódzkie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| LF | prefix | letters | województwo łódzkie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| LW | prefix | letters | województwo łódzkie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| NS | prefix | letters | województwo nowosądeckie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| NO | prefix | letters | województwo nowosądeckie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| NA | prefix | letters | województwo nowosądeckie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| OL | prefix | letters | województwo olsztyńskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| ON | prefix | letters | województwo olsztyńskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| OT | prefix | letters | województwo olsztyńskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| OP | prefix | letters | województwo opolskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| OE | prefix | letters | województwo opolskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| OD | prefix | letters | województwo opolskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| OS | prefix | letters | województwo ostrołęckie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| OK | prefix | letters | województwo ostrołęckie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| PI | prefix | letters | województwo pilskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| PA | prefix | letters | województwo pilskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| PY | prefix | letters | województwo pilskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| PT | prefix | letters | województwo piotrkowskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| PK | prefix | letters | województwo piotrkowskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| PU | prefix | letters | województwo piotrkowskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| PL | prefix | letters | województwo płockie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| PC | prefix | letters | województwo płockie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| PB | prefix | letters | województwo płockie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| PO | prefix | letters | województwo poznańskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| PN | prefix | letters | województwo poznańskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| PZ | prefix | letters | województwo poznańskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| PW | prefix | letters | województwo poznańskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| PR | prefix | letters | województwo przemyskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| PM | prefix | letters | województwo przemyskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| RA | prefix | letters | województwo radomskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| RO | prefix | letters | województwo radomskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| RD | prefix | letters | województwo radomskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| RZ | prefix | letters | województwo rzeszowskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| RE | prefix | letters | województwo rzeszowskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| RW | prefix | letters | województwo rzeszowskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| SE | prefix | letters | województwo siedleckie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| SD | prefix | letters | województwo siedleckie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| ST | prefix | letters | województwo siedleckie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| SI | prefix | letters | województwo sieradzkie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| SA | prefix | letters | województwo sieradzkie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| SK | prefix | letters | województwo skierniewickie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| SN | prefix | letters | województwo skierniewickie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| SL | prefix | letters | województwo słupskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| SP | prefix | letters | województwo słupskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| SG | prefix | letters | województwo słupskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| SU | prefix | letters | województwo suwalskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| SW | prefix | letters | województwo suwalskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| SZ | prefix | letters | województwo szczecińskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| SC | prefix | letters | województwo szczecińskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| SM | prefix | letters | województwo szczecińskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| TG | prefix | letters | województwo tarnobrzeskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| TB | prefix | letters | województwo tarnobrzeskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| TA | prefix | letters | województwo tarnowskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| TN | prefix | letters | województwo tarnowskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| TO | prefix | letters | województwo toruńskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| TU | prefix | letters | województwo toruńskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| TY | prefix | letters | województwo toruńskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| WB | prefix | letters | województwo wałbrzyskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| WY | prefix | letters | województwo wałbrzyskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| WH | prefix | letters | województwo wałbrzyskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| WA | prefix | letters | województwo warszawskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| WS | prefix | letters | województwo warszawskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| WI | prefix | letters | województwo warszawskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| WU | prefix | letters | województwo warszawskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| WG | prefix | letters | województwo warszawskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| WF | prefix | letters | województwo warszawskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| WX | prefix | letters | województwo warszawskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| WZ | prefix | letters | województwo warszawskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| WT | prefix | letters | województwo warszawskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| WP | prefix | letters | województwo warszawskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| WL | prefix | letters | województwo włocławskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| WK | prefix | letters | województwo włocławskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| WE | prefix | letters | województwo włocławskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| WR | prefix | letters | województwo wrocławskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| WO | prefix | letters | województwo wrocławskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| WC | prefix | letters | województwo wrocławskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| WW | prefix | letters | województwo wrocławskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| ZA | prefix | letters | województwo zamojskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| ZM | prefix | letters | województwo zamojskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| ZG | prefix | letters | województwo zielonogórskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| ZE | prefix | letters | województwo zielonogórskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
| ZN | prefix | letters | województwo zielonogórskie | Polen | non | Historique 1976-2000 (tableau noir, toujours valide): deux premières lettres de trois lettres |
