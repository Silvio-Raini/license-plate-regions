# Nigeria (NG)

- Continent: Africa
- Records: 838 (777 active, 61 inactive)
- Data: [`NG.json`](../../data/countries/NG.json)
- Notes: [`NG.md`](../../notes/NG.md)
- Sources: [`NG.md`](../../sources/NG.md)

## Further information

# Nigeria (NG)

## Current system
Since 1992, civilian license plates have carried a three-digit LGA code. From 1992 to 2011 it was at the bottom (`AB123-CDE`, `position: suffix`). Since the changeover in 2011, the same code has appeared at the front (`ABC-123DE`, `position: prefix`). The state appears as a name and slogan on the sign, not as its own regional code in the current civil format.

Nigeria has 36 states and the Federal Capital Territory, together with 768 Local Government Areas and 6 Area Councils. The dataset contains these 774 codes plus three other FCT approval codes: RSH Karshi, RBC Rubochi and YAB Yaba. These three are not one of the six statutory Area Councils.

`region_name` is the English LGA name. `parent_region` is the state or Federal Capital Territory. Where lists assign the same code to different LGAs, the occupied main town decides: Agbor = Ika South, Owa-Oyibu = Ika North East, Odo Ere = Yagba West, Isanlu = Yagba East, Eruwa = Ibarapa East, Igbo-Ora = Ibarapa Central, Ayete = Ibarapa North, Akure = Akure South, Ikare = Akoko North-East, Oka Akoko = Akoko South-West, Isua = Akoko South-East.

## Different collection lists
A second list family swaps letters or the assignment for several LGAs. The code that the license plate list from 2010 and the directory from 2026 use together has been adopted, provided that the main town matches it. The different codes are not listed as separate entries:

- Orsu AWT instead of AWD; Bodinga DBN instead of BDN; Binji BJN instead of BNJ; Uhunmwonde HER instead of EHR; Gabasawa DSW instead of GSW; Akamkpa RAM instead of KAM; Ikole RLE instead of KLE; Malumfashi MNF instead of MLF; Ibadan North-West MRK instead of NRK; Odigbo REF instead of REE; Shagamu SMG instead of SGM; Remo North JRM instead of SRA; Tofa TEA instead of TFA; Ado-Odo/Ota OTA instead of TTD; Ijebu North East JNE instead of TTN; Wushishi WSU instead of WSH.
- The same list family swaps Ika, Yagba, Akure, Akoko and Ibarapa. Ilaje is missing there; the code GBA is elsewhere documented for Ilaje or Igbokoda.

## Historical
Superseded LGA codes from the 2010 list are recorded as `is_active: false` if current directories specify a different code for the same LGA. Where a list from 2019 or 2020 still had the old code as the current prefix, it says `position: prefix`; otherwise `suffix` for the system until 2011.

Reused codes:
- KAT: 2010 Katsina, today Kaita. Katsina wears KTN.
- KRF: 2010 Kurfi in Katsina, today Kirfi in Bauchi. Kurfi wears KUF.
- SHM: 2010 Shomolu in Lagos, today Shongom in Gombe. Shomolu wears SMK.

Before 1992 there were regional and city codes. Occupied and recorded are LA Lagos, ON Onitsha, BYA Jos, WD Ondo, ENC Enugu, OY and YY for Oyo, BD and BB for Bendel or Benin City and D for Ikorodu.

## Not recorded
- Government, military, police, diplomatic, consular and merchant license plates.
- Personalized license plates.
- The indication BA and LA in a Wikipedia table is not adopted as a separate civil code; the state appears as the name on the sign in the current format.

## Gaps
- A complete code list is missing before 1992. Not adopted: OO, only assumed to be Abuja; Z, just because a vehicle was photographed in Zaria; WAC, described as an Oyo license plate but not resolved as a location code; OG…E for Ake Abeokuta, because the region and place letters are only used together; LAB, without resolution.
- Not taken from the 2010 list because the location is not clear: AED Ekpe-Atai, APB Adoni/Opobo, AUQ Uquo-Ibeno.
- The 2010 list assigns KAA Oka or Akoko South and KAK Ikare or Akoko North East. Later Ondo lists assign KAA Ikare and KAK Oka. The later assignment is adopted as current; an earlier change in meaning is not recorded separately as a historical entry.
- Whether EKD and DWN were still issued after 2011 is only proven by lists from 2020, not by an official replacement list. They are listed as historical because the 2025 and 2026 directories mention AKA and SGD.
- An official FRSC complete list of LGA codes was not available.

## Sources

# Sources NG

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

## Codes

