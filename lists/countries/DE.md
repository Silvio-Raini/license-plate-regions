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

- Inactive: 52 codes listed by the KBA as being phased out, plus OVP, UER and WBG (according to the KBA, designated but not issued; as a result, OVP and UER are in practice also being phased out).
- 28 active codes are additionally being phased out in a former district (e.g. AM, C, L, HZ). This is noted in `notes`.

## Modelling

- One object per code. Multiple districts are listed in `region_name` separated by “ / ”; for BK, two federal states are also listed in `parent_region`.
- Past abolitions of a still-active code in individual former districts (apart from those listed by the KBA) are not recorded.

## Special cases

- SNH: active again since 1 October 2026 (still listed as being phased out in the KBA list of 16 April 2026).
- VIB: district of Mühldorf a.Inn added (documented as having been issued since 2 January 2019; missing from the KBA list).
- MU (district of Munich, since 19 January 2026) and MUC (city of Munich) are new codes.
- BU, SPR, NRÜ: return in the Hanover Region announced for 2027; still `is_active: false`.

## Excluded

- Federal, state, police, military and diplomatic plates (BD, BP, BW, BWL, BYL, BBL, HEL, LSA, LSN, MVL, NL, NRW, RPL, SAL, SH, THL, THW, X, Y, 0).
- ROH (Rotenburg in Hannover): all plates exchanged in 1995.
- Pre-1956 plates and GDR plates.
- “AG”: empty record in a Wikipedia list, with no evidence.

## Gaps

- The latest KBA list (as of 5 December 2026) could not be retrieved in full. The text of the edition of 16 April 2026 was used; only section A was compared with the version of 5 December 2026 (identical).
- Data on reintroduction and abolition, as well as “Derived from”, come solely from Wikipedia.

## Sources

# Sources DE (retrieved 30 December 2026)

## Official

