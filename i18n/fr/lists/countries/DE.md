# Allemagne (DE)

- Continent : Europe
- Entrées : 769 (714 actives, 55 inactives)
- Données : [`DE.json`](../../data/countries/DE.json)
- Notes : [`DE.md`](../../notes/DE.md)
- Sources : [`DE.md`](../../sources/DE.md)

## Informations complémentaires

# Allemagne (DE)

## Système

- Le code distinctif (1–3 lettres, pouvant comporter Ä, Ö, Ü) figure en tête et désigne le district d'immatriculation (arrondissement ou ville-arrondissement).
- Depuis le 1er novembre 2012, un district peut attribuer plusieurs codes (libéralisation des plaques d'immatriculation, « anciens codes d'immatriculation »). Un code peut aussi appartenir à plusieurs districts.

## État des données

769 codes : 714 actifs, 55 inactifs.

- Inactifs : 52 codes en voie de retrait, ainsi qu'OVP, UER et WBG (fixés selon le KBA, mais non attribués).
- 28 codes actifs sont par ailleurs en voie de retrait dans un ancien arrondissement (par ex. AM, C, L, HZ). Cela est indiqué dans `notes`.

## Modélisation

- Un objet par code. Lorsque plusieurs districts sont concernés, ils figurent dans `region_name`, séparés par « / » ; pour BK, deux Länder figurent également dans `parent_region`.
- Les suppressions passées, dans certains anciens arrondissements, d'un code encore actif aujourd'hui (hormis celles mentionnées par le KBA) ne sont pas enregistrées.

## Cas particuliers

- SNH : de nouveau actif depuis le 01.10.2026 (encore en voie de retrait dans la liste du KBA du 16.04.2026).
- VIB : ajout de l'arrondissement de Mühldorf a.Inn (attribution attestée depuis le 02.01.2019, absent de la liste du KBA).
- MU (arrondissement de Munich, depuis le 19.01.2026) et MUC (ville de Munich) sont de nouveaux codes.
- BU, SPR, NRÜ : retour annoncé pour 2027 dans la Region Hannover ; encore `is_active: false`.

## Exclus

- Plaques fédérales, plaques des Länder, plaques de police, militaires et diplomatiques (BD, BP, BW, BWL, BYL, BBL, HEL, LSA, LSN, MVL, NL, NRW, RPL, SAL, SH, THL, THW, X, Y, 0).
- ROH (Rotenburg in Hannover) : toutes les plaques ont été échangées en 1995.
- Plaques antérieures à 1956 et plaques de la RDA.
- « AG » : entrée vide dans une liste de Wikipédia, sans attestation.

## Lacunes

- La liste la plus récente du KBA (état au 05.12.2026) n'a pas pu être consultée. C'est le texte de l'édition du 16.04.2026 qui a été utilisé ; seule la section A a été comparée à la version du 05.12.2026 (identique).
- Les données relatives à la réintroduction et à la suppression, ainsi que les mentions « Dérivé du nom », proviennent uniquement de Wikipédia.

## Sources

# Sources DE (consultées le 30.12.2026)

## Officiel

- KBA, « Kfz-Kennzeichen und auslaufende Kennzeichen in Deutschland », état au 16.04.2026 : https://www.kba.de/SharedDocs/Downloads/DE/Presse/kfz_kennzeichenliste_faltblatt.pdf?__blob=publicationFile&v=24
- KBA, vue d'ensemble de A à Z, état au 05.12.2026 (seule la section A a pu être consultée) : https://www.kba.de/DE/Service/Kennzeichen/kennzeichen_node.html
- Bundesanzeiger, DT et LE (extrait de recherche) : https://www.bundesanzeiger.de/pub/publication/f3Kk9pI19sEw8ShV1dx/content/f3Kk9pI19sEw8ShV1dx/BAnz%20AT%2004.05.2026%20B3.pdf
- Rhein-Neckar-Kreis, SNH : https://www.rhein-neckar-kreis.de/altkennzeichen-snh-ist-zurueck
- Landkreis München, MU : https://www.landkreis-muenchen.de/artikel/start-fuer-mu-neues-kfz-kennzeichen-ab-januar/

## Wikipédia (de)

- https://de.wikipedia.org/wiki/Liste_der_Kfz-Kennzeichen_in_Deutschland
- https://de.wikipedia.org/wiki/Liste_aller_Kfz-Kennzeichen_der_Bundesrepublik_Deutschland
- https://de.wikipedia.org/wiki/Liste_der_deutschen_Kfz-Kennzeichen,_die_nicht_mehr_ausgegeben_werden
- https://de.wikipedia.org/wiki/G%C3%BCltigkeitsbeginn_der_deutschen_Kfz-Kennzeichen
- https://de.wikipedia.org/wiki/Kennzeichenliberalisierung

## Presse

- VIB dans l'arrondissement de Mühldorf : https://news.muehldorf-tv.de/Newsarchiv/news2019/201901/MT_G0119001.html
- BU, SPR, NRÜ : https://www.radio-hannover.de/hannover-news/springe-neustadt-burgdorf-gruenes-licht-fuer-altkennzeichen

## Codes d'immatriculation

