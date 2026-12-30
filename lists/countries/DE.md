# Germany (DE)

- Continent: Europe
- Records: 769 (714 active, 55 inactive)
- Data: [`DE.json`](../../data/countries/DE.json)
- Notes: [`DE.md`](../../notes/DE.md)
- Sources: [`DE.md`](../../sources/DE.md)

## Further information

# Germany (DE)

## System

- The distinguishing symbol (1-3 letters, also with Ä, Ö, Ü) is at the front and indicates the registration district (district or independent city).
- Since November 1, 2012, a district can issue several characters (license plate liberalization, "old license plates"). A character can also belong to several districts.

## Status of data

769 characters: 714 active, 55 not active.

- Not active: 52 expiring characters as well as OVP, UER and WBG (defined according to KBA, but not output).
- 28 active characters also expire in an earlier district (e.g. AM, C, L, HZ). This is in `notes`.

## Modeling

- One object per character. Several districts are separated by " / " in `region_name`, and in BK there are also two countries in `parent_region`.
- Previous cancellations of a sign that is still active today in individual old districts (apart from those mentioned by the KBA) are not recorded.

## Special cases

- SNH: active again since October 1st, 2026 (still expiring in the KBA list from April 16th, 2026).
- VIB: District of Mühldorf a.Inn added (issue documented since January 2nd, 2019, missing from the KBA list).
- MU (Munich district, since January 19, 2026) and MUC (City of Munich) are new abbreviations.
- BU, SPR, NRÜ: Return to the Hanover region announced for 2027, still `is_active: false`.

## Excluded

- Federal, state, police, military and diplomatic license plates (BD, BP, BW, BWL, BYL, BBL, HEL, LSA, LSN, MVL, NL, NRW, RPL, SAL, SH, THL, THW, X, Y, 0).
- ROH (Rotenburg in Hanover): completely exchanged in 1995.
- Plates before 1956 and GDR plates.
- "AG": empty entry in a Wikipedia list, without evidence.

## Gaps

- The latest KBA list (as of December 5th, 2026) was not available. The text from the issue dated April 16, 2026 was used; only section A was compared with the version dated December 5, 2026 (identical).
- Reintroduction and repeal data and "Derived from" data come from Wikipedia only.

## Sources

# Sources DE (retrieved 30.12.2026)

## Official

- KBA, "Motor vehicle license plates and expiring license plates in Germany", as of April 16, 2026: https://www.kba.de/SharedDocs/Downloads/DE/Presse/kfz_kennzeichenliste_faltblatt.pdf?__blob=publicationFile&v=24
- KBA, overview A to Z, as of December 5th, 2026 (only section A available): https://www.kba.de/DE/Service/Kennzeichen/kennzeichen_node.html
- Federal Gazette, DT and LE (search excerpt): https://www.bundesanzeiger.de/pub/publication/f3Kk9pI19sEw8ShV1dx/content/f3Kk9pI19sEw8ShV1dx/BAnz%20AT%2004.05.2026%20B3.pdf
- Rhein-Neckar district, SNH: https://www.rhein-neckar-kreis.de/altkennzeichen-snh-ist-zurueck
- Munich District, MU: https://www.landkreis-muenchen.de/artikel/start-fuer-mu-neues-kfz-kennzeichen-ab-januar/

## Wikipedia (en)

- https://de.wikipedia.org/wiki/Liste_der_Kfz-Kennzeichen_in_Deutschland
- https://de.wikipedia.org/wiki/Liste_aller_Kfz-Kennzeichen_der_Bundesrepublik_Deutschland
- https://de.wikipedia.org/wiki/Liste_der_deutschen_Kfz-Kennzeichen,_die_nicht_mehr_ausgegeben_werden
- https://de.wikipedia.org/wiki/G%C3%BCltigkeitsbeginn_der_deutschen_Kfz-Kennzeichen
- https://de.wikipedia.org/wiki/Kennzeichenliberalisierung

## Press

- VIB in the Mühldorf district: https://news.muehldorf-tv.de/Newsarchiv/news2019/201901/MT_G0119001.html
- BU, SPR, NRÜ: https://www.radio-hannover.de/hannover-news/springe-neustadt-burgdorf-gruenes-licht-fuer-altkennzeichen

## Codes

