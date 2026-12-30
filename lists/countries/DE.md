# Germany (DE)

- Continent: Europe
- Records: 769 (714 active, 55 inactive)
- Data: [`DE.json`](../../data/countries/DE.json)
- Notes: [`DE.md`](../../notes/DE.md)
- Sources: [`DE.md`](../../sources/DE.md)

## Further information

# Germany (DE)

## System

- The distinguishing code (1–3 letters, which may include Ä, Ö, Ü) comes first and denotes the registration district (rural district or independent city).
- Since 1 November 2012, a district has been allowed to issue several codes (license plate liberalization, “former plate codes”). A code may also belong to several districts.

## State of the data

769 codes: 714 active, 55 inactive.

- Inactive: 52 codes being phased out, plus OVP, UER and WBG (according to the KBA, designated but not issued).
- 28 active codes are additionally being phased out in a former district (e.g. AM, C, L, HZ). This is noted in `notes`.

## Modelling

- One object per code. Multiple districts are listed in `region_name` separated by “ / ”; for BK, two federal states are also listed in `parent_region`.
- Past abolitions of a still-active code in individual former districts (apart from those listed by the KBA) are not recorded.

## Special cases

- SNH: active again since 01.10.2026 (still listed as being phased out in the KBA list of 16.04.2026).
- VIB: district of Mühldorf a.Inn added (documented as having been issued since 02.01.2019; missing from the KBA list).
- MU (district of Munich, since 19.01.2026) and MUC (city of Munich) are new codes.
- BU, SPR, NRÜ: return in the Region Hannover announced for 2027; still `is_active: false`.

## Excluded

- Federal, state, police, military and diplomatic plates (BD, BP, BW, BWL, BYL, BBL, HEL, LSA, LSN, MVL, NL, NRW, RPL, SAL, SH, THL, THW, X, Y, 0).
- ROH (Rotenburg in Hannover): all plates exchanged in 1995.
- Pre-1956 plates and GDR plates.
- “AG”: empty record in a Wikipedia list, with no evidence.

## Gaps

- The latest KBA list (as of 05.12.2026) could not be retrieved. The text of the edition of 16.04.2026 was used; only section A was compared with the version of 05.12.2026 (identical).
- Data on reintroduction and abolition, as well as “Derived from”, come solely from Wikipedia.

## Sources

# Sources DE (retrieved 30.12.2026)

## Official

- KBA, “Kfz-Kennzeichen und auslaufende Kennzeichen in Deutschland”, as of 16.04.2026: https://www.kba.de/SharedDocs/Downloads/DE/Presse/kfz_kennzeichenliste_faltblatt.pdf?__blob=publicationFile&v=24
- KBA, overview from A to Z, as of 05.12.2026 (only section A could be retrieved): https://www.kba.de/DE/Service/Kennzeichen/kennzeichen_node.html
- Bundesanzeiger, DT and LE (search excerpt): https://www.bundesanzeiger.de/pub/publication/f3Kk9pI19sEw8ShV1dx/content/f3Kk9pI19sEw8ShV1dx/BAnz%20AT%2004.05.2026%20B3.pdf
- Rhein-Neckar-Kreis, SNH: https://www.rhein-neckar-kreis.de/altkennzeichen-snh-ist-zurueck
- Landkreis München, MU: https://www.landkreis-muenchen.de/artikel/start-fuer-mu-neues-kfz-kennzeichen-ab-januar/

## Wikipedia (de)

- https://de.wikipedia.org/wiki/Liste_der_Kfz-Kennzeichen_in_Deutschland
- https://de.wikipedia.org/wiki/Liste_aller_Kfz-Kennzeichen_der_Bundesrepublik_Deutschland
- https://de.wikipedia.org/wiki/Liste_der_deutschen_Kfz-Kennzeichen,_die_nicht_mehr_ausgegeben_werden
- https://de.wikipedia.org/wiki/G%C3%BCltigkeitsbeginn_der_deutschen_Kfz-Kennzeichen
- https://de.wikipedia.org/wiki/Kennzeichenliberalisierung

## Press

- VIB in the district of Mühldorf: https://news.muehldorf-tv.de/Newsarchiv/news2019/201901/MT_G0119001.html
- BU, SPR, NRÜ: https://www.radio-hannover.de/hannover-news/springe-neustadt-burgdorf-gruenes-licht-fuer-altkennzeichen

## License plate codes

