# Myanmar (Burma) (MM)

- Continent: Asia
- Records: 345 (345 active, 0 inactive)
- Data: [`MM.json`](../../data/countries/MM.json)
- Notes: [`MM.md`](../../notes/MM.md)
- Sources: [`MM.md`](../../sources/MM.md)

## Further information

# Myanmar (Burma) (MM)

## Current system
Approval by the Road Transport Administration Department. As of July 1, 2021, the top line includes a three-letter region code, a hyphen and the township number, for example YGN-38, followed by serial number and vehicle designation. Latin region codes have been valid since September 2013; from 2013 to 2021 without township number. There are 15 region codes: seven regions, seven states and Naypyidaw.

## Dataset
- 15 region codes, `position: prefix`, `code_type: letters`.
- BYG 1–26, BGO 1–28, CHN 1–9, KYH 1–7, KCN 1–18, KN 1–7, MGY 1–25, MDY 1–28, MON 1–10, NPW 1–8, RKE 1–17, SGG 1–37, SHN 1–55, TNI 1–10, YGN 1–45. `position: prefix`, `code_type: alphanumeric`.
- `parent_region` of the region codes is "Myanmar"; for the township codes, the region or the state.
- Naypyidaw: NPW. OpenVan also names NPT; Wikipedia, globallicenseplates and the township lists use NPW.

## s ## List corrections
- BGO was printed in the township lists partly as BG0.
- MGY-16 Salin: both lists print MGY-15; the atomic number is 16, the nearest code MGY-17.
- AYY-23 Myanaung: both lists print AYY32; the atomic number is 23, the neighbors are AYY-22 and AYY-24.
- SHN-4 is listed as <0xE1><0x80><0x81><0xE1><0x80><0x84><0xE1><0x80><0xBA><0xE1><0x80><0x81><0xE1><0x80><0xBB><0xE1><0x80><0xAD><0xE1><0x80><0xAF>. City Population refers to the township Nawnghkio as <0xE1><0x80><0x94><0xE1><0x80><0xB1><0xE1><0x80><0xAC><0xE1><0x80><0x84><0xE1><0x80><0xBA><0xE1><0x80><0x81><0xE1><0x80><0xBB><0xE1><0x80><0xAD><0xE1><0x80><0xAF>. The equivalence is not proven; `region_name` repeats the code.

## Not recorded
- Diplomats (CD), UN, IO, religious series RLG and hearses HSE.
- Wa-State signs that start with W and have their own design.
- serial letters and colors of the vehicle class.

## Gaps
- Discovery - 1999-2013: Burmese script signs. OpenVan says the region name was on the sign.
- The Township List dated July 1, 2021 is titled as a proposal; the Wikipedia examples and the list dated March 12, 20023 are the same for the other regions; the 2023 list omits Shan and Tanintharyi; there is only the 2021 list.
- YGN-6 Hlaingthaya: divided in East and West since 2020. The sign lists and the Yangon government site have the undivided name.
- YGN-37 Seikkan: Wikipedia calls the 2020 resolution, and the sign lists and the Yangon government site continue the name.
- Some township names differ from the administrative spelling in the sign list; the deviations are in `notes`.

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

## Codes

