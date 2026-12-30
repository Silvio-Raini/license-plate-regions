# Thailand (TH)

- Continent: Asia
- Records: 158 (155 active, 3 inactive)
- Data: [`TH.json`](../../data/countries/TH.json)
- Notes: [`TH.md`](../../notes/TH.md)
- Sources: [`TH.md`](../../sources/TH.md)

## Further information

# Thailand (TH)

## Current system
Registration by the Department of Land Transport. Cars: serial letters and up to four digits, including the full province name in Thai script; on the motorcycle it is in the middle row. Bus and truck plates also have “THAILAND” and a provincial numeric code.

## Dataset
- 77 province names (76 provinces and Bangkok) plus Betong (district in Yala), `position: suffix` (below the number; the four allowed values have no "below").
- 77 number codes for bus/truck, `position: embedded`. Betong does not have a numerical code.
- 3 documented historical abbreviations.
- `parent_region` is "Thailand" (no administrative level above province); near Betong the province of Yala.

## Special cases
- The serial letters indicate the vehicle class, not the region, and are not recorded.
- The numerical codes are not identical to ISO 3166-2:TH or the Ministry of the Interior codes.
- Foreign plates (Latin transliteration with "THAILAND") show the province number code at the bottom right.

## Gaps
- Provincial abbreviations before 1975: only ก.ท. is documented; A complete list of the abbreviations used on plates at the time was not found.
- Abbreviated provincial names were in use in 1997-1998; Only the examples กทม and ชม are documented.
- Numerical codes: second source is an observation from 2009 (Fuller). For Bueng Kan (38, since 2011) there is only one source of plate; the DLT GPS system uses a different, three-digit count (there 309).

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

