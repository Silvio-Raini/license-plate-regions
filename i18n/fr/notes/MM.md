# Myanmar (Birmanie) (MM)

## Système actuel
Agrément de la Direction de l'Administration des Transports Routiers. Depuis le 1er juillet 2021, la ligne supérieure comprend un code de région à trois lettres, un trait d'union et le numéro de canton, par exemple YGN-38, suivis du numéro de série et de la désignation du véhicule. Les codes des régions latines sont valables depuis septembre 2013 ; de 2013 à 2021 sans numéro de commune. Il existe 15 codes de région : sept régions, sept États et Naypyidaw.

## Jeu de données
- 15 codes régionaux, `position: prefix`, `code_type: letters`.
- BYG 1-26, BGO 1-28, CHN 1-9, KYH 1-7, KCN 1-18, KN 1-7, MGY 1-25, MDY 1-28, MON 1-10, NPW 1-8, RKE 1-17, SGG 1-37, SHN 1-55, TNI 1-10, YGN 1-45. `position: prefix`, `code_type: alphanumeric`.
- `parent_region` des codes de région est « Myanmar » ; pour les codes de canton, la région ou l'état.
- Naypyidaw : NPW. OpenVan nomme également NPT ; Wikipédia, les plaques d'immatriculation mondiales et les listes de cantons utilisent NPW.

## Résultats ## Liste des corrections
- BGO a été imprimé dans les listes de cantons en partie sous le nom de BG0.
- MGY-16 Salin : les deux listes impriment MGY-15 ; le numéro atomique est 16, le code le plus proche MGY-17.
- AYY-23 Myanaung : les deux listes impriment AYY32 ; le numéro atomique est 23, les voisins sont AYY-22 et AYY-24.
- SHN-4 est répertorié comme ခင်ချို. La population de la ville fait référence au canton de Nawnghkio comme နောင�<0x 80>�ချို. L'équivalence n'est pas prouvée ; `region_name` répète le code.

## Non enregistré
- Diplomates (CD), ONU, IO, séries religieuses RLG et corbillards HSE.
- Panneaux Wa-State commençant par W et ayant leur propre design.
- lettres de série et couleurs de la classe du véhicule.

## Lacunes
- Découverte - 1999-2013 : Signes en écriture birmane. OpenVan dit que le nom de la région figurait sur le panneau.
- La liste de canton datée du 1er juillet 2021 est intitulée comme une proposition ; les exemples Wikipédia et la liste du 12 mars 20023 sont les mêmes pour les autres régions ; la liste 2023 omet Shan et Tanintharyi ; il n'y a que la liste 2021.
- YGN-6 Hlaingthaya : divisé en Est et Ouest depuis 2020. Les listes de panneaux et le site du gouvernement de Yangon portent le nom indivis.
- YGN-37 Seikkan : Wikipédia appelle la résolution 2020, et les listes de panneaux et le site du gouvernement de Yangon continuent le nom.
- Certains noms de cantons diffèrent de l'orthographe administrative de la liste des panneaux ; les écarts sont en `notes`.