- KBA, “Kfz-Kennzeichen und auslaufende Kennzeichen in Deutschland”, as of 16 April 2026: https://www.kba.de/SharedDocs/Downloads/DE/Presse/kfz_kennzeichenliste_faltblatt.pdf?__blob=publicationFile&v=24
- KBA, overview from A to Z, as of 5 December 2026 (only section A could be retrieved): https://www.kba.de/DE/Service/Kennzeichen/kennzeichen_node.html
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
| A | prefix | letters | City of Augsburg / District of Augsburg | Bavaria | yes | Used by the city and the district. |
| AA | prefix | letters | Ostalbkreis | Baden-Württemberg | yes | Derived from Aalen. |
| AB | prefix | letters | City of Aschaffenburg / District of Aschaffenburg | Bavaria | yes | Used by the city and the district. |
| ABG | prefix | letters | District of Altenburger Land | Thuringia | yes | Currently assigned. |
| ABI | prefix | letters | District of Anhalt-Bitterfeld | Saxony-Anhalt | yes | Currently assigned. |
| AC | prefix | letters | Aachen City Region | North Rhine-Westphalia | yes | Currently assigned. |
| AE | prefix | letters | Vogtlandkreis | Saxony | yes | Derived from Auerbach. Reactivated former plate code (license plate liberalization), issued again since 9 November 2012. |
| AH | prefix | letters | District of Borken | North Rhine-Westphalia | yes | Derived from Ahaus. Reactivated former plate code (license plate liberalization), issued again since 1 February 2013. |
| AIB | prefix | letters | District of Munich / District of Rosenheim | Bavaria | yes | Derived from Bad Aibling. Reactivated former plate code (license plate liberalization), issued again since 10 July 2013. Used by several registration districts. |
| AIC | prefix | letters | District of Aichach-Friedberg | Bavaria | yes | Currently assigned. |
| AK | prefix | letters | District of Altenkirchen (Westerwald) | Rhineland-Palatinate | yes | Currently assigned. |
| AL | prefix | letters | District of Altena | North Rhine-Westphalia | no | Being phased out (no longer issued since 1 January 1969); administered by the Märkischer Kreis registration authority. |
| ALF | prefix | letters | District of Hildesheim | Lower Saxony | yes | Derived from Alfeld. Reactivated former plate code (license plate liberalization), issued again since 15 November 2012. |
| ALS | prefix | letters | District of Alsfeld | Hesse | no | Being phased out (no longer issued since 12 February 1979); administered by the Vogelsbergkreis registration authority. |
| ALZ | prefix | letters | District of Aschaffenburg | Bavaria | yes | Derived from Alzenau. Reactivated former plate code (license plate liberalization), issued again since 11 July 2013. |
| AM | prefix | letters | City of Amberg | Bavaria | yes | Being phased out for the former district (administered by the Amberg-Sulzbach registration authority). |
| AN | prefix | letters | City of Ansbach / District of Ansbach | Bavaria | yes | Used by the city and the district. |
| ANA | prefix | letters | Erzgebirgskreis | Saxony | yes | Derived from Annaberg. Reactivated former plate code (license plate liberalization), issued again since 9 November 2012. |
| ANG | prefix | letters | District of Uckermark | Brandenburg | yes | Derived from Angermünde. Reactivated former plate code (license plate liberalization), issued again since 3 April 2014. |
| ANK | prefix | letters | District of Vorpommern-Greifswald excluding the city of Greifswald | Mecklenburg-Western Pomerania | yes | Derived from Anklam. Reactivated former plate code (license plate liberalization), issued again since 14 March 2013. |
| AÖ | prefix | letters | District of Altötting | Bavaria | yes | Currently assigned. |
| AP | prefix | letters | District of Weimarer Land | Thuringia | yes | Derived from Apolda. |
| APD | prefix | letters | District of Weimarer Land | Thuringia | yes | Derived from Apolda. Reactivated former plate code (license plate liberalization), issued again since 29 November 2012. |
| AR | prefix | letters | District of Arnsberg | North Rhine-Westphalia | no | Being phased out (no longer issued since 1 January 1975); administered by the Hochsauerlandkreis registration authority. |
| ARN | prefix | letters | Ilm-Kreis | Thuringia | yes | Derived from Arnstadt. Reactivated former plate code (license plate liberalization), issued again since 29 November 2012. |
| ART | prefix | letters | Kyffhäuserkreis | Thuringia | yes | Derived from Artern. Reactivated former plate code (license plate liberalization), issued again since 29 November 2012. |
| AS | prefix | letters | District of Amberg-Sulzbach | Bavaria | yes | Currently assigned. |
| ASD | prefix | letters | District of Aschendorf-Hümmling | Lower Saxony | no | Being phased out (no longer issued since 5 April 1978); administered by the Emsland registration authority. |
| ASL | prefix | letters | Salzlandkreis | Saxony-Anhalt | yes | Derived from Aschersleben. Reactivated former plate code (license plate liberalization), issued again since 27 November 2012. |
| ASZ | prefix | letters | Erzgebirgskreis | Saxony | yes | Derived from Aue, Schwarzenberg. Reactivated former plate code (license plate liberalization), issued again since 9 November 2012. |
| AT | prefix | letters | District of Mecklenburgische Seenplatte excluding the city of Neubrandenburg | Mecklenburg-Western Pomerania | yes | Derived from Altentreptow. Reactivated former plate code (license plate liberalization), issued again since 18 March 2013. |
| AU | prefix | letters | Erzgebirgskreis | Saxony | yes | Derived from Aue. Reactivated former plate code (license plate liberalization), issued again since 9 November 2012. |
| AUR | prefix | letters | District of Aurich | Lower Saxony | yes | Currently assigned. |
| AW | prefix | letters | District of Ahrweiler | Rhineland-Palatinate | yes | Currently assigned. |
| AZ | prefix | letters | District of Alzey-Worms | Rhineland-Palatinate | yes | Currently assigned. |
| AZE | prefix | letters | District of Anhalt-Bitterfeld | Saxony-Anhalt | yes | Derived from Anhalt-Zerbst. Reactivated former plate code (license plate liberalization), issued again since 27 November 2012. |
| B | prefix | letters | Berlin | Berlin | yes | Currently assigned. |
| BA | prefix | letters | City of Bamberg / District of Bamberg | Bavaria | yes | Used by the city and the district. |
| BAD | prefix | letters | City of Baden-Baden | Baden-Württemberg | yes | Currently assigned. |
| BAR | prefix | letters | District of Barnim | Brandenburg | yes | Currently assigned. |
| BB | prefix | letters | District of Böblingen | Baden-Württemberg | yes | Currently assigned. |
| BBG | prefix | letters | Salzlandkreis | Saxony-Anhalt | yes | Derived from Bernburg. Reactivated former plate code (license plate liberalization), issued again since 27 November 2012. |
| BC | prefix | letters | District of Biberach | Baden-Württemberg | yes | Currently assigned. |
| BCH | prefix | letters | Neckar-Odenwald-Kreis | Baden-Württemberg | yes | Derived from Buchen. Reactivated former plate code (license plate liberalization), issued again since 25 February 2013. |
| BE | prefix | letters | District of Warendorf | North Rhine-Westphalia | yes | Derived from Beckum. Reactivated former plate code (license plate liberalization), issued again since 22 April 2014. |
| BED | prefix | letters | District of Mittelsachsen | Saxony | yes | Derived from Brand-Erbisdorf. Reactivated former plate code (license plate liberalization), issued again since 9 November 2012. |
| BEI | prefix | letters | District of Beilngries | Bavaria | no | Being phased out (no longer issued since 4 August 1974); administered by the Eichstätt registration authority. |
| BEL | prefix | letters | District of Potsdam-Mittelmark | Brandenburg | yes | Derived from Bad Belzig. Reactivated former plate code (license plate liberalization), issued again since 5 November 2025. |
| BER | prefix | letters | District of Barnim | Brandenburg | yes | Derived from Bernau. Reactivated former plate code (license plate liberalization), issued again since 19 March 2013. |
| BF | prefix | letters | District of Steinfurt | North Rhine-Westphalia | yes | Derived from Burgsteinfurt. Reactivated former plate code (license plate liberalization), issued again since 3 July 2013. |
| BGD | prefix | letters | District of Berchtesgadener Land | Bavaria | yes | Reactivated former plate code (license plate liberalization), issued again since 15 September 2016. |
| BGL | prefix | letters | District of Berchtesgadener Land | Bavaria | yes | Currently assigned. |
| BH | prefix | letters | Ortenaukreis / District of Rastatt | Baden-Württemberg | yes | Derived from Bühl. Reactivated former plate code (license plate liberalization), issued again since 9 December 2013. Used by several registration districts. |
| BI | prefix | letters | City of Bielefeld | North Rhine-Westphalia | yes | Currently assigned. |
| BID | prefix | letters | District of Marburg-Biedenkopf | Hesse | yes | Reactivated former plate code (license plate liberalization), issued again since 2 January 2013. |
| BIN | prefix | letters | District of Mainz-Bingen | Rhineland-Palatinate | yes | Reactivated former plate code (license plate liberalization), issued again since 15 November 2012. |
| BIR | prefix | letters | District of Birkenfeld | Rhineland-Palatinate | yes | Currently assigned. |
| BIT | prefix | letters | Eifelkreis Bitburg-Prüm | Rhineland-Palatinate | yes | Currently assigned. |
| BIW | prefix | letters | District of Bautzen | Saxony | yes | Derived from Bischofswerda. Reactivated former plate code (license plate liberalization), issued again since 9 November 2012. |
| BK | prefix | letters | Rems-Murr-Kreis / District of Schwäbisch Hall / District of Börde | Baden-Württemberg / Saxony-Anhalt | yes | Code of the district of Börde since 1 October 2007; back in the Rems-Murr-Kreis since 2 December 2013 as the former plate code of Backnang, and also in the district of Schwäbisch Hall since 1 September 2018. |
| BKS | prefix | letters | District of Bernkastel-Wittlich | Rhineland-Palatinate | yes | Reactivated former plate code (license plate liberalization), issued again since 26 November 2012. |
| BL | prefix | letters | Zollernalbkreis | Baden-Württemberg | yes | Derived from Balingen. |
| BLB | prefix | letters | District of Siegen-Wittgenstein | North Rhine-Westphalia | yes | Derived from Bad Berleburg. Reactivated former plate code (license plate liberalization), issued again since 13 November 2012. |
| BLK | prefix | letters | Burgenlandkreis | Saxony-Anhalt | yes | Currently assigned. |
| BM | prefix | letters | Rhein-Erft-Kreis | North Rhine-Westphalia | yes | Derived from Bergheim. |
| BN | prefix | letters | City of Bonn | North Rhine-Westphalia | yes | Currently assigned. |
| BNA | prefix | letters | District of Leipzig | Saxony | yes | Derived from Borna. Reactivated former plate code (license plate liberalization), issued again since 9 November 2012. |
| BO | prefix | letters | City of Bochum | North Rhine-Westphalia | yes | Currently assigned. |
| BÖ | prefix | letters | District of Börde | Saxony-Anhalt | yes | Reactivated former plate code (license plate liberalization), issued again since 27 November 2012. |
| BOG | prefix | letters | District of Straubing-Bogen | Bavaria | yes | Reactivated former plate code (license plate liberalization), issued again since 2 July 2018. |
| BOH | prefix | letters | District of Borken | North Rhine-Westphalia | yes | Derived from Bocholt. Reactivated former plate code (license plate liberalization), issued again since 1 February 2013. |
| BOR | prefix | letters | District of Borken | North Rhine-Westphalia | yes | Currently assigned. |
| BOT | prefix | letters | City of Bottrop | North Rhine-Westphalia | yes | Currently assigned. |
| BR | prefix | letters | District of Karlsruhe | Baden-Württemberg | yes | Derived from Bruchsal. Reactivated former plate code (license plate liberalization), issued again since 3 February 2025. |
| BRA | prefix | letters | District of Wesermarsch | Lower Saxony | yes | Derived from Brake. |
| BRB | prefix | letters | City of Brandenburg an der Havel | Brandenburg | yes | Being phased out for the former district (administered by the Potsdam-Mittelmark registration authority). |
| BRG | prefix | letters | District of Jerichower Land | Saxony-Anhalt | yes | Derived from Burg. Reactivated former plate code (license plate liberalization), issued again since 27 November 2012. |
| BRI | prefix | letters | District of Brilon | North Rhine-Westphalia | no | Being phased out (no longer issued since 1 January 1975); administered by the Hochsauerlandkreis registration authority. |
| BRK | prefix | letters | District of Bad Kissingen | Bavaria | yes | Derived from Bad Brückenau. Reactivated former plate code (license plate liberalization), issued again since 10 July 2013. |
| BRL | prefix | letters | District of Goslar | Lower Saxony | yes | Derived from Braunlage. Reactivated former plate code (license plate liberalization), issued again since 15 November 2012. |
| BRV | prefix | letters | District of Rotenburg (Wümme) | Lower Saxony | yes | Derived from Bremervörde. Reactivated former plate code (license plate liberalization), issued again since 15 November 2012. |
| BS | prefix | letters | City of Brunswick | Lower Saxony | yes | Currently assigned. |
| BSB | prefix | letters | District of Osnabrück | Lower Saxony | yes | Derived from Bersenbrück. Reactivated former plate code (license plate liberalization), issued again since 11 June 2018. |
| BSK | prefix | letters | District of Oder-Spree | Brandenburg | yes | Derived from Beeskow. Reactivated former plate code (license plate liberalization), issued again since 1 September 2017. |
| BT | prefix | letters | City of Bayreuth / District of Bayreuth | Bavaria | yes | Used by the city and the district. |
| BTF | prefix | letters | District of Anhalt-Bitterfeld | Saxony-Anhalt | yes | Reactivated former plate code (license plate liberalization), issued again since 27 November 2012. |
| BU | prefix | letters | District of Burgdorf | Lower Saxony | no | Being phased out (no longer issued since 1 March 1974); administered by the Hanover Region registration authority. Reintroduction in the Hanover Region announced (expected in 2027), not yet issued. |
| BÜD | prefix | letters | Wetteraukreis | Hesse | yes | Derived from Büdingen. Reactivated former plate code (license plate liberalization), issued again since 2 January 2013. |
| BUL | prefix | letters | District of Amberg-Sulzbach / District of Schwandorf | Bavaria | yes | Derived from Burglengenfeld. Reactivated former plate code (license plate liberalization), issued again since 10 July 2013. Used by several registration districts. |
| BÜR | prefix | letters | District of Paderborn | North Rhine-Westphalia | yes | Derived from Büren. Reactivated former plate code (license plate liberalization), issued again since 24 November 2014. |
| BÜS | prefix | letters | Municipality of Büsingen am Hochrhein | Baden-Württemberg | yes | Only the municipality of Büsingen am Hochrhein (German exclave in Switzerland). |
| BÜZ | prefix | letters | District of Rostock | Mecklenburg-Western Pomerania | yes | Derived from Bützow. Reactivated former plate code (license plate liberalization), issued again since 18 March 2013. |
| BZ | prefix | letters | District of Bautzen | Saxony | yes | Currently assigned. |
| BZA | prefix | letters | District of Bergzabern | Rhineland-Palatinate | no | Being phased out (no longer issued since 7 June 1969); administered by the Südliche Weinstraße registration authority. |
| C | prefix | letters | City of Chemnitz | Saxony | yes | Being phased out for the former district (administered by the Zwickau registration authority). |
| CA | prefix | letters | District of Oberspreewald-Lausitz | Brandenburg | yes | Derived from Calau. Reactivated former plate code (license plate liberalization), issued again since 15 March 2013. |
| CAS | prefix | letters | District of Recklinghausen | North Rhine-Westphalia | yes | Derived from Castrop. Reactivated former plate code (license plate liberalization), issued again since 13 November 2012. |
| CB | prefix | letters | City of Cottbus | Brandenburg | yes | Being phased out for the former district (administered by the Spree-Neiße registration authority). |
| CE | prefix | letters | District of Celle | Lower Saxony | yes | Currently assigned. |
| CHA | prefix | letters | District of Cham | Bavaria | yes | Currently assigned. |
| CLP | prefix | letters | District of Cloppenburg | Lower Saxony | yes | Currently assigned. |
| CLZ | prefix | letters | District of Goslar | Lower Saxony | yes | Derived from Clausthal-Zellerfeld. Reactivated former plate code (license plate liberalization), issued again since 15 November 2012. |
| CO | prefix | letters | City of Coburg / District of Coburg | Bavaria | yes | Used by the city and the district. Issued by the Zweckverband Zulassungsstelle Coburg. |
| COC | prefix | letters | District of Cochem-Zell | Rhineland-Palatinate | yes | Currently assigned. |
| COE | prefix | letters | District of Coesfeld | North Rhine-Westphalia | yes | Currently assigned. |
| CR | prefix | letters | District of Schwäbisch Hall | Baden-Württemberg | yes | Derived from Crailsheim. Reactivated former plate code (license plate liberalization), issued again since 28 March 2014. |
| CUX | prefix | letters | District of Cuxhaven | Lower Saxony | yes | Currently assigned. |
| CW | prefix | letters | District of Calw | Baden-Württemberg | yes | Currently assigned. |
| D | prefix | letters | City of Düsseldorf | North Rhine-Westphalia | yes | Currently assigned. |
| DA | prefix | letters | City of Darmstadt / District of Darmstadt-Dieburg | Hesse | yes | Used by the city and the district. |
| DAH | prefix | letters | District of Dachau | Bavaria | yes | Currently assigned. |
| DAN | prefix | letters | District of Lüchow-Dannenberg | Lower Saxony | yes | Currently assigned. |
| DAU | prefix | letters | District of Vulkaneifel | Rhineland-Palatinate | yes | Derived from Daun. |
| DBR | prefix | letters | District of Rostock | Mecklenburg-Western Pomerania | yes | Derived from Doberan. Reactivated former plate code (license plate liberalization), issued again since 18 March 2013. |
| DD | prefix | letters | City of Dresden | Saxony | yes | Also used by the Saxony police. |
| DE | prefix | letters | City of Dessau-Roßlau | Saxony-Anhalt | yes | Currently assigned. |
| DEG | prefix | letters | District of Deggendorf | Bavaria | yes | Currently assigned. |
| DEL | prefix | letters | City of Delmenhorst | Lower Saxony | yes | Currently assigned. |
| DGF | prefix | letters | District of Dingolfing-Landau | Bavaria | yes | Currently assigned. |
| DH | prefix | letters | District of Diepholz | Lower Saxony | yes | Currently assigned. |
| DI | prefix | letters | District of Darmstadt-Dieburg | Hesse | yes | Reactivated former plate code (license plate liberalization), issued again since 2 January 2013. |
| DIL | prefix | letters | Lahn-Dill-Kreis | Hesse | yes | Derived from Dillenburg. Reactivated former plate code (license plate liberalization), issued again since 2 May 2014. |
| DIN | prefix | letters | District of Wesel | North Rhine-Westphalia | yes | Derived from Dinslaken. Reactivated former plate code (license plate liberalization), issued again since 3 December 2012. |
| DIZ | prefix | letters | Rhein-Lahn-Kreis | Rhineland-Palatinate | yes | Derived from Diez. Reactivated former plate code (license plate liberalization), issued again since 8 July 2013. |
| DKB | prefix | letters | District of Ansbach | Bavaria | yes | Derived from Dinkelsbühl. Reactivated former plate code (license plate liberalization), issued again since 10 July 2013. |
| DL | prefix | letters | District of Mittelsachsen | Saxony | yes | Derived from Döbeln. Reactivated former plate code (license plate liberalization), issued again since 9 November 2012. |
| DLG | prefix | letters | District of Dillingen an der Donau | Bavaria | yes | Currently assigned. |
| DM | prefix | letters | District of Mecklenburgische Seenplatte excluding the city of Neubrandenburg | Mecklenburg-Western Pomerania | yes | Derived from Demmin. Available as an option since 22 July 2013 under license plate liberalization. |
| DN | prefix | letters | District of Düren | North Rhine-Westphalia | yes | Currently assigned. |
| DO | prefix | letters | City of Dortmund | North Rhine-Westphalia | yes | Currently assigned. |
| DON | prefix | letters | District of Donau-Ries | Bavaria | yes | Derived from Donauwörth. |
| DS | prefix | letters | Schwarzwald-Baar-Kreis | Baden-Württemberg | yes | Derived from Donaueschingen. Reactivated former plate code (license plate liberalization), issued again since 16 September 2024. |
| DT | prefix | letters | District of Lippe | North Rhine-Westphalia | yes | Derived from Detmold. Reactivated former plate code (license plate liberalization), issued again since 25 April 2026. |
| DU | prefix | letters | City of Duisburg | North Rhine-Westphalia | yes | Currently assigned. |
| DUD | prefix | letters | District of Göttingen excluding the city of Göttingen | Lower Saxony | yes | Derived from Duderstadt. Reactivated former plate code (license plate liberalization), issued again since 15 November 2012. |
| DÜW | prefix | letters | District of Bad Dürkheim | Rhineland-Palatinate | yes | Currently assigned. |
| DW | prefix | letters | District of Sächsische Schweiz-Osterzgebirge | Saxony | yes | Derived from Dippoldiswalde. Reactivated former plate code (license plate liberalization), issued again since 12 November 2012. |
| DZ | prefix | letters | District of Nordsachsen | Saxony | yes | Derived from Delitzsch. Reactivated former plate code (license plate liberalization), issued again since 9 November 2012. |
| E | prefix | letters | City of Essen | North Rhine-Westphalia | yes | Currently assigned. |
| EA | prefix | letters | Wartburgkreis | Thuringia | yes | Derived from Eisenach. Available as an option since 1 July 2021 under license plate liberalization. |
| EB | prefix | letters | District of Nordsachsen | Saxony | yes | Derived from Eilenburg. Reactivated former plate code (license plate liberalization), issued again since 9 November 2012. |
| EBE | prefix | letters | District of Ebersberg | Bavaria | yes | Currently assigned. |
| EBN | prefix | letters | District of Haßberge | Bavaria | yes | Derived from Ebern. Reactivated former plate code (license plate liberalization), issued again since 1 April 2014. |
| EBS | prefix | letters | District of Bayreuth / District of Forchheim / District of Kulmbach | Bavaria | yes | Derived from Ebermannstadt. Reactivated former plate code (license plate liberalization), issued again since 10 July 2013. Used by several registration districts. |
| ECK | prefix | letters | District of Rendsburg-Eckernförde | Schleswig-Holstein | yes | Reactivated former plate code (license plate liberalization), issued again since 15 November 2012. |
| ED | prefix | letters | District of Erding | Bavaria | yes | Currently assigned. |
| EE | prefix | letters | District of Elbe-Elster | Brandenburg | yes | Currently assigned. |
| EF | prefix | letters | City of Erfurt | Thuringia | yes | Being phased out for the former district (administered by the Sömmerda registration authority). |
| EG | prefix | letters | District of Rottal-Inn | Bavaria | yes | Derived from Eggenfelden. Reactivated former plate code (license plate liberalization), issued again since 10 July 2013. |
| EH | prefix | letters | District of Oder-Spree | Brandenburg | yes | Derived from Eisenhüttenstadt. Reactivated former plate code (license plate liberalization), issued again since 1 September 2017. |
| EHI | prefix | letters | District of Ehingen | Baden-Württemberg | no | Being phased out (no longer issued since 1 January 1973); administered by the Alb-Donau-Kreis registration authority. |
| EI | prefix | letters | District of Eichstätt | Bavaria | yes | Currently assigned. |
| EIC | prefix | letters | District of Eichsfeld | Thuringia | yes | Currently assigned. |
| EIH | prefix | letters | City of Eichstätt / District of Eichstätt | Bavaria | no | Being phased out (no longer issued since 12 February 1979); administered by the Eichstätt registration authority. |
| EIL | prefix | letters | District of Mansfeld-Südharz | Saxony-Anhalt | yes | Derived from Eisleben. Reactivated former plate code (license plate liberalization), issued again since 27 November 2012. |
| EIN | prefix | letters | District of Northeim | Lower Saxony | yes | Derived from Einbeck. Reactivated former plate code (license plate liberalization), issued again since 15 November 2012. |
| EIS | prefix | letters | Saale-Holzland-Kreis | Thuringia | yes | Derived from Eisenberg. Reactivated former plate code (license plate liberalization), issued again since 29 November 2012. |
| EL | prefix | letters | District of Emsland | Lower Saxony | yes | Currently assigned. |
| EM | prefix | letters | District of Emmendingen | Baden-Württemberg | yes | Currently assigned. |
| EMD | prefix | letters | City of Emden | Lower Saxony | yes | Currently assigned. |
| EMS | prefix | letters | Rhein-Lahn-Kreis | Rhineland-Palatinate | yes | Derived from Bad Ems. |
| EN | prefix | letters | Ennepe-Ruhr-Kreis | North Rhine-Westphalia | yes | Currently assigned. |
| ER | prefix | letters | City of Erlangen | Bavaria | yes | Being phased out for the former district (administered by the Erlangen-Höchstadt registration authority). |
| ERB | prefix | letters | Odenwaldkreis | Hesse | yes | Derived from Erbach. |
| ERH | prefix | letters | District of Erlangen-Höchstadt | Bavaria | yes | Currently assigned. |
| ERK | prefix | letters | District of Heinsberg | North Rhine-Westphalia | yes | Derived from Erkelenz. Reactivated former plate code (license plate liberalization), issued again since 2 September 2013. |
| ERZ | prefix | letters | Erzgebirgskreis | Saxony | yes | Derived from Erzgebirge. |
| ES | prefix | letters | District of Esslingen | Baden-Württemberg | yes | Currently assigned. |
| ESA | prefix | letters | District of Eisenach | Thuringia | no | Being phased out (no longer issued since 1 February 1995); administered by the Wartburgkreis registration authority. |
| ESB | prefix | letters | District of Amberg-Sulzbach / District of Bayreuth / District of Neustadt an der Waldnaab / District of Nürnberger Land | Bavaria | yes | Derived from Eschenbach. Reactivated former plate code (license plate liberalization), issued again since 10 July 2013. Used by several registration districts. |
| ESW | prefix | letters | Werra-Meißner-Kreis | Hesse | yes | Derived from Eschwege. |
| EU | prefix | letters | District of Euskirchen | North Rhine-Westphalia | yes | Currently assigned. |
| EUT | prefix | letters | District of Eutin | Schleswig-Holstein | no | Being phased out (no longer issued since 26 April 1970); administered by the Ostholstein registration authority. |
| EW | prefix | letters | District of Barnim | Brandenburg | yes | Derived from Eberswalde. Reactivated former plate code (license plate liberalization), issued again since 19 March 2013. |
| F | prefix | letters | City of Frankfurt am Main | Hesse | yes | Currently assigned. |
| FAL | prefix | letters | District of Fallingbostel / District of Soltau-Fallingbostel | Lower Saxony | no | Being phased out (no longer issued since 15 January 1981); administered by the Heidekreis registration authority. |
| FB | prefix | letters | Wetteraukreis | Hesse | yes | Derived from Friedberg. |
| FD | prefix | letters | District of Fulda | Hesse | yes | Currently assigned. |
| FDB | prefix | letters | District of Aichach-Friedberg | Bavaria | yes | Reactivated former plate code (license plate liberalization), issued again since 11 July 2013. |
| FDS | prefix | letters | District of Freudenstadt | Baden-Württemberg | yes | Currently assigned. |
| FEU | prefix | letters | District of Ansbach | Bavaria | yes | Derived from Feuchtwangen. Reactivated former plate code (license plate liberalization), issued again since 10 July 2013. |
| FF | prefix | letters | City of Frankfurt (Oder) | Brandenburg | yes | Currently assigned. |
| FFB | prefix | letters | District of Fürstenfeldbruck | Bavaria | yes | Currently assigned. |
| FG | prefix | letters | District of Mittelsachsen | Saxony | yes | Derived from Freiberg. |
| FH | prefix | letters | Main-Taunus-Kreis | Hesse | no | Being phased out (no longer issued since 15 January 1980); administered by the Main-Taunus-Kreis registration authority. |
| FI | prefix | letters | District of Elbe-Elster | Brandenburg | yes | Derived from Finsterwalde. Reactivated former plate code (license plate liberalization), issued again since 2 April 2013. |
| FKB | prefix | letters | District of Waldeck-Frankenberg | Hesse | yes | Reactivated former plate code (license plate liberalization), issued again since 4 November 2013. |
| FL | prefix | letters | City of Flensburg | Schleswig-Holstein | yes | Currently assigned. |
| FLÖ | prefix | letters | District of Mittelsachsen | Saxony | yes | Derived from Flöha. Reactivated former plate code (license plate liberalization), issued again since 9 November 2012. |
| FN | prefix | letters | Bodenseekreis | Baden-Württemberg | yes | Derived from Friedrichshafen. |
| FO | prefix | letters | District of Forchheim | Bavaria | yes | Currently assigned. |
| FOR | prefix | letters | District of Spree-Neiße | Brandenburg | yes | Derived from Forst. Reactivated former plate code (license plate liberalization), issued again since 19 March 2013. |
| FR | prefix | letters | City of Freiburg im Breisgau / District of Breisgau-Hochschwarzwald | Baden-Württemberg | yes | Used by the city and the district. |
| FRG | prefix | letters | District of Freyung-Grafenau | Bavaria | yes | Currently assigned. |
| FRI | prefix | letters | District of Friesland | Lower Saxony | yes | Currently assigned. |
| FRW | prefix | letters | District of Märkisch-Oderland | Brandenburg | yes | Derived from Bad Freienwalde. Reactivated former plate code (license plate liberalization), issued again since 18 March 2013. |
| FS | prefix | letters | District of Freising | Bavaria | yes | Currently assigned. |
| FT | prefix | letters | City of Frankenthal (Pfalz) | Rhineland-Palatinate | yes | Being phased out for the former district (administered by the Bad Dürkheim and Rhein-Pfalz-Kreis registration authorities). |
| FTL | prefix | letters | District of Sächsische Schweiz-Osterzgebirge | Saxony | yes | Derived from Freital. Reactivated former plate code (license plate liberalization), issued again since 12 November 2012. |
| FÜ | prefix | letters | City of Fürth / District of Fürth | Bavaria | yes | Used by the city and the district. |
| FÜS | prefix | letters | District of Ostallgäu | Bavaria | yes | Derived from Füssen. Reactivated former plate code (license plate liberalization), issued again since 10 July 2013. |
| FW | prefix | letters | District of Oder-Spree | Brandenburg | yes | Derived from Fürstenwalde. Reactivated former plate code (license plate liberalization), issued again since 1 September 2017. |
| FZ | prefix | letters | Schwalm-Eder-Kreis | Hesse | yes | Derived from Fritzlar. Reactivated former plate code (license plate liberalization), issued again since 16 March 2015. |
| G | prefix | letters | City of Gera | Thuringia | yes | Being phased out for the former district (administered by the Greiz registration authority). |
| GA | prefix | letters | Altmarkkreis Salzwedel | Saxony-Anhalt | yes | Derived from Gardelegen. Reactivated former plate code (license plate liberalization), issued again since 27 November 2012. |
| GAN | prefix | letters | District of Northeim | Lower Saxony | yes | Derived from Gandersheim. Reactivated former plate code (license plate liberalization), issued again since 15 November 2012. |
| GAP | prefix | letters | District of Garmisch-Partenkirchen | Bavaria | yes | Currently assigned. |
| GC | prefix | letters | District of Zwickau | Saxony | yes | Derived from Glauchau. Reactivated former plate code (license plate liberalization), issued again since 9 November 2012. |
| GD | prefix | letters | Ostalbkreis | Baden-Württemberg | yes | Derived from Gmünd. Reactivated former plate code (license plate liberalization), issued again since 25 February 2013. |
| GDB | prefix | letters | District of Nordwestmecklenburg excluding the city of Wismar | Mecklenburg-Western Pomerania | yes | Derived from Gadebusch. Reactivated former plate code (license plate liberalization), issued again since 2 April 2013. |
| GE | prefix | letters | City of Gelsenkirchen | North Rhine-Westphalia | yes | Currently assigned. |
| GEL | prefix | letters | District of Kleve | North Rhine-Westphalia | yes | Derived from Geldern. Reactivated former plate code (license plate liberalization), issued again since 10 June 2014. |
| GEM | prefix | letters | District of Gemünden am Main | Bavaria | no | Being phased out (no longer issued since 4 August 1974); administered by the Main-Spessart registration authority. |
| GEO | prefix | letters | District of Haßberge / District of Schweinfurt | Bavaria | yes | Derived from Gerolzhofen. Reactivated former plate code (license plate liberalization), issued again since 10 July 2013. Used by several registration districts. |
| GER | prefix | letters | District of Germersheim | Rhineland-Palatinate | yes | Currently assigned. |
| GF | prefix | letters | District of Gifhorn | Lower Saxony | yes | Currently assigned. |
| GG | prefix | letters | District of Groß-Gerau | Hesse | yes | Currently assigned. |
| GHA | prefix | letters | District of Leipzig | Saxony | yes | Derived from Geithain. Reactivated former plate code (license plate liberalization), issued again since 9 November 2012. |
| GHC | prefix | letters | District of Wittenberg | Saxony-Anhalt | yes | Derived from Gräfenhainichen. Reactivated former plate code (license plate liberalization), issued again since 27 November 2012. |
| GI | prefix | letters | District of Gießen | Hesse | yes | Currently assigned. |
| GK | prefix | letters | District of Heinsberg | North Rhine-Westphalia | yes | Derived from Geilenkirchen. Reactivated former plate code (license plate liberalization), issued again since 2 September 2013. |
| GL | prefix | letters | Rheinisch-Bergischer Kreis | North Rhine-Westphalia | yes | Derived from Gladbach. |
| GLA | prefix | letters | District of Recklinghausen | North Rhine-Westphalia | yes | Derived from Gladbeck. Reactivated former plate code (license plate liberalization), issued again since 13 November 2012. |
| GM | prefix | letters | Oberbergischer Kreis | North Rhine-Westphalia | yes | Derived from Gummersbach. |
| GMN | prefix | letters | District of Vorpommern-Rügen excluding the city of Stralsund | Mecklenburg-Western Pomerania | yes | Derived from Grimmen. Reactivated former plate code (license plate liberalization), issued again since 15 March 2013. |
| GN | prefix | letters | Main-Kinzig-Kreis | Hesse | yes | Derived from Gelnhausen. Reactivated former plate code (license plate liberalization), issued again since 2 January 2013. |
| GNT | prefix | letters | District of Jerichower Land | Saxony-Anhalt | yes | Derived from Genthin. Reactivated former plate code (license plate liberalization), issued again since 27 November 2012. |
| GÖ | prefix | letters | District of Göttingen | Lower Saxony | yes | Applies to the city and district of Göttingen. |
| GOA | prefix | letters | Rhein-Hunsrück-Kreis | Rhineland-Palatinate | yes | Derived from Sankt Goar. Reactivated former plate code (license plate liberalization), issued again since 15 November 2012. |
| GOH | prefix | letters | Rhein-Lahn-Kreis | Rhineland-Palatinate | yes | Derived from Sankt Goarshausen. Reactivated former plate code (license plate liberalization), issued again since 8 July 2013. |
| GP | prefix | letters | District of Göppingen | Baden-Württemberg | yes | Currently assigned. |
| GR | prefix | letters | District of Görlitz | Saxony | yes | Currently assigned. |
| GRA | prefix | letters | District of Freyung-Grafenau | Bavaria | yes | Reactivated former plate code (license plate liberalization), issued again since 10 July 2013. |
| GRH | prefix | letters | District of Meißen | Saxony | yes | Derived from Großenhain. Reactivated former plate code (license plate liberalization), issued again since 9 November 2012. |
| GRI | prefix | letters | District of Rottal-Inn | Bavaria | yes | Derived from Griesbach. Reactivated former plate code (license plate liberalization), issued again since 10 July 2013. |
| GRM | prefix | letters | District of Leipzig | Saxony | yes | Derived from Grimma. Reactivated former plate code (license plate liberalization), issued again since 9 November 2012. |
| GRS | prefix | letters | District of Gransee | Brandenburg | no | Being phased out (no longer issued since 1 January 1994); administered by the Oberhavel registration authority. |
| GRZ | prefix | letters | District of Greiz | Thuringia | yes | Currently assigned. |
| GS | prefix | letters | District of Goslar | Lower Saxony | yes | Currently assigned. |
| GT | prefix | letters | District of Gütersloh | North Rhine-Westphalia | yes | Currently assigned. |
| GTH | prefix | letters | District of Gotha | Thuringia | yes | Currently assigned. |
| GÜ | prefix | letters | District of Rostock | Mecklenburg-Western Pomerania | yes | Derived from Güstrow. Reactivated former plate code (license plate liberalization), issued again since 18 March 2013. |
| GUB | prefix | letters | District of Spree-Neiße | Brandenburg | yes | Derived from Guben. Reactivated former plate code (license plate liberalization), issued again since 19 March 2013. |
| GUN | prefix | letters | District of Weißenburg-Gunzenhausen | Bavaria | yes | Reactivated former plate code (license plate liberalization), issued again since 10 July 2013. |
| GV | prefix | letters | Rhein-Kreis Neuss | North Rhine-Westphalia | yes | Derived from Grevenbroich. Reactivated former plate code (license plate liberalization), issued again since 19 August 2015. |
| GVM | prefix | letters | District of Nordwestmecklenburg excluding the city of Wismar | Mecklenburg-Western Pomerania | yes | Derived from Grevesmühlen. Reactivated former plate code (license plate liberalization), issued again since 2 April 2013. |
| GW | prefix | letters | District of Vorpommern-Greifswald excluding the city of Greifswald | Mecklenburg-Western Pomerania | yes | Reactivated former plate code (license plate liberalization), issued again since 14 March 2013. |
| GZ | prefix | letters | District of Günzburg | Bavaria | yes | Currently assigned. |
| H | prefix | letters | Hanover Region | Lower Saxony | yes | Currently assigned. |
| HA | prefix | letters | City of Hagen | North Rhine-Westphalia | yes | Currently assigned. |
| HAB | prefix | letters | District of Bad Kissingen | Bavaria | yes | Derived from Hammelburg. Reactivated former plate code (license plate liberalization), issued again since 10 July 2013. |
| HAL | prefix | letters | City of Halle (Saale) | Saxony-Anhalt | yes | Currently assigned. |
| HAM | prefix | letters | City of Hamm | North Rhine-Westphalia | yes | Currently assigned. |
| HAS | prefix | letters | District of Haßberge | Bavaria | yes | Derived from Haßfurt. |
| HB | prefix | letters | City of Bremen / City of Bremerhaven | Bremen | yes | Derived from Hansestadt Bremen. Used by several registration districts. Bremerhaven uses its own number range. |
| HBN | prefix | letters | District of Hildburghausen | Thuringia | yes | Currently assigned. |
| HBS | prefix | letters | District of Harz | Saxony-Anhalt | yes | Derived from Halberstadt. Reactivated former plate code (license plate liberalization), issued again since 27 November 2012. |
| HC | prefix | letters | District of Mittelsachsen | Saxony | yes | Derived from Hainichen. Reactivated former plate code (license plate liberalization), issued again since 9 November 2012. |
| HCH | prefix | letters | District of Freudenstadt / Zollernalbkreis | Baden-Württemberg | yes | Derived from Hechingen. Reactivated former plate code (license plate liberalization), issued again since 25 February 2013. Used by several registration districts. |
| HD | prefix | letters | City of Heidelberg / Rhein-Neckar-Kreis | Baden-Württemberg | yes | Used by the city and the district. |
| HDH | prefix | letters | District of Heidenheim | Baden-Württemberg | yes | Currently assigned. |
| HDL | prefix | letters | District of Börde | Saxony-Anhalt | yes | Derived from Haldensleben. Reactivated former plate code (license plate liberalization), issued again since 27 November 2012. |
| HE | prefix | letters | District of Helmstedt | Lower Saxony | yes | Currently assigned. |
| HEB | prefix | letters | District of Nürnberger Land | Bavaria | yes | Derived from Hersbruck. Reactivated former plate code (license plate liberalization), issued again since 15 July 2013. |
| HEF | prefix | letters | District of Hersfeld-Rotenburg | Hesse | yes | Currently assigned. |
| HEI | prefix | letters | District of Dithmarschen | Schleswig-Holstein | yes | Derived from Heide. |
| HER | prefix | letters | City of Herne | North Rhine-Westphalia | yes | Currently assigned. |
| HET | prefix | letters | District of Mansfeld-Südharz | Saxony-Anhalt | yes | Derived from Hettstedt. Reactivated former plate code (license plate liberalization), issued again since 27 November 2012. |
| HF | prefix | letters | District of Herford | North Rhine-Westphalia | yes | Currently assigned. |
| HG | prefix | letters | Hochtaunuskreis | Hesse | yes | Derived from Bad Homburg. |
| HGN | prefix | letters | District of Ludwigslust-Parchim | Mecklenburg-Western Pomerania | yes | Derived from Hagenow. Reactivated former plate code (license plate liberalization), issued again since 1 August 2013. |
| HGW | prefix | letters | City of Greifswald | Mecklenburg-Western Pomerania | yes | Derived from Hansestadt Greifswald. |
| HH | prefix | letters | Free and Hanseatic City of Hamburg | Hamburg | yes | Currently assigned. |
| HHM | prefix | letters | Burgenlandkreis | Saxony-Anhalt | yes | Derived from Hohenmölsen. Reactivated former plate code (license plate liberalization), issued again since 27 November 2012. |
| HI | prefix | letters | District of Hildesheim | Lower Saxony | yes | Currently assigned. |
| HIG | prefix | letters | District of Eichsfeld | Thuringia | yes | Derived from Heiligenstadt. Reactivated former plate code (license plate liberalization), issued again since 29 November 2012. |
| HIP | prefix | letters | District of Roth | Bavaria | yes | Derived from Hilpoltstein. Reactivated former plate code (license plate liberalization), issued again since 11 July 2013. |
| HK | prefix | letters | District of Heidekreis | Lower Saxony | yes | Currently assigned. |
| HL | prefix | letters | City of Lübeck | Schleswig-Holstein | yes | Derived from Hansestadt Lübeck. |
| HM | prefix | letters | District of Hameln-Pyrmont | Lower Saxony | yes | Currently assigned. |
| HMÜ | prefix | letters | District of Göttingen excluding the city of Göttingen | Lower Saxony | yes | Derived from Hann. Münden. Reactivated former plate code (license plate liberalization), issued again since 15 November 2012. |
| HN | prefix | letters | City of Heilbronn / District of Heilbronn | Baden-Württemberg | yes | Used by the city and the district. |
| HO | prefix | letters | City of Hof / District of Hof | Bavaria | yes | Used by the city and the district. |
| HOG | prefix | letters | District of Kassel | Hesse | yes | Derived from Hofgeismar. Reactivated former plate code (license plate liberalization), issued again since 2 January 2013. |
| HOH | prefix | letters | District of Haßberge | Bavaria | yes | Derived from Hofheim. Reactivated former plate code (license plate liberalization), issued again since 1 April 2014. |
| HOL | prefix | letters | District of Holzminden | Lower Saxony | yes | Currently assigned. |
| HOM | prefix | letters | Saarpfalz-Kreis excluding the city of St. Ingbert | Saarland | yes | Derived from Homburg. |
| HOR | prefix | letters | District of Freudenstadt | Baden-Württemberg | yes | Derived from Horb. Reactivated former plate code (license plate liberalization), issued again since 2 December 2013. |
| HÖS | prefix | letters | District of Erlangen-Höchstadt | Bavaria | yes | Reactivated former plate code (license plate liberalization), issued again since 2 February 2015. |
| HOT | prefix | letters | District of Zwickau | Saxony | yes | Derived from Hohenstein. Reactivated former plate code (license plate liberalization), issued again since 9 November 2012. |
| HP | prefix | letters | District of Bergstraße | Hesse | yes | Derived from Heppenheim. |
| HR | prefix | letters | Schwalm-Eder-Kreis | Hesse | yes | Derived from Homberg. |
| HRO | prefix | letters | City of Rostock | Mecklenburg-Western Pomerania | yes | Derived from Hansestadt Rostock. |
| HS | prefix | letters | District of Heinsberg | North Rhine-Westphalia | yes | Currently assigned. |
| HSK | prefix | letters | Hochsauerlandkreis | North Rhine-Westphalia | yes | Currently assigned. |
| HST | prefix | letters | City of Stralsund | Mecklenburg-Western Pomerania | yes | Derived from Hansestadt Stralsund. Being phased out for the former district (administered by the Vorpommern-Rügen registration authority). |
| HU | prefix | letters | City of Hanau / Main-Kinzig-Kreis | Hesse | yes | Used by the city and the district. Hanau has been an independent city since 1 January 2026. |
| HÜN | prefix | letters | District of Hünfeld | Hesse | no | Being phased out (no longer issued since 1 August 1972); administered by the Fulda registration authority. |
| HUS | prefix | letters | District of Husum | Schleswig-Holstein | no | Being phased out (no longer issued since 26 April 1970); administered by the Nordfriesland registration authority. |
| HV | prefix | letters | District of Stendal | Saxony-Anhalt | yes | Derived from Havelberg. Reactivated former plate code (license plate liberalization), issued again since 27 November 2012. |
| HVL | prefix | letters | District of Havelland | Brandenburg | yes | Currently assigned. |
| HW | prefix | letters | District of Halle (Westfalen) | North Rhine-Westphalia | no | Being phased out (no longer issued since 1 January 1973); administered by the Gütersloh registration authority. |
| HWI | prefix | letters | City of Wismar | Mecklenburg-Western Pomerania | yes | Derived from Hansestadt Wismar. |
| HX | prefix | letters | District of Höxter | North Rhine-Westphalia | yes | Currently assigned. |
| HY | prefix | letters | District of Bautzen | Saxony | yes | Derived from Hoyerswerda. Reactivated former plate code (license plate liberalization), issued again since 9 November 2012. |
| HZ | prefix | letters | District of Harz | Saxony-Anhalt | yes | Additionally being phased out for the former district of Herzberg (administered by Elbe-Elster). |
| IGB | prefix | letters | City of St. Ingbert | Saarland | yes | Currently assigned. |
| IK | prefix | letters | Ilm-Kreis | Thuringia | yes | Currently assigned. |
| IL | prefix | letters | Ilm-Kreis | Thuringia | yes | Derived from Ilmenau. Reactivated former plate code (license plate liberalization), issued again since 29 November 2012. |
| ILL | prefix | letters | District of Neu-Ulm | Bavaria | yes | Derived from Illertissen. Reactivated former plate code (license plate liberalization), issued again since 10 July 2013. |
| IN | prefix | letters | City of Ingolstadt | Bavaria | yes | Being phased out for the former district (administered by the Eichstätt registration authority). |
| IS | prefix | letters | City of Iserlohn / District of Iserlohn | North Rhine-Westphalia | no | Being phased out (no longer issued since 1 January 1975); administered by the Märkischer Kreis registration authority. |
| IZ | prefix | letters | District of Steinburg | Schleswig-Holstein | yes | Derived from Itzehoe. |
| J | prefix | letters | City of Jena | Thuringia | yes | Being phased out for the former district (administered by the Saale-Holzland-Kreis registration authority). |
| JB | prefix | letters | District of Teltow-Fläming | Brandenburg | yes | Derived from Jüterbog. Reactivated former plate code (license plate liberalization), issued again since 3 March 2025. |
| JE | prefix | letters | District of Wittenberg | Saxony-Anhalt | yes | Derived from Jessen. Reactivated former plate code (license plate liberalization), issued again since 27 November 2012. |
| JEV | prefix | letters | District of Friesland (Jever) | Lower Saxony | no | Being phased out (no longer issued since 5 April 1978); administered by the Friesland registration authority. |
| JL | prefix | letters | District of Jerichower Land | Saxony-Anhalt | yes | Currently assigned. |
| JÜL | prefix | letters | District of Düren | North Rhine-Westphalia | yes | Derived from Jülich. Reactivated former plate code (license plate liberalization), issued again since 17 November 2012. |
| K | prefix | letters | City of Cologne | North Rhine-Westphalia | yes | Currently assigned. |
| KA | prefix | letters | City of Karlsruhe / District of Karlsruhe | Baden-Württemberg | yes | Used by the city and the district. |
| KAR | prefix | letters | District of Karlstadt / District of Main-Spessart | Bavaria | no | Being phased out (no longer issued since 12 February 1979); administered by the Main-Spessart registration authority. |
| KB | prefix | letters | District of Waldeck-Frankenberg | Hesse | yes | Derived from Korbach. |
| KC | prefix | letters | District of Kronach | Bavaria | yes | Currently assigned. |
| KE | prefix | letters | City of Kempten (Allgäu) | Bavaria | yes | Being phased out for the former district (administered by the Oberallgäu registration authority). |
| KEH | prefix | letters | District of Kelheim | Bavaria | yes | Currently assigned. |
| KEL | prefix | letters | Ortenaukreis | Baden-Württemberg | yes | Derived from Kehl. Reactivated former plate code (license plate liberalization), issued again since 31 March 2014. |
| KEM | prefix | letters | District of Bayreuth / District of Tirschenreuth | Bavaria | yes | Derived from Kemnath. Reactivated former plate code (license plate liberalization), issued again since 10 July 2013. Used by several registration districts. |
| KF | prefix | letters | City of Kaufbeuren | Bavaria | yes | Being phased out for the former district (administered by the Ostallgäu registration authority). |
| KG | prefix | letters | District of Bad Kissingen | Bavaria | yes | Currently assigned. |
| KH | prefix | letters | District of Bad Kreuznach | Rhineland-Palatinate | yes | Currently assigned. |
| KI | prefix | letters | City of Kiel | Schleswig-Holstein | yes | Currently assigned. |
| KIB | prefix | letters | Donnersbergkreis | Rhineland-Palatinate | yes | Derived from Kirchheimbolanden. |
| KK | prefix | letters | District of Viersen | North Rhine-Westphalia | yes | Derived from Kempen, Krefeld. Reactivated former plate code (license plate liberalization), issued again since 2 March 2015. |
| KL | prefix | letters | City of Kaiserslautern / District of Kaiserslautern | Rhineland-Palatinate | yes | Used by the city and the district. |
| KLE | prefix | letters | District of Kleve | North Rhine-Westphalia | yes | Currently assigned. |
| KLZ | prefix | letters | Altmarkkreis Salzwedel | Saxony-Anhalt | yes | Derived from Klötze. Reactivated former plate code (license plate liberalization), issued again since 27 November 2012. |
| KM | prefix | letters | District of Bautzen | Saxony | yes | Derived from Kamenz. Reactivated former plate code (license plate liberalization), issued again since 9 November 2012. |
| KN | prefix | letters | District of Constance excluding the municipality of Büsingen am Hochrhein | Baden-Württemberg | yes | Currently assigned. |
| KO | prefix | letters | City of Koblenz | Rhineland-Palatinate | yes | Being phased out for the former district (administered by the Mayen-Koblenz registration authority). |
| KÖN | prefix | letters | District of Rhön-Grabfeld | Bavaria | yes | Derived from Bad Königshofen. Reactivated former plate code (license plate liberalization), issued again since 10 July 2013. |
| KÖT | prefix | letters | District of Anhalt-Bitterfeld | Saxony-Anhalt | yes | Derived from Köthen. Reactivated former plate code (license plate liberalization), issued again since 27 November 2012. |
| KÖZ | prefix | letters | District of Cham | Bavaria | yes | Derived from Kötzting. Reactivated former plate code (license plate liberalization), issued again since 10 July 2013. |
| KR | prefix | letters | City of Krefeld | North Rhine-Westphalia | yes | Currently assigned. |
| KRU | prefix | letters | District of Günzburg | Bavaria | yes | Derived from Krumbach. Reactivated former plate code (license plate liberalization), issued again since 13 July 2013. |
| KS | prefix | letters | City of Kassel / District of Kassel | Hesse | yes | Used by the city and the district. |
| KT | prefix | letters | District of Kitzingen | Bavaria | yes | Currently assigned. |
| KU | prefix | letters | District of Kulmbach | Bavaria | yes | Currently assigned. |
| KÜN | prefix | letters | Hohenlohekreis | Baden-Württemberg | yes | Derived from Künzelsau. |
| KUS | prefix | letters | District of Kusel | Rhineland-Palatinate | yes | Currently assigned. |
| KW | prefix | letters | District of Dahme-Spreewald | Brandenburg | yes | Derived from Königs Wusterhausen. Reactivated former plate code (license plate liberalization), issued again since 2 July 2015. |
| KY | prefix | letters | District of Ostprignitz-Ruppin | Brandenburg | yes | Derived from Kyritz. Reactivated former plate code (license plate liberalization), issued again since 18 March 2013. |
| KYF | prefix | letters | Kyffhäuserkreis | Thuringia | yes | Currently assigned. |
| L | prefix | letters | City of Leipzig / District of Leipzig | Saxony | yes | Used by the city and the district. Additionally being phased out as the former code of the Lahn-Dill-Kreis (administered by Gießen and the Lahn-Dill-Kreis). |
| LA | prefix | letters | City of Landshut / District of Landshut | Bavaria | yes | Used by the city and the district. |
| LAN | prefix | letters | District of Dingolfing-Landau | Bavaria | yes | Reactivated former plate code (license plate liberalization), issued again since 1 March 2017. |
| LAT | prefix | letters | District of Lauterbach | Hesse | no | Being phased out (no longer issued since 12 February 1979); administered by the Vogelsbergkreis registration authority. |
| LAU | prefix | letters | District of Nürnberger Land | Bavaria | yes | Derived from Lauf. |
| LB | prefix | letters | District of Ludwigsburg | Baden-Württemberg | yes | Currently assigned. |
| LBS | prefix | letters | Saale-Orla-Kreis | Thuringia | yes | Derived from Lobenstein. Reactivated former plate code (license plate liberalization), issued again since 29 November 2012. |
| LBZ | prefix | letters | District of Ludwigslust-Parchim | Mecklenburg-Western Pomerania | yes | Derived from Lübz. Reactivated former plate code (license plate liberalization), issued again since 1 August 2013. |
| LC | prefix | letters | District of Dahme-Spreewald | Brandenburg | yes | Derived from Luckau. Reactivated former plate code (license plate liberalization), issued again since 2 July 2015. |
| LD | prefix | letters | City of Landau in der Pfalz | Rhineland-Palatinate | yes | Being phased out for the former district (administered by the Südliche Weinstraße registration authority). |
| LDK | prefix | letters | Lahn-Dill-Kreis | Hesse | yes | Currently assigned. |
| LDS | prefix | letters | District of Dahme-Spreewald | Brandenburg | yes | Currently assigned. |
| LE | prefix | letters | District of Lippe | North Rhine-Westphalia | yes | Derived from Lemgo. Reactivated former plate code (license plate liberalization), issued again since 25 April 2026. |
| LEO | prefix | letters | District of Böblingen | Baden-Württemberg | yes | Derived from Leonberg. Reactivated former plate code (license plate liberalization), issued again since 25 February 2013. |
| LER | prefix | letters | District of Leer | Lower Saxony | yes | Currently assigned. |
| LEV | prefix | letters | City of Leverkusen | North Rhine-Westphalia | yes | Currently assigned. |
| LF | prefix | letters | District of Altötting / District of Berchtesgadener Land / District of Traunstein | Bavaria | yes | Derived from Laufen. Reactivated former plate code (license plate liberalization), issued again since 15 September 2016. Used by several registration districts. |
| LG | prefix | letters | District of Lüneburg | Lower Saxony | yes | Currently assigned. |
| LH | prefix | letters | District of Coesfeld / District of Unna | North Rhine-Westphalia | yes | Derived from Lüdinghausen. Reactivated former plate code (license plate liberalization), issued again since 16 May 2014. Used by several registration districts. |
| LI | prefix | letters | District of Lindau (Bodensee) | Bavaria | yes | Currently assigned. |
| LIB | prefix | letters | District of Elbe-Elster | Brandenburg | yes | Derived from Bad Liebenwerda. Reactivated former plate code (license plate liberalization), issued again since 29 May 2013. |
| LIF | prefix | letters | District of Lichtenfels | Bavaria | yes | Currently assigned. |
| LIN | prefix | letters | District of Lingen | Lower Saxony | no | Being phased out (no longer issued since 5 April 1978); administered by the Emsland registration authority. |
| LIP | prefix | letters | District of Lippe | North Rhine-Westphalia | yes | Currently assigned. |
| LK | prefix | letters | District of Minden-Lübbecke | North Rhine-Westphalia | yes | Reactivated former plate code (license plate liberalization), issued again since 10 May 2025. |
| LL | prefix | letters | District of Landsberg am Lech | Bavaria | yes | Currently assigned. |
| LM | prefix | letters | District of Limburg-Weilburg | Hesse | yes | Currently assigned. |
| LN | prefix | letters | District of Dahme-Spreewald | Brandenburg | yes | Derived from Lübben. Reactivated former plate code (license plate liberalization), issued again since 2 July 2015. |
| LÖ | prefix | letters | District of Lörrach | Baden-Württemberg | yes | Currently assigned. |
| LÖB | prefix | letters | District of Görlitz | Saxony | yes | Derived from Löbau. Reactivated former plate code (license plate liberalization), issued again since 9 November 2012. |
| LOH | prefix | letters | District of Lohr am Main | Bavaria | no | Being phased out (no longer issued since 4 August 1974); administered by the Main-Spessart registration authority. |
| LOS | prefix | letters | District of Oder-Spree | Brandenburg | yes | Currently assigned. |
| LP | prefix | letters | District of Soest | North Rhine-Westphalia | yes | Derived from Lippstadt. Reactivated former plate code (license plate liberalization), issued again since 3 December 2012. |
| LR | prefix | letters | Ortenaukreis | Baden-Württemberg | yes | Derived from Lahr. Reactivated former plate code (license plate liberalization), issued again since 31 March 2014. |
| LRO | prefix | letters | District of Rostock | Mecklenburg-Western Pomerania | yes | Currently assigned. |
| LS | prefix | letters | Märkischer Kreis | North Rhine-Westphalia | no | Being phased out (no longer issued since 12 February 1979); administered by the Märkischer Kreis registration authority. |
| LSZ | prefix | letters | Unstrut-Hainich-Kreis | Thuringia | yes | Derived from Bad Langensalza. Reactivated former plate code (license plate liberalization), issued again since 29 November 2012. |
| LU | prefix | letters | City of Ludwigshafen am Rhein | Rhineland-Palatinate | yes | Being phased out for the former district (administered by the Rhein-Pfalz-Kreis registration authority). |
| LÜD | prefix | letters | City of Lüdenscheid / District of Lüdenscheid | North Rhine-Westphalia | no | Being phased out (no longer issued since 1 January 1975); administered by the Märkischer Kreis registration authority. |
| LUK | prefix | letters | District of Teltow-Fläming | Brandenburg | yes | Derived from Luckenwalde. Reactivated former plate code (license plate liberalization), issued again since 3 March 2025. |
| LÜN | prefix | letters | District of Unna | North Rhine-Westphalia | yes | Derived from Lünen. Reactivated former plate code (license plate liberalization), issued again since 24 November 2012. |
| LUP | prefix | letters | District of Ludwigslust-Parchim | Mecklenburg-Western Pomerania | yes | Currently assigned. |
| LWL | prefix | letters | District of Ludwigslust-Parchim | Mecklenburg-Western Pomerania | yes | Available as an option since 1 August 2013 under license plate liberalization. |
| M | prefix | letters | City of Munich / District of Munich | Bavaria | yes | Used by the city and the district. |
| MA | prefix | letters | City of Mannheim | Baden-Württemberg | yes | Being phased out for the former district (administered by the Rhein-Neckar-Kreis registration authority). |
| MAB | prefix | letters | Erzgebirgskreis | Saxony | yes | Derived from Marienberg. Reactivated former plate code (license plate liberalization), issued again since 9 November 2012. |
| MAI | prefix | letters | District of Kelheim / District of Landshut | Bavaria | yes | Derived from Mainburg. Reactivated former plate code (license plate liberalization), issued again since 10 July 2013. Used by several registration districts. |
| MAK | prefix | letters | District of Wunsiedel im Fichtelgebirge | Bavaria | yes | Derived from Marktredwitz. Reactivated former plate code (license plate liberalization), issued again since 10 July 2013. |
| MAL | prefix | letters | District of Landshut / District of Straubing-Bogen | Bavaria | yes | Derived from Mallersdorf. Reactivated former plate code (license plate liberalization), issued again since 25 July 2014. Used by several registration districts. |
| MAR | prefix | letters | District of Marktheidenfeld | Bavaria | no | Being phased out (no longer issued since 4 August 1974); administered by the Main-Spessart registration authority. |
| MB | prefix | letters | District of Miesbach | Bavaria | yes | Currently assigned. |
| MC | prefix | letters | District of Mecklenburgische Seenplatte excluding the city of Neubrandenburg | Mecklenburg-Western Pomerania | yes | Derived from Malchin. Reactivated former plate code (license plate liberalization), issued again since 18 March 2013. |
| MD | prefix | letters | City of Magdeburg | Saxony-Anhalt | yes | Currently assigned. |
| ME | prefix | letters | District of Mettmann | North Rhine-Westphalia | yes | Currently assigned. |
| MED | prefix | letters | District of Dithmarschen | Schleswig-Holstein | yes | Derived from Meldorf. Reactivated former plate code (license plate liberalization), issued again since 20 April 2015. |
| MEG | prefix | letters | Schwalm-Eder-Kreis | Hesse | yes | Derived from Melsungen. Reactivated former plate code (license plate liberalization), issued again since 16 March 2015. |
| MEI | prefix | letters | District of Meißen | Saxony | yes | Currently assigned. |
| MEK | prefix | letters | Erzgebirgskreis | Saxony | yes | Derived from Mittlerer Erzgebirgskreis. Reactivated former plate code (license plate liberalization), issued again since 9 November 2012. |
| MEL | prefix | letters | District of Osnabrück | Lower Saxony | yes | Derived from Melle. Reactivated former plate code (license plate liberalization), issued again since 11 June 2018. |
| MEP | prefix | letters | District of Meppen | Lower Saxony | no | Being phased out (no longer issued since 5 April 1978); administered by the Emsland registration authority. |
| MER | prefix | letters | Saalekreis | Saxony-Anhalt | yes | Derived from Merseburg. Reactivated former plate code (license plate liberalization), issued again since 27 November 2012. |
| MES | prefix | letters | District of Meschede / Hochsauerlandkreis | North Rhine-Westphalia | no | Being phased out (no longer issued since 12 February 1979); administered by the Hochsauerlandkreis registration authority. |
| MET | prefix | letters | District of Rhön-Grabfeld | Bavaria | yes | Derived from Mellrichstadt. Reactivated former plate code (license plate liberalization), issued again since 10 July 2013. |
| MG | prefix | letters | City of Mönchengladbach | North Rhine-Westphalia | yes | Currently assigned. |
| MGH | prefix | letters | Main-Tauber-Kreis | Baden-Württemberg | yes | Derived from Bad Mergentheim. Reactivated former plate code (license plate liberalization), issued again since 7 January 2014. |
| MGN | prefix | letters | District of Schmalkalden-Meiningen | Thuringia | yes | Reactivated former plate code (license plate liberalization), issued again since 29 November 2012. |
| MH | prefix | letters | City of Mülheim an der Ruhr | North Rhine-Westphalia | yes | Currently assigned. |
| MHL | prefix | letters | Unstrut-Hainich-Kreis | Thuringia | yes | Derived from Mühlhausen. Reactivated former plate code (license plate liberalization), issued again since 29 November 2012. |
| MI | prefix | letters | District of Minden-Lübbecke | North Rhine-Westphalia | yes | Currently assigned. |
| MIL | prefix | letters | District of Miltenberg | Bavaria | yes | Currently assigned. |
| MK | prefix | letters | Märkischer Kreis | North Rhine-Westphalia | yes | Currently assigned. |
| MKK | prefix | letters | Main-Kinzig-Kreis | Hesse | yes | Currently assigned. |
| ML | prefix | letters | District of Mansfeld-Südharz | Saxony-Anhalt | yes | Derived from Mansfelder Land. Reactivated former plate code (license plate liberalization), issued again since 27 November 2012. |
| MM | prefix | letters | City of Memmingen | Bavaria | yes | Being phased out for the former district (administered by the Unterallgäu registration authority). |
| MN | prefix | letters | District of Unterallgäu | Bavaria | yes | Derived from Mindelheim. |
| MO | prefix | letters | District of Wesel | North Rhine-Westphalia | yes | Derived from Moers. Reactivated former plate code (license plate liberalization), issued again since 3 December 2012. |
| MOD | prefix | letters | District of Ostallgäu | Bavaria | yes | Derived from Marktoberdorf. Reactivated former plate code (license plate liberalization), issued again since 10 July 2013. |
| MOL | prefix | letters | District of Märkisch-Oderland | Brandenburg | yes | Currently assigned. |
| MON | prefix | letters | Aachen City Region / District of Düren | North Rhine-Westphalia | yes | Derived from Monschau. Reactivated former plate code (license plate liberalization), issued again since 2 July 2013. Used by several registration districts. |
| MOS | prefix | letters | Neckar-Odenwald-Kreis | Baden-Württemberg | yes | Derived from Mosbach. |
| MQ | prefix | letters | Saalekreis | Saxony-Anhalt | yes | Derived from Merseburg, Querfurt. Reactivated former plate code (license plate liberalization), issued again since 27 November 2012. |
| MR | prefix | letters | District of Marburg-Biedenkopf | Hesse | yes | Currently assigned. |
| MS | prefix | letters | City of Münster | North Rhine-Westphalia | yes | Currently assigned. |
| MSE | prefix | letters | District of Mecklenburgische Seenplatte excluding the city of Neubrandenburg | Mecklenburg-Western Pomerania | yes | Currently assigned. |
| MSH | prefix | letters | District of Mansfeld-Südharz | Saxony-Anhalt | yes | Currently assigned. |
| MSP | prefix | letters | District of Main-Spessart | Bavaria | yes | Currently assigned. |
| MST | prefix | letters | District of Mecklenburgische Seenplatte excluding the city of Neubrandenburg | Mecklenburg-Western Pomerania | yes | Derived from Mecklenburg-Strelitz. Available as an option since 22 July 2013 under license plate liberalization. |
| MT | prefix | letters | Unterwesterwaldkreis (Montabaur) / Westerwaldkreis | Rhineland-Palatinate | no | Being phased out (no longer issued since 12 February 1979); administered by the Westerwaldkreis registration authority. |
| MTK | prefix | letters | Main-Taunus-Kreis | Hesse | yes | Currently assigned. |
| MTL | prefix | letters | District of Leipzig | Saxony | yes | Derived from Muldental. Reactivated former plate code (license plate liberalization), issued again since 9 November 2012. |
| MU | prefix | letters | District of Munich | Bavaria | yes | New code (“Münchner Umland”), issued as a personalized plate since 19 January 2026. |
| MÜ | prefix | letters | District of Mühldorf am Inn | Bavaria | yes | Currently assigned. |
| MÜB | prefix | letters | District of Bayreuth / District of Hof | Bavaria | yes | Derived from Münchberg. Reactivated former plate code (license plate liberalization), issued again since 10 July 2013. Used by several registration districts. |
| MUC | prefix | letters | City of Munich | Bavaria | yes | Second code of the city of Munich, issued since December 2023. |
| MÜL | prefix | letters | District of Breisgau-Hochschwarzwald | Baden-Württemberg | yes | Derived from Müllheim. Reactivated former plate code (license plate liberalization), issued again since 2 October 2023. |
| MÜN | prefix | letters | District of Münsingen | Baden-Württemberg | no | Being phased out (no longer issued since 1 January 1973); administered by the Reutlingen registration authority. |
| MÜR | prefix | letters | District of Mecklenburgische Seenplatte excluding the city of Neubrandenburg | Mecklenburg-Western Pomerania | yes | Derived from Müritz. Available as an option since 22 July 2013 under license plate liberalization. |
| MW | prefix | letters | District of Mittelsachsen | Saxony | yes | Derived from Mittweida. Reactivated former plate code (license plate liberalization), issued again since 9 November 2012. |
| MY | prefix | letters | District of Mayen-Koblenz | Rhineland-Palatinate | yes | Reactivated former plate code (license plate liberalization), issued again since 6 May 2013. |
| MYK | prefix | letters | District of Mayen-Koblenz | Rhineland-Palatinate | yes | Currently assigned. |
| MZ | prefix | letters | City of Mainz / District of Mainz-Bingen | Rhineland-Palatinate | yes | Used by the city and the district. |
| MZG | prefix | letters | District of Merzig-Wadern | Saarland | yes | Currently assigned. |
| N | prefix | letters | City of Nuremberg / District of Nürnberger Land | Bavaria | yes | Used by the city and the district. |
| NAB | prefix | letters | District of Amberg-Sulzbach / District of Schwandorf | Bavaria | yes | Derived from Nabburg. Reactivated former plate code (license plate liberalization), issued again since 12 July 2013. Used by several registration districts. |
| NAI | prefix | letters | District of Hof | Bavaria | yes | Derived from Naila. Reactivated former plate code (license plate liberalization), issued again since 4 August 2014. |
| NAU | prefix | letters | District of Havelland | Brandenburg | yes | Derived from Nauen. Reactivated former plate code (license plate liberalization), issued again since 4 January 2016. |
| NB | prefix | letters | City of Neubrandenburg | Mecklenburg-Western Pomerania | yes | Being phased out for the former district (administered by the Mecklenburg-Strelitz registration authority). |
| ND | prefix | letters | District of Neuburg-Schrobenhausen | Bavaria | yes | Derived from Neuburg an der Donau. |
| NDH | prefix | letters | District of Nordhausen | Thuringia | yes | Currently assigned. |
| NE | prefix | letters | Rhein-Kreis Neuss | North Rhine-Westphalia | yes | Currently assigned. |
| NEA | prefix | letters | District of Neustadt an der Aisch-Bad Windsheim | Bavaria | yes | Currently assigned. |
| NEB | prefix | letters | Burgenlandkreis | Saxony-Anhalt | yes | Derived from Nebra. Reactivated former plate code (license plate liberalization), issued again since 27 November 2012. |
| NEC | prefix | letters | City of Coburg / District of Coburg | Bavaria | yes | Derived from Neustadt bei Coburg. Reactivated former plate code (license plate liberalization), issued again since 10 July 2013. Used by the city and the district. Issued by the Zweckverband Zulassungsstelle Coburg. |
| NEN | prefix | letters | District of Schwandorf | Bavaria | yes | Derived from Neunburg. Reactivated former plate code (license plate liberalization), issued again since 10 July 2013. |
| NES | prefix | letters | District of Rhön-Grabfeld | Bavaria | yes | Derived from Neustadt an der Saale. |
| NEU | prefix | letters | District of Breisgau-Hochschwarzwald | Baden-Württemberg | yes | Derived from Neustadt. Reactivated former plate code (license plate liberalization), issued again since 2 October 2023. |
| NEW | prefix | letters | District of Neustadt an der Waldnaab | Bavaria | yes | Currently assigned. |
| NF | prefix | letters | District of Nordfriesland | Schleswig-Holstein | yes | Currently assigned. |
| NH | prefix | letters | District of Sonneberg | Thuringia | yes | Derived from Neuhaus. Reactivated former plate code (license plate liberalization), issued again since 29 November 2012. |
| NI | prefix | letters | District of Nienburg/Weser | Lower Saxony | yes | Currently assigned. |
| NIB | prefix | letters | District of Südtondern | Schleswig-Holstein | no | Being phased out (no longer issued since 26 April 1970); administered by the Nordfriesland registration authority. |
| NK | prefix | letters | District of Neunkirchen | Saarland | yes | Currently assigned. |
| NM | prefix | letters | District of Neumarkt in der Oberpfalz | Bavaria | yes | Currently assigned. |
| NMB | prefix | letters | Burgenlandkreis | Saxony-Anhalt | yes | Derived from Naumburg. Reactivated former plate code (license plate liberalization), issued again since 27 November 2012. |
| NMS | prefix | letters | City of Neumünster | Schleswig-Holstein | yes | Currently assigned. |
| NÖ | prefix | letters | District of Donau-Ries | Bavaria | yes | Derived from Nördlingen. Reactivated former plate code (license plate liberalization), issued again since 10 July 2013. |
| NOH | prefix | letters | District of Grafschaft Bentheim | Lower Saxony | yes | Derived from Nordhorn. |
| NOL | prefix | letters | District of Görlitz | Saxony | yes | Derived from Niederschlesische Oberlausitz. Reactivated former plate code (license plate liberalization), issued again since 9 November 2012. |
| NOM | prefix | letters | District of Northeim | Lower Saxony | yes | Currently assigned. |
| NOR | prefix | letters | District of Aurich | Lower Saxony | yes | Derived from Norden. Reactivated former plate code (license plate liberalization), issued again since 15 November 2012. |
| NP | prefix | letters | District of Ostprignitz-Ruppin | Brandenburg | yes | Derived from Neuruppin. Reactivated former plate code (license plate liberalization), issued again since 18 March 2013. |
| NR | prefix | letters | District of Neuwied | Rhineland-Palatinate | yes | Derived from Neuwied am Rhein. |
| NRÜ | prefix | letters | District of Neustadt am Rübenberge | Lower Saxony | no | Being phased out (no longer issued since 1 March 1974); administered by the Hanover Region registration authority. Reintroduction in the Hanover Region announced (expected in 2027), not yet issued. |
| NT | prefix | letters | District of Esslingen | Baden-Württemberg | yes | Derived from Nürtingen. Reactivated former plate code (license plate liberalization), issued again since 10 November 2014. |
| NU | prefix | letters | District of Neu-Ulm | Bavaria | yes | Currently assigned. |
| NVP | prefix | letters | District of Vorpommern-Rügen excluding the city of Stralsund | Mecklenburg-Western Pomerania | yes | Derived from Nordvorpommern. Reactivated former plate code (license plate liberalization), issued again since 15 March 2013. |
| NW | prefix | letters | City of Neustadt an der Weinstraße | Rhineland-Palatinate | yes | Being phased out for the former district (administered by the Bad Dürkheim registration authority). |
| NWM | prefix | letters | District of Nordwestmecklenburg excluding the city of Wismar | Mecklenburg-Western Pomerania | yes | Currently assigned. |
| NY | prefix | letters | District of Görlitz | Saxony | yes | Derived from Niesky. Reactivated former plate code (license plate liberalization), issued again since 9 November 2012. |
| NZ | prefix | letters | District of Mecklenburgische Seenplatte excluding the city of Neubrandenburg | Mecklenburg-Western Pomerania | yes | Derived from Neustrelitz. Reactivated former plate code (license plate liberalization), issued again since 18 March 2013. |
| OA | prefix | letters | District of Oberallgäu | Bavaria | yes | Currently assigned. |
| OAL | prefix | letters | District of Ostallgäu | Bavaria | yes | Currently assigned. |
| OB | prefix | letters | City of Oberhausen | North Rhine-Westphalia | yes | Currently assigned. |
| OBB | prefix | letters | District of Miltenberg | Bavaria | yes | Derived from Obernburg. Reactivated former plate code (license plate liberalization), issued again since 15 January 2018. |
| OBG | prefix | letters | District of Stendal | Saxony-Anhalt | yes | Derived from Osterburg. Reactivated former plate code (license plate liberalization), issued again since 27 November 2012. |
| OC | prefix | letters | District of Börde | Saxony-Anhalt | yes | Derived from Oschersleben. Reactivated former plate code (license plate liberalization), issued again since 27 November 2012. |
| OCH | prefix | letters | District of Würzburg | Bavaria | yes | Derived from Ochsenfurt. Reactivated former plate code (license plate liberalization), issued again since 10 July 2013. |
| OD | prefix | letters | District of Stormarn | Schleswig-Holstein | yes | Derived from Bad Oldesloe. |
| OE | prefix | letters | District of Olpe | North Rhine-Westphalia | yes | Currently assigned. |
| OF | prefix | letters | City of Offenbach am Main / District of Offenbach | Hesse | yes | Used by the city and the district. |
| OG | prefix | letters | Ortenaukreis | Baden-Württemberg | yes | Derived from Offenburg. |
| OH | prefix | letters | District of Ostholstein | Schleswig-Holstein | yes | Currently assigned. |
| OHA | prefix | letters | District of Göttingen excluding the city of Göttingen | Lower Saxony | yes | Derived from Osterode am Harz. Available as an option since 1 November 2016 under license plate liberalization. |
| ÖHR | prefix | letters | Hohenlohekreis | Baden-Württemberg | yes | Derived from Öhringen. Reactivated former plate code (license plate liberalization), issued again since 10 February 2015. |
| OHV | prefix | letters | District of Oberhavel | Brandenburg | yes | Currently assigned. |
| OHZ | prefix | letters | District of Osterholz | Lower Saxony | yes | Currently assigned. |
| OK | prefix | letters | District of Börde | Saxony-Anhalt | yes | Derived from Ohrekreis. Reactivated former plate code (license plate liberalization), issued again since 27 November 2012. |
| OL | prefix | letters | City of Oldenburg / District of Oldenburg | Lower Saxony | yes | Used by the city and the district. |
| OLD | prefix | letters | District of Oldenburg in Holstein | Schleswig-Holstein | no | Being phased out (no longer issued since 26 April 1970); administered by the Ostholstein registration authority. |
| OP | prefix | letters | City of Leverkusen | North Rhine-Westphalia | yes | Derived from Opladen. Reactivated former plate code (license plate liberalization), issued again since 3 August 2015. |
| OPR | prefix | letters | District of Ostprignitz-Ruppin | Brandenburg | yes | Currently assigned. |
| OR | prefix | letters | District of Oranienburg | Brandenburg | no | Being phased out (no longer issued since 1 January 1994); administered by the Oberhavel registration authority. |
| OS | prefix | letters | City of Osnabrück / District of Osnabrück | Lower Saxony | yes | Used by the city and the district. |
| OSL | prefix | letters | District of Oberspreewald-Lausitz | Brandenburg | yes | Currently assigned. |
| OTT | prefix | letters | District of Land Hadeln | Lower Saxony | no | Being phased out (no longer issued since 5 April 1978); administered by the Cuxhaven registration authority. |
| OTW | prefix | letters | District of Neunkirchen | Saarland | yes | Derived from Ottweiler. Reactivated former plate code (license plate liberalization), issued again since 18 October 2021. |
| OVI | prefix | letters | District of Schwandorf | Bavaria | yes | Derived from Oberviechtach. Reactivated former plate code (license plate liberalization), issued again since 10 July 2013. |
| OVL | prefix | letters | Vogtlandkreis | Saxony | yes | Derived from Obervogtland. Reactivated former plate code (license plate liberalization), issued again since 9 November 2012. |
| OVP | prefix | letters | District of Vorpommern-Greifswald | Mecklenburg-Western Pomerania | no | According to the KBA, still designated but not issued. Former code of the district of Ostvorpommern, being phased out. |
| OZ | prefix | letters | District of Nordsachsen | Saxony | yes | Derived from Oschatz. Reactivated former plate code (license plate liberalization), issued again since 9 November 2012. |
| P | prefix | letters | City of Potsdam | Brandenburg | yes | Being phased out for the former district (administered by the Potsdam-Mittelmark registration authority). |
| PA | prefix | letters | City of Passau / District of Passau | Bavaria | yes | Used by the city and the district. |
| PAF | prefix | letters | District of Pfaffenhofen an der Ilm | Bavaria | yes | Currently assigned. |
| PAN | prefix | letters | District of Rottal-Inn | Bavaria | yes | Derived from Pfarrkirchen. |
| PAR | prefix | letters | District of Kelheim / District of Neumarkt in der Oberpfalz | Bavaria | yes | Derived from Parsberg. Reactivated former plate code (license plate liberalization), issued again since 10 July 2013. Used by several registration districts. |
| PB | prefix | letters | District of Paderborn | North Rhine-Westphalia | yes | Currently assigned. |
| PCH | prefix | letters | District of Ludwigslust-Parchim | Mecklenburg-Western Pomerania | yes | Available as an option since 1 August 2013 under license plate liberalization. |
| PE | prefix | letters | District of Peine | Lower Saxony | yes | Currently assigned. |
| PEG | prefix | letters | District of Bayreuth / District of Forchheim / District of Nürnberger Land | Bavaria | yes | Derived from Pegnitz. Reactivated former plate code (license plate liberalization), issued again since 10 July 2013. Used by several registration districts. |
| PER | prefix | letters | District of Perleberg | Brandenburg | no | Being phased out (no longer issued since 1 January 1994); administered by the Prignitz registration authority. |
| PF | prefix | letters | City of Pforzheim / Enzkreis | Baden-Württemberg | yes | Used by the city and the district. |
| PI | prefix | letters | District of Pinneberg | Schleswig-Holstein | yes | Currently assigned. |
| PIR | prefix | letters | District of Sächsische Schweiz-Osterzgebirge | Saxony | yes | Derived from Pirna. |
| PK | prefix | letters | District of Pritzwalk | Brandenburg | no | Being phased out (no longer issued since 1 January 1994); administered by the Prignitz registration authority. |
| PL | prefix | letters | Vogtlandkreis | Saxony | yes | Derived from Plauen. Reactivated former plate code (license plate liberalization), issued again since 9 November 2012. |
| PLÖ | prefix | letters | District of Plön | Schleswig-Holstein | yes | Currently assigned. |
| PM | prefix | letters | District of Potsdam-Mittelmark | Brandenburg | yes | Currently assigned. |
| PN | prefix | letters | Saale-Orla-Kreis | Thuringia | yes | Derived from Pößneck. Reactivated former plate code (license plate liberalization), issued again since 29 November 2012. |
| PR | prefix | letters | District of Prignitz | Brandenburg | yes | Currently assigned. |
| PRÜ | prefix | letters | Eifelkreis Bitburg-Prüm | Rhineland-Palatinate | yes | Reactivated former plate code (license plate liberalization), issued again since 14 November 2012. |
| PS | prefix | letters | City of Pirmasens / District of Südwestpfalz | Rhineland-Palatinate | yes | Used by the city and the district. |
| PW | prefix | letters | District of Vorpommern-Greifswald excluding the city of Greifswald | Mecklenburg-Western Pomerania | yes | Derived from Pasewalk. Reactivated former plate code (license plate liberalization), issued again since 14 March 2013. |
| PZ | prefix | letters | District of Uckermark | Brandenburg | yes | Derived from Prenzlau. Reactivated former plate code (license plate liberalization), issued again since 3 April 2014. |
| QFT | prefix | letters | Saalekreis | Saxony-Anhalt | yes | Derived from Querfurt. Reactivated former plate code (license plate liberalization), issued again since 27 November 2012. |
| QLB | prefix | letters | District of Harz | Saxony-Anhalt | yes | Derived from Quedlinburg. Reactivated former plate code (license plate liberalization), issued again since 27 November 2012. |
| R | prefix | letters | City of Regensburg / District of Regensburg | Bavaria | yes | Used by the city and the district. |
| RA | prefix | letters | District of Rastatt | Baden-Württemberg | yes | Currently assigned. |
| RC | prefix | letters | Vogtlandkreis | Saxony | yes | Derived from Reichenbach. Reactivated former plate code (license plate liberalization), issued again since 9 November 2012. |
| RD | prefix | letters | District of Rendsburg-Eckernförde | Schleswig-Holstein | yes | Currently assigned. |
| RDG | prefix | letters | District of Vorpommern-Rügen excluding the city of Stralsund | Mecklenburg-Western Pomerania | yes | Derived from Ribnitz-Damgarten. Reactivated former plate code (license plate liberalization), issued again since 15 March 2013. |
| RE | prefix | letters | District of Recklinghausen | North Rhine-Westphalia | yes | Currently assigned. |
| REG | prefix | letters | District of Regen | Bavaria | yes | Currently assigned. |
| REH | prefix | letters | District of Hof / District of Wunsiedel im Fichtelgebirge | Bavaria | yes | Derived from Rehau. Reactivated former plate code (license plate liberalization), issued again since 10 July 2013. Used by several registration districts. |
| REI | prefix | letters | District of Berchtesgadener Land | Bavaria | yes | Derived from Bad Reichenhall. Reactivated former plate code (license plate liberalization), issued again since 15 September 2016. |
| RG | prefix | letters | District of Meißen | Saxony | yes | Derived from Riesa, Großenhain. Reactivated former plate code (license plate liberalization), issued again since 9 November 2012. |
| RH | prefix | letters | District of Roth | Bavaria | yes | Currently assigned. |
| RI | prefix | letters | District of Schaumburg | Lower Saxony | yes | Derived from Rinteln. Reactivated former plate code (license plate liberalization), issued again since 15 November 2012. |
| RID | prefix | letters | District of Kelheim | Bavaria | yes | Derived from Riedenburg. Reactivated former plate code (license plate liberalization), issued again since 10 July 2013. |
| RIE | prefix | letters | District of Meißen | Saxony | yes | Derived from Riesa. Reactivated former plate code (license plate liberalization), issued again since 9 November 2012. |
| RL | prefix | letters | District of Mittelsachsen | Saxony | yes | Derived from Rochlitz. Reactivated former plate code (license plate liberalization), issued again since 9 November 2012. |
| RM | prefix | letters | District of Mecklenburgische Seenplatte excluding the city of Neubrandenburg | Mecklenburg-Western Pomerania | yes | Derived from Röbel/Müritz. Reactivated former plate code (license plate liberalization), issued again since 18 March 2013. |
| RN | prefix | letters | District of Havelland | Brandenburg | yes | Derived from Rathenow. Reactivated former plate code (license plate liberalization), issued again since 4 January 2016. |
| RO | prefix | letters | City of Rosenheim / District of Rosenheim | Bavaria | yes | Used by the city and the district. |
| ROD | prefix | letters | District of Cham / District of Schwandorf | Bavaria | yes | Derived from Roding. Reactivated former plate code (license plate liberalization), issued again since 10 July 2013. Used by several registration districts. |
| ROF | prefix | letters | District of Hersfeld-Rotenburg | Hesse | yes | Derived from Rotenburg an der Fulda. Reactivated former plate code (license plate liberalization), issued again since 1 August 2013. |
| ROK | prefix | letters | Donnersbergkreis | Rhineland-Palatinate | yes | Derived from Rockenhausen. Reactivated former plate code (license plate liberalization), issued again since 15 July 2013. |
| ROL | prefix | letters | District of Kelheim / District of Landshut | Bavaria | yes | Derived from Rottenburg an der Laaber. Reactivated former plate code (license plate liberalization), issued again since 10 July 2013. Used by several registration districts. |
| ROS | prefix | letters | District of Rostock | Mecklenburg-Western Pomerania | yes | Reactivated former plate code (license plate liberalization), issued again since 18 March 2013. |
| ROT | prefix | letters | District of Ansbach | Bavaria | yes | Derived from Rothenburg ob der Tauber. Reactivated former plate code (license plate liberalization), issued again since 10 July 2013. |
| ROW | prefix | letters | District of Rotenburg (Wümme) | Lower Saxony | yes | Currently assigned. |
| RP | prefix | letters | Rhein-Pfalz-Kreis | Rhineland-Palatinate | yes | Currently assigned. |
| RS | prefix | letters | City of Remscheid | North Rhine-Westphalia | yes | Currently assigned. |
| RSL | prefix | letters | City of Dessau-Roßlau | Saxony-Anhalt | yes | Reactivated former plate code (license plate liberalization), issued again since 27 November 2012. |
| RT | prefix | letters | District of Reutlingen | Baden-Württemberg | yes | Currently assigned. |
| RU | prefix | letters | District of Saalfeld-Rudolstadt | Thuringia | yes | Reactivated former plate code (license plate liberalization), issued again since 29 November 2012. |
| RÜD | prefix | letters | Rheingau-Taunus-Kreis | Hesse | yes | Derived from Rüdesheim. |
| RÜG | prefix | letters | District of Vorpommern-Rügen excluding the city of Stralsund | Mecklenburg-Western Pomerania | yes | Available as an option since 15 March 2013 under license plate liberalization. |
| RV | prefix | letters | District of Ravensburg | Baden-Württemberg | yes | Currently assigned. |
| RW | prefix | letters | District of Rottweil | Baden-Württemberg | yes | Currently assigned. |
| RY | prefix | letters | City of Rheydt | North Rhine-Westphalia | no | Being phased out (no longer issued since 1 January 1975); administered by the registration authority of the city of Mönchengladbach. |
| RZ | prefix | letters | District of Herzogtum Lauenburg | Schleswig-Holstein | yes | Derived from Ratzeburg. |
| S | prefix | letters | City of Stuttgart | Baden-Württemberg | yes | Currently assigned. |
| SAB | prefix | letters | District of Trier-Saarburg | Rhineland-Palatinate | yes | Reactivated former plate code (license plate liberalization), issued again since 19 November 2012. |
| SAD | prefix | letters | District of Schwandorf | Bavaria | yes | Currently assigned. |
| SÄK | prefix | letters | District of Waldshut | Baden-Württemberg | yes | Derived from Bad Säckingen. Reactivated former plate code (license plate liberalization), issued again since 15 March 2021. |
| SAN | prefix | letters | District of Hof / District of Kronach / District of Kulmbach | Bavaria | yes | Derived from Stadtsteinach. Reactivated former plate code (license plate liberalization), issued again since 10 July 2013. Used by several registration districts. |
| SAW | prefix | letters | Altmarkkreis Salzwedel | Saxony-Anhalt | yes | Currently assigned. |
| SB | prefix | letters | Saarbrücken Regional Association excluding the city of Völklingen | Saarland | yes | Currently assigned. |
| SBG | prefix | letters | District of Vorpommern-Greifswald excluding the city of Greifswald | Mecklenburg-Western Pomerania | yes | Derived from Strasburg. Reactivated former plate code (license plate liberalization), issued again since 10 July 2013. |
| SBK | prefix | letters | Salzlandkreis | Saxony-Anhalt | yes | Derived from Schönebeck. Reactivated former plate code (license plate liberalization), issued again since 27 November 2012. |
| SC | prefix | letters | City of Schwabach | Bavaria | yes | Being phased out for the former district (administered by the Roth registration authority). |
| SCZ | prefix | letters | Saale-Orla-Kreis | Thuringia | yes | Derived from Schleiz. Reactivated former plate code (license plate liberalization), issued again since 29 November 2012. |
| SDH | prefix | letters | Kyffhäuserkreis | Thuringia | yes | Derived from Sondershausen. Reactivated former plate code (license plate liberalization), issued again since 29 November 2012. |
| SDL | prefix | letters | District of Stendal | Saxony-Anhalt | yes | Currently assigned. |
| SDT | prefix | letters | District of Uckermark | Brandenburg | yes | Derived from Schwedt. Reactivated former plate code (license plate liberalization), issued again since 3 April 2014. |
| SE | prefix | letters | District of Segeberg | Schleswig-Holstein | yes | Currently assigned. |
| SEB | prefix | letters | District of Sächsische Schweiz-Osterzgebirge | Saxony | yes | Derived from Sebnitz. Reactivated former plate code (license plate liberalization), issued again since 12 November 2012. |
| SEE | prefix | letters | District of Märkisch-Oderland | Brandenburg | yes | Derived from Seelow. Reactivated former plate code (license plate liberalization), issued again since 18 March 2013. |
| SEF | prefix | letters | District of Neustadt an der Aisch-Bad Windsheim | Bavaria | yes | Derived from Scheinfeld. Reactivated former plate code (license plate liberalization), issued again since 10 July 2013. |
| SEL | prefix | letters | District of Wunsiedel im Fichtelgebirge | Bavaria | yes | Derived from Selb. Reactivated former plate code (license plate liberalization), issued again since 10 July 2013. |
| SF | prefix | letters | District of Sonthofen / District of Oberallgäu | Bavaria | no | Being phased out (no longer issued since 12 February 1979); administered by the Oberallgäu registration authority. |
| SFA | prefix | letters | District of Soltau-Fallingbostel | Lower Saxony | no | Being phased out (no longer issued since 1 August 2011); administered by the Heidekreis registration authority. |
| SFB | prefix | letters | District of Oberspreewald-Lausitz | Brandenburg | yes | Derived from Senftenberg. Reactivated former plate code (license plate liberalization), issued again since 15 March 2013. |
| SFT | prefix | letters | Salzlandkreis | Saxony-Anhalt | yes | Derived from Staßfurt. Reactivated former plate code (license plate liberalization), issued again since 27 November 2012. |
| SG | prefix | letters | City of Solingen | North Rhine-Westphalia | yes | Currently assigned. |
| SGH | prefix | letters | District of Mansfeld-Südharz | Saxony-Anhalt | yes | Derived from Sangerhausen. Reactivated former plate code (license plate liberalization), issued again since 27 November 2012. |
| SHA | prefix | letters | District of Schwäbisch Hall | Baden-Württemberg | yes | Currently assigned. |
| SHG | prefix | letters | District of Schaumburg | Lower Saxony | yes | Derived from Stadthagen. |
| SHK | prefix | letters | Saale-Holzland-Kreis | Thuringia | yes | Currently assigned. |
| SHL | prefix | letters | City of Suhl | Thuringia | yes | Being phased out for the former district (administered by the Hildburghausen registration authority). |
| SI | prefix | letters | District of Siegen-Wittgenstein | North Rhine-Westphalia | yes | Currently assigned. |
| SIG | prefix | letters | District of Sigmaringen | Baden-Württemberg | yes | Currently assigned. |
| SIM | prefix | letters | Rhein-Hunsrück-Kreis | Rhineland-Palatinate | yes | Derived from Simmern. |
| SK | prefix | letters | Saalekreis | Saxony-Anhalt | yes | Currently assigned. |
| SL | prefix | letters | District of Schleswig-Flensburg | Schleswig-Holstein | yes | Currently assigned. |
| SLE | prefix | letters | District of Düren / District of Euskirchen | North Rhine-Westphalia | yes | Derived from Schleiden. Reactivated former plate code (license plate liberalization), issued again since 20 February 2013. Used by several registration districts. |
| SLF | prefix | letters | District of Saalfeld-Rudolstadt | Thuringia | yes | Currently assigned. |
| SLG | prefix | letters | District of Ravensburg / District of Sigmaringen | Baden-Württemberg | yes | Derived from Saulgau. Reactivated former plate code (license plate liberalization), issued again since 22 July 2020. Used by several registration districts. |
| SLK | prefix | letters | Salzlandkreis | Saxony-Anhalt | yes | Currently assigned. |
| SLN | prefix | letters | District of Altenburger Land | Thuringia | yes | Derived from Schmölln. Reactivated former plate code (license plate liberalization), issued again since 29 November 2012. |
| SLS | prefix | letters | District of Saarlouis | Saarland | yes | Currently assigned. |
| SLÜ | prefix | letters | Main-Kinzig-Kreis | Hesse | yes | Derived from Schlüchtern. Reactivated former plate code (license plate liberalization), issued again since 2 January 2013. |
| SLZ | prefix | letters | Wartburgkreis | Thuringia | yes | Derived from Bad Salzungen. Reactivated former plate code (license plate liberalization), issued again since 29 November 2012. |
| SM | prefix | letters | District of Schmalkalden-Meiningen | Thuringia | yes | Currently assigned. |
| SMÜ | prefix | letters | District of Augsburg | Bavaria | yes | Derived from Schwabmünchen. Reactivated former plate code (license plate liberalization), issued again since 1 March 2017. |
| SN | prefix | letters | City of Schwerin | Mecklenburg-Western Pomerania | yes | Being phased out for the former district (administered by the Ludwigslust-Parchim registration authority). |
| SNH | prefix | letters | Rhein-Neckar-Kreis | Baden-Württemberg | yes | Derived from Sinsheim. Reactivated former plate code (license plate liberalization), issued again since 1 October 2026. |
| SO | prefix | letters | District of Soest | North Rhine-Westphalia | yes | Currently assigned. |
| SOB | prefix | letters | District of Neuburg-Schrobenhausen | Bavaria | yes | Reactivated former plate code (license plate liberalization), issued again since 10 July 2013. |
| SOG | prefix | letters | District of Weilheim-Schongau | Bavaria | yes | Reactivated former plate code (license plate liberalization), issued again since 16 September 2013. |
| SOK | prefix | letters | Saale-Orla-Kreis | Thuringia | yes | Currently assigned. |
| SOL | prefix | letters | District of Soltau | Lower Saxony | no | Being phased out (no longer issued since 5 April 1978); administered by the Heidekreis registration authority. |
| SÖM | prefix | letters | District of Sömmerda | Thuringia | yes | Currently assigned. |
| SON | prefix | letters | District of Sonneberg | Thuringia | yes | Currently assigned. |
| SP | prefix | letters | City of Speyer | Rhineland-Palatinate | yes | Being phased out for the former district (administered by the Rhein-Pfalz-Kreis registration authority). |
| SPB | prefix | letters | District of Spree-Neiße | Brandenburg | yes | Derived from Spremberg. Reactivated former plate code (license plate liberalization), issued again since 19 March 2013. |
| SPN | prefix | letters | District of Spree-Neiße | Brandenburg | yes | Currently assigned. |
| SPR | prefix | letters | District of Springe | Lower Saxony | no | Being phased out (no longer issued since 1 March 1974); administered by the Hanover Region registration authority. Reintroduction in the Hanover Region announced (expected in 2027), not yet issued. |
| SR | prefix | letters | District of Straubing-Bogen / City of Straubing | Bavaria | yes | Used by the city and the district. |
| SRB | prefix | letters | District of Märkisch-Oderland | Brandenburg | yes | Derived from Strausberg. Reactivated former plate code (license plate liberalization), issued again since 18 March 2013. |
| SRO | prefix | letters | Saale-Holzland-Kreis | Thuringia | yes | Derived from Stadtroda. Reactivated former plate code (license plate liberalization), issued again since 29 November 2012. |
| ST | prefix | letters | District of Steinfurt | North Rhine-Westphalia | yes | Currently assigned. |
| STA | prefix | letters | District of Starnberg | Bavaria | yes | Currently assigned. |
| STB | prefix | letters | District of Ludwigslust-Parchim | Mecklenburg-Western Pomerania | yes | Derived from Sternberg. Reactivated former plate code (license plate liberalization), issued again since 1 August 2013. |
| STD | prefix | letters | District of Stade | Lower Saxony | yes | Currently assigned. |
| STE | prefix | letters | District of Lichtenfels | Bavaria | yes | Derived from Staffelstein. Reactivated former plate code (license plate liberalization), issued again since 16 July 2013. |
| STH | prefix | letters | District of Schaumburg-Lippe | Lower Saxony | no | Being phased out (no longer issued since 5 April 1978); administered by the Schaumburg registration authority. |
| STL | prefix | letters | Erzgebirgskreis | Saxony | yes | Derived from Stollberg. Reactivated former plate code (license plate liberalization), issued again since 9 November 2012. |
| STO | prefix | letters | District of Constance / District of Sigmaringen | Baden-Württemberg | yes | Derived from Stockach. Reactivated former plate code (license plate liberalization), issued again since 1 March 2021. Used by several registration districts. |
| SU | prefix | letters | Rhein-Sieg-Kreis | North Rhine-Westphalia | yes | Derived from Siegburg. |
| SUL | prefix | letters | District of Amberg-Sulzbach | Bavaria | yes | Derived from Sulzbach-Rosenberg. Reactivated former plate code (license plate liberalization), issued again since 12 July 2013. |
| SÜW | prefix | letters | District of Südliche Weinstraße | Rhineland-Palatinate | yes | Currently assigned. |
| SW | prefix | letters | City of Schweinfurt / District of Schweinfurt | Bavaria | yes | Used by the city and the district. |
| SWA | prefix | letters | Rheingau-Taunus-Kreis | Hesse | yes | Derived from Schwalbach. Reactivated former plate code (license plate liberalization), issued again since 15 August 2013. |
| SY | prefix | letters | District of Diepholz | Lower Saxony | yes | Derived from Syke. Reactivated former plate code (license plate liberalization), issued again since 23 April 2018. |
| SZ | prefix | letters | City of Salzgitter | Lower Saxony | yes | Currently assigned. |
| SZB | prefix | letters | Erzgebirgskreis | Saxony | yes | Derived from Schwarzenberg. Reactivated former plate code (license plate liberalization), issued again since 9 November 2012. |
| TBB | prefix | letters | Main-Tauber-Kreis | Baden-Württemberg | yes | Derived from Tauberbischofsheim. |
| TDO | prefix | letters | District of Nordsachsen | Saxony | yes | Derived from Torgau, Delitzsch, Oschatz. |
| TE | prefix | letters | District of Steinfurt | North Rhine-Westphalia | yes | Derived from Tecklenburg. Reactivated former plate code (license plate liberalization), issued again since 3 July 2013. |
| TET | prefix | letters | District of Rostock | Mecklenburg-Western Pomerania | yes | Derived from Teterow. Reactivated former plate code (license plate liberalization), issued again since 18 March 2013. |
| TF | prefix | letters | District of Teltow-Fläming | Brandenburg | yes | Currently assigned. |
| TG | prefix | letters | District of Nordsachsen | Saxony | yes | Derived from Torgau. Reactivated former plate code (license plate liberalization), issued again since 9 November 2012. |
| TIR | prefix | letters | District of Tirschenreuth | Bavaria | yes | Currently assigned. |
| TO | prefix | letters | District of Nordsachsen | Saxony | yes | Derived from Torgau, Oschatz. Reactivated former plate code (license plate liberalization), issued again since 9 November 2012. |
| TÖL | prefix | letters | District of Bad Tölz-Wolfratshausen | Bavaria | yes | Currently assigned. |
| TÖN | prefix | letters | District of Eiderstedt | Schleswig-Holstein | no | Being phased out (no longer issued since 26 April 1970); administered by the Nordfriesland registration authority. |
| TP | prefix | letters | District of Uckermark | Brandenburg | yes | Derived from Templin. Reactivated former plate code (license plate liberalization), issued again since 3 April 2014. |
| TR | prefix | letters | City of Trier / District of Trier-Saarburg | Rhineland-Palatinate | yes | Used by the city and the district. |
| TS | prefix | letters | District of Traunstein | Bavaria | yes | Currently assigned. |
| TT | prefix | letters | Bodenseekreis | Baden-Württemberg | yes | Derived from Tettnang. Reactivated former plate code (license plate liberalization), issued again since 3 February 2020. |
| TÜ | prefix | letters | District of Tübingen | Baden-Württemberg | yes | Currently assigned. |
| TUT | prefix | letters | District of Tuttlingen | Baden-Württemberg | yes | Currently assigned. |
| ÜB | prefix | letters | Bodenseekreis / District of Ravensburg / District of Sigmaringen | Baden-Württemberg | yes | Derived from Überlingen. Reactivated former plate code (license plate liberalization), issued again since 3 February 2020. Used by several registration districts. |
| UE | prefix | letters | District of Uelzen | Lower Saxony | yes | Currently assigned. |
| UEM | prefix | letters | District of Vorpommern-Greifswald excluding the city of Greifswald | Mecklenburg-Western Pomerania | yes | Derived from Ueckermünde. Reactivated former plate code (license plate liberalization), issued again since 14 March 2013. |
| UER | prefix | letters | District of Vorpommern-Greifswald | Mecklenburg-Western Pomerania | no | According to the KBA, still designated but not issued. Former code of the district of Uecker-Randow, being phased out. |
| UFF | prefix | letters | District of Neustadt an der Aisch-Bad Windsheim | Bavaria | yes | Derived from Uffenheim. Reactivated former plate code (license plate liberalization), issued again since 10 July 2013. |
| UH | prefix | letters | Unstrut-Hainich-Kreis | Thuringia | yes | Currently assigned. |
| UL | prefix | letters | City of Ulm / Alb-Donau-Kreis | Baden-Württemberg | yes | Used by the city and the district. |
| UM | prefix | letters | District of Uckermark | Brandenburg | yes | Currently assigned. |
| UN | prefix | letters | District of Unna | North Rhine-Westphalia | yes | Currently assigned. |
| USI | prefix | letters | Hochtaunuskreis | Hesse | yes | Derived from Usingen. Reactivated former plate code (license plate liberalization), issued again since 2 January 2013. |
| V | prefix | letters | Vogtlandkreis | Saxony | yes | Currently assigned. |
| VAI | prefix | letters | District of Ludwigsburg | Baden-Württemberg | yes | Derived from Vaihingen. Reactivated former plate code (license plate liberalization), issued again since 14 July 2014. |
| VB | prefix | letters | Vogelsbergkreis | Hesse | yes | Currently assigned. |
| VEC | prefix | letters | District of Vechta | Lower Saxony | yes | Currently assigned. |
| VER | prefix | letters | District of Verden | Lower Saxony | yes | Currently assigned. |
| VG | prefix | letters | District of Vorpommern-Greifswald | Mecklenburg-Western Pomerania | yes | Currently assigned. |
| VIB | prefix | letters | District of Landshut / District of Mühldorf a.Inn / District of Rottal-Inn | Bavaria | yes | Derived from Vilsbiburg. Reactivated former plate code (license plate liberalization), issued again since 10 July 2013. Used by several registration districts. |
| VIE | prefix | letters | District of Viersen | North Rhine-Westphalia | yes | Currently assigned. |
| VIT | prefix | letters | District of Regen | Bavaria | yes | Derived from Viechtach. Reactivated former plate code (license plate liberalization), issued again since 1 March 2018. |
| VK | prefix | letters | City of Völklingen | Saarland | yes | Currently assigned. |
| VL | prefix | letters | District of Villingen | Baden-Württemberg | no | Being phased out (no longer issued since 1 January 1972); administered by the Schwarzwald-Baar-Kreis registration authority. |
| VOF | prefix | letters | District of Vilshofen | Bavaria | no | Being phased out (no longer issued since 1 May 1973); administered by the Passau and Deggendorf registration authorities. |
| VOH | prefix | letters | District of Neustadt an der Waldnaab | Bavaria | yes | Derived from Vohenstrauß. Reactivated former plate code (license plate liberalization), issued again since 10 July 2013. |
| VR | prefix | letters | District of Vorpommern-Rügen excluding the city of Stralsund | Mecklenburg-Western Pomerania | yes | Currently assigned. |
| VS | prefix | letters | Schwarzwald-Baar-Kreis | Baden-Württemberg | yes | Derived from Villingen-Schwenningen. |
| W | prefix | letters | City of Wuppertal | North Rhine-Westphalia | yes | Currently assigned. |
| WA | prefix | letters | District of Waldeck-Frankenberg | Hesse | yes | Reactivated former plate code (license plate liberalization), issued again since 4 November 2013. |
| WAF | prefix | letters | District of Warendorf | North Rhine-Westphalia | yes | Currently assigned. |
| WAK | prefix | letters | Wartburgkreis | Thuringia | yes | Currently assigned. |
| WAN | prefix | letters | City of Herne | North Rhine-Westphalia | yes | Derived from Wanne. Reactivated former plate code (license plate liberalization), issued again since 12 December 2012. |
| WAR | prefix | letters | District of Höxter | North Rhine-Westphalia | yes | Derived from Warburg. Reactivated former plate code (license plate liberalization), issued again since 8 November 2019. |
| WAT | prefix | letters | City of Bochum | North Rhine-Westphalia | yes | Derived from Wattenscheid. Reactivated former plate code (license plate liberalization), issued again since 14 November 2012. |
| WB | prefix | letters | District of Wittenberg | Saxony-Anhalt | yes | Currently assigned. |
| WBG | prefix | letters | City of Wolfsburg | Lower Saxony | no | According to the KBA, designated but not issued (Wolfsburg uses WOB). |
| WBS | prefix | letters | District of Eichsfeld | Thuringia | yes | Derived from Worbis. Reactivated former plate code (license plate liberalization), issued again since 29 November 2012. |
| WD | prefix | letters | District of Wiedenbrück | North Rhine-Westphalia | no | Being phased out (no longer issued since 1 January 1973); administered by the Gütersloh registration authority. |
| WDA | prefix | letters | District of Zwickau | Saxony | yes | Derived from Werdau. Reactivated former plate code (license plate liberalization), issued again since 9 November 2012. |
| WE | prefix | letters | City of Weimar | Thuringia | yes | Being phased out for the former district (administered by the Weimarer Land registration authority). |
| WEB | prefix | letters | Oberwesterwaldkreis | Rhineland-Palatinate | no | Being phased out (no longer issued since 16 March 1974); administered by the Westerwaldkreis registration authority. |
| WEG | prefix | letters | District of Wegscheid | Bavaria | no | Being phased out (no longer issued since 1 May 1973); administered by the Passau registration authority. |
| WEL | prefix | letters | District of Limburg-Weilburg | Hesse | yes | Reactivated former plate code (license plate liberalization), issued again since 2 January 2013. |
| WEM | prefix | letters | District of Wesermünde | Lower Saxony | no | Being phased out (no longer issued since 5 April 1978); administered by the Cuxhaven registration authority. |
| WEN | prefix | letters | City of Weiden in der Oberpfalz | Bavaria | yes | Currently assigned. |
| WER | prefix | letters | District of Augsburg / District of Dillingen an der Donau | Bavaria | yes | Derived from Wertingen. Reactivated former plate code (license plate liberalization), issued again since 10 July 2013. Used by several registration districts. |
| WES | prefix | letters | District of Wesel | North Rhine-Westphalia | yes | Currently assigned. |
| WF | prefix | letters | District of Wolfenbüttel | Lower Saxony | yes | Currently assigned. |
| WG | prefix | letters | District of Ravensburg | Baden-Württemberg | yes | Derived from Wangen. Reactivated former plate code (license plate liberalization), issued again since 22 July 2020. |
| WHV | prefix | letters | City of Wilhelmshaven | Lower Saxony | yes | Currently assigned. |
| WI | prefix | letters | City of Wiesbaden | Hesse | yes | Currently assigned. |
| WIL | prefix | letters | District of Bernkastel-Wittlich | Rhineland-Palatinate | yes | Currently assigned. |
| WIS | prefix | letters | District of Nordwestmecklenburg excluding the city of Wismar | Mecklenburg-Western Pomerania | yes | Reactivated former plate code (license plate liberalization), issued again since 2 April 2013. |
| WIT | prefix | letters | Ennepe-Ruhr-Kreis | North Rhine-Westphalia | yes | Derived from Witten. Reactivated former plate code (license plate liberalization), issued again since 14 November 2012. |
| WIZ | prefix | letters | Werra-Meißner-Kreis | Hesse | yes | Derived from Witzenhausen. Reactivated former plate code (license plate liberalization), issued again since 16 September 2013. |
| WK | prefix | letters | District of Ostprignitz-Ruppin | Brandenburg | yes | Derived from Wittstock. Reactivated former plate code (license plate liberalization), issued again since 18 March 2013. |
| WL | prefix | letters | District of Harburg | Lower Saxony | yes | Derived from Winsen (Luhe). |
| WLG | prefix | letters | District of Vorpommern-Greifswald excluding the city of Greifswald | Mecklenburg-Western Pomerania | yes | Derived from Wolgast. Reactivated former plate code (license plate liberalization), issued again since 14 March 2013. |
| WM | prefix | letters | District of Weilheim-Schongau | Bavaria | yes | Currently assigned. |
| WMS | prefix | letters | District of Börde | Saxony-Anhalt | yes | Derived from Wolmirstedt. Reactivated former plate code (license plate liberalization), issued again since 27 November 2012. |
| WN | prefix | letters | Rems-Murr-Kreis | Baden-Württemberg | yes | Derived from Waiblingen. |
| WND | prefix | letters | District of St. Wendel | Saarland | yes | Currently assigned. |
| WO | prefix | letters | City of Worms | Rhineland-Palatinate | yes | Currently assigned. |
| WOB | prefix | letters | City of Wolfsburg | Lower Saxony | yes | Currently assigned. |
| WOH | prefix | letters | District of Kassel | Hesse | yes | Derived from Wolfhagen. Reactivated former plate code (license plate liberalization), issued again since 2 January 2013. |
| WOL | prefix | letters | District of Freudenstadt / Ortenaukreis | Baden-Württemberg | yes | Derived from Wolfach. Reactivated former plate code (license plate liberalization), issued again since 31 March 2014. Used by several registration districts. |
| WOR | prefix | letters | District of Bad Tölz-Wolfratshausen / District of Munich / District of Starnberg | Bavaria | yes | Reactivated former plate code (license plate liberalization), issued again since 10 July 2013. Used by several registration districts. |
| WOS | prefix | letters | District of Freyung-Grafenau | Bavaria | yes | Derived from Wolfstein. Reactivated former plate code (license plate liberalization), issued again since 10 July 2013. |
| WR | prefix | letters | District of Harz | Saxony-Anhalt | yes | Derived from Wernigerode. Reactivated former plate code (license plate liberalization), issued again since 27 November 2012. |
| WRN | prefix | letters | District of Mecklenburgische Seenplatte excluding the city of Neubrandenburg | Mecklenburg-Western Pomerania | yes | Derived from Waren. Reactivated former plate code (license plate liberalization), issued again since 18 March 2013. |
| WS | prefix | letters | District of Mühldorf a.Inn / District of Rosenheim | Bavaria | yes | Derived from Wasserburg. Reactivated former plate code (license plate liberalization), issued again since 10 July 2013. Used by several registration districts. |
| WSF | prefix | letters | Burgenlandkreis | Saxony-Anhalt | yes | Derived from Weißenfels. Reactivated former plate code (license plate liberalization), issued again since 27 November 2012. |
| WST | prefix | letters | District of Ammerland | Lower Saxony | yes | Derived from Westerstede. |
| WSW | prefix | letters | District of Görlitz | Saxony | yes | Derived from Weißwasser. Reactivated former plate code (license plate liberalization), issued again since 9 November 2012. |
| WT | prefix | letters | District of Waldshut | Baden-Württemberg | yes | Currently assigned. |
| WTL | prefix | letters | District of Osnabrück | Lower Saxony | yes | Derived from Wittlage. Reactivated former plate code (license plate liberalization), issued again since 11 June 2018. |
| WTM | prefix | letters | District of Wittmund | Lower Saxony | yes | Currently assigned. |
| WÜ | prefix | letters | City of Würzburg / District of Würzburg | Bavaria | yes | Used by the city and the district. |
| WUG | prefix | letters | District of Weißenburg-Gunzenhausen | Bavaria | yes | Currently assigned. |
| WÜM | prefix | letters | District of Cham | Bavaria | yes | Derived from Waldmünchen. Reactivated former plate code (license plate liberalization), issued again since 10 July 2013. |
| WUN | prefix | letters | District of Wunsiedel im Fichtelgebirge | Bavaria | yes | Currently assigned. |
| WUR | prefix | letters | District of Leipzig | Saxony | yes | Derived from Wurzen. Reactivated former plate code (license plate liberalization), issued again since 9 November 2012. |
| WW | prefix | letters | Westerwaldkreis | Rhineland-Palatinate | yes | Currently assigned. |
| WZ | prefix | letters | Lahn-Dill-Kreis | Hesse | yes | Derived from Wetzlar. Reactivated former plate code (license plate liberalization), issued again since 1 July 2012. |
| WZL | prefix | letters | District of Börde | Saxony-Anhalt | yes | Derived from Wanzleben. Reactivated former plate code (license plate liberalization), issued again since 27 November 2012. |
| Z | prefix | letters | District of Zwickau | Saxony | yes | Currently assigned. |
| ZE | prefix | letters | District of Anhalt-Bitterfeld | Saxony-Anhalt | yes | Derived from Zerbst. Reactivated former plate code (license plate liberalization), issued again since 27 November 2012. |
| ZEL | prefix | letters | District of Cochem-Zell | Rhineland-Palatinate | yes | Reactivated former plate code (license plate liberalization), issued again since 15 November 2012. |
| ZI | prefix | letters | District of Görlitz | Saxony | yes | Derived from Zittau. Reactivated former plate code (license plate liberalization), issued again since 9 November 2012. |
| ZIG | prefix | letters | Schwalm-Eder-Kreis | Hesse | yes | Derived from Ziegenhain. Reactivated former plate code (license plate liberalization), issued again since 16 March 2015. |
| ZP | prefix | letters | Erzgebirgskreis | Saxony | yes | Derived from Zschopau. Reactivated former plate code (license plate liberalization), issued again since 9 November 2012. |
| ZR | prefix | letters | District of Greiz | Thuringia | yes | Derived from Zeulenroda. Reactivated former plate code (license plate liberalization), issued again since 29 November 2012. |
| ZS | prefix | letters | District of Teltow-Fläming | Brandenburg | yes | Derived from Zossen. Reactivated former plate code (license plate liberalization), issued again since 3 March 2025. |
| ZW | prefix | letters | City of Zweibrücken / District of Südwestpfalz | Rhineland-Palatinate | yes | Used by the city and the district. |
| ZZ | prefix | letters | Burgenlandkreis | Saxony-Anhalt | yes | Derived from Zeitz. Reactivated former plate code (license plate liberalization), issued again since 27 November 2012. |
