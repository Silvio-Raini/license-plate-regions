# Nigeria (NG)

- Kontinent: Afrika
- Einträge: 838 (777 aktiv, 61 nicht aktiv)
- Daten: [`NG.json`](../../data/countries/NG.json)
- Hinweise: [`NG.md`](../../notes/NG.md)
- Quellen: [`NG.md`](../../sources/NG.md)

## Weitere Informationen

# Nigeria (NG)

## Aktuelles System
Seit 1992 tragen zivile Kennzeichen einen dreistelligen LGA-Code. Von 1992 bis 2011 stand er am Ende (`AB123-CDE`, `position: suffix`). Seit der Umstellung 2011 steht derselbe Code vorn (`ABC-123DE`, `position: prefix`). Der Bundesstaat steht als Name und Slogan auf dem Schild, nicht als eigener Regionalcode im aktuellen Zivilformat.

Nigeria hat 36 Bundesstaaten und das Federal Capital Territory, zusammen 768 Local Government Areas und 6 Area Councils. Der Datensatz enthält diese 774 Codes plus drei weitere FCT-Zulassungscodes: RSH Karshi, RBC Rubochi und YAB Yaba. Diese drei sind keine der sechs gesetzlichen Area Councils.

`region_name` ist der englische LGA-Name. `parent_region` ist der Bundesstaat bzw. Federal Capital Territory. Wo Listen denselben Code verschiedenen LGA zuordnen, entscheidet der belegte Hauptort: Agbor = Ika South, Owa-Oyibu = Ika North East, Odo Ere = Yagba West, Isanlu = Yagba East, Eruwa = Ibarapa East, Igbo-Ora = Ibarapa Central, Ayete = Ibarapa North, Akure = Akure South, Ikare = Akoko North-East, Oka Akoko = Akoko South-West, Isua = Akoko South-East.

## Abweichende zusammengestellte Listen
Eine zweite Listenfamilie vertauscht bei mehreren LGA Buchstaben oder die Zuordnung. Übernommen ist der Code, den die Kennzeichenliste von 2010 und das Verzeichnis von 2026 gemeinsam führen, sofern der Hauptort dazu passt. Die abweichenden Codes sind nicht als eigene Einträge geführt:

- Orsu AWT statt AWD; Bodinga DBN statt BDN; Binji BJN statt BNJ; Uhunmwonde HER statt EHR; Gabasawa DSW statt GSW; Akamkpa RAM statt KAM; Ikole RLE statt KLE; Malumfashi MNF statt MLF; Ibadan North-West MRK statt NRK; Odigbo REF statt REE; Shagamu SMG statt SGM; Remo North JRM statt SRA; Tofa TEA statt TFA; Ado-Odo/Ota OTA statt TTD; Ijebu North East JNE statt TTN; Wushishi WSU statt WSH.
- Dieselbe Listenfamilie vertauscht Ika, Yagba, Akure, Akoko und Ibarapa. Ilaje fehlt dort; der Code GBA ist anderweitig für Ilaje bzw. Igbokoda belegt.

## Historisch
Abgelöste LGA-Codes aus der Liste von 2010 sind mit `is_active: false` erfasst, wenn aktuelle Verzeichnisse für dieselbe LGA einen anderen Code nennen. Wo eine Liste von 2019 oder 2020 den alten Code noch als aktuellen Präfix führte, steht `position: prefix`; sonst `suffix` für das System bis 2011.

Wiederverwendete Codes:
- KAT: 2010 Katsina, heute Kaita. Katsina trägt KTN.
- KRF: 2010 Kurfi in Katsina, heute Kirfi in Bauchi. Kurfi trägt KUF.
- SHM: 2010 Shomolu in Lagos, heute Shongom in Gombe. Shomolu trägt SMK.

Vor 1992 gab es regionale und städtische Codes. Belegt und aufgenommen sind LA Lagos, ON Onitsha, BYA Jos, WD Ondo, ENC Enugu, OY und YY für Oyo, BD und BB für Bendel bzw. Benin City sowie D für Ikorodu.

## Nicht erfasst
- Regierungs-, Militär-, Polizei-, Diplomaten-, Konsular- und Händlerkennzeichen.
- Personalisierte Kennzeichen.
- Die Angabe BA und LA in einer Wikipedia-Tabelle ist nicht als eigener Zivilcode übernommen; der Staat steht im aktuellen Format als Name auf dem Schild.

## Lücken
- Vor 1992 fehlt eine vollständige Codeliste. Nicht übernommen: OO, nur vermutet als Abuja; Z, nur durch das Foto eines Fahrzeugs in Zaria belegt; WAC, als Oyo-Kennzeichen beschrieben, aber nicht als Ortscode aufgelöst; OG…E für Ake Abeokuta, weil Regions- und Ortsbuchstabe nur zusammen belegt sind; LAB, ohne Auflösung.
- Aus der Liste von 2010 nicht übernommen, weil die Ortsangabe nicht eindeutig ist: AED Ekpe-Atai, APB Adoni/Opobo, AUQ Uquo-Ibeno.
- Die Liste von 2010 ordnet KAA Oka bzw. Akoko South und KAK Ikare bzw. Akoko North East zu. Spätere Ondo-Listen ordnen KAA Ikare und KAK Oka zu. Als aktuell ist die spätere Zuordnung übernommen; ein früherer Bedeutungswandel ist nicht gesondert als historischer Eintrag geführt.
- Eine weitere Ausgabe von EKD und DWN nach 2011 ist nur durch Listen von 2020 belegt, nicht durch eine amtliche Ablöseliste. Sie sind als historisch geführt, weil die Verzeichnisse von 2025 und 2026 AKA und SGD nennen.
- Eine amtliche FRSC-Gesamtliste der LGA-Codes war nicht abrufbar.

## Quellen

# Quellen NG (abgerufen Dezember 2026)

- https://en.wikipedia.org/wiki/Vehicle_registration_plates_of_Nigeria
- https://en.wikipedia.org/wiki/Local_government_areas_of_Nigeria
- https://en.wikipedia.org/wiki/Ika_South
- https://en.wikipedia.org/wiki/Akoko_North-East
- https://en.wikipedia.org/wiki/Akoko_South-East
- https://en.wikipedia.org/wiki/Akoko_South-West
- https://en.wikipedia.org/wiki/Akure_South
- https://en.wikipedia.org/wiki/Ibarapa_East
- https://en.wikipedia.org/wiki/Ibarapa_Central
- https://en.wikipedia.org/wiki/Ibarapa_North
- https://en.wikipedia.org/wiki/Yagba_East
- https://en.wikipedia.org/wiki/Yagba_West
- https://awoofcarsauction.com/plate-number-codes
- https://awoofcarsauction.com/plate-number-codes/abia
- https://awoofcarsauction.com/plate-number-codes/adamawa
- https://awoofcarsauction.com/plate-number-codes/akwa-ibom
- https://awoofcarsauction.com/plate-number-codes/anambra
- https://awoofcarsauction.com/plate-number-codes/bauchi
- https://awoofcarsauction.com/plate-number-codes/bayelsa
- https://awoofcarsauction.com/plate-number-codes/benue
- https://awoofcarsauction.com/plate-number-codes/borno
- https://awoofcarsauction.com/plate-number-codes/cross-river
- https://awoofcarsauction.com/plate-number-codes/delta
- https://awoofcarsauction.com/plate-number-codes/ebonyi
- https://awoofcarsauction.com/plate-number-codes/edo
- https://awoofcarsauction.com/plate-number-codes/ekiti
- https://awoofcarsauction.com/plate-number-codes/enugu
- https://awoofcarsauction.com/plate-number-codes/gombe
- https://awoofcarsauction.com/plate-number-codes/imo
- https://awoofcarsauction.com/plate-number-codes/jigawa
- https://awoofcarsauction.com/plate-number-codes/kaduna
- https://awoofcarsauction.com/plate-number-codes/kano
- https://awoofcarsauction.com/plate-number-codes/katsina
- https://awoofcarsauction.com/plate-number-codes/kebbi
- https://awoofcarsauction.com/plate-number-codes/kogi
- https://awoofcarsauction.com/plate-number-codes/kwara
- https://awoofcarsauction.com/plate-number-codes/lagos
- https://awoofcarsauction.com/plate-number-codes/nasarawa
- https://awoofcarsauction.com/plate-number-codes/niger
- https://awoofcarsauction.com/plate-number-codes/ogun
- https://awoofcarsauction.com/plate-number-codes/ondo
- https://awoofcarsauction.com/plate-number-codes/osun
- https://awoofcarsauction.com/plate-number-codes/oyo
- https://awoofcarsauction.com/plate-number-codes/plateau
- https://awoofcarsauction.com/plate-number-codes/rivers
- https://awoofcarsauction.com/plate-number-codes/sokoto
- https://awoofcarsauction.com/plate-number-codes/taraba
- https://awoofcarsauction.com/plate-number-codes/yobe
- https://awoofcarsauction.com/plate-number-codes/zamfara
- https://awoofcarsauction.com/plate-number-codes/abuja
- https://www.naira.autos/blog/nigeria-vehicle-plate-number-codes-all-states
- https://www.eduweb.com.ng/nigeria-vehicle-plate-number-codes/
- https://www.eduweb.com.ng/ondo-state-plate-number-codes/
- https://www.eduweb.com.ng/edo-state-plate-number-codes/
- http://www.authorandbookinfo.com/kingkong/where/ngr.htm
- https://web.archive.org/web/20101106024702/www.kingkong.demon.co.uk/where/ngr.htm
- https://uk.wikipedia.org/wiki/Номерні_знаки_Нігерії
- https://autojosh.com/codes-and-colors-on-nigerian-vehicle-registration-number-plates-and-their-meaning/
- https://autojosh.com/alphanumeric-codes-on-lagos-state-license-plate-numbers-and-their-meaning/
- https://autojosh.com/lagos-state-license-plate-number-codes-mean/
- https://autojosh.com/ogun-number-plate-codes/
- https://autojosh.com/alphanumeric-codes-on-ogun-state-license-plate-numbers-and-their-meaning/
- https://autojosh.com/edo-plate-number-codes/
- https://autojosh.com/the-heartbeat-of-nigeria-alphanumeric-codes-on-edo-state-license-plate-numbers-and-their-meaning/
- https://autojosh.com/oyo-plate-number-codes/
- https://autojosh.com/imo-state-plate-number-codes-meaning/
- https://autojosh.com/eastern-heart-land-codes-on-imo-state-license-plate-numbers-and-their-meaning/
- https://autojosh.com/home-of-hospitality-alphanumeric-codes-on-katsina-state-license-plate-numbers-and-their-meaning/
- https://autojosh.com/delta-plate-number-codes/
- https://autojosh.com/the-big-heart-codes-on-delta-state-license-plate-numbers-and-their-meaning/
- https://autojosh.com/abuja-number-plate-codes/
- https://autojosh.com/centre-of-unity-alphanumeric-codes-on-abuja-license-plate-numbers-and-their-meaning/
- https://carpapers.com.ng/2019/10/18/ondo-state-plate-numbers-and-their-local-governments/
- https://carpapers.com.ng/2019/10/13/oyo-state-plate-numbers-and-their-local-governments/
- https://globallicenseplates.com/en/countries/nigeria/
- https://globallicenseplates.com/en/countries/nigeria/old-plates/
- https://www.dna.nl/nigeria.htm
- https://blog.europlate.org.uk/2013/02/17/1044/
- http://www.sdiarticle1.in/prh/JSRR_22/2013/1378465044-9-Revised-manuscript_version2.pdf
- https://deltastate.gov.ng/about-delta/