| Code | Position | Type | Region | Parent region | Active | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| A | prefix | letters | Stadt Augsburg / Landkreis Augsburg | Bayern | yes | Used by the city and the district. |
| AA | prefix | letters | Ostalbkreis | Baden-Württemberg | yes | Derived from Aalen. |
| AB | prefix | letters | Stadt Aschaffenburg / Landkreis Aschaffenburg | Bayern | yes | Used by the city and the district. |
| ABG | prefix | letters | Landkreis Altenburger Land | Thüringen | yes | Currently assigned. |
| ABI | prefix | letters | Landkreis Anhalt-Bitterfeld | Sachsen-Anhalt | yes | Currently assigned. |
| AC | prefix | letters | Städteregion Aachen | Nordrhein-Westfalen | yes | Currently assigned. |
| AE | prefix | letters | Vogtlandkreis | Sachsen | yes | Derived from Auerbach. Reactivated former plate code (license plate liberalization), issued again since 09.11.2012. |
| AH | prefix | letters | Kreis Borken | Nordrhein-Westfalen | yes | Derived from Ahaus. Reactivated former plate code (license plate liberalization), issued again since 01.02.2013. |
| AIB | prefix | letters | Landkreis München / Landkreis Rosenheim | Bayern | yes | Derived from Bad Aibling. Reactivated former plate code (license plate liberalization), issued again since 10.07.2013. Used by several registration districts. |
| AIC | prefix | letters | Landkreis Aichach-Friedberg | Bayern | yes | Currently assigned. |
| AK | prefix | letters | Landkreis Altenkirchen (Westerwald) | Rheinland-Pfalz | yes | Currently assigned. |
| AL | prefix | letters | Landkreis Altena | Nordrhein-Westfalen | no | Being phased out (no longer issued since 01.01.1969); administered by the Märkischer Kreis registration authority. |
| ALF | prefix | letters | Landkreis Hildesheim | Niedersachsen | yes | Derived from Alfeld. Reactivated former plate code (license plate liberalization), issued again since 15.11.2012. |
| ALS | prefix | letters | Landkreis Alsfeld | Hessen | no | Being phased out (no longer issued since 12.02.1979); administered by the Vogelsbergkreis registration authority. |
| ALZ | prefix | letters | Landkreis Aschaffenburg | Bayern | yes | Derived from Alzenau. Reactivated former plate code (license plate liberalization), issued again since 11.07.2013. |
| AM | prefix | letters | Stadt Amberg | Bayern | yes | Being phased out for the former district (administered by the Amberg-Sulzbach registration authority). |
| AN | prefix | letters | Stadt Ansbach / Landkreis Ansbach | Bayern | yes | Used by the city and the district. |
| ANA | prefix | letters | Erzgebirgskreis | Sachsen | yes | Derived from Annaberg. Reactivated former plate code (license plate liberalization), issued again since 09.11.2012. |
| ANG | prefix | letters | Landkreis Uckermark | Brandenburg | yes | Derived from Angermünde. Reactivated former plate code (license plate liberalization), issued again since 03.04.2014. |
| ANK | prefix | letters | Landkreis Vorpommern-Greifswald ohne die Stadt Greifswald | Mecklenburg-Vorpommern | yes | Derived from Anklam. Reactivated former plate code (license plate liberalization), issued again since 14.03.2013. |
| AÖ | prefix | letters | Landkreis Altötting | Bayern | yes | Currently assigned. |
| AP | prefix | letters | Landkreis Weimarer Land | Thüringen | yes | Derived from Apolda. |
| APD | prefix | letters | Landkreis Weimarer Land | Thüringen | yes | Derived from Apolda. Reactivated former plate code (license plate liberalization), issued again since 29.11.2012. |
| AR | prefix | letters | Kreis Arnsberg | Nordrhein-Westfalen | no | Being phased out (no longer issued since 01.01.1975); administered by the Hochsauerlandkreis registration authority. |
| ARN | prefix | letters | Ilm-Kreis | Thüringen | yes | Derived from Arnstadt. Reactivated former plate code (license plate liberalization), issued again since 29.11.2012. |
| ART | prefix | letters | Kyffhäuserkreis | Thüringen | yes | Derived from Artern. Reactivated former plate code (license plate liberalization), issued again since 29.11.2012. |
| AS | prefix | letters | Landkreis Amberg-Sulzbach | Bayern | yes | Currently assigned. |
| ASD | prefix | letters | Landkreis Aschendorf-Hümmling | Niedersachsen | no | Being phased out (no longer issued since 05.04.1978); administered by the Emsland registration authority. |
| ASL | prefix | letters | Salzlandkreis | Sachsen-Anhalt | yes | Derived from Aschersleben. Reactivated former plate code (license plate liberalization), issued again since 27.11.2012. |
| ASZ | prefix | letters | Erzgebirgskreis | Sachsen | yes | Derived from Aue, Schwarzenberg. Reactivated former plate code (license plate liberalization), issued again since 09.11.2012. |
| AT | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | yes | Derived from Altentreptow. Reactivated former plate code (license plate liberalization), issued again since 18.03.2013. |
| AU | prefix | letters | Erzgebirgskreis | Sachsen | yes | Derived from Aue. Reactivated former plate code (license plate liberalization), issued again since 09.11.2012. |
| AUR | prefix | letters | Landkreis Aurich | Niedersachsen | yes | Currently assigned. |
| AW | prefix | letters | Landkreis Ahrweiler | Rheinland-Pfalz | yes | Currently assigned. |
| AZ | prefix | letters | Landkreis Alzey-Worms | Rheinland-Pfalz | yes | Currently assigned. |
| AZE | prefix | letters | Landkreis Anhalt-Bitterfeld | Sachsen-Anhalt | yes | Derived from Anhalt-Zerbst. Reactivated former plate code (license plate liberalization), issued again since 27.11.2012. |
| B | prefix | letters | Berlin | Berlin | yes | Currently assigned. |
| BA | prefix | letters | Stadt Bamberg / Landkreis Bamberg | Bayern | yes | Used by the city and the district. |
| BAD | prefix | letters | Stadt Baden-Baden | Baden-Württemberg | yes | Currently assigned. |
| BAR | prefix | letters | Landkreis Barnim | Brandenburg | yes | Currently assigned. |
| BB | prefix | letters | Landkreis Böblingen | Baden-Württemberg | yes | Currently assigned. |
| BBG | prefix | letters | Salzlandkreis | Sachsen-Anhalt | yes | Derived from Bernburg. Reactivated former plate code (license plate liberalization), issued again since 27.11.2012. |
| BC | prefix | letters | Landkreis Biberach | Baden-Württemberg | yes | Currently assigned. |
| BCH | prefix | letters | Neckar-Odenwald-Kreis | Baden-Württemberg | yes | Derived from Buchen. Reactivated former plate code (license plate liberalization), issued again since 25.02.2013. |
| BE | prefix | letters | Kreis Warendorf | Nordrhein-Westfalen | yes | Derived from Beckum. Reactivated former plate code (license plate liberalization), issued again since 22.04.2014. |
| BED | prefix | letters | Landkreis Mittelsachsen | Sachsen | yes | Derived from Brand-Erbisdorf. Reactivated former plate code (license plate liberalization), issued again since 09.11.2012. |
| BEI | prefix | letters | Landkreis Beilngries | Bayern | no | Being phased out (no longer issued since 04.08.1974); administered by the Eichstätt registration authority. |
| BEL | prefix | letters | Landkreis Potsdam-Mittelmark | Brandenburg | yes | Derived from Bad Belzig. Reactivated former plate code (license plate liberalization), issued again since 05.11.2025. |
| BER | prefix | letters | Landkreis Barnim | Brandenburg | yes | Derived from Bernau. Reactivated former plate code (license plate liberalization), issued again since 19.03.2013. |
| BF | prefix | letters | Kreis Steinfurt | Nordrhein-Westfalen | yes | Derived from Burgsteinfurt. Reactivated former plate code (license plate liberalization), issued again since 03.07.2013. |
| BGD | prefix | letters | Landkreis Berchtesgadener Land | Bayern | yes | Reactivated former plate code (license plate liberalization), issued again since 15.09.2016. |
| BGL | prefix | letters | Landkreis Berchtesgadener Land | Bayern | yes | Currently assigned. |
| BH | prefix | letters | Ortenaukreis / Landkreis Rastatt | Baden-Württemberg | yes | Derived from Bühl. Reactivated former plate code (license plate liberalization), issued again since 09.12.2013. Used by several registration districts. |
| BI | prefix | letters | Stadt Bielefeld | Nordrhein-Westfalen | yes | Currently assigned. |
| BID | prefix | letters | Landkreis Marburg-Biedenkopf | Hessen | yes | Reactivated former plate code (license plate liberalization), issued again since 02.01.2013. |
| BIN | prefix | letters | Landkreis Mainz-Bingen | Rheinland-Pfalz | yes | Reactivated former plate code (license plate liberalization), issued again since 15.11.2012. |
| BIR | prefix | letters | Landkreis Birkenfeld | Rheinland-Pfalz | yes | Currently assigned. |
| BIT | prefix | letters | Eifelkreis Bitburg-Prüm | Rheinland-Pfalz | yes | Currently assigned. |
| BIW | prefix | letters | Landkreis Bautzen | Sachsen | yes | Derived from Bischofswerda. Reactivated former plate code (license plate liberalization), issued again since 09.11.2012. |
| BK | prefix | letters | Rems-Murr-Kreis / Landkreis Schwäbisch Hall / Landkreis Börde | Baden-Württemberg / Sachsen-Anhalt | yes | Code of the district of Börde since 01.10.2007; back in the Rems-Murr-Kreis since 02.12.2013 as the former plate code of Backnang, and also in the district of Schwäbisch Hall since 01.09.2018. |
| BKS | prefix | letters | Landkreis Bernkastel-Wittlich | Rheinland-Pfalz | yes | Reactivated former plate code (license plate liberalization), issued again since 26.11.2012. |
| BL | prefix | letters | Zollernalbkreis | Baden-Württemberg | yes | Derived from Balingen. |
| BLB | prefix | letters | Kreis Siegen-Wittgenstein | Nordrhein-Westfalen | yes | Derived from Bad Berleburg. Reactivated former plate code (license plate liberalization), issued again since 13.11.2012. |
| BLK | prefix | letters | Burgenlandkreis | Sachsen-Anhalt | yes | Currently assigned. |
| BM | prefix | letters | Rhein-Erft-Kreis | Nordrhein-Westfalen | yes | Derived from Bergheim. |
| BN | prefix | letters | Stadt Bonn | Nordrhein-Westfalen | yes | Currently assigned. |
| BNA | prefix | letters | Landkreis Leipzig | Sachsen | yes | Derived from Borna. Reactivated former plate code (license plate liberalization), issued again since 09.11.2012. |
| BO | prefix | letters | Stadt Bochum | Nordrhein-Westfalen | yes | Currently assigned. |
| BÖ | prefix | letters | Landkreis Börde | Sachsen-Anhalt | yes | Reactivated former plate code (license plate liberalization), issued again since 27.11.2012. |
| BOG | prefix | letters | Landkreis Straubing-Bogen | Bayern | yes | Reactivated former plate code (license plate liberalization), issued again since 02.07.2018. |
| BOH | prefix | letters | Kreis Borken | Nordrhein-Westfalen | yes | Derived from Bocholt. Reactivated former plate code (license plate liberalization), issued again since 01.02.2013. |
| BOR | prefix | letters | Kreis Borken | Nordrhein-Westfalen | yes | Currently assigned. |
| BOT | prefix | letters | Stadt Bottrop | Nordrhein-Westfalen | yes | Currently assigned. |
| BR | prefix | letters | Landkreis Karlsruhe | Baden-Württemberg | yes | Derived from Bruchsal. Reactivated former plate code (license plate liberalization), issued again since 03.02.2025. |
| BRA | prefix | letters | Landkreis Wesermarsch | Niedersachsen | yes | Derived from Brake. |
| BRB | prefix | letters | Stadt Brandenburg an der Havel | Brandenburg | yes | Being phased out for the former district (administered by the Potsdam-Mittelmark registration authority). |
| BRG | prefix | letters | Landkreis Jerichower Land | Sachsen-Anhalt | yes | Derived from Burg. Reactivated former plate code (license plate liberalization), issued again since 27.11.2012. |
| BRI | prefix | letters | Kreis Brilon | Nordrhein-Westfalen | no | Being phased out (no longer issued since 01.01.1975); administered by the Hochsauerlandkreis registration authority. |
| BRK | prefix | letters | Landkreis Bad Kissingen | Bayern | yes | Derived from Bad Brückenau. Reactivated former plate code (license plate liberalization), issued again since 10.07.2013. |
| BRL | prefix | letters | Landkreis Goslar | Niedersachsen | yes | Derived from Braunlage. Reactivated former plate code (license plate liberalization), issued again since 15.11.2012. |
| BRV | prefix | letters | Landkreis Rotenburg (Wümme) | Niedersachsen | yes | Derived from Bremervörde. Reactivated former plate code (license plate liberalization), issued again since 15.11.2012. |
| BS | prefix | letters | Stadt Braunschweig | Niedersachsen | yes | Currently assigned. |
| BSB | prefix | letters | Landkreis Osnabrück | Niedersachsen | yes | Derived from Bersenbrück. Reactivated former plate code (license plate liberalization), issued again since 11.06.2018. |
| BSK | prefix | letters | Landkreis Oder-Spree | Brandenburg | yes | Derived from Beeskow. Reactivated former plate code (license plate liberalization), issued again since 01.09.2017. |
| BT | prefix | letters | Stadt Bayreuth / Landkreis Bayreuth | Bayern | yes | Used by the city and the district. |
| BTF | prefix | letters | Landkreis Anhalt-Bitterfeld | Sachsen-Anhalt | yes | Reactivated former plate code (license plate liberalization), issued again since 27.11.2012. |
| BU | prefix | letters | Landkreis Burgdorf | Niedersachsen | no | Being phased out (no longer issued since 01.03.1974); administered by the Region Hannover registration authority. Reintroduction in the Region Hannover announced (expected in 2027), not yet issued. |
| BÜD | prefix | letters | Wetteraukreis | Hessen | yes | Derived from Büdingen. Reactivated former plate code (license plate liberalization), issued again since 02.01.2013. |
| BUL | prefix | letters | Landkreis Amberg-Sulzbach / Landkreis Schwandorf | Bayern | yes | Derived from Burglengenfeld. Reactivated former plate code (license plate liberalization), issued again since 10.07.2013. Used by several registration districts. |
| BÜR | prefix | letters | Kreis Paderborn | Nordrhein-Westfalen | yes | Derived from Büren. Reactivated former plate code (license plate liberalization), issued again since 24.11.2014. |
| BÜS | prefix | letters | Gemeinde Büsingen am Hochrhein | Baden-Württemberg | yes | Only the municipality of Büsingen am Hochrhein (German exclave in Switzerland). |
| BÜZ | prefix | letters | Landkreis Rostock | Mecklenburg-Vorpommern | yes | Derived from Bützow. Reactivated former plate code (license plate liberalization), issued again since 18.03.2013. |
| BZ | prefix | letters | Landkreis Bautzen | Sachsen | yes | Currently assigned. |
| BZA | prefix | letters | Landkreis Bergzabern | Rheinland-Pfalz | no | Being phased out (no longer issued since 07.06.1969); administered by the Südliche Weinstraße registration authority. |
| C | prefix | letters | Stadt Chemnitz | Sachsen | yes | Being phased out for the former district (administered by the Zwickau registration authority). |
| CA | prefix | letters | Landkreis Oberspreewald-Lausitz | Brandenburg | yes | Derived from Calau. Reactivated former plate code (license plate liberalization), issued again since 15.03.2013. |
| CAS | prefix | letters | Kreis Recklinghausen | Nordrhein-Westfalen | yes | Derived from Castrop. Reactivated former plate code (license plate liberalization), issued again since 13.11.2012. |
| CB | prefix | letters | Stadt Cottbus | Brandenburg | yes | Being phased out for the former district (administered by the Spree-Neiße registration authority). |
| CE | prefix | letters | Landkreis Celle | Niedersachsen | yes | Currently assigned. |
| CHA | prefix | letters | Landkreis Cham | Bayern | yes | Currently assigned. |
| CLP | prefix | letters | Landkreis Cloppenburg | Niedersachsen | yes | Currently assigned. |
| CLZ | prefix | letters | Landkreis Goslar | Niedersachsen | yes | Derived from Clausthal-Zellerfeld. Reactivated former plate code (license plate liberalization), issued again since 15.11.2012. |
| CO | prefix | letters | Stadt Coburg / Landkreis Coburg | Bayern | yes | Used by the city and the district. Issued by the Zweckverband Zulassungsstelle Coburg. |
| COC | prefix | letters | Landkreis Cochem-Zell | Rheinland-Pfalz | yes | Currently assigned. |
| COE | prefix | letters | Kreis Coesfeld | Nordrhein-Westfalen | yes | Currently assigned. |
| CR | prefix | letters | Landkreis Schwäbisch Hall | Baden-Württemberg | yes | Derived from Crailsheim. Reactivated former plate code (license plate liberalization), issued again since 28.03.2014. |
| CUX | prefix | letters | Landkreis Cuxhaven | Niedersachsen | yes | Currently assigned. |
| CW | prefix | letters | Landkreis Calw | Baden-Württemberg | yes | Currently assigned. |
| D | prefix | letters | Stadt Düsseldorf | Nordrhein-Westfalen | yes | Currently assigned. |
| DA | prefix | letters | Stadt Darmstadt / Landkreis Darmstadt-Dieburg | Hessen | yes | Used by the city and the district. |
| DAH | prefix | letters | Landkreis Dachau | Bayern | yes | Currently assigned. |
| DAN | prefix | letters | Landkreis Lüchow-Dannenberg | Niedersachsen | yes | Currently assigned. |
| DAU | prefix | letters | Landkreis Vulkaneifel | Rheinland-Pfalz | yes | Derived from Daun. |
| DBR | prefix | letters | Landkreis Rostock | Mecklenburg-Vorpommern | yes | Derived from Doberan. Reactivated former plate code (license plate liberalization), issued again since 18.03.2013. |
| DD | prefix | letters | Stadt Dresden | Sachsen | yes | Also used by the Saxony police. |
| DE | prefix | letters | Stadt Dessau-Roßlau | Sachsen-Anhalt | yes | Currently assigned. |
| DEG | prefix | letters | Landkreis Deggendorf | Bayern | yes | Currently assigned. |
| DEL | prefix | letters | Stadt Delmenhorst | Niedersachsen | yes | Currently assigned. |
| DGF | prefix | letters | Landkreis Dingolfing-Landau | Bayern | yes | Currently assigned. |
| DH | prefix | letters | Landkreis Diepholz | Niedersachsen | yes | Currently assigned. |
| DI | prefix | letters | Landkreis Darmstadt-Dieburg | Hessen | yes | Reactivated former plate code (license plate liberalization), issued again since 02.01.2013. |
| DIL | prefix | letters | Lahn-Dill-Kreis | Hessen | yes | Derived from Dillenburg. Reactivated former plate code (license plate liberalization), issued again since 02.05.2014. |
| DIN | prefix | letters | Kreis Wesel | Nordrhein-Westfalen | yes | Derived from Dinslaken. Reactivated former plate code (license plate liberalization), issued again since 03.12.2012. |
| DIZ | prefix | letters | Rhein-Lahn-Kreis | Rheinland-Pfalz | yes | Derived from Diez. Reactivated former plate code (license plate liberalization), issued again since 08.07.2013. |
| DKB | prefix | letters | Landkreis Ansbach | Bayern | yes | Derived from Dinkelsbühl. Reactivated former plate code (license plate liberalization), issued again since 10.07.2013. |
| DL | prefix | letters | Landkreis Mittelsachsen | Sachsen | yes | Derived from Döbeln. Reactivated former plate code (license plate liberalization), issued again since 09.11.2012. |
| DLG | prefix | letters | Landkreis Dillingen an der Donau | Bayern | yes | Currently assigned. |
| DM | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | yes | Derived from Demmin. Available as an option since 22.07.2013 under license plate liberalization. |
| DN | prefix | letters | Kreis Düren | Nordrhein-Westfalen | yes | Currently assigned. |
| DO | prefix | letters | Stadt Dortmund | Nordrhein-Westfalen | yes | Currently assigned. |
| DON | prefix | letters | Landkreis Donau-Ries | Bayern | yes | Derived from Donauwörth. |
| DS | prefix | letters | Schwarzwald-Baar-Kreis | Baden-Württemberg | yes | Derived from Donaueschingen. Reactivated former plate code (license plate liberalization), issued again since 16.09.2024. |
| DT | prefix | letters | Kreis Lippe | Nordrhein-Westfalen | yes | Derived from Detmold. Reactivated former plate code (license plate liberalization), issued again since 25.04.2026. |
| DU | prefix | letters | Stadt Duisburg | Nordrhein-Westfalen | yes | Currently assigned. |
| DUD | prefix | letters | Landkreis Göttingen ohne die Stadt Göttingen | Niedersachsen | yes | Derived from Duderstadt. Reactivated former plate code (license plate liberalization), issued again since 15.11.2012. |
| DÜW | prefix | letters | Landkreis Bad Dürkheim | Rheinland-Pfalz | yes | Currently assigned. |
| DW | prefix | letters | Landkreis Sächsische Schweiz-Osterzgebirge | Sachsen | yes | Derived from Dippoldiswalde. Reactivated former plate code (license plate liberalization), issued again since 12.11.2012. |
| DZ | prefix | letters | Landkreis Nordsachsen | Sachsen | yes | Derived from Delitzsch. Reactivated former plate code (license plate liberalization), issued again since 09.11.2012. |
| E | prefix | letters | Stadt Essen | Nordrhein-Westfalen | yes | Currently assigned. |
| EA | prefix | letters | Wartburgkreis | Thüringen | yes | Derived from Eisenach. Available as an option since 01.07.2021 under license plate liberalization. |
| EB | prefix | letters | Landkreis Nordsachsen | Sachsen | yes | Derived from Eilenburg. Reactivated former plate code (license plate liberalization), issued again since 09.11.2012. |
| EBE | prefix | letters | Landkreis Ebersberg | Bayern | yes | Currently assigned. |
| EBN | prefix | letters | Landkreis Haßberge | Bayern | yes | Derived from Ebern. Reactivated former plate code (license plate liberalization), issued again since 01.04.2014. |
| EBS | prefix | letters | Landkreis Bayreuth / Landkreis Forchheim / Landkreis Kulmbach | Bayern | yes | Derived from Ebermannstadt. Reactivated former plate code (license plate liberalization), issued again since 10.07.2013. Used by several registration districts. |
| ECK | prefix | letters | Kreis Rendsburg-Eckernförde | Schleswig-Holstein | yes | Reactivated former plate code (license plate liberalization), issued again since 15.11.2012. |
| ED | prefix | letters | Landkreis Erding | Bayern | yes | Currently assigned. |
| EE | prefix | letters | Landkreis Elbe-Elster | Brandenburg | yes | Currently assigned. |
| EF | prefix | letters | Stadt Erfurt | Thüringen | yes | Being phased out for the former district (administered by the Sömmerda registration authority). |
| EG | prefix | letters | Landkreis Rottal-Inn | Bayern | yes | Derived from Eggenfelden. Reactivated former plate code (license plate liberalization), issued again since 10.07.2013. |
| EH | prefix | letters | Landkreis Oder-Spree | Brandenburg | yes | Derived from Eisenhüttenstadt. Reactivated former plate code (license plate liberalization), issued again since 01.09.2017. |
| EHI | prefix | letters | Landkreis Ehingen | Baden-Württemberg | no | Being phased out (no longer issued since 01.01.1973); administered by the Alb-Donau-Kreis registration authority. |
| EI | prefix | letters | Landkreis Eichstätt | Bayern | yes | Currently assigned. |
| EIC | prefix | letters | Landkreis Eichsfeld | Thüringen | yes | Currently assigned. |
| EIH | prefix | letters | Stadt Eichstätt / Landkreis Eichstätt | Bayern | no | Being phased out (no longer issued since 12.02.1979); administered by the Eichstätt registration authority. |
| EIL | prefix | letters | Landkreis Mansfeld-Südharz | Sachsen-Anhalt | yes | Derived from Eisleben. Reactivated former plate code (license plate liberalization), issued again since 27.11.2012. |
| EIN | prefix | letters | Landkreis Northeim | Niedersachsen | yes | Derived from Einbeck. Reactivated former plate code (license plate liberalization), issued again since 15.11.2012. |
| EIS | prefix | letters | Saale-Holzland-Kreis | Thüringen | yes | Derived from Eisenberg. Reactivated former plate code (license plate liberalization), issued again since 29.11.2012. |
| EL | prefix | letters | Landkreis Emsland | Niedersachsen | yes | Currently assigned. |
| EM | prefix | letters | Landkreis Emmendingen | Baden-Württemberg | yes | Currently assigned. |
| EMD | prefix | letters | Stadt Emden | Niedersachsen | yes | Currently assigned. |
| EMS | prefix | letters | Rhein-Lahn-Kreis | Rheinland-Pfalz | yes | Derived from Bad Ems. |
| EN | prefix | letters | Ennepe-Ruhr-Kreis | Nordrhein-Westfalen | yes | Currently assigned. |
| ER | prefix | letters | Stadt Erlangen | Bayern | yes | Being phased out for the former district (administered by the Erlangen-Höchstadt registration authority). |
| ERB | prefix | letters | Odenwaldkreis | Hessen | yes | Derived from Erbach. |
| ERH | prefix | letters | Landkreis Erlangen-Höchstadt | Bayern | yes | Currently assigned. |
| ERK | prefix | letters | Kreis Heinsberg | Nordrhein-Westfalen | yes | Derived from Erkelenz. Reactivated former plate code (license plate liberalization), issued again since 02.09.2013. |
| ERZ | prefix | letters | Erzgebirgskreis | Sachsen | yes | Derived from Erzgebirge. |
| ES | prefix | letters | Landkreis Esslingen | Baden-Württemberg | yes | Currently assigned. |
| ESA | prefix | letters | Landkreis Eisenach | Thüringen | no | Being phased out (no longer issued since 01.02.1995); administered by the Wartburgkreis registration authority. |
| ESB | prefix | letters | Landkreis Amberg-Sulzbach / Landkreis Bayreuth / Landkreis Neustadt an der Waldnaab / Landkreis Nürnberger Land | Bayern | yes | Derived from Eschenbach. Reactivated former plate code (license plate liberalization), issued again since 10.07.2013. Used by several registration districts. |
| ESW | prefix | letters | Werra-Meißner-Kreis | Hessen | yes | Derived from Eschwege. |
| EU | prefix | letters | Kreis Euskirchen | Nordrhein-Westfalen | yes | Currently assigned. |
| EUT | prefix | letters | Kreis Eutin | Schleswig-Holstein | no | Being phased out (no longer issued since 26.04.1970); administered by the Ostholstein registration authority. |
| EW | prefix | letters | Landkreis Barnim | Brandenburg | yes | Derived from Eberswalde. Reactivated former plate code (license plate liberalization), issued again since 19.03.2013. |
| F | prefix | letters | Stadt Frankfurt am Main | Hessen | yes | Currently assigned. |
| FAL | prefix | letters | Landkreis Fallingbostel / Landkreis Soltau-Fallingbostel | Niedersachsen | no | Being phased out (no longer issued since 15.01.1981); administered by the Heidekreis registration authority. |
| FB | prefix | letters | Wetteraukreis | Hessen | yes | Derived from Friedberg. |
| FD | prefix | letters | Landkreis Fulda | Hessen | yes | Currently assigned. |
| FDB | prefix | letters | Landkreis Aichach-Friedberg | Bayern | yes | Reactivated former plate code (license plate liberalization), issued again since 11.07.2013. |
| FDS | prefix | letters | Landkreis Freudenstadt | Baden-Württemberg | yes | Currently assigned. |
| FEU | prefix | letters | Landkreis Ansbach | Bayern | yes | Derived from Feuchtwangen. Reactivated former plate code (license plate liberalization), issued again since 10.07.2013. |
| FF | prefix | letters | Stadt Frankfurt (Oder) | Brandenburg | yes | Currently assigned. |
| FFB | prefix | letters | Landkreis Fürstenfeldbruck | Bayern | yes | Currently assigned. |
| FG | prefix | letters | Landkreis Mittelsachsen | Sachsen | yes | Derived from Freiberg. |
| FH | prefix | letters | Main-Taunus-Kreis | Hessen | no | Being phased out (no longer issued since 15.01.1980); administered by the Main-Taunus-Kreis registration authority. |
| FI | prefix | letters | Landkreis Elbe-Elster | Brandenburg | yes | Derived from Finsterwalde. Reactivated former plate code (license plate liberalization), issued again since 02.04.2013. |
| FKB | prefix | letters | Landkreis Waldeck-Frankenberg | Hessen | yes | Reactivated former plate code (license plate liberalization), issued again since 04.11.2013. |
| FL | prefix | letters | Stadt Flensburg | Schleswig-Holstein | yes | Currently assigned. |
| FLÖ | prefix | letters | Landkreis Mittelsachsen | Sachsen | yes | Derived from Flöha. Reactivated former plate code (license plate liberalization), issued again since 09.11.2012. |
| FN | prefix | letters | Bodenseekreis | Baden-Württemberg | yes | Derived from Friedrichshafen. |
| FO | prefix | letters | Landkreis Forchheim | Bayern | yes | Currently assigned. |
| FOR | prefix | letters | Landkreis Spree-Neiße | Brandenburg | yes | Derived from Forst. Reactivated former plate code (license plate liberalization), issued again since 19.03.2013. |
| FR | prefix | letters | Stadt Freiburg im Breisgau / Landkreis Breisgau-Hochschwarzwald | Baden-Württemberg | yes | Used by the city and the district. |
| FRG | prefix | letters | Landkreis Freyung-Grafenau | Bayern | yes | Currently assigned. |
| FRI | prefix | letters | Landkreis Friesland | Niedersachsen | yes | Currently assigned. |
| FRW | prefix | letters | Landkreis Märkisch-Oderland | Brandenburg | yes | Derived from Bad Freienwalde. Reactivated former plate code (license plate liberalization), issued again since 18.03.2013. |
| FS | prefix | letters | Landkreis Freising | Bayern | yes | Currently assigned. |
| FT | prefix | letters | Stadt Frankenthal (Pfalz) | Rheinland-Pfalz | yes | Being phased out for the former district (administered by the Bad Dürkheim and Rhein-Pfalz-Kreis registration authorities). |
| FTL | prefix | letters | Landkreis Sächsische Schweiz-Osterzgebirge | Sachsen | yes | Derived from Freital. Reactivated former plate code (license plate liberalization), issued again since 12.11.2012. |
| FÜ | prefix | letters | Stadt Fürth / Landkreis Fürth | Bayern | yes | Used by the city and the district. |
| FÜS | prefix | letters | Landkreis Ostallgäu | Bayern | yes | Derived from Füssen. Reactivated former plate code (license plate liberalization), issued again since 10.07.2013. |
| FW | prefix | letters | Landkreis Oder-Spree | Brandenburg | yes | Derived from Fürstenwalde. Reactivated former plate code (license plate liberalization), issued again since 01.09.2017. |
| FZ | prefix | letters | Schwalm-Eder-Kreis | Hessen | yes | Derived from Fritzlar. Reactivated former plate code (license plate liberalization), issued again since 16.03.2015. |
| G | prefix | letters | Stadt Gera | Thüringen | yes | Being phased out for the former district (administered by the Greiz registration authority). |
| GA | prefix | letters | Altmarkkreis Salzwedel | Sachsen-Anhalt | yes | Derived from Gardelegen. Reactivated former plate code (license plate liberalization), issued again since 27.11.2012. |
| GAN | prefix | letters | Landkreis Northeim | Niedersachsen | yes | Derived from Gandersheim. Reactivated former plate code (license plate liberalization), issued again since 15.11.2012. |
| GAP | prefix | letters | Landkreis Garmisch-Partenkirchen | Bayern | yes | Currently assigned. |
| GC | prefix | letters | Landkreis Zwickau | Sachsen | yes | Derived from Glauchau. Reactivated former plate code (license plate liberalization), issued again since 09.11.2012. |
| GD | prefix | letters | Ostalbkreis | Baden-Württemberg | yes | Derived from Gmünd. Reactivated former plate code (license plate liberalization), issued again since 25.02.2013. |
| GDB | prefix | letters | Landkreis Nordwestmecklenburg ohne die Stadt Wismar | Mecklenburg-Vorpommern | yes | Derived from Gadebusch. Reactivated former plate code (license plate liberalization), issued again since 02.04.2013. |
| GE | prefix | letters | Stadt Gelsenkirchen | Nordrhein-Westfalen | yes | Currently assigned. |
| GEL | prefix | letters | Kreis Kleve | Nordrhein-Westfalen | yes | Derived from Geldern. Reactivated former plate code (license plate liberalization), issued again since 10.06.2014. |
| GEM | prefix | letters | Landkreis Gemünden am Main | Bayern | no | Being phased out (no longer issued since 04.08.1974); administered by the Main-Spessart registration authority. |
| GEO | prefix | letters | Landkreis Haßberge / Landkreis Schweinfurt | Bayern | yes | Derived from Gerolzhofen. Reactivated former plate code (license plate liberalization), issued again since 10.07.2013. Used by several registration districts. |
| GER | prefix | letters | Landkreis Germersheim | Rheinland-Pfalz | yes | Currently assigned. |
| GF | prefix | letters | Landkreis Gifhorn | Niedersachsen | yes | Currently assigned. |
| GG | prefix | letters | Kreis Groß-Gerau | Hessen | yes | Currently assigned. |
| GHA | prefix | letters | Landkreis Leipzig | Sachsen | yes | Derived from Geithain. Reactivated former plate code (license plate liberalization), issued again since 09.11.2012. |
| GHC | prefix | letters | Landkreis Wittenberg | Sachsen-Anhalt | yes | Derived from Gräfenhainichen. Reactivated former plate code (license plate liberalization), issued again since 27.11.2012. |
| GI | prefix | letters | Landkreis Gießen | Hessen | yes | Currently assigned. |
| GK | prefix | letters | Kreis Heinsberg | Nordrhein-Westfalen | yes | Derived from Geilenkirchen. Reactivated former plate code (license plate liberalization), issued again since 02.09.2013. |
| GL | prefix | letters | Rheinisch-Bergischer Kreis | Nordrhein-Westfalen | yes | Derived from Gladbach. |
| GLA | prefix | letters | Kreis Recklinghausen | Nordrhein-Westfalen | yes | Derived from Gladbeck. Reactivated former plate code (license plate liberalization), issued again since 13.11.2012. |
| GM | prefix | letters | Oberbergischer Kreis | Nordrhein-Westfalen | yes | Derived from Gummersbach. |
| GMN | prefix | letters | Landkreis Vorpommern-Rügen ohne die Stadt Stralsund | Mecklenburg-Vorpommern | yes | Derived from Grimmen. Reactivated former plate code (license plate liberalization), issued again since 15.03.2013. |
| GN | prefix | letters | Main-Kinzig-Kreis | Hessen | yes | Derived from Gelnhausen. Reactivated former plate code (license plate liberalization), issued again since 02.01.2013. |
| GNT | prefix | letters | Landkreis Jerichower Land | Sachsen-Anhalt | yes | Derived from Genthin. Reactivated former plate code (license plate liberalization), issued again since 27.11.2012. |
| GÖ | prefix | letters | Landkreis Göttingen | Niedersachsen | yes | Applies to the city and district of Göttingen. |
| GOA | prefix | letters | Rhein-Hunsrück-Kreis | Rheinland-Pfalz | yes | Derived from Sankt Goar. Reactivated former plate code (license plate liberalization), issued again since 15.11.2012. |
| GOH | prefix | letters | Rhein-Lahn-Kreis | Rheinland-Pfalz | yes | Derived from Sankt Goarshausen. Reactivated former plate code (license plate liberalization), issued again since 08.07.2013. |
| GP | prefix | letters | Landkreis Göppingen | Baden-Württemberg | yes | Currently assigned. |
| GR | prefix | letters | Landkreis Görlitz | Sachsen | yes | Currently assigned. |
| GRA | prefix | letters | Landkreis Freyung-Grafenau | Bayern | yes | Reactivated former plate code (license plate liberalization), issued again since 10.07.2013. |
| GRH | prefix | letters | Landkreis Meißen | Sachsen | yes | Derived from Großenhain. Reactivated former plate code (license plate liberalization), issued again since 09.11.2012. |
| GRI | prefix | letters | Landkreis Rottal-Inn | Bayern | yes | Derived from Griesbach. Reactivated former plate code (license plate liberalization), issued again since 10.07.2013. |
| GRM | prefix | letters | Landkreis Leipzig | Sachsen | yes | Derived from Grimma. Reactivated former plate code (license plate liberalization), issued again since 09.11.2012. |
| GRS | prefix | letters | Landkreis Gransee | Brandenburg | no | Being phased out (no longer issued since 01.01.1994); administered by the Oberhavel registration authority. |
| GRZ | prefix | letters | Landkreis Greiz | Thüringen | yes | Currently assigned. |
| GS | prefix | letters | Landkreis Goslar | Niedersachsen | yes | Currently assigned. |
| GT | prefix | letters | Kreis Gütersloh | Nordrhein-Westfalen | yes | Currently assigned. |
| GTH | prefix | letters | Landkreis Gotha | Thüringen | yes | Currently assigned. |
| GÜ | prefix | letters | Landkreis Rostock | Mecklenburg-Vorpommern | yes | Derived from Güstrow. Reactivated former plate code (license plate liberalization), issued again since 18.03.2013. |
| GUB | prefix | letters | Landkreis Spree-Neiße | Brandenburg | yes | Derived from Guben. Reactivated former plate code (license plate liberalization), issued again since 19.03.2013. |
| GUN | prefix | letters | Landkreis Weißenburg-Gunzenhausen | Bayern | yes | Reactivated former plate code (license plate liberalization), issued again since 10.07.2013. |
| GV | prefix | letters | Rhein-Kreis Neuss | Nordrhein-Westfalen | yes | Derived from Grevenbroich. Reactivated former plate code (license plate liberalization), issued again since 19.08.2015. |
| GVM | prefix | letters | Landkreis Nordwestmecklenburg ohne die Stadt Wismar | Mecklenburg-Vorpommern | yes | Derived from Grevesmühlen. Reactivated former plate code (license plate liberalization), issued again since 02.04.2013. |
| GW | prefix | letters | Landkreis Vorpommern-Greifswald ohne die Stadt Greifswald | Mecklenburg-Vorpommern | yes | Reactivated former plate code (license plate liberalization), issued again since 14.03.2013. |
| GZ | prefix | letters | Landkreis Günzburg | Bayern | yes | Currently assigned. |
| H | prefix | letters | Region Hannover | Niedersachsen | yes | Currently assigned. |
| HA | prefix | letters | Stadt Hagen | Nordrhein-Westfalen | yes | Currently assigned. |
| HAB | prefix | letters | Landkreis Bad Kissingen | Bayern | yes | Derived from Hammelburg. Reactivated former plate code (license plate liberalization), issued again since 10.07.2013. |
| HAL | prefix | letters | Stadt Halle (Saale) | Sachsen-Anhalt | yes | Currently assigned. |
| HAM | prefix | letters | Stadt Hamm | Nordrhein-Westfalen | yes | Currently assigned. |
| HAS | prefix | letters | Landkreis Haßberge | Bayern | yes | Derived from Haßfurt. |
| HB | prefix | letters | Stadt Bremen / Stadt Bremerhaven | Bremen | yes | Derived from Hansestadt Bremen. Used by several registration districts. Bremerhaven uses its own number range. |
| HBN | prefix | letters | Landkreis Hildburghausen | Thüringen | yes | Currently assigned. |
| HBS | prefix | letters | Landkreis Harz | Sachsen-Anhalt | yes | Derived from Halberstadt. Reactivated former plate code (license plate liberalization), issued again since 27.11.2012. |
| HC | prefix | letters | Landkreis Mittelsachsen | Sachsen | yes | Derived from Hainichen. Reactivated former plate code (license plate liberalization), issued again since 09.11.2012. |
| HCH | prefix | letters | Landkreis Freudenstadt / Zollernalbkreis | Baden-Württemberg | yes | Derived from Hechingen. Reactivated former plate code (license plate liberalization), issued again since 25.02.2013. Used by several registration districts. |
| HD | prefix | letters | Stadt Heidelberg / Rhein-Neckar-Kreis | Baden-Württemberg | yes | Used by the city and the district. |
| HDH | prefix | letters | Landkreis Heidenheim | Baden-Württemberg | yes | Currently assigned. |
| HDL | prefix | letters | Landkreis Börde | Sachsen-Anhalt | yes | Derived from Haldensleben. Reactivated former plate code (license plate liberalization), issued again since 27.11.2012. |
| HE | prefix | letters | Landkreis Helmstedt | Niedersachsen | yes | Currently assigned. |
| HEB | prefix | letters | Landkreis Nürnberger Land | Bayern | yes | Derived from Hersbruck. Reactivated former plate code (license plate liberalization), issued again since 15.07.2013. |
| HEF | prefix | letters | Landkreis Hersfeld-Rotenburg | Hessen | yes | Currently assigned. |
| HEI | prefix | letters | Kreis Dithmarschen | Schleswig-Holstein | yes | Derived from Heide. |
| HER | prefix | letters | Stadt Herne | Nordrhein-Westfalen | yes | Currently assigned. |
| HET | prefix | letters | Landkreis Mansfeld-Südharz | Sachsen-Anhalt | yes | Derived from Hettstedt. Reactivated former plate code (license plate liberalization), issued again since 27.11.2012. |
| HF | prefix | letters | Kreis Herford | Nordrhein-Westfalen | yes | Currently assigned. |
| HG | prefix | letters | Hochtaunuskreis | Hessen | yes | Derived from Bad Homburg. |
| HGN | prefix | letters | Landkreis Ludwigslust-Parchim | Mecklenburg-Vorpommern | yes | Derived from Hagenow. Reactivated former plate code (license plate liberalization), issued again since 01.08.2013. |
| HGW | prefix | letters | Stadt Greifswald | Mecklenburg-Vorpommern | yes | Derived from Hansestadt Greifswald. |
| HH | prefix | letters | Freie und Hansestadt Hamburg | Hamburg | yes | Currently assigned. |
| HHM | prefix | letters | Burgenlandkreis | Sachsen-Anhalt | yes | Derived from Hohenmölsen. Reactivated former plate code (license plate liberalization), issued again since 27.11.2012. |
| HI | prefix | letters | Landkreis Hildesheim | Niedersachsen | yes | Currently assigned. |
| HIG | prefix | letters | Landkreis Eichsfeld | Thüringen | yes | Derived from Heiligenstadt. Reactivated former plate code (license plate liberalization), issued again since 29.11.2012. |
| HIP | prefix | letters | Landkreis Roth | Bayern | yes | Derived from Hilpoltstein. Reactivated former plate code (license plate liberalization), issued again since 11.07.2013. |
| HK | prefix | letters | Landkreis Heidekreis | Niedersachsen | yes | Currently assigned. |
| HL | prefix | letters | Stadt Lübeck | Schleswig-Holstein | yes | Derived from Hansestadt Lübeck. |
| HM | prefix | letters | Landkreis Hameln-Pyrmont | Niedersachsen | yes | Currently assigned. |
| HMÜ | prefix | letters | Landkreis Göttingen ohne die Stadt Göttingen | Niedersachsen | yes | Derived from Hann. Münden. Reactivated former plate code (license plate liberalization), issued again since 15.11.2012. |
| HN | prefix | letters | Stadt Heilbronn / Landkreis Heilbronn | Baden-Württemberg | yes | Used by the city and the district. |
| HO | prefix | letters | Stadt Hof / Landkreis Hof | Bayern | yes | Used by the city and the district. |
| HOG | prefix | letters | Landkreis Kassel | Hessen | yes | Derived from Hofgeismar. Reactivated former plate code (license plate liberalization), issued again since 02.01.2013. |
| HOH | prefix | letters | Landkreis Haßberge | Bayern | yes | Derived from Hofheim. Reactivated former plate code (license plate liberalization), issued again since 01.04.2014. |
| HOL | prefix | letters | Landkreis Holzminden | Niedersachsen | yes | Currently assigned. |
| HOM | prefix | letters | Saarpfalz-Kreis ohne die Stadt St. Ingbert | Saarland | yes | Derived from Homburg. |
| HOR | prefix | letters | Landkreis Freudenstadt | Baden-Württemberg | yes | Derived from Horb. Reactivated former plate code (license plate liberalization), issued again since 02.12.2013. |
| HÖS | prefix | letters | Landkreis Erlangen-Höchstadt | Bayern | yes | Reactivated former plate code (license plate liberalization), issued again since 02.02.2015. |
| HOT | prefix | letters | Landkreis Zwickau | Sachsen | yes | Derived from Hohenstein. Reactivated former plate code (license plate liberalization), issued again since 09.11.2012. |
| HP | prefix | letters | Landkreis Bergstraße | Hessen | yes | Derived from Heppenheim. |
| HR | prefix | letters | Schwalm-Eder-Kreis | Hessen | yes | Derived from Homberg. |
| HRO | prefix | letters | Stadt Rostock | Mecklenburg-Vorpommern | yes | Derived from Hansestadt Rostock. |
| HS | prefix | letters | Kreis Heinsberg | Nordrhein-Westfalen | yes | Currently assigned. |
| HSK | prefix | letters | Hochsauerlandkreis | Nordrhein-Westfalen | yes | Currently assigned. |
| HST | prefix | letters | Stadt Stralsund | Mecklenburg-Vorpommern | yes | Derived from Hansestadt Stralsund. Being phased out for the former district (administered by the Vorpommern-Rügen registration authority). |
| HU | prefix | letters | Stadt Hanau / Main-Kinzig-Kreis | Hessen | yes | Used by the city and the district. Hanau has been an independent city since 01.01.2026. |
| HÜN | prefix | letters | Landkreis Hünfeld | Hessen | no | Being phased out (no longer issued since 01.08.1972); administered by the Fulda registration authority. |
| HUS | prefix | letters | Kreis Husum | Schleswig-Holstein | no | Being phased out (no longer issued since 26.04.1970); administered by the Nordfriesland registration authority. |
| HV | prefix | letters | Landkreis Stendal | Sachsen-Anhalt | yes | Derived from Havelberg. Reactivated former plate code (license plate liberalization), issued again since 27.11.2012. |
| HVL | prefix | letters | Landkreis Havelland | Brandenburg | yes | Currently assigned. |
| HW | prefix | letters | Kreis Halle (Westfalen) | Nordrhein-Westfalen | no | Being phased out (no longer issued since 01.01.1973); administered by the Gütersloh registration authority. |
| HWI | prefix | letters | Stadt Wismar | Mecklenburg-Vorpommern | yes | Derived from Hansestadt Wismar. |
| HX | prefix | letters | Kreis Höxter | Nordrhein-Westfalen | yes | Currently assigned. |
| HY | prefix | letters | Landkreis Bautzen | Sachsen | yes | Derived from Hoyerswerda. Reactivated former plate code (license plate liberalization), issued again since 09.11.2012. |
| HZ | prefix | letters | Landkreis Harz | Sachsen-Anhalt | yes | Additionally being phased out for the former district of Herzberg (administered by Elbe-Elster). |
| IGB | prefix | letters | Stadt St. Ingbert | Saarland | yes | Currently assigned. |
| IK | prefix | letters | Ilm-Kreis | Thüringen | yes | Currently assigned. |
| IL | prefix | letters | Ilm-Kreis | Thüringen | yes | Derived from Ilmenau. Reactivated former plate code (license plate liberalization), issued again since 29.11.2012. |
| ILL | prefix | letters | Landkreis Neu-Ulm | Bayern | yes | Derived from Illertissen. Reactivated former plate code (license plate liberalization), issued again since 10.07.2013. |
| IN | prefix | letters | Stadt Ingolstadt | Bayern | yes | Being phased out for the former district (administered by the Eichstätt registration authority). |
| IS | prefix | letters | Stadt Iserlohn / Kreis Iserlohn | Nordrhein-Westfalen | no | Being phased out (no longer issued since 01.01.1975); administered by the Märkischer Kreis registration authority. |
| IZ | prefix | letters | Kreis Steinburg | Schleswig-Holstein | yes | Derived from Itzehoe. |
| J | prefix | letters | Stadt Jena | Thüringen | yes | Being phased out for the former district (administered by the Saale-Holzland-Kreis registration authority). |
| JB | prefix | letters | Landkreis Teltow-Fläming | Brandenburg | yes | Derived from Jüterbog. Reactivated former plate code (license plate liberalization), issued again since 03.03.2025. |
| JE | prefix | letters | Landkreis Wittenberg | Sachsen-Anhalt | yes | Derived from Jessen. Reactivated former plate code (license plate liberalization), issued again since 27.11.2012. |
| JEV | prefix | letters | Landkreis Friesland (Jever) | Niedersachsen | no | Being phased out (no longer issued since 05.04.1978); administered by the Friesland registration authority. |
| JL | prefix | letters | Landkreis Jerichower Land | Sachsen-Anhalt | yes | Currently assigned. |
| JÜL | prefix | letters | Kreis Düren | Nordrhein-Westfalen | yes | Derived from Jülich. Reactivated former plate code (license plate liberalization), issued again since 17.11.2012. |
| K | prefix | letters | Stadt Köln | Nordrhein-Westfalen | yes | Currently assigned. |
| KA | prefix | letters | Stadt Karlsruhe / Landkreis Karlsruhe | Baden-Württemberg | yes | Used by the city and the district. |
| KAR | prefix | letters | Landkreis Karlstadt / Landkreis Main-Spessart | Bayern | no | Being phased out (no longer issued since 12.02.1979); administered by the Main-Spessart registration authority. |
| KB | prefix | letters | Landkreis Waldeck-Frankenberg | Hessen | yes | Derived from Korbach. |
| KC | prefix | letters | Landkreis Kronach | Bayern | yes | Currently assigned. |
| KE | prefix | letters | Stadt Kempten (Allgäu) | Bayern | yes | Being phased out for the former district (administered by the Oberallgäu registration authority). |
| KEH | prefix | letters | Landkreis Kelheim | Bayern | yes | Currently assigned. |
| KEL | prefix | letters | Ortenaukreis | Baden-Württemberg | yes | Derived from Kehl. Reactivated former plate code (license plate liberalization), issued again since 31.03.2014. |
| KEM | prefix | letters | Landkreis Bayreuth / Landkreis Tirschenreuth | Bayern | yes | Derived from Kemnath. Reactivated former plate code (license plate liberalization), issued again since 10.07.2013. Used by several registration districts. |
| KF | prefix | letters | Stadt Kaufbeuren | Bayern | yes | Being phased out for the former district (administered by the Ostallgäu registration authority). |
| KG | prefix | letters | Landkreis Bad Kissingen | Bayern | yes | Currently assigned. |
| KH | prefix | letters | Landkreis Bad Kreuznach | Rheinland-Pfalz | yes | Currently assigned. |
| KI | prefix | letters | Stadt Kiel | Schleswig-Holstein | yes | Currently assigned. |
| KIB | prefix | letters | Donnersbergkreis | Rheinland-Pfalz | yes | Derived from Kirchheimbolanden. |
| KK | prefix | letters | Kreis Viersen | Nordrhein-Westfalen | yes | Derived from Kempen, Krefeld. Reactivated former plate code (license plate liberalization), issued again since 02.03.2015. |
| KL | prefix | letters | Stadt Kaiserslautern / Landkreis Kaiserslautern | Rheinland-Pfalz | yes | Used by the city and the district. |
| KLE | prefix | letters | Kreis Kleve | Nordrhein-Westfalen | yes | Currently assigned. |
| KLZ | prefix | letters | Altmarkkreis Salzwedel | Sachsen-Anhalt | yes | Derived from Klötze. Reactivated former plate code (license plate liberalization), issued again since 27.11.2012. |
| KM | prefix | letters | Landkreis Bautzen | Sachsen | yes | Derived from Kamenz. Reactivated former plate code (license plate liberalization), issued again since 09.11.2012. |
| KN | prefix | letters | Landkreis Konstanz ohne die Gemeinde Büsingen am Hochrhein | Baden-Württemberg | yes | Currently assigned. |
| KO | prefix | letters | Stadt Koblenz | Rheinland-Pfalz | yes | Being phased out for the former district (administered by the Mayen-Koblenz registration authority). |
| KÖN | prefix | letters | Landkreis Rhön-Grabfeld | Bayern | yes | Derived from Bad Königshofen. Reactivated former plate code (license plate liberalization), issued again since 10.07.2013. |
| KÖT | prefix | letters | Landkreis Anhalt-Bitterfeld | Sachsen-Anhalt | yes | Derived from Köthen. Reactivated former plate code (license plate liberalization), issued again since 27.11.2012. |
| KÖZ | prefix | letters | Landkreis Cham | Bayern | yes | Derived from Kötzting. Reactivated former plate code (license plate liberalization), issued again since 10.07.2013. |
| KR | prefix | letters | Stadt Krefeld | Nordrhein-Westfalen | yes | Currently assigned. |
| KRU | prefix | letters | Landkreis Günzburg | Bayern | yes | Derived from Krumbach. Reactivated former plate code (license plate liberalization), issued again since 13.07.2013. |
| KS | prefix | letters | Stadt Kassel / Landkreis Kassel | Hessen | yes | Used by the city and the district. |
| KT | prefix | letters | Landkreis Kitzingen | Bayern | yes | Currently assigned. |
| KU | prefix | letters | Landkreis Kulmbach | Bayern | yes | Currently assigned. |
| KÜN | prefix | letters | Hohenlohekreis | Baden-Württemberg | yes | Derived from Künzelsau. |
| KUS | prefix | letters | Landkreis Kusel | Rheinland-Pfalz | yes | Currently assigned. |
| KW | prefix | letters | Landkreis Dahme-Spreewald | Brandenburg | yes | Derived from Königs Wusterhausen. Reactivated former plate code (license plate liberalization), issued again since 02.07.2015. |
| KY | prefix | letters | Landkreis Ostprignitz-Ruppin | Brandenburg | yes | Derived from Kyritz. Reactivated former plate code (license plate liberalization), issued again since 18.03.2013. |
| KYF | prefix | letters | Kyffhäuserkreis | Thüringen | yes | Currently assigned. |
| L | prefix | letters | Stadt Leipzig / Landkreis Leipzig | Sachsen | yes | Used by the city and the district. Additionally being phased out as the former code of the Lahn-Dill-Kreis (administered by Gießen and the Lahn-Dill-Kreis). |
| LA | prefix | letters | Stadt Landshut / Landkreis Landshut | Bayern | yes | Used by the city and the district. |
| LAN | prefix | letters | Landkreis Dingolfing-Landau | Bayern | yes | Reactivated former plate code (license plate liberalization), issued again since 01.03.2017. |
| LAT | prefix | letters | Landkreis Lauterbach | Hessen | no | Being phased out (no longer issued since 12.02.1979); administered by the Vogelsbergkreis registration authority. |
| LAU | prefix | letters | Landkreis Nürnberger Land | Bayern | yes | Derived from Lauf. |
| LB | prefix | letters | Landkreis Ludwigsburg | Baden-Württemberg | yes | Currently assigned. |
| LBS | prefix | letters | Saale-Orla-Kreis | Thüringen | yes | Derived from Lobenstein. Reactivated former plate code (license plate liberalization), issued again since 29.11.2012. |
| LBZ | prefix | letters | Landkreis Ludwigslust-Parchim | Mecklenburg-Vorpommern | yes | Derived from Lübz. Reactivated former plate code (license plate liberalization), issued again since 01.08.2013. |
| LC | prefix | letters | Landkreis Dahme-Spreewald | Brandenburg | yes | Derived from Luckau. Reactivated former plate code (license plate liberalization), issued again since 02.07.2015. |
| LD | prefix | letters | Stadt Landau in der Pfalz | Rheinland-Pfalz | yes | Being phased out for the former district (administered by the Südliche Weinstraße registration authority). |
| LDK | prefix | letters | Lahn-Dill-Kreis | Hessen | yes | Currently assigned. |
| LDS | prefix | letters | Landkreis Dahme-Spreewald | Brandenburg | yes | Currently assigned. |
| LE | prefix | letters | Kreis Lippe | Nordrhein-Westfalen | yes | Derived from Lemgo. Reactivated former plate code (license plate liberalization), issued again since 25.04.2026. |
| LEO | prefix | letters | Landkreis Böblingen | Baden-Württemberg | yes | Derived from Leonberg. Reactivated former plate code (license plate liberalization), issued again since 25.02.2013. |
| LER | prefix | letters | Landkreis Leer | Niedersachsen | yes | Currently assigned. |
| LEV | prefix | letters | Stadt Leverkusen | Nordrhein-Westfalen | yes | Currently assigned. |
| LF | prefix | letters | Landkreis Altötting / Landkreis Berchtesgadener Land / Landkreis Traunstein | Bayern | yes | Derived from Laufen. Reactivated former plate code (license plate liberalization), issued again since 15.09.2016. Used by several registration districts. |
| LG | prefix | letters | Landkreis Lüneburg | Niedersachsen | yes | Currently assigned. |
| LH | prefix | letters | Kreis Coesfeld / Kreis Unna | Nordrhein-Westfalen | yes | Derived from Lüdinghausen. Reactivated former plate code (license plate liberalization), issued again since 16.05.2014. Used by several registration districts. |
| LI | prefix | letters | Landkreis Lindau (Bodensee) | Bayern | yes | Currently assigned. |
| LIB | prefix | letters | Landkreis Elbe-Elster | Brandenburg | yes | Derived from Bad Liebenwerda. Reactivated former plate code (license plate liberalization), issued again since 29.05.2013. |
| LIF | prefix | letters | Landkreis Lichtenfels | Bayern | yes | Currently assigned. |
| LIN | prefix | letters | Landkreis Lingen | Niedersachsen | no | Being phased out (no longer issued since 05.04.1978); administered by the Emsland registration authority. |
| LIP | prefix | letters | Kreis Lippe | Nordrhein-Westfalen | yes | Currently assigned. |
| LK | prefix | letters | Kreis Minden-Lübbecke | Nordrhein-Westfalen | yes | Reactivated former plate code (license plate liberalization), issued again since 10.05.2025. |
| LL | prefix | letters | Landkreis Landsberg am Lech | Bayern | yes | Currently assigned. |
| LM | prefix | letters | Landkreis Limburg-Weilburg | Hessen | yes | Currently assigned. |
| LN | prefix | letters | Landkreis Dahme-Spreewald | Brandenburg | yes | Derived from Lübben. Reactivated former plate code (license plate liberalization), issued again since 02.07.2015. |
| LÖ | prefix | letters | Landkreis Lörrach | Baden-Württemberg | yes | Currently assigned. |
| LÖB | prefix | letters | Landkreis Görlitz | Sachsen | yes | Derived from Löbau. Reactivated former plate code (license plate liberalization), issued again since 09.11.2012. |
| LOH | prefix | letters | Landkreis Lohr am Main | Bayern | no | Being phased out (no longer issued since 04.08.1974); administered by the Main-Spessart registration authority. |
| LOS | prefix | letters | Landkreis Oder-Spree | Brandenburg | yes | Currently assigned. |
| LP | prefix | letters | Kreis Soest | Nordrhein-Westfalen | yes | Derived from Lippstadt. Reactivated former plate code (license plate liberalization), issued again since 03.12.2012. |
| LR | prefix | letters | Ortenaukreis | Baden-Württemberg | yes | Derived from Lahr. Reactivated former plate code (license plate liberalization), issued again since 31.03.2014. |
| LRO | prefix | letters | Landkreis Rostock | Mecklenburg-Vorpommern | yes | Currently assigned. |
| LS | prefix | letters | Märkischer Kreis | Nordrhein-Westfalen | no | Being phased out (no longer issued since 12.02.1979); administered by the Märkischer Kreis registration authority. |
| LSZ | prefix | letters | Unstrut-Hainich-Kreis | Thüringen | yes | Derived from Bad Langensalza. Reactivated former plate code (license plate liberalization), issued again since 29.11.2012. |
| LU | prefix | letters | Stadt Ludwigshafen am Rhein | Rheinland-Pfalz | yes | Being phased out for the former district (administered by the Rhein-Pfalz-Kreis registration authority). |
| LÜD | prefix | letters | Stadt Lüdenscheid / Kreis Lüdenscheid | Nordrhein-Westfalen | no | Being phased out (no longer issued since 01.01.1975); administered by the Märkischer Kreis registration authority. |
| LUK | prefix | letters | Landkreis Teltow-Fläming | Brandenburg | yes | Derived from Luckenwalde. Reactivated former plate code (license plate liberalization), issued again since 03.03.2025. |
| LÜN | prefix | letters | Kreis Unna | Nordrhein-Westfalen | yes | Derived from Lünen. Reactivated former plate code (license plate liberalization), issued again since 24.11.2012. |
| LUP | prefix | letters | Landkreis Ludwigslust-Parchim | Mecklenburg-Vorpommern | yes | Currently assigned. |
| LWL | prefix | letters | Landkreis Ludwigslust-Parchim | Mecklenburg-Vorpommern | yes | Available as an option since 01.08.2013 under license plate liberalization. |
| M | prefix | letters | Stadt München / Landkreis München | Bayern | yes | Used by the city and the district. |
| MA | prefix | letters | Stadt Mannheim | Baden-Württemberg | yes | Being phased out for the former district (administered by the Rhein-Neckar-Kreis registration authority). |
| MAB | prefix | letters | Erzgebirgskreis | Sachsen | yes | Derived from Marienberg. Reactivated former plate code (license plate liberalization), issued again since 09.11.2012. |
| MAI | prefix | letters | Landkreis Kelheim / Landkreis Landshut | Bayern | yes | Derived from Mainburg. Reactivated former plate code (license plate liberalization), issued again since 10.07.2013. Used by several registration districts. |
| MAK | prefix | letters | Landkreis Wunsiedel im Fichtelgebirge | Bayern | yes | Derived from Marktredwitz. Reactivated former plate code (license plate liberalization), issued again since 10.07.2013. |
| MAL | prefix | letters | Landkreis Landshut / Landkreis Straubing-Bogen | Bayern | yes | Derived from Mallersdorf. Reactivated former plate code (license plate liberalization), issued again since 25.07.2014. Used by several registration districts. |
| MAR | prefix | letters | Landkreis Marktheidenfeld | Bayern | no | Being phased out (no longer issued since 04.08.1974); administered by the Main-Spessart registration authority. |
| MB | prefix | letters | Landkreis Miesbach | Bayern | yes | Currently assigned. |
| MC | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | yes | Derived from Malchin. Reactivated former plate code (license plate liberalization), issued again since 18.03.2013. |
| MD | prefix | letters | Stadt Magdeburg | Sachsen-Anhalt | yes | Currently assigned. |
| ME | prefix | letters | Kreis Mettmann | Nordrhein-Westfalen | yes | Currently assigned. |
| MED | prefix | letters | Kreis Dithmarschen | Schleswig-Holstein | yes | Derived from Meldorf. Reactivated former plate code (license plate liberalization), issued again since 20.04.2015. |
| MEG | prefix | letters | Schwalm-Eder-Kreis | Hessen | yes | Derived from Melsungen. Reactivated former plate code (license plate liberalization), issued again since 16.03.2015. |
| MEI | prefix | letters | Landkreis Meißen | Sachsen | yes | Currently assigned. |
| MEK | prefix | letters | Erzgebirgskreis | Sachsen | yes | Derived from Mittlerer Erzgebirgskreis. Reactivated former plate code (license plate liberalization), issued again since 09.11.2012. |
| MEL | prefix | letters | Landkreis Osnabrück | Niedersachsen | yes | Derived from Melle. Reactivated former plate code (license plate liberalization), issued again since 11.06.2018. |
| MEP | prefix | letters | Landkreis Meppen | Niedersachsen | no | Being phased out (no longer issued since 05.04.1978); administered by the Emsland registration authority. |
| MER | prefix | letters | Saalekreis | Sachsen-Anhalt | yes | Derived from Merseburg. Reactivated former plate code (license plate liberalization), issued again since 27.11.2012. |
| MES | prefix | letters | Kreis Meschede / Hochsauerlandkreis | Nordrhein-Westfalen | no | Being phased out (no longer issued since 12.02.1979); administered by the Hochsauerlandkreis registration authority. |
| MET | prefix | letters | Landkreis Rhön-Grabfeld | Bayern | yes | Derived from Mellrichstadt. Reactivated former plate code (license plate liberalization), issued again since 10.07.2013. |
| MG | prefix | letters | Stadt Mönchengladbach | Nordrhein-Westfalen | yes | Currently assigned. |
| MGH | prefix | letters | Main-Tauber-Kreis | Baden-Württemberg | yes | Derived from Bad Mergentheim. Reactivated former plate code (license plate liberalization), issued again since 07.01.2014. |
| MGN | prefix | letters | Landkreis Schmalkalden-Meiningen | Thüringen | yes | Reactivated former plate code (license plate liberalization), issued again since 29.11.2012. |
| MH | prefix | letters | Stadt Mülheim an der Ruhr | Nordrhein-Westfalen | yes | Currently assigned. |
| MHL | prefix | letters | Unstrut-Hainich-Kreis | Thüringen | yes | Derived from Mühlhausen. Reactivated former plate code (license plate liberalization), issued again since 29.11.2012. |
| MI | prefix | letters | Kreis Minden-Lübbecke | Nordrhein-Westfalen | yes | Currently assigned. |
| MIL | prefix | letters | Landkreis Miltenberg | Bayern | yes | Currently assigned. |
| MK | prefix | letters | Märkischer Kreis | Nordrhein-Westfalen | yes | Currently assigned. |
| MKK | prefix | letters | Main-Kinzig-Kreis | Hessen | yes | Currently assigned. |
| ML | prefix | letters | Landkreis Mansfeld-Südharz | Sachsen-Anhalt | yes | Derived from Mansfelder Land. Reactivated former plate code (license plate liberalization), issued again since 27.11.2012. |
| MM | prefix | letters | Stadt Memmingen | Bayern | yes | Being phased out for the former district (administered by the Unterallgäu registration authority). |
| MN | prefix | letters | Landkreis Unterallgäu | Bayern | yes | Derived from Mindelheim. |
| MO | prefix | letters | Kreis Wesel | Nordrhein-Westfalen | yes | Derived from Moers. Reactivated former plate code (license plate liberalization), issued again since 03.12.2012. |
| MOD | prefix | letters | Landkreis Ostallgäu | Bayern | yes | Derived from Marktoberdorf. Reactivated former plate code (license plate liberalization), issued again since 10.07.2013. |
| MOL | prefix | letters | Landkreis Märkisch-Oderland | Brandenburg | yes | Currently assigned. |
| MON | prefix | letters | Städteregion Aachen / Kreis Düren | Nordrhein-Westfalen | yes | Derived from Monschau. Reactivated former plate code (license plate liberalization), issued again since 02.07.2013. Used by several registration districts. |
| MOS | prefix | letters | Neckar-Odenwald-Kreis | Baden-Württemberg | yes | Derived from Mosbach. |
| MQ | prefix | letters | Saalekreis | Sachsen-Anhalt | yes | Derived from Merseburg, Querfurt. Reactivated former plate code (license plate liberalization), issued again since 27.11.2012. |
| MR | prefix | letters | Landkreis Marburg-Biedenkopf | Hessen | yes | Currently assigned. |
| MS | prefix | letters | Stadt Münster | Nordrhein-Westfalen | yes | Currently assigned. |
| MSE | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | yes | Currently assigned. |
| MSH | prefix | letters | Landkreis Mansfeld-Südharz | Sachsen-Anhalt | yes | Currently assigned. |
| MSP | prefix | letters | Landkreis Main-Spessart | Bayern | yes | Currently assigned. |
| MST | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | yes | Derived from Mecklenburg-Strelitz. Available as an option since 22.07.2013 under license plate liberalization. |
| MT | prefix | letters | Unterwesterwaldkreis (Montabaur) / Westerwaldkreis | Rheinland-Pfalz | no | Being phased out (no longer issued since 12.02.1979); administered by the Westerwaldkreis registration authority. |
| MTK | prefix | letters | Main-Taunus-Kreis | Hessen | yes | Currently assigned. |
| MTL | prefix | letters | Landkreis Leipzig | Sachsen | yes | Derived from Muldental. Reactivated former plate code (license plate liberalization), issued again since 09.11.2012. |
| MU | prefix | letters | Landkreis München | Bayern | yes | New code (“Münchner Umland”), issued as a personalized plate since 19.01.2026. |
| MÜ | prefix | letters | Landkreis Mühldorf am Inn | Bayern | yes | Currently assigned. |
| MÜB | prefix | letters | Landkreis Bayreuth / Landkreis Hof | Bayern | yes | Derived from Münchberg. Reactivated former plate code (license plate liberalization), issued again since 10.07.2013. Used by several registration districts. |
| MUC | prefix | letters | Stadt München | Bayern | yes | Second code of the city of Munich, issued since December 2023. |
| MÜL | prefix | letters | Landkreis Breisgau-Hochschwarzwald | Baden-Württemberg | yes | Derived from Müllheim. Reactivated former plate code (license plate liberalization), issued again since 02.10.2023. |
| MÜN | prefix | letters | Landkreis Münsingen | Baden-Württemberg | no | Being phased out (no longer issued since 01.01.1973); administered by the Reutlingen registration authority. |
| MÜR | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | yes | Derived from Müritz. Available as an option since 22.07.2013 under license plate liberalization. |
| MW | prefix | letters | Landkreis Mittelsachsen | Sachsen | yes | Derived from Mittweida. Reactivated former plate code (license plate liberalization), issued again since 09.11.2012. |
| MY | prefix | letters | Landkreis Mayen-Koblenz | Rheinland-Pfalz | yes | Reactivated former plate code (license plate liberalization), issued again since 06.05.2013. |
| MYK | prefix | letters | Landkreis Mayen-Koblenz | Rheinland-Pfalz | yes | Currently assigned. |
| MZ | prefix | letters | Stadt Mainz / Landkreis Mainz-Bingen | Rheinland-Pfalz | yes | Used by the city and the district. |
| MZG | prefix | letters | Landkreis Merzig-Wadern | Saarland | yes | Currently assigned. |
| N | prefix | letters | Stadt Nürnberg / Landkreis Nürnberger Land | Bayern | yes | Used by the city and the district. |
| NAB | prefix | letters | Landkreis Amberg-Sulzbach / Landkreis Schwandorf | Bayern | yes | Derived from Nabburg. Reactivated former plate code (license plate liberalization), issued again since 12.07.2013. Used by several registration districts. |
| NAI | prefix | letters | Landkreis Hof | Bayern | yes | Derived from Naila. Reactivated former plate code (license plate liberalization), issued again since 04.08.2014. |
| NAU | prefix | letters | Landkreis Havelland | Brandenburg | yes | Derived from Nauen. Reactivated former plate code (license plate liberalization), issued again since 04.01.2016. |
| NB | prefix | letters | Stadt Neubrandenburg | Mecklenburg-Vorpommern | yes | Being phased out for the former district (administered by the Mecklenburg-Strelitz registration authority). |
| ND | prefix | letters | Landkreis Neuburg-Schrobenhausen | Bayern | yes | Derived from Neuburg an der Donau. |
| NDH | prefix | letters | Landkreis Nordhausen | Thüringen | yes | Currently assigned. |
| NE | prefix | letters | Rhein-Kreis Neuss | Nordrhein-Westfalen | yes | Currently assigned. |
| NEA | prefix | letters | Landkreis Neustadt an der Aisch-Bad Windsheim | Bayern | yes | Currently assigned. |
| NEB | prefix | letters | Burgenlandkreis | Sachsen-Anhalt | yes | Derived from Nebra. Reactivated former plate code (license plate liberalization), issued again since 27.11.2012. |
| NEC | prefix | letters | Stadt Coburg / Landkreis Coburg | Bayern | yes | Derived from Neustadt bei Coburg. Reactivated former plate code (license plate liberalization), issued again since 10.07.2013. Used by the city and the district. Issued by the Zweckverband Zulassungsstelle Coburg. |
| NEN | prefix | letters | Landkreis Schwandorf | Bayern | yes | Derived from Neunburg. Reactivated former plate code (license plate liberalization), issued again since 10.07.2013. |
| NES | prefix | letters | Landkreis Rhön-Grabfeld | Bayern | yes | Derived from Neustadt an der Saale. |
| NEU | prefix | letters | Landkreis Breisgau-Hochschwarzwald | Baden-Württemberg | yes | Derived from Neustadt. Reactivated former plate code (license plate liberalization), issued again since 02.10.2023. |
| NEW | prefix | letters | Landkreis Neustadt an der Waldnaab | Bayern | yes | Currently assigned. |
| NF | prefix | letters | Kreis Nordfriesland | Schleswig-Holstein | yes | Currently assigned. |
| NH | prefix | letters | Landkreis Sonneberg | Thüringen | yes | Derived from Neuhaus. Reactivated former plate code (license plate liberalization), issued again since 29.11.2012. |
| NI | prefix | letters | Landkreis Nienburg/Weser | Niedersachsen | yes | Currently assigned. |
| NIB | prefix | letters | Kreis Südtondern | Schleswig-Holstein | no | Being phased out (no longer issued since 26.04.1970); administered by the Nordfriesland registration authority. |
| NK | prefix | letters | Landkreis Neunkirchen | Saarland | yes | Currently assigned. |
| NM | prefix | letters | Landkreis Neumarkt in der Oberpfalz | Bayern | yes | Currently assigned. |
| NMB | prefix | letters | Burgenlandkreis | Sachsen-Anhalt | yes | Derived from Naumburg. Reactivated former plate code (license plate liberalization), issued again since 27.11.2012. |
| NMS | prefix | letters | Stadt Neumünster | Schleswig-Holstein | yes | Currently assigned. |
| NÖ | prefix | letters | Landkreis Donau-Ries | Bayern | yes | Derived from Nördlingen. Reactivated former plate code (license plate liberalization), issued again since 10.07.2013. |
| NOH | prefix | letters | Landkreis Grafschaft Bentheim | Niedersachsen | yes | Derived from Nordhorn. |
| NOL | prefix | letters | Landkreis Görlitz | Sachsen | yes | Derived from Niederschlesische Oberlausitz. Reactivated former plate code (license plate liberalization), issued again since 09.11.2012. |
| NOM | prefix | letters | Landkreis Northeim | Niedersachsen | yes | Currently assigned. |
| NOR | prefix | letters | Landkreis Aurich | Niedersachsen | yes | Derived from Norden. Reactivated former plate code (license plate liberalization), issued again since 15.11.2012. |
| NP | prefix | letters | Landkreis Ostprignitz-Ruppin | Brandenburg | yes | Derived from Neuruppin. Reactivated former plate code (license plate liberalization), issued again since 18.03.2013. |
| NR | prefix | letters | Landkreis Neuwied | Rheinland-Pfalz | yes | Derived from Neuwied am Rhein. |
| NRÜ | prefix | letters | Landkreis Neustadt am Rübenberge | Niedersachsen | no | Being phased out (no longer issued since 01.03.1974); administered by the Region Hannover registration authority. Reintroduction in the Region Hannover announced (expected in 2027), not yet issued. |
| NT | prefix | letters | Landkreis Esslingen | Baden-Württemberg | yes | Derived from Nürtingen. Reactivated former plate code (license plate liberalization), issued again since 10.11.2014. |
| NU | prefix | letters | Landkreis Neu-Ulm | Bayern | yes | Currently assigned. |
| NVP | prefix | letters | Landkreis Vorpommern-Rügen ohne die Stadt Stralsund | Mecklenburg-Vorpommern | yes | Derived from Nordvorpommern. Reactivated former plate code (license plate liberalization), issued again since 15.03.2013. |
| NW | prefix | letters | Stadt Neustadt an der Weinstraße | Rheinland-Pfalz | yes | Being phased out for the former district (administered by the Bad Dürkheim registration authority). |
| NWM | prefix | letters | Landkreis Nordwestmecklenburg ohne die Stadt Wismar | Mecklenburg-Vorpommern | yes | Currently assigned. |
| NY | prefix | letters | Landkreis Görlitz | Sachsen | yes | Derived from Niesky. Reactivated former plate code (license plate liberalization), issued again since 09.11.2012. |
| NZ | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | yes | Derived from Neustrelitz. Reactivated former plate code (license plate liberalization), issued again since 18.03.2013. |
| OA | prefix | letters | Landkreis Oberallgäu | Bayern | yes | Currently assigned. |
| OAL | prefix | letters | Landkreis Ostallgäu | Bayern | yes | Currently assigned. |
| OB | prefix | letters | Stadt Oberhausen | Nordrhein-Westfalen | yes | Currently assigned. |
| OBB | prefix | letters | Landkreis Miltenberg | Bayern | yes | Derived from Obernburg. Reactivated former plate code (license plate liberalization), issued again since 15.01.2018. |
| OBG | prefix | letters | Landkreis Stendal | Sachsen-Anhalt | yes | Derived from Osterburg. Reactivated former plate code (license plate liberalization), issued again since 27.11.2012. |
| OC | prefix | letters | Landkreis Börde | Sachsen-Anhalt | yes | Derived from Oschersleben. Reactivated former plate code (license plate liberalization), issued again since 27.11.2012. |
| OCH | prefix | letters | Landkreis Würzburg | Bayern | yes | Derived from Ochsenfurt. Reactivated former plate code (license plate liberalization), issued again since 10.07.2013. |
| OD | prefix | letters | Kreis Stormarn | Schleswig-Holstein | yes | Derived from Bad Oldesloe. |
| OE | prefix | letters | Kreis Olpe | Nordrhein-Westfalen | yes | Currently assigned. |
| OF | prefix | letters | Stadt Offenbach am Main / Landkreis Offenbach | Hessen | yes | Used by the city and the district. |
| OG | prefix | letters | Ortenaukreis | Baden-Württemberg | yes | Derived from Offenburg. |
| OH | prefix | letters | Kreis Ostholstein | Schleswig-Holstein | yes | Currently assigned. |
| OHA | prefix | letters | Landkreis Göttingen ohne die Stadt Göttingen | Niedersachsen | yes | Derived from Osterode am Harz. Available as an option since 01.11.2016 under license plate liberalization. |
| ÖHR | prefix | letters | Hohenlohekreis | Baden-Württemberg | yes | Derived from Öhringen. Reactivated former plate code (license plate liberalization), issued again since 10.02.2015. |
| OHV | prefix | letters | Landkreis Oberhavel | Brandenburg | yes | Currently assigned. |
| OHZ | prefix | letters | Landkreis Osterholz | Niedersachsen | yes | Currently assigned. |
| OK | prefix | letters | Landkreis Börde | Sachsen-Anhalt | yes | Derived from Ohrekreis. Reactivated former plate code (license plate liberalization), issued again since 27.11.2012. |
| OL | prefix | letters | Stadt Oldenburg / Landkreis Oldenburg | Niedersachsen | yes | Used by the city and the district. |
| OLD | prefix | letters | Kreis Oldenburg in Holstein | Schleswig-Holstein | no | Being phased out (no longer issued since 26.04.1970); administered by the Ostholstein registration authority. |
| OP | prefix | letters | Stadt Leverkusen | Nordrhein-Westfalen | yes | Derived from Opladen. Reactivated former plate code (license plate liberalization), issued again since 03.08.2015. |
| OPR | prefix | letters | Landkreis Ostprignitz-Ruppin | Brandenburg | yes | Currently assigned. |
| OR | prefix | letters | Landkreis Oranienburg | Brandenburg | no | Being phased out (no longer issued since 01.01.1994); administered by the Oberhavel registration authority. |
| OS | prefix | letters | Stadt Osnabrück / Landkreis Osnabrück | Niedersachsen | yes | Used by the city and the district. |
| OSL | prefix | letters | Landkreis Oberspreewald-Lausitz | Brandenburg | yes | Currently assigned. |
| OTT | prefix | letters | Landkreis Land Hadeln | Niedersachsen | no | Being phased out (no longer issued since 05.04.1978); administered by the Cuxhaven registration authority. |
| OTW | prefix | letters | Landkreis Neunkirchen | Saarland | yes | Derived from Ottweiler. Reactivated former plate code (license plate liberalization), issued again since 18.10.2021. |
| OVI | prefix | letters | Landkreis Schwandorf | Bayern | yes | Derived from Oberviechtach. Reactivated former plate code (license plate liberalization), issued again since 10.07.2013. |
| OVL | prefix | letters | Vogtlandkreis | Sachsen | yes | Derived from Obervogtland. Reactivated former plate code (license plate liberalization), issued again since 09.11.2012. |
| OVP | prefix | letters | Landkreis Vorpommern-Greifswald | Mecklenburg-Vorpommern | no | According to the KBA, still designated but not issued. Former code of the district of Ostvorpommern, being phased out. |
| OZ | prefix | letters | Landkreis Nordsachsen | Sachsen | yes | Derived from Oschatz. Reactivated former plate code (license plate liberalization), issued again since 09.11.2012. |
| P | prefix | letters | Stadt Potsdam | Brandenburg | yes | Being phased out for the former district (administered by the Potsdam-Mittelmark registration authority). |
| PA | prefix | letters | Stadt Passau / Landkreis Passau | Bayern | yes | Used by the city and the district. |
| PAF | prefix | letters | Landkreis Pfaffenhofen an der Ilm | Bayern | yes | Currently assigned. |
| PAN | prefix | letters | Landkreis Rottal-Inn | Bayern | yes | Derived from Pfarrkirchen. |
| PAR | prefix | letters | Landkreis Kelheim / Landkreis Neumarkt in der Oberpfalz | Bayern | yes | Derived from Parsberg. Reactivated former plate code (license plate liberalization), issued again since 10.07.2013. Used by several registration districts. |
| PB | prefix | letters | Kreis Paderborn | Nordrhein-Westfalen | yes | Currently assigned. |
| PCH | prefix | letters | Landkreis Ludwigslust-Parchim | Mecklenburg-Vorpommern | yes | Available as an option since 01.08.2013 under license plate liberalization. |
| PE | prefix | letters | Landkreis Peine | Niedersachsen | yes | Currently assigned. |
| PEG | prefix | letters | Landkreis Bayreuth / Landkreis Forchheim / Landkreis Nürnberger Land | Bayern | yes | Derived from Pegnitz. Reactivated former plate code (license plate liberalization), issued again since 10.07.2013. Used by several registration districts. |
| PER | prefix | letters | Landkreis Perleberg | Brandenburg | no | Being phased out (no longer issued since 01.01.1994); administered by the Prignitz registration authority. |
| PF | prefix | letters | Stadt Pforzheim / Enzkreis | Baden-Württemberg | yes | Used by the city and the district. |
| PI | prefix | letters | Kreis Pinneberg | Schleswig-Holstein | yes | Currently assigned. |
| PIR | prefix | letters | Landkreis Sächsische Schweiz-Osterzgebirge | Sachsen | yes | Derived from Pirna. |
| PK | prefix | letters | Landkreis Pritzwalk | Brandenburg | no | Being phased out (no longer issued since 01.01.1994); administered by the Prignitz registration authority. |
| PL | prefix | letters | Vogtlandkreis | Sachsen | yes | Derived from Plauen. Reactivated former plate code (license plate liberalization), issued again since 09.11.2012. |
| PLÖ | prefix | letters | Kreis Plön | Schleswig-Holstein | yes | Currently assigned. |
| PM | prefix | letters | Landkreis Potsdam-Mittelmark | Brandenburg | yes | Currently assigned. |
| PN | prefix | letters | Saale-Orla-Kreis | Thüringen | yes | Derived from Pößneck. Reactivated former plate code (license plate liberalization), issued again since 29.11.2012. |
| PR | prefix | letters | Landkreis Prignitz | Brandenburg | yes | Currently assigned. |
| PRÜ | prefix | letters | Eifelkreis Bitburg-Prüm | Rheinland-Pfalz | yes | Reactivated former plate code (license plate liberalization), issued again since 14.11.2012. |
| PS | prefix | letters | Stadt Pirmasens / Landkreis Südwestpfalz | Rheinland-Pfalz | yes | Used by the city and the district. |
| PW | prefix | letters | Landkreis Vorpommern-Greifswald ohne die Stadt Greifswald | Mecklenburg-Vorpommern | yes | Derived from Pasewalk. Reactivated former plate code (license plate liberalization), issued again since 14.03.2013. |
| PZ | prefix | letters | Landkreis Uckermark | Brandenburg | yes | Derived from Prenzlau. Reactivated former plate code (license plate liberalization), issued again since 03.04.2014. |
| QFT | prefix | letters | Saalekreis | Sachsen-Anhalt | yes | Derived from Querfurt. Reactivated former plate code (license plate liberalization), issued again since 27.11.2012. |
| QLB | prefix | letters | Landkreis Harz | Sachsen-Anhalt | yes | Derived from Quedlinburg. Reactivated former plate code (license plate liberalization), issued again since 27.11.2012. |
| R | prefix | letters | Stadt Regensburg / Landkreis Regensburg | Bayern | yes | Used by the city and the district. |
| RA | prefix | letters | Landkreis Rastatt | Baden-Württemberg | yes | Currently assigned. |
| RC | prefix | letters | Vogtlandkreis | Sachsen | yes | Derived from Reichenbach. Reactivated former plate code (license plate liberalization), issued again since 09.11.2012. |
| RD | prefix | letters | Kreis Rendsburg-Eckernförde | Schleswig-Holstein | yes | Currently assigned. |
| RDG | prefix | letters | Landkreis Vorpommern-Rügen ohne die Stadt Stralsund | Mecklenburg-Vorpommern | yes | Derived from Ribnitz-Damgarten. Reactivated former plate code (license plate liberalization), issued again since 15.03.2013. |
| RE | prefix | letters | Kreis Recklinghausen | Nordrhein-Westfalen | yes | Currently assigned. |
| REG | prefix | letters | Landkreis Regen | Bayern | yes | Currently assigned. |
| REH | prefix | letters | Landkreis Hof / Landkreis Wunsiedel im Fichtelgebirge | Bayern | yes | Derived from Rehau. Reactivated former plate code (license plate liberalization), issued again since 10.07.2013. Used by several registration districts. |
| REI | prefix | letters | Landkreis Berchtesgadener Land | Bayern | yes | Derived from Bad Reichenhall. Reactivated former plate code (license plate liberalization), issued again since 15.09.2016. |
| RG | prefix | letters | Landkreis Meißen | Sachsen | yes | Derived from Riesa, Großenhain. Reactivated former plate code (license plate liberalization), issued again since 09.11.2012. |
| RH | prefix | letters | Landkreis Roth | Bayern | yes | Currently assigned. |
| RI | prefix | letters | Landkreis Schaumburg | Niedersachsen | yes | Derived from Rinteln. Reactivated former plate code (license plate liberalization), issued again since 15.11.2012. |
| RID | prefix | letters | Landkreis Kelheim | Bayern | yes | Derived from Riedenburg. Reactivated former plate code (license plate liberalization), issued again since 10.07.2013. |
| RIE | prefix | letters | Landkreis Meißen | Sachsen | yes | Derived from Riesa. Reactivated former plate code (license plate liberalization), issued again since 09.11.2012. |
| RL | prefix | letters | Landkreis Mittelsachsen | Sachsen | yes | Derived from Rochlitz. Reactivated former plate code (license plate liberalization), issued again since 09.11.2012. |
| RM | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | yes | Derived from Röbel/Müritz. Reactivated former plate code (license plate liberalization), issued again since 18.03.2013. |
| RN | prefix | letters | Landkreis Havelland | Brandenburg | yes | Derived from Rathenow. Reactivated former plate code (license plate liberalization), issued again since 04.01.2016. |
| RO | prefix | letters | Stadt Rosenheim / Landkreis Rosenheim | Bayern | yes | Used by the city and the district. |
| ROD | prefix | letters | Landkreis Cham / Landkreis Schwandorf | Bayern | yes | Derived from Roding. Reactivated former plate code (license plate liberalization), issued again since 10.07.2013. Used by several registration districts. |
| ROF | prefix | letters | Landkreis Hersfeld-Rotenburg | Hessen | yes | Derived from Rotenburg an der Fulda. Reactivated former plate code (license plate liberalization), issued again since 01.08.2013. |
| ROK | prefix | letters | Donnersbergkreis | Rheinland-Pfalz | yes | Derived from Rockenhausen. Reactivated former plate code (license plate liberalization), issued again since 15.07.2013. |
| ROL | prefix | letters | Landkreis Kelheim / Landkreis Landshut | Bayern | yes | Derived from Rottenburg an der Laaber. Reactivated former plate code (license plate liberalization), issued again since 10.07.2013. Used by several registration districts. |
| ROS | prefix | letters | Landkreis Rostock | Mecklenburg-Vorpommern | yes | Reactivated former plate code (license plate liberalization), issued again since 18.03.2013. |
| ROT | prefix | letters | Landkreis Ansbach | Bayern | yes | Derived from Rothenburg ob der Tauber. Reactivated former plate code (license plate liberalization), issued again since 10.07.2013. |
| ROW | prefix | letters | Landkreis Rotenburg (Wümme) | Niedersachsen | yes | Currently assigned. |
| RP | prefix | letters | Rhein-Pfalz-Kreis | Rheinland-Pfalz | yes | Currently assigned. |
| RS | prefix | letters | Stadt Remscheid | Nordrhein-Westfalen | yes | Currently assigned. |
| RSL | prefix | letters | Stadt Dessau-Roßlau | Sachsen-Anhalt | yes | Reactivated former plate code (license plate liberalization), issued again since 27.11.2012. |
| RT | prefix | letters | Landkreis Reutlingen | Baden-Württemberg | yes | Currently assigned. |
| RU | prefix | letters | Landkreis Saalfeld-Rudolstadt | Thüringen | yes | Reactivated former plate code (license plate liberalization), issued again since 29.11.2012. |
| RÜD | prefix | letters | Rheingau-Taunus-Kreis | Hessen | yes | Derived from Rüdesheim. |
| RÜG | prefix | letters | Landkreis Vorpommern-Rügen ohne die Stadt Stralsund | Mecklenburg-Vorpommern | yes | Available as an option since 15.03.2013 under license plate liberalization. |
| RV | prefix | letters | Landkreis Ravensburg | Baden-Württemberg | yes | Currently assigned. |
| RW | prefix | letters | Landkreis Rottweil | Baden-Württemberg | yes | Currently assigned. |
| RY | prefix | letters | Stadt Rheydt | Nordrhein-Westfalen | no | Being phased out (no longer issued since 01.01.1975); administered by the registration authority of the city of Mönchengladbach. |
| RZ | prefix | letters | Kreis Herzogtum Lauenburg | Schleswig-Holstein | yes | Derived from Ratzeburg. |
| S | prefix | letters | Stadt Stuttgart | Baden-Württemberg | yes | Currently assigned. |
| SAB | prefix | letters | Landkreis Trier-Saarburg | Rheinland-Pfalz | yes | Reactivated former plate code (license plate liberalization), issued again since 19.11.2012. |
| SAD | prefix | letters | Landkreis Schwandorf | Bayern | yes | Currently assigned. |
| SÄK | prefix | letters | Landkreis Waldshut | Baden-Württemberg | yes | Derived from Bad Säckingen. Reactivated former plate code (license plate liberalization), issued again since 15.03.2021. |
| SAN | prefix | letters | Landkreis Hof / Landkreis Kronach / Landkreis Kulmbach | Bayern | yes | Derived from Stadtsteinach. Reactivated former plate code (license plate liberalization), issued again since 10.07.2013. Used by several registration districts. |
| SAW | prefix | letters | Altmarkkreis Salzwedel | Sachsen-Anhalt | yes | Currently assigned. |
| SB | prefix | letters | Regionalverband Saarbrücken ohne die Stadt Völklingen | Saarland | yes | Currently assigned. |
| SBG | prefix | letters | Landkreis Vorpommern-Greifswald ohne die Stadt Greifswald | Mecklenburg-Vorpommern | yes | Derived from Strasburg. Reactivated former plate code (license plate liberalization), issued again since 10.07.2013. |
| SBK | prefix | letters | Salzlandkreis | Sachsen-Anhalt | yes | Derived from Schönebeck. Reactivated former plate code (license plate liberalization), issued again since 27.11.2012. |
| SC | prefix | letters | Stadt Schwabach | Bayern | yes | Being phased out for the former district (administered by the Roth registration authority). |
| SCZ | prefix | letters | Saale-Orla-Kreis | Thüringen | yes | Derived from Schleiz. Reactivated former plate code (license plate liberalization), issued again since 29.11.2012. |
| SDH | prefix | letters | Kyffhäuserkreis | Thüringen | yes | Derived from Sondershausen. Reactivated former plate code (license plate liberalization), issued again since 29.11.2012. |
| SDL | prefix | letters | Landkreis Stendal | Sachsen-Anhalt | yes | Currently assigned. |
| SDT | prefix | letters | Landkreis Uckermark | Brandenburg | yes | Derived from Schwedt. Reactivated former plate code (license plate liberalization), issued again since 03.04.2014. |
| SE | prefix | letters | Kreis Segeberg | Schleswig-Holstein | yes | Currently assigned. |
| SEB | prefix | letters | Landkreis Sächsische Schweiz-Osterzgebirge | Sachsen | yes | Derived from Sebnitz. Reactivated former plate code (license plate liberalization), issued again since 12.11.2012. |
| SEE | prefix | letters | Landkreis Märkisch-Oderland | Brandenburg | yes | Derived from Seelow. Reactivated former plate code (license plate liberalization), issued again since 18.03.2013. |
| SEF | prefix | letters | Landkreis Neustadt an der Aisch-Bad Windsheim | Bayern | yes | Derived from Scheinfeld. Reactivated former plate code (license plate liberalization), issued again since 10.07.2013. |
| SEL | prefix | letters | Landkreis Wunsiedel im Fichtelgebirge | Bayern | yes | Derived from Selb. Reactivated former plate code (license plate liberalization), issued again since 10.07.2013. |
| SF | prefix | letters | Landkreis Sonthofen / Landkreis Oberallgäu | Bayern | no | Being phased out (no longer issued since 12.02.1979); administered by the Oberallgäu registration authority. |
| SFA | prefix | letters | Landkreis Soltau-Fallingbostel | Niedersachsen | no | Being phased out (no longer issued since 01.08.2011); administered by the Heidekreis registration authority. |
| SFB | prefix | letters | Landkreis Oberspreewald-Lausitz | Brandenburg | yes | Derived from Senftenberg. Reactivated former plate code (license plate liberalization), issued again since 15.03.2013. |
| SFT | prefix | letters | Salzlandkreis | Sachsen-Anhalt | yes | Derived from Staßfurt. Reactivated former plate code (license plate liberalization), issued again since 27.11.2012. |
| SG | prefix | letters | Stadt Solingen | Nordrhein-Westfalen | yes | Currently assigned. |
| SGH | prefix | letters | Landkreis Mansfeld-Südharz | Sachsen-Anhalt | yes | Derived from Sangerhausen. Reactivated former plate code (license plate liberalization), issued again since 27.11.2012. |
| SHA | prefix | letters | Landkreis Schwäbisch Hall | Baden-Württemberg | yes | Currently assigned. |
| SHG | prefix | letters | Landkreis Schaumburg | Niedersachsen | yes | Derived from Stadthagen. |
| SHK | prefix | letters | Saale-Holzland-Kreis | Thüringen | yes | Currently assigned. |
| SHL | prefix | letters | Stadt Suhl | Thüringen | yes | Being phased out for the former district (administered by the Hildburghausen registration authority). |
| SI | prefix | letters | Kreis Siegen-Wittgenstein | Nordrhein-Westfalen | yes | Currently assigned. |
| SIG | prefix | letters | Landkreis Sigmaringen | Baden-Württemberg | yes | Currently assigned. |
| SIM | prefix | letters | Rhein-Hunsrück-Kreis | Rheinland-Pfalz | yes | Derived from Simmern. |
| SK | prefix | letters | Saalekreis | Sachsen-Anhalt | yes | Currently assigned. |
| SL | prefix | letters | Kreis Schleswig-Flensburg | Schleswig-Holstein | yes | Currently assigned. |
| SLE | prefix | letters | Kreis Düren / Kreis Euskirchen | Nordrhein-Westfalen | yes | Derived from Schleiden. Reactivated former plate code (license plate liberalization), issued again since 20.02.2013. Used by several registration districts. |
| SLF | prefix | letters | Landkreis Saalfeld-Rudolstadt | Thüringen | yes | Currently assigned. |
| SLG | prefix | letters | Landkreis Ravensburg / Landkreis Sigmaringen | Baden-Württemberg | yes | Derived from Saulgau. Reactivated former plate code (license plate liberalization), issued again since 22.07.2020. Used by several registration districts. |
| SLK | prefix | letters | Salzlandkreis | Sachsen-Anhalt | yes | Currently assigned. |
| SLN | prefix | letters | Landkreis Altenburger Land | Thüringen | yes | Derived from Schmölln. Reactivated former plate code (license plate liberalization), issued again since 29.11.2012. |
| SLS | prefix | letters | Landkreis Saarlouis | Saarland | yes | Currently assigned. |
| SLÜ | prefix | letters | Main-Kinzig-Kreis | Hessen | yes | Derived from Schlüchtern. Reactivated former plate code (license plate liberalization), issued again since 02.01.2013. |
| SLZ | prefix | letters | Wartburgkreis | Thüringen | yes | Derived from Bad Salzungen. Reactivated former plate code (license plate liberalization), issued again since 29.11.2012. |
| SM | prefix | letters | Landkreis Schmalkalden-Meiningen | Thüringen | yes | Currently assigned. |
| SMÜ | prefix | letters | Landkreis Augsburg | Bayern | yes | Derived from Schwabmünchen. Reactivated former plate code (license plate liberalization), issued again since 01.03.2017. |
| SN | prefix | letters | Stadt Schwerin | Mecklenburg-Vorpommern | yes | Being phased out for the former district (administered by the Ludwigslust-Parchim registration authority). |
| SNH | prefix | letters | Rhein-Neckar-Kreis | Baden-Württemberg | yes | Derived from Sinsheim. Reactivated former plate code (license plate liberalization), issued again since 01.10.2026. |
| SO | prefix | letters | Kreis Soest | Nordrhein-Westfalen | yes | Currently assigned. |
| SOB | prefix | letters | Landkreis Neuburg-Schrobenhausen | Bayern | yes | Reactivated former plate code (license plate liberalization), issued again since 10.07.2013. |
| SOG | prefix | letters | Landkreis Weilheim-Schongau | Bayern | yes | Reactivated former plate code (license plate liberalization), issued again since 16.09.2013. |
| SOK | prefix | letters | Saale-Orla-Kreis | Thüringen | yes | Currently assigned. |
| SOL | prefix | letters | Landkreis Soltau | Niedersachsen | no | Being phased out (no longer issued since 05.04.1978); administered by the Heidekreis registration authority. |
| SÖM | prefix | letters | Landkreis Sömmerda | Thüringen | yes | Currently assigned. |
| SON | prefix | letters | Landkreis Sonneberg | Thüringen | yes | Currently assigned. |
| SP | prefix | letters | Stadt Speyer | Rheinland-Pfalz | yes | Being phased out for the former district (administered by the Rhein-Pfalz-Kreis registration authority). |
| SPB | prefix | letters | Landkreis Spree-Neiße | Brandenburg | yes | Derived from Spremberg. Reactivated former plate code (license plate liberalization), issued again since 19.03.2013. |
| SPN | prefix | letters | Landkreis Spree-Neiße | Brandenburg | yes | Currently assigned. |
| SPR | prefix | letters | Landkreis Springe | Niedersachsen | no | Being phased out (no longer issued since 01.03.1974); administered by the Region Hannover registration authority. Reintroduction in the Region Hannover announced (expected in 2027), not yet issued. |
| SR | prefix | letters | Landkreis Straubing-Bogen / Stadt Straubing | Bayern | yes | Used by the city and the district. |
| SRB | prefix | letters | Landkreis Märkisch-Oderland | Brandenburg | yes | Derived from Strausberg. Reactivated former plate code (license plate liberalization), issued again since 18.03.2013. |
| SRO | prefix | letters | Saale-Holzland-Kreis | Thüringen | yes | Derived from Stadtroda. Reactivated former plate code (license plate liberalization), issued again since 29.11.2012. |
| ST | prefix | letters | Kreis Steinfurt | Nordrhein-Westfalen | yes | Currently assigned. |
| STA | prefix | letters | Landkreis Starnberg | Bayern | yes | Currently assigned. |
| STB | prefix | letters | Landkreis Ludwigslust-Parchim | Mecklenburg-Vorpommern | yes | Derived from Sternberg. Reactivated former plate code (license plate liberalization), issued again since 01.08.2013. |
| STD | prefix | letters | Landkreis Stade | Niedersachsen | yes | Currently assigned. |
| STE | prefix | letters | Landkreis Lichtenfels | Bayern | yes | Derived from Staffelstein. Reactivated former plate code (license plate liberalization), issued again since 16.07.2013. |
| STH | prefix | letters | Landkreis Schaumburg-Lippe | Niedersachsen | no | Being phased out (no longer issued since 05.04.1978); administered by the Schaumburg registration authority. |
| STL | prefix | letters | Erzgebirgskreis | Sachsen | yes | Derived from Stollberg. Reactivated former plate code (license plate liberalization), issued again since 09.11.2012. |
| STO | prefix | letters | Landkreis Konstanz / Landkreis Sigmaringen | Baden-Württemberg | yes | Derived from Stockach. Reactivated former plate code (license plate liberalization), issued again since 01.03.2021. Used by several registration districts. |
| SU | prefix | letters | Rhein-Sieg-Kreis | Nordrhein-Westfalen | yes | Derived from Siegburg. |
| SUL | prefix | letters | Landkreis Amberg-Sulzbach | Bayern | yes | Derived from Sulzbach-Rosenberg. Reactivated former plate code (license plate liberalization), issued again since 12.07.2013. |
| SÜW | prefix | letters | Landkreis Südliche Weinstraße | Rheinland-Pfalz | yes | Currently assigned. |
| SW | prefix | letters | Stadt Schweinfurt / Landkreis Schweinfurt | Bayern | yes | Used by the city and the district. |
| SWA | prefix | letters | Rheingau-Taunus-Kreis | Hessen | yes | Derived from Schwalbach. Reactivated former plate code (license plate liberalization), issued again since 15.08.2013. |
| SY | prefix | letters | Landkreis Diepholz | Niedersachsen | yes | Derived from Syke. Reactivated former plate code (license plate liberalization), issued again since 23.04.2018. |
| SZ | prefix | letters | Stadt Salzgitter | Niedersachsen | yes | Currently assigned. |
| SZB | prefix | letters | Erzgebirgskreis | Sachsen | yes | Derived from Schwarzenberg. Reactivated former plate code (license plate liberalization), issued again since 09.11.2012. |
| TBB | prefix | letters | Main-Tauber-Kreis | Baden-Württemberg | yes | Derived from Tauberbischofsheim. |
| TDO | prefix | letters | Landkreis Nordsachsen | Sachsen | yes | Derived from Torgau, Delitzsch, Oschatz. |
| TE | prefix | letters | Kreis Steinfurt | Nordrhein-Westfalen | yes | Derived from Tecklenburg. Reactivated former plate code (license plate liberalization), issued again since 03.07.2013. |
| TET | prefix | letters | Landkreis Rostock | Mecklenburg-Vorpommern | yes | Derived from Teterow. Reactivated former plate code (license plate liberalization), issued again since 18.03.2013. |
| TF | prefix | letters | Landkreis Teltow-Fläming | Brandenburg | yes | Currently assigned. |
| TG | prefix | letters | Landkreis Nordsachsen | Sachsen | yes | Derived from Torgau. Reactivated former plate code (license plate liberalization), issued again since 09.11.2012. |
| TIR | prefix | letters | Landkreis Tirschenreuth | Bayern | yes | Currently assigned. |
| TO | prefix | letters | Landkreis Nordsachsen | Sachsen | yes | Derived from Torgau, Oschatz. Reactivated former plate code (license plate liberalization), issued again since 09.11.2012. |
| TÖL | prefix | letters | Landkreis Bad Tölz-Wolfratshausen | Bayern | yes | Currently assigned. |
| TÖN | prefix | letters | Kreis Eiderstedt | Schleswig-Holstein | no | Being phased out (no longer issued since 26.04.1970); administered by the Nordfriesland registration authority. |
| TP | prefix | letters | Landkreis Uckermark | Brandenburg | yes | Derived from Templin. Reactivated former plate code (license plate liberalization), issued again since 03.04.2014. |
| TR | prefix | letters | Stadt Trier / Landkreis Trier-Saarburg | Rheinland-Pfalz | yes | Used by the city and the district. |
| TS | prefix | letters | Landkreis Traunstein | Bayern | yes | Currently assigned. |
| TT | prefix | letters | Bodenseekreis | Baden-Württemberg | yes | Derived from Tettnang. Reactivated former plate code (license plate liberalization), issued again since 03.02.2020. |
| TÜ | prefix | letters | Landkreis Tübingen | Baden-Württemberg | yes | Currently assigned. |
| TUT | prefix | letters | Landkreis Tuttlingen | Baden-Württemberg | yes | Currently assigned. |
| ÜB | prefix | letters | Bodenseekreis / Landkreis Ravensburg / Landkreis Sigmaringen | Baden-Württemberg | yes | Derived from Überlingen. Reactivated former plate code (license plate liberalization), issued again since 03.02.2020. Used by several registration districts. |
| UE | prefix | letters | Landkreis Uelzen | Niedersachsen | yes | Currently assigned. |
| UEM | prefix | letters | Landkreis Vorpommern-Greifswald ohne die Stadt Greifswald | Mecklenburg-Vorpommern | yes | Derived from Ueckermünde. Reactivated former plate code (license plate liberalization), issued again since 14.03.2013. |
| UER | prefix | letters | Landkreis Vorpommern-Greifswald | Mecklenburg-Vorpommern | no | According to the KBA, still designated but not issued. Former code of the district of Uecker-Randow, being phased out. |
| UFF | prefix | letters | Landkreis Neustadt an der Aisch-Bad Windsheim | Bayern | yes | Derived from Uffenheim. Reactivated former plate code (license plate liberalization), issued again since 10.07.2013. |
| UH | prefix | letters | Unstrut-Hainich-Kreis | Thüringen | yes | Currently assigned. |
| UL | prefix | letters | Stadt Ulm / Alb-Donau-Kreis | Baden-Württemberg | yes | Used by the city and the district. |
| UM | prefix | letters | Landkreis Uckermark | Brandenburg | yes | Currently assigned. |
| UN | prefix | letters | Kreis Unna | Nordrhein-Westfalen | yes | Currently assigned. |
| USI | prefix | letters | Hochtaunuskreis | Hessen | yes | Derived from Usingen. Reactivated former plate code (license plate liberalization), issued again since 02.01.2013. |
| V | prefix | letters | Vogtlandkreis | Sachsen | yes | Currently assigned. |
| VAI | prefix | letters | Landkreis Ludwigsburg | Baden-Württemberg | yes | Derived from Vaihingen. Reactivated former plate code (license plate liberalization), issued again since 14.07.2014. |
| VB | prefix | letters | Vogelsbergkreis | Hessen | yes | Currently assigned. |
| VEC | prefix | letters | Landkreis Vechta | Niedersachsen | yes | Currently assigned. |
| VER | prefix | letters | Landkreis Verden | Niedersachsen | yes | Currently assigned. |
| VG | prefix | letters | Landkreis Vorpommern-Greifswald | Mecklenburg-Vorpommern | yes | Currently assigned. |
| VIB | prefix | letters | Landkreis Landshut / Landkreis Mühldorf a.Inn / Landkreis Rottal-Inn | Bayern | yes | Derived from Vilsbiburg. Reactivated former plate code (license plate liberalization), issued again since 10.07.2013. Used by several registration districts. |
| VIE | prefix | letters | Kreis Viersen | Nordrhein-Westfalen | yes | Currently assigned. |
| VIT | prefix | letters | Landkreis Regen | Bayern | yes | Derived from Viechtach. Reactivated former plate code (license plate liberalization), issued again since 01.03.2018. |
| VK | prefix | letters | Stadt Völklingen | Saarland | yes | Currently assigned. |
| VL | prefix | letters | Landkreis Villingen | Baden-Württemberg | no | Being phased out (no longer issued since 01.01.1972); administered by the Schwarzwald-Baar-Kreis registration authority. |
| VOF | prefix | letters | Landkreis Vilshofen | Bayern | no | Being phased out (no longer issued since 01.05.1973); administered by the Passau and Deggendorf registration authorities. |
| VOH | prefix | letters | Landkreis Neustadt an der Waldnaab | Bayern | yes | Derived from Vohenstrauß. Reactivated former plate code (license plate liberalization), issued again since 10.07.2013. |
| VR | prefix | letters | Landkreis Vorpommern-Rügen ohne die Stadt Stralsund | Mecklenburg-Vorpommern | yes | Currently assigned. |
| VS | prefix | letters | Schwarzwald-Baar-Kreis | Baden-Württemberg | yes | Derived from Villingen-Schwenningen. |
| W | prefix | letters | Stadt Wuppertal | Nordrhein-Westfalen | yes | Currently assigned. |
| WA | prefix | letters | Landkreis Waldeck-Frankenberg | Hessen | yes | Reactivated former plate code (license plate liberalization), issued again since 04.11.2013. |
| WAF | prefix | letters | Kreis Warendorf | Nordrhein-Westfalen | yes | Currently assigned. |
| WAK | prefix | letters | Wartburgkreis | Thüringen | yes | Currently assigned. |
| WAN | prefix | letters | Stadt Herne | Nordrhein-Westfalen | yes | Derived from Wanne. Reactivated former plate code (license plate liberalization), issued again since 12.12.2012. |
| WAR | prefix | letters | Kreis Höxter | Nordrhein-Westfalen | yes | Derived from Warburg. Reactivated former plate code (license plate liberalization), issued again since 08.11.2019. |
| WAT | prefix | letters | Stadt Bochum | Nordrhein-Westfalen | yes | Derived from Wattenscheid. Reactivated former plate code (license plate liberalization), issued again since 14.11.2012. |
| WB | prefix | letters | Landkreis Wittenberg | Sachsen-Anhalt | yes | Currently assigned. |
| WBG | prefix | letters | Stadt Wolfsburg | Niedersachsen | no | According to the KBA, designated but not issued (Wolfsburg uses WOB). |
| WBS | prefix | letters | Landkreis Eichsfeld | Thüringen | yes | Derived from Worbis. Reactivated former plate code (license plate liberalization), issued again since 29.11.2012. |
| WD | prefix | letters | Kreis Wiedenbrück | Nordrhein-Westfalen | no | Being phased out (no longer issued since 01.01.1973); administered by the Gütersloh registration authority. |
| WDA | prefix | letters | Landkreis Zwickau | Sachsen | yes | Derived from Werdau. Reactivated former plate code (license plate liberalization), issued again since 09.11.2012. |
| WE | prefix | letters | Stadt Weimar | Thüringen | yes | Being phased out for the former district (administered by the Weimarer Land registration authority). |
| WEB | prefix | letters | Oberwesterwaldkreis | Rheinland-Pfalz | no | Being phased out (no longer issued since 16.03.1974); administered by the Westerwaldkreis registration authority. |
| WEG | prefix | letters | Landkreis Wegscheid | Bayern | no | Being phased out (no longer issued since 01.05.1973); administered by the Passau registration authority. |
| WEL | prefix | letters | Landkreis Limburg-Weilburg | Hessen | yes | Reactivated former plate code (license plate liberalization), issued again since 02.01.2013. |
| WEM | prefix | letters | Landkreis Wesermünde | Niedersachsen | no | Being phased out (no longer issued since 05.04.1978); administered by the Cuxhaven registration authority. |
| WEN | prefix | letters | Stadt Weiden in der Oberpfalz | Bayern | yes | Currently assigned. |
| WER | prefix | letters | Landkreis Augsburg / Landkreis Dillingen an der Donau | Bayern | yes | Derived from Wertingen. Reactivated former plate code (license plate liberalization), issued again since 10.07.2013. Used by several registration districts. |
| WES | prefix | letters | Kreis Wesel | Nordrhein-Westfalen | yes | Currently assigned. |
| WF | prefix | letters | Landkreis Wolfenbüttel | Niedersachsen | yes | Currently assigned. |
| WG | prefix | letters | Landkreis Ravensburg | Baden-Württemberg | yes | Derived from Wangen. Reactivated former plate code (license plate liberalization), issued again since 22.07.2020. |
| WHV | prefix | letters | Stadt Wilhelmshaven | Niedersachsen | yes | Currently assigned. |
| WI | prefix | letters | Stadt Wiesbaden | Hessen | yes | Currently assigned. |
| WIL | prefix | letters | Landkreis Bernkastel-Wittlich | Rheinland-Pfalz | yes | Currently assigned. |
| WIS | prefix | letters | Landkreis Nordwestmecklenburg ohne die Stadt Wismar | Mecklenburg-Vorpommern | yes | Reactivated former plate code (license plate liberalization), issued again since 02.04.2013. |
| WIT | prefix | letters | Ennepe-Ruhr-Kreis | Nordrhein-Westfalen | yes | Derived from Witten. Reactivated former plate code (license plate liberalization), issued again since 14.11.2012. |
| WIZ | prefix | letters | Werra-Meißner-Kreis | Hessen | yes | Derived from Witzenhausen. Reactivated former plate code (license plate liberalization), issued again since 16.09.2013. |
| WK | prefix | letters | Landkreis Ostprignitz-Ruppin | Brandenburg | yes | Derived from Wittstock. Reactivated former plate code (license plate liberalization), issued again since 18.03.2013. |
| WL | prefix | letters | Landkreis Harburg | Niedersachsen | yes | Derived from Winsen (Luhe). |
| WLG | prefix | letters | Landkreis Vorpommern-Greifswald ohne die Stadt Greifswald | Mecklenburg-Vorpommern | yes | Derived from Wolgast. Reactivated former plate code (license plate liberalization), issued again since 14.03.2013. |
| WM | prefix | letters | Landkreis Weilheim-Schongau | Bayern | yes | Currently assigned. |
| WMS | prefix | letters | Landkreis Börde | Sachsen-Anhalt | yes | Derived from Wolmirstedt. Reactivated former plate code (license plate liberalization), issued again since 27.11.2012. |
| WN | prefix | letters | Rems-Murr-Kreis | Baden-Württemberg | yes | Derived from Waiblingen. |
| WND | prefix | letters | Landkreis St. Wendel | Saarland | yes | Currently assigned. |
| WO | prefix | letters | Stadt Worms | Rheinland-Pfalz | yes | Currently assigned. |
| WOB | prefix | letters | Stadt Wolfsburg | Niedersachsen | yes | Currently assigned. |
| WOH | prefix | letters | Landkreis Kassel | Hessen | yes | Derived from Wolfhagen. Reactivated former plate code (license plate liberalization), issued again since 02.01.2013. |
| WOL | prefix | letters | Landkreis Freudenstadt / Ortenaukreis | Baden-Württemberg | yes | Derived from Wolfach. Reactivated former plate code (license plate liberalization), issued again since 31.03.2014. Used by several registration districts. |
| WOR | prefix | letters | Landkreis Bad Tölz-Wolfratshausen / Landkreis München / Landkreis Starnberg | Bayern | yes | Reactivated former plate code (license plate liberalization), issued again since 10.07.2013. Used by several registration districts. |
| WOS | prefix | letters | Landkreis Freyung-Grafenau | Bayern | yes | Derived from Wolfstein. Reactivated former plate code (license plate liberalization), issued again since 10.07.2013. |
| WR | prefix | letters | Landkreis Harz | Sachsen-Anhalt | yes | Derived from Wernigerode. Reactivated former plate code (license plate liberalization), issued again since 27.11.2012. |
| WRN | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | yes | Derived from Waren. Reactivated former plate code (license plate liberalization), issued again since 18.03.2013. |
| WS | prefix | letters | Landkreis Mühldorf a.Inn / Landkreis Rosenheim | Bayern | yes | Derived from Wasserburg. Reactivated former plate code (license plate liberalization), issued again since 10.07.2013. Used by several registration districts. |
| WSF | prefix | letters | Burgenlandkreis | Sachsen-Anhalt | yes | Derived from Weißenfels. Reactivated former plate code (license plate liberalization), issued again since 27.11.2012. |
| WST | prefix | letters | Landkreis Ammerland | Niedersachsen | yes | Derived from Westerstede. |
| WSW | prefix | letters | Landkreis Görlitz | Sachsen | yes | Derived from Weißwasser. Reactivated former plate code (license plate liberalization), issued again since 09.11.2012. |
| WT | prefix | letters | Landkreis Waldshut | Baden-Württemberg | yes | Currently assigned. |
| WTL | prefix | letters | Landkreis Osnabrück | Niedersachsen | yes | Derived from Wittlage. Reactivated former plate code (license plate liberalization), issued again since 11.06.2018. |
| WTM | prefix | letters | Landkreis Wittmund | Niedersachsen | yes | Currently assigned. |
| WÜ | prefix | letters | Stadt Würzburg / Landkreis Würzburg | Bayern | yes | Used by the city and the district. |
| WUG | prefix | letters | Landkreis Weißenburg-Gunzenhausen | Bayern | yes | Currently assigned. |
| WÜM | prefix | letters | Landkreis Cham | Bayern | yes | Derived from Waldmünchen. Reactivated former plate code (license plate liberalization), issued again since 10.07.2013. |
| WUN | prefix | letters | Landkreis Wunsiedel im Fichtelgebirge | Bayern | yes | Currently assigned. |
| WUR | prefix | letters | Landkreis Leipzig | Sachsen | yes | Derived from Wurzen. Reactivated former plate code (license plate liberalization), issued again since 09.11.2012. |
| WW | prefix | letters | Westerwaldkreis | Rheinland-Pfalz | yes | Currently assigned. |
| WZ | prefix | letters | Lahn-Dill-Kreis | Hessen | yes | Derived from Wetzlar. Reactivated former plate code (license plate liberalization), issued again since 01.07.2012. |
| WZL | prefix | letters | Landkreis Börde | Sachsen-Anhalt | yes | Derived from Wanzleben. Reactivated former plate code (license plate liberalization), issued again since 27.11.2012. |
| Z | prefix | letters | Landkreis Zwickau | Sachsen | yes | Currently assigned. |
| ZE | prefix | letters | Landkreis Anhalt-Bitterfeld | Sachsen-Anhalt | yes | Derived from Zerbst. Reactivated former plate code (license plate liberalization), issued again since 27.11.2012. |
| ZEL | prefix | letters | Landkreis Cochem-Zell | Rheinland-Pfalz | yes | Reactivated former plate code (license plate liberalization), issued again since 15.11.2012. |
| ZI | prefix | letters | Landkreis Görlitz | Sachsen | yes | Derived from Zittau. Reactivated former plate code (license plate liberalization), issued again since 09.11.2012. |
| ZIG | prefix | letters | Schwalm-Eder-Kreis | Hessen | yes | Derived from Ziegenhain. Reactivated former plate code (license plate liberalization), issued again since 16.03.2015. |
| ZP | prefix | letters | Erzgebirgskreis | Sachsen | yes | Derived from Zschopau. Reactivated former plate code (license plate liberalization), issued again since 09.11.2012. |
| ZR | prefix | letters | Landkreis Greiz | Thüringen | yes | Derived from Zeulenroda. Reactivated former plate code (license plate liberalization), issued again since 29.11.2012. |
| ZS | prefix | letters | Landkreis Teltow-Fläming | Brandenburg | yes | Derived from Zossen. Reactivated former plate code (license plate liberalization), issued again since 03.03.2025. |
| ZW | prefix | letters | Stadt Zweibrücken / Landkreis Südwestpfalz | Rheinland-Pfalz | yes | Used by the city and the district. |
| ZZ | prefix | letters | Burgenlandkreis | Sachsen-Anhalt | yes | Derived from Zeitz. Reactivated former plate code (license plate liberalization), issued again since 27.11.2012. |
