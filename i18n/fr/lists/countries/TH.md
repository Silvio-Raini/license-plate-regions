# Thaïlande (TH)

- Continent : Asie
- Entrées : 158 (155 actives, 3 inactives)
- Données : [`TH.json`](../../data/countries/TH.json)
- Notes : [`TH.md`](../../notes/TH.md)
- Sources : [`TH.md`](../../sources/TH.md)

## Informations complémentaires

# Thaïlande (TH)

## Système actuel
Immatriculation assurée par le Department of Land Transport. Voitures particulières : lettres de série et jusqu'à quatre chiffres, avec en dessous le nom de la province écrit en toutes lettres en écriture thaïe ; sur les motos, il figure sur la ligne du milieu. Les plaques des bus et des camions portent en outre « THAILAND » et un code numérique de la province.

## Jeu de données
- 77 noms de provinces (76 provinces et Bangkok) plus Betong (district situé à Yala), `position: suffix` (sous le numéro ; les quatre valeurs autorisées ne prévoient pas « en dessous »).
- 77 codes numériques pour les bus/camions, `position: embedded`. Betong n'a pas de code numérique.
- 3 abréviations historiques attestées.
- `parent_region` vaut « Thaïlande » (aucun niveau administratif au-dessus de la province) ; pour Betong, c'est la province de Yala.

## Cas particuliers
- Les lettres de série désignent la catégorie du véhicule et non la région ; elles ne sont pas enregistrées.
- Les codes numériques ne sont identiques ni à ISO 3166-2:TH ni aux codes du ministère de l'Intérieur.
- Les plaques destinées à l'étranger (translittération latine avec « THAILAND ») affichent le code numérique de la province en bas à droite.

## Lacunes
- Abréviations des provinces avant 1975 : seule ก.ท. est attestée ; aucune liste complète des abréviations alors utilisées sur les plaques n'a été trouvée.
- De 1997 à 1998, des noms de provinces abrégés étaient en usage ; seuls les exemples กทม et ชม sont attestés.
- Codes numériques : la deuxième source est une observation de 2009 (Fuller). Pour Bueng Kan (38, depuis 2011), il n'existe qu'une seule source relative aux plaques ; le système GPS du DLT utilise une autre numérotation, à trois chiffres (309 dans ce système).

## Sources

# Sources TH

- https://en.wikipedia.org/wiki/Vehicle_registration_plates_of_Thailand
- https://th.wikipedia.org/wiki/ป้ายทะเบียนรถของประเทศไทย
- https://matriculasdelmundo.com/en/thailand.html
- https://bkkphotographer.wordpress.com/wp-content/uploads/2009/09/vehicle-registration-plates-of-thailand-v0-2.pdf
- http://tambon.blogspot.com/2010/03/truck-registration-province-codes.html
- http://www.gpstrackingthailand.com/2017/04/blog-post.html
- https://huggingface.co/datasets/kritsangthong/thai-provinces
- https://www.worldlease.co.th/news-2554018.html
- https://www.dlt-inspection.info/dlt/indexn/pdf/2-2022-11-22_15_22.pdf

## Codes d'immatriculation

