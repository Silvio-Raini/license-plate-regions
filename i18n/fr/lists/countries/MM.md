# Myanmar (MM)

- Continent : Asie
- Entrées : 345 (345 actives, 0 inactive)
- Données : [`MM.json`](../../data/countries/MM.json)
- Notes : [`MM.md`](../../notes/MM.md)
- Sources : [`MM.md`](../../sources/MM.md)

## Informations complémentaires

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

## Sources

# Sources MM

- https://en.wikipedia.org/wiki/Vehicle_registration_plates_of_Myanmar
- https://globallicenseplates.com/en/countries/myanmar/region-codes/
- https://www.automobiledirectory.com.mm/article/car-number-plate-by-township.html
- https://achawlaymyar.com/archives/85513
- https://www.citypopulation.de/en/myanmar/mun/admin/
- https://openvan.camp/en/license-plates/myanmar
- https://www.yangon.gov.mm/township-list/
- https://en.wikipedia.org/wiki/Seikkan_Township
- https://en.wikipedia.org/wiki/Hlaingthaya_East_Township
- https://en.wikipedia.org/wiki/Nawnghkio_Township

## Codes d'immatriculation

| Code | Position | Type | Région | Région de rattachement | Actif | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| AYY | prefix | letters | Ayeyarwady | Myanmar | oui | Code régional à trois lettres sur la ligne supérieure. En écriture latine depuis septembre 2013 ; suivi du numéro du township depuis le 1er juillet 2021. |
| BGO | prefix | letters | Bago | Myanmar | oui | Code régional à trois lettres sur la ligne supérieure. En écriture latine depuis septembre 2013 ; suivi du numéro du township depuis le 1er juillet 2021. |
| CHN | prefix | letters | Chin | Myanmar | oui | Code régional à trois lettres sur la ligne supérieure. En écriture latine depuis septembre 2013 ; suivi du numéro du township depuis le 1er juillet 2021. |
| KYH | prefix | letters | Kayah | Myanmar | oui | Code régional à trois lettres sur la ligne supérieure. En écriture latine depuis septembre 2013 ; suivi du numéro du township depuis le 1er juillet 2021. |
| KCN | prefix | letters | Kachin | Myanmar | oui | Code régional à trois lettres sur la ligne supérieure. En écriture latine depuis septembre 2013 ; suivi du numéro du township depuis le 1er juillet 2021. |
| KYN | prefix | letters | Kayin | Myanmar | oui | Code régional à trois lettres sur la ligne supérieure. En écriture latine depuis septembre 2013 ; suivi du numéro du township depuis le 1er juillet 2021. |
| MGY | prefix | letters | Magway | Myanmar | oui | Code régional à trois lettres sur la ligne supérieure. En écriture latine depuis septembre 2013 ; suivi du numéro du township depuis le 1er juillet 2021. |
| MDY | prefix | letters | Mandalay | Myanmar | oui | Code régional à trois lettres sur la ligne supérieure. En écriture latine depuis septembre 2013 ; suivi du numéro du township depuis le 1er juillet 2021. |
| MON | prefix | letters | Mon | Myanmar | oui | Code régional à trois lettres sur la ligne supérieure. En écriture latine depuis septembre 2013 ; suivi du numéro du township depuis le 1er juillet 2021. |
| NPW | prefix | letters | Naypyidaw | Myanmar | oui | Code régional à trois lettres sur la ligne supérieure. En écriture latine depuis septembre 2013 ; suivi du numéro du township depuis le 1er juillet 2021. |
| RKE | prefix | letters | Rakhine | Myanmar | oui | Code régional à trois lettres sur la ligne supérieure. En écriture latine depuis septembre 2013 ; suivi du numéro du township depuis le 1er juillet 2021. |
| SGG | prefix | letters | Sagaing | Myanmar | oui | Code régional à trois lettres sur la ligne supérieure. En écriture latine depuis septembre 2013 ; suivi du numéro du township depuis le 1er juillet 2021. |
| SHN | prefix | letters | Shan | Myanmar | oui | Code régional à trois lettres sur la ligne supérieure. En écriture latine depuis septembre 2013 ; suivi du numéro du township depuis le 1er juillet 2021. |
| TNI | prefix | letters | Tanintharyi | Myanmar | oui | Code régional à trois lettres sur la ligne supérieure. En écriture latine depuis septembre 2013 ; suivi du numéro du township depuis le 1er juillet 2021. |
| YGN | prefix | letters | Yangon | Myanmar | oui | Code régional à trois lettres sur la ligne supérieure. En écriture latine depuis septembre 2013 ; suivi du numéro du township depuis le 1er juillet 2021. |
| KCN-1 | prefix | alphanumeric | Kawnglanghpu | État Kachin | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ခေါင်လန်ဖူး. |
| KCN-2 | prefix | alphanumeric | Sumprabum | État Kachin | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဆွမ်ပရာဘွမ်. |
| KCN-3 | prefix | alphanumeric | Nogmung | État Kachin | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : နောင်မွန်း. |
| KCN-4 | prefix | alphanumeric | Putao | État Kachin | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ပူတာအို. |
| KCN-5 | prefix | alphanumeric | Machanbaw | État Kachin | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မချမ်းဘော. |
| KCN-6 | prefix | alphanumeric | Bhamo | État Kachin | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဗန်းမော်. |
| KCN-7 | prefix | alphanumeric | Mansi | État Kachin | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မံစီ. |
| KCN-8 | prefix | alphanumeric | Momauk | État Kachin | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မိုးမောက်. |
| KCN-9 | prefix | alphanumeric | Shwegu | État Kachin | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ရွှေကူ. |
| KCN-10 | prefix | alphanumeric | Hpakant | État Kachin | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဖားကန့်. |
| KCN-11 | prefix | alphanumeric | Mogaung | État Kachin | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မိုးကောင်း. |
| KCN-12 | prefix | alphanumeric | Mohnyin | État Kachin | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မိုးညှင်း. |
| KCN-13 | prefix | alphanumeric | Chipwi | État Kachin | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ချီဖွေ. |
| KCN-14 | prefix | alphanumeric | Hsawlaw | État Kachin | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဆော့လော်. |
| KCN-15 | prefix | alphanumeric | Tanai | État Kachin | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : တနိုင်း. |
| KCN-16 | prefix | alphanumeric | Myitkyina | État Kachin | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မြစ်ကြီးနား. |
| KCN-17 | prefix | alphanumeric | Waingmaw | État Kachin | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဝိုင်းမော်. |
| KCN-18 | prefix | alphanumeric | Injangyang | État Kachin | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : အင်ဂျန်းယန်. |
| KYH-1 | prefix | alphanumeric | Hpasawng | État de Kayah | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဖားဆောင်း. |
| KYH-2 | prefix | alphanumeric | Bawlakhe | État de Kayah | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဘောလခဲ့. Forme dans la liste : ဘောလခဲ့ ; nom administratif : ဘောလခဲ. |
| KYH-3 | prefix | alphanumeric | Mese | État de Kayah | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မယ်စဲ. |
| KYH-4 | prefix | alphanumeric | Demoso | État de Kayah | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဒီးမော့ဆို. |
| KYH-5 | prefix | alphanumeric | Hpruso | État de Kayah | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဖရူဆို. |
| KYH-6 | prefix | alphanumeric | Shadaw | État de Kayah | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ရှားတော. |
| KYH-7 | prefix | alphanumeric | Loikaw | État de Kayah | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : လွိုင်ကော်. |
| KYN-1 | prefix | alphanumeric | Kawkareik | État Karen | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကော့ကရိတ်. |
| KYN-2 | prefix | alphanumeric | Kyainseikgyi | État Karen | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကြာအင်းဆိပ်ကြီး. |
| KYN-3 | prefix | alphanumeric | Hpapun | État Karen | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဖာပွန်. |
| KYN-4 | prefix | alphanumeric | Hpa-An | État Karen | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဘားအံ. |
| KYN-5 | prefix | alphanumeric | Hlaingbwe | État Karen | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : လှိုင်းဘွဲ့. |
| KYN-6 | prefix | alphanumeric | Thandaunggyi | État Karen | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : သံတောင်ကြီး. |
| KYN-7 | prefix | alphanumeric | Myawaddy | État Karen | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မြဝတီ. |
| CHN-1 | prefix | alphanumeric | Tedim | État Chin | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : တီးတိန်. |
| CHN-2 | prefix | alphanumeric | Tonzang | État Chin | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : တွန်းဇန်. |
| CHN-3 | prefix | alphanumeric | Falam | État Chin | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဖလမ်း. |
| CHN-4 | prefix | alphanumeric | Kanpetlet | État Chin | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကန်ပက်လက်. |
| CHN-5 | prefix | alphanumeric | Paletwa | État Chin | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ပလက်ဝ. |
| CHN-6 | prefix | alphanumeric | Matupi | État Chin | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မတူပီ. |
| CHN-7 | prefix | alphanumeric | Mindat | État Chin | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မင်းတပ်. |
| CHN-8 | prefix | alphanumeric | Thantlang | État Chin | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ထန်တလန်. |
| CHN-9 | prefix | alphanumeric | Hakha | État Chin | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဟားခါး. |
| SGG-1 | prefix | alphanumeric | Kale | Région de Sagaing | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကလေး. |
| SGG-2 | prefix | alphanumeric | Kalewa | Région de Sagaing | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကလေးဝ. |
| SGG-3 | prefix | alphanumeric | Mingin | Région de Sagaing | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မင်းကင်း. |
| SGG-4 | prefix | alphanumeric | Katha | Région de Sagaing | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကသာ. |
| SGG-5 | prefix | alphanumeric | Kawlin | Région de Sagaing | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကောလင်း. |
| SGG-6 | prefix | alphanumeric | Tigyaing | Région de Sagaing | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ထီးချိုင့်. |
| SGG-7 | prefix | alphanumeric | Pinlebu | Région de Sagaing | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ပင်လည်ဘူး. |
| SGG-8 | prefix | alphanumeric | Banmauk | Région de Sagaing | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဗန်းမောက်. |
| SGG-9 | prefix | alphanumeric | Wuntho | Région de Sagaing | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဝန်းသို. |
| SGG-10 | prefix | alphanumeric | Indaw | Région de Sagaing | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : အင်းတော်. |
| SGG-11 | prefix | alphanumeric | Kanbalu | Région de Sagaing | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကန့်ဘလူ. |
| SGG-12 | prefix | alphanumeric | Kyunhla | Région de Sagaing | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကျွန်းလှ. |
| SGG-13 | prefix | alphanumeric | Taze | Région de Sagaing | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : တန့်ဆည်. |
| SGG-14 | prefix | alphanumeric | Ye-U | Région de Sagaing | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ရေဦး. |
| SGG-15 | prefix | alphanumeric | Hkamti | Région de Sagaing | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ခန္တီး. |
| SGG-16 | prefix | alphanumeric | Nanyun | Région de Sagaing | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : နန်းယွန်း. |
| SGG-17 | prefix | alphanumeric | Lahe | Région de Sagaing | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : လဟယ်. |
| SGG-18 | prefix | alphanumeric | Leshi | Région de Sagaing | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : လေရှီး. |
| SGG-19 | prefix | alphanumeric | Homalin | Région de Sagaing | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဟုမ္မလင်း. |
| SGG-20 | prefix | alphanumeric | Sagaing | Région de Sagaing | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : စစ်ကိုင်း. |
| SGG-21 | prefix | alphanumeric | Myinmu | Région de Sagaing | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မြင်းမူ. |
| SGG-22 | prefix | alphanumeric | Myaung | Région de Sagaing | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မြောင်. |
| SGG-23 | prefix | alphanumeric | Tamu | Région de Sagaing | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : တမူး. |
| SGG-24 | prefix | alphanumeric | Paungbyin | Région de Sagaing | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဖောင်းပြင်. |
| SGG-25 | prefix | alphanumeric | Mawlaik | Région de Sagaing | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မော်လိုက်. |
| SGG-26 | prefix | alphanumeric | Chaung-U | Région de Sagaing | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ချောင်းဦး. |
| SGG-27 | prefix | alphanumeric | Budalin | Région de Sagaing | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဘုတလင်. |
| SGG-28 | prefix | alphanumeric | Monywa | Région de Sagaing | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မုံရွာ. |
| SGG-29 | prefix | alphanumeric | Ayadaw | Région de Sagaing | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : အရာတော်. |
| SGG-30 | prefix | alphanumeric | Kani | Région de Sagaing | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကနီ. |
| SGG-31 | prefix | alphanumeric | Salingyi | Région de Sagaing | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဆားလင်းကြီး. |
| SGG-32 | prefix | alphanumeric | Pale | Région de Sagaing | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ပုလဲ. |
| SGG-33 | prefix | alphanumeric | Yinmabin | Région de Sagaing | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ယင်းမာပင်. |
| SGG-34 | prefix | alphanumeric | Khin-U | Région de Sagaing | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ခင်ဦး. |
| SGG-35 | prefix | alphanumeric | Tabayin | Région de Sagaing | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဒီပဲယင်း. |
| SGG-36 | prefix | alphanumeric | Shwebo | Région de Sagaing | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ရွှေဘို. |
| SGG-37 | prefix | alphanumeric | Wetlet | Région de Sagaing | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဝက်လက်. |
| TNI-1 | prefix | alphanumeric | Kawthaung | Région de Tanintharyi | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကော့သောင်း. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| TNI-2 | prefix | alphanumeric | Bokpyin | Région de Tanintharyi | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဘုတ်ပြင်း. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| TNI-3 | prefix | alphanumeric | Dawei | Région de Tanintharyi | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ထားဝယ်. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| TNI-4 | prefix | alphanumeric | Yebyu | Région de Tanintharyi | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ရေဖြူ. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| TNI-5 | prefix | alphanumeric | Launglon | Région de Tanintharyi | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : လောင်းလုံး. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| TNI-6 | prefix | alphanumeric | Thayetchaung | Région de Tanintharyi | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : သရက်ချောင်း. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| TNI-7 | prefix | alphanumeric | Kyunsu | Région de Tanintharyi | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကျွန်းစု. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| TNI-8 | prefix | alphanumeric | Tanintharyi | Région de Tanintharyi | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : တနင်္သာရီ. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| TNI-9 | prefix | alphanumeric | Palaw | Région de Tanintharyi | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ပုလော. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| TNI-10 | prefix | alphanumeric | Myeik | Région de Tanintharyi | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မြိတ်. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| BGO-1 | prefix | alphanumeric | Kyaukkyi | Région de Bago | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကျောက်ကြီး. |
| BGO-2 | prefix | alphanumeric | Taungoo | Région de Bago | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : တောင်ငူ. |
| BGO-3 | prefix | alphanumeric | Htantabin | Région de Bago | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ထန်းတပင်. |
| BGO-4 | prefix | alphanumeric | Pyu | Région de Bago | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဖြူး. |
| BGO-5 | prefix | alphanumeric | Yedashe | Région de Bago | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ရေတာရှည်. |
| BGO-6 | prefix | alphanumeric | Oktwin | Région de Bago | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : အုတ်တွင်း. |
| BGO-7 | prefix | alphanumeric | Kawa | Région de Bago | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကဝ. |
| BGO-8 | prefix | alphanumeric | Kyauktaga | Région de Bago | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကျောက်တံခါး. |
| BGO-9 | prefix | alphanumeric | Nyaunglebin | Région de Bago | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ညောင်လေးပင်. |
| BGO-10 | prefix | alphanumeric | Daik-U | Région de Bago | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဒိုက်ဦး. |
| BGO-11 | prefix | alphanumeric | Bago | Région de Bago | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ပဲခူး. |
| BGO-12 | prefix | alphanumeric | Shwegyin | Région de Bago | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ရွှေကျင်. |
| BGO-13 | prefix | alphanumeric | Waw | Région de Bago | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဝေါ. |
| BGO-14 | prefix | alphanumeric | Thanatpin | Région de Bago | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : သနပ်ပင်. |
| BGO-15 | prefix | alphanumeric | Paukkhaung | Région de Bago | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ပေါက်ခေါင်း. |
| BGO-16 | prefix | alphanumeric | Paungde | Région de Bago | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ပေါင်းတည်. |
| BGO-17 | prefix | alphanumeric | Padaung | Région de Bago | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ပန်းတောင်း. |
| BGO-18 | prefix | alphanumeric | Pyay | Région de Bago | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ပြည်. |
| BGO-19 | prefix | alphanumeric | Shwedaung | Région de Bago | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ရွှေတောင်. |
| BGO-20 | prefix | alphanumeric | Thegon | Région de Bago | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : သဲကုန်း. |
| BGO-21 | prefix | alphanumeric | Gyobingauk | Région de Bago | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကြို့ပင်ကောက်. |
| BGO-22 | prefix | alphanumeric | Zigon | Région de Bago | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဇီးကုန်း. |
| BGO-23 | prefix | alphanumeric | Nattalin | Région de Bago | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : နတ်တလင်း. |
| BGO-24 | prefix | alphanumeric | Monyo | Région de Bago | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မိုးညို. |
| BGO-25 | prefix | alphanumeric | Minhla | Région de Bago | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မင်းလှ. |
| BGO-26 | prefix | alphanumeric | Letpadan | Région de Bago | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : လက်ပံတန်း. |
| BGO-27 | prefix | alphanumeric | Thayarwady | Région de Bago | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : သာယာဝတီ. |
| BGO-28 | prefix | alphanumeric | Okpho | Région de Bago | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : အုတ်ဖို. |
| MGY-1 | prefix | alphanumeric | Gangaw | Région de Magway | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဂန့်ဂေါ. |
| MGY-2 | prefix | alphanumeric | Saw | Région de Magway | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဆော. |
| MGY-3 | prefix | alphanumeric | Tilin | Région de Magway | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ထီးလင်း. |
| MGY-4 | prefix | alphanumeric | Seikphyu | Région de Magway | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဆိပ်ဖြူ. |
| MGY-5 | prefix | alphanumeric | Pakokku | Région de Magway | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ပခုက္ကူ. |
| MGY-6 | prefix | alphanumeric | Pauk | Région de Magway | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ပေါက်. |
| MGY-7 | prefix | alphanumeric | Myaing | Région de Magway | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မြိုင်. |
| MGY-8 | prefix | alphanumeric | Yesagyo | Région de Magway | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ရေစကြို. |
| MGY-9 | prefix | alphanumeric | Chauk | Région de Magway | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ချောက်. |
| MGY-10 | prefix | alphanumeric | Taungdwingyi | Région de Magway | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : တောင်တွင်းကြီး. |
| MGY-11 | prefix | alphanumeric | Natmauk | Région de Magway | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : နတ်မောက်. |
| MGY-12 | prefix | alphanumeric | Magway | Région de Magway | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မကွေး. |
| MGY-13 | prefix | alphanumeric | Myothit | Région de Magway | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မြို့သစ်. |
| MGY-14 | prefix | alphanumeric | Yenangyaung | Région de Magway | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ရေနံချောင်း. |
| MGY-15 | prefix | alphanumeric | Ngape | Région de Magway | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ငဖဲ. |
| MGY-16 | prefix | alphanumeric | Salin | Région de Magway | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : စလင်း. Les deux listes indiquent le numéro d'ordre 16, mais impriment le code sous la forme MGY-15 ; l'entrée suivante est MGY-17. La forme retenue est MGY-16. |
| MGY-17 | prefix | alphanumeric | Sidoktaya | Région de Magway | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : စေတုတ္ထရာ. |
| MGY-18 | prefix | alphanumeric | Pwintbyu | Région de Magway | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ပွင့်ဖြူ. |
| MGY-19 | prefix | alphanumeric | Minbu | Région de Magway | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မင်းဘူး. |
| MGY-20 | prefix | alphanumeric | Kamma | Région de Magway | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကံမ. |
| MGY-21 | prefix | alphanumeric | Sinbaungwe | Région de Magway | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဆင်ပေါင်ဝဲ. |
| MGY-22 | prefix | alphanumeric | Mindon | Région de Magway | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မင်းတုန်း. |
| MGY-23 | prefix | alphanumeric | Minhla | Région de Magway | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မင်းလှ. |
| MGY-24 | prefix | alphanumeric | Thayet | Région de Magway | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : သရက်. |
| MGY-25 | prefix | alphanumeric | Aunglan | Région de Magway | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : အောင်လံ. |
| MDY-1 | prefix | alphanumeric | Kyaukse | Région de Mandalay | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကျောက်ဆည်. |
| MDY-2 | prefix | alphanumeric | Sintgaing | Région de Mandalay | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : စဉ့်ကိုင်. |
| MDY-3 | prefix | alphanumeric | Tada-U | Région de Mandalay | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : တံတားဦး. |
| MDY-4 | prefix | alphanumeric | Myittha | Région de Mandalay | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မြစ်သား. |
| MDY-5 | prefix | alphanumeric | Kyaukpadaung | Région de Mandalay | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကျောက်ပန်းတောင်း. |
| MDY-6 | prefix | alphanumeric | Nyaung-U | Région de Mandalay | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ညောင်ဦး. |
| MDY-7 | prefix | alphanumeric | Singu | Région de Mandalay | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : စဉ့်ကူး. |
| MDY-8 | prefix | alphanumeric | Pyinoolwin | Région de Mandalay | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ပြင်ဦးလွင်. |
| MDY-9 | prefix | alphanumeric | Mogok | Région de Mandalay | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မိုးကုတ်. |
| MDY-10 | prefix | alphanumeric | Madaya | Région de Mandalay | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မတ္တရာ. |
| MDY-11 | prefix | alphanumeric | Thabeikkyin | Région de Mandalay | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : သပိတ်ကျင်း. |
| MDY-12 | prefix | alphanumeric | Chanmyathazi | Région de Mandalay | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ချမ်းမြသာစည်. |
| MDY-13 | prefix | alphanumeric | Chanayethazan | Région de Mandalay | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ချမ်းအေးသာဇံ. Forme dans la liste : ချမ်းအေးသာဇံ ; nom administratif également ချမ်းအေးသာစံ. |
| MDY-14 | prefix | alphanumeric | Pyigyidagun | Région de Mandalay | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ပြည်ကြီးတံခွန်. |
| MDY-15 | prefix | alphanumeric | Mahaaungmyay | Région de Mandalay | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မဟာအောင်မြေ. |
| MDY-16 | prefix | alphanumeric | Aungmyethazan | Région de Mandalay | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : အောင်မြေသာဇံ. Forme dans la liste : အောင်မြေသာဇံ ; nom administratif également အောင်မြေသာစံ. |
| MDY-17 | prefix | alphanumeric | Patheingyi | Région de Mandalay | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ပုသိမ်ကြီး. |
| MDY-18 | prefix | alphanumeric | Amarapura | Région de Mandalay | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : အမရပူရ. |
| MDY-19 | prefix | alphanumeric | Mahlaing | Région de Mandalay | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မလှိုင်. |
| MDY-20 | prefix | alphanumeric | Meiktila | Région de Mandalay | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မိတ္ထီလာ. |
| MDY-21 | prefix | alphanumeric | Wundwin | Région de Mandalay | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဝမ်းတွင်း. |
| MDY-22 | prefix | alphanumeric | Thazi | Région de Mandalay | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : သာစည်. |
| MDY-23 | prefix | alphanumeric | Ngazun | Région de Mandalay | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ငါန်းဇွန်. |
| MDY-24 | prefix | alphanumeric | Taungtha | Région de Mandalay | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : တောင်သာ. |
| MDY-25 | prefix | alphanumeric | Natogyi | Région de Mandalay | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : နွားထိုးကြီး. |
| MDY-26 | prefix | alphanumeric | Myingyan | Région de Mandalay | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မြင်းခြံ. |
| MDY-27 | prefix | alphanumeric | Pyawbwe | Région de Mandalay | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ပျော်ဘွယ်. |
| MDY-28 | prefix | alphanumeric | Yamethin | Région de Mandalay | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ရမည်းသင်း. |
| MON-1 | prefix | alphanumeric | Kyaikmaraw | État Môn | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကျိုက်မရော. |
| MON-2 | prefix | alphanumeric | Chaungzon | État Môn | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ချောင်းဆုံ. |
| MON-3 | prefix | alphanumeric | Mudon | État Môn | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မုဒုံ. |
| MON-4 | prefix | alphanumeric | Mawlamyine | État Môn | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မော်လမြိုင်. |
| MON-5 | prefix | alphanumeric | Ye | État Môn | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ရေး. |
| MON-6 | prefix | alphanumeric | Thanbyuzayat | État Môn | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : သံဖြူဇရပ်. |
| MON-7 | prefix | alphanumeric | Kyaikto | État Môn | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကျိုက်ထို. |
| MON-8 | prefix | alphanumeric | Paung | État Môn | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ပေါင်. |
| MON-9 | prefix | alphanumeric | Bilin | État Môn | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဘီးလင်း. |
| MON-10 | prefix | alphanumeric | Thaton | État Môn | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : သထုံ. |
| RKE-1 | prefix | alphanumeric | Kyaukpyu | État de Rakhine | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကျောက်ဖြူ. |
| RKE-2 | prefix | alphanumeric | Manaung | État de Rakhine | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မာန်အောင်. |
| RKE-3 | prefix | alphanumeric | Ramree | État de Rakhine | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ရမ်းဗြဲ. |
| RKE-4 | prefix | alphanumeric | Ann | État de Rakhine | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : အမ်း. |
| RKE-5 | prefix | alphanumeric | Sittwe | État de Rakhine | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : စစ်တွေ. |
| RKE-6 | prefix | alphanumeric | Pauktaw | État de Rakhine | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ပေါက်တော. |
| RKE-7 | prefix | alphanumeric | Ponnagyun | État de Rakhine | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ပုဏ္ဏားကျွန်း. |
| RKE-8 | prefix | alphanumeric | Rathedaung | État de Rakhine | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ရသေ့တောင်. |
| RKE-9 | prefix | alphanumeric | Buthidaung | État de Rakhine | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဘူးသီးတောင်. |
| RKE-10 | prefix | alphanumeric | Maungdaw | État de Rakhine | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မောင်တော. |
| RKE-11 | prefix | alphanumeric | Kyauktaw | État de Rakhine | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကျောက်တော်. |
| RKE-12 | prefix | alphanumeric | Minbya | État de Rakhine | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မင်းပြား. |
| RKE-13 | prefix | alphanumeric | Myebon | État de Rakhine | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မြေပုံ. |
| RKE-14 | prefix | alphanumeric | Mrauk-U | État de Rakhine | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မြောက်ဦး. |
| RKE-15 | prefix | alphanumeric | Gwa | État de Rakhine | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဂွ. |
| RKE-16 | prefix | alphanumeric | Toungup | État de Rakhine | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : တောင်ကုတ်. |
| RKE-17 | prefix | alphanumeric | Thandwe | État de Rakhine | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : သံတွဲ. |
| YGN-1 | prefix | alphanumeric | Taikkyi | Région de Yangon | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : တိုက်ကြီး. |
| YGN-2 | prefix | alphanumeric | Htantabin | Région de Yangon | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ထန်းတပင်. |
| YGN-3 | prefix | alphanumeric | Mingaladon | Région de Yangon | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မင်္ဂလာဒုံ. |
| YGN-4 | prefix | alphanumeric | Hmawbi | Région de Yangon | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မှော်ဘီ. |
| YGN-5 | prefix | alphanumeric | Shwepyithar | Région de Yangon | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ရွှေပြည်သာ. |
| YGN-6 | prefix | alphanumeric | Hlaingthaya | Région de Yangon | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : လှိုင်သာယာ. Wikipédia mentionne la division du 27 janvier 2020 ; City Population répertorie East Hlaingtharya et West Hlaingtharya. Les listes de townships de 2021 et 2023 ainsi que le site du gouvernement de Yangon donnent toujours le nom non divisé. Aucun code de plaque distinct pour East et West n'est attesté. |
| YGN-7 | prefix | alphanumeric | Hlegu | Région de Yangon | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : လှည်းကူး. |
| YGN-8 | prefix | alphanumeric | Insein | Région de Yangon | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : အင်းစိန်. |
| YGN-9 | prefix | alphanumeric | Tamwe | Région de Yangon | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : တာမွေ. |
| YGN-10 | prefix | alphanumeric | Okkalapa-Sud | Région de Yangon | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : တောင်ဥက္ကလာပ. |
| YGN-11 | prefix | alphanumeric | Dagon Seikkan Myothit | Région de Yangon | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဒဂုံမြို့သစ်(ဆိပ်ကမ်း). |
| YGN-12 | prefix | alphanumeric | Dagon Myothit-Sud | Région de Yangon | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဒဂုံမြို့သစ်(တောင်ပိုင်း). |
| YGN-13 | prefix | alphanumeric | Dagon Myothit-Nord | Région de Yangon | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဒဂုံမြို့သစ်(မြောက်ပိုင်း). |
| YGN-14 | prefix | alphanumeric | Dagon Myothit-Est | Région de Yangon | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဒဂုံမြို့သစ်(အရှေ့ပိုင်း). |
| YGN-15 | prefix | alphanumeric | Dawbon | Région de Yangon | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဒေါပုံ. |
| YGN-16 | prefix | alphanumeric | Pazundaung | Région de Yangon | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ပုဇွန်တောင်. |
| YGN-17 | prefix | alphanumeric | Botahtaung | Région de Yangon | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဗိုလ်တထောင်. |
| YGN-18 | prefix | alphanumeric | Mingala Taungnyunt | Région de Yangon | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မင်္ဂလာတောင်ညွှန့်. Forme dans la liste : မင်္ဂလာတောင်ညွှန့်. |
| YGN-19 | prefix | alphanumeric | Okkalapa-Nord | Région de Yangon | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မြောက်ဥက္ကလာပ. |
| YGN-20 | prefix | alphanumeric | Yankin | Région de Yangon | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ရန်ကင်း. |
| YGN-21 | prefix | alphanumeric | Thaketa | Région de Yangon | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : သာကေတ. |
| YGN-22 | prefix | alphanumeric | Thingangyun | Région de Yangon | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : သင်္ဃန်းကျွန်း. |
| YGN-23 | prefix | alphanumeric | Cocokyun | Région de Yangon | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကိုကိုးကျွန်း. |
| YGN-24 | prefix | alphanumeric | Kawhmu | Région de Yangon | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကော့မှူး. |
| YGN-25 | prefix | alphanumeric | Kyauktan | Région de Yangon | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကျောက်တန်း. |
| YGN-26 | prefix | alphanumeric | Kungyangon | Région de Yangon | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကွမ်းခြံကုန်း. |
| YGN-27 | prefix | alphanumeric | Kayan | Région de Yangon | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ခရမ်း. |
| YGN-28 | prefix | alphanumeric | Seikgyi Kanaungto | Région de Yangon | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဆိပ်ကြီး/ ခနောင်တို. |
| YGN-29 | prefix | alphanumeric | Twantay | Région de Yangon | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : တွံတေး. |
| YGN-30 | prefix | alphanumeric | Dala | Région de Yangon | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဒလ. |
| YGN-31 | prefix | alphanumeric | Thanlyin | Région de Yangon | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : သန်လျင်. |
| YGN-32 | prefix | alphanumeric | Thongwa | Région de Yangon | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : သုံးခွ. |
| YGN-33 | prefix | alphanumeric | Kamayut | Région de Yangon | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကမာရွတ်. |
| YGN-34 | prefix | alphanumeric | Kyauktada | Région de Yangon | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကျောက်တံတား. |
| YGN-35 | prefix | alphanumeric | Kyimyindaing | Région de Yangon | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကြည့်မြင်တိုင်. |
| YGN-36 | prefix | alphanumeric | Sanchaung | Région de Yangon | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : စမ်းချောင်း. |
| YGN-37 | prefix | alphanumeric | Seikkan | Région de Yangon | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဆိပ်ကမ်း. Wikipédia mentionne sa dissolution en février 2020 et son partage entre Botataung et Lanmadaw. Les listes de townships de 2021 et 2023 ainsi que le site du gouvernement de Yangon répertorient toujours ဆိပ်ကမ်း. Aucune attestation spécifique n'indique si YGN-37 est encore attribué. |
| YGN-38 | prefix | alphanumeric | Dagon | Région de Yangon | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဒဂုံ. |
| YGN-39 | prefix | alphanumeric | Pabedan | Région de Yangon | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ပန်းဘဲတန်း. |
| YGN-40 | prefix | alphanumeric | Bahan | Région de Yangon | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဗဟန်း. |
| YGN-41 | prefix | alphanumeric | Mayangon | Région de Yangon | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မရမ်းကုန်း. |
| YGN-42 | prefix | alphanumeric | Latha | Région de Yangon | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : လသာ. |
| YGN-43 | prefix | alphanumeric | Lanmadaw | Région de Yangon | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : လမ်းမတော်. |
| YGN-44 | prefix | alphanumeric | Hlaing | Région de Yangon | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : လှိုင်. |
| YGN-45 | prefix | alphanumeric | Ahlon | Région de Yangon | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : အလုံ. |
| SHN-1 | prefix | alphanumeric | Kyaukme | État Shan | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကျောက်မဲ. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-2 | prefix | alphanumeric | Namtu | État Shan | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : နမ္မတူ. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-3 | prefix | alphanumeric | Namhsan | État Shan | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : နမ့်ဆန်. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-4 | prefix | alphanumeric | SHN-4 | État Shan | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ခင်ချို. City Population répertorie dans le district de Kyaukme le township de Nawnghkio sous le nom နောင်ချို. Aucune source n'assimile ခင်ချို à Nawnghkio. C'est pourquoi region_name reprend le code. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-5 | prefix | alphanumeric | Mantong | État Shan | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မန်တုံ. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-6 | prefix | alphanumeric | Hsipaw | État Shan | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : သီပေါ. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-7 | prefix | alphanumeric | Kengtung | État Shan | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကျိုင်းတုံ. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-8 | prefix | alphanumeric | Mongkhet | État Shan | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မိုင်းခတ်. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-9 | prefix | alphanumeric | Mongyang | État Shan | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မိုင်းယန်း. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-10 | prefix | alphanumeric | Mongla | État Shan | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မိုင်းလား. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-11 | prefix | alphanumeric | Mongping | État Shan | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မိုင်းပျဉ်း. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-12 | prefix | alphanumeric | Tachileik | État Shan | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : တာချီလိတ်. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-13 | prefix | alphanumeric | Monghpyak | État Shan | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မိုင်းဖြတ်. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-14 | prefix | alphanumeric | Mongyawng | État Shan | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မိုင်းယောင်း. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-15 | prefix | alphanumeric | Kalaw | État Shan | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကလော. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-16 | prefix | alphanumeric | Hsihseng | État Shan | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဆီဆိုင်. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-17 | prefix | alphanumeric | Nyaungshwe | État Shan | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ညောင်ရွှေ. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-18 | prefix | alphanumeric | Taunggyi | État Shan | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : တောင်ကြီး. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-19 | prefix | alphanumeric | Pindaya | État Shan | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ပင်းတယ. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-20 | prefix | alphanumeric | Pinlaung | État Shan | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ပင်လောင်း. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-21 | prefix | alphanumeric | Pekon | État Shan | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဖယ်ခုံ. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-22 | prefix | alphanumeric | Ywangan | État Shan | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ရွာငံ. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-23 | prefix | alphanumeric | Lawksawk | État Shan | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ရပ်စောက်. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-24 | prefix | alphanumeric | Hopong | État Shan | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဟိုပုံး. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-25 | prefix | alphanumeric | Kutkai | État Shan | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကွတ်ခိုင်. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-26 | prefix | alphanumeric | Namhkan | État Shan | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : နမ့်ခမ်း. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-27 | prefix | alphanumeric | Muse | État Shan | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မူဆယ်. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-28 | prefix | alphanumeric | Mabein | État Shan | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မဘိမ်း. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-29 | prefix | alphanumeric | Mongmit | État Shan | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မိုးမိတ်. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-30 | prefix | alphanumeric | Namphan | État Shan | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : နားဖန်း. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-31 | prefix | alphanumeric | Pangsang | État Shan | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ပန်ဆန်း(ပန်ခမ်း). Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-32 | prefix | alphanumeric | Matman | État Shan | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မက်မန်း. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-33 | prefix | alphanumeric | Monghsat | État Shan | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မိုင်းဆတ်. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-34 | prefix | alphanumeric | Mongton | État Shan | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မိုင်းတုံ. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-35 | prefix | alphanumeric | Kunlong | État Shan | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကွမ်လုံ. Forme dans la liste : ကွမ်လုံ ; nom administratif : ကွမ်းလုံ. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-36 | prefix | alphanumeric | Tangyan | État Shan | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : တန့်ယန်း. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-37 | prefix | alphanumeric | Mongyai | État Shan | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မိုင်းရယ်. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-38 | prefix | alphanumeric | Lashio | État Shan | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : လားရှိုး. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-39 | prefix | alphanumeric | Hsenwi | État Shan | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : သိန္နီ. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-40 | prefix | alphanumeric | Mongnai | État Shan | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မိုးနဲ့. Forme dans la liste : မိုးနဲ့ ; nom administratif : မိုးနဲ. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-41 | prefix | alphanumeric | Mongpan | État Shan | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မိုင်းပန်. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-42 | prefix | alphanumeric | Mawkmai | État Shan | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မောက်မယ်. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-43 | prefix | alphanumeric | Langkho | État Shan | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : လင်းခေး. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-44 | prefix | alphanumeric | Konkyan | État Shan | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကုန်းကြမ်း. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-45 | prefix | alphanumeric | Laukkaing | État Shan | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : လောက်ကိုင်. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-46 | prefix | alphanumeric | Kyethi | État Shan | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကျေးသီး. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-47 | prefix | alphanumeric | Kunhing | État Shan | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကွန်ဟိန်း. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-48 | prefix | alphanumeric | Nansang | État Shan | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : နမ့်စန်. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-49 | prefix | alphanumeric | Mongkung | État Shan | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မိုင်းကိုင်. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-50 | prefix | alphanumeric | Monghsu | État Shan | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မိုင်းရှူး. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-51 | prefix | alphanumeric | Laihka | État Shan | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : လဲချား. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-52 | prefix | alphanumeric | Loilem | État Shan | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : လွိုင်လင်. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-53 | prefix | alphanumeric | Pangwaun | État Shan | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ပန်ဝိုင်. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-54 | prefix | alphanumeric | Mongmao | État Shan | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မိုင်းမော. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-55 | prefix | alphanumeric | Hopang | État Shan | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဟိုပန်. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| AYY-1 | prefix | alphanumeric | Kangyidaunt | Région d'Ayeyarwady | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကန်ကြီးထောင့်. |
| AYY-2 | prefix | alphanumeric | Kyaunggon | Région d'Ayeyarwady | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကျောင်းကုန်း. |
| AYY-3 | prefix | alphanumeric | Kyonpyaw | Région d'Ayeyarwady | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကျုံပျော်. |
| AYY-4 | prefix | alphanumeric | Ngapudaw | Région d'Ayeyarwady | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ငပုတော. |
| AYY-5 | prefix | alphanumeric | Pathein | Région d'Ayeyarwady | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ပုသိမ်. |
| AYY-6 | prefix | alphanumeric | Yegyi | Région d'Ayeyarwady | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ရေကြည်. |
| AYY-7 | prefix | alphanumeric | Thabaung | Région d'Ayeyarwady | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : သာပေါင်း. |
| AYY-8 | prefix | alphanumeric | Kyaiklat | Région d'Ayeyarwady | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကျိုက်လတ်. |
| AYY-9 | prefix | alphanumeric | Dedaye | Région d'Ayeyarwady | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဒေးဒရဲ. |
| AYY-10 | prefix | alphanumeric | Pyapon | Région d'Ayeyarwady | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဖျာပုံ. |
| AYY-11 | prefix | alphanumeric | Bogale | Région d'Ayeyarwady | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဘိုကလေး. |
| AYY-12 | prefix | alphanumeric | Nyaungdon | Région d'Ayeyarwady | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ညောင်တုန်း. |
| AYY-13 | prefix | alphanumeric | Danubyu | Région d'Ayeyarwady | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဓနုဖြူ. |
| AYY-14 | prefix | alphanumeric | Pantanaw | Région d'Ayeyarwady | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ပန်းတနော်. |
| AYY-15 | prefix | alphanumeric | Maubin | Région d'Ayeyarwady | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မအူပင်. |
| AYY-16 | prefix | alphanumeric | Myaungmya | Région d'Ayeyarwady | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မြောင်းမြ. |
| AYY-17 | prefix | alphanumeric | Wakema | Région d'Ayeyarwady | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဝါးခယ်မ. |
| AYY-18 | prefix | alphanumeric | Einme | Région d'Ayeyarwady | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : အိမ်မဲ. |
| AYY-19 | prefix | alphanumeric | Mawlamyinegyun | Région d'Ayeyarwady | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မော်လမြိုင်ကျွန်း. |
| AYY-20 | prefix | alphanumeric | Labutta | Région d'Ayeyarwady | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : လပ္ပတ္တာ. Forme dans la liste : လပ္ပတ္တာ ; la seconde liste écrit လပ်ပတ်တာ ; nom administratif : လပွတ္တာ. |
| AYY-21 | prefix | alphanumeric | Kyangin | Région d'Ayeyarwady | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကြံခင်း. |
| AYY-22 | prefix | alphanumeric | Zalun | Région d'Ayeyarwady | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဇလွန်. |
| AYY-23 | prefix | alphanumeric | Myanaung | Région d'Ayeyarwady | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မြန်အောင်. Les deux listes indiquent le numéro d'ordre 23, mais impriment le code sous la forme AYY32 ; les codes voisins sont AYY-22 et AYY-24. La forme retenue est AYY-23. |
| AYY-24 | prefix | alphanumeric | Lemyethna | Région d'Ayeyarwady | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : လေးမျက်နှာ. |
| AYY-25 | prefix | alphanumeric | Hinthada | Région d'Ayeyarwady | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဟင်္သာတ. |
| AYY-26 | prefix | alphanumeric | Ingapu | Région d'Ayeyarwady | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : အင်္ဂပူ. |
| NPW-1 | prefix | alphanumeric | Zabuthiri | Territoire de l'Union de Naypyidaw | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဇမ္ဗူသီရိ. |
| NPW-2 | prefix | alphanumeric | Detkhinathiri | Territoire de l'Union de Naypyidaw | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဒက္ခိဏသီရိ. |
| NPW-3 | prefix | alphanumeric | Pyinmana | Territoire de l'Union de Naypyidaw | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ပျဉ်းမနား. |
| NPW-4 | prefix | alphanumeric | Lewe | Territoire de l'Union de Naypyidaw | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : လယ်ဝေး. |
| NPW-5 | prefix | alphanumeric | Zeyarthiri | Territoire de l'Union de Naypyidaw | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဇေယျာသီရိ. |
| NPW-6 | prefix | alphanumeric | Tatkon | Territoire de l'Union de Naypyidaw | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : တပ်ကုန်း. |
| NPW-7 | prefix | alphanumeric | Pobbathiri | Territoire de l'Union de Naypyidaw | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ပုဗ္ဗသီရိ. |
| NPW-8 | prefix | alphanumeric | Ottarathiri | Territoire de l'Union de Naypyidaw | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဥတ္တရသီရိ. |
