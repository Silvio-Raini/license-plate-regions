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

- Inactifs : 52 codes en voie de retrait selon le KBA, ainsi qu'OVP, UER et WBG (fixés selon le KBA, mais non attribués ; de ce fait, OVP et UER sont eux aussi en voie de retrait dans les faits).
- 28 codes actifs sont par ailleurs en voie de retrait dans un ancien arrondissement (par ex. AM, C, L, HZ). Cela est indiqué dans `notes`.

## Modélisation

- Un objet par code. Lorsque plusieurs districts sont concernés, ils figurent dans `region_name`, séparés par « / » ; pour BK, deux Länder figurent également dans `parent_region`.
- Les suppressions passées, dans certains anciens arrondissements, d'un code encore actif aujourd'hui (hormis celles mentionnées par le KBA) ne sont pas enregistrées.

## Cas particuliers

- SNH : de nouveau actif depuis le 1er octobre 2026 (encore en voie de retrait dans la liste du KBA du 16 avril 2026).
- VIB : ajout de l'arrondissement de Mühldorf a.Inn (attribution attestée depuis le 2 janvier 2019, absent de la liste du KBA).
- MU (arrondissement de Munich, depuis le 19 janvier 2026) et MUC (ville de Munich) sont de nouveaux codes.
- BU, SPR, NRÜ : retour annoncé pour 2027 dans la région de Hanovre ; encore `is_active: false`.

## Exclus

- Plaques fédérales, plaques des Länder, plaques de police, militaires et diplomatiques (BD, BP, BW, BWL, BYL, BBL, HEL, LSA, LSN, MVL, NL, NRW, RPL, SAL, SH, THL, THW, X, Y, 0).
- ROH (Rotenburg in Hannover) : toutes les plaques ont été échangées en 1995.
- Plaques antérieures à 1956 et plaques de la RDA.
- « AG » : entrée vide dans une liste de Wikipédia, sans attestation.

## Lacunes

- La liste la plus récente du KBA (état au 5 décembre 2026) n'a pas pu être consultée dans son intégralité. C'est le texte de l'édition du 16 avril 2026 qui a été utilisé ; seule la section A a été comparée à la version du 5 décembre 2026 (identique).
- Les données relatives à la réintroduction et à la suppression, ainsi que les mentions « Dérivé du nom », proviennent uniquement de Wikipédia.

## Sources

# Sources DE (consultées le 30 décembre 2026)

## Officiel

