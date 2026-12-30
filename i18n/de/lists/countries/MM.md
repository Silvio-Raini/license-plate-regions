# Myanmar (MM)

- Kontinent: Asien
- Einträge: 345 (345 aktiv, 0 nicht aktiv)
- Daten: [`MM.json`](../../data/countries/MM.json)
- Hinweise: [`MM.md`](../../notes/MM.md)
- Quellen: [`MM.md`](../../sources/MM.md)

## Weitere Informationen

# Myanmar (MM)

## Aktuelles System
Zulassung durch die Road Transport Administration Department. Seit dem 1.7.2021 steht in der oberen Zeile ein dreibuchstabiger Regionscode, ein Bindestrich und die Township-Nummer, zum Beispiel YGN-38. Darunter folgen Seriennummer und Fahrzeugbezeichnung. Lateinische Regionscodes gelten seit September 2013; von 2013 bis 2021 ohne Township-Nummer. Es gibt 15 Regionscodes: sieben Regionen, sieben Staaten und Naypyidaw.

## Datensatz
- 15 Regionscodes, `position: prefix`, `code_type: letters`.
- 330 Township-Codes, Bereiche laut Wikipedia und den Township-Listen: AYY 1–26, BGO 1–28, CHN 1–9, KYH 1–7, KCN 1–18, KYN 1–7, MGY 1–25, MDY 1–28, MON 1–10, NPW 1–8, RKE 1–17, SGG 1–37, SHN 1–55, TNI 1–10, YGN 1–45. `position: prefix`, `code_type: alphanumeric`.
- `parent_region` der Regionscodes ist "Myanmar"; bei den Township-Codes die Region bzw. der Staat.
- Naypyidaw: NPW. OpenVan nennt daneben NPT; Wikipedia, globallicenseplates und die Township-Listen verwenden NPW.

## Listenkorrekturen
- BGO wurde in den Township-Listen teilweise als BG0 gedruckt. Übernommen ist BGO.
- MGY-16 Salin: beide Listen drucken MGY-15; die Ordnungszahl ist 16, der nächste Code MGY-17.
- AYY-23 Myanaung: beide Listen drucken AYY32; die Ordnungszahl ist 23, die Nachbarn sind AYY-22 und AYY-24.
- SHN-4 steht in der Liste als ခင်ချို. City Population nennt die Township Nawnghkio mit နောင်ချို. Die Gleichsetzung ist nicht belegt; `region_name` wiederholt den Code.

## Nicht erfasst
- Diplomaten (CD), Vereinte Nationen (UN), andere internationale Organisationen (IO), religiöse Serien RLG und Leichenwagen HSE.
- Wa-State-Schilder, die mit W beginnen und ein eigenes Design haben.
- Serienbuchstaben und Farben der Fahrzeugklasse.

## Lücken
- 1999–2013: Schilder in birmanischer Schrift. OpenVan sagt, der Regionsname stand auf dem Schild. Eine vollständige Liste der damaligen Schildzeichen fand sich nicht.
- Die Township-Liste vom 1.7.2021 ist als Vorschlag überschrieben. Die Wikipedia-Beispiele und die Liste vom 12.2.2023 stimmen für die übrigen Regionen überein. Die Liste von 2023 lässt Shan und Tanintharyi weg; dafür gibt es nur die Liste von 2021.
- YGN-6 Hlaingthaya: seit 2020 in East und West geteilt. Die Schildlisten und die Yangon-Regierungsseite führen den ungeteilten Namen. Eigene Schildcodes fehlen.
- YGN-37 Seikkan: Wikipedia nennt die Auflösung 2020. Die Schildlisten und die Yangon-Regierungsseite führen den Namen weiter.
- Einige Township-Namen weichen in der Schildliste von der Verwaltungsschreibweise ab; die Abweichungen stehen in `notes`.

## Quellen

# Quellen MM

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

## Kennzeichen