| Code | Position | Type | Region | Parent region | Active | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| กรุงเทพมหานคร | suffix | letters | Bangkok | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| สมุทรปราการ | suffix | letters | Samut Prakan | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| นนทบุรี | suffix | letters | Nonthaburi | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| ปทุมธานี | suffix | letters | Pathum Thani | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| พระนครศรีอยุธยา | suffix | letters | Phra Nakhon Si Ayutthaya | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| อ่างทอง | suffix | letters | Ang Thong | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| ลพบุรี | suffix | letters | Lop Buri | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| สิงห์บุรี | suffix | letters | Sing Buri | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| ชัยนาท | suffix | letters | Chai Nat | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| สระบุรี | suffix | letters | Saraburi | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| ชลบุรี | suffix | letters | Chon Buri | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| ระยอง | suffix | letters | Rayong | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| จันทบุรี | suffix | letters | Chanthaburi | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| ตราด | suffix | letters | Trat | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| ฉะเชิงเทรา | suffix | letters | Chachoengsao | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| ปราจีนบุรี | suffix | letters | Prachin Buri | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| นครนายก | suffix | letters | Nakhon Nayok | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| สระแก้ว | suffix | letters | Sa Kaeo | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| นครราชสีมา | suffix | letters | Nakhon Ratchasima | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| บุรีรัมย์ | suffix | letters | Buri Ram | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| สุรินทร์ | suffix | letters | Surin | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| ศรีสะเกษ | suffix | letters | Si Sa Ket | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| อุบลราชธานี | suffix | letters | Ubon Ratchathani | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| ยโสธร | suffix | letters | Yasothon | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| ชัยภูมิ | suffix | letters | Chaiyaphum | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| อำนาจเจริญ | suffix | letters | Amnat Charoen | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| บึงกาฬ | suffix | letters | Bueng Kan | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). Province since 2011. |
| หนองบัวลำภู | suffix | letters | Nong Bua Lam Phu | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| ขอนแก่น | suffix | letters | Khon Kaen | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| อุดรธานี | suffix | letters | Udon Thani | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| เลย | suffix | letters | Loei | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| หนองคาย | suffix | letters | Nong Khai | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| มหาสารคาม | suffix | letters | Maha Sarakham | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| ร้อยเอ็ด | suffix | letters | Roi Et | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| กาฬสินธุ์ | suffix | letters | Kalasin | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| สกลนคร | suffix | letters | Sakon Nakhon | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| นครพนม | suffix | letters | Nakhon Phanom | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| มุกดาหาร | suffix | letters | Mukdahan | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| เชียงใหม่ | suffix | letters | Chiang Mai | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| ลำพูน | suffix | letters | Lamphun | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| ลำปาง | suffix | letters | Lampang | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| อุตรดิตถ์ | suffix | letters | Uttaradit | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| แพร่ | suffix | letters | Phrae | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| น่าน | suffix | letters | Nan | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| พะเยา | suffix | letters | Phayao | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| เชียงราย | suffix | letters | Chiang Rai | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| แม่ฮ่องสอน | suffix | letters | Mae Hong Son | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| นครสวรรค์ | suffix | letters | Nakhon Sawan | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| อุทัยธานี | suffix | letters | Uthai Thani | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| กำแพงเพชร | suffix | letters | Kamphaeng Phet | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| ตาก | suffix | letters | Tak | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| สุโขทัย | suffix | letters | Sukhothai | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| พิษณุโลก | suffix | letters | Phitsanulok | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| พิจิตร | suffix | letters | Phichit | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| เพชรบูรณ์ | suffix | letters | Phetchabun | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| ราชบุรี | suffix | letters | Ratchaburi | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| กาญจนบุรี | suffix | letters | Kanchanaburi | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| สุพรรณบุรี | suffix | letters | Suphan Buri | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| นครปฐม | suffix | letters | Nakhon Pathom | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| สมุทรสาคร | suffix | letters | Samut Sakhon | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| สมุทรสงคราม | suffix | letters | Samut Songkhram | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| เพชรบุรี | suffix | letters | Phetchaburi | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| ประจวบคีรีขันธ์ | suffix | letters | Prachuap Khiri Khan | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| นครศรีธรรมราช | suffix | letters | Nakhon Si Thammarat | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| กระบี่ | suffix | letters | Krabi | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| พังงา | suffix | letters | Phangnga | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| ภูเก็ต | suffix | letters | Phuket | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| สุราษฎร์ธานี | suffix | letters | Surat Thani | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| ระนอง | suffix | letters | Ranong | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| ชุมพร | suffix | letters | Chumphon | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| สงขลา | suffix | letters | Songkhla | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| สตูล | suffix | letters | Satun | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| ตรัง | suffix | letters | Trang | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| พัทลุง | suffix | letters | Phatthalung | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| ปัตตานี | suffix | letters | Pattani | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| ยะลา | suffix | letters | Yala | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). In the Betong district there is also its own plate เบตง. |
| นราธิวาส | suffix | letters | Narathiwat | Thailand | yes | Province name in Thai script under the identification number (on the motorcycle in the middle line). |
| เบตง | suffix | letters | Betong | Yala | yes | Only district with its own registrations office; Inscription “Betong” instead of province name. |
| 01 | embedded | numbers | Bangkok | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 10 | embedded | numbers | Chai Nat | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 11 | embedded | numbers | Sing Buri | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 12 | embedded | numbers | Lop Buri | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 13 | embedded | numbers | Ang Thong | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 14 | embedded | numbers | Saraburi | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 15 | embedded | numbers | Phra Nakhon Si Ayutthaya | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 16 | embedded | numbers | Pathum Thani | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 17 | embedded | numbers | Nonthaburi | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 18 | embedded | numbers | Samut Prakan | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 20 | embedded | numbers | Nakhon Nayok | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 21 | embedded | numbers | Prachin Buri | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 22 | embedded | numbers | Chachoengsao | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 23 | embedded | numbers | Chon Buri | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 24 | embedded | numbers | Rayong | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 25 | embedded | numbers | Chanthaburi | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 26 | embedded | numbers | Trat | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 27 | embedded | numbers | Sa Kaeo | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 30 | embedded | numbers | Chaiyaphum | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 31 | embedded | numbers | Yasothon | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 32 | embedded | numbers | Ubon Ratchathani | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 33 | embedded | numbers | Si Sa Ket | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 34 | embedded | numbers | Buri Ram | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 35 | embedded | numbers | Nakhon Ratchasima | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 36 | embedded | numbers | Surin | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 37 | embedded | numbers | Amnat Charoen | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 38 | embedded | numbers | Bueng Kan | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). Only evidenced by matriculasdelmundo as a plate code. |
| 401 | embedded | numbers | Nong Bua Lam Phu | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). Three digits. |
| 40 | embedded | numbers | Nong Khai | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 41 | embedded | numbers | Loei | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 42 | embedded | numbers | Udon Thani | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 43 | embedded | numbers | Nakhon Phanom | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 44 | embedded | numbers | Sakon Nakhon | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 45 | embedded | numbers | Khon Kaen | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 46 | embedded | numbers | Kalasin | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 47 | embedded | numbers | Maha Sarakham | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 48 | embedded | numbers | Roi Et | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 49 | embedded | numbers | Mukdahan | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 50 | embedded | numbers | Chiang Rai | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 51 | embedded | numbers | Mae Hong Son | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 52 | embedded | numbers | Chiang Mai | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 53 | embedded | numbers | Phayao | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 54 | embedded | numbers | Nan | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 55 | embedded | numbers | Lamphun | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 56 | embedded | numbers | Lampang | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 57 | embedded | numbers | Phrae | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 60 | embedded | numbers | Uttaradit | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 61 | embedded | numbers | Sukhothai | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 62 | embedded | numbers | Tak | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 63 | embedded | numbers | Phitsanulok | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 64 | embedded | numbers | Kamphaeng Phet | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 65 | embedded | numbers | Phichit | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 66 | embedded | numbers | Phetchabun | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 67 | embedded | numbers | Nakhon Sawan | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 68 | embedded | numbers | Uthai Thani | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 70 | embedded | numbers | Suphan Buri | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 71 | embedded | numbers | Kanchanaburi | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 72 | embedded | numbers | Nakhon Pathom | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 73 | embedded | numbers | Ratchaburi | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 74 | embedded | numbers | Samut Sakhon | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 75 | embedded | numbers | Samut Songkhram | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 76 | embedded | numbers | Phetchaburi | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 77 | embedded | numbers | Prachuap Khiri Khan | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 80 | embedded | numbers | Chumphon | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 81 | embedded | numbers | Ranong | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 82 | embedded | numbers | Surat Thani | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 83 | embedded | numbers | Phangnga | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 84 | embedded | numbers | Nakhon Si Thammarat | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 85 | embedded | numbers | Krabi | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 86 | embedded | numbers | Phuket | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 90 | embedded | numbers | Phatthalung | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 91 | embedded | numbers | Trang | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 92 | embedded | numbers | Songkhla | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 93 | embedded | numbers | Satun | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 94 | embedded | numbers | Pattani | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 95 | embedded | numbers | Yala | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| 96 | embedded | numbers | Narathiwat | Thailand | yes | Provincial numerical code on bus and truck plates (top right, also bottom right for private trucks). |
| ก.ท. | prefix | letters | Bangkok | Thailand | no | Historically until 1975: vertical provincial abbreviation on the left (ก.ท. = Krung Thep). |
| กทม | suffix | letters | Bangkok | Thailand | no | Historically 1997 to 1998: abbreviated province name instead of กรุงเทพมหานคร. |
| ชม | suffix | letters | Chiang Mai | Thailand | no | Historically 1997 to 1998: abbreviated province name instead of เชียงใหม่. |
