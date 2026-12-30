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
- Depuis le 1er novembre 2012, une commune peut délivrer plusieurs caractères (libéralisation des plaques d'immatriculation, "anciennes plaques d'immatriculation"). Un personnage peut aussi appartenir à plusieurs quartiers.

## Statut des données

769 caractères : 714 actifs, 55 non actifs.

- Non actif : 52 caractères expirants ainsi que OVP, UER et WBG (définis selon KBA, mais pas de sortie).
- 28 caractères actifs expirent également dans un cercle antérieur (par exemple AM, C, L, HZ). C'est dans `notes`.

## Modélisation

- Un objet par personnage. Plusieurs districts sont séparés par des « / » dans `region_name`, et en BK il y a aussi deux pays dans `parent_region`.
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

- -https://de.wikipedia.org/wiki/Liste_der_Kfz-Kennzeichen_in_Deutschland
- -https://de.wikipedia.org/wiki/Liste_aller_Kfz-Kennzeichen_der_Bundesrepublik_Deutschland
- -https://de.wikipedia.org/wiki/Liste_der_deutschen_Kfz-Kennzeichen,_die_nicht_mehr_ausgegeben_werden
- -https://de.wikipedia.org/wiki/G%C3%BCltigkeitsbeginn_der_deutschen_Kfz-Kennzeichen
- -https://de.wikipedia.org/wiki/Kennzeichenliberalisierung

## Presse

- VIB dans le quartier de Mühldorf : https://news.muehldorf-tv.de/Newsarchiv/news2019/201901/MT_G0119001.html
- BU, SPR, NRÜ : https://www.radio-hannover.de/hannover-news/springe-neustadt-burgdorf-gruenes-licht-fuer-altkennzeichen

## Codes

| Code | Position | Type | Région | Région parente | Actif | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| A | prefix | letters | Stadt Augsburg / Landkreis Augsburg | Bayern | oui | Utilisé par la ville et le quartier. |
| AA | prefix | letters | Ostalbkreis | Baden-Württemberg | oui | Dérivé d'Aalen. |
| AB | prefix | letters | Stadt Aschaffenburg / Landkreis Aschaffenburg | Bayern | oui | Utilisé par la ville et le quartier. |
| ABG | prefix | letters | Landkreis Altenburger Land | Thüringen | oui | Actuellement émis. |
| ABI | prefix | letters | Landkreis Anhalt-Bitterfeld | Sachsen-Anhalt | oui | Actuellement émis. |
| AC | prefix | letters | Städteregion Aachen | Nordrhein-Westfalen | oui | Actuellement émis. |
| AE | prefix | letters | Vogtlandkreis | Sachsen | oui | Dérivé d'Auerbach. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 9 novembre 2012. |
| AH | prefix | letters | Kreis Borken | Nordrhein-Westfalen | oui | Dérivé de Ahaus. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 1er février 2013. |
| AIB | prefix | letters | Landkreis München / Landkreis Rosenheim | Bayern | oui | Dérivé de Bad Aibling. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 10 juillet 2013. Utilisée par plusieurs districts d'immatriculation. |
| AIC | prefix | letters | Landkreis Aichach-Friedberg | Bayern | oui | Actuellement émis. |
| AK | prefix | letters | Landkreis Altenkirchen (Westerwald) | Rheinland-Pfalz | oui | Actuellement émis. |
| AL | prefix | letters | Landkreis Altena | Nordrhein-Westfalen | non | Diffusé (n'est plus délivré depuis le 1er janvier 1969); Traitement: Märkischer Kreis autorité d'approbation. |
| ALF | prefix | letters | Landkreis Hildesheim | Niedersachsen | oui | Dérivé d'Alfeld. Ancienne plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 15 novembre 2012. |
| ALS | prefix | letters | Landkreis Alsfeld | Hessen | non | Déclassé (n'est plus délivré depuis le 12 février 1979); Traitement: Vogelsbergkreis approbation authority. |
| ALZ | prefix | letters | Landkreis Aschaffenburg | Bayern | oui | Dérivé d'Alzenau. Plaque d'immatriculation réactivée (libéralisation de la plaque d'immatriculation), de nouveau émise depuis le 11 juillet 2013. |
| AM | prefix | letters | Stadt Amberg | Bayern | oui | Expiration pour l'ancien district (transformation: Amberg-Sulzbach) |
| AN | prefix | letters | Stadt Ansbach / Landkreis Ansbach | Bayern | oui | Utilisé par la ville et le quartier. |
| ANA | prefix | letters | Erzgebirgskreis | Sachsen | oui | Dérivé d'Annaberg. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 9 novembre 2012. |
| ANG | prefix | letters | Landkreis Uckermark | Brandenburg | oui | Dérivé d'Angermünde. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), de nouveau émise depuis le 3 avril 2014. |
| ANK | prefix | letters | Landkreis Vorpommern-Greifswald ohne die Stadt Greifswald | Mecklenburg-Vorpommern | oui | Dérivé d'Anklam. Ancienne plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 14 mars 2013. |
| AÖ | prefix | letters | Landkreis Altötting | Bayern | oui | Actuellement émis. |
| AP | prefix | letters | Landkreis Weimarer Land | Thüringen | oui | Dérivé d'Apolda. |
| APD | prefix | letters | Landkreis Weimarer Land | Thüringen | oui | Dérivé d'Apolda. Ancienne plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 29 novembre 2012. |
| AR | prefix | letters | Kreis Arnsberg | Nordrhein-Westfalen | non | (n'est plus délivré depuis le 1er janvier 1975); Traitement: Hochsauerlandkreis registration authority. |
| ARN | prefix | letters | Ilm-Kreis | Thüringen | oui | Dérivé d'Arnstadt. Ancienne plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 29 novembre 2012. |
| ART | prefix | letters | Kyffhäuserkreis | Thüringen | oui | Dérivé d'Artern. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée de nouveau depuis le 29 novembre 2012. |
| AS | prefix | letters | Landkreis Amberg-Sulzbach | Bayern | oui | Actuellement émis. |
| ASD | prefix | letters | Landkreis Aschendorf-Hümmling | Niedersachsen | non | (n'est plus délivré depuis le 5 avril 1978); Traitement : Autorité d'enregistrement Emsland. |
| ASL | prefix | letters | Salzlandkreis | Sachsen-Anhalt | oui | Dérivé d'Aschersleben. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), de nouveau émise depuis le 27 novembre 2012. |
| ASZ | prefix | letters | Erzgebirgskreis | Sachsen | oui | Dérivé d'Aue, Schwarzenberg. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 9 novembre 2012. |
| AT | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | oui | Dérivé d'Altentreptow. Ancienne plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), de nouveau émise depuis le 18 mars 2013. |
| AU | prefix | letters | Erzgebirgskreis | Sachsen | oui | Dérivé d'Aue◄. Ancienne plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 9 novembre 2012. |
| AUR | prefix | letters | Landkreis Aurich | Niedersachsen | oui | Actuellement émis. |
| AW | prefix | letters | Landkreis Ahrweiler | Rheinland-Pfalz | oui | Actuellement émis. |
| AZ | prefix | letters | Landkreis Alzey-Worms | Rheinland-Pfalz | oui | Actuellement émis. |
| AZE | prefix | letters | Landkreis Anhalt-Bitterfeld | Sachsen-Anhalt | oui | Dérivé d' scheduled Dъ Anhalt-Zerbst. Plaque d'immatriculation réactivée (libération des plaques d'immatriculation), délivrée à nouveau depuis le 27 novembre 2012. |
| B | prefix | letters | Berlin | Berlin | oui | Actuellement émis. |
| BA | prefix | letters | Stadt Bamberg / Landkreis Bamberg | Bayern | oui | Utilisé par la ville et le quartier. |
| BAD | prefix | letters | Stadt Baden-Baden | Baden-Württemberg | oui | Actuellement émis. |
| BAR | prefix | letters | Landkreis Barnim | Brandenburg | oui | Actuellement émis. |
| BB | prefix | letters | Landkreis Böblingen | Baden-Württemberg | oui | Actuellement émis. |
| BBG | prefix | letters | Salzlandkreis | Sachsen-Anhalt | oui | PLD de Bernburg. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le states 27 novembre 2012. |
| BC | prefix | letters | Landkreis Biberach | Baden-Württemberg | oui | Actuellement émis. |
| BCH | prefix | letters | Neckar-Odenwald-Kreis | Baden-Württemberg | oui | Dérivé de l'abeille◄. Ancienne plaque d'immatriculation réactivée (libéralisation de la plaque d'immatriculation), délivrée à nouveau depuis le 25 février 2013. |
| BE | prefix | letters | Kreis Warendorf | Nordrhein-Westfalen | oui | PLICATION Dérivée de Beckum. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée states de nouveau depuis le 22 avril 2014. |
| BED | prefix | letters | Landkreis Mittelsachsen | Sachsen | oui | Dérivé de Brand scheduled Reъ de Brand-Erbisdorf. Reactivé ancienne plaque d'immatriculation (libéralisation des plaques d'immatriculation), encore une fois depuis le 9 novembre 2012. |
| BEI | prefix | letters | Landkreis Beilngries | Bayern | non | PLACEMENT (n'est plus délivré depuis le 4 août 1974); Traitement: Eichstätt autorité d'approbation. |
| BEL | prefix | letters | Landkreis Potsdam-Mittelmark | Brandenburg | oui | Dérivé de Bad scheduled Reъ. Reactivé ancienne plaque d'immatriculation (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 5 novembre 2025. |
| BER | prefix | letters | Landkreis Barnim | Brandenburg | oui | PLICATION Dérivée de Bernau. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée states à nouveau depuis le 19 mars 2013. |
| BF | prefix | letters | Kreis Steinfurt | Nordrhein-Westfalen | oui | Dérivé de Burgsteinfur◄. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), de nouveau émise depuis le 3 juillet 2013. |
| BGD | prefix | letters | Landkreis Berchtesgadener Land | Bayern | oui | PL) Réactivé ancienne plaque d'immatriculation (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 15 septembre 2016. states |
| BGL | prefix | letters | Landkreis Berchtesgadener Land | Bayern | oui | Actuellement émis. |
| BH | prefix | letters | Ortenaukreis / Landkreis Rastatt | Baden-Württemberg | oui | Dérivé de B scheduled Reъ dérivé de Bühl. Réactivé ancienne plaque d'immatriculation (libéralisation des plaques d'immatriculation), délivré à nouveau depuis le 9 décembre 2013. Utilisé par plusieurs districts d'immatriculation. |
| BI | prefix | letters | Stadt Bielefeld | Nordrhein-Westfalen | oui | Actuellement émis. |
| BID | prefix | letters | Landkreis Marburg-Biedenkopf | Hessen | oui | PL: Réactivé ancienne plaque d'immatriculation (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 2 janvier 2013. states. |
| BIN | prefix | letters | Landkreis Mainz-Bingen | Rheinland-Pfalz | oui | PLS Réactivé ancienne plaque d'immatriculation (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 15 novembre 2012. states |
| BIR | prefix | letters | Landkreis Birkenfeld | Rheinland-Pfalz | oui | Actuellement émis. |
| BIT | prefix | letters | Eifelkreis Bitburg-Prüm | Rheinland-Pfalz | oui | Actuellement émis. |
| BIW | prefix | letters | Landkreis Bautzen | Sachsen | oui | Dérivé de B scheduled Reъ de Bischofswerda. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), de nouveau émise depuis le 9 novembre 2012. |
| BK | prefix | letters | Rems-Murr-Kreis / Landkreis Schwäbisch Hall / Landkreis Börde | Baden-Württemberg / Sachsen-Anhalt | oui | Depuis le 1er octobre scheduled Depuisъ le 1er octobre 2007, signe du quartier Börde ; comme ancienne plaque d'immatriculation Backnang depuis le 2 décembre 2013 à nouveau dans le quartier Rems-Murr et depuis le 1er septembre 2018 également dans le quartier Schwäbisch Hall. |
| BKS | prefix | letters | Landkreis Bernkastel-Wittlich | Rheinland-Pfalz | oui | PLUS L'ancienne plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), émise à nouveau depuis le 26 states. |
| BL | prefix | letters | Zollernalbkreis | Baden-Württemberg | oui | PLUS DE BALINGEN. |
| BLB | prefix | letters | Kreis Siegen-Wittgenstein | Nordrhein-Westfalen | oui | Dérivé de Bad Berle◄burg. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 13 novembre 2012. |
| BLK | prefix | letters | Burgenlandkreis | Sachsen-Anhalt | oui | Actuellement émis. |
| BM | prefix | letters | Rhein-Erft-Kreis | Nordrhein-Westfalen | oui | PLUS DE Bergheim. |
| BN | prefix | letters | Stadt Bonn | Nordrhein-Westfalen | oui | Actuellement émis. |
| BNA | prefix | letters | Landkreis Leipzig | Sachsen | oui | Dérivé de Borna.◄ Réactivé ancienne plaque d'immatriculation (libéralisation des plaques d'immatriculation), délivré à nouveau depuis le 9 novembre 2012. |
| BO | prefix | letters | Stadt Bochum | Nordrhein-Westfalen | oui | Actuellement émis. |
| BÖ | prefix | letters | Landkreis Börde | Sachsen-Anhalt | oui | PLACEMENT DE L'ancienne plaque d'immatriculation réactivée (libéralisation de la plaque d'immatriculation), délivrée à nouveau states le 27 novembre 2012. |
| BOG | prefix | letters | Landkreis Straubing-Bogen | Bayern | oui | PLACEMENT DE L'ancienne plaque d'immatriculation réactivée (libéralisation de la plaque d'immatriculation), délivrée à nouveau states 2 juillet 2018. |
| BOH | prefix | letters | Kreis Borken | Nordrhein-Westfalen | oui | PLD de Bocholt. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis states 1 février 2013. |
| BOR | prefix | letters | Kreis Borken | Nordrhein-Westfalen | oui | Actuellement émis. |
| BOT | prefix | letters | Stadt Bottrop | Nordrhein-Westfalen | oui | Actuellement émis. |
| BR | prefix | letters | Landkreis Karlsruhe | Baden-Württemberg | oui | Dérivé de Bruchs◄al. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), de nouveau émise depuis le 3 février 2025. |
| BRA | prefix | letters | Landkreis Wesermarsch | Niedersachsen | oui | PLUS DE BRUTE. |
| BRB | prefix | letters | Stadt Brandenburg an der Havel | Brandenburg | oui | PL: Expiration pour l'ancien district (transformation: Potsdam-Mittelmark) |
| BRG | prefix | letters | Landkreis Jerichower Land | Sachsen-Anhalt | oui | PLUS DE CHEF. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le states 27 novembre 2012. |
| BRI | prefix | letters | Kreis Brilon | Nordrhein-Westfalen | non | (n'est plus délivré depuis le 1er janvier 1975); Traitement: Hochsauerlandkreis registration authority. |
| BRK | prefix | letters | Landkreis Bad Kissingen | Bayern | oui | Dérivé de Bad scheduled Reъ Derivé de Bad Brückenau. Reactivé ancienne plaque d'immatriculation (libéralisation des plaques d'immatriculation), délivré à nouveau depuis le 10 juillet 2013. |
| BRL | prefix | letters | Landkreis Goslar | Niedersachsen | oui | Dérivé de Braunlage◄. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), de nouveau émise depuis le 15 novembre 2012. |
| BRV | prefix | letters | Landkreis Rotenburg (Wümme) | Niedersachsen | oui | Dérivé de Bremerv◄de. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), à nouveau depuis le 15 novembre 2012. |
| BS | prefix | letters | Stadt Braunschweig | Niedersachsen | oui | Actuellement émis. |
| BSB | prefix | letters | Landkreis Osnabrück | Niedersachsen | oui | Dérivé de Ber scheduled Reъ dérivé de Bersenbrück. Réactivé ancienne plaque d'immatriculation (libéralisation des plaques de licence), publié à nouveau depuis le 11 juin 2018. |
| BSK | prefix | letters | Landkreis Oder-Spree | Brandenburg | oui | Dériquatoriale de Beeskow. Regly Reactivé vieille plaque d'immatriculation (la libéralisation des plaques de licence), délivrée à nouveauhurplo depuis le 1er septembre 2017. |
| BT | prefix | letters | Stadt Bayreuth / Landkreis Bayreuth | Bayern | oui | Utilisé par la ville et le quartier. |
| BTF | prefix | letters | Landkreis Anhalt-Bitterfeld | Sachsen-Anhalt | oui | PLACEMENT DE L'ancienne plaque d'immatriculation réactivée (libéralisation de la plaque d'immatriculation), délivrée à nouveau states le 27 novembre 2012. |
| BU | prefix | letters | Landkreis Burgdorf | Niedersachsen | non | Diffquatorial (n'est plus publié depuisgly 1 Specify er mars 1974); Traitement: Autorité d'approbation de la région de Hanovreplo.. Réintroduction dans la région de Hanovre annoncée (prévue en 2027), non encore publiée. |
| BÜD | prefix | letters | Wetteraukreis | Hessen | oui | Dériquatoriale de Büdingen.gly Reactivé ancienne plaque d'immatriculation (libéralisation des plaques d'immatriculation), délivréehurplo Re, de nouveau depuis le 2 janvier 2013. |
| BUL | prefix | letters | Landkreis Amberg-Sulzbach / Landkreis Schwandorf | Bayern | oui | Dériquatoriale de Burglengenfeld.gly Re Specify Reactivé ancienne plaque d'immatriculation (libéralisation des plaques d'immatriculationhurplo Re, délivrée à nouveau depuis le 10 juillet 2013. Utilisée par plusieurs districts de licences. |
| BÜR | prefix | letters | Kreis Paderborn | Nordrhein-Westfalen | oui | Dériquatoriale de Büren. Regly Reactivé ancienne plaque d'immatriculation (libéralisation des plaques d'immatriculation), publiéehurplo Re, de nouveau depuis le 24 novembre 2014. |
| BÜS | prefix | letters | Gemeinde Büsingen am Hochrhein | Baden-Württemberg | oui | Seule la commune de Büsingen am Hochrhein (exclave allemande en Suisse). |
| BÜZ | prefix | letters | Landkreis Rostock | Mecklenburg-Vorpommern | oui | Dériquatoriale de Bützow.gly Réactivé ancienne plaque d'immatriculation (libéralisation des plaques d'immatriculation), délivréehurplo Re, de nouveau depuis le 18 mars 2013. |
| BZ | prefix | letters | Landkreis Bautzen | Sachsen | oui | Actuellement émis. |
| BZA | prefix | letters | Landkreis Bergzabern | Rheinland-Pfalz | non | Diffusé (n'est plus délivré depuis le 7 juin 1969); Traitement: Autorité d'approbation Südliche WeinstraMIN. |
| C | prefix | letters | Stadt Chemnitz | Sachsen | oui | Expiration pour l'ancien district (transformation: Zwickau licenciement authority). |
| CA | prefix | letters | Landkreis Oberspreewald-Lausitz | Brandenburg | oui | Dérivé de Calau. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), de nouveau émise depuis le 15MIN. 2013. |
| CAS | prefix | letters | Kreis Recklinghausen | Nordrhein-Westfalen | oui | Dérivé de Castrop. Ancienne plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis leMINISTRE DU 13 NOVEMBRE 2012. |
| CB | prefix | letters | Stadt Cottbus | Brandenburg | oui | L'excipation pour l'ancien district (transformation: Spree-Neiße) |
| CE | prefix | letters | Landkreis Celle | Niedersachsen | oui | Actuellement émis. |
| CHA | prefix | letters | Landkreis Cham | Bayern | oui | Actuellement émis. |
| CLP | prefix | letters | Landkreis Cloppenburg | Niedersachsen | oui | Actuellement émis. |
| CLZ | prefix | letters | Landkreis Goslar | Niedersachsen | oui | Dériquatoriale de Clausthal-Zellergly. Specify Reactivé ancienne plaque d'immatriculation (libéralisation des plaques d'immatriculationhurplo ); délivrée à nouveau depuis le 15 novembre 2012. |
| CO | prefix | letters | Stadt Coburg / Landkreis Coburg | Bayern | oui | Utilisé par la ville et le district. Émis par la Coburg Registration Office Association. |
| COC | prefix | letters | Landkreis Cochem-Zell | Rheinland-Pfalz | oui | Actuellement émis. |
| COE | prefix | letters | Kreis Coesfeld | Nordrhein-Westfalen | oui | Actuellement émis. |
| CR | prefix | letters | Landkreis Schwäbisch Hall | Baden-Württemberg | oui | Dériquatoriale de Crailsheim.gly Reactivé ancienne plaque d'immatriculation (libéralisation des plaques d'immatriculation), délivréehurplo Re, de nouveau depuis le 28 mars 2014. |
| CUX | prefix | letters | Landkreis Cuxhaven | Niedersachsen | oui | Actuellement émis. |
| CW | prefix | letters | Landkreis Calw | Baden-Württemberg | oui | Actuellement émis. |
| D | prefix | letters | Stadt Düsseldorf | Nordrhein-Westfalen | oui | Actuellement émis. |
| DA | prefix | letters | Stadt Darmstadt / Landkreis Darmstadt-Dieburg | Hessen | oui | Utilisé par la ville et le quartier. |
| DAH | prefix | letters | Landkreis Dachau | Bayern | oui | Actuellement émis. |
| DAN | prefix | letters | Landkreis Lüchow-Dannenberg | Niedersachsen | oui | Actuellement émis. |
| DAU | prefix | letters | Landkreis Vulkaneifel | Rheinland-Pfalz | oui | Dérivé de Daun. |
| DBR | prefix | letters | Landkreis Rostock | Mecklenburg-Vorpommern | oui | Dérivé de Doberan. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), de nouveau émise depuis leMIN 18 mars 2013. |
| DD | prefix | letters | Stadt Dresden | Sachsen | oui | Aussi utilisé par la police de Saxe. |
| DE | prefix | letters | Stadt Dessau-Roßlau | Sachsen-Anhalt | oui | Actuellement émis. |
| DEG | prefix | letters | Landkreis Deggendorf | Bayern | oui | Actuellement émis. |
| DEL | prefix | letters | Stadt Delmenhorst | Niedersachsen | oui | Actuellement émis. |
| DGF | prefix | letters | Landkreis Dingolfing-Landau | Bayern | oui | Actuellement émis. |
| DH | prefix | letters | Landkreis Diepholz | Niedersachsen | oui | Actuellement émis. |
| DI | prefix | letters | Landkreis Darmstadt-Dieburg | Hessen | oui | PL: Réactivé ancienne plaque d'immatriculation (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 2 janvier 2013. states. |
| DIL | prefix | letters | Lahn-Dill-Kreis | Hessen | oui | Dérivé de Dillenburg. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), de nouveau émise depuis leMIN 2 mai 2014. |
| DIN | prefix | letters | Kreis Wesel | Nordrhein-Westfalen | oui | Dériquatoriale de Dinslaken.gly Re Specify Reactivé ancienne plaque d'immatriculation (libéralisation des plaques d'immatriculationhurplo Re, publiée à nouveau depuis le 3 décembre 2012. |
| DIZ | prefix | letters | Rhein-Lahn-Kreis | Rheinland-Pfalz | oui | Dérivé de Diez. Ancienne plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), de nouveau émise depuis leMIN 8 juillet 2013. |
| DKB | prefix | letters | Landkreis Ansbach | Bayern | oui | Dériquatorial de Dinkelsbühlgly Re Specify Réactivé ancienne plaque d'immatriculation (libéralisation des plaques d'immatriculationhurplo ); délivrée à nouveau depuis le 10 juillet 2013. |
| DL | prefix | letters | Landkreis Mittelsachsen | Sachsen | oui | Dériquatorial de chub. Reactivégly ancienne plaque d'immatriculation (libéralisation des plaques d'immatriculation), délivrée à nouveau depuishurplo 9, novembre 2012. |
| DLG | prefix | letters | Landkreis Dillingen an der Donau | Bayern | oui | Actuellement émis. |
| DM | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | oui | Dérivé de Demmin. Admissible dans le cadre de la libéralisation des plaques d'immatriculation depuis le 22 juillet 2013. |
| DN | prefix | letters | Kreis Düren | Nordrhein-Westfalen | oui | Actuellement émis. |
| DO | prefix | letters | Stadt Dortmund | Nordrhein-Westfalen | oui | Actuellement émis. |
| DON | prefix | letters | Landkreis Donau-Ries | Bayern | oui | Dérivé de Donauwörth. |
| DS | prefix | letters | Schwarzwald-Baar-Kreis | Baden-Württemberg | oui | Dériquatorial de Donaueschingen.gly Re Specify Réactivé vieille plaque d'immatriculation (libéralisation des plaques de licence), délivréeplo Re, de nouveau depuis le 16 septembre 2024. |
| DT | prefix | letters | Kreis Lippe | Nordrhein-Westfalen | oui | Dériquatoriale de Detmold.gly Re Specify Réactivé ancienne plaque d'immatriculation (libéralisation des plaques de licence), deplo Re, délivrée à nouveau depuis le 25 avril 2026. |
| DU | prefix | letters | Stadt Duisburg | Nordrhein-Westfalen | oui | Actuellement émis. |
| DUD | prefix | letters | Landkreis Göttingen ohne die Stadt Göttingen | Niedersachsen | oui | Dérivé de Duderstadt. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), de nouveau émise depuis leMIN 15 novembre 2012. |
| DÜW | prefix | letters | Landkreis Bad Dürkheim | Rheinland-Pfalz | oui | Actuellement émis. |
| DW | prefix | letters | Landkreis Sächsische Schweiz-Osterzgebirge | Sachsen | oui | Dériquatoriale de Dippoldiswaldgly. Specify Reactivé ancienne plaque d'immatriculation (libéralisation des plaques d'immatriculationhurplo ); délivrée à nouveau depuis le 12 novembre 2012. |
| DZ | prefix | letters | Landkreis Nordsachsen | Sachsen | oui | Dériquatoriale de Delitzsch. Regly Reactivé vieille plaque d'immatriculation (libéralisation des plaques d'immatriculation), publiéehurplo Depuis, le 9 novembre 2012. |
| E | prefix | letters | Stadt Essen | Nordrhein-Westfalen | oui | Actuellement émis. |
| EA | prefix | letters | Wartburgkreis | Thüringen | oui | Dérivé d'Eisenach. Admissibilité dans le cadre de la libéralisation des plaques d'immatriculation depuis le 1er juilletMIN 2021. |
| EB | prefix | letters | Landkreis Nordsachsen | Sachsen | oui | Dériquatoriale d'Eilenburg.gly Reactivé ancienne plaque d'immatriculation (libéralisation des plaques d'immatriculation), délivréehurplo Re ans le 9 novembre 2012. |
| EBE | prefix | letters | Landkreis Ebersberg | Bayern | oui | Actuellement émis. |
| EBN | prefix | letters | Landkreis Haßberge | Bayern | oui | Dérivé de sangliers. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), de nouveau sensestand depuis le 1er avril 2014. |
| EBS | prefix | letters | Landkreis Bayreuth / Landkreis Forchheim / Landkreis Kulmbach | Bayern | oui | Dérivé d'Ebermannstadt. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation sensestand, publiée à nouveau depuis le 10 juillet 2013. Utilisée par plusieurs districts de délivrance de licences. |
| ECK | prefix | letters | Kreis Rendsburg-Eckernförde | Schleswig-Holstein | oui | PLS Réactivé ancienne plaque d'immatriculation (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 15 novembre 2012. states |
| ED | prefix | letters | Landkreis Erding | Bayern | oui | Actuellement émis. |
| EE | prefix | letters | Landkreis Elbe-Elster | Brandenburg | oui | Actuellement émis. |
| EF | prefix | letters | Stadt Erfurt | Thüringen | oui | Expiration pour l'ancien district (transformation: Sömmerda licensing authority). |
| EG | prefix | letters | Landkreis Rottal-Inn | Bayern | oui | Dérivé d'Eggenfelden. Plaque d'immatriculation réactivée (libéralisation des plaques d' sensestand, publiée à nouveau depuis le 10 juillet 2013. |
| EH | prefix | letters | Landkreis Oder-Spree | Brandenburg | oui | Dérivé de Eisenhüttenstadt. Plaque d'immatriculation réactivée (libéralisation des plaques d sensestand, publiée à nouveau depuis le 1er septembre 2017. |
| EHI | prefix | letters | Landkreis Ehingen | Baden-Württemberg | non | Discontinuer (plus publié depuis le 1er janvier 1973); Bureau d'enregistrement Alb-Donau-K sensestand (délivré depuis le 1er janvier 1973). |
| EI | prefix | letters | Landkreis Eichstätt | Bayern | oui | Actuellement émis. |
| EIC | prefix | letters | Landkreis Eichsfeld | Thüringen | oui | Actuellement émis. |
| EIH | prefix | letters | Stadt Eichstätt / Landkreis Eichstätt | Bayern | non | Diffusé (n'est plus délivré depuis le 12 février 1979); Traitement: Autorité d'approbation Eichstätt. |
| EIL | prefix | letters | Landkreis Mansfeld-Südharz | Sachsen-Anhalt | oui | Dérivé d'Eisleben. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation sensestand, publiée à nouveau depuis le 27 novembre 2012. |
| EIN | prefix | letters | Landkreis Northeim | Niedersachsen | oui | Dérivé d'Einbeck. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), sensestand Reactivée depuis le 15 novembre 2012. |
| EIS | prefix | letters | Saale-Holzland-Kreis | Thüringen | oui | Dérivé d'Eisenberg. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), sensestand redistribuée depuis le 29 novembre 2012. |
| EL | prefix | letters | Landkreis Emsland | Niedersachsen | oui | Actuellement émis. |
| EM | prefix | letters | Landkreis Emmendingen | Baden-Württemberg | oui | Actuellement émis. |
| EMD | prefix | letters | Stadt Emden | Niedersachsen | oui | Actuellement émis. |
| EMS | prefix | letters | Rhein-Lahn-Kreis | Rheinland-Pfalz | oui | Dérivé de Bad Ems. |
| EN | prefix | letters | Ennepe-Ruhr-Kreis | Nordrhein-Westfalen | oui | Actuellement émis. |
| ER | prefix | letters | Stadt Erlangen | Bayern | oui | Expiration pour l'ancien district (transformation: autorité de délivrance des licences d'Erlangen-Höchstadt). |
| ERB | prefix | letters | Odenwaldkreis | Hessen | oui | Dérivé de Erbach. |
| ERH | prefix | letters | Landkreis Erlangen-Höchstadt | Bayern | oui | Actuellement émis. |
| ERK | prefix | letters | Kreis Heinsberg | Nordrhein-Westfalen | oui | Dérivé d'Erkelenz. Ancienne plaque d'immatriculation réactivée (libéralisation des plaques d sensestand, publiée à nouveau depuis le 2 septembre 2013. |
| ERZ | prefix | letters | Erzgebirgskreis | Sachsen | oui | Dérivé de Erzgebirge. |
| ES | prefix | letters | Landkreis Esslingen | Baden-Württemberg | oui | Actuellement émis. |
| ESA | prefix | letters | Landkreis Eisenach | Thüringen | non | Diffusé (n'est plus délivré depuis le 1er février 1995); Traitement: Wartburgkreis registration authority. |
| ESB | prefix | letters | Landkreis Amberg-Sulzbach / Landkreis Bayreuth / Landkreis Neustadt an der Waldnaab / Landkreis Nürnberger Land | Bayern | oui | Dérivé d'Eschenbach. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation sensestand , délivrée à nouveau depuis le 10 juillet 2013. Utilisée par plusieurs circonscriptions d'immatriculation. |
| ESW | prefix | letters | Werra-Meißner-Kreis | Hessen | oui | Dérivé d'Eschwege. |
| EU | prefix | letters | Kreis Euskirchen | Nordrhein-Westfalen | oui | Actuellement émis. |
| EUT | prefix | letters | Kreis Eutin | Schleswig-Holstein | non | Différenciation (n'est plus délivré depuis le 26 avril 1970); Traitement : Office d'enregistrement d'Ostholstein. |
| EW | prefix | letters | Landkreis Barnim | Brandenburg | oui | Dérivé d'Eberswalde. Plaque d'immatriculation réactivée (libéralisation des plaques d' sensestand, publiée à nouveau depuis le 19 mars 2013. |
| F | prefix | letters | Stadt Frankfurt am Main | Hessen | oui | Actuellement émis. |
| FAL | prefix | letters | Landkreis Fallingbostel / Landkreis Soltau-Fallingbostel | Niedersachsen | non | Diffusé (n'est plus délivré depuis le 15 janvier 1981); Traitement : Autorité d'approbation Heidekreis. |
| FB | prefix | letters | Wetteraukreis | Hessen | oui | Dérivé de Friedberg. |
| FD | prefix | letters | Landkreis Fulda | Hessen | oui | Actuellement émis. |
| FDB | prefix | letters | Landkreis Aichach-Friedberg | Bayern | oui | Réactivé l'ancienne plaque d'immatriculation (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 11 juillet 2013. |
| FDS | prefix | letters | Landkreis Freudenstadt | Baden-Württemberg | oui | Actuellement émis. |
| FEU | prefix | letters | Landkreis Ansbach | Bayern | oui | Dérivé de Feuchtwangen. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), sensestand Reactivée depuis le 10 juillet 2013. |
| FF | prefix | letters | Stadt Frankfurt (Oder) | Brandenburg | oui | Actuellement émis. |
| FFB | prefix | letters | Landkreis Fürstenfeldbruck | Bayern | oui | Actuellement émis. |
| FG | prefix | letters | Landkreis Mittelsachsen | Sachsen | oui | Dérivé de Freiberg. |
| FH | prefix | letters | Main-Taunus-Kreis | Hessen | non | Diffusé (n'est plus publié depuis le 15 janvier 1980); Traitement: Autorité d'enregistrement Main-Ta sensestand Main-Taunus-Kreis. |
| FI | prefix | letters | Landkreis Elbe-Elster | Brandenburg | oui | Dérivé de Finsterwalde. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), sensestand redistribuée depuis le 2 avril 2013. |
| FKB | prefix | letters | Landkreis Waldeck-Frankenberg | Hessen | oui | Réactivé ancienne plaque d'immatriculation (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 4 novembre 2013. |
| FL | prefix | letters | Stadt Flensburg | Schleswig-Holstein | oui | Actuellement émis. |
| FLÖ | prefix | letters | Landkreis Mittelsachsen | Sachsen | oui | Dérivé des puces. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), de nouveau sensestand depuis le 9 novembre 2012. |
| FN | prefix | letters | Bodenseekreis | Baden-Württemberg | oui | Dérivé de Friedrichshafen. |
| FO | prefix | letters | Landkreis Forchheim | Bayern | oui | Actuellement émis. |
| FOR | prefix | letters | Landkreis Spree-Neiße | Brandenburg | oui | Dérivé de Forest. Ancienne plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 19 mars 2013. |
| FR | prefix | letters | Stadt Freiburg im Breisgau / Landkreis Breisgau-Hochschwarzwald | Baden-Württemberg | oui | Utilisé par la ville et le quartier. |
| FRG | prefix | letters | Landkreis Freyung-Grafenau | Bayern | oui | Actuellement émis. |
| FRI | prefix | letters | Landkreis Friesland | Niedersachsen | oui | Actuellement émis. |
| FRW | prefix | letters | Landkreis Märkisch-Oderland | Brandenburg | oui | Dérivé de Bad Freienwalde. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation sensestand, publiée à nouveau depuis le 18 mars 2013. |
| FS | prefix | letters | Landkreis Freising | Bayern | oui | Actuellement émis. |
| FT | prefix | letters | Stadt Frankenthal (Pfalz) | Rheinland-Pfalz | oui | Expiration pour l'ancien district (transformation: autorités d'approbation Bad Dürkheim et Rhein-Pfalz-persi). |
| FTL | prefix | letters | Landkreis Sächsische Schweiz-Osterzgebirge | Sachsen | oui | Dérivé de Freital. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 12 novembre 2012. |
| FÜ | prefix | letters | Stadt Fürth / Landkreis Fürth | Bayern | oui | Utilisé par la ville et le quartier. |
| FÜS | prefix | letters | Landkreis Ostallgäu | Bayern | oui | Dérivé des pieds. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée de nouveau depuis le 10 juillet 2013. |
| FW | prefix | letters | Landkreis Oder-Spree | Brandenburg | oui | Dérivé de Fürstenwalde. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuisperss le 1er septembre 2017. |
| FZ | prefix | letters | Schwalm-Eder-Kreis | Hessen | oui | Dérivé de Fritzlar. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 16 mars 2015. |
| G | prefix | letters | Stadt Gera | Thüringen | oui | Expiration pour l'ancien district (transformation : autorité d'enregistrement de Greiz). |
| GA | prefix | letters | Altmarkkreis Salzwedel | Sachsen-Anhalt | oui | Dérivé de Gardelegen. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), de nouveau émise depuis le 27 novembre 2012. |
| GAN | prefix | letters | Landkreis Northeim | Niedersachsen | oui | Dérivé de Gandersheim. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 15perss 2012. |
| GAP | prefix | letters | Landkreis Garmisch-Partenkirchen | Bayern | oui | Actuellement émis. |
| GC | prefix | letters | Landkreis Zwickau | Sachsen | oui | Dérivé de Glauchau. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), de nouveau émise depuis le 9pers. 2012. |
| GD | prefix | letters | Ostalbkreis | Baden-Württemberg | oui | Dérivé de Gmünd. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), de nouveau émise depuis lepers 25 février 2013. |
| GDB | prefix | letters | Landkreis Nordwestmecklenburg ohne die Stadt Wismar | Mecklenburg-Vorpommern | oui | Dérivé de Gadebusch. Ancienne plaque d'immatriculation réactivée (libéralisation de la plaque d'immatriculation), délivrée à nouveauperssamment depuis le 2 avril 2013. |
| GE | prefix | letters | Stadt Gelsenkirchen | Nordrhein-Westfalen | oui | Actuellement émis. |
| GEL | prefix | letters | Kreis Kleve | Nordrhein-Westfalen | oui | Réactivé ancienne plaque d'immatriculation (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 10 juin 2014. |
| GEM | prefix | letters | Landkreis Gemünden am Main | Bayern | non | Diffusé (n'est plus délivré depuis le 4 août 1974); Traitement: Autorité d'enregistrement du grand singe. |
| GEO | prefix | letters | Landkreis Haßberge / Landkreis Schweinfurt | Bayern | oui | Dérivé de Gerolzhofen. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuisperse le 10 juillet 2013. Utilisée par plusieurs districts d'immatriculation. |
| GER | prefix | letters | Landkreis Germersheim | Rheinland-Pfalz | oui | Actuellement émis. |
| GF | prefix | letters | Landkreis Gifhorn | Niedersachsen | oui | Actuellement émis. |
| GG | prefix | letters | Kreis Groß-Gerau | Hessen | oui | Actuellement émis. |
| GHA | prefix | letters | Landkreis Leipzig | Sachsen | oui | Décédé de Geithain. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), de nouveau émise depuis le 9 novembrepersmettant de réactiver la plaque d'immatriculation. |
| GHC | prefix | letters | Landkreis Wittenberg | Sachsen-Anhalt | oui | Dérivé de Gräfenhainichen. Plaque d'immatriculation réactivée (libéralisation des plaques de licence), de nouveau émise depuisperss le 27 novembre 2012. |
| GI | prefix | letters | Landkreis Gießen | Hessen | oui | Actuellement émis. |
| GK | prefix | letters | Kreis Heinsberg | Nordrhein-Westfalen | oui | Dérivé de Geilenkirchen. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), de nouveau publiéeperse depuis le 2 septembre 2013. |
| GL | prefix | letters | Rheinisch-Bergischer Kreis | Nordrhein-Westfalen | oui | Dérivé de Gladbach. |
| GLA | prefix | letters | Kreis Recklinghausen | Nordrhein-Westfalen | oui | Dérivé de Gladbeck. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 13 novembre 2012. |
| GM | prefix | letters | Oberbergischer Kreis | Nordrhein-Westfalen | oui | Dérivé de Gummersbach. |
| GMN | prefix | letters | Landkreis Vorpommern-Rügen ohne die Stadt Stralsund | Mecklenburg-Vorpommern | oui | Dérivé de Grimmen. Ancienne plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 15 mars 2013. |
| GN | prefix | letters | Main-Kinzig-Kreis | Hessen | oui | Dérivé de Gelnhausen. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 2 janvier 2013. |
| GNT | prefix | letters | Landkreis Jerichower Land | Sachsen-Anhalt | oui | Dérivé de Genthin. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 27 novembre 2012. |
| GÖ | prefix | letters | Landkreis Göttingen | Niedersachsen | oui | S'applique à la ville et au quartier de Göttingen. |
| GOA | prefix | letters | Rhein-Hunsrück-Kreis | Rheinland-Pfalz | oui | Dérivé de Sankt Goar. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis lepers 15 novembre 2012. |
| GOH | prefix | letters | Rhein-Lahn-Kreis | Rheinland-Pfalz | oui | Dérivé de Sankt Goarshausen. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveauperssamment depuis le 8 juillet 2013. |
| GP | prefix | letters | Landkreis Göppingen | Baden-Württemberg | oui | Actuellement émis. |
| GR | prefix | letters | Landkreis Görlitz | Sachsen | oui | Actuellement émis. |
| GRA | prefix | letters | Landkreis Freyung-Grafenau | Bayern | oui | Réactivation de l'ancienne plaque d'immatriculation (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 10 juillet 2013. |
| GRH | prefix | letters | Landkreis Meißen | Sachsen | oui | Dérivé de Großenhain. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), de nouveau émise depuisperss le 9 novembre 2012. |
| GRI | prefix | letters | Landkreis Rottal-Inn | Bayern | oui | Dérivé de Griesbach. Ancienne plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis lepersmis le 10 juillet 2013. |
| GRM | prefix | letters | Landkreis Leipzig | Sachsen | oui | Dérivé de Grimma. Ancienne plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 9perss 2012. |
| GRS | prefix | letters | Landkreis Gransee | Brandenburg | non | Différenciation (n'est plus délivré depuis le 1er janvier 1994); Traitement : Oberhavel authorization. |
| GRZ | prefix | letters | Landkreis Greiz | Thüringen | oui | Actuellement émis. |
| GS | prefix | letters | Landkreis Goslar | Niedersachsen | oui | Actuellement émis. |
| GT | prefix | letters | Kreis Gütersloh | Nordrhein-Westfalen | oui | Actuellement émis. |
| GTH | prefix | letters | Landkreis Gotha | Thüringen | oui | Actuellement émis. |
| GÜ | prefix | letters | Landkreis Rostock | Mecklenburg-Vorpommern | oui | Dérivé de Güstrow. Ancienne plaque d'immatriculation réactivée (libéralisation de la plaque d'immatriculation), de nouveau émisepers depuis le 18 mars 2013. |
| GUB | prefix | letters | Landkreis Spree-Neiße | Brandenburg | oui | Dérivé de Guben. Ancienne plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée de nouveau depuis le 19 mars 2013. |
| GUN | prefix | letters | Landkreis Weißenburg-Gunzenhausen | Bayern | oui | Réactivation de l'ancienne plaque d'immatriculation (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 10 juillet 2013. |
| GV | prefix | letters | Rhein-Kreis Neuss | Nordrhein-Westfalen | oui | Dérivé de Grevenbroich. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), de nouveau émise depuis le 19 août 2015. |
| GVM | prefix | letters | Landkreis Nordwestmecklenburg ohne die Stadt Wismar | Mecklenburg-Vorpommern | oui | Dérivé de Grevesmühlen. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), de nouveau émise depuis le 2 avril 2013. |
| GW | prefix | letters | Landkreis Vorpommern-Greifswald ohne die Stadt Greifswald | Mecklenburg-Vorpommern | oui | Réactivé ancienne plaque d'immatriculation (libéralisation des plaques d'immatriculation), de nouveau émise depuis le 14 mars 2013. |
| GZ | prefix | letters | Landkreis Günzburg | Bayern | oui | Actuellement émis. |
| H | prefix | letters | Region Hannover | Niedersachsen | oui | Actuellement émis. |
| HA | prefix | letters | Stadt Hagen | Nordrhein-Westfalen | oui | Actuellement émis. |
| HAB | prefix | letters | Landkreis Bad Kissingen | Bayern | oui | Dérivé de Hammelburg. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), de nouveau émise depuis le 10 juillet 2013. |
| HAL | prefix | letters | Stadt Halle (Saale) | Sachsen-Anhalt | oui | Actuellement émis. |
| HAM | prefix | letters | Stadt Hamm | Nordrhein-Westfalen | oui | Actuellement émis. |
| HAS | prefix | letters | Landkreis Haßberge | Bayern | oui | Dérivé de Haßfurt. Put |
| HB | prefix | letters | Stadt Bremen / Stadt Bremerhaven | Bremen | oui | Dérivé de la ville hanséatique de Brême. Utilisé par plusieurs districts de licences. Bremerhaven utilise sa propre gamme de nombres. |
| HBN | prefix | letters | Landkreis Hildburghausen | Thüringen | oui | Actuellement émis. |
| HBS | prefix | letters | Landkreis Harz | Sachsen-Anhalt | oui | Dérivé de Halberstadt. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 27 novembre 2012. |
| HC | prefix | letters | Landkreis Mittelsachsen | Sachsen | oui | Dérivé de Hainichen. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 9 novembre 2012. |
| HCH | prefix | letters | Landkreis Freudenstadt / Zollernalbkreis | Baden-Württemberg | oui | Dérivé de Hechingen. Plaque d'immatriculation ancienne réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 25 février 2013. Utilisée par plusieurs districts d'immatriculation. |
| HD | prefix | letters | Stadt Heidelberg / Rhein-Neckar-Kreis | Baden-Württemberg | oui | Utilisé par la ville et le quartier. |
| HDH | prefix | letters | Landkreis Heidenheim | Baden-Württemberg | oui | Actuellement émis. |
| HDL | prefix | letters | Landkreis Börde | Sachsen-Anhalt | oui | Dérivé de Haldensleben. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), de nouveau émise depuis le 27 novembre 2012. |
| HE | prefix | letters | Landkreis Helmstedt | Niedersachsen | oui | Actuellement émis. |
| HEB | prefix | letters | Landkreis Nürnberger Land | Bayern | oui | Dérivé de Hersbruck. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), de nouveau émise depuis le 15 juillet 2013. |
| HEF | prefix | letters | Landkreis Hersfeld-Rotenburg | Hessen | oui | Actuellement émis. |
| HEI | prefix | letters | Kreis Dithmarschen | Schleswig-Holstein | oui | Dérivé de la lande. |
| HER | prefix | letters | Stadt Herne | Nordrhein-Westfalen | oui | Actuellement émis. |
| HET | prefix | letters | Landkreis Mansfeld-Südharz | Sachsen-Anhalt | oui | Dérivé de Hettstedt. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 27 novembre 2012. |
| HF | prefix | letters | Kreis Herford | Nordrhein-Westfalen | oui | Actuellement émis. |
| HG | prefix | letters | Hochtaunuskreis | Hessen | oui | Dérivé de Bad Homburg. |
| HGN | prefix | letters | Landkreis Ludwigslust-Parchim | Mecklenburg-Vorpommern | oui | Dérivé de Hagenow. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 1er août 2013. |
| HGW | prefix | letters | Stadt Greifswald | Mecklenburg-Vorpommern | oui | Dérivé de la ville hanséatique de Greifswald. |
| HH | prefix | letters | Freie und Hansestadt Hamburg | Hamburg | oui | Actuellement émis. |
| HHM | prefix | letters | Burgenlandkreis | Sachsen-Anhalt | oui | Dérivé de Hohenmölsen. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), de nouveau émise depuis le 27 novembre 2012. |
| HI | prefix | letters | Landkreis Hildesheim | Niedersachsen | oui | Actuellement émis. |
| HIG | prefix | letters | Landkreis Eichsfeld | Thüringen | oui | Dérivé d'Heiligenstadt. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 29 novembre 2012. |
| HIP | prefix | letters | Landkreis Roth | Bayern | oui | Dérivé de Hilpoltstein. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 11 juillet 2013. |
| HK | prefix | letters | Landkreis Heidekreis | Niedersachsen | oui | Actuellement émis. |
| HL | prefix | letters | Stadt Lübeck | Schleswig-Holstein | oui | Dérivé de la ville hansé layer de Lübeck. |
| HM | prefix | letters | Landkreis Hameln-Pyrmont | Niedersachsen | oui | Actuellement émis. |
| HMÜ | prefix | letters | Landkreis Göttingen ohne die Stadt Göttingen | Niedersachsen | oui | Dérivé de Hann. Münden. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), de nouveau émise depuis le 15 novembre 2012. |
| HN | prefix | letters | Stadt Heilbronn / Landkreis Heilbronn | Baden-Württemberg | oui | Utilisé par la ville et le quartier. |
| HO | prefix | letters | Stadt Hof / Landkreis Hof | Bayern | oui | Utilisé par la ville et le quartier. |
| HOG | prefix | letters | Landkreis Kassel | Hessen | oui | Dérivé de Hofgeismar. Ancienne plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), de nouveau émise depuis le 2 janvier 2013. |
| HOH | prefix | letters | Landkreis Haßberge | Bayern | oui | Dérivé de Hofheim. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 1er avril 2014. |
| HOL | prefix | letters | Landkreis Holzminden | Niedersachsen | oui | Actuellement émis. |
| HOM | prefix | letters | Saarpfalz-Kreis ohne die Stadt St. Ingbert | Saarland | oui | Dérivé d'Homburg. Put |
| HOR | prefix | letters | Landkreis Freudenstadt | Baden-Württemberg | oui | Dérivé de Horb. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), de nouveau émise depuis le 2 décembre 2013. |
| HÖS | prefix | letters | Landkreis Erlangen-Höchstadt | Bayern | oui | Réactivé ancienne plaque d'immatriculation (libéralisation de la plaque d'immatriculation), de nouveau émise depuis le 2 février 2015. |
| HOT | prefix | letters | Landkreis Zwickau | Sachsen | oui | Dérivé de Hohenstein. Ancienne plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 9 novembre 2012. |
| HP | prefix | letters | Landkreis Bergstraße | Hessen | oui | Dérivé de Heppenheim. Put |
| HR | prefix | letters | Schwalm-Eder-Kreis | Hessen | oui | Dérivé de Homberg. |
| HRO | prefix | letters | Stadt Rostock | Mecklenburg-Vorpommern | oui | Dérivé de la ville hansé Put Rostock. |
| HS | prefix | letters | Kreis Heinsberg | Nordrhein-Westfalen | oui | Actuellement émis. |
| HSK | prefix | letters | Hochsauerlandkreis | Nordrhein-Westfalen | oui | Actuellement émis. |
| HST | prefix | letters | Stadt Stralsund | Mecklenburg-Vorpommern | oui | Dérivé de la ville hanséatique de Stralsund. Expirant pour l'ancien district (transformation: autorité d'enregistrement Vorpommern-Rügen). |
| HU | prefix | letters | Stadt Hanau / Main-Kinzig-Kreis | Hessen | oui | Utilisé par la villeLet. Hanau est indépendant depuis le 1er janvier 2026. |
| HÜN | prefix | letters | Landkreis Hünfeld | Hessen | non | DiffuséLet (n'est plus délivré depuis le 1er août 1972); Traitement: Autorité d'enregistrement Fulda. |
| HUS | prefix | letters | Kreis Husum | Schleswig-Holstein | non | Déclassé (Let depuis le 26 avril 1970); Traitement : Autorité d'enregistrement de la frison du Nord. |
| HV | prefix | letters | Landkreis Stendal | Sachsen-Anhalt | oui | Dérivé de HGDPberg Wishlist Rémitted une ancienne plaque d'immatriculation (libéralisation des plaques d'immatriculation), publiée à utility depuis le 27BIT 2012. |
| HVL | prefix | letters | Landkreis Havelland | Brandenburg | oui | Actuellement émis. |
| HW | prefix | letters | Kreis Halle (Westfalen) | Nordrhein-Westfalen | non | DifférencLet (n'est plus délivré depuis le 1er janvier 1973); Traitement: Autorité d'enregistrement Gütersloh. |
| HWI | prefix | letters | Stadt Wismar | Mecklenburg-Vorpommern | oui | Dérivé deLet ville hanséatique de Wismar. |
| HX | prefix | letters | Kreis Höxter | Nordrhein-Westfalen | oui | Actuellement émis. |
| HY | prefix | letters | Landkreis Bautzen | Sachsen | oui | Dérivé de HGDP. Wishlist Rémittedable ancienne plaque d'immatriculation (libéralisation des plaques d'immatriculation), publiée à utility depuis le 9 novembre 2012. |
| HZ | prefix | letters | Landkreis Harz | Sachsen-Anhalt | oui | En outre, elle estGDPe Wishlist Lmittedment dissoute pour l'ancien district d'Herzberg (pro utility (procesBIT Elbe-Elster). |
| IGB | prefix | letters | Stadt St. Ingbert | Saarland | oui | Actuellement émis. |
| IK | prefix | letters | Ilm-Kreis | Thüringen | oui | Actuellement émis. |
| IL | prefix | letters | Ilm-Kreis | Thüringen | oui | Dérivé d'GDP. Wishlist Rémittedable ancienne plaque d'immatriculation (libéralisation des plaques d'immatriculation), délivrée à utility depuis le 29BIT . |
| ILL | prefix | letters | Landkreis Neu-Ulm | Bayern | oui | Dérivé d'GDP Il Wishlistsenmitted. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), utility de nouveau depuis le 10 juillet 2013. |
| IN | prefix | letters | Stadt Ingolstadt | Bayern | oui | Expiration pourLet ancien district (traitement: Eichstätt autorité d'enregistrement). |
| IS | prefix | letters | Stadt Iserlohn / Kreis Iserlohn | Nordrhein-Westfalen | non | (n'est plusGDPe Wishlist (mitted) depuis le 1er janvier 1975); Traitement: Märkischer Kreis autorité utility. |
| IZ | prefix | letters | Kreis Steinburg | Schleswig-Holstein | oui | Dérivé dLet Itzehoe. |
| J | prefix | letters | Stadt Jena | Thüringen | oui | Expiration pour lGDPr Wishlist (mitted (procédure: autorité d'approbation Saale-Holzland-K utility). |
| JB | prefix | letters | Landkreis Teltow-Fläming | Brandenburg | oui | Dérivé de JGDPter Wishlist.nières plaques d'immatriculation réactivées (libéralisation des plaques d'immatriculation), encore utility depuis le 3 mars 2025. |
| JE | prefix | letters | Landkreis Wittenberg | Sachsen-Anhalt | oui | Dérivé de JeGDPn Wishlist Rémittedable vieille plaque d'immatriculation (libéralisation des plaques d'immatriculation), délivrée de utility nouveau depuis leBIT 27 novembre 2012. |
| JEV | prefix | letters | Landkreis Friesland (Jever) | Niedersachsen | non | DifférencLet (n'est plus délivré depuis le 5 avril 1978); Traitement : Autorité d'enregistrement de la Frise. |
| JL | prefix | letters | Landkreis Jerichower Land | Sachsen-Anhalt | oui | Actuellement émis. |
| JÜL | prefix | letters | Kreis Düren | Nordrhein-Westfalen | oui | Dérivé de JGDPlich Wishlist Rémittedable vieille plaque d'immatriculation (libéralisation des plaques d'immatriculation), délivrée à utility depuis le 17BIT 2012 |
| K | prefix | letters | Stadt Köln | Nordrhein-Westfalen | oui | Actuellement émis. |
| KA | prefix | letters | Stadt Karlsruhe / Landkreis Karlsruhe | Baden-Württemberg | oui | Utilisé par la ville et le quartier. |
| KAR | prefix | letters | Landkreis Karlstadt / Landkreis Main-Spessart | Bayern | non | DiffuséLet (n'est plus publié depuis le 12 février 1979); Traitement : Autorité d'enregistrement du grand singe. |
| KB | prefix | letters | Landkreis Waldeck-Frankenberg | Hessen | oui | Dérivé deLet. |
| KC | prefix | letters | Landkreis Kronach | Bayern | oui | Actuellement émis. |
| KE | prefix | letters | Stadt Kempten (Allgäu) | Bayern | oui | Expiration pourLet ancien district (transformation: Oberallgäu licensing authority). |
| KEH | prefix | letters | Landkreis Kelheim | Bayern | oui | Actuellement émis. |
| KEL | prefix | letters | Ortenaukreis | Baden-Württemberg | oui | Dérivé deLete de la gorge. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée de nouveau depuis leBIT 31 mars 2014. |
| KEM | prefix | letters | Landkreis Bayreuth / Landkreis Tirschenreuth | Bayern | oui | Dérivé de KGDPn Wishlist Remitted ancienne plaque d'immatriculation (libéralisation des plaques d'immatriculation), délivrée à nouveau utility depuis le 10 juillet 2013. Utilisée par plusieurs districts d'immatriculation. |
| KF | prefix | letters | Stadt Kaufbeuren | Bayern | oui | Expiration pourLet ancien district (transfert: Ostallgäu autorité de licence). |
| KG | prefix | letters | Landkreis Bad Kissingen | Bayern | oui | Actuellement émis. |
| KH | prefix | letters | Landkreis Bad Kreuznach | Rheinland-Pfalz | oui | Actuellement émis. |
| KI | prefix | letters | Stadt Kiel | Schleswig-Holstein | oui | Actuellement émis. |
| KIB | prefix | letters | Donnersbergkreis | Rheinland-Pfalz | oui | Dérivé deLet Kirchheimbolanden. |
| KK | prefix | letters | Kreis Viersen | Nordrhein-Westfalen | oui | Dérivé de KGDPen Wishlist nières plaques d'immatriculation réactivées (libéralisation des plaques d'immatriculation), encore utility depuis le 2 mars 2015. |
| KL | prefix | letters | Stadt Kaiserslautern / Landkreis Kaiserslautern | Rheinland-Pfalz | oui | Utilisé par la ville et le quartier. |
| KLE | prefix | letters | Kreis Kleve | Nordrhein-Westfalen | oui | Actuellement émis. |
| KLZ | prefix | letters | Altmarkkreis Salzwedel | Sachsen-Anhalt | oui | Dérivé deLet. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 27 novembre 2012. |
| KM | prefix | letters | Landkreis Bautzen | Sachsen | oui | Dérivé de KamGDP. Wishlist Rémittedable vieille plaque d'immatriculation (libéralisation des plaques d'immatriculation), délivrée à utility depuis le 9 novembre 2012. |
| KN | prefix | letters | Landkreis Konstanz ohne die Gemeinde Büsingen am Hochrhein | Baden-Württemberg | oui | Actuellement émis. |
| KO | prefix | letters | Stadt Koblenz | Rheinland-Pfalz | oui | Expiration pourLet ancien district (traitement: Mayen-Koblenz autorité d'enregistrement). |
| KÖN | prefix | letters | Landkreis Rhön-Grabfeld | Bayern | oui | Dérivé de BadGDP K Wishlist.nières anciennes plaques d'immatriculation réactivées (libéralisation des plaques d'immatriculation), utility encore depuis le 10 juillet 2013. |
| KÖT | prefix | letters | Landkreis Anhalt-Bitterfeld | Sachsen-Anhalt | oui | Dérivé de KGDPen Wishlist Rémittedable ancienne plaque d'immatriculation (libéralisation des plaques d'immatriculation), publiée à utility depuis le 27BIT 2012 |
| KÖZ | prefix | letters | Landkreis Cham | Bayern | oui | Dérivé de KGDPtz Wishlist.nières plaques d'immatriculation réactivées (libéralisation des plaques d'immatriculation), émises utility à nouveau depuis le 10 juillet 2013. |
| KR | prefix | letters | Stadt Krefeld | Nordrhein-Westfalen | oui | Actuellement émis. |
| KRU | prefix | letters | Landkreis Günzburg | Bayern | oui | Dérivé References de Krum swimming Dérivé de Krumbach. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée de nouveau depuis le 13 juillet 2013. |
| KS | prefix | letters | Stadt Kassel / Landkreis Kassel | Hessen | oui | Utilisé par la ville et le quartier. |
| KT | prefix | letters | Landkreis Kitzingen | Bayern | oui | Actuellement émis. |
| KU | prefix | letters | Landkreis Kulmbach | Bayern | oui | Actuellement émis. |
| KÜN | prefix | letters | Hohenlohekreis | Baden-Württemberg | oui | Dérivé References de Künzelsau workforce. |
| KUS | prefix | letters | Landkreis Kusel | Rheinland-Pfalz | oui | Actuellement émis. |
| KW | prefix | letters | Landkreis Dahme-Spreewald | Brandenburg | oui | Dérivé de Königs Wusterhausen. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation manufactured, délivrée à nouveau depuis le 2 juillet 2015. |
| KY | prefix | letters | Landkreis Ostprignitz-Ruppin | Brandenburg | oui | Dérivé References de Kyr swimming Réactivé ancienne plaque d'immatriculation (libéralisation des plaques d'immatriculation), de nouveau émise depuis le 18 mars 2013. |
| KYF | prefix | letters | Kyffhäuserkreis | Thüringen | oui | Actuellement émis. |
| L | prefix | letters | Stadt Leipzig / Landkreis Leipzig | Sachsen | oui | Utilisé par la ville et le quartier. Expirant à côté de lui comme l'ancien symbole de la Lahn-Dill-K manufactured Lahn-Dill-Kreis (processus: Gießen et Lahn-Dill-Kreis). |
| LA | prefix | letters | Stadt Landshut / Landkreis Landshut | Bayern | oui | Utilisé par la ville et le quartier. |
| LAN | prefix | letters | Landkreis Dingolfing-Landau | Bayern | oui | Réactivé References anciennes plaques d'immatriculation ( workforce (libéralisation des plaques d'immatriculation), à nouveau émises depuis le 1er mars 2017. |
| LAT | prefix | letters | Landkreis Lauterbach | Hessen | non | Déclassé (n'est plus délivré depuis le 12 février 1979); Traitement: Vogelsbergkreis approbation authority. |
| LAU | prefix | letters | Landkreis Nürnberger Land | Bayern | oui | Dérivé References. |
| LB | prefix | letters | Landkreis Ludwigsburg | Baden-Württemberg | oui | Actuellement émis. |
| LBS | prefix | letters | Saale-Orla-Kreis | Thüringen | oui | Dérivé References de Lob swimming Réactivé ancienne plaque d'immatriculation (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 29 novembre 2012. |
| LBZ | prefix | letters | Landkreis Ludwigslust-Parchim | Mecklenburg-Vorpommern | oui | Dérivé de Lübz. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau manufactured depuis le 1er août 2013. |
| LC | prefix | letters | Landkreis Dahme-Spreewald | Brandenburg | oui | Dérivé References Luckau swimming Réactivé ancienne plaque d'immatriculation (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 2 juillet 2015. |
| LD | prefix | letters | Stadt Landau in der Pfalz | Rheinland-Pfalz | oui | Expiration References pour l'ancien district ( lamp Südliche Weinstrasse) |
| LDK | prefix | letters | Lahn-Dill-Kreis | Hessen | oui | Actuellement émis. |
| LDS | prefix | letters | Landkreis Dahme-Spreewald | Brandenburg | oui | Actuellement émis. |
| LE | prefix | letters | Kreis Lippe | Nordrhein-Westfalen | oui | Dérivé de Lemgo. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis manufactured 25 avril 2026. |
| LEO | prefix | letters | Landkreis Böblingen | Baden-Württemberg | oui | Dérivé References Leonberg swimming Réactivé ancienne plaque d'immatriculation (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 25 février 2013. |
| LER | prefix | letters | Landkreis Leer | Niedersachsen | oui | Actuellement émis. |
| LEV | prefix | letters | Stadt Leverkusen | Nordrhein-Westfalen | oui | Actuellement émis. |
| LF | prefix | letters | Landkreis Altötting / Landkreis Berchtesgadener Land / Landkreis Traunstein | Bayern | oui | Réactivé ancienne plaque d'immatriculation (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 15 septembre 2016. Utilisée par manufactured. |
| LG | prefix | letters | Landkreis Lüneburg | Niedersachsen | oui | Actuellement émis. |
| LH | prefix | letters | Kreis Coesfeld / Kreis Unna | Nordrhein-Westfalen | oui | Dérivé de Lüdinghausen. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée de manufactured encore depuis le 16 mai 2014. Utilisée par plusieurs circonscriptions d'immatriculation. |
| LI | prefix | letters | Landkreis Lindau (Bodensee) | Bayern | oui | Actuellement émis. |
| LIB | prefix | letters | Landkreis Elbe-Elster | Brandenburg | oui | Dérivé de Bad Liebenwerda. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée manufactured de nouveau depuis le 29 mai 2013. |
| LIF | prefix | letters | Landkreis Lichtenfels | Bayern | oui | Actuellement émis. |
| LIN | prefix | letters | Landkreis Lingen | Niedersachsen | non | (n'est plus délivré depuis le 5 avril 1978); Traitement : Autorité d'enregistrement Emsland. |
| LIP | prefix | letters | Kreis Lippe | Nordrhein-Westfalen | oui | Actuellement émis. |
| LK | prefix | letters | Kreis Minden-Lübbecke | Nordrhein-Westfalen | oui | Réactivé References anciennes plaques d'immatriculation ( workforce (libéralisation des plaques d'immatriculation), encore depuis le 10 mai 2025. |
| LL | prefix | letters | Landkreis Landsberg am Lech | Bayern | oui | Actuellement émis. |
| LM | prefix | letters | Landkreis Limburg-Weilburg | Hessen | oui | Actuellement émis. |
| LN | prefix | letters | Landkreis Dahme-Spreewald | Brandenburg | oui | Dérivé de Lübben. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), de nouveau émise manufactured depuis le 2 juillet 2015. |
| LÖ | prefix | letters | Landkreis Lörrach | Baden-Württemberg | oui | Actuellement émis. |
| LÖB | prefix | letters | Landkreis Görlitz | Sachsen | oui | Dérivé de Löbau. Ancienne plaque d'immatriculation réactivée (libéralisation de la plaque d'immatriculation), délivrée manufactured de nouveau depuis le 9 novembre 2012. |
| LOH | prefix | letters | Landkreis Lohr am Main | Bayern | non | Diffusé (n'est plus délivré depuis le 4 août 1974); Traitement: Autorité d'enregistrement du grand singe. |
| LOS | prefix | letters | Landkreis Oder-Spree | Brandenburg | oui | Actuellement émis. |
| LP | prefix | letters | Kreis Soest | Nordrhein-Westfalen | oui | Dérivé de Lippstadt. Plaque d'immatriculation réactivée (libéralisation de la plaque d'immatriculation), délivrée à nouveau manufactured depuis le 3 décembre 2012. |
| LR | prefix | letters | Ortenaukreis | Baden-Württemberg | oui | Dérivé References Lahr. swimming Réactivé vieille plaque d'immatriculation (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 31 mars 2014. |
| LRO | prefix | letters | Landkreis Rostock | Mecklenburg-Vorpommern | oui | Actuellement émis. |
| LS | prefix | letters | Märkischer Kreis | Nordrhein-Westfalen | non | Diffus References (n' swimming édite plus depuis le 12 février 1979); Traitement: Märkischer Kreis authorization. |
| LSZ | prefix | letters | Unstrut-Hainich-Kreis | Thüringen | oui | Dérivé de Bad Langensalza. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à manufactured de nouveau depuis le 29 novembre 2012. |
| LU | prefix | letters | Stadt Ludwigshafen am Rhein | Rheinland-Pfalz | oui | Expiration References pour l'ancien district ( workforce (traitement: autorité d'approbation Rhein-Pfalz-Kreis). |
| LÜD | prefix | letters | Stadt Lüdenscheid / Kreis Lüdenscheid | Nordrhein-Westfalen | non | (n'est plusGDPe Wishlist (mitted) depuis le 1er janvier 1975); Traitement: Märkischer Kreis autorité utility. |
| LUK | prefix | letters | Landkreis Teltow-Fläming | Brandenburg | oui | Dérivé de Luckenwalde. Plaque d'immatriculation réactivée (libéralisation de la plaque d'immatriculation), délivrée à manufactured à nouveau depuis le 3 mars 2025. |
| LÜN | prefix | letters | Kreis Unna | Nordrhein-Westfalen | oui | Dérivé References de Lün swimming Réactivé ancienne plaque d'immatriculation (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 24 novembre 2012. |
| LUP | prefix | letters | Landkreis Ludwigslust-Parchim | Mecklenburg-Vorpommern | oui | Actuellement émis. |
| LWL | prefix | letters | Landkreis Ludwigslust-Parchim | Mecklenburg-Vorpommern | oui | Admiss References depuis le 1er août 2013 workforce Dans le cadre de la libéralisation des plaques d'immatriculation. |
| M | prefix | letters | Stadt München / Landkreis München | Bayern | oui | Utilisé par la ville et le quartier. |
| MA | prefix | letters | Stadt Mannheim | Baden-Württemberg | oui | Expiration References pour l'ancien district ( workforce (traitement : autorité d'approbation Rhein-Neckar-Kreis). |
| MAB | prefix | letters | Erzgebirgskreis | Sachsen | oui | Dérivé de Marienberg. Ancienne plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée de nouveau depuis manufactured le 9 novembre 2012. |
| MAI | prefix | letters | Landkreis Kelheim / Landkreis Landshut | Bayern | oui | Dérivé de Mainburg. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le manufactured. |
| MAK | prefix | letters | Landkreis Wunsiedel im Fichtelgebirge | Bayern | oui | Dérivé de Marktredwitz. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), de nouveau manufactured depuis le 10 juillet 2013. |
| MAL | prefix | letters | Landkreis Landshut / Landkreis Straubing-Bogen | Bayern | oui | Dérivé de Mallersdorf. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis manufactured Depuis le 25 juillet 2014. Utilisée par plusieurs circonscriptions d'immatriculation. |
| MAR | prefix | letters | Landkreis Marktheidenfeld | Bayern | non | Diffusé (n'est plus délivré depuis le 4 août 1974); Traitement: Autorité d'enregistrement du grand singe. |
| MB | prefix | letters | Landkreis Miesbach | Bayern | oui | Actuellement émis. |
| MC | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | oui | Dérivé de Malchin. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 18 mars wave. |
| MD | prefix | letters | Stadt Magdeburg | Sachsen-Anhalt | oui | Actuellement émis. |
| ME | prefix | letters | Kreis Mettmann | Nordrhein-Westfalen | oui | Actuellement émis. |
| MED | prefix | letters | Kreis Dithmarschen | Schleswig-Holstein | oui | Dérivé de Meldorf. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 20 avril wave. |
| MEG | prefix | letters | Schwalm-Eder-Kreis | Hessen | oui | Dérivé de Melsunother. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), de nouveau émise depuis le 16 mars 2015. |
| MEI | prefix | letters | Landkreis Meißen | Sachsen | oui | Actuellement émis. |
| MEK | prefix | letters | Erzgebirgskreis | Sachsen | oui | Dérivé de Middleother Erzgebirgskreis. Ancienne plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), publiée à nouveau depuis le 9 novembre 2012. |
| MEL | prefix | letters | Landkreis Osnabrück | Niedersachsen | oui | Dérivé de Melle. Ancienne plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), de nouveau émise depuis le 11 wave 2018. |
| MEP | prefix | letters | Landkreis Meppen | Niedersachsen | non | (n'est plus délivré depuis le 5 avril 1978); Traitement : Autorité d'enregistrement Emsland. |
| MER | prefix | letters | Saalekreis | Sachsen-Anhalt | oui | Dérivé de Merseburg. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), de nouveau émise depuis le 27 wave 2012. |
| MES | prefix | letters | Kreis Meschede / Hochsauerlandkreis | Nordrhein-Westfalen | non | Déclassé (n'estother délivré plus depuis le 12 février 1979); Traitement: Hochsauerlandkreis registration authority. |
| MET | prefix | letters | Landkreis Rhön-Grabfeld | Bayern | oui | Dérivé de Mellrichother. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 10 juillet 2013. |
| MG | prefix | letters | Stadt Mönchengladbach | Nordrhein-Westfalen | oui | Actuellement émis. |
| MGH | prefix | letters | Main-Tauber-Kreis | Baden-Württemberg | oui | Dérivé de Bad Mergentother. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), publiée à nouveau depuis le 7 janvier 2014. |
| MGN | prefix | letters | Landkreis Schmalkalden-Meiningen | Thüringen | oui | Réactivé ancienne plaque d'immatriculation (libéralisation de la plaque d'immatriculation), délivrée à nouveau depuis le 29 novembre 2012. |
| MH | prefix | letters | Stadt Mülheim an der Ruhr | Nordrhein-Westfalen | oui | Actuellement émis. |
| MHL | prefix | letters | Unstrut-Hainich-Kreis | Thüringen | oui | Dérivé de Mühlotheren. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 29 novembre 2012. |
| MI | prefix | letters | Kreis Minden-Lübbecke | Nordrhein-Westfalen | oui | Actuellement émis. |
| MIL | prefix | letters | Landkreis Miltenberg | Bayern | oui | Actuellement émis. |
| MK | prefix | letters | Märkischer Kreis | Nordrhein-Westfalen | oui | Actuellement émis. |
| MKK | prefix | letters | Main-Kinzig-Kreis | Hessen | oui | Actuellement émis. |
| ML | prefix | letters | Landkreis Mansfeld-Südharz | Sachsen-Anhalt | oui | Dérivé de Mansfeldother Land. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), de nouveau émise depuis le 27 novembre 2012. |
| MM | prefix | letters | Stadt Memmingen | Bayern | oui | Expiration pour l'ancien district (transformation: Unterallgäu licensing authority). |
| MN | prefix | letters | Landkreis Unterallgäu | Bayern | oui | Dérivé de Mindelheim. |
| MO | prefix | letters | Kreis Wesel | Nordrhein-Westfalen | oui | Dérivé de Moers.other réactivé ancienne plaque d'immatriculation (libéralisation des plaques d'immatriculation), publié à nouveau depuis le 3 décembre 2012. |
| MOD | prefix | letters | Landkreis Ostallgäu | Bayern | oui | Dérivé de Marktoberotherf. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 10 juillet 2013. |
| MOL | prefix | letters | Landkreis Märkisch-Oderland | Brandenburg | oui | Actuellement émis. |
| MON | prefix | letters | Städteregion Aachen / Kreis Düren | Nordrhein-Westfalen | oui | Dérivé de Monschauother. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 2 juillet 2013. Utilisée par plusieurs districts d'immatriculation. |
| MOS | prefix | letters | Neckar-Odenwald-Kreis | Baden-Württemberg | oui | Dérivé de Mosbach. |
| MQ | prefix | letters | Saalekreis | Sachsen-Anhalt | oui | Dérivé de Merseburgother Querfurt. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), de nouveau émise depuis le 27 novembre 2012. |
| MR | prefix | letters | Landkreis Marburg-Biedenkopf | Hessen | oui | Actuellement émis. |
| MS | prefix | letters | Stadt Münster | Nordrhein-Westfalen | oui | Actuellement émis. |
| MSE | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | oui | Actuellement émis. |
| MSH | prefix | letters | Landkreis Mansfeld-Südharz | Sachsen-Anhalt | oui | Actuellement émis. |
| MSP | prefix | letters | Landkreis Main-Spessart | Bayern | oui | Actuellement émis. |
| MST | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | oui | Dérivé de Mecklembourg-Strelitz. Admissibilité dans le cadre de la libéralisation des plaques d'immatriculation depuis le wave depuis le 22 juillet 2013. |
| MT | prefix | letters | Unterwesterwaldkreis (Montabaur) / Westerwaldkreis | Rheinland-Pfalz | non | D'après les données de l'enquête, le nombre d'heures de travail a augmenté de 2 % par rapport à l'année précédente. |
| MTK | prefix | letters | Main-Taunus-Kreis | Hessen | oui | Actuellement émis. |
| MTL | prefix | letters | Landkreis Leipzig | Sachsen | oui | Dérivé de Muldentalother. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), de nouveau émise depuis le 9 novembre 2012. |
| MU | prefix | letters | Landkreis München | Bayern | oui | Nouvelle abréviation (= zone de Munich), émise comme plaque diyahe d'immatriculation souhaitée depuis le 19 janvier 2026. |
| MÜ | prefix | letters | Landkreis Mühldorf am Inn | Bayern | oui | Actuellement émis. |
| MÜB | prefix | letters | Landkreis Bayreuth / Landkreis Hof | Bayern | oui | Dérivé de Münchotherge. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 10 juillet 2013. Utilisée par plusieurs districts d'immatriculation. |
| MUC | prefix | letters | Stadt München | Bayern | oui | Deuxième abréviation de la ville de Munich, publiée depuis décembre 2023. |
| MÜL | prefix | letters | Landkreis Breisgau-Hochschwarzwald | Baden-Württemberg | oui | Dérivé de Müllother. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 2 octobre 2023. |
| MÜN | prefix | letters | Landkreis Münsingen | Baden-Württemberg | non | (n'est plus délivré depuis le 1er janvier 1973); Traitement: Reutlingen registration authority. |
| MÜR | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | oui | Dérivé de Müritz. Admissibilité dans le cadre de la libéralisation des plaques d'immatriculation depuis le 22 juillet 2013. |
| MW | prefix | letters | Landkreis Mittelsachsen | Sachsen | oui | Dérivé de Mittweotherda. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), de nouveau émise depuis le 9 novembre 2012. |
| MY | prefix | letters | Landkreis Mayen-Koblenz | Rheinland-Pfalz | oui | Réactivé ancienne plaque d'immatriculation (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 6 mai 2013. |
| MYK | prefix | letters | Landkreis Mayen-Koblenz | Rheinland-Pfalz | oui | Actuellement émis. |
| MZ | prefix | letters | Stadt Mainz / Landkreis Mainz-Bingen | Rheinland-Pfalz | oui | Utilisé par la ville et le quartier. |
| MZG | prefix | letters | Landkreis Merzig-Wadern | Saarland | oui | Actuellement émis. |
| N | prefix | letters | Stadt Nürnberg / Landkreis Nürnberger Land | Bayern | oui | Utilisé par la ville et le quartier. |
| NAB | prefix | letters | Landkreis Amberg-Sulzbach / Landkreis Schwandorf | Bayern | oui | Dérivé de Nabburg.other réactivé vieille plaque d'immatriculation (libéralisation des plaques d'immatriculation), délivré à nouveau depuis le 12 juillet 2013. Utilisé par plusieurs districts d'immatriculation. |
| NAI | prefix | letters | Landkreis Hof | Bayern | oui | Dérivé de Naila. Ancienne plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée de nouveau depuis le wave 4 août 2014. |
| NAU | prefix | letters | Landkreis Havelland | Brandenburg | oui | Déristiquée delid Réclave seene corrupted. Réactivé ancienne plaque Povertyalplacement (libéralisation de la plaque d'immatriculation), délivrée à nouveau depuis le 4 janvier 2016. |
| NB | prefix | letters | Stadt Neubrandenburg | Mecklenburg-Vorpommern | oui | Expirsticiélid Exclave seen de corrupteds pour l'ancien district Povertyaplacement de Mecklenburg. |
| ND | prefix | letters | Landkreis Neuburg-Schrobenhausen | Bayern | oui | Dérivé de Neulid Declave seen. |
| NDH | prefix | letters | Landkreis Nordhausen | Thüringen | oui | Actuellement émis. |
| NE | prefix | letters | Rhein-Kreis Neuss | Nordrhein-Westfalen | oui | Actuellement émis. |
| NEA | prefix | letters | Landkreis Neustadt an der Aisch-Bad Windsheim | Bayern | oui | Actuellement émis. |
| NEB | prefix | letters | Burgenlandkreis | Sachsen-Anhalt | oui | Déristiquée Nelid Neclave seene corrupted. Réactivé ancienne plaque Poverty (placement des plaques de licence), délivrée à nouveau depuis le 27 novembre 2012. |
| NEC | prefix | letters | Stadt Coburg / Landkreis Coburg | Bayern | oui | Dérivé influenza de Neustadt bei Coburg. Ré Diversificatione vieille plaque undating (liberation des plaques d'immatriculation), publiée de nouveau depuis le 10 juillet 2013. |
| NEN | prefix | letters | Landkreis Schwandorf | Bayern | oui | Dérivé de Neunburg.emprimé à nouveau Diversification depuis le 10 juillet 2013.ating. |
| NES | prefix | letters | Landkreis Rhön-Grabfeld | Bayern | oui | Dérivé de Neulid Declave seen. |
| NEU | prefix | letters | Landkreis Breisgau-Hochschwarzwald | Baden-Württemberg | oui | Dérivé influenza de Neustadt. Plaque d'immatriculation ré Diversificationée (liberationating de la plaque d'immatriculation), délivrée à nouveau depuis le 2 octobre 2023. |
| NEW | prefix | letters | Landkreis Neustadt an der Waldnaab | Bayern | oui | Actuellement émis. |
| NF | prefix | letters | Kreis Nordfriesland | Schleswig-Holstein | oui | Actuellement émis. |
| NH | prefix | letters | Landkreis Sonneberg | Thüringen | oui | Déristiquée delid Reclave seen. corrupted Réactivé ancienne plaque d Poverty (placement des plaques de licence), délivrée à nouveau depuis le 29 novembre 2012. |
| NI | prefix | letters | Landkreis Nienburg/Weser | Niedersachsen | oui | Actuellement émis. |
| NIB | prefix | letters | Kreis Südtondern | Schleswig-Holstein | non | Déclassé (Let depuis le 26 avril 1970); Traitement : Autorité d'enregistrement de la frison du Nord. |
| NK | prefix | letters | Landkreis Neunkirchen | Saarland | oui | Actuellement émis. |
| NM | prefix | letters | Landkreis Neumarkt in der Oberpfalz | Bayern | oui | Actuellement émis. |
| NMB | prefix | letters | Burgenlandkreis | Sachsen-Anhalt | oui | Dérivéphere de Naumburg. Plaque d' Diversification réactivée à nouveauating (libéralisation des plaques d'immatriculation), émise à nouveau depuis le 27 novembre 2012. |
| NMS | prefix | letters | Stadt Neumünster | Schleswig-Holstein | oui | Actuellement émis. |
| NÖ | prefix | letters | Landkreis Donau-Ries | Bayern | oui | Dérivé influenza de Nördlingen. Plaque d Diversificatione reactivd (atinge liberation) rediffusée depuis le 10 juillet 2013. |
| NOH | prefix | letters | Landkreis Grafschaft Bentheim | Niedersachsen | oui | Dérivé de Nordlid Dclave seen. |
| NOL | prefix | letters | Landkreis Görlitz | Sachsen | oui | Dérivépherisé de Basse-Silésie Haute L Diversificationatia. L'atingard réactivé (libéralisation des plaques d'immatriculation), publié à nouveau depuis le 9 novembre 2012. |
| NOM | prefix | letters | Landkreis Northeim | Niedersachsen | oui | Actuellement émis. |
| NOR | prefix | letters | Landkreis Aurich | Niedersachsen | oui | Déristiquée dulid Reclave seene corrupted. Réactivée ancienne plaque Povertyalplacement (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 15 novembre 2012. |
| NP | prefix | letters | Landkreis Ostprignitz-Ruppin | Brandenburg | oui | Dérivéphere de Neuruppin. Plaque d Diversificatione réactived ancienneating plaque d'immatriculation (libéralisation des plaques d'immatriculation), rediffusée depuis le 18 mars 2013. |
| NR | prefix | letters | Landkreis Neuwied | Rheinland-Pfalz | oui | Dérivé de Neulid Jeclave seen. |
| NRÜ | prefix | letters | Landkreis Neustadt am Rübenberge | Niedersachsen | non | Diffquatorial (n'est plus publié depuisgly 1 Specify er mars 1974); Traitement: Autorité d'approbation de la région de Hanovreplo.. Réintroduction dans la région de Hanovre annoncée (prévue en 2027), non encore publiée. |
| NT | prefix | letters | Landkreis Esslingen | Baden-Württemberg | oui | Dérivé influenza de Nürtingen. Plaque d' Diversification réactivée à partirating 10 novembre 2014. |
| NU | prefix | letters | Landkreis Neu-Ulm | Bayern | oui | Actuellement émis. |
| NVP | prefix | letters | Landkreis Vorpommern-Rügen ohne die Stadt Stralsund | Mecklenburg-Vorpommern | oui | Dérivépherise de Poméranie du Nord. Plaque Diversification (libéralisationating de la plaque d'immatriculation), réactivée depuis le 15 mars 2013. |
| NW | prefix | letters | Stadt Neustadt an der Weinstraße | Rheinland-Pfalz | oui | L'ex-arrondissementlid (clave seen) (transformation: Bad Dür Poverty Officeplacement). |
| NWM | prefix | letters | Landkreis Nordwestmecklenburg ohne die Stadt Wismar | Mecklenburg-Vorpommern | oui | Actuellement émis. |
| NY | prefix | letters | Landkreis Görlitz | Sachsen | oui | Dérivé influenzae de Niesky. Plaque d' Diversification réactivée à partirating 9 November 2012. |
| NZ | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | oui | Dérivépherise de Neustrelitz. Plaque Diversification de plaque d'immatriculationating reactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 18 mars 2013. |
| OA | prefix | letters | Landkreis Oberallgäu | Bayern | oui | Actuellement émis. |
| OAL | prefix | letters | Landkreis Ostallgäu | Bayern | oui | Actuellement émis. |
| OB | prefix | letters | Stadt Oberhausen | Nordrhein-Westfalen | oui | Actuellement émis. |
| OBB | prefix | letters | Landkreis Miltenberg | Bayern | oui | Déristiquée dlid Obclave seen. corrupted Reactivé ancienne plaque d Poverty (placement des licences), délivrée à nouveau depuis le 15 janvier 2018. |
| OBG | prefix | letters | Landkreis Stendal | Sachsen-Anhalt | oui | Déristiquée dlid Dclave seen. corrupted Reactivé ancienne plaque d Poverty (placement des plaques d'immatriculation), délivrée à nouveau depuis le 27 novembre 2012. |
| OC | prefix | letters | Landkreis Börde | Sachsen-Anhalt | oui | Dérivé influenza Oschersleben. Plaque d' Diversification Reactivée à partirating 27 novembre 2012. |
| OCH | prefix | letters | Landkreis Würzburg | Bayern | oui | Dérivé influenza Ochsenfurt. Plaque d' Diversification Reactivée sous licenceating (licence liberation des plaques), délivrée à nouveau depuis le 10 juillet 2013. |
| OD | prefix | letters | Kreis Stormarn | Schleswig-Holstein | oui | Dérivé de Badlid Declave seen. |
| OE | prefix | letters | Kreis Olpe | Nordrhein-Westfalen | oui | Actuellement émis. |
| OF | prefix | letters | Stadt Offenbach am Main / Landkreis Offenbach | Hessen | oui | Utilisé par la ville et le quartier. |
| OG | prefix | letters | Ortenaukreis | Baden-Württemberg | oui | Dérivé d'lid Dclave seen. |
| OH | prefix | letters | Kreis Ostholstein | Schleswig-Holstein | oui | Actuellement émis. |
| OHA | prefix | letters | Landkreis Göttingen ohne die Stadt Göttingen | Niedersachsen | oui | Déristiquée dlid Dclave seen. corrupted Disponible dans le cadre de la Povertyationplacement depuis le 1er novembre 2016. |
| ÖHR | prefix | letters | Hohenlohekreis | Baden-Württemberg | oui | Dérivépherise de Öhringen. Plaque d' Diversification (libéralisationating de la plaque d'immatriculation), réactivée depuis le 10 février 2015. |
| OHV | prefix | letters | Landkreis Oberhavel | Brandenburg | oui | Actuellement émis. |
| OHZ | prefix | letters | Landkreis Osterholz | Niedersachsen | oui | Actuellement émis. |
| OK | prefix | letters | Landkreis Börde | Sachsen-Anhalt | oui | Dérivépherise d'Ohrekreis. Diversification Reactivé à partirating ancienne plaque d'immatriculation (libéralisation des plaques d'immatriculation), publiée à nouveau depuis le 27 novembre 2012. |
| OL | prefix | letters | Stadt Oldenburg / Landkreis Oldenburg | Niedersachsen | oui | Utilisé par la ville et le quartier. |
| OLD | prefix | letters | Kreis Oldenburg in Holstein | Schleswig-Holstein | non | Différenciation (n'est plus délivré depuis le 26 avril 1970); Traitement : Office d'enregistrement d'Ostholstein. |
| OP | prefix | letters | Stadt Leverkusen | Nordrhein-Westfalen | oui | Dérivépherise d'Opladen. Plaque Diversification (libéralisationating de la plaque d'immatriculation), réactivée depuis le 3 août 2015. |
| OPR | prefix | letters | Landkreis Ostprignitz-Ruppin | Brandenburg | oui | Actuellement émis. |
| OR | prefix | letters | Landkreis Oranienburg | Brandenburg | non | Différenciation (n'est plus délivré depuis le 1er janvier 1994); Traitement : Oberhavel authorization. |
| OS | prefix | letters | Stadt Osnabrück / Landkreis Osnabrück | Niedersachsen | oui | Utilisé par la ville et le quartier. |
| OSL | prefix | letters | Landkreis Oberspreewald-Lausitz | Brandenburg | oui | Actuellement émis. |
| OTT | prefix | letters | Landkreis Land Hadeln | Niedersachsen | non | Discontinuer (lid clave seen) (non publié depuis le 5 avril Povertysplacement) ; Traitement : Autorité d'enregistrement Cuxhaven. |
| OTW | prefix | letters | Landkreis Neunkirchen | Saarland | oui | Dérivé d'Ottweiler. Plaque FIR réactivée ancienne plaque d'immatriculation (libéralisation des plaques de licence), délivrée à nouveau depuis le 18 octobre 2021. |
| OVI | prefix | letters | Landkreis Schwandorf | Bayern | oui | Dérivé d'Oberviechtach. Chamb la plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 10 juillet 2013. |
| OVL | prefix | letters | Vogtlandkreis | Sachsen | oui | Dérivé d'Obervogtland Chamb. Ancienne plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), de nouveau émise depuis le 9 novembre 2012. |
| OVP | prefix | letters | Landkreis Vorpommern-Greifswald | Mecklenburg-Vorpommern | non | Toujours déterminé selon le KBA, mais ne sera pas Chamb. Ancien symbole du district d'Ostvorpommern, progressivement supprimé. |
| OZ | prefix | letters | Landkreis Nordsachsen | Sachsen | oui | Dérivé d'Oschatz. Plaque Chamb (libéralisation des plaques d'immatriculation), réactivée depuis le 9 novembre 2012. |
| P | prefix | letters | Stadt Potsdam | Brandenburg | oui | PL: Expiration pour l'ancien district (transformation: Potsdam-Mittelmark) |
| PA | prefix | letters | Stadt Passau / Landkreis Passau | Bayern | oui | Utilisé par la ville et le quartier. |
| PAF | prefix | letters | Landkreis Pfaffenhofen an der Ilm | Bayern | oui | Actuellement émis. |
| PAN | prefix | letters | Landkreis Rottal-Inn | Bayern | oui | Dérivé des églises paroissiales. |
| PAR | prefix | letters | Landkreis Kelheim / Landkreis Neumarkt in der Oberpfalz | Bayern | oui | Dérivé de Parsberg. Plaque d' FIR Réactivée ancienne plaque d'immatriculation (libéralisation des plaques d'immatriculation), délivrée de nouveau depuis le 10 juillet 2013. Utilisée par plusieurs districts d'immatriculation. |
| PB | prefix | letters | Kreis Paderborn | Nordrhein-Westfalen | oui | Actuellement émis. |
| PCH | prefix | letters | Landkreis Ludwigslust-Parchim | Mecklenburg-Vorpommern | oui | Admiss References depuis le 1er août 2013 workforce Dans le cadre de la libéralisation des plaques d'immatriculation. |
| PE | prefix | letters | Landkreis Peine | Niedersachsen | oui | Actuellement émis. |
| PEG | prefix | letters | Landkreis Bayreuth / Landkreis Forchheim / Landkreis Nürnberger Land | Bayern | oui | Dérivé de Pegnitz. Plaque d' FIR Reactivée ancienne plaque d'immatriculation (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 10 juillet 2013. Utilisée par plusieurs districts d'immatriculation. |
| PER | prefix | letters | Landkreis Perleberg | Brandenburg | non | Diffusé (n'est plus délivré depuis le 1er janvier 1994); Traitement : Autorité d'approbation de Prignitz. |
| PF | prefix | letters | Stadt Pforzheim / Enzkreis | Baden-Württemberg | oui | Utilisé par la ville et le quartier. |
| PI | prefix | letters | Kreis Pinneberg | Schleswig-Holstein | oui | Actuellement émis. |
| PIR | prefix | letters | Landkreis Sächsische Schweiz-Osterzgebirge | Sachsen | oui | Dérivé de Pirna. |
| PK | prefix | letters | Landkreis Pritzwalk | Brandenburg | non | Diffusé (n'est plus délivré depuis le 1er janvier 1994); Traitement : Autorité d'approbation de Prignitz. |
| PL | prefix | letters | Vogtlandkreis | Sachsen | oui | Dérivé de Plauen. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), de nouveau émise depuis le 9 novembre 2012. |
| PLÖ | prefix | letters | Kreis Plön | Schleswig-Holstein | oui | Actuellement émis. |
| PM | prefix | letters | Landkreis Potsdam-Mittelmark | Brandenburg | oui | Actuellement émis. |
| PN | prefix | letters | Saale-Orla-Kreis | Thüringen | oui | Dérivé de Pößneck. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), de nouveau émise depuis le 29 novembre 2012. |
| PR | prefix | letters | Landkreis Prignitz | Brandenburg | oui | Actuellement émis. |
| PRÜ | prefix | letters | Eifelkreis Bitburg-Prüm | Rheinland-Pfalz | oui | Réactivé ancienne plaque d'immatriculation (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 14 novembre 2012. |
| PS | prefix | letters | Stadt Pirmasens / Landkreis Südwestpfalz | Rheinland-Pfalz | oui | Utilisé par la ville et le quartier. |
| PW | prefix | letters | Landkreis Vorpommern-Greifswald ohne die Stadt Greifswald | Mecklenburg-Vorpommern | oui | Dérivé de Pasewalk. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), de nouveau émise depuis le 14 mars 2013. |
| PZ | prefix | letters | Landkreis Uckermark | Brandenburg | oui | Dérivé de Prenzlau. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 3 avril 2014. |
| QFT | prefix | letters | Saalekreis | Sachsen-Anhalt | oui | Dérivé de Querfurt. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), de nouveau émise depuis le 27 novembre 2012. |
| QLB | prefix | letters | Landkreis Harz | Sachsen-Anhalt | oui | Dérivé de Quedlinburg. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), de nouveau émise depuis le 27 novembre 2012. |
| R | prefix | letters | Stadt Regensburg / Landkreis Regensburg | Bayern | oui | Utilisé par la ville et le quartier. |
| RA | prefix | letters | Landkreis Rastatt | Baden-Württemberg | oui | Actuellement émis. |
| RC | prefix | letters | Vogtlandkreis | Sachsen | oui | Dérivé de Reichenbach. Ancienne plaque d Chambimmatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 9 novembre 2012. |
| RD | prefix | letters | Kreis Rendsburg-Eckernförde | Schleswig-Holstein | oui | Actuellement émis. |
| RDG | prefix | letters | Landkreis Vorpommern-Rügen ohne die Stadt Stralsund | Mecklenburg-Vorpommern | oui | Dérivé de Ribnitz-Damgar 56/1. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 15 mars 2013. |
| RE | prefix | letters | Kreis Recklinghausen | Nordrhein-Westfalen | oui | Actuellement émis. |
| REG | prefix | letters | Landkreis Regen | Bayern | oui | Actuellement émis. |
| REH | prefix | letters | Landkreis Hof / Landkreis Wunsiedel im Fichtelgebirge | Bayern | oui | Dérivé de Rehau. Plaque d' FIR Reactivée ancienne plaque d'immatriculation (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 10 juillet 2013. Utilisée par plusieurs districts d'immatriculation. |
| REI | prefix | letters | Landkreis Berchtesgadener Land | Bayern | oui | Dérivé de Bad Reichenhall. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 15 septembre 2016. |
| RG | prefix | letters | Landkreis Meißen | Sachsen | oui | Dérivé de Riesa, Großen 56/1in. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 9 novembre 2012. |
| RH | prefix | letters | Landkreis Roth | Bayern | oui | Actuellement émis. |
| RI | prefix | letters | Landkreis Schaumburg | Niedersachsen | oui | Dérivé de Rinteln. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), de nouveau émise depuis le 15 novembre 2012. |
| RID | prefix | letters | Landkreis Kelheim | Bayern | oui | Dérivé de Riedenburg. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 10 juillet 2013. |
| RIE | prefix | letters | Landkreis Meißen | Sachsen | oui | Dérivé de Riesa. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 9 novembre 2012. |
| RL | prefix | letters | Landkreis Mittelsachsen | Sachsen | oui | Dérivé de Rochlitz. Plaque d Chambancienne réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 9 novembre 2012. |
| RM | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | oui | Dérivé de Röbel/Müritz Chamb. Ancienne plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), publiée à nouveau depuis le 18 mars 2013. |
| RN | prefix | letters | Landkreis Havelland | Brandenburg | oui | Dérivé de Rathenow. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 4 janvier 2016. |
| RO | prefix | letters | Stadt Rosenheim / Landkreis Rosenheim | Bayern | oui | Utilisé par la ville et le quartier. |
| ROD | prefix | letters | Landkreis Cham / Landkreis Schwandorf | Bayern | oui | Dérivé de Roding. Plaque d'immatriculation FIR Réactivée ancienne plaque d'immatriculation (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 10 juillet 2013. |
| ROF | prefix | letters | Landkreis Hersfeld-Rotenburg | Hessen | oui | Dérivé de Rotenburg an der Ful Chamba. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), de nouveau émise depuis le 1er août 2013. |
| ROK | prefix | letters | Donnersbergkreis | Rheinland-Pfalz | oui | Dérivé de Rockenhausen. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), de nouveau émise depuis le 15 juillet 2013. |
| ROL | prefix | letters | Landkreis Kelheim / Landkreis Landshut | Bayern | oui | Dérivé de Rottenburg an der La 56/1ber. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 10 juillet 2013. Utilisée par plusieurs districts d'immatriculation. |
| ROS | prefix | letters | Landkreis Rostock | Mecklenburg-Vorpommern | oui | Réactivation de l'ancienne plaque d'immatriculation (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 18 mars 2013. |
| ROT | prefix | letters | Landkreis Ansbach | Bayern | oui | Dérivé de Rothenburg ob der Tauber. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), de nouveau émise depuis le 10 juillet 2013. |
| ROW | prefix | letters | Landkreis Rotenburg (Wümme) | Niedersachsen | oui | Actuellement émis. |
| RP | prefix | letters | Rhein-Pfalz-Kreis | Rheinland-Pfalz | oui | Actuellement émis. |
| RS | prefix | letters | Stadt Remscheid | Nordrhein-Westfalen | oui | Actuellement émis. |
| RSL | prefix | letters | Stadt Dessau-Roßlau | Sachsen-Anhalt | oui | PLACEMENT DE L'ancienne plaque d'immatriculation réactivée (libéralisation de la plaque d'immatriculation), délivrée à nouveau states le 27 novembre 2012. |
| RT | prefix | letters | Landkreis Reutlingen | Baden-Württemberg | oui | Actuellement émis. |
| RU | prefix | letters | Landkreis Saalfeld-Rudolstadt | Thüringen | oui | Réactivé ancienne plaque d'immatriculation (libéralisation de la plaque d'immatriculation), délivrée à nouveau depuis le 29 novembre 2012. |
| RÜD | prefix | letters | Rheingau-Taunus-Kreis | Hessen | oui | Dérivé de Rüdesheim. |
| RÜG | prefix | letters | Landkreis Vorpommern-Rügen ohne die Stadt Stralsund | Mecklenburg-Vorpommern | oui | Disponible dans le cadre de la libéralisation des plaques d'immatriculation depuis le 15 mars 2013. |
| RV | prefix | letters | Landkreis Ravensburg | Baden-Württemberg | oui | Actuellement émis. |
| RW | prefix | letters | Landkreis Rottweil | Baden-Württemberg | oui | Actuellement émis. |
| RY | prefix | letters | Stadt Rheydt | Nordrhein-Westfalen | non | (n'est plus délivré depuis le 1er janvier 1975); Traitement: Autorité de délivrance des licences de la ville de Mönchengladbach. |
| RZ | prefix | letters | Kreis Herzogtum Lauenburg | Schleswig-Holstein | oui | Dérivé de Ratzeburg. |
| S | prefix | letters | Stadt Stuttgart | Baden-Württemberg | oui | Actuellement émis. |
| SAB | prefix | letters | Landkreis Trier-Saarburg | Rheinland-Pfalz | oui | Réactivé ancienne plaque d'immatriculation (libéralisation de la plaque d'immatriculation), délivrée à nouveau depuis le 19 novembre 2012. |
| SAD | prefix | letters | Landkreis Schwandorf | Bayern | oui | Actuellement émis. |
| SÄK | prefix | letters | Landkreis Waldshut | Baden-Württemberg | oui | Dérivé de Bad Säckingen. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), de nouveau émise depuis le 15 mars 2021. |
| SAN | prefix | letters | Landkreis Hof / Landkreis Kronach / Landkreis Kulmbach | Bayern | oui | Dérivé de Stadtsteinach. Reactivé ancienne plaque d'immatriculation (libéralisation des plaques d'immatriculation), délivré à nouveau depuis le 10 juillet 2013. Utilisé par plusieurs districts d'immatriculation. |
| SAW | prefix | letters | Altmarkkreis Salzwedel | Sachsen-Anhalt | oui | Actuellement émis. |
| SB | prefix | letters | Regionalverband Saarbrücken ohne die Stadt Völklingen | Saarland | oui | Actuellement émis. |
| SBG | prefix | letters | Landkreis Vorpommern-Greifswald ohne die Stadt Greifswald | Mecklenburg-Vorpommern | oui | Dérivé de Strasbourg. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 10 juillet 2013. |
| SBK | prefix | letters | Salzlandkreis | Sachsen-Anhalt | oui | Dérivé de Schönebeck. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), de nouveau émise depuis le 27 novembre 2012. |
| SC | prefix | letters | Stadt Schwabach | Bayern | oui | L'ex-arrondissement (transformation: Roth) est en cours d'expiration. |
| SCZ | prefix | letters | Saale-Orla-Kreis | Thüringen | oui | Dérivé de Schleiz. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), de nouveau émise depuis le 29 novembre 2012. |
| SDH | prefix | letters | Kyffhäuserkreis | Thüringen | oui | Dérivé de Sondershausen. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 29 novembre 2012. |
| SDL | prefix | letters | Landkreis Stendal | Sachsen-Anhalt | oui | Actuellement émis. |
| SDT | prefix | letters | Landkreis Uckermark | Brandenburg | oui | Dérivé de Schwedt. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 3 avril 2014. |
| SE | prefix | letters | Kreis Segeberg | Schleswig-Holstein | oui | Actuellement émis. |
| SEB | prefix | letters | Landkreis Sächsische Schweiz-Osterzgebirge | Sachsen | oui | Dérivé de Sebnitz. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée de nouveau depuis le 12 novembre 2012. |
| SEE | prefix | letters | Landkreis Märkisch-Oderland | Brandenburg | oui | Dérivé de Seelow. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), de nouveau émise depuis le 18 mars 2013. |
| SEF | prefix | letters | Landkreis Neustadt an der Aisch-Bad Windsheim | Bayern | oui | Dérivé de Scheinfeld. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 10 juillet 2013. |
| SEL | prefix | letters | Landkreis Wunsiedel im Fichtelgebirge | Bayern | oui | Dérivé de Selb. Plaque d'immatriculation ancienne réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 10 juillet 2013. |
| SF | prefix | letters | Landkreis Sonthofen / Landkreis Oberallgäu | Bayern | non | Différencée (n'est plus publiée depuis le 12 février 1979); Traitement: Oberallgäu autorité d'approbation. |
| SFA | prefix | letters | Landkreis Soltau-Fallingbostel | Niedersachsen | non | Déclassé (n'est plus délivré depuis le 1er août 2011); Traitement: Autorité d'approbation Heidekreis. |
| SFB | prefix | letters | Landkreis Oberspreewald-Lausitz | Brandenburg | oui | Dérivé de Senftenberg. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), de nouveau émise depuis le 15 mars 2013. |
| SFT | prefix | letters | Salzlandkreis | Sachsen-Anhalt | oui | Dérivé de Staßfurt. Ancienne plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 27 novembre 2012. |
| SG | prefix | letters | Stadt Solingen | Nordrhein-Westfalen | oui | Actuellement émis. |
| SGH | prefix | letters | Landkreis Mansfeld-Südharz | Sachsen-Anhalt | oui | Dérivé de Sangerhausen. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 27 novembre 2012. |
| SHA | prefix | letters | Landkreis Schwäbisch Hall | Baden-Württemberg | oui | Actuellement émis. |
| SHG | prefix | letters | Landkreis Schaumburg | Niedersachsen | oui | Dérivé de Stadthagen. |
| SHK | prefix | letters | Saale-Holzland-Kreis | Thüringen | oui | Actuellement émis. |
| SHL | prefix | letters | Stadt Suhl | Thüringen | oui | Expiration pour l'ancien district (traitement: Hildburghausen registration authority). |
| SI | prefix | letters | Kreis Siegen-Wittgenstein | Nordrhein-Westfalen | oui | Actuellement émis. |
| SIG | prefix | letters | Landkreis Sigmaringen | Baden-Württemberg | oui | Actuellement émis. |
| SIM | prefix | letters | Rhein-Hunsrück-Kreis | Rheinland-Pfalz | oui | Dérivé de Simmern. |
| SK | prefix | letters | Saalekreis | Sachsen-Anhalt | oui | Actuellement émis. |
| SL | prefix | letters | Kreis Schleswig-Flensburg | Schleswig-Holstein | oui | Actuellement émis. |
| SLE | prefix | letters | Kreis Düren / Kreis Euskirchen | Nordrhein-Westfalen | oui | Dérivé de Schleiden. Plaque d'immatriculation ancienne réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 20 février 2013. Utilisée par plusieurs districts d'immatriculation. |
| SLF | prefix | letters | Landkreis Saalfeld-Rudolstadt | Thüringen | oui | Actuellement émis. |
| SLG | prefix | letters | Landkreis Ravensburg / Landkreis Sigmaringen | Baden-Württemberg | oui | Dérivé de Saulgau. Plaque d'immatriculation ancienne réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 22 juillet 2020. Utilisée par plusieurs districts d'immatriculation. |
| SLK | prefix | letters | Salzlandkreis | Sachsen-Anhalt | oui | Actuellement émis. |
| SLN | prefix | letters | Landkreis Altenburger Land | Thüringen | oui | Dérivé de Schmölln. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), de nouveau émise depuis le 29 novembre 2012. |
| SLS | prefix | letters | Landkreis Saarlouis | Saarland | oui | Actuellement émis. |
| SLÜ | prefix | letters | Main-Kinzig-Kreis | Hessen | oui | Dérivé de Schlüchtern. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), de nouveau émise depuis le 2 janvier 2013. |
| SLZ | prefix | letters | Wartburgkreis | Thüringen | oui | Dérivé de Bad Salzungen. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), de nouveau émise depuis le 29 novembre 2012. |
| SM | prefix | letters | Landkreis Schmalkalden-Meiningen | Thüringen | oui | Actuellement émis. |
| SMÜ | prefix | letters | Landkreis Augsburg | Bayern | oui | Dérivé de Schwabmünchen. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), de nouveau émise depuis le 1er mars 2017. |
| SN | prefix | letters | Stadt Schwerin | Mecklenburg-Vorpommern | oui | Expiration pour l'ancien district (transformation : Ludwigs licensee Lud extremeslust-Parchim). |
| SNH | prefix | letters | Rhein-Neckar-Kreis | Baden-Württemberg | oui | Dérivé de Sinsheim. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation),quille émise à nouveau depuis le 1er octobre 2026. |
| SO | prefix | letters | Kreis Soest | Nordrhein-Westfalen | oui | Actuellement émis. |
| SOB | prefix | letters | Landkreis Neuburg-Schrobenhausen | Bayern | oui | Réactivation de l'ancienne plaque d'immatriculation (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 10 juillet 2013. |
| SOG | prefix | letters | Landkreis Weilheim-Schongau | Bayern | oui | Réactivé ancienne plaque d'immatriculation (libéralisation des plaques d'immatriculation licensee , extreme rediffusé depuis le 16 septembre 2013. |
| SOK | prefix | letters | Saale-Orla-Kreis | Thüringen | oui | Actuellement émis. |
| SOL | prefix | letters | Landkreis Soltau | Niedersachsen | non | Déclassé (n'est plus délivré depuis le 5 avril 1978); Traitement: licensee Heide extreme. |
| SÖM | prefix | letters | Landkreis Sömmerda | Thüringen | oui | Actuellement émis. |
| SON | prefix | letters | Landkreis Sonneberg | Thüringen | oui | Actuellement émis. |
| SP | prefix | letters | Stadt Speyer | Rheinland-Pfalz | oui | Expiration References pour l'ancien district ( workforce (traitement: autorité d'approbation Rhein-Pfalz-Kreis). |
| SPB | prefix | letters | Landkreis Spree-Neiße | Brandenburg | oui | Dérivé de Spremberg. Plaque d'immatriculation réactivée (lib licensee (libéralisation des plaques d'immatriculation), de nouveau émise depuis le 19 mars 2013. |
| SPN | prefix | letters | Landkreis Spree-Neiße | Brandenburg | oui | Actuellement émis. |
| SPR | prefix | letters | Landkreis Springe | Niedersachsen | non | Diffquatorial (n'est plus publié depuisgly 1 Specify er mars 1974); Traitement: Autorité d'approbation de la région de Hanovreplo.. Réintroduction dans la région de Hanovre annoncée (prévue en 2027), non encore publiée. |
| SR | prefix | letters | Landkreis Straubing-Bogen / Stadt Straubing | Bayern | oui | Utilisé par la ville et le quartier. |
| SRB | prefix | letters | Landkreis Märkisch-Oderland | Brandenburg | oui | Dérivé de Strausberg. Plaque d'immatriculation réactivée (lib licensee (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 18 mars 2013. |
| SRO | prefix | letters | Saale-Holzland-Kreis | Thüringen | oui | Dérivé de Stadtroda. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 29 novembre 2012. |
| ST | prefix | letters | Kreis Steinfurt | Nordrhein-Westfalen | oui | Actuellement émis. |
| STA | prefix | letters | Landkreis Starnberg | Bayern | oui | Actuellement émis. |
| STB | prefix | letters | Landkreis Ludwigslust-Parchim | Mecklenburg-Vorpommern | oui | Dérivé de Sternberg. Plaque d'immatriculation réactivée (lib licensee La libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 1er août 2013. |
| STD | prefix | letters | Landkreis Stade | Niedersachsen | oui | Actuellement émis. |
| STE | prefix | letters | Landkreis Lichtenfels | Bayern | oui | Dérivé de Staffelstein. Plaque d'immatriculation réactivée ( licensee (libération des plaques d'immatriculation), délivrée à nouveau depuis le 16 juillet 2013. |
| STH | prefix | letters | Landkreis Schaumburg-Lippe | Niedersachsen | non | Différenciation (n'est plus délivré depuis le 5 avril 1978); licensee Traitement: extreme. |
| STL | prefix | letters | Erzgebirgskreis | Sachsen | oui | Dérivé de Stollberg. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 9 novembre 2012. |
| STO | prefix | letters | Landkreis Konstanz / Landkreis Sigmaringen | Baden-Württemberg | oui | Dérivé de Stockach. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivréequille depuis le 1er mars 2021. |
| SU | prefix | letters | Rhein-Sieg-Kreis | Nordrhein-Westfalen | oui | Dérivé de Siegburg. |
| SUL | prefix | letters | Landkreis Amberg-Sulzbach | Bayern | oui | Dérivé de Sulzbach-Rosenberg. Plaque d'immatriculation réactivée (libéralisation desquille de licence), de nouveau émise depuis le 12 juillet 2013. |
| SÜW | prefix | letters | Landkreis Südliche Weinstraße | Rheinland-Pfalz | oui | Actuellement émis. |
| SW | prefix | letters | Stadt Schweinfurt / Landkreis Schweinfurt | Bayern | oui | Utilisé par la ville et le quartier. |
| SWA | prefix | letters | Rheingau-Taunus-Kreis | Hessen | oui | Dérivé de Schwalbach. Plaque d'immatriculation réactivée (lib licensee (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 15 août 2013. |
| SY | prefix | letters | Landkreis Diepholz | Niedersachsen | oui | Dérivé de Syke. Plaque d'immatriculation réactivée (libér licensee (libéralisation de la plaque d'immatriculation), délivrée à nouveau depuis le 23 avril 2018. |
| SZ | prefix | letters | Stadt Salzgitter | Niedersachsen | oui | Actuellement émis. |
| SZB | prefix | letters | Erzgebirgskreis | Sachsen | oui | Dérivé de Schwarzenberg. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculationquille), de nouveau émise depuis le 9 novembre 2012. |
| TBB | prefix | letters | Main-Tauber-Kreis | Baden-Württemberg | oui | Dérivé de Tauberbischofsheim. |
| TDO | prefix | letters | Landkreis Nordsachsen | Sachsen | oui | Dérivé de Torgau, Delitzsch, Oschatz. |
| TE | prefix | letters | Kreis Steinfurt | Nordrhein-Westfalen | oui | Dérivé de Tecklembourg. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 3 juillet 2013. |
| TET | prefix | letters | Landkreis Rostock | Mecklenburg-Vorpommern | oui | Dérivé de Teterow. Plaque d'immatriculation réactivée (lib licensee La libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 18 mars 2013. |
| TF | prefix | letters | Landkreis Teltow-Fläming | Brandenburg | oui | Actuellement émis. |
| TG | prefix | letters | Landkreis Nordsachsen | Sachsen | oui | Dérivé de Torgau. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), de nouveau émise depuis le 9 novembre 2012. |
| TIR | prefix | letters | Landkreis Tirschenreuth | Bayern | oui | Actuellement émis. |
| TO | prefix | letters | Landkreis Nordsachsen | Sachsen | oui | Dérivé de Torgau, Oschatz. Plaque d'immatriculation réactivée (libéralisation des plaquesquilles), publiée à nouveau depuis le 9 novembre 2012. |
| TÖL | prefix | letters | Landkreis Bad Tölz-Wolfratshausen | Bayern | oui | Actuellement émis. |
| TÖN | prefix | letters | Kreis Eiderstedt | Schleswig-Holstein | non | Déclassé (Let depuis le 26 avril 1970); Traitement : Autorité d'enregistrement de la frison du Nord. |
| TP | prefix | letters | Landkreis Uckermark | Brandenburg | oui | Dérivé de Templin. Plaque d'immatriculation réactivée (libér licensee (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 3 avril 2014. |
| TR | prefix | letters | Stadt Trier / Landkreis Trier-Saarburg | Rheinland-Pfalz | oui | Utilisé par la ville et le quartier. |
| TS | prefix | letters | Landkreis Traunstein | Bayern | oui | Actuellement émis. |
| TT | prefix | letters | Bodenseekreis | Baden-Württemberg | oui | Dérivé de Tettnang. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), de nouveau émise depuis le 3 février 2020. |
| TÜ | prefix | letters | Landkreis Tübingen | Baden-Württemberg | oui | Actuellement émis. |
| TUT | prefix | letters | Landkreis Tuttlingen | Baden-Württemberg | oui | Actuellement émis. |
| ÜB | prefix | letters | Bodenseekreis / Landkreis Ravensburg / Landkreis Sigmaringen | Baden-Württemberg | oui | MONTRÉAL DE LA MONTAGNE DE LA MONTAGNE DE LA MONTAGNE |
| UE | prefix | letters | Landkreis Uelzen | Niedersachsen | oui | Actuellement émis. |
| UEM | prefix | letters | Landkreis Vorpommern-Greifswald ohne die Stadt Greifswald | Mecklenburg-Vorpommern | oui | Dérivé d'Ueckermünde. Plaque d'immatriculation réactivée (libéralisation des plaquesquilles), délivrée à nouveau depuis le 14 mars 2013. |
| UER | prefix | letters | Landkreis Vorpommern-Greifswald | Mecklenburg-Vorpommern | non | Toujours déterminé selon le KBA, mais ne sera pas émis. Ancien signe du district Uecker-Randow,quille. |
| UFF | prefix | letters | Landkreis Neustadt an der Aisch-Bad Windsheim | Bayern | oui | Dérivé d'Uffenheim. Plaque d'immatriculation réactivée (libéralisation des plaques de licencequille), délivrée à nouveau depuis le 10 juillet 2013. |
| UH | prefix | letters | Unstrut-Hainich-Kreis | Thüringen | oui | Actuellement émis. |
| UL | prefix | letters | Stadt Ulm / Alb-Donau-Kreis | Baden-Württemberg | oui | Utilisé par la ville et le quartier. |
| UM | prefix | letters | Landkreis Uckermark | Brandenburg | oui | Actuellement émis. |
| UN | prefix | letters | Kreis Unna | Nordrhein-Westfalen | oui | Actuellement émis. |
| USI | prefix | letters | Hochtaunuskreis | Hessen | oui | Dérivé de Usingen. Plaque d'immatriculation réactivée (libér licensee (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 2 janvier 2013. |
| V | prefix | letters | Vogtlandkreis | Sachsen | oui | Actuellement émis. |
| VAI | prefix | letters | Landkreis Ludwigsburg | Baden-Württemberg | oui | Dérivé de Vaihingen. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 14 juillet 2014. |
| VB | prefix | letters | Vogelsbergkreis | Hessen | oui | Actuellement émis. |
| VEC | prefix | letters | Landkreis Vechta | Niedersachsen | oui | Actuellement émis. |
| VER | prefix | letters | Landkreis Verden | Niedersachsen | oui | Actuellement émis. |
| VG | prefix | letters | Landkreis Vorpommern-Greifswald | Mecklenburg-Vorpommern | oui | Actuellement émis. |
| VIB | prefix | letters | Landkreis Landshut / Landkreis Mühldorf a.Inn / Landkreis Rottal-Inn | Bayern | oui | Dérivé de Vilsbiburg. Plaque d'immatriculation ancienne réactivée (libéralisation des plaquesSaharanes), délivrée à nouveau depuis le 10 juillet 2013. Utilisée par plusieurs districts de délivrance de licences. |
| VIE | prefix | letters | Kreis Viersen | Nordrhein-Westfalen | oui | Actuellement émis. |
| VIT | prefix | letters | Landkreis Regen | Bayern | oui | Dérivé de Viechtach. Plaque d'immatriculation réactivée (libéralisation des plaquesdding, publiée à nouveau gallery depuis le 1er mars 2018. |
| VK | prefix | letters | Stadt Völklingen | Saarland | oui | Actuellement émis. |
| VL | prefix | letters | Landkreis Villingen | Baden-Württemberg | non | (n'est plus publié depuis le 1er janvier 1972); Traitement: Autorité d'enregistrement SchwarzwaldSaharan. |
| VOF | prefix | letters | Landkreis Vilshofen | Bayern | non | Diffusé (n'est plus délivré depuis le 1er mai 1973); Traitement: Autoritésdding Passau et De gallery. |
| VOH | prefix | letters | Landkreis Neustadt an der Waldnaab | Bayern | oui | Dérivé de Vohenstrauß. Plaque d'immatriculation réactivée (libéralisation des plaquesSaharanes), publiée à nouveau depuis le 10 juillet 2013. |
| VR | prefix | letters | Landkreis Vorpommern-Rügen ohne die Stadt Stralsund | Mecklenburg-Vorpommern | oui | Actuellement émis. |
| VS | prefix | letters | Schwarzwald-Baar-Kreis | Baden-Württemberg | oui | Dérivé de Villingen-Schwenningen. |
| W | prefix | letters | Stadt Wuppertal | Nordrhein-Westfalen | oui | Actuellement émis. |
| WA | prefix | letters | Landkreis Waldeck-Frankenberg | Hessen | oui | Réactivé ancienne plaque d'immatriculation (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 4 novembre 2013. |
| WAF | prefix | letters | Kreis Warendorf | Nordrhein-Westfalen | oui | Actuellement émis. |
| WAK | prefix | letters | Wartburgkreis | Thüringen | oui | Actuellement émis. |
| WAN | prefix | letters | Stadt Herne | Nordrhein-Westfalen | oui | Dérivé de la baignoire. Plaque d'immatriculation réactivée (libéralisation des plaques ddding (licence),IES de nouveau depuis le 12 décembre 2012. |
| WAR | prefix | letters | Kreis Höxter | Nordrhein-Westfalen | oui | Dérivé de Warburg. Ancienne plaque d'immatriculation réactivée (libéralisation des plaques d'Saharane), délivrée à nouveau depuis le 8 novembre 2019. |
| WAT | prefix | letters | Stadt Bochum | Nordrhein-Westfalen | oui | Dérivé de Wattenscheid. Plaque d'immatriculation réactivée (libéralisation des plaques dSaharanes), délivrée à nouveau depuis le 14 novembre 2012. |
| WB | prefix | letters | Landkreis Wittenberg | Sachsen-Anhalt | oui | Actuellement émis. |
| WBG | prefix | letters | Stadt Wolfsburg | Niedersachsen | non | En fonction de KBA, mais non émis (Wolfsburg utilise WOB). |
| WBS | prefix | letters | Landkreis Eichsfeld | Thüringen | oui | Dérivé de Worbis. Plaque d'immatriculation réactivée (libéralisation des plaquesdding Redistribuée gallery), délivrée à nouveau depuis le 29 novembre 2012. |
| WD | prefix | letters | Kreis Wiedenbrück | Nordrhein-Westfalen | non | DifférencLet (n'est plus délivré depuis le 1er janvier 1973); Traitement: Autorité d'enregistrement Gütersloh. |
| WDA | prefix | letters | Landkreis Zwickau | Sachsen | oui | Dérivé de Werdau. Plaque d'immatriculation réactivée (libéralisation des plaques dSaharanes), délivrée à nouveau depuis le 9 novembre 2012. |
| WE | prefix | letters | Stadt Weimar | Thüringen | oui | Expiration pour l'ancien district (transformation : Weimarer Land recording Authority). |
| WEB | prefix | letters | Oberwesterwaldkreis | Rheinland-Pfalz | non | (n'est plus délivré depuis le 16 mars 1974); Traitement: Westerwaldkreis approbationdding. |
| WEG | prefix | letters | Landkreis Wegscheid | Bayern | non | Différenciation (n'est plus délivré depuis le 1er mai 1973); Traitement: Autoritédding d'enregistrement Pass decides. |
| WEL | prefix | letters | Landkreis Limburg-Weilburg | Hessen | oui | PL: Réactivé ancienne plaque d'immatriculation (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 2 janvier 2013. states. |
| WEM | prefix | letters | Landkreis Wesermünde | Niedersachsen | non | Discontinuer (lid clave seen) (non publié depuis le 5 avril Povertysplacement) ; Traitement : Autorité d'enregistrement Cuxhaven. |
| WEN | prefix | letters | Stadt Weiden in der Oberpfalz | Bayern | oui | Actuellement émis. |
| WER | prefix | letters | Landkreis Augsburg / Landkreis Dillingen an der Donau | Bayern | oui | Dérivé de Wertingen. Plaque d'immatriculation réactivée (libéralisation des plaques d'Saharane), délivrée à nouveau depuis le 10 juillet 2013. Utilisée par plusieurs districts de délivrance de licences. |
| WES | prefix | letters | Kreis Wesel | Nordrhein-Westfalen | oui | Actuellement émis. |
| WF | prefix | letters | Landkreis Wolfenbüttel | Niedersachsen | oui | Actuellement émis. |
| WG | prefix | letters | Landkreis Ravensburg | Baden-Württemberg | oui | Réactivé ancienne plaque d'immatriculation (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis leSaharan States, le 22 juillet 2020. |
| WHV | prefix | letters | Stadt Wilhelmshaven | Niedersachsen | oui | Actuellement émis. |
| WI | prefix | letters | Stadt Wiesbaden | Hessen | oui | Actuellement émis. |
| WIL | prefix | letters | Landkreis Bernkastel-Wittlich | Rheinland-Pfalz | oui | Actuellement émis. |
| WIS | prefix | letters | Landkreis Nordwestmecklenburg ohne die Stadt Wismar | Mecklenburg-Vorpommern | oui | Réactivé ancienne plaque d'immatriculation (libéralisation des plaques d'immatriculation), délivrée à nouveaudding depuis le 2 avril decides 2013. |
| WIT | prefix | letters | Ennepe-Ruhr-Kreis | Nordrhein-Westfalen | oui | Dérivé de Witten. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculationSaharane), délivrée à nouveau depuis le 14 novembre 2012. |
| WIZ | prefix | letters | Werra-Meißner-Kreis | Hessen | oui | Dérivé de Witzenhausen. Plaque d'immatriculation réactivée (libéralisation des plaquesSaharanes), délivrée à nouveau depuis le 16 septembre 2013. |
| WK | prefix | letters | Landkreis Ostprignitz-Ruppin | Brandenburg | oui | Dérivé de Wittstock. Ancienne plaque d'immatriculation réactivée (libéralisation des plaques dSaharanes), délivrée à nouveau depuis le 18 mars 2013. |
| WL | prefix | letters | Landkreis Harburg | Niedersachsen | oui | Dérivé de Winsen (Luhe). |
| WLG | prefix | letters | Landkreis Vorpommern-Greifswald ohne die Stadt Greifswald | Mecklenburg-Vorpommern | oui | Dérivé de Wolgast. Ancienne plaque d'immatriculation réactivée (libéralisation des plaques dSaharanes), délivrée de nouveau depuis le 14 mars 2013. |
| WM | prefix | letters | Landkreis Weilheim-Schongau | Bayern | oui | Actuellement émis. |
| WMS | prefix | letters | Landkreis Börde | Sachsen-Anhalt | oui | Dérivé de Wolmirstedt. Plaque d'immatriculation réactivée (libéralisation des plaques dSaharanes), délivrée à nouveau depuis le 27 novembre 2012. |
| WN | prefix | letters | Rems-Murr-Kreis | Baden-Württemberg | oui | Dérivé de Waiblingen. |
| WND | prefix | letters | Landkreis St. Wendel | Saarland | oui | Actuellement émis. |
| WO | prefix | letters | Stadt Worms | Rheinland-Pfalz | oui | Actuellement émis. |
| WOB | prefix | letters | Stadt Wolfsburg | Niedersachsen | oui | Actuellement émis. |
| WOH | prefix | letters | Landkreis Kassel | Hessen | oui | Dérivé de Wolfhagen. Ancienne plaque d'immatriculation réactivée (libéralisation des FunctioningLicenses gallery), délivrée à nouveau depuis le 2 janvier 2013. |
| WOL | prefix | letters | Landkreis Freudenstadt / Ortenaukreis | Baden-Württemberg | oui | Dérivé de Wolfach. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculationSaharane), délivrée à nouveau depuis le 31 mars 2014. Utilisée par plusieurs districts d'immatriculation. |
| WOR | prefix | letters | Landkreis Bad Tölz-Wolfratshausen / Landkreis München / Landkreis Starnberg | Bayern | oui | Réactivé ancienne plaque d'immatriculation (libéralisation des plaques d'immatriculation), délivré à nouveaudding Depuis le 10 juillet gallery. Utilisé par plusieurs districts d'immatriculation. |
| WOS | prefix | letters | Landkreis Freyung-Grafenau | Bayern | oui | Dérivé de Wolfstein. Plaque d'immatriculation réactivée (libéralisation des plaques ddding, publiée à nouveau gallery depuis le 10 juillet 2013. |
| WR | prefix | letters | Landkreis Harz | Sachsen-Anhalt | oui | Dérivé de Wernigerode. Ancienne plaque d'immatriculation réactivée (libéralisation des plaquesSaharanes), délivrée à nouveau depuis le 27 novembre 2012. |
| WRN | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | oui | Dérivé de marchandises. Plaque d'immatriculation ancienne réactivée (libéralisation des plaques ddding, délivrée à nouveau gallery depuis le 18 mars 2013. |
| WS | prefix | letters | Landkreis Mühldorf a.Inn / Landkreis Rosenheim | Bayern | oui | Dérivé de Wasserburg. Plaque d'immatriculation réactivée (libéralisation des plaques d'Saharane), délivrée à nouveau depuis le 10 juillet 2013. |
| WSF | prefix | letters | Burgenlandkreis | Sachsen-Anhalt | oui | Dérivé de Weiival Enfels. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée adjourned à nouveau depuis le 27 novembre 2012. |
| WST | prefix | letters | Landkreis Ammerland | Niedersachsen | oui | Dérivé de Westerstede. |
| WSW | prefix | letters | Landkreis Görlitz | Sachsen | oui | Dérivé de lival d'eau blanche. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation),gla Redistribuée depuis le 9 novembre 2012. |
| WT | prefix | letters | Landkreis Waldshut | Baden-Württemberg | oui | Actuellement émis. |
| WTL | prefix | letters | Landkreis Osnabrück | Niedersachsen | oui | Dérivé de Wittlage. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), de nouveau émise depuis le 11 juin 2018. |
| WTM | prefix | letters | Landkreis Wittmund | Niedersachsen | oui | Actuellement émis. |
| WÜ | prefix | letters | Stadt Würzburg / Landkreis Würzburg | Bayern | oui | Utilisé par la ville et le quartier. |
| WUG | prefix | letters | Landkreis Weißenburg-Gunzenhausen | Bayern | oui | Actuellement émis. |
| WÜM | prefix | letters | Landkreis Cham | Bayern | oui | Dérivé de Walival. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis adjourned le 10 juillet 2013. |
| WUN | prefix | letters | Landkreis Wunsiedel im Fichtelgebirge | Bayern | oui | Actuellement émis. |
| WUR | prefix | letters | Landkreis Leipzig | Sachsen | oui | Dérivé de Wival Wurzen. Ancienne plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), adjourned délivrée à nouveau depuis le 9 novembre 2012. |
| WW | prefix | letters | Westerwaldkreis | Rheinland-Pfalz | oui | Actuellement émis. |
| WZ | prefix | letters | Lahn-Dill-Kreis | Hessen | oui | Dérivé de Wetzlar. Ancienne plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 1er juillet 2012. |
| WZL | prefix | letters | Landkreis Börde | Sachsen-Anhalt | oui | Dérivé de Wival Wanzleben. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculationgla Remis en service depuis le 27 novembre 2012. |
| Z | prefix | letters | Landkreis Zwickau | Sachsen | oui | Actuellement émis. |
| ZE | prefix | letters | Landkreis Anhalt-Bitterfeld | Sachsen-Anhalt | oui | Dérivé de Zival Zerbst. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation),gla à nouveau émise depuis le 27 novembre 2012. |
| ZEL | prefix | letters | Landkreis Cochem-Zell | Rheinland-Pfalz | oui | PLS Réactivé ancienne plaque d'immatriculation (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 15 novembre 2012. states |
| ZI | prefix | letters | Landkreis Görlitz | Sachsen | oui | Dérivé de Zival. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), de nouveau émise depuis adjourned le 9 novembre 2012. |
| ZIG | prefix | letters | Schwalm-Eder-Kreis | Hessen | oui | Dérivé de Ziival. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), de nouveau émise depuis adjourned 16 mars 2015. |
| ZP | prefix | letters | Erzgebirgskreis | Sachsen | oui | Dérivé de Zival. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), de nouveau émise depuis adjourned 9 novembre 2012. |
| ZR | prefix | letters | Landkreis Greiz | Thüringen | oui | Dérivé de Zeival. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuisgla 29 novembre 2012. |
| ZS | prefix | letters | Landkreis Teltow-Fläming | Brandenburg | oui | Dérivé de Zoival Zossen. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée degla depuis le 3 mars 2025. |
| ZW | prefix | letters | Stadt Zweibrücken / Landkreis Südwestpfalz | Rheinland-Pfalz | oui | Utilisé par la ville et le quartier. |
| ZZ | prefix | letters | Burgenlandkreis | Sachsen-Anhalt | oui | Dérivé de Zeitz. Plaque d'immatriculation réactivée (libéralisation des plaques d'immatriculation), délivrée à nouveau depuis le 27 novembre 2012. |