| Code | Position | Art | Region | Übergeordnete Region | Aktiv | Hinweise |
| --- | --- | --- | --- | --- | --- | --- |
| AYY | prefix | letters | Ayeyarwady | Myanmar | ja | Dreibuchstabiger Regionscode in der oberen Zeile. Seit September 2013 in lateinischer Schrift; seit 1.7.2021 folgt die Township-Nummer. |
| BGO | prefix | letters | Bago | Myanmar | ja | Dreibuchstabiger Regionscode in der oberen Zeile. Seit September 2013 in lateinischer Schrift; seit 1.7.2021 folgt die Township-Nummer. |
| CHN | prefix | letters | Chin | Myanmar | ja | Dreibuchstabiger Regionscode in der oberen Zeile. Seit September 2013 in lateinischer Schrift; seit 1.7.2021 folgt die Township-Nummer. |
| KYH | prefix | letters | Kayah | Myanmar | ja | Dreibuchstabiger Regionscode in der oberen Zeile. Seit September 2013 in lateinischer Schrift; seit 1.7.2021 folgt die Township-Nummer. |
| KCN | prefix | letters | Kachin | Myanmar | ja | Dreibuchstabiger Regionscode in der oberen Zeile. Seit September 2013 in lateinischer Schrift; seit 1.7.2021 folgt die Township-Nummer. |
| KYN | prefix | letters | Kayin | Myanmar | ja | Dreibuchstabiger Regionscode in der oberen Zeile. Seit September 2013 in lateinischer Schrift; seit 1.7.2021 folgt die Township-Nummer. |
| MGY | prefix | letters | Magway | Myanmar | ja | Dreibuchstabiger Regionscode in der oberen Zeile. Seit September 2013 in lateinischer Schrift; seit 1.7.2021 folgt die Township-Nummer. |
| MDY | prefix | letters | Mandalay | Myanmar | ja | Dreibuchstabiger Regionscode in der oberen Zeile. Seit September 2013 in lateinischer Schrift; seit 1.7.2021 folgt die Township-Nummer. |
| MON | prefix | letters | Mon | Myanmar | ja | Dreibuchstabiger Regionscode in der oberen Zeile. Seit September 2013 in lateinischer Schrift; seit 1.7.2021 folgt die Township-Nummer. |
| NPW | prefix | letters | Naypyidaw | Myanmar | ja | Dreibuchstabiger Regionscode in der oberen Zeile. Seit September 2013 in lateinischer Schrift; seit 1.7.2021 folgt die Township-Nummer. |
| RKE | prefix | letters | Rakhine | Myanmar | ja | Dreibuchstabiger Regionscode in der oberen Zeile. Seit September 2013 in lateinischer Schrift; seit 1.7.2021 folgt die Township-Nummer. |
| SGG | prefix | letters | Sagaing | Myanmar | ja | Dreibuchstabiger Regionscode in der oberen Zeile. Seit September 2013 in lateinischer Schrift; seit 1.7.2021 folgt die Township-Nummer. |
| SHN | prefix | letters | Shan | Myanmar | ja | Dreibuchstabiger Regionscode in der oberen Zeile. Seit September 2013 in lateinischer Schrift; seit 1.7.2021 folgt die Township-Nummer. |
| TNI | prefix | letters | Tanintharyi | Myanmar | ja | Dreibuchstabiger Regionscode in der oberen Zeile. Seit September 2013 in lateinischer Schrift; seit 1.7.2021 folgt die Township-Nummer. |
| YGN | prefix | letters | Yangon | Myanmar | ja | Dreibuchstabiger Regionscode in der oberen Zeile. Seit September 2013 in lateinischer Schrift; seit 1.7.2021 folgt die Township-Nummer. |
| KCN-1 | prefix | alphanumeric | Kawnglanghpu | Kachin State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ခေါင်လန်ဖူး. |
| KCN-2 | prefix | alphanumeric | Sumprabum | Kachin State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ဆွမ်ပရာဘွမ်. |
| KCN-3 | prefix | alphanumeric | Nogmung | Kachin State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: နောင်မွန်း. |
| KCN-4 | prefix | alphanumeric | Putao | Kachin State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ပူတာအို. |
| KCN-5 | prefix | alphanumeric | Machanbaw | Kachin State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: မချမ်းဘော. |
| KCN-6 | prefix | alphanumeric | Bhamo | Kachin State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ဗန်းမော်. |
| KCN-7 | prefix | alphanumeric | Mansi | Kachin State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: မံစီ. |
| KCN-8 | prefix | alphanumeric | Momauk | Kachin State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: မိုးမောက်. |
| KCN-9 | prefix | alphanumeric | Shwegu | Kachin State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ရွှေကူ. |
| KCN-10 | prefix | alphanumeric | Hpakant | Kachin State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ဖားကန့်. |
| KCN-11 | prefix | alphanumeric | Mogaung | Kachin State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: မိုးကောင်း. |
| KCN-12 | prefix | alphanumeric | Mohnyin | Kachin State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: မိုးညှင်း. |
| KCN-13 | prefix | alphanumeric | Chipwi | Kachin State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ချီဖွေ. |
| KCN-14 | prefix | alphanumeric | Hsawlaw | Kachin State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ဆော့လော်. |
| KCN-15 | prefix | alphanumeric | Tanai | Kachin State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: တနိုင်း. |
| KCN-16 | prefix | alphanumeric | Myitkyina | Kachin State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: မြစ်ကြီးနား. |
| KCN-17 | prefix | alphanumeric | Waingmaw | Kachin State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ဝိုင်းမော်. |
| KCN-18 | prefix | alphanumeric | Injangyang | Kachin State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: အင်ဂျန်းယန်. |
| KYH-1 | prefix | alphanumeric | Hpasawng | Kayah State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ဖားဆောင်း. |
| KYH-2 | prefix | alphanumeric | Bawlakhe | Kayah State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ဘောလခဲ့. Listenform ဘောလခဲ့; Verwaltungsname ဘောလခဲ. |
| KYH-3 | prefix | alphanumeric | Mese | Kayah State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: မယ်စဲ. |
| KYH-4 | prefix | alphanumeric | Demoso | Kayah State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ဒီးမော့ဆို. |
| KYH-5 | prefix | alphanumeric | Hpruso | Kayah State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ဖရူဆို. |
| KYH-6 | prefix | alphanumeric | Shadaw | Kayah State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ရှားတော. |
| KYH-7 | prefix | alphanumeric | Loikaw | Kayah State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: လွိုင်ကော်. |
| KYN-1 | prefix | alphanumeric | Kawkareik | Kayin State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ကော့ကရိတ်. |
| KYN-2 | prefix | alphanumeric | Kyainseikgyi | Kayin State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ကြာအင်းဆိပ်ကြီး. |
| KYN-3 | prefix | alphanumeric | Hpapun | Kayin State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ဖာပွန်. |
| KYN-4 | prefix | alphanumeric | Hpa-An | Kayin State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ဘားအံ. |
| KYN-5 | prefix | alphanumeric | Hlaingbwe | Kayin State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: လှိုင်းဘွဲ့. |
| KYN-6 | prefix | alphanumeric | Thandaunggyi | Kayin State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: သံတောင်ကြီး. |
| KYN-7 | prefix | alphanumeric | Myawaddy | Kayin State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: မြဝတီ. |
| CHN-1 | prefix | alphanumeric | Tedim | Chin State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: တီးတိန်. |
| CHN-2 | prefix | alphanumeric | Tonzang | Chin State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: တွန်းဇန်. |
| CHN-3 | prefix | alphanumeric | Falam | Chin State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ဖလမ်း. |
| CHN-4 | prefix | alphanumeric | Kanpetlet | Chin State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ကန်ပက်လက်. |
| CHN-5 | prefix | alphanumeric | Paletwa | Chin State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ပလက်ဝ. |
| CHN-6 | prefix | alphanumeric | Matupi | Chin State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: မတူပီ. |
| CHN-7 | prefix | alphanumeric | Mindat | Chin State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: မင်းတပ်. |
| CHN-8 | prefix | alphanumeric | Thantlang | Chin State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ထန်တလန်. |
| CHN-9 | prefix | alphanumeric | Hakha | Chin State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ဟားခါး. |
| SGG-1 | prefix | alphanumeric | Kale | Sagaing Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ကလေး. |
| SGG-2 | prefix | alphanumeric | Kalewa | Sagaing Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ကလေးဝ. |
| SGG-3 | prefix | alphanumeric | Mingin | Sagaing Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: မင်းကင်း. |
| SGG-4 | prefix | alphanumeric | Katha | Sagaing Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ကသာ. |
| SGG-5 | prefix | alphanumeric | Kawlin | Sagaing Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ကောလင်း. |
| SGG-6 | prefix | alphanumeric | Tigyaing | Sagaing Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ထီးချိုင့်. |
| SGG-7 | prefix | alphanumeric | Pinlebu | Sagaing Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ပင်လည်ဘူး. |
| SGG-8 | prefix | alphanumeric | Banmauk | Sagaing Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ဗန်းမောက်. |
| SGG-9 | prefix | alphanumeric | Wuntho | Sagaing Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ဝန်းသို. |
| SGG-10 | prefix | alphanumeric | Indaw | Sagaing Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: အင်းတော်. |
| SGG-11 | prefix | alphanumeric | Kanbalu | Sagaing Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ကန့်ဘလူ. |
| SGG-12 | prefix | alphanumeric | Kyunhla | Sagaing Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ကျွန်းလှ. |
| SGG-13 | prefix | alphanumeric | Taze | Sagaing Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: တန့်ဆည်. |
| SGG-14 | prefix | alphanumeric | Ye-U | Sagaing Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ရေဦး. |
| SGG-15 | prefix | alphanumeric | Hkamti | Sagaing Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ခန္တီး. |
| SGG-16 | prefix | alphanumeric | Nanyun | Sagaing Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: နန်းယွန်း. |
| SGG-17 | prefix | alphanumeric | Lahe | Sagaing Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: လဟယ်. |
| SGG-18 | prefix | alphanumeric | Leshi | Sagaing Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: လေရှီး. |
| SGG-19 | prefix | alphanumeric | Homalin | Sagaing Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ဟုမ္မလင်း. |
| SGG-20 | prefix | alphanumeric | Sagaing | Sagaing Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: စစ်ကိုင်း. |
| SGG-21 | prefix | alphanumeric | Myinmu | Sagaing Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: မြင်းမူ. |
| SGG-22 | prefix | alphanumeric | Myaung | Sagaing Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: မြောင်. |
| SGG-23 | prefix | alphanumeric | Tamu | Sagaing Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: တမူး. |
| SGG-24 | prefix | alphanumeric | Paungbyin | Sagaing Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ဖောင်းပြင်. |
| SGG-25 | prefix | alphanumeric | Mawlaik | Sagaing Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: မော်လိုက်. |
| SGG-26 | prefix | alphanumeric | Chaung-U | Sagaing Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ချောင်းဦး. |
| SGG-27 | prefix | alphanumeric | Budalin | Sagaing Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ဘုတလင်. |
| SGG-28 | prefix | alphanumeric | Monywa | Sagaing Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: မုံရွာ. |
| SGG-29 | prefix | alphanumeric | Ayadaw | Sagaing Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: အရာတော်. |
| SGG-30 | prefix | alphanumeric | Kani | Sagaing Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ကနီ. |
| SGG-31 | prefix | alphanumeric | Salingyi | Sagaing Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ဆားလင်းကြီး. |
| SGG-32 | prefix | alphanumeric | Pale | Sagaing Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ပုလဲ. |
| SGG-33 | prefix | alphanumeric | Yinmabin | Sagaing Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ယင်းမာပင်. |
| SGG-34 | prefix | alphanumeric | Khin-U | Sagaing Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ခင်ဦး. |
| SGG-35 | prefix | alphanumeric | Tabayin | Sagaing Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ဒီပဲယင်း. |
| SGG-36 | prefix | alphanumeric | Shwebo | Sagaing Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ရွှေဘို. |
| SGG-37 | prefix | alphanumeric | Wetlet | Sagaing Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ဝက်လက်. |
| TNI-1 | prefix | alphanumeric | Kawthaung | Tanintharyi Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ကော့သောင်း. Für Shan und Tanintharyi liegt nur die Liste vom 1.7.2021 vor. |
| TNI-2 | prefix | alphanumeric | Bokpyin | Tanintharyi Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ဘုတ်ပြင်း. Für Shan und Tanintharyi liegt nur die Liste vom 1.7.2021 vor. |
| TNI-3 | prefix | alphanumeric | Dawei | Tanintharyi Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ထားဝယ်. Für Shan und Tanintharyi liegt nur die Liste vom 1.7.2021 vor. |
| TNI-4 | prefix | alphanumeric | Yebyu | Tanintharyi Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ရေဖြူ. Für Shan und Tanintharyi liegt nur die Liste vom 1.7.2021 vor. |
| TNI-5 | prefix | alphanumeric | Launglon | Tanintharyi Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: လောင်းလုံး. Für Shan und Tanintharyi liegt nur die Liste vom 1.7.2021 vor. |
| TNI-6 | prefix | alphanumeric | Thayetchaung | Tanintharyi Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: သရက်ချောင်း. Für Shan und Tanintharyi liegt nur die Liste vom 1.7.2021 vor. |
| TNI-7 | prefix | alphanumeric | Kyunsu | Tanintharyi Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ကျွန်းစု. Für Shan und Tanintharyi liegt nur die Liste vom 1.7.2021 vor. |
| TNI-8 | prefix | alphanumeric | Tanintharyi | Tanintharyi Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: တနင်္သာရီ. Für Shan und Tanintharyi liegt nur die Liste vom 1.7.2021 vor. |
| TNI-9 | prefix | alphanumeric | Palaw | Tanintharyi Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ပုလော. Für Shan und Tanintharyi liegt nur die Liste vom 1.7.2021 vor. |
| TNI-10 | prefix | alphanumeric | Myeik | Tanintharyi Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: မြိတ်. Für Shan und Tanintharyi liegt nur die Liste vom 1.7.2021 vor. |
| BGO-1 | prefix | alphanumeric | Kyaukkyi | Bago Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ကျောက်ကြီး. |
| BGO-2 | prefix | alphanumeric | Taungoo | Bago Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: တောင်ငူ. |
| BGO-3 | prefix | alphanumeric | Htantabin | Bago Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ထန်းတပင်. |
| BGO-4 | prefix | alphanumeric | Pyu | Bago Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ဖြူး. |
| BGO-5 | prefix | alphanumeric | Yedashe | Bago Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ရေတာရှည်. |
| BGO-6 | prefix | alphanumeric | Oktwin | Bago Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: အုတ်တွင်း. |
| BGO-7 | prefix | alphanumeric | Kawa | Bago Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ကဝ. |
| BGO-8 | prefix | alphanumeric | Kyauktaga | Bago Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ကျောက်တံခါး. |
| BGO-9 | prefix | alphanumeric | Nyaunglebin | Bago Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ညောင်လေးပင်. |
| BGO-10 | prefix | alphanumeric | Daik-U | Bago Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ဒိုက်ဦး. |
| BGO-11 | prefix | alphanumeric | Bago | Bago Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ပဲခူး. |
| BGO-12 | prefix | alphanumeric | Shwegyin | Bago Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ရွှေကျင်. |
| BGO-13 | prefix | alphanumeric | Waw | Bago Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ဝေါ. |
| BGO-14 | prefix | alphanumeric | Thanatpin | Bago Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: သနပ်ပင်. |
| BGO-15 | prefix | alphanumeric | Paukkhaung | Bago Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ပေါက်ခေါင်း. |
| BGO-16 | prefix | alphanumeric | Paungde | Bago Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ပေါင်းတည်. |
| BGO-17 | prefix | alphanumeric | Padaung | Bago Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ပန်းတောင်း. |
| BGO-18 | prefix | alphanumeric | Pyay | Bago Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ပြည်. |
| BGO-19 | prefix | alphanumeric | Shwedaung | Bago Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ရွှေတောင်. |
| BGO-20 | prefix | alphanumeric | Thegon | Bago Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: သဲကုန်း. |
| BGO-21 | prefix | alphanumeric | Gyobingauk | Bago Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ကြို့ပင်ကောက်. |
| BGO-22 | prefix | alphanumeric | Zigon | Bago Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ဇီးကုန်း. |
| BGO-23 | prefix | alphanumeric | Nattalin | Bago Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: နတ်တလင်း. |
| BGO-24 | prefix | alphanumeric | Monyo | Bago Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: မိုးညို. |
| BGO-25 | prefix | alphanumeric | Minhla | Bago Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: မင်းလှ. |
| BGO-26 | prefix | alphanumeric | Letpadan | Bago Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: လက်ပံတန်း. |
| BGO-27 | prefix | alphanumeric | Thayarwady | Bago Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: သာယာဝတီ. |
| BGO-28 | prefix | alphanumeric | Okpho | Bago Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: အုတ်ဖို. |
| MGY-1 | prefix | alphanumeric | Gangaw | Magway Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ဂန့်ဂေါ. |
| MGY-2 | prefix | alphanumeric | Saw | Magway Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ဆော. |
| MGY-3 | prefix | alphanumeric | Tilin | Magway Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ထီးလင်း. |
| MGY-4 | prefix | alphanumeric | Seikphyu | Magway Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ဆိပ်ဖြူ. |
| MGY-5 | prefix | alphanumeric | Pakokku | Magway Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ပခုက္ကူ. |
| MGY-6 | prefix | alphanumeric | Pauk | Magway Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ပေါက်. |
| MGY-7 | prefix | alphanumeric | Myaing | Magway Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: မြိုင်. |
| MGY-8 | prefix | alphanumeric | Yesagyo | Magway Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ရေစကြို. |
| MGY-9 | prefix | alphanumeric | Chauk | Magway Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ချောက်. |
| MGY-10 | prefix | alphanumeric | Taungdwingyi | Magway Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: တောင်တွင်းကြီး. |
| MGY-11 | prefix | alphanumeric | Natmauk | Magway Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: နတ်မောက်. |
| MGY-12 | prefix | alphanumeric | Magway | Magway Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: မကွေး. |
| MGY-13 | prefix | alphanumeric | Myothit | Magway Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: မြို့သစ်. |
| MGY-14 | prefix | alphanumeric | Yenangyaung | Magway Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ရေနံချောင်း. |
| MGY-15 | prefix | alphanumeric | Ngape | Magway Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ငဖဲ. |
| MGY-16 | prefix | alphanumeric | Salin | Magway Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: စလင်း. Beide Listen setzen die Ordnungszahl 16, drucken den Code aber als MGY-15; der nächste Eintrag ist MGY-17. Übernommen ist MGY-16. |
| MGY-17 | prefix | alphanumeric | Sidoktaya | Magway Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: စေတုတ္ထရာ. |
| MGY-18 | prefix | alphanumeric | Pwintbyu | Magway Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ပွင့်ဖြူ. |
| MGY-19 | prefix | alphanumeric | Minbu | Magway Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: မင်းဘူး. |
| MGY-20 | prefix | alphanumeric | Kamma | Magway Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ကံမ. |
| MGY-21 | prefix | alphanumeric | Sinbaungwe | Magway Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ဆင်ပေါင်ဝဲ. |
| MGY-22 | prefix | alphanumeric | Mindon | Magway Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: မင်းတုန်း. |
| MGY-23 | prefix | alphanumeric | Minhla | Magway Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: မင်းလှ. |
| MGY-24 | prefix | alphanumeric | Thayet | Magway Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: သရက်. |
| MGY-25 | prefix | alphanumeric | Aunglan | Magway Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: အောင်လံ. |
| MDY-1 | prefix | alphanumeric | Kyaukse | Mandalay Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ကျောက်ဆည်. |
| MDY-2 | prefix | alphanumeric | Sintgaing | Mandalay Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: စဉ့်ကိုင်. |
| MDY-3 | prefix | alphanumeric | Tada-U | Mandalay Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: တံတားဦး. |
| MDY-4 | prefix | alphanumeric | Myittha | Mandalay Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: မြစ်သား. |
| MDY-5 | prefix | alphanumeric | Kyaukpadaung | Mandalay Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ကျောက်ပန်းတောင်း. |
| MDY-6 | prefix | alphanumeric | Nyaung-U | Mandalay Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ညောင်ဦး. |
| MDY-7 | prefix | alphanumeric | Singu | Mandalay Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: စဉ့်ကူး. |
| MDY-8 | prefix | alphanumeric | Pyinoolwin | Mandalay Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ပြင်ဦးလွင်. |
| MDY-9 | prefix | alphanumeric | Mogok | Mandalay Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: မိုးကုတ်. |
| MDY-10 | prefix | alphanumeric | Madaya | Mandalay Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: မတ္တရာ. |
| MDY-11 | prefix | alphanumeric | Thabeikkyin | Mandalay Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: သပိတ်ကျင်း. |
| MDY-12 | prefix | alphanumeric | Chanmyathazi | Mandalay Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ချမ်းမြသာစည်. |
| MDY-13 | prefix | alphanumeric | Chanayethazan | Mandalay Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ချမ်းအေးသာဇံ. Listenform ချမ်းအေးသာဇံ; Verwaltungsname auch ချမ်းအေးသာစံ. |
| MDY-14 | prefix | alphanumeric | Pyigyidagun | Mandalay Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ပြည်ကြီးတံခွန်. |
| MDY-15 | prefix | alphanumeric | Mahaaungmyay | Mandalay Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: မဟာအောင်မြေ. |
| MDY-16 | prefix | alphanumeric | Aungmyethazan | Mandalay Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: အောင်မြေသာဇံ. Listenform အောင်မြေသာဇံ; Verwaltungsname auch အောင်မြေသာစံ. |
| MDY-17 | prefix | alphanumeric | Patheingyi | Mandalay Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ပုသိမ်ကြီး. |
| MDY-18 | prefix | alphanumeric | Amarapura | Mandalay Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: အမရပူရ. |
| MDY-19 | prefix | alphanumeric | Mahlaing | Mandalay Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: မလှိုင်. |
| MDY-20 | prefix | alphanumeric | Meiktila | Mandalay Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: မိတ္ထီလာ. |
| MDY-21 | prefix | alphanumeric | Wundwin | Mandalay Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ဝမ်းတွင်း. |
| MDY-22 | prefix | alphanumeric | Thazi | Mandalay Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: သာစည်. |
| MDY-23 | prefix | alphanumeric | Ngazun | Mandalay Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ငါန်းဇွန်. |
| MDY-24 | prefix | alphanumeric | Taungtha | Mandalay Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: တောင်သာ. |
| MDY-25 | prefix | alphanumeric | Natogyi | Mandalay Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: နွားထိုးကြီး. |
| MDY-26 | prefix | alphanumeric | Myingyan | Mandalay Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: မြင်းခြံ. |
| MDY-27 | prefix | alphanumeric | Pyawbwe | Mandalay Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ပျော်ဘွယ်. |
| MDY-28 | prefix | alphanumeric | Yamethin | Mandalay Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ရမည်းသင်း. |
| MON-1 | prefix | alphanumeric | Kyaikmaraw | Mon State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ကျိုက်မရော. |
| MON-2 | prefix | alphanumeric | Chaungzon | Mon State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ချောင်းဆုံ. |
| MON-3 | prefix | alphanumeric | Mudon | Mon State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: မုဒုံ. |
| MON-4 | prefix | alphanumeric | Mawlamyine | Mon State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: မော်လမြိုင်. |
| MON-5 | prefix | alphanumeric | Ye | Mon State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ရေး. |
| MON-6 | prefix | alphanumeric | Thanbyuzayat | Mon State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: သံဖြူဇရပ်. |
| MON-7 | prefix | alphanumeric | Kyaikto | Mon State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ကျိုက်ထို. |
| MON-8 | prefix | alphanumeric | Paung | Mon State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ပေါင်. |
| MON-9 | prefix | alphanumeric | Bilin | Mon State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ဘီးလင်း. |
| MON-10 | prefix | alphanumeric | Thaton | Mon State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: သထုံ. |
| RKE-1 | prefix | alphanumeric | Kyaukpyu | Rakhine State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ကျောက်ဖြူ. |
| RKE-2 | prefix | alphanumeric | Manaung | Rakhine State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: မာန်အောင်. |
| RKE-3 | prefix | alphanumeric | Ramree | Rakhine State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ရမ်းဗြဲ. |
| RKE-4 | prefix | alphanumeric | Ann | Rakhine State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: အမ်း. |
| RKE-5 | prefix | alphanumeric | Sittwe | Rakhine State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: စစ်တွေ. |
| RKE-6 | prefix | alphanumeric | Pauktaw | Rakhine State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ပေါက်တော. |
| RKE-7 | prefix | alphanumeric | Ponnagyun | Rakhine State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ပုဏ္ဏားကျွန်း. |
| RKE-8 | prefix | alphanumeric | Rathedaung | Rakhine State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ရသေ့တောင်. |
| RKE-9 | prefix | alphanumeric | Buthidaung | Rakhine State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ဘူးသီးတောင်. |
| RKE-10 | prefix | alphanumeric | Maungdaw | Rakhine State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: မောင်တော. |
| RKE-11 | prefix | alphanumeric | Kyauktaw | Rakhine State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ကျောက်တော်. |
| RKE-12 | prefix | alphanumeric | Minbya | Rakhine State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: မင်းပြား. |
| RKE-13 | prefix | alphanumeric | Myebon | Rakhine State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: မြေပုံ. |
| RKE-14 | prefix | alphanumeric | Mrauk-U | Rakhine State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: မြောက်ဦး. |
| RKE-15 | prefix | alphanumeric | Gwa | Rakhine State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ဂွ. |
| RKE-16 | prefix | alphanumeric | Toungup | Rakhine State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: တောင်ကုတ်. |
| RKE-17 | prefix | alphanumeric | Thandwe | Rakhine State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: သံတွဲ. |
| YGN-1 | prefix | alphanumeric | Taikkyi | Yangon Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: တိုက်ကြီး. |
| YGN-2 | prefix | alphanumeric | Htantabin | Yangon Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ထန်းတပင်. |
| YGN-3 | prefix | alphanumeric | Mingaladon | Yangon Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: မင်္ဂလာဒုံ. |
| YGN-4 | prefix | alphanumeric | Hmawbi | Yangon Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: မှော်ဘီ. |
| YGN-5 | prefix | alphanumeric | Shwepyithar | Yangon Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ရွှေပြည်သာ. |
| YGN-6 | prefix | alphanumeric | Hlaingthaya | Yangon Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: လှိုင်သာယာ. Wikipedia nennt die Teilung am 27.1.2020; City Population führt East Hlaingtharya und West Hlaingtharya. Die Township-Listen von 2021 und 2023 und die Yangon-Regierungsseite führen weiter den ungeteilten Namen. Eigene Schildcodes für East und West sind nicht belegt. |
| YGN-7 | prefix | alphanumeric | Hlegu | Yangon Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: လှည်းကူး. |
| YGN-8 | prefix | alphanumeric | Insein | Yangon Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: အင်းစိန်. |
| YGN-9 | prefix | alphanumeric | Tamwe | Yangon Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: တာမွေ. |
| YGN-10 | prefix | alphanumeric | South Okkalapa | Yangon Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: တောင်ဥက္ကလာပ. |
| YGN-11 | prefix | alphanumeric | Dagon Seikkan Myothit | Yangon Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ဒဂုံမြို့သစ်(ဆိပ်ကမ်း). |
| YGN-12 | prefix | alphanumeric | South Dagon Myothit | Yangon Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ဒဂုံမြို့သစ်(တောင်ပိုင်း). |
| YGN-13 | prefix | alphanumeric | North Dagon Myothit | Yangon Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ဒဂုံမြို့သစ်(မြောက်ပိုင်း). |
| YGN-14 | prefix | alphanumeric | East Dagon Myothit | Yangon Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ဒဂုံမြို့သစ်(အရှေ့ပိုင်း). |
| YGN-15 | prefix | alphanumeric | Dawbon | Yangon Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ဒေါပုံ. |
| YGN-16 | prefix | alphanumeric | Pazundaung | Yangon Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ပုဇွန်တောင်. |
| YGN-17 | prefix | alphanumeric | Botahtaung | Yangon Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ဗိုလ်တထောင်. |
| YGN-18 | prefix | alphanumeric | Mingala Taungnyunt | Yangon Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: မင်္ဂလာတောင်ညွှန့်. Listenform မင်္ဂလာတောင်ညွှန့်. |
| YGN-19 | prefix | alphanumeric | North Okkalapa | Yangon Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: မြောက်ဥက္ကလာပ. |
| YGN-20 | prefix | alphanumeric | Yankin | Yangon Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ရန်ကင်း. |
| YGN-21 | prefix | alphanumeric | Thaketa | Yangon Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: သာကေတ. |
| YGN-22 | prefix | alphanumeric | Thingangyun | Yangon Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: သင်္ဃန်းကျွန်း. |
| YGN-23 | prefix | alphanumeric | Cocokyun | Yangon Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ကိုကိုးကျွန်း. |
| YGN-24 | prefix | alphanumeric | Kawhmu | Yangon Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ကော့မှူး. |
| YGN-25 | prefix | alphanumeric | Kyauktan | Yangon Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ကျောက်တန်း. |
| YGN-26 | prefix | alphanumeric | Kungyangon | Yangon Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ကွမ်းခြံကုန်း. |
| YGN-27 | prefix | alphanumeric | Kayan | Yangon Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ခရမ်း. |
| YGN-28 | prefix | alphanumeric | Seikgyi Kanaungto | Yangon Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ဆိပ်ကြီး/ ခနောင်တို. |
| YGN-29 | prefix | alphanumeric | Twantay | Yangon Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: တွံတေး. |
| YGN-30 | prefix | alphanumeric | Dala | Yangon Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ဒလ. |
| YGN-31 | prefix | alphanumeric | Thanlyin | Yangon Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: သန်လျင်. |
| YGN-32 | prefix | alphanumeric | Thongwa | Yangon Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: သုံးခွ. |
| YGN-33 | prefix | alphanumeric | Kamayut | Yangon Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ကမာရွတ်. |
| YGN-34 | prefix | alphanumeric | Kyauktada | Yangon Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ကျောက်တံတား. |
| YGN-35 | prefix | alphanumeric | Kyimyindaing | Yangon Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ကြည့်မြင်တိုင်. |
| YGN-36 | prefix | alphanumeric | Sanchaung | Yangon Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: စမ်းချောင်း. |
| YGN-37 | prefix | alphanumeric | Seikkan | Yangon Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ဆိပ်ကမ်း. Wikipedia nennt die Auflösung im Februar 2020 und die Aufteilung auf Botataung und Lanmadaw. Die Township-Listen von 2021 und 2023 und die Yangon-Regierungsseite führen ဆိပ်ကမ်း weiter. Ob YGN-37 noch neu vergeben wird, ist nicht gesondert belegt. |
| YGN-38 | prefix | alphanumeric | Dagon | Yangon Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ဒဂုံ. |
| YGN-39 | prefix | alphanumeric | Pabedan | Yangon Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ပန်းဘဲတန်း. |
| YGN-40 | prefix | alphanumeric | Bahan | Yangon Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ဗဟန်း. |
| YGN-41 | prefix | alphanumeric | Mayangon | Yangon Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: မရမ်းကုန်း. |
| YGN-42 | prefix | alphanumeric | Latha | Yangon Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: လသာ. |
| YGN-43 | prefix | alphanumeric | Lanmadaw | Yangon Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: လမ်းမတော်. |
| YGN-44 | prefix | alphanumeric | Hlaing | Yangon Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: လှိုင်. |
| YGN-45 | prefix | alphanumeric | Ahlon | Yangon Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: အလုံ. |
| SHN-1 | prefix | alphanumeric | Kyaukme | Shan State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ကျောက်မဲ. Für Shan und Tanintharyi liegt nur die Liste vom 1.7.2021 vor. |
| SHN-2 | prefix | alphanumeric | Namtu | Shan State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: နမ္မတူ. Für Shan und Tanintharyi liegt nur die Liste vom 1.7.2021 vor. |
| SHN-3 | prefix | alphanumeric | Namhsan | Shan State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: နမ့်ဆန်. Für Shan und Tanintharyi liegt nur die Liste vom 1.7.2021 vor. |
| SHN-4 | prefix | alphanumeric | SHN-4 | Shan State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ခင်ချို. City Population führt im Bezirk Kyaukme die Township Nawnghkio mit dem Namen နောင်ချို. Eine Quelle, die ခင်ချို mit Nawnghkio gleichsetzt, fehlt. region_name wiederholt deshalb den Code. Für Shan und Tanintharyi liegt nur die Liste vom 1.7.2021 vor. |
| SHN-5 | prefix | alphanumeric | Mantong | Shan State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: မန်တုံ. Für Shan und Tanintharyi liegt nur die Liste vom 1.7.2021 vor. |
| SHN-6 | prefix | alphanumeric | Hsipaw | Shan State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: သီပေါ. Für Shan und Tanintharyi liegt nur die Liste vom 1.7.2021 vor. |
| SHN-7 | prefix | alphanumeric | Kengtung | Shan State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ကျိုင်းတုံ. Für Shan und Tanintharyi liegt nur die Liste vom 1.7.2021 vor. |
| SHN-8 | prefix | alphanumeric | Mongkhet | Shan State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: မိုင်းခတ်. Für Shan und Tanintharyi liegt nur die Liste vom 1.7.2021 vor. |
| SHN-9 | prefix | alphanumeric | Mongyang | Shan State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: မိုင်းယန်း. Für Shan und Tanintharyi liegt nur die Liste vom 1.7.2021 vor. |
| SHN-10 | prefix | alphanumeric | Mongla | Shan State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: မိုင်းလား. Für Shan und Tanintharyi liegt nur die Liste vom 1.7.2021 vor. |
| SHN-11 | prefix | alphanumeric | Mongping | Shan State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: မိုင်းပျဉ်း. Für Shan und Tanintharyi liegt nur die Liste vom 1.7.2021 vor. |
| SHN-12 | prefix | alphanumeric | Tachileik | Shan State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: တာချီလိတ်. Für Shan und Tanintharyi liegt nur die Liste vom 1.7.2021 vor. |
| SHN-13 | prefix | alphanumeric | Monghpyak | Shan State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: မိုင်းဖြတ်. Für Shan und Tanintharyi liegt nur die Liste vom 1.7.2021 vor. |
| SHN-14 | prefix | alphanumeric | Mongyawng | Shan State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: မိုင်းယောင်း. Für Shan und Tanintharyi liegt nur die Liste vom 1.7.2021 vor. |
| SHN-15 | prefix | alphanumeric | Kalaw | Shan State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ကလော. Für Shan und Tanintharyi liegt nur die Liste vom 1.7.2021 vor. |
| SHN-16 | prefix | alphanumeric | Hsihseng | Shan State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ဆီဆိုင်. Für Shan und Tanintharyi liegt nur die Liste vom 1.7.2021 vor. |
| SHN-17 | prefix | alphanumeric | Nyaungshwe | Shan State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ညောင်ရွှေ. Für Shan und Tanintharyi liegt nur die Liste vom 1.7.2021 vor. |
| SHN-18 | prefix | alphanumeric | Taunggyi | Shan State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: တောင်ကြီး. Für Shan und Tanintharyi liegt nur die Liste vom 1.7.2021 vor. |
| SHN-19 | prefix | alphanumeric | Pindaya | Shan State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ပင်းတယ. Für Shan und Tanintharyi liegt nur die Liste vom 1.7.2021 vor. |
| SHN-20 | prefix | alphanumeric | Pinlaung | Shan State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ပင်လောင်း. Für Shan und Tanintharyi liegt nur die Liste vom 1.7.2021 vor. |
| SHN-21 | prefix | alphanumeric | Pekon | Shan State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ဖယ်ခုံ. Für Shan und Tanintharyi liegt nur die Liste vom 1.7.2021 vor. |
| SHN-22 | prefix | alphanumeric | Ywangan | Shan State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ရွာငံ. Für Shan und Tanintharyi liegt nur die Liste vom 1.7.2021 vor. |
| SHN-23 | prefix | alphanumeric | Lawksawk | Shan State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ရပ်စောက်. Für Shan und Tanintharyi liegt nur die Liste vom 1.7.2021 vor. |
| SHN-24 | prefix | alphanumeric | Hopong | Shan State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ဟိုပုံး. Für Shan und Tanintharyi liegt nur die Liste vom 1.7.2021 vor. |
| SHN-25 | prefix | alphanumeric | Kutkai | Shan State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ကွတ်ခိုင်. Für Shan und Tanintharyi liegt nur die Liste vom 1.7.2021 vor. |
| SHN-26 | prefix | alphanumeric | Namhkan | Shan State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: နမ့်ခမ်း. Für Shan und Tanintharyi liegt nur die Liste vom 1.7.2021 vor. |
| SHN-27 | prefix | alphanumeric | Muse | Shan State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: မူဆယ်. Für Shan und Tanintharyi liegt nur die Liste vom 1.7.2021 vor. |
| SHN-28 | prefix | alphanumeric | Mabein | Shan State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: မဘိမ်း. Für Shan und Tanintharyi liegt nur die Liste vom 1.7.2021 vor. |
| SHN-29 | prefix | alphanumeric | Mongmit | Shan State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: မိုးမိတ်. Für Shan und Tanintharyi liegt nur die Liste vom 1.7.2021 vor. |
| SHN-30 | prefix | alphanumeric | Namphan | Shan State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: နားဖန်း. Für Shan und Tanintharyi liegt nur die Liste vom 1.7.2021 vor. |
| SHN-31 | prefix | alphanumeric | Pangsang | Shan State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ပန်ဆန်း(ပန်ခမ်း). Für Shan und Tanintharyi liegt nur die Liste vom 1.7.2021 vor. |
| SHN-32 | prefix | alphanumeric | Matman | Shan State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: မက်မန်း. Für Shan und Tanintharyi liegt nur die Liste vom 1.7.2021 vor. |
| SHN-33 | prefix | alphanumeric | Monghsat | Shan State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: မိုင်းဆတ်. Für Shan und Tanintharyi liegt nur die Liste vom 1.7.2021 vor. |
| SHN-34 | prefix | alphanumeric | Mongton | Shan State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: မိုင်းတုံ. Für Shan und Tanintharyi liegt nur die Liste vom 1.7.2021 vor. |
| SHN-35 | prefix | alphanumeric | Kunlong | Shan State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ကွမ်လုံ. Listenform ကွမ်လုံ; Verwaltungsname ကွမ်းလုံ. Für Shan und Tanintharyi liegt nur die Liste vom 1.7.2021 vor. |
| SHN-36 | prefix | alphanumeric | Tangyan | Shan State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: တန့်ယန်း. Für Shan und Tanintharyi liegt nur die Liste vom 1.7.2021 vor. |
| SHN-37 | prefix | alphanumeric | Mongyai | Shan State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: မိုင်းရယ်. Für Shan und Tanintharyi liegt nur die Liste vom 1.7.2021 vor. |
| SHN-38 | prefix | alphanumeric | Lashio | Shan State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: လားရှိုး. Für Shan und Tanintharyi liegt nur die Liste vom 1.7.2021 vor. |
| SHN-39 | prefix | alphanumeric | Hsenwi | Shan State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: သိန္နီ. Für Shan und Tanintharyi liegt nur die Liste vom 1.7.2021 vor. |
| SHN-40 | prefix | alphanumeric | Mongnai | Shan State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: မိုးနဲ့. Listenform မိုးနဲ့; Verwaltungsname မိုးနဲ. Für Shan und Tanintharyi liegt nur die Liste vom 1.7.2021 vor. |
| SHN-41 | prefix | alphanumeric | Mongpan | Shan State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: မိုင်းပန်. Für Shan und Tanintharyi liegt nur die Liste vom 1.7.2021 vor. |
| SHN-42 | prefix | alphanumeric | Mawkmai | Shan State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: မောက်မယ်. Für Shan und Tanintharyi liegt nur die Liste vom 1.7.2021 vor. |
| SHN-43 | prefix | alphanumeric | Langkho | Shan State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: လင်းခေး. Für Shan und Tanintharyi liegt nur die Liste vom 1.7.2021 vor. |
| SHN-44 | prefix | alphanumeric | Konkyan | Shan State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ကုန်းကြမ်း. Für Shan und Tanintharyi liegt nur die Liste vom 1.7.2021 vor. |
| SHN-45 | prefix | alphanumeric | Laukkaing | Shan State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: လောက်ကိုင်. Für Shan und Tanintharyi liegt nur die Liste vom 1.7.2021 vor. |
| SHN-46 | prefix | alphanumeric | Kyethi | Shan State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ကျေးသီး. Für Shan und Tanintharyi liegt nur die Liste vom 1.7.2021 vor. |
| SHN-47 | prefix | alphanumeric | Kunhing | Shan State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ကွန်ဟိန်း. Für Shan und Tanintharyi liegt nur die Liste vom 1.7.2021 vor. |
| SHN-48 | prefix | alphanumeric | Nansang | Shan State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: နမ့်စန်. Für Shan und Tanintharyi liegt nur die Liste vom 1.7.2021 vor. |
| SHN-49 | prefix | alphanumeric | Mongkung | Shan State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: မိုင်းကိုင်. Für Shan und Tanintharyi liegt nur die Liste vom 1.7.2021 vor. |
| SHN-50 | prefix | alphanumeric | Monghsu | Shan State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: မိုင်းရှူး. Für Shan und Tanintharyi liegt nur die Liste vom 1.7.2021 vor. |
| SHN-51 | prefix | alphanumeric | Laihka | Shan State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: လဲချား. Für Shan und Tanintharyi liegt nur die Liste vom 1.7.2021 vor. |
| SHN-52 | prefix | alphanumeric | Loilem | Shan State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: လွိုင်လင်. Für Shan und Tanintharyi liegt nur die Liste vom 1.7.2021 vor. |
| SHN-53 | prefix | alphanumeric | Pangwaun | Shan State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ပန်ဝိုင်. Für Shan und Tanintharyi liegt nur die Liste vom 1.7.2021 vor. |
| SHN-54 | prefix | alphanumeric | Mongmao | Shan State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: မိုင်းမော. Für Shan und Tanintharyi liegt nur die Liste vom 1.7.2021 vor. |
| SHN-55 | prefix | alphanumeric | Hopang | Shan State | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ဟိုပန်. Für Shan und Tanintharyi liegt nur die Liste vom 1.7.2021 vor. |
| AYY-1 | prefix | alphanumeric | Kangyidaunt | Ayeyarwady Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ကန်ကြီးထောင့်. |
| AYY-2 | prefix | alphanumeric | Kyaunggon | Ayeyarwady Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ကျောင်းကုန်း. |
| AYY-3 | prefix | alphanumeric | Kyonpyaw | Ayeyarwady Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ကျုံပျော်. |
| AYY-4 | prefix | alphanumeric | Ngapudaw | Ayeyarwady Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ငပုတော. |
| AYY-5 | prefix | alphanumeric | Pathein | Ayeyarwady Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ပုသိမ်. |
| AYY-6 | prefix | alphanumeric | Yegyi | Ayeyarwady Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ရေကြည်. |
| AYY-7 | prefix | alphanumeric | Thabaung | Ayeyarwady Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: သာပေါင်း. |
| AYY-8 | prefix | alphanumeric | Kyaiklat | Ayeyarwady Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ကျိုက်လတ်. |
| AYY-9 | prefix | alphanumeric | Dedaye | Ayeyarwady Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ဒေးဒရဲ. |
| AYY-10 | prefix | alphanumeric | Pyapon | Ayeyarwady Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ဖျာပုံ. |
| AYY-11 | prefix | alphanumeric | Bogale | Ayeyarwady Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ဘိုကလေး. |
| AYY-12 | prefix | alphanumeric | Nyaungdon | Ayeyarwady Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ညောင်တုန်း. |
| AYY-13 | prefix | alphanumeric | Danubyu | Ayeyarwady Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ဓနုဖြူ. |
| AYY-14 | prefix | alphanumeric | Pantanaw | Ayeyarwady Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ပန်းတနော်. |
| AYY-15 | prefix | alphanumeric | Maubin | Ayeyarwady Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: မအူပင်. |
| AYY-16 | prefix | alphanumeric | Myaungmya | Ayeyarwady Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: မြောင်းမြ. |
| AYY-17 | prefix | alphanumeric | Wakema | Ayeyarwady Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ဝါးခယ်မ. |
| AYY-18 | prefix | alphanumeric | Einme | Ayeyarwady Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: အိမ်မဲ. |
| AYY-19 | prefix | alphanumeric | Mawlamyinegyun | Ayeyarwady Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: မော်လမြိုင်ကျွန်း. |
| AYY-20 | prefix | alphanumeric | Labutta | Ayeyarwady Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: လပ္ပတ္တာ. Listenform လပ္ပတ္တာ; die zweite Liste schreibt လပ်ပတ်တာ; Verwaltungsname လပွတ္တာ. |
| AYY-21 | prefix | alphanumeric | Kyangin | Ayeyarwady Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ကြံခင်း. |
| AYY-22 | prefix | alphanumeric | Zalun | Ayeyarwady Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ဇလွန်. |
| AYY-23 | prefix | alphanumeric | Myanaung | Ayeyarwady Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: မြန်အောင်. Beide Listen setzen die Ordnungszahl 23, drucken den Code aber als AYY32; die Nachbarn sind AYY-22 und AYY-24. Übernommen ist AYY-23. |
| AYY-24 | prefix | alphanumeric | Lemyethna | Ayeyarwady Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: လေးမျက်နှာ. |
| AYY-25 | prefix | alphanumeric | Hinthada | Ayeyarwady Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ဟင်္သာတ. |
| AYY-26 | prefix | alphanumeric | Ingapu | Ayeyarwady Region | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: အင်္ဂပူ. |
| NPW-1 | prefix | alphanumeric | Zabuthiri | Naypyidaw Union Territory | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ဇမ္ဗူသီရိ. |
| NPW-2 | prefix | alphanumeric | Detkhinathiri | Naypyidaw Union Territory | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ဒက္ခိဏသီရိ. |
| NPW-3 | prefix | alphanumeric | Pyinmana | Naypyidaw Union Territory | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ပျဉ်းမနား. |
| NPW-4 | prefix | alphanumeric | Lewe | Naypyidaw Union Territory | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: လယ်ဝေး. |
| NPW-5 | prefix | alphanumeric | Zeyarthiri | Naypyidaw Union Territory | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ဇေယျာသီရိ. |
| NPW-6 | prefix | alphanumeric | Tatkon | Naypyidaw Union Territory | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: တပ်ကုန်း. |
| NPW-7 | prefix | alphanumeric | Pobbathiri | Naypyidaw Union Territory | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ပုဗ္ဗသီရိ. |
| NPW-8 | prefix | alphanumeric | Ottarathiri | Naypyidaw Union Territory | ja | Township-Code in der oberen Zeile seit 1.7.2021. Burmesischer Name in der Liste: ဥတ္တရသီရိ. |