| Code | Position | Type | Region | Parent region | Active | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| A | prefix | letters | Stadt Augsburg / Landkreis Augsburg | Bayern | yes | Used by the city and district. |
| AA | prefix | letters | Ostalbkreis | Baden-Württemberg | yes | Derived from Aalen. |
| AB | prefix | letters | Stadt Aschaffenburg / Landkreis Aschaffenburg | Bayern | yes | Used by the city and district. |
| ABG | prefix | letters | Landkreis Altenburger Land | Thüringen | yes | Currently issued. |
| ABI | prefix | letters | Landkreis Anhalt-Bitterfeld | Sachsen-Anhalt | yes | Currently issued. |
| AC | prefix | letters | Städteregion Aachen | Nordrhein-Westfalen | yes | Currently issued. |
| AE | prefix | letters | Vogtlandkreis | Sachsen | yes | Derived from Auerbach. Reactivated former code (licence plate liberalisation), issued again since 09.11.2012. |
| AH | prefix | letters | Kreis Borken | Nordrhein-Westfalen | yes | Derived from Ahaus. Reactivated former code (licence plate liberalisation), issued again since 01.02.2013. |
| AIB | prefix | letters | Landkreis München / Landkreis Rosenheim | Bayern | yes | Derived from Bad Aibling. Reactivated former code (licence plate liberalisation), issued again since 10.07.2013. Used by several registration districts. |
| AIC | prefix | letters | Landkreis Aichach-Friedberg | Bayern | yes | Currently issued. |
| AK | prefix | letters | Landkreis Altenkirchen (Westerwald) | Rheinland-Pfalz | yes | Currently issued. |
| AL | prefix | letters | Landkreis Altena | Nordrhein-Westfalen | no | Discontinued (no longer issued since January 1, 1969); Processing: Märkischer Kreis registration authority. |
| ALF | prefix | letters | Landkreis Hildesheim | Niedersachsen | yes | Derived from Alfeld. Reactivated former code (licence plate liberalisation), issued again since 15.11.2012. |
| ALS | prefix | letters | Landkreis Alsfeld | Hessen | no | Discontinued (no longer issued since February 12, 1979); Processing: Vogelsbergkreis registration authority. |
| ALZ | prefix | letters | Landkreis Aschaffenburg | Bayern | yes | Derived from Alzenau. Reactivated former code (licence plate liberalisation), issued again since 11.07.2013. |
| AM | prefix | letters | Stadt Amberg | Bayern | yes | Being phased out for the former district (handled by: registration authority Amberg-Sulzbach). |
| AN | prefix | letters | Stadt Ansbach / Landkreis Ansbach | Bayern | yes | Used by the city and district. |
| ANA | prefix | letters | Erzgebirgskreis | Sachsen | yes | Derived from Annaberg. Reactivated former code (licence plate liberalisation), issued again since 09.11.2012. |
| ANG | prefix | letters | Landkreis Uckermark | Brandenburg | yes | Derived from Angermünde. Reactivated former code (licence plate liberalisation), issued again since 03.04.2014. |
| ANK | prefix | letters | Landkreis Vorpommern-Greifswald ohne die Stadt Greifswald | Mecklenburg-Vorpommern | yes | Derived from Anklam. Reactivated former code (licence plate liberalisation), issued again since 14.03.2013. |
| AÖ | prefix | letters | Landkreis Altötting | Bayern | yes | Currently issued. |
| AP | prefix | letters | Landkreis Weimarer Land | Thüringen | yes | Derived from Apolda. |
| APD | prefix | letters | Landkreis Weimarer Land | Thüringen | yes | Derived from Apolda. Reactivated former code (licence plate liberalisation), issued again since 29.11.2012. |
| AR | prefix | letters | Kreis Arnsberg | Nordrhein-Westfalen | no | Discontinued (no longer issued since January 1, 1975); Processing: Hochsauerlandkreis registration authority. |
| ARN | prefix | letters | Ilm-Kreis | Thüringen | yes | Derived from Arnstadt. Reactivated former code (licence plate liberalisation), issued again since 29.11.2012. |
| ART | prefix | letters | Kyffhäuserkreis | Thüringen | yes | Derived from Artern. Reactivated former code (licence plate liberalisation), issued again since 29.11.2012. |
| AS | prefix | letters | Landkreis Amberg-Sulzbach | Bayern | yes | Currently issued. |
| ASD | prefix | letters | Landkreis Aschendorf-Hümmling | Niedersachsen | no | Discontinued (no longer issued since April 5, 1978); Processing: Emsland registration authority. |
| ASL | prefix | letters | Salzlandkreis | Sachsen-Anhalt | yes | Derived from Aschersleben. Reactivated former code (licence plate liberalisation), issued again since 27.11.2012. |
| ASZ | prefix | letters | Erzgebirgskreis | Sachsen | yes | Derived from Aue, Schwarzenberg. Reactivated former code (licence plate liberalisation), issued again since 09.11.2012. |
| AT | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | yes | Derived from Altentreptow. Reactivated former code (licence plate liberalisation), issued again since 18.03.2013. |
| AU | prefix | letters | Erzgebirgskreis | Sachsen | yes | Derived from Aue. Reactivated former code (licence plate liberalisation), issued again since 09.11.2012. |
| AUR | prefix | letters | Landkreis Aurich | Niedersachsen | yes | Currently issued. |
| AW | prefix | letters | Landkreis Ahrweiler | Rheinland-Pfalz | yes | Currently issued. |
| AZ | prefix | letters | Landkreis Alzey-Worms | Rheinland-Pfalz | yes | Currently issued. |
| AZE | prefix | letters | Landkreis Anhalt-Bitterfeld | Sachsen-Anhalt | yes | Derived from Anhalt-Zerbst. Reactivated former code (licence plate liberalisation), issued again since 27.11.2012. |
| B | prefix | letters | Berlin | Berlin | yes | Currently issued. |
| BA | prefix | letters | Stadt Bamberg / Landkreis Bamberg | Bayern | yes | Used by the city and district. |
| BAD | prefix | letters | Stadt Baden-Baden | Baden-Württemberg | yes | Currently issued. |
| BAR | prefix | letters | Landkreis Barnim | Brandenburg | yes | Currently issued. |
| BB | prefix | letters | Landkreis Böblingen | Baden-Württemberg | yes | Currently issued. |
| BBG | prefix | letters | Salzlandkreis | Sachsen-Anhalt | yes | Derived from Bernburg. Reactivated former code (licence plate liberalisation), issued again since 27.11.2012. |
| BC | prefix | letters | Landkreis Biberach | Baden-Württemberg | yes | Currently issued. |
| BCH | prefix | letters | Neckar-Odenwald-Kreis | Baden-Württemberg | yes | Derived from Buchen. Reactivated former code (licence plate liberalisation), issued again since 25.02.2013. |
| BE | prefix | letters | Kreis Warendorf | Nordrhein-Westfalen | yes | Derived from Beckum. Reactivated former code (licence plate liberalisation), issued again since 22.04.2014. |
| BED | prefix | letters | Landkreis Mittelsachsen | Sachsen | yes | Derived from Brand-Erbisdorf. Reactivated former code (licence plate liberalisation), issued again since 09.11.2012. |
| BEI | prefix | letters | Landkreis Beilngries | Bayern | no | Discontinued (no longer issued since August 4, 1974); Processing: Eichstätt registration authority. |
| BEL | prefix | letters | Landkreis Potsdam-Mittelmark | Brandenburg | yes | Derived from Bad Belzig. Reactivated former code (licence plate liberalisation), issued again since 05.11.2025. |
| BER | prefix | letters | Landkreis Barnim | Brandenburg | yes | Derived from Bernau. Reactivated former code (licence plate liberalisation), issued again since 19.03.2013. |
| BF | prefix | letters | Kreis Steinfurt | Nordrhein-Westfalen | yes | Derived from Burgsteinfurt. Reactivated former code (licence plate liberalisation), issued again since 03.07.2013. |
| BGD | prefix | letters | Landkreis Berchtesgadener Land | Bayern | yes | Reactivated former code (licence plate liberalisation), issued again since 15.09.2016. |
| BGL | prefix | letters | Landkreis Berchtesgadener Land | Bayern | yes | Currently issued. |
| BH | prefix | letters | Ortenaukreis / Landkreis Rastatt | Baden-Württemberg | yes | Derived from Bühl. Reactivated former code (licence plate liberalisation), issued again since 09.12.2013. Used by several registration districts. |
| BI | prefix | letters | Stadt Bielefeld | Nordrhein-Westfalen | yes | Currently issued. |
| BID | prefix | letters | Landkreis Marburg-Biedenkopf | Hessen | yes | Reactivated former code (licence plate liberalisation), issued again since 02.01.2013. |
| BIN | prefix | letters | Landkreis Mainz-Bingen | Rheinland-Pfalz | yes | Reactivated former code (licence plate liberalisation), issued again since 15.11.2012. |
| BIR | prefix | letters | Landkreis Birkenfeld | Rheinland-Pfalz | yes | Currently issued. |
| BIT | prefix | letters | Eifelkreis Bitburg-Prüm | Rheinland-Pfalz | yes | Currently issued. |
| BIW | prefix | letters | Landkreis Bautzen | Sachsen | yes | Derived from Bischofswerda. Reactivated former code (licence plate liberalisation), issued again since 09.11.2012. |
| BK | prefix | letters | Rems-Murr-Kreis / Landkreis Schwäbisch Hall / Landkreis Börde | Baden-Württemberg / Sachsen-Anhalt | yes | Since October 1, 2007, sign of the Börde district; as the old license plate Backnang since December 2nd, 2013 again in the Rems-Murr district and since September 1st, 2018 also in the Schwäbisch Hall district. |
| BKS | prefix | letters | Landkreis Bernkastel-Wittlich | Rheinland-Pfalz | yes | Reactivated former code (licence plate liberalisation), issued again since 26.11.2012. |
| BL | prefix | letters | Zollernalbkreis | Baden-Württemberg | yes | Derived from Balingen. |
| BLB | prefix | letters | Kreis Siegen-Wittgenstein | Nordrhein-Westfalen | yes | Derived from Bad Berleburg. Reactivated former code (licence plate liberalisation), issued again since 13.11.2012. |
| BLK | prefix | letters | Burgenlandkreis | Sachsen-Anhalt | yes | Currently issued. |
| BM | prefix | letters | Rhein-Erft-Kreis | Nordrhein-Westfalen | yes | Derived from Bergheim. |
| BN | prefix | letters | Stadt Bonn | Nordrhein-Westfalen | yes | Currently issued. |
| BNA | prefix | letters | Landkreis Leipzig | Sachsen | yes | Derived from Borna. Reactivated former code (licence plate liberalisation), issued again since 09.11.2012. |
| BO | prefix | letters | Stadt Bochum | Nordrhein-Westfalen | yes | Currently issued. |
| BÖ | prefix | letters | Landkreis Börde | Sachsen-Anhalt | yes | Reactivated former code (licence plate liberalisation), issued again since 27.11.2012. |
| BOG | prefix | letters | Landkreis Straubing-Bogen | Bayern | yes | Reactivated former code (licence plate liberalisation), issued again since 02.07.2018. |
| BOH | prefix | letters | Kreis Borken | Nordrhein-Westfalen | yes | Derived from Bocholt. Reactivated former code (licence plate liberalisation), issued again since 01.02.2013. |
| BOR | prefix | letters | Kreis Borken | Nordrhein-Westfalen | yes | Currently issued. |
| BOT | prefix | letters | Stadt Bottrop | Nordrhein-Westfalen | yes | Currently issued. |
| BR | prefix | letters | Landkreis Karlsruhe | Baden-Württemberg | yes | Derived from Bruchsal. Reactivated former code (licence plate liberalisation), issued again since 03.02.2025. |
| BRA | prefix | letters | Landkreis Wesermarsch | Niedersachsen | yes | Derived from Brake. |
| BRB | prefix | letters | Stadt Brandenburg an der Havel | Brandenburg | yes | Being phased out for the former district (handled by: registration authority Potsdam-Mittelmark). |
| BRG | prefix | letters | Landkreis Jerichower Land | Sachsen-Anhalt | yes | Derived from Burg. Reactivated former code (licence plate liberalisation), issued again since 27.11.2012. |
| BRI | prefix | letters | Kreis Brilon | Nordrhein-Westfalen | no | Discontinued (no longer issued since January 1, 1975); Processing: Hochsauerlandkreis registration authority. |
| BRK | prefix | letters | Landkreis Bad Kissingen | Bayern | yes | Derived from Bad Brückenau. Reactivated former code (licence plate liberalisation), issued again since 10.07.2013. |
| BRL | prefix | letters | Landkreis Goslar | Niedersachsen | yes | Derived from Braunlage. Reactivated former code (licence plate liberalisation), issued again since 15.11.2012. |
| BRV | prefix | letters | Landkreis Rotenburg (Wümme) | Niedersachsen | yes | Derived from Bremervörde. Reactivated former code (licence plate liberalisation), issued again since 15.11.2012. |
| BS | prefix | letters | Stadt Braunschweig | Niedersachsen | yes | Currently issued. |
| BSB | prefix | letters | Landkreis Osnabrück | Niedersachsen | yes | Derived from Bersenbrück. Reactivated former code (licence plate liberalisation), issued again since 11.06.2018. |
| BSK | prefix | letters | Landkreis Oder-Spree | Brandenburg | yes | Derived from Beeskow. Reactivated former code (licence plate liberalisation), issued again since 01.09.2017. |
| BT | prefix | letters | Stadt Bayreuth / Landkreis Bayreuth | Bayern | yes | Used by the city and district. |
| BTF | prefix | letters | Landkreis Anhalt-Bitterfeld | Sachsen-Anhalt | yes | Reactivated former code (licence plate liberalisation), issued again since 27.11.2012. |
| BU | prefix | letters | Landkreis Burgdorf | Niedersachsen | no | Discontinued (no longer issued since March 1, 1974); Processing: Hannover region registration authority. Reintroduction in the Hanover region announced (expected in 2027), not yet issued. |
| BÜD | prefix | letters | Wetteraukreis | Hessen | yes | Derived from Büdingen. Reactivated former code (licence plate liberalisation), issued again since 02.01.2013. |
| BUL | prefix | letters | Landkreis Amberg-Sulzbach / Landkreis Schwandorf | Bayern | yes | Derived from Burglengenfeld. Reactivated former code (licence plate liberalisation), issued again since 10.07.2013. Used by several registration districts. |
| BÜR | prefix | letters | Kreis Paderborn | Nordrhein-Westfalen | yes | Derived from Büren. Reactivated former code (licence plate liberalisation), issued again since 24.11.2014. |
| BÜS | prefix | letters | Gemeinde Büsingen am Hochrhein | Baden-Württemberg | yes | Only the municipality of Büsingen am Hochrhein (German exclave in Switzerland). |
| BÜZ | prefix | letters | Landkreis Rostock | Mecklenburg-Vorpommern | yes | Derived from Bützow. Reactivated former code (licence plate liberalisation), issued again since 18.03.2013. |
| BZ | prefix | letters | Landkreis Bautzen | Sachsen | yes | Currently issued. |
| BZA | prefix | letters | Landkreis Bergzabern | Rheinland-Pfalz | no | Discontinued (no longer issued since June 7, 1969); Processing: Registration authority Südliche Weinstrasse. |
| C | prefix | letters | Stadt Chemnitz | Sachsen | yes | Being phased out for the former district (handled by: registration authority Zwickau). |
| CA | prefix | letters | Landkreis Oberspreewald-Lausitz | Brandenburg | yes | Derived from Calau. Reactivated former code (licence plate liberalisation), issued again since 15.03.2013. |
| CAS | prefix | letters | Kreis Recklinghausen | Nordrhein-Westfalen | yes | Derived from Castrop. Reactivated former code (licence plate liberalisation), issued again since 13.11.2012. |
| CB | prefix | letters | Stadt Cottbus | Brandenburg | yes | Being phased out for the former district (handled by: registration authority Spree-Neiße). |
| CE | prefix | letters | Landkreis Celle | Niedersachsen | yes | Currently issued. |
| CHA | prefix | letters | Landkreis Cham | Bayern | yes | Currently issued. |
| CLP | prefix | letters | Landkreis Cloppenburg | Niedersachsen | yes | Currently issued. |
| CLZ | prefix | letters | Landkreis Goslar | Niedersachsen | yes | Derived from Clausthal-Zellerfeld. Reactivated former code (licence plate liberalisation), issued again since 15.11.2012. |
| CO | prefix | letters | Stadt Coburg / Landkreis Coburg | Bayern | yes | Used by the city and district. Issued by the Coburg Registration Office Association. |
| COC | prefix | letters | Landkreis Cochem-Zell | Rheinland-Pfalz | yes | Currently issued. |
| COE | prefix | letters | Kreis Coesfeld | Nordrhein-Westfalen | yes | Currently issued. |
| CR | prefix | letters | Landkreis Schwäbisch Hall | Baden-Württemberg | yes | Derived from Crailsheim. Reactivated former code (licence plate liberalisation), issued again since 28.03.2014. |
| CUX | prefix | letters | Landkreis Cuxhaven | Niedersachsen | yes | Currently issued. |
| CW | prefix | letters | Landkreis Calw | Baden-Württemberg | yes | Currently issued. |
| D | prefix | letters | Stadt Düsseldorf | Nordrhein-Westfalen | yes | Currently issued. |
| DA | prefix | letters | Stadt Darmstadt / Landkreis Darmstadt-Dieburg | Hessen | yes | Used by the city and district. |
| DAH | prefix | letters | Landkreis Dachau | Bayern | yes | Currently issued. |
| DAN | prefix | letters | Landkreis Lüchow-Dannenberg | Niedersachsen | yes | Currently issued. |
| DAU | prefix | letters | Landkreis Vulkaneifel | Rheinland-Pfalz | yes | Derived from Daun. |
| DBR | prefix | letters | Landkreis Rostock | Mecklenburg-Vorpommern | yes | Derived from Doberan. Reactivated former code (licence plate liberalisation), issued again since 18.03.2013. |
| DD | prefix | letters | Stadt Dresden | Sachsen | yes | Also used by the Saxony police. |
| DE | prefix | letters | Stadt Dessau-Roßlau | Sachsen-Anhalt | yes | Currently issued. |
| DEG | prefix | letters | Landkreis Deggendorf | Bayern | yes | Currently issued. |
| DEL | prefix | letters | Stadt Delmenhorst | Niedersachsen | yes | Currently issued. |
| DGF | prefix | letters | Landkreis Dingolfing-Landau | Bayern | yes | Currently issued. |
| DH | prefix | letters | Landkreis Diepholz | Niedersachsen | yes | Currently issued. |
| DI | prefix | letters | Landkreis Darmstadt-Dieburg | Hessen | yes | Reactivated former code (licence plate liberalisation), issued again since 02.01.2013. |
| DIL | prefix | letters | Lahn-Dill-Kreis | Hessen | yes | Derived from Dillenburg. Reactivated former code (licence plate liberalisation), issued again since 02.05.2014. |
| DIN | prefix | letters | Kreis Wesel | Nordrhein-Westfalen | yes | Derived from Dinslaken. Reactivated former code (licence plate liberalisation), issued again since 03.12.2012. |
| DIZ | prefix | letters | Rhein-Lahn-Kreis | Rheinland-Pfalz | yes | Derived from Diez. Reactivated former code (licence plate liberalisation), issued again since 08.07.2013. |
| DKB | prefix | letters | Landkreis Ansbach | Bayern | yes | Derived from Dinkelsbühl. Reactivated former code (licence plate liberalisation), issued again since 10.07.2013. |
| DL | prefix | letters | Landkreis Mittelsachsen | Sachsen | yes | Derived from Döbeln. Reactivated former code (licence plate liberalisation), issued again since 09.11.2012. |
| DLG | prefix | letters | Landkreis Dillingen an der Donau | Bayern | yes | Currently issued. |
| DM | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | yes | Derived from Demmin. Eligible as part of license plate liberalization since July 22, 2013. |
| DN | prefix | letters | Kreis Düren | Nordrhein-Westfalen | yes | Currently issued. |
| DO | prefix | letters | Stadt Dortmund | Nordrhein-Westfalen | yes | Currently issued. |
| DON | prefix | letters | Landkreis Donau-Ries | Bayern | yes | Derived from Donauwörth. |
| DS | prefix | letters | Schwarzwald-Baar-Kreis | Baden-Württemberg | yes | Derived from Donaueschingen. Reactivated former code (licence plate liberalisation), issued again since 16.09.2024. |
| DT | prefix | letters | Kreis Lippe | Nordrhein-Westfalen | yes | Derived from Detmold. Reactivated former code (licence plate liberalisation), issued again since 25.04.2026. |
| DU | prefix | letters | Stadt Duisburg | Nordrhein-Westfalen | yes | Currently issued. |
| DUD | prefix | letters | Landkreis Göttingen ohne die Stadt Göttingen | Niedersachsen | yes | Derived from Duderstadt. Reactivated former code (licence plate liberalisation), issued again since 15.11.2012. |
| DÜW | prefix | letters | Landkreis Bad Dürkheim | Rheinland-Pfalz | yes | Currently issued. |
| DW | prefix | letters | Landkreis Sächsische Schweiz-Osterzgebirge | Sachsen | yes | Derived from Dippoldiswalde. Reactivated former code (licence plate liberalisation), issued again since 12.11.2012. |
| DZ | prefix | letters | Landkreis Nordsachsen | Sachsen | yes | Derived from Delitzsch. Reactivated former code (licence plate liberalisation), issued again since 09.11.2012. |
| E | prefix | letters | Stadt Essen | Nordrhein-Westfalen | yes | Currently issued. |
| EA | prefix | letters | Wartburgkreis | Thüringen | yes | Derived from Eisenach. Eligible as part of license plate liberalization since July 1st, 2021. |
| EB | prefix | letters | Landkreis Nordsachsen | Sachsen | yes | Derived from Eilenburg. Reactivated former code (licence plate liberalisation), issued again since 09.11.2012. |
| EBE | prefix | letters | Landkreis Ebersberg | Bayern | yes | Currently issued. |
| EBN | prefix | letters | Landkreis Haßberge | Bayern | yes | Derived from Ebern. Reactivated former code (licence plate liberalisation), issued again since 01.04.2014. |
| EBS | prefix | letters | Landkreis Bayreuth / Landkreis Forchheim / Landkreis Kulmbach | Bayern | yes | Derived from Ebermannstadt. Reactivated former code (licence plate liberalisation), issued again since 10.07.2013. Used by several registration districts. |
| ECK | prefix | letters | Kreis Rendsburg-Eckernförde | Schleswig-Holstein | yes | Reactivated former code (licence plate liberalisation), issued again since 15.11.2012. |
| ED | prefix | letters | Landkreis Erding | Bayern | yes | Currently issued. |
| EE | prefix | letters | Landkreis Elbe-Elster | Brandenburg | yes | Currently issued. |
| EF | prefix | letters | Stadt Erfurt | Thüringen | yes | Being phased out for the former district (handled by: registration authority Sömmerda). |
| EG | prefix | letters | Landkreis Rottal-Inn | Bayern | yes | Derived from Eggenfelden. Reactivated former code (licence plate liberalisation), issued again since 10.07.2013. |
| EH | prefix | letters | Landkreis Oder-Spree | Brandenburg | yes | Derived from Eisenhüttenstadt. Reactivated former code (licence plate liberalisation), issued again since 01.09.2017. |
| EHI | prefix | letters | Landkreis Ehingen | Baden-Württemberg | no | Discontinued (no longer issued since January 1, 1973); Processing: Registration authority Alb-Donau-Kreis. |
| EI | prefix | letters | Landkreis Eichstätt | Bayern | yes | Currently issued. |
| EIC | prefix | letters | Landkreis Eichsfeld | Thüringen | yes | Currently issued. |
| EIH | prefix | letters | Stadt Eichstätt / Landkreis Eichstätt | Bayern | no | Discontinued (no longer issued since February 12, 1979); Processing: Eichstätt registration authority. |
| EIL | prefix | letters | Landkreis Mansfeld-Südharz | Sachsen-Anhalt | yes | Derived from Eisleben. Reactivated former code (licence plate liberalisation), issued again since 27.11.2012. |
| EIN | prefix | letters | Landkreis Northeim | Niedersachsen | yes | Derived from Einbeck. Reactivated former code (licence plate liberalisation), issued again since 15.11.2012. |
| EIS | prefix | letters | Saale-Holzland-Kreis | Thüringen | yes | Derived from Eisenberg. Reactivated former code (licence plate liberalisation), issued again since 29.11.2012. |
| EL | prefix | letters | Landkreis Emsland | Niedersachsen | yes | Currently issued. |
| EM | prefix | letters | Landkreis Emmendingen | Baden-Württemberg | yes | Currently issued. |
| EMD | prefix | letters | Stadt Emden | Niedersachsen | yes | Currently issued. |
| EMS | prefix | letters | Rhein-Lahn-Kreis | Rheinland-Pfalz | yes | Derived from Bad Ems. |
| EN | prefix | letters | Ennepe-Ruhr-Kreis | Nordrhein-Westfalen | yes | Currently issued. |
| ER | prefix | letters | Stadt Erlangen | Bayern | yes | Being phased out for the former district (handled by: registration authority Erlangen-Höchstadt). |
| ERB | prefix | letters | Odenwaldkreis | Hessen | yes | Derived from Erbach. |
| ERH | prefix | letters | Landkreis Erlangen-Höchstadt | Bayern | yes | Currently issued. |
| ERK | prefix | letters | Kreis Heinsberg | Nordrhein-Westfalen | yes | Derived from Erkelenz. Reactivated former code (licence plate liberalisation), issued again since 02.09.2013. |
| ERZ | prefix | letters | Erzgebirgskreis | Sachsen | yes | Derived from Erzgebirge. |
| ES | prefix | letters | Landkreis Esslingen | Baden-Württemberg | yes | Currently issued. |
| ESA | prefix | letters | Landkreis Eisenach | Thüringen | no | Discontinued (no longer issued since February 1, 1995); Processing: Wartburgkreis registration authority. |
| ESB | prefix | letters | Landkreis Amberg-Sulzbach / Landkreis Bayreuth / Landkreis Neustadt an der Waldnaab / Landkreis Nürnberger Land | Bayern | yes | Derived from Eschenbach. Reactivated former code (licence plate liberalisation), issued again since 10.07.2013. Used by several registration districts. |
| ESW | prefix | letters | Werra-Meißner-Kreis | Hessen | yes | Derived from Eschwege. |
| EU | prefix | letters | Kreis Euskirchen | Nordrhein-Westfalen | yes | Currently issued. |
| EUT | prefix | letters | Kreis Eutin | Schleswig-Holstein | no | Discontinued (no longer issued since April 26, 1970); Processing: Ostholstein registration authority. |
| EW | prefix | letters | Landkreis Barnim | Brandenburg | yes | Derived from Eberswalde. Reactivated former code (licence plate liberalisation), issued again since 19.03.2013. |
| F | prefix | letters | Stadt Frankfurt am Main | Hessen | yes | Currently issued. |
| FAL | prefix | letters | Landkreis Fallingbostel / Landkreis Soltau-Fallingbostel | Niedersachsen | no | Discontinued (no longer issued since January 15, 1981); Processing: Heidekreis registration authority. |
| FB | prefix | letters | Wetteraukreis | Hessen | yes | Derived from Friedberg. |
| FD | prefix | letters | Landkreis Fulda | Hessen | yes | Currently issued. |
| FDB | prefix | letters | Landkreis Aichach-Friedberg | Bayern | yes | Reactivated former code (licence plate liberalisation), issued again since 11.07.2013. |
| FDS | prefix | letters | Landkreis Freudenstadt | Baden-Württemberg | yes | Currently issued. |
| FEU | prefix | letters | Landkreis Ansbach | Bayern | yes | Derived from Feuchtwangen. Reactivated former code (licence plate liberalisation), issued again since 10.07.2013. |
| FF | prefix | letters | Stadt Frankfurt (Oder) | Brandenburg | yes | Currently issued. |
| FFB | prefix | letters | Landkreis Fürstenfeldbruck | Bayern | yes | Currently issued. |
| FG | prefix | letters | Landkreis Mittelsachsen | Sachsen | yes | Derived from Freiberg. |
| FH | prefix | letters | Main-Taunus-Kreis | Hessen | no | Discontinued (no longer issued since January 15, 1980); Processing: Registration authority Main-Taunus-Kreis. |
| FI | prefix | letters | Landkreis Elbe-Elster | Brandenburg | yes | Derived from Finsterwalde. Reactivated former code (licence plate liberalisation), issued again since 02.04.2013. |
| FKB | prefix | letters | Landkreis Waldeck-Frankenberg | Hessen | yes | Reactivated former code (licence plate liberalisation), issued again since 04.11.2013. |
| FL | prefix | letters | Stadt Flensburg | Schleswig-Holstein | yes | Currently issued. |
| FLÖ | prefix | letters | Landkreis Mittelsachsen | Sachsen | yes | Derived from Flöha. Reactivated former code (licence plate liberalisation), issued again since 09.11.2012. |
| FN | prefix | letters | Bodenseekreis | Baden-Württemberg | yes | Derived from Friedrichshafen. |
| FO | prefix | letters | Landkreis Forchheim | Bayern | yes | Currently issued. |
| FOR | prefix | letters | Landkreis Spree-Neiße | Brandenburg | yes | Derived from Forst. Reactivated former code (licence plate liberalisation), issued again since 19.03.2013. |
| FR | prefix | letters | Stadt Freiburg im Breisgau / Landkreis Breisgau-Hochschwarzwald | Baden-Württemberg | yes | Used by the city and district. |
| FRG | prefix | letters | Landkreis Freyung-Grafenau | Bayern | yes | Currently issued. |
| FRI | prefix | letters | Landkreis Friesland | Niedersachsen | yes | Currently issued. |
| FRW | prefix | letters | Landkreis Märkisch-Oderland | Brandenburg | yes | Derived from Bad Freienwalde. Reactivated former code (licence plate liberalisation), issued again since 18.03.2013. |
| FS | prefix | letters | Landkreis Freising | Bayern | yes | Currently issued. |
| FT | prefix | letters | Stadt Frankenthal (Pfalz) | Rheinland-Pfalz | yes | Expiring for the former district (processing: registration authorities Bad Dürkheim and Rhein-Pfalz-Kreis). |
| FTL | prefix | letters | Landkreis Sächsische Schweiz-Osterzgebirge | Sachsen | yes | Derived from Freital. Reactivated former code (licence plate liberalisation), issued again since 12.11.2012. |
| FÜ | prefix | letters | Stadt Fürth / Landkreis Fürth | Bayern | yes | Used by the city and district. |
| FÜS | prefix | letters | Landkreis Ostallgäu | Bayern | yes | Derived from Füssen. Reactivated former code (licence plate liberalisation), issued again since 10.07.2013. |
| FW | prefix | letters | Landkreis Oder-Spree | Brandenburg | yes | Derived from Fürstenwalde. Reactivated former code (licence plate liberalisation), issued again since 01.09.2017. |
| FZ | prefix | letters | Schwalm-Eder-Kreis | Hessen | yes | Derived from Fritzlar. Reactivated former code (licence plate liberalisation), issued again since 16.03.2015. |
| G | prefix | letters | Stadt Gera | Thüringen | yes | Being phased out for the former district (handled by: registration authority Greiz). |
| GA | prefix | letters | Altmarkkreis Salzwedel | Sachsen-Anhalt | yes | Derived from Gardelegen. Reactivated former code (licence plate liberalisation), issued again since 27.11.2012. |
| GAN | prefix | letters | Landkreis Northeim | Niedersachsen | yes | Derived from Gandersheim. Reactivated former code (licence plate liberalisation), issued again since 15.11.2012. |
| GAP | prefix | letters | Landkreis Garmisch-Partenkirchen | Bayern | yes | Currently issued. |
| GC | prefix | letters | Landkreis Zwickau | Sachsen | yes | Derived from Glauchau. Reactivated former code (licence plate liberalisation), issued again since 09.11.2012. |
| GD | prefix | letters | Ostalbkreis | Baden-Württemberg | yes | Derived from Gmünd. Reactivated former code (licence plate liberalisation), issued again since 25.02.2013. |
| GDB | prefix | letters | Landkreis Nordwestmecklenburg ohne die Stadt Wismar | Mecklenburg-Vorpommern | yes | Derived from Gadebusch. Reactivated former code (licence plate liberalisation), issued again since 02.04.2013. |
| GE | prefix | letters | Stadt Gelsenkirchen | Nordrhein-Westfalen | yes | Currently issued. |
| GEL | prefix | letters | Kreis Kleve | Nordrhein-Westfalen | yes | Derived from Geldern. Reactivated former code (licence plate liberalisation), issued again since 10.06.2014. |
| GEM | prefix | letters | Landkreis Gemünden am Main | Bayern | no | Discontinued (no longer issued since August 4, 1974); Processing: Main-Spessart registration authority. |
| GEO | prefix | letters | Landkreis Haßberge / Landkreis Schweinfurt | Bayern | yes | Derived from Gerolzhofen. Reactivated former code (licence plate liberalisation), issued again since 10.07.2013. Used by several registration districts. |
| GER | prefix | letters | Landkreis Germersheim | Rheinland-Pfalz | yes | Currently issued. |
| GF | prefix | letters | Landkreis Gifhorn | Niedersachsen | yes | Currently issued. |
| GG | prefix | letters | Kreis Groß-Gerau | Hessen | yes | Currently issued. |
| GHA | prefix | letters | Landkreis Leipzig | Sachsen | yes | Derived from Geithain. Reactivated former code (licence plate liberalisation), issued again since 09.11.2012. |
| GHC | prefix | letters | Landkreis Wittenberg | Sachsen-Anhalt | yes | Derived from Gräfenhainichen. Reactivated former code (licence plate liberalisation), issued again since 27.11.2012. |
| GI | prefix | letters | Landkreis Gießen | Hessen | yes | Currently issued. |
| GK | prefix | letters | Kreis Heinsberg | Nordrhein-Westfalen | yes | Derived from Geilenkirchen. Reactivated former code (licence plate liberalisation), issued again since 02.09.2013. |
| GL | prefix | letters | Rheinisch-Bergischer Kreis | Nordrhein-Westfalen | yes | Derived from Gladbach. |
| GLA | prefix | letters | Kreis Recklinghausen | Nordrhein-Westfalen | yes | Derived from Gladbeck. Reactivated former code (licence plate liberalisation), issued again since 13.11.2012. |
| GM | prefix | letters | Oberbergischer Kreis | Nordrhein-Westfalen | yes | Derived from Gummersbach. |
| GMN | prefix | letters | Landkreis Vorpommern-Rügen ohne die Stadt Stralsund | Mecklenburg-Vorpommern | yes | Derived from Grimmen. Reactivated former code (licence plate liberalisation), issued again since 15.03.2013. |
| GN | prefix | letters | Main-Kinzig-Kreis | Hessen | yes | Derived from Gelnhausen. Reactivated former code (licence plate liberalisation), issued again since 02.01.2013. |
| GNT | prefix | letters | Landkreis Jerichower Land | Sachsen-Anhalt | yes | Derived from Genthin. Reactivated former code (licence plate liberalisation), issued again since 27.11.2012. |
| GÖ | prefix | letters | Landkreis Göttingen | Niedersachsen | yes | Applies to the city and district of Göttingen. |
| GOA | prefix | letters | Rhein-Hunsrück-Kreis | Rheinland-Pfalz | yes | Derived from Sankt Goar. Reactivated former code (licence plate liberalisation), issued again since 15.11.2012. |
| GOH | prefix | letters | Rhein-Lahn-Kreis | Rheinland-Pfalz | yes | Derived from Sankt Goarshausen. Reactivated former code (licence plate liberalisation), issued again since 08.07.2013. |
| GP | prefix | letters | Landkreis Göppingen | Baden-Württemberg | yes | Currently issued. |
| GR | prefix | letters | Landkreis Görlitz | Sachsen | yes | Currently issued. |
| GRA | prefix | letters | Landkreis Freyung-Grafenau | Bayern | yes | Reactivated former code (licence plate liberalisation), issued again since 10.07.2013. |
| GRH | prefix | letters | Landkreis Meißen | Sachsen | yes | Derived from Großenhain. Reactivated former code (licence plate liberalisation), issued again since 09.11.2012. |
| GRI | prefix | letters | Landkreis Rottal-Inn | Bayern | yes | Derived from Griesbach. Reactivated former code (licence plate liberalisation), issued again since 10.07.2013. |
| GRM | prefix | letters | Landkreis Leipzig | Sachsen | yes | Derived from Grimma. Reactivated former code (licence plate liberalisation), issued again since 09.11.2012. |
| GRS | prefix | letters | Landkreis Gransee | Brandenburg | no | Discontinued (no longer issued since January 1, 1994); Processing: Oberhavel registration authority. |
| GRZ | prefix | letters | Landkreis Greiz | Thüringen | yes | Currently issued. |
| GS | prefix | letters | Landkreis Goslar | Niedersachsen | yes | Currently issued. |
| GT | prefix | letters | Kreis Gütersloh | Nordrhein-Westfalen | yes | Currently issued. |
| GTH | prefix | letters | Landkreis Gotha | Thüringen | yes | Currently issued. |
| GÜ | prefix | letters | Landkreis Rostock | Mecklenburg-Vorpommern | yes | Derived from Güstrow. Reactivated former code (licence plate liberalisation), issued again since 18.03.2013. |
| GUB | prefix | letters | Landkreis Spree-Neiße | Brandenburg | yes | Derived from Guben. Reactivated former code (licence plate liberalisation), issued again since 19.03.2013. |
| GUN | prefix | letters | Landkreis Weißenburg-Gunzenhausen | Bayern | yes | Reactivated former code (licence plate liberalisation), issued again since 10.07.2013. |
| GV | prefix | letters | Rhein-Kreis Neuss | Nordrhein-Westfalen | yes | Derived from Grevenbroich. Reactivated former code (licence plate liberalisation), issued again since 19.08.2015. |
| GVM | prefix | letters | Landkreis Nordwestmecklenburg ohne die Stadt Wismar | Mecklenburg-Vorpommern | yes | Derived from Grevesmühlen. Reactivated former code (licence plate liberalisation), issued again since 02.04.2013. |
| GW | prefix | letters | Landkreis Vorpommern-Greifswald ohne die Stadt Greifswald | Mecklenburg-Vorpommern | yes | Reactivated former code (licence plate liberalisation), issued again since 14.03.2013. |
| GZ | prefix | letters | Landkreis Günzburg | Bayern | yes | Currently issued. |
| H | prefix | letters | Region Hannover | Niedersachsen | yes | Currently issued. |
| HA | prefix | letters | Stadt Hagen | Nordrhein-Westfalen | yes | Currently issued. |
| HAB | prefix | letters | Landkreis Bad Kissingen | Bayern | yes | Derived from Hammelburg. Reactivated former code (licence plate liberalisation), issued again since 10.07.2013. |
| HAL | prefix | letters | Stadt Halle (Saale) | Sachsen-Anhalt | yes | Currently issued. |
| HAM | prefix | letters | Stadt Hamm | Nordrhein-Westfalen | yes | Currently issued. |
| HAS | prefix | letters | Landkreis Haßberge | Bayern | yes | Derived from Haßfurt. |
| HB | prefix | letters | Stadt Bremen / Stadt Bremerhaven | Bremen | yes | Derived from Hanseatic City of Bremen. Used by multiple licensing districts. Bremerhaven uses its own number range. |
| HBN | prefix | letters | Landkreis Hildburghausen | Thüringen | yes | Currently issued. |
| HBS | prefix | letters | Landkreis Harz | Sachsen-Anhalt | yes | Derived from Halberstadt. Reactivated former code (licence plate liberalisation), issued again since 27.11.2012. |
| HC | prefix | letters | Landkreis Mittelsachsen | Sachsen | yes | Derived from Hainichen. Reactivated former code (licence plate liberalisation), issued again since 09.11.2012. |
| HCH | prefix | letters | Landkreis Freudenstadt / Zollernalbkreis | Baden-Württemberg | yes | Derived from Hechingen. Reactivated former code (licence plate liberalisation), issued again since 25.02.2013. Used by several registration districts. |
| HD | prefix | letters | Stadt Heidelberg / Rhein-Neckar-Kreis | Baden-Württemberg | yes | Used by the city and district. |
| HDH | prefix | letters | Landkreis Heidenheim | Baden-Württemberg | yes | Currently issued. |
| HDL | prefix | letters | Landkreis Börde | Sachsen-Anhalt | yes | Derived from Haldensleben. Reactivated former code (licence plate liberalisation), issued again since 27.11.2012. |
| HE | prefix | letters | Landkreis Helmstedt | Niedersachsen | yes | Currently issued. |
| HEB | prefix | letters | Landkreis Nürnberger Land | Bayern | yes | Derived from Hersbruck. Reactivated former code (licence plate liberalisation), issued again since 15.07.2013. |
| HEF | prefix | letters | Landkreis Hersfeld-Rotenburg | Hessen | yes | Currently issued. |
| HEI | prefix | letters | Kreis Dithmarschen | Schleswig-Holstein | yes | Derived from Heide. |
| HER | prefix | letters | Stadt Herne | Nordrhein-Westfalen | yes | Currently issued. |
| HET | prefix | letters | Landkreis Mansfeld-Südharz | Sachsen-Anhalt | yes | Derived from Hettstedt. Reactivated former code (licence plate liberalisation), issued again since 27.11.2012. |
| HF | prefix | letters | Kreis Herford | Nordrhein-Westfalen | yes | Currently issued. |
| HG | prefix | letters | Hochtaunuskreis | Hessen | yes | Derived from Bad Homburg. |
| HGN | prefix | letters | Landkreis Ludwigslust-Parchim | Mecklenburg-Vorpommern | yes | Derived from Hagenow. Reactivated former code (licence plate liberalisation), issued again since 01.08.2013. |
| HGW | prefix | letters | Stadt Greifswald | Mecklenburg-Vorpommern | yes | Derived from Hansestadt Greifswald. |
| HH | prefix | letters | Freie und Hansestadt Hamburg | Hamburg | yes | Currently issued. |
| HHM | prefix | letters | Burgenlandkreis | Sachsen-Anhalt | yes | Derived from Hohenmölsen. Reactivated former code (licence plate liberalisation), issued again since 27.11.2012. |
| HI | prefix | letters | Landkreis Hildesheim | Niedersachsen | yes | Currently issued. |
| HIG | prefix | letters | Landkreis Eichsfeld | Thüringen | yes | Derived from Heiligenstadt. Reactivated former code (licence plate liberalisation), issued again since 29.11.2012. |
| HIP | prefix | letters | Landkreis Roth | Bayern | yes | Derived from Hilpoltstein. Reactivated former code (licence plate liberalisation), issued again since 11.07.2013. |
| HK | prefix | letters | Landkreis Heidekreis | Niedersachsen | yes | Currently issued. |
| HL | prefix | letters | Stadt Lübeck | Schleswig-Holstein | yes | Derived from Hansestadt Lübeck. |
| HM | prefix | letters | Landkreis Hameln-Pyrmont | Niedersachsen | yes | Currently issued. |
| HMÜ | prefix | letters | Landkreis Göttingen ohne die Stadt Göttingen | Niedersachsen | yes | Derived from Hann. Münden. Reactivated old license plate (license plate liberalization), issued again since November 15, 2012. |
| HN | prefix | letters | Stadt Heilbronn / Landkreis Heilbronn | Baden-Württemberg | yes | Used by the city and district. |
| HO | prefix | letters | Stadt Hof / Landkreis Hof | Bayern | yes | Used by the city and district. |
| HOG | prefix | letters | Landkreis Kassel | Hessen | yes | Derived from Hofgeismar. Reactivated former code (licence plate liberalisation), issued again since 02.01.2013. |
| HOH | prefix | letters | Landkreis Haßberge | Bayern | yes | Derived from Hofheim. Reactivated former code (licence plate liberalisation), issued again since 01.04.2014. |
| HOL | prefix | letters | Landkreis Holzminden | Niedersachsen | yes | Currently issued. |
| HOM | prefix | letters | Saarpfalz-Kreis ohne die Stadt St. Ingbert | Saarland | yes | Derived from Homburg. |
| HOR | prefix | letters | Landkreis Freudenstadt | Baden-Württemberg | yes | Derived from Horb. Reactivated former code (licence plate liberalisation), issued again since 02.12.2013. |
| HÖS | prefix | letters | Landkreis Erlangen-Höchstadt | Bayern | yes | Reactivated former code (licence plate liberalisation), issued again since 02.02.2015. |
| HOT | prefix | letters | Landkreis Zwickau | Sachsen | yes | Derived from Hohenstein. Reactivated former code (licence plate liberalisation), issued again since 09.11.2012. |
| HP | prefix | letters | Landkreis Bergstraße | Hessen | yes | Derived from Heppenheim. |
| HR | prefix | letters | Schwalm-Eder-Kreis | Hessen | yes | Derived from Homberg. |
| HRO | prefix | letters | Stadt Rostock | Mecklenburg-Vorpommern | yes | Derived from Hansestadt Rostock. |
| HS | prefix | letters | Kreis Heinsberg | Nordrhein-Westfalen | yes | Currently issued. |
| HSK | prefix | letters | Hochsauerlandkreis | Nordrhein-Westfalen | yes | Currently issued. |
| HST | prefix | letters | Stadt Stralsund | Mecklenburg-Vorpommern | yes | Derived from Hansestadt Stralsund. Being phased out for the former district (handled by: registration authority Vorpommern-Rügen). |
| HU | prefix | letters | Stadt Hanau / Main-Kinzig-Kreis | Hessen | yes | Used by the city and district. Hanau has been independent since January 1, 2026. |
| HÜN | prefix | letters | Landkreis Hünfeld | Hessen | no | Discontinued (no longer issued since August 1, 1972); Processing: Fulda registration authority. |
| HUS | prefix | letters | Kreis Husum | Schleswig-Holstein | no | Discontinued (no longer issued since April 26, 1970); Processing: North Frisia registration authority. |
| HV | prefix | letters | Landkreis Stendal | Sachsen-Anhalt | yes | Derived from Havelberg. Reactivated former code (licence plate liberalisation), issued again since 27.11.2012. |
| HVL | prefix | letters | Landkreis Havelland | Brandenburg | yes | Currently issued. |
| HW | prefix | letters | Kreis Halle (Westfalen) | Nordrhein-Westfalen | no | Discontinued (no longer issued since January 1, 1973); Processing: Gütersloh registration authority. |
| HWI | prefix | letters | Stadt Wismar | Mecklenburg-Vorpommern | yes | Derived from Hansestadt Wismar. |
| HX | prefix | letters | Kreis Höxter | Nordrhein-Westfalen | yes | Currently issued. |
| HY | prefix | letters | Landkreis Bautzen | Sachsen | yes | Derived from Hoyerswerda. Reactivated former code (licence plate liberalisation), issued again since 09.11.2012. |
| HZ | prefix | letters | Landkreis Harz | Sachsen-Anhalt | yes | In addition, it is being phased out for the former Herzberg district (processing: Elbe-Elster). |
| IGB | prefix | letters | Stadt St. Ingbert | Saarland | yes | Currently issued. |
| IK | prefix | letters | Ilm-Kreis | Thüringen | yes | Currently issued. |
| IL | prefix | letters | Ilm-Kreis | Thüringen | yes | Derived from Ilmenau. Reactivated former code (licence plate liberalisation), issued again since 29.11.2012. |
| ILL | prefix | letters | Landkreis Neu-Ulm | Bayern | yes | Derived from Illertissen. Reactivated former code (licence plate liberalisation), issued again since 10.07.2013. |
| IN | prefix | letters | Stadt Ingolstadt | Bayern | yes | Being phased out for the former district (handled by: registration authority Eichstätt). |
| IS | prefix | letters | Stadt Iserlohn / Kreis Iserlohn | Nordrhein-Westfalen | no | Discontinued (no longer issued since January 1, 1975); Processing: Märkischer Kreis registration authority. |
| IZ | prefix | letters | Kreis Steinburg | Schleswig-Holstein | yes | Derived from Itzehoe. |
| J | prefix | letters | Stadt Jena | Thüringen | yes | Being phased out for the former district (handled by: registration authority Saale-Holzland-Kreis). |
| JB | prefix | letters | Landkreis Teltow-Fläming | Brandenburg | yes | Derived from Jüterbog. Reactivated former code (licence plate liberalisation), issued again since 03.03.2025. |
| JE | prefix | letters | Landkreis Wittenberg | Sachsen-Anhalt | yes | Derived from Jessen. Reactivated former code (licence plate liberalisation), issued again since 27.11.2012. |
| JEV | prefix | letters | Landkreis Friesland (Jever) | Niedersachsen | no | Discontinued (no longer issued since April 5, 1978); Processing: Friesland registration authority. |
| JL | prefix | letters | Landkreis Jerichower Land | Sachsen-Anhalt | yes | Currently issued. |
| JÜL | prefix | letters | Kreis Düren | Nordrhein-Westfalen | yes | Derived from Jülich. Reactivated former code (licence plate liberalisation), issued again since 17.11.2012. |
| K | prefix | letters | Stadt Köln | Nordrhein-Westfalen | yes | Currently issued. |
| KA | prefix | letters | Stadt Karlsruhe / Landkreis Karlsruhe | Baden-Württemberg | yes | Used by the city and district. |
| KAR | prefix | letters | Landkreis Karlstadt / Landkreis Main-Spessart | Bayern | no | Discontinued (no longer issued since February 12, 1979); Processing: Main-Spessart registration authority. |
| KB | prefix | letters | Landkreis Waldeck-Frankenberg | Hessen | yes | Derived from Korbach. |
| KC | prefix | letters | Landkreis Kronach | Bayern | yes | Currently issued. |
| KE | prefix | letters | Stadt Kempten (Allgäu) | Bayern | yes | Being phased out for the former district (handled by: registration authority Oberallgäu). |
| KEH | prefix | letters | Landkreis Kelheim | Bayern | yes | Currently issued. |
| KEL | prefix | letters | Ortenaukreis | Baden-Württemberg | yes | Derived from Kehl. Reactivated former code (licence plate liberalisation), issued again since 31.03.2014. |
| KEM | prefix | letters | Landkreis Bayreuth / Landkreis Tirschenreuth | Bayern | yes | Derived from Kemnath. Reactivated former code (licence plate liberalisation), issued again since 10.07.2013. Used by several registration districts. |
| KF | prefix | letters | Stadt Kaufbeuren | Bayern | yes | Being phased out for the former district (handled by: registration authority Ostallgäu). |
| KG | prefix | letters | Landkreis Bad Kissingen | Bayern | yes | Currently issued. |
| KH | prefix | letters | Landkreis Bad Kreuznach | Rheinland-Pfalz | yes | Currently issued. |
| KI | prefix | letters | Stadt Kiel | Schleswig-Holstein | yes | Currently issued. |
| KIB | prefix | letters | Donnersbergkreis | Rheinland-Pfalz | yes | Derived from Kirchheimbolanden. |
| KK | prefix | letters | Kreis Viersen | Nordrhein-Westfalen | yes | Derived from Kempen, Krefeld. Reactivated former code (licence plate liberalisation), issued again since 02.03.2015. |
| KL | prefix | letters | Stadt Kaiserslautern / Landkreis Kaiserslautern | Rheinland-Pfalz | yes | Used by the city and district. |
| KLE | prefix | letters | Kreis Kleve | Nordrhein-Westfalen | yes | Currently issued. |
| KLZ | prefix | letters | Altmarkkreis Salzwedel | Sachsen-Anhalt | yes | Derived from Klötze. Reactivated former code (licence plate liberalisation), issued again since 27.11.2012. |
| KM | prefix | letters | Landkreis Bautzen | Sachsen | yes | Derived from Kamenz. Reactivated former code (licence plate liberalisation), issued again since 09.11.2012. |
| KN | prefix | letters | Landkreis Konstanz ohne die Gemeinde Büsingen am Hochrhein | Baden-Württemberg | yes | Currently issued. |
| KO | prefix | letters | Stadt Koblenz | Rheinland-Pfalz | yes | Being phased out for the former district (handled by: registration authority Mayen-Koblenz). |
| KÖN | prefix | letters | Landkreis Rhön-Grabfeld | Bayern | yes | Derived from Bad Königshofen. Reactivated former code (licence plate liberalisation), issued again since 10.07.2013. |
| KÖT | prefix | letters | Landkreis Anhalt-Bitterfeld | Sachsen-Anhalt | yes | Derived from Köthen. Reactivated former code (licence plate liberalisation), issued again since 27.11.2012. |
| KÖZ | prefix | letters | Landkreis Cham | Bayern | yes | Derived from Kötzting. Reactivated former code (licence plate liberalisation), issued again since 10.07.2013. |
| KR | prefix | letters | Stadt Krefeld | Nordrhein-Westfalen | yes | Currently issued. |
| KRU | prefix | letters | Landkreis Günzburg | Bayern | yes | Derived from Krumbach. Reactivated former code (licence plate liberalisation), issued again since 13.07.2013. |
| KS | prefix | letters | Stadt Kassel / Landkreis Kassel | Hessen | yes | Used by the city and district. |
| KT | prefix | letters | Landkreis Kitzingen | Bayern | yes | Currently issued. |
| KU | prefix | letters | Landkreis Kulmbach | Bayern | yes | Currently issued. |
| KÜN | prefix | letters | Hohenlohekreis | Baden-Württemberg | yes | Derived from Künzelsau. |
| KUS | prefix | letters | Landkreis Kusel | Rheinland-Pfalz | yes | Currently issued. |
| KW | prefix | letters | Landkreis Dahme-Spreewald | Brandenburg | yes | Derived from Königs Wusterhausen. Reactivated former code (licence plate liberalisation), issued again since 02.07.2015. |
| KY | prefix | letters | Landkreis Ostprignitz-Ruppin | Brandenburg | yes | Derived from Kyritz. Reactivated former code (licence plate liberalisation), issued again since 18.03.2013. |
| KYF | prefix | letters | Kyffhäuserkreis | Thüringen | yes | Currently issued. |
| L | prefix | letters | Stadt Leipzig / Landkreis Leipzig | Sachsen | yes | Used by the city and district. Expiring next to it as the former symbol of the Lahn-Dill-Kreis (process: Gießen and Lahn-Dill-Kreis). |
| LA | prefix | letters | Stadt Landshut / Landkreis Landshut | Bayern | yes | Used by the city and district. |
| LAN | prefix | letters | Landkreis Dingolfing-Landau | Bayern | yes | Reactivated former code (licence plate liberalisation), issued again since 01.03.2017. |
| LAT | prefix | letters | Landkreis Lauterbach | Hessen | no | Discontinued (no longer issued since February 12, 1979); Processing: Vogelsbergkreis registration authority. |
| LAU | prefix | letters | Landkreis Nürnberger Land | Bayern | yes | Derived from Lauf. |
| LB | prefix | letters | Landkreis Ludwigsburg | Baden-Württemberg | yes | Currently issued. |
| LBS | prefix | letters | Saale-Orla-Kreis | Thüringen | yes | Derived from Lobenstein. Reactivated former code (licence plate liberalisation), issued again since 29.11.2012. |
| LBZ | prefix | letters | Landkreis Ludwigslust-Parchim | Mecklenburg-Vorpommern | yes | Derived from Lübz. Reactivated former code (licence plate liberalisation), issued again since 01.08.2013. |
| LC | prefix | letters | Landkreis Dahme-Spreewald | Brandenburg | yes | Derived from Luckau. Reactivated former code (licence plate liberalisation), issued again since 02.07.2015. |
| LD | prefix | letters | Stadt Landau in der Pfalz | Rheinland-Pfalz | yes | Being phased out for the former district (handled by: registration authority Südliche Weinstraße). |
| LDK | prefix | letters | Lahn-Dill-Kreis | Hessen | yes | Currently issued. |
| LDS | prefix | letters | Landkreis Dahme-Spreewald | Brandenburg | yes | Currently issued. |
| LE | prefix | letters | Kreis Lippe | Nordrhein-Westfalen | yes | Derived from Lemgo. Reactivated former code (licence plate liberalisation), issued again since 25.04.2026. |
| LEO | prefix | letters | Landkreis Böblingen | Baden-Württemberg | yes | Derived from Leonberg. Reactivated former code (licence plate liberalisation), issued again since 25.02.2013. |
| LER | prefix | letters | Landkreis Leer | Niedersachsen | yes | Currently issued. |
| LEV | prefix | letters | Stadt Leverkusen | Nordrhein-Westfalen | yes | Currently issued. |
| LF | prefix | letters | Landkreis Altötting / Landkreis Berchtesgadener Land / Landkreis Traunstein | Bayern | yes | Derived from Laufen. Reactivated former code (licence plate liberalisation), issued again since 15.09.2016. Used by several registration districts. |
| LG | prefix | letters | Landkreis Lüneburg | Niedersachsen | yes | Currently issued. |
| LH | prefix | letters | Kreis Coesfeld / Kreis Unna | Nordrhein-Westfalen | yes | Derived from Lüdinghausen. Reactivated former code (licence plate liberalisation), issued again since 16.05.2014. Used by several registration districts. |
| LI | prefix | letters | Landkreis Lindau (Bodensee) | Bayern | yes | Currently issued. |
| LIB | prefix | letters | Landkreis Elbe-Elster | Brandenburg | yes | Derived from Bad Liebenwerda. Reactivated former code (licence plate liberalisation), issued again since 29.05.2013. |
| LIF | prefix | letters | Landkreis Lichtenfels | Bayern | yes | Currently issued. |
| LIN | prefix | letters | Landkreis Lingen | Niedersachsen | no | Discontinued (no longer issued since April 5, 1978); Processing: Emsland registration authority. |
| LIP | prefix | letters | Kreis Lippe | Nordrhein-Westfalen | yes | Currently issued. |
| LK | prefix | letters | Kreis Minden-Lübbecke | Nordrhein-Westfalen | yes | Reactivated former code (licence plate liberalisation), issued again since 10.05.2025. |
| LL | prefix | letters | Landkreis Landsberg am Lech | Bayern | yes | Currently issued. |
| LM | prefix | letters | Landkreis Limburg-Weilburg | Hessen | yes | Currently issued. |
| LN | prefix | letters | Landkreis Dahme-Spreewald | Brandenburg | yes | Derived from Lübben. Reactivated former code (licence plate liberalisation), issued again since 02.07.2015. |
| LÖ | prefix | letters | Landkreis Lörrach | Baden-Württemberg | yes | Currently issued. |
| LÖB | prefix | letters | Landkreis Görlitz | Sachsen | yes | Derived from Löbau. Reactivated former code (licence plate liberalisation), issued again since 09.11.2012. |
| LOH | prefix | letters | Landkreis Lohr am Main | Bayern | no | Discontinued (no longer issued since August 4, 1974); Processing: Main-Spessart registration authority. |
| LOS | prefix | letters | Landkreis Oder-Spree | Brandenburg | yes | Currently issued. |
| LP | prefix | letters | Kreis Soest | Nordrhein-Westfalen | yes | Derived from Lippstadt. Reactivated former code (licence plate liberalisation), issued again since 03.12.2012. |
| LR | prefix | letters | Ortenaukreis | Baden-Württemberg | yes | Derived from Lahr. Reactivated former code (licence plate liberalisation), issued again since 31.03.2014. |
| LRO | prefix | letters | Landkreis Rostock | Mecklenburg-Vorpommern | yes | Currently issued. |
| LS | prefix | letters | Märkischer Kreis | Nordrhein-Westfalen | no | Discontinued (no longer issued since February 12, 1979); Processing: Märkischer Kreis registration authority. |
| LSZ | prefix | letters | Unstrut-Hainich-Kreis | Thüringen | yes | Derived from Bad Langensalza. Reactivated former code (licence plate liberalisation), issued again since 29.11.2012. |
| LU | prefix | letters | Stadt Ludwigshafen am Rhein | Rheinland-Pfalz | yes | Being phased out for the former district (handled by: registration authority Rhein-Pfalz-Kreis). |
| LÜD | prefix | letters | Stadt Lüdenscheid / Kreis Lüdenscheid | Nordrhein-Westfalen | no | Discontinued (no longer issued since January 1, 1975); Processing: Märkischer Kreis registration authority. |
| LUK | prefix | letters | Landkreis Teltow-Fläming | Brandenburg | yes | Derived from Luckenwalde. Reactivated former code (licence plate liberalisation), issued again since 03.03.2025. |
| LÜN | prefix | letters | Kreis Unna | Nordrhein-Westfalen | yes | Derived from Lünen. Reactivated former code (licence plate liberalisation), issued again since 24.11.2012. |
| LUP | prefix | letters | Landkreis Ludwigslust-Parchim | Mecklenburg-Vorpommern | yes | Currently issued. |
| LWL | prefix | letters | Landkreis Ludwigslust-Parchim | Mecklenburg-Vorpommern | yes | Eligible since August 1, 2013 as part of license plate liberalization. |
| M | prefix | letters | Stadt München / Landkreis München | Bayern | yes | Used by the city and district. |
| MA | prefix | letters | Stadt Mannheim | Baden-Württemberg | yes | Being phased out for the former district (handled by: registration authority Rhein-Neckar-Kreis). |
| MAB | prefix | letters | Erzgebirgskreis | Sachsen | yes | Derived from Marienberg. Reactivated former code (licence plate liberalisation), issued again since 09.11.2012. |
| MAI | prefix | letters | Landkreis Kelheim / Landkreis Landshut | Bayern | yes | Derived from Mainburg. Reactivated former code (licence plate liberalisation), issued again since 10.07.2013. Used by several registration districts. |
| MAK | prefix | letters | Landkreis Wunsiedel im Fichtelgebirge | Bayern | yes | Derived from Marktredwitz. Reactivated former code (licence plate liberalisation), issued again since 10.07.2013. |
| MAL | prefix | letters | Landkreis Landshut / Landkreis Straubing-Bogen | Bayern | yes | Derived from Mallersdorf. Reactivated former code (licence plate liberalisation), issued again since 25.07.2014. Used by several registration districts. |
| MAR | prefix | letters | Landkreis Marktheidenfeld | Bayern | no | Discontinued (no longer issued since August 4, 1974); Processing: Main-Spessart registration authority. |
| MB | prefix | letters | Landkreis Miesbach | Bayern | yes | Currently issued. |
| MC | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | yes | Derived from Malchin. Reactivated former code (licence plate liberalisation), issued again since 18.03.2013. |
| MD | prefix | letters | Stadt Magdeburg | Sachsen-Anhalt | yes | Currently issued. |
| ME | prefix | letters | Kreis Mettmann | Nordrhein-Westfalen | yes | Currently issued. |
| MED | prefix | letters | Kreis Dithmarschen | Schleswig-Holstein | yes | Derived from Meldorf. Reactivated former code (licence plate liberalisation), issued again since 20.04.2015. |
| MEG | prefix | letters | Schwalm-Eder-Kreis | Hessen | yes | Derived from Melsungen. Reactivated former code (licence plate liberalisation), issued again since 16.03.2015. |
| MEI | prefix | letters | Landkreis Meißen | Sachsen | yes | Currently issued. |
| MEK | prefix | letters | Erzgebirgskreis | Sachsen | yes | Derived from Mittlerer Erzgebirgskreis. Reactivated former code (licence plate liberalisation), issued again since 09.11.2012. |
| MEL | prefix | letters | Landkreis Osnabrück | Niedersachsen | yes | Derived from Melle. Reactivated former code (licence plate liberalisation), issued again since 11.06.2018. |
| MEP | prefix | letters | Landkreis Meppen | Niedersachsen | no | Discontinued (no longer issued since April 5, 1978); Processing: Emsland registration authority. |
| MER | prefix | letters | Saalekreis | Sachsen-Anhalt | yes | Derived from Merseburg. Reactivated former code (licence plate liberalisation), issued again since 27.11.2012. |
| MES | prefix | letters | Kreis Meschede / Hochsauerlandkreis | Nordrhein-Westfalen | no | Discontinued (no longer issued since February 12, 1979); Processing: Hochsauerlandkreis registration authority. |
| MET | prefix | letters | Landkreis Rhön-Grabfeld | Bayern | yes | Derived from Mellrichstadt. Reactivated former code (licence plate liberalisation), issued again since 10.07.2013. |
| MG | prefix | letters | Stadt Mönchengladbach | Nordrhein-Westfalen | yes | Currently issued. |
| MGH | prefix | letters | Main-Tauber-Kreis | Baden-Württemberg | yes | Derived from Bad Mergentheim. Reactivated former code (licence plate liberalisation), issued again since 07.01.2014. |
| MGN | prefix | letters | Landkreis Schmalkalden-Meiningen | Thüringen | yes | Reactivated former code (licence plate liberalisation), issued again since 29.11.2012. |
| MH | prefix | letters | Stadt Mülheim an der Ruhr | Nordrhein-Westfalen | yes | Currently issued. |
| MHL | prefix | letters | Unstrut-Hainich-Kreis | Thüringen | yes | Derived from Mühlhausen. Reactivated former code (licence plate liberalisation), issued again since 29.11.2012. |
| MI | prefix | letters | Kreis Minden-Lübbecke | Nordrhein-Westfalen | yes | Currently issued. |
| MIL | prefix | letters | Landkreis Miltenberg | Bayern | yes | Currently issued. |
| MK | prefix | letters | Märkischer Kreis | Nordrhein-Westfalen | yes | Currently issued. |
| MKK | prefix | letters | Main-Kinzig-Kreis | Hessen | yes | Currently issued. |
| ML | prefix | letters | Landkreis Mansfeld-Südharz | Sachsen-Anhalt | yes | Derived from Mansfelder Land. Reactivated former code (licence plate liberalisation), issued again since 27.11.2012. |
| MM | prefix | letters | Stadt Memmingen | Bayern | yes | Being phased out for the former district (handled by: registration authority Unterallgäu). |
| MN | prefix | letters | Landkreis Unterallgäu | Bayern | yes | Derived from Mindelheim. |
| MO | prefix | letters | Kreis Wesel | Nordrhein-Westfalen | yes | Derived from Moers. Reactivated former code (licence plate liberalisation), issued again since 03.12.2012. |
| MOD | prefix | letters | Landkreis Ostallgäu | Bayern | yes | Derived from Marktoberdorf. Reactivated former code (licence plate liberalisation), issued again since 10.07.2013. |
| MOL | prefix | letters | Landkreis Märkisch-Oderland | Brandenburg | yes | Currently issued. |
| MON | prefix | letters | Städteregion Aachen / Kreis Düren | Nordrhein-Westfalen | yes | Derived from Monschau. Reactivated former code (licence plate liberalisation), issued again since 02.07.2013. Used by several registration districts. |
| MOS | prefix | letters | Neckar-Odenwald-Kreis | Baden-Württemberg | yes | Derived from Mosbach. |
| MQ | prefix | letters | Saalekreis | Sachsen-Anhalt | yes | Derived from Merseburg, Querfurt. Reactivated former code (licence plate liberalisation), issued again since 27.11.2012. |
| MR | prefix | letters | Landkreis Marburg-Biedenkopf | Hessen | yes | Currently issued. |
| MS | prefix | letters | Stadt Münster | Nordrhein-Westfalen | yes | Currently issued. |
| MSE | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | yes | Currently issued. |
| MSH | prefix | letters | Landkreis Mansfeld-Südharz | Sachsen-Anhalt | yes | Currently issued. |
| MSP | prefix | letters | Landkreis Main-Spessart | Bayern | yes | Currently issued. |
| MST | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | yes | Derived from Mecklenburg-Strelitz. Eligible as part of license plate liberalization since July 22, 2013. |
| MT | prefix | letters | Unterwesterwaldkreis (Montabaur) / Westerwaldkreis | Rheinland-Pfalz | no | Discontinued (no longer issued since February 12, 1979); Processing: Westerwaldkreis registration authority. |
| MTK | prefix | letters | Main-Taunus-Kreis | Hessen | yes | Currently issued. |
| MTL | prefix | letters | Landkreis Leipzig | Sachsen | yes | Derived from Muldental. Reactivated former code (licence plate liberalisation), issued again since 09.11.2012. |
| MU | prefix | letters | Landkreis München | Bayern | yes | New abbreviation (“Munich area”), issued as a personalized license plate since January 19, 2026. |
| MÜ | prefix | letters | Landkreis Mühldorf am Inn | Bayern | yes | Currently issued. |
| MÜB | prefix | letters | Landkreis Bayreuth / Landkreis Hof | Bayern | yes | Derived from Münchberg. Reactivated former code (licence plate liberalisation), issued again since 10.07.2013. Used by several registration districts. |
| MUC | prefix | letters | Stadt München | Bayern | yes | Second abbreviation of the city of Munich, issued since December 2023. |
| MÜL | prefix | letters | Landkreis Breisgau-Hochschwarzwald | Baden-Württemberg | yes | Derived from Müllheim. Reactivated former code (licence plate liberalisation), issued again since 02.10.2023. |
| MÜN | prefix | letters | Landkreis Münsingen | Baden-Württemberg | no | Discontinued (no longer issued since January 1, 1973); Processing: Reutlingen registration authority. |
| MÜR | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | yes | Derived from Müritz. Eligible as part of license plate liberalization since July 22, 2013. |
| MW | prefix | letters | Landkreis Mittelsachsen | Sachsen | yes | Derived from Mittweida. Reactivated former code (licence plate liberalisation), issued again since 09.11.2012. |
| MY | prefix | letters | Landkreis Mayen-Koblenz | Rheinland-Pfalz | yes | Reactivated former code (licence plate liberalisation), issued again since 06.05.2013. |
| MYK | prefix | letters | Landkreis Mayen-Koblenz | Rheinland-Pfalz | yes | Currently issued. |
| MZ | prefix | letters | Stadt Mainz / Landkreis Mainz-Bingen | Rheinland-Pfalz | yes | Used by the city and district. |
| MZG | prefix | letters | Landkreis Merzig-Wadern | Saarland | yes | Currently issued. |
| N | prefix | letters | Stadt Nürnberg / Landkreis Nürnberger Land | Bayern | yes | Used by the city and district. |
| NAB | prefix | letters | Landkreis Amberg-Sulzbach / Landkreis Schwandorf | Bayern | yes | Derived from Nabburg. Reactivated former code (licence plate liberalisation), issued again since 12.07.2013. Used by several registration districts. |
| NAI | prefix | letters | Landkreis Hof | Bayern | yes | Derived from Naila. Reactivated former code (licence plate liberalisation), issued again since 04.08.2014. |
| NAU | prefix | letters | Landkreis Havelland | Brandenburg | yes | Derived from Nauen. Reactivated former code (licence plate liberalisation), issued again since 04.01.2016. |
| NB | prefix | letters | Stadt Neubrandenburg | Mecklenburg-Vorpommern | yes | Being phased out for the former district (handled by: registration authority Mecklenburg-Strelitz). |
| ND | prefix | letters | Landkreis Neuburg-Schrobenhausen | Bayern | yes | Derived from Neuburg an der Donau. |
| NDH | prefix | letters | Landkreis Nordhausen | Thüringen | yes | Currently issued. |
| NE | prefix | letters | Rhein-Kreis Neuss | Nordrhein-Westfalen | yes | Currently issued. |
| NEA | prefix | letters | Landkreis Neustadt an der Aisch-Bad Windsheim | Bayern | yes | Currently issued. |
| NEB | prefix | letters | Burgenlandkreis | Sachsen-Anhalt | yes | Derived from Nebra. Reactivated former code (licence plate liberalisation), issued again since 27.11.2012. |
| NEC | prefix | letters | Stadt Coburg / Landkreis Coburg | Bayern | yes | Derived from Neustadt bei Coburg. Reactivated old license plate (license plate liberalization), issued again since July 10, 2013. Used by the city and district. Issued by the Coburg Registration Office Association. |
| NEN | prefix | letters | Landkreis Schwandorf | Bayern | yes | Derived from Neunburg. Reactivated former code (licence plate liberalisation), issued again since 10.07.2013. |
| NES | prefix | letters | Landkreis Rhön-Grabfeld | Bayern | yes | Derived from Neustadt an der Saale. |
| NEU | prefix | letters | Landkreis Breisgau-Hochschwarzwald | Baden-Württemberg | yes | Derived from Neustadt. Reactivated former code (licence plate liberalisation), issued again since 02.10.2023. |
| NEW | prefix | letters | Landkreis Neustadt an der Waldnaab | Bayern | yes | Currently issued. |
| NF | prefix | letters | Kreis Nordfriesland | Schleswig-Holstein | yes | Currently issued. |
| NH | prefix | letters | Landkreis Sonneberg | Thüringen | yes | Derived from Neuhaus. Reactivated former code (licence plate liberalisation), issued again since 29.11.2012. |
| NI | prefix | letters | Landkreis Nienburg/Weser | Niedersachsen | yes | Currently issued. |
| NIB | prefix | letters | Kreis Südtondern | Schleswig-Holstein | no | Discontinued (no longer issued since April 26, 1970); Processing: North Frisia registration authority. |
| NK | prefix | letters | Landkreis Neunkirchen | Saarland | yes | Currently issued. |
| NM | prefix | letters | Landkreis Neumarkt in der Oberpfalz | Bayern | yes | Currently issued. |
| NMB | prefix | letters | Burgenlandkreis | Sachsen-Anhalt | yes | Derived from Naumburg. Reactivated former code (licence plate liberalisation), issued again since 27.11.2012. |
| NMS | prefix | letters | Stadt Neumünster | Schleswig-Holstein | yes | Currently issued. |
| NÖ | prefix | letters | Landkreis Donau-Ries | Bayern | yes | Derived from Nördlingen. Reactivated former code (licence plate liberalisation), issued again since 10.07.2013. |
| NOH | prefix | letters | Landkreis Grafschaft Bentheim | Niedersachsen | yes | Derived from Nordhorn. |
| NOL | prefix | letters | Landkreis Görlitz | Sachsen | yes | Derived from Niederschlesische Oberlausitz. Reactivated former code (licence plate liberalisation), issued again since 09.11.2012. |
| NOM | prefix | letters | Landkreis Northeim | Niedersachsen | yes | Currently issued. |
| NOR | prefix | letters | Landkreis Aurich | Niedersachsen | yes | Derived from Norden. Reactivated former code (licence plate liberalisation), issued again since 15.11.2012. |
| NP | prefix | letters | Landkreis Ostprignitz-Ruppin | Brandenburg | yes | Derived from Neuruppin. Reactivated former code (licence plate liberalisation), issued again since 18.03.2013. |
| NR | prefix | letters | Landkreis Neuwied | Rheinland-Pfalz | yes | Derived from Neuwied am Rhein. |
| NRÜ | prefix | letters | Landkreis Neustadt am Rübenberge | Niedersachsen | no | Discontinued (no longer issued since March 1, 1974); Processing: Hannover region registration authority. Reintroduction in the Hanover region announced (expected in 2027), not yet issued. |
| NT | prefix | letters | Landkreis Esslingen | Baden-Württemberg | yes | Derived from Nürtingen. Reactivated former code (licence plate liberalisation), issued again since 10.11.2014. |
| NU | prefix | letters | Landkreis Neu-Ulm | Bayern | yes | Currently issued. |
| NVP | prefix | letters | Landkreis Vorpommern-Rügen ohne die Stadt Stralsund | Mecklenburg-Vorpommern | yes | Derived from Nordvorpommern. Reactivated former code (licence plate liberalisation), issued again since 15.03.2013. |
| NW | prefix | letters | Stadt Neustadt an der Weinstraße | Rheinland-Pfalz | yes | Being phased out for the former district (handled by: registration authority Bad Dürkheim). |
| NWM | prefix | letters | Landkreis Nordwestmecklenburg ohne die Stadt Wismar | Mecklenburg-Vorpommern | yes | Currently issued. |
| NY | prefix | letters | Landkreis Görlitz | Sachsen | yes | Derived from Niesky. Reactivated former code (licence plate liberalisation), issued again since 09.11.2012. |
| NZ | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | yes | Derived from Neustrelitz. Reactivated former code (licence plate liberalisation), issued again since 18.03.2013. |
| OA | prefix | letters | Landkreis Oberallgäu | Bayern | yes | Currently issued. |
| OAL | prefix | letters | Landkreis Ostallgäu | Bayern | yes | Currently issued. |
| OB | prefix | letters | Stadt Oberhausen | Nordrhein-Westfalen | yes | Currently issued. |
| OBB | prefix | letters | Landkreis Miltenberg | Bayern | yes | Derived from Obernburg. Reactivated former code (licence plate liberalisation), issued again since 15.01.2018. |
| OBG | prefix | letters | Landkreis Stendal | Sachsen-Anhalt | yes | Derived from Osterburg. Reactivated former code (licence plate liberalisation), issued again since 27.11.2012. |
| OC | prefix | letters | Landkreis Börde | Sachsen-Anhalt | yes | Derived from Oschersleben. Reactivated former code (licence plate liberalisation), issued again since 27.11.2012. |
| OCH | prefix | letters | Landkreis Würzburg | Bayern | yes | Derived from Ochsenfurt. Reactivated former code (licence plate liberalisation), issued again since 10.07.2013. |
| OD | prefix | letters | Kreis Stormarn | Schleswig-Holstein | yes | Derived from Bad Oldesloe. |
| OE | prefix | letters | Kreis Olpe | Nordrhein-Westfalen | yes | Currently issued. |
| OF | prefix | letters | Stadt Offenbach am Main / Landkreis Offenbach | Hessen | yes | Used by the city and district. |
| OG | prefix | letters | Ortenaukreis | Baden-Württemberg | yes | Derived from Offenburg. |
| OH | prefix | letters | Kreis Ostholstein | Schleswig-Holstein | yes | Currently issued. |
| OHA | prefix | letters | Landkreis Göttingen ohne die Stadt Göttingen | Niedersachsen | yes | Derived from Osterode am Harz. Available as part of license plate liberalization since November 1st, 2016. |
| ÖHR | prefix | letters | Hohenlohekreis | Baden-Württemberg | yes | Derived from Öhringen. Reactivated former code (licence plate liberalisation), issued again since 10.02.2015. |
| OHV | prefix | letters | Landkreis Oberhavel | Brandenburg | yes | Currently issued. |
| OHZ | prefix | letters | Landkreis Osterholz | Niedersachsen | yes | Currently issued. |
| OK | prefix | letters | Landkreis Börde | Sachsen-Anhalt | yes | Derived from Ohrekreis. Reactivated former code (licence plate liberalisation), issued again since 27.11.2012. |
| OL | prefix | letters | Stadt Oldenburg / Landkreis Oldenburg | Niedersachsen | yes | Used by the city and district. |
| OLD | prefix | letters | Kreis Oldenburg in Holstein | Schleswig-Holstein | no | Discontinued (no longer issued since April 26, 1970); Processing: Ostholstein registration authority. |
| OP | prefix | letters | Stadt Leverkusen | Nordrhein-Westfalen | yes | Derived from Opladen. Reactivated former code (licence plate liberalisation), issued again since 03.08.2015. |
| OPR | prefix | letters | Landkreis Ostprignitz-Ruppin | Brandenburg | yes | Currently issued. |
| OR | prefix | letters | Landkreis Oranienburg | Brandenburg | no | Discontinued (no longer issued since January 1, 1994); Processing: Oberhavel registration authority. |
| OS | prefix | letters | Stadt Osnabrück / Landkreis Osnabrück | Niedersachsen | yes | Used by the city and district. |
| OSL | prefix | letters | Landkreis Oberspreewald-Lausitz | Brandenburg | yes | Currently issued. |
| OTT | prefix | letters | Landkreis Land Hadeln | Niedersachsen | no | Discontinued (no longer issued since April 5, 1978); Processing: Registration authority Cuxhaven. |
| OTW | prefix | letters | Landkreis Neunkirchen | Saarland | yes | Derived from Ottweiler. Reactivated former code (licence plate liberalisation), issued again since 18.10.2021. |
| OVI | prefix | letters | Landkreis Schwandorf | Bayern | yes | Derived from Oberviechtach. Reactivated former code (licence plate liberalisation), issued again since 10.07.2013. |
| OVL | prefix | letters | Vogtlandkreis | Sachsen | yes | Derived from Obervogtland. Reactivated former code (licence plate liberalisation), issued again since 09.11.2012. |
| OVP | prefix | letters | Landkreis Vorpommern-Greifswald | Mecklenburg-Vorpommern | no | Still determined according to the KBA, but will not be issued. Former symbol of the Ostvorpommern district, phased out. |
| OZ | prefix | letters | Landkreis Nordsachsen | Sachsen | yes | Derived from Oschatz. Reactivated former code (licence plate liberalisation), issued again since 09.11.2012. |
| P | prefix | letters | Stadt Potsdam | Brandenburg | yes | Being phased out for the former district (handled by: registration authority Potsdam-Mittelmark). |
| PA | prefix | letters | Stadt Passau / Landkreis Passau | Bayern | yes | Used by the city and district. |
| PAF | prefix | letters | Landkreis Pfaffenhofen an der Ilm | Bayern | yes | Currently issued. |
| PAN | prefix | letters | Landkreis Rottal-Inn | Bayern | yes | Derived from Pfarrkirchen. |
| PAR | prefix | letters | Landkreis Kelheim / Landkreis Neumarkt in der Oberpfalz | Bayern | yes | Derived from Parsberg. Reactivated former code (licence plate liberalisation), issued again since 10.07.2013. Used by several registration districts. |
| PB | prefix | letters | Kreis Paderborn | Nordrhein-Westfalen | yes | Currently issued. |
| PCH | prefix | letters | Landkreis Ludwigslust-Parchim | Mecklenburg-Vorpommern | yes | Eligible since August 1, 2013 as part of license plate liberalization. |
| PE | prefix | letters | Landkreis Peine | Niedersachsen | yes | Currently issued. |
| PEG | prefix | letters | Landkreis Bayreuth / Landkreis Forchheim / Landkreis Nürnberger Land | Bayern | yes | Derived from Pegnitz. Reactivated former code (licence plate liberalisation), issued again since 10.07.2013. Used by several registration districts. |
| PER | prefix | letters | Landkreis Perleberg | Brandenburg | no | Discontinued (no longer issued since January 1, 1994); Processing: Prignitz registration authority. |
| PF | prefix | letters | Stadt Pforzheim / Enzkreis | Baden-Württemberg | yes | Used by the city and district. |
| PI | prefix | letters | Kreis Pinneberg | Schleswig-Holstein | yes | Currently issued. |
| PIR | prefix | letters | Landkreis Sächsische Schweiz-Osterzgebirge | Sachsen | yes | Derived from Pirna. |
| PK | prefix | letters | Landkreis Pritzwalk | Brandenburg | no | Discontinued (no longer issued since January 1, 1994); Processing: Prignitz registration authority. |
| PL | prefix | letters | Vogtlandkreis | Sachsen | yes | Derived from Plauen. Reactivated former code (licence plate liberalisation), issued again since 09.11.2012. |
| PLÖ | prefix | letters | Kreis Plön | Schleswig-Holstein | yes | Currently issued. |
| PM | prefix | letters | Landkreis Potsdam-Mittelmark | Brandenburg | yes | Currently issued. |
| PN | prefix | letters | Saale-Orla-Kreis | Thüringen | yes | Derived from Pößneck. Reactivated former code (licence plate liberalisation), issued again since 29.11.2012. |
| PR | prefix | letters | Landkreis Prignitz | Brandenburg | yes | Currently issued. |
| PRÜ | prefix | letters | Eifelkreis Bitburg-Prüm | Rheinland-Pfalz | yes | Reactivated former code (licence plate liberalisation), issued again since 14.11.2012. |
| PS | prefix | letters | Stadt Pirmasens / Landkreis Südwestpfalz | Rheinland-Pfalz | yes | Used by the city and district. |
| PW | prefix | letters | Landkreis Vorpommern-Greifswald ohne die Stadt Greifswald | Mecklenburg-Vorpommern | yes | Derived from Pasewalk. Reactivated former code (licence plate liberalisation), issued again since 14.03.2013. |
| PZ | prefix | letters | Landkreis Uckermark | Brandenburg | yes | Derived from Prenzlau. Reactivated former code (licence plate liberalisation), issued again since 03.04.2014. |
| QFT | prefix | letters | Saalekreis | Sachsen-Anhalt | yes | Derived from Querfurt. Reactivated former code (licence plate liberalisation), issued again since 27.11.2012. |
| QLB | prefix | letters | Landkreis Harz | Sachsen-Anhalt | yes | Derived from Quedlinburg. Reactivated former code (licence plate liberalisation), issued again since 27.11.2012. |
| R | prefix | letters | Stadt Regensburg / Landkreis Regensburg | Bayern | yes | Used by the city and district. |
| RA | prefix | letters | Landkreis Rastatt | Baden-Württemberg | yes | Currently issued. |
| RC | prefix | letters | Vogtlandkreis | Sachsen | yes | Derived from Reichenbach. Reactivated former code (licence plate liberalisation), issued again since 09.11.2012. |
| RD | prefix | letters | Kreis Rendsburg-Eckernförde | Schleswig-Holstein | yes | Currently issued. |
| RDG | prefix | letters | Landkreis Vorpommern-Rügen ohne die Stadt Stralsund | Mecklenburg-Vorpommern | yes | Derived from Ribnitz-Damgarten. Reactivated former code (licence plate liberalisation), issued again since 15.03.2013. |
| RE | prefix | letters | Kreis Recklinghausen | Nordrhein-Westfalen | yes | Currently issued. |
| REG | prefix | letters | Landkreis Regen | Bayern | yes | Currently issued. |
| REH | prefix | letters | Landkreis Hof / Landkreis Wunsiedel im Fichtelgebirge | Bayern | yes | Derived from Rehau. Reactivated former code (licence plate liberalisation), issued again since 10.07.2013. Used by several registration districts. |
| REI | prefix | letters | Landkreis Berchtesgadener Land | Bayern | yes | Derived from Bad Reichenhall. Reactivated former code (licence plate liberalisation), issued again since 15.09.2016. |
| RG | prefix | letters | Landkreis Meißen | Sachsen | yes | Derived from Riesa, Großenhain. Reactivated former code (licence plate liberalisation), issued again since 09.11.2012. |
| RH | prefix | letters | Landkreis Roth | Bayern | yes | Currently issued. |
| RI | prefix | letters | Landkreis Schaumburg | Niedersachsen | yes | Derived from Rinteln. Reactivated former code (licence plate liberalisation), issued again since 15.11.2012. |
| RID | prefix | letters | Landkreis Kelheim | Bayern | yes | Derived from Riedenburg. Reactivated former code (licence plate liberalisation), issued again since 10.07.2013. |
| RIE | prefix | letters | Landkreis Meißen | Sachsen | yes | Derived from Riesa. Reactivated former code (licence plate liberalisation), issued again since 09.11.2012. |
| RL | prefix | letters | Landkreis Mittelsachsen | Sachsen | yes | Derived from Rochlitz. Reactivated former code (licence plate liberalisation), issued again since 09.11.2012. |
| RM | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | yes | Derived from Röbel/Müritz. Reactivated former code (licence plate liberalisation), issued again since 18.03.2013. |
| RN | prefix | letters | Landkreis Havelland | Brandenburg | yes | Derived from Rathenow. Reactivated former code (licence plate liberalisation), issued again since 04.01.2016. |
| RO | prefix | letters | Stadt Rosenheim / Landkreis Rosenheim | Bayern | yes | Used by the city and district. |
| ROD | prefix | letters | Landkreis Cham / Landkreis Schwandorf | Bayern | yes | Derived from Roding. Reactivated former code (licence plate liberalisation), issued again since 10.07.2013. Used by several registration districts. |
| ROF | prefix | letters | Landkreis Hersfeld-Rotenburg | Hessen | yes | Derived from Rotenburg an der Fulda. Reactivated old license plate (license plate liberalization), issued again since August 1, 2013. |
| ROK | prefix | letters | Donnersbergkreis | Rheinland-Pfalz | yes | Derived from Rockenhausen. Reactivated former code (licence plate liberalisation), issued again since 15.07.2013. |
| ROL | prefix | letters | Landkreis Kelheim / Landkreis Landshut | Bayern | yes | Derived from Rottenburg an der Laaber. Reactivated old license plate (license plate liberalization), issued again since July 10, 2013. Used by multiple licensing districts. |
| ROS | prefix | letters | Landkreis Rostock | Mecklenburg-Vorpommern | yes | Reactivated former code (licence plate liberalisation), issued again since 18.03.2013. |
| ROT | prefix | letters | Landkreis Ansbach | Bayern | yes | Derived from Rothenburg ob der Tauber. Reactivated old license plate (license plate liberalization), issued again since July 10, 2013. |
| ROW | prefix | letters | Landkreis Rotenburg (Wümme) | Niedersachsen | yes | Currently issued. |
| RP | prefix | letters | Rhein-Pfalz-Kreis | Rheinland-Pfalz | yes | Currently issued. |
| RS | prefix | letters | Stadt Remscheid | Nordrhein-Westfalen | yes | Currently issued. |
| RSL | prefix | letters | Stadt Dessau-Roßlau | Sachsen-Anhalt | yes | Reactivated former code (licence plate liberalisation), issued again since 27.11.2012. |
| RT | prefix | letters | Landkreis Reutlingen | Baden-Württemberg | yes | Currently issued. |
| RU | prefix | letters | Landkreis Saalfeld-Rudolstadt | Thüringen | yes | Reactivated former code (licence plate liberalisation), issued again since 29.11.2012. |
| RÜD | prefix | letters | Rheingau-Taunus-Kreis | Hessen | yes | Derived from Rüdesheim. |
| RÜG | prefix | letters | Landkreis Vorpommern-Rügen ohne die Stadt Stralsund | Mecklenburg-Vorpommern | yes | Available as part of license plate liberalization since March 15, 2013. |
| RV | prefix | letters | Landkreis Ravensburg | Baden-Württemberg | yes | Currently issued. |
| RW | prefix | letters | Landkreis Rottweil | Baden-Württemberg | yes | Currently issued. |
| RY | prefix | letters | Stadt Rheydt | Nordrhein-Westfalen | no | Discontinued (no longer issued since January 1, 1975); Processing: Licensing authority of the city of Mönchengladbach. |
| RZ | prefix | letters | Kreis Herzogtum Lauenburg | Schleswig-Holstein | yes | Derived from Ratzeburg. |
| S | prefix | letters | Stadt Stuttgart | Baden-Württemberg | yes | Currently issued. |
| SAB | prefix | letters | Landkreis Trier-Saarburg | Rheinland-Pfalz | yes | Reactivated former code (licence plate liberalisation), issued again since 19.11.2012. |
| SAD | prefix | letters | Landkreis Schwandorf | Bayern | yes | Currently issued. |
| SÄK | prefix | letters | Landkreis Waldshut | Baden-Württemberg | yes | Derived from Bad Säckingen. Reactivated former code (licence plate liberalisation), issued again since 15.03.2021. |
| SAN | prefix | letters | Landkreis Hof / Landkreis Kronach / Landkreis Kulmbach | Bayern | yes | Derived from Stadtsteinach. Reactivated former code (licence plate liberalisation), issued again since 10.07.2013. Used by several registration districts. |
| SAW | prefix | letters | Altmarkkreis Salzwedel | Sachsen-Anhalt | yes | Currently issued. |
| SB | prefix | letters | Regionalverband Saarbrücken ohne die Stadt Völklingen | Saarland | yes | Currently issued. |
| SBG | prefix | letters | Landkreis Vorpommern-Greifswald ohne die Stadt Greifswald | Mecklenburg-Vorpommern | yes | Derived from Strasburg. Reactivated former code (licence plate liberalisation), issued again since 10.07.2013. |
| SBK | prefix | letters | Salzlandkreis | Sachsen-Anhalt | yes | Derived from Schönebeck. Reactivated former code (licence plate liberalisation), issued again since 27.11.2012. |
| SC | prefix | letters | Stadt Schwabach | Bayern | yes | Being phased out for the former district (handled by: registration authority Roth). |
| SCZ | prefix | letters | Saale-Orla-Kreis | Thüringen | yes | Derived from Schleiz. Reactivated former code (licence plate liberalisation), issued again since 29.11.2012. |
| SDH | prefix | letters | Kyffhäuserkreis | Thüringen | yes | Derived from Sondershausen. Reactivated former code (licence plate liberalisation), issued again since 29.11.2012. |
| SDL | prefix | letters | Landkreis Stendal | Sachsen-Anhalt | yes | Currently issued. |
| SDT | prefix | letters | Landkreis Uckermark | Brandenburg | yes | Derived from Schwedt. Reactivated former code (licence plate liberalisation), issued again since 03.04.2014. |
| SE | prefix | letters | Kreis Segeberg | Schleswig-Holstein | yes | Currently issued. |
| SEB | prefix | letters | Landkreis Sächsische Schweiz-Osterzgebirge | Sachsen | yes | Derived from Sebnitz. Reactivated former code (licence plate liberalisation), issued again since 12.11.2012. |
| SEE | prefix | letters | Landkreis Märkisch-Oderland | Brandenburg | yes | Derived from Seelow. Reactivated former code (licence plate liberalisation), issued again since 18.03.2013. |
| SEF | prefix | letters | Landkreis Neustadt an der Aisch-Bad Windsheim | Bayern | yes | Derived from Scheinfeld. Reactivated former code (licence plate liberalisation), issued again since 10.07.2013. |
| SEL | prefix | letters | Landkreis Wunsiedel im Fichtelgebirge | Bayern | yes | Derived from Selb. Reactivated former code (licence plate liberalisation), issued again since 10.07.2013. |
| SF | prefix | letters | Landkreis Sonthofen / Landkreis Oberallgäu | Bayern | no | Discontinued (no longer issued since February 12, 1979); Processing: Oberallgäu registration authority. |
| SFA | prefix | letters | Landkreis Soltau-Fallingbostel | Niedersachsen | no | Discontinued (no longer issued since August 1, 2011); Processing: Heidekreis registration authority. |
| SFB | prefix | letters | Landkreis Oberspreewald-Lausitz | Brandenburg | yes | Derived from Senftenberg. Reactivated former code (licence plate liberalisation), issued again since 15.03.2013. |
| SFT | prefix | letters | Salzlandkreis | Sachsen-Anhalt | yes | Derived from Staßfurt. Reactivated former code (licence plate liberalisation), issued again since 27.11.2012. |
| SG | prefix | letters | Stadt Solingen | Nordrhein-Westfalen | yes | Currently issued. |
| SGH | prefix | letters | Landkreis Mansfeld-Südharz | Sachsen-Anhalt | yes | Derived from Sangerhausen. Reactivated former code (licence plate liberalisation), issued again since 27.11.2012. |
| SHA | prefix | letters | Landkreis Schwäbisch Hall | Baden-Württemberg | yes | Currently issued. |
| SHG | prefix | letters | Landkreis Schaumburg | Niedersachsen | yes | Derived from Stadthagen. |
| SHK | prefix | letters | Saale-Holzland-Kreis | Thüringen | yes | Currently issued. |
| SHL | prefix | letters | Stadt Suhl | Thüringen | yes | Being phased out for the former district (handled by: registration authority Hildburghausen). |
| SI | prefix | letters | Kreis Siegen-Wittgenstein | Nordrhein-Westfalen | yes | Currently issued. |
| SIG | prefix | letters | Landkreis Sigmaringen | Baden-Württemberg | yes | Currently issued. |
| SIM | prefix | letters | Rhein-Hunsrück-Kreis | Rheinland-Pfalz | yes | Derived from Simmern. |
| SK | prefix | letters | Saalekreis | Sachsen-Anhalt | yes | Currently issued. |
| SL | prefix | letters | Kreis Schleswig-Flensburg | Schleswig-Holstein | yes | Currently issued. |
| SLE | prefix | letters | Kreis Düren / Kreis Euskirchen | Nordrhein-Westfalen | yes | Derived from Schleiden. Reactivated former code (licence plate liberalisation), issued again since 20.02.2013. Used by several registration districts. |
| SLF | prefix | letters | Landkreis Saalfeld-Rudolstadt | Thüringen | yes | Currently issued. |
| SLG | prefix | letters | Landkreis Ravensburg / Landkreis Sigmaringen | Baden-Württemberg | yes | Derived from Saulgau. Reactivated former code (licence plate liberalisation), issued again since 22.07.2020. Used by several registration districts. |
| SLK | prefix | letters | Salzlandkreis | Sachsen-Anhalt | yes | Currently issued. |
| SLN | prefix | letters | Landkreis Altenburger Land | Thüringen | yes | Derived from Schmölln. Reactivated former code (licence plate liberalisation), issued again since 29.11.2012. |
| SLS | prefix | letters | Landkreis Saarlouis | Saarland | yes | Currently issued. |
| SLÜ | prefix | letters | Main-Kinzig-Kreis | Hessen | yes | Derived from Schlüchtern. Reactivated former code (licence plate liberalisation), issued again since 02.01.2013. |
| SLZ | prefix | letters | Wartburgkreis | Thüringen | yes | Derived from Bad Salzungen. Reactivated former code (licence plate liberalisation), issued again since 29.11.2012. |
| SM | prefix | letters | Landkreis Schmalkalden-Meiningen | Thüringen | yes | Currently issued. |
| SMÜ | prefix | letters | Landkreis Augsburg | Bayern | yes | Derived from Schwabmünchen. Reactivated former code (licence plate liberalisation), issued again since 01.03.2017. |
| SN | prefix | letters | Stadt Schwerin | Mecklenburg-Vorpommern | yes | Being phased out for the former district (handled by: registration authority Ludwigslust-Parchim). |
| SNH | prefix | letters | Rhein-Neckar-Kreis | Baden-Württemberg | yes | Derived from Sinsheim. Reactivated former code (licence plate liberalisation), issued again since 01.10.2026. |
| SO | prefix | letters | Kreis Soest | Nordrhein-Westfalen | yes | Currently issued. |
| SOB | prefix | letters | Landkreis Neuburg-Schrobenhausen | Bayern | yes | Reactivated former code (licence plate liberalisation), issued again since 10.07.2013. |
| SOG | prefix | letters | Landkreis Weilheim-Schongau | Bayern | yes | Reactivated former code (licence plate liberalisation), issued again since 16.09.2013. |
| SOK | prefix | letters | Saale-Orla-Kreis | Thüringen | yes | Currently issued. |
| SOL | prefix | letters | Landkreis Soltau | Niedersachsen | no | Discontinued (no longer issued since April 5, 1978); Processing: Heidekreis registration authority. |
| SÖM | prefix | letters | Landkreis Sömmerda | Thüringen | yes | Currently issued. |
| SON | prefix | letters | Landkreis Sonneberg | Thüringen | yes | Currently issued. |
| SP | prefix | letters | Stadt Speyer | Rheinland-Pfalz | yes | Being phased out for the former district (handled by: registration authority Rhein-Pfalz-Kreis). |
| SPB | prefix | letters | Landkreis Spree-Neiße | Brandenburg | yes | Derived from Spremberg. Reactivated former code (licence plate liberalisation), issued again since 19.03.2013. |
| SPN | prefix | letters | Landkreis Spree-Neiße | Brandenburg | yes | Currently issued. |
| SPR | prefix | letters | Landkreis Springe | Niedersachsen | no | Discontinued (no longer issued since March 1, 1974); Processing: Hannover region registration authority. Reintroduction in the Hanover region announced (expected in 2027), not yet issued. |
| SR | prefix | letters | Landkreis Straubing-Bogen / Stadt Straubing | Bayern | yes | Used by the city and district. |
| SRB | prefix | letters | Landkreis Märkisch-Oderland | Brandenburg | yes | Derived from Strausberg. Reactivated former code (licence plate liberalisation), issued again since 18.03.2013. |
| SRO | prefix | letters | Saale-Holzland-Kreis | Thüringen | yes | Derived from Stadtroda. Reactivated former code (licence plate liberalisation), issued again since 29.11.2012. |
| ST | prefix | letters | Kreis Steinfurt | Nordrhein-Westfalen | yes | Currently issued. |
| STA | prefix | letters | Landkreis Starnberg | Bayern | yes | Currently issued. |
| STB | prefix | letters | Landkreis Ludwigslust-Parchim | Mecklenburg-Vorpommern | yes | Derived from Sternberg. Reactivated former code (licence plate liberalisation), issued again since 01.08.2013. |
| STD | prefix | letters | Landkreis Stade | Niedersachsen | yes | Currently issued. |
| STE | prefix | letters | Landkreis Lichtenfels | Bayern | yes | Derived from Staffelstein. Reactivated former code (licence plate liberalisation), issued again since 16.07.2013. |
| STH | prefix | letters | Landkreis Schaumburg-Lippe | Niedersachsen | no | Discontinued (no longer issued since April 5, 1978); Processing: Schaumburg registration authority. |
| STL | prefix | letters | Erzgebirgskreis | Sachsen | yes | Derived from Stollberg. Reactivated former code (licence plate liberalisation), issued again since 09.11.2012. |
| STO | prefix | letters | Landkreis Konstanz / Landkreis Sigmaringen | Baden-Württemberg | yes | Derived from Stockach. Reactivated former code (licence plate liberalisation), issued again since 01.03.2021. Used by several registration districts. |
| SU | prefix | letters | Rhein-Sieg-Kreis | Nordrhein-Westfalen | yes | Derived from Siegburg. |
| SUL | prefix | letters | Landkreis Amberg-Sulzbach | Bayern | yes | Derived from Sulzbach-Rosenberg. Reactivated former code (licence plate liberalisation), issued again since 12.07.2013. |
| SÜW | prefix | letters | Landkreis Südliche Weinstraße | Rheinland-Pfalz | yes | Currently issued. |
| SW | prefix | letters | Stadt Schweinfurt / Landkreis Schweinfurt | Bayern | yes | Used by the city and district. |
| SWA | prefix | letters | Rheingau-Taunus-Kreis | Hessen | yes | Derived from Schwalbach. Reactivated former code (licence plate liberalisation), issued again since 15.08.2013. |
| SY | prefix | letters | Landkreis Diepholz | Niedersachsen | yes | Derived from Syke. Reactivated former code (licence plate liberalisation), issued again since 23.04.2018. |
| SZ | prefix | letters | Stadt Salzgitter | Niedersachsen | yes | Currently issued. |
| SZB | prefix | letters | Erzgebirgskreis | Sachsen | yes | Derived from Schwarzenberg. Reactivated former code (licence plate liberalisation), issued again since 09.11.2012. |
| TBB | prefix | letters | Main-Tauber-Kreis | Baden-Württemberg | yes | Derived from Tauberbischofsheim. |
| TDO | prefix | letters | Landkreis Nordsachsen | Sachsen | yes | Derived from Torgau, Delitzsch, Oschatz. |
| TE | prefix | letters | Kreis Steinfurt | Nordrhein-Westfalen | yes | Derived from Tecklenburg. Reactivated former code (licence plate liberalisation), issued again since 03.07.2013. |
| TET | prefix | letters | Landkreis Rostock | Mecklenburg-Vorpommern | yes | Derived from Teterow. Reactivated former code (licence plate liberalisation), issued again since 18.03.2013. |
| TF | prefix | letters | Landkreis Teltow-Fläming | Brandenburg | yes | Currently issued. |
| TG | prefix | letters | Landkreis Nordsachsen | Sachsen | yes | Derived from Torgau. Reactivated former code (licence plate liberalisation), issued again since 09.11.2012. |
| TIR | prefix | letters | Landkreis Tirschenreuth | Bayern | yes | Currently issued. |
| TO | prefix | letters | Landkreis Nordsachsen | Sachsen | yes | Derived from Torgau, Oschatz. Reactivated former code (licence plate liberalisation), issued again since 09.11.2012. |
| TÖL | prefix | letters | Landkreis Bad Tölz-Wolfratshausen | Bayern | yes | Currently issued. |
| TÖN | prefix | letters | Kreis Eiderstedt | Schleswig-Holstein | no | Discontinued (no longer issued since April 26, 1970); Processing: North Frisia registration authority. |
| TP | prefix | letters | Landkreis Uckermark | Brandenburg | yes | Derived from Templin. Reactivated former code (licence plate liberalisation), issued again since 03.04.2014. |
| TR | prefix | letters | Stadt Trier / Landkreis Trier-Saarburg | Rheinland-Pfalz | yes | Used by the city and district. |
| TS | prefix | letters | Landkreis Traunstein | Bayern | yes | Currently issued. |
| TT | prefix | letters | Bodenseekreis | Baden-Württemberg | yes | Derived from Tettnang. Reactivated former code (licence plate liberalisation), issued again since 03.02.2020. |
| TÜ | prefix | letters | Landkreis Tübingen | Baden-Württemberg | yes | Currently issued. |
| TUT | prefix | letters | Landkreis Tuttlingen | Baden-Württemberg | yes | Currently issued. |
| ÜB | prefix | letters | Bodenseekreis / Landkreis Ravensburg / Landkreis Sigmaringen | Baden-Württemberg | yes | Derived from Überlingen. Reactivated former code (licence plate liberalisation), issued again since 03.02.2020. Used by several registration districts. |
| UE | prefix | letters | Landkreis Uelzen | Niedersachsen | yes | Currently issued. |
| UEM | prefix | letters | Landkreis Vorpommern-Greifswald ohne die Stadt Greifswald | Mecklenburg-Vorpommern | yes | Derived from Ueckermünde. Reactivated former code (licence plate liberalisation), issued again since 14.03.2013. |
| UER | prefix | letters | Landkreis Vorpommern-Greifswald | Mecklenburg-Vorpommern | no | Still determined according to the KBA, but will not be issued. Former sign of the Uecker-Randow district, phased out. |
| UFF | prefix | letters | Landkreis Neustadt an der Aisch-Bad Windsheim | Bayern | yes | Derived from Uffenheim. Reactivated former code (licence plate liberalisation), issued again since 10.07.2013. |
| UH | prefix | letters | Unstrut-Hainich-Kreis | Thüringen | yes | Currently issued. |
| UL | prefix | letters | Stadt Ulm / Alb-Donau-Kreis | Baden-Württemberg | yes | Used by the city and district. |
| UM | prefix | letters | Landkreis Uckermark | Brandenburg | yes | Currently issued. |
| UN | prefix | letters | Kreis Unna | Nordrhein-Westfalen | yes | Currently issued. |
| USI | prefix | letters | Hochtaunuskreis | Hessen | yes | Derived from Usingen. Reactivated former code (licence plate liberalisation), issued again since 02.01.2013. |
| V | prefix | letters | Vogtlandkreis | Sachsen | yes | Currently issued. |
| VAI | prefix | letters | Landkreis Ludwigsburg | Baden-Württemberg | yes | Derived from Vaihingen. Reactivated former code (licence plate liberalisation), issued again since 14.07.2014. |
| VB | prefix | letters | Vogelsbergkreis | Hessen | yes | Currently issued. |
| VEC | prefix | letters | Landkreis Vechta | Niedersachsen | yes | Currently issued. |
| VER | prefix | letters | Landkreis Verden | Niedersachsen | yes | Currently issued. |
| VG | prefix | letters | Landkreis Vorpommern-Greifswald | Mecklenburg-Vorpommern | yes | Currently issued. |
| VIB | prefix | letters | Landkreis Landshut / Landkreis Mühldorf a.Inn / Landkreis Rottal-Inn | Bayern | yes | Derived from Vilsbiburg. Reactivated former code (licence plate liberalisation), issued again since 10.07.2013. Used by several registration districts. |
| VIE | prefix | letters | Kreis Viersen | Nordrhein-Westfalen | yes | Currently issued. |
| VIT | prefix | letters | Landkreis Regen | Bayern | yes | Derived from Viechtach. Reactivated former code (licence plate liberalisation), issued again since 01.03.2018. |
| VK | prefix | letters | Stadt Völklingen | Saarland | yes | Currently issued. |
| VL | prefix | letters | Landkreis Villingen | Baden-Württemberg | no | Discontinued (no longer issued since January 1, 1972); Processing: Registration authority Schwarzwald-Baar-Kreis. |
| VOF | prefix | letters | Landkreis Vilshofen | Bayern | no | Discontinued (no longer issued since May 1, 1973); Processing: Registration authorities Passau and Deggendorf. |
| VOH | prefix | letters | Landkreis Neustadt an der Waldnaab | Bayern | yes | Derived from Vohenstrauß. Reactivated former code (licence plate liberalisation), issued again since 10.07.2013. |
| VR | prefix | letters | Landkreis Vorpommern-Rügen ohne die Stadt Stralsund | Mecklenburg-Vorpommern | yes | Currently issued. |
| VS | prefix | letters | Schwarzwald-Baar-Kreis | Baden-Württemberg | yes | Derived from Villingen-Schwenningen. |
| W | prefix | letters | Stadt Wuppertal | Nordrhein-Westfalen | yes | Currently issued. |
| WA | prefix | letters | Landkreis Waldeck-Frankenberg | Hessen | yes | Reactivated former code (licence plate liberalisation), issued again since 04.11.2013. |
| WAF | prefix | letters | Kreis Warendorf | Nordrhein-Westfalen | yes | Currently issued. |
| WAK | prefix | letters | Wartburgkreis | Thüringen | yes | Currently issued. |
| WAN | prefix | letters | Stadt Herne | Nordrhein-Westfalen | yes | Derived from Wanne. Reactivated former code (licence plate liberalisation), issued again since 12.12.2012. |
| WAR | prefix | letters | Kreis Höxter | Nordrhein-Westfalen | yes | Derived from Warburg. Reactivated former code (licence plate liberalisation), issued again since 08.11.2019. |
| WAT | prefix | letters | Stadt Bochum | Nordrhein-Westfalen | yes | Derived from Wattenscheid. Reactivated former code (licence plate liberalisation), issued again since 14.11.2012. |
| WB | prefix | letters | Landkreis Wittenberg | Sachsen-Anhalt | yes | Currently issued. |
| WBG | prefix | letters | Stadt Wolfsburg | Niedersachsen | no | Set according to KBA, but not issued (Wolfsburg uses WOB). |
| WBS | prefix | letters | Landkreis Eichsfeld | Thüringen | yes | Derived from Worbis. Reactivated former code (licence plate liberalisation), issued again since 29.11.2012. |
| WD | prefix | letters | Kreis Wiedenbrück | Nordrhein-Westfalen | no | Discontinued (no longer issued since January 1, 1973); Processing: Gütersloh registration authority. |
| WDA | prefix | letters | Landkreis Zwickau | Sachsen | yes | Derived from Werdau. Reactivated former code (licence plate liberalisation), issued again since 09.11.2012. |
| WE | prefix | letters | Stadt Weimar | Thüringen | yes | Being phased out for the former district (handled by: registration authority Weimarer Land). |
| WEB | prefix | letters | Oberwesterwaldkreis | Rheinland-Pfalz | no | Discontinued (no longer issued since March 16, 1974); Processing: Westerwaldkreis registration authority. |
| WEG | prefix | letters | Landkreis Wegscheid | Bayern | no | Discontinued (no longer issued since May 1, 1973); Processing: Passau registration authority. |
| WEL | prefix | letters | Landkreis Limburg-Weilburg | Hessen | yes | Reactivated former code (licence plate liberalisation), issued again since 02.01.2013. |
| WEM | prefix | letters | Landkreis Wesermünde | Niedersachsen | no | Discontinued (no longer issued since April 5, 1978); Processing: Registration authority Cuxhaven. |
| WEN | prefix | letters | Stadt Weiden in der Oberpfalz | Bayern | yes | Currently issued. |
| WER | prefix | letters | Landkreis Augsburg / Landkreis Dillingen an der Donau | Bayern | yes | Derived from Wertingen. Reactivated former code (licence plate liberalisation), issued again since 10.07.2013. Used by several registration districts. |
| WES | prefix | letters | Kreis Wesel | Nordrhein-Westfalen | yes | Currently issued. |
| WF | prefix | letters | Landkreis Wolfenbüttel | Niedersachsen | yes | Currently issued. |
| WG | prefix | letters | Landkreis Ravensburg | Baden-Württemberg | yes | Derived from Wangen. Reactivated former code (licence plate liberalisation), issued again since 22.07.2020. |
| WHV | prefix | letters | Stadt Wilhelmshaven | Niedersachsen | yes | Currently issued. |
| WI | prefix | letters | Stadt Wiesbaden | Hessen | yes | Currently issued. |
| WIL | prefix | letters | Landkreis Bernkastel-Wittlich | Rheinland-Pfalz | yes | Currently issued. |
| WIS | prefix | letters | Landkreis Nordwestmecklenburg ohne die Stadt Wismar | Mecklenburg-Vorpommern | yes | Reactivated former code (licence plate liberalisation), issued again since 02.04.2013. |
| WIT | prefix | letters | Ennepe-Ruhr-Kreis | Nordrhein-Westfalen | yes | Derived from Witten. Reactivated former code (licence plate liberalisation), issued again since 14.11.2012. |
| WIZ | prefix | letters | Werra-Meißner-Kreis | Hessen | yes | Derived from Witzenhausen. Reactivated former code (licence plate liberalisation), issued again since 16.09.2013. |
| WK | prefix | letters | Landkreis Ostprignitz-Ruppin | Brandenburg | yes | Derived from Wittstock. Reactivated former code (licence plate liberalisation), issued again since 18.03.2013. |
| WL | prefix | letters | Landkreis Harburg | Niedersachsen | yes | Derived from Winsen (Luhe). |
| WLG | prefix | letters | Landkreis Vorpommern-Greifswald ohne die Stadt Greifswald | Mecklenburg-Vorpommern | yes | Derived from Wolgast. Reactivated former code (licence plate liberalisation), issued again since 14.03.2013. |
| WM | prefix | letters | Landkreis Weilheim-Schongau | Bayern | yes | Currently issued. |
| WMS | prefix | letters | Landkreis Börde | Sachsen-Anhalt | yes | Derived from Wolmirstedt. Reactivated former code (licence plate liberalisation), issued again since 27.11.2012. |
| WN | prefix | letters | Rems-Murr-Kreis | Baden-Württemberg | yes | Derived from Waiblingen. |
| WND | prefix | letters | Landkreis St. Wendel | Saarland | yes | Currently issued. |
| WO | prefix | letters | Stadt Worms | Rheinland-Pfalz | yes | Currently issued. |
| WOB | prefix | letters | Stadt Wolfsburg | Niedersachsen | yes | Currently issued. |
| WOH | prefix | letters | Landkreis Kassel | Hessen | yes | Derived from Wolfhagen. Reactivated former code (licence plate liberalisation), issued again since 02.01.2013. |
| WOL | prefix | letters | Landkreis Freudenstadt / Ortenaukreis | Baden-Württemberg | yes | Derived from Wolfach. Reactivated former code (licence plate liberalisation), issued again since 31.03.2014. Used by several registration districts. |
| WOR | prefix | letters | Landkreis Bad Tölz-Wolfratshausen / Landkreis München / Landkreis Starnberg | Bayern | yes | Reactivated former code (licence plate liberalisation), issued again since 10.07.2013. Used by several registration districts. |
| WOS | prefix | letters | Landkreis Freyung-Grafenau | Bayern | yes | Derived from Wolfstein. Reactivated former code (licence plate liberalisation), issued again since 10.07.2013. |
| WR | prefix | letters | Landkreis Harz | Sachsen-Anhalt | yes | Derived from Wernigerode. Reactivated former code (licence plate liberalisation), issued again since 27.11.2012. |
| WRN | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | yes | Derived from Waren. Reactivated former code (licence plate liberalisation), issued again since 18.03.2013. |
| WS | prefix | letters | Landkreis Mühldorf a.Inn / Landkreis Rosenheim | Bayern | yes | Derived from Wasserburg. Reactivated former code (licence plate liberalisation), issued again since 10.07.2013. Used by several registration districts. |
| WSF | prefix | letters | Burgenlandkreis | Sachsen-Anhalt | yes | Derived from Weißenfels. Reactivated former code (licence plate liberalisation), issued again since 27.11.2012. |
| WST | prefix | letters | Landkreis Ammerland | Niedersachsen | yes | Derived from Westerstede. |
| WSW | prefix | letters | Landkreis Görlitz | Sachsen | yes | Derived from Weißwasser. Reactivated former code (licence plate liberalisation), issued again since 09.11.2012. |
| WT | prefix | letters | Landkreis Waldshut | Baden-Württemberg | yes | Currently issued. |
| WTL | prefix | letters | Landkreis Osnabrück | Niedersachsen | yes | Derived from Wittlage. Reactivated former code (licence plate liberalisation), issued again since 11.06.2018. |
| WTM | prefix | letters | Landkreis Wittmund | Niedersachsen | yes | Currently issued. |
| WÜ | prefix | letters | Stadt Würzburg / Landkreis Würzburg | Bayern | yes | Used by the city and district. |
| WUG | prefix | letters | Landkreis Weißenburg-Gunzenhausen | Bayern | yes | Currently issued. |
| WÜM | prefix | letters | Landkreis Cham | Bayern | yes | Derived from Waldmünchen. Reactivated former code (licence plate liberalisation), issued again since 10.07.2013. |
| WUN | prefix | letters | Landkreis Wunsiedel im Fichtelgebirge | Bayern | yes | Currently issued. |
| WUR | prefix | letters | Landkreis Leipzig | Sachsen | yes | Derived from Wurzen. Reactivated former code (licence plate liberalisation), issued again since 09.11.2012. |
| WW | prefix | letters | Westerwaldkreis | Rheinland-Pfalz | yes | Currently issued. |
| WZ | prefix | letters | Lahn-Dill-Kreis | Hessen | yes | Derived from Wetzlar. Reactivated former code (licence plate liberalisation), issued again since 01.07.2012. |
| WZL | prefix | letters | Landkreis Börde | Sachsen-Anhalt | yes | Derived from Wanzleben. Reactivated former code (licence plate liberalisation), issued again since 27.11.2012. |
| Z | prefix | letters | Landkreis Zwickau | Sachsen | yes | Currently issued. |
| ZE | prefix | letters | Landkreis Anhalt-Bitterfeld | Sachsen-Anhalt | yes | Derived from Zerbst. Reactivated former code (licence plate liberalisation), issued again since 27.11.2012. |
| ZEL | prefix | letters | Landkreis Cochem-Zell | Rheinland-Pfalz | yes | Reactivated former code (licence plate liberalisation), issued again since 15.11.2012. |
| ZI | prefix | letters | Landkreis Görlitz | Sachsen | yes | Derived from Zittau. Reactivated former code (licence plate liberalisation), issued again since 09.11.2012. |
| ZIG | prefix | letters | Schwalm-Eder-Kreis | Hessen | yes | Derived from Ziegenhain. Reactivated former code (licence plate liberalisation), issued again since 16.03.2015. |
| ZP | prefix | letters | Erzgebirgskreis | Sachsen | yes | Derived from Zschopau. Reactivated former code (licence plate liberalisation), issued again since 09.11.2012. |
| ZR | prefix | letters | Landkreis Greiz | Thüringen | yes | Derived from Zeulenroda. Reactivated former code (licence plate liberalisation), issued again since 29.11.2012. |
| ZS | prefix | letters | Landkreis Teltow-Fläming | Brandenburg | yes | Derived from Zossen. Reactivated former code (licence plate liberalisation), issued again since 03.03.2025. |
| ZW | prefix | letters | Stadt Zweibrücken / Landkreis Südwestpfalz | Rheinland-Pfalz | yes | Used by the city and district. |
| ZZ | prefix | letters | Burgenlandkreis | Sachsen-Anhalt | yes | Derived from Zeitz. Reactivated former code (licence plate liberalisation), issued again since 27.11.2012. |