| Code | Position | Type | Région | Région de rattachement | Actif | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| A | prefix | letters | Stadt Augsburg / Landkreis Augsburg | Bayern | oui | Utilisé par la ville et l'arrondissement. |
| AA | prefix | letters | Ostalbkreis | Baden-Württemberg | oui | Dérivé du nom Aalen. |
| AB | prefix | letters | Stadt Aschaffenburg / Landkreis Aschaffenburg | Bayern | oui | Utilisé par la ville et l'arrondissement. |
| ABG | prefix | letters | Landkreis Altenburger Land | Thüringen | oui | Actuellement attribué. |
| ABI | prefix | letters | Landkreis Anhalt-Bitterfeld | Sachsen-Anhalt | oui | Actuellement attribué. |
| AC | prefix | letters | Städteregion Aachen | Nordrhein-Westfalen | oui | Actuellement attribué. |
| AE | prefix | letters | Vogtlandkreis | Sachsen | oui | Dérivé du nom Auerbach. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 09.11.2012. |
| AH | prefix | letters | Kreis Borken | Nordrhein-Westfalen | oui | Dérivé du nom Ahaus. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 01.02.2013. |
| AIB | prefix | letters | Landkreis München / Landkreis Rosenheim | Bayern | oui | Dérivé du nom Bad Aibling. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10.07.2013. Utilisé par plusieurs districts d'immatriculation. |
| AIC | prefix | letters | Landkreis Aichach-Friedberg | Bayern | oui | Actuellement attribué. |
| AK | prefix | letters | Landkreis Altenkirchen (Westerwald) | Rheinland-Pfalz | oui | Actuellement attribué. |
| AL | prefix | letters | Landkreis Altena | Nordrhein-Westfalen | non | En voie de retrait (n'est plus attribué depuis le 01.01.1969) ; gestion : autorité d'immatriculation Märkischer Kreis. |
| ALF | prefix | letters | Landkreis Hildesheim | Niedersachsen | oui | Dérivé du nom Alfeld. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 15.11.2012. |
| ALS | prefix | letters | Landkreis Alsfeld | Hessen | non | En voie de retrait (n'est plus attribué depuis le 12.02.1979) ; gestion : autorité d'immatriculation Vogelsbergkreis. |
| ALZ | prefix | letters | Landkreis Aschaffenburg | Bayern | oui | Dérivé du nom Alzenau. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 11.07.2013. |
| AM | prefix | letters | Stadt Amberg | Bayern | oui | En voie de retrait pour l'ancien arrondissement (gestion : autorité d'immatriculation Amberg-Sulzbach). |
| AN | prefix | letters | Stadt Ansbach / Landkreis Ansbach | Bayern | oui | Utilisé par la ville et l'arrondissement. |
| ANA | prefix | letters | Erzgebirgskreis | Sachsen | oui | Dérivé du nom Annaberg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 09.11.2012. |
| ANG | prefix | letters | Landkreis Uckermark | Brandenburg | oui | Dérivé du nom Angermünde. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 03.04.2014. |
| ANK | prefix | letters | Landkreis Vorpommern-Greifswald ohne die Stadt Greifswald | Mecklenburg-Vorpommern | oui | Dérivé du nom Anklam. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 14.03.2013. |
| AÖ | prefix | letters | Landkreis Altötting | Bayern | oui | Actuellement attribué. |
| AP | prefix | letters | Landkreis Weimarer Land | Thüringen | oui | Dérivé du nom Apolda. |
| APD | prefix | letters | Landkreis Weimarer Land | Thüringen | oui | Dérivé du nom Apolda. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 29.11.2012. |
| AR | prefix | letters | Kreis Arnsberg | Nordrhein-Westfalen | non | En voie de retrait (n'est plus attribué depuis le 01.01.1975) ; gestion : autorité d'immatriculation Hochsauerlandkreis. |
| ARN | prefix | letters | Ilm-Kreis | Thüringen | oui | Dérivé du nom Arnstadt. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 29.11.2012. |
| ART | prefix | letters | Kyffhäuserkreis | Thüringen | oui | Dérivé du nom Artern. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 29.11.2012. |
| AS | prefix | letters | Landkreis Amberg-Sulzbach | Bayern | oui | Actuellement attribué. |
| ASD | prefix | letters | Landkreis Aschendorf-Hümmling | Niedersachsen | non | En voie de retrait (n'est plus attribué depuis le 05.04.1978) ; gestion : autorité d'immatriculation Emsland. |
| ASL | prefix | letters | Salzlandkreis | Sachsen-Anhalt | oui | Dérivé du nom Aschersleben. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27.11.2012. |
| ASZ | prefix | letters | Erzgebirgskreis | Sachsen | oui | Dérivé du nom Aue, Schwarzenberg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 09.11.2012. |
| AT | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | oui | Dérivé du nom Altentreptow. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 18.03.2013. |
| AU | prefix | letters | Erzgebirgskreis | Sachsen | oui | Dérivé du nom Aue. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 09.11.2012. |
| AUR | prefix | letters | Landkreis Aurich | Niedersachsen | oui | Actuellement attribué. |
| AW | prefix | letters | Landkreis Ahrweiler | Rheinland-Pfalz | oui | Actuellement attribué. |
| AZ | prefix | letters | Landkreis Alzey-Worms | Rheinland-Pfalz | oui | Actuellement attribué. |
| AZE | prefix | letters | Landkreis Anhalt-Bitterfeld | Sachsen-Anhalt | oui | Dérivé du nom Anhalt-Zerbst. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27.11.2012. |
| B | prefix | letters | Berlin | Berlin | oui | Actuellement attribué. |
| BA | prefix | letters | Stadt Bamberg / Landkreis Bamberg | Bayern | oui | Utilisé par la ville et l'arrondissement. |
| BAD | prefix | letters | Stadt Baden-Baden | Baden-Württemberg | oui | Actuellement attribué. |
| BAR | prefix | letters | Landkreis Barnim | Brandenburg | oui | Actuellement attribué. |
| BB | prefix | letters | Landkreis Böblingen | Baden-Württemberg | oui | Actuellement attribué. |
| BBG | prefix | letters | Salzlandkreis | Sachsen-Anhalt | oui | Dérivé du nom Bernburg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27.11.2012. |
| BC | prefix | letters | Landkreis Biberach | Baden-Württemberg | oui | Actuellement attribué. |
| BCH | prefix | letters | Neckar-Odenwald-Kreis | Baden-Württemberg | oui | Dérivé du nom Buchen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 25.02.2013. |
| BE | prefix | letters | Kreis Warendorf | Nordrhein-Westfalen | oui | Dérivé du nom Beckum. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 22.04.2014. |
| BED | prefix | letters | Landkreis Mittelsachsen | Sachsen | oui | Dérivé du nom Brand-Erbisdorf. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 09.11.2012. |
| BEI | prefix | letters | Landkreis Beilngries | Bayern | non | En voie de retrait (n'est plus attribué depuis le 04.08.1974) ; gestion : autorité d'immatriculation Eichstätt. |
| BEL | prefix | letters | Landkreis Potsdam-Mittelmark | Brandenburg | oui | Dérivé du nom Bad Belzig. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 05.11.2025. |
| BER | prefix | letters | Landkreis Barnim | Brandenburg | oui | Dérivé du nom Bernau. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 19.03.2013. |
| BF | prefix | letters | Kreis Steinfurt | Nordrhein-Westfalen | oui | Dérivé du nom Burgsteinfurt. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 03.07.2013. |
| BGD | prefix | letters | Landkreis Berchtesgadener Land | Bayern | oui | Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 15.09.2016. |
| BGL | prefix | letters | Landkreis Berchtesgadener Land | Bayern | oui | Actuellement attribué. |
| BH | prefix | letters | Ortenaukreis / Landkreis Rastatt | Baden-Württemberg | oui | Dérivé du nom Bühl. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 09.12.2013. Utilisé par plusieurs districts d'immatriculation. |
| BI | prefix | letters | Stadt Bielefeld | Nordrhein-Westfalen | oui | Actuellement attribué. |
| BID | prefix | letters | Landkreis Marburg-Biedenkopf | Hessen | oui | Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 02.01.2013. |
| BIN | prefix | letters | Landkreis Mainz-Bingen | Rheinland-Pfalz | oui | Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 15.11.2012. |
| BIR | prefix | letters | Landkreis Birkenfeld | Rheinland-Pfalz | oui | Actuellement attribué. |
| BIT | prefix | letters | Eifelkreis Bitburg-Prüm | Rheinland-Pfalz | oui | Actuellement attribué. |
| BIW | prefix | letters | Landkreis Bautzen | Sachsen | oui | Dérivé du nom Bischofswerda. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 09.11.2012. |
| BK | prefix | letters | Rems-Murr-Kreis / Landkreis Schwäbisch Hall / Landkreis Börde | Baden-Württemberg / Sachsen-Anhalt | oui | Code de l'arrondissement de Börde depuis le 01.10.2007 ; en tant qu'ancien code d'immatriculation de Backnang, de retour dans le Rems-Murr-Kreis depuis le 02.12.2013 et également dans l'arrondissement de Schwäbisch Hall depuis le 01.09.2018. |
| BKS | prefix | letters | Landkreis Bernkastel-Wittlich | Rheinland-Pfalz | oui | Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 26.11.2012. |
| BL | prefix | letters | Zollernalbkreis | Baden-Württemberg | oui | Dérivé du nom Balingen. |
| BLB | prefix | letters | Kreis Siegen-Wittgenstein | Nordrhein-Westfalen | oui | Dérivé du nom Bad Berleburg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 13.11.2012. |
| BLK | prefix | letters | Burgenlandkreis | Sachsen-Anhalt | oui | Actuellement attribué. |
| BM | prefix | letters | Rhein-Erft-Kreis | Nordrhein-Westfalen | oui | Dérivé du nom Bergheim. |
| BN | prefix | letters | Stadt Bonn | Nordrhein-Westfalen | oui | Actuellement attribué. |
| BNA | prefix | letters | Landkreis Leipzig | Sachsen | oui | Dérivé du nom Borna. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 09.11.2012. |
| BO | prefix | letters | Stadt Bochum | Nordrhein-Westfalen | oui | Actuellement attribué. |
| BÖ | prefix | letters | Landkreis Börde | Sachsen-Anhalt | oui | Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27.11.2012. |
| BOG | prefix | letters | Landkreis Straubing-Bogen | Bayern | oui | Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 02.07.2018. |
| BOH | prefix | letters | Kreis Borken | Nordrhein-Westfalen | oui | Dérivé du nom Bocholt. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 01.02.2013. |
| BOR | prefix | letters | Kreis Borken | Nordrhein-Westfalen | oui | Actuellement attribué. |
| BOT | prefix | letters | Stadt Bottrop | Nordrhein-Westfalen | oui | Actuellement attribué. |
| BR | prefix | letters | Landkreis Karlsruhe | Baden-Württemberg | oui | Dérivé du nom Bruchsal. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 03.02.2025. |
| BRA | prefix | letters | Landkreis Wesermarsch | Niedersachsen | oui | Dérivé du nom Brake. |
| BRB | prefix | letters | Stadt Brandenburg an der Havel | Brandenburg | oui | En voie de retrait pour l'ancien arrondissement (gestion : autorité d'immatriculation Potsdam-Mittelmark). |
| BRG | prefix | letters | Landkreis Jerichower Land | Sachsen-Anhalt | oui | Dérivé du nom Burg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27.11.2012. |
| BRI | prefix | letters | Kreis Brilon | Nordrhein-Westfalen | non | En voie de retrait (n'est plus attribué depuis le 01.01.1975) ; gestion : autorité d'immatriculation Hochsauerlandkreis. |
| BRK | prefix | letters | Landkreis Bad Kissingen | Bayern | oui | Dérivé du nom Bad Brückenau. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10.07.2013. |
| BRL | prefix | letters | Landkreis Goslar | Niedersachsen | oui | Dérivé du nom Braunlage. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 15.11.2012. |
| BRV | prefix | letters | Landkreis Rotenburg (Wümme) | Niedersachsen | oui | Dérivé du nom Bremervörde. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 15.11.2012. |
| BS | prefix | letters | Stadt Braunschweig | Niedersachsen | oui | Actuellement attribué. |
| BSB | prefix | letters | Landkreis Osnabrück | Niedersachsen | oui | Dérivé du nom Bersenbrück. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 11.06.2018. |
| BSK | prefix | letters | Landkreis Oder-Spree | Brandenburg | oui | Dérivé du nom Beeskow. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 01.09.2017. |
| BT | prefix | letters | Stadt Bayreuth / Landkreis Bayreuth | Bayern | oui | Utilisé par la ville et l'arrondissement. |
| BTF | prefix | letters | Landkreis Anhalt-Bitterfeld | Sachsen-Anhalt | oui | Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27.11.2012. |
| BU | prefix | letters | Landkreis Burgdorf | Niedersachsen | non | En voie de retrait (n'est plus attribué depuis le 01.03.1974) ; gestion : autorité d'immatriculation Region Hannover. Réintroduction annoncée dans la Region Hannover (prévue pour 2027), pas encore attribué. |
| BÜD | prefix | letters | Wetteraukreis | Hessen | oui | Dérivé du nom Büdingen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 02.01.2013. |
| BUL | prefix | letters | Landkreis Amberg-Sulzbach / Landkreis Schwandorf | Bayern | oui | Dérivé du nom Burglengenfeld. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10.07.2013. Utilisé par plusieurs districts d'immatriculation. |
| BÜR | prefix | letters | Kreis Paderborn | Nordrhein-Westfalen | oui | Dérivé du nom Büren. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 24.11.2014. |
| BÜS | prefix | letters | Gemeinde Büsingen am Hochrhein | Baden-Württemberg | oui | Uniquement la commune de Büsingen am Hochrhein (exclave allemande en Suisse). |
| BÜZ | prefix | letters | Landkreis Rostock | Mecklenburg-Vorpommern | oui | Dérivé du nom Bützow. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 18.03.2013. |
| BZ | prefix | letters | Landkreis Bautzen | Sachsen | oui | Actuellement attribué. |
| BZA | prefix | letters | Landkreis Bergzabern | Rheinland-Pfalz | non | En voie de retrait (n'est plus attribué depuis le 07.06.1969) ; gestion : autorité d'immatriculation Südliche Weinstraße. |
| C | prefix | letters | Stadt Chemnitz | Sachsen | oui | En voie de retrait pour l'ancien arrondissement (gestion : autorité d'immatriculation Zwickau). |
| CA | prefix | letters | Landkreis Oberspreewald-Lausitz | Brandenburg | oui | Dérivé du nom Calau. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 15.03.2013. |
| CAS | prefix | letters | Kreis Recklinghausen | Nordrhein-Westfalen | oui | Dérivé du nom Castrop. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 13.11.2012. |
| CB | prefix | letters | Stadt Cottbus | Brandenburg | oui | En voie de retrait pour l'ancien arrondissement (gestion : autorité d'immatriculation Spree-Neiße). |
| CE | prefix | letters | Landkreis Celle | Niedersachsen | oui | Actuellement attribué. |
| CHA | prefix | letters | Landkreis Cham | Bayern | oui | Actuellement attribué. |
| CLP | prefix | letters | Landkreis Cloppenburg | Niedersachsen | oui | Actuellement attribué. |
| CLZ | prefix | letters | Landkreis Goslar | Niedersachsen | oui | Dérivé du nom Clausthal-Zellerfeld. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 15.11.2012. |
| CO | prefix | letters | Stadt Coburg / Landkreis Coburg | Bayern | oui | Utilisé par la ville et l'arrondissement. Attribué par le Zweckverband Zulassungsstelle Coburg. |
| COC | prefix | letters | Landkreis Cochem-Zell | Rheinland-Pfalz | oui | Actuellement attribué. |
| COE | prefix | letters | Kreis Coesfeld | Nordrhein-Westfalen | oui | Actuellement attribué. |
| CR | prefix | letters | Landkreis Schwäbisch Hall | Baden-Württemberg | oui | Dérivé du nom Crailsheim. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 28.03.2014. |
| CUX | prefix | letters | Landkreis Cuxhaven | Niedersachsen | oui | Actuellement attribué. |
| CW | prefix | letters | Landkreis Calw | Baden-Württemberg | oui | Actuellement attribué. |
| D | prefix | letters | Stadt Düsseldorf | Nordrhein-Westfalen | oui | Actuellement attribué. |
| DA | prefix | letters | Stadt Darmstadt / Landkreis Darmstadt-Dieburg | Hessen | oui | Utilisé par la ville et l'arrondissement. |
| DAH | prefix | letters | Landkreis Dachau | Bayern | oui | Actuellement attribué. |
| DAN | prefix | letters | Landkreis Lüchow-Dannenberg | Niedersachsen | oui | Actuellement attribué. |
| DAU | prefix | letters | Landkreis Vulkaneifel | Rheinland-Pfalz | oui | Dérivé du nom Daun. |
| DBR | prefix | letters | Landkreis Rostock | Mecklenburg-Vorpommern | oui | Dérivé du nom Doberan. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 18.03.2013. |
| DD | prefix | letters | Stadt Dresden | Sachsen | oui | Également utilisé par la police de Saxe. |
| DE | prefix | letters | Stadt Dessau-Roßlau | Sachsen-Anhalt | oui | Actuellement attribué. |
| DEG | prefix | letters | Landkreis Deggendorf | Bayern | oui | Actuellement attribué. |
| DEL | prefix | letters | Stadt Delmenhorst | Niedersachsen | oui | Actuellement attribué. |
| DGF | prefix | letters | Landkreis Dingolfing-Landau | Bayern | oui | Actuellement attribué. |
| DH | prefix | letters | Landkreis Diepholz | Niedersachsen | oui | Actuellement attribué. |
| DI | prefix | letters | Landkreis Darmstadt-Dieburg | Hessen | oui | Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 02.01.2013. |
| DIL | prefix | letters | Lahn-Dill-Kreis | Hessen | oui | Dérivé du nom Dillenburg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 02.05.2014. |
| DIN | prefix | letters | Kreis Wesel | Nordrhein-Westfalen | oui | Dérivé du nom Dinslaken. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 03.12.2012. |
| DIZ | prefix | letters | Rhein-Lahn-Kreis | Rheinland-Pfalz | oui | Dérivé du nom Diez. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 08.07.2013. |
| DKB | prefix | letters | Landkreis Ansbach | Bayern | oui | Dérivé du nom Dinkelsbühl. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10.07.2013. |
| DL | prefix | letters | Landkreis Mittelsachsen | Sachsen | oui | Dérivé du nom Döbeln. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 09.11.2012. |
| DLG | prefix | letters | Landkreis Dillingen an der Donau | Bayern | oui | Actuellement attribué. |
| DM | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | oui | Dérivé du nom Demmin. Peut être choisi depuis le 22.07.2013 dans le cadre de la libéralisation des plaques d'immatriculation. |
| DN | prefix | letters | Kreis Düren | Nordrhein-Westfalen | oui | Actuellement attribué. |
| DO | prefix | letters | Stadt Dortmund | Nordrhein-Westfalen | oui | Actuellement attribué. |
| DON | prefix | letters | Landkreis Donau-Ries | Bayern | oui | Dérivé du nom Donauwörth. |
| DS | prefix | letters | Schwarzwald-Baar-Kreis | Baden-Württemberg | oui | Dérivé du nom Donaueschingen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 16.09.2024. |
| DT | prefix | letters | Kreis Lippe | Nordrhein-Westfalen | oui | Dérivé du nom Detmold. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 25.04.2026. |
| DU | prefix | letters | Stadt Duisburg | Nordrhein-Westfalen | oui | Actuellement attribué. |
| DUD | prefix | letters | Landkreis Göttingen ohne die Stadt Göttingen | Niedersachsen | oui | Dérivé du nom Duderstadt. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 15.11.2012. |
| DÜW | prefix | letters | Landkreis Bad Dürkheim | Rheinland-Pfalz | oui | Actuellement attribué. |
| DW | prefix | letters | Landkreis Sächsische Schweiz-Osterzgebirge | Sachsen | oui | Dérivé du nom Dippoldiswalde. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 12.11.2012. |
| DZ | prefix | letters | Landkreis Nordsachsen | Sachsen | oui | Dérivé du nom Delitzsch. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 09.11.2012. |
| E | prefix | letters | Stadt Essen | Nordrhein-Westfalen | oui | Actuellement attribué. |
| EA | prefix | letters | Wartburgkreis | Thüringen | oui | Dérivé du nom Eisenach. Peut être choisi depuis le 01.07.2021 dans le cadre de la libéralisation des plaques d'immatriculation. |
| EB | prefix | letters | Landkreis Nordsachsen | Sachsen | oui | Dérivé du nom Eilenburg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 09.11.2012. |
| EBE | prefix | letters | Landkreis Ebersberg | Bayern | oui | Actuellement attribué. |
| EBN | prefix | letters | Landkreis Haßberge | Bayern | oui | Dérivé du nom Ebern. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 01.04.2014. |
| EBS | prefix | letters | Landkreis Bayreuth / Landkreis Forchheim / Landkreis Kulmbach | Bayern | oui | Dérivé du nom Ebermannstadt. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10.07.2013. Utilisé par plusieurs districts d'immatriculation. |
| ECK | prefix | letters | Kreis Rendsburg-Eckernförde | Schleswig-Holstein | oui | Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 15.11.2012. |
| ED | prefix | letters | Landkreis Erding | Bayern | oui | Actuellement attribué. |
| EE | prefix | letters | Landkreis Elbe-Elster | Brandenburg | oui | Actuellement attribué. |
| EF | prefix | letters | Stadt Erfurt | Thüringen | oui | En voie de retrait pour l'ancien arrondissement (gestion : autorité d'immatriculation Sömmerda). |
| EG | prefix | letters | Landkreis Rottal-Inn | Bayern | oui | Dérivé du nom Eggenfelden. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10.07.2013. |
| EH | prefix | letters | Landkreis Oder-Spree | Brandenburg | oui | Dérivé du nom Eisenhüttenstadt. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 01.09.2017. |
| EHI | prefix | letters | Landkreis Ehingen | Baden-Württemberg | non | En voie de retrait (n'est plus attribué depuis le 01.01.1973) ; gestion : autorité d'immatriculation Alb-Donau-Kreis. |
| EI | prefix | letters | Landkreis Eichstätt | Bayern | oui | Actuellement attribué. |
| EIC | prefix | letters | Landkreis Eichsfeld | Thüringen | oui | Actuellement attribué. |
| EIH | prefix | letters | Stadt Eichstätt / Landkreis Eichstätt | Bayern | non | En voie de retrait (n'est plus attribué depuis le 12.02.1979) ; gestion : autorité d'immatriculation Eichstätt. |
| EIL | prefix | letters | Landkreis Mansfeld-Südharz | Sachsen-Anhalt | oui | Dérivé du nom Eisleben. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27.11.2012. |
| EIN | prefix | letters | Landkreis Northeim | Niedersachsen | oui | Dérivé du nom Einbeck. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 15.11.2012. |
| EIS | prefix | letters | Saale-Holzland-Kreis | Thüringen | oui | Dérivé du nom Eisenberg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 29.11.2012. |
| EL | prefix | letters | Landkreis Emsland | Niedersachsen | oui | Actuellement attribué. |
| EM | prefix | letters | Landkreis Emmendingen | Baden-Württemberg | oui | Actuellement attribué. |
| EMD | prefix | letters | Stadt Emden | Niedersachsen | oui | Actuellement attribué. |
| EMS | prefix | letters | Rhein-Lahn-Kreis | Rheinland-Pfalz | oui | Dérivé du nom Bad Ems. |
| EN | prefix | letters | Ennepe-Ruhr-Kreis | Nordrhein-Westfalen | oui | Actuellement attribué. |
| ER | prefix | letters | Stadt Erlangen | Bayern | oui | En voie de retrait pour l'ancien arrondissement (gestion : autorité d'immatriculation Erlangen-Höchstadt). |
| ERB | prefix | letters | Odenwaldkreis | Hessen | oui | Dérivé du nom Erbach. |
| ERH | prefix | letters | Landkreis Erlangen-Höchstadt | Bayern | oui | Actuellement attribué. |
| ERK | prefix | letters | Kreis Heinsberg | Nordrhein-Westfalen | oui | Dérivé du nom Erkelenz. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 02.09.2013. |
| ERZ | prefix | letters | Erzgebirgskreis | Sachsen | oui | Dérivé du nom Erzgebirge. |
| ES | prefix | letters | Landkreis Esslingen | Baden-Württemberg | oui | Actuellement attribué. |
| ESA | prefix | letters | Landkreis Eisenach | Thüringen | non | En voie de retrait (n'est plus attribué depuis le 01.02.1995) ; gestion : autorité d'immatriculation Wartburgkreis. |
| ESB | prefix | letters | Landkreis Amberg-Sulzbach / Landkreis Bayreuth / Landkreis Neustadt an der Waldnaab / Landkreis Nürnberger Land | Bayern | oui | Dérivé du nom Eschenbach. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10.07.2013. Utilisé par plusieurs districts d'immatriculation. |
| ESW | prefix | letters | Werra-Meißner-Kreis | Hessen | oui | Dérivé du nom Eschwege. |
| EU | prefix | letters | Kreis Euskirchen | Nordrhein-Westfalen | oui | Actuellement attribué. |
| EUT | prefix | letters | Kreis Eutin | Schleswig-Holstein | non | En voie de retrait (n'est plus attribué depuis le 26.04.1970) ; gestion : autorité d'immatriculation Ostholstein. |
| EW | prefix | letters | Landkreis Barnim | Brandenburg | oui | Dérivé du nom Eberswalde. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 19.03.2013. |
| F | prefix | letters | Stadt Frankfurt am Main | Hessen | oui | Actuellement attribué. |
| FAL | prefix | letters | Landkreis Fallingbostel / Landkreis Soltau-Fallingbostel | Niedersachsen | non | En voie de retrait (n'est plus attribué depuis le 15.01.1981) ; gestion : autorité d'immatriculation Heidekreis. |
| FB | prefix | letters | Wetteraukreis | Hessen | oui | Dérivé du nom Friedberg. |
| FD | prefix | letters | Landkreis Fulda | Hessen | oui | Actuellement attribué. |
| FDB | prefix | letters | Landkreis Aichach-Friedberg | Bayern | oui | Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 11.07.2013. |
| FDS | prefix | letters | Landkreis Freudenstadt | Baden-Württemberg | oui | Actuellement attribué. |
| FEU | prefix | letters | Landkreis Ansbach | Bayern | oui | Dérivé du nom Feuchtwangen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10.07.2013. |
| FF | prefix | letters | Stadt Frankfurt (Oder) | Brandenburg | oui | Actuellement attribué. |
| FFB | prefix | letters | Landkreis Fürstenfeldbruck | Bayern | oui | Actuellement attribué. |
| FG | prefix | letters | Landkreis Mittelsachsen | Sachsen | oui | Dérivé du nom Freiberg. |
| FH | prefix | letters | Main-Taunus-Kreis | Hessen | non | En voie de retrait (n'est plus attribué depuis le 15.01.1980) ; gestion : autorité d'immatriculation Main-Taunus-Kreis. |
| FI | prefix | letters | Landkreis Elbe-Elster | Brandenburg | oui | Dérivé du nom Finsterwalde. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 02.04.2013. |
| FKB | prefix | letters | Landkreis Waldeck-Frankenberg | Hessen | oui | Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 04.11.2013. |
| FL | prefix | letters | Stadt Flensburg | Schleswig-Holstein | oui | Actuellement attribué. |
| FLÖ | prefix | letters | Landkreis Mittelsachsen | Sachsen | oui | Dérivé du nom Flöha. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 09.11.2012. |
| FN | prefix | letters | Bodenseekreis | Baden-Württemberg | oui | Dérivé du nom Friedrichshafen. |
| FO | prefix | letters | Landkreis Forchheim | Bayern | oui | Actuellement attribué. |
| FOR | prefix | letters | Landkreis Spree-Neiße | Brandenburg | oui | Dérivé du nom Forst. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 19.03.2013. |
| FR | prefix | letters | Stadt Freiburg im Breisgau / Landkreis Breisgau-Hochschwarzwald | Baden-Württemberg | oui | Utilisé par la ville et l'arrondissement. |
| FRG | prefix | letters | Landkreis Freyung-Grafenau | Bayern | oui | Actuellement attribué. |
| FRI | prefix | letters | Landkreis Friesland | Niedersachsen | oui | Actuellement attribué. |
| FRW | prefix | letters | Landkreis Märkisch-Oderland | Brandenburg | oui | Dérivé du nom Bad Freienwalde. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 18.03.2013. |
| FS | prefix | letters | Landkreis Freising | Bayern | oui | Actuellement attribué. |
| FT | prefix | letters | Stadt Frankenthal (Pfalz) | Rheinland-Pfalz | oui | En voie de retrait pour l'ancien arrondissement (gestion : autorités d'immatriculation Bad Dürkheim et Rhein-Pfalz-Kreis). |
| FTL | prefix | letters | Landkreis Sächsische Schweiz-Osterzgebirge | Sachsen | oui | Dérivé du nom Freital. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 12.11.2012. |
| FÜ | prefix | letters | Stadt Fürth / Landkreis Fürth | Bayern | oui | Utilisé par la ville et l'arrondissement. |
| FÜS | prefix | letters | Landkreis Ostallgäu | Bayern | oui | Dérivé du nom Füssen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10.07.2013. |
| FW | prefix | letters | Landkreis Oder-Spree | Brandenburg | oui | Dérivé du nom Fürstenwalde. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 01.09.2017. |
| FZ | prefix | letters | Schwalm-Eder-Kreis | Hessen | oui | Dérivé du nom Fritzlar. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 16.03.2015. |
| G | prefix | letters | Stadt Gera | Thüringen | oui | En voie de retrait pour l'ancien arrondissement (gestion : autorité d'immatriculation Greiz). |
| GA | prefix | letters | Altmarkkreis Salzwedel | Sachsen-Anhalt | oui | Dérivé du nom Gardelegen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27.11.2012. |
| GAN | prefix | letters | Landkreis Northeim | Niedersachsen | oui | Dérivé du nom Gandersheim. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 15.11.2012. |
| GAP | prefix | letters | Landkreis Garmisch-Partenkirchen | Bayern | oui | Actuellement attribué. |
| GC | prefix | letters | Landkreis Zwickau | Sachsen | oui | Dérivé du nom Glauchau. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 09.11.2012. |
| GD | prefix | letters | Ostalbkreis | Baden-Württemberg | oui | Dérivé du nom Gmünd. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 25.02.2013. |
| GDB | prefix | letters | Landkreis Nordwestmecklenburg ohne die Stadt Wismar | Mecklenburg-Vorpommern | oui | Dérivé du nom Gadebusch. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 02.04.2013. |
| GE | prefix | letters | Stadt Gelsenkirchen | Nordrhein-Westfalen | oui | Actuellement attribué. |
| GEL | prefix | letters | Kreis Kleve | Nordrhein-Westfalen | oui | Dérivé du nom Geldern. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10.06.2014. |
| GEM | prefix | letters | Landkreis Gemünden am Main | Bayern | non | En voie de retrait (n'est plus attribué depuis le 04.08.1974) ; gestion : autorité d'immatriculation Main-Spessart. |
| GEO | prefix | letters | Landkreis Haßberge / Landkreis Schweinfurt | Bayern | oui | Dérivé du nom Gerolzhofen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10.07.2013. Utilisé par plusieurs districts d'immatriculation. |
| GER | prefix | letters | Landkreis Germersheim | Rheinland-Pfalz | oui | Actuellement attribué. |
| GF | prefix | letters | Landkreis Gifhorn | Niedersachsen | oui | Actuellement attribué. |
| GG | prefix | letters | Kreis Groß-Gerau | Hessen | oui | Actuellement attribué. |
| GHA | prefix | letters | Landkreis Leipzig | Sachsen | oui | Dérivé du nom Geithain. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 09.11.2012. |
| GHC | prefix | letters | Landkreis Wittenberg | Sachsen-Anhalt | oui | Dérivé du nom Gräfenhainichen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27.11.2012. |
| GI | prefix | letters | Landkreis Gießen | Hessen | oui | Actuellement attribué. |
| GK | prefix | letters | Kreis Heinsberg | Nordrhein-Westfalen | oui | Dérivé du nom Geilenkirchen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 02.09.2013. |
| GL | prefix | letters | Rheinisch-Bergischer Kreis | Nordrhein-Westfalen | oui | Dérivé du nom Gladbach. |
| GLA | prefix | letters | Kreis Recklinghausen | Nordrhein-Westfalen | oui | Dérivé du nom Gladbeck. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 13.11.2012. |
| GM | prefix | letters | Oberbergischer Kreis | Nordrhein-Westfalen | oui | Dérivé du nom Gummersbach. |
| GMN | prefix | letters | Landkreis Vorpommern-Rügen ohne die Stadt Stralsund | Mecklenburg-Vorpommern | oui | Dérivé du nom Grimmen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 15.03.2013. |
| GN | prefix | letters | Main-Kinzig-Kreis | Hessen | oui | Dérivé du nom Gelnhausen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 02.01.2013. |
| GNT | prefix | letters | Landkreis Jerichower Land | Sachsen-Anhalt | oui | Dérivé du nom Genthin. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27.11.2012. |
| GÖ | prefix | letters | Landkreis Göttingen | Niedersachsen | oui | Valable pour la ville et l'arrondissement de Göttingen. |
| GOA | prefix | letters | Rhein-Hunsrück-Kreis | Rheinland-Pfalz | oui | Dérivé du nom Sankt Goar. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 15.11.2012. |
| GOH | prefix | letters | Rhein-Lahn-Kreis | Rheinland-Pfalz | oui | Dérivé du nom Sankt Goarshausen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 08.07.2013. |
| GP | prefix | letters | Landkreis Göppingen | Baden-Württemberg | oui | Actuellement attribué. |
| GR | prefix | letters | Landkreis Görlitz | Sachsen | oui | Actuellement attribué. |
| GRA | prefix | letters | Landkreis Freyung-Grafenau | Bayern | oui | Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10.07.2013. |
| GRH | prefix | letters | Landkreis Meißen | Sachsen | oui | Dérivé du nom Großenhain. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 09.11.2012. |
| GRI | prefix | letters | Landkreis Rottal-Inn | Bayern | oui | Dérivé du nom Griesbach. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10.07.2013. |
| GRM | prefix | letters | Landkreis Leipzig | Sachsen | oui | Dérivé du nom Grimma. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 09.11.2012. |
| GRS | prefix | letters | Landkreis Gransee | Brandenburg | non | En voie de retrait (n'est plus attribué depuis le 01.01.1994) ; gestion : autorité d'immatriculation Oberhavel. |
| GRZ | prefix | letters | Landkreis Greiz | Thüringen | oui | Actuellement attribué. |
| GS | prefix | letters | Landkreis Goslar | Niedersachsen | oui | Actuellement attribué. |
| GT | prefix | letters | Kreis Gütersloh | Nordrhein-Westfalen | oui | Actuellement attribué. |
| GTH | prefix | letters | Landkreis Gotha | Thüringen | oui | Actuellement attribué. |
| GÜ | prefix | letters | Landkreis Rostock | Mecklenburg-Vorpommern | oui | Dérivé du nom Güstrow. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 18.03.2013. |
| GUB | prefix | letters | Landkreis Spree-Neiße | Brandenburg | oui | Dérivé du nom Guben. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 19.03.2013. |
| GUN | prefix | letters | Landkreis Weißenburg-Gunzenhausen | Bayern | oui | Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10.07.2013. |
| GV | prefix | letters | Rhein-Kreis Neuss | Nordrhein-Westfalen | oui | Dérivé du nom Grevenbroich. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 19.08.2015. |
| GVM | prefix | letters | Landkreis Nordwestmecklenburg ohne die Stadt Wismar | Mecklenburg-Vorpommern | oui | Dérivé du nom Grevesmühlen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 02.04.2013. |
| GW | prefix | letters | Landkreis Vorpommern-Greifswald ohne die Stadt Greifswald | Mecklenburg-Vorpommern | oui | Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 14.03.2013. |
| GZ | prefix | letters | Landkreis Günzburg | Bayern | oui | Actuellement attribué. |
| H | prefix | letters | Region Hannover | Niedersachsen | oui | Actuellement attribué. |
| HA | prefix | letters | Stadt Hagen | Nordrhein-Westfalen | oui | Actuellement attribué. |
| HAB | prefix | letters | Landkreis Bad Kissingen | Bayern | oui | Dérivé du nom Hammelburg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10.07.2013. |
| HAL | prefix | letters | Stadt Halle (Saale) | Sachsen-Anhalt | oui | Actuellement attribué. |
| HAM | prefix | letters | Stadt Hamm | Nordrhein-Westfalen | oui | Actuellement attribué. |
| HAS | prefix | letters | Landkreis Haßberge | Bayern | oui | Dérivé du nom Haßfurt. |
| HB | prefix | letters | Stadt Bremen / Stadt Bremerhaven | Bremen | oui | Dérivé du nom Hansestadt Bremen. Utilisé par plusieurs districts d'immatriculation. Bremerhaven utilise sa propre plage de numéros. |
| HBN | prefix | letters | Landkreis Hildburghausen | Thüringen | oui | Actuellement attribué. |
| HBS | prefix | letters | Landkreis Harz | Sachsen-Anhalt | oui | Dérivé du nom Halberstadt. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27.11.2012. |
| HC | prefix | letters | Landkreis Mittelsachsen | Sachsen | oui | Dérivé du nom Hainichen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 09.11.2012. |
| HCH | prefix | letters | Landkreis Freudenstadt / Zollernalbkreis | Baden-Württemberg | oui | Dérivé du nom Hechingen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 25.02.2013. Utilisé par plusieurs districts d'immatriculation. |
| HD | prefix | letters | Stadt Heidelberg / Rhein-Neckar-Kreis | Baden-Württemberg | oui | Utilisé par la ville et l'arrondissement. |
| HDH | prefix | letters | Landkreis Heidenheim | Baden-Württemberg | oui | Actuellement attribué. |
| HDL | prefix | letters | Landkreis Börde | Sachsen-Anhalt | oui | Dérivé du nom Haldensleben. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27.11.2012. |
| HE | prefix | letters | Landkreis Helmstedt | Niedersachsen | oui | Actuellement attribué. |
| HEB | prefix | letters | Landkreis Nürnberger Land | Bayern | oui | Dérivé du nom Hersbruck. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 15.07.2013. |
| HEF | prefix | letters | Landkreis Hersfeld-Rotenburg | Hessen | oui | Actuellement attribué. |
| HEI | prefix | letters | Kreis Dithmarschen | Schleswig-Holstein | oui | Dérivé du nom Heide. |
| HER | prefix | letters | Stadt Herne | Nordrhein-Westfalen | oui | Actuellement attribué. |
| HET | prefix | letters | Landkreis Mansfeld-Südharz | Sachsen-Anhalt | oui | Dérivé du nom Hettstedt. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27.11.2012. |
| HF | prefix | letters | Kreis Herford | Nordrhein-Westfalen | oui | Actuellement attribué. |
| HG | prefix | letters | Hochtaunuskreis | Hessen | oui | Dérivé du nom Bad Homburg. |
| HGN | prefix | letters | Landkreis Ludwigslust-Parchim | Mecklenburg-Vorpommern | oui | Dérivé du nom Hagenow. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 01.08.2013. |
| HGW | prefix | letters | Stadt Greifswald | Mecklenburg-Vorpommern | oui | Dérivé du nom Hansestadt Greifswald. |
| HH | prefix | letters | Freie und Hansestadt Hamburg | Hamburg | oui | Actuellement attribué. |
| HHM | prefix | letters | Burgenlandkreis | Sachsen-Anhalt | oui | Dérivé du nom Hohenmölsen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27.11.2012. |
| HI | prefix | letters | Landkreis Hildesheim | Niedersachsen | oui | Actuellement attribué. |
| HIG | prefix | letters | Landkreis Eichsfeld | Thüringen | oui | Dérivé du nom Heiligenstadt. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 29.11.2012. |
| HIP | prefix | letters | Landkreis Roth | Bayern | oui | Dérivé du nom Hilpoltstein. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 11.07.2013. |
| HK | prefix | letters | Landkreis Heidekreis | Niedersachsen | oui | Actuellement attribué. |
| HL | prefix | letters | Stadt Lübeck | Schleswig-Holstein | oui | Dérivé du nom Hansestadt Lübeck. |
| HM | prefix | letters | Landkreis Hameln-Pyrmont | Niedersachsen | oui | Actuellement attribué. |
| HMÜ | prefix | letters | Landkreis Göttingen ohne die Stadt Göttingen | Niedersachsen | oui | Dérivé du nom Hann. Münden. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 15.11.2012. |
| HN | prefix | letters | Stadt Heilbronn / Landkreis Heilbronn | Baden-Württemberg | oui | Utilisé par la ville et l'arrondissement. |
| HO | prefix | letters | Stadt Hof / Landkreis Hof | Bayern | oui | Utilisé par la ville et l'arrondissement. |
| HOG | prefix | letters | Landkreis Kassel | Hessen | oui | Dérivé du nom Hofgeismar. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 02.01.2013. |
| HOH | prefix | letters | Landkreis Haßberge | Bayern | oui | Dérivé du nom Hofheim. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 01.04.2014. |
| HOL | prefix | letters | Landkreis Holzminden | Niedersachsen | oui | Actuellement attribué. |
| HOM | prefix | letters | Saarpfalz-Kreis ohne die Stadt St. Ingbert | Saarland | oui | Dérivé du nom Homburg. |
| HOR | prefix | letters | Landkreis Freudenstadt | Baden-Württemberg | oui | Dérivé du nom Horb. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 02.12.2013. |
| HÖS | prefix | letters | Landkreis Erlangen-Höchstadt | Bayern | oui | Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 02.02.2015. |
| HOT | prefix | letters | Landkreis Zwickau | Sachsen | oui | Dérivé du nom Hohenstein. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 09.11.2012. |
| HP | prefix | letters | Landkreis Bergstraße | Hessen | oui | Dérivé du nom Heppenheim. |
| HR | prefix | letters | Schwalm-Eder-Kreis | Hessen | oui | Dérivé du nom Homberg. |
| HRO | prefix | letters | Stadt Rostock | Mecklenburg-Vorpommern | oui | Dérivé du nom Hansestadt Rostock. |
| HS | prefix | letters | Kreis Heinsberg | Nordrhein-Westfalen | oui | Actuellement attribué. |
| HSK | prefix | letters | Hochsauerlandkreis | Nordrhein-Westfalen | oui | Actuellement attribué. |
| HST | prefix | letters | Stadt Stralsund | Mecklenburg-Vorpommern | oui | Dérivé du nom Hansestadt Stralsund. En voie de retrait pour l'ancien arrondissement (gestion : autorité d'immatriculation Vorpommern-Rügen). |
| HU | prefix | letters | Stadt Hanau / Main-Kinzig-Kreis | Hessen | oui | Utilisé par la ville et l'arrondissement. Hanau est une ville-arrondissement depuis le 01.01.2026. |
| HÜN | prefix | letters | Landkreis Hünfeld | Hessen | non | En voie de retrait (n'est plus attribué depuis le 01.08.1972) ; gestion : autorité d'immatriculation Fulda. |
| HUS | prefix | letters | Kreis Husum | Schleswig-Holstein | non | En voie de retrait (n'est plus attribué depuis le 26.04.1970) ; gestion : autorité d'immatriculation Nordfriesland. |
| HV | prefix | letters | Landkreis Stendal | Sachsen-Anhalt | oui | Dérivé du nom Havelberg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27.11.2012. |
| HVL | prefix | letters | Landkreis Havelland | Brandenburg | oui | Actuellement attribué. |
| HW | prefix | letters | Kreis Halle (Westfalen) | Nordrhein-Westfalen | non | En voie de retrait (n'est plus attribué depuis le 01.01.1973) ; gestion : autorité d'immatriculation Gütersloh. |
| HWI | prefix | letters | Stadt Wismar | Mecklenburg-Vorpommern | oui | Dérivé du nom Hansestadt Wismar. |
| HX | prefix | letters | Kreis Höxter | Nordrhein-Westfalen | oui | Actuellement attribué. |
| HY | prefix | letters | Landkreis Bautzen | Sachsen | oui | Dérivé du nom Hoyerswerda. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 09.11.2012. |
| HZ | prefix | letters | Landkreis Harz | Sachsen-Anhalt | oui | Par ailleurs en voie de retrait pour l'ancien arrondissement de Herzberg (gestion : Elbe-Elster). |
| IGB | prefix | letters | Stadt St. Ingbert | Saarland | oui | Actuellement attribué. |
| IK | prefix | letters | Ilm-Kreis | Thüringen | oui | Actuellement attribué. |
| IL | prefix | letters | Ilm-Kreis | Thüringen | oui | Dérivé du nom Ilmenau. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 29.11.2012. |
| ILL | prefix | letters | Landkreis Neu-Ulm | Bayern | oui | Dérivé du nom Illertissen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10.07.2013. |
| IN | prefix | letters | Stadt Ingolstadt | Bayern | oui | En voie de retrait pour l'ancien arrondissement (gestion : autorité d'immatriculation Eichstätt). |
| IS | prefix | letters | Stadt Iserlohn / Kreis Iserlohn | Nordrhein-Westfalen | non | En voie de retrait (n'est plus attribué depuis le 01.01.1975) ; gestion : autorité d'immatriculation Märkischer Kreis. |
| IZ | prefix | letters | Kreis Steinburg | Schleswig-Holstein | oui | Dérivé du nom Itzehoe. |
| J | prefix | letters | Stadt Jena | Thüringen | oui | En voie de retrait pour l'ancien arrondissement (gestion : autorité d'immatriculation Saale-Holzland-Kreis). |
| JB | prefix | letters | Landkreis Teltow-Fläming | Brandenburg | oui | Dérivé du nom Jüterbog. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 03.03.2025. |
| JE | prefix | letters | Landkreis Wittenberg | Sachsen-Anhalt | oui | Dérivé du nom Jessen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27.11.2012. |
| JEV | prefix | letters | Landkreis Friesland (Jever) | Niedersachsen | non | En voie de retrait (n'est plus attribué depuis le 05.04.1978) ; gestion : autorité d'immatriculation Friesland. |
| JL | prefix | letters | Landkreis Jerichower Land | Sachsen-Anhalt | oui | Actuellement attribué. |
| JÜL | prefix | letters | Kreis Düren | Nordrhein-Westfalen | oui | Dérivé du nom Jülich. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 17.11.2012. |
| K | prefix | letters | Stadt Köln | Nordrhein-Westfalen | oui | Actuellement attribué. |
| KA | prefix | letters | Stadt Karlsruhe / Landkreis Karlsruhe | Baden-Württemberg | oui | Utilisé par la ville et l'arrondissement. |
| KAR | prefix | letters | Landkreis Karlstadt / Landkreis Main-Spessart | Bayern | non | En voie de retrait (n'est plus attribué depuis le 12.02.1979) ; gestion : autorité d'immatriculation Main-Spessart. |
| KB | prefix | letters | Landkreis Waldeck-Frankenberg | Hessen | oui | Dérivé du nom Korbach. |
| KC | prefix | letters | Landkreis Kronach | Bayern | oui | Actuellement attribué. |
| KE | prefix | letters | Stadt Kempten (Allgäu) | Bayern | oui | En voie de retrait pour l'ancien arrondissement (gestion : autorité d'immatriculation Oberallgäu). |
| KEH | prefix | letters | Landkreis Kelheim | Bayern | oui | Actuellement attribué. |
| KEL | prefix | letters | Ortenaukreis | Baden-Württemberg | oui | Dérivé du nom Kehl. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 31.03.2014. |
| KEM | prefix | letters | Landkreis Bayreuth / Landkreis Tirschenreuth | Bayern | oui | Dérivé du nom Kemnath. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10.07.2013. Utilisé par plusieurs districts d'immatriculation. |
| KF | prefix | letters | Stadt Kaufbeuren | Bayern | oui | En voie de retrait pour l'ancien arrondissement (gestion : autorité d'immatriculation Ostallgäu). |
| KG | prefix | letters | Landkreis Bad Kissingen | Bayern | oui | Actuellement attribué. |
| KH | prefix | letters | Landkreis Bad Kreuznach | Rheinland-Pfalz | oui | Actuellement attribué. |
| KI | prefix | letters | Stadt Kiel | Schleswig-Holstein | oui | Actuellement attribué. |
| KIB | prefix | letters | Donnersbergkreis | Rheinland-Pfalz | oui | Dérivé du nom Kirchheimbolanden. |
| KK | prefix | letters | Kreis Viersen | Nordrhein-Westfalen | oui | Dérivé du nom Kempen, Krefeld. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 02.03.2015. |
| KL | prefix | letters | Stadt Kaiserslautern / Landkreis Kaiserslautern | Rheinland-Pfalz | oui | Utilisé par la ville et l'arrondissement. |
| KLE | prefix | letters | Kreis Kleve | Nordrhein-Westfalen | oui | Actuellement attribué. |
| KLZ | prefix | letters | Altmarkkreis Salzwedel | Sachsen-Anhalt | oui | Dérivé du nom Klötze. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27.11.2012. |
| KM | prefix | letters | Landkreis Bautzen | Sachsen | oui | Dérivé du nom Kamenz. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 09.11.2012. |
| KN | prefix | letters | Landkreis Konstanz ohne die Gemeinde Büsingen am Hochrhein | Baden-Württemberg | oui | Actuellement attribué. |
| KO | prefix | letters | Stadt Koblenz | Rheinland-Pfalz | oui | En voie de retrait pour l'ancien arrondissement (gestion : autorité d'immatriculation Mayen-Koblenz). |
| KÖN | prefix | letters | Landkreis Rhön-Grabfeld | Bayern | oui | Dérivé du nom Bad Königshofen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10.07.2013. |
| KÖT | prefix | letters | Landkreis Anhalt-Bitterfeld | Sachsen-Anhalt | oui | Dérivé du nom Köthen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27.11.2012. |
| KÖZ | prefix | letters | Landkreis Cham | Bayern | oui | Dérivé du nom Kötzting. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10.07.2013. |
| KR | prefix | letters | Stadt Krefeld | Nordrhein-Westfalen | oui | Actuellement attribué. |
| KRU | prefix | letters | Landkreis Günzburg | Bayern | oui | Dérivé du nom Krumbach. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 13.07.2013. |
| KS | prefix | letters | Stadt Kassel / Landkreis Kassel | Hessen | oui | Utilisé par la ville et l'arrondissement. |
| KT | prefix | letters | Landkreis Kitzingen | Bayern | oui | Actuellement attribué. |
| KU | prefix | letters | Landkreis Kulmbach | Bayern | oui | Actuellement attribué. |
| KÜN | prefix | letters | Hohenlohekreis | Baden-Württemberg | oui | Dérivé du nom Künzelsau. |
| KUS | prefix | letters | Landkreis Kusel | Rheinland-Pfalz | oui | Actuellement attribué. |
| KW | prefix | letters | Landkreis Dahme-Spreewald | Brandenburg | oui | Dérivé du nom Königs Wusterhausen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 02.07.2015. |
| KY | prefix | letters | Landkreis Ostprignitz-Ruppin | Brandenburg | oui | Dérivé du nom Kyritz. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 18.03.2013. |
| KYF | prefix | letters | Kyffhäuserkreis | Thüringen | oui | Actuellement attribué. |
| L | prefix | letters | Stadt Leipzig / Landkreis Leipzig | Sachsen | oui | Utilisé par la ville et l'arrondissement. Par ailleurs en voie de retrait en tant qu'ancien code du Lahn-Dill-Kreis (gestion : Gießen et Lahn-Dill-Kreis). |
| LA | prefix | letters | Stadt Landshut / Landkreis Landshut | Bayern | oui | Utilisé par la ville et l'arrondissement. |
| LAN | prefix | letters | Landkreis Dingolfing-Landau | Bayern | oui | Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 01.03.2017. |
| LAT | prefix | letters | Landkreis Lauterbach | Hessen | non | En voie de retrait (n'est plus attribué depuis le 12.02.1979) ; gestion : autorité d'immatriculation Vogelsbergkreis. |
| LAU | prefix | letters | Landkreis Nürnberger Land | Bayern | oui | Dérivé du nom Lauf. |
| LB | prefix | letters | Landkreis Ludwigsburg | Baden-Württemberg | oui | Actuellement attribué. |
| LBS | prefix | letters | Saale-Orla-Kreis | Thüringen | oui | Dérivé du nom Lobenstein. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 29.11.2012. |
| LBZ | prefix | letters | Landkreis Ludwigslust-Parchim | Mecklenburg-Vorpommern | oui | Dérivé du nom Lübz. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 01.08.2013. |
| LC | prefix | letters | Landkreis Dahme-Spreewald | Brandenburg | oui | Dérivé du nom Luckau. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 02.07.2015. |
| LD | prefix | letters | Stadt Landau in der Pfalz | Rheinland-Pfalz | oui | En voie de retrait pour l'ancien arrondissement (gestion : autorité d'immatriculation Südliche Weinstraße). |
| LDK | prefix | letters | Lahn-Dill-Kreis | Hessen | oui | Actuellement attribué. |
| LDS | prefix | letters | Landkreis Dahme-Spreewald | Brandenburg | oui | Actuellement attribué. |
| LE | prefix | letters | Kreis Lippe | Nordrhein-Westfalen | oui | Dérivé du nom Lemgo. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 25.04.2026. |
| LEO | prefix | letters | Landkreis Böblingen | Baden-Württemberg | oui | Dérivé du nom Leonberg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 25.02.2013. |
| LER | prefix | letters | Landkreis Leer | Niedersachsen | oui | Actuellement attribué. |
| LEV | prefix | letters | Stadt Leverkusen | Nordrhein-Westfalen | oui | Actuellement attribué. |
| LF | prefix | letters | Landkreis Altötting / Landkreis Berchtesgadener Land / Landkreis Traunstein | Bayern | oui | Dérivé du nom Laufen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 15.09.2016. Utilisé par plusieurs districts d'immatriculation. |
| LG | prefix | letters | Landkreis Lüneburg | Niedersachsen | oui | Actuellement attribué. |
| LH | prefix | letters | Kreis Coesfeld / Kreis Unna | Nordrhein-Westfalen | oui | Dérivé du nom Lüdinghausen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 16.05.2014. Utilisé par plusieurs districts d'immatriculation. |
| LI | prefix | letters | Landkreis Lindau (Bodensee) | Bayern | oui | Actuellement attribué. |
| LIB | prefix | letters | Landkreis Elbe-Elster | Brandenburg | oui | Dérivé du nom Bad Liebenwerda. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 29.05.2013. |
| LIF | prefix | letters | Landkreis Lichtenfels | Bayern | oui | Actuellement attribué. |
| LIN | prefix | letters | Landkreis Lingen | Niedersachsen | non | En voie de retrait (n'est plus attribué depuis le 05.04.1978) ; gestion : autorité d'immatriculation Emsland. |
| LIP | prefix | letters | Kreis Lippe | Nordrhein-Westfalen | oui | Actuellement attribué. |
| LK | prefix | letters | Kreis Minden-Lübbecke | Nordrhein-Westfalen | oui | Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10.05.2025. |
| LL | prefix | letters | Landkreis Landsberg am Lech | Bayern | oui | Actuellement attribué. |
| LM | prefix | letters | Landkreis Limburg-Weilburg | Hessen | oui | Actuellement attribué. |
| LN | prefix | letters | Landkreis Dahme-Spreewald | Brandenburg | oui | Dérivé du nom Lübben. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 02.07.2015. |
| LÖ | prefix | letters | Landkreis Lörrach | Baden-Württemberg | oui | Actuellement attribué. |
| LÖB | prefix | letters | Landkreis Görlitz | Sachsen | oui | Dérivé du nom Löbau. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 09.11.2012. |
| LOH | prefix | letters | Landkreis Lohr am Main | Bayern | non | En voie de retrait (n'est plus attribué depuis le 04.08.1974) ; gestion : autorité d'immatriculation Main-Spessart. |
| LOS | prefix | letters | Landkreis Oder-Spree | Brandenburg | oui | Actuellement attribué. |
| LP | prefix | letters | Kreis Soest | Nordrhein-Westfalen | oui | Dérivé du nom Lippstadt. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 03.12.2012. |
| LR | prefix | letters | Ortenaukreis | Baden-Württemberg | oui | Dérivé du nom Lahr. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 31.03.2014. |
| LRO | prefix | letters | Landkreis Rostock | Mecklenburg-Vorpommern | oui | Actuellement attribué. |
| LS | prefix | letters | Märkischer Kreis | Nordrhein-Westfalen | non | En voie de retrait (n'est plus attribué depuis le 12.02.1979) ; gestion : autorité d'immatriculation Märkischer Kreis. |
| LSZ | prefix | letters | Unstrut-Hainich-Kreis | Thüringen | oui | Dérivé du nom Bad Langensalza. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 29.11.2012. |
| LU | prefix | letters | Stadt Ludwigshafen am Rhein | Rheinland-Pfalz | oui | En voie de retrait pour l'ancien arrondissement (gestion : autorité d'immatriculation Rhein-Pfalz-Kreis). |
| LÜD | prefix | letters | Stadt Lüdenscheid / Kreis Lüdenscheid | Nordrhein-Westfalen | non | En voie de retrait (n'est plus attribué depuis le 01.01.1975) ; gestion : autorité d'immatriculation Märkischer Kreis. |
| LUK | prefix | letters | Landkreis Teltow-Fläming | Brandenburg | oui | Dérivé du nom Luckenwalde. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 03.03.2025. |
| LÜN | prefix | letters | Kreis Unna | Nordrhein-Westfalen | oui | Dérivé du nom Lünen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 24.11.2012. |
| LUP | prefix | letters | Landkreis Ludwigslust-Parchim | Mecklenburg-Vorpommern | oui | Actuellement attribué. |
| LWL | prefix | letters | Landkreis Ludwigslust-Parchim | Mecklenburg-Vorpommern | oui | Peut être choisi depuis le 01.08.2013 dans le cadre de la libéralisation des plaques d'immatriculation. |
| M | prefix | letters | Stadt München / Landkreis München | Bayern | oui | Utilisé par la ville et l'arrondissement. |
| MA | prefix | letters | Stadt Mannheim | Baden-Württemberg | oui | En voie de retrait pour l'ancien arrondissement (gestion : autorité d'immatriculation Rhein-Neckar-Kreis). |
| MAB | prefix | letters | Erzgebirgskreis | Sachsen | oui | Dérivé du nom Marienberg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 09.11.2012. |
| MAI | prefix | letters | Landkreis Kelheim / Landkreis Landshut | Bayern | oui | Dérivé du nom Mainburg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10.07.2013. Utilisé par plusieurs districts d'immatriculation. |
| MAK | prefix | letters | Landkreis Wunsiedel im Fichtelgebirge | Bayern | oui | Dérivé du nom Marktredwitz. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10.07.2013. |
| MAL | prefix | letters | Landkreis Landshut / Landkreis Straubing-Bogen | Bayern | oui | Dérivé du nom Mallersdorf. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 25.07.2014. Utilisé par plusieurs districts d'immatriculation. |
| MAR | prefix | letters | Landkreis Marktheidenfeld | Bayern | non | En voie de retrait (n'est plus attribué depuis le 04.08.1974) ; gestion : autorité d'immatriculation Main-Spessart. |
| MB | prefix | letters | Landkreis Miesbach | Bayern | oui | Actuellement attribué. |
| MC | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | oui | Dérivé du nom Malchin. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 18.03.2013. |
| MD | prefix | letters | Stadt Magdeburg | Sachsen-Anhalt | oui | Actuellement attribué. |
| ME | prefix | letters | Kreis Mettmann | Nordrhein-Westfalen | oui | Actuellement attribué. |
| MED | prefix | letters | Kreis Dithmarschen | Schleswig-Holstein | oui | Dérivé du nom Meldorf. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 20.04.2015. |
| MEG | prefix | letters | Schwalm-Eder-Kreis | Hessen | oui | Dérivé du nom Melsungen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 16.03.2015. |
| MEI | prefix | letters | Landkreis Meißen | Sachsen | oui | Actuellement attribué. |
| MEK | prefix | letters | Erzgebirgskreis | Sachsen | oui | Dérivé du nom Mittlerer Erzgebirgskreis. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 09.11.2012. |
| MEL | prefix | letters | Landkreis Osnabrück | Niedersachsen | oui | Dérivé du nom Melle. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 11.06.2018. |
| MEP | prefix | letters | Landkreis Meppen | Niedersachsen | non | En voie de retrait (n'est plus attribué depuis le 05.04.1978) ; gestion : autorité d'immatriculation Emsland. |
| MER | prefix | letters | Saalekreis | Sachsen-Anhalt | oui | Dérivé du nom Merseburg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27.11.2012. |
| MES | prefix | letters | Kreis Meschede / Hochsauerlandkreis | Nordrhein-Westfalen | non | En voie de retrait (n'est plus attribué depuis le 12.02.1979) ; gestion : autorité d'immatriculation Hochsauerlandkreis. |
| MET | prefix | letters | Landkreis Rhön-Grabfeld | Bayern | oui | Dérivé du nom Mellrichstadt. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10.07.2013. |
| MG | prefix | letters | Stadt Mönchengladbach | Nordrhein-Westfalen | oui | Actuellement attribué. |
| MGH | prefix | letters | Main-Tauber-Kreis | Baden-Württemberg | oui | Dérivé du nom Bad Mergentheim. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 07.01.2014. |
| MGN | prefix | letters | Landkreis Schmalkalden-Meiningen | Thüringen | oui | Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 29.11.2012. |
| MH | prefix | letters | Stadt Mülheim an der Ruhr | Nordrhein-Westfalen | oui | Actuellement attribué. |
| MHL | prefix | letters | Unstrut-Hainich-Kreis | Thüringen | oui | Dérivé du nom Mühlhausen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 29.11.2012. |
| MI | prefix | letters | Kreis Minden-Lübbecke | Nordrhein-Westfalen | oui | Actuellement attribué. |
| MIL | prefix | letters | Landkreis Miltenberg | Bayern | oui | Actuellement attribué. |
| MK | prefix | letters | Märkischer Kreis | Nordrhein-Westfalen | oui | Actuellement attribué. |
| MKK | prefix | letters | Main-Kinzig-Kreis | Hessen | oui | Actuellement attribué. |
| ML | prefix | letters | Landkreis Mansfeld-Südharz | Sachsen-Anhalt | oui | Dérivé du nom Mansfelder Land. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27.11.2012. |
| MM | prefix | letters | Stadt Memmingen | Bayern | oui | En voie de retrait pour l'ancien arrondissement (gestion : autorité d'immatriculation Unterallgäu). |
| MN | prefix | letters | Landkreis Unterallgäu | Bayern | oui | Dérivé du nom Mindelheim. |
| MO | prefix | letters | Kreis Wesel | Nordrhein-Westfalen | oui | Dérivé du nom Moers. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 03.12.2012. |
| MOD | prefix | letters | Landkreis Ostallgäu | Bayern | oui | Dérivé du nom Marktoberdorf. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10.07.2013. |
| MOL | prefix | letters | Landkreis Märkisch-Oderland | Brandenburg | oui | Actuellement attribué. |
| MON | prefix | letters | Städteregion Aachen / Kreis Düren | Nordrhein-Westfalen | oui | Dérivé du nom Monschau. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 02.07.2013. Utilisé par plusieurs districts d'immatriculation. |
| MOS | prefix | letters | Neckar-Odenwald-Kreis | Baden-Württemberg | oui | Dérivé du nom Mosbach. |
| MQ | prefix | letters | Saalekreis | Sachsen-Anhalt | oui | Dérivé du nom Merseburg, Querfurt. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27.11.2012. |
| MR | prefix | letters | Landkreis Marburg-Biedenkopf | Hessen | oui | Actuellement attribué. |
| MS | prefix | letters | Stadt Münster | Nordrhein-Westfalen | oui | Actuellement attribué. |
| MSE | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | oui | Actuellement attribué. |
| MSH | prefix | letters | Landkreis Mansfeld-Südharz | Sachsen-Anhalt | oui | Actuellement attribué. |
| MSP | prefix | letters | Landkreis Main-Spessart | Bayern | oui | Actuellement attribué. |
| MST | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | oui | Dérivé du nom Mecklenburg-Strelitz. Peut être choisi depuis le 22.07.2013 dans le cadre de la libéralisation des plaques d'immatriculation. |
| MT | prefix | letters | Unterwesterwaldkreis (Montabaur) / Westerwaldkreis | Rheinland-Pfalz | non | En voie de retrait (n'est plus attribué depuis le 12.02.1979) ; gestion : autorité d'immatriculation Westerwaldkreis. |
| MTK | prefix | letters | Main-Taunus-Kreis | Hessen | oui | Actuellement attribué. |
| MTL | prefix | letters | Landkreis Leipzig | Sachsen | oui | Dérivé du nom Muldental. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 09.11.2012. |
| MU | prefix | letters | Landkreis München | Bayern | oui | Nouveau code (« Münchner Umland »), attribué comme plaque personnalisée depuis le 19.01.2026. |
| MÜ | prefix | letters | Landkreis Mühldorf am Inn | Bayern | oui | Actuellement attribué. |
| MÜB | prefix | letters | Landkreis Bayreuth / Landkreis Hof | Bayern | oui | Dérivé du nom Münchberg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10.07.2013. Utilisé par plusieurs districts d'immatriculation. |
| MUC | prefix | letters | Stadt München | Bayern | oui | Deuxième code de la ville de Munich, attribué depuis décembre 2023. |
| MÜL | prefix | letters | Landkreis Breisgau-Hochschwarzwald | Baden-Württemberg | oui | Dérivé du nom Müllheim. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 02.10.2023. |
| MÜN | prefix | letters | Landkreis Münsingen | Baden-Württemberg | non | En voie de retrait (n'est plus attribué depuis le 01.01.1973) ; gestion : autorité d'immatriculation Reutlingen. |
| MÜR | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | oui | Dérivé du nom Müritz. Peut être choisi depuis le 22.07.2013 dans le cadre de la libéralisation des plaques d'immatriculation. |
| MW | prefix | letters | Landkreis Mittelsachsen | Sachsen | oui | Dérivé du nom Mittweida. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 09.11.2012. |
| MY | prefix | letters | Landkreis Mayen-Koblenz | Rheinland-Pfalz | oui | Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 06.05.2013. |
| MYK | prefix | letters | Landkreis Mayen-Koblenz | Rheinland-Pfalz | oui | Actuellement attribué. |
| MZ | prefix | letters | Stadt Mainz / Landkreis Mainz-Bingen | Rheinland-Pfalz | oui | Utilisé par la ville et l'arrondissement. |
| MZG | prefix | letters | Landkreis Merzig-Wadern | Saarland | oui | Actuellement attribué. |
| N | prefix | letters | Stadt Nürnberg / Landkreis Nürnberger Land | Bayern | oui | Utilisé par la ville et l'arrondissement. |
| NAB | prefix | letters | Landkreis Amberg-Sulzbach / Landkreis Schwandorf | Bayern | oui | Dérivé du nom Nabburg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 12.07.2013. Utilisé par plusieurs districts d'immatriculation. |
| NAI | prefix | letters | Landkreis Hof | Bayern | oui | Dérivé du nom Naila. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 04.08.2014. |
| NAU | prefix | letters | Landkreis Havelland | Brandenburg | oui | Dérivé du nom Nauen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 04.01.2016. |
| NB | prefix | letters | Stadt Neubrandenburg | Mecklenburg-Vorpommern | oui | En voie de retrait pour l'ancien arrondissement (gestion : autorité d'immatriculation Mecklenburg-Strelitz). |
| ND | prefix | letters | Landkreis Neuburg-Schrobenhausen | Bayern | oui | Dérivé du nom Neuburg an der Donau. |
| NDH | prefix | letters | Landkreis Nordhausen | Thüringen | oui | Actuellement attribué. |
| NE | prefix | letters | Rhein-Kreis Neuss | Nordrhein-Westfalen | oui | Actuellement attribué. |
| NEA | prefix | letters | Landkreis Neustadt an der Aisch-Bad Windsheim | Bayern | oui | Actuellement attribué. |
| NEB | prefix | letters | Burgenlandkreis | Sachsen-Anhalt | oui | Dérivé du nom Nebra. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27.11.2012. |
| NEC | prefix | letters | Stadt Coburg / Landkreis Coburg | Bayern | oui | Dérivé du nom Neustadt bei Coburg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10.07.2013. Utilisé par la ville et l'arrondissement. Attribué par le Zweckverband Zulassungsstelle Coburg. |
| NEN | prefix | letters | Landkreis Schwandorf | Bayern | oui | Dérivé du nom Neunburg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10.07.2013. |
| NES | prefix | letters | Landkreis Rhön-Grabfeld | Bayern | oui | Dérivé du nom Neustadt an der Saale. |
| NEU | prefix | letters | Landkreis Breisgau-Hochschwarzwald | Baden-Württemberg | oui | Dérivé du nom Neustadt. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 02.10.2023. |
| NEW | prefix | letters | Landkreis Neustadt an der Waldnaab | Bayern | oui | Actuellement attribué. |
| NF | prefix | letters | Kreis Nordfriesland | Schleswig-Holstein | oui | Actuellement attribué. |
| NH | prefix | letters | Landkreis Sonneberg | Thüringen | oui | Dérivé du nom Neuhaus. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 29.11.2012. |
| NI | prefix | letters | Landkreis Nienburg/Weser | Niedersachsen | oui | Actuellement attribué. |
| NIB | prefix | letters | Kreis Südtondern | Schleswig-Holstein | non | En voie de retrait (n'est plus attribué depuis le 26.04.1970) ; gestion : autorité d'immatriculation Nordfriesland. |
| NK | prefix | letters | Landkreis Neunkirchen | Saarland | oui | Actuellement attribué. |
| NM | prefix | letters | Landkreis Neumarkt in der Oberpfalz | Bayern | oui | Actuellement attribué. |
| NMB | prefix | letters | Burgenlandkreis | Sachsen-Anhalt | oui | Dérivé du nom Naumburg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27.11.2012. |
| NMS | prefix | letters | Stadt Neumünster | Schleswig-Holstein | oui | Actuellement attribué. |
| NÖ | prefix | letters | Landkreis Donau-Ries | Bayern | oui | Dérivé du nom Nördlingen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10.07.2013. |
| NOH | prefix | letters | Landkreis Grafschaft Bentheim | Niedersachsen | oui | Dérivé du nom Nordhorn. |
| NOL | prefix | letters | Landkreis Görlitz | Sachsen | oui | Dérivé du nom Niederschlesische Oberlausitz. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 09.11.2012. |
| NOM | prefix | letters | Landkreis Northeim | Niedersachsen | oui | Actuellement attribué. |
| NOR | prefix | letters | Landkreis Aurich | Niedersachsen | oui | Dérivé du nom Norden. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 15.11.2012. |
| NP | prefix | letters | Landkreis Ostprignitz-Ruppin | Brandenburg | oui | Dérivé du nom Neuruppin. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 18.03.2013. |
| NR | prefix | letters | Landkreis Neuwied | Rheinland-Pfalz | oui | Dérivé du nom Neuwied am Rhein. |
| NRÜ | prefix | letters | Landkreis Neustadt am Rübenberge | Niedersachsen | non | En voie de retrait (n'est plus attribué depuis le 01.03.1974) ; gestion : autorité d'immatriculation Region Hannover. Réintroduction annoncée dans la Region Hannover (prévue pour 2027), pas encore attribué. |
| NT | prefix | letters | Landkreis Esslingen | Baden-Württemberg | oui | Dérivé du nom Nürtingen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10.11.2014. |
| NU | prefix | letters | Landkreis Neu-Ulm | Bayern | oui | Actuellement attribué. |
| NVP | prefix | letters | Landkreis Vorpommern-Rügen ohne die Stadt Stralsund | Mecklenburg-Vorpommern | oui | Dérivé du nom Nordvorpommern. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 15.03.2013. |
| NW | prefix | letters | Stadt Neustadt an der Weinstraße | Rheinland-Pfalz | oui | En voie de retrait pour l'ancien arrondissement (gestion : autorité d'immatriculation Bad Dürkheim). |
| NWM | prefix | letters | Landkreis Nordwestmecklenburg ohne die Stadt Wismar | Mecklenburg-Vorpommern | oui | Actuellement attribué. |
| NY | prefix | letters | Landkreis Görlitz | Sachsen | oui | Dérivé du nom Niesky. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 09.11.2012. |
| NZ | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | oui | Dérivé du nom Neustrelitz. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 18.03.2013. |
| OA | prefix | letters | Landkreis Oberallgäu | Bayern | oui | Actuellement attribué. |
| OAL | prefix | letters | Landkreis Ostallgäu | Bayern | oui | Actuellement attribué. |
| OB | prefix | letters | Stadt Oberhausen | Nordrhein-Westfalen | oui | Actuellement attribué. |
| OBB | prefix | letters | Landkreis Miltenberg | Bayern | oui | Dérivé du nom Obernburg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 15.01.2018. |
| OBG | prefix | letters | Landkreis Stendal | Sachsen-Anhalt | oui | Dérivé du nom Osterburg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27.11.2012. |
| OC | prefix | letters | Landkreis Börde | Sachsen-Anhalt | oui | Dérivé du nom Oschersleben. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27.11.2012. |
| OCH | prefix | letters | Landkreis Würzburg | Bayern | oui | Dérivé du nom Ochsenfurt. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10.07.2013. |
| OD | prefix | letters | Kreis Stormarn | Schleswig-Holstein | oui | Dérivé du nom Bad Oldesloe. |
| OE | prefix | letters | Kreis Olpe | Nordrhein-Westfalen | oui | Actuellement attribué. |
| OF | prefix | letters | Stadt Offenbach am Main / Landkreis Offenbach | Hessen | oui | Utilisé par la ville et l'arrondissement. |
| OG | prefix | letters | Ortenaukreis | Baden-Württemberg | oui | Dérivé du nom Offenburg. |
| OH | prefix | letters | Kreis Ostholstein | Schleswig-Holstein | oui | Actuellement attribué. |
| OHA | prefix | letters | Landkreis Göttingen ohne die Stadt Göttingen | Niedersachsen | oui | Dérivé du nom Osterode am Harz. Peut être choisi depuis le 01.11.2016 dans le cadre de la libéralisation des plaques d'immatriculation. |
| ÖHR | prefix | letters | Hohenlohekreis | Baden-Württemberg | oui | Dérivé du nom Öhringen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10.02.2015. |
| OHV | prefix | letters | Landkreis Oberhavel | Brandenburg | oui | Actuellement attribué. |
| OHZ | prefix | letters | Landkreis Osterholz | Niedersachsen | oui | Actuellement attribué. |
| OK | prefix | letters | Landkreis Börde | Sachsen-Anhalt | oui | Dérivé du nom Ohrekreis. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27.11.2012. |
| OL | prefix | letters | Stadt Oldenburg / Landkreis Oldenburg | Niedersachsen | oui | Utilisé par la ville et l'arrondissement. |
| OLD | prefix | letters | Kreis Oldenburg in Holstein | Schleswig-Holstein | non | En voie de retrait (n'est plus attribué depuis le 26.04.1970) ; gestion : autorité d'immatriculation Ostholstein. |
| OP | prefix | letters | Stadt Leverkusen | Nordrhein-Westfalen | oui | Dérivé du nom Opladen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 03.08.2015. |
| OPR | prefix | letters | Landkreis Ostprignitz-Ruppin | Brandenburg | oui | Actuellement attribué. |
| OR | prefix | letters | Landkreis Oranienburg | Brandenburg | non | En voie de retrait (n'est plus attribué depuis le 01.01.1994) ; gestion : autorité d'immatriculation Oberhavel. |
| OS | prefix | letters | Stadt Osnabrück / Landkreis Osnabrück | Niedersachsen | oui | Utilisé par la ville et l'arrondissement. |
| OSL | prefix | letters | Landkreis Oberspreewald-Lausitz | Brandenburg | oui | Actuellement attribué. |
| OTT | prefix | letters | Landkreis Land Hadeln | Niedersachsen | non | En voie de retrait (n'est plus attribué depuis le 05.04.1978) ; gestion : autorité d'immatriculation Cuxhaven. |
| OTW | prefix | letters | Landkreis Neunkirchen | Saarland | oui | Dérivé du nom Ottweiler. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 18.10.2021. |
| OVI | prefix | letters | Landkreis Schwandorf | Bayern | oui | Dérivé du nom Oberviechtach. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10.07.2013. |
| OVL | prefix | letters | Vogtlandkreis | Sachsen | oui | Dérivé du nom Obervogtland. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 09.11.2012. |
| OVP | prefix | letters | Landkreis Vorpommern-Greifswald | Mecklenburg-Vorpommern | non | Selon le KBA, toujours fixé, mais non attribué. Ancien code de l'arrondissement d'Ostvorpommern, en voie de retrait. |
| OZ | prefix | letters | Landkreis Nordsachsen | Sachsen | oui | Dérivé du nom Oschatz. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 09.11.2012. |
| P | prefix | letters | Stadt Potsdam | Brandenburg | oui | En voie de retrait pour l'ancien arrondissement (gestion : autorité d'immatriculation Potsdam-Mittelmark). |
| PA | prefix | letters | Stadt Passau / Landkreis Passau | Bayern | oui | Utilisé par la ville et l'arrondissement. |
| PAF | prefix | letters | Landkreis Pfaffenhofen an der Ilm | Bayern | oui | Actuellement attribué. |
| PAN | prefix | letters | Landkreis Rottal-Inn | Bayern | oui | Dérivé du nom Pfarrkirchen. |
| PAR | prefix | letters | Landkreis Kelheim / Landkreis Neumarkt in der Oberpfalz | Bayern | oui | Dérivé du nom Parsberg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10.07.2013. Utilisé par plusieurs districts d'immatriculation. |
| PB | prefix | letters | Kreis Paderborn | Nordrhein-Westfalen | oui | Actuellement attribué. |
| PCH | prefix | letters | Landkreis Ludwigslust-Parchim | Mecklenburg-Vorpommern | oui | Peut être choisi depuis le 01.08.2013 dans le cadre de la libéralisation des plaques d'immatriculation. |
| PE | prefix | letters | Landkreis Peine | Niedersachsen | oui | Actuellement attribué. |
| PEG | prefix | letters | Landkreis Bayreuth / Landkreis Forchheim / Landkreis Nürnberger Land | Bayern | oui | Dérivé du nom Pegnitz. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10.07.2013. Utilisé par plusieurs districts d'immatriculation. |
| PER | prefix | letters | Landkreis Perleberg | Brandenburg | non | En voie de retrait (n'est plus attribué depuis le 01.01.1994) ; gestion : autorité d'immatriculation Prignitz. |
| PF | prefix | letters | Stadt Pforzheim / Enzkreis | Baden-Württemberg | oui | Utilisé par la ville et l'arrondissement. |
| PI | prefix | letters | Kreis Pinneberg | Schleswig-Holstein | oui | Actuellement attribué. |
| PIR | prefix | letters | Landkreis Sächsische Schweiz-Osterzgebirge | Sachsen | oui | Dérivé du nom Pirna. |
| PK | prefix | letters | Landkreis Pritzwalk | Brandenburg | non | En voie de retrait (n'est plus attribué depuis le 01.01.1994) ; gestion : autorité d'immatriculation Prignitz. |
| PL | prefix | letters | Vogtlandkreis | Sachsen | oui | Dérivé du nom Plauen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 09.11.2012. |
| PLÖ | prefix | letters | Kreis Plön | Schleswig-Holstein | oui | Actuellement attribué. |
| PM | prefix | letters | Landkreis Potsdam-Mittelmark | Brandenburg | oui | Actuellement attribué. |
| PN | prefix | letters | Saale-Orla-Kreis | Thüringen | oui | Dérivé du nom Pößneck. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 29.11.2012. |
| PR | prefix | letters | Landkreis Prignitz | Brandenburg | oui | Actuellement attribué. |
| PRÜ | prefix | letters | Eifelkreis Bitburg-Prüm | Rheinland-Pfalz | oui | Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 14.11.2012. |
| PS | prefix | letters | Stadt Pirmasens / Landkreis Südwestpfalz | Rheinland-Pfalz | oui | Utilisé par la ville et l'arrondissement. |
| PW | prefix | letters | Landkreis Vorpommern-Greifswald ohne die Stadt Greifswald | Mecklenburg-Vorpommern | oui | Dérivé du nom Pasewalk. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 14.03.2013. |
| PZ | prefix | letters | Landkreis Uckermark | Brandenburg | oui | Dérivé du nom Prenzlau. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 03.04.2014. |
| QFT | prefix | letters | Saalekreis | Sachsen-Anhalt | oui | Dérivé du nom Querfurt. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27.11.2012. |
| QLB | prefix | letters | Landkreis Harz | Sachsen-Anhalt | oui | Dérivé du nom Quedlinburg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27.11.2012. |
| R | prefix | letters | Stadt Regensburg / Landkreis Regensburg | Bayern | oui | Utilisé par la ville et l'arrondissement. |
| RA | prefix | letters | Landkreis Rastatt | Baden-Württemberg | oui | Actuellement attribué. |
| RC | prefix | letters | Vogtlandkreis | Sachsen | oui | Dérivé du nom Reichenbach. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 09.11.2012. |
| RD | prefix | letters | Kreis Rendsburg-Eckernförde | Schleswig-Holstein | oui | Actuellement attribué. |
| RDG | prefix | letters | Landkreis Vorpommern-Rügen ohne die Stadt Stralsund | Mecklenburg-Vorpommern | oui | Dérivé du nom Ribnitz-Damgarten. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 15.03.2013. |
| RE | prefix | letters | Kreis Recklinghausen | Nordrhein-Westfalen | oui | Actuellement attribué. |
| REG | prefix | letters | Landkreis Regen | Bayern | oui | Actuellement attribué. |
| REH | prefix | letters | Landkreis Hof / Landkreis Wunsiedel im Fichtelgebirge | Bayern | oui | Dérivé du nom Rehau. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10.07.2013. Utilisé par plusieurs districts d'immatriculation. |
| REI | prefix | letters | Landkreis Berchtesgadener Land | Bayern | oui | Dérivé du nom Bad Reichenhall. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 15.09.2016. |
| RG | prefix | letters | Landkreis Meißen | Sachsen | oui | Dérivé du nom Riesa, Großenhain. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 09.11.2012. |
| RH | prefix | letters | Landkreis Roth | Bayern | oui | Actuellement attribué. |
| RI | prefix | letters | Landkreis Schaumburg | Niedersachsen | oui | Dérivé du nom Rinteln. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 15.11.2012. |
| RID | prefix | letters | Landkreis Kelheim | Bayern | oui | Dérivé du nom Riedenburg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10.07.2013. |
| RIE | prefix | letters | Landkreis Meißen | Sachsen | oui | Dérivé du nom Riesa. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 09.11.2012. |
| RL | prefix | letters | Landkreis Mittelsachsen | Sachsen | oui | Dérivé du nom Rochlitz. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 09.11.2012. |
| RM | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | oui | Dérivé du nom Röbel/Müritz. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 18.03.2013. |
| RN | prefix | letters | Landkreis Havelland | Brandenburg | oui | Dérivé du nom Rathenow. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 04.01.2016. |
| RO | prefix | letters | Stadt Rosenheim / Landkreis Rosenheim | Bayern | oui | Utilisé par la ville et l'arrondissement. |
| ROD | prefix | letters | Landkreis Cham / Landkreis Schwandorf | Bayern | oui | Dérivé du nom Roding. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10.07.2013. Utilisé par plusieurs districts d'immatriculation. |
| ROF | prefix | letters | Landkreis Hersfeld-Rotenburg | Hessen | oui | Dérivé du nom Rotenburg an der Fulda. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 01.08.2013. |
| ROK | prefix | letters | Donnersbergkreis | Rheinland-Pfalz | oui | Dérivé du nom Rockenhausen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 15.07.2013. |
| ROL | prefix | letters | Landkreis Kelheim / Landkreis Landshut | Bayern | oui | Dérivé du nom Rottenburg an der Laaber. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10.07.2013. Utilisé par plusieurs districts d'immatriculation. |
| ROS | prefix | letters | Landkreis Rostock | Mecklenburg-Vorpommern | oui | Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 18.03.2013. |
| ROT | prefix | letters | Landkreis Ansbach | Bayern | oui | Dérivé du nom Rothenburg ob der Tauber. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10.07.2013. |
| ROW | prefix | letters | Landkreis Rotenburg (Wümme) | Niedersachsen | oui | Actuellement attribué. |
| RP | prefix | letters | Rhein-Pfalz-Kreis | Rheinland-Pfalz | oui | Actuellement attribué. |
| RS | prefix | letters | Stadt Remscheid | Nordrhein-Westfalen | oui | Actuellement attribué. |
| RSL | prefix | letters | Stadt Dessau-Roßlau | Sachsen-Anhalt | oui | Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27.11.2012. |
| RT | prefix | letters | Landkreis Reutlingen | Baden-Württemberg | oui | Actuellement attribué. |
| RU | prefix | letters | Landkreis Saalfeld-Rudolstadt | Thüringen | oui | Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 29.11.2012. |
| RÜD | prefix | letters | Rheingau-Taunus-Kreis | Hessen | oui | Dérivé du nom Rüdesheim. |
| RÜG | prefix | letters | Landkreis Vorpommern-Rügen ohne die Stadt Stralsund | Mecklenburg-Vorpommern | oui | Peut être choisi depuis le 15.03.2013 dans le cadre de la libéralisation des plaques d'immatriculation. |
| RV | prefix | letters | Landkreis Ravensburg | Baden-Württemberg | oui | Actuellement attribué. |
| RW | prefix | letters | Landkreis Rottweil | Baden-Württemberg | oui | Actuellement attribué. |
| RY | prefix | letters | Stadt Rheydt | Nordrhein-Westfalen | non | En voie de retrait (n'est plus attribué depuis le 01.01.1975) ; gestion : autorité d'immatriculation de la ville de Mönchengladbach. |
| RZ | prefix | letters | Kreis Herzogtum Lauenburg | Schleswig-Holstein | oui | Dérivé du nom Ratzeburg. |
| S | prefix | letters | Stadt Stuttgart | Baden-Württemberg | oui | Actuellement attribué. |
| SAB | prefix | letters | Landkreis Trier-Saarburg | Rheinland-Pfalz | oui | Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 19.11.2012. |
| SAD | prefix | letters | Landkreis Schwandorf | Bayern | oui | Actuellement attribué. |
| SÄK | prefix | letters | Landkreis Waldshut | Baden-Württemberg | oui | Dérivé du nom Bad Säckingen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 15.03.2021. |
| SAN | prefix | letters | Landkreis Hof / Landkreis Kronach / Landkreis Kulmbach | Bayern | oui | Dérivé du nom Stadtsteinach. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10.07.2013. Utilisé par plusieurs districts d'immatriculation. |
| SAW | prefix | letters | Altmarkkreis Salzwedel | Sachsen-Anhalt | oui | Actuellement attribué. |
| SB | prefix | letters | Regionalverband Saarbrücken ohne die Stadt Völklingen | Saarland | oui | Actuellement attribué. |
| SBG | prefix | letters | Landkreis Vorpommern-Greifswald ohne die Stadt Greifswald | Mecklenburg-Vorpommern | oui | Dérivé du nom Strasburg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10.07.2013. |
| SBK | prefix | letters | Salzlandkreis | Sachsen-Anhalt | oui | Dérivé du nom Schönebeck. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27.11.2012. |
| SC | prefix | letters | Stadt Schwabach | Bayern | oui | En voie de retrait pour l'ancien arrondissement (gestion : autorité d'immatriculation Roth). |
| SCZ | prefix | letters | Saale-Orla-Kreis | Thüringen | oui | Dérivé du nom Schleiz. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 29.11.2012. |
| SDH | prefix | letters | Kyffhäuserkreis | Thüringen | oui | Dérivé du nom Sondershausen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 29.11.2012. |
| SDL | prefix | letters | Landkreis Stendal | Sachsen-Anhalt | oui | Actuellement attribué. |
| SDT | prefix | letters | Landkreis Uckermark | Brandenburg | oui | Dérivé du nom Schwedt. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 03.04.2014. |
| SE | prefix | letters | Kreis Segeberg | Schleswig-Holstein | oui | Actuellement attribué. |
| SEB | prefix | letters | Landkreis Sächsische Schweiz-Osterzgebirge | Sachsen | oui | Dérivé du nom Sebnitz. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 12.11.2012. |
| SEE | prefix | letters | Landkreis Märkisch-Oderland | Brandenburg | oui | Dérivé du nom Seelow. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 18.03.2013. |
| SEF | prefix | letters | Landkreis Neustadt an der Aisch-Bad Windsheim | Bayern | oui | Dérivé du nom Scheinfeld. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10.07.2013. |
| SEL | prefix | letters | Landkreis Wunsiedel im Fichtelgebirge | Bayern | oui | Dérivé du nom Selb. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10.07.2013. |
| SF | prefix | letters | Landkreis Sonthofen / Landkreis Oberallgäu | Bayern | non | En voie de retrait (n'est plus attribué depuis le 12.02.1979) ; gestion : autorité d'immatriculation Oberallgäu. |
| SFA | prefix | letters | Landkreis Soltau-Fallingbostel | Niedersachsen | non | En voie de retrait (n'est plus attribué depuis le 01.08.2011) ; gestion : autorité d'immatriculation Heidekreis. |
| SFB | prefix | letters | Landkreis Oberspreewald-Lausitz | Brandenburg | oui | Dérivé du nom Senftenberg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 15.03.2013. |
| SFT | prefix | letters | Salzlandkreis | Sachsen-Anhalt | oui | Dérivé du nom Staßfurt. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27.11.2012. |
| SG | prefix | letters | Stadt Solingen | Nordrhein-Westfalen | oui | Actuellement attribué. |
| SGH | prefix | letters | Landkreis Mansfeld-Südharz | Sachsen-Anhalt | oui | Dérivé du nom Sangerhausen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27.11.2012. |
| SHA | prefix | letters | Landkreis Schwäbisch Hall | Baden-Württemberg | oui | Actuellement attribué. |
| SHG | prefix | letters | Landkreis Schaumburg | Niedersachsen | oui | Dérivé du nom Stadthagen. |
| SHK | prefix | letters | Saale-Holzland-Kreis | Thüringen | oui | Actuellement attribué. |
| SHL | prefix | letters | Stadt Suhl | Thüringen | oui | En voie de retrait pour l'ancien arrondissement (gestion : autorité d'immatriculation Hildburghausen). |
| SI | prefix | letters | Kreis Siegen-Wittgenstein | Nordrhein-Westfalen | oui | Actuellement attribué. |
| SIG | prefix | letters | Landkreis Sigmaringen | Baden-Württemberg | oui | Actuellement attribué. |
| SIM | prefix | letters | Rhein-Hunsrück-Kreis | Rheinland-Pfalz | oui | Dérivé du nom Simmern. |
| SK | prefix | letters | Saalekreis | Sachsen-Anhalt | oui | Actuellement attribué. |
| SL | prefix | letters | Kreis Schleswig-Flensburg | Schleswig-Holstein | oui | Actuellement attribué. |
| SLE | prefix | letters | Kreis Düren / Kreis Euskirchen | Nordrhein-Westfalen | oui | Dérivé du nom Schleiden. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 20.02.2013. Utilisé par plusieurs districts d'immatriculation. |
| SLF | prefix | letters | Landkreis Saalfeld-Rudolstadt | Thüringen | oui | Actuellement attribué. |
| SLG | prefix | letters | Landkreis Ravensburg / Landkreis Sigmaringen | Baden-Württemberg | oui | Dérivé du nom Saulgau. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 22.07.2020. Utilisé par plusieurs districts d'immatriculation. |
| SLK | prefix | letters | Salzlandkreis | Sachsen-Anhalt | oui | Actuellement attribué. |
| SLN | prefix | letters | Landkreis Altenburger Land | Thüringen | oui | Dérivé du nom Schmölln. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 29.11.2012. |
| SLS | prefix | letters | Landkreis Saarlouis | Saarland | oui | Actuellement attribué. |
| SLÜ | prefix | letters | Main-Kinzig-Kreis | Hessen | oui | Dérivé du nom Schlüchtern. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 02.01.2013. |
| SLZ | prefix | letters | Wartburgkreis | Thüringen | oui | Dérivé du nom Bad Salzungen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 29.11.2012. |
| SM | prefix | letters | Landkreis Schmalkalden-Meiningen | Thüringen | oui | Actuellement attribué. |
| SMÜ | prefix | letters | Landkreis Augsburg | Bayern | oui | Dérivé du nom Schwabmünchen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 01.03.2017. |
| SN | prefix | letters | Stadt Schwerin | Mecklenburg-Vorpommern | oui | En voie de retrait pour l'ancien arrondissement (gestion : autorité d'immatriculation Ludwigslust-Parchim). |
| SNH | prefix | letters | Rhein-Neckar-Kreis | Baden-Württemberg | oui | Dérivé du nom Sinsheim. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 01.10.2026. |
| SO | prefix | letters | Kreis Soest | Nordrhein-Westfalen | oui | Actuellement attribué. |
| SOB | prefix | letters | Landkreis Neuburg-Schrobenhausen | Bayern | oui | Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10.07.2013. |
| SOG | prefix | letters | Landkreis Weilheim-Schongau | Bayern | oui | Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 16.09.2013. |
| SOK | prefix | letters | Saale-Orla-Kreis | Thüringen | oui | Actuellement attribué. |
| SOL | prefix | letters | Landkreis Soltau | Niedersachsen | non | En voie de retrait (n'est plus attribué depuis le 05.04.1978) ; gestion : autorité d'immatriculation Heidekreis. |
| SÖM | prefix | letters | Landkreis Sömmerda | Thüringen | oui | Actuellement attribué. |
| SON | prefix | letters | Landkreis Sonneberg | Thüringen | oui | Actuellement attribué. |
| SP | prefix | letters | Stadt Speyer | Rheinland-Pfalz | oui | En voie de retrait pour l'ancien arrondissement (gestion : autorité d'immatriculation Rhein-Pfalz-Kreis). |
| SPB | prefix | letters | Landkreis Spree-Neiße | Brandenburg | oui | Dérivé du nom Spremberg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 19.03.2013. |
| SPN | prefix | letters | Landkreis Spree-Neiße | Brandenburg | oui | Actuellement attribué. |
| SPR | prefix | letters | Landkreis Springe | Niedersachsen | non | En voie de retrait (n'est plus attribué depuis le 01.03.1974) ; gestion : autorité d'immatriculation Region Hannover. Réintroduction annoncée dans la Region Hannover (prévue pour 2027), pas encore attribué. |
| SR | prefix | letters | Landkreis Straubing-Bogen / Stadt Straubing | Bayern | oui | Utilisé par la ville et l'arrondissement. |
| SRB | prefix | letters | Landkreis Märkisch-Oderland | Brandenburg | oui | Dérivé du nom Strausberg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 18.03.2013. |
| SRO | prefix | letters | Saale-Holzland-Kreis | Thüringen | oui | Dérivé du nom Stadtroda. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 29.11.2012. |
| ST | prefix | letters | Kreis Steinfurt | Nordrhein-Westfalen | oui | Actuellement attribué. |
| STA | prefix | letters | Landkreis Starnberg | Bayern | oui | Actuellement attribué. |
| STB | prefix | letters | Landkreis Ludwigslust-Parchim | Mecklenburg-Vorpommern | oui | Dérivé du nom Sternberg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 01.08.2013. |
| STD | prefix | letters | Landkreis Stade | Niedersachsen | oui | Actuellement attribué. |
| STE | prefix | letters | Landkreis Lichtenfels | Bayern | oui | Dérivé du nom Staffelstein. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 16.07.2013. |
| STH | prefix | letters | Landkreis Schaumburg-Lippe | Niedersachsen | non | En voie de retrait (n'est plus attribué depuis le 05.04.1978) ; gestion : autorité d'immatriculation Schaumburg. |
| STL | prefix | letters | Erzgebirgskreis | Sachsen | oui | Dérivé du nom Stollberg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 09.11.2012. |
| STO | prefix | letters | Landkreis Konstanz / Landkreis Sigmaringen | Baden-Württemberg | oui | Dérivé du nom Stockach. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 01.03.2021. Utilisé par plusieurs districts d'immatriculation. |
| SU | prefix | letters | Rhein-Sieg-Kreis | Nordrhein-Westfalen | oui | Dérivé du nom Siegburg. |
| SUL | prefix | letters | Landkreis Amberg-Sulzbach | Bayern | oui | Dérivé du nom Sulzbach-Rosenberg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 12.07.2013. |
| SÜW | prefix | letters | Landkreis Südliche Weinstraße | Rheinland-Pfalz | oui | Actuellement attribué. |
| SW | prefix | letters | Stadt Schweinfurt / Landkreis Schweinfurt | Bayern | oui | Utilisé par la ville et l'arrondissement. |
| SWA | prefix | letters | Rheingau-Taunus-Kreis | Hessen | oui | Dérivé du nom Schwalbach. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 15.08.2013. |
| SY | prefix | letters | Landkreis Diepholz | Niedersachsen | oui | Dérivé du nom Syke. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 23.04.2018. |
| SZ | prefix | letters | Stadt Salzgitter | Niedersachsen | oui | Actuellement attribué. |
| SZB | prefix | letters | Erzgebirgskreis | Sachsen | oui | Dérivé du nom Schwarzenberg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 09.11.2012. |
| TBB | prefix | letters | Main-Tauber-Kreis | Baden-Württemberg | oui | Dérivé du nom Tauberbischofsheim. |
| TDO | prefix | letters | Landkreis Nordsachsen | Sachsen | oui | Dérivé du nom Torgau, Delitzsch, Oschatz. |
| TE | prefix | letters | Kreis Steinfurt | Nordrhein-Westfalen | oui | Dérivé du nom Tecklenburg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 03.07.2013. |
| TET | prefix | letters | Landkreis Rostock | Mecklenburg-Vorpommern | oui | Dérivé du nom Teterow. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 18.03.2013. |
| TF | prefix | letters | Landkreis Teltow-Fläming | Brandenburg | oui | Actuellement attribué. |
| TG | prefix | letters | Landkreis Nordsachsen | Sachsen | oui | Dérivé du nom Torgau. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 09.11.2012. |
| TIR | prefix | letters | Landkreis Tirschenreuth | Bayern | oui | Actuellement attribué. |
| TO | prefix | letters | Landkreis Nordsachsen | Sachsen | oui | Dérivé du nom Torgau, Oschatz. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 09.11.2012. |
| TÖL | prefix | letters | Landkreis Bad Tölz-Wolfratshausen | Bayern | oui | Actuellement attribué. |
| TÖN | prefix | letters | Kreis Eiderstedt | Schleswig-Holstein | non | En voie de retrait (n'est plus attribué depuis le 26.04.1970) ; gestion : autorité d'immatriculation Nordfriesland. |
| TP | prefix | letters | Landkreis Uckermark | Brandenburg | oui | Dérivé du nom Templin. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 03.04.2014. |
| TR | prefix | letters | Stadt Trier / Landkreis Trier-Saarburg | Rheinland-Pfalz | oui | Utilisé par la ville et l'arrondissement. |
| TS | prefix | letters | Landkreis Traunstein | Bayern | oui | Actuellement attribué. |
| TT | prefix | letters | Bodenseekreis | Baden-Württemberg | oui | Dérivé du nom Tettnang. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 03.02.2020. |
| TÜ | prefix | letters | Landkreis Tübingen | Baden-Württemberg | oui | Actuellement attribué. |
| TUT | prefix | letters | Landkreis Tuttlingen | Baden-Württemberg | oui | Actuellement attribué. |
| ÜB | prefix | letters | Bodenseekreis / Landkreis Ravensburg / Landkreis Sigmaringen | Baden-Württemberg | oui | Dérivé du nom Überlingen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 03.02.2020. Utilisé par plusieurs districts d'immatriculation. |
| UE | prefix | letters | Landkreis Uelzen | Niedersachsen | oui | Actuellement attribué. |
| UEM | prefix | letters | Landkreis Vorpommern-Greifswald ohne die Stadt Greifswald | Mecklenburg-Vorpommern | oui | Dérivé du nom Ueckermünde. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 14.03.2013. |
| UER | prefix | letters | Landkreis Vorpommern-Greifswald | Mecklenburg-Vorpommern | non | Selon le KBA, toujours fixé, mais non attribué. Ancien code de l'arrondissement d'Uecker-Randow, en voie de retrait. |
| UFF | prefix | letters | Landkreis Neustadt an der Aisch-Bad Windsheim | Bayern | oui | Dérivé du nom Uffenheim. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10.07.2013. |
| UH | prefix | letters | Unstrut-Hainich-Kreis | Thüringen | oui | Actuellement attribué. |
| UL | prefix | letters | Stadt Ulm / Alb-Donau-Kreis | Baden-Württemberg | oui | Utilisé par la ville et l'arrondissement. |
| UM | prefix | letters | Landkreis Uckermark | Brandenburg | oui | Actuellement attribué. |
| UN | prefix | letters | Kreis Unna | Nordrhein-Westfalen | oui | Actuellement attribué. |
| USI | prefix | letters | Hochtaunuskreis | Hessen | oui | Dérivé du nom Usingen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 02.01.2013. |
| V | prefix | letters | Vogtlandkreis | Sachsen | oui | Actuellement attribué. |
| VAI | prefix | letters | Landkreis Ludwigsburg | Baden-Württemberg | oui | Dérivé du nom Vaihingen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 14.07.2014. |
| VB | prefix | letters | Vogelsbergkreis | Hessen | oui | Actuellement attribué. |
| VEC | prefix | letters | Landkreis Vechta | Niedersachsen | oui | Actuellement attribué. |
| VER | prefix | letters | Landkreis Verden | Niedersachsen | oui | Actuellement attribué. |
| VG | prefix | letters | Landkreis Vorpommern-Greifswald | Mecklenburg-Vorpommern | oui | Actuellement attribué. |
| VIB | prefix | letters | Landkreis Landshut / Landkreis Mühldorf a.Inn / Landkreis Rottal-Inn | Bayern | oui | Dérivé du nom Vilsbiburg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10.07.2013. Utilisé par plusieurs districts d'immatriculation. |
| VIE | prefix | letters | Kreis Viersen | Nordrhein-Westfalen | oui | Actuellement attribué. |
| VIT | prefix | letters | Landkreis Regen | Bayern | oui | Dérivé du nom Viechtach. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 01.03.2018. |
| VK | prefix | letters | Stadt Völklingen | Saarland | oui | Actuellement attribué. |
| VL | prefix | letters | Landkreis Villingen | Baden-Württemberg | non | En voie de retrait (n'est plus attribué depuis le 01.01.1972) ; gestion : autorité d'immatriculation Schwarzwald-Baar-Kreis. |
| VOF | prefix | letters | Landkreis Vilshofen | Bayern | non | En voie de retrait (n'est plus attribué depuis le 01.05.1973) ; gestion : autorités d'immatriculation Passau et Deggendorf. |
| VOH | prefix | letters | Landkreis Neustadt an der Waldnaab | Bayern | oui | Dérivé du nom Vohenstrauß. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10.07.2013. |
| VR | prefix | letters | Landkreis Vorpommern-Rügen ohne die Stadt Stralsund | Mecklenburg-Vorpommern | oui | Actuellement attribué. |
| VS | prefix | letters | Schwarzwald-Baar-Kreis | Baden-Württemberg | oui | Dérivé du nom Villingen-Schwenningen. |
| W | prefix | letters | Stadt Wuppertal | Nordrhein-Westfalen | oui | Actuellement attribué. |
| WA | prefix | letters | Landkreis Waldeck-Frankenberg | Hessen | oui | Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 04.11.2013. |
| WAF | prefix | letters | Kreis Warendorf | Nordrhein-Westfalen | oui | Actuellement attribué. |
| WAK | prefix | letters | Wartburgkreis | Thüringen | oui | Actuellement attribué. |
| WAN | prefix | letters | Stadt Herne | Nordrhein-Westfalen | oui | Dérivé du nom Wanne. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 12.12.2012. |
| WAR | prefix | letters | Kreis Höxter | Nordrhein-Westfalen | oui | Dérivé du nom Warburg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 08.11.2019. |
| WAT | prefix | letters | Stadt Bochum | Nordrhein-Westfalen | oui | Dérivé du nom Wattenscheid. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 14.11.2012. |
| WB | prefix | letters | Landkreis Wittenberg | Sachsen-Anhalt | oui | Actuellement attribué. |
| WBG | prefix | letters | Stadt Wolfsburg | Niedersachsen | non | Selon le KBA, fixé mais non attribué (Wolfsburg utilise WOB). |
| WBS | prefix | letters | Landkreis Eichsfeld | Thüringen | oui | Dérivé du nom Worbis. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 29.11.2012. |
| WD | prefix | letters | Kreis Wiedenbrück | Nordrhein-Westfalen | non | En voie de retrait (n'est plus attribué depuis le 01.01.1973) ; gestion : autorité d'immatriculation Gütersloh. |
| WDA | prefix | letters | Landkreis Zwickau | Sachsen | oui | Dérivé du nom Werdau. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 09.11.2012. |
| WE | prefix | letters | Stadt Weimar | Thüringen | oui | En voie de retrait pour l'ancien arrondissement (gestion : autorité d'immatriculation Weimarer Land). |
| WEB | prefix | letters | Oberwesterwaldkreis | Rheinland-Pfalz | non | En voie de retrait (n'est plus attribué depuis le 16.03.1974) ; gestion : autorité d'immatriculation Westerwaldkreis. |
| WEG | prefix | letters | Landkreis Wegscheid | Bayern | non | En voie de retrait (n'est plus attribué depuis le 01.05.1973) ; gestion : autorité d'immatriculation Passau. |
| WEL | prefix | letters | Landkreis Limburg-Weilburg | Hessen | oui | Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 02.01.2013. |
| WEM | prefix | letters | Landkreis Wesermünde | Niedersachsen | non | En voie de retrait (n'est plus attribué depuis le 05.04.1978) ; gestion : autorité d'immatriculation Cuxhaven. |
| WEN | prefix | letters | Stadt Weiden in der Oberpfalz | Bayern | oui | Actuellement attribué. |
| WER | prefix | letters | Landkreis Augsburg / Landkreis Dillingen an der Donau | Bayern | oui | Dérivé du nom Wertingen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10.07.2013. Utilisé par plusieurs districts d'immatriculation. |
| WES | prefix | letters | Kreis Wesel | Nordrhein-Westfalen | oui | Actuellement attribué. |
| WF | prefix | letters | Landkreis Wolfenbüttel | Niedersachsen | oui | Actuellement attribué. |
| WG | prefix | letters | Landkreis Ravensburg | Baden-Württemberg | oui | Dérivé du nom Wangen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 22.07.2020. |
| WHV | prefix | letters | Stadt Wilhelmshaven | Niedersachsen | oui | Actuellement attribué. |
| WI | prefix | letters | Stadt Wiesbaden | Hessen | oui | Actuellement attribué. |
| WIL | prefix | letters | Landkreis Bernkastel-Wittlich | Rheinland-Pfalz | oui | Actuellement attribué. |
| WIS | prefix | letters | Landkreis Nordwestmecklenburg ohne die Stadt Wismar | Mecklenburg-Vorpommern | oui | Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 02.04.2013. |
| WIT | prefix | letters | Ennepe-Ruhr-Kreis | Nordrhein-Westfalen | oui | Dérivé du nom Witten. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 14.11.2012. |
| WIZ | prefix | letters | Werra-Meißner-Kreis | Hessen | oui | Dérivé du nom Witzenhausen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 16.09.2013. |
| WK | prefix | letters | Landkreis Ostprignitz-Ruppin | Brandenburg | oui | Dérivé du nom Wittstock. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 18.03.2013. |
| WL | prefix | letters | Landkreis Harburg | Niedersachsen | oui | Dérivé du nom Winsen (Luhe). |
| WLG | prefix | letters | Landkreis Vorpommern-Greifswald ohne die Stadt Greifswald | Mecklenburg-Vorpommern | oui | Dérivé du nom Wolgast. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 14.03.2013. |
| WM | prefix | letters | Landkreis Weilheim-Schongau | Bayern | oui | Actuellement attribué. |
| WMS | prefix | letters | Landkreis Börde | Sachsen-Anhalt | oui | Dérivé du nom Wolmirstedt. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27.11.2012. |
| WN | prefix | letters | Rems-Murr-Kreis | Baden-Württemberg | oui | Dérivé du nom Waiblingen. |
| WND | prefix | letters | Landkreis St. Wendel | Saarland | oui | Actuellement attribué. |
| WO | prefix | letters | Stadt Worms | Rheinland-Pfalz | oui | Actuellement attribué. |
| WOB | prefix | letters | Stadt Wolfsburg | Niedersachsen | oui | Actuellement attribué. |
| WOH | prefix | letters | Landkreis Kassel | Hessen | oui | Dérivé du nom Wolfhagen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 02.01.2013. |
| WOL | prefix | letters | Landkreis Freudenstadt / Ortenaukreis | Baden-Württemberg | oui | Dérivé du nom Wolfach. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 31.03.2014. Utilisé par plusieurs districts d'immatriculation. |
| WOR | prefix | letters | Landkreis Bad Tölz-Wolfratshausen / Landkreis München / Landkreis Starnberg | Bayern | oui | Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10.07.2013. Utilisé par plusieurs districts d'immatriculation. |
| WOS | prefix | letters | Landkreis Freyung-Grafenau | Bayern | oui | Dérivé du nom Wolfstein. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10.07.2013. |
| WR | prefix | letters | Landkreis Harz | Sachsen-Anhalt | oui | Dérivé du nom Wernigerode. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27.11.2012. |
| WRN | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | oui | Dérivé du nom Waren. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 18.03.2013. |
| WS | prefix | letters | Landkreis Mühldorf a.Inn / Landkreis Rosenheim | Bayern | oui | Dérivé du nom Wasserburg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10.07.2013. Utilisé par plusieurs districts d'immatriculation. |
| WSF | prefix | letters | Burgenlandkreis | Sachsen-Anhalt | oui | Dérivé du nom Weißenfels. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27.11.2012. |
| WST | prefix | letters | Landkreis Ammerland | Niedersachsen | oui | Dérivé du nom Westerstede. |
| WSW | prefix | letters | Landkreis Görlitz | Sachsen | oui | Dérivé du nom Weißwasser. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 09.11.2012. |
| WT | prefix | letters | Landkreis Waldshut | Baden-Württemberg | oui | Actuellement attribué. |
| WTL | prefix | letters | Landkreis Osnabrück | Niedersachsen | oui | Dérivé du nom Wittlage. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 11.06.2018. |
| WTM | prefix | letters | Landkreis Wittmund | Niedersachsen | oui | Actuellement attribué. |
| WÜ | prefix | letters | Stadt Würzburg / Landkreis Würzburg | Bayern | oui | Utilisé par la ville et l'arrondissement. |
| WUG | prefix | letters | Landkreis Weißenburg-Gunzenhausen | Bayern | oui | Actuellement attribué. |
| WÜM | prefix | letters | Landkreis Cham | Bayern | oui | Dérivé du nom Waldmünchen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10.07.2013. |
| WUN | prefix | letters | Landkreis Wunsiedel im Fichtelgebirge | Bayern | oui | Actuellement attribué. |
| WUR | prefix | letters | Landkreis Leipzig | Sachsen | oui | Dérivé du nom Wurzen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 09.11.2012. |
| WW | prefix | letters | Westerwaldkreis | Rheinland-Pfalz | oui | Actuellement attribué. |
| WZ | prefix | letters | Lahn-Dill-Kreis | Hessen | oui | Dérivé du nom Wetzlar. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 01.07.2012. |
| WZL | prefix | letters | Landkreis Börde | Sachsen-Anhalt | oui | Dérivé du nom Wanzleben. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27.11.2012. |
| Z | prefix | letters | Landkreis Zwickau | Sachsen | oui | Actuellement attribué. |
| ZE | prefix | letters | Landkreis Anhalt-Bitterfeld | Sachsen-Anhalt | oui | Dérivé du nom Zerbst. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27.11.2012. |
| ZEL | prefix | letters | Landkreis Cochem-Zell | Rheinland-Pfalz | oui | Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 15.11.2012. |
| ZI | prefix | letters | Landkreis Görlitz | Sachsen | oui | Dérivé du nom Zittau. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 09.11.2012. |
| ZIG | prefix | letters | Schwalm-Eder-Kreis | Hessen | oui | Dérivé du nom Ziegenhain. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 16.03.2015. |
| ZP | prefix | letters | Erzgebirgskreis | Sachsen | oui | Dérivé du nom Zschopau. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 09.11.2012. |
| ZR | prefix | letters | Landkreis Greiz | Thüringen | oui | Dérivé du nom Zeulenroda. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 29.11.2012. |
| ZS | prefix | letters | Landkreis Teltow-Fläming | Brandenburg | oui | Dérivé du nom Zossen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 03.03.2025. |
| ZW | prefix | letters | Stadt Zweibrücken / Landkreis Südwestpfalz | Rheinland-Pfalz | oui | Utilisé par la ville et l'arrondissement. |
| ZZ | prefix | letters | Burgenlandkreis | Sachsen-Anhalt | oui | Dérivé du nom Zeitz. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27.11.2012. |
