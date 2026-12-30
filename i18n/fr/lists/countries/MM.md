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
- Diplomates (CD), UN, IO, séries religieuses RLG et corbillards HSE.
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
| KCN-1 | prefix | alphanumeric | Kawnglanghpu | Kachin State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ခေါင်လန်ဖူး. |
| KCN-2 | prefix | alphanumeric | Sumprabum | Kachin State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဆွမ်ပရာဘွမ်. |
| KCN-3 | prefix | alphanumeric | Nogmung | Kachin State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : နောင်မွန်း. |
| KCN-4 | prefix | alphanumeric | Putao | Kachin State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ပူတာအို. |
| KCN-5 | prefix | alphanumeric | Machanbaw | Kachin State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မချမ်းဘော. |
| KCN-6 | prefix | alphanumeric | Bhamo | Kachin State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဗန်းမော်. |
| KCN-7 | prefix | alphanumeric | Mansi | Kachin State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မံစီ. |
| KCN-8 | prefix | alphanumeric | Momauk | Kachin State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မိုးမောက်. |
| KCN-9 | prefix | alphanumeric | Shwegu | Kachin State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ရွှေကူ. |
| KCN-10 | prefix | alphanumeric | Hpakant | Kachin State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဖားကန့်. |
| KCN-11 | prefix | alphanumeric | Mogaung | Kachin State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မိုးကောင်း. |
| KCN-12 | prefix | alphanumeric | Mohnyin | Kachin State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မိုးညှင်း. |
| KCN-13 | prefix | alphanumeric | Chipwi | Kachin State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ချီဖွေ. |
| KCN-14 | prefix | alphanumeric | Hsawlaw | Kachin State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဆော့လော်. |
| KCN-15 | prefix | alphanumeric | Tanai | Kachin State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : တနိုင်း. |
| KCN-16 | prefix | alphanumeric | Myitkyina | Kachin State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မြစ်ကြီးနား. |
| KCN-17 | prefix | alphanumeric | Waingmaw | Kachin State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဝိုင်းမော်. |
| KCN-18 | prefix | alphanumeric | Injangyang | Kachin State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : အင်ဂျန်းယန်. |
| KYH-1 | prefix | alphanumeric | Hpasawng | Kayah State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဖားဆောင်း. |
| KYH-2 | prefix | alphanumeric | Bawlakhe | Kayah State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဘောလခဲ့. Forme dans la liste : ဘောလခဲ့ ; nom administratif : ဘောလခဲ. |
| KYH-3 | prefix | alphanumeric | Mese | Kayah State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မယ်စဲ. |
| KYH-4 | prefix | alphanumeric | Demoso | Kayah State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဒီးမော့ဆို. |
| KYH-5 | prefix | alphanumeric | Hpruso | Kayah State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဖရူဆို. |
| KYH-6 | prefix | alphanumeric | Shadaw | Kayah State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ရှားတော. |
| KYH-7 | prefix | alphanumeric | Loikaw | Kayah State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : လွိုင်ကော်. |
| KYN-1 | prefix | alphanumeric | Kawkareik | Kayin State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကော့ကရိတ်. |
| KYN-2 | prefix | alphanumeric | Kyainseikgyi | Kayin State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကြာအင်းဆိပ်ကြီး. |
| KYN-3 | prefix | alphanumeric | Hpapun | Kayin State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဖာပွန်. |
| KYN-4 | prefix | alphanumeric | Hpa-An | Kayin State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဘားအံ. |
| KYN-5 | prefix | alphanumeric | Hlaingbwe | Kayin State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : လှိုင်းဘွဲ့. |
| KYN-6 | prefix | alphanumeric | Thandaunggyi | Kayin State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : သံတောင်ကြီး. |
| KYN-7 | prefix | alphanumeric | Myawaddy | Kayin State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မြဝတီ. |
| CHN-1 | prefix | alphanumeric | Tedim | Chin State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : တီးတိန်. |
| CHN-2 | prefix | alphanumeric | Tonzang | Chin State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : တွန်းဇန်. |
| CHN-3 | prefix | alphanumeric | Falam | Chin State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဖလမ်း. |
| CHN-4 | prefix | alphanumeric | Kanpetlet | Chin State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကန်ပက်လက်. |
| CHN-5 | prefix | alphanumeric | Paletwa | Chin State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ပလက်ဝ. |
| CHN-6 | prefix | alphanumeric | Matupi | Chin State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မတူပီ. |
| CHN-7 | prefix | alphanumeric | Mindat | Chin State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မင်းတပ်. |
| CHN-8 | prefix | alphanumeric | Thantlang | Chin State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ထန်တလန်. |
| CHN-9 | prefix | alphanumeric | Hakha | Chin State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဟားခါး. |
| SGG-1 | prefix | alphanumeric | Kale | Sagaing Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကလေး. |
| SGG-2 | prefix | alphanumeric | Kalewa | Sagaing Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကလေးဝ. |
| SGG-3 | prefix | alphanumeric | Mingin | Sagaing Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မင်းကင်း. |
| SGG-4 | prefix | alphanumeric | Katha | Sagaing Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကသာ. |
| SGG-5 | prefix | alphanumeric | Kawlin | Sagaing Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကောလင်း. |
| SGG-6 | prefix | alphanumeric | Tigyaing | Sagaing Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ထီးချိုင့်. |
| SGG-7 | prefix | alphanumeric | Pinlebu | Sagaing Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ပင်လည်ဘူး. |
| SGG-8 | prefix | alphanumeric | Banmauk | Sagaing Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဗန်းမောက်. |
| SGG-9 | prefix | alphanumeric | Wuntho | Sagaing Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဝန်းသို. |
| SGG-10 | prefix | alphanumeric | Indaw | Sagaing Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : အင်းတော်. |
| SGG-11 | prefix | alphanumeric | Kanbalu | Sagaing Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကန့်ဘလူ. |
| SGG-12 | prefix | alphanumeric | Kyunhla | Sagaing Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကျွန်းလှ. |
| SGG-13 | prefix | alphanumeric | Taze | Sagaing Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : တန့်ဆည်. |
| SGG-14 | prefix | alphanumeric | Ye-U | Sagaing Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ရေဦး. |
| SGG-15 | prefix | alphanumeric | Hkamti | Sagaing Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ခန္တီး. |
| SGG-16 | prefix | alphanumeric | Nanyun | Sagaing Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : နန်းယွန်း. |
| SGG-17 | prefix | alphanumeric | Lahe | Sagaing Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : လဟယ်. |
| SGG-18 | prefix | alphanumeric | Leshi | Sagaing Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : လေရှီး. |
| SGG-19 | prefix | alphanumeric | Homalin | Sagaing Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဟုမ္မလင်း. |
| SGG-20 | prefix | alphanumeric | Sagaing | Sagaing Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : စစ်ကိုင်း. |
| SGG-21 | prefix | alphanumeric | Myinmu | Sagaing Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မြင်းမူ. |
| SGG-22 | prefix | alphanumeric | Myaung | Sagaing Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မြောင်. |
| SGG-23 | prefix | alphanumeric | Tamu | Sagaing Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : တမူး. |
| SGG-24 | prefix | alphanumeric | Paungbyin | Sagaing Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဖောင်းပြင်. |
| SGG-25 | prefix | alphanumeric | Mawlaik | Sagaing Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မော်လိုက်. |
| SGG-26 | prefix | alphanumeric | Chaung-U | Sagaing Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ချောင်းဦး. |
| SGG-27 | prefix | alphanumeric | Budalin | Sagaing Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဘုတလင်. |
| SGG-28 | prefix | alphanumeric | Monywa | Sagaing Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မုံရွာ. |
| SGG-29 | prefix | alphanumeric | Ayadaw | Sagaing Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : အရာတော်. |
| SGG-30 | prefix | alphanumeric | Kani | Sagaing Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကနီ. |
| SGG-31 | prefix | alphanumeric | Salingyi | Sagaing Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဆားလင်းကြီး. |
| SGG-32 | prefix | alphanumeric | Pale | Sagaing Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ပုလဲ. |
| SGG-33 | prefix | alphanumeric | Yinmabin | Sagaing Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ယင်းမာပင်. |
| SGG-34 | prefix | alphanumeric | Khin-U | Sagaing Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ခင်ဦး. |
| SGG-35 | prefix | alphanumeric | Tabayin | Sagaing Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဒီပဲယင်း. |
| SGG-36 | prefix | alphanumeric | Shwebo | Sagaing Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ရွှေဘို. |
| SGG-37 | prefix | alphanumeric | Wetlet | Sagaing Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဝက်လက်. |
| TNI-1 | prefix | alphanumeric | Kawthaung | Tanintharyi Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကော့သောင်း. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| TNI-2 | prefix | alphanumeric | Bokpyin | Tanintharyi Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဘုတ်ပြင်း. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| TNI-3 | prefix | alphanumeric | Dawei | Tanintharyi Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ထားဝယ်. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| TNI-4 | prefix | alphanumeric | Yebyu | Tanintharyi Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ရေဖြူ. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| TNI-5 | prefix | alphanumeric | Launglon | Tanintharyi Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : လောင်းလုံး. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| TNI-6 | prefix | alphanumeric | Thayetchaung | Tanintharyi Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : သရက်ချောင်း. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| TNI-7 | prefix | alphanumeric | Kyunsu | Tanintharyi Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကျွန်းစု. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| TNI-8 | prefix | alphanumeric | Tanintharyi | Tanintharyi Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : တနင်္သာရီ. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| TNI-9 | prefix | alphanumeric | Palaw | Tanintharyi Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ပုလော. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| TNI-10 | prefix | alphanumeric | Myeik | Tanintharyi Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မြိတ်. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| BGO-1 | prefix | alphanumeric | Kyaukkyi | Bago Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကျောက်ကြီး. |
| BGO-2 | prefix | alphanumeric | Taungoo | Bago Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : တောင်ငူ. |
| BGO-3 | prefix | alphanumeric | Htantabin | Bago Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ထန်းတပင်. |
| BGO-4 | prefix | alphanumeric | Pyu | Bago Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဖြူး. |
| BGO-5 | prefix | alphanumeric | Yedashe | Bago Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ရေတာရှည်. |
| BGO-6 | prefix | alphanumeric | Oktwin | Bago Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : အုတ်တွင်း. |
| BGO-7 | prefix | alphanumeric | Kawa | Bago Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကဝ. |
| BGO-8 | prefix | alphanumeric | Kyauktaga | Bago Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကျောက်တံခါး. |
| BGO-9 | prefix | alphanumeric | Nyaunglebin | Bago Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ညောင်လေးပင်. |
| BGO-10 | prefix | alphanumeric | Daik-U | Bago Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဒိုက်ဦး. |
| BGO-11 | prefix | alphanumeric | Bago | Bago Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ပဲခူး. |
| BGO-12 | prefix | alphanumeric | Shwegyin | Bago Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ရွှေကျင်. |
| BGO-13 | prefix | alphanumeric | Waw | Bago Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဝေါ. |
| BGO-14 | prefix | alphanumeric | Thanatpin | Bago Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : သနပ်ပင်. |
| BGO-15 | prefix | alphanumeric | Paukkhaung | Bago Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ပေါက်ခေါင်း. |
| BGO-16 | prefix | alphanumeric | Paungde | Bago Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ပေါင်းတည်. |
| BGO-17 | prefix | alphanumeric | Padaung | Bago Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ပန်းတောင်း. |
| BGO-18 | prefix | alphanumeric | Pyay | Bago Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ပြည်. |
| BGO-19 | prefix | alphanumeric | Shwedaung | Bago Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ရွှေတောင်. |
| BGO-20 | prefix | alphanumeric | Thegon | Bago Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : သဲကုန်း. |
| BGO-21 | prefix | alphanumeric | Gyobingauk | Bago Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကြို့ပင်ကောက်. |
| BGO-22 | prefix | alphanumeric | Zigon | Bago Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဇီးကုန်း. |
| BGO-23 | prefix | alphanumeric | Nattalin | Bago Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : နတ်တလင်း. |
| BGO-24 | prefix | alphanumeric | Monyo | Bago Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မိုးညို. |
| BGO-25 | prefix | alphanumeric | Minhla | Bago Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မင်းလှ. |
| BGO-26 | prefix | alphanumeric | Letpadan | Bago Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : လက်ပံတန်း. |
| BGO-27 | prefix | alphanumeric | Thayarwady | Bago Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : သာယာဝတီ. |
| BGO-28 | prefix | alphanumeric | Okpho | Bago Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : အုတ်ဖို. |
| MGY-1 | prefix | alphanumeric | Gangaw | Magway Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဂန့်ဂေါ. |
| MGY-2 | prefix | alphanumeric | Saw | Magway Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဆော. |
| MGY-3 | prefix | alphanumeric | Tilin | Magway Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ထီးလင်း. |
| MGY-4 | prefix | alphanumeric | Seikphyu | Magway Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဆိပ်ဖြူ. |
| MGY-5 | prefix | alphanumeric | Pakokku | Magway Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ပခုက္ကူ. |
| MGY-6 | prefix | alphanumeric | Pauk | Magway Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ပေါက်. |
| MGY-7 | prefix | alphanumeric | Myaing | Magway Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မြိုင်. |
| MGY-8 | prefix | alphanumeric | Yesagyo | Magway Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ရေစကြို. |
| MGY-9 | prefix | alphanumeric | Chauk | Magway Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ချောက်. |
| MGY-10 | prefix | alphanumeric | Taungdwingyi | Magway Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : တောင်တွင်းကြီး. |
| MGY-11 | prefix | alphanumeric | Natmauk | Magway Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : နတ်မောက်. |
| MGY-12 | prefix | alphanumeric | Magway | Magway Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မကွေး. |
| MGY-13 | prefix | alphanumeric | Myothit | Magway Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မြို့သစ်. |
| MGY-14 | prefix | alphanumeric | Yenangyaung | Magway Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ရေနံချောင်း. |
| MGY-15 | prefix | alphanumeric | Ngape | Magway Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ငဖဲ. |
| MGY-16 | prefix | alphanumeric | Salin | Magway Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : စလင်း. Les deux listes indiquent le numéro d'ordre 16, mais impriment le code sous la forme MGY-15 ; l'entrée suivante est MGY-17. La forme retenue est MGY-16. |
| MGY-17 | prefix | alphanumeric | Sidoktaya | Magway Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : စေတုတ္ထရာ. |
| MGY-18 | prefix | alphanumeric | Pwintbyu | Magway Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ပွင့်ဖြူ. |
| MGY-19 | prefix | alphanumeric | Minbu | Magway Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မင်းဘူး. |
| MGY-20 | prefix | alphanumeric | Kamma | Magway Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကံမ. |
| MGY-21 | prefix | alphanumeric | Sinbaungwe | Magway Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဆင်ပေါင်ဝဲ. |
| MGY-22 | prefix | alphanumeric | Mindon | Magway Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မင်းတုန်း. |
| MGY-23 | prefix | alphanumeric | Minhla | Magway Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မင်းလှ. |
| MGY-24 | prefix | alphanumeric | Thayet | Magway Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : သရက်. |
| MGY-25 | prefix | alphanumeric | Aunglan | Magway Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : အောင်လံ. |
| MDY-1 | prefix | alphanumeric | Kyaukse | Mandalay Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကျောက်ဆည်. |
| MDY-2 | prefix | alphanumeric | Sintgaing | Mandalay Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : စဉ့်ကိုင်. |
| MDY-3 | prefix | alphanumeric | Tada-U | Mandalay Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : တံတားဦး. |
| MDY-4 | prefix | alphanumeric | Myittha | Mandalay Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မြစ်သား. |
| MDY-5 | prefix | alphanumeric | Kyaukpadaung | Mandalay Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကျောက်ပန်းတောင်း. |
| MDY-6 | prefix | alphanumeric | Nyaung-U | Mandalay Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ညောင်ဦး. |
| MDY-7 | prefix | alphanumeric | Singu | Mandalay Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : စဉ့်ကူး. |
| MDY-8 | prefix | alphanumeric | Pyinoolwin | Mandalay Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ပြင်ဦးလွင်. |
| MDY-9 | prefix | alphanumeric | Mogok | Mandalay Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မိုးကုတ်. |
| MDY-10 | prefix | alphanumeric | Madaya | Mandalay Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မတ္တရာ. |
| MDY-11 | prefix | alphanumeric | Thabeikkyin | Mandalay Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : သပိတ်ကျင်း. |
| MDY-12 | prefix | alphanumeric | Chanmyathazi | Mandalay Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ချမ်းမြသာစည်. |
| MDY-13 | prefix | alphanumeric | Chanayethazan | Mandalay Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ချမ်းအေးသာဇံ. Forme dans la liste : ချမ်းအေးသာဇံ ; nom administratif également ချမ်းအေးသာစံ. |
| MDY-14 | prefix | alphanumeric | Pyigyidagun | Mandalay Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ပြည်ကြီးတံခွန်. |
| MDY-15 | prefix | alphanumeric | Mahaaungmyay | Mandalay Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မဟာအောင်မြေ. |
| MDY-16 | prefix | alphanumeric | Aungmyethazan | Mandalay Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : အောင်မြေသာဇံ. Forme dans la liste : အောင်မြေသာဇံ ; nom administratif également အောင်မြေသာစံ. |
| MDY-17 | prefix | alphanumeric | Patheingyi | Mandalay Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ပုသိမ်ကြီး. |
| MDY-18 | prefix | alphanumeric | Amarapura | Mandalay Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : အမရပူရ. |
| MDY-19 | prefix | alphanumeric | Mahlaing | Mandalay Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မလှိုင်. |
| MDY-20 | prefix | alphanumeric | Meiktila | Mandalay Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မိတ္ထီလာ. |
| MDY-21 | prefix | alphanumeric | Wundwin | Mandalay Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဝမ်းတွင်း. |
| MDY-22 | prefix | alphanumeric | Thazi | Mandalay Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : သာစည်. |
| MDY-23 | prefix | alphanumeric | Ngazun | Mandalay Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ငါန်းဇွန်. |
| MDY-24 | prefix | alphanumeric | Taungtha | Mandalay Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : တောင်သာ. |
| MDY-25 | prefix | alphanumeric | Natogyi | Mandalay Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : နွားထိုးကြီး. |
| MDY-26 | prefix | alphanumeric | Myingyan | Mandalay Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မြင်းခြံ. |
| MDY-27 | prefix | alphanumeric | Pyawbwe | Mandalay Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ပျော်ဘွယ်. |
| MDY-28 | prefix | alphanumeric | Yamethin | Mandalay Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ရမည်းသင်း. |
| MON-1 | prefix | alphanumeric | Kyaikmaraw | Mon State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကျိုက်မရော. |
| MON-2 | prefix | alphanumeric | Chaungzon | Mon State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ချောင်းဆုံ. |
| MON-3 | prefix | alphanumeric | Mudon | Mon State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မုဒုံ. |
| MON-4 | prefix | alphanumeric | Mawlamyine | Mon State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မော်လမြိုင်. |
| MON-5 | prefix | alphanumeric | Ye | Mon State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ရေး. |
| MON-6 | prefix | alphanumeric | Thanbyuzayat | Mon State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : သံဖြူဇရပ်. |
| MON-7 | prefix | alphanumeric | Kyaikto | Mon State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကျိုက်ထို. |
| MON-8 | prefix | alphanumeric | Paung | Mon State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ပေါင်. |
| MON-9 | prefix | alphanumeric | Bilin | Mon State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဘီးလင်း. |
| MON-10 | prefix | alphanumeric | Thaton | Mon State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : သထုံ. |
| RKE-1 | prefix | alphanumeric | Kyaukpyu | Rakhine State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကျောက်ဖြူ. |
| RKE-2 | prefix | alphanumeric | Manaung | Rakhine State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မာန်အောင်. |
| RKE-3 | prefix | alphanumeric | Ramree | Rakhine State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ရမ်းဗြဲ. |
| RKE-4 | prefix | alphanumeric | Ann | Rakhine State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : အမ်း. |
| RKE-5 | prefix | alphanumeric | Sittwe | Rakhine State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : စစ်တွေ. |
| RKE-6 | prefix | alphanumeric | Pauktaw | Rakhine State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ပေါက်တော. |
| RKE-7 | prefix | alphanumeric | Ponnagyun | Rakhine State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ပုဏ္ဏားကျွန်း. |
| RKE-8 | prefix | alphanumeric | Rathedaung | Rakhine State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ရသေ့တောင်. |
| RKE-9 | prefix | alphanumeric | Buthidaung | Rakhine State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဘူးသီးတောင်. |
| RKE-10 | prefix | alphanumeric | Maungdaw | Rakhine State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မောင်တော. |
| RKE-11 | prefix | alphanumeric | Kyauktaw | Rakhine State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကျောက်တော်. |
| RKE-12 | prefix | alphanumeric | Minbya | Rakhine State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မင်းပြား. |
| RKE-13 | prefix | alphanumeric | Myebon | Rakhine State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မြေပုံ. |
| RKE-14 | prefix | alphanumeric | Mrauk-U | Rakhine State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မြောက်ဦး. |
| RKE-15 | prefix | alphanumeric | Gwa | Rakhine State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဂွ. |
| RKE-16 | prefix | alphanumeric | Toungup | Rakhine State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : တောင်ကုတ်. |
| RKE-17 | prefix | alphanumeric | Thandwe | Rakhine State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : သံတွဲ. |
| YGN-1 | prefix | alphanumeric | Taikkyi | Yangon Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : တိုက်ကြီး. |
| YGN-2 | prefix | alphanumeric | Htantabin | Yangon Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ထန်းတပင်. |
| YGN-3 | prefix | alphanumeric | Mingaladon | Yangon Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မင်္ဂလာဒုံ. |
| YGN-4 | prefix | alphanumeric | Hmawbi | Yangon Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မှော်ဘီ. |
| YGN-5 | prefix | alphanumeric | Shwepyithar | Yangon Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ရွှေပြည်သာ. |
| YGN-6 | prefix | alphanumeric | Hlaingthaya | Yangon Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : လှိုင်သာယာ. Wikipédia mentionne la division du 27 janvier 2020 ; City Population répertorie East Hlaingtharya et West Hlaingtharya. Les listes de townships de 2021 et 2023 ainsi que le site du gouvernement de Yangon donnent toujours le nom non divisé. Aucun code de plaque distinct pour East et West n'est attesté. |
| YGN-7 | prefix | alphanumeric | Hlegu | Yangon Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : လှည်းကူး. |
| YGN-8 | prefix | alphanumeric | Insein | Yangon Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : အင်းစိန်. |
| YGN-9 | prefix | alphanumeric | Tamwe | Yangon Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : တာမွေ. |
| YGN-10 | prefix | alphanumeric | South Okkalapa | Yangon Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : တောင်ဥက္ကလာပ. |
| YGN-11 | prefix | alphanumeric | Dagon Seikkan Myothit | Yangon Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဒဂုံမြို့သစ်(ဆိပ်ကမ်း). |
| YGN-12 | prefix | alphanumeric | South Dagon Myothit | Yangon Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဒဂုံမြို့သစ်(တောင်ပိုင်း). |
| YGN-13 | prefix | alphanumeric | North Dagon Myothit | Yangon Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဒဂုံမြို့သစ်(မြောက်ပိုင်း). |
| YGN-14 | prefix | alphanumeric | East Dagon Myothit | Yangon Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဒဂုံမြို့သစ်(အရှေ့ပိုင်း). |
| YGN-15 | prefix | alphanumeric | Dawbon | Yangon Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဒေါပုံ. |
| YGN-16 | prefix | alphanumeric | Pazundaung | Yangon Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ပုဇွန်တောင်. |
| YGN-17 | prefix | alphanumeric | Botahtaung | Yangon Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဗိုလ်တထောင်. |
| YGN-18 | prefix | alphanumeric | Mingala Taungnyunt | Yangon Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မင်္ဂလာတောင်ညွှန့်. Forme dans la liste : မင်္ဂလာတောင်ညွှန့်. |
| YGN-19 | prefix | alphanumeric | North Okkalapa | Yangon Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မြောက်ဥက္ကလာပ. |
| YGN-20 | prefix | alphanumeric | Yankin | Yangon Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ရန်ကင်း. |
| YGN-21 | prefix | alphanumeric | Thaketa | Yangon Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : သာကေတ. |
| YGN-22 | prefix | alphanumeric | Thingangyun | Yangon Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : သင်္ဃန်းကျွန်း. |
| YGN-23 | prefix | alphanumeric | Cocokyun | Yangon Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကိုကိုးကျွန်း. |
| YGN-24 | prefix | alphanumeric | Kawhmu | Yangon Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကော့မှူး. |
| YGN-25 | prefix | alphanumeric | Kyauktan | Yangon Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကျောက်တန်း. |
| YGN-26 | prefix | alphanumeric | Kungyangon | Yangon Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကွမ်းခြံကုန်း. |
| YGN-27 | prefix | alphanumeric | Kayan | Yangon Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ခရမ်း. |
| YGN-28 | prefix | alphanumeric | Seikgyi Kanaungto | Yangon Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဆိပ်ကြီး/ ခနောင်တို. |
| YGN-29 | prefix | alphanumeric | Twantay | Yangon Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : တွံတေး. |
| YGN-30 | prefix | alphanumeric | Dala | Yangon Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဒလ. |
| YGN-31 | prefix | alphanumeric | Thanlyin | Yangon Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : သန်လျင်. |
| YGN-32 | prefix | alphanumeric | Thongwa | Yangon Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : သုံးခွ. |
| YGN-33 | prefix | alphanumeric | Kamayut | Yangon Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကမာရွတ်. |
| YGN-34 | prefix | alphanumeric | Kyauktada | Yangon Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကျောက်တံတား. |
| YGN-35 | prefix | alphanumeric | Kyimyindaing | Yangon Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကြည့်မြင်တိုင်. |
| YGN-36 | prefix | alphanumeric | Sanchaung | Yangon Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : စမ်းချောင်း. |
| YGN-37 | prefix | alphanumeric | Seikkan | Yangon Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဆိပ်ကမ်း. Wikipédia mentionne sa dissolution en février 2020 et son partage entre Botataung et Lanmadaw. Les listes de townships de 2021 et 2023 ainsi que le site du gouvernement de Yangon répertorient toujours ဆိပ်ကမ်း. Aucune attestation spécifique n'indique si YGN-37 est encore attribué. |
| YGN-38 | prefix | alphanumeric | Dagon | Yangon Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဒဂုံ. |
| YGN-39 | prefix | alphanumeric | Pabedan | Yangon Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ပန်းဘဲတန်း. |
| YGN-40 | prefix | alphanumeric | Bahan | Yangon Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဗဟန်း. |
| YGN-41 | prefix | alphanumeric | Mayangon | Yangon Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မရမ်းကုန်း. |
| YGN-42 | prefix | alphanumeric | Latha | Yangon Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : လသာ. |
| YGN-43 | prefix | alphanumeric | Lanmadaw | Yangon Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : လမ်းမတော်. |
| YGN-44 | prefix | alphanumeric | Hlaing | Yangon Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : လှိုင်. |
| YGN-45 | prefix | alphanumeric | Ahlon | Yangon Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : အလုံ. |
| SHN-1 | prefix | alphanumeric | Kyaukme | Shan State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကျောက်မဲ. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-2 | prefix | alphanumeric | Namtu | Shan State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : နမ္မတူ. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-3 | prefix | alphanumeric | Namhsan | Shan State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : နမ့်ဆန်. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-4 | prefix | alphanumeric | SHN-4 | Shan State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ခင်ချို. City Population répertorie dans le district de Kyaukme le township de Nawnghkio sous le nom နောင်ချို. Aucune source n'assimile ခင်ချို à Nawnghkio. C'est pourquoi region_name reprend le code. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-5 | prefix | alphanumeric | Mantong | Shan State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မန်တုံ. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-6 | prefix | alphanumeric | Hsipaw | Shan State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : သီပေါ. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-7 | prefix | alphanumeric | Kengtung | Shan State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကျိုင်းတုံ. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-8 | prefix | alphanumeric | Mongkhet | Shan State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မိုင်းခတ်. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-9 | prefix | alphanumeric | Mongyang | Shan State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မိုင်းယန်း. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-10 | prefix | alphanumeric | Mongla | Shan State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မိုင်းလား. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-11 | prefix | alphanumeric | Mongping | Shan State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မိုင်းပျဉ်း. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-12 | prefix | alphanumeric | Tachileik | Shan State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : တာချီလိတ်. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-13 | prefix | alphanumeric | Monghpyak | Shan State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မိုင်းဖြတ်. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-14 | prefix | alphanumeric | Mongyawng | Shan State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မိုင်းယောင်း. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-15 | prefix | alphanumeric | Kalaw | Shan State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကလော. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-16 | prefix | alphanumeric | Hsihseng | Shan State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဆီဆိုင်. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-17 | prefix | alphanumeric | Nyaungshwe | Shan State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ညောင်ရွှေ. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-18 | prefix | alphanumeric | Taunggyi | Shan State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : တောင်ကြီး. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-19 | prefix | alphanumeric | Pindaya | Shan State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ပင်းတယ. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-20 | prefix | alphanumeric | Pinlaung | Shan State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ပင်လောင်း. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-21 | prefix | alphanumeric | Pekon | Shan State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဖယ်ခုံ. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-22 | prefix | alphanumeric | Ywangan | Shan State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ရွာငံ. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-23 | prefix | alphanumeric | Lawksawk | Shan State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ရပ်စောက်. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-24 | prefix | alphanumeric | Hopong | Shan State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဟိုပုံး. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-25 | prefix | alphanumeric | Kutkai | Shan State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကွတ်ခိုင်. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-26 | prefix | alphanumeric | Namhkan | Shan State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : နမ့်ခမ်း. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-27 | prefix | alphanumeric | Muse | Shan State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မူဆယ်. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-28 | prefix | alphanumeric | Mabein | Shan State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မဘိမ်း. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-29 | prefix | alphanumeric | Mongmit | Shan State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မိုးမိတ်. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-30 | prefix | alphanumeric | Namphan | Shan State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : နားဖန်း. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-31 | prefix | alphanumeric | Pangsang | Shan State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ပန်ဆန်း(ပန်ခမ်း). Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-32 | prefix | alphanumeric | Matman | Shan State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မက်မန်း. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-33 | prefix | alphanumeric | Monghsat | Shan State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မိုင်းဆတ်. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-34 | prefix | alphanumeric | Mongton | Shan State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မိုင်းတုံ. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-35 | prefix | alphanumeric | Kunlong | Shan State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကွမ်လုံ. Forme dans la liste : ကွမ်လုံ ; nom administratif : ကွမ်းလုံ. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-36 | prefix | alphanumeric | Tangyan | Shan State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : တန့်ယန်း. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-37 | prefix | alphanumeric | Mongyai | Shan State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မိုင်းရယ်. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-38 | prefix | alphanumeric | Lashio | Shan State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : လားရှိုး. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-39 | prefix | alphanumeric | Hsenwi | Shan State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : သိန္နီ. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-40 | prefix | alphanumeric | Mongnai | Shan State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မိုးနဲ့. Forme dans la liste : မိုးနဲ့ ; nom administratif : မိုးနဲ. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-41 | prefix | alphanumeric | Mongpan | Shan State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မိုင်းပန်. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-42 | prefix | alphanumeric | Mawkmai | Shan State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မောက်မယ်. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-43 | prefix | alphanumeric | Langkho | Shan State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : လင်းခေး. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-44 | prefix | alphanumeric | Konkyan | Shan State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကုန်းကြမ်း. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-45 | prefix | alphanumeric | Laukkaing | Shan State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : လောက်ကိုင်. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-46 | prefix | alphanumeric | Kyethi | Shan State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကျေးသီး. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-47 | prefix | alphanumeric | Kunhing | Shan State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကွန်ဟိန်း. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-48 | prefix | alphanumeric | Nansang | Shan State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : နမ့်စန်. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-49 | prefix | alphanumeric | Mongkung | Shan State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မိုင်းကိုင်. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-50 | prefix | alphanumeric | Monghsu | Shan State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မိုင်းရှူး. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-51 | prefix | alphanumeric | Laihka | Shan State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : လဲချား. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-52 | prefix | alphanumeric | Loilem | Shan State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : လွိုင်လင်. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-53 | prefix | alphanumeric | Pangwaun | Shan State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ပန်ဝိုင်. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-54 | prefix | alphanumeric | Mongmao | Shan State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မိုင်းမော. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| SHN-55 | prefix | alphanumeric | Hopang | Shan State | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဟိုပန်. Pour Shan et Tanintharyi, seule la liste du 1er juillet 2021 est disponible. |
| AYY-1 | prefix | alphanumeric | Kangyidaunt | Ayeyarwady Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကန်ကြီးထောင့်. |
| AYY-2 | prefix | alphanumeric | Kyaunggon | Ayeyarwady Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကျောင်းကုန်း. |
| AYY-3 | prefix | alphanumeric | Kyonpyaw | Ayeyarwady Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကျုံပျော်. |
| AYY-4 | prefix | alphanumeric | Ngapudaw | Ayeyarwady Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ငပုတော. |
| AYY-5 | prefix | alphanumeric | Pathein | Ayeyarwady Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ပုသိမ်. |
| AYY-6 | prefix | alphanumeric | Yegyi | Ayeyarwady Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ရေကြည်. |
| AYY-7 | prefix | alphanumeric | Thabaung | Ayeyarwady Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : သာပေါင်း. |
| AYY-8 | prefix | alphanumeric | Kyaiklat | Ayeyarwady Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကျိုက်လတ်. |
| AYY-9 | prefix | alphanumeric | Dedaye | Ayeyarwady Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဒေးဒရဲ. |
| AYY-10 | prefix | alphanumeric | Pyapon | Ayeyarwady Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဖျာပုံ. |
| AYY-11 | prefix | alphanumeric | Bogale | Ayeyarwady Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဘိုကလေး. |
| AYY-12 | prefix | alphanumeric | Nyaungdon | Ayeyarwady Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ညောင်တုန်း. |
| AYY-13 | prefix | alphanumeric | Danubyu | Ayeyarwady Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဓနုဖြူ. |
| AYY-14 | prefix | alphanumeric | Pantanaw | Ayeyarwady Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ပန်းတနော်. |
| AYY-15 | prefix | alphanumeric | Maubin | Ayeyarwady Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မအူပင်. |
| AYY-16 | prefix | alphanumeric | Myaungmya | Ayeyarwady Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မြောင်းမြ. |
| AYY-17 | prefix | alphanumeric | Wakema | Ayeyarwady Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဝါးခယ်မ. |
| AYY-18 | prefix | alphanumeric | Einme | Ayeyarwady Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : အိမ်မဲ. |
| AYY-19 | prefix | alphanumeric | Mawlamyinegyun | Ayeyarwady Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မော်လမြိုင်ကျွန်း. |
| AYY-20 | prefix | alphanumeric | Labutta | Ayeyarwady Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : လပ္ပတ္တာ. Forme dans la liste : လပ္ပတ္တာ ; la seconde liste écrit လပ်ပတ်တာ ; nom administratif : လပွတ္တာ. |
| AYY-21 | prefix | alphanumeric | Kyangin | Ayeyarwady Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ကြံခင်း. |
| AYY-22 | prefix | alphanumeric | Zalun | Ayeyarwady Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဇလွန်. |
| AYY-23 | prefix | alphanumeric | Myanaung | Ayeyarwady Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : မြန်အောင်. Les deux listes indiquent le numéro d'ordre 23, mais impriment le code sous la forme AYY32 ; les codes voisins sont AYY-22 et AYY-24. La forme retenue est AYY-23. |
| AYY-24 | prefix | alphanumeric | Lemyethna | Ayeyarwady Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : လေးမျက်နှာ. |
| AYY-25 | prefix | alphanumeric | Hinthada | Ayeyarwady Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဟင်္သာတ. |
| AYY-26 | prefix | alphanumeric | Ingapu | Ayeyarwady Region | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : အင်္ဂပူ. |
| NPW-1 | prefix | alphanumeric | Zabuthiri | Naypyidaw Union Territory | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဇမ္ဗူသီရိ. |
| NPW-2 | prefix | alphanumeric | Detkhinathiri | Naypyidaw Union Territory | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဒက္ခိဏသီရိ. |
| NPW-3 | prefix | alphanumeric | Pyinmana | Naypyidaw Union Territory | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ပျဉ်းမနား. |
| NPW-4 | prefix | alphanumeric | Lewe | Naypyidaw Union Territory | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : လယ်ဝေး. |
| NPW-5 | prefix | alphanumeric | Zeyarthiri | Naypyidaw Union Territory | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဇေယျာသီရိ. |
| NPW-6 | prefix | alphanumeric | Tatkon | Naypyidaw Union Territory | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : တပ်ကုန်း. |
| NPW-7 | prefix | alphanumeric | Pobbathiri | Naypyidaw Union Territory | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ပုဗ္ဗသီရိ. |
| NPW-8 | prefix | alphanumeric | Ottarathiri | Naypyidaw Union Territory | oui | Code du township sur la ligne supérieure depuis le 1er juillet 2021. Nom birman dans la liste : ဥတ္တရသီရိ. |
