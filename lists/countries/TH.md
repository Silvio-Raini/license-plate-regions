# Thailand (TH)

- Continent: Asia
- Records: 158 (155 active, 3 inactive)
- Data: [`TH.json`](../../data/countries/TH.json)
- Notes: [`TH.md`](../../notes/TH.md)
- Sources: [`TH.md`](../../sources/TH.md)

## Further information

# Thailand (TH)

## Current system
Registration is handled by the Department of Land Transport. Passenger cars: series letters and up to four digits, with the province name written out in full in Thai script below; on motorcycles it appears on the middle line. Bus and truck plates additionally bear “THAILAND” and a numeric code for the province.

## Dataset
- 77 province names (76 provinces and Bangkok) plus Betong (a district in Yala), `position: suffix` (below the number; the four permitted values do not include “below”).
- 77 numeric codes for buses/trucks, `position: embedded`. Betong has no numeric code.
- 3 documented historical abbreviations.
- `parent_region` is “Thailand” (no administrative level above the province); for Betong, it is Yala Province.

## Special cases
- The series letters denote the vehicle class, not the region, and are not recorded.
- The numeric codes are identical neither to ISO 3166-2:TH nor to the codes of the Ministry of Interior.
- Plates for use abroad (Latin transliteration with “THAILAND”) show the province's numeric code at the bottom right.

## Gaps
- Province abbreviations before 1975: only ก.ท. is documented; no complete list of the abbreviations used on plates at the time could be found.
- Abbreviated province names were in use from 1997 to 1998; only the examples กทม and ชม are documented.
- Numeric codes: the second source is an observation from 2009 (Fuller). For Bueng Kan (38, since 2011) there is only one plate source; the DLT's GPS system uses a different, three-digit numbering (309 there).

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

## License plate codes

