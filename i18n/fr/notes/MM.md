# Myanmar (Birmanie) (MM)

## Système actuel
Agrément de la Direction de l'Administration des Transports Routiers. Depuis le 1er juillet 2021, la ligne supérieure comprend un code de région à trois lettres, un trait d'union et le numéro de canton, par exemple YGN-38, suivis du numéro de série et de la désignation du véhicule. Les codes des régions latines sont valables depuis septembre 2013 ; de 2013 à 2021 sans numéro de commune. Il existe 15 codes de région : sept régions, sept États et Naypyidaw.

## Jeu de données
- 15 codes régionaux, `position: prefix`, `code_type: letters`.
- 330 codes de cantons (townships), plages selon Wikipédia et les listes de cantons : AYY 1–26, BGO 1–28, CHN 1–9, KYH 1–7, KCN 1–18, KYN 1–7, MGY 1–25, MDY 1–28, MON 1–10, NPW 1–8, RKE 1–17, SGG 1–37, SHN 1–55, TNI 1–10, YGN 1–45. `position: prefix`, `code_type: alphanumeric`.
- `parent_region` des codes de région est « Myanmar » ; pour les codes de canton, la région ou l'état.
- Naypyidaw : NPW. OpenVan nomme également NPT ; Wikipédia, les plaques d'immatriculation mondiales et les listes de cantons utilisent NPW.

## Corrections de la liste
- BGO a été imprimé dans les listes de cantons en partie sous le nom de BG0.
- MGY-16 Salin : les deux listes impriment MGY-15 ; le numéro atomique est 16, le code le plus proche MGY-17.
- AYY-23 Myanaung : les deux listes impriment AYY32 ; le numéro atomique est 23, les voisins sont AYY-22 et AYY-24.
- SHN-4 figure dans la liste sous la forme ခင်ချို. City Population nomme le canton Nawnghkio avec နောင်ချို. L'équivalence n'est pas attestée ; `region_name` reprend le code.

## Non enregistré
- Diplomates (CD), ONU, IO, séries religieuses RLG et corbillards HSE.
- Plaques Wa-State commençant par W et ayant leur propre design.
- lettres de série et couleurs de la classe du véhicule.

## Lacunes
- 1999–2013 : plaques en écriture birmane. OpenVan indique que le nom de la région figurait sur la plaque. Aucune liste complète des caractères utilisés sur les plaques de l'époque n'a été trouvée.
- La liste des cantons du 1.7.2021 porte le titre de proposition. Les exemples de Wikipédia et la liste du 12.2.2023 concordent pour les autres régions. La liste de 2023 omet Shan et Tanintharyi ; pour celles-ci, seule la liste de 2021 existe.
- YGN-6 Hlaingthaya : divisé en Est et Ouest depuis 2020. Les listes de plaques et le site du gouvernement de Yangon portent le nom indivis.
- YGN-37 Seikkan : Wikipédia appelle la résolution 2020, et les listes de plaques et le site du gouvernement de Yangon continuent le nom.
- Certains noms de cantons diffèrent de l'orthographe administrative de la liste des plaques ; les écarts sont en `notes`.
