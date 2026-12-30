# Thailand (TH)

- Kontinent: Asien
- Einträge: 158 (155 aktiv, 3 nicht aktiv)
- Daten: [`TH.json`](../../data/countries/TH.json)
- Hinweise: [`TH.md`](../../notes/TH.md)
- Quellen: [`TH.md`](../../sources/TH.md)

## Weitere Informationen

# Thailand (TH)

## Aktuelles System
Zulassung durch das Department of Land Transport. Pkw: Serienbuchstaben und bis zu vier Ziffern, darunter der voll ausgeschriebene Provinzname in Thaischrift; beim Motorrad steht er in der mittleren Zeile. Bus- und Lkw-Schilder tragen zusätzlich "THAILAND" und einen Zahlencode der Provinz.

## Datensatz
- 77 Provinznamen (76 Provinzen und Bangkok) plus Betong (Distrikt in Yala), `position: suffix` (unter der Nummer; die vier erlaubten Werte kennen kein "unten").
- 77 Zahlencodes für Bus/Lkw, `position: embedded`. Betong hat keinen Zahlencode.
- 3 belegte historische Abkürzungen.
- `parent_region` ist "Thailand" (keine Verwaltungsebene über der Provinz); bei Betong die Provinz Yala.

## Sonderfälle
- Die Serienbuchstaben bezeichnen die Fahrzeugklasse, nicht die Region, und sind nicht erfasst.
- Die Zahlencodes sind nicht mit ISO 3166-2:TH bzw. den Codes des Innenministeriums identisch.
- Auslandsschilder (lateinische Umschrift mit "THAILAND") zeigen den Provinz-Zahlencode unten rechts.

## Lücken
- Provinzabkürzungen vor 1975: belegt ist nur ก.ท.; eine vollständige Liste der damals auf Schildern verwendeten Abkürzungen fand sich nicht.
- 1997 bis 1998 waren abgekürzte Provinznamen in Gebrauch; belegt sind nur die Beispiele กทม und ชม.
- Zahlencodes: zweite Quelle ist eine Beobachtung von 2009 (Fuller). Für Bueng Kan (38, seit 2011) gibt es nur eine Schildquelle; das GPS-System der DLT nutzt eine andere, dreistellige Zählung (dort 309).

## Quellen

# Quellen TH

- https://en.wikipedia.org/wiki/Vehicle_registration_plates_of_Thailand
- https://th.wikipedia.org/wiki/ป้ายทะเบียนรถของประเทศไทย
- https://matriculasdelmundo.com/en/thailand.html
- https://bkkphotographer.wordpress.com/wp-content/uploads/2009/09/vehicle-registration-plates-of-thailand-v0-2.pdf
- http://tambon.blogspot.com/2010/03/truck-registration-province-codes.html
- http://www.gpstrackingthailand.com/2017/04/blog-post.html
- https://huggingface.co/datasets/kritsangthong/thai-provinces
- https://www.worldlease.co.th/news-2554018.html
- https://www.dlt-inspection.info/dlt/indexn/pdf/2-2022-11-22_15_22.pdf

## Kennzeichen