| Code | Position | Type | Région | Région de rattachement | Actif | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| กรุงเทพมหานคร | suffix | letters | Bangkok | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| สมุทรปราการ | suffix | letters | Samut Prakan | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| นนทบุรี | suffix | letters | Nonthaburi | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| ปทุมธานี | suffix | letters | Pathum Thani | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| พระนครศรีอยุธยา | suffix | letters | Phra Nakhon Si Ayutthaya | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| อ่างทอง | suffix | letters | Ang Thong | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| ลพบุรี | suffix | letters | Lop Buri | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| สิงห์บุรี | suffix | letters | Sing Buri | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| ชัยนาท | suffix | letters | Chai Nat | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| สระบุรี | suffix | letters | Saraburi | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| ชลบุรี | suffix | letters | Chon Buri | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| ระยอง | suffix | letters | Rayong | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| จันทบุรี | suffix | letters | Chanthaburi | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| ตราด | suffix | letters | Trat | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| ฉะเชิงเทรา | suffix | letters | Chachoengsao | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| ปราจีนบุรี | suffix | letters | Prachin Buri | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| นครนายก | suffix | letters | Nakhon Nayok | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| สระแก้ว | suffix | letters | Sa Kaeo | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| นครราชสีมา | suffix | letters | Nakhon Ratchasima | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| บุรีรัมย์ | suffix | letters | Buri Ram | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| สุรินทร์ | suffix | letters | Surin | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| ศรีสะเกษ | suffix | letters | Si Sa Ket | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| อุบลราชธานี | suffix | letters | Ubon Ratchathani | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| ยโสธร | suffix | letters | Yasothon | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| ชัยภูมิ | suffix | letters | Chaiyaphum | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| อำนาจเจริญ | suffix | letters | Amnat Charoen | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| บึงกาฬ | suffix | letters | Bueng Kan | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). Province depuis 2011. |
| หนองบัวลำภู | suffix | letters | Nong Bua Lam Phu | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| ขอนแก่น | suffix | letters | Khon Kaen | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| อุดรธานี | suffix | letters | Udon Thani | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| เลย | suffix | letters | Loei | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| หนองคาย | suffix | letters | Nong Khai | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| มหาสารคาม | suffix | letters | Maha Sarakham | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| ร้อยเอ็ด | suffix | letters | Roi Et | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| กาฬสินธุ์ | suffix | letters | Kalasin | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| สกลนคร | suffix | letters | Sakon Nakhon | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| นครพนม | suffix | letters | Nakhon Phanom | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| มุกดาหาร | suffix | letters | Mukdahan | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| เชียงใหม่ | suffix | letters | Chiang Mai | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| ลำพูน | suffix | letters | Lamphun | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| ลำปาง | suffix | letters | Lampang | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| อุตรดิตถ์ | suffix | letters | Uttaradit | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| แพร่ | suffix | letters | Phrae | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| น่าน | suffix | letters | Nan | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| พะเยา | suffix | letters | Phayao | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| เชียงราย | suffix | letters | Chiang Rai | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| แม่ฮ่องสอน | suffix | letters | Mae Hong Son | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| นครสวรรค์ | suffix | letters | Nakhon Sawan | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| อุทัยธานี | suffix | letters | Uthai Thani | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| กำแพงเพชร | suffix | letters | Kamphaeng Phet | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| ตาก | suffix | letters | Tak | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| สุโขทัย | suffix | letters | Sukhothai | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| พิษณุโลก | suffix | letters | Phitsanulok | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| พิจิตร | suffix | letters | Phichit | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| เพชรบูรณ์ | suffix | letters | Phetchabun | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| ราชบุรี | suffix | letters | Ratchaburi | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| กาญจนบุรี | suffix | letters | Kanchanaburi | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| สุพรรณบุรี | suffix | letters | Suphan Buri | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| นครปฐม | suffix | letters | Nakhon Pathom | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| สมุทรสาคร | suffix | letters | Samut Sakhon | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| สมุทรสงคราม | suffix | letters | Samut Songkhram | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| เพชรบุรี | suffix | letters | Phetchaburi | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| ประจวบคีรีขันธ์ | suffix | letters | Prachuap Khiri Khan | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| นครศรีธรรมราช | suffix | letters | Nakhon Si Thammarat | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| กระบี่ | suffix | letters | Krabi | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| พังงา | suffix | letters | Phangnga | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| ภูเก็ต | suffix | letters | Phuket | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| สุราษฎร์ธานี | suffix | letters | Surat Thani | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| ระนอง | suffix | letters | Ranong | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| ชุมพร | suffix | letters | Chumphon | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| สงขลา | suffix | letters | Songkhla | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| สตูล | suffix | letters | Satun | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| ตรัง | suffix | letters | Trang | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| พัทลุง | suffix | letters | Phatthalung | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| ปัตตานี | suffix | letters | Pattani | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| ยะลา | suffix | letters | Yala | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). Le district de Betong dispose en outre de sa propre plaque, เบตง. |
| นราธิวาส | suffix | letters | Narathiwat | Thaïlande | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| เบตง | suffix | letters | Betong | Yala | oui | Seul district doté de son propre bureau d'immatriculation ; translittération « Betong » au lieu du nom de la province. |
| 01 | embedded | numbers | Bangkok | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 10 | embedded | numbers | Chai Nat | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 11 | embedded | numbers | Sing Buri | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 12 | embedded | numbers | Lop Buri | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 13 | embedded | numbers | Ang Thong | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 14 | embedded | numbers | Saraburi | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 15 | embedded | numbers | Phra Nakhon Si Ayutthaya | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 16 | embedded | numbers | Pathum Thani | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 17 | embedded | numbers | Nonthaburi | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 18 | embedded | numbers | Samut Prakan | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 20 | embedded | numbers | Nakhon Nayok | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 21 | embedded | numbers | Prachin Buri | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 22 | embedded | numbers | Chachoengsao | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 23 | embedded | numbers | Chon Buri | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 24 | embedded | numbers | Rayong | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 25 | embedded | numbers | Chanthaburi | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 26 | embedded | numbers | Trat | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 27 | embedded | numbers | Sa Kaeo | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 30 | embedded | numbers | Chaiyaphum | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 31 | embedded | numbers | Yasothon | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 32 | embedded | numbers | Ubon Ratchathani | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 33 | embedded | numbers | Si Sa Ket | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 34 | embedded | numbers | Buri Ram | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 35 | embedded | numbers | Nakhon Ratchasima | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 36 | embedded | numbers | Surin | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 37 | embedded | numbers | Amnat Charoen | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 38 | embedded | numbers | Bueng Kan | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). Attesté comme code de plaque uniquement par matriculasdelmundo. |
| 401 | embedded | numbers | Nong Bua Lam Phu | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). À trois chiffres. |
| 40 | embedded | numbers | Nong Khai | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 41 | embedded | numbers | Loei | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 42 | embedded | numbers | Udon Thani | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 43 | embedded | numbers | Nakhon Phanom | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 44 | embedded | numbers | Sakon Nakhon | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 45 | embedded | numbers | Khon Kaen | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 46 | embedded | numbers | Kalasin | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 47 | embedded | numbers | Maha Sarakham | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 48 | embedded | numbers | Roi Et | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 49 | embedded | numbers | Mukdahan | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 50 | embedded | numbers | Chiang Rai | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 51 | embedded | numbers | Mae Hong Son | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 52 | embedded | numbers | Chiang Mai | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 53 | embedded | numbers | Phayao | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 54 | embedded | numbers | Nan | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 55 | embedded | numbers | Lamphun | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 56 | embedded | numbers | Lampang | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 57 | embedded | numbers | Phrae | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 60 | embedded | numbers | Uttaradit | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 61 | embedded | numbers | Sukhothai | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 62 | embedded | numbers | Tak | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 63 | embedded | numbers | Phitsanulok | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 64 | embedded | numbers | Kamphaeng Phet | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 65 | embedded | numbers | Phichit | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 66 | embedded | numbers | Phetchabun | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 67 | embedded | numbers | Nakhon Sawan | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 68 | embedded | numbers | Uthai Thani | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 70 | embedded | numbers | Suphan Buri | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 71 | embedded | numbers | Kanchanaburi | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 72 | embedded | numbers | Nakhon Pathom | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 73 | embedded | numbers | Ratchaburi | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 74 | embedded | numbers | Samut Sakhon | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 75 | embedded | numbers | Samut Songkhram | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 76 | embedded | numbers | Phetchaburi | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 77 | embedded | numbers | Prachuap Khiri Khan | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 80 | embedded | numbers | Chumphon | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 81 | embedded | numbers | Ranong | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 82 | embedded | numbers | Surat Thani | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 83 | embedded | numbers | Phangnga | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 84 | embedded | numbers | Nakhon Si Thammarat | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 85 | embedded | numbers | Krabi | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 86 | embedded | numbers | Phuket | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 90 | embedded | numbers | Phatthalung | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 91 | embedded | numbers | Trang | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 92 | embedded | numbers | Songkhla | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 93 | embedded | numbers | Satun | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 94 | embedded | numbers | Pattani | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 95 | embedded | numbers | Yala | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| 96 | embedded | numbers | Narathiwat | Thaïlande | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, également en bas à droite sur les camions privés). |
| ก.ท. | prefix | letters | Bangkok | Thaïlande | non | Historique, jusqu'en 1975 : abréviation de la province disposée verticalement à gauche (ก.ท. = Krung Thep). |
| กทม | suffix | letters | Bangkok | Thaïlande | non | Historique, de 1997 à 1998 : nom de province abrégé remplaçant กรุงเทพมหานคร. |
| ชม | suffix | letters | Chiang Mai | Thaïlande | non | Historique, de 1997 à 1998 : nom de province abrégé remplaçant เชียงใหม่. |
