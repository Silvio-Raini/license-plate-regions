# Allemagne (DE)

- Continent: Europe
- Entrées: 769 (714 actifs, 55 inactifs)
- Données: [`DE.json`](../../data/countries/DE.json)
- Notes: [`DE.md`](../../notes/DE.md)
- Sources: [`DE.md`](../../sources/DE.md)

## Informations complémentaires

# Allemagne (DE)

## Système

- Le symbole distinctif (1 à 3 lettres, également avec Ä, Ö, Ü) se trouve à l'avant et indique la circonscription d'enregistrement (district ou ville indépendante).
- Depuis le 1er novembre 2012, une commune peut délivrer plusieurs caractères (libéralisation des plaques d'immatriculation, "anciennes plaques d'immatriculation"). Un caractère peut aussi appartenir à plusieurs quartiers.

## Statut des données

769 caractères : 714 actifs, 55 non actifs.

- Non actif : 52 caractères expirants ainsi que OVP, UER et WBG (définis selon KBA, mais pas de sortie).
- 28 caractères actifs expirent également dans un district antérieur (par exemple AM, C, L, HZ). C'est dans `notes`.

## Modélisation

- Un objet par caractère. Plusieurs districts sont séparés par des « / » dans `region_name`, et en BK il y a aussi deux pays dans `parent_region`.
- Les annulations antérieures d'une enseigne encore active aujourd'hui dans certains quartiers anciens (à l'exception de ceux mentionnés par la KBA) ne sont pas enregistrées.

## Cas particuliers

- SNH : de nouveau actif depuis le 1er octobre 2026 (expirant toujours dans la liste KBA à partir du 16 avril 2026).
- VIB : ajout du district de Mühldorf a.Inn (problème documenté depuis le 2 janvier 2019, absent de la liste KBA).
- MU (arrondissement de Munich, depuis le 19 janvier 2026) et MUC (Ville de Munich) sont de nouvelles abréviations.
- BU, SPR, NRÜ : Retour dans la région de Hanovre annoncé pour 2027, toujours `is_active: false`.

## Exclus

- Plaques d'immatriculation fédérales, étatiques, policières, militaires et diplomatiques (BD, BP, BW, BWL, BYL, BBL, HEL, LSA, LSN, MVL, NL, NRW, RPL, SAL, SH, THL, THW, X, Y, 0).
- ROH (Rotenburg à Hanovre) : entièrement échangé en 1995.
- Plaques d'immatriculation avant 1956 et plaques d'immatriculation de la RDA.
- "AG" : entrée vide dans une liste Wikipédia, sans preuve.

## Lacunes

- La dernière liste KBA (au 5 décembre 2026) n'était pas disponible. Le texte du numéro du 16 avril 2026 a été utilisé ; seule la section A a été comparée à la version du 5 décembre 2026 (identique).
- Les données de réintroduction et d'abrogation et les données « Dérivées de » proviennent uniquement de Wikipédia.

## Sources

# Sources DE (consulté le 30.12.2026)

## Officiel

- KBA, "Plaques d'immatriculation des véhicules à moteur et plaques d'immatriculation arrivant à expiration en Allemagne", au 16 avril 2026 : https://www.kba.de/SharedDocs/Downloads/DE/Presse/kfz_kennzeichenliste_faltblatt.pdf?__blob=publicationFile&v=24
- KBA, aperçu de A à Z, au 5 décembre 2026 (seule la section A disponible) : https://www.kba.de/DE/Service/Kennzeichen/kennzeichen_node.html
- Feuille fédérale, DT et LE (extrait de recherche) : https://www.bundesanzeiger.de/pub/publication/f3Kk9pI19sEw8ShV1dx/content/f3Kk9pI19sEw8ShV1dx/BAnz%20AT%2004.05.2026%20B3.pdf
- Arrondissement Rhin-Neckar, SNH : https://www.rhein-neckar-kreis.de/altkennzeichen-snh-ist-zurueck
- District de Munich, MU : https://www.landkreis-muenchen.de/artikel/start-fuer-mu-neues-kfz-kennzeichen-ab-januar/

## Wikipédia (fr)

- https://de.wikipedia.org/wiki/Liste_der_Kfz-Kennzeichen_in_Deutschland
- https://de.wikipedia.org/wiki/Liste_aller_Kfz-Kennzeichen_der_Bundesrepublik_Deutschland
- https://de.wikipedia.org/wiki/Liste_der_deutschen_Kfz-Kennzeichen,_die_nicht_mehr_ausgegeben_werden
- https://de.wikipedia.org/wiki/G%C3%BCltigkeitsbeginn_der_deutschen_Kfz-Kennzeichen
- https://de.wikipedia.org/wiki/Kennzeichenliberalisierung

## Presse

- VIB dans le quartier de Mühldorf : https://news.muehldorf-tv.de/Newsarchiv/news2019/201901/MT_G0119001.html
- BU, SPR, NRÜ : https://www.radio-hannover.de/hannover-news/springe-neustadt-burgdorf-gruenes-licht-fuer-altkennzeichen

## Codes

| Code | Position | Type | Région | Région parente | Actif | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| A | prefix | letters | Stadt Augsburg / Landkreis Augsburg | Bayern | oui | Utilisé par la ville et le district. |
| AA | prefix | letters | Ostalbkreis | Baden-Württemberg | oui | Dérivé de Aalen. |
| AB | prefix | letters | Stadt Aschaffenburg / Landkreis Aschaffenburg | Bayern | oui | Utilisé par la ville et le district. |
| ABG | prefix | letters | Landkreis Altenburger Land | Thüringen | oui | Actuellement émis. |
| ABI | prefix | letters | Landkreis Anhalt-Bitterfeld | Sachsen-Anhalt | oui | Actuellement émis. |
| AC | prefix | letters | Städteregion Aachen | Nordrhein-Westfalen | oui | Actuellement émis. |
| AE | prefix | letters | Vogtlandkreis | Sachsen | oui | Dérivé de Auerbach. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 09.11.2012. |
| AH | prefix | letters | Kreis Borken | Nordrhein-Westfalen | oui | Dérivé de Ahaus. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 01.02.2013. |
| AIB | prefix | letters | Landkreis München / Landkreis Rosenheim | Bayern | oui | Dérivé de Bad Aibling. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 10.07.2013. Utilisé par plusieurs districts d'immatriculation. |
| AIC | prefix | letters | Landkreis Aichach-Friedberg | Bayern | oui | Actuellement émis. |
| AK | prefix | letters | Landkreis Altenkirchen (Westerwald) | Rheinland-Pfalz | oui | Actuellement émis. |
| AL | prefix | letters | Landkreis Altena | Nordrhein-Westfalen | non | En extinction (n'est plus émis depuis le 01.01.1969) ; gestion : autorité d'immatriculation de l'arrondissement de la Marck. |
| ALF | prefix | letters | Landkreis Hildesheim | Niedersachsen | oui | Dérivé de Alfeld. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 15.11.2012. |
| ALS | prefix | letters | Landkreis Alsfeld | Hessen | non | En extinction (n'est plus émis depuis le 12.02.1979) ; gestion : autorité d'immatriculation de l'arrondissement du Vogelsberg. |
| ALZ | prefix | letters | Landkreis Aschaffenburg | Bayern | oui | Dérivé de Alzenau. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 11.07.2013. |
| AM | prefix | letters | Stadt Amberg | Bayern | oui | En extinction pour l'ancien arrondissement (gestion : autorité d'immatriculation Amberg-Sulzbach). |
| AN | prefix | letters | Stadt Ansbach / Landkreis Ansbach | Bayern | oui | Utilisé par la ville et le district. |
| ANA | prefix | letters | Erzgebirgskreis | Sachsen | oui | Dérivé de Annaberg. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 09.11.2012. |
| ANG | prefix | letters | Landkreis Uckermark | Brandenburg | oui | Dérivé de Angermünde. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 03.04.2014. |
| ANK | prefix | letters | Landkreis Vorpommern-Greifswald ohne die Stadt Greifswald | Mecklenburg-Vorpommern | oui | Dérivé de Anklam. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 14.03.2013. |
| AÖ | prefix | letters | Landkreis Altötting | Bayern | oui | Actuellement émis. |
| AP | prefix | letters | Landkreis Weimarer Land | Thüringen | oui | Dérivé de Apolda. |
| APD | prefix | letters | Landkreis Weimarer Land | Thüringen | oui | Dérivé de Apolda. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 29.11.2012. |
| AR | prefix | letters | Kreis Arnsberg | Nordrhein-Westfalen | non | En extinction (n'est plus émis depuis le 01.01.1975) ; gestion : autorité d'immatriculation de l'arrondissement du Haut-Sauerland. |
| ARN | prefix | letters | Ilm-Kreis | Thüringen | oui | Dérivé de Arnstadt. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 29.11.2012. |
| ART | prefix | letters | Kyffhäuserkreis | Thüringen | oui | Dérivé de Artern. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 29.11.2012. |
| AS | prefix | letters | Landkreis Amberg-Sulzbach | Bayern | oui | Actuellement émis. |
| ASD | prefix | letters | Landkreis Aschendorf-Hümmling | Niedersachsen | non | En extinction (n'est plus émis depuis le 05.04.1978) ; gestion : autorité d'immatriculation du Pays de l'Ems. |
| ASL | prefix | letters | Salzlandkreis | Sachsen-Anhalt | oui | Dérivé de Aschersleben. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 27.11.2012. |
| ASZ | prefix | letters | Erzgebirgskreis | Sachsen | oui | Dérivé de Aue, Schwarzenberg. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 09.11.2012. |
| AT | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | oui | Dérivé de Altentreptow. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 18.03.2013. |
| AU | prefix | letters | Erzgebirgskreis | Sachsen | oui | Dérivé de Aue. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 09.11.2012. |
| AUR | prefix | letters | Landkreis Aurich | Niedersachsen | oui | Actuellement émis. |
| AW | prefix | letters | Landkreis Ahrweiler | Rheinland-Pfalz | oui | Actuellement émis. |
| AZ | prefix | letters | Landkreis Alzey-Worms | Rheinland-Pfalz | oui | Actuellement émis. |
| AZE | prefix | letters | Landkreis Anhalt-Bitterfeld | Sachsen-Anhalt | oui | Dérivé de Anhalt-Zerbst. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 27.11.2012. |
| B | prefix | letters | Berlin | Berlin | oui | Actuellement émis. |
| BA | prefix | letters | Stadt Bamberg / Landkreis Bamberg | Bayern | oui | Utilisé par la ville et le district. |
| BAD | prefix | letters | Stadt Baden-Baden | Baden-Württemberg | oui | Actuellement émis. |
| BAR | prefix | letters | Landkreis Barnim | Brandenburg | oui | Actuellement émis. |
| BB | prefix | letters | Landkreis Böblingen | Baden-Württemberg | oui | Actuellement émis. |
| BBG | prefix | letters | Salzlandkreis | Sachsen-Anhalt | oui | Dérivé de Bernburg. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 27.11.2012. |
| BC | prefix | letters | Landkreis Biberach | Baden-Württemberg | oui | Actuellement émis. |
| BCH | prefix | letters | Neckar-Odenwald-Kreis | Baden-Württemberg | oui | Dérivé de Buchen. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 25.02.2013. |
| BE | prefix | letters | Kreis Warendorf | Nordrhein-Westfalen | oui | Dérivé de Beckum. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 22.04.2014. |
| BED | prefix | letters | Landkreis Mittelsachsen | Sachsen | oui | Dérivé de Brand-Erbisdorf. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 09.11.2012. |
| BEI | prefix | letters | Landkreis Beilngries | Bayern | non | En extinction (n'est plus émis depuis le 04.08.1974) ; gestion : autorité d'immatriculation d'Eichstätt. |
| BEL | prefix | letters | Landkreis Potsdam-Mittelmark | Brandenburg | oui | Dérivé de Bad Belzig. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 05.11.2025. |
| BER | prefix | letters | Landkreis Barnim | Brandenburg | oui | Dérivé de Bernau. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 19.03.2013. |
| BF | prefix | letters | Kreis Steinfurt | Nordrhein-Westfalen | oui | Dérivé de Burgsteinfurt. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 03.07.2013. |
| BGD | prefix | letters | Landkreis Berchtesgadener Land | Bayern | oui | Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 15.09.2016. |
| BGL | prefix | letters | Landkreis Berchtesgadener Land | Bayern | oui | Actuellement émis. |
| BH | prefix | letters | Ortenaukreis / Landkreis Rastatt | Baden-Württemberg | oui | Dérivé de Bühl. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 09.12.2013. Utilisé par plusieurs districts d'immatriculation. |
| BI | prefix | letters | Stadt Bielefeld | Nordrhein-Westfalen | oui | Actuellement émis. |
| BID | prefix | letters | Landkreis Marburg-Biedenkopf | Hessen | oui | Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 02.01.2013. |
| BIN | prefix | letters | Landkreis Mainz-Bingen | Rheinland-Pfalz | oui | Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 15.11.2012. |
| BIR | prefix | letters | Landkreis Birkenfeld | Rheinland-Pfalz | oui | Actuellement émis. |
| BIT | prefix | letters | Eifelkreis Bitburg-Prüm | Rheinland-Pfalz | oui | Actuellement émis. |
| BIW | prefix | letters | Landkreis Bautzen | Sachsen | oui | Dérivé de Bischofswerda. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 09.11.2012. |
| BK | prefix | letters | Rems-Murr-Kreis / Landkreis Schwäbisch Hall / Landkreis Börde | Baden-Württemberg / Sachsen-Anhalt | oui | Depuis le 01.10.2007, code de l'arrondissement de Börde ; en tant qu'ancien code de Backnang, de nouveau dans l'arrondissement de Rems-Murr depuis le 02.12.2013 et aussi dans l'arrondissement de Schwäbisch Hall depuis le 01.09.2018. |
| BKS | prefix | letters | Landkreis Bernkastel-Wittlich | Rheinland-Pfalz | oui | Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 26.11.2012. |
| BL | prefix | letters | Zollernalbkreis | Baden-Württemberg | oui | Dérivé de Balingen. |
| BLB | prefix | letters | Kreis Siegen-Wittgenstein | Nordrhein-Westfalen | oui | Dérivé de Bad Berleburg. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 13.11.2012. |
| BLK | prefix | letters | Burgenlandkreis | Sachsen-Anhalt | oui | Actuellement émis. |
| BM | prefix | letters | Rhein-Erft-Kreis | Nordrhein-Westfalen | oui | Dérivé de Bergheim. |
| BN | prefix | letters | Stadt Bonn | Nordrhein-Westfalen | oui | Actuellement émis. |
| BNA | prefix | letters | Landkreis Leipzig | Sachsen | oui | Dérivé de Borna. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 09.11.2012. |
| BO | prefix | letters | Stadt Bochum | Nordrhein-Westfalen | oui | Actuellement émis. |
| BÖ | prefix | letters | Landkreis Börde | Sachsen-Anhalt | oui | Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 27.11.2012. |
| BOG | prefix | letters | Landkreis Straubing-Bogen | Bayern | oui | Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 02.07.2018. |
| BOH | prefix | letters | Kreis Borken | Nordrhein-Westfalen | oui | Dérivé de Bocholt. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 01.02.2013. |
| BOR | prefix | letters | Kreis Borken | Nordrhein-Westfalen | oui | Actuellement émis. |
| BOT | prefix | letters | Stadt Bottrop | Nordrhein-Westfalen | oui | Actuellement émis. |
| BR | prefix | letters | Landkreis Karlsruhe | Baden-Württemberg | oui | Dérivé de Bruchsal. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 03.02.2025. |
| BRA | prefix | letters | Landkreis Wesermarsch | Niedersachsen | oui | Dérivé de Brake. |
| BRB | prefix | letters | Stadt Brandenburg an der Havel | Brandenburg | oui | En extinction pour l'ancien arrondissement (gestion : autorité d'immatriculation Potsdam-Mittelmark). |
| BRG | prefix | letters | Landkreis Jerichower Land | Sachsen-Anhalt | oui | Dérivé de Burg. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 27.11.2012. |
| BRI | prefix | letters | Kreis Brilon | Nordrhein-Westfalen | non | En extinction (n'est plus émis depuis le 01.01.1975) ; gestion : autorité d'immatriculation de l'arrondissement du Haut-Sauerland. |
| BRK | prefix | letters | Landkreis Bad Kissingen | Bayern | oui | Dérivé de Bad Brückenau. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 10.07.2013. |
| BRL | prefix | letters | Landkreis Goslar | Niedersachsen | oui | Dérivé de Braunlage. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 15.11.2012. |
| BRV | prefix | letters | Landkreis Rotenburg (Wümme) | Niedersachsen | oui | Dérivé de Bremervörde. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 15.11.2012. |
| BS | prefix | letters | Stadt Braunschweig | Niedersachsen | oui | Actuellement émis. |
| BSB | prefix | letters | Landkreis Osnabrück | Niedersachsen | oui | Dérivé de Bersenbrück. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 11.06.2018. |
| BSK | prefix | letters | Landkreis Oder-Spree | Brandenburg | oui | Dérivé de Beeskow. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 01.09.2017. |
| BT | prefix | letters | Stadt Bayreuth / Landkreis Bayreuth | Bayern | oui | Utilisé par la ville et le district. |
| BTF | prefix | letters | Landkreis Anhalt-Bitterfeld | Sachsen-Anhalt | oui | Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 27.11.2012. |
| BU | prefix | letters | Landkreis Burgdorf | Niedersachsen | non | En extinction (n'est plus émis depuis le 01.03.1974) ; gestion : autorité d'immatriculation Region Hannover. Réintroduction annoncée dans la région de Hanovre (probablement en 2027), pas encore émis. |
| BÜD | prefix | letters | Wetteraukreis | Hessen | oui | Dérivé de Büdingen. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 02.01.2013. |
| BUL | prefix | letters | Landkreis Amberg-Sulzbach / Landkreis Schwandorf | Bayern | oui | Dérivé de Burglengenfeld. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 10.07.2013. Utilisé par plusieurs districts d'immatriculation. |
| BÜR | prefix | letters | Kreis Paderborn | Nordrhein-Westfalen | oui | Dérivé de Büren. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 24.11.2014. |
| BÜS | prefix | letters | Gemeinde Büsingen am Hochrhein | Baden-Württemberg | oui | Uniquement la commune de Büsingen am Hochrhein (enclave allemande en Suisse). |
| BÜZ | prefix | letters | Landkreis Rostock | Mecklenburg-Vorpommern | oui | Dérivé de Bützow. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 18.03.2013. |
| BZ | prefix | letters | Landkreis Bautzen | Sachsen | oui | Actuellement émis. |
| BZA | prefix | letters | Landkreis Bergzabern | Rheinland-Pfalz | non | En extinction (n'est plus émis depuis le 07.06.1969) ; gestion : autorité d'immatriculation Südliche Weinstraße. |
| C | prefix | letters | Stadt Chemnitz | Sachsen | oui | En extinction pour l'ancien arrondissement (gestion : autorité d'immatriculation Zwickau). |
| CA | prefix | letters | Landkreis Oberspreewald-Lausitz | Brandenburg | oui | Dérivé de Calau. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 15.03.2013. |
| CAS | prefix | letters | Kreis Recklinghausen | Nordrhein-Westfalen | oui | Dérivé de Castrop. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 13.11.2012. |
| CB | prefix | letters | Stadt Cottbus | Brandenburg | oui | En extinction pour l'ancien arrondissement (gestion : autorité d'immatriculation Spree-Neiße). |
| CE | prefix | letters | Landkreis Celle | Niedersachsen | oui | Actuellement émis. |
| CHA | prefix | letters | Landkreis Cham | Bayern | oui | Actuellement émis. |
| CLP | prefix | letters | Landkreis Cloppenburg | Niedersachsen | oui | Actuellement émis. |
| CLZ | prefix | letters | Landkreis Goslar | Niedersachsen | oui | Dérivé de Clausthal-Zellerfeld. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 15.11.2012. |
| CO | prefix | letters | Stadt Coburg / Landkreis Coburg | Bayern | oui | Utilisé par la ville et l'arrondissement. Émission par le syndicat intercommunal Zweckverband Zulassungsstelle Coburg. |
| COC | prefix | letters | Landkreis Cochem-Zell | Rheinland-Pfalz | oui | Actuellement émis. |
| COE | prefix | letters | Kreis Coesfeld | Nordrhein-Westfalen | oui | Actuellement émis. |
| CR | prefix | letters | Landkreis Schwäbisch Hall | Baden-Württemberg | oui | Dérivé de Crailsheim. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 28.03.2014. |
| CUX | prefix | letters | Landkreis Cuxhaven | Niedersachsen | oui | Actuellement émis. |
| CW | prefix | letters | Landkreis Calw | Baden-Württemberg | oui | Actuellement émis. |
| D | prefix | letters | Stadt Düsseldorf | Nordrhein-Westfalen | oui | Actuellement émis. |
| DA | prefix | letters | Stadt Darmstadt / Landkreis Darmstadt-Dieburg | Hessen | oui | Utilisé par la ville et le district. |
| DAH | prefix | letters | Landkreis Dachau | Bayern | oui | Actuellement émis. |
| DAN | prefix | letters | Landkreis Lüchow-Dannenberg | Niedersachsen | oui | Actuellement émis. |
| DAU | prefix | letters | Landkreis Vulkaneifel | Rheinland-Pfalz | oui | Dérivé de Daun. |
| DBR | prefix | letters | Landkreis Rostock | Mecklenburg-Vorpommern | oui | Dérivé de Doberan. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 18.03.2013. |
| DD | prefix | letters | Stadt Dresden | Sachsen | oui | Également utilisé par la police de Saxe. |
| DE | prefix | letters | Stadt Dessau-Roßlau | Sachsen-Anhalt | oui | Actuellement émis. |
| DEG | prefix | letters | Landkreis Deggendorf | Bayern | oui | Actuellement émis. |
| DEL | prefix | letters | Stadt Delmenhorst | Niedersachsen | oui | Actuellement émis. |
| DGF | prefix | letters | Landkreis Dingolfing-Landau | Bayern | oui | Actuellement émis. |
| DH | prefix | letters | Landkreis Diepholz | Niedersachsen | oui | Actuellement émis. |
| DI | prefix | letters | Landkreis Darmstadt-Dieburg | Hessen | oui | Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 02.01.2013. |
| DIL | prefix | letters | Lahn-Dill-Kreis | Hessen | oui | Dérivé de Dillenburg. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 02.05.2014. |
| DIN | prefix | letters | Kreis Wesel | Nordrhein-Westfalen | oui | Dérivé de Dinslaken. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 03.12.2012. |
| DIZ | prefix | letters | Rhein-Lahn-Kreis | Rheinland-Pfalz | oui | Dérivé de Diez. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 08.07.2013. |
| DKB | prefix | letters | Landkreis Ansbach | Bayern | oui | Dérivé de Dinkelsbühl. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 10.07.2013. |
| DL | prefix | letters | Landkreis Mittelsachsen | Sachsen | oui | Dérivé de Döbeln. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 09.11.2012. |
| DLG | prefix | letters | Landkreis Dillingen an der Donau | Bayern | oui | Actuellement émis. |
| DM | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | oui | Dérivé de Demmin. Peut être choisi depuis le 22.07.2013 dans le cadre de la libéralisation des plaques. |
| DN | prefix | letters | Kreis Düren | Nordrhein-Westfalen | oui | Actuellement émis. |
| DO | prefix | letters | Stadt Dortmund | Nordrhein-Westfalen | oui | Actuellement émis. |
| DON | prefix | letters | Landkreis Donau-Ries | Bayern | oui | Dérivé de Donauwörth. |
| DS | prefix | letters | Schwarzwald-Baar-Kreis | Baden-Württemberg | oui | Dérivé de Donaueschingen. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 16.09.2024. |
| DT | prefix | letters | Kreis Lippe | Nordrhein-Westfalen | oui | Dérivé de Detmold. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 25.04.2026. |
| DU | prefix | letters | Stadt Duisburg | Nordrhein-Westfalen | oui | Actuellement émis. |
| DUD | prefix | letters | Landkreis Göttingen ohne die Stadt Göttingen | Niedersachsen | oui | Dérivé de Duderstadt. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 15.11.2012. |
| DÜW | prefix | letters | Landkreis Bad Dürkheim | Rheinland-Pfalz | oui | Actuellement émis. |
| DW | prefix | letters | Landkreis Sächsische Schweiz-Osterzgebirge | Sachsen | oui | Dérivé de Dippoldiswalde. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 12.11.2012. |
| DZ | prefix | letters | Landkreis Nordsachsen | Sachsen | oui | Dérivé de Delitzsch. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 09.11.2012. |
| E | prefix | letters | Stadt Essen | Nordrhein-Westfalen | oui | Actuellement émis. |
| EA | prefix | letters | Wartburgkreis | Thüringen | oui | Dérivé de Eisenach. Peut être choisi depuis le 01.07.2021 dans le cadre de la libéralisation des immatriculations. |
| EB | prefix | letters | Landkreis Nordsachsen | Sachsen | oui | Dérivé de Eilenburg. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 09.11.2012. |
| EBE | prefix | letters | Landkreis Ebersberg | Bayern | oui | Actuellement émis. |
| EBN | prefix | letters | Landkreis Haßberge | Bayern | oui | Dérivé de Ebern. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 01.04.2014. |
| EBS | prefix | letters | Landkreis Bayreuth / Landkreis Forchheim / Landkreis Kulmbach | Bayern | oui | Dérivé de Ebermannstadt. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 10.07.2013. Utilisé par plusieurs districts d'immatriculation. |
| ECK | prefix | letters | Kreis Rendsburg-Eckernförde | Schleswig-Holstein | oui | Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 15.11.2012. |
| ED | prefix | letters | Landkreis Erding | Bayern | oui | Actuellement émis. |
| EE | prefix | letters | Landkreis Elbe-Elster | Brandenburg | oui | Actuellement émis. |
| EF | prefix | letters | Stadt Erfurt | Thüringen | oui | En extinction pour l'ancien arrondissement (gestion : autorité d'immatriculation Sömmerda). |
| EG | prefix | letters | Landkreis Rottal-Inn | Bayern | oui | Dérivé de Eggenfelden. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 10.07.2013. |
| EH | prefix | letters | Landkreis Oder-Spree | Brandenburg | oui | Dérivé de Eisenhüttenstadt. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 01.09.2017. |
| EHI | prefix | letters | Landkreis Ehingen | Baden-Württemberg | non | En extinction (n'est plus émis depuis le 01.01.1973) ; gestion : autorité d'immatriculation Alb-Donau-Kreis. |
| EI | prefix | letters | Landkreis Eichstätt | Bayern | oui | Actuellement émis. |
| EIC | prefix | letters | Landkreis Eichsfeld | Thüringen | oui | Actuellement émis. |
| EIH | prefix | letters | Stadt Eichstätt / Landkreis Eichstätt | Bayern | non | En extinction (n'est plus émis depuis le 12.02.1979) ; gestion : autorité d'immatriculation d'Eichstätt. |
| EIL | prefix | letters | Landkreis Mansfeld-Südharz | Sachsen-Anhalt | oui | Dérivé de Eisleben. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 27.11.2012. |
| EIN | prefix | letters | Landkreis Northeim | Niedersachsen | oui | Dérivé de Einbeck. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 15.11.2012. |
| EIS | prefix | letters | Saale-Holzland-Kreis | Thüringen | oui | Dérivé de Eisenberg. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 29.11.2012. |
| EL | prefix | letters | Landkreis Emsland | Niedersachsen | oui | Actuellement émis. |
| EM | prefix | letters | Landkreis Emmendingen | Baden-Württemberg | oui | Actuellement émis. |
| EMD | prefix | letters | Stadt Emden | Niedersachsen | oui | Actuellement émis. |
| EMS | prefix | letters | Rhein-Lahn-Kreis | Rheinland-Pfalz | oui | Dérivé de Bad Ems. |
| EN | prefix | letters | Ennepe-Ruhr-Kreis | Nordrhein-Westfalen | oui | Actuellement émis. |
| ER | prefix | letters | Stadt Erlangen | Bayern | oui | En extinction pour l'ancien arrondissement (gestion : autorité d'immatriculation Erlangen-Höchstadt). |
| ERB | prefix | letters | Odenwaldkreis | Hessen | oui | Dérivé de Erbach. |
| ERH | prefix | letters | Landkreis Erlangen-Höchstadt | Bayern | oui | Actuellement émis. |
| ERK | prefix | letters | Kreis Heinsberg | Nordrhein-Westfalen | oui | Dérivé de Erkelenz. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 02.09.2013. |
| ERZ | prefix | letters | Erzgebirgskreis | Sachsen | oui | Dérivé de Erzgebirge. |
| ES | prefix | letters | Landkreis Esslingen | Baden-Württemberg | oui | Actuellement émis. |
| ESA | prefix | letters | Landkreis Eisenach | Thüringen | non | En extinction (n'est plus émis depuis le 01.02.1995) ; gestion : autorité d'immatriculation de l'arrondissement de la Wartburg. |
| ESB | prefix | letters | Landkreis Amberg-Sulzbach / Landkreis Bayreuth / Landkreis Neustadt an der Waldnaab / Landkreis Nürnberger Land | Bayern | oui | Dérivé de Eschenbach. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 10.07.2013. Utilisé par plusieurs districts d'immatriculation. |
| ESW | prefix | letters | Werra-Meißner-Kreis | Hessen | oui | Dérivé de Eschwege. |
| EU | prefix | letters | Kreis Euskirchen | Nordrhein-Westfalen | oui | Actuellement émis. |
| EUT | prefix | letters | Kreis Eutin | Schleswig-Holstein | non | En extinction (n'est plus émis depuis le 26.04.1970) ; gestion : autorité d'immatriculation du Holstein-de-l'Est. |
| EW | prefix | letters | Landkreis Barnim | Brandenburg | oui | Dérivé de Eberswalde. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 19.03.2013. |
| F | prefix | letters | Stadt Frankfurt am Main | Hessen | oui | Actuellement émis. |
| FAL | prefix | letters | Landkreis Fallingbostel / Landkreis Soltau-Fallingbostel | Niedersachsen | non | En extinction (n'est plus émis depuis le 15.01.1981) ; gestion : autorité d'immatriculation de l'arrondissement Heidekreis. |
| FB | prefix | letters | Wetteraukreis | Hessen | oui | Dérivé de Friedberg. |
| FD | prefix | letters | Landkreis Fulda | Hessen | oui | Actuellement émis. |
| FDB | prefix | letters | Landkreis Aichach-Friedberg | Bayern | oui | Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 11.07.2013. |
| FDS | prefix | letters | Landkreis Freudenstadt | Baden-Württemberg | oui | Actuellement émis. |
| FEU | prefix | letters | Landkreis Ansbach | Bayern | oui | Dérivé de Feuchtwangen. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 10.07.2013. |
| FF | prefix | letters | Stadt Frankfurt (Oder) | Brandenburg | oui | Actuellement émis. |
| FFB | prefix | letters | Landkreis Fürstenfeldbruck | Bayern | oui | Actuellement émis. |
| FG | prefix | letters | Landkreis Mittelsachsen | Sachsen | oui | Dérivé de Freiberg. |
| FH | prefix | letters | Main-Taunus-Kreis | Hessen | non | En extinction (n'est plus émis depuis le 15.01.1980) ; gestion : autorité d'immatriculation Main-Taunus-Kreis. |
| FI | prefix | letters | Landkreis Elbe-Elster | Brandenburg | oui | Dérivé de Finsterwalde. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 02.04.2013. |
| FKB | prefix | letters | Landkreis Waldeck-Frankenberg | Hessen | oui | Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 04.11.2013. |
| FL | prefix | letters | Stadt Flensburg | Schleswig-Holstein | oui | Actuellement émis. |
| FLÖ | prefix | letters | Landkreis Mittelsachsen | Sachsen | oui | Dérivé de Flöha. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 09.11.2012. |
| FN | prefix | letters | Bodenseekreis | Baden-Württemberg | oui | Dérivé de Friedrichshafen. |
| FO | prefix | letters | Landkreis Forchheim | Bayern | oui | Actuellement émis. |
| FOR | prefix | letters | Landkreis Spree-Neiße | Brandenburg | oui | Dérivé de Forst. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 19.03.2013. |
| FR | prefix | letters | Stadt Freiburg im Breisgau / Landkreis Breisgau-Hochschwarzwald | Baden-Württemberg | oui | Utilisé par la ville et le district. |
| FRG | prefix | letters | Landkreis Freyung-Grafenau | Bayern | oui | Actuellement émis. |
| FRI | prefix | letters | Landkreis Friesland | Niedersachsen | oui | Actuellement émis. |
| FRW | prefix | letters | Landkreis Märkisch-Oderland | Brandenburg | oui | Dérivé de Bad Freienwalde. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 18.03.2013. |
| FS | prefix | letters | Landkreis Freising | Bayern | oui | Actuellement émis. |
| FT | prefix | letters | Stadt Frankenthal (Pfalz) | Rheinland-Pfalz | oui | En extinction pour l'ancien arrondissement (gestion : autorités d'immatriculation de Bad Dürkheim et de l'arrondissement de Rhin-Palatinat). |
| FTL | prefix | letters | Landkreis Sächsische Schweiz-Osterzgebirge | Sachsen | oui | Dérivé de Freital. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 12.11.2012. |
| FÜ | prefix | letters | Stadt Fürth / Landkreis Fürth | Bayern | oui | Utilisé par la ville et le district. |
| FÜS | prefix | letters | Landkreis Ostallgäu | Bayern | oui | Dérivé de Füssen. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 10.07.2013. |
| FW | prefix | letters | Landkreis Oder-Spree | Brandenburg | oui | Dérivé de Fürstenwalde. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 01.09.2017. |
| FZ | prefix | letters | Schwalm-Eder-Kreis | Hessen | oui | Dérivé de Fritzlar. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 16.03.2015. |
| G | prefix | letters | Stadt Gera | Thüringen | oui | En extinction pour l'ancien arrondissement (gestion : autorité d'immatriculation Greiz). |
| GA | prefix | letters | Altmarkkreis Salzwedel | Sachsen-Anhalt | oui | Dérivé de Gardelegen. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 27.11.2012. |
| GAN | prefix | letters | Landkreis Northeim | Niedersachsen | oui | Dérivé de Gandersheim. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 15.11.2012. |
| GAP | prefix | letters | Landkreis Garmisch-Partenkirchen | Bayern | oui | Actuellement émis. |
| GC | prefix | letters | Landkreis Zwickau | Sachsen | oui | Dérivé de Glauchau. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 09.11.2012. |
| GD | prefix | letters | Ostalbkreis | Baden-Württemberg | oui | Dérivé de Gmünd. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 25.02.2013. |
| GDB | prefix | letters | Landkreis Nordwestmecklenburg ohne die Stadt Wismar | Mecklenburg-Vorpommern | oui | Dérivé de Gadebusch. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 02.04.2013. |
| GE | prefix | letters | Stadt Gelsenkirchen | Nordrhein-Westfalen | oui | Actuellement émis. |
| GEL | prefix | letters | Kreis Kleve | Nordrhein-Westfalen | oui | Dérivé de Geldern. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 10.06.2014. |
| GEM | prefix | letters | Landkreis Gemünden am Main | Bayern | non | En extinction (n'est plus émis depuis le 04.08.1974) ; gestion : autorité d'immatriculation de Main-Spessart. |
| GEO | prefix | letters | Landkreis Haßberge / Landkreis Schweinfurt | Bayern | oui | Dérivé de Gerolzhofen. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 10.07.2013. Utilisé par plusieurs districts d'immatriculation. |
| GER | prefix | letters | Landkreis Germersheim | Rheinland-Pfalz | oui | Actuellement émis. |
| GF | prefix | letters | Landkreis Gifhorn | Niedersachsen | oui | Actuellement émis. |
| GG | prefix | letters | Kreis Groß-Gerau | Hessen | oui | Actuellement émis. |
| GHA | prefix | letters | Landkreis Leipzig | Sachsen | oui | Dérivé de Geithain. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 09.11.2012. |
| GHC | prefix | letters | Landkreis Wittenberg | Sachsen-Anhalt | oui | Dérivé de Gräfenhainichen. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 27.11.2012. |
| GI | prefix | letters | Landkreis Gießen | Hessen | oui | Actuellement émis. |
| GK | prefix | letters | Kreis Heinsberg | Nordrhein-Westfalen | oui | Dérivé de Geilenkirchen. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 02.09.2013. |
| GL | prefix | letters | Rheinisch-Bergischer Kreis | Nordrhein-Westfalen | oui | Dérivé de Gladbach. |
| GLA | prefix | letters | Kreis Recklinghausen | Nordrhein-Westfalen | oui | Dérivé de Gladbeck. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 13.11.2012. |
| GM | prefix | letters | Oberbergischer Kreis | Nordrhein-Westfalen | oui | Dérivé de Gummersbach. |
| GMN | prefix | letters | Landkreis Vorpommern-Rügen ohne die Stadt Stralsund | Mecklenburg-Vorpommern | oui | Dérivé de Grimmen. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 15.03.2013. |
| GN | prefix | letters | Main-Kinzig-Kreis | Hessen | oui | Dérivé de Gelnhausen. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 02.01.2013. |
| GNT | prefix | letters | Landkreis Jerichower Land | Sachsen-Anhalt | oui | Dérivé de Genthin. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 27.11.2012. |
| GÖ | prefix | letters | Landkreis Göttingen | Niedersachsen | oui | Valable pour la ville et l'arrondissement de Göttingen. |
| GOA | prefix | letters | Rhein-Hunsrück-Kreis | Rheinland-Pfalz | oui | Dérivé de Sankt Goar. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 15.11.2012. |
| GOH | prefix | letters | Rhein-Lahn-Kreis | Rheinland-Pfalz | oui | Dérivé de Sankt Goarshausen. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 08.07.2013. |
| GP | prefix | letters | Landkreis Göppingen | Baden-Württemberg | oui | Actuellement émis. |
| GR | prefix | letters | Landkreis Görlitz | Sachsen | oui | Actuellement émis. |
| GRA | prefix | letters | Landkreis Freyung-Grafenau | Bayern | oui | Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 10.07.2013. |
| GRH | prefix | letters | Landkreis Meißen | Sachsen | oui | Dérivé de Großenhain. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 09.11.2012. |
| GRI | prefix | letters | Landkreis Rottal-Inn | Bayern | oui | Dérivé de Griesbach. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 10.07.2013. |
| GRM | prefix | letters | Landkreis Leipzig | Sachsen | oui | Dérivé de Grimma. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 09.11.2012. |
| GRS | prefix | letters | Landkreis Gransee | Brandenburg | non | En extinction (n'est plus émis depuis le 01.01.1994) ; gestion : autorité d'immatriculation Oberhavel. |
| GRZ | prefix | letters | Landkreis Greiz | Thüringen | oui | Actuellement émis. |
| GS | prefix | letters | Landkreis Goslar | Niedersachsen | oui | Actuellement émis. |
| GT | prefix | letters | Kreis Gütersloh | Nordrhein-Westfalen | oui | Actuellement émis. |
| GTH | prefix | letters | Landkreis Gotha | Thüringen | oui | Actuellement émis. |
| GÜ | prefix | letters | Landkreis Rostock | Mecklenburg-Vorpommern | oui | Dérivé de Güstrow. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 18.03.2013. |
| GUB | prefix | letters | Landkreis Spree-Neiße | Brandenburg | oui | Dérivé de Guben. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 19.03.2013. |
| GUN | prefix | letters | Landkreis Weißenburg-Gunzenhausen | Bayern | oui | Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 10.07.2013. |
| GV | prefix | letters | Rhein-Kreis Neuss | Nordrhein-Westfalen | oui | Dérivé de Grevenbroich. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 19.08.2015. |
| GVM | prefix | letters | Landkreis Nordwestmecklenburg ohne die Stadt Wismar | Mecklenburg-Vorpommern | oui | Dérivé de Grevesmühlen. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 02.04.2013. |
| GW | prefix | letters | Landkreis Vorpommern-Greifswald ohne die Stadt Greifswald | Mecklenburg-Vorpommern | oui | Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 14.03.2013. |
| GZ | prefix | letters | Landkreis Günzburg | Bayern | oui | Actuellement émis. |
| H | prefix | letters | Region Hannover | Niedersachsen | oui | Actuellement émis. |
| HA | prefix | letters | Stadt Hagen | Nordrhein-Westfalen | oui | Actuellement émis. |
| HAB | prefix | letters | Landkreis Bad Kissingen | Bayern | oui | Dérivé de Hammelburg. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 10.07.2013. |
| HAL | prefix | letters | Stadt Halle (Saale) | Sachsen-Anhalt | oui | Actuellement émis. |
| HAM | prefix | letters | Stadt Hamm | Nordrhein-Westfalen | oui | Actuellement émis. |
| HAS | prefix | letters | Landkreis Haßberge | Bayern | oui | Dérivé de Haßfurt. |
| HB | prefix | letters | Stadt Bremen / Stadt Bremerhaven | Bremen | oui | Dérivé de Hansestadt Bremen. Utilisé par plusieurs districts d'immatriculation. Bremerhaven utilise sa propre plage de numéros. |
| HBN | prefix | letters | Landkreis Hildburghausen | Thüringen | oui | Actuellement émis. |
| HBS | prefix | letters | Landkreis Harz | Sachsen-Anhalt | oui | Dérivé de Halberstadt. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 27.11.2012. |
| HC | prefix | letters | Landkreis Mittelsachsen | Sachsen | oui | Dérivé de Hainichen. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 09.11.2012. |
| HCH | prefix | letters | Landkreis Freudenstadt / Zollernalbkreis | Baden-Württemberg | oui | Dérivé de Hechingen. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 25.02.2013. Utilisé par plusieurs districts d'immatriculation. |
| HD | prefix | letters | Stadt Heidelberg / Rhein-Neckar-Kreis | Baden-Württemberg | oui | Utilisé par la ville et le district. |
| HDH | prefix | letters | Landkreis Heidenheim | Baden-Württemberg | oui | Actuellement émis. |
| HDL | prefix | letters | Landkreis Börde | Sachsen-Anhalt | oui | Dérivé de Haldensleben. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 27.11.2012. |
| HE | prefix | letters | Landkreis Helmstedt | Niedersachsen | oui | Actuellement émis. |
| HEB | prefix | letters | Landkreis Nürnberger Land | Bayern | oui | Dérivé de Hersbruck. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 15.07.2013. |
| HEF | prefix | letters | Landkreis Hersfeld-Rotenburg | Hessen | oui | Actuellement émis. |
| HEI | prefix | letters | Kreis Dithmarschen | Schleswig-Holstein | oui | Dérivé de Heide. |
| HER | prefix | letters | Stadt Herne | Nordrhein-Westfalen | oui | Actuellement émis. |
| HET | prefix | letters | Landkreis Mansfeld-Südharz | Sachsen-Anhalt | oui | Dérivé de Hettstedt. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 27.11.2012. |
| HF | prefix | letters | Kreis Herford | Nordrhein-Westfalen | oui | Actuellement émis. |
| HG | prefix | letters | Hochtaunuskreis | Hessen | oui | Dérivé de Bad Homburg. |
| HGN | prefix | letters | Landkreis Ludwigslust-Parchim | Mecklenburg-Vorpommern | oui | Dérivé de Hagenow. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 01.08.2013. |
| HGW | prefix | letters | Stadt Greifswald | Mecklenburg-Vorpommern | oui | Dérivé de Hansestadt Greifswald. |
| HH | prefix | letters | Freie und Hansestadt Hamburg | Hamburg | oui | Actuellement émis. |
| HHM | prefix | letters | Burgenlandkreis | Sachsen-Anhalt | oui | Dérivé de Hohenmölsen. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 27.11.2012. |
| HI | prefix | letters | Landkreis Hildesheim | Niedersachsen | oui | Actuellement émis. |
| HIG | prefix | letters | Landkreis Eichsfeld | Thüringen | oui | Dérivé de Heiligenstadt. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 29.11.2012. |
| HIP | prefix | letters | Landkreis Roth | Bayern | oui | Dérivé de Hilpoltstein. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 11.07.2013. |
| HK | prefix | letters | Landkreis Heidekreis | Niedersachsen | oui | Actuellement émis. |
| HL | prefix | letters | Stadt Lübeck | Schleswig-Holstein | oui | Dérivé de Hansestadt Lübeck. |
| HM | prefix | letters | Landkreis Hameln-Pyrmont | Niedersachsen | oui | Actuellement émis. |
| HMÜ | prefix | letters | Landkreis Göttingen ohne die Stadt Göttingen | Niedersachsen | oui | Dérivé de Hann. Münden. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 15.11.2012. |
| HN | prefix | letters | Stadt Heilbronn / Landkreis Heilbronn | Baden-Württemberg | oui | Utilisé par la ville et le district. |
| HO | prefix | letters | Stadt Hof / Landkreis Hof | Bayern | oui | Utilisé par la ville et le district. |
| HOG | prefix | letters | Landkreis Kassel | Hessen | oui | Dérivé de Hofgeismar. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 02.01.2013. |
| HOH | prefix | letters | Landkreis Haßberge | Bayern | oui | Dérivé de Hofheim. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 01.04.2014. |
| HOL | prefix | letters | Landkreis Holzminden | Niedersachsen | oui | Actuellement émis. |
| HOM | prefix | letters | Saarpfalz-Kreis ohne die Stadt St. Ingbert | Saarland | oui | Dérivé de Homburg. |
| HOR | prefix | letters | Landkreis Freudenstadt | Baden-Württemberg | oui | Dérivé de Horb. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 02.12.2013. |
| HÖS | prefix | letters | Landkreis Erlangen-Höchstadt | Bayern | oui | Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 02.02.2015. |
| HOT | prefix | letters | Landkreis Zwickau | Sachsen | oui | Dérivé de Hohenstein. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 09.11.2012. |
| HP | prefix | letters | Landkreis Bergstraße | Hessen | oui | Dérivé de Heppenheim. |
| HR | prefix | letters | Schwalm-Eder-Kreis | Hessen | oui | Dérivé de Homberg. |
| HRO | prefix | letters | Stadt Rostock | Mecklenburg-Vorpommern | oui | Dérivé de Hansestadt Rostock. |
| HS | prefix | letters | Kreis Heinsberg | Nordrhein-Westfalen | oui | Actuellement émis. |
| HSK | prefix | letters | Hochsauerlandkreis | Nordrhein-Westfalen | oui | Actuellement émis. |
| HST | prefix | letters | Stadt Stralsund | Mecklenburg-Vorpommern | oui | Dérivé de Hansestadt Stralsund. En extinction pour l'ancien arrondissement (gestion : autorité d'immatriculation Vorpommern-Rügen). |
| HU | prefix | letters | Stadt Hanau / Main-Kinzig-Kreis | Hessen | oui | Utilisé par la ville et l'arrondissement. Hanau est une ville-arrondissement depuis le 01.01.2026. |
| HÜN | prefix | letters | Landkreis Hünfeld | Hessen | non | En extinction (n'est plus émis depuis le 01.08.1972) ; gestion : autorité d'immatriculation Fulda. |
| HUS | prefix | letters | Kreis Husum | Schleswig-Holstein | non | En extinction (n'est plus émis depuis le 26.04.1970) ; gestion : autorité d'immatriculation de Frise-du-Nord. |
| HV | prefix | letters | Landkreis Stendal | Sachsen-Anhalt | oui | Dérivé de Havelberg. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 27.11.2012. |
| HVL | prefix | letters | Landkreis Havelland | Brandenburg | oui | Actuellement émis. |
| HW | prefix | letters | Kreis Halle (Westfalen) | Nordrhein-Westfalen | non | En extinction (n'est plus émis depuis le 01.01.1973) ; gestion : autorité d'immatriculation Gütersloh. |
| HWI | prefix | letters | Stadt Wismar | Mecklenburg-Vorpommern | oui | Dérivé de Hansestadt Wismar. |
| HX | prefix | letters | Kreis Höxter | Nordrhein-Westfalen | oui | Actuellement émis. |
| HY | prefix | letters | Landkreis Bautzen | Sachsen | oui | Dérivé de Hoyerswerda. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 09.11.2012. |
| HZ | prefix | letters | Landkreis Harz | Sachsen-Anhalt | oui | Par ailleurs en extinction pour l'ancien arrondissement de Herzberg (gestion : Elbe-Elster). |
| IGB | prefix | letters | Stadt St. Ingbert | Saarland | oui | Actuellement émis. |
| IK | prefix | letters | Ilm-Kreis | Thüringen | oui | Actuellement émis. |
| IL | prefix | letters | Ilm-Kreis | Thüringen | oui | Dérivé de Ilmenau. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 29.11.2012. |
| ILL | prefix | letters | Landkreis Neu-Ulm | Bayern | oui | Dérivé de Illertissen. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 10.07.2013. |
| IN | prefix | letters | Stadt Ingolstadt | Bayern | oui | En extinction pour l'ancien arrondissement (gestion : autorité d'immatriculation Eichstätt). |
| IS | prefix | letters | Stadt Iserlohn / Kreis Iserlohn | Nordrhein-Westfalen | non | En extinction (n'est plus émis depuis le 01.01.1975) ; gestion : autorité d'immatriculation Märkischer Kreis. |
| IZ | prefix | letters | Kreis Steinburg | Schleswig-Holstein | oui | Dérivé de Itzehoe. |
| J | prefix | letters | Stadt Jena | Thüringen | oui | En extinction pour l'ancien arrondissement (gestion : autorité d'immatriculation Saale-Holzland-Kreis). |
| JB | prefix | letters | Landkreis Teltow-Fläming | Brandenburg | oui | Dérivé de Jüterbog. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 03.03.2025. |
| JE | prefix | letters | Landkreis Wittenberg | Sachsen-Anhalt | oui | Dérivé de Jessen. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 27.11.2012. |
| JEV | prefix | letters | Landkreis Friesland (Jever) | Niedersachsen | non | En extinction (n'est plus émis depuis le 05.04.1978) ; gestion : autorité d'immatriculation Friesland. |
| JL | prefix | letters | Landkreis Jerichower Land | Sachsen-Anhalt | oui | Actuellement émis. |
| JÜL | prefix | letters | Kreis Düren | Nordrhein-Westfalen | oui | Dérivé de Jülich. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 17.11.2012. |
| K | prefix | letters | Stadt Köln | Nordrhein-Westfalen | oui | Actuellement émis. |
| KA | prefix | letters | Stadt Karlsruhe / Landkreis Karlsruhe | Baden-Württemberg | oui | Utilisé par la ville et le district. |
| KAR | prefix | letters | Landkreis Karlstadt / Landkreis Main-Spessart | Bayern | non | En extinction (n'est plus émis depuis le 12.02.1979) ; gestion : autorité d'immatriculation Main-Spessart. |
| KB | prefix | letters | Landkreis Waldeck-Frankenberg | Hessen | oui | Dérivé de Korbach. |
| KC | prefix | letters | Landkreis Kronach | Bayern | oui | Actuellement émis. |
| KE | prefix | letters | Stadt Kempten (Allgäu) | Bayern | oui | En extinction pour l'ancien arrondissement (gestion : autorité d'immatriculation Oberallgäu). |
| KEH | prefix | letters | Landkreis Kelheim | Bayern | oui | Actuellement émis. |
| KEL | prefix | letters | Ortenaukreis | Baden-Württemberg | oui | Dérivé de Kehl. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 31.03.2014. |
| KEM | prefix | letters | Landkreis Bayreuth / Landkreis Tirschenreuth | Bayern | oui | Dérivé de Kemnath. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 10.07.2013. Utilisé par plusieurs districts d'immatriculation. |
| KF | prefix | letters | Stadt Kaufbeuren | Bayern | oui | En extinction pour l'ancien arrondissement (gestion : autorité d'immatriculation Ostallgäu). |
| KG | prefix | letters | Landkreis Bad Kissingen | Bayern | oui | Actuellement émis. |
| KH | prefix | letters | Landkreis Bad Kreuznach | Rheinland-Pfalz | oui | Actuellement émis. |
| KI | prefix | letters | Stadt Kiel | Schleswig-Holstein | oui | Actuellement émis. |
| KIB | prefix | letters | Donnersbergkreis | Rheinland-Pfalz | oui | Dérivé de Kirchheimbolanden. |
| KK | prefix | letters | Kreis Viersen | Nordrhein-Westfalen | oui | Dérivé de Kempen, Krefeld. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 02.03.2015. |
| KL | prefix | letters | Stadt Kaiserslautern / Landkreis Kaiserslautern | Rheinland-Pfalz | oui | Utilisé par la ville et le district. |
| KLE | prefix | letters | Kreis Kleve | Nordrhein-Westfalen | oui | Actuellement émis. |
| KLZ | prefix | letters | Altmarkkreis Salzwedel | Sachsen-Anhalt | oui | Dérivé de Klötze. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 27.11.2012. |
| KM | prefix | letters | Landkreis Bautzen | Sachsen | oui | Dérivé de Kamenz. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 09.11.2012. |
| KN | prefix | letters | Landkreis Konstanz ohne die Gemeinde Büsingen am Hochrhein | Baden-Württemberg | oui | Actuellement émis. |
| KO | prefix | letters | Stadt Koblenz | Rheinland-Pfalz | oui | En extinction pour l'ancien arrondissement (gestion : autorité d'immatriculation Mayen-Koblenz). |
| KÖN | prefix | letters | Landkreis Rhön-Grabfeld | Bayern | oui | Dérivé de Bad Königshofen. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 10.07.2013. |
| KÖT | prefix | letters | Landkreis Anhalt-Bitterfeld | Sachsen-Anhalt | oui | Dérivé de Köthen. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 27.11.2012. |
| KÖZ | prefix | letters | Landkreis Cham | Bayern | oui | Dérivé de Kötzting. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 10.07.2013. |
| KR | prefix | letters | Stadt Krefeld | Nordrhein-Westfalen | oui | Actuellement émis. |
| KRU | prefix | letters | Landkreis Günzburg | Bayern | oui | Dérivé de Krumbach. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 13.07.2013. |
| KS | prefix | letters | Stadt Kassel / Landkreis Kassel | Hessen | oui | Utilisé par la ville et le district. |
| KT | prefix | letters | Landkreis Kitzingen | Bayern | oui | Actuellement émis. |
| KU | prefix | letters | Landkreis Kulmbach | Bayern | oui | Actuellement émis. |
| KÜN | prefix | letters | Hohenlohekreis | Baden-Württemberg | oui | Dérivé de Künzelsau. |
| KUS | prefix | letters | Landkreis Kusel | Rheinland-Pfalz | oui | Actuellement émis. |
| KW | prefix | letters | Landkreis Dahme-Spreewald | Brandenburg | oui | Dérivé de Königs Wusterhausen. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 02.07.2015. |
| KY | prefix | letters | Landkreis Ostprignitz-Ruppin | Brandenburg | oui | Dérivé de Kyritz. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 18.03.2013. |
| KYF | prefix | letters | Kyffhäuserkreis | Thüringen | oui | Actuellement émis. |
| L | prefix | letters | Stadt Leipzig / Landkreis Leipzig | Sachsen | oui | Utilisé par la ville et l'arrondissement. Par ailleurs en extinction en tant qu'ancien code de l'arrondissement de Lahn-Dill (gestion : Gießen et arrondissement de Lahn-Dill). |
| LA | prefix | letters | Stadt Landshut / Landkreis Landshut | Bayern | oui | Utilisé par la ville et le district. |
| LAN | prefix | letters | Landkreis Dingolfing-Landau | Bayern | oui | Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 01.03.2017. |
| LAT | prefix | letters | Landkreis Lauterbach | Hessen | non | En extinction (n'est plus émis depuis le 12.02.1979) ; gestion : autorité d'immatriculation de l'arrondissement du Vogelsberg. |
| LAU | prefix | letters | Landkreis Nürnberger Land | Bayern | oui | Dérivé de Lauf. |
| LB | prefix | letters | Landkreis Ludwigsburg | Baden-Württemberg | oui | Actuellement émis. |
| LBS | prefix | letters | Saale-Orla-Kreis | Thüringen | oui | Dérivé de Lobenstein. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 29.11.2012. |
| LBZ | prefix | letters | Landkreis Ludwigslust-Parchim | Mecklenburg-Vorpommern | oui | Dérivé de Lübz. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 01.08.2013. |
| LC | prefix | letters | Landkreis Dahme-Spreewald | Brandenburg | oui | Dérivé de Luckau. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 02.07.2015. |
| LD | prefix | letters | Stadt Landau in der Pfalz | Rheinland-Pfalz | oui | En extinction pour l'ancien arrondissement (gestion : autorité d'immatriculation Südliche Weinstraße). |
| LDK | prefix | letters | Lahn-Dill-Kreis | Hessen | oui | Actuellement émis. |
| LDS | prefix | letters | Landkreis Dahme-Spreewald | Brandenburg | oui | Actuellement émis. |
| LE | prefix | letters | Kreis Lippe | Nordrhein-Westfalen | oui | Dérivé de Lemgo. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 25.04.2026. |
| LEO | prefix | letters | Landkreis Böblingen | Baden-Württemberg | oui | Dérivé de Leonberg. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 25.02.2013. |
| LER | prefix | letters | Landkreis Leer | Niedersachsen | oui | Actuellement émis. |
| LEV | prefix | letters | Stadt Leverkusen | Nordrhein-Westfalen | oui | Actuellement émis. |
| LF | prefix | letters | Landkreis Altötting / Landkreis Berchtesgadener Land / Landkreis Traunstein | Bayern | oui | Dérivé de Laufen. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 15.09.2016. Utilisé par plusieurs districts d'immatriculation. |
| LG | prefix | letters | Landkreis Lüneburg | Niedersachsen | oui | Actuellement émis. |
| LH | prefix | letters | Kreis Coesfeld / Kreis Unna | Nordrhein-Westfalen | oui | Dérivé de Lüdinghausen. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 16.05.2014. Utilisé par plusieurs districts d'immatriculation. |
| LI | prefix | letters | Landkreis Lindau (Bodensee) | Bayern | oui | Actuellement émis. |
| LIB | prefix | letters | Landkreis Elbe-Elster | Brandenburg | oui | Dérivé de Bad Liebenwerda. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 29.05.2013. |
| LIF | prefix | letters | Landkreis Lichtenfels | Bayern | oui | Actuellement émis. |
| LIN | prefix | letters | Landkreis Lingen | Niedersachsen | non | En extinction (n'est plus émis depuis le 05.04.1978) ; gestion : autorité d'immatriculation du Pays de l'Ems. |
| LIP | prefix | letters | Kreis Lippe | Nordrhein-Westfalen | oui | Actuellement émis. |
| LK | prefix | letters | Kreis Minden-Lübbecke | Nordrhein-Westfalen | oui | Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 10.05.2025. |
| LL | prefix | letters | Landkreis Landsberg am Lech | Bayern | oui | Actuellement émis. |
| LM | prefix | letters | Landkreis Limburg-Weilburg | Hessen | oui | Actuellement émis. |
| LN | prefix | letters | Landkreis Dahme-Spreewald | Brandenburg | oui | Dérivé de Lübben. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 02.07.2015. |
| LÖ | prefix | letters | Landkreis Lörrach | Baden-Württemberg | oui | Actuellement émis. |
| LÖB | prefix | letters | Landkreis Görlitz | Sachsen | oui | Dérivé de Löbau. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 09.11.2012. |
| LOH | prefix | letters | Landkreis Lohr am Main | Bayern | non | En extinction (n'est plus émis depuis le 04.08.1974) ; gestion : autorité d'immatriculation de Main-Spessart. |
| LOS | prefix | letters | Landkreis Oder-Spree | Brandenburg | oui | Actuellement émis. |
| LP | prefix | letters | Kreis Soest | Nordrhein-Westfalen | oui | Dérivé de Lippstadt. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 03.12.2012. |
| LR | prefix | letters | Ortenaukreis | Baden-Württemberg | oui | Dérivé de Lahr. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 31.03.2014. |
| LRO | prefix | letters | Landkreis Rostock | Mecklenburg-Vorpommern | oui | Actuellement émis. |
| LS | prefix | letters | Märkischer Kreis | Nordrhein-Westfalen | non | En extinction (n'est plus émis depuis le 12.02.1979) ; gestion : autorité d'immatriculation Märkischer Kreis. |
| LSZ | prefix | letters | Unstrut-Hainich-Kreis | Thüringen | oui | Dérivé de Bad Langensalza. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 29.11.2012. |
| LU | prefix | letters | Stadt Ludwigshafen am Rhein | Rheinland-Pfalz | oui | En extinction pour l'ancien arrondissement (gestion : autorité d'immatriculation Rhein-Pfalz-Kreis). |
| LÜD | prefix | letters | Stadt Lüdenscheid / Kreis Lüdenscheid | Nordrhein-Westfalen | non | En extinction (n'est plus émis depuis le 01.01.1975) ; gestion : autorité d'immatriculation Märkischer Kreis. |
| LUK | prefix | letters | Landkreis Teltow-Fläming | Brandenburg | oui | Dérivé de Luckenwalde. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 03.03.2025. |
| LÜN | prefix | letters | Kreis Unna | Nordrhein-Westfalen | oui | Dérivé de Lünen. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 24.11.2012. |
| LUP | prefix | letters | Landkreis Ludwigslust-Parchim | Mecklenburg-Vorpommern | oui | Actuellement émis. |
| LWL | prefix | letters | Landkreis Ludwigslust-Parchim | Mecklenburg-Vorpommern | oui | Peut être choisi depuis le 01.08.2013 dans le cadre de la libéralisation des immatriculations. |
| M | prefix | letters | Stadt München / Landkreis München | Bayern | oui | Utilisé par la ville et le district. |
| MA | prefix | letters | Stadt Mannheim | Baden-Württemberg | oui | En extinction pour l'ancien arrondissement (gestion : autorité d'immatriculation Rhein-Neckar-Kreis). |
| MAB | prefix | letters | Erzgebirgskreis | Sachsen | oui | Dérivé de Marienberg. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 09.11.2012. |
| MAI | prefix | letters | Landkreis Kelheim / Landkreis Landshut | Bayern | oui | Dérivé de Mainburg. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 10.07.2013. Utilisé par plusieurs districts d'immatriculation. |
| MAK | prefix | letters | Landkreis Wunsiedel im Fichtelgebirge | Bayern | oui | Dérivé de Marktredwitz. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 10.07.2013. |
| MAL | prefix | letters | Landkreis Landshut / Landkreis Straubing-Bogen | Bayern | oui | Dérivé de Mallersdorf. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 25.07.2014. Utilisé par plusieurs districts d'immatriculation. |
| MAR | prefix | letters | Landkreis Marktheidenfeld | Bayern | non | En extinction (n'est plus émis depuis le 04.08.1974) ; gestion : autorité d'immatriculation de Main-Spessart. |
| MB | prefix | letters | Landkreis Miesbach | Bayern | oui | Actuellement émis. |
| MC | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | oui | Dérivé de Malchin. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 18.03.2013. |
| MD | prefix | letters | Stadt Magdeburg | Sachsen-Anhalt | oui | Actuellement émis. |
| ME | prefix | letters | Kreis Mettmann | Nordrhein-Westfalen | oui | Actuellement émis. |
| MED | prefix | letters | Kreis Dithmarschen | Schleswig-Holstein | oui | Dérivé de Meldorf. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 20.04.2015. |
| MEG | prefix | letters | Schwalm-Eder-Kreis | Hessen | oui | Dérivé de Melsungen. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 16.03.2015. |
| MEI | prefix | letters | Landkreis Meißen | Sachsen | oui | Actuellement émis. |
| MEK | prefix | letters | Erzgebirgskreis | Sachsen | oui | Dérivé de Mittlerer Erzgebirgskreis. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 09.11.2012. |
| MEL | prefix | letters | Landkreis Osnabrück | Niedersachsen | oui | Dérivé de Melle. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 11.06.2018. |
| MEP | prefix | letters | Landkreis Meppen | Niedersachsen | non | En extinction (n'est plus émis depuis le 05.04.1978) ; gestion : autorité d'immatriculation du Pays de l'Ems. |
| MER | prefix | letters | Saalekreis | Sachsen-Anhalt | oui | Dérivé de Merseburg. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 27.11.2012. |
| MES | prefix | letters | Kreis Meschede / Hochsauerlandkreis | Nordrhein-Westfalen | non | En extinction (n'est plus émis depuis le 12.02.1979) ; gestion : autorité d'immatriculation Hochsauerlandkreis. |
| MET | prefix | letters | Landkreis Rhön-Grabfeld | Bayern | oui | Dérivé de Mellrichstadt. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 10.07.2013. |
| MG | prefix | letters | Stadt Mönchengladbach | Nordrhein-Westfalen | oui | Actuellement émis. |
| MGH | prefix | letters | Main-Tauber-Kreis | Baden-Württemberg | oui | Dérivé de Bad Mergentheim. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 07.01.2014. |
| MGN | prefix | letters | Landkreis Schmalkalden-Meiningen | Thüringen | oui | Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 29.11.2012. |
| MH | prefix | letters | Stadt Mülheim an der Ruhr | Nordrhein-Westfalen | oui | Actuellement émis. |
| MHL | prefix | letters | Unstrut-Hainich-Kreis | Thüringen | oui | Dérivé de Mühlhausen. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 29.11.2012. |
| MI | prefix | letters | Kreis Minden-Lübbecke | Nordrhein-Westfalen | oui | Actuellement émis. |
| MIL | prefix | letters | Landkreis Miltenberg | Bayern | oui | Actuellement émis. |
| MK | prefix | letters | Märkischer Kreis | Nordrhein-Westfalen | oui | Actuellement émis. |
| MKK | prefix | letters | Main-Kinzig-Kreis | Hessen | oui | Actuellement émis. |
| ML | prefix | letters | Landkreis Mansfeld-Südharz | Sachsen-Anhalt | oui | Dérivé de Mansfelder Land. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 27.11.2012. |
| MM | prefix | letters | Stadt Memmingen | Bayern | oui | En extinction pour l'ancien arrondissement (gestion : autorité d'immatriculation Unterallgäu). |
| MN | prefix | letters | Landkreis Unterallgäu | Bayern | oui | Dérivé de Mindelheim. |
| MO | prefix | letters | Kreis Wesel | Nordrhein-Westfalen | oui | Dérivé de Moers. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 03.12.2012. |
| MOD | prefix | letters | Landkreis Ostallgäu | Bayern | oui | Dérivé de Marktoberdorf. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 10.07.2013. |
| MOL | prefix | letters | Landkreis Märkisch-Oderland | Brandenburg | oui | Actuellement émis. |
| MON | prefix | letters | Städteregion Aachen / Kreis Düren | Nordrhein-Westfalen | oui | Dérivé de Monschau. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 02.07.2013. Utilisé par plusieurs districts d'immatriculation. |
| MOS | prefix | letters | Neckar-Odenwald-Kreis | Baden-Württemberg | oui | Dérivé de Mosbach. |
| MQ | prefix | letters | Saalekreis | Sachsen-Anhalt | oui | Dérivé de Merseburg, Querfurt. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 27.11.2012. |
| MR | prefix | letters | Landkreis Marburg-Biedenkopf | Hessen | oui | Actuellement émis. |
| MS | prefix | letters | Stadt Münster | Nordrhein-Westfalen | oui | Actuellement émis. |
| MSE | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | oui | Actuellement émis. |
| MSH | prefix | letters | Landkreis Mansfeld-Südharz | Sachsen-Anhalt | oui | Actuellement émis. |
| MSP | prefix | letters | Landkreis Main-Spessart | Bayern | oui | Actuellement émis. |
| MST | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | oui | Dérivé de Mecklenburg-Strelitz. Peut être choisi depuis le 22.07.2013 dans le cadre de la libéralisation des plaques. |
| MT | prefix | letters | Unterwesterwaldkreis (Montabaur) / Westerwaldkreis | Rheinland-Pfalz | non | En extinction (n'est plus émis depuis le 12.02.1979) ; gestion : autorité d'immatriculation Westerwaldkreis. |
| MTK | prefix | letters | Main-Taunus-Kreis | Hessen | oui | Actuellement émis. |
| MTL | prefix | letters | Landkreis Leipzig | Sachsen | oui | Dérivé de Muldental. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 09.11.2012. |
| MU | prefix | letters | Landkreis München | Bayern | oui | Nouvelle abréviation (« environs de Munich »), émise comme plaque personnalisée depuis le 19.01.2026. |
| MÜ | prefix | letters | Landkreis Mühldorf am Inn | Bayern | oui | Actuellement émis. |
| MÜB | prefix | letters | Landkreis Bayreuth / Landkreis Hof | Bayern | oui | Dérivé de Münchberg. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 10.07.2013. Utilisé par plusieurs districts d'immatriculation. |
| MUC | prefix | letters | Stadt München | Bayern | oui | Deuxième abréviation de la ville de Munich, émise depuis décembre 2023. |
| MÜL | prefix | letters | Landkreis Breisgau-Hochschwarzwald | Baden-Württemberg | oui | Dérivé de Müllheim. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 02.10.2023. |
| MÜN | prefix | letters | Landkreis Münsingen | Baden-Württemberg | non | En extinction (n'est plus émis depuis le 01.01.1973) ; gestion : autorité d'immatriculation de Reutlingen. |
| MÜR | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | oui | Dérivé de Müritz. Peut être choisi depuis le 22.07.2013 dans le cadre de la libéralisation des plaques. |
| MW | prefix | letters | Landkreis Mittelsachsen | Sachsen | oui | Dérivé de Mittweida. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 09.11.2012. |
| MY | prefix | letters | Landkreis Mayen-Koblenz | Rheinland-Pfalz | oui | Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 06.05.2013. |
| MYK | prefix | letters | Landkreis Mayen-Koblenz | Rheinland-Pfalz | oui | Actuellement émis. |
| MZ | prefix | letters | Stadt Mainz / Landkreis Mainz-Bingen | Rheinland-Pfalz | oui | Utilisé par la ville et le district. |
| MZG | prefix | letters | Landkreis Merzig-Wadern | Saarland | oui | Actuellement émis. |
| N | prefix | letters | Stadt Nürnberg / Landkreis Nürnberger Land | Bayern | oui | Utilisé par la ville et le district. |
| NAB | prefix | letters | Landkreis Amberg-Sulzbach / Landkreis Schwandorf | Bayern | oui | Dérivé de Nabburg. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 12.07.2013. Utilisé par plusieurs districts d'immatriculation. |
| NAI | prefix | letters | Landkreis Hof | Bayern | oui | Dérivé de Naila. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 04.08.2014. |
| NAU | prefix | letters | Landkreis Havelland | Brandenburg | oui | Dérivé de Nauen. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 04.01.2016. |
| NB | prefix | letters | Stadt Neubrandenburg | Mecklenburg-Vorpommern | oui | En extinction pour l'ancien arrondissement (gestion : autorité d'immatriculation Mecklenburg-Strelitz). |
| ND | prefix | letters | Landkreis Neuburg-Schrobenhausen | Bayern | oui | Dérivé de Neuburg an der Donau. |
| NDH | prefix | letters | Landkreis Nordhausen | Thüringen | oui | Actuellement émis. |
| NE | prefix | letters | Rhein-Kreis Neuss | Nordrhein-Westfalen | oui | Actuellement émis. |
| NEA | prefix | letters | Landkreis Neustadt an der Aisch-Bad Windsheim | Bayern | oui | Actuellement émis. |
| NEB | prefix | letters | Burgenlandkreis | Sachsen-Anhalt | oui | Dérivé de Nebra. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 27.11.2012. |
| NEC | prefix | letters | Stadt Coburg / Landkreis Coburg | Bayern | oui | Dérivé de Neustadt bei Coburg. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 10.07.2013. Utilisé par la ville et l'arrondissement. Émission par le syndicat intercommunal Zweckverband Zulassungsstelle Coburg. |
| NEN | prefix | letters | Landkreis Schwandorf | Bayern | oui | Dérivé de Neunburg. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 10.07.2013. |
| NES | prefix | letters | Landkreis Rhön-Grabfeld | Bayern | oui | Dérivé de Neustadt an der Saale. |
| NEU | prefix | letters | Landkreis Breisgau-Hochschwarzwald | Baden-Württemberg | oui | Dérivé de Neustadt. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 02.10.2023. |
| NEW | prefix | letters | Landkreis Neustadt an der Waldnaab | Bayern | oui | Actuellement émis. |
| NF | prefix | letters | Kreis Nordfriesland | Schleswig-Holstein | oui | Actuellement émis. |
| NH | prefix | letters | Landkreis Sonneberg | Thüringen | oui | Dérivé de Neuhaus. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 29.11.2012. |
| NI | prefix | letters | Landkreis Nienburg/Weser | Niedersachsen | oui | Actuellement émis. |
| NIB | prefix | letters | Kreis Südtondern | Schleswig-Holstein | non | En extinction (n'est plus émis depuis le 26.04.1970) ; gestion : autorité d'immatriculation de Frise-du-Nord. |
| NK | prefix | letters | Landkreis Neunkirchen | Saarland | oui | Actuellement émis. |
| NM | prefix | letters | Landkreis Neumarkt in der Oberpfalz | Bayern | oui | Actuellement émis. |
| NMB | prefix | letters | Burgenlandkreis | Sachsen-Anhalt | oui | Dérivé de Naumburg. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 27.11.2012. |
| NMS | prefix | letters | Stadt Neumünster | Schleswig-Holstein | oui | Actuellement émis. |
| NÖ | prefix | letters | Landkreis Donau-Ries | Bayern | oui | Dérivé de Nördlingen. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 10.07.2013. |
| NOH | prefix | letters | Landkreis Grafschaft Bentheim | Niedersachsen | oui | Dérivé de Nordhorn. |
| NOL | prefix | letters | Landkreis Görlitz | Sachsen | oui | Dérivé de Niederschlesische Oberlausitz. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 09.11.2012. |
| NOM | prefix | letters | Landkreis Northeim | Niedersachsen | oui | Actuellement émis. |
| NOR | prefix | letters | Landkreis Aurich | Niedersachsen | oui | Dérivé de Norden. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 15.11.2012. |
| NP | prefix | letters | Landkreis Ostprignitz-Ruppin | Brandenburg | oui | Dérivé de Neuruppin. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 18.03.2013. |
| NR | prefix | letters | Landkreis Neuwied | Rheinland-Pfalz | oui | Dérivé de Neuwied am Rhein. |
| NRÜ | prefix | letters | Landkreis Neustadt am Rübenberge | Niedersachsen | non | En extinction (n'est plus émis depuis le 01.03.1974) ; gestion : autorité d'immatriculation Region Hannover. Réintroduction annoncée dans la région de Hanovre (probablement en 2027), pas encore émis. |
| NT | prefix | letters | Landkreis Esslingen | Baden-Württemberg | oui | Dérivé de Nürtingen. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 10.11.2014. |
| NU | prefix | letters | Landkreis Neu-Ulm | Bayern | oui | Actuellement émis. |
| NVP | prefix | letters | Landkreis Vorpommern-Rügen ohne die Stadt Stralsund | Mecklenburg-Vorpommern | oui | Dérivé de Nordvorpommern. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 15.03.2013. |
| NW | prefix | letters | Stadt Neustadt an der Weinstraße | Rheinland-Pfalz | oui | En extinction pour l'ancien arrondissement (gestion : autorité d'immatriculation Bad Dürkheim). |
| NWM | prefix | letters | Landkreis Nordwestmecklenburg ohne die Stadt Wismar | Mecklenburg-Vorpommern | oui | Actuellement émis. |
| NY | prefix | letters | Landkreis Görlitz | Sachsen | oui | Dérivé de Niesky. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 09.11.2012. |
| NZ | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | oui | Dérivé de Neustrelitz. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 18.03.2013. |
| OA | prefix | letters | Landkreis Oberallgäu | Bayern | oui | Actuellement émis. |
| OAL | prefix | letters | Landkreis Ostallgäu | Bayern | oui | Actuellement émis. |
| OB | prefix | letters | Stadt Oberhausen | Nordrhein-Westfalen | oui | Actuellement émis. |
| OBB | prefix | letters | Landkreis Miltenberg | Bayern | oui | Dérivé de Obernburg. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 15.01.2018. |
| OBG | prefix | letters | Landkreis Stendal | Sachsen-Anhalt | oui | Dérivé de Osterburg. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 27.11.2012. |
| OC | prefix | letters | Landkreis Börde | Sachsen-Anhalt | oui | Dérivé de Oschersleben. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 27.11.2012. |
| OCH | prefix | letters | Landkreis Würzburg | Bayern | oui | Dérivé de Ochsenfurt. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 10.07.2013. |
| OD | prefix | letters | Kreis Stormarn | Schleswig-Holstein | oui | Dérivé de Bad Oldesloe. |
| OE | prefix | letters | Kreis Olpe | Nordrhein-Westfalen | oui | Actuellement émis. |
| OF | prefix | letters | Stadt Offenbach am Main / Landkreis Offenbach | Hessen | oui | Utilisé par la ville et le district. |
| OG | prefix | letters | Ortenaukreis | Baden-Württemberg | oui | Dérivé de Offenburg. |
| OH | prefix | letters | Kreis Ostholstein | Schleswig-Holstein | oui | Actuellement émis. |
| OHA | prefix | letters | Landkreis Göttingen ohne die Stadt Göttingen | Niedersachsen | oui | Dérivé de Osterode am Harz. Peut être choisi depuis le 01.11.2016 dans le cadre de la libéralisation des immatriculations. |
| ÖHR | prefix | letters | Hohenlohekreis | Baden-Württemberg | oui | Dérivé de Öhringen. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 10.02.2015. |
| OHV | prefix | letters | Landkreis Oberhavel | Brandenburg | oui | Actuellement émis. |
| OHZ | prefix | letters | Landkreis Osterholz | Niedersachsen | oui | Actuellement émis. |
| OK | prefix | letters | Landkreis Börde | Sachsen-Anhalt | oui | Dérivé de Ohrekreis. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 27.11.2012. |
| OL | prefix | letters | Stadt Oldenburg / Landkreis Oldenburg | Niedersachsen | oui | Utilisé par la ville et le district. |
| OLD | prefix | letters | Kreis Oldenburg in Holstein | Schleswig-Holstein | non | En extinction (n'est plus émis depuis le 26.04.1970) ; gestion : autorité d'immatriculation du Holstein-de-l'Est. |
| OP | prefix | letters | Stadt Leverkusen | Nordrhein-Westfalen | oui | Dérivé de Opladen. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 03.08.2015. |
| OPR | prefix | letters | Landkreis Ostprignitz-Ruppin | Brandenburg | oui | Actuellement émis. |
| OR | prefix | letters | Landkreis Oranienburg | Brandenburg | non | En extinction (n'est plus émis depuis le 01.01.1994) ; gestion : autorité d'immatriculation Oberhavel. |
| OS | prefix | letters | Stadt Osnabrück / Landkreis Osnabrück | Niedersachsen | oui | Utilisé par la ville et le district. |
| OSL | prefix | letters | Landkreis Oberspreewald-Lausitz | Brandenburg | oui | Actuellement émis. |
| OTT | prefix | letters | Landkreis Land Hadeln | Niedersachsen | non | En extinction (n'est plus émis depuis le 05.04.1978) ; gestion : autorité d'immatriculation Cuxhaven. |
| OTW | prefix | letters | Landkreis Neunkirchen | Saarland | oui | Dérivé de Ottweiler. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 18.10.2021. |
| OVI | prefix | letters | Landkreis Schwandorf | Bayern | oui | Dérivé de Oberviechtach. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 10.07.2013. |
| OVL | prefix | letters | Vogtlandkreis | Sachsen | oui | Dérivé de Obervogtland. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 09.11.2012. |
| OVP | prefix | letters | Landkreis Vorpommern-Greifswald | Mecklenburg-Vorpommern | non | Toujours fixé selon le KBA, mais n'est pas émis. Ancien code de l'arrondissement de Poméranie-Occidentale orientale, en extinction. |
| OZ | prefix | letters | Landkreis Nordsachsen | Sachsen | oui | Dérivé de Oschatz. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 09.11.2012. |
| P | prefix | letters | Stadt Potsdam | Brandenburg | oui | En extinction pour l'ancien arrondissement (gestion : autorité d'immatriculation Potsdam-Mittelmark). |
| PA | prefix | letters | Stadt Passau / Landkreis Passau | Bayern | oui | Utilisé par la ville et le district. |
| PAF | prefix | letters | Landkreis Pfaffenhofen an der Ilm | Bayern | oui | Actuellement émis. |
| PAN | prefix | letters | Landkreis Rottal-Inn | Bayern | oui | Dérivé de Pfarrkirchen. |
| PAR | prefix | letters | Landkreis Kelheim / Landkreis Neumarkt in der Oberpfalz | Bayern | oui | Dérivé de Parsberg. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 10.07.2013. Utilisé par plusieurs districts d'immatriculation. |
| PB | prefix | letters | Kreis Paderborn | Nordrhein-Westfalen | oui | Actuellement émis. |
| PCH | prefix | letters | Landkreis Ludwigslust-Parchim | Mecklenburg-Vorpommern | oui | Peut être choisi depuis le 01.08.2013 dans le cadre de la libéralisation des immatriculations. |
| PE | prefix | letters | Landkreis Peine | Niedersachsen | oui | Actuellement émis. |
| PEG | prefix | letters | Landkreis Bayreuth / Landkreis Forchheim / Landkreis Nürnberger Land | Bayern | oui | Dérivé de Pegnitz. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 10.07.2013. Utilisé par plusieurs districts d'immatriculation. |
| PER | prefix | letters | Landkreis Perleberg | Brandenburg | non | En extinction (n'est plus émis depuis le 01.01.1994) ; gestion : autorité d'immatriculation de la Prignitz. |
| PF | prefix | letters | Stadt Pforzheim / Enzkreis | Baden-Württemberg | oui | Utilisé par la ville et le district. |
| PI | prefix | letters | Kreis Pinneberg | Schleswig-Holstein | oui | Actuellement émis. |
| PIR | prefix | letters | Landkreis Sächsische Schweiz-Osterzgebirge | Sachsen | oui | Dérivé de Pirna. |
| PK | prefix | letters | Landkreis Pritzwalk | Brandenburg | non | En extinction (n'est plus émis depuis le 01.01.1994) ; gestion : autorité d'immatriculation de la Prignitz. |
| PL | prefix | letters | Vogtlandkreis | Sachsen | oui | Dérivé de Plauen. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 09.11.2012. |
| PLÖ | prefix | letters | Kreis Plön | Schleswig-Holstein | oui | Actuellement émis. |
| PM | prefix | letters | Landkreis Potsdam-Mittelmark | Brandenburg | oui | Actuellement émis. |
| PN | prefix | letters | Saale-Orla-Kreis | Thüringen | oui | Dérivé de Pößneck. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 29.11.2012. |
| PR | prefix | letters | Landkreis Prignitz | Brandenburg | oui | Actuellement émis. |
| PRÜ | prefix | letters | Eifelkreis Bitburg-Prüm | Rheinland-Pfalz | oui | Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 14.11.2012. |
| PS | prefix | letters | Stadt Pirmasens / Landkreis Südwestpfalz | Rheinland-Pfalz | oui | Utilisé par la ville et le district. |
| PW | prefix | letters | Landkreis Vorpommern-Greifswald ohne die Stadt Greifswald | Mecklenburg-Vorpommern | oui | Dérivé de Pasewalk. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 14.03.2013. |
| PZ | prefix | letters | Landkreis Uckermark | Brandenburg | oui | Dérivé de Prenzlau. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 03.04.2014. |
| QFT | prefix | letters | Saalekreis | Sachsen-Anhalt | oui | Dérivé de Querfurt. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 27.11.2012. |
| QLB | prefix | letters | Landkreis Harz | Sachsen-Anhalt | oui | Dérivé de Quedlinburg. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 27.11.2012. |
| R | prefix | letters | Stadt Regensburg / Landkreis Regensburg | Bayern | oui | Utilisé par la ville et le district. |
| RA | prefix | letters | Landkreis Rastatt | Baden-Württemberg | oui | Actuellement émis. |
| RC | prefix | letters | Vogtlandkreis | Sachsen | oui | Dérivé de Reichenbach. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 09.11.2012. |
| RD | prefix | letters | Kreis Rendsburg-Eckernförde | Schleswig-Holstein | oui | Actuellement émis. |
| RDG | prefix | letters | Landkreis Vorpommern-Rügen ohne die Stadt Stralsund | Mecklenburg-Vorpommern | oui | Dérivé de Ribnitz-Damgarten. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 15.03.2013. |
| RE | prefix | letters | Kreis Recklinghausen | Nordrhein-Westfalen | oui | Actuellement émis. |
| REG | prefix | letters | Landkreis Regen | Bayern | oui | Actuellement émis. |
| REH | prefix | letters | Landkreis Hof / Landkreis Wunsiedel im Fichtelgebirge | Bayern | oui | Dérivé de Rehau. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 10.07.2013. Utilisé par plusieurs districts d'immatriculation. |
| REI | prefix | letters | Landkreis Berchtesgadener Land | Bayern | oui | Dérivé de Bad Reichenhall. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 15.09.2016. |
| RG | prefix | letters | Landkreis Meißen | Sachsen | oui | Dérivé de Riesa, Großenhain. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 09.11.2012. |
| RH | prefix | letters | Landkreis Roth | Bayern | oui | Actuellement émis. |
| RI | prefix | letters | Landkreis Schaumburg | Niedersachsen | oui | Dérivé de Rinteln. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 15.11.2012. |
| RID | prefix | letters | Landkreis Kelheim | Bayern | oui | Dérivé de Riedenburg. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 10.07.2013. |
| RIE | prefix | letters | Landkreis Meißen | Sachsen | oui | Dérivé de Riesa. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 09.11.2012. |
| RL | prefix | letters | Landkreis Mittelsachsen | Sachsen | oui | Dérivé de Rochlitz. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 09.11.2012. |
| RM | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | oui | Dérivé de Röbel/Müritz. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 18.03.2013. |
| RN | prefix | letters | Landkreis Havelland | Brandenburg | oui | Dérivé de Rathenow. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 04.01.2016. |
| RO | prefix | letters | Stadt Rosenheim / Landkreis Rosenheim | Bayern | oui | Utilisé par la ville et le district. |
| ROD | prefix | letters | Landkreis Cham / Landkreis Schwandorf | Bayern | oui | Dérivé de Roding. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 10.07.2013. Utilisé par plusieurs districts d'immatriculation. |
| ROF | prefix | letters | Landkreis Hersfeld-Rotenburg | Hessen | oui | Dérivé de Rotenburg an der Fulda. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 01.08.2013. |
| ROK | prefix | letters | Donnersbergkreis | Rheinland-Pfalz | oui | Dérivé de Rockenhausen. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 15.07.2013. |
| ROL | prefix | letters | Landkreis Kelheim / Landkreis Landshut | Bayern | oui | Dérivé de Rottenburg an der Laaber. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 10.07.2013. Utilisé par plusieurs districts d'immatriculation. |
| ROS | prefix | letters | Landkreis Rostock | Mecklenburg-Vorpommern | oui | Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 18.03.2013. |
| ROT | prefix | letters | Landkreis Ansbach | Bayern | oui | Dérivé de Rothenburg ob der Tauber. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 10.07.2013. |
| ROW | prefix | letters | Landkreis Rotenburg (Wümme) | Niedersachsen | oui | Actuellement émis. |
| RP | prefix | letters | Rhein-Pfalz-Kreis | Rheinland-Pfalz | oui | Actuellement émis. |
| RS | prefix | letters | Stadt Remscheid | Nordrhein-Westfalen | oui | Actuellement émis. |
| RSL | prefix | letters | Stadt Dessau-Roßlau | Sachsen-Anhalt | oui | Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 27.11.2012. |
| RT | prefix | letters | Landkreis Reutlingen | Baden-Württemberg | oui | Actuellement émis. |
| RU | prefix | letters | Landkreis Saalfeld-Rudolstadt | Thüringen | oui | Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 29.11.2012. |
| RÜD | prefix | letters | Rheingau-Taunus-Kreis | Hessen | oui | Dérivé de Rüdesheim. |
| RÜG | prefix | letters | Landkreis Vorpommern-Rügen ohne die Stadt Stralsund | Mecklenburg-Vorpommern | oui | Peut être choisi depuis le 15.03.2013 dans le cadre de la libéralisation des plaques. |
| RV | prefix | letters | Landkreis Ravensburg | Baden-Württemberg | oui | Actuellement émis. |
| RW | prefix | letters | Landkreis Rottweil | Baden-Württemberg | oui | Actuellement émis. |
| RY | prefix | letters | Stadt Rheydt | Nordrhein-Westfalen | non | En extinction (n'est plus émis depuis le 01.01.1975) ; gestion : autorité d'immatriculation de la ville de Mönchengladbach. |
| RZ | prefix | letters | Kreis Herzogtum Lauenburg | Schleswig-Holstein | oui | Dérivé de Ratzeburg. |
| S | prefix | letters | Stadt Stuttgart | Baden-Württemberg | oui | Actuellement émis. |
| SAB | prefix | letters | Landkreis Trier-Saarburg | Rheinland-Pfalz | oui | Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 19.11.2012. |
| SAD | prefix | letters | Landkreis Schwandorf | Bayern | oui | Actuellement émis. |
| SÄK | prefix | letters | Landkreis Waldshut | Baden-Württemberg | oui | Dérivé de Bad Säckingen. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 15.03.2021. |
| SAN | prefix | letters | Landkreis Hof / Landkreis Kronach / Landkreis Kulmbach | Bayern | oui | Dérivé de Stadtsteinach. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 10.07.2013. Utilisé par plusieurs districts d'immatriculation. |
| SAW | prefix | letters | Altmarkkreis Salzwedel | Sachsen-Anhalt | oui | Actuellement émis. |
| SB | prefix | letters | Regionalverband Saarbrücken ohne die Stadt Völklingen | Saarland | oui | Actuellement émis. |
| SBG | prefix | letters | Landkreis Vorpommern-Greifswald ohne die Stadt Greifswald | Mecklenburg-Vorpommern | oui | Dérivé de Strasburg. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 10.07.2013. |
| SBK | prefix | letters | Salzlandkreis | Sachsen-Anhalt | oui | Dérivé de Schönebeck. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 27.11.2012. |
| SC | prefix | letters | Stadt Schwabach | Bayern | oui | En extinction pour l'ancien arrondissement (gestion : autorité d'immatriculation Roth). |
| SCZ | prefix | letters | Saale-Orla-Kreis | Thüringen | oui | Dérivé de Schleiz. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 29.11.2012. |
| SDH | prefix | letters | Kyffhäuserkreis | Thüringen | oui | Dérivé de Sondershausen. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 29.11.2012. |
| SDL | prefix | letters | Landkreis Stendal | Sachsen-Anhalt | oui | Actuellement émis. |
| SDT | prefix | letters | Landkreis Uckermark | Brandenburg | oui | Dérivé de Schwedt. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 03.04.2014. |
| SE | prefix | letters | Kreis Segeberg | Schleswig-Holstein | oui | Actuellement émis. |
| SEB | prefix | letters | Landkreis Sächsische Schweiz-Osterzgebirge | Sachsen | oui | Dérivé de Sebnitz. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 12.11.2012. |
| SEE | prefix | letters | Landkreis Märkisch-Oderland | Brandenburg | oui | Dérivé de Seelow. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 18.03.2013. |
| SEF | prefix | letters | Landkreis Neustadt an der Aisch-Bad Windsheim | Bayern | oui | Dérivé de Scheinfeld. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 10.07.2013. |
| SEL | prefix | letters | Landkreis Wunsiedel im Fichtelgebirge | Bayern | oui | Dérivé de Selb. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 10.07.2013. |
| SF | prefix | letters | Landkreis Sonthofen / Landkreis Oberallgäu | Bayern | non | En extinction (n'est plus émis depuis le 12.02.1979) ; gestion : autorité d'immatriculation Oberallgäu. |
| SFA | prefix | letters | Landkreis Soltau-Fallingbostel | Niedersachsen | non | En extinction (n'est plus émis depuis le 01.08.2011) ; gestion : autorité d'immatriculation de l'arrondissement Heidekreis. |
| SFB | prefix | letters | Landkreis Oberspreewald-Lausitz | Brandenburg | oui | Dérivé de Senftenberg. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 15.03.2013. |
| SFT | prefix | letters | Salzlandkreis | Sachsen-Anhalt | oui | Dérivé de Staßfurt. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 27.11.2012. |
| SG | prefix | letters | Stadt Solingen | Nordrhein-Westfalen | oui | Actuellement émis. |
| SGH | prefix | letters | Landkreis Mansfeld-Südharz | Sachsen-Anhalt | oui | Dérivé de Sangerhausen. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 27.11.2012. |
| SHA | prefix | letters | Landkreis Schwäbisch Hall | Baden-Württemberg | oui | Actuellement émis. |
| SHG | prefix | letters | Landkreis Schaumburg | Niedersachsen | oui | Dérivé de Stadthagen. |
| SHK | prefix | letters | Saale-Holzland-Kreis | Thüringen | oui | Actuellement émis. |
| SHL | prefix | letters | Stadt Suhl | Thüringen | oui | En extinction pour l'ancien arrondissement (gestion : autorité d'immatriculation Hildburghausen). |
| SI | prefix | letters | Kreis Siegen-Wittgenstein | Nordrhein-Westfalen | oui | Actuellement émis. |
| SIG | prefix | letters | Landkreis Sigmaringen | Baden-Württemberg | oui | Actuellement émis. |
| SIM | prefix | letters | Rhein-Hunsrück-Kreis | Rheinland-Pfalz | oui | Dérivé de Simmern. |
| SK | prefix | letters | Saalekreis | Sachsen-Anhalt | oui | Actuellement émis. |
| SL | prefix | letters | Kreis Schleswig-Flensburg | Schleswig-Holstein | oui | Actuellement émis. |
| SLE | prefix | letters | Kreis Düren / Kreis Euskirchen | Nordrhein-Westfalen | oui | Dérivé de Schleiden. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 20.02.2013. Utilisé par plusieurs districts d'immatriculation. |
| SLF | prefix | letters | Landkreis Saalfeld-Rudolstadt | Thüringen | oui | Actuellement émis. |
| SLG | prefix | letters | Landkreis Ravensburg / Landkreis Sigmaringen | Baden-Württemberg | oui | Dérivé de Saulgau. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 22.07.2020. Utilisé par plusieurs districts d'immatriculation. |
| SLK | prefix | letters | Salzlandkreis | Sachsen-Anhalt | oui | Actuellement émis. |
| SLN | prefix | letters | Landkreis Altenburger Land | Thüringen | oui | Dérivé de Schmölln. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 29.11.2012. |
| SLS | prefix | letters | Landkreis Saarlouis | Saarland | oui | Actuellement émis. |
| SLÜ | prefix | letters | Main-Kinzig-Kreis | Hessen | oui | Dérivé de Schlüchtern. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 02.01.2013. |
| SLZ | prefix | letters | Wartburgkreis | Thüringen | oui | Dérivé de Bad Salzungen. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 29.11.2012. |
| SM | prefix | letters | Landkreis Schmalkalden-Meiningen | Thüringen | oui | Actuellement émis. |
| SMÜ | prefix | letters | Landkreis Augsburg | Bayern | oui | Dérivé de Schwabmünchen. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 01.03.2017. |
| SN | prefix | letters | Stadt Schwerin | Mecklenburg-Vorpommern | oui | En extinction pour l'ancien arrondissement (gestion : autorité d'immatriculation Ludwigslust-Parchim). |
| SNH | prefix | letters | Rhein-Neckar-Kreis | Baden-Württemberg | oui | Dérivé de Sinsheim. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 01.10.2026. |
| SO | prefix | letters | Kreis Soest | Nordrhein-Westfalen | oui | Actuellement émis. |
| SOB | prefix | letters | Landkreis Neuburg-Schrobenhausen | Bayern | oui | Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 10.07.2013. |
| SOG | prefix | letters | Landkreis Weilheim-Schongau | Bayern | oui | Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 16.09.2013. |
| SOK | prefix | letters | Saale-Orla-Kreis | Thüringen | oui | Actuellement émis. |
| SOL | prefix | letters | Landkreis Soltau | Niedersachsen | non | En extinction (n'est plus émis depuis le 05.04.1978) ; gestion : autorité d'immatriculation Heidekreis. |
| SÖM | prefix | letters | Landkreis Sömmerda | Thüringen | oui | Actuellement émis. |
| SON | prefix | letters | Landkreis Sonneberg | Thüringen | oui | Actuellement émis. |
| SP | prefix | letters | Stadt Speyer | Rheinland-Pfalz | oui | En extinction pour l'ancien arrondissement (gestion : autorité d'immatriculation Rhein-Pfalz-Kreis). |
| SPB | prefix | letters | Landkreis Spree-Neiße | Brandenburg | oui | Dérivé de Spremberg. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 19.03.2013. |
| SPN | prefix | letters | Landkreis Spree-Neiße | Brandenburg | oui | Actuellement émis. |
| SPR | prefix | letters | Landkreis Springe | Niedersachsen | non | En extinction (n'est plus émis depuis le 01.03.1974) ; gestion : autorité d'immatriculation Region Hannover. Réintroduction annoncée dans la région de Hanovre (probablement en 2027), pas encore émis. |
| SR | prefix | letters | Landkreis Straubing-Bogen / Stadt Straubing | Bayern | oui | Utilisé par la ville et le district. |
| SRB | prefix | letters | Landkreis Märkisch-Oderland | Brandenburg | oui | Dérivé de Strausberg. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 18.03.2013. |
| SRO | prefix | letters | Saale-Holzland-Kreis | Thüringen | oui | Dérivé de Stadtroda. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 29.11.2012. |
| ST | prefix | letters | Kreis Steinfurt | Nordrhein-Westfalen | oui | Actuellement émis. |
| STA | prefix | letters | Landkreis Starnberg | Bayern | oui | Actuellement émis. |
| STB | prefix | letters | Landkreis Ludwigslust-Parchim | Mecklenburg-Vorpommern | oui | Dérivé de Sternberg. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 01.08.2013. |
| STD | prefix | letters | Landkreis Stade | Niedersachsen | oui | Actuellement émis. |
| STE | prefix | letters | Landkreis Lichtenfels | Bayern | oui | Dérivé de Staffelstein. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 16.07.2013. |
| STH | prefix | letters | Landkreis Schaumburg-Lippe | Niedersachsen | non | En extinction (n'est plus émis depuis le 05.04.1978) ; gestion : autorité d'immatriculation Schaumburg. |
| STL | prefix | letters | Erzgebirgskreis | Sachsen | oui | Dérivé de Stollberg. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 09.11.2012. |
| STO | prefix | letters | Landkreis Konstanz / Landkreis Sigmaringen | Baden-Württemberg | oui | Dérivé de Stockach. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 01.03.2021. Utilisé par plusieurs districts d'immatriculation. |
| SU | prefix | letters | Rhein-Sieg-Kreis | Nordrhein-Westfalen | oui | Dérivé de Siegburg. |
| SUL | prefix | letters | Landkreis Amberg-Sulzbach | Bayern | oui | Dérivé de Sulzbach-Rosenberg. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 12.07.2013. |
| SÜW | prefix | letters | Landkreis Südliche Weinstraße | Rheinland-Pfalz | oui | Actuellement émis. |
| SW | prefix | letters | Stadt Schweinfurt / Landkreis Schweinfurt | Bayern | oui | Utilisé par la ville et le district. |
| SWA | prefix | letters | Rheingau-Taunus-Kreis | Hessen | oui | Dérivé de Schwalbach. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 15.08.2013. |
| SY | prefix | letters | Landkreis Diepholz | Niedersachsen | oui | Dérivé de Syke. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 23.04.2018. |
| SZ | prefix | letters | Stadt Salzgitter | Niedersachsen | oui | Actuellement émis. |
| SZB | prefix | letters | Erzgebirgskreis | Sachsen | oui | Dérivé de Schwarzenberg. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 09.11.2012. |
| TBB | prefix | letters | Main-Tauber-Kreis | Baden-Württemberg | oui | Dérivé de Tauberbischofsheim. |
| TDO | prefix | letters | Landkreis Nordsachsen | Sachsen | oui | Dérivé de Torgau, Delitzsch, Oschatz. |
| TE | prefix | letters | Kreis Steinfurt | Nordrhein-Westfalen | oui | Dérivé de Tecklenburg. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 03.07.2013. |
| TET | prefix | letters | Landkreis Rostock | Mecklenburg-Vorpommern | oui | Dérivé de Teterow. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 18.03.2013. |
| TF | prefix | letters | Landkreis Teltow-Fläming | Brandenburg | oui | Actuellement émis. |
| TG | prefix | letters | Landkreis Nordsachsen | Sachsen | oui | Dérivé de Torgau. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 09.11.2012. |
| TIR | prefix | letters | Landkreis Tirschenreuth | Bayern | oui | Actuellement émis. |
| TO | prefix | letters | Landkreis Nordsachsen | Sachsen | oui | Dérivé de Torgau, Oschatz. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 09.11.2012. |
| TÖL | prefix | letters | Landkreis Bad Tölz-Wolfratshausen | Bayern | oui | Actuellement émis. |
| TÖN | prefix | letters | Kreis Eiderstedt | Schleswig-Holstein | non | En extinction (n'est plus émis depuis le 26.04.1970) ; gestion : autorité d'immatriculation de Frise-du-Nord. |
| TP | prefix | letters | Landkreis Uckermark | Brandenburg | oui | Dérivé de Templin. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 03.04.2014. |
| TR | prefix | letters | Stadt Trier / Landkreis Trier-Saarburg | Rheinland-Pfalz | oui | Utilisé par la ville et le district. |
| TS | prefix | letters | Landkreis Traunstein | Bayern | oui | Actuellement émis. |
| TT | prefix | letters | Bodenseekreis | Baden-Württemberg | oui | Dérivé de Tettnang. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 03.02.2020. |
| TÜ | prefix | letters | Landkreis Tübingen | Baden-Württemberg | oui | Actuellement émis. |
| TUT | prefix | letters | Landkreis Tuttlingen | Baden-Württemberg | oui | Actuellement émis. |
| ÜB | prefix | letters | Bodenseekreis / Landkreis Ravensburg / Landkreis Sigmaringen | Baden-Württemberg | oui | Dérivé de Überlingen. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 03.02.2020. Utilisé par plusieurs districts d'immatriculation. |
| UE | prefix | letters | Landkreis Uelzen | Niedersachsen | oui | Actuellement émis. |
| UEM | prefix | letters | Landkreis Vorpommern-Greifswald ohne die Stadt Greifswald | Mecklenburg-Vorpommern | oui | Dérivé de Ueckermünde. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 14.03.2013. |
| UER | prefix | letters | Landkreis Vorpommern-Greifswald | Mecklenburg-Vorpommern | non | Toujours fixé selon le KBA, mais n'est pas émis. Ancien code de l'arrondissement d'Uecker-Randow, en extinction. |
| UFF | prefix | letters | Landkreis Neustadt an der Aisch-Bad Windsheim | Bayern | oui | Dérivé de Uffenheim. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 10.07.2013. |
| UH | prefix | letters | Unstrut-Hainich-Kreis | Thüringen | oui | Actuellement émis. |
| UL | prefix | letters | Stadt Ulm / Alb-Donau-Kreis | Baden-Württemberg | oui | Utilisé par la ville et le district. |
| UM | prefix | letters | Landkreis Uckermark | Brandenburg | oui | Actuellement émis. |
| UN | prefix | letters | Kreis Unna | Nordrhein-Westfalen | oui | Actuellement émis. |
| USI | prefix | letters | Hochtaunuskreis | Hessen | oui | Dérivé de Usingen. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 02.01.2013. |
| V | prefix | letters | Vogtlandkreis | Sachsen | oui | Actuellement émis. |
| VAI | prefix | letters | Landkreis Ludwigsburg | Baden-Württemberg | oui | Dérivé de Vaihingen. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 14.07.2014. |
| VB | prefix | letters | Vogelsbergkreis | Hessen | oui | Actuellement émis. |
| VEC | prefix | letters | Landkreis Vechta | Niedersachsen | oui | Actuellement émis. |
| VER | prefix | letters | Landkreis Verden | Niedersachsen | oui | Actuellement émis. |
| VG | prefix | letters | Landkreis Vorpommern-Greifswald | Mecklenburg-Vorpommern | oui | Actuellement émis. |
| VIB | prefix | letters | Landkreis Landshut / Landkreis Mühldorf a.Inn / Landkreis Rottal-Inn | Bayern | oui | Dérivé de Vilsbiburg. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 10.07.2013. Utilisé par plusieurs districts d'immatriculation. |
| VIE | prefix | letters | Kreis Viersen | Nordrhein-Westfalen | oui | Actuellement émis. |
| VIT | prefix | letters | Landkreis Regen | Bayern | oui | Dérivé de Viechtach. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 01.03.2018. |
| VK | prefix | letters | Stadt Völklingen | Saarland | oui | Actuellement émis. |
| VL | prefix | letters | Landkreis Villingen | Baden-Württemberg | non | En extinction (n'est plus émis depuis le 01.01.1972) ; gestion : autorité d'immatriculation Schwarzwald-Baar-Kreis. |
| VOF | prefix | letters | Landkreis Vilshofen | Bayern | non | En extinction (n'est plus émis depuis le 01.05.1973) ; gestion : autorités d'immatriculation Passau et Deggendorf. |
| VOH | prefix | letters | Landkreis Neustadt an der Waldnaab | Bayern | oui | Dérivé de Vohenstrauß. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 10.07.2013. |
| VR | prefix | letters | Landkreis Vorpommern-Rügen ohne die Stadt Stralsund | Mecklenburg-Vorpommern | oui | Actuellement émis. |
| VS | prefix | letters | Schwarzwald-Baar-Kreis | Baden-Württemberg | oui | Dérivé de Villingen-Schwenningen. |
| W | prefix | letters | Stadt Wuppertal | Nordrhein-Westfalen | oui | Actuellement émis. |
| WA | prefix | letters | Landkreis Waldeck-Frankenberg | Hessen | oui | Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 04.11.2013. |
| WAF | prefix | letters | Kreis Warendorf | Nordrhein-Westfalen | oui | Actuellement émis. |
| WAK | prefix | letters | Wartburgkreis | Thüringen | oui | Actuellement émis. |
| WAN | prefix | letters | Stadt Herne | Nordrhein-Westfalen | oui | Dérivé de Wanne. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 12.12.2012. |
| WAR | prefix | letters | Kreis Höxter | Nordrhein-Westfalen | oui | Dérivé de Warburg. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 08.11.2019. |
| WAT | prefix | letters | Stadt Bochum | Nordrhein-Westfalen | oui | Dérivé de Wattenscheid. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 14.11.2012. |
| WB | prefix | letters | Landkreis Wittenberg | Sachsen-Anhalt | oui | Actuellement émis. |
| WBG | prefix | letters | Stadt Wolfsburg | Niedersachsen | non | Fixé selon le KBA, mais n'est pas émis (Wolfsburg utilise WOB). |
| WBS | prefix | letters | Landkreis Eichsfeld | Thüringen | oui | Dérivé de Worbis. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 29.11.2012. |
| WD | prefix | letters | Kreis Wiedenbrück | Nordrhein-Westfalen | non | En extinction (n'est plus émis depuis le 01.01.1973) ; gestion : autorité d'immatriculation Gütersloh. |
| WDA | prefix | letters | Landkreis Zwickau | Sachsen | oui | Dérivé de Werdau. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 09.11.2012. |
| WE | prefix | letters | Stadt Weimar | Thüringen | oui | En extinction pour l'ancien arrondissement (gestion : autorité d'immatriculation Weimarer Land). |
| WEB | prefix | letters | Oberwesterwaldkreis | Rheinland-Pfalz | non | En extinction (n'est plus émis depuis le 16.03.1974) ; gestion : autorité d'immatriculation Westerwaldkreis. |
| WEG | prefix | letters | Landkreis Wegscheid | Bayern | non | En extinction (n'est plus émis depuis le 01.05.1973) ; gestion : autorité d'immatriculation Passau. |
| WEL | prefix | letters | Landkreis Limburg-Weilburg | Hessen | oui | Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 02.01.2013. |
| WEM | prefix | letters | Landkreis Wesermünde | Niedersachsen | non | En extinction (n'est plus émis depuis le 05.04.1978) ; gestion : autorité d'immatriculation Cuxhaven. |
| WEN | prefix | letters | Stadt Weiden in der Oberpfalz | Bayern | oui | Actuellement émis. |
| WER | prefix | letters | Landkreis Augsburg / Landkreis Dillingen an der Donau | Bayern | oui | Dérivé de Wertingen. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 10.07.2013. Utilisé par plusieurs districts d'immatriculation. |
| WES | prefix | letters | Kreis Wesel | Nordrhein-Westfalen | oui | Actuellement émis. |
| WF | prefix | letters | Landkreis Wolfenbüttel | Niedersachsen | oui | Actuellement émis. |
| WG | prefix | letters | Landkreis Ravensburg | Baden-Württemberg | oui | Dérivé de Wangen. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 22.07.2020. |
| WHV | prefix | letters | Stadt Wilhelmshaven | Niedersachsen | oui | Actuellement émis. |
| WI | prefix | letters | Stadt Wiesbaden | Hessen | oui | Actuellement émis. |
| WIL | prefix | letters | Landkreis Bernkastel-Wittlich | Rheinland-Pfalz | oui | Actuellement émis. |
| WIS | prefix | letters | Landkreis Nordwestmecklenburg ohne die Stadt Wismar | Mecklenburg-Vorpommern | oui | Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 02.04.2013. |
| WIT | prefix | letters | Ennepe-Ruhr-Kreis | Nordrhein-Westfalen | oui | Dérivé de Witten. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 14.11.2012. |
| WIZ | prefix | letters | Werra-Meißner-Kreis | Hessen | oui | Dérivé de Witzenhausen. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 16.09.2013. |
| WK | prefix | letters | Landkreis Ostprignitz-Ruppin | Brandenburg | oui | Dérivé de Wittstock. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 18.03.2013. |
| WL | prefix | letters | Landkreis Harburg | Niedersachsen | oui | Dérivé de Winsen (Luhe). |
| WLG | prefix | letters | Landkreis Vorpommern-Greifswald ohne die Stadt Greifswald | Mecklenburg-Vorpommern | oui | Dérivé de Wolgast. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 14.03.2013. |
| WM | prefix | letters | Landkreis Weilheim-Schongau | Bayern | oui | Actuellement émis. |
| WMS | prefix | letters | Landkreis Börde | Sachsen-Anhalt | oui | Dérivé de Wolmirstedt. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 27.11.2012. |
| WN | prefix | letters | Rems-Murr-Kreis | Baden-Württemberg | oui | Dérivé de Waiblingen. |
| WND | prefix | letters | Landkreis St. Wendel | Saarland | oui | Actuellement émis. |
| WO | prefix | letters | Stadt Worms | Rheinland-Pfalz | oui | Actuellement émis. |
| WOB | prefix | letters | Stadt Wolfsburg | Niedersachsen | oui | Actuellement émis. |
| WOH | prefix | letters | Landkreis Kassel | Hessen | oui | Dérivé de Wolfhagen. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 02.01.2013. |
| WOL | prefix | letters | Landkreis Freudenstadt / Ortenaukreis | Baden-Württemberg | oui | Dérivé de Wolfach. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 31.03.2014. Utilisé par plusieurs districts d'immatriculation. |
| WOR | prefix | letters | Landkreis Bad Tölz-Wolfratshausen / Landkreis München / Landkreis Starnberg | Bayern | oui | Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 10.07.2013. Utilisé par plusieurs districts d'immatriculation. |
| WOS | prefix | letters | Landkreis Freyung-Grafenau | Bayern | oui | Dérivé de Wolfstein. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 10.07.2013. |
| WR | prefix | letters | Landkreis Harz | Sachsen-Anhalt | oui | Dérivé de Wernigerode. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 27.11.2012. |
| WRN | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | oui | Dérivé de Waren. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 18.03.2013. |
| WS | prefix | letters | Landkreis Mühldorf a.Inn / Landkreis Rosenheim | Bayern | oui | Dérivé de Wasserburg. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 10.07.2013. Utilisé par plusieurs districts d'immatriculation. |
| WSF | prefix | letters | Burgenlandkreis | Sachsen-Anhalt | oui | Dérivé de Weißenfels. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 27.11.2012. |
| WST | prefix | letters | Landkreis Ammerland | Niedersachsen | oui | Dérivé de Westerstede. |
| WSW | prefix | letters | Landkreis Görlitz | Sachsen | oui | Dérivé de Weißwasser. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 09.11.2012. |
| WT | prefix | letters | Landkreis Waldshut | Baden-Württemberg | oui | Actuellement émis. |
| WTL | prefix | letters | Landkreis Osnabrück | Niedersachsen | oui | Dérivé de Wittlage. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 11.06.2018. |
| WTM | prefix | letters | Landkreis Wittmund | Niedersachsen | oui | Actuellement émis. |
| WÜ | prefix | letters | Stadt Würzburg / Landkreis Würzburg | Bayern | oui | Utilisé par la ville et le district. |
| WUG | prefix | letters | Landkreis Weißenburg-Gunzenhausen | Bayern | oui | Actuellement émis. |
| WÜM | prefix | letters | Landkreis Cham | Bayern | oui | Dérivé de Waldmünchen. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 10.07.2013. |
| WUN | prefix | letters | Landkreis Wunsiedel im Fichtelgebirge | Bayern | oui | Actuellement émis. |
| WUR | prefix | letters | Landkreis Leipzig | Sachsen | oui | Dérivé de Wurzen. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 09.11.2012. |
| WW | prefix | letters | Westerwaldkreis | Rheinland-Pfalz | oui | Actuellement émis. |
| WZ | prefix | letters | Lahn-Dill-Kreis | Hessen | oui | Dérivé de Wetzlar. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 01.07.2012. |
| WZL | prefix | letters | Landkreis Börde | Sachsen-Anhalt | oui | Dérivé de Wanzleben. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 27.11.2012. |
| Z | prefix | letters | Landkreis Zwickau | Sachsen | oui | Actuellement émis. |
| ZE | prefix | letters | Landkreis Anhalt-Bitterfeld | Sachsen-Anhalt | oui | Dérivé de Zerbst. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 27.11.2012. |
| ZEL | prefix | letters | Landkreis Cochem-Zell | Rheinland-Pfalz | oui | Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 15.11.2012. |
| ZI | prefix | letters | Landkreis Görlitz | Sachsen | oui | Dérivé de Zittau. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 09.11.2012. |
| ZIG | prefix | letters | Schwalm-Eder-Kreis | Hessen | oui | Dérivé de Ziegenhain. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 16.03.2015. |
| ZP | prefix | letters | Erzgebirgskreis | Sachsen | oui | Dérivé de Zschopau. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 09.11.2012. |
| ZR | prefix | letters | Landkreis Greiz | Thüringen | oui | Dérivé de Zeulenroda. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 29.11.2012. |
| ZS | prefix | letters | Landkreis Teltow-Fläming | Brandenburg | oui | Dérivé de Zossen. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 03.03.2025. |
| ZW | prefix | letters | Stadt Zweibrücken / Landkreis Südwestpfalz | Rheinland-Pfalz | oui | Utilisé par la ville et le district. |
| ZZ | prefix | letters | Burgenlandkreis | Sachsen-Anhalt | oui | Dérivé de Zeitz. Ancien code réactivé (libéralisation des immatriculations), émis de nouveau depuis le 27.11.2012. |
