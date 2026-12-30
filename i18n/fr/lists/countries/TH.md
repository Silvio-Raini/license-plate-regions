# Thaïlande (TH)

- Continent: Asie
- Entrées: 158 (155 actifs, 3 inactifs)
- Données: [`TH.json`](../../data/countries/TH.json)
- Notes: [`TH.md`](../../notes/TH.md)
- Sources: [`TH.md`](../../sources/TH.md)

## Informations complémentaires

# Thaïlande (TH)

## Système actuel
Agrément par la Direction des Transports Terrestres. Voitures : lettres de série et jusqu'à quatre chiffres, y compris le nom complet de la province en écriture thaïlandaise ; sur la moto, c'est dans la rangée du milieu. Les panneaux de bus et de camions comportent également « THAÏLANDE » et un code numérique provincial.

## Jeu de données
- 77 noms de provinces (76 provinces et Bangkok) plus Betong (district de Yala), `position: suffix` (en dessous du numéro ; les quatre valeurs autorisées n'ont pas de « dessous »).
- 77 codes numériques pour bus/camion, `position: embedded`. Betong n'a pas de code numérique.
- 3 abréviations historiques documentées.
- `parent_region` est « Thaïlande » (pas de niveau administratif au-dessus de la province) ; près de Betong la province de Yala.

## Cas particuliers
- Les lettres de série indiquent la classe du véhicule, et non la région, et ne sont pas enregistrées.
- Les codes numériques ne sont pas identiques à la norme ISO 3166-2:TH ou aux codes du Ministère de l'Intérieur.
- Les signes étrangers (translittération latine avec « THAÏLANDE ») indiquent le code numérique de la province en bas à droite.

## Lacunes
- Abréviations provinciales avant 1975 : seulement ก.ท. est documenté ; Une liste complète des abréviations utilisées sur les panneaux à l’époque n’a pas été trouvée.
- Des noms provinciaux abrégés étaient utilisés en 1997-1998; Seuls les exemples กทม et ชม sont documentés.
- Codes numériques : la deuxième source est une observation de 2009 (Fuller). Pour Bueng Kan (38 ans, depuis 2011), il n’existe qu’une seule source de bouclier ; le système GPS DLT utilise un compte différent à trois chiffres (là 309).

## Sources

# Sources TH

- -https://en.wikipedia.org/wiki/Vehicle_registration_plates_of_Thailand
- -https://th.wikipedia.org/wiki/ป้ายทะเบียนรถของประเทศไทย
- -https://matriculasdelmundo.com/en/thailand.html
- -https://bkkphotographer.wordpress.com/wp-content/uploads/2009/09/vehicle-registration-plates-of-thailand-v0-2.pdf
- -http://tambon.blogspot.com/2010/03/truck-registration-province-codes.html
- -http://www.gpstrackingthailand.com/2017/04/blog-post.html
- -https://huggingface.co/datasets/kritsangthong/thai-provinces
- -https://www.worldlease.co.th/news-2554018.html
- -https://www.dlt-inspection.info/dlt/indexn/pdf/2-2022-11-22_15_22.pdf

## Codes

| Code | Position | Type | Région | Région parente | Actif | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| กรุงเทพมหานคร | suffix | letters | Bangkok | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| สมุทรปราการ | suffix | letters | Samut Prakan | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| นนทบุรี | suffix | letters | Nonthaburi | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| ปทุมธานี | suffix | letters | Pathum Thani | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| พระนครศรีอยุธยา | suffix | letters | Phra Nakhon Si Ayutthaya | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| อ่างทอง | suffix | letters | Ang Thong | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| ลพบุรี | suffix | letters | Lop Buri | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| สิงห์บุรี | suffix | letters | Sing Buri | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| ชัยนาท | suffix | letters | Chai Nat | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| สระบุรี | suffix | letters | Saraburi | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| ชลบุรี | suffix | letters | Chon Buri | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| ระยอง | suffix | letters | Rayong | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| จันทบุรี | suffix | letters | Chanthaburi | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| ตราด | suffix | letters | Trat | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| ฉะเชิงเทรา | suffix | letters | Chachoengsao | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| ปราจีนบุรี | suffix | letters | Prachin Buri | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| นครนายก | suffix | letters | Nakhon Nayok | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| สระแก้ว | suffix | letters | Sa Kaeo | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| นครราชสีมา | suffix | letters | Nakhon Ratchasima | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| บุรีรัมย์ | suffix | letters | Buri Ram | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| สุรินทร์ | suffix | letters | Surin | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| ศรีสะเกษ | suffix | letters | Si Sa Ket | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| อุบลราชธานี | suffix | letters | Ubon Ratchathani | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| ยโสธร | suffix | letters | Yasothon | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| ชัยภูมิ | suffix | letters | Chaiyaphum | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| อำนาจเจริญ | suffix | letters | Amnat Charoen | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| บึงกาฬ | suffix | letters | Bueng Kan | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu). Province depuis 2011. |
| หนองบัวลำภู | suffix | letters | Nong Bua Lam Phu | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| ขอนแก่น | suffix | letters | Khon Kaen | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| อุดรธานี | suffix | letters | Udon Thani | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| เลย | suffix | letters | Loei | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| หนองคาย | suffix | letters | Nong Khai | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| มหาสารคาม | suffix | letters | Maha Sarakham | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| ร้อยเอ็ด | suffix | letters | Roi Et | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| กาฬสินธุ์ | suffix | letters | Kalasin | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| สกลนคร | suffix | letters | Sakon Nakhon | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| นครพนม | suffix | letters | Nakhon Phanom | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| มุกดาหาร | suffix | letters | Mukdahan | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| เชียงใหม่ | suffix | letters | Chiang Mai | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| ลำพูน | suffix | letters | Lamphun | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| ลำปาง | suffix | letters | Lampang | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| อุตรดิตถ์ | suffix | letters | Uttaradit | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| แพร่ | suffix | letters | Phrae | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| น่าน | suffix | letters | Nan | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| พะเยา | suffix | letters | Phayao | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| เชียงราย | suffix | letters | Chiang Rai | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| แม่ฮ่องสอน | suffix | letters | Mae Hong Son | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| นครสวรรค์ | suffix | letters | Nakhon Sawan | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| อุทัยธานี | suffix | letters | Uthai Thani | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| กำแพงเพชร | suffix | letters | Kamphaeng Phet | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| ตาก | suffix | letters | Tak | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| สุโขทัย | suffix | letters | Sukhothai | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| พิษณุโลก | suffix | letters | Phitsanulok | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| พิจิตร | suffix | letters | Phichit | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| เพชรบูรณ์ | suffix | letters | Phetchabun | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| ราชบุรี | suffix | letters | Ratchaburi | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| กาญจนบุรี | suffix | letters | Kanchanaburi | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| สุพรรณบุรี | suffix | letters | Suphan Buri | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| นครปฐม | suffix | letters | Nakhon Pathom | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| สมุทรสาคร | suffix | letters | Samut Sakhon | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| สมุทรสงคราม | suffix | letters | Samut Songkhram | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| เพชรบุรี | suffix | letters | Phetchaburi | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| ประจวบคีรีขันธ์ | suffix | letters | Prachuap Khiri Khan | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| นครศรีธรรมราช | suffix | letters | Nakhon Si Thammarat | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| กระบี่ | suffix | letters | Krabi | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| พังงา | suffix | letters | Phangnga | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| ภูเก็ต | suffix | letters | Phuket | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| สุราษฎร์ธานี | suffix | letters | Surat Thani | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| ระนอง | suffix | letters | Ranong | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| ชุมพร | suffix | letters | Chumphon | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| สงขลา | suffix | letters | Songkhla | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| สตูล | suffix | letters | Satun | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| ตรัง | suffix | letters | Trang | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| พัทลุง | suffix | letters | Phatthalung | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| ปัตตานี | suffix | letters | Pattani | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| ยะลา | suffix | letters | Yala | Thailand | oui | Nom de province en caractères thaïlandais sous le numéro d'identification (sur la moto dans la ligne médiane). Dans le quartier de Betong il y a aussi son propre signe - |
| นราธิวาส | suffix | letters | Narathiwat | Thailand | oui | Nom de la province en caractères thaïlandais sous le numéro d'identification (sur la moto au milieu de la ligne). |
| เบตง | suffix | letters | Betong | Yala | oui | Uniquement dans le district avec son propre bureau d'admission; Inscription à la place de la province. |
| 01 | embedded | numbers | Bangkok | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 10 | embedded | numbers | Chai Nat | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 11 | embedded | numbers | Sing Buri | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 12 | embedded | numbers | Lop Buri | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 13 | embedded | numbers | Ang Thong | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 14 | embedded | numbers | Saraburi | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 15 | embedded | numbers | Phra Nakhon Si Ayutthaya | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 16 | embedded | numbers | Pathum Thani | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 17 | embedded | numbers | Nonthaburi | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 18 | embedded | numbers | Samut Prakan | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 20 | embedded | numbers | Nakhon Nayok | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 21 | embedded | numbers | Prachin Buri | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 22 | embedded | numbers | Chachoengsao | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 23 | embedded | numbers | Chon Buri | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 24 | embedded | numbers | Rayong | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 25 | embedded | numbers | Chanthaburi | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 26 | embedded | numbers | Trat | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 27 | embedded | numbers | Sa Kaeo | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 30 | embedded | numbers | Chaiyaphum | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 31 | embedded | numbers | Yasothon | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 32 | embedded | numbers | Ubon Ratchathani | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 33 | embedded | numbers | Si Sa Ket | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 34 | embedded | numbers | Buri Ram | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 35 | embedded | numbers | Nakhon Ratchasima | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 36 | embedded | numbers | Surin | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 37 | embedded | numbers | Amnat Charoen | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 38 | embedded | numbers | Bueng Kan | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 401 | embedded | numbers | Nong Bua Lam Phu | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 40 | embedded | numbers | Nong Khai | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 41 | embedded | numbers | Loei | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 42 | embedded | numbers | Udon Thani | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 43 | embedded | numbers | Nakhon Phanom | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 44 | embedded | numbers | Sakon Nakhon | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 45 | embedded | numbers | Khon Kaen | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 46 | embedded | numbers | Kalasin | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 47 | embedded | numbers | Maha Sarakham | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 48 | embedded | numbers | Roi Et | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 49 | embedded | numbers | Mukdahan | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 50 | embedded | numbers | Chiang Rai | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 51 | embedded | numbers | Mae Hong Son | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 52 | embedded | numbers | Chiang Mai | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 53 | embedded | numbers | Phayao | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 54 | embedded | numbers | Nan | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 55 | embedded | numbers | Lamphun | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 56 | embedded | numbers | Lampang | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 57 | embedded | numbers | Phrae | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 60 | embedded | numbers | Uttaradit | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 61 | embedded | numbers | Sukhothai | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 62 | embedded | numbers | Tak | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 63 | embedded | numbers | Phitsanulok | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 64 | embedded | numbers | Kamphaeng Phet | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 65 | embedded | numbers | Phichit | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 66 | embedded | numbers | Phetchabun | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 67 | embedded | numbers | Nakhon Sawan | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 68 | embedded | numbers | Uthai Thani | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 70 | embedded | numbers | Suphan Buri | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 71 | embedded | numbers | Kanchanaburi | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 72 | embedded | numbers | Nakhon Pathom | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 73 | embedded | numbers | Ratchaburi | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 74 | embedded | numbers | Samut Sakhon | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 75 | embedded | numbers | Samut Songkhram | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 76 | embedded | numbers | Phetchaburi | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 77 | embedded | numbers | Prachuap Khiri Khan | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 80 | embedded | numbers | Chumphon | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 81 | embedded | numbers | Ranong | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 82 | embedded | numbers | Surat Thani | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 83 | embedded | numbers | Phangnga | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 84 | embedded | numbers | Nakhon Si Thammarat | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 85 | embedded | numbers | Krabi | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 86 | embedded | numbers | Phuket | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 90 | embedded | numbers | Phatthalung | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 91 | embedded | numbers | Trang | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 92 | embedded | numbers | Songkhla | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 93 | embedded | numbers | Satun | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 94 | embedded | numbers | Pattani | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 95 | embedded | numbers | Yala | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| 96 | embedded | numbers | Narathiwat | Thailand | oui | Code numérique provincial sur les panneaux d'autobus et de camion (en haut à droite, aussi en bas à droite pour les camions privés). |
| ก.ท. | prefix | letters | Bangkok | Thailand | non | Historiquement jusqu'en 1975 : abréviation verticale provinciale à gauche (= Krung Thep). |
| กทม | suffix | letters | Bangkok | Thailand | non | Historiquement 1997 à 1998 : nom abrégé de la province au lieu de "" |
| ชม | suffix | letters | Chiang Mai | Thailand | non | Historiquement de 1997 à 1998 : nom abrégé de la province au lieu de ". |