| Code | Position | Type | Region | Parent region | Active | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| EZA | prefix | letters | Aba North | Abia | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| ABA | prefix | letters | Aba South | Abia | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| ACH | prefix | letters | Arochukwu | Abia | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BND | prefix | letters | Bende | Abia | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KWU | prefix | letters | Ikwuano | Abia | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KPU | prefix | letters | Isiala Ngwa North | Abia | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| MBA | prefix | letters | Isiala Ngwa South | Abia | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| MBL | prefix | letters | Isuikwuato | Abia | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| NGK | prefix | letters | Obi Ngwa | Abia | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| HAF | prefix | letters | Ohafia | Abia | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| SSM | prefix | letters | Osisioma Ngwa | Abia | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GWB | prefix | letters | Ugwunagbo | Abia | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KEK | prefix | letters | Ukwa East | Abia | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KKE | prefix | letters | Ukwa West | Abia | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| UNC | prefix | letters | Umu Nneochi | Abia | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| UMA | prefix | letters | Umuahia North | Abia | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| APR | prefix | letters | Umuahia South | Abia | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| DSA | prefix | letters | Demsa | Adamawa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| FUR | prefix | letters | Fufore | Adamawa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GAN | prefix | letters | Ganye | Adamawa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GRE | prefix | letters | Girei | Adamawa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GMB | prefix | letters | Gombi | Adamawa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GUY | prefix | letters | Guyuk | Adamawa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| HNG | prefix | letters | Hong | Adamawa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| JAD | prefix | letters | Jada | Adamawa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| LMR | prefix | letters | Lamurde | Adamawa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| MDG | prefix | letters | Madagali | Adamawa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| MAH | prefix | letters | Maiha | Adamawa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| MWA | prefix | letters | Mayo-Belwa | Adamawa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| MCH | prefix | letters | Michika | Adamawa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| MUB | prefix | letters | Mubi North | Adamawa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GYL | prefix | letters | Mubi South | Adamawa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| NUM | prefix | letters | Numan | Adamawa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| SHG | prefix | letters | Shelleng | Adamawa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| SNG | prefix | letters | Song | Adamawa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| TNG | prefix | letters | Toungo | Adamawa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| JMT | prefix | letters | Yola North | Adamawa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| YLA | prefix | letters | Yola South | Adamawa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| ABK | prefix | letters | Abak | Akwa Ibom | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KRT | prefix | letters | Eastern Obolo | Akwa Ibom | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KET | prefix | letters | Eket | Akwa Ibom | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KST | prefix | letters | Esit Eket | Akwa Ibom | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| AFH | prefix | letters | Essien Udim | Akwa Ibom | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| AEE | prefix | letters | Etim Ekpo | Akwa Ibom | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| ETN | prefix | letters | Etinan | Akwa Ibom | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| PNG | prefix | letters | Ibeno | Akwa Ibom | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| NGD | prefix | letters | Ibesikpo Asutan | Akwa Ibom | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BMT | prefix | letters | Ibiono-Ibom | Akwa Ibom | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| NYA | prefix | letters | Ika | Akwa Ibom | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KKN | prefix | letters | Ikono | Akwa Ibom | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KTS | prefix | letters | Ikot Abasi | Akwa Ibom | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KTE | prefix | letters | Ikot Ekpene | Akwa Ibom | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| DRK | prefix | letters | Ini | Akwa Ibom | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| TTU | prefix | letters | Itu | Akwa Ibom | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| ENW | prefix | letters | Mbo | Akwa Ibom | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| MKP | prefix | letters | Mkpat-Enin | Akwa Ibom | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| TAI | prefix | letters | Nsit-Atai | Akwa Ibom | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| AFG | prefix | letters | Nsit-Ibom | Akwa Ibom | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KTD | prefix | letters | Nsit-Ubium | Akwa Ibom | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| NTE | prefix | letters | Obot Akara | Akwa Ibom | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KPD | prefix | letters | Okobo | Akwa Ibom | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| ABT | prefix | letters | Onna | Akwa Ibom | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| RNN | prefix | letters | Oron | Akwa Ibom | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KTM | prefix | letters | Oruk Anam | Akwa Ibom | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| EYF | prefix | letters | Udung-Uko | Akwa Ibom | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KPK | prefix | letters | Ukanafun | Akwa Ibom | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| DUU | prefix | letters | Uruan | Akwa Ibom | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| UFG | prefix | letters | Urue-Offong/Oruko | Akwa Ibom | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| UYY | prefix | letters | Uyo | Akwa Ibom | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KTK | suffix | letters | Ukanafun | Akwa Ibom | no | Historical. 2010 for Ukanafun (Ikot Akpa Nkuk). Current lists call KPK. |
| AGU | prefix | letters | Aguata | Anambra | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| AAH | prefix | letters | Anambra East | Anambra | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| NZM | prefix | letters | Anambra West | Anambra | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| NEN | prefix | letters | Anaocha | Anambra | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| ACA | prefix | letters | Awka North | Anambra | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| AWK | prefix | letters | Awka South | Anambra | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| NKK | prefix | letters | Ayamelum | Anambra | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KPP | prefix | letters | Dunukofia | Anambra | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| ZBL | prefix | letters | Ekwusigo | Anambra | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GDD | prefix | letters | Idemili North | Anambra | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| JJT | prefix | letters | Idemili South | Anambra | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| HAL | prefix | letters | Ihiala | Anambra | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| ABN | prefix | letters | Njikoka | Anambra | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| NNE | prefix | letters | Nnewi North | Anambra | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| UKP | prefix | letters | Nnewi South | Anambra | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| ATN | prefix | letters | Ogbaru | Anambra | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| NSH | prefix | letters | Onitsha North | Anambra | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| FGG | prefix | letters | Onitsha South | Anambra | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| AJL | prefix | letters | Orumba North | Anambra | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| UMZ | prefix | letters | Orumba South | Anambra | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| HTE | prefix | letters | Oyi | Anambra | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| ANU | suffix | letters | Nnewi South | Anambra | no | Historical. 2010 for Nnewi South (Ukpor). Current lists call UKP. |
| ALK | prefix | letters | Alkaleri | Bauchi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BAU | prefix | letters | Bauchi | Bauchi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BGR | prefix | letters | Bogoro | Bauchi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| DBM | prefix | letters | Damban | Bauchi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| DRZ | prefix | letters | Darazo | Bauchi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| DAS | prefix | letters | Dass | Bauchi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GAM | prefix | letters | Gamawa | Bauchi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GJW | prefix | letters | Ganjuwa | Bauchi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GYD | prefix | letters | Giade | Bauchi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| TSG | prefix | letters | Itas/Gadau | Bauchi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| JMA | prefix | letters | Jama'are | Bauchi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KTG | prefix | letters | Katagum | Bauchi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KRF | prefix | letters | Kirfi | Bauchi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. Today Kirfi in Bauchi. A 2010 list assigns KRF to Kurfi in Katsina; Kurfi is wearing KUF today. |
| MSA | prefix | letters | Misau | Bauchi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| NNG | prefix | letters | Ningi | Bauchi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| SHR | prefix | letters | Shira | Bauchi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| TFB | prefix | letters | Tafawa Balewa | Bauchi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| TRR | prefix | letters | Toro | Bauchi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| WRJ | prefix | letters | Warji | Bauchi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| ZAK | prefix | letters | Zaki | Bauchi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KFM | suffix | letters | Ganjuwa | Bauchi | no | Historical. 2010 for Ganjuwa (Kafin Madaki). Current lists name GJW. |
| KGA | suffix | letters | Katagum | Bauchi | no | Historical. 2010 documented for Katagum (Azare). Current lists mention KTG. |
| YAN | suffix | letters | Shira | Bauchi | no | Historical. 2010 for Shira (Yana). Current lists call SHR. |
| BRS | prefix | letters | Brass | Bayelsa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KMR | prefix | letters | Ekeremor | Bayelsa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KMK | prefix | letters | Kolokuma/Opokuma | Bayelsa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| NEM | prefix | letters | Nembe | Bayelsa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GBB | prefix | letters | Ogbia | Bayelsa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| SAG | prefix | letters | Sagbama | Bayelsa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| SPR | prefix | letters | Southern Ijaw | Bayelsa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| YEN | prefix | letters | Yenagoa | Bayelsa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BB | suffix | letters | Benin City | Bendel | no | Historical. City code of Benin City in the former Bendel, example BD 6662 BB. |
| GMU | prefix | letters | Ado | Benue | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GTU | prefix | letters | Agatu | Benue | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GKP | prefix | letters | Apa | Benue | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BKB | prefix | letters | Buruku | Benue | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GBK | prefix | letters | Gboko | Benue | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| YGJ | prefix | letters | Guma | Benue | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| ALD | prefix | letters | Gwer East | Benue | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| NAK | prefix | letters | Gwer West | Benue | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KAL | prefix | letters | Katsina-Ala | Benue | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| TSE | prefix | letters | Konshisha | Benue | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| WDP | prefix | letters | Kwande | Benue | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GBG | prefix | letters | Logo | Benue | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| MKD | prefix | letters | Makurdi | Benue | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BRT | prefix | letters | Obi | Benue | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BGT | prefix | letters | Ogbadibo | Benue | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| DKP | prefix | letters | Ohimini | Benue | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| JUX | prefix | letters | Oju | Benue | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| PKG | prefix | letters | Okpokwu | Benue | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| TKP | prefix | letters | Otukpo | Benue | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| WNN | prefix | letters | Tarka | Benue | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| UKM | prefix | letters | Ukum | Benue | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| SEL | prefix | letters | Ushongo | Benue | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| VDY | prefix | letters | Vandeikya | Benue | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| ADM | prefix | letters | Abadam | Borno | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| ASU | prefix | letters | Askira/Uba | Borno | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BAM | prefix | letters | Bama | Borno | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BAY | prefix | letters | Bayo | Borno | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BBU | prefix | letters | Biu | Borno | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| CBK | prefix | letters | Chibok | Borno | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| DAM | prefix | letters | Damboa | Borno | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| DKW | prefix | letters | Dikwa | Borno | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GUB | prefix | letters | Gubio | Borno | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GZM | prefix | letters | Guzamala | Borno | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GZA | prefix | letters | Gwoza | Borno | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| HWL | prefix | letters | Hawul | Borno | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| JRE | prefix | letters | Jere | Borno | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KGG | prefix | letters | Kaga | Borno | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KBG | prefix | letters | Kala/Balge | Borno | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KDG | prefix | letters | Konduga | Borno | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KWA | prefix | letters | Kukawa | Borno | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KWY | prefix | letters | Kwaya Kusar | Borno | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| MAF | prefix | letters | Mafa | Borno | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| MGM | prefix | letters | Magumeri | Borno | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| MAG | prefix | letters | Maiduguri | Borno | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| MAR | prefix | letters | Marte | Borno | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| MBR | prefix | letters | Mobbar | Borno | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| MNG | prefix | letters | Monguno | Borno | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| NGL | prefix | letters | Ngala | Borno | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| NGZ | prefix | letters | Nganzai | Borno | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| SHN | prefix | letters | Shani | Borno | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| ASK | suffix | letters | Askira/Uba | Borno | no | Historical. 2010 for Askira/Uba. Current lists name ASU. |
| TGD | prefix | letters | Abi | Cross River | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KAM | prefix | letters | Akamkpa | Cross River | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. Different collection lists call the code RAM for Akamkpa. |
| KTA | prefix | letters | Akpabuyo | Cross River | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BKS | prefix | letters | Bakassi | Cross River | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| ABE | prefix | letters | Bekwarra | Cross River | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| AKP | prefix | letters | Biase | Cross River | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BJE | prefix | letters | Boki | Cross River | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| CAL | prefix | letters | Calabar Municipal | Cross River | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| ANA | prefix | letters | Calabar South | Cross River | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| EFE | prefix | letters | Etung | Cross River | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KMM | prefix | letters | Ikom | Cross River | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BNS | prefix | letters | Obanliku | Cross River | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BRA | prefix | letters | Obubra | Cross River | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| UDU | prefix | letters | Obudu | Cross River | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| DUK | prefix | letters | Odukpani | Cross River | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GGJ | prefix | letters | Ogoja | Cross River | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GEP | prefix | letters | Yakurr | Cross River | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| CKK | prefix | letters | Yala | Cross River | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| SLK | prefix | letters | Aniocha North | Delta | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GWK | prefix | letters | Aniocha South | Delta | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BMA | prefix | letters | Bomadi | Delta | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BUR | prefix | letters | Burutu | Delta | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| SKL | prefix | letters | Ethiope East | Delta | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GRA | prefix | letters | Ethiope West | Delta | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| AYB | prefix | letters | Ika North East | Delta | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. The main town Owa-Oyibu belongs to Ika North East. Several lists swap the two Ika LGAs. |
| AGB | prefix | letters | Ika South | Delta | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. The main town of Agbor belongs to Ika South. Several lists swap Ika South and Ika North East. |
| DSZ | prefix | letters | Isoko North | Delta | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| LEH | prefix | letters | Isoko South | Delta | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| ABH | prefix | letters | Ndokwa East | Delta | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KWC | prefix | letters | Ndokwa West | Delta | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KPE | prefix | letters | Okpe | Delta | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| AKU | prefix | letters | Oshimili North | Delta | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| ASB | prefix | letters | Oshimili South | Delta | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| PTN | prefix | letters | Patani | Delta | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| SAP | prefix | letters | Sapele | Delta | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| ALA | prefix | letters | Udu | Delta | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| UGH | prefix | letters | Ughelli North | Delta | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| JRT | prefix | letters | Ughelli South | Delta | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BKW | prefix | letters | Ukwuani | Delta | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| EFR | prefix | letters | Uvwie | Delta | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KLK | prefix | letters | Warri North | Delta | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| WWR | prefix | letters | Warri South | Delta | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GBJ | prefix | letters | Warri South West | Delta | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| DET | prefix | letters | Ethiope West | Delta | no | Historical. 2010 and 2020 for Ethiope West (Oghara). Current lists mention GRA. |
| DNB | prefix | letters | Ika North East | Delta | no | Historical. 2010 and 2020 for Ika North East (Owa-Oyibo). Current lists call AYB. |
| WAR | suffix | letters | Warri South | Delta | no | Historical. Recorded for Warri South in 2010. Current lists mention WWR. |
| ENC | prefix | letters | Enugu | East Central | no | Historical. Documented for vehicles from Enugu in the former East Central Region, example ENC 162. |
| AKL | prefix | letters | Abakaliki | Ebonyi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| AFK | prefix | letters | Afikpo North | Ebonyi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| EDA | prefix | letters | Afikpo South | Ebonyi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| UGB | prefix | letters | Ebonyi | Ebonyi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| EBJ | prefix | letters | Ezza North | Ebonyi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| NKE | prefix | letters | Ezza South | Ebonyi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| CHR | prefix | letters | Ikwo | Ebonyi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| ZLL | prefix | letters | Ishielu | Ebonyi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| SKA | prefix | letters | Ivo | Ebonyi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BKL | prefix | letters | Izzi | Ebonyi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BZR | prefix | letters | Ohaozara | Ebonyi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| HKW | prefix | letters | Ohaukwu | Ebonyi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| NCA | prefix | letters | Onicha | Ebonyi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GAR | prefix | letters | Akoko-Edo | Edo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| USL | prefix | letters | Egor | Edo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| RRU | prefix | letters | Esan Central | Edo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| URM | prefix | letters | Esan North-East | Edo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| UBJ | prefix | letters | Esan South-East | Edo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| EKP | prefix | letters | Esan West | Edo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| FUG | prefix | letters | Etsako Central | Edo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| AGD | prefix | letters | Etsako East | Edo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| AUC | prefix | letters | Etsako West | Edo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GUE | prefix | letters | Igueben | Edo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| DGE | prefix | letters | Ikpoba Okha | Edo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BEN | prefix | letters | Oredo | Edo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| ABD | prefix | letters | Orhionmwon | Edo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| AKA | prefix | letters | Ovia North-East | Edo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GBZ | prefix | letters | Ovia South-West | Edo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| AFZ | prefix | letters | Owan East | Edo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| SGD | prefix | letters | Owan West | Edo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| EHR | prefix | letters | Uhunmwonde | Edo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. Different collection lists give the code HER for Uhunmwonde. |
| EKD | prefix | letters | Ovia North-East | Edo | no | Historical. 2010 and 2020 for Ovia North-East (Okada). Current lists mention AKA. |
| DWN | prefix | letters | Owan West | Edo | no | Historical. 2010 and 2020 for Owan West (Sabongida Ora). Current lists mention SGD. |
| ADK | prefix | letters | Ado Ekiti | Ekiti | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| EFY | prefix | letters | Efon | Ekiti | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| MUE | prefix | letters | Ekiti East | Ekiti | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| LAW | prefix | letters | Ekiti South-West | Ekiti | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| AMK | prefix | letters | Ekiti West | Ekiti | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| EMR | prefix | letters | Emure | Ekiti | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| DEA | prefix | letters | Gbonyin | Ekiti | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| DEK | prefix | letters | Ido Osi | Ekiti | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| JER | prefix | letters | Ijero | Ekiti | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KER | prefix | letters | Ikere | Ekiti | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KLE | prefix | letters | Ikole | Ekiti | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. Different collection lists give the code RLE for Ikole. |
| YEK | prefix | letters | Ilejemeje | Ekiti | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GED | prefix | letters | Irepodun/Ifelodun | Ekiti | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| SSE | prefix | letters | Ise/Orun | Ekiti | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| TUN | prefix | letters | Moba | Ekiti | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| YEE | prefix | letters | Oye | Ekiti | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| NDM | suffix | letters | Ekiti East | Ekiti | no | Historical. Run under Ondo for Ekiti East (Omuo-Ekiti) in 2010; Ekiti East is now located in Ekiti. Current lists mention MUE. |
| DBR | prefix | letters | Aninri | Enugu | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| AWG | prefix | letters | Awgu | Enugu | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| NKW | prefix | letters | Enugu East | Enugu | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| ENU | prefix | letters | Enugu North | Enugu | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| UWN | prefix | letters | Enugu South | Enugu | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| AGW | prefix | letters | Ezeagu | Enugu | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GBD | prefix | letters | Igbo Etiti | Enugu | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| ENZ | prefix | letters | Igbo Eze North | Enugu | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BBG | prefix | letters | Igbo Eze South | Enugu | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KEM | prefix | letters | Isi Uzo | Enugu | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| MGL | prefix | letters | Nkanu East | Enugu | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| AGN | prefix | letters | Nkanu West | Enugu | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| NSK | prefix | letters | Nsukka | Enugu | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| JRV | prefix | letters | Oji River | Enugu | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BLF | prefix | letters | Udenu | Enugu | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| UDD | prefix | letters | Udi | Enugu | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| UMU | prefix | letters | Uzo-Uwani | Enugu | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| ABJ | prefix | letters | Abaji | Federal Capital Territory | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| ABC | prefix | letters | Abuja Municipal Area Council | Federal Capital Territory | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BWR | prefix | letters | Bwari | Federal Capital Territory | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GWA | prefix | letters | Gwagwalada | Federal Capital Territory | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| RSH | prefix | letters | Karshi | Federal Capital Territory | yes | Admissions office in the Federal Capital Territory, none of the six area councils. Since 2011 prefix; 1992-2011 at the end. |
| KUJ | prefix | letters | Kuje | Federal Capital Territory | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KWL | prefix | letters | Kwali | Federal Capital Territory | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| RBC | prefix | letters | Rubochi | Federal Capital Territory | yes | Admissions office in the Federal Capital Territory, none of the six area councils. Since 2011 prefix; 1992-2011 at the end. |
| YAB | prefix | letters | Yaba | Federal Capital Territory | yes | Admissions office in the Federal Capital Territory, none of the six area councils. Since 2011 prefix; 1992-2011 at the end. |
| AKK | prefix | letters | Akko | Gombe | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BLG | prefix | letters | Balanga | Gombe | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BLR | prefix | letters | Billiri | Gombe | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| DKU | prefix | letters | Dukku | Gombe | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| FKY | prefix | letters | Funakaye | Gombe | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GME | prefix | letters | Gombe | Gombe | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KLT | prefix | letters | Kaltungo | Gombe | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KWM | prefix | letters | Kwami | Gombe | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| NFD | prefix | letters | Nafada | Gombe | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| SHM | prefix | letters | Shongom | Gombe | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. Today Shongom in Gombe. A 2010 list assigns SHM Somolu in Lagos; Somolu is wearing SMK today. |
| YDB | prefix | letters | Yamaltu/Deba | Gombe | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BTA | suffix | letters | Balanga | Gombe | no | Historical. Listed under Bauchi for Balanga (Talasse) in 2010; Balanga is now in Gombe. Current lists mention BLG. |
| NFB | suffix | letters | Nafada | Gombe | no | Historical. 2010 led under Bauchi for Nafada (Bajoga); Nafada is now in Gombe. Current lists call NFD. |
| ABB | prefix | letters | Aboh Mbaise | Imo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| AFR | prefix | letters | Ahiazu Mbaise | Imo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| EHM | prefix | letters | Ehime Mbano | Imo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| ETU | prefix | letters | Ezinihitte | Imo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| URU | prefix | letters | Ideato North | Imo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| DFB | prefix | letters | Ideato South | Imo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| EKE | prefix | letters | Ihitte/Uboma | Imo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KED | prefix | letters | Ikeduru | Imo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| UML | prefix | letters | Isiala Mbano | Imo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| UMD | prefix | letters | Isu | Imo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| NWA | prefix | letters | Mbaitoli | Imo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| NGN | prefix | letters | Ngor Okpala | Imo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| UMK | prefix | letters | Njaba | Imo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| NKR | prefix | letters | Nkwerre | Imo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| AMG | prefix | letters | Nwangele | Imo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| TTK | prefix | letters | Obowo | Imo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GUA | prefix | letters | Oguta | Imo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| EBM | prefix | letters | Ohaji/Egbema | Imo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KGE | prefix | letters | Okigwe | Imo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KWE | prefix | letters | Onuimo | Imo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| RLU | prefix | letters | Orlu | Imo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| AWD | prefix | letters | Orsu | Imo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. Different collection lists give the code AWT for Orsu. |
| MMA | prefix | letters | Oru East | Imo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| NGB | prefix | letters | Oru West | Imo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| WER | prefix | letters | Owerri Municipal | Imo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| RRT | prefix | letters | Owerri North | Imo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| UMG | prefix | letters | Owerri West | Imo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KGF | prefix | letters | Okigwe | Imo | no | Historical. Occupied for Okigwe in 2010 and 2019. Current lists mention KGE. |
| MGD | prefix | letters | Oru | Imo | no | Historical. 2010 and 2019 for the former Oru (Mgbidi). Oru is now divided into Oru East and Oru West. |
| AUY | prefix | letters | Auyo | Jigawa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BBR | prefix | letters | Babura | Jigawa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BKD | prefix | letters | Birnin Kudu | Jigawa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BNW | prefix | letters | Birniwa | Jigawa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BUJ | prefix | letters | Buji | Jigawa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| DUT | prefix | letters | Dutse | Jigawa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GGW | prefix | letters | Gagarawa | Jigawa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GRK | prefix | letters | Garki | Jigawa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GML | prefix | letters | Gumel | Jigawa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GRR | prefix | letters | Guri | Jigawa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GRM | prefix | letters | Gwaram | Jigawa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GWW | prefix | letters | Gwiwa | Jigawa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| HJA | prefix | letters | Hadejia | Jigawa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| JHN | prefix | letters | Jahun | Jigawa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KHS | prefix | letters | Kafin Hausa | Jigawa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KGM | prefix | letters | Kaugama | Jigawa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KZR | prefix | letters | Kazaure | Jigawa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KKM | prefix | letters | Kiri Kasama | Jigawa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KYW | prefix | letters | Kiyawa | Jigawa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| MGR | prefix | letters | Maigatari | Jigawa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| MMR | prefix | letters | Malam Madori | Jigawa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| MGA | prefix | letters | Miga | Jigawa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| RNG | prefix | letters | Ringim | Jigawa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| RRN | prefix | letters | Roni | Jigawa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| STK | prefix | letters | Sule Tankarkar | Jigawa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| TAR | prefix | letters | Taura | Jigawa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| YKS | prefix | letters | Yankwashi | Jigawa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BMW | suffix | letters | Birniwa | Jigawa | no | Historical. Documented for Birniwa in 2010. Current lists call BNW. |
| DTU | suffix | letters | Dutse | Jigawa | no | Historical. 2010 documented for Dutse. Current lists mention DUT. |
| WWA | suffix | letters | Gwiwa | Jigawa | no | Historical. Documented for Gwiwa in 2010. Current lists mention GWW. |
| RNM | suffix | letters | Ringim | Jigawa | no | Historical. Recorded for Ringim in 2010. Current lists call RNG. |
| RNJ | suffix | letters | Roni | Jigawa | no | Historical. Recorded for Roni in 2010. Current lists call RRN. |
| BNG | prefix | letters | Birnin Gwari | Kaduna | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KJM | prefix | letters | Chikun | Kaduna | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GKW | prefix | letters | Giwa | Kaduna | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| TRK | prefix | letters | Igabi | Kaduna | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KAR | prefix | letters | Ikara | Kaduna | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KWB | prefix | letters | Jaba | Kaduna | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KAF | prefix | letters | Jema'a | Kaduna | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KCH | prefix | letters | Kachia | Kaduna | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| DKA | prefix | letters | Kaduna North | Kaduna | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| MKA | prefix | letters | Kaduna South | Kaduna | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KGK | prefix | letters | Kagarko | Kaduna | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KJR | prefix | letters | Kajuru | Kaduna | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KRA | prefix | letters | Kaura | Kaduna | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KRU | prefix | letters | Kauru | Kaduna | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| ANC | prefix | letters | Kubau | Kaduna | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| HKY | prefix | letters | Kudan | Kaduna | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| SNK | prefix | letters | Lere | Kaduna | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| MKR | prefix | letters | Makarfi | Kaduna | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| SBG | prefix | letters | Sabon Gari | Kaduna | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GWT | prefix | letters | Sanga | Kaduna | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| MGN | prefix | letters | Soba | Kaduna | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| ZKW | prefix | letters | Zangon Kataf | Kaduna | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| ZAR | prefix | letters | Zaria | Kaduna | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| AJG | prefix | letters | Ajingi | Kano | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| ABS | prefix | letters | Albasu | Kano | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BGW | prefix | letters | Bagwai | Kano | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BBJ | prefix | letters | Bebeji | Kano | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BCH | prefix | letters | Bichi | Kano | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BNK | prefix | letters | Bunkure | Kano | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| DAL | prefix | letters | Dala | Kano | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| DBT | prefix | letters | Dambatta | Kano | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| DKD | prefix | letters | Dawakin Kudu | Kano | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| DTF | prefix | letters | Dawakin Tofa | Kano | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| DGW | prefix | letters | Doguwa | Kano | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| FGE | prefix | letters | Fagge | Kano | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GSW | prefix | letters | Gabasawa | Kano | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. Different collection lists give the code DSW for Gabasawa. |
| GAK | prefix | letters | Garko | Kano | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GNM | prefix | letters | Garun Mallam | Kano | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GYA | prefix | letters | Gaya | Kano | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GZW | prefix | letters | Gezawa | Kano | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GWL | prefix | letters | Gwale | Kano | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GRZ | prefix | letters | Gwarzo | Kano | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KBK | prefix | letters | Kabo | Kano | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KMC | prefix | letters | Kano Municipal | Kano | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KRY | prefix | letters | Karaye | Kano | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KBY | prefix | letters | Kibiya | Kano | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KKU | prefix | letters | Kiru | Kano | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KBT | prefix | letters | Kumbotso | Kano | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KNC | prefix | letters | Kunchi | Kano | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KUR | prefix | letters | Kura | Kano | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| MDB | prefix | letters | Madobi | Kano | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| MKK | prefix | letters | Makoda | Kano | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| MJB | prefix | letters | Minjibir | Kano | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| NSR | prefix | letters | Nasarawa | Kano | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| RAN | prefix | letters | Rano | Kano | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| RMG | prefix | letters | Rimin Gado | Kano | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| RGG | prefix | letters | Rogo | Kano | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| SNN | prefix | letters | Shanono | Kano | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| SML | prefix | letters | Sumaila | Kano | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| TAK | prefix | letters | Takai | Kano | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| TRN | prefix | letters | Tarauni | Kano | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| TFA | prefix | letters | Tofa | Kano | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. Different collection lists give the code TEA for Tofa. |
| TYW | prefix | letters | Tsanyawa | Kano | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| TWD | prefix | letters | Tudun Wada | Kano | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| UGG | prefix | letters | Ungogo | Kano | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| WRA | prefix | letters | Warawa | Kano | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| WDL | prefix | letters | Wudil | Kano | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| DTA | suffix | letters | Dambatta | Kano | no | Historical. 2010 documented for Dambatta. Current lists mention DBT. |
| KYR | suffix | letters | Karaye | Kano | no | Historical. 2010 documented for Karaye. Current lists call KRY. |
| BKR | prefix | letters | Bakori | Katsina | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BAT | prefix | letters | Batagarawa | Katsina | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BTR | prefix | letters | Batsari | Katsina | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BRE | prefix | letters | Baure | Katsina | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BDW | prefix | letters | Bindawa | Katsina | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| CRC | prefix | letters | Charanchi | Katsina | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| DMS | prefix | letters | Dan Musa | Katsina | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| DDM | prefix | letters | Dandume | Katsina | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| DJA | prefix | letters | Danja | Katsina | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| DRA | prefix | letters | Daura | Katsina | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| DTS | prefix | letters | Dutsi | Katsina | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| DTM | prefix | letters | Dutsin-Ma | Katsina | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| FSK | prefix | letters | Faskari | Katsina | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| FTA | prefix | letters | Funtua | Katsina | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| NGW | prefix | letters | Ingawa | Katsina | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| JBY | prefix | letters | Jibia | Katsina | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KFR | prefix | letters | Kafur | Katsina | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KAT | prefix | letters | Kaita | Katsina | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. Kaita today. A list from 2010 still assigns KAT to Katsina; Katsina is wearing KTN today. |
| KKR | prefix | letters | Kankara | Katsina | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KNK | prefix | letters | Kankia | Katsina | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KTN | prefix | letters | Katsina | Katsina | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KUF | prefix | letters | Kurfi | Katsina | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KSD | prefix | letters | Kusada | Katsina | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| MDW | prefix | letters | Mai'Adua | Katsina | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| MLF | prefix | letters | Malumfashi | Katsina | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. Different collection lists give the code MNF for Malumfashi. |
| MAN | prefix | letters | Mani | Katsina | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| MSH | prefix | letters | Mashi | Katsina | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| MTZ | prefix | letters | Matazu | Katsina | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| MSW | prefix | letters | Musawa | Katsina | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| RMY | prefix | letters | Rimi | Katsina | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| SBA | prefix | letters | Sabuwa | Katsina | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| SFN | prefix | letters | Safana | Katsina | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| SDM | prefix | letters | Sandamu | Katsina | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| ZNG | prefix | letters | Zango | Katsina | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BSR | suffix | letters | Batsari | Katsina | no | Historical. Recorded for Batsari in 2010. Current lists call BTR. |
| DNJ | suffix | letters | Danja | Katsina | no | Historical. 2010 documented for Danja. Current lists mention DJA. |
| DSM | suffix | letters | Dutsin-Ma | Katsina | no | Historical. 2010 for Dutsin Ma. Current lists mention DTM. |
| KTB | suffix | letters | Kaita | Katsina | no | Historical. 2010 documented for Kaita. Current lists mention KAT; KAT still called Katsina in 2010. |
| KAT | suffix | letters | Katsina | Katsina | no | Historical. 2010 documented for Katsina. Today KAT refers to Kaita; Katsina wears KTN. |
| KRF | suffix | letters | Kurfi | Katsina | no | Historical. Documented in 2010 for Kurfi (Kufi). Today, KRF refers to Kirfi in Bauchi; Kurfi wears KUF. |
| MAZ | suffix | letters | Matazu | Katsina | no | Historical. Recorded for Matazu in 2010. Current lists call MTZ. |
| RRM | suffix | letters | Rimi | Katsina | no | Historical. Recorded for Rimi in 2010. Current lists say RMY. |
| ZAN | suffix | letters | Zango | Katsina | no | Historical. Documented for Zango in 2010. Current lists mention ZNG. |
| ALR | prefix | letters | Aleiro | Kebbi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KGW | prefix | letters | Arewa-Dandi | Kebbi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| ARG | prefix | letters | Argungu | Kebbi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| AUG | prefix | letters | Augie | Kebbi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BGD | prefix | letters | Bagudo | Kebbi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BRK | prefix | letters | Birnin Kebbi | Kebbi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BNZ | prefix | letters | Bunza | Kebbi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KMB | prefix | letters | Dandi | Kebbi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| MHT | prefix | letters | Fakai | Kebbi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GWN | prefix | letters | Gwandu | Kebbi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| JEG | prefix | letters | Jega | Kebbi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KLG | prefix | letters | Kalgo | Kebbi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BES | prefix | letters | Koko/Besse | Kebbi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| MYM | prefix | letters | Maiyama | Kebbi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| WRR | prefix | letters | Ngaski | Kebbi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| DRD | prefix | letters | Sakaba | Kebbi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| SNA | prefix | letters | Shanga | Kebbi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| DKG | prefix | letters | Suru | Kebbi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| RBH | prefix | letters | Wasagu/Danko | Kebbi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| YLW | prefix | letters | Yauri | Kebbi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| ZUR | prefix | letters | Zuru | Kebbi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| SKB | suffix | letters | Sakaba | Kebbi | no | Historical. Documented for Sakaba in 2010. Current lists mention DRD. |
| DAV | prefix | letters | Adavi | Kogi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| AJA | prefix | letters | Ajaokuta | Kogi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KPA | prefix | letters | Ankpa | Kogi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BAS | prefix | letters | Bassa | Kogi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KNA | prefix | letters | Dekina | Kogi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| NDG | prefix | letters | Ibaji | Kogi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| DAH | prefix | letters | Idah | Kogi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| AJK | prefix | letters | Igalamela-Odolu | Kogi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| JMU | prefix | letters | Ijumu | Kogi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KAB | prefix | letters | Kabba/Bunu | Kogi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KKF | prefix | letters | Kogi | Kogi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| LKJ | prefix | letters | Lokoja | Kogi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| MPA | prefix | letters | Mopa-Muro | Kogi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KFU | prefix | letters | Ofu | Kogi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KPF | prefix | letters | Ogori/Magongo | Kogi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KKH | prefix | letters | Okehi | Kogi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KNE | prefix | letters | Okene | Kogi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| LAM | prefix | letters | Olamaboro | Kogi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BJK | prefix | letters | Omala | Kogi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| SAN | prefix | letters | Yagba East | Kogi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. The main town Isanlu belongs to Yagba East. Several lists swap the two Yagba LGAs. |
| ERE | prefix | letters | Yagba West | Kogi | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. The main town Odo Ere belongs to Yagba West. Several lists swap Yagba West and Yagba East. |
| GMN | suffix | letters | Adavi | Kogi | no | Historical. Recorded in 2010 for Adavi (Ogaminana). Current lists mention DAV. |
| DKN | suffix | letters | Dekina | Kogi | no | Historical. 2010 documented for Dekina. Current lists call KNA. |
| YAR | suffix | letters | Ijumu | Kogi | no | Historical. Recorded in 2010 for Ijumu (Iyara). Current lists mention JMU. |
| KHK | suffix | letters | Okehi | Kogi | no | Historical. Occupied for Okehi (Obangede) in 2010. Current lists call KKH. |
| AFN | prefix | letters | Asa | Kwara | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KSB | prefix | letters | Baruten | Kwara | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| LAF | prefix | letters | Edu | Kwara | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| ARP | prefix | letters | Ekiti | Kwara | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| SHA | prefix | letters | Ifelodun | Kwara | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KEY | prefix | letters | Ilorin East | Kwara | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| FUF | prefix | letters | Ilorin South | Kwara | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| LRN | prefix | letters | Ilorin West | Kwara | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| MUN | prefix | letters | Irepodun | Kwara | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| WSN | prefix | letters | Isin | Kwara | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KMA | prefix | letters | Kaiama | Kwara | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BDU | prefix | letters | Moro | Kwara | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| FFA | prefix | letters | Offa | Kwara | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| LFF | prefix | letters | Oke Ero | Kwara | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| LEM | prefix | letters | Oyun | Kwara | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| PTG | prefix | letters | Pategi | Kwara | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GGE | prefix | letters | Agege | Lagos | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| AGL | prefix | letters | Ajeromi-Ifelodun | Lagos | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KTU | prefix | letters | Alimosho | Lagos | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| FST | prefix | letters | Amuwo-Odofin | Lagos | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| APP | prefix | letters | Apapa | Lagos | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BDG | prefix | letters | Badagry | Lagos | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| EPE | prefix | letters | Epe | Lagos | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| EKY | prefix | letters | Eti-Osa | Lagos | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| AKD | prefix | letters | Ibeju-Lekki | Lagos | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| FKJ | prefix | letters | Ifako-Ijaiye | Lagos | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KJA | prefix | letters | Ikeja | Lagos | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KRD | prefix | letters | Ikorodu | Lagos | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KSF | prefix | letters | Kosofe | Lagos | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| AAA | prefix | letters | Lagos Island | Lagos | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| LND | prefix | letters | Lagos Mainland | Lagos | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| MUS | prefix | letters | Mushin | Lagos | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| JJJ | prefix | letters | Ojo | Lagos | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| LSD | prefix | letters | Oshodi-Isolo | Lagos | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| SMK | prefix | letters | Shomolu | Lagos | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| LSR | prefix | letters | Surulere | Lagos | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| D | suffix | letters | Ikorodu | Lagos | no | Historical. Location code of Ikorodu in the pre-1992 system, example LA 1570 D. |
| LGS | suffix | letters | Lagos Island | Lagos | no | Historical. Recorded for Lagos Island in 2010. Later and current lists name AAA. |
| LBA | suffix | letters | Ojo | Lagos | no | Historical. Recorded for Ojo in 2010. Later and current lists say YJJ. |
| SHM | suffix | letters | Shomolu | Lagos | no | Historical. 2010 documented for Somolu or Shomolu. Today SHM refers to Shongom in Gombe; Shomolu wears SMK. |
| AKW | prefix | letters | Akwanga | Nasarawa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| AWE | prefix | letters | Awe | Nasarawa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| DMA | prefix | letters | Doma | Nasarawa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KRV | prefix | letters | Karu | Nasarawa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KEN | prefix | letters | Keana | Nasarawa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KEF | prefix | letters | Keffi | Nasarawa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GRU | prefix | letters | Kokona | Nasarawa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| LFA | prefix | letters | Lafia | Nasarawa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| NSW | prefix | letters | Nasarawa | Nasarawa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| NEG | prefix | letters | Nasarawa Eggon | Nasarawa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| NBB | prefix | letters | Obi | Nasarawa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| NTT | prefix | letters | Toto | Nasarawa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| WAM | prefix | letters | Wamba | Nasarawa | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| PBB | suffix | letters | Obi | Nasarawa | no | Historical. 2010 led under Plateau for Obi; Obi is now in Nasarawa. Current lists mention NBB. |
| PTT | suffix | letters | Toto | Nasarawa | no | Historical. 2010 below plateau for Toto; Toto is now in Nasarawa. Current lists call NTT. |
| AGA | prefix | letters | Agaie | Niger | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| AGR | prefix | letters | Agwara | Niger | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BDA | prefix | letters | Bida | Niger | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| NBS | prefix | letters | Borgu | Niger | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| MAK | prefix | letters | Bosso | Niger | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| MNA | prefix | letters | Chanchaga | Niger | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| ENG | prefix | letters | Edati | Niger | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| LMU | prefix | letters | Gbako | Niger | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GWU | prefix | letters | Gurara | Niger | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KHA | prefix | letters | Katcha | Niger | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KNT | prefix | letters | Kontagora | Niger | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| LAP | prefix | letters | Lapai | Niger | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KUG | prefix | letters | Lavun | Niger | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| NAS | prefix | letters | Magama | Niger | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BMG | prefix | letters | Mariga | Niger | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| MSG | prefix | letters | Mashegu | Niger | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| MKW | prefix | letters | Mokwa | Niger | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| SRP | prefix | letters | Munya | Niger | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| PAK | prefix | letters | Paikoro | Niger | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KAG | prefix | letters | Rafi | Niger | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| RJA | prefix | letters | Rijau | Niger | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KUT | prefix | letters | Shiroro | Niger | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| SUL | prefix | letters | Suleja | Niger | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| WSE | prefix | letters | Tafa | Niger | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| WSH | prefix | letters | Wushishi | Niger | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. Different collection lists give the code WSU for Wushishi. |
| BKY | suffix | letters | Bosso | Niger | no | Historical. Recorded in 2010 for Bosso (Maikunkele). Current lists mention MAK. |
| LGM | suffix | letters | Gbako | Niger | no | Historical. 2010 for Gbako (Lemu). Current lists mention LMU. |
| BD | prefix | letters | Bendel | Nigeria | no | Historical. State code of the former Bendel, example BD 6662 BB. |
| BYA | prefix | letters | Jos | Nigeria | no | Historical. Attested as Jos City Code in the early 1960s. |
| LA | prefix | letters | Lagos | Nigeria | no | Historical. Recorded as Lagos registration in the 1950s; later Lagos state code, approximately LA 1570 D. |
| ON | prefix | letters | Onitsha | Nigeria | no | Historical. Recorded as the registration of Onitsha in the 1940s. |
| AKM | prefix | letters | Abeokuta North | Ogun | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| AAB | prefix | letters | Abeokuta South | Ogun | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| TTD | prefix | letters | Ado-Odo/Ota | Ogun | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. Different collection lists call the code OTA for Ado-Odo/Ota. |
| TRE | prefix | letters | Ewekoro | Ogun | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| FFF | prefix | letters | Ifo | Ogun | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GBE | prefix | letters | Ijebu East | Ogun | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| JGB | prefix | letters | Ijebu North | Ogun | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| TTN | prefix | letters | Ijebu North East | Ogun | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. Different collection lists give the code JNE for Ijebu North East. |
| JBD | prefix | letters | Ijebu Ode | Ogun | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KNN | prefix | letters | Ikenne | Ogun | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| MEK | prefix | letters | Imeko Afon | Ogun | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| PKA | prefix | letters | Ipokia | Ogun | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| WDE | prefix | letters | Obafemi Owode | Ogun | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| DED | prefix | letters | Odeda | Ogun | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| DGB | prefix | letters | Odogbolu | Ogun | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| ABG | prefix | letters | Ogun Waterside | Ogun | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| SRA | prefix | letters | Remo North | Ogun | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. Different collection lists give the code JRM for Remo North. |
| SGM | prefix | letters | Shagamu | Ogun | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. Different collection lists give the code SMG for Shagamu. |
| AYE | prefix | letters | Yewa North | Ogun | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| LAR | prefix | letters | Yewa South | Ogun | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KAA | prefix | letters | Akoko North-East | Ondo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. Current Ondo lists and the main town of Ikare: Akoko North-East. A 2010 list assigns KAA to Akoko South and Oka respectively. |
| ANG | prefix | letters | Akoko North-West | Ondo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| SUA | prefix | letters | Akoko South-East | Ondo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. The main town Isua belongs to Akoko South-East. Other lists mention SUA for Akoko South or Akoko South-West. |
| KAK | prefix | letters | Akoko South-West | Ondo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. Main town Oka Akoko belongs to Akoko South-West. Other lists mention KAK for Akoko North-East or Akoko North. |
| JTA | prefix | letters | Akure North | Ondo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. The main town Ita Ogbolu belongs to Akure North. Several lists swap the two Akure LGAs. |
| AKR | prefix | letters | Akure South | Ondo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. The capital, Akure, belongs to Akure South. Several lists swap Akure South and Akure North. |
| GKB | prefix | letters | Ese Odo | Ondo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| WEN | prefix | letters | Idanre | Ondo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| FGB | prefix | letters | Ifedore | Ondo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GBA | prefix | letters | Ilaje | Ondo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. Ilaje, also referred to as Igbokoda or incorrectly Ijaye in a list. A 2026 collection list omits Ilaje. |
| LEL | prefix | letters | Ile-Oluji/Okeigbo | Ondo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| REL | prefix | letters | Irele | Ondo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| REE | prefix | letters | Odigbo | Ondo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. Different collection lists give the code REF for Odigbo. |
| KTP | prefix | letters | Okitipupa | Ondo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BDR | prefix | letters | Ondo East | Ondo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| NND | prefix | letters | Ondo West | Ondo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| FFN | prefix | letters | Ose | Ondo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| WWW | prefix | letters | Owo | Ondo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GBN | prefix | letters | Aiyedaade | Osun | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| LGB | prefix | letters | Aiyedire | Osun | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| PRN | prefix | letters | Atakunmosa East | Osun | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| SSU | prefix | letters | Atakunmosa West | Osun | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| TAN | prefix | letters | Boluwaduro | Osun | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| RGB | prefix | letters | Boripe | Osun | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| EDT | prefix | letters | Ede North | Osun | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| EDE | prefix | letters | Ede South | Osun | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| AAW | prefix | letters | Egbedore | Osun | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| EJG | prefix | letters | Ejigbo | Osun | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| FFE | prefix | letters | Ife Central | Osun | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| FEE | prefix | letters | Ife East | Osun | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| PMD | prefix | letters | Ife North | Osun | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| FTD | prefix | letters | Ife South | Osun | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| FDY | prefix | letters | Ifedayo | Osun | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KNR | prefix | letters | Ifelodun | Osun | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| LRG | prefix | letters | Ila | Osun | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| LES | prefix | letters | Ilesa East | Osun | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| LEW | prefix | letters | Ilesa West | Osun | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| RLG | prefix | letters | Irepodun | Osun | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KRE | prefix | letters | Irewole | Osun | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| APM | prefix | letters | Isokan | Osun | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| WWD | prefix | letters | Iwo | Osun | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BKN | prefix | letters | Obokun | Osun | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| DTN | prefix | letters | Odo-Otin | Osun | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BDS | prefix | letters | Ola-Oluwa | Osun | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GNN | prefix | letters | Olorunda | Osun | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| JJS | prefix | letters | Oriade | Osun | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| FNN | prefix | letters | Orolu | Osun | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| SGB | prefix | letters | Osogbo | Osun | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| LEF | suffix | letters | Ife Central | Osun | no | Historical. 2010 for Ife Central (Ile-Ife). Current lists call FFE. |
| JBL | prefix | letters | Afijio | Oyo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| MNY | prefix | letters | Akinyele | Oyo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| FMT | prefix | letters | Atiba | Oyo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| TDE | prefix | letters | Atisbo | Oyo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| EGB | prefix | letters | Egbeda | Oyo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BDJ | prefix | letters | Ibadan North | Oyo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| AGG | prefix | letters | Ibadan North-East | Oyo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| NRK | prefix | letters | Ibadan North-West | Oyo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. Different collection lists give the code MRK for Ibadan North-West. |
| MAP | prefix | letters | Ibadan South-East | Oyo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| LUY | prefix | letters | Ibadan South-West | Oyo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| IRP | prefix | letters | Ibarapa Central | Oyo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. The capital Igbo-Ora belongs to Ibarapa Central. Several lists move the three Ibarapa codes. |
| RUW | prefix | letters | Ibarapa East | Oyo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. Main town Eruwa belongs to Ibarapa East. Several lists move the three Ibarapa codes. |
| AYT | prefix | letters | Ibarapa North | Oyo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. The main town of Ayete belongs to Ibarapa North. Several lists move the three Ibarapa codes. |
| DDA | prefix | letters | Ido | Oyo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KSH | prefix | letters | Irepo | Oyo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| SEY | prefix | letters | Iseyin | Oyo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| TUT | prefix | letters | Itesiwaju | Oyo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| WEL | prefix | letters | Iwajowa | Oyo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KEH | prefix | letters | Kajola | Oyo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| YNF | prefix | letters | Lagelu | Oyo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KNH | prefix | letters | Ogbomosho North | Oyo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| AME | prefix | letters | Ogbomosho South | Oyo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| AJW | prefix | letters | Ogo Oluwa | Oyo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GBY | prefix | letters | Olorunsogo | Oyo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| YRE | prefix | letters | Oluyole | Oyo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| AKN | prefix | letters | Ona Ara | Oyo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GBH | prefix | letters | Orelope | Oyo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KKY | prefix | letters | Orire | Oyo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| YYY | prefix | letters | Oyo East | Oyo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| JND | prefix | letters | Oyo West | Oyo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GMD | prefix | letters | Saki East | Oyo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| SHK | prefix | letters | Saki West | Oyo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| RSD | prefix | letters | Surulere | Oyo | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GBR | prefix | letters | Ifeloju | Oyo | no | Historical. documented as Ifeloju (Igbo-Ora) in 2010; 2019 and 2020 still Igbo-Ora. Ibarapa North was created in 1996 from old Ifeloju. Current directories have the code IRP for Igbo-Ora or Ibarapa Central. |
| SAB | suffix | letters | Ogbomosho North | Oyo | no | Historical. 2010 for Ogbomoso North (Sabo). Current lists mention KNH. |
| OY | prefix | letters | Oyo | Oyo | no | Historical. State code of Oyo in the pre-1992 system, example OY 7744 YY. |
| YY | suffix | letters | Oyo | Oyo | no | Historical. City code of Oyo in the pre-1992 system, example OY 7744 YY. |
| BLD | prefix | letters | Barkin Ladi | Plateau | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BSA | prefix | letters | Bassa | Plateau | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BKK | prefix | letters | Bokkos | Plateau | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| ANW | prefix | letters | Jos East | Plateau | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| JJN | prefix | letters | Jos North | Plateau | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BUU | prefix | letters | Jos South | Plateau | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| DNG | prefix | letters | Kanam | Plateau | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KWK | prefix | letters | Kanke | Plateau | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| LGT | prefix | letters | Langtang North | Plateau | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| MBD | prefix | letters | Langtang South | Plateau | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| MGU | prefix | letters | Mangu | Plateau | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| TNK | prefix | letters | Mikang | Plateau | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| PKN | prefix | letters | Pankshin | Plateau | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| QAP | prefix | letters | Qua'an-Pan | Plateau | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| RYM | prefix | letters | Riyom | Plateau | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| SHD | prefix | letters | Shendam | Plateau | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| WAS | prefix | letters | Wase | Plateau | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| ABU | prefix | letters | Abua-Odual | Rivers | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| AHD | prefix | letters | Ahoada East | Rivers | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KNM | prefix | letters | Ahoada West | Rivers | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| ABM | prefix | letters | Akuku Toru | Rivers | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| NDN | prefix | letters | Andoni | Rivers | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BGM | prefix | letters | Asari Toru | Rivers | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BNY | prefix | letters | Bonny | Rivers | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| DEG | prefix | letters | Degema | Rivers | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| NCH | prefix | letters | Eleme | Rivers | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| MHA | prefix | letters | Emohua | Rivers | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KHE | prefix | letters | Etche | Rivers | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KPR | prefix | letters | Gokana | Rivers | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| SKP | prefix | letters | Ikwerre | Rivers | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BRR | prefix | letters | Khana | Rivers | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| RUM | prefix | letters | Obio-Akpor | Rivers | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| RGM | prefix | letters | Ogba-Egbema-Ndoni | Rivers | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GGU | prefix | letters | Ogu-Bolo | Rivers | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KRK | prefix | letters | Okrika | Rivers | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BER | prefix | letters | Omuma | Rivers | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| PBT | prefix | letters | Opobo-Nkoro | Rivers | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| AFM | prefix | letters | Oyigbo | Rivers | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| PHC | prefix | letters | Port Harcourt | Rivers | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| SKN | prefix | letters | Tai | Rivers | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| DBU | suffix | letters | Diobu | Rivers | no | Historical. Listed in 2010 as Diobu approval district in Rivers. Diobu is a district of Port Harcourt, not a separate LGA. |
| BNJ | prefix | letters | Binji | Sokoto | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. Different collection lists give the code BJN for Binji. |
| BDN | prefix | letters | Bodinga | Sokoto | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. Different collection lists give the code DBN for Bodinga. |
| DGS | prefix | letters | Dange Shuni | Sokoto | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GAD | prefix | letters | Gada | Sokoto | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GRY | prefix | letters | Goronyo | Sokoto | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BLE | prefix | letters | Gudu | Sokoto | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GWD | prefix | letters | Gwadabawa | Sokoto | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| LLA | prefix | letters | Illela | Sokoto | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| SAA | prefix | letters | Isa | Sokoto | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KBE | prefix | letters | Kebbe | Sokoto | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KWR | prefix | letters | Kware | Sokoto | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| RBA | prefix | letters | Rabah | Sokoto | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| SBN | prefix | letters | Sabon Birni | Sokoto | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| SGR | prefix | letters | Shagari | Sokoto | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| SLM | prefix | letters | Silame | Sokoto | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| SKK | prefix | letters | Sokoto North | Sokoto | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| SRZ | prefix | letters | Sokoto South | Sokoto | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| TBW | prefix | letters | Tambuwal | Sokoto | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| TGZ | prefix | letters | Tangaza | Sokoto | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| TRT | prefix | letters | Tureta | Sokoto | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| WMK | prefix | letters | Wamakko | Sokoto | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| WRN | prefix | letters | Wurno | Sokoto | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| YYB | prefix | letters | Yabo | Sokoto | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| TSW | suffix | letters | Tambuwal | Sokoto | no | Historical. Documented for Tambuwal in 2010. Current lists say TBW. |
| ARD | prefix | letters | Ardo Kola | Taraba | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BAL | prefix | letters | Bali | Taraba | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| DGA | prefix | letters | Donga | Taraba | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GKA | prefix | letters | Gashaka | Taraba | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GAS | prefix | letters | Gassol | Taraba | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BBB | prefix | letters | Ibi | Taraba | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| JAL | prefix | letters | Jalingo | Taraba | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KLD | prefix | letters | Karim Lamido | Taraba | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KRM | prefix | letters | Kurmi | Taraba | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| LAU | prefix | letters | Lau | Taraba | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| SDA | prefix | letters | Sardauna | Taraba | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| TTM | prefix | letters | Takum | Taraba | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| USS | prefix | letters | Ussa | Taraba | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| WKR | prefix | letters | Wukari | Taraba | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| YRR | prefix | letters | Yorro | Taraba | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| TZG | prefix | letters | Zing | Taraba | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GBU | suffix | letters | Sardauna | Taraba | no | Historical. Documented for Sardauna (Gembu) in 2010. Current lists call SDA. |
| WD | prefix | letters | Ondo | Western Region | no | Historical. Documented for vehicles from Ondo in the former Western Region, example WD 124. |
| GSH | prefix | letters | Bade | Yobe | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| DPH | prefix | letters | Bursari | Yobe | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| DTR | prefix | letters | Damaturu | Yobe | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| FKA | prefix | letters | Fika | Yobe | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| FUN | prefix | letters | Fune | Yobe | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GDM | prefix | letters | Geidam | Yobe | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GJB | prefix | letters | Gujba | Yobe | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GLN | prefix | letters | Gulani | Yobe | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| JAK | prefix | letters | Jakusko | Yobe | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KRS | prefix | letters | Karasuwa | Yobe | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| MCN | prefix | letters | Machina | Yobe | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| NNR | prefix | letters | Nangere | Yobe | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| NGU | prefix | letters | Nguru | Yobe | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| PKM | prefix | letters | Potiskum | Yobe | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| TMW | prefix | letters | Tarmuwa | Yobe | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| YUN | prefix | letters | Yunusari | Yobe | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| YSF | prefix | letters | Yusufari | Yobe | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| ANK | prefix | letters | Anka | Zamfara | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BKA | prefix | letters | Bakura | Zamfara | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BMJ | prefix | letters | Birnin Magaji/Kiyawa | Zamfara | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BKM | prefix | letters | Bukkuyum | Zamfara | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| BUG | prefix | letters | Bungudu | Zamfara | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GMM | prefix | letters | Gummi | Zamfara | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| GUS | prefix | letters | Gusau | Zamfara | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| KRN | prefix | letters | Kaura-Namoda | Zamfara | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| MRD | prefix | letters | Maradun | Zamfara | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| MRR | prefix | letters | Maru | Zamfara | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| SKF | prefix | letters | Shinkafi | Zamfara | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| TMA | prefix | letters | Talata-Mafara | Zamfara | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| TSF | prefix | letters | Tsafe | Zamfara | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| ZRM | prefix | letters | Zurmi | Zamfara | yes | Since 2011 prefix; from 1992 to 2011 the same LGA code was at the end. |
| STS | suffix | letters | Tsafe | Zamfara | no | Historical. Led under Sokoto for Tsafe in 2010; Tsafe is now in Zamfara. Current lists call TSF. |