| Code | Position | Type | Region | Parent region | Active | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| กรุงเทพมหานคร | suffix | letters | Bangkok | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| สมุทรปราการ | suffix | letters | Samut Prakan | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| นนทบุรี | suffix | letters | Nonthaburi | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| ปทุมธานี | suffix | letters | Pathum Thani | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| พระนครศรีอยุธยา | suffix | letters | Phra Nakhon Si Ayutthaya | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| อ่างทอง | suffix | letters | Ang Thong | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| ลพบุรี | suffix | letters | Lop Buri | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| สิงห์บุรี | suffix | letters | Sing Buri | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| ชัยนาท | suffix | letters | Chai Nat | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| สระบุรี | suffix | letters | Saraburi | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| ชลบุรี | suffix | letters | Chon Buri | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| ระยอง | suffix | letters | Rayong | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| จันทบุรี | suffix | letters | Chanthaburi | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| ตราด | suffix | letters | Trat | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| ฉะเชิงเทรา | suffix | letters | Chachoengsao | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| ปราจีนบุรี | suffix | letters | Prachin Buri | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| นครนายก | suffix | letters | Nakhon Nayok | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| สระแก้ว | suffix | letters | Sa Kaeo | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| นครราชสีมา | suffix | letters | Nakhon Ratchasima | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| บุรีรัมย์ | suffix | letters | Buri Ram | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| สุรินทร์ | suffix | letters | Surin | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| ศรีสะเกษ | suffix | letters | Si Sa Ket | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| อุบลราชธานี | suffix | letters | Ubon Ratchathani | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| ยโสธร | suffix | letters | Yasothon | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| ชัยภูมิ | suffix | letters | Chaiyaphum | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| อำนาจเจริญ | suffix | letters | Amnat Charoen | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| บึงกาฬ | suffix | letters | Bueng Kan | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). Province since 2011. |
| หนองบัวลำภู | suffix | letters | Nong Bua Lam Phu | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| ขอนแก่น | suffix | letters | Khon Kaen | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| อุดรธานี | suffix | letters | Udon Thani | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| เลย | suffix | letters | Loei | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| หนองคาย | suffix | letters | Nong Khai | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| มหาสารคาม | suffix | letters | Maha Sarakham | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| ร้อยเอ็ด | suffix | letters | Roi Et | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| กาฬสินธุ์ | suffix | letters | Kalasin | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| สกลนคร | suffix | letters | Sakon Nakhon | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| นครพนม | suffix | letters | Nakhon Phanom | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| มุกดาหาร | suffix | letters | Mukdahan | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| เชียงใหม่ | suffix | letters | Chiang Mai | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| ลำพูน | suffix | letters | Lamphun | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| ลำปาง | suffix | letters | Lampang | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| อุตรดิตถ์ | suffix | letters | Uttaradit | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| แพร่ | suffix | letters | Phrae | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| น่าน | suffix | letters | Nan | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| พะเยา | suffix | letters | Phayao | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| เชียงราย | suffix | letters | Chiang Rai | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| แม่ฮ่องสอน | suffix | letters | Mae Hong Son | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| นครสวรรค์ | suffix | letters | Nakhon Sawan | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| อุทัยธานี | suffix | letters | Uthai Thani | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| กำแพงเพชร | suffix | letters | Kamphaeng Phet | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| ตาก | suffix | letters | Tak | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| สุโขทัย | suffix | letters | Sukhothai | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| พิษณุโลก | suffix | letters | Phitsanulok | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| พิจิตร | suffix | letters | Phichit | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| เพชรบูรณ์ | suffix | letters | Phetchabun | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| ราชบุรี | suffix | letters | Ratchaburi | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| กาญจนบุรี | suffix | letters | Kanchanaburi | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| สุพรรณบุรี | suffix | letters | Suphan Buri | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| นครปฐม | suffix | letters | Nakhon Pathom | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| สมุทรสาคร | suffix | letters | Samut Sakhon | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| สมุทรสงคราม | suffix | letters | Samut Songkhram | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| เพชรบุรี | suffix | letters | Phetchaburi | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| ประจวบคีรีขันธ์ | suffix | letters | Prachuap Khiri Khan | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| นครศรีธรรมราช | suffix | letters | Nakhon Si Thammarat | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| กระบี่ | suffix | letters | Krabi | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| พังงา | suffix | letters | Phangnga | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| ภูเก็ต | suffix | letters | Phuket | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| สุราษฎร์ธานี | suffix | letters | Surat Thani | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| ระนอง | suffix | letters | Ranong | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| ชุมพร | suffix | letters | Chumphon | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| สงขลา | suffix | letters | Songkhla | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| สตูล | suffix | letters | Satun | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| ตรัง | suffix | letters | Trang | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| พัทลุง | suffix | letters | Phatthalung | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| ปัตตานี | suffix | letters | Pattani | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| ยะลา | suffix | letters | Yala | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). Betong District additionally has its own plate, เบตง. |
| นราธิวาส | suffix | letters | Narathiwat | Thailand | yes | Province name in Thai script below the registration number (on the middle line on motorcycles). |
| เบตง | suffix | letters | Betong | Yala | yes | Only district with its own registration office; transliteration “Betong” instead of the province name. |
| 01 | embedded | numbers | Bangkok | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 10 | embedded | numbers | Chai Nat | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 11 | embedded | numbers | Sing Buri | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 12 | embedded | numbers | Lop Buri | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 13 | embedded | numbers | Ang Thong | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 14 | embedded | numbers | Saraburi | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 15 | embedded | numbers | Phra Nakhon Si Ayutthaya | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 16 | embedded | numbers | Pathum Thani | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 17 | embedded | numbers | Nonthaburi | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 18 | embedded | numbers | Samut Prakan | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 20 | embedded | numbers | Nakhon Nayok | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 21 | embedded | numbers | Prachin Buri | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 22 | embedded | numbers | Chachoengsao | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 23 | embedded | numbers | Chon Buri | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 24 | embedded | numbers | Rayong | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 25 | embedded | numbers | Chanthaburi | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 26 | embedded | numbers | Trat | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 27 | embedded | numbers | Sa Kaeo | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 30 | embedded | numbers | Chaiyaphum | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 31 | embedded | numbers | Yasothon | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 32 | embedded | numbers | Ubon Ratchathani | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 33 | embedded | numbers | Si Sa Ket | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 34 | embedded | numbers | Buri Ram | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 35 | embedded | numbers | Nakhon Ratchasima | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 36 | embedded | numbers | Surin | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 37 | embedded | numbers | Amnat Charoen | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 38 | embedded | numbers | Bueng Kan | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). Documented as a plate code only by matriculasdelmundo. |
| 401 | embedded | numbers | Nong Bua Lam Phu | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). Three digits. |
| 40 | embedded | numbers | Nong Khai | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 41 | embedded | numbers | Loei | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 42 | embedded | numbers | Udon Thani | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 43 | embedded | numbers | Nakhon Phanom | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 44 | embedded | numbers | Sakon Nakhon | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 45 | embedded | numbers | Khon Kaen | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 46 | embedded | numbers | Kalasin | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 47 | embedded | numbers | Maha Sarakham | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 48 | embedded | numbers | Roi Et | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 49 | embedded | numbers | Mukdahan | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 50 | embedded | numbers | Chiang Rai | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 51 | embedded | numbers | Mae Hong Son | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 52 | embedded | numbers | Chiang Mai | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 53 | embedded | numbers | Phayao | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 54 | embedded | numbers | Nan | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 55 | embedded | numbers | Lamphun | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 56 | embedded | numbers | Lampang | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 57 | embedded | numbers | Phrae | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 60 | embedded | numbers | Uttaradit | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 61 | embedded | numbers | Sukhothai | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 62 | embedded | numbers | Tak | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 63 | embedded | numbers | Phitsanulok | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 64 | embedded | numbers | Kamphaeng Phet | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 65 | embedded | numbers | Phichit | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 66 | embedded | numbers | Phetchabun | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 67 | embedded | numbers | Nakhon Sawan | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 68 | embedded | numbers | Uthai Thani | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 70 | embedded | numbers | Suphan Buri | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 71 | embedded | numbers | Kanchanaburi | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 72 | embedded | numbers | Nakhon Pathom | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 73 | embedded | numbers | Ratchaburi | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 74 | embedded | numbers | Samut Sakhon | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 75 | embedded | numbers | Samut Songkhram | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 76 | embedded | numbers | Phetchaburi | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 77 | embedded | numbers | Prachuap Khiri Khan | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 80 | embedded | numbers | Chumphon | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 81 | embedded | numbers | Ranong | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 82 | embedded | numbers | Surat Thani | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 83 | embedded | numbers | Phangnga | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 84 | embedded | numbers | Nakhon Si Thammarat | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 85 | embedded | numbers | Krabi | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 86 | embedded | numbers | Phuket | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 90 | embedded | numbers | Phatthalung | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 91 | embedded | numbers | Trang | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 92 | embedded | numbers | Songkhla | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 93 | embedded | numbers | Satun | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 94 | embedded | numbers | Pattani | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 95 | embedded | numbers | Yala | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| 96 | embedded | numbers | Narathiwat | Thailand | yes | Numeric code of the province on bus and truck plates (top right; on private trucks also bottom right). |
| ก.ท. | prefix | letters | Bangkok | Thailand | no | Historical, until 1975: vertically arranged province abbreviation on the left (ก.ท. = Krung Thep). |
| กทม | suffix | letters | Bangkok | Thailand | no | Historical, 1997 to 1998: abbreviated province name instead of กรุงเทพมหานคร. |
| ชม | suffix | letters | Chiang Mai | Thailand | no | Historical, 1997 to 1998: abbreviated province name instead of เชียงใหม่. |
