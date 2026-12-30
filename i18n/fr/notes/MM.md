# Myanmar (MM)

## Système actuel
L'immatriculation relève du Road Transport Administration Department. Depuis le 1er juillet 2021, la ligne supérieure comporte un code régional à trois lettres, un trait d'union et le numéro du township, par exemple YGN-38. En dessous figurent le numéro de série et la désignation du véhicule. Les codes régionaux en caractères latins sont en vigueur depuis septembre 2013 ; de 2013 à 2021, sans numéro de township. Il existe 15 codes régionaux : sept régions, sept États et Naypyidaw.

## Jeu de données
- 15 codes régionaux, `position: prefix`, `code_type: letters`.
- 330 codes de township, plages selon Wikipédia et les listes de townships : AYY 1–26, BGO 1–28, CHN 1–9, KYH 1–7, KCN 1–18, KYN 1–7, MGY 1–25, MDY 1–28, MON 1–10, NPW 1–8, RKE 1–17, SGG 1–37, SHN 1–55, TNI 1–10, YGN 1–45. `position: prefix`, `code_type: alphanumeric`.
- `parent_region` des codes régionaux est « Myanmar » ; pour les codes de township, c'est la région ou l'État.
- Naypyidaw : NPW. OpenVan mentionne également NPT ; Wikipédia, globallicenseplates et les listes de townships utilisent NPW.

## Corrections apportées aux listes
- BGO a parfois été imprimé BG0 dans les listes de townships. La forme retenue est BGO.
- MGY-16 Salin : les deux listes impriment MGY-15 ; le numéro d'ordre est 16 et le code suivant est MGY-17.
- AYY-23 Myanaung : les deux listes impriment AYY32 ; le numéro d'ordre est 23 et les codes voisins sont AYY-22 et AYY-24.
- SHN-4 figure dans la liste sous la forme ခင်ချို. City Population mentionne le township de Nawnghkio avec နောင်ချို. L'assimilation des deux n'est pas attestée ; `region_name` reprend le code.

## Non enregistré
- Diplomates (CD), Nations unies (UN), autres organisations internationales (IO), séries religieuses RLG et corbillards HSE.
- Plaques du Wa State, qui commencent par W et ont leur propre design.
- Lettres de série et couleurs de la catégorie de véhicule.

## Lacunes
- 1999–2013 : plaques en écriture birmane. Selon OpenVan, le nom de la région figurait sur la plaque. Aucune liste complète des caractères utilisés sur les plaques de l'époque n'a été trouvée.
- La liste des townships du 1er juillet 2021 se présente, d'après son intitulé, comme une proposition. Les exemples de Wikipédia et la liste du 12 février 2023 concordent pour les autres régions. La liste de 2023 omet Shan et Tanintharyi ; pour ceux-ci, seule la liste de 2021 est disponible.
- YGN-6 Hlaingthaya : divisé en East et West depuis 2020. Les listes de plaques et le site du gouvernement de Yangon donnent le nom non divisé. Il n'y a pas de codes de plaque distincts.
- YGN-37 Seikkan : Wikipédia mentionne sa dissolution en 2020. Les listes de plaques et le site du gouvernement de Yangon donnent toujours le nom.
- Dans la liste des plaques, certains noms de townships s'écartent de la graphie administrative ; les écarts figurent dans `notes`.