- KBA, « Kfz-Kennzeichen und auslaufende Kennzeichen in Deutschland », état au 16 avril 2026 : https://www.kba.de/SharedDocs/Downloads/DE/Presse/kfz_kennzeichenliste_faltblatt.pdf?__blob=publicationFile&v=24
- KBA, vue d'ensemble de A à Z, état au 5 décembre 2026 (seule la section A a pu être consultée) : https://www.kba.de/DE/Service/Kennzeichen/kennzeichen_node.html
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
| A | prefix | letters | Ville d'Augsbourg / Arrondissement d'Augsbourg | Bavière | oui | Utilisé par la ville et l'arrondissement. |
| AA | prefix | letters | Ostalbkreis | Bade-Wurtemberg | oui | Dérivé du nom Aalen. |
| AB | prefix | letters | Ville d'Aschaffenburg / Arrondissement d'Aschaffenburg | Bavière | oui | Utilisé par la ville et l'arrondissement. |
| ABG | prefix | letters | Arrondissement d'Altenburger Land | Thuringe | oui | Actuellement attribué. |
| ABI | prefix | letters | Arrondissement d'Anhalt-Bitterfeld | Saxe-Anhalt | oui | Actuellement attribué. |
| AC | prefix | letters | Région urbaine d'Aix-la-Chapelle | Rhénanie-du-Nord-Westphalie | oui | Actuellement attribué. |
| AE | prefix | letters | Vogtlandkreis | Saxe | oui | Dérivé du nom Auerbach. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 9 novembre 2012. |
| AH | prefix | letters | Arrondissement de Borken | Rhénanie-du-Nord-Westphalie | oui | Dérivé du nom Ahaus. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 1er février 2013. |
| AIB | prefix | letters | Arrondissement de Munich / Arrondissement de Rosenheim | Bavière | oui | Dérivé du nom Bad Aibling. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10 juillet 2013. Utilisé par plusieurs districts d'immatriculation. |
| AIC | prefix | letters | Arrondissement d'Aichach-Friedberg | Bavière | oui | Actuellement attribué. |
| AK | prefix | letters | Arrondissement d'Altenkirchen (Westerwald) | Rhénanie-Palatinat | oui | Actuellement attribué. |
| AL | prefix | letters | Arrondissement d'Altena | Rhénanie-du-Nord-Westphalie | non | En voie de retrait (n'est plus attribué depuis le 1er janvier 1969) ; gestion : autorité d'immatriculation Märkischer Kreis. |
| ALF | prefix | letters | Arrondissement de Hildesheim | Basse-Saxe | oui | Dérivé du nom Alfeld. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 15 novembre 2012. |
| ALS | prefix | letters | Arrondissement d'Alsfeld | Hesse | non | En voie de retrait (n'est plus attribué depuis le 12 février 1979) ; gestion : autorité d'immatriculation Vogelsbergkreis. |
| ALZ | prefix | letters | Arrondissement d'Aschaffenburg | Bavière | oui | Dérivé du nom Alzenau. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 11 juillet 2013. |
| AM | prefix | letters | Ville d'Amberg | Bavière | oui | En voie de retrait pour l'ancien arrondissement (gestion : autorité d'immatriculation Amberg-Sulzbach). |
| AN | prefix | letters | Ville d'Ansbach / Arrondissement d'Ansbach | Bavière | oui | Utilisé par la ville et l'arrondissement. |
| ANA | prefix | letters | Erzgebirgskreis | Saxe | oui | Dérivé du nom Annaberg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 9 novembre 2012. |
| ANG | prefix | letters | Arrondissement d'Uckermark | Brandebourg | oui | Dérivé du nom Angermünde. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 3 avril 2014. |
| ANK | prefix | letters | Arrondissement de Vorpommern-Greifswald sans la ville de Greifswald | Mecklembourg-Poméranie-Occidentale | oui | Dérivé du nom Anklam. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 14 mars 2013. |
| AÖ | prefix | letters | Arrondissement d'Altötting | Bavière | oui | Actuellement attribué. |
| AP | prefix | letters | Arrondissement de Weimarer Land | Thuringe | oui | Dérivé du nom Apolda. |
| APD | prefix | letters | Arrondissement de Weimarer Land | Thuringe | oui | Dérivé du nom Apolda. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 29 novembre 2012. |
| AR | prefix | letters | Arrondissement d'Arnsberg | Rhénanie-du-Nord-Westphalie | non | En voie de retrait (n'est plus attribué depuis le 1er janvier 1975) ; gestion : autorité d'immatriculation Hochsauerlandkreis. |
| ARN | prefix | letters | Ilm-Kreis | Thuringe | oui | Dérivé du nom Arnstadt. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 29 novembre 2012. |
| ART | prefix | letters | Kyffhäuserkreis | Thuringe | oui | Dérivé du nom Artern. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 29 novembre 2012. |
| AS | prefix | letters | Arrondissement d'Amberg-Sulzbach | Bavière | oui | Actuellement attribué. |
| ASD | prefix | letters | Arrondissement d'Aschendorf-Hümmling | Basse-Saxe | non | En voie de retrait (n'est plus attribué depuis le 5 avril 1978) ; gestion : autorité d'immatriculation Emsland. |
| ASL | prefix | letters | Salzlandkreis | Saxe-Anhalt | oui | Dérivé du nom Aschersleben. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27 novembre 2012. |
| ASZ | prefix | letters | Erzgebirgskreis | Saxe | oui | Dérivé du nom Aue, Schwarzenberg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 9 novembre 2012. |
| AT | prefix | letters | Arrondissement de Mecklenburgische Seenplatte sans la ville de Neubrandenburg | Mecklembourg-Poméranie-Occidentale | oui | Dérivé du nom Altentreptow. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 18 mars 2013. |
| AU | prefix | letters | Erzgebirgskreis | Saxe | oui | Dérivé du nom Aue. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 9 novembre 2012. |
| AUR | prefix | letters | Arrondissement d'Aurich | Basse-Saxe | oui | Actuellement attribué. |
| AW | prefix | letters | Arrondissement d'Ahrweiler | Rhénanie-Palatinat | oui | Actuellement attribué. |
| AZ | prefix | letters | Arrondissement d'Alzey-Worms | Rhénanie-Palatinat | oui | Actuellement attribué. |
| AZE | prefix | letters | Arrondissement d'Anhalt-Bitterfeld | Saxe-Anhalt | oui | Dérivé du nom Anhalt-Zerbst. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27 novembre 2012. |
| B | prefix | letters | Berlin | Berlin | oui | Actuellement attribué. |
| BA | prefix | letters | Ville de Bamberg / Arrondissement de Bamberg | Bavière | oui | Utilisé par la ville et l'arrondissement. |
| BAD | prefix | letters | Ville de Baden-Baden | Bade-Wurtemberg | oui | Actuellement attribué. |
| BAR | prefix | letters | Arrondissement de Barnim | Brandebourg | oui | Actuellement attribué. |
| BB | prefix | letters | Arrondissement de Böblingen | Bade-Wurtemberg | oui | Actuellement attribué. |
| BBG | prefix | letters | Salzlandkreis | Saxe-Anhalt | oui | Dérivé du nom Bernburg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27 novembre 2012. |
| BC | prefix | letters | Arrondissement de Biberach | Bade-Wurtemberg | oui | Actuellement attribué. |
| BCH | prefix | letters | Neckar-Odenwald-Kreis | Bade-Wurtemberg | oui | Dérivé du nom Buchen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 25 février 2013. |
| BE | prefix | letters | Arrondissement de Warendorf | Rhénanie-du-Nord-Westphalie | oui | Dérivé du nom Beckum. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 22 avril 2014. |
| BED | prefix | letters | Arrondissement de Mittelsachsen | Saxe | oui | Dérivé du nom Brand-Erbisdorf. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 9 novembre 2012. |
| BEI | prefix | letters | Arrondissement de Beilngries | Bavière | non | En voie de retrait (n'est plus attribué depuis le 4 août 1974) ; gestion : autorité d'immatriculation Eichstätt. |
| BEL | prefix | letters | Arrondissement de Potsdam-Mittelmark | Brandebourg | oui | Dérivé du nom Bad Belzig. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 5 novembre 2025. |
| BER | prefix | letters | Arrondissement de Barnim | Brandebourg | oui | Dérivé du nom Bernau. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 19 mars 2013. |
| BF | prefix | letters | Arrondissement de Steinfurt | Rhénanie-du-Nord-Westphalie | oui | Dérivé du nom Burgsteinfurt. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 3 juillet 2013. |
| BGD | prefix | letters | Arrondissement de Berchtesgadener Land | Bavière | oui | Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 15 septembre 2016. |
| BGL | prefix | letters | Arrondissement de Berchtesgadener Land | Bavière | oui | Actuellement attribué. |
| BH | prefix | letters | Ortenaukreis / Arrondissement de Rastatt | Bade-Wurtemberg | oui | Dérivé du nom Bühl. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 9 décembre 2013. Utilisé par plusieurs districts d'immatriculation. |
| BI | prefix | letters | Ville de Bielefeld | Rhénanie-du-Nord-Westphalie | oui | Actuellement attribué. |
| BID | prefix | letters | Arrondissement de Marburg-Biedenkopf | Hesse | oui | Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 2 janvier 2013. |
| BIN | prefix | letters | Arrondissement de Mainz-Bingen | Rhénanie-Palatinat | oui | Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 15 novembre 2012. |
| BIR | prefix | letters | Arrondissement de Birkenfeld | Rhénanie-Palatinat | oui | Actuellement attribué. |
| BIT | prefix | letters | Eifelkreis Bitburg-Prüm | Rhénanie-Palatinat | oui | Actuellement attribué. |
| BIW | prefix | letters | Arrondissement de Bautzen | Saxe | oui | Dérivé du nom Bischofswerda. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 9 novembre 2012. |
| BK | prefix | letters | Rems-Murr-Kreis / Arrondissement de Schwäbisch Hall / Arrondissement de Börde | Bade-Wurtemberg / Saxe-Anhalt | oui | Code de l'arrondissement de Börde depuis le 1er octobre 2007 ; en tant qu'ancien code d'immatriculation de Backnang, de retour dans le Rems-Murr-Kreis depuis le 2 décembre 2013 et également dans l'arrondissement de Schwäbisch Hall depuis le 1er septembre 2018. |
| BKS | prefix | letters | Arrondissement de Bernkastel-Wittlich | Rhénanie-Palatinat | oui | Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 26 novembre 2012. |
| BL | prefix | letters | Zollernalbkreis | Bade-Wurtemberg | oui | Dérivé du nom Balingen. |
| BLB | prefix | letters | Arrondissement de Siegen-Wittgenstein | Rhénanie-du-Nord-Westphalie | oui | Dérivé du nom Bad Berleburg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 13 novembre 2012. |
| BLK | prefix | letters | Burgenlandkreis | Saxe-Anhalt | oui | Actuellement attribué. |
| BM | prefix | letters | Rhein-Erft-Kreis | Rhénanie-du-Nord-Westphalie | oui | Dérivé du nom Bergheim. |
| BN | prefix | letters | Ville de Bonn | Rhénanie-du-Nord-Westphalie | oui | Actuellement attribué. |
| BNA | prefix | letters | Arrondissement de Leipzig | Saxe | oui | Dérivé du nom Borna. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 9 novembre 2012. |
| BO | prefix | letters | Ville de Bochum | Rhénanie-du-Nord-Westphalie | oui | Actuellement attribué. |
| BÖ | prefix | letters | Arrondissement de Börde | Saxe-Anhalt | oui | Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27 novembre 2012. |
| BOG | prefix | letters | Arrondissement de Straubing-Bogen | Bavière | oui | Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 2 juillet 2018. |
| BOH | prefix | letters | Arrondissement de Borken | Rhénanie-du-Nord-Westphalie | oui | Dérivé du nom Bocholt. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 1er février 2013. |
| BOR | prefix | letters | Arrondissement de Borken | Rhénanie-du-Nord-Westphalie | oui | Actuellement attribué. |
| BOT | prefix | letters | Ville de Bottrop | Rhénanie-du-Nord-Westphalie | oui | Actuellement attribué. |
| BR | prefix | letters | Arrondissement de Karlsruhe | Bade-Wurtemberg | oui | Dérivé du nom Bruchsal. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 3 février 2025. |
| BRA | prefix | letters | Arrondissement de Wesermarsch | Basse-Saxe | oui | Dérivé du nom Brake. |
| BRB | prefix | letters | Ville de Brandenburg an der Havel | Brandebourg | oui | En voie de retrait pour l'ancien arrondissement (gestion : autorité d'immatriculation Potsdam-Mittelmark). |
| BRG | prefix | letters | Arrondissement de Jerichower Land | Saxe-Anhalt | oui | Dérivé du nom Burg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27 novembre 2012. |
| BRI | prefix | letters | Arrondissement de Brilon | Rhénanie-du-Nord-Westphalie | non | En voie de retrait (n'est plus attribué depuis le 1er janvier 1975) ; gestion : autorité d'immatriculation Hochsauerlandkreis. |
| BRK | prefix | letters | Arrondissement de Bad Kissingen | Bavière | oui | Dérivé du nom Bad Brückenau. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10 juillet 2013. |
| BRL | prefix | letters | Arrondissement de Goslar | Basse-Saxe | oui | Dérivé du nom Braunlage. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 15 novembre 2012. |
| BRV | prefix | letters | Arrondissement de Rotenburg (Wümme) | Basse-Saxe | oui | Dérivé du nom Bremervörde. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 15 novembre 2012. |
| BS | prefix | letters | Ville de Brunswick | Basse-Saxe | oui | Actuellement attribué. |
| BSB | prefix | letters | Arrondissement d'Osnabrück | Basse-Saxe | oui | Dérivé du nom Bersenbrück. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 11 juin 2018. |
| BSK | prefix | letters | Arrondissement d'Oder-Spree | Brandebourg | oui | Dérivé du nom Beeskow. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 1er septembre 2017. |
| BT | prefix | letters | Ville de Bayreuth / Arrondissement de Bayreuth | Bavière | oui | Utilisé par la ville et l'arrondissement. |
| BTF | prefix | letters | Arrondissement d'Anhalt-Bitterfeld | Saxe-Anhalt | oui | Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27 novembre 2012. |
| BU | prefix | letters | Arrondissement de Burgdorf | Basse-Saxe | non | En voie de retrait (n'est plus attribué depuis le 1er mars 1974) ; gestion : autorité d'immatriculation de la région de Hanovre. Réintroduction annoncée dans la région de Hanovre (prévue pour 2027), pas encore attribué. |
| BÜD | prefix | letters | Wetteraukreis | Hesse | oui | Dérivé du nom Büdingen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 2 janvier 2013. |
| BUL | prefix | letters | Arrondissement d'Amberg-Sulzbach / Arrondissement de Schwandorf | Bavière | oui | Dérivé du nom Burglengenfeld. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10 juillet 2013. Utilisé par plusieurs districts d'immatriculation. |
| BÜR | prefix | letters | Arrondissement de Paderborn | Rhénanie-du-Nord-Westphalie | oui | Dérivé du nom Büren. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 24 novembre 2014. |
| BÜS | prefix | letters | Commune de Büsingen am Hochrhein | Bade-Wurtemberg | oui | Uniquement la commune de Büsingen am Hochrhein (exclave allemande en Suisse). |
| BÜZ | prefix | letters | Arrondissement de Rostock | Mecklembourg-Poméranie-Occidentale | oui | Dérivé du nom Bützow. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 18 mars 2013. |
| BZ | prefix | letters | Arrondissement de Bautzen | Saxe | oui | Actuellement attribué. |
| BZA | prefix | letters | Arrondissement de Bergzabern | Rhénanie-Palatinat | non | En voie de retrait (n'est plus attribué depuis le 7 juin 1969) ; gestion : autorité d'immatriculation Südliche Weinstraße. |
| C | prefix | letters | Ville de Chemnitz | Saxe | oui | En voie de retrait pour l'ancien arrondissement (gestion : autorité d'immatriculation Zwickau). |
| CA | prefix | letters | Arrondissement d'Oberspreewald-Lausitz | Brandebourg | oui | Dérivé du nom Calau. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 15 mars 2013. |
| CAS | prefix | letters | Arrondissement de Recklinghausen | Rhénanie-du-Nord-Westphalie | oui | Dérivé du nom Castrop. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 13 novembre 2012. |
| CB | prefix | letters | Ville de Cottbus | Brandebourg | oui | En voie de retrait pour l'ancien arrondissement (gestion : autorité d'immatriculation Spree-Neiße). |
| CE | prefix | letters | Arrondissement de Celle | Basse-Saxe | oui | Actuellement attribué. |
| CHA | prefix | letters | Arrondissement de Cham | Bavière | oui | Actuellement attribué. |
| CLP | prefix | letters | Arrondissement de Cloppenburg | Basse-Saxe | oui | Actuellement attribué. |
| CLZ | prefix | letters | Arrondissement de Goslar | Basse-Saxe | oui | Dérivé du nom Clausthal-Zellerfeld. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 15 novembre 2012. |
| CO | prefix | letters | Ville de Coburg / Arrondissement de Coburg | Bavière | oui | Utilisé par la ville et l'arrondissement. Attribué par le Zweckverband Zulassungsstelle Coburg. |
| COC | prefix | letters | Arrondissement de Cochem-Zell | Rhénanie-Palatinat | oui | Actuellement attribué. |
| COE | prefix | letters | Arrondissement de Coesfeld | Rhénanie-du-Nord-Westphalie | oui | Actuellement attribué. |
| CR | prefix | letters | Arrondissement de Schwäbisch Hall | Bade-Wurtemberg | oui | Dérivé du nom Crailsheim. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 28 mars 2014. |
| CUX | prefix | letters | Arrondissement de Cuxhaven | Basse-Saxe | oui | Actuellement attribué. |
| CW | prefix | letters | Arrondissement de Calw | Bade-Wurtemberg | oui | Actuellement attribué. |
| D | prefix | letters | Ville de Düsseldorf | Rhénanie-du-Nord-Westphalie | oui | Actuellement attribué. |
| DA | prefix | letters | Ville de Darmstadt / Arrondissement de Darmstadt-Dieburg | Hesse | oui | Utilisé par la ville et l'arrondissement. |
| DAH | prefix | letters | Arrondissement de Dachau | Bavière | oui | Actuellement attribué. |
| DAN | prefix | letters | Arrondissement de Lüchow-Dannenberg | Basse-Saxe | oui | Actuellement attribué. |
| DAU | prefix | letters | Arrondissement de Vulkaneifel | Rhénanie-Palatinat | oui | Dérivé du nom Daun. |
| DBR | prefix | letters | Arrondissement de Rostock | Mecklembourg-Poméranie-Occidentale | oui | Dérivé du nom Doberan. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 18 mars 2013. |
| DD | prefix | letters | Ville de Dresde | Saxe | oui | Également utilisé par la police de Saxe. |
| DE | prefix | letters | Ville de Dessau-Roßlau | Saxe-Anhalt | oui | Actuellement attribué. |
| DEG | prefix | letters | Arrondissement de Deggendorf | Bavière | oui | Actuellement attribué. |
| DEL | prefix | letters | Ville de Delmenhorst | Basse-Saxe | oui | Actuellement attribué. |
| DGF | prefix | letters | Arrondissement de Dingolfing-Landau | Bavière | oui | Actuellement attribué. |
| DH | prefix | letters | Arrondissement de Diepholz | Basse-Saxe | oui | Actuellement attribué. |
| DI | prefix | letters | Arrondissement de Darmstadt-Dieburg | Hesse | oui | Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 2 janvier 2013. |
| DIL | prefix | letters | Lahn-Dill-Kreis | Hesse | oui | Dérivé du nom Dillenburg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 2 mai 2014. |
| DIN | prefix | letters | Arrondissement de Wesel | Rhénanie-du-Nord-Westphalie | oui | Dérivé du nom Dinslaken. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 3 décembre 2012. |
| DIZ | prefix | letters | Rhein-Lahn-Kreis | Rhénanie-Palatinat | oui | Dérivé du nom Diez. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 8 juillet 2013. |
| DKB | prefix | letters | Arrondissement d'Ansbach | Bavière | oui | Dérivé du nom Dinkelsbühl. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10 juillet 2013. |
| DL | prefix | letters | Arrondissement de Mittelsachsen | Saxe | oui | Dérivé du nom Döbeln. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 9 novembre 2012. |
| DLG | prefix | letters | Arrondissement de Dillingen an der Donau | Bavière | oui | Actuellement attribué. |
| DM | prefix | letters | Arrondissement de Mecklenburgische Seenplatte sans la ville de Neubrandenburg | Mecklembourg-Poméranie-Occidentale | oui | Dérivé du nom Demmin. Peut être choisi depuis le 22 juillet 2013 dans le cadre de la libéralisation des plaques d'immatriculation. |
| DN | prefix | letters | Arrondissement de Düren | Rhénanie-du-Nord-Westphalie | oui | Actuellement attribué. |
| DO | prefix | letters | Ville de Dortmund | Rhénanie-du-Nord-Westphalie | oui | Actuellement attribué. |
| DON | prefix | letters | Arrondissement de Donau-Ries | Bavière | oui | Dérivé du nom Donauwörth. |
| DS | prefix | letters | Schwarzwald-Baar-Kreis | Bade-Wurtemberg | oui | Dérivé du nom Donaueschingen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 16 septembre 2024. |
| DT | prefix | letters | Arrondissement de Lippe | Rhénanie-du-Nord-Westphalie | oui | Dérivé du nom Detmold. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 25 avril 2026. |
| DU | prefix | letters | Ville de Duisburg | Rhénanie-du-Nord-Westphalie | oui | Actuellement attribué. |
| DUD | prefix | letters | Arrondissement de Göttingen sans la ville de Göttingen | Basse-Saxe | oui | Dérivé du nom Duderstadt. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 15 novembre 2012. |
| DÜW | prefix | letters | Arrondissement de Bad Dürkheim | Rhénanie-Palatinat | oui | Actuellement attribué. |
| DW | prefix | letters | Arrondissement de Sächsische Schweiz-Osterzgebirge | Saxe | oui | Dérivé du nom Dippoldiswalde. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 12 novembre 2012. |
| DZ | prefix | letters | Arrondissement de Nordsachsen | Saxe | oui | Dérivé du nom Delitzsch. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 9 novembre 2012. |
| E | prefix | letters | Ville d'Essen | Rhénanie-du-Nord-Westphalie | oui | Actuellement attribué. |
| EA | prefix | letters | Wartburgkreis | Thuringe | oui | Dérivé du nom Eisenach. Peut être choisi depuis le 1er juillet 2021 dans le cadre de la libéralisation des plaques d'immatriculation. |
| EB | prefix | letters | Arrondissement de Nordsachsen | Saxe | oui | Dérivé du nom Eilenburg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 9 novembre 2012. |
| EBE | prefix | letters | Arrondissement d'Ebersberg | Bavière | oui | Actuellement attribué. |
| EBN | prefix | letters | Arrondissement de Haßberge | Bavière | oui | Dérivé du nom Ebern. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 1er avril 2014. |
| EBS | prefix | letters | Arrondissement de Bayreuth / Arrondissement de Forchheim / Arrondissement de Kulmbach | Bavière | oui | Dérivé du nom Ebermannstadt. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10 juillet 2013. Utilisé par plusieurs districts d'immatriculation. |
| ECK | prefix | letters | Arrondissement de Rendsburg-Eckernförde | Schleswig-Holstein | oui | Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 15 novembre 2012. |
| ED | prefix | letters | Arrondissement d'Erding | Bavière | oui | Actuellement attribué. |
| EE | prefix | letters | Arrondissement d'Elbe-Elster | Brandebourg | oui | Actuellement attribué. |
| EF | prefix | letters | Ville d'Erfurt | Thuringe | oui | En voie de retrait pour l'ancien arrondissement (gestion : autorité d'immatriculation Sömmerda). |
| EG | prefix | letters | Arrondissement de Rottal-Inn | Bavière | oui | Dérivé du nom Eggenfelden. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10 juillet 2013. |
| EH | prefix | letters | Arrondissement d'Oder-Spree | Brandebourg | oui | Dérivé du nom Eisenhüttenstadt. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 1er septembre 2017. |
| EHI | prefix | letters | Arrondissement d'Ehingen | Bade-Wurtemberg | non | En voie de retrait (n'est plus attribué depuis le 1er janvier 1973) ; gestion : autorité d'immatriculation Alb-Donau-Kreis. |
| EI | prefix | letters | Arrondissement d'Eichstätt | Bavière | oui | Actuellement attribué. |
| EIC | prefix | letters | Arrondissement d'Eichsfeld | Thuringe | oui | Actuellement attribué. |
| EIH | prefix | letters | Ville d'Eichstätt / Arrondissement d'Eichstätt | Bavière | non | En voie de retrait (n'est plus attribué depuis le 12 février 1979) ; gestion : autorité d'immatriculation Eichstätt. |
| EIL | prefix | letters | Arrondissement de Mansfeld-Südharz | Saxe-Anhalt | oui | Dérivé du nom Eisleben. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27 novembre 2012. |
| EIN | prefix | letters | Arrondissement de Northeim | Basse-Saxe | oui | Dérivé du nom Einbeck. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 15 novembre 2012. |
| EIS | prefix | letters | Saale-Holzland-Kreis | Thuringe | oui | Dérivé du nom Eisenberg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 29 novembre 2012. |
| EL | prefix | letters | Arrondissement d'Emsland | Basse-Saxe | oui | Actuellement attribué. |
| EM | prefix | letters | Arrondissement d'Emmendingen | Bade-Wurtemberg | oui | Actuellement attribué. |
| EMD | prefix | letters | Ville d'Emden | Basse-Saxe | oui | Actuellement attribué. |
| EMS | prefix | letters | Rhein-Lahn-Kreis | Rhénanie-Palatinat | oui | Dérivé du nom Bad Ems. |
| EN | prefix | letters | Ennepe-Ruhr-Kreis | Rhénanie-du-Nord-Westphalie | oui | Actuellement attribué. |
| ER | prefix | letters | Ville d'Erlangen | Bavière | oui | En voie de retrait pour l'ancien arrondissement (gestion : autorité d'immatriculation Erlangen-Höchstadt). |
| ERB | prefix | letters | Odenwaldkreis | Hesse | oui | Dérivé du nom Erbach. |
| ERH | prefix | letters | Arrondissement d'Erlangen-Höchstadt | Bavière | oui | Actuellement attribué. |
| ERK | prefix | letters | Arrondissement de Heinsberg | Rhénanie-du-Nord-Westphalie | oui | Dérivé du nom Erkelenz. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 2 septembre 2013. |
| ERZ | prefix | letters | Erzgebirgskreis | Saxe | oui | Dérivé du nom Erzgebirge. |
| ES | prefix | letters | Arrondissement d'Esslingen | Bade-Wurtemberg | oui | Actuellement attribué. |
| ESA | prefix | letters | Arrondissement d'Eisenach | Thuringe | non | En voie de retrait (n'est plus attribué depuis le 1er février 1995) ; gestion : autorité d'immatriculation Wartburgkreis. |
| ESB | prefix | letters | Arrondissement d'Amberg-Sulzbach / Arrondissement de Bayreuth / Arrondissement de Neustadt an der Waldnaab / Arrondissement de Nürnberger Land | Bavière | oui | Dérivé du nom Eschenbach. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10 juillet 2013. Utilisé par plusieurs districts d'immatriculation. |
| ESW | prefix | letters | Werra-Meißner-Kreis | Hesse | oui | Dérivé du nom Eschwege. |
| EU | prefix | letters | Arrondissement d'Euskirchen | Rhénanie-du-Nord-Westphalie | oui | Actuellement attribué. |
| EUT | prefix | letters | Arrondissement d'Eutin | Schleswig-Holstein | non | En voie de retrait (n'est plus attribué depuis le 26 avril 1970) ; gestion : autorité d'immatriculation Ostholstein. |
| EW | prefix | letters | Arrondissement de Barnim | Brandebourg | oui | Dérivé du nom Eberswalde. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 19 mars 2013. |
| F | prefix | letters | Ville de Francfort-sur-le-Main | Hesse | oui | Actuellement attribué. |
| FAL | prefix | letters | Arrondissement de Fallingbostel / Arrondissement de Soltau-Fallingbostel | Basse-Saxe | non | En voie de retrait (n'est plus attribué depuis le 15 janvier 1981) ; gestion : autorité d'immatriculation Heidekreis. |
| FB | prefix | letters | Wetteraukreis | Hesse | oui | Dérivé du nom Friedberg. |
| FD | prefix | letters | Arrondissement de Fulda | Hesse | oui | Actuellement attribué. |
| FDB | prefix | letters | Arrondissement d'Aichach-Friedberg | Bavière | oui | Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 11 juillet 2013. |
| FDS | prefix | letters | Arrondissement de Freudenstadt | Bade-Wurtemberg | oui | Actuellement attribué. |
| FEU | prefix | letters | Arrondissement d'Ansbach | Bavière | oui | Dérivé du nom Feuchtwangen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10 juillet 2013. |
| FF | prefix | letters | Ville de Francfort-sur-l'Oder | Brandebourg | oui | Actuellement attribué. |
| FFB | prefix | letters | Arrondissement de Fürstenfeldbruck | Bavière | oui | Actuellement attribué. |
| FG | prefix | letters | Arrondissement de Mittelsachsen | Saxe | oui | Dérivé du nom Freiberg. |
| FH | prefix | letters | Main-Taunus-Kreis | Hesse | non | En voie de retrait (n'est plus attribué depuis le 15 janvier 1980) ; gestion : autorité d'immatriculation Main-Taunus-Kreis. |
| FI | prefix | letters | Arrondissement d'Elbe-Elster | Brandebourg | oui | Dérivé du nom Finsterwalde. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 2 avril 2013. |
| FKB | prefix | letters | Arrondissement de Waldeck-Frankenberg | Hesse | oui | Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 4 novembre 2013. |
| FL | prefix | letters | Ville de Flensburg | Schleswig-Holstein | oui | Actuellement attribué. |
| FLÖ | prefix | letters | Arrondissement de Mittelsachsen | Saxe | oui | Dérivé du nom Flöha. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 9 novembre 2012. |
| FN | prefix | letters | Bodenseekreis | Bade-Wurtemberg | oui | Dérivé du nom Friedrichshafen. |
| FO | prefix | letters | Arrondissement de Forchheim | Bavière | oui | Actuellement attribué. |
| FOR | prefix | letters | Arrondissement de Spree-Neiße | Brandebourg | oui | Dérivé du nom Forst. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 19 mars 2013. |
| FR | prefix | letters | Ville de Fribourg-en-Brisgau / Arrondissement de Breisgau-Hochschwarzwald | Bade-Wurtemberg | oui | Utilisé par la ville et l'arrondissement. |
| FRG | prefix | letters | Arrondissement de Freyung-Grafenau | Bavière | oui | Actuellement attribué. |
| FRI | prefix | letters | Arrondissement de Friesland | Basse-Saxe | oui | Actuellement attribué. |
| FRW | prefix | letters | Arrondissement de Märkisch-Oderland | Brandebourg | oui | Dérivé du nom Bad Freienwalde. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 18 mars 2013. |
| FS | prefix | letters | Arrondissement de Freising | Bavière | oui | Actuellement attribué. |
| FT | prefix | letters | Ville de Frankenthal (Pfalz) | Rhénanie-Palatinat | oui | En voie de retrait pour l'ancien arrondissement (gestion : autorités d'immatriculation Bad Dürkheim et Rhein-Pfalz-Kreis). |
| FTL | prefix | letters | Arrondissement de Sächsische Schweiz-Osterzgebirge | Saxe | oui | Dérivé du nom Freital. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 12 novembre 2012. |
| FÜ | prefix | letters | Ville de Fürth / Arrondissement de Fürth | Bavière | oui | Utilisé par la ville et l'arrondissement. |
| FÜS | prefix | letters | Arrondissement d'Ostallgäu | Bavière | oui | Dérivé du nom Füssen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10 juillet 2013. |
| FW | prefix | letters | Arrondissement d'Oder-Spree | Brandebourg | oui | Dérivé du nom Fürstenwalde. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 1er septembre 2017. |
| FZ | prefix | letters | Schwalm-Eder-Kreis | Hesse | oui | Dérivé du nom Fritzlar. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 16 mars 2015. |
| G | prefix | letters | Ville de Gera | Thuringe | oui | En voie de retrait pour l'ancien arrondissement (gestion : autorité d'immatriculation Greiz). |
| GA | prefix | letters | Altmarkkreis Salzwedel | Saxe-Anhalt | oui | Dérivé du nom Gardelegen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27 novembre 2012. |
| GAN | prefix | letters | Arrondissement de Northeim | Basse-Saxe | oui | Dérivé du nom Gandersheim. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 15 novembre 2012. |
| GAP | prefix | letters | Arrondissement de Garmisch-Partenkirchen | Bavière | oui | Actuellement attribué. |
| GC | prefix | letters | Arrondissement de Zwickau | Saxe | oui | Dérivé du nom Glauchau. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 9 novembre 2012. |
| GD | prefix | letters | Ostalbkreis | Bade-Wurtemberg | oui | Dérivé du nom Gmünd. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 25 février 2013. |
| GDB | prefix | letters | Arrondissement de Nordwestmecklenburg sans la ville de Wismar | Mecklembourg-Poméranie-Occidentale | oui | Dérivé du nom Gadebusch. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 2 avril 2013. |
| GE | prefix | letters | Ville de Gelsenkirchen | Rhénanie-du-Nord-Westphalie | oui | Actuellement attribué. |
| GEL | prefix | letters | Arrondissement de Kleve | Rhénanie-du-Nord-Westphalie | oui | Dérivé du nom Geldern. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10 juin 2014. |
| GEM | prefix | letters | Arrondissement de Gemünden am Main | Bavière | non | En voie de retrait (n'est plus attribué depuis le 4 août 1974) ; gestion : autorité d'immatriculation Main-Spessart. |
| GEO | prefix | letters | Arrondissement de Haßberge / Arrondissement de Schweinfurt | Bavière | oui | Dérivé du nom Gerolzhofen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10 juillet 2013. Utilisé par plusieurs districts d'immatriculation. |
| GER | prefix | letters | Arrondissement de Germersheim | Rhénanie-Palatinat | oui | Actuellement attribué. |
| GF | prefix | letters | Arrondissement de Gifhorn | Basse-Saxe | oui | Actuellement attribué. |
| GG | prefix | letters | Arrondissement de Groß-Gerau | Hesse | oui | Actuellement attribué. |
| GHA | prefix | letters | Arrondissement de Leipzig | Saxe | oui | Dérivé du nom Geithain. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 9 novembre 2012. |
| GHC | prefix | letters | Arrondissement de Wittenberg | Saxe-Anhalt | oui | Dérivé du nom Gräfenhainichen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27 novembre 2012. |
| GI | prefix | letters | Arrondissement de Gießen | Hesse | oui | Actuellement attribué. |
| GK | prefix | letters | Arrondissement de Heinsberg | Rhénanie-du-Nord-Westphalie | oui | Dérivé du nom Geilenkirchen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 2 septembre 2013. |
| GL | prefix | letters | Rheinisch-Bergischer Kreis | Rhénanie-du-Nord-Westphalie | oui | Dérivé du nom Gladbach. |
| GLA | prefix | letters | Arrondissement de Recklinghausen | Rhénanie-du-Nord-Westphalie | oui | Dérivé du nom Gladbeck. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 13 novembre 2012. |
| GM | prefix | letters | Oberbergischer Kreis | Rhénanie-du-Nord-Westphalie | oui | Dérivé du nom Gummersbach. |
| GMN | prefix | letters | Arrondissement de Vorpommern-Rügen sans la ville de Stralsund | Mecklembourg-Poméranie-Occidentale | oui | Dérivé du nom Grimmen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 15 mars 2013. |
| GN | prefix | letters | Main-Kinzig-Kreis | Hesse | oui | Dérivé du nom Gelnhausen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 2 janvier 2013. |
| GNT | prefix | letters | Arrondissement de Jerichower Land | Saxe-Anhalt | oui | Dérivé du nom Genthin. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27 novembre 2012. |
| GÖ | prefix | letters | Arrondissement de Göttingen | Basse-Saxe | oui | Valable pour la ville et l'arrondissement de Göttingen. |
| GOA | prefix | letters | Rhein-Hunsrück-Kreis | Rhénanie-Palatinat | oui | Dérivé du nom Sankt Goar. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 15 novembre 2012. |
| GOH | prefix | letters | Rhein-Lahn-Kreis | Rhénanie-Palatinat | oui | Dérivé du nom Sankt Goarshausen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 8 juillet 2013. |
| GP | prefix | letters | Arrondissement de Göppingen | Bade-Wurtemberg | oui | Actuellement attribué. |
| GR | prefix | letters | Arrondissement de Görlitz | Saxe | oui | Actuellement attribué. |
| GRA | prefix | letters | Arrondissement de Freyung-Grafenau | Bavière | oui | Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10 juillet 2013. |
| GRH | prefix | letters | Arrondissement de Meißen | Saxe | oui | Dérivé du nom Großenhain. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 9 novembre 2012. |
| GRI | prefix | letters | Arrondissement de Rottal-Inn | Bavière | oui | Dérivé du nom Griesbach. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10 juillet 2013. |
| GRM | prefix | letters | Arrondissement de Leipzig | Saxe | oui | Dérivé du nom Grimma. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 9 novembre 2012. |
| GRS | prefix | letters | Arrondissement de Gransee | Brandebourg | non | En voie de retrait (n'est plus attribué depuis le 1er janvier 1994) ; gestion : autorité d'immatriculation Oberhavel. |
| GRZ | prefix | letters | Arrondissement de Greiz | Thuringe | oui | Actuellement attribué. |
| GS | prefix | letters | Arrondissement de Goslar | Basse-Saxe | oui | Actuellement attribué. |
| GT | prefix | letters | Arrondissement de Gütersloh | Rhénanie-du-Nord-Westphalie | oui | Actuellement attribué. |
| GTH | prefix | letters | Arrondissement de Gotha | Thuringe | oui | Actuellement attribué. |
| GÜ | prefix | letters | Arrondissement de Rostock | Mecklembourg-Poméranie-Occidentale | oui | Dérivé du nom Güstrow. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 18 mars 2013. |
| GUB | prefix | letters | Arrondissement de Spree-Neiße | Brandebourg | oui | Dérivé du nom Guben. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 19 mars 2013. |
| GUN | prefix | letters | Arrondissement de Weißenburg-Gunzenhausen | Bavière | oui | Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10 juillet 2013. |
| GV | prefix | letters | Rhein-Kreis Neuss | Rhénanie-du-Nord-Westphalie | oui | Dérivé du nom Grevenbroich. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 19 août 2015. |
| GVM | prefix | letters | Arrondissement de Nordwestmecklenburg sans la ville de Wismar | Mecklembourg-Poméranie-Occidentale | oui | Dérivé du nom Grevesmühlen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 2 avril 2013. |
| GW | prefix | letters | Arrondissement de Vorpommern-Greifswald sans la ville de Greifswald | Mecklembourg-Poméranie-Occidentale | oui | Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 14 mars 2013. |
| GZ | prefix | letters | Arrondissement de Günzburg | Bavière | oui | Actuellement attribué. |
| H | prefix | letters | Région de Hanovre | Basse-Saxe | oui | Actuellement attribué. |
| HA | prefix | letters | Ville de Hagen | Rhénanie-du-Nord-Westphalie | oui | Actuellement attribué. |
| HAB | prefix | letters | Arrondissement de Bad Kissingen | Bavière | oui | Dérivé du nom Hammelburg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10 juillet 2013. |
| HAL | prefix | letters | Ville de Halle (Saale) | Saxe-Anhalt | oui | Actuellement attribué. |
| HAM | prefix | letters | Ville de Hamm | Rhénanie-du-Nord-Westphalie | oui | Actuellement attribué. |
| HAS | prefix | letters | Arrondissement de Haßberge | Bavière | oui | Dérivé du nom Haßfurt. |
| HB | prefix | letters | Ville de Brême / Ville de Bremerhaven | Brême | oui | Dérivé du nom Hansestadt Bremen. Utilisé par plusieurs districts d'immatriculation. Bremerhaven utilise sa propre plage de numéros. |
| HBN | prefix | letters | Arrondissement de Hildburghausen | Thuringe | oui | Actuellement attribué. |
| HBS | prefix | letters | Arrondissement de Harz | Saxe-Anhalt | oui | Dérivé du nom Halberstadt. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27 novembre 2012. |
| HC | prefix | letters | Arrondissement de Mittelsachsen | Saxe | oui | Dérivé du nom Hainichen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 9 novembre 2012. |
| HCH | prefix | letters | Arrondissement de Freudenstadt / Zollernalbkreis | Bade-Wurtemberg | oui | Dérivé du nom Hechingen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 25 février 2013. Utilisé par plusieurs districts d'immatriculation. |
| HD | prefix | letters | Ville de Heidelberg / Rhein-Neckar-Kreis | Bade-Wurtemberg | oui | Utilisé par la ville et l'arrondissement. |
| HDH | prefix | letters | Arrondissement de Heidenheim | Bade-Wurtemberg | oui | Actuellement attribué. |
| HDL | prefix | letters | Arrondissement de Börde | Saxe-Anhalt | oui | Dérivé du nom Haldensleben. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27 novembre 2012. |
| HE | prefix | letters | Arrondissement de Helmstedt | Basse-Saxe | oui | Actuellement attribué. |
| HEB | prefix | letters | Arrondissement de Nürnberger Land | Bavière | oui | Dérivé du nom Hersbruck. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 15 juillet 2013. |
| HEF | prefix | letters | Arrondissement de Hersfeld-Rotenburg | Hesse | oui | Actuellement attribué. |
| HEI | prefix | letters | Arrondissement de Dithmarschen | Schleswig-Holstein | oui | Dérivé du nom Heide. |
| HER | prefix | letters | Ville de Herne | Rhénanie-du-Nord-Westphalie | oui | Actuellement attribué. |
| HET | prefix | letters | Arrondissement de Mansfeld-Südharz | Saxe-Anhalt | oui | Dérivé du nom Hettstedt. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27 novembre 2012. |
| HF | prefix | letters | Arrondissement de Herford | Rhénanie-du-Nord-Westphalie | oui | Actuellement attribué. |
| HG | prefix | letters | Hochtaunuskreis | Hesse | oui | Dérivé du nom Bad Homburg. |
| HGN | prefix | letters | Arrondissement de Ludwigslust-Parchim | Mecklembourg-Poméranie-Occidentale | oui | Dérivé du nom Hagenow. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 1er août 2013. |
| HGW | prefix | letters | Ville de Greifswald | Mecklembourg-Poméranie-Occidentale | oui | Dérivé du nom Hansestadt Greifswald. |
| HH | prefix | letters | Ville libre et hanséatique de Hambourg | Hambourg | oui | Actuellement attribué. |
| HHM | prefix | letters | Burgenlandkreis | Saxe-Anhalt | oui | Dérivé du nom Hohenmölsen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27 novembre 2012. |
| HI | prefix | letters | Arrondissement de Hildesheim | Basse-Saxe | oui | Actuellement attribué. |
| HIG | prefix | letters | Arrondissement d'Eichsfeld | Thuringe | oui | Dérivé du nom Heiligenstadt. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 29 novembre 2012. |
| HIP | prefix | letters | Arrondissement de Roth | Bavière | oui | Dérivé du nom Hilpoltstein. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 11 juillet 2013. |
| HK | prefix | letters | Arrondissement de Heidekreis | Basse-Saxe | oui | Actuellement attribué. |
| HL | prefix | letters | Ville de Lübeck | Schleswig-Holstein | oui | Dérivé du nom Hansestadt Lübeck. |
| HM | prefix | letters | Arrondissement de Hameln-Pyrmont | Basse-Saxe | oui | Actuellement attribué. |
| HMÜ | prefix | letters | Arrondissement de Göttingen sans la ville de Göttingen | Basse-Saxe | oui | Dérivé du nom Hann. Münden. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 15 novembre 2012. |
| HN | prefix | letters | Ville de Heilbronn / Arrondissement de Heilbronn | Bade-Wurtemberg | oui | Utilisé par la ville et l'arrondissement. |
| HO | prefix | letters | Ville de Hof / Arrondissement de Hof | Bavière | oui | Utilisé par la ville et l'arrondissement. |
| HOG | prefix | letters | Arrondissement de Kassel | Hesse | oui | Dérivé du nom Hofgeismar. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 2 janvier 2013. |
| HOH | prefix | letters | Arrondissement de Haßberge | Bavière | oui | Dérivé du nom Hofheim. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 1er avril 2014. |
| HOL | prefix | letters | Arrondissement de Holzminden | Basse-Saxe | oui | Actuellement attribué. |
| HOM | prefix | letters | Saarpfalz-Kreis sans la ville de St. Ingbert | Sarre | oui | Dérivé du nom Homburg. |
| HOR | prefix | letters | Arrondissement de Freudenstadt | Bade-Wurtemberg | oui | Dérivé du nom Horb. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 2 décembre 2013. |
| HÖS | prefix | letters | Arrondissement d'Erlangen-Höchstadt | Bavière | oui | Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 2 février 2015. |
| HOT | prefix | letters | Arrondissement de Zwickau | Saxe | oui | Dérivé du nom Hohenstein. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 9 novembre 2012. |
| HP | prefix | letters | Arrondissement de Bergstraße | Hesse | oui | Dérivé du nom Heppenheim. |
| HR | prefix | letters | Schwalm-Eder-Kreis | Hesse | oui | Dérivé du nom Homberg. |
| HRO | prefix | letters | Ville de Rostock | Mecklembourg-Poméranie-Occidentale | oui | Dérivé du nom Hansestadt Rostock. |
| HS | prefix | letters | Arrondissement de Heinsberg | Rhénanie-du-Nord-Westphalie | oui | Actuellement attribué. |
| HSK | prefix | letters | Hochsauerlandkreis | Rhénanie-du-Nord-Westphalie | oui | Actuellement attribué. |
| HST | prefix | letters | Ville de Stralsund | Mecklembourg-Poméranie-Occidentale | oui | Dérivé du nom Hansestadt Stralsund. En voie de retrait pour l'ancien arrondissement (gestion : autorité d'immatriculation Vorpommern-Rügen). |
| HU | prefix | letters | Ville de Hanau / Main-Kinzig-Kreis | Hesse | oui | Utilisé par la ville et l'arrondissement. Hanau est une ville-arrondissement depuis le 1er janvier 2026. |
| HÜN | prefix | letters | Arrondissement de Hünfeld | Hesse | non | En voie de retrait (n'est plus attribué depuis le 1er août 1972) ; gestion : autorité d'immatriculation Fulda. |
| HUS | prefix | letters | Arrondissement de Husum | Schleswig-Holstein | non | En voie de retrait (n'est plus attribué depuis le 26 avril 1970) ; gestion : autorité d'immatriculation Nordfriesland. |
| HV | prefix | letters | Arrondissement de Stendal | Saxe-Anhalt | oui | Dérivé du nom Havelberg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27 novembre 2012. |
| HVL | prefix | letters | Arrondissement de Havelland | Brandebourg | oui | Actuellement attribué. |
| HW | prefix | letters | Arrondissement de Halle (Westfalen) | Rhénanie-du-Nord-Westphalie | non | En voie de retrait (n'est plus attribué depuis le 1er janvier 1973) ; gestion : autorité d'immatriculation Gütersloh. |
| HWI | prefix | letters | Ville de Wismar | Mecklembourg-Poméranie-Occidentale | oui | Dérivé du nom Hansestadt Wismar. |
| HX | prefix | letters | Arrondissement de Höxter | Rhénanie-du-Nord-Westphalie | oui | Actuellement attribué. |
| HY | prefix | letters | Arrondissement de Bautzen | Saxe | oui | Dérivé du nom Hoyerswerda. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 9 novembre 2012. |
| HZ | prefix | letters | Arrondissement de Harz | Saxe-Anhalt | oui | Par ailleurs en voie de retrait pour l'ancien arrondissement de Herzberg (gestion : Elbe-Elster). |
| IGB | prefix | letters | Ville de St. Ingbert | Sarre | oui | Actuellement attribué. |
| IK | prefix | letters | Ilm-Kreis | Thuringe | oui | Actuellement attribué. |
| IL | prefix | letters | Ilm-Kreis | Thuringe | oui | Dérivé du nom Ilmenau. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 29 novembre 2012. |
| ILL | prefix | letters | Arrondissement de Neu-Ulm | Bavière | oui | Dérivé du nom Illertissen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10 juillet 2013. |
| IN | prefix | letters | Ville d'Ingolstadt | Bavière | oui | En voie de retrait pour l'ancien arrondissement (gestion : autorité d'immatriculation Eichstätt). |
| IS | prefix | letters | Ville d'Iserlohn / Arrondissement d'Iserlohn | Rhénanie-du-Nord-Westphalie | non | En voie de retrait (n'est plus attribué depuis le 1er janvier 1975) ; gestion : autorité d'immatriculation Märkischer Kreis. |
| IZ | prefix | letters | Arrondissement de Steinburg | Schleswig-Holstein | oui | Dérivé du nom Itzehoe. |
| J | prefix | letters | Ville de Jena | Thuringe | oui | En voie de retrait pour l'ancien arrondissement (gestion : autorité d'immatriculation Saale-Holzland-Kreis). |
| JB | prefix | letters | Arrondissement de Teltow-Fläming | Brandebourg | oui | Dérivé du nom Jüterbog. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 3 mars 2025. |
| JE | prefix | letters | Arrondissement de Wittenberg | Saxe-Anhalt | oui | Dérivé du nom Jessen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27 novembre 2012. |
| JEV | prefix | letters | Arrondissement de Friesland (Jever) | Basse-Saxe | non | En voie de retrait (n'est plus attribué depuis le 5 avril 1978) ; gestion : autorité d'immatriculation Friesland. |
| JL | prefix | letters | Arrondissement de Jerichower Land | Saxe-Anhalt | oui | Actuellement attribué. |
| JÜL | prefix | letters | Arrondissement de Düren | Rhénanie-du-Nord-Westphalie | oui | Dérivé du nom Jülich. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 17 novembre 2012. |
| K | prefix | letters | Ville de Cologne | Rhénanie-du-Nord-Westphalie | oui | Actuellement attribué. |
| KA | prefix | letters | Ville de Karlsruhe / Arrondissement de Karlsruhe | Bade-Wurtemberg | oui | Utilisé par la ville et l'arrondissement. |
| KAR | prefix | letters | Arrondissement de Karlstadt / Arrondissement de Main-Spessart | Bavière | non | En voie de retrait (n'est plus attribué depuis le 12 février 1979) ; gestion : autorité d'immatriculation Main-Spessart. |
| KB | prefix | letters | Arrondissement de Waldeck-Frankenberg | Hesse | oui | Dérivé du nom Korbach. |
| KC | prefix | letters | Arrondissement de Kronach | Bavière | oui | Actuellement attribué. |
| KE | prefix | letters | Ville de Kempten (Allgäu) | Bavière | oui | En voie de retrait pour l'ancien arrondissement (gestion : autorité d'immatriculation Oberallgäu). |
| KEH | prefix | letters | Arrondissement de Kelheim | Bavière | oui | Actuellement attribué. |
| KEL | prefix | letters | Ortenaukreis | Bade-Wurtemberg | oui | Dérivé du nom Kehl. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 31 mars 2014. |
| KEM | prefix | letters | Arrondissement de Bayreuth / Arrondissement de Tirschenreuth | Bavière | oui | Dérivé du nom Kemnath. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10 juillet 2013. Utilisé par plusieurs districts d'immatriculation. |
| KF | prefix | letters | Ville de Kaufbeuren | Bavière | oui | En voie de retrait pour l'ancien arrondissement (gestion : autorité d'immatriculation Ostallgäu). |
| KG | prefix | letters | Arrondissement de Bad Kissingen | Bavière | oui | Actuellement attribué. |
| KH | prefix | letters | Arrondissement de Bad Kreuznach | Rhénanie-Palatinat | oui | Actuellement attribué. |
| KI | prefix | letters | Ville de Kiel | Schleswig-Holstein | oui | Actuellement attribué. |
| KIB | prefix | letters | Donnersbergkreis | Rhénanie-Palatinat | oui | Dérivé du nom Kirchheimbolanden. |
| KK | prefix | letters | Arrondissement de Viersen | Rhénanie-du-Nord-Westphalie | oui | Dérivé du nom Kempen, Krefeld. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 2 mars 2015. |
| KL | prefix | letters | Ville de Kaiserslautern / Arrondissement de Kaiserslautern | Rhénanie-Palatinat | oui | Utilisé par la ville et l'arrondissement. |
| KLE | prefix | letters | Arrondissement de Kleve | Rhénanie-du-Nord-Westphalie | oui | Actuellement attribué. |
| KLZ | prefix | letters | Altmarkkreis Salzwedel | Saxe-Anhalt | oui | Dérivé du nom Klötze. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27 novembre 2012. |
| KM | prefix | letters | Arrondissement de Bautzen | Saxe | oui | Dérivé du nom Kamenz. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 9 novembre 2012. |
| KN | prefix | letters | Arrondissement de Constance sans la commune de Büsingen am Hochrhein | Bade-Wurtemberg | oui | Actuellement attribué. |
| KO | prefix | letters | Ville de Coblence | Rhénanie-Palatinat | oui | En voie de retrait pour l'ancien arrondissement (gestion : autorité d'immatriculation Mayen-Koblenz). |
| KÖN | prefix | letters | Arrondissement de Rhön-Grabfeld | Bavière | oui | Dérivé du nom Bad Königshofen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10 juillet 2013. |
| KÖT | prefix | letters | Arrondissement d'Anhalt-Bitterfeld | Saxe-Anhalt | oui | Dérivé du nom Köthen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27 novembre 2012. |
| KÖZ | prefix | letters | Arrondissement de Cham | Bavière | oui | Dérivé du nom Kötzting. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10 juillet 2013. |
| KR | prefix | letters | Ville de Krefeld | Rhénanie-du-Nord-Westphalie | oui | Actuellement attribué. |
| KRU | prefix | letters | Arrondissement de Günzburg | Bavière | oui | Dérivé du nom Krumbach. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 13 juillet 2013. |
| KS | prefix | letters | Ville de Kassel / Arrondissement de Kassel | Hesse | oui | Utilisé par la ville et l'arrondissement. |
| KT | prefix | letters | Arrondissement de Kitzingen | Bavière | oui | Actuellement attribué. |
| KU | prefix | letters | Arrondissement de Kulmbach | Bavière | oui | Actuellement attribué. |
| KÜN | prefix | letters | Hohenlohekreis | Bade-Wurtemberg | oui | Dérivé du nom Künzelsau. |
| KUS | prefix | letters | Arrondissement de Kusel | Rhénanie-Palatinat | oui | Actuellement attribué. |
| KW | prefix | letters | Arrondissement de Dahme-Spreewald | Brandebourg | oui | Dérivé du nom Königs Wusterhausen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 2 juillet 2015. |
| KY | prefix | letters | Arrondissement d'Ostprignitz-Ruppin | Brandebourg | oui | Dérivé du nom Kyritz. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 18 mars 2013. |
| KYF | prefix | letters | Kyffhäuserkreis | Thuringe | oui | Actuellement attribué. |
| L | prefix | letters | Ville de Leipzig / Arrondissement de Leipzig | Saxe | oui | Utilisé par la ville et l'arrondissement. Par ailleurs en voie de retrait en tant qu'ancien code du Lahn-Dill-Kreis (gestion : Gießen et Lahn-Dill-Kreis). |
| LA | prefix | letters | Ville de Landshut / Arrondissement de Landshut | Bavière | oui | Utilisé par la ville et l'arrondissement. |
| LAN | prefix | letters | Arrondissement de Dingolfing-Landau | Bavière | oui | Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 1er mars 2017. |
| LAT | prefix | letters | Arrondissement de Lauterbach | Hesse | non | En voie de retrait (n'est plus attribué depuis le 12 février 1979) ; gestion : autorité d'immatriculation Vogelsbergkreis. |
| LAU | prefix | letters | Arrondissement de Nürnberger Land | Bavière | oui | Dérivé du nom Lauf. |
| LB | prefix | letters | Arrondissement de Ludwigsburg | Bade-Wurtemberg | oui | Actuellement attribué. |
| LBS | prefix | letters | Saale-Orla-Kreis | Thuringe | oui | Dérivé du nom Lobenstein. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 29 novembre 2012. |
| LBZ | prefix | letters | Arrondissement de Ludwigslust-Parchim | Mecklembourg-Poméranie-Occidentale | oui | Dérivé du nom Lübz. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 1er août 2013. |
| LC | prefix | letters | Arrondissement de Dahme-Spreewald | Brandebourg | oui | Dérivé du nom Luckau. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 2 juillet 2015. |
| LD | prefix | letters | Ville de Landau in der Pfalz | Rhénanie-Palatinat | oui | En voie de retrait pour l'ancien arrondissement (gestion : autorité d'immatriculation Südliche Weinstraße). |
| LDK | prefix | letters | Lahn-Dill-Kreis | Hesse | oui | Actuellement attribué. |
| LDS | prefix | letters | Arrondissement de Dahme-Spreewald | Brandebourg | oui | Actuellement attribué. |
| LE | prefix | letters | Arrondissement de Lippe | Rhénanie-du-Nord-Westphalie | oui | Dérivé du nom Lemgo. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 25 avril 2026. |
| LEO | prefix | letters | Arrondissement de Böblingen | Bade-Wurtemberg | oui | Dérivé du nom Leonberg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 25 février 2013. |
| LER | prefix | letters | Arrondissement de Leer | Basse-Saxe | oui | Actuellement attribué. |
| LEV | prefix | letters | Ville de Leverkusen | Rhénanie-du-Nord-Westphalie | oui | Actuellement attribué. |
| LF | prefix | letters | Arrondissement d'Altötting / Arrondissement de Berchtesgadener Land / Arrondissement de Traunstein | Bavière | oui | Dérivé du nom Laufen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 15 septembre 2016. Utilisé par plusieurs districts d'immatriculation. |
| LG | prefix | letters | Arrondissement de Lüneburg | Basse-Saxe | oui | Actuellement attribué. |
| LH | prefix | letters | Arrondissement de Coesfeld / Arrondissement d'Unna | Rhénanie-du-Nord-Westphalie | oui | Dérivé du nom Lüdinghausen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 16 mai 2014. Utilisé par plusieurs districts d'immatriculation. |
| LI | prefix | letters | Arrondissement de Lindau (Bodensee) | Bavière | oui | Actuellement attribué. |
| LIB | prefix | letters | Arrondissement d'Elbe-Elster | Brandebourg | oui | Dérivé du nom Bad Liebenwerda. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 29 mai 2013. |
| LIF | prefix | letters | Arrondissement de Lichtenfels | Bavière | oui | Actuellement attribué. |
| LIN | prefix | letters | Arrondissement de Lingen | Basse-Saxe | non | En voie de retrait (n'est plus attribué depuis le 5 avril 1978) ; gestion : autorité d'immatriculation Emsland. |
| LIP | prefix | letters | Arrondissement de Lippe | Rhénanie-du-Nord-Westphalie | oui | Actuellement attribué. |
| LK | prefix | letters | Arrondissement de Minden-Lübbecke | Rhénanie-du-Nord-Westphalie | oui | Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10 mai 2025. |
| LL | prefix | letters | Arrondissement de Landsberg am Lech | Bavière | oui | Actuellement attribué. |
| LM | prefix | letters | Arrondissement de Limburg-Weilburg | Hesse | oui | Actuellement attribué. |
| LN | prefix | letters | Arrondissement de Dahme-Spreewald | Brandebourg | oui | Dérivé du nom Lübben. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 2 juillet 2015. |
| LÖ | prefix | letters | Arrondissement de Lörrach | Bade-Wurtemberg | oui | Actuellement attribué. |
| LÖB | prefix | letters | Arrondissement de Görlitz | Saxe | oui | Dérivé du nom Löbau. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 9 novembre 2012. |
| LOH | prefix | letters | Arrondissement de Lohr am Main | Bavière | non | En voie de retrait (n'est plus attribué depuis le 4 août 1974) ; gestion : autorité d'immatriculation Main-Spessart. |
| LOS | prefix | letters | Arrondissement d'Oder-Spree | Brandebourg | oui | Actuellement attribué. |
| LP | prefix | letters | Arrondissement de Soest | Rhénanie-du-Nord-Westphalie | oui | Dérivé du nom Lippstadt. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 3 décembre 2012. |
| LR | prefix | letters | Ortenaukreis | Bade-Wurtemberg | oui | Dérivé du nom Lahr. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 31 mars 2014. |
| LRO | prefix | letters | Arrondissement de Rostock | Mecklembourg-Poméranie-Occidentale | oui | Actuellement attribué. |
| LS | prefix | letters | Märkischer Kreis | Rhénanie-du-Nord-Westphalie | non | En voie de retrait (n'est plus attribué depuis le 12 février 1979) ; gestion : autorité d'immatriculation Märkischer Kreis. |
| LSZ | prefix | letters | Unstrut-Hainich-Kreis | Thuringe | oui | Dérivé du nom Bad Langensalza. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 29 novembre 2012. |
| LU | prefix | letters | Ville de Ludwigshafen am Rhein | Rhénanie-Palatinat | oui | En voie de retrait pour l'ancien arrondissement (gestion : autorité d'immatriculation Rhein-Pfalz-Kreis). |
| LÜD | prefix | letters | Ville de Lüdenscheid / Arrondissement de Lüdenscheid | Rhénanie-du-Nord-Westphalie | non | En voie de retrait (n'est plus attribué depuis le 1er janvier 1975) ; gestion : autorité d'immatriculation Märkischer Kreis. |
| LUK | prefix | letters | Arrondissement de Teltow-Fläming | Brandebourg | oui | Dérivé du nom Luckenwalde. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 3 mars 2025. |
| LÜN | prefix | letters | Arrondissement d'Unna | Rhénanie-du-Nord-Westphalie | oui | Dérivé du nom Lünen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 24 novembre 2012. |
| LUP | prefix | letters | Arrondissement de Ludwigslust-Parchim | Mecklembourg-Poméranie-Occidentale | oui | Actuellement attribué. |
| LWL | prefix | letters | Arrondissement de Ludwigslust-Parchim | Mecklembourg-Poméranie-Occidentale | oui | Peut être choisi depuis le 1er août 2013 dans le cadre de la libéralisation des plaques d'immatriculation. |
| M | prefix | letters | Ville de Munich / Arrondissement de Munich | Bavière | oui | Utilisé par la ville et l'arrondissement. |
| MA | prefix | letters | Ville de Mannheim | Bade-Wurtemberg | oui | En voie de retrait pour l'ancien arrondissement (gestion : autorité d'immatriculation Rhein-Neckar-Kreis). |
| MAB | prefix | letters | Erzgebirgskreis | Saxe | oui | Dérivé du nom Marienberg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 9 novembre 2012. |
| MAI | prefix | letters | Arrondissement de Kelheim / Arrondissement de Landshut | Bavière | oui | Dérivé du nom Mainburg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10 juillet 2013. Utilisé par plusieurs districts d'immatriculation. |
| MAK | prefix | letters | Arrondissement de Wunsiedel im Fichtelgebirge | Bavière | oui | Dérivé du nom Marktredwitz. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10 juillet 2013. |
| MAL | prefix | letters | Arrondissement de Landshut / Arrondissement de Straubing-Bogen | Bavière | oui | Dérivé du nom Mallersdorf. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 25 juillet 2014. Utilisé par plusieurs districts d'immatriculation. |
| MAR | prefix | letters | Arrondissement de Marktheidenfeld | Bavière | non | En voie de retrait (n'est plus attribué depuis le 4 août 1974) ; gestion : autorité d'immatriculation Main-Spessart. |
| MB | prefix | letters | Arrondissement de Miesbach | Bavière | oui | Actuellement attribué. |
| MC | prefix | letters | Arrondissement de Mecklenburgische Seenplatte sans la ville de Neubrandenburg | Mecklembourg-Poméranie-Occidentale | oui | Dérivé du nom Malchin. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 18 mars 2013. |
| MD | prefix | letters | Ville de Magdebourg | Saxe-Anhalt | oui | Actuellement attribué. |
| ME | prefix | letters | Arrondissement de Mettmann | Rhénanie-du-Nord-Westphalie | oui | Actuellement attribué. |
| MED | prefix | letters | Arrondissement de Dithmarschen | Schleswig-Holstein | oui | Dérivé du nom Meldorf. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 20 avril 2015. |
| MEG | prefix | letters | Schwalm-Eder-Kreis | Hesse | oui | Dérivé du nom Melsungen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 16 mars 2015. |
| MEI | prefix | letters | Arrondissement de Meißen | Saxe | oui | Actuellement attribué. |
| MEK | prefix | letters | Erzgebirgskreis | Saxe | oui | Dérivé du nom Mittlerer Erzgebirgskreis. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 9 novembre 2012. |
| MEL | prefix | letters | Arrondissement d'Osnabrück | Basse-Saxe | oui | Dérivé du nom Melle. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 11 juin 2018. |
| MEP | prefix | letters | Arrondissement de Meppen | Basse-Saxe | non | En voie de retrait (n'est plus attribué depuis le 5 avril 1978) ; gestion : autorité d'immatriculation Emsland. |
| MER | prefix | letters | Saalekreis | Saxe-Anhalt | oui | Dérivé du nom Merseburg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27 novembre 2012. |
| MES | prefix | letters | Arrondissement de Meschede / Hochsauerlandkreis | Rhénanie-du-Nord-Westphalie | non | En voie de retrait (n'est plus attribué depuis le 12 février 1979) ; gestion : autorité d'immatriculation Hochsauerlandkreis. |
| MET | prefix | letters | Arrondissement de Rhön-Grabfeld | Bavière | oui | Dérivé du nom Mellrichstadt. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10 juillet 2013. |
| MG | prefix | letters | Ville de Mönchengladbach | Rhénanie-du-Nord-Westphalie | oui | Actuellement attribué. |
| MGH | prefix | letters | Main-Tauber-Kreis | Bade-Wurtemberg | oui | Dérivé du nom Bad Mergentheim. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 7 janvier 2014. |
| MGN | prefix | letters | Arrondissement de Schmalkalden-Meiningen | Thuringe | oui | Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 29 novembre 2012. |
| MH | prefix | letters | Ville de Mülheim an der Ruhr | Rhénanie-du-Nord-Westphalie | oui | Actuellement attribué. |
| MHL | prefix | letters | Unstrut-Hainich-Kreis | Thuringe | oui | Dérivé du nom Mühlhausen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 29 novembre 2012. |
| MI | prefix | letters | Arrondissement de Minden-Lübbecke | Rhénanie-du-Nord-Westphalie | oui | Actuellement attribué. |
| MIL | prefix | letters | Arrondissement de Miltenberg | Bavière | oui | Actuellement attribué. |
| MK | prefix | letters | Märkischer Kreis | Rhénanie-du-Nord-Westphalie | oui | Actuellement attribué. |
| MKK | prefix | letters | Main-Kinzig-Kreis | Hesse | oui | Actuellement attribué. |
| ML | prefix | letters | Arrondissement de Mansfeld-Südharz | Saxe-Anhalt | oui | Dérivé du nom Mansfelder Land. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27 novembre 2012. |
| MM | prefix | letters | Ville de Memmingen | Bavière | oui | En voie de retrait pour l'ancien arrondissement (gestion : autorité d'immatriculation Unterallgäu). |
| MN | prefix | letters | Arrondissement d'Unterallgäu | Bavière | oui | Dérivé du nom Mindelheim. |
| MO | prefix | letters | Arrondissement de Wesel | Rhénanie-du-Nord-Westphalie | oui | Dérivé du nom Moers. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 3 décembre 2012. |
| MOD | prefix | letters | Arrondissement d'Ostallgäu | Bavière | oui | Dérivé du nom Marktoberdorf. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10 juillet 2013. |
| MOL | prefix | letters | Arrondissement de Märkisch-Oderland | Brandebourg | oui | Actuellement attribué. |
| MON | prefix | letters | Région urbaine d'Aix-la-Chapelle / Arrondissement de Düren | Rhénanie-du-Nord-Westphalie | oui | Dérivé du nom Monschau. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 2 juillet 2013. Utilisé par plusieurs districts d'immatriculation. |
| MOS | prefix | letters | Neckar-Odenwald-Kreis | Bade-Wurtemberg | oui | Dérivé du nom Mosbach. |
| MQ | prefix | letters | Saalekreis | Saxe-Anhalt | oui | Dérivé du nom Merseburg, Querfurt. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27 novembre 2012. |
| MR | prefix | letters | Arrondissement de Marburg-Biedenkopf | Hesse | oui | Actuellement attribué. |
| MS | prefix | letters | Ville de Münster | Rhénanie-du-Nord-Westphalie | oui | Actuellement attribué. |
| MSE | prefix | letters | Arrondissement de Mecklenburgische Seenplatte sans la ville de Neubrandenburg | Mecklembourg-Poméranie-Occidentale | oui | Actuellement attribué. |
| MSH | prefix | letters | Arrondissement de Mansfeld-Südharz | Saxe-Anhalt | oui | Actuellement attribué. |
| MSP | prefix | letters | Arrondissement de Main-Spessart | Bavière | oui | Actuellement attribué. |
| MST | prefix | letters | Arrondissement de Mecklenburgische Seenplatte sans la ville de Neubrandenburg | Mecklembourg-Poméranie-Occidentale | oui | Dérivé du nom Mecklenburg-Strelitz. Peut être choisi depuis le 22 juillet 2013 dans le cadre de la libéralisation des plaques d'immatriculation. |
| MT | prefix | letters | Unterwesterwaldkreis (Montabaur) / Westerwaldkreis | Rhénanie-Palatinat | non | En voie de retrait (n'est plus attribué depuis le 12 février 1979) ; gestion : autorité d'immatriculation Westerwaldkreis. |
| MTK | prefix | letters | Main-Taunus-Kreis | Hesse | oui | Actuellement attribué. |
| MTL | prefix | letters | Arrondissement de Leipzig | Saxe | oui | Dérivé du nom Muldental. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 9 novembre 2012. |
| MU | prefix | letters | Arrondissement de Munich | Bavière | oui | Nouveau code (« Münchner Umland »), attribué comme plaque personnalisée depuis le 19 janvier 2026. |
| MÜ | prefix | letters | Arrondissement de Mühldorf am Inn | Bavière | oui | Actuellement attribué. |
| MÜB | prefix | letters | Arrondissement de Bayreuth / Arrondissement de Hof | Bavière | oui | Dérivé du nom Münchberg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10 juillet 2013. Utilisé par plusieurs districts d'immatriculation. |
| MUC | prefix | letters | Ville de Munich | Bavière | oui | Deuxième code de la ville de Munich, attribué depuis décembre 2023. |
| MÜL | prefix | letters | Arrondissement de Breisgau-Hochschwarzwald | Bade-Wurtemberg | oui | Dérivé du nom Müllheim. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 2 octobre 2023. |
| MÜN | prefix | letters | Arrondissement de Münsingen | Bade-Wurtemberg | non | En voie de retrait (n'est plus attribué depuis le 1er janvier 1973) ; gestion : autorité d'immatriculation Reutlingen. |
| MÜR | prefix | letters | Arrondissement de Mecklenburgische Seenplatte sans la ville de Neubrandenburg | Mecklembourg-Poméranie-Occidentale | oui | Dérivé du nom Müritz. Peut être choisi depuis le 22 juillet 2013 dans le cadre de la libéralisation des plaques d'immatriculation. |
| MW | prefix | letters | Arrondissement de Mittelsachsen | Saxe | oui | Dérivé du nom Mittweida. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 9 novembre 2012. |
| MY | prefix | letters | Arrondissement de Mayen-Koblenz | Rhénanie-Palatinat | oui | Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 6 mai 2013. |
| MYK | prefix | letters | Arrondissement de Mayen-Koblenz | Rhénanie-Palatinat | oui | Actuellement attribué. |
| MZ | prefix | letters | Ville de Mayence / Arrondissement de Mainz-Bingen | Rhénanie-Palatinat | oui | Utilisé par la ville et l'arrondissement. |
| MZG | prefix | letters | Arrondissement de Merzig-Wadern | Sarre | oui | Actuellement attribué. |
| N | prefix | letters | Ville de Nuremberg / Arrondissement de Nürnberger Land | Bavière | oui | Utilisé par la ville et l'arrondissement. |
| NAB | prefix | letters | Arrondissement d'Amberg-Sulzbach / Arrondissement de Schwandorf | Bavière | oui | Dérivé du nom Nabburg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 12 juillet 2013. Utilisé par plusieurs districts d'immatriculation. |
| NAI | prefix | letters | Arrondissement de Hof | Bavière | oui | Dérivé du nom Naila. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 4 août 2014. |
| NAU | prefix | letters | Arrondissement de Havelland | Brandebourg | oui | Dérivé du nom Nauen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 4 janvier 2016. |
| NB | prefix | letters | Ville de Neubrandenburg | Mecklembourg-Poméranie-Occidentale | oui | En voie de retrait pour l'ancien arrondissement (gestion : autorité d'immatriculation Mecklenburg-Strelitz). |
| ND | prefix | letters | Arrondissement de Neuburg-Schrobenhausen | Bavière | oui | Dérivé du nom Neuburg an der Donau. |
| NDH | prefix | letters | Arrondissement de Nordhausen | Thuringe | oui | Actuellement attribué. |
| NE | prefix | letters | Rhein-Kreis Neuss | Rhénanie-du-Nord-Westphalie | oui | Actuellement attribué. |
| NEA | prefix | letters | Arrondissement de Neustadt an der Aisch-Bad Windsheim | Bavière | oui | Actuellement attribué. |
| NEB | prefix | letters | Burgenlandkreis | Saxe-Anhalt | oui | Dérivé du nom Nebra. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27 novembre 2012. |
| NEC | prefix | letters | Ville de Coburg / Arrondissement de Coburg | Bavière | oui | Dérivé du nom Neustadt bei Coburg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10 juillet 2013. Utilisé par la ville et l'arrondissement. Attribué par le Zweckverband Zulassungsstelle Coburg. |
| NEN | prefix | letters | Arrondissement de Schwandorf | Bavière | oui | Dérivé du nom Neunburg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10 juillet 2013. |
| NES | prefix | letters | Arrondissement de Rhön-Grabfeld | Bavière | oui | Dérivé du nom Neustadt an der Saale. |
| NEU | prefix | letters | Arrondissement de Breisgau-Hochschwarzwald | Bade-Wurtemberg | oui | Dérivé du nom Neustadt. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 2 octobre 2023. |
| NEW | prefix | letters | Arrondissement de Neustadt an der Waldnaab | Bavière | oui | Actuellement attribué. |
| NF | prefix | letters | Arrondissement de Nordfriesland | Schleswig-Holstein | oui | Actuellement attribué. |
| NH | prefix | letters | Arrondissement de Sonneberg | Thuringe | oui | Dérivé du nom Neuhaus. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 29 novembre 2012. |
| NI | prefix | letters | Arrondissement de Nienburg/Weser | Basse-Saxe | oui | Actuellement attribué. |
| NIB | prefix | letters | Arrondissement de Südtondern | Schleswig-Holstein | non | En voie de retrait (n'est plus attribué depuis le 26 avril 1970) ; gestion : autorité d'immatriculation Nordfriesland. |
| NK | prefix | letters | Arrondissement de Neunkirchen | Sarre | oui | Actuellement attribué. |
| NM | prefix | letters | Arrondissement de Neumarkt in der Oberpfalz | Bavière | oui | Actuellement attribué. |
| NMB | prefix | letters | Burgenlandkreis | Saxe-Anhalt | oui | Dérivé du nom Naumburg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27 novembre 2012. |
| NMS | prefix | letters | Ville de Neumünster | Schleswig-Holstein | oui | Actuellement attribué. |
| NÖ | prefix | letters | Arrondissement de Donau-Ries | Bavière | oui | Dérivé du nom Nördlingen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10 juillet 2013. |
| NOH | prefix | letters | Arrondissement de Grafschaft Bentheim | Basse-Saxe | oui | Dérivé du nom Nordhorn. |
| NOL | prefix | letters | Arrondissement de Görlitz | Saxe | oui | Dérivé du nom Niederschlesische Oberlausitz. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 9 novembre 2012. |
| NOM | prefix | letters | Arrondissement de Northeim | Basse-Saxe | oui | Actuellement attribué. |
| NOR | prefix | letters | Arrondissement d'Aurich | Basse-Saxe | oui | Dérivé du nom Norden. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 15 novembre 2012. |
| NP | prefix | letters | Arrondissement d'Ostprignitz-Ruppin | Brandebourg | oui | Dérivé du nom Neuruppin. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 18 mars 2013. |
| NR | prefix | letters | Arrondissement de Neuwied | Rhénanie-Palatinat | oui | Dérivé du nom Neuwied am Rhein. |
| NRÜ | prefix | letters | Arrondissement de Neustadt am Rübenberge | Basse-Saxe | non | En voie de retrait (n'est plus attribué depuis le 1er mars 1974) ; gestion : autorité d'immatriculation de la région de Hanovre. Réintroduction annoncée dans la région de Hanovre (prévue pour 2027), pas encore attribué. |
| NT | prefix | letters | Arrondissement d'Esslingen | Bade-Wurtemberg | oui | Dérivé du nom Nürtingen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10 novembre 2014. |
| NU | prefix | letters | Arrondissement de Neu-Ulm | Bavière | oui | Actuellement attribué. |
| NVP | prefix | letters | Arrondissement de Vorpommern-Rügen sans la ville de Stralsund | Mecklembourg-Poméranie-Occidentale | oui | Dérivé du nom Nordvorpommern. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 15 mars 2013. |
| NW | prefix | letters | Ville de Neustadt an der Weinstraße | Rhénanie-Palatinat | oui | En voie de retrait pour l'ancien arrondissement (gestion : autorité d'immatriculation Bad Dürkheim). |
| NWM | prefix | letters | Arrondissement de Nordwestmecklenburg sans la ville de Wismar | Mecklembourg-Poméranie-Occidentale | oui | Actuellement attribué. |
| NY | prefix | letters | Arrondissement de Görlitz | Saxe | oui | Dérivé du nom Niesky. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 9 novembre 2012. |
| NZ | prefix | letters | Arrondissement de Mecklenburgische Seenplatte sans la ville de Neubrandenburg | Mecklembourg-Poméranie-Occidentale | oui | Dérivé du nom Neustrelitz. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 18 mars 2013. |
| OA | prefix | letters | Arrondissement d'Oberallgäu | Bavière | oui | Actuellement attribué. |
| OAL | prefix | letters | Arrondissement d'Ostallgäu | Bavière | oui | Actuellement attribué. |
| OB | prefix | letters | Ville d'Oberhausen | Rhénanie-du-Nord-Westphalie | oui | Actuellement attribué. |
| OBB | prefix | letters | Arrondissement de Miltenberg | Bavière | oui | Dérivé du nom Obernburg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 15 janvier 2018. |
| OBG | prefix | letters | Arrondissement de Stendal | Saxe-Anhalt | oui | Dérivé du nom Osterburg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27 novembre 2012. |
| OC | prefix | letters | Arrondissement de Börde | Saxe-Anhalt | oui | Dérivé du nom Oschersleben. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27 novembre 2012. |
| OCH | prefix | letters | Arrondissement de Wurtzbourg | Bavière | oui | Dérivé du nom Ochsenfurt. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10 juillet 2013. |
| OD | prefix | letters | Arrondissement de Stormarn | Schleswig-Holstein | oui | Dérivé du nom Bad Oldesloe. |
| OE | prefix | letters | Arrondissement d'Olpe | Rhénanie-du-Nord-Westphalie | oui | Actuellement attribué. |
| OF | prefix | letters | Ville d'Offenbach am Main / Arrondissement d'Offenbach | Hesse | oui | Utilisé par la ville et l'arrondissement. |
| OG | prefix | letters | Ortenaukreis | Bade-Wurtemberg | oui | Dérivé du nom Offenburg. |
| OH | prefix | letters | Arrondissement d'Ostholstein | Schleswig-Holstein | oui | Actuellement attribué. |
| OHA | prefix | letters | Arrondissement de Göttingen sans la ville de Göttingen | Basse-Saxe | oui | Dérivé du nom Osterode am Harz. Peut être choisi depuis le 1er novembre 2016 dans le cadre de la libéralisation des plaques d'immatriculation. |
| ÖHR | prefix | letters | Hohenlohekreis | Bade-Wurtemberg | oui | Dérivé du nom Öhringen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10 février 2015. |
| OHV | prefix | letters | Arrondissement d'Oberhavel | Brandebourg | oui | Actuellement attribué. |
| OHZ | prefix | letters | Arrondissement d'Osterholz | Basse-Saxe | oui | Actuellement attribué. |
| OK | prefix | letters | Arrondissement de Börde | Saxe-Anhalt | oui | Dérivé du nom Ohrekreis. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27 novembre 2012. |
| OL | prefix | letters | Ville d'Oldenburg / Arrondissement d'Oldenburg | Basse-Saxe | oui | Utilisé par la ville et l'arrondissement. |
| OLD | prefix | letters | Arrondissement d'Oldenburg in Holstein | Schleswig-Holstein | non | En voie de retrait (n'est plus attribué depuis le 26 avril 1970) ; gestion : autorité d'immatriculation Ostholstein. |
| OP | prefix | letters | Ville de Leverkusen | Rhénanie-du-Nord-Westphalie | oui | Dérivé du nom Opladen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 3 août 2015. |
| OPR | prefix | letters | Arrondissement d'Ostprignitz-Ruppin | Brandebourg | oui | Actuellement attribué. |
| OR | prefix | letters | Arrondissement d'Oranienburg | Brandebourg | non | En voie de retrait (n'est plus attribué depuis le 1er janvier 1994) ; gestion : autorité d'immatriculation Oberhavel. |
| OS | prefix | letters | Ville d'Osnabrück / Arrondissement d'Osnabrück | Basse-Saxe | oui | Utilisé par la ville et l'arrondissement. |
| OSL | prefix | letters | Arrondissement d'Oberspreewald-Lausitz | Brandebourg | oui | Actuellement attribué. |
| OTT | prefix | letters | Arrondissement de Land Hadeln | Basse-Saxe | non | En voie de retrait (n'est plus attribué depuis le 5 avril 1978) ; gestion : autorité d'immatriculation Cuxhaven. |
| OTW | prefix | letters | Arrondissement de Neunkirchen | Sarre | oui | Dérivé du nom Ottweiler. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 18 octobre 2021. |
| OVI | prefix | letters | Arrondissement de Schwandorf | Bavière | oui | Dérivé du nom Oberviechtach. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10 juillet 2013. |
| OVL | prefix | letters | Vogtlandkreis | Saxe | oui | Dérivé du nom Obervogtland. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 9 novembre 2012. |
| OVP | prefix | letters | Arrondissement de Vorpommern-Greifswald | Mecklembourg-Poméranie-Occidentale | non | Selon le KBA, toujours fixé, mais non attribué. Ancien code de l'arrondissement d'Ostvorpommern, en voie de retrait. |
| OZ | prefix | letters | Arrondissement de Nordsachsen | Saxe | oui | Dérivé du nom Oschatz. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 9 novembre 2012. |
| P | prefix | letters | Ville de Potsdam | Brandebourg | oui | En voie de retrait pour l'ancien arrondissement (gestion : autorité d'immatriculation Potsdam-Mittelmark). |
| PA | prefix | letters | Ville de Passau / Arrondissement de Passau | Bavière | oui | Utilisé par la ville et l'arrondissement. |
| PAF | prefix | letters | Arrondissement de Pfaffenhofen an der Ilm | Bavière | oui | Actuellement attribué. |
| PAN | prefix | letters | Arrondissement de Rottal-Inn | Bavière | oui | Dérivé du nom Pfarrkirchen. |
| PAR | prefix | letters | Arrondissement de Kelheim / Arrondissement de Neumarkt in der Oberpfalz | Bavière | oui | Dérivé du nom Parsberg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10 juillet 2013. Utilisé par plusieurs districts d'immatriculation. |
| PB | prefix | letters | Arrondissement de Paderborn | Rhénanie-du-Nord-Westphalie | oui | Actuellement attribué. |
| PCH | prefix | letters | Arrondissement de Ludwigslust-Parchim | Mecklembourg-Poméranie-Occidentale | oui | Peut être choisi depuis le 1er août 2013 dans le cadre de la libéralisation des plaques d'immatriculation. |
| PE | prefix | letters | Arrondissement de Peine | Basse-Saxe | oui | Actuellement attribué. |
| PEG | prefix | letters | Arrondissement de Bayreuth / Arrondissement de Forchheim / Arrondissement de Nürnberger Land | Bavière | oui | Dérivé du nom Pegnitz. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10 juillet 2013. Utilisé par plusieurs districts d'immatriculation. |
| PER | prefix | letters | Arrondissement de Perleberg | Brandebourg | non | En voie de retrait (n'est plus attribué depuis le 1er janvier 1994) ; gestion : autorité d'immatriculation Prignitz. |
| PF | prefix | letters | Ville de Pforzheim / Enzkreis | Bade-Wurtemberg | oui | Utilisé par la ville et l'arrondissement. |
| PI | prefix | letters | Arrondissement de Pinneberg | Schleswig-Holstein | oui | Actuellement attribué. |
| PIR | prefix | letters | Arrondissement de Sächsische Schweiz-Osterzgebirge | Saxe | oui | Dérivé du nom Pirna. |
| PK | prefix | letters | Arrondissement de Pritzwalk | Brandebourg | non | En voie de retrait (n'est plus attribué depuis le 1er janvier 1994) ; gestion : autorité d'immatriculation Prignitz. |
| PL | prefix | letters | Vogtlandkreis | Saxe | oui | Dérivé du nom Plauen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 9 novembre 2012. |
| PLÖ | prefix | letters | Arrondissement de Plön | Schleswig-Holstein | oui | Actuellement attribué. |
| PM | prefix | letters | Arrondissement de Potsdam-Mittelmark | Brandebourg | oui | Actuellement attribué. |
| PN | prefix | letters | Saale-Orla-Kreis | Thuringe | oui | Dérivé du nom Pößneck. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 29 novembre 2012. |
| PR | prefix | letters | Arrondissement de Prignitz | Brandebourg | oui | Actuellement attribué. |
| PRÜ | prefix | letters | Eifelkreis Bitburg-Prüm | Rhénanie-Palatinat | oui | Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 14 novembre 2012. |
| PS | prefix | letters | Ville de Pirmasens / Arrondissement de Südwestpfalz | Rhénanie-Palatinat | oui | Utilisé par la ville et l'arrondissement. |
| PW | prefix | letters | Arrondissement de Vorpommern-Greifswald sans la ville de Greifswald | Mecklembourg-Poméranie-Occidentale | oui | Dérivé du nom Pasewalk. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 14 mars 2013. |
| PZ | prefix | letters | Arrondissement d'Uckermark | Brandebourg | oui | Dérivé du nom Prenzlau. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 3 avril 2014. |
| QFT | prefix | letters | Saalekreis | Saxe-Anhalt | oui | Dérivé du nom Querfurt. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27 novembre 2012. |
| QLB | prefix | letters | Arrondissement de Harz | Saxe-Anhalt | oui | Dérivé du nom Quedlinburg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27 novembre 2012. |
| R | prefix | letters | Ville de Ratisbonne / Arrondissement de Ratisbonne | Bavière | oui | Utilisé par la ville et l'arrondissement. |
| RA | prefix | letters | Arrondissement de Rastatt | Bade-Wurtemberg | oui | Actuellement attribué. |
| RC | prefix | letters | Vogtlandkreis | Saxe | oui | Dérivé du nom Reichenbach. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 9 novembre 2012. |
| RD | prefix | letters | Arrondissement de Rendsburg-Eckernförde | Schleswig-Holstein | oui | Actuellement attribué. |
| RDG | prefix | letters | Arrondissement de Vorpommern-Rügen sans la ville de Stralsund | Mecklembourg-Poméranie-Occidentale | oui | Dérivé du nom Ribnitz-Damgarten. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 15 mars 2013. |
| RE | prefix | letters | Arrondissement de Recklinghausen | Rhénanie-du-Nord-Westphalie | oui | Actuellement attribué. |
| REG | prefix | letters | Arrondissement de Regen | Bavière | oui | Actuellement attribué. |
| REH | prefix | letters | Arrondissement de Hof / Arrondissement de Wunsiedel im Fichtelgebirge | Bavière | oui | Dérivé du nom Rehau. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10 juillet 2013. Utilisé par plusieurs districts d'immatriculation. |
| REI | prefix | letters | Arrondissement de Berchtesgadener Land | Bavière | oui | Dérivé du nom Bad Reichenhall. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 15 septembre 2016. |
| RG | prefix | letters | Arrondissement de Meißen | Saxe | oui | Dérivé du nom Riesa, Großenhain. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 9 novembre 2012. |
| RH | prefix | letters | Arrondissement de Roth | Bavière | oui | Actuellement attribué. |
| RI | prefix | letters | Arrondissement de Schaumburg | Basse-Saxe | oui | Dérivé du nom Rinteln. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 15 novembre 2012. |
| RID | prefix | letters | Arrondissement de Kelheim | Bavière | oui | Dérivé du nom Riedenburg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10 juillet 2013. |
| RIE | prefix | letters | Arrondissement de Meißen | Saxe | oui | Dérivé du nom Riesa. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 9 novembre 2012. |
| RL | prefix | letters | Arrondissement de Mittelsachsen | Saxe | oui | Dérivé du nom Rochlitz. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 9 novembre 2012. |
| RM | prefix | letters | Arrondissement de Mecklenburgische Seenplatte sans la ville de Neubrandenburg | Mecklembourg-Poméranie-Occidentale | oui | Dérivé du nom Röbel/Müritz. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 18 mars 2013. |
| RN | prefix | letters | Arrondissement de Havelland | Brandebourg | oui | Dérivé du nom Rathenow. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 4 janvier 2016. |
| RO | prefix | letters | Ville de Rosenheim / Arrondissement de Rosenheim | Bavière | oui | Utilisé par la ville et l'arrondissement. |
| ROD | prefix | letters | Arrondissement de Cham / Arrondissement de Schwandorf | Bavière | oui | Dérivé du nom Roding. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10 juillet 2013. Utilisé par plusieurs districts d'immatriculation. |
| ROF | prefix | letters | Arrondissement de Hersfeld-Rotenburg | Hesse | oui | Dérivé du nom Rotenburg an der Fulda. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 1er août 2013. |
| ROK | prefix | letters | Donnersbergkreis | Rhénanie-Palatinat | oui | Dérivé du nom Rockenhausen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 15 juillet 2013. |
| ROL | prefix | letters | Arrondissement de Kelheim / Arrondissement de Landshut | Bavière | oui | Dérivé du nom Rottenburg an der Laaber. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10 juillet 2013. Utilisé par plusieurs districts d'immatriculation. |
| ROS | prefix | letters | Arrondissement de Rostock | Mecklembourg-Poméranie-Occidentale | oui | Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 18 mars 2013. |
| ROT | prefix | letters | Arrondissement d'Ansbach | Bavière | oui | Dérivé du nom Rothenburg ob der Tauber. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10 juillet 2013. |
| ROW | prefix | letters | Arrondissement de Rotenburg (Wümme) | Basse-Saxe | oui | Actuellement attribué. |
| RP | prefix | letters | Rhein-Pfalz-Kreis | Rhénanie-Palatinat | oui | Actuellement attribué. |
| RS | prefix | letters | Ville de Remscheid | Rhénanie-du-Nord-Westphalie | oui | Actuellement attribué. |
| RSL | prefix | letters | Ville de Dessau-Roßlau | Saxe-Anhalt | oui | Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27 novembre 2012. |
| RT | prefix | letters | Arrondissement de Reutlingen | Bade-Wurtemberg | oui | Actuellement attribué. |
| RU | prefix | letters | Arrondissement de Saalfeld-Rudolstadt | Thuringe | oui | Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 29 novembre 2012. |
| RÜD | prefix | letters | Rheingau-Taunus-Kreis | Hesse | oui | Dérivé du nom Rüdesheim. |
| RÜG | prefix | letters | Arrondissement de Vorpommern-Rügen sans la ville de Stralsund | Mecklembourg-Poméranie-Occidentale | oui | Peut être choisi depuis le 15 mars 2013 dans le cadre de la libéralisation des plaques d'immatriculation. |
| RV | prefix | letters | Arrondissement de Ravensburg | Bade-Wurtemberg | oui | Actuellement attribué. |
| RW | prefix | letters | Arrondissement de Rottweil | Bade-Wurtemberg | oui | Actuellement attribué. |
| RY | prefix | letters | Ville de Rheydt | Rhénanie-du-Nord-Westphalie | non | En voie de retrait (n'est plus attribué depuis le 1er janvier 1975) ; gestion : autorité d'immatriculation de la ville de Mönchengladbach. |
| RZ | prefix | letters | Arrondissement de Herzogtum Lauenburg | Schleswig-Holstein | oui | Dérivé du nom Ratzeburg. |
| S | prefix | letters | Ville de Stuttgart | Bade-Wurtemberg | oui | Actuellement attribué. |
| SAB | prefix | letters | Arrondissement de Trier-Saarburg | Rhénanie-Palatinat | oui | Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 19 novembre 2012. |
| SAD | prefix | letters | Arrondissement de Schwandorf | Bavière | oui | Actuellement attribué. |
| SÄK | prefix | letters | Arrondissement de Waldshut | Bade-Wurtemberg | oui | Dérivé du nom Bad Säckingen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 15 mars 2021. |
| SAN | prefix | letters | Arrondissement de Hof / Arrondissement de Kronach / Arrondissement de Kulmbach | Bavière | oui | Dérivé du nom Stadtsteinach. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10 juillet 2013. Utilisé par plusieurs districts d'immatriculation. |
| SAW | prefix | letters | Altmarkkreis Salzwedel | Saxe-Anhalt | oui | Actuellement attribué. |
| SB | prefix | letters | Communauté régionale de Sarrebruck sans la ville de Völklingen | Sarre | oui | Actuellement attribué. |
| SBG | prefix | letters | Arrondissement de Vorpommern-Greifswald sans la ville de Greifswald | Mecklembourg-Poméranie-Occidentale | oui | Dérivé du nom Strasburg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10 juillet 2013. |
| SBK | prefix | letters | Salzlandkreis | Saxe-Anhalt | oui | Dérivé du nom Schönebeck. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27 novembre 2012. |
| SC | prefix | letters | Ville de Schwabach | Bavière | oui | En voie de retrait pour l'ancien arrondissement (gestion : autorité d'immatriculation Roth). |
| SCZ | prefix | letters | Saale-Orla-Kreis | Thuringe | oui | Dérivé du nom Schleiz. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 29 novembre 2012. |
| SDH | prefix | letters | Kyffhäuserkreis | Thuringe | oui | Dérivé du nom Sondershausen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 29 novembre 2012. |
| SDL | prefix | letters | Arrondissement de Stendal | Saxe-Anhalt | oui | Actuellement attribué. |
| SDT | prefix | letters | Arrondissement d'Uckermark | Brandebourg | oui | Dérivé du nom Schwedt. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 3 avril 2014. |
| SE | prefix | letters | Arrondissement de Segeberg | Schleswig-Holstein | oui | Actuellement attribué. |
| SEB | prefix | letters | Arrondissement de Sächsische Schweiz-Osterzgebirge | Saxe | oui | Dérivé du nom Sebnitz. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 12 novembre 2012. |
| SEE | prefix | letters | Arrondissement de Märkisch-Oderland | Brandebourg | oui | Dérivé du nom Seelow. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 18 mars 2013. |
| SEF | prefix | letters | Arrondissement de Neustadt an der Aisch-Bad Windsheim | Bavière | oui | Dérivé du nom Scheinfeld. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10 juillet 2013. |
| SEL | prefix | letters | Arrondissement de Wunsiedel im Fichtelgebirge | Bavière | oui | Dérivé du nom Selb. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10 juillet 2013. |
| SF | prefix | letters | Arrondissement de Sonthofen / Arrondissement d'Oberallgäu | Bavière | non | En voie de retrait (n'est plus attribué depuis le 12 février 1979) ; gestion : autorité d'immatriculation Oberallgäu. |
| SFA | prefix | letters | Arrondissement de Soltau-Fallingbostel | Basse-Saxe | non | En voie de retrait (n'est plus attribué depuis le 1er août 2011) ; gestion : autorité d'immatriculation Heidekreis. |
| SFB | prefix | letters | Arrondissement d'Oberspreewald-Lausitz | Brandebourg | oui | Dérivé du nom Senftenberg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 15 mars 2013. |
| SFT | prefix | letters | Salzlandkreis | Saxe-Anhalt | oui | Dérivé du nom Staßfurt. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27 novembre 2012. |
| SG | prefix | letters | Ville de Solingen | Rhénanie-du-Nord-Westphalie | oui | Actuellement attribué. |
| SGH | prefix | letters | Arrondissement de Mansfeld-Südharz | Saxe-Anhalt | oui | Dérivé du nom Sangerhausen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27 novembre 2012. |
| SHA | prefix | letters | Arrondissement de Schwäbisch Hall | Bade-Wurtemberg | oui | Actuellement attribué. |
| SHG | prefix | letters | Arrondissement de Schaumburg | Basse-Saxe | oui | Dérivé du nom Stadthagen. |
| SHK | prefix | letters | Saale-Holzland-Kreis | Thuringe | oui | Actuellement attribué. |
| SHL | prefix | letters | Ville de Suhl | Thuringe | oui | En voie de retrait pour l'ancien arrondissement (gestion : autorité d'immatriculation Hildburghausen). |
| SI | prefix | letters | Arrondissement de Siegen-Wittgenstein | Rhénanie-du-Nord-Westphalie | oui | Actuellement attribué. |
| SIG | prefix | letters | Arrondissement de Sigmaringen | Bade-Wurtemberg | oui | Actuellement attribué. |
| SIM | prefix | letters | Rhein-Hunsrück-Kreis | Rhénanie-Palatinat | oui | Dérivé du nom Simmern. |
| SK | prefix | letters | Saalekreis | Saxe-Anhalt | oui | Actuellement attribué. |
| SL | prefix | letters | Arrondissement de Schleswig-Flensburg | Schleswig-Holstein | oui | Actuellement attribué. |
| SLE | prefix | letters | Arrondissement de Düren / Arrondissement d'Euskirchen | Rhénanie-du-Nord-Westphalie | oui | Dérivé du nom Schleiden. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 20 février 2013. Utilisé par plusieurs districts d'immatriculation. |
| SLF | prefix | letters | Arrondissement de Saalfeld-Rudolstadt | Thuringe | oui | Actuellement attribué. |
| SLG | prefix | letters | Arrondissement de Ravensburg / Arrondissement de Sigmaringen | Bade-Wurtemberg | oui | Dérivé du nom Saulgau. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 22 juillet 2020. Utilisé par plusieurs districts d'immatriculation. |
| SLK | prefix | letters | Salzlandkreis | Saxe-Anhalt | oui | Actuellement attribué. |
| SLN | prefix | letters | Arrondissement d'Altenburger Land | Thuringe | oui | Dérivé du nom Schmölln. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 29 novembre 2012. |
| SLS | prefix | letters | Arrondissement de Saarlouis | Sarre | oui | Actuellement attribué. |
| SLÜ | prefix | letters | Main-Kinzig-Kreis | Hesse | oui | Dérivé du nom Schlüchtern. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 2 janvier 2013. |
| SLZ | prefix | letters | Wartburgkreis | Thuringe | oui | Dérivé du nom Bad Salzungen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 29 novembre 2012. |
| SM | prefix | letters | Arrondissement de Schmalkalden-Meiningen | Thuringe | oui | Actuellement attribué. |
| SMÜ | prefix | letters | Arrondissement d'Augsbourg | Bavière | oui | Dérivé du nom Schwabmünchen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 1er mars 2017. |
| SN | prefix | letters | Ville de Schwerin | Mecklembourg-Poméranie-Occidentale | oui | En voie de retrait pour l'ancien arrondissement (gestion : autorité d'immatriculation Ludwigslust-Parchim). |
| SNH | prefix | letters | Rhein-Neckar-Kreis | Bade-Wurtemberg | oui | Dérivé du nom Sinsheim. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 1er octobre 2026. |
| SO | prefix | letters | Arrondissement de Soest | Rhénanie-du-Nord-Westphalie | oui | Actuellement attribué. |
| SOB | prefix | letters | Arrondissement de Neuburg-Schrobenhausen | Bavière | oui | Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10 juillet 2013. |
| SOG | prefix | letters | Arrondissement de Weilheim-Schongau | Bavière | oui | Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 16 septembre 2013. |
| SOK | prefix | letters | Saale-Orla-Kreis | Thuringe | oui | Actuellement attribué. |
| SOL | prefix | letters | Arrondissement de Soltau | Basse-Saxe | non | En voie de retrait (n'est plus attribué depuis le 5 avril 1978) ; gestion : autorité d'immatriculation Heidekreis. |
| SÖM | prefix | letters | Arrondissement de Sömmerda | Thuringe | oui | Actuellement attribué. |
| SON | prefix | letters | Arrondissement de Sonneberg | Thuringe | oui | Actuellement attribué. |
| SP | prefix | letters | Ville de Spire | Rhénanie-Palatinat | oui | En voie de retrait pour l'ancien arrondissement (gestion : autorité d'immatriculation Rhein-Pfalz-Kreis). |
| SPB | prefix | letters | Arrondissement de Spree-Neiße | Brandebourg | oui | Dérivé du nom Spremberg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 19 mars 2013. |
| SPN | prefix | letters | Arrondissement de Spree-Neiße | Brandebourg | oui | Actuellement attribué. |
| SPR | prefix | letters | Arrondissement de Springe | Basse-Saxe | non | En voie de retrait (n'est plus attribué depuis le 1er mars 1974) ; gestion : autorité d'immatriculation de la région de Hanovre. Réintroduction annoncée dans la région de Hanovre (prévue pour 2027), pas encore attribué. |
| SR | prefix | letters | Arrondissement de Straubing-Bogen / Ville de Straubing | Bavière | oui | Utilisé par la ville et l'arrondissement. |
| SRB | prefix | letters | Arrondissement de Märkisch-Oderland | Brandebourg | oui | Dérivé du nom Strausberg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 18 mars 2013. |
| SRO | prefix | letters | Saale-Holzland-Kreis | Thuringe | oui | Dérivé du nom Stadtroda. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 29 novembre 2012. |
| ST | prefix | letters | Arrondissement de Steinfurt | Rhénanie-du-Nord-Westphalie | oui | Actuellement attribué. |
| STA | prefix | letters | Arrondissement de Starnberg | Bavière | oui | Actuellement attribué. |
| STB | prefix | letters | Arrondissement de Ludwigslust-Parchim | Mecklembourg-Poméranie-Occidentale | oui | Dérivé du nom Sternberg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 1er août 2013. |
| STD | prefix | letters | Arrondissement de Stade | Basse-Saxe | oui | Actuellement attribué. |
| STE | prefix | letters | Arrondissement de Lichtenfels | Bavière | oui | Dérivé du nom Staffelstein. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 16 juillet 2013. |
| STH | prefix | letters | Arrondissement de Schaumburg-Lippe | Basse-Saxe | non | En voie de retrait (n'est plus attribué depuis le 5 avril 1978) ; gestion : autorité d'immatriculation Schaumburg. |
| STL | prefix | letters | Erzgebirgskreis | Saxe | oui | Dérivé du nom Stollberg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 9 novembre 2012. |
| STO | prefix | letters | Arrondissement de Constance / Arrondissement de Sigmaringen | Bade-Wurtemberg | oui | Dérivé du nom Stockach. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 1er mars 2021. Utilisé par plusieurs districts d'immatriculation. |
| SU | prefix | letters | Rhein-Sieg-Kreis | Rhénanie-du-Nord-Westphalie | oui | Dérivé du nom Siegburg. |
| SUL | prefix | letters | Arrondissement d'Amberg-Sulzbach | Bavière | oui | Dérivé du nom Sulzbach-Rosenberg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 12 juillet 2013. |
| SÜW | prefix | letters | Arrondissement de Südliche Weinstraße | Rhénanie-Palatinat | oui | Actuellement attribué. |
| SW | prefix | letters | Ville de Schweinfurt / Arrondissement de Schweinfurt | Bavière | oui | Utilisé par la ville et l'arrondissement. |
| SWA | prefix | letters | Rheingau-Taunus-Kreis | Hesse | oui | Dérivé du nom Schwalbach. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 15 août 2013. |
| SY | prefix | letters | Arrondissement de Diepholz | Basse-Saxe | oui | Dérivé du nom Syke. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 23 avril 2018. |
| SZ | prefix | letters | Ville de Salzgitter | Basse-Saxe | oui | Actuellement attribué. |
| SZB | prefix | letters | Erzgebirgskreis | Saxe | oui | Dérivé du nom Schwarzenberg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 9 novembre 2012. |
| TBB | prefix | letters | Main-Tauber-Kreis | Bade-Wurtemberg | oui | Dérivé du nom Tauberbischofsheim. |
| TDO | prefix | letters | Arrondissement de Nordsachsen | Saxe | oui | Dérivé du nom Torgau, Delitzsch, Oschatz. |
| TE | prefix | letters | Arrondissement de Steinfurt | Rhénanie-du-Nord-Westphalie | oui | Dérivé du nom Tecklenburg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 3 juillet 2013. |
| TET | prefix | letters | Arrondissement de Rostock | Mecklembourg-Poméranie-Occidentale | oui | Dérivé du nom Teterow. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 18 mars 2013. |
| TF | prefix | letters | Arrondissement de Teltow-Fläming | Brandebourg | oui | Actuellement attribué. |
| TG | prefix | letters | Arrondissement de Nordsachsen | Saxe | oui | Dérivé du nom Torgau. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 9 novembre 2012. |
| TIR | prefix | letters | Arrondissement de Tirschenreuth | Bavière | oui | Actuellement attribué. |
| TO | prefix | letters | Arrondissement de Nordsachsen | Saxe | oui | Dérivé du nom Torgau, Oschatz. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 9 novembre 2012. |
| TÖL | prefix | letters | Arrondissement de Bad Tölz-Wolfratshausen | Bavière | oui | Actuellement attribué. |
| TÖN | prefix | letters | Arrondissement d'Eiderstedt | Schleswig-Holstein | non | En voie de retrait (n'est plus attribué depuis le 26 avril 1970) ; gestion : autorité d'immatriculation Nordfriesland. |
| TP | prefix | letters | Arrondissement d'Uckermark | Brandebourg | oui | Dérivé du nom Templin. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 3 avril 2014. |
| TR | prefix | letters | Ville de Trèves / Arrondissement de Trier-Saarburg | Rhénanie-Palatinat | oui | Utilisé par la ville et l'arrondissement. |
| TS | prefix | letters | Arrondissement de Traunstein | Bavière | oui | Actuellement attribué. |
| TT | prefix | letters | Bodenseekreis | Bade-Wurtemberg | oui | Dérivé du nom Tettnang. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 3 février 2020. |
| TÜ | prefix | letters | Arrondissement de Tubingue | Bade-Wurtemberg | oui | Actuellement attribué. |
| TUT | prefix | letters | Arrondissement de Tuttlingen | Bade-Wurtemberg | oui | Actuellement attribué. |
| ÜB | prefix | letters | Bodenseekreis / Arrondissement de Ravensburg / Arrondissement de Sigmaringen | Bade-Wurtemberg | oui | Dérivé du nom Überlingen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 3 février 2020. Utilisé par plusieurs districts d'immatriculation. |
| UE | prefix | letters | Arrondissement d'Uelzen | Basse-Saxe | oui | Actuellement attribué. |
| UEM | prefix | letters | Arrondissement de Vorpommern-Greifswald sans la ville de Greifswald | Mecklembourg-Poméranie-Occidentale | oui | Dérivé du nom Ueckermünde. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 14 mars 2013. |
| UER | prefix | letters | Arrondissement de Vorpommern-Greifswald | Mecklembourg-Poméranie-Occidentale | non | Selon le KBA, toujours fixé, mais non attribué. Ancien code de l'arrondissement d'Uecker-Randow, en voie de retrait. |
| UFF | prefix | letters | Arrondissement de Neustadt an der Aisch-Bad Windsheim | Bavière | oui | Dérivé du nom Uffenheim. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10 juillet 2013. |
| UH | prefix | letters | Unstrut-Hainich-Kreis | Thuringe | oui | Actuellement attribué. |
| UL | prefix | letters | Ville d'Ulm / Alb-Donau-Kreis | Bade-Wurtemberg | oui | Utilisé par la ville et l'arrondissement. |
| UM | prefix | letters | Arrondissement d'Uckermark | Brandebourg | oui | Actuellement attribué. |
| UN | prefix | letters | Arrondissement d'Unna | Rhénanie-du-Nord-Westphalie | oui | Actuellement attribué. |
| USI | prefix | letters | Hochtaunuskreis | Hesse | oui | Dérivé du nom Usingen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 2 janvier 2013. |
| V | prefix | letters | Vogtlandkreis | Saxe | oui | Actuellement attribué. |
| VAI | prefix | letters | Arrondissement de Ludwigsburg | Bade-Wurtemberg | oui | Dérivé du nom Vaihingen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 14 juillet 2014. |
| VB | prefix | letters | Vogelsbergkreis | Hesse | oui | Actuellement attribué. |
| VEC | prefix | letters | Arrondissement de Vechta | Basse-Saxe | oui | Actuellement attribué. |
| VER | prefix | letters | Arrondissement de Verden | Basse-Saxe | oui | Actuellement attribué. |
| VG | prefix | letters | Arrondissement de Vorpommern-Greifswald | Mecklembourg-Poméranie-Occidentale | oui | Actuellement attribué. |
| VIB | prefix | letters | Arrondissement de Landshut / Arrondissement de Mühldorf a.Inn / Arrondissement de Rottal-Inn | Bavière | oui | Dérivé du nom Vilsbiburg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10 juillet 2013. Utilisé par plusieurs districts d'immatriculation. |
| VIE | prefix | letters | Arrondissement de Viersen | Rhénanie-du-Nord-Westphalie | oui | Actuellement attribué. |
| VIT | prefix | letters | Arrondissement de Regen | Bavière | oui | Dérivé du nom Viechtach. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 1er mars 2018. |
| VK | prefix | letters | Ville de Völklingen | Sarre | oui | Actuellement attribué. |
| VL | prefix | letters | Arrondissement de Villingen | Bade-Wurtemberg | non | En voie de retrait (n'est plus attribué depuis le 1er janvier 1972) ; gestion : autorité d'immatriculation Schwarzwald-Baar-Kreis. |
| VOF | prefix | letters | Arrondissement de Vilshofen | Bavière | non | En voie de retrait (n'est plus attribué depuis le 1er mai 1973) ; gestion : autorités d'immatriculation Passau et Deggendorf. |
| VOH | prefix | letters | Arrondissement de Neustadt an der Waldnaab | Bavière | oui | Dérivé du nom Vohenstrauß. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10 juillet 2013. |
| VR | prefix | letters | Arrondissement de Vorpommern-Rügen sans la ville de Stralsund | Mecklembourg-Poméranie-Occidentale | oui | Actuellement attribué. |
| VS | prefix | letters | Schwarzwald-Baar-Kreis | Bade-Wurtemberg | oui | Dérivé du nom Villingen-Schwenningen. |
| W | prefix | letters | Ville de Wuppertal | Rhénanie-du-Nord-Westphalie | oui | Actuellement attribué. |
| WA | prefix | letters | Arrondissement de Waldeck-Frankenberg | Hesse | oui | Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 4 novembre 2013. |
| WAF | prefix | letters | Arrondissement de Warendorf | Rhénanie-du-Nord-Westphalie | oui | Actuellement attribué. |
| WAK | prefix | letters | Wartburgkreis | Thuringe | oui | Actuellement attribué. |
| WAN | prefix | letters | Ville de Herne | Rhénanie-du-Nord-Westphalie | oui | Dérivé du nom Wanne. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 12 décembre 2012. |
| WAR | prefix | letters | Arrondissement de Höxter | Rhénanie-du-Nord-Westphalie | oui | Dérivé du nom Warburg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 8 novembre 2019. |
| WAT | prefix | letters | Ville de Bochum | Rhénanie-du-Nord-Westphalie | oui | Dérivé du nom Wattenscheid. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 14 novembre 2012. |
| WB | prefix | letters | Arrondissement de Wittenberg | Saxe-Anhalt | oui | Actuellement attribué. |
| WBG | prefix | letters | Ville de Wolfsburg | Basse-Saxe | non | Selon le KBA, fixé mais non attribué (Wolfsburg utilise WOB). |
| WBS | prefix | letters | Arrondissement d'Eichsfeld | Thuringe | oui | Dérivé du nom Worbis. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 29 novembre 2012. |
| WD | prefix | letters | Arrondissement de Wiedenbrück | Rhénanie-du-Nord-Westphalie | non | En voie de retrait (n'est plus attribué depuis le 1er janvier 1973) ; gestion : autorité d'immatriculation Gütersloh. |
| WDA | prefix | letters | Arrondissement de Zwickau | Saxe | oui | Dérivé du nom Werdau. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 9 novembre 2012. |
| WE | prefix | letters | Ville de Weimar | Thuringe | oui | En voie de retrait pour l'ancien arrondissement (gestion : autorité d'immatriculation Weimarer Land). |
| WEB | prefix | letters | Oberwesterwaldkreis | Rhénanie-Palatinat | non | En voie de retrait (n'est plus attribué depuis le 16 mars 1974) ; gestion : autorité d'immatriculation Westerwaldkreis. |
| WEG | prefix | letters | Arrondissement de Wegscheid | Bavière | non | En voie de retrait (n'est plus attribué depuis le 1er mai 1973) ; gestion : autorité d'immatriculation Passau. |
| WEL | prefix | letters | Arrondissement de Limburg-Weilburg | Hesse | oui | Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 2 janvier 2013. |
| WEM | prefix | letters | Arrondissement de Wesermünde | Basse-Saxe | non | En voie de retrait (n'est plus attribué depuis le 5 avril 1978) ; gestion : autorité d'immatriculation Cuxhaven. |
| WEN | prefix | letters | Ville de Weiden in der Oberpfalz | Bavière | oui | Actuellement attribué. |
| WER | prefix | letters | Arrondissement d'Augsbourg / Arrondissement de Dillingen an der Donau | Bavière | oui | Dérivé du nom Wertingen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10 juillet 2013. Utilisé par plusieurs districts d'immatriculation. |
| WES | prefix | letters | Arrondissement de Wesel | Rhénanie-du-Nord-Westphalie | oui | Actuellement attribué. |
| WF | prefix | letters | Arrondissement de Wolfenbüttel | Basse-Saxe | oui | Actuellement attribué. |
| WG | prefix | letters | Arrondissement de Ravensburg | Bade-Wurtemberg | oui | Dérivé du nom Wangen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 22 juillet 2020. |
| WHV | prefix | letters | Ville de Wilhelmshaven | Basse-Saxe | oui | Actuellement attribué. |
| WI | prefix | letters | Ville de Wiesbaden | Hesse | oui | Actuellement attribué. |
| WIL | prefix | letters | Arrondissement de Bernkastel-Wittlich | Rhénanie-Palatinat | oui | Actuellement attribué. |
| WIS | prefix | letters | Arrondissement de Nordwestmecklenburg sans la ville de Wismar | Mecklembourg-Poméranie-Occidentale | oui | Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 2 avril 2013. |
| WIT | prefix | letters | Ennepe-Ruhr-Kreis | Rhénanie-du-Nord-Westphalie | oui | Dérivé du nom Witten. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 14 novembre 2012. |
| WIZ | prefix | letters | Werra-Meißner-Kreis | Hesse | oui | Dérivé du nom Witzenhausen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 16 septembre 2013. |
| WK | prefix | letters | Arrondissement d'Ostprignitz-Ruppin | Brandebourg | oui | Dérivé du nom Wittstock. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 18 mars 2013. |
| WL | prefix | letters | Arrondissement de Harburg | Basse-Saxe | oui | Dérivé du nom Winsen (Luhe). |
| WLG | prefix | letters | Arrondissement de Vorpommern-Greifswald sans la ville de Greifswald | Mecklembourg-Poméranie-Occidentale | oui | Dérivé du nom Wolgast. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 14 mars 2013. |
| WM | prefix | letters | Arrondissement de Weilheim-Schongau | Bavière | oui | Actuellement attribué. |
| WMS | prefix | letters | Arrondissement de Börde | Saxe-Anhalt | oui | Dérivé du nom Wolmirstedt. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27 novembre 2012. |
| WN | prefix | letters | Rems-Murr-Kreis | Bade-Wurtemberg | oui | Dérivé du nom Waiblingen. |
| WND | prefix | letters | Arrondissement de St. Wendel | Sarre | oui | Actuellement attribué. |
| WO | prefix | letters | Ville de Worms | Rhénanie-Palatinat | oui | Actuellement attribué. |
| WOB | prefix | letters | Ville de Wolfsburg | Basse-Saxe | oui | Actuellement attribué. |
| WOH | prefix | letters | Arrondissement de Kassel | Hesse | oui | Dérivé du nom Wolfhagen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 2 janvier 2013. |
| WOL | prefix | letters | Arrondissement de Freudenstadt / Ortenaukreis | Bade-Wurtemberg | oui | Dérivé du nom Wolfach. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 31 mars 2014. Utilisé par plusieurs districts d'immatriculation. |
| WOR | prefix | letters | Arrondissement de Bad Tölz-Wolfratshausen / Arrondissement de Munich / Arrondissement de Starnberg | Bavière | oui | Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10 juillet 2013. Utilisé par plusieurs districts d'immatriculation. |
| WOS | prefix | letters | Arrondissement de Freyung-Grafenau | Bavière | oui | Dérivé du nom Wolfstein. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10 juillet 2013. |
| WR | prefix | letters | Arrondissement de Harz | Saxe-Anhalt | oui | Dérivé du nom Wernigerode. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27 novembre 2012. |
| WRN | prefix | letters | Arrondissement de Mecklenburgische Seenplatte sans la ville de Neubrandenburg | Mecklembourg-Poméranie-Occidentale | oui | Dérivé du nom Waren. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 18 mars 2013. |
| WS | prefix | letters | Arrondissement de Mühldorf a.Inn / Arrondissement de Rosenheim | Bavière | oui | Dérivé du nom Wasserburg. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10 juillet 2013. Utilisé par plusieurs districts d'immatriculation. |
| WSF | prefix | letters | Burgenlandkreis | Saxe-Anhalt | oui | Dérivé du nom Weißenfels. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27 novembre 2012. |
| WST | prefix | letters | Arrondissement d'Ammerland | Basse-Saxe | oui | Dérivé du nom Westerstede. |
| WSW | prefix | letters | Arrondissement de Görlitz | Saxe | oui | Dérivé du nom Weißwasser. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 9 novembre 2012. |
| WT | prefix | letters | Arrondissement de Waldshut | Bade-Wurtemberg | oui | Actuellement attribué. |
| WTL | prefix | letters | Arrondissement d'Osnabrück | Basse-Saxe | oui | Dérivé du nom Wittlage. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 11 juin 2018. |
| WTM | prefix | letters | Arrondissement de Wittmund | Basse-Saxe | oui | Actuellement attribué. |
| WÜ | prefix | letters | Ville de Wurtzbourg / Arrondissement de Wurtzbourg | Bavière | oui | Utilisé par la ville et l'arrondissement. |
| WUG | prefix | letters | Arrondissement de Weißenburg-Gunzenhausen | Bavière | oui | Actuellement attribué. |
| WÜM | prefix | letters | Arrondissement de Cham | Bavière | oui | Dérivé du nom Waldmünchen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 10 juillet 2013. |
| WUN | prefix | letters | Arrondissement de Wunsiedel im Fichtelgebirge | Bavière | oui | Actuellement attribué. |
| WUR | prefix | letters | Arrondissement de Leipzig | Saxe | oui | Dérivé du nom Wurzen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 9 novembre 2012. |
| WW | prefix | letters | Westerwaldkreis | Rhénanie-Palatinat | oui | Actuellement attribué. |
| WZ | prefix | letters | Lahn-Dill-Kreis | Hesse | oui | Dérivé du nom Wetzlar. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 1er juillet 2012. |
| WZL | prefix | letters | Arrondissement de Börde | Saxe-Anhalt | oui | Dérivé du nom Wanzleben. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27 novembre 2012. |
| Z | prefix | letters | Arrondissement de Zwickau | Saxe | oui | Actuellement attribué. |
| ZE | prefix | letters | Arrondissement d'Anhalt-Bitterfeld | Saxe-Anhalt | oui | Dérivé du nom Zerbst. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27 novembre 2012. |
| ZEL | prefix | letters | Arrondissement de Cochem-Zell | Rhénanie-Palatinat | oui | Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 15 novembre 2012. |
| ZI | prefix | letters | Arrondissement de Görlitz | Saxe | oui | Dérivé du nom Zittau. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 9 novembre 2012. |
| ZIG | prefix | letters | Schwalm-Eder-Kreis | Hesse | oui | Dérivé du nom Ziegenhain. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 16 mars 2015. |
| ZP | prefix | letters | Erzgebirgskreis | Saxe | oui | Dérivé du nom Zschopau. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 9 novembre 2012. |
| ZR | prefix | letters | Arrondissement de Greiz | Thuringe | oui | Dérivé du nom Zeulenroda. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 29 novembre 2012. |
| ZS | prefix | letters | Arrondissement de Teltow-Fläming | Brandebourg | oui | Dérivé du nom Zossen. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 3 mars 2025. |
| ZW | prefix | letters | Ville de Deux-Ponts / Arrondissement de Südwestpfalz | Rhénanie-Palatinat | oui | Utilisé par la ville et l'arrondissement. |
| ZZ | prefix | letters | Burgenlandkreis | Saxe-Anhalt | oui | Dérivé du nom Zeitz. Ancien code d'immatriculation réactivé (libéralisation des plaques d'immatriculation), de nouveau attribué depuis le 27 novembre 2012. |