## Kennzeichen

| Code | Position | Art | Region | Übergeordnete Region | Aktiv | Hinweise |
| --- | --- | --- | --- | --- | --- | --- |
| EZA | prefix | letters | Aba North | Abia | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| ABA | prefix | letters | Aba South | Abia | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| ACH | prefix | letters | Arochukwu | Abia | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BND | prefix | letters | Bende | Abia | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KWU | prefix | letters | Ikwuano | Abia | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KPU | prefix | letters | Isiala Ngwa North | Abia | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| MBA | prefix | letters | Isiala Ngwa South | Abia | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| MBL | prefix | letters | Isuikwuato | Abia | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| NGK | prefix | letters | Obi Ngwa | Abia | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| HAF | prefix | letters | Ohafia | Abia | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| SSM | prefix | letters | Osisioma Ngwa | Abia | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GWB | prefix | letters | Ugwunagbo | Abia | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KEK | prefix | letters | Ukwa East | Abia | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KKE | prefix | letters | Ukwa West | Abia | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| UNC | prefix | letters | Umu Nneochi | Abia | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| UMA | prefix | letters | Umuahia North | Abia | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| APR | prefix | letters | Umuahia South | Abia | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| DSA | prefix | letters | Demsa | Adamawa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| FUR | prefix | letters | Fufore | Adamawa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GAN | prefix | letters | Ganye | Adamawa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GRE | prefix | letters | Girei | Adamawa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GMB | prefix | letters | Gombi | Adamawa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GUY | prefix | letters | Guyuk | Adamawa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| HNG | prefix | letters | Hong | Adamawa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| JAD | prefix | letters | Jada | Adamawa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| LMR | prefix | letters | Lamurde | Adamawa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| MDG | prefix | letters | Madagali | Adamawa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| MAH | prefix | letters | Maiha | Adamawa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| MWA | prefix | letters | Mayo-Belwa | Adamawa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| MCH | prefix | letters | Michika | Adamawa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| MUB | prefix | letters | Mubi North | Adamawa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GYL | prefix | letters | Mubi South | Adamawa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| NUM | prefix | letters | Numan | Adamawa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| SHG | prefix | letters | Shelleng | Adamawa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| SNG | prefix | letters | Song | Adamawa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| TNG | prefix | letters | Toungo | Adamawa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| JMT | prefix | letters | Yola North | Adamawa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| YLA | prefix | letters | Yola South | Adamawa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| ABK | prefix | letters | Abak | Akwa Ibom | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KRT | prefix | letters | Eastern Obolo | Akwa Ibom | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KET | prefix | letters | Eket | Akwa Ibom | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KST | prefix | letters | Esit Eket | Akwa Ibom | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| AFH | prefix | letters | Essien Udim | Akwa Ibom | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| AEE | prefix | letters | Etim Ekpo | Akwa Ibom | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| ETN | prefix | letters | Etinan | Akwa Ibom | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| PNG | prefix | letters | Ibeno | Akwa Ibom | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| NGD | prefix | letters | Ibesikpo Asutan | Akwa Ibom | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BMT | prefix | letters | Ibiono-Ibom | Akwa Ibom | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| NYA | prefix | letters | Ika | Akwa Ibom | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KKN | prefix | letters | Ikono | Akwa Ibom | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KTS | prefix | letters | Ikot Abasi | Akwa Ibom | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KTE | prefix | letters | Ikot Ekpene | Akwa Ibom | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| DRK | prefix | letters | Ini | Akwa Ibom | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| TTU | prefix | letters | Itu | Akwa Ibom | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| ENW | prefix | letters | Mbo | Akwa Ibom | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| MKP | prefix | letters | Mkpat-Enin | Akwa Ibom | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| TAI | prefix | letters | Nsit-Atai | Akwa Ibom | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| AFG | prefix | letters | Nsit-Ibom | Akwa Ibom | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KTD | prefix | letters | Nsit-Ubium | Akwa Ibom | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| NTE | prefix | letters | Obot Akara | Akwa Ibom | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KPD | prefix | letters | Okobo | Akwa Ibom | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| ABT | prefix | letters | Onna | Akwa Ibom | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| RNN | prefix | letters | Oron | Akwa Ibom | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KTM | prefix | letters | Oruk Anam | Akwa Ibom | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| EYF | prefix | letters | Udung-Uko | Akwa Ibom | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KPK | prefix | letters | Ukanafun | Akwa Ibom | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| DUU | prefix | letters | Uruan | Akwa Ibom | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| UFG | prefix | letters | Urue-Offong/Oruko | Akwa Ibom | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| UYY | prefix | letters | Uyo | Akwa Ibom | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KTK | suffix | letters | Ukanafun | Akwa Ibom | nein | Historisch. 2010 für Ukanafun (Ikot Akpa Nkuk) belegt. Aktuelle Listen nennen KPK. |
| AGU | prefix | letters | Aguata | Anambra | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| AAH | prefix | letters | Anambra East | Anambra | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| NZM | prefix | letters | Anambra West | Anambra | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| NEN | prefix | letters | Anaocha | Anambra | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| ACA | prefix | letters | Awka North | Anambra | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| AWK | prefix | letters | Awka South | Anambra | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| NKK | prefix | letters | Ayamelum | Anambra | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KPP | prefix | letters | Dunukofia | Anambra | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| ZBL | prefix | letters | Ekwusigo | Anambra | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GDD | prefix | letters | Idemili North | Anambra | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| JJT | prefix | letters | Idemili South | Anambra | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| HAL | prefix | letters | Ihiala | Anambra | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| ABN | prefix | letters | Njikoka | Anambra | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| NNE | prefix | letters | Nnewi North | Anambra | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| UKP | prefix | letters | Nnewi South | Anambra | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| ATN | prefix | letters | Ogbaru | Anambra | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| NSH | prefix | letters | Onitsha North | Anambra | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| FGG | prefix | letters | Onitsha South | Anambra | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| AJL | prefix | letters | Orumba North | Anambra | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| UMZ | prefix | letters | Orumba South | Anambra | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| HTE | prefix | letters | Oyi | Anambra | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| ANU | suffix | letters | Nnewi South | Anambra | nein | Historisch. 2010 für Nnewi South (Ukpor) belegt. Aktuelle Listen nennen UKP. |
| ALK | prefix | letters | Alkaleri | Bauchi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BAU | prefix | letters | Bauchi | Bauchi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BGR | prefix | letters | Bogoro | Bauchi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| DBM | prefix | letters | Damban | Bauchi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| DRZ | prefix | letters | Darazo | Bauchi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| DAS | prefix | letters | Dass | Bauchi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GAM | prefix | letters | Gamawa | Bauchi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GJW | prefix | letters | Ganjuwa | Bauchi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GYD | prefix | letters | Giade | Bauchi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| TSG | prefix | letters | Itas/Gadau | Bauchi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| JMA | prefix | letters | Jama'are | Bauchi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KTG | prefix | letters | Katagum | Bauchi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KRF | prefix | letters | Kirfi | Bauchi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. Heute Kirfi in Bauchi. Eine Liste von 2010 ordnet KRF Kurfi in Katsina zu; Kurfi trägt heute KUF. |
| MSA | prefix | letters | Misau | Bauchi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| NNG | prefix | letters | Ningi | Bauchi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| SHR | prefix | letters | Shira | Bauchi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| TFB | prefix | letters | Tafawa Balewa | Bauchi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| TRR | prefix | letters | Toro | Bauchi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| WRJ | prefix | letters | Warji | Bauchi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| ZAK | prefix | letters | Zaki | Bauchi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KFM | suffix | letters | Ganjuwa | Bauchi | nein | Historisch. 2010 für Ganjuwa (Kafin Madaki) belegt. Aktuelle Listen nennen GJW. |
| KGA | suffix | letters | Katagum | Bauchi | nein | Historisch. 2010 für Katagum (Azare) belegt. Aktuelle Listen nennen KTG. |
| YAN | suffix | letters | Shira | Bauchi | nein | Historisch. 2010 für Shira (Yana) belegt. Aktuelle Listen nennen SHR. |
| BRS | prefix | letters | Brass | Bayelsa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KMR | prefix | letters | Ekeremor | Bayelsa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KMK | prefix | letters | Kolokuma/Opokuma | Bayelsa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| NEM | prefix | letters | Nembe | Bayelsa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GBB | prefix | letters | Ogbia | Bayelsa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| SAG | prefix | letters | Sagbama | Bayelsa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| SPR | prefix | letters | Southern Ijaw | Bayelsa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| YEN | prefix | letters | Yenagoa | Bayelsa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BB | suffix | letters | Benin City | Bendel | nein | Historisch. Stadtcode von Benin City im früheren Bendel, Beispiel BD 6662 BB. |
| GMU | prefix | letters | Ado | Benue | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GTU | prefix | letters | Agatu | Benue | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GKP | prefix | letters | Apa | Benue | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BKB | prefix | letters | Buruku | Benue | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GBK | prefix | letters | Gboko | Benue | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| YGJ | prefix | letters | Guma | Benue | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| ALD | prefix | letters | Gwer East | Benue | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| NAK | prefix | letters | Gwer West | Benue | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KAL | prefix | letters | Katsina-Ala | Benue | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| TSE | prefix | letters | Konshisha | Benue | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| WDP | prefix | letters | Kwande | Benue | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GBG | prefix | letters | Logo | Benue | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| MKD | prefix | letters | Makurdi | Benue | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BRT | prefix | letters | Obi | Benue | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BGT | prefix | letters | Ogbadibo | Benue | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| DKP | prefix | letters | Ohimini | Benue | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| JUX | prefix | letters | Oju | Benue | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| PKG | prefix | letters | Okpokwu | Benue | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| TKP | prefix | letters | Otukpo | Benue | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| WNN | prefix | letters | Tarka | Benue | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| UKM | prefix | letters | Ukum | Benue | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| SEL | prefix | letters | Ushongo | Benue | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| VDY | prefix | letters | Vandeikya | Benue | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| ADM | prefix | letters | Abadam | Borno | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| ASU | prefix | letters | Askira/Uba | Borno | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BAM | prefix | letters | Bama | Borno | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BAY | prefix | letters | Bayo | Borno | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BBU | prefix | letters | Biu | Borno | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| CBK | prefix | letters | Chibok | Borno | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| DAM | prefix | letters | Damboa | Borno | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| DKW | prefix | letters | Dikwa | Borno | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GUB | prefix | letters | Gubio | Borno | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GZM | prefix | letters | Guzamala | Borno | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GZA | prefix | letters | Gwoza | Borno | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| HWL | prefix | letters | Hawul | Borno | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| JRE | prefix | letters | Jere | Borno | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KGG | prefix | letters | Kaga | Borno | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KBG | prefix | letters | Kala/Balge | Borno | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KDG | prefix | letters | Konduga | Borno | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KWA | prefix | letters | Kukawa | Borno | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KWY | prefix | letters | Kwaya Kusar | Borno | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| MAF | prefix | letters | Mafa | Borno | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| MGM | prefix | letters | Magumeri | Borno | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| MAG | prefix | letters | Maiduguri | Borno | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| MAR | prefix | letters | Marte | Borno | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| MBR | prefix | letters | Mobbar | Borno | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| MNG | prefix | letters | Monguno | Borno | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| NGL | prefix | letters | Ngala | Borno | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| NGZ | prefix | letters | Nganzai | Borno | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| SHN | prefix | letters | Shani | Borno | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| ASK | suffix | letters | Askira/Uba | Borno | nein | Historisch. 2010 für Askira/Uba belegt. Aktuelle Listen nennen ASU. |
| TGD | prefix | letters | Abi | Cross River | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KAM | prefix | letters | Akamkpa | Cross River | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. Abweichende zusammengestellte Listen nennen für Akamkpa den Code RAM. |
| KTA | prefix | letters | Akpabuyo | Cross River | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BKS | prefix | letters | Bakassi | Cross River | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| ABE | prefix | letters | Bekwarra | Cross River | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| AKP | prefix | letters | Biase | Cross River | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BJE | prefix | letters | Boki | Cross River | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| CAL | prefix | letters | Calabar Municipal | Cross River | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| ANA | prefix | letters | Calabar South | Cross River | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| EFE | prefix | letters | Etung | Cross River | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KMM | prefix | letters | Ikom | Cross River | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BNS | prefix | letters | Obanliku | Cross River | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BRA | prefix | letters | Obubra | Cross River | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| UDU | prefix | letters | Obudu | Cross River | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| DUK | prefix | letters | Odukpani | Cross River | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GGJ | prefix | letters | Ogoja | Cross River | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GEP | prefix | letters | Yakurr | Cross River | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| CKK | prefix | letters | Yala | Cross River | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| SLK | prefix | letters | Aniocha North | Delta | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GWK | prefix | letters | Aniocha South | Delta | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BMA | prefix | letters | Bomadi | Delta | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BUR | prefix | letters | Burutu | Delta | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| SKL | prefix | letters | Ethiope East | Delta | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GRA | prefix | letters | Ethiope West | Delta | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| AYB | prefix | letters | Ika North East | Delta | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. Hauptort Owa-Oyibu gehört zu Ika North East. Mehrere Listen vertauschen die beiden Ika-LGA. |
| AGB | prefix | letters | Ika South | Delta | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. Hauptort Agbor gehört zu Ika South. Mehrere Listen vertauschen Ika South und Ika North East. |
| DSZ | prefix | letters | Isoko North | Delta | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| LEH | prefix | letters | Isoko South | Delta | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| ABH | prefix | letters | Ndokwa East | Delta | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KWC | prefix | letters | Ndokwa West | Delta | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KPE | prefix | letters | Okpe | Delta | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| AKU | prefix | letters | Oshimili North | Delta | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| ASB | prefix | letters | Oshimili South | Delta | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| PTN | prefix | letters | Patani | Delta | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| SAP | prefix | letters | Sapele | Delta | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| ALA | prefix | letters | Udu | Delta | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| UGH | prefix | letters | Ughelli North | Delta | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| JRT | prefix | letters | Ughelli South | Delta | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BKW | prefix | letters | Ukwuani | Delta | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| EFR | prefix | letters | Uvwie | Delta | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KLK | prefix | letters | Warri North | Delta | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| WWR | prefix | letters | Warri South | Delta | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GBJ | prefix | letters | Warri South West | Delta | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| DET | prefix | letters | Ethiope West | Delta | nein | Historisch. 2010 und 2020 für Ethiope West (Oghara) belegt. Aktuelle Listen nennen GRA. |
| DNB | prefix | letters | Ika North East | Delta | nein | Historisch. 2010 und 2020 für Ika North East (Owa-Oyibu) belegt. Aktuelle Listen nennen AYB. |
| WAR | suffix | letters | Warri South | Delta | nein | Historisch. 2010 für Warri South belegt. Aktuelle Listen nennen WWR. |
| ENC | prefix | letters | Enugu | East Central | nein | Historisch. Für Fahrzeuge aus Enugu in der früheren East Central Region belegt, Beispiel ENC 162. |
| AKL | prefix | letters | Abakaliki | Ebonyi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| AFK | prefix | letters | Afikpo North | Ebonyi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| EDA | prefix | letters | Afikpo South | Ebonyi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| UGB | prefix | letters | Ebonyi | Ebonyi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| EBJ | prefix | letters | Ezza North | Ebonyi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| NKE | prefix | letters | Ezza South | Ebonyi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| CHR | prefix | letters | Ikwo | Ebonyi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| ZLL | prefix | letters | Ishielu | Ebonyi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| SKA | prefix | letters | Ivo | Ebonyi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BKL | prefix | letters | Izzi | Ebonyi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BZR | prefix | letters | Ohaozara | Ebonyi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| HKW | prefix | letters | Ohaukwu | Ebonyi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| NCA | prefix | letters | Onicha | Ebonyi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GAR | prefix | letters | Akoko-Edo | Edo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| USL | prefix | letters | Egor | Edo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| RRU | prefix | letters | Esan Central | Edo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| URM | prefix | letters | Esan North-East | Edo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| UBJ | prefix | letters | Esan South-East | Edo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| EKP | prefix | letters | Esan West | Edo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| FUG | prefix | letters | Etsako Central | Edo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| AGD | prefix | letters | Etsako East | Edo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| AUC | prefix | letters | Etsako West | Edo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GUE | prefix | letters | Igueben | Edo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| DGE | prefix | letters | Ikpoba Okha | Edo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BEN | prefix | letters | Oredo | Edo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| ABD | prefix | letters | Orhionmwon | Edo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| AKA | prefix | letters | Ovia North-East | Edo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GBZ | prefix | letters | Ovia South-West | Edo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| AFZ | prefix | letters | Owan East | Edo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| SGD | prefix | letters | Owan West | Edo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| EHR | prefix | letters | Uhunmwonde | Edo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. Abweichende zusammengestellte Listen nennen für Uhunmwonde den Code HER. |
| EKD | prefix | letters | Ovia North-East | Edo | nein | Historisch. 2010 und 2020 für Ovia North-East (Okada) belegt. Aktuelle Listen nennen AKA. |
| DWN | prefix | letters | Owan West | Edo | nein | Historisch. 2010 und 2020 für Owan West (Sabongida Ora) belegt. Aktuelle Listen nennen SGD. |
| ADK | prefix | letters | Ado Ekiti | Ekiti | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| EFY | prefix | letters | Efon | Ekiti | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| MUE | prefix | letters | Ekiti East | Ekiti | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| LAW | prefix | letters | Ekiti South-West | Ekiti | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| AMK | prefix | letters | Ekiti West | Ekiti | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| EMR | prefix | letters | Emure | Ekiti | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| DEA | prefix | letters | Gbonyin | Ekiti | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| DEK | prefix | letters | Ido Osi | Ekiti | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| JER | prefix | letters | Ijero | Ekiti | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KER | prefix | letters | Ikere | Ekiti | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KLE | prefix | letters | Ikole | Ekiti | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. Abweichende zusammengestellte Listen nennen für Ikole den Code RLE. |
| YEK | prefix | letters | Ilejemeje | Ekiti | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GED | prefix | letters | Irepodun/Ifelodun | Ekiti | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| SSE | prefix | letters | Ise/Orun | Ekiti | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| TUN | prefix | letters | Moba | Ekiti | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| YEE | prefix | letters | Oye | Ekiti | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| NDM | suffix | letters | Ekiti East | Ekiti | nein | Historisch. 2010 unter Ondo für Ekiti East (Omuo-Ekiti) geführt; Ekiti East liegt heute in Ekiti. Aktuelle Listen nennen MUE. |
| DBR | prefix | letters | Aninri | Enugu | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| AWG | prefix | letters | Awgu | Enugu | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| NKW | prefix | letters | Enugu East | Enugu | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| ENU | prefix | letters | Enugu North | Enugu | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| UWN | prefix | letters | Enugu South | Enugu | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| AGW | prefix | letters | Ezeagu | Enugu | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GBD | prefix | letters | Igbo Etiti | Enugu | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| ENZ | prefix | letters | Igbo Eze North | Enugu | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BBG | prefix | letters | Igbo Eze South | Enugu | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KEM | prefix | letters | Isi Uzo | Enugu | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| MGL | prefix | letters | Nkanu East | Enugu | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| AGN | prefix | letters | Nkanu West | Enugu | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| NSK | prefix | letters | Nsukka | Enugu | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| JRV | prefix | letters | Oji River | Enugu | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BLF | prefix | letters | Udenu | Enugu | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| UDD | prefix | letters | Udi | Enugu | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| UMU | prefix | letters | Uzo-Uwani | Enugu | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| ABJ | prefix | letters | Abaji | Federal Capital Territory | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| ABC | prefix | letters | Abuja Municipal Area Council | Federal Capital Territory | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BWR | prefix | letters | Bwari | Federal Capital Territory | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GWA | prefix | letters | Gwagwalada | Federal Capital Territory | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| RSH | prefix | letters | Karshi | Federal Capital Territory | ja | Zulassungsstelle im Federal Capital Territory, keiner der sechs Area Councils. Seit 2011 Präfix; 1992–2011 am Ende. |
| KUJ | prefix | letters | Kuje | Federal Capital Territory | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KWL | prefix | letters | Kwali | Federal Capital Territory | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| RBC | prefix | letters | Rubochi | Federal Capital Territory | ja | Zulassungsstelle im Federal Capital Territory, keiner der sechs Area Councils. Seit 2011 Präfix; 1992–2011 am Ende. |
| YAB | prefix | letters | Yaba | Federal Capital Territory | ja | Zulassungsstelle im Federal Capital Territory, keiner der sechs Area Councils. Seit 2011 Präfix; 1992–2011 am Ende. |
| AKK | prefix | letters | Akko | Gombe | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BLG | prefix | letters | Balanga | Gombe | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BLR | prefix | letters | Billiri | Gombe | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| DKU | prefix | letters | Dukku | Gombe | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| FKY | prefix | letters | Funakaye | Gombe | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GME | prefix | letters | Gombe | Gombe | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KLT | prefix | letters | Kaltungo | Gombe | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KWM | prefix | letters | Kwami | Gombe | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| NFD | prefix | letters | Nafada | Gombe | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| SHM | prefix | letters | Shongom | Gombe | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. Heute Shongom in Gombe. Eine Liste von 2010 ordnet SHM Somolu in Lagos zu; Somolu trägt heute SMK. |
| YDB | prefix | letters | Yamaltu/Deba | Gombe | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BTA | suffix | letters | Balanga | Gombe | nein | Historisch. 2010 unter Bauchi für Balanga (Talasse) geführt; Balanga liegt heute in Gombe. Aktuelle Listen nennen BLG. |
| NFB | suffix | letters | Nafada | Gombe | nein | Historisch. 2010 unter Bauchi für Nafada (Bajoga) geführt; Nafada liegt heute in Gombe. Aktuelle Listen nennen NFD. |
| ABB | prefix | letters | Aboh Mbaise | Imo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| AFR | prefix | letters | Ahiazu Mbaise | Imo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| EHM | prefix | letters | Ehime Mbano | Imo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| ETU | prefix | letters | Ezinihitte | Imo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| URU | prefix | letters | Ideato North | Imo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| DFB | prefix | letters | Ideato South | Imo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| EKE | prefix | letters | Ihitte/Uboma | Imo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KED | prefix | letters | Ikeduru | Imo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| UML | prefix | letters | Isiala Mbano | Imo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| UMD | prefix | letters | Isu | Imo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| NWA | prefix | letters | Mbaitoli | Imo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| NGN | prefix | letters | Ngor Okpala | Imo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| UMK | prefix | letters | Njaba | Imo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| NKR | prefix | letters | Nkwerre | Imo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| AMG | prefix | letters | Nwangele | Imo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| TTK | prefix | letters | Obowo | Imo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GUA | prefix | letters | Oguta | Imo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| EBM | prefix | letters | Ohaji/Egbema | Imo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KGE | prefix | letters | Okigwe | Imo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KWE | prefix | letters | Onuimo | Imo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| RLU | prefix | letters | Orlu | Imo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| AWD | prefix | letters | Orsu | Imo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. Abweichende zusammengestellte Listen nennen für Orsu den Code AWT. |
| MMA | prefix | letters | Oru East | Imo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| NGB | prefix | letters | Oru West | Imo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| WER | prefix | letters | Owerri Municipal | Imo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| RRT | prefix | letters | Owerri North | Imo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| UMG | prefix | letters | Owerri West | Imo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KGF | prefix | letters | Okigwe | Imo | nein | Historisch. 2010 und 2019 für Okigwe belegt. Aktuelle Listen nennen KGE. |
| MGD | prefix | letters | Oru | Imo | nein | Historisch. 2010 und 2019 für das frühere Oru (Mgbidi) belegt. Oru ist heute in Oru East und Oru West geteilt. |
| AUY | prefix | letters | Auyo | Jigawa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BBR | prefix | letters | Babura | Jigawa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BKD | prefix | letters | Birnin Kudu | Jigawa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BNW | prefix | letters | Birniwa | Jigawa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BUJ | prefix | letters | Buji | Jigawa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| DUT | prefix | letters | Dutse | Jigawa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GGW | prefix | letters | Gagarawa | Jigawa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GRK | prefix | letters | Garki | Jigawa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GML | prefix | letters | Gumel | Jigawa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GRR | prefix | letters | Guri | Jigawa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GRM | prefix | letters | Gwaram | Jigawa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GWW | prefix | letters | Gwiwa | Jigawa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| HJA | prefix | letters | Hadejia | Jigawa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| JHN | prefix | letters | Jahun | Jigawa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KHS | prefix | letters | Kafin Hausa | Jigawa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KGM | prefix | letters | Kaugama | Jigawa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KZR | prefix | letters | Kazaure | Jigawa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KKM | prefix | letters | Kiri Kasama | Jigawa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KYW | prefix | letters | Kiyawa | Jigawa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| MGR | prefix | letters | Maigatari | Jigawa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| MMR | prefix | letters | Malam Madori | Jigawa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| MGA | prefix | letters | Miga | Jigawa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| RNG | prefix | letters | Ringim | Jigawa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| RRN | prefix | letters | Roni | Jigawa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| STK | prefix | letters | Sule Tankarkar | Jigawa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| TAR | prefix | letters | Taura | Jigawa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| YKS | prefix | letters | Yankwashi | Jigawa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BMW | suffix | letters | Birniwa | Jigawa | nein | Historisch. 2010 für Birniwa belegt. Aktuelle Listen nennen BNW. |
| DTU | suffix | letters | Dutse | Jigawa | nein | Historisch. 2010 für Dutse belegt. Aktuelle Listen nennen DUT. |
| WWA | suffix | letters | Gwiwa | Jigawa | nein | Historisch. 2010 für Gwiwa belegt. Aktuelle Listen nennen GWW. |
| RNM | suffix | letters | Ringim | Jigawa | nein | Historisch. 2010 für Ringim belegt. Aktuelle Listen nennen RNG. |
| RNJ | suffix | letters | Roni | Jigawa | nein | Historisch. 2010 für Roni belegt. Aktuelle Listen nennen RRN. |
| BNG | prefix | letters | Birnin Gwari | Kaduna | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KJM | prefix | letters | Chikun | Kaduna | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GKW | prefix | letters | Giwa | Kaduna | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| TRK | prefix | letters | Igabi | Kaduna | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KAR | prefix | letters | Ikara | Kaduna | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KWB | prefix | letters | Jaba | Kaduna | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KAF | prefix | letters | Jema'a | Kaduna | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KCH | prefix | letters | Kachia | Kaduna | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| DKA | prefix | letters | Kaduna North | Kaduna | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| MKA | prefix | letters | Kaduna South | Kaduna | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KGK | prefix | letters | Kagarko | Kaduna | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KJR | prefix | letters | Kajuru | Kaduna | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KRA | prefix | letters | Kaura | Kaduna | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KRU | prefix | letters | Kauru | Kaduna | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| ANC | prefix | letters | Kubau | Kaduna | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| HKY | prefix | letters | Kudan | Kaduna | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| SNK | prefix | letters | Lere | Kaduna | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| MKR | prefix | letters | Makarfi | Kaduna | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| SBG | prefix | letters | Sabon Gari | Kaduna | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GWT | prefix | letters | Sanga | Kaduna | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| MGN | prefix | letters | Soba | Kaduna | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| ZKW | prefix | letters | Zangon Kataf | Kaduna | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| ZAR | prefix | letters | Zaria | Kaduna | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| AJG | prefix | letters | Ajingi | Kano | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| ABS | prefix | letters | Albasu | Kano | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BGW | prefix | letters | Bagwai | Kano | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BBJ | prefix | letters | Bebeji | Kano | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BCH | prefix | letters | Bichi | Kano | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BNK | prefix | letters | Bunkure | Kano | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| DAL | prefix | letters | Dala | Kano | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| DBT | prefix | letters | Dambatta | Kano | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| DKD | prefix | letters | Dawakin Kudu | Kano | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| DTF | prefix | letters | Dawakin Tofa | Kano | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| DGW | prefix | letters | Doguwa | Kano | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| FGE | prefix | letters | Fagge | Kano | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GSW | prefix | letters | Gabasawa | Kano | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. Abweichende zusammengestellte Listen nennen für Gabasawa den Code DSW. |
| GAK | prefix | letters | Garko | Kano | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GNM | prefix | letters | Garun Mallam | Kano | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GYA | prefix | letters | Gaya | Kano | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GZW | prefix | letters | Gezawa | Kano | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GWL | prefix | letters | Gwale | Kano | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GRZ | prefix | letters | Gwarzo | Kano | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KBK | prefix | letters | Kabo | Kano | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KMC | prefix | letters | Kano Municipal | Kano | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KRY | prefix | letters | Karaye | Kano | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KBY | prefix | letters | Kibiya | Kano | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KKU | prefix | letters | Kiru | Kano | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KBT | prefix | letters | Kumbotso | Kano | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KNC | prefix | letters | Kunchi | Kano | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KUR | prefix | letters | Kura | Kano | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| MDB | prefix | letters | Madobi | Kano | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| MKK | prefix | letters | Makoda | Kano | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| MJB | prefix | letters | Minjibir | Kano | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| NSR | prefix | letters | Nasarawa | Kano | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| RAN | prefix | letters | Rano | Kano | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| RMG | prefix | letters | Rimin Gado | Kano | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| RGG | prefix | letters | Rogo | Kano | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| SNN | prefix | letters | Shanono | Kano | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| SML | prefix | letters | Sumaila | Kano | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| TAK | prefix | letters | Takai | Kano | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| TRN | prefix | letters | Tarauni | Kano | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| TFA | prefix | letters | Tofa | Kano | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. Abweichende zusammengestellte Listen nennen für Tofa den Code TEA. |
| TYW | prefix | letters | Tsanyawa | Kano | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| TWD | prefix | letters | Tudun Wada | Kano | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| UGG | prefix | letters | Ungogo | Kano | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| WRA | prefix | letters | Warawa | Kano | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| WDL | prefix | letters | Wudil | Kano | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| DTA | suffix | letters | Dambatta | Kano | nein | Historisch. 2010 für Dambatta belegt. Aktuelle Listen nennen DBT. |
| KYR | suffix | letters | Karaye | Kano | nein | Historisch. 2010 für Karaye belegt. Aktuelle Listen nennen KRY. |
| BKR | prefix | letters | Bakori | Katsina | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BAT | prefix | letters | Batagarawa | Katsina | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BTR | prefix | letters | Batsari | Katsina | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BRE | prefix | letters | Baure | Katsina | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BDW | prefix | letters | Bindawa | Katsina | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| CRC | prefix | letters | Charanchi | Katsina | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| DMS | prefix | letters | Dan Musa | Katsina | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| DDM | prefix | letters | Dandume | Katsina | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| DJA | prefix | letters | Danja | Katsina | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| DRA | prefix | letters | Daura | Katsina | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| DTS | prefix | letters | Dutsi | Katsina | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| DTM | prefix | letters | Dutsin-Ma | Katsina | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| FSK | prefix | letters | Faskari | Katsina | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| FTA | prefix | letters | Funtua | Katsina | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| NGW | prefix | letters | Ingawa | Katsina | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| JBY | prefix | letters | Jibia | Katsina | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KFR | prefix | letters | Kafur | Katsina | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KAT | prefix | letters | Kaita | Katsina | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. Heute Kaita. Eine Liste von 2010 ordnet KAT noch Katsina zu; Katsina trägt heute KTN. |
| KKR | prefix | letters | Kankara | Katsina | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KNK | prefix | letters | Kankia | Katsina | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KTN | prefix | letters | Katsina | Katsina | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KUF | prefix | letters | Kurfi | Katsina | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KSD | prefix | letters | Kusada | Katsina | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| MDW | prefix | letters | Mai'Adua | Katsina | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| MLF | prefix | letters | Malumfashi | Katsina | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. Abweichende zusammengestellte Listen nennen für Malumfashi den Code MNF. |
| MAN | prefix | letters | Mani | Katsina | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| MSH | prefix | letters | Mashi | Katsina | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| MTZ | prefix | letters | Matazu | Katsina | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| MSW | prefix | letters | Musawa | Katsina | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| RMY | prefix | letters | Rimi | Katsina | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| SBA | prefix | letters | Sabuwa | Katsina | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| SFN | prefix | letters | Safana | Katsina | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| SDM | prefix | letters | Sandamu | Katsina | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| ZNG | prefix | letters | Zango | Katsina | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BSR | suffix | letters | Batsari | Katsina | nein | Historisch. 2010 für Batsari belegt. Aktuelle Listen nennen BTR. |
| DNJ | suffix | letters | Danja | Katsina | nein | Historisch. 2010 für Danja belegt. Aktuelle Listen nennen DJA. |
| DSM | suffix | letters | Dutsin-Ma | Katsina | nein | Historisch. 2010 für Dutsin Ma belegt. Aktuelle Listen nennen DTM. |
| KTB | suffix | letters | Kaita | Katsina | nein | Historisch. 2010 für Kaita belegt. Aktuelle Listen nennen KAT; KAT bezeichnete 2010 noch Katsina. |
| KAT | suffix | letters | Katsina | Katsina | nein | Historisch. 2010 für Katsina belegt. Heute bezeichnet KAT Kaita; Katsina trägt KTN. |
| KRF | suffix | letters | Kurfi | Katsina | nein | Historisch. 2010 für Kurfi (Kufi) belegt. Heute bezeichnet KRF Kirfi in Bauchi; Kurfi trägt KUF. |
| MAZ | suffix | letters | Matazu | Katsina | nein | Historisch. 2010 für Matazu belegt. Aktuelle Listen nennen MTZ. |
| RRM | suffix | letters | Rimi | Katsina | nein | Historisch. 2010 für Rimi belegt. Aktuelle Listen nennen RMY. |
| ZAN | suffix | letters | Zango | Katsina | nein | Historisch. 2010 für Zango belegt. Aktuelle Listen nennen ZNG. |
| ALR | prefix | letters | Aleiro | Kebbi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KGW | prefix | letters | Arewa-Dandi | Kebbi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| ARG | prefix | letters | Argungu | Kebbi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| AUG | prefix | letters | Augie | Kebbi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BGD | prefix | letters | Bagudo | Kebbi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BRK | prefix | letters | Birnin Kebbi | Kebbi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BNZ | prefix | letters | Bunza | Kebbi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KMB | prefix | letters | Dandi | Kebbi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| MHT | prefix | letters | Fakai | Kebbi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GWN | prefix | letters | Gwandu | Kebbi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| JEG | prefix | letters | Jega | Kebbi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KLG | prefix | letters | Kalgo | Kebbi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BES | prefix | letters | Koko/Besse | Kebbi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| MYM | prefix | letters | Maiyama | Kebbi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| WRR | prefix | letters | Ngaski | Kebbi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| DRD | prefix | letters | Sakaba | Kebbi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| SNA | prefix | letters | Shanga | Kebbi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| DKG | prefix | letters | Suru | Kebbi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| RBH | prefix | letters | Wasagu/Danko | Kebbi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| YLW | prefix | letters | Yauri | Kebbi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| ZUR | prefix | letters | Zuru | Kebbi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| SKB | suffix | letters | Sakaba | Kebbi | nein | Historisch. 2010 für Sakaba belegt. Aktuelle Listen nennen DRD. |
| DAV | prefix | letters | Adavi | Kogi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| AJA | prefix | letters | Ajaokuta | Kogi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KPA | prefix | letters | Ankpa | Kogi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BAS | prefix | letters | Bassa | Kogi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KNA | prefix | letters | Dekina | Kogi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| NDG | prefix | letters | Ibaji | Kogi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| DAH | prefix | letters | Idah | Kogi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| AJK | prefix | letters | Igalamela-Odolu | Kogi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| JMU | prefix | letters | Ijumu | Kogi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KAB | prefix | letters | Kabba/Bunu | Kogi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KKF | prefix | letters | Kogi | Kogi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| LKJ | prefix | letters | Lokoja | Kogi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| MPA | prefix | letters | Mopa-Muro | Kogi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KFU | prefix | letters | Ofu | Kogi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KPF | prefix | letters | Ogori/Magongo | Kogi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KKH | prefix | letters | Okehi | Kogi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KNE | prefix | letters | Okene | Kogi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| LAM | prefix | letters | Olamaboro | Kogi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BJK | prefix | letters | Omala | Kogi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| SAN | prefix | letters | Yagba East | Kogi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. Hauptort Isanlu gehört zu Yagba East. Mehrere Listen vertauschen die beiden Yagba-LGA. |
| ERE | prefix | letters | Yagba West | Kogi | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. Hauptort Odo Ere gehört zu Yagba West. Mehrere Listen vertauschen Yagba West und Yagba East. |
| GMN | suffix | letters | Adavi | Kogi | nein | Historisch. 2010 für Adavi (Ogaminana) belegt. Aktuelle Listen nennen DAV. |
| DKN | suffix | letters | Dekina | Kogi | nein | Historisch. 2010 für Dekina belegt. Aktuelle Listen nennen KNA. |
| YAR | suffix | letters | Ijumu | Kogi | nein | Historisch. 2010 für Ijumu (Iyara) belegt. Aktuelle Listen nennen JMU. |
| KHK | suffix | letters | Okehi | Kogi | nein | Historisch. 2010 für Okehi (Obangede) belegt. Aktuelle Listen nennen KKH. |
| AFN | prefix | letters | Asa | Kwara | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KSB | prefix | letters | Baruten | Kwara | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| LAF | prefix | letters | Edu | Kwara | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| ARP | prefix | letters | Ekiti | Kwara | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| SHA | prefix | letters | Ifelodun | Kwara | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KEY | prefix | letters | Ilorin East | Kwara | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| FUF | prefix | letters | Ilorin South | Kwara | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| LRN | prefix | letters | Ilorin West | Kwara | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| MUN | prefix | letters | Irepodun | Kwara | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| WSN | prefix | letters | Isin | Kwara | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KMA | prefix | letters | Kaiama | Kwara | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BDU | prefix | letters | Moro | Kwara | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| FFA | prefix | letters | Offa | Kwara | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| LFF | prefix | letters | Oke Ero | Kwara | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| LEM | prefix | letters | Oyun | Kwara | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| PTG | prefix | letters | Pategi | Kwara | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GGE | prefix | letters | Agege | Lagos | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| AGL | prefix | letters | Ajeromi-Ifelodun | Lagos | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KTU | prefix | letters | Alimosho | Lagos | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| FST | prefix | letters | Amuwo-Odofin | Lagos | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| APP | prefix | letters | Apapa | Lagos | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BDG | prefix | letters | Badagry | Lagos | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| EPE | prefix | letters | Epe | Lagos | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| EKY | prefix | letters | Eti-Osa | Lagos | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| AKD | prefix | letters | Ibeju-Lekki | Lagos | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| FKJ | prefix | letters | Ifako-Ijaiye | Lagos | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KJA | prefix | letters | Ikeja | Lagos | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KRD | prefix | letters | Ikorodu | Lagos | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KSF | prefix | letters | Kosofe | Lagos | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| AAA | prefix | letters | Lagos Island | Lagos | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| LND | prefix | letters | Lagos Mainland | Lagos | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| MUS | prefix | letters | Mushin | Lagos | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| JJJ | prefix | letters | Ojo | Lagos | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| LSD | prefix | letters | Oshodi-Isolo | Lagos | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| SMK | prefix | letters | Shomolu | Lagos | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| LSR | prefix | letters | Surulere | Lagos | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| D | suffix | letters | Ikorodu | Lagos | nein | Historisch. Ortscode von Ikorodu im System vor 1992, Beispiel LA 1570 D. |
| LGS | suffix | letters | Lagos Island | Lagos | nein | Historisch. 2010 für Lagos Island belegt. Spätere und aktuelle Listen nennen AAA. |
| LBA | suffix | letters | Ojo | Lagos | nein | Historisch. 2010 für Ojo belegt. Spätere und aktuelle Listen nennen JJJ. |
| SHM | suffix | letters | Shomolu | Lagos | nein | Historisch. 2010 für Somolu bzw. Shomolu belegt. Heute bezeichnet SHM Shongom in Gombe; Shomolu trägt SMK. |
| AKW | prefix | letters | Akwanga | Nasarawa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| AWE | prefix | letters | Awe | Nasarawa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| DMA | prefix | letters | Doma | Nasarawa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KRV | prefix | letters | Karu | Nasarawa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KEN | prefix | letters | Keana | Nasarawa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KEF | prefix | letters | Keffi | Nasarawa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GRU | prefix | letters | Kokona | Nasarawa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| LFA | prefix | letters | Lafia | Nasarawa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| NSW | prefix | letters | Nasarawa | Nasarawa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| NEG | prefix | letters | Nasarawa Eggon | Nasarawa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| NBB | prefix | letters | Obi | Nasarawa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| NTT | prefix | letters | Toto | Nasarawa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| WAM | prefix | letters | Wamba | Nasarawa | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| PBB | suffix | letters | Obi | Nasarawa | nein | Historisch. 2010 unter Plateau für Obi geführt; Obi liegt heute in Nasarawa. Aktuelle Listen nennen NBB. |
| PTT | suffix | letters | Toto | Nasarawa | nein | Historisch. 2010 unter Plateau für Toto geführt; Toto liegt heute in Nasarawa. Aktuelle Listen nennen NTT. |
| AGA | prefix | letters | Agaie | Niger | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| AGR | prefix | letters | Agwara | Niger | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BDA | prefix | letters | Bida | Niger | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| NBS | prefix | letters | Borgu | Niger | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| MAK | prefix | letters | Bosso | Niger | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| MNA | prefix | letters | Chanchaga | Niger | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| ENG | prefix | letters | Edati | Niger | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| LMU | prefix | letters | Gbako | Niger | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GWU | prefix | letters | Gurara | Niger | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KHA | prefix | letters | Katcha | Niger | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KNT | prefix | letters | Kontagora | Niger | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| LAP | prefix | letters | Lapai | Niger | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KUG | prefix | letters | Lavun | Niger | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| NAS | prefix | letters | Magama | Niger | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BMG | prefix | letters | Mariga | Niger | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| MSG | prefix | letters | Mashegu | Niger | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| MKW | prefix | letters | Mokwa | Niger | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| SRP | prefix | letters | Munya | Niger | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| PAK | prefix | letters | Paikoro | Niger | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KAG | prefix | letters | Rafi | Niger | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| RJA | prefix | letters | Rijau | Niger | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KUT | prefix | letters | Shiroro | Niger | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| SUL | prefix | letters | Suleja | Niger | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| WSE | prefix | letters | Tafa | Niger | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| WSH | prefix | letters | Wushishi | Niger | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. Abweichende zusammengestellte Listen nennen für Wushishi den Code WSU. |
| BKY | suffix | letters | Bosso | Niger | nein | Historisch. 2010 für Bosso (Maikunkele) belegt. Aktuelle Listen nennen MAK. |
| LGM | suffix | letters | Gbako | Niger | nein | Historisch. 2010 für Gbako (Lemu) belegt. Aktuelle Listen nennen LMU. |
| BD | prefix | letters | Bendel | Nigeria | nein | Historisch. Staatscode des früheren Bendel, Beispiel BD 6662 BB. |
| BYA | prefix | letters | Jos | Nigeria | nein | Historisch. In den frühen 1960er Jahren als Code der Stadt Jos belegt. |
| LA | prefix | letters | Lagos | Nigeria | nein | Historisch. In den 1950er Jahren als Registrierung von Lagos belegt; später Staatscode von Lagos, etwa LA 1570 D. |
| ON | prefix | letters | Onitsha | Nigeria | nein | Historisch. In den 1940er Jahren als Registrierung von Onitsha belegt. |
| AKM | prefix | letters | Abeokuta North | Ogun | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| AAB | prefix | letters | Abeokuta South | Ogun | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| TTD | prefix | letters | Ado-Odo/Ota | Ogun | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. Abweichende zusammengestellte Listen nennen für Ado-Odo/Ota den Code OTA. |
| TRE | prefix | letters | Ewekoro | Ogun | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| FFF | prefix | letters | Ifo | Ogun | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GBE | prefix | letters | Ijebu East | Ogun | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| JGB | prefix | letters | Ijebu North | Ogun | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| TTN | prefix | letters | Ijebu North East | Ogun | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. Abweichende zusammengestellte Listen nennen für Ijebu North East den Code JNE. |
| JBD | prefix | letters | Ijebu Ode | Ogun | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KNN | prefix | letters | Ikenne | Ogun | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| MEK | prefix | letters | Imeko Afon | Ogun | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| PKA | prefix | letters | Ipokia | Ogun | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| WDE | prefix | letters | Obafemi Owode | Ogun | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| DED | prefix | letters | Odeda | Ogun | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| DGB | prefix | letters | Odogbolu | Ogun | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| ABG | prefix | letters | Ogun Waterside | Ogun | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| SRA | prefix | letters | Remo North | Ogun | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. Abweichende zusammengestellte Listen nennen für Remo North den Code JRM. |
| SGM | prefix | letters | Shagamu | Ogun | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. Abweichende zusammengestellte Listen nennen für Shagamu den Code SMG. |
| AYE | prefix | letters | Yewa North | Ogun | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| LAR | prefix | letters | Yewa South | Ogun | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KAA | prefix | letters | Akoko North-East | Ondo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. Aktuelle Ondo-Listen und der Hauptort Ikare: Akoko North-East. Eine Liste von 2010 ordnet KAA Akoko South bzw. Oka zu. |
| ANG | prefix | letters | Akoko North-West | Ondo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| SUA | prefix | letters | Akoko South-East | Ondo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. Hauptort Isua gehört zu Akoko South-East. Andere Listen nennen SUA für Akoko South oder Akoko South-West. |
| KAK | prefix | letters | Akoko South-West | Ondo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. Hauptort Oka Akoko gehört zu Akoko South-West. Andere Listen nennen KAK für Akoko North-East oder Akoko North. |
| JTA | prefix | letters | Akure North | Ondo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. Hauptort Ita Ogbolu gehört zu Akure North. Mehrere Listen vertauschen die beiden Akure-LGA. |
| AKR | prefix | letters | Akure South | Ondo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. Hauptort Akure gehört zu Akure South. Mehrere Listen vertauschen Akure South und Akure North. |
| GKB | prefix | letters | Ese Odo | Ondo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| WEN | prefix | letters | Idanre | Ondo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| FGB | prefix | letters | Ifedore | Ondo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GBA | prefix | letters | Ilaje | Ondo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. Ilaje, in einer Liste auch als Igbokoda bzw. fälschlich Ijaye bezeichnet. Eine zusammengestellte Liste von 2026 lässt Ilaje aus. |
| LEL | prefix | letters | Ile-Oluji/Okeigbo | Ondo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| REL | prefix | letters | Irele | Ondo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| REE | prefix | letters | Odigbo | Ondo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. Abweichende zusammengestellte Listen nennen für Odigbo den Code REF. |
| KTP | prefix | letters | Okitipupa | Ondo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BDR | prefix | letters | Ondo East | Ondo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| NND | prefix | letters | Ondo West | Ondo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| FFN | prefix | letters | Ose | Ondo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| WWW | prefix | letters | Owo | Ondo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GBN | prefix | letters | Aiyedaade | Osun | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| LGB | prefix | letters | Aiyedire | Osun | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| PRN | prefix | letters | Atakunmosa East | Osun | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| SSU | prefix | letters | Atakunmosa West | Osun | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| TAN | prefix | letters | Boluwaduro | Osun | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| RGB | prefix | letters | Boripe | Osun | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| EDT | prefix | letters | Ede North | Osun | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| EDE | prefix | letters | Ede South | Osun | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| AAW | prefix | letters | Egbedore | Osun | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| EJG | prefix | letters | Ejigbo | Osun | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| FFE | prefix | letters | Ife Central | Osun | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| FEE | prefix | letters | Ife East | Osun | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| PMD | prefix | letters | Ife North | Osun | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| FTD | prefix | letters | Ife South | Osun | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| FDY | prefix | letters | Ifedayo | Osun | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KNR | prefix | letters | Ifelodun | Osun | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| LRG | prefix | letters | Ila | Osun | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| LES | prefix | letters | Ilesa East | Osun | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| LEW | prefix | letters | Ilesa West | Osun | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| RLG | prefix | letters | Irepodun | Osun | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KRE | prefix | letters | Irewole | Osun | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| APM | prefix | letters | Isokan | Osun | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| WWD | prefix | letters | Iwo | Osun | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BKN | prefix | letters | Obokun | Osun | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| DTN | prefix | letters | Odo-Otin | Osun | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BDS | prefix | letters | Ola-Oluwa | Osun | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GNN | prefix | letters | Olorunda | Osun | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| JJS | prefix | letters | Oriade | Osun | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| FNN | prefix | letters | Orolu | Osun | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| SGB | prefix | letters | Osogbo | Osun | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| LEF | suffix | letters | Ife Central | Osun | nein | Historisch. 2010 für Ife Central (Ile-Ife) belegt. Aktuelle Listen nennen FFE. |
| JBL | prefix | letters | Afijio | Oyo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| MNY | prefix | letters | Akinyele | Oyo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| FMT | prefix | letters | Atiba | Oyo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| TDE | prefix | letters | Atisbo | Oyo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| EGB | prefix | letters | Egbeda | Oyo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BDJ | prefix | letters | Ibadan North | Oyo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| AGG | prefix | letters | Ibadan North-East | Oyo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| NRK | prefix | letters | Ibadan North-West | Oyo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. Abweichende zusammengestellte Listen nennen für Ibadan North-West den Code MRK. |
| MAP | prefix | letters | Ibadan South-East | Oyo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| LUY | prefix | letters | Ibadan South-West | Oyo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| IRP | prefix | letters | Ibarapa Central | Oyo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. Hauptort Igbo-Ora gehört zu Ibarapa Central. Mehrere Listen verschieben die drei Ibarapa-Codes. |
| RUW | prefix | letters | Ibarapa East | Oyo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. Hauptort Eruwa gehört zu Ibarapa East. Mehrere Listen verschieben die drei Ibarapa-Codes. |
| AYT | prefix | letters | Ibarapa North | Oyo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. Hauptort Ayete gehört zu Ibarapa North. Mehrere Listen verschieben die drei Ibarapa-Codes. |
| DDA | prefix | letters | Ido | Oyo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KSH | prefix | letters | Irepo | Oyo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| SEY | prefix | letters | Iseyin | Oyo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| TUT | prefix | letters | Itesiwaju | Oyo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| WEL | prefix | letters | Iwajowa | Oyo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KEH | prefix | letters | Kajola | Oyo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| YNF | prefix | letters | Lagelu | Oyo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KNH | prefix | letters | Ogbomosho North | Oyo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| AME | prefix | letters | Ogbomosho South | Oyo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| AJW | prefix | letters | Ogo Oluwa | Oyo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GBY | prefix | letters | Olorunsogo | Oyo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| YRE | prefix | letters | Oluyole | Oyo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| AKN | prefix | letters | Ona Ara | Oyo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GBH | prefix | letters | Orelope | Oyo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KKY | prefix | letters | Orire | Oyo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| YYY | prefix | letters | Oyo East | Oyo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| JND | prefix | letters | Oyo West | Oyo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GMD | prefix | letters | Saki East | Oyo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| SHK | prefix | letters | Saki West | Oyo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| RSD | prefix | letters | Surulere | Oyo | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GBR | prefix | letters | Ifeloju | Oyo | nein | Historisch. 2010 als Ifeloju (Igbo-Ora) belegt; 2019 und 2020 noch Igbo-Ora. Ibarapa North entstand 1996 aus dem alten Ifeloju. Aktuelle Verzeichnisse führen für Igbo-Ora bzw. Ibarapa Central den Code IRP. |
| SAB | suffix | letters | Ogbomosho North | Oyo | nein | Historisch. 2010 für Ogbomoso North (Sabo) belegt. Aktuelle Listen nennen KNH. |
| OY | prefix | letters | Oyo | Oyo | nein | Historisch. Staatscode von Oyo im System vor 1992, Beispiel OY 7744 YY. |
| YY | suffix | letters | Oyo | Oyo | nein | Historisch. Stadtcode von Oyo im System vor 1992, Beispiel OY 7744 YY. |
| BLD | prefix | letters | Barkin Ladi | Plateau | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BSA | prefix | letters | Bassa | Plateau | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BKK | prefix | letters | Bokkos | Plateau | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| ANW | prefix | letters | Jos East | Plateau | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| JJN | prefix | letters | Jos North | Plateau | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BUU | prefix | letters | Jos South | Plateau | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| DNG | prefix | letters | Kanam | Plateau | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KWK | prefix | letters | Kanke | Plateau | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| LGT | prefix | letters | Langtang North | Plateau | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| MBD | prefix | letters | Langtang South | Plateau | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| MGU | prefix | letters | Mangu | Plateau | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| TNK | prefix | letters | Mikang | Plateau | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| PKN | prefix | letters | Pankshin | Plateau | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| QAP | prefix | letters | Qua'an-Pan | Plateau | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| RYM | prefix | letters | Riyom | Plateau | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| SHD | prefix | letters | Shendam | Plateau | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| WAS | prefix | letters | Wase | Plateau | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| ABU | prefix | letters | Abua-Odual | Rivers | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| AHD | prefix | letters | Ahoada East | Rivers | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KNM | prefix | letters | Ahoada West | Rivers | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| ABM | prefix | letters | Akuku Toru | Rivers | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| NDN | prefix | letters | Andoni | Rivers | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BGM | prefix | letters | Asari Toru | Rivers | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BNY | prefix | letters | Bonny | Rivers | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| DEG | prefix | letters | Degema | Rivers | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| NCH | prefix | letters | Eleme | Rivers | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| MHA | prefix | letters | Emohua | Rivers | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KHE | prefix | letters | Etche | Rivers | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KPR | prefix | letters | Gokana | Rivers | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| SKP | prefix | letters | Ikwerre | Rivers | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BRR | prefix | letters | Khana | Rivers | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| RUM | prefix | letters | Obio-Akpor | Rivers | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| RGM | prefix | letters | Ogba-Egbema-Ndoni | Rivers | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GGU | prefix | letters | Ogu-Bolo | Rivers | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KRK | prefix | letters | Okrika | Rivers | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BER | prefix | letters | Omuma | Rivers | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| PBT | prefix | letters | Opobo-Nkoro | Rivers | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| AFM | prefix | letters | Oyigbo | Rivers | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| PHC | prefix | letters | Port Harcourt | Rivers | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| SKN | prefix | letters | Tai | Rivers | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| DBU | suffix | letters | Diobu | Rivers | nein | Historisch. 2010 als Zulassungsbezirk Diobu in Rivers geführt. Diobu ist ein Stadtteil von Port Harcourt, keine eigene LGA. |
| BNJ | prefix | letters | Binji | Sokoto | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. Abweichende zusammengestellte Listen nennen für Binji den Code BJN. |
| BDN | prefix | letters | Bodinga | Sokoto | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. Abweichende zusammengestellte Listen nennen für Bodinga den Code DBN. |
| DGS | prefix | letters | Dange Shuni | Sokoto | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GAD | prefix | letters | Gada | Sokoto | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GRY | prefix | letters | Goronyo | Sokoto | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BLE | prefix | letters | Gudu | Sokoto | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GWD | prefix | letters | Gwadabawa | Sokoto | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| LLA | prefix | letters | Illela | Sokoto | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| SAA | prefix | letters | Isa | Sokoto | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KBE | prefix | letters | Kebbe | Sokoto | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KWR | prefix | letters | Kware | Sokoto | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| RBA | prefix | letters | Rabah | Sokoto | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| SBN | prefix | letters | Sabon Birni | Sokoto | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| SGR | prefix | letters | Shagari | Sokoto | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| SLM | prefix | letters | Silame | Sokoto | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| SKK | prefix | letters | Sokoto North | Sokoto | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| SRZ | prefix | letters | Sokoto South | Sokoto | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| TBW | prefix | letters | Tambuwal | Sokoto | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| TGZ | prefix | letters | Tangaza | Sokoto | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| TRT | prefix | letters | Tureta | Sokoto | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| WMK | prefix | letters | Wamakko | Sokoto | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| WRN | prefix | letters | Wurno | Sokoto | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| YYB | prefix | letters | Yabo | Sokoto | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| TSW | suffix | letters | Tambuwal | Sokoto | nein | Historisch. 2010 für Tambuwal belegt. Aktuelle Listen nennen TBW. |
| ARD | prefix | letters | Ardo Kola | Taraba | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BAL | prefix | letters | Bali | Taraba | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| DGA | prefix | letters | Donga | Taraba | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GKA | prefix | letters | Gashaka | Taraba | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GAS | prefix | letters | Gassol | Taraba | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BBB | prefix | letters | Ibi | Taraba | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| JAL | prefix | letters | Jalingo | Taraba | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KLD | prefix | letters | Karim Lamido | Taraba | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KRM | prefix | letters | Kurmi | Taraba | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| LAU | prefix | letters | Lau | Taraba | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| SDA | prefix | letters | Sardauna | Taraba | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| TTM | prefix | letters | Takum | Taraba | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| USS | prefix | letters | Ussa | Taraba | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| WKR | prefix | letters | Wukari | Taraba | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| YRR | prefix | letters | Yorro | Taraba | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| TZG | prefix | letters | Zing | Taraba | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GBU | suffix | letters | Sardauna | Taraba | nein | Historisch. 2010 für Sardauna (Gembu) belegt. Aktuelle Listen nennen SDA. |
| WD | prefix | letters | Ondo | Western Region | nein | Historisch. Für Fahrzeuge aus Ondo in der früheren Western Region belegt, Beispiel WD 124. |
| GSH | prefix | letters | Bade | Yobe | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| DPH | prefix | letters | Bursari | Yobe | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| DTR | prefix | letters | Damaturu | Yobe | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| FKA | prefix | letters | Fika | Yobe | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| FUN | prefix | letters | Fune | Yobe | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GDM | prefix | letters | Geidam | Yobe | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GJB | prefix | letters | Gujba | Yobe | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GLN | prefix | letters | Gulani | Yobe | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| JAK | prefix | letters | Jakusko | Yobe | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KRS | prefix | letters | Karasuwa | Yobe | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| MCN | prefix | letters | Machina | Yobe | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| NNR | prefix | letters | Nangere | Yobe | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| NGU | prefix | letters | Nguru | Yobe | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| PKM | prefix | letters | Potiskum | Yobe | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| TMW | prefix | letters | Tarmuwa | Yobe | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| YUN | prefix | letters | Yunusari | Yobe | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| YSF | prefix | letters | Yusufari | Yobe | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| ANK | prefix | letters | Anka | Zamfara | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BKA | prefix | letters | Bakura | Zamfara | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BMJ | prefix | letters | Birnin Magaji/Kiyawa | Zamfara | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BKM | prefix | letters | Bukkuyum | Zamfara | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| BUG | prefix | letters | Bungudu | Zamfara | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GMM | prefix | letters | Gummi | Zamfara | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| GUS | prefix | letters | Gusau | Zamfara | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| KRN | prefix | letters | Kaura-Namoda | Zamfara | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| MRD | prefix | letters | Maradun | Zamfara | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| MRR | prefix | letters | Maru | Zamfara | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| SKF | prefix | letters | Shinkafi | Zamfara | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| TMA | prefix | letters | Talata-Mafara | Zamfara | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| TSF | prefix | letters | Tsafe | Zamfara | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| ZRM | prefix | letters | Zurmi | Zamfara | ja | Seit 2011 Präfix; von 1992 bis 2011 stand derselbe LGA-Code am Ende. |
| STS | suffix | letters | Tsafe | Zamfara | nein | Historisch. 2010 unter Sokoto für Tsafe geführt; Tsafe liegt heute in Zamfara. Aktuelle Listen nennen TSF. |