| Code | Position | Type | Region | Parent region | Active | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| AYY | prefix | letters | Ayeyarwady | Myanmar | yes | Three-letter region code on the top line. Since September 2013 in Latin script; The township number has followed since July 1, 2021. |
| BGO | prefix | letters | Bago | Myanmar | yes | Three-letter region code on the top line. Since September 2013 in Latin script; The township number has followed since July 1, 2021. |
| CHN | prefix | letters | Chin | Myanmar | yes | Three-letter region code on the top line. Since September 2013 in Latin script; The township number has followed since July 1, 2021. |
| KYH | prefix | letters | Kayah | Myanmar | yes | Three-letter region code on the top line. Since September 2013 in Latin script; The township number has followed since July 1, 2021. |
| KCN | prefix | letters | Kachin | Myanmar | yes | Three-letter region code on the top line. Since September 2013 in Latin script; The township number has followed since July 1, 2021. |
| KYN | prefix | letters | Kayin | Myanmar | yes | Three-letter region code on the top line. Since September 2013 in Latin script; The township number has followed since July 1, 2021. |
| MGY | prefix | letters | Magway | Myanmar | yes | Three-letter region code on the top line. Since September 2013 in Latin script; The township number has followed since July 1, 2021. |
| MDY | prefix | letters | Mandalay | Myanmar | yes | Three-letter region code on the top line. Since September 2013 in Latin script; The township number has followed since July 1, 2021. |
| MON | prefix | letters | Mon | Myanmar | yes | Three-letter region code on the top line. Since September 2013 in Latin script; The township number has followed since July 1, 2021. |
| NPW | prefix | letters | Naypyidaw | Myanmar | yes | Three-letter region code on the top line. Since September 2013 in Latin script; The township number has followed since July 1, 2021. |
| RKE | prefix | letters | Rakhine | Myanmar | yes | Three-letter region code on the top line. Since September 2013 in Latin script; The township number has followed since July 1, 2021. |
| SGG | prefix | letters | Sagaing | Myanmar | yes | Three-letter region code on the top line. Since September 2013 in Latin script; The township number has followed since July 1, 2021. |
| SHN | prefix | letters | Shan | Myanmar | yes | Three-letter region code on the top line. Since September 2013 in Latin script; The township number has followed since July 1, 2021. |
| TNI | prefix | letters | Tanintharyi | Myanmar | yes | Three-letter region code on the top line. Since September 2013 in Latin script; The township number has followed since July 1, 2021. |
| YGN | prefix | letters | Yangon | Myanmar | yes | Three-letter region code on the top line. Since September 2013 in Latin script; The township number has followed since July 1, 2021. |
| KCN-1 | prefix | alphanumeric | Kawnglanghpu | Kachin State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ခေါင်လန်ဖူး. |
| KCN-2 | prefix | alphanumeric | Sumprabum | Kachin State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ဆွမ်ပရာဘွမ်. |
| KCN-3 | prefix | alphanumeric | Nogmung | Kachin State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: နောင်မွန်း. |
| KCN-4 | prefix | alphanumeric | Putao | Kachin State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ပူတာအို. |
| KCN-5 | prefix | alphanumeric | Machanbaw | Kachin State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: မချမ်းဘော. |
| KCN-6 | prefix | alphanumeric | Bhamo | Kachin State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ဗန်းမော်. |
| KCN-7 | prefix | alphanumeric | Mansi | Kachin State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: မံစီ. |
| KCN-8 | prefix | alphanumeric | Momauk | Kachin State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: မိုးမောက်. |
| KCN-9 | prefix | alphanumeric | Shwegu | Kachin State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ရွှေကူ. |
| KCN-10 | prefix | alphanumeric | Hpakant | Kachin State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ဖားကန့်. |
| KCN-11 | prefix | alphanumeric | Mogaung | Kachin State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: မိုးကောင်း. |
| KCN-12 | prefix | alphanumeric | Mohnyin | Kachin State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: မိုးညှင်း. |
| KCN-13 | prefix | alphanumeric | Chipwi | Kachin State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ချီဖွေ. |
| KCN-14 | prefix | alphanumeric | Hsawlaw | Kachin State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ဆော့လော်. |
| KCN-15 | prefix | alphanumeric | Tanai | Kachin State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: တနိုင်း. |
| KCN-16 | prefix | alphanumeric | Myitkyina | Kachin State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: မြစ်ကြီးနား. |
| KCN-17 | prefix | alphanumeric | Waingmaw | Kachin State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ဝိုင်းမော်. |
| KCN-18 | prefix | alphanumeric | Injangyang | Kachin State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: အင်ဂျန်းယန်. |
| KYH-1 | prefix | alphanumeric | Hpasawng | Kayah State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ဖားဆောင်း. |
| KYH-2 | prefix | alphanumeric | Bawlakhe | Kayah State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ဘောလခဲ့. list form ဘောလခဲ့; Administrative name ဘောလခဲ. |
| KYH-3 | prefix | alphanumeric | Mese | Kayah State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: မယ်စဲ. |
| KYH-4 | prefix | alphanumeric | Demoso | Kayah State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ဒီးမော့ဆို. |
| KYH-5 | prefix | alphanumeric | Hpruso | Kayah State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ဖရူဆို. |
| KYH-6 | prefix | alphanumeric | Shadaw | Kayah State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ရှားတော. |
| KYH-7 | prefix | alphanumeric | Loikaw | Kayah State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: လွိုင်ကော်. |
| KYN-1 | prefix | alphanumeric | Kawkareik | Kayin State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ကော့ကရိတ်. |
| KYN-2 | prefix | alphanumeric | Kyainseikgyi | Kayin State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ကြာအင်းဆိပ်ကြီး. |
| KYN-3 | prefix | alphanumeric | Hpapun | Kayin State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ဖာပွန်. |
| KYN-4 | prefix | alphanumeric | Hpa-An | Kayin State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ဘားအံ. |
| KYN-5 | prefix | alphanumeric | Hlaingbwe | Kayin State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: လှိုင်းဘွဲ့. |
| KYN-6 | prefix | alphanumeric | Thandaunggyi | Kayin State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: သံတောင်ကြီး. |
| KYN-7 | prefix | alphanumeric | Myawaddy | Kayin State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: မြဝတီ. |
| CHN-1 | prefix | alphanumeric | Tedim | Chin State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: တီးတိန်. |
| CHN-2 | prefix | alphanumeric | Tonzang | Chin State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: တွန်းဇန်. |
| CHN-3 | prefix | alphanumeric | Falam | Chin State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ဖလမ်း. |
| CHN-4 | prefix | alphanumeric | Kanpetlet | Chin State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ကန်ပက်လက်. |
| CHN-5 | prefix | alphanumeric | Paletwa | Chin State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ပလက်ဝ. |
| CHN-6 | prefix | alphanumeric | Matupi | Chin State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: မတူပီ. |
| CHN-7 | prefix | alphanumeric | Mindat | Chin State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: မင်းတပ်. |
| CHN-8 | prefix | alphanumeric | Thantlang | Chin State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ထန်တလန်. |
| CHN-9 | prefix | alphanumeric | Hakha | Chin State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ဟားခါး. |
| SGG-1 | prefix | alphanumeric | Kale | Sagaing Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ကလေး. |
| SGG-2 | prefix | alphanumeric | Kalewa | Sagaing Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ကလေးဝ. |
| SGG-3 | prefix | alphanumeric | Mingin | Sagaing Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: မင်းကင်း. |
| SGG-4 | prefix | alphanumeric | Katha | Sagaing Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ကသာ. |
| SGG-5 | prefix | alphanumeric | Kawlin | Sagaing Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ကောလင်း. |
| SGG-6 | prefix | alphanumeric | Tigyaing | Sagaing Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ထီးချိုင့်. |
| SGG-7 | prefix | alphanumeric | Pinlebu | Sagaing Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ပင်လည်ဘူး. |
| SGG-8 | prefix | alphanumeric | Banmauk | Sagaing Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ဗန်းမောက်. |
| SGG-9 | prefix | alphanumeric | Wuntho | Sagaing Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ဝန်းသို. |
| SGG-10 | prefix | alphanumeric | Indaw | Sagaing Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: အင်းတော်. |
| SGG-11 | prefix | alphanumeric | Kanbalu | Sagaing Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ကန့်ဘလူ. |
| SGG-12 | prefix | alphanumeric | Kyunhla | Sagaing Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ကျွန်းလှ. |
| SGG-13 | prefix | alphanumeric | Taze | Sagaing Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: တန့်ဆည်. |
| SGG-14 | prefix | alphanumeric | Ye-U | Sagaing Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ရေဦး. |
| SGG-15 | prefix | alphanumeric | Hkamti | Sagaing Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ခန္တီး. |
| SGG-16 | prefix | alphanumeric | Nanyun | Sagaing Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: နန်းယွန်း. |
| SGG-17 | prefix | alphanumeric | Lahe | Sagaing Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: လဟယ်. |
| SGG-18 | prefix | alphanumeric | Leshi | Sagaing Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: လေရှီး. |
| SGG-19 | prefix | alphanumeric | Homalin | Sagaing Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ဟုမ္မလင်း. |
| SGG-20 | prefix | alphanumeric | Sagaing | Sagaing Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: စစ်ကိုင်း. |
| SGG-21 | prefix | alphanumeric | Myinmu | Sagaing Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: မြင်းမူ. |
| SGG-22 | prefix | alphanumeric | Myaung | Sagaing Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: မြောင်. |
| SGG-23 | prefix | alphanumeric | Tamu | Sagaing Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: တမူး. |
| SGG-24 | prefix | alphanumeric | Paungbyin | Sagaing Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ဖောင်းပြင်. |
| SGG-25 | prefix | alphanumeric | Mawlaik | Sagaing Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: မော်လိုက်. |
| SGG-26 | prefix | alphanumeric | Chaung-U | Sagaing Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ချောင်းဦး. |
| SGG-27 | prefix | alphanumeric | Budalin | Sagaing Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ဘုတလင်. |
| SGG-28 | prefix | alphanumeric | Monywa | Sagaing Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: မုံရွာ. |
| SGG-29 | prefix | alphanumeric | Ayadaw | Sagaing Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: အရာတော်. |
| SGG-30 | prefix | alphanumeric | Kani | Sagaing Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ကနီ. |
| SGG-31 | prefix | alphanumeric | Salingyi | Sagaing Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ဆားလင်းကြီး. |
| SGG-32 | prefix | alphanumeric | Pale | Sagaing Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ပုလဲ. |
| SGG-33 | prefix | alphanumeric | Yinmabin | Sagaing Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ယင်းမာပင်. |
| SGG-34 | prefix | alphanumeric | Khin-U | Sagaing Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ခင်ဦး. |
| SGG-35 | prefix | alphanumeric | Tabayin | Sagaing Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ဒီပဲယင်း. |
| SGG-36 | prefix | alphanumeric | Shwebo | Sagaing Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ရွှေဘို. |
| SGG-37 | prefix | alphanumeric | Wetlet | Sagaing Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ဝက်လက်. |
| TNI-1 | prefix | alphanumeric | Kawthaung | Tanintharyi Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ကော့သောင်း. For Shan and Tanintharyi, only the list from July 1, 2021 is available. |
| TNI-2 | prefix | alphanumeric | Bokpyin | Tanintharyi Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ဘုတ်ပြင်း. For Shan and Tanintharyi, only the list from July 1, 2021 is available. |
| TNI-3 | prefix | alphanumeric | Dawei | Tanintharyi Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ထားဝယ်. For Shan and Tanintharyi, only the list from July 1, 2021 is available. |
| TNI-4 | prefix | alphanumeric | Yebyu | Tanintharyi Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ရေဖြူ. For Shan and Tanintharyi, only the list from July 1, 2021 is available. |
| TNI-5 | prefix | alphanumeric | Launglon | Tanintharyi Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: လောင်းလုံး. For Shan and Tanintharyi, only the list from July 1, 2021 is available. |
| TNI-6 | prefix | alphanumeric | Thayetchaung | Tanintharyi Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: သရက်ချောင်း. For Shan and Tanintharyi, only the list from July 1, 2021 is available. |
| TNI-7 | prefix | alphanumeric | Kyunsu | Tanintharyi Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ကျွန်းစု. For Shan and Tanintharyi, only the list from July 1, 2021 is available. |
| TNI-8 | prefix | alphanumeric | Tanintharyi | Tanintharyi Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: တနင်္သာရီ. For Shan and Tanintharyi, only the list from July 1, 2021 is available. |
| TNI-9 | prefix | alphanumeric | Palaw | Tanintharyi Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ပုလော. For Shan and Tanintharyi, only the list from July 1, 2021 is available. |
| TNI-10 | prefix | alphanumeric | Myeik | Tanintharyi Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: မြိတ်. For Shan and Tanintharyi, only the list from July 1, 2021 is available. |
| BGO-1 | prefix | alphanumeric | Kyaukkyi | Bago Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ကျောက်ကြီး. |
| BGO-2 | prefix | alphanumeric | Taungoo | Bago Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: တောင်ငူ. |
| BGO-3 | prefix | alphanumeric | Htantabin | Bago Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ထန်းတပင်. |
| BGO-4 | prefix | alphanumeric | Pyu | Bago Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ဖြူး. |
| BGO-5 | prefix | alphanumeric | Yedashe | Bago Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ရေတာရှည်. |
| BGO-6 | prefix | alphanumeric | Oktwin | Bago Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: အုတ်တွင်း. |
| BGO-7 | prefix | alphanumeric | Kawa | Bago Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ကဝ. |
| BGO-8 | prefix | alphanumeric | Kyauktaga | Bago Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ကျောက်တံခါး. |
| BGO-9 | prefix | alphanumeric | Nyaunglebin | Bago Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ညောင်လေးပင်. |
| BGO-10 | prefix | alphanumeric | Daik-U | Bago Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ဒိုက်ဦး. |
| BGO-11 | prefix | alphanumeric | Bago | Bago Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ပဲခူး. |
| BGO-12 | prefix | alphanumeric | Shwegyin | Bago Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ရွှေကျင်. |
| BGO-13 | prefix | alphanumeric | Waw | Bago Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ဝေါ. |
| BGO-14 | prefix | alphanumeric | Thanatpin | Bago Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: သနပ်ပင်. |
| BGO-15 | prefix | alphanumeric | Paukkhaung | Bago Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ပေါက်ခေါင်း. |
| BGO-16 | prefix | alphanumeric | Paungde | Bago Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ပေါင်းတည်. |
| BGO-17 | prefix | alphanumeric | Padaung | Bago Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ပန်းတောင်း. |
| BGO-18 | prefix | alphanumeric | Pyay | Bago Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ပြည်. |
| BGO-19 | prefix | alphanumeric | Shwedaung | Bago Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ရွှေတောင်. |
| BGO-20 | prefix | alphanumeric | Thegon | Bago Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: သဲကုန်း. |
| BGO-21 | prefix | alphanumeric | Gyobingauk | Bago Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ကြို့ပင်ကောက်. |
| BGO-22 | prefix | alphanumeric | Zigon | Bago Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ဇီးကုန်း. |
| BGO-23 | prefix | alphanumeric | Nattalin | Bago Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: နတ်တလင်း. |
| BGO-24 | prefix | alphanumeric | Monyo | Bago Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: မိုးညို. |
| BGO-25 | prefix | alphanumeric | Minhla | Bago Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: မင်းလှ. |
| BGO-26 | prefix | alphanumeric | Letpadan | Bago Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: လက်ပံတန်း. |
| BGO-27 | prefix | alphanumeric | Thayarwady | Bago Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: သာယာဝတီ. |
| BGO-28 | prefix | alphanumeric | Okpho | Bago Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: အုတ်ဖို. |
| MGY-1 | prefix | alphanumeric | Gangaw | Magway Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ဂန့်ဂေါ. |
| MGY-2 | prefix | alphanumeric | Saw | Magway Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ဆော. |
| MGY-3 | prefix | alphanumeric | Tilin | Magway Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ထီးလင်း. |
| MGY-4 | prefix | alphanumeric | Seikphyu | Magway Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ဆိပ်ဖြူ. |
| MGY-5 | prefix | alphanumeric | Pakokku | Magway Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ပခုက္ကူ. |
| MGY-6 | prefix | alphanumeric | Pauk | Magway Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ပေါက်. |
| MGY-7 | prefix | alphanumeric | Myaing | Magway Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: မြိုင်. |
| MGY-8 | prefix | alphanumeric | Yesagyo | Magway Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ရေစကြို. |
| MGY-9 | prefix | alphanumeric | Chauk | Magway Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ချောက်. |
| MGY-10 | prefix | alphanumeric | Taungdwingyi | Magway Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: တောင်တွင်းကြီး. |
| MGY-11 | prefix | alphanumeric | Natmauk | Magway Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: နတ်မောက်. |
| MGY-12 | prefix | alphanumeric | Magway | Magway Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: မကွေး. |
| MGY-13 | prefix | alphanumeric | Myothit | Magway Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: မြို့သစ်. |
| MGY-14 | prefix | alphanumeric | Yenangyaung | Magway Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ရေနံချောင်း. |
| MGY-15 | prefix | alphanumeric | Ngape | Magway Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ငဖဲ. |
| MGY-16 | prefix | alphanumeric | Salin | Magway Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: စလင်း. Both lists set atomic number 16 but print the code as MGY-15; the next entry is MGY-17. MGY-16 has been adopted. |
| MGY-17 | prefix | alphanumeric | Sidoktaya | Magway Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: စေတုတ္ထရာ. |
| MGY-18 | prefix | alphanumeric | Pwintbyu | Magway Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ပွင့်ဖြူ. |
| MGY-19 | prefix | alphanumeric | Minbu | Magway Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: မင်းဘူး. |
| MGY-20 | prefix | alphanumeric | Kamma | Magway Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ကံမ. |
| MGY-21 | prefix | alphanumeric | Sinbaungwe | Magway Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ဆင်ပေါင်ဝဲ. |
| MGY-22 | prefix | alphanumeric | Mindon | Magway Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: မင်းတုန်း. |
| MGY-23 | prefix | alphanumeric | Minhla | Magway Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: မင်းလှ. |
| MGY-24 | prefix | alphanumeric | Thayet | Magway Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: သရက်. |
| MGY-25 | prefix | alphanumeric | Aunglan | Magway Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: အောင်လံ. |
| MDY-1 | prefix | alphanumeric | Kyaukse | Mandalay Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ကျောက်ဆည်. |
| MDY-2 | prefix | alphanumeric | Sintgaing | Mandalay Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: စဉ့်ကိုင်. |
| MDY-3 | prefix | alphanumeric | Tada-U | Mandalay Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: တံတားဦး. |
| MDY-4 | prefix | alphanumeric | Myittha | Mandalay Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: မြစ်သား. |
| MDY-5 | prefix | alphanumeric | Kyaukpadaung | Mandalay Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ကျောက်ပန်းတောင်း. |
| MDY-6 | prefix | alphanumeric | Nyaung-U | Mandalay Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ညောင်ဦး. |
| MDY-7 | prefix | alphanumeric | Singu | Mandalay Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: စဉ့်ကူး. |
| MDY-8 | prefix | alphanumeric | Pyinoolwin | Mandalay Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ပြင်ဦးလွင်. |
| MDY-9 | prefix | alphanumeric | Mogok | Mandalay Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: မိုးကုတ်. |
| MDY-10 | prefix | alphanumeric | Madaya | Mandalay Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: မတ္တရာ. |
| MDY-11 | prefix | alphanumeric | Thabeikkyin | Mandalay Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: သပိတ်ကျင်း. |
| MDY-12 | prefix | alphanumeric | Chanmyathazi | Mandalay Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ချမ်းမြသာစည်. |
| MDY-13 | prefix | alphanumeric | Chanayethazan | Mandalay Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ချမ်းအေးသာဇံ. List form ချမ်းအေးသာဇံ; Administrative name also ချမ်းအေးသာစံ. |
| MDY-14 | prefix | alphanumeric | Pyigyidagun | Mandalay Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ပြည်ကြီးတံခွန်. |
| MDY-15 | prefix | alphanumeric | Mahaaungmyay | Mandalay Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: မဟာအောင်မြေ. |
| MDY-16 | prefix | alphanumeric | Aungmyethazan | Mandalay Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: အောင်မြေသာဇံ. List form အောင်မြေသာဇံ; Administrative name also အောင်မြေသာစံ. |
| MDY-17 | prefix | alphanumeric | Patheingyi | Mandalay Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ပုသိမ်ကြီး. |
| MDY-18 | prefix | alphanumeric | Amarapura | Mandalay Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: အမရပူရ. |
| MDY-19 | prefix | alphanumeric | Mahlaing | Mandalay Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: မလှိုင်. |
| MDY-20 | prefix | alphanumeric | Meiktila | Mandalay Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: မိတ္ထီလာ. |
| MDY-21 | prefix | alphanumeric | Wundwin | Mandalay Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ဝမ်းတွင်း. |
| MDY-22 | prefix | alphanumeric | Thazi | Mandalay Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: သာစည်. |
| MDY-23 | prefix | alphanumeric | Ngazun | Mandalay Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ငါန်းဇွန်. |
| MDY-24 | prefix | alphanumeric | Taungtha | Mandalay Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: တောင်သာ. |
| MDY-25 | prefix | alphanumeric | Natogyi | Mandalay Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: နွားထိုးကြီး. |
| MDY-26 | prefix | alphanumeric | Myingyan | Mandalay Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: မြင်းခြံ. |
| MDY-27 | prefix | alphanumeric | Pyawbwe | Mandalay Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ပျော်ဘွယ်. |
| MDY-28 | prefix | alphanumeric | Yamethin | Mandalay Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ရမည်းသင်း. |
| MON-1 | prefix | alphanumeric | Kyaikmaraw | Mon State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ကျိုက်မရော. |
| MON-2 | prefix | alphanumeric | Chaungzon | Mon State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ချောင်းဆုံ. |
| MON-3 | prefix | alphanumeric | Mudon | Mon State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: မုဒုံ. |
| MON-4 | prefix | alphanumeric | Mawlamyine | Mon State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: မော်လမြိုင်. |
| MON-5 | prefix | alphanumeric | Ye | Mon State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ရေး. |
| MON-6 | prefix | alphanumeric | Thanbyuzayat | Mon State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: သံဖြူဇရပ်. |
| MON-7 | prefix | alphanumeric | Kyaikto | Mon State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ကျိုက်ထို. |
| MON-8 | prefix | alphanumeric | Paung | Mon State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ပေါင်. |
| MON-9 | prefix | alphanumeric | Bilin | Mon State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ဘီးလင်း. |
| MON-10 | prefix | alphanumeric | Thaton | Mon State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: သထုံ. |
| RKE-1 | prefix | alphanumeric | Kyaukpyu | Rakhine State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ကျောက်ဖြူ. |
| RKE-2 | prefix | alphanumeric | Manaung | Rakhine State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: မာန်အောင်. |
| RKE-3 | prefix | alphanumeric | Ramree | Rakhine State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ရမ်းဗြဲ. |
| RKE-4 | prefix | alphanumeric | Ann | Rakhine State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: အမ်း. |
| RKE-5 | prefix | alphanumeric | Sittwe | Rakhine State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: စစ်တွေ. |
| RKE-6 | prefix | alphanumeric | Pauktaw | Rakhine State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ပေါက်တော. |
| RKE-7 | prefix | alphanumeric | Ponnagyun | Rakhine State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ပုဏ္ဏားကျွန်း. |
| RKE-8 | prefix | alphanumeric | Rathedaung | Rakhine State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ရသေ့တောင်. |
| RKE-9 | prefix | alphanumeric | Buthidaung | Rakhine State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ဘူးသီးတောင်. |
| RKE-10 | prefix | alphanumeric | Maungdaw | Rakhine State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: မောင်တော. |
| RKE-11 | prefix | alphanumeric | Kyauktaw | Rakhine State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ကျောက်တော်. |
| RKE-12 | prefix | alphanumeric | Minbya | Rakhine State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: မင်းပြား. |
| RKE-13 | prefix | alphanumeric | Myebon | Rakhine State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: မြေပုံ. |
| RKE-14 | prefix | alphanumeric | Mrauk-U | Rakhine State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: မြောက်ဦး. |
| RKE-15 | prefix | alphanumeric | Gwa | Rakhine State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ဂွ. |
| RKE-16 | prefix | alphanumeric | Toungup | Rakhine State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: တောင်ကုတ်. |
| RKE-17 | prefix | alphanumeric | Thandwe | Rakhine State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: သံတွဲ. |
| YGN-1 | prefix | alphanumeric | Taikkyi | Yangon Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: တိုက်ကြီး. |
| YGN-2 | prefix | alphanumeric | Htantabin | Yangon Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ထန်းတပင်. |
| YGN-3 | prefix | alphanumeric | Mingaladon | Yangon Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: မင်္ဂလာဒုံ. |
| YGN-4 | prefix | alphanumeric | Hmawbi | Yangon Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: မှော်ဘီ. |
| YGN-5 | prefix | alphanumeric | Shwepyithar | Yangon Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ရွှေပြည်သာ. |
| YGN-6 | prefix | alphanumeric | Hlaingthaya | Yangon Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: လှိုင်သာယာ. Wikipedia mentions the division on January 27, 2020; City Population leads East Hlaingtharya and West Hlaingtharya. The 2021 and 2023 township lists and the Yangon government site continue to use the undivided name. Separate sign codes for East and West are not documented. |
| YGN-7 | prefix | alphanumeric | Hlegu | Yangon Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: လှည်းကူး. |
| YGN-8 | prefix | alphanumeric | Insein | Yangon Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: အင်းစိန်. |
| YGN-9 | prefix | alphanumeric | Tamwe | Yangon Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: တာမွေ. |
| YGN-10 | prefix | alphanumeric | South Okkalapa | Yangon Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: တောင်ဥက္ကလာပ. |
| YGN-11 | prefix | alphanumeric | Dagon Seikkan Myothit | Yangon Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ဒဂုံမြို့သစ်(ဆိပ်ကမ်း). |
| YGN-12 | prefix | alphanumeric | South Dagon Myothit | Yangon Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ဒဂုံမြို့သစ်(တောင်ပိုင်း). |
| YGN-13 | prefix | alphanumeric | North Dagon Myothit | Yangon Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ဒဂုံမြို့သစ်(မြောက်ပိုင်း). |
| YGN-14 | prefix | alphanumeric | East Dagon Myothit | Yangon Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ဒဂုံမြို့သစ်(အရှေ့ပိုင်း). |
| YGN-15 | prefix | alphanumeric | Dawbon | Yangon Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ဒေါပုံ. |
| YGN-16 | prefix | alphanumeric | Pazundaung | Yangon Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ပုဇွန်တောင်. |
| YGN-17 | prefix | alphanumeric | Botahtaung | Yangon Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ဗိုလ်တထောင်. |
| YGN-18 | prefix | alphanumeric | Mingala Taungnyunt | Yangon Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: မင်္ဂလာတောင်ညွှန့်. List form မင်္ဂလာတောင်ညွှန့်. |
| YGN-19 | prefix | alphanumeric | North Okkalapa | Yangon Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: မြောက်ဥက္ကလာပ. |
| YGN-20 | prefix | alphanumeric | Yankin | Yangon Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ရန်ကင်း. |
| YGN-21 | prefix | alphanumeric | Thaketa | Yangon Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: သာကေတ. |
| YGN-22 | prefix | alphanumeric | Thingangyun | Yangon Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: သင်္ဃန်းကျွန်း. |
| YGN-23 | prefix | alphanumeric | Cocokyun | Yangon Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ကိုကိုးကျွန်း. |
| YGN-24 | prefix | alphanumeric | Kawhmu | Yangon Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ကော့မှူး. |
| YGN-25 | prefix | alphanumeric | Kyauktan | Yangon Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ကျောက်တန်း. |
| YGN-26 | prefix | alphanumeric | Kungyangon | Yangon Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ကွမ်းခြံကုန်း. |
| YGN-27 | prefix | alphanumeric | Kayan | Yangon Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ခရမ်း. |
| YGN-28 | prefix | alphanumeric | Seikgyi Kanaungto | Yangon Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ဆိပ်ကြီး/ ခနောင်တို. |
| YGN-29 | prefix | alphanumeric | Twantay | Yangon Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: တွံတေး. |
| YGN-30 | prefix | alphanumeric | Dala | Yangon Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ဒလ. |
| YGN-31 | prefix | alphanumeric | Thanlyin | Yangon Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: သန်လျင်. |
| YGN-32 | prefix | alphanumeric | Thongwa | Yangon Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: သုံးခွ. |
| YGN-33 | prefix | alphanumeric | Kamayut | Yangon Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ကမာရွတ်. |
| YGN-34 | prefix | alphanumeric | Kyauktada | Yangon Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ကျောက်တံတား. |
| YGN-35 | prefix | alphanumeric | Kyimyindaing | Yangon Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ကြည့်မြင်တိုင်. |
| YGN-36 | prefix | alphanumeric | Sanchaung | Yangon Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: စမ်းချောင်း. |
| YGN-37 | prefix | alphanumeric | Seikkan | Yangon Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ဆိပ်ကမ်း. Wikipedia mentions the dissolution in February 2020 and the division between Botataung and Lanmadaw. The 2021 and 2023 township lists and the Yangon government page continue ဆိပ်ကမ်း. It is not specifically documented whether YGN-37 will still be reassigned. |
| YGN-38 | prefix | alphanumeric | Dagon | Yangon Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ဒဂုံ. |
| YGN-39 | prefix | alphanumeric | Pabedan | Yangon Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ပန်းဘဲတန်း. |
| YGN-40 | prefix | alphanumeric | Bahan | Yangon Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ဗဟန်း. |
| YGN-41 | prefix | alphanumeric | Mayangon | Yangon Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: မရမ်းကုန်း. |
| YGN-42 | prefix | alphanumeric | Latha | Yangon Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: လသာ. |
| YGN-43 | prefix | alphanumeric | Lanmadaw | Yangon Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: လမ်းမတော်. |
| YGN-44 | prefix | alphanumeric | Hlaing | Yangon Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: လှိုင်. |
| YGN-45 | prefix | alphanumeric | Ahlon | Yangon Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: အလုံ. |
| SHN-1 | prefix | alphanumeric | Kyaukme | Shan State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ကျောက်မဲ. For Shan and Tanintharyi, only the list from July 1, 2021 is available. |
| SHN-2 | prefix | alphanumeric | Namtu | Shan State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: နမ္မတူ. For Shan and Tanintharyi, only the list from July 1, 2021 is available. |
| SHN-3 | prefix | alphanumeric | Namhsan | Shan State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: နမ့်ဆန်. For Shan and Tanintharyi, only the list from July 1, 2021 is available. |
| SHN-4 | prefix | alphanumeric | SHN-4 | Shan State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ခင်ချို. City Population leads the township of Nawnghkio in Kyaukme district with the name နောင်ချို. A source that equates ခင်ချို with Nawnghkio is missing. region_name therefore repeats the code. For Shan and Tanintharyi, only the list from July 1, 2021 is available. |
| SHN-5 | prefix | alphanumeric | Mantong | Shan State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: မန်တုံ. For Shan and Tanintharyi, only the list from July 1, 2021 is available. |
| SHN-6 | prefix | alphanumeric | Hsipaw | Shan State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: သီပေါ. For Shan and Tanintharyi, only the list from July 1, 2021 is available. |
| SHN-7 | prefix | alphanumeric | Kengtung | Shan State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ကျိုင်းတုံ. For Shan and Tanintharyi, only the list from July 1, 2021 is available. |
| SHN-8 | prefix | alphanumeric | Mongkhet | Shan State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: မိုင်းခတ်. For Shan and Tanintharyi, only the list from July 1, 2021 is available. |
| SHN-9 | prefix | alphanumeric | Mongyang | Shan State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: မိုင်းယန်း. For Shan and Tanintharyi, only the list from July 1, 2021 is available. |
| SHN-10 | prefix | alphanumeric | Mongla | Shan State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: မိုင်းလား. For Shan and Tanintharyi, only the list from July 1, 2021 is available. |
| SHN-11 | prefix | alphanumeric | Mongping | Shan State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: မိုင်းပျဉ်း. For Shan and Tanintharyi, only the list from July 1, 2021 is available. |
| SHN-12 | prefix | alphanumeric | Tachileik | Shan State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: တာချီလိတ်. For Shan and Tanintharyi, only the list from July 1, 2021 is available. |
| SHN-13 | prefix | alphanumeric | Monghpyak | Shan State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: မိုင်းဖြတ်. For Shan and Tanintharyi, only the list from July 1, 2021 is available. |
| SHN-14 | prefix | alphanumeric | Mongyawng | Shan State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: မိုင်းယောင်း. For Shan and Tanintharyi, only the list from July 1, 2021 is available. |
| SHN-15 | prefix | alphanumeric | Kalaw | Shan State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ကလော. For Shan and Tanintharyi, only the list from July 1, 2021 is available. |
| SHN-16 | prefix | alphanumeric | Hsihseng | Shan State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ဆီဆိုင်. For Shan and Tanintharyi, only the list from July 1, 2021 is available. |
| SHN-17 | prefix | alphanumeric | Nyaungshwe | Shan State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ညောင်ရွှေ. For Shan and Tanintharyi, only the list from July 1, 2021 is available. |
| SHN-18 | prefix | alphanumeric | Taunggyi | Shan State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: တောင်ကြီး. For Shan and Tanintharyi, only the list from July 1, 2021 is available. |
| SHN-19 | prefix | alphanumeric | Pindaya | Shan State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ပင်းတယ. For Shan and Tanintharyi, only the list from July 1, 2021 is available. |
| SHN-20 | prefix | alphanumeric | Pinlaung | Shan State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ပင်လောင်း. For Shan and Tanintharyi, only the list from July 1, 2021 is available. |
| SHN-21 | prefix | alphanumeric | Pekon | Shan State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ဖယ်ခုံ. For Shan and Tanintharyi, only the list from July 1, 2021 is available. |
| SHN-22 | prefix | alphanumeric | Ywangan | Shan State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ရွာငံ. For Shan and Tanintharyi, only the list from July 1, 2021 is available. |
| SHN-23 | prefix | alphanumeric | Lawksawk | Shan State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ရပ်စောက်. For Shan and Tanintharyi, only the list from July 1, 2021 is available. |
| SHN-24 | prefix | alphanumeric | Hopong | Shan State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ဟိုပုံး. For Shan and Tanintharyi, only the list from July 1, 2021 is available. |
| SHN-25 | prefix | alphanumeric | Kutkai | Shan State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ကွတ်ခိုင်. For Shan and Tanintharyi, only the list from July 1, 2021 is available. |
| SHN-26 | prefix | alphanumeric | Namhkan | Shan State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: နမ့်ခမ်း. For Shan and Tanintharyi, only the list from July 1, 2021 is available. |
| SHN-27 | prefix | alphanumeric | Muse | Shan State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: မူဆယ်. For Shan and Tanintharyi, only the list from July 1, 2021 is available. |
| SHN-28 | prefix | alphanumeric | Mabein | Shan State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: မဘိမ်း. For Shan and Tanintharyi, only the list from July 1, 2021 is available. |
| SHN-29 | prefix | alphanumeric | Mongmit | Shan State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: မိုးမိတ်. For Shan and Tanintharyi, only the list from July 1, 2021 is available. |
| SHN-30 | prefix | alphanumeric | Namphan | Shan State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: နားဖန်း. For Shan and Tanintharyi, only the list from July 1, 2021 is available. |
| SHN-31 | prefix | alphanumeric | Pangsang | Shan State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ပန်ဆန်း(ပန်ခမ်း). For Shan and Tanintharyi, only the list from July 1, 2021 is available. |
| SHN-32 | prefix | alphanumeric | Matman | Shan State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: မက်မန်း. For Shan and Tanintharyi, only the list from July 1, 2021 is available. |
| SHN-33 | prefix | alphanumeric | Monghsat | Shan State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: မိုင်းဆတ်. For Shan and Tanintharyi, only the list from July 1, 2021 is available. |
| SHN-34 | prefix | alphanumeric | Mongton | Shan State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: မိုင်းတုံ. For Shan and Tanintharyi, only the list from July 1, 2021 is available. |
| SHN-35 | prefix | alphanumeric | Kunlong | Shan State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ကွမ်လုံ. list form ကွမ်လုံ; Administrative name ကွမ်းလုံ. For Shan and Tanintharyi, only the list from July 1, 2021 is available. |
| SHN-36 | prefix | alphanumeric | Tangyan | Shan State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: တန့်ယန်း. For Shan and Tanintharyi, only the list from July 1, 2021 is available. |
| SHN-37 | prefix | alphanumeric | Mongyai | Shan State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: မိုင်းရယ်. For Shan and Tanintharyi, only the list from July 1, 2021 is available. |
| SHN-38 | prefix | alphanumeric | Lashio | Shan State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: လားရှိုး. For Shan and Tanintharyi, only the list from July 1, 2021 is available. |
| SHN-39 | prefix | alphanumeric | Hsenwi | Shan State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: သိန္နီ. For Shan and Tanintharyi, only the list from July 1, 2021 is available. |
| SHN-40 | prefix | alphanumeric | Mongnai | Shan State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: မိုးနဲ့. list form မိုးနဲ့; Administrative name မိုးနဲ. For Shan and Tanintharyi, only the list from July 1, 2021 is available. |
| SHN-41 | prefix | alphanumeric | Mongpan | Shan State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: မိုင်းပန်. For Shan and Tanintharyi, only the list from July 1, 2021 is available. |
| SHN-42 | prefix | alphanumeric | Mawkmai | Shan State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: မောက်မယ်. For Shan and Tanintharyi, only the list from July 1, 2021 is available. |
| SHN-43 | prefix | alphanumeric | Langkho | Shan State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: လင်းခေး. For Shan and Tanintharyi, only the list from July 1, 2021 is available. |
| SHN-44 | prefix | alphanumeric | Konkyan | Shan State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ကုန်းကြမ်း. For Shan and Tanintharyi, only the list from July 1, 2021 is available. |
| SHN-45 | prefix | alphanumeric | Laukkaing | Shan State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: လောက်ကိုင်. For Shan and Tanintharyi, only the list from July 1, 2021 is available. |
| SHN-46 | prefix | alphanumeric | Kyethi | Shan State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ကျေးသီး. For Shan and Tanintharyi, only the list from July 1, 2021 is available. |
| SHN-47 | prefix | alphanumeric | Kunhing | Shan State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ကွန်ဟိန်း. For Shan and Tanintharyi, only the list from July 1, 2021 is available. |
| SHN-48 | prefix | alphanumeric | Nansang | Shan State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: နမ့်စန်. For Shan and Tanintharyi, only the list from July 1, 2021 is available. |
| SHN-49 | prefix | alphanumeric | Mongkung | Shan State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: မိုင်းကိုင်. For Shan and Tanintharyi, only the list from July 1, 2021 is available. |
| SHN-50 | prefix | alphanumeric | Monghsu | Shan State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: မိုင်းရှူး. For Shan and Tanintharyi, only the list from July 1, 2021 is available. |
| SHN-51 | prefix | alphanumeric | Laihka | Shan State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: လဲချား. For Shan and Tanintharyi, only the list from July 1, 2021 is available. |
| SHN-52 | prefix | alphanumeric | Loilem | Shan State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: လွိုင်လင်. For Shan and Tanintharyi, only the list from July 1, 2021 is available. |
| SHN-53 | prefix | alphanumeric | Pangwaun | Shan State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ပန်ဝိုင်. For Shan and Tanintharyi, only the list from July 1, 2021 is available. |
| SHN-54 | prefix | alphanumeric | Mongmao | Shan State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: မိုင်းမော. For Shan and Tanintharyi, only the list from July 1, 2021 is available. |
| SHN-55 | prefix | alphanumeric | Hopang | Shan State | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ဟိုပန်. For Shan and Tanintharyi, only the list from July 1, 2021 is available. |
| AYY-1 | prefix | alphanumeric | Kangyidaunt | Ayeyarwady Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ကန်ကြီးထောင့်. |
| AYY-2 | prefix | alphanumeric | Kyaunggon | Ayeyarwady Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ကျောင်းကုန်း. |
| AYY-3 | prefix | alphanumeric | Kyonpyaw | Ayeyarwady Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ကျုံပျော်. |
| AYY-4 | prefix | alphanumeric | Ngapudaw | Ayeyarwady Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ငပုတော. |
| AYY-5 | prefix | alphanumeric | Pathein | Ayeyarwady Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ပုသိမ်. |
| AYY-6 | prefix | alphanumeric | Yegyi | Ayeyarwady Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ရေကြည်. |
| AYY-7 | prefix | alphanumeric | Thabaung | Ayeyarwady Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: သာပေါင်း. |
| AYY-8 | prefix | alphanumeric | Kyaiklat | Ayeyarwady Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ကျိုက်လတ်. |
| AYY-9 | prefix | alphanumeric | Dedaye | Ayeyarwady Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ဒေးဒရဲ. |
| AYY-10 | prefix | alphanumeric | Pyapon | Ayeyarwady Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ဖျာပုံ. |
| AYY-11 | prefix | alphanumeric | Bogale | Ayeyarwady Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ဘိုကလေး. |
| AYY-12 | prefix | alphanumeric | Nyaungdon | Ayeyarwady Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ညောင်တုန်း. |
| AYY-13 | prefix | alphanumeric | Danubyu | Ayeyarwady Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ဓနုဖြူ. |
| AYY-14 | prefix | alphanumeric | Pantanaw | Ayeyarwady Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ပန်းတနော်. |
| AYY-15 | prefix | alphanumeric | Maubin | Ayeyarwady Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: မအူပင်. |
| AYY-16 | prefix | alphanumeric | Myaungmya | Ayeyarwady Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: မြောင်းမြ. |
| AYY-17 | prefix | alphanumeric | Wakema | Ayeyarwady Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ဝါးခယ်မ. |
| AYY-18 | prefix | alphanumeric | Einme | Ayeyarwady Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: အိမ်မဲ. |
| AYY-19 | prefix | alphanumeric | Mawlamyinegyun | Ayeyarwady Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: မော်လမြိုင်ကျွန်း. |
| AYY-20 | prefix | alphanumeric | Labutta | Ayeyarwady Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: လပ္ပတ္တာ. list form လပ္ပတ္တာ; the second list writes လပ်ပတ်တာ; Administrative name လပွတ္တာ. |
| AYY-21 | prefix | alphanumeric | Kyangin | Ayeyarwady Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ကြံခင်း. |
| AYY-22 | prefix | alphanumeric | Zalun | Ayeyarwady Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ဇလွန်. |
| AYY-23 | prefix | alphanumeric | Myanaung | Ayeyarwady Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: မြန်အောင်. Both lists set atomic number 23 but print the code as AYY32; the neighbors are AYY-22 and AYY-24. AYY-23 is adopted. |
| AYY-24 | prefix | alphanumeric | Lemyethna | Ayeyarwady Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: လေးမျက်နှာ. |
| AYY-25 | prefix | alphanumeric | Hinthada | Ayeyarwady Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ဟင်္သာတ. |
| AYY-26 | prefix | alphanumeric | Ingapu | Ayeyarwady Region | yes | Township code in the top line since July 1, 2021. Burmese name in the list: အင်္ဂပူ. |
| NPW-1 | prefix | alphanumeric | Zabuthiri | Naypyidaw Union Territory | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ဇမ္ဗူသီရိ. |
| NPW-2 | prefix | alphanumeric | Detkhinathiri | Naypyidaw Union Territory | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ဒက္ခိဏသီရိ. |
| NPW-3 | prefix | alphanumeric | Pyinmana | Naypyidaw Union Territory | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ပျဉ်းမနား. |
| NPW-4 | prefix | alphanumeric | Lewe | Naypyidaw Union Territory | yes | Township code in the top line since July 1, 2021. Burmese name in the list: လယ်ဝေး. |
| NPW-5 | prefix | alphanumeric | Zeyarthiri | Naypyidaw Union Territory | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ဇေယျာသီရိ. |
| NPW-6 | prefix | alphanumeric | Tatkon | Naypyidaw Union Territory | yes | Township code in the top line since July 1, 2021. Burmese name in the list: တပ်ကုန်း. |
| NPW-7 | prefix | alphanumeric | Pobbathiri | Naypyidaw Union Territory | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ပုဗ္ဗသီရိ. |
| NPW-8 | prefix | alphanumeric | Ottarathiri | Naypyidaw Union Territory | yes | Township code in the top line since July 1, 2021. Burmese name in the list: ဥတ္တရသီရိ. |