| Code | Position | Art | Region | Übergeordnete Region | Aktiv | Hinweise |
| --- | --- | --- | --- | --- | --- | --- |
| กรุงเทพมหานคร | suffix | letters | Bangkok | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| สมุทรปราการ | suffix | letters | Samut Prakan | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| นนทบุรี | suffix | letters | Nonthaburi | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| ปทุมธานี | suffix | letters | Pathum Thani | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| พระนครศรีอยุธยา | suffix | letters | Phra Nakhon Si Ayutthaya | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| อ่างทอง | suffix | letters | Ang Thong | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| ลพบุรี | suffix | letters | Lop Buri | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| สิงห์บุรี | suffix | letters | Sing Buri | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| ชัยนาท | suffix | letters | Chai Nat | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| สระบุรี | suffix | letters | Saraburi | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| ชลบุรี | suffix | letters | Chon Buri | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| ระยอง | suffix | letters | Rayong | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| จันทบุรี | suffix | letters | Chanthaburi | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| ตราด | suffix | letters | Trat | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| ฉะเชิงเทรา | suffix | letters | Chachoengsao | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| ปราจีนบุรี | suffix | letters | Prachin Buri | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| นครนายก | suffix | letters | Nakhon Nayok | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| สระแก้ว | suffix | letters | Sa Kaeo | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| นครราชสีมา | suffix | letters | Nakhon Ratchasima | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| บุรีรัมย์ | suffix | letters | Buri Ram | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| สุรินทร์ | suffix | letters | Surin | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| ศรีสะเกษ | suffix | letters | Si Sa Ket | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| อุบลราชธานี | suffix | letters | Ubon Ratchathani | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| ยโสธร | suffix | letters | Yasothon | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| ชัยภูมิ | suffix | letters | Chaiyaphum | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| อำนาจเจริญ | suffix | letters | Amnat Charoen | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| บึงกาฬ | suffix | letters | Bueng Kan | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). Provinz seit 2011. |
| หนองบัวลำภู | suffix | letters | Nong Bua Lam Phu | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| ขอนแก่น | suffix | letters | Khon Kaen | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| อุดรธานี | suffix | letters | Udon Thani | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| เลย | suffix | letters | Loei | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| หนองคาย | suffix | letters | Nong Khai | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| มหาสารคาม | suffix | letters | Maha Sarakham | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| ร้อยเอ็ด | suffix | letters | Roi Et | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| กาฬสินธุ์ | suffix | letters | Kalasin | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| สกลนคร | suffix | letters | Sakon Nakhon | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| นครพนม | suffix | letters | Nakhon Phanom | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| มุกดาหาร | suffix | letters | Mukdahan | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| เชียงใหม่ | suffix | letters | Chiang Mai | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| ลำพูน | suffix | letters | Lamphun | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| ลำปาง | suffix | letters | Lampang | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| อุตรดิตถ์ | suffix | letters | Uttaradit | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| แพร่ | suffix | letters | Phrae | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| น่าน | suffix | letters | Nan | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| พะเยา | suffix | letters | Phayao | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| เชียงราย | suffix | letters | Chiang Rai | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| แม่ฮ่องสอน | suffix | letters | Mae Hong Son | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| นครสวรรค์ | suffix | letters | Nakhon Sawan | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| อุทัยธานี | suffix | letters | Uthai Thani | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| กำแพงเพชร | suffix | letters | Kamphaeng Phet | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| ตาก | suffix | letters | Tak | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| สุโขทัย | suffix | letters | Sukhothai | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| พิษณุโลก | suffix | letters | Phitsanulok | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| พิจิตร | suffix | letters | Phichit | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| เพชรบูรณ์ | suffix | letters | Phetchabun | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| ราชบุรี | suffix | letters | Ratchaburi | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| กาญจนบุรี | suffix | letters | Kanchanaburi | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| สุพรรณบุรี | suffix | letters | Suphan Buri | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| นครปฐม | suffix | letters | Nakhon Pathom | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| สมุทรสาคร | suffix | letters | Samut Sakhon | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| สมุทรสงคราม | suffix | letters | Samut Songkhram | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| เพชรบุรี | suffix | letters | Phetchaburi | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| ประจวบคีรีขันธ์ | suffix | letters | Prachuap Khiri Khan | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| นครศรีธรรมราช | suffix | letters | Nakhon Si Thammarat | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| กระบี่ | suffix | letters | Krabi | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| พังงา | suffix | letters | Phangnga | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| ภูเก็ต | suffix | letters | Phuket | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| สุราษฎร์ธานี | suffix | letters | Surat Thani | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| ระนอง | suffix | letters | Ranong | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| ชุมพร | suffix | letters | Chumphon | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| สงขลา | suffix | letters | Songkhla | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| สตูล | suffix | letters | Satun | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| ตรัง | suffix | letters | Trang | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| พัทลุง | suffix | letters | Phatthalung | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| ปัตตานี | suffix | letters | Pattani | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| ยะลา | suffix | letters | Yala | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). Im Distrikt Betong gibt es zusätzlich das eigene Schild เบตง. |
| นราธิวาส | suffix | letters | Narathiwat | Thailand | ja | Provinzname in Thaischrift unter der Kennnummer (beim Motorrad in der mittleren Zeile). |
| เบตง | suffix | letters | Betong | Yala | ja | Einziger Distrikt mit eigener Zulassungsstelle; Umschrift "Betong" statt Provinzname. |
| 01 | embedded | numbers | Bangkok | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 10 | embedded | numbers | Chai Nat | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 11 | embedded | numbers | Sing Buri | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 12 | embedded | numbers | Lop Buri | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 13 | embedded | numbers | Ang Thong | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 14 | embedded | numbers | Saraburi | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 15 | embedded | numbers | Phra Nakhon Si Ayutthaya | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 16 | embedded | numbers | Pathum Thani | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 17 | embedded | numbers | Nonthaburi | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 18 | embedded | numbers | Samut Prakan | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 20 | embedded | numbers | Nakhon Nayok | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 21 | embedded | numbers | Prachin Buri | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 22 | embedded | numbers | Chachoengsao | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 23 | embedded | numbers | Chon Buri | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 24 | embedded | numbers | Rayong | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 25 | embedded | numbers | Chanthaburi | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 26 | embedded | numbers | Trat | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 27 | embedded | numbers | Sa Kaeo | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 30 | embedded | numbers | Chaiyaphum | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 31 | embedded | numbers | Yasothon | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 32 | embedded | numbers | Ubon Ratchathani | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 33 | embedded | numbers | Si Sa Ket | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 34 | embedded | numbers | Buri Ram | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 35 | embedded | numbers | Nakhon Ratchasima | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 36 | embedded | numbers | Surin | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 37 | embedded | numbers | Amnat Charoen | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 38 | embedded | numbers | Bueng Kan | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). Nur durch matriculasdelmundo als Schildcode belegt. |
| 401 | embedded | numbers | Nong Bua Lam Phu | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). Dreistellig. |
| 40 | embedded | numbers | Nong Khai | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 41 | embedded | numbers | Loei | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 42 | embedded | numbers | Udon Thani | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 43 | embedded | numbers | Nakhon Phanom | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 44 | embedded | numbers | Sakon Nakhon | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 45 | embedded | numbers | Khon Kaen | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 46 | embedded | numbers | Kalasin | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 47 | embedded | numbers | Maha Sarakham | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 48 | embedded | numbers | Roi Et | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 49 | embedded | numbers | Mukdahan | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 50 | embedded | numbers | Chiang Rai | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 51 | embedded | numbers | Mae Hong Son | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 52 | embedded | numbers | Chiang Mai | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 53 | embedded | numbers | Phayao | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 54 | embedded | numbers | Nan | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 55 | embedded | numbers | Lamphun | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 56 | embedded | numbers | Lampang | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 57 | embedded | numbers | Phrae | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 60 | embedded | numbers | Uttaradit | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 61 | embedded | numbers | Sukhothai | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 62 | embedded | numbers | Tak | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 63 | embedded | numbers | Phitsanulok | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 64 | embedded | numbers | Kamphaeng Phet | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 65 | embedded | numbers | Phichit | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 66 | embedded | numbers | Phetchabun | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 67 | embedded | numbers | Nakhon Sawan | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 68 | embedded | numbers | Uthai Thani | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 70 | embedded | numbers | Suphan Buri | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 71 | embedded | numbers | Kanchanaburi | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 72 | embedded | numbers | Nakhon Pathom | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 73 | embedded | numbers | Ratchaburi | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 74 | embedded | numbers | Samut Sakhon | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 75 | embedded | numbers | Samut Songkhram | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 76 | embedded | numbers | Phetchaburi | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 77 | embedded | numbers | Prachuap Khiri Khan | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 80 | embedded | numbers | Chumphon | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 81 | embedded | numbers | Ranong | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 82 | embedded | numbers | Surat Thani | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 83 | embedded | numbers | Phangnga | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 84 | embedded | numbers | Nakhon Si Thammarat | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 85 | embedded | numbers | Krabi | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 86 | embedded | numbers | Phuket | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 90 | embedded | numbers | Phatthalung | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 91 | embedded | numbers | Trang | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 92 | embedded | numbers | Songkhla | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 93 | embedded | numbers | Satun | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 94 | embedded | numbers | Pattani | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 95 | embedded | numbers | Yala | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| 96 | embedded | numbers | Narathiwat | Thailand | ja | Zahlencode der Provinz auf Bus- und Lkw-Schildern (oben rechts, bei Privat-Lkw auch unten rechts). |
| ก.ท. | prefix | letters | Bangkok | Thailand | nein | Historisch bis 1975: senkrecht gestellte Provinzabkürzung links (ก.ท. = Krung Thep). |
| กทม | suffix | letters | Bangkok | Thailand | nein | Historisch 1997 bis 1998: abgekürzter Provinzname statt กรุงเทพมหานคร. |
| ชม | suffix | letters | Chiang Mai | Thailand | nein | Historisch 1997 bis 1998: abgekürzter Provinzname statt เชียงใหม่. |
