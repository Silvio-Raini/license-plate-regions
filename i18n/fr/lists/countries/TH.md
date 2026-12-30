# Thaïlande (TH)

- Continent: Asie
- Entrées: 158 (155 actifs, 3 inactifs)
- Données: [`TH.json`](../../data/countries/TH.json)
- Notes: [`TH.md`](../../notes/TH.md)
- Sources: [`TH.md`](../../sources/TH.md)

## Informations complémentaires

# Thaïlande (TH)

## Système actuel
Immatriculation par le Department of Land Transport. Voitures particulières : lettres de série et jusqu'à quatre chiffres, en dessous le nom complet de la province en écriture thaïe ; pour les motos, il figure sur la ligne du milieu. Les plaques des bus et des camions portent en plus "THAILAND" et un code numérique de la province.

## Jeu de données
- 77 noms de provinces (76 provinces et Bangkok) plus Betong (district de Yala), `position: suffix` (en dessous du numéro ; les quatre valeurs autorisées n'ont pas de « dessous »).
- 77 codes numériques pour bus/camion, `position: embedded`. Betong n'a pas de code numérique.
- 3 abréviations historiques documentées.
- `parent_region` est « Thaïlande » (pas de niveau administratif au-dessus de la province) ; près de Betong la province de Yala.

## Cas particuliers
- Les lettres de série indiquent la classe du véhicule, et non la région, et ne sont pas enregistrées.
- Les codes numériques ne sont pas identiques à la norme ISO 3166-2:TH ou aux codes du Ministère de l'Intérieur.
- Les plaques pour l'étranger (translittération latine avec "THAILAND") affichent le code numérique de la province en bas à droite.

## Lacunes
- Abréviations provinciales avant 1975 : seulement ก.ท. est documenté ; Une liste complète des abréviations utilisées sur les plaques à l’époque n’a pas été trouvée.
- Des noms provinciaux abrégés étaient utilisés en 1997-1998; Seuls les exemples กทม et ชม sont documentés.
- Codes numériques : la deuxième source est une observation de 2009 (Fuller). Pour Bueng Kan (38 ans, depuis 2011), il n’existe qu’une seule source de plaque ; le système GPS DLT utilise un compte différent à trois chiffres (là 309).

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

## Codes

| Code | Position | Type | Région | Région parente | Actif | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| กรุงเทพมหานคร | suffix | letters | Bangkok | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| สมุทรปราการ | suffix | letters | Samut Prakan | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| นนทบุรี | suffix | letters | Nonthaburi | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| ปทุมธานี | suffix | letters | Pathum Thani | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| พระนครศรีอยุธยา | suffix | letters | Phra Nakhon Si Ayutthaya | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| อ่างทอง | suffix | letters | Ang Thong | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| ลพบุรี | suffix | letters | Lop Buri | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| สิงห์บุรี | suffix | letters | Sing Buri | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| ชัยนาท | suffix | letters | Chai Nat | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| สระบุรี | suffix | letters | Saraburi | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| ชลบุรี | suffix | letters | Chon Buri | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| ระยอง | suffix | letters | Rayong | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| จันทบุรี | suffix | letters | Chanthaburi | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| ตราด | suffix | letters | Trat | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| ฉะเชิงเทรา | suffix | letters | Chachoengsao | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| ปราจีนบุรี | suffix | letters | Prachin Buri | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| นครนายก | suffix | letters | Nakhon Nayok | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| สระแก้ว | suffix | letters | Sa Kaeo | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| นครราชสีมา | suffix | letters | Nakhon Ratchasima | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| บุรีรัมย์ | suffix | letters | Buri Ram | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| สุรินทร์ | suffix | letters | Surin | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| ศรีสะเกษ | suffix | letters | Si Sa Ket | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| อุบลราชธานี | suffix | letters | Ubon Ratchathani | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| ยโสธร | suffix | letters | Yasothon | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| ชัยภูมิ | suffix | letters | Chaiyaphum | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| อำนาจเจริญ | suffix | letters | Amnat Charoen | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| บึงกาฬ | suffix | letters | Bueng Kan | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). Province depuis 2011. |
| หนองบัวลำภู | suffix | letters | Nong Bua Lam Phu | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| ขอนแก่น | suffix | letters | Khon Kaen | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| อุดรธานี | suffix | letters | Udon Thani | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| เลย | suffix | letters | Loei | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| หนองคาย | suffix | letters | Nong Khai | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| มหาสารคาม | suffix | letters | Maha Sarakham | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| ร้อยเอ็ด | suffix | letters | Roi Et | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| กาฬสินธุ์ | suffix | letters | Kalasin | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| สกลนคร | suffix | letters | Sakon Nakhon | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| นครพนม | suffix | letters | Nakhon Phanom | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| มุกดาหาร | suffix | letters | Mukdahan | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| เชียงใหม่ | suffix | letters | Chiang Mai | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| ลำพูน | suffix | letters | Lamphun | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| ลำปาง | suffix | letters | Lampang | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| อุตรดิตถ์ | suffix | letters | Uttaradit | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| แพร่ | suffix | letters | Phrae | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| น่าน | suffix | letters | Nan | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| พะเยา | suffix | letters | Phayao | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| เชียงราย | suffix | letters | Chiang Rai | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| แม่ฮ่องสอน | suffix | letters | Mae Hong Son | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| นครสวรรค์ | suffix | letters | Nakhon Sawan | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| อุทัยธานี | suffix | letters | Uthai Thani | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| กำแพงเพชร | suffix | letters | Kamphaeng Phet | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| ตาก | suffix | letters | Tak | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| สุโขทัย | suffix | letters | Sukhothai | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| พิษณุโลก | suffix | letters | Phitsanulok | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| พิจิตร | suffix | letters | Phichit | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| เพชรบูรณ์ | suffix | letters | Phetchabun | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| ราชบุรี | suffix | letters | Ratchaburi | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| กาญจนบุรี | suffix | letters | Kanchanaburi | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| สุพรรณบุรี | suffix | letters | Suphan Buri | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| นครปฐม | suffix | letters | Nakhon Pathom | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| สมุทรสาคร | suffix | letters | Samut Sakhon | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| สมุทรสงคราม | suffix | letters | Samut Songkhram | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| เพชรบุรี | suffix | letters | Phetchaburi | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| ประจวบคีรีขันธ์ | suffix | letters | Prachuap Khiri Khan | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| นครศรีธรรมราช | suffix | letters | Nakhon Si Thammarat | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| กระบี่ | suffix | letters | Krabi | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| พังงา | suffix | letters | Phangnga | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| ภูเก็ต | suffix | letters | Phuket | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| สุราษฎร์ธานี | suffix | letters | Surat Thani | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| ระนอง | suffix | letters | Ranong | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| ชุมพร | suffix | letters | Chumphon | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| สงขลา | suffix | letters | Songkhla | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| สตูล | suffix | letters | Satun | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| ตรัง | suffix | letters | Trang | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| พัทลุง | suffix | letters | Phatthalung | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| ปัตตานี | suffix | letters | Pattani | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| ยะลา | suffix | letters | Yala | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). Dans le district de Betong, il existe en plus la plaque propre เบตง. |
| นราธิวาส | suffix | letters | Narathiwat | Thailand | oui | Nom de la province en écriture thaïe sous le numéro d'immatriculation (sur la ligne du milieu pour les motos). |
| เบตง | suffix | letters | Betong | Yala | oui | Seul district doté de son propre service d'immatriculation ; translittération "Betong" au lieu du nom de la province. |
| 01 | embedded | numbers | Bangkok | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 10 | embedded | numbers | Chai Nat | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 11 | embedded | numbers | Sing Buri | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 12 | embedded | numbers | Lop Buri | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 13 | embedded | numbers | Ang Thong | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 14 | embedded | numbers | Saraburi | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 15 | embedded | numbers | Phra Nakhon Si Ayutthaya | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 16 | embedded | numbers | Pathum Thani | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 17 | embedded | numbers | Nonthaburi | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 18 | embedded | numbers | Samut Prakan | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 20 | embedded | numbers | Nakhon Nayok | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 21 | embedded | numbers | Prachin Buri | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 22 | embedded | numbers | Chachoengsao | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 23 | embedded | numbers | Chon Buri | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 24 | embedded | numbers | Rayong | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 25 | embedded | numbers | Chanthaburi | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 26 | embedded | numbers | Trat | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 27 | embedded | numbers | Sa Kaeo | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 30 | embedded | numbers | Chaiyaphum | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 31 | embedded | numbers | Yasothon | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 32 | embedded | numbers | Ubon Ratchathani | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 33 | embedded | numbers | Si Sa Ket | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 34 | embedded | numbers | Buri Ram | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 35 | embedded | numbers | Nakhon Ratchasima | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 36 | embedded | numbers | Surin | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 37 | embedded | numbers | Amnat Charoen | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 38 | embedded | numbers | Bueng Kan | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). Attesté comme code de plaque uniquement par matriculasdelmundo. |
| 401 | embedded | numbers | Nong Bua Lam Phu | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). À trois chiffres. |
| 40 | embedded | numbers | Nong Khai | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 41 | embedded | numbers | Loei | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 42 | embedded | numbers | Udon Thani | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 43 | embedded | numbers | Nakhon Phanom | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 44 | embedded | numbers | Sakon Nakhon | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 45 | embedded | numbers | Khon Kaen | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 46 | embedded | numbers | Kalasin | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 47 | embedded | numbers | Maha Sarakham | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 48 | embedded | numbers | Roi Et | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 49 | embedded | numbers | Mukdahan | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 50 | embedded | numbers | Chiang Rai | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 51 | embedded | numbers | Mae Hong Son | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 52 | embedded | numbers | Chiang Mai | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 53 | embedded | numbers | Phayao | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 54 | embedded | numbers | Nan | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 55 | embedded | numbers | Lamphun | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 56 | embedded | numbers | Lampang | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 57 | embedded | numbers | Phrae | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 60 | embedded | numbers | Uttaradit | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 61 | embedded | numbers | Sukhothai | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 62 | embedded | numbers | Tak | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 63 | embedded | numbers | Phitsanulok | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 64 | embedded | numbers | Kamphaeng Phet | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 65 | embedded | numbers | Phichit | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 66 | embedded | numbers | Phetchabun | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 67 | embedded | numbers | Nakhon Sawan | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 68 | embedded | numbers | Uthai Thani | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 70 | embedded | numbers | Suphan Buri | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 71 | embedded | numbers | Kanchanaburi | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 72 | embedded | numbers | Nakhon Pathom | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 73 | embedded | numbers | Ratchaburi | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 74 | embedded | numbers | Samut Sakhon | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 75 | embedded | numbers | Samut Songkhram | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 76 | embedded | numbers | Phetchaburi | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 77 | embedded | numbers | Prachuap Khiri Khan | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 80 | embedded | numbers | Chumphon | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 81 | embedded | numbers | Ranong | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 82 | embedded | numbers | Surat Thani | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 83 | embedded | numbers | Phangnga | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 84 | embedded | numbers | Nakhon Si Thammarat | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 85 | embedded | numbers | Krabi | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 86 | embedded | numbers | Phuket | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 90 | embedded | numbers | Phatthalung | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 91 | embedded | numbers | Trang | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 92 | embedded | numbers | Songkhla | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 93 | embedded | numbers | Satun | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 94 | embedded | numbers | Pattani | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 95 | embedded | numbers | Yala | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| 96 | embedded | numbers | Narathiwat | Thailand | oui | Code numérique de la province sur les plaques des bus et des camions (en haut à droite, pour les camions privés également en bas à droite). |
| ก.ท. | prefix | letters | Bangkok | Thailand | non | Historique jusqu'en 1975 : abréviation de la province disposée verticalement à gauche (ก.ท. = Krung Thep). |
| กทม | suffix | letters | Bangkok | Thailand | non | Historique de 1997 à 1998 : nom abrégé de la province au lieu de กรุงเทพมหานคร. |
| ชม | suffix | letters | Chiang Mai | Thailand | non | Historique de 1997 à 1998 : nom abrégé de la province au lieu de เชียงใหม่. |
