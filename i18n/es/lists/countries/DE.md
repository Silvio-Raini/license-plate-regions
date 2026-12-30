# Alemania (DE)

- Continente: Europa
- Registros: 769 (714 activos, 55 inactivos)
- Datos: [`DE.json`](../../data/countries/DE.json)
- Notas: [`DE.md`](../../notes/DE.md)
- Fuentes: [`DE.md`](../../sources/DE.md)

## Información adicional

# Alemania (DE)

## Sistema

- El código distintivo (1–3 letras, que pueden incluir Ä, Ö, Ü) va al principio y designa el distrito de matriculación (distrito rural o ciudad independiente).
- Desde el 1 de noviembre de 2012, un distrito puede asignar varios códigos (liberalización de las placas de matrícula, «antiguos códigos de matrícula»). Un código también puede pertenecer a varios distritos.

## Estado de los datos

769 códigos: 714 activos, 55 inactivos.

- Inactivos: 52 códigos en proceso de retirada según el KBA, además de OVP, UER y WBG (establecidos según el KBA, pero no asignados; por ello, OVP y UER también están de hecho en proceso de retirada).
- 28 códigos activos están además en proceso de retirada en un antiguo distrito (p. ej., AM, C, L, HZ). Esto se indica en `notes`.

## Modelado

- Un objeto por código. Cuando hay varios distritos, figuran en `region_name` separados por « / »; en el caso de BK, también figuran dos estados federados en `parent_region`.
- No están registradas las supresiones anteriores, en determinados distritos antiguos, de un código que hoy sigue activo (salvo las mencionadas por el KBA).

## Casos especiales

- SNH: de nuevo activo desde el 1 de octubre de 2026 (todavía en proceso de retirada en la lista del KBA del 16 de abril de 2026).
- VIB: se ha añadido el distrito de Mühldorf a.Inn (asignación documentada desde el 2 de enero de 2019; falta en la lista del KBA).
- MU (distrito de Múnich, desde el 19 de enero de 2026) y MUC (ciudad de Múnich) son códigos nuevos.
- BU, SPR, NRÜ: regreso anunciado para 2027 en la región de Hannover; todavía `is_active: false`.

## Excluidos

- Placas federales, de los estados federados, policiales, militares y diplomáticas (BD, BP, BW, BWL, BYL, BBL, HEL, LSA, LSN, MVL, NL, NRW, RPL, SAL, SH, THL, THW, X, Y, 0).
- ROH (Rotenburg in Hannover): todas las placas se canjearon en 1995.
- Placas anteriores a 1956 y placas de la RDA.
- «AG»: registro vacío en una lista de Wikipedia, sin constancia.

## Lagunas

- No fue posible consultar íntegramente la lista más reciente del KBA (datos del 5 de diciembre de 2026). Se utilizó el texto de la edición del 16 de abril de 2026; solo la sección A se comparó con la versión del 5 de diciembre de 2026 (idéntica).
- Los datos sobre reintroducción y supresión, así como «Derivado de», proceden únicamente de Wikipedia.

## Fuentes

# Fuentes DE (consultadas el 30 de diciembre de 2026)

## Oficial

- KBA, «Kfz-Kennzeichen und auslaufende Kennzeichen in Deutschland», datos del 16 de abril de 2026: https://www.kba.de/SharedDocs/Downloads/DE/Presse/kfz_kennzeichenliste_faltblatt.pdf?__blob=publicationFile&v=24
- KBA, vista general de la A a la Z, datos del 5 de diciembre de 2026 (solo se pudo consultar la sección A): https://www.kba.de/DE/Service/Kennzeichen/kennzeichen_node.html
- Bundesanzeiger, DT y LE (extracto de búsqueda): https://www.bundesanzeiger.de/pub/publication/f3Kk9pI19sEw8ShV1dx/content/f3Kk9pI19sEw8ShV1dx/BAnz%20AT%2004.05.2026%20B3.pdf
- Rhein-Neckar-Kreis, SNH: https://www.rhein-neckar-kreis.de/altkennzeichen-snh-ist-zurueck
- Landkreis München, MU: https://www.landkreis-muenchen.de/artikel/start-fuer-mu-neues-kfz-kennzeichen-ab-januar/

## Wikipedia (de)

- https://de.wikipedia.org/wiki/Liste_der_Kfz-Kennzeichen_in_Deutschland
- https://de.wikipedia.org/wiki/Liste_aller_Kfz-Kennzeichen_der_Bundesrepublik_Deutschland
- https://de.wikipedia.org/wiki/Liste_der_deutschen_Kfz-Kennzeichen,_die_nicht_mehr_ausgegeben_werden
- https://de.wikipedia.org/wiki/G%C3%BCltigkeitsbeginn_der_deutschen_Kfz-Kennzeichen
- https://de.wikipedia.org/wiki/Kennzeichenliberalisierung

## Prensa

- VIB en el distrito de Mühldorf: https://news.muehldorf-tv.de/Newsarchiv/news2019/201901/MT_G0119001.html
- BU, SPR, NRÜ: https://www.radio-hannover.de/hannover-news/springe-neustadt-burgdorf-gruenes-licht-fuer-altkennzeichen

## Códigos de matrícula

| Código | Posición | Tipo | Región | Región superior | Activo | Notas |
| --- | --- | --- | --- | --- | --- | --- |
| A | prefix | letters | Ciudad de Augsburgo / Distrito de Augsburgo | Baviera | sí | Utilizado por la ciudad y el distrito. |
| AA | prefix | letters | Ostalbkreis | Baden-Wurtemberg | sí | Derivado de Aalen. |
| AB | prefix | letters | Ciudad de Aschaffenburg / Distrito de Aschaffenburg | Baviera | sí | Utilizado por la ciudad y el distrito. |
| ABG | prefix | letters | Distrito de Altenburger Land | Turingia | sí | Asignado actualmente. |
| ABI | prefix | letters | Distrito de Anhalt-Bitterfeld | Sajonia-Anhalt | sí | Asignado actualmente. |
| AC | prefix | letters | Región urbana de Aquisgrán | Renania del Norte-Westfalia | sí | Asignado actualmente. |
| AE | prefix | letters | Vogtlandkreis | Sajonia | sí | Derivado de Auerbach. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 9 de noviembre de 2012. |
| AH | prefix | letters | Distrito de Borken | Renania del Norte-Westfalia | sí | Derivado de Ahaus. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 1 de febrero de 2013. |
| AIB | prefix | letters | Distrito de Múnich / Distrito de Rosenheim | Baviera | sí | Derivado de Bad Aibling. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10 de julio de 2013. Utilizado por varios distritos de matriculación. |
| AIC | prefix | letters | Distrito de Aichach-Friedberg | Baviera | sí | Asignado actualmente. |
| AK | prefix | letters | Distrito de Altenkirchen (Westerwald) | Renania-Palatinado | sí | Asignado actualmente. |
| AL | prefix | letters | Distrito de Altena | Renania del Norte-Westfalia | no | En proceso de retirada (ya no se asigna desde el 1 de enero de 1969); tramitación: autoridad de matriculación del Märkischer Kreis. |
| ALF | prefix | letters | Distrito de Hildesheim | Baja Sajonia | sí | Derivado de Alfeld. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 15 de noviembre de 2012. |
| ALS | prefix | letters | Distrito de Alsfeld | Hessen | no | En proceso de retirada (ya no se asigna desde el 12 de febrero de 1979); tramitación: autoridad de matriculación del Vogelsbergkreis. |
| ALZ | prefix | letters | Distrito de Aschaffenburg | Baviera | sí | Derivado de Alzenau. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 11 de julio de 2013. |
| AM | prefix | letters | Ciudad de Amberg | Baviera | sí | En proceso de retirada para el antiguo distrito (tramitación: autoridad de matriculación de Amberg-Sulzbach). |
| AN | prefix | letters | Ciudad de Ansbach / Distrito de Ansbach | Baviera | sí | Utilizado por la ciudad y el distrito. |
| ANA | prefix | letters | Erzgebirgskreis | Sajonia | sí | Derivado de Annaberg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 9 de noviembre de 2012. |
| ANG | prefix | letters | Distrito de Uckermark | Brandeburgo | sí | Derivado de Angermünde. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 3 de abril de 2014. |
| ANK | prefix | letters | Distrito de Vorpommern-Greifswald sin la ciudad de Greifswald | Mecklemburgo-Pomerania Occidental | sí | Derivado de Anklam. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 14 de marzo de 2013. |
| AÖ | prefix | letters | Distrito de Altötting | Baviera | sí | Asignado actualmente. |
| AP | prefix | letters | Distrito de Weimarer Land | Turingia | sí | Derivado de Apolda. |
| APD | prefix | letters | Distrito de Weimarer Land | Turingia | sí | Derivado de Apolda. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 29 de noviembre de 2012. |
| AR | prefix | letters | Distrito de Arnsberg | Renania del Norte-Westfalia | no | En proceso de retirada (ya no se asigna desde el 1 de enero de 1975); tramitación: autoridad de matriculación del Hochsauerlandkreis. |
| ARN | prefix | letters | Ilm-Kreis | Turingia | sí | Derivado de Arnstadt. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 29 de noviembre de 2012. |
| ART | prefix | letters | Kyffhäuserkreis | Turingia | sí | Derivado de Artern. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 29 de noviembre de 2012. |
| AS | prefix | letters | Distrito de Amberg-Sulzbach | Baviera | sí | Asignado actualmente. |
| ASD | prefix | letters | Distrito de Aschendorf-Hümmling | Baja Sajonia | no | En proceso de retirada (ya no se asigna desde el 5 de abril de 1978); tramitación: autoridad de matriculación de Emsland. |
| ASL | prefix | letters | Salzlandkreis | Sajonia-Anhalt | sí | Derivado de Aschersleben. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27 de noviembre de 2012. |
| ASZ | prefix | letters | Erzgebirgskreis | Sajonia | sí | Derivado de Aue, Schwarzenberg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 9 de noviembre de 2012. |
| AT | prefix | letters | Distrito de Mecklenburgische Seenplatte sin la ciudad de Neubrandenburg | Mecklemburgo-Pomerania Occidental | sí | Derivado de Altentreptow. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 18 de marzo de 2013. |
| AU | prefix | letters | Erzgebirgskreis | Sajonia | sí | Derivado de Aue. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 9 de noviembre de 2012. |
| AUR | prefix | letters | Distrito de Aurich | Baja Sajonia | sí | Asignado actualmente. |
| AW | prefix | letters | Distrito de Ahrweiler | Renania-Palatinado | sí | Asignado actualmente. |
| AZ | prefix | letters | Distrito de Alzey-Worms | Renania-Palatinado | sí | Asignado actualmente. |
| AZE | prefix | letters | Distrito de Anhalt-Bitterfeld | Sajonia-Anhalt | sí | Derivado de Anhalt-Zerbst. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27 de noviembre de 2012. |
| B | prefix | letters | Berlín | Berlín | sí | Asignado actualmente. |
| BA | prefix | letters | Ciudad de Bamberg / Distrito de Bamberg | Baviera | sí | Utilizado por la ciudad y el distrito. |
| BAD | prefix | letters | Ciudad de Baden-Baden | Baden-Wurtemberg | sí | Asignado actualmente. |
| BAR | prefix | letters | Distrito de Barnim | Brandeburgo | sí | Asignado actualmente. |
| BB | prefix | letters | Distrito de Böblingen | Baden-Wurtemberg | sí | Asignado actualmente. |
| BBG | prefix | letters | Salzlandkreis | Sajonia-Anhalt | sí | Derivado de Bernburg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27 de noviembre de 2012. |
| BC | prefix | letters | Distrito de Biberach | Baden-Wurtemberg | sí | Asignado actualmente. |
| BCH | prefix | letters | Neckar-Odenwald-Kreis | Baden-Wurtemberg | sí | Derivado de Buchen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 25 de febrero de 2013. |
| BE | prefix | letters | Distrito de Warendorf | Renania del Norte-Westfalia | sí | Derivado de Beckum. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 22 de abril de 2014. |
| BED | prefix | letters | Distrito de Mittelsachsen | Sajonia | sí | Derivado de Brand-Erbisdorf. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 9 de noviembre de 2012. |
| BEI | prefix | letters | Distrito de Beilngries | Baviera | no | En proceso de retirada (ya no se asigna desde el 4 de agosto de 1974); tramitación: autoridad de matriculación de Eichstätt. |
| BEL | prefix | letters | Distrito de Potsdam-Mittelmark | Brandeburgo | sí | Derivado de Bad Belzig. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 5 de noviembre de 2025. |
| BER | prefix | letters | Distrito de Barnim | Brandeburgo | sí | Derivado de Bernau. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 19 de marzo de 2013. |
| BF | prefix | letters | Distrito de Steinfurt | Renania del Norte-Westfalia | sí | Derivado de Burgsteinfurt. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 3 de julio de 2013. |
| BGD | prefix | letters | Distrito de Berchtesgadener Land | Baviera | sí | Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 15 de septiembre de 2016. |
| BGL | prefix | letters | Distrito de Berchtesgadener Land | Baviera | sí | Asignado actualmente. |
| BH | prefix | letters | Ortenaukreis / Distrito de Rastatt | Baden-Wurtemberg | sí | Derivado de Bühl. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 9 de diciembre de 2013. Utilizado por varios distritos de matriculación. |
| BI | prefix | letters | Ciudad de Bielefeld | Renania del Norte-Westfalia | sí | Asignado actualmente. |
| BID | prefix | letters | Distrito de Marburg-Biedenkopf | Hessen | sí | Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 2 de enero de 2013. |
| BIN | prefix | letters | Distrito de Mainz-Bingen | Renania-Palatinado | sí | Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 15 de noviembre de 2012. |
| BIR | prefix | letters | Distrito de Birkenfeld | Renania-Palatinado | sí | Asignado actualmente. |
| BIT | prefix | letters | Eifelkreis Bitburg-Prüm | Renania-Palatinado | sí | Asignado actualmente. |
| BIW | prefix | letters | Distrito de Bautzen | Sajonia | sí | Derivado de Bischofswerda. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 9 de noviembre de 2012. |
| BK | prefix | letters | Rems-Murr-Kreis / Distrito de Schwäbisch Hall / Distrito de Börde | Baden-Wurtemberg / Sajonia-Anhalt | sí | Código del distrito de Börde desde el 1 de octubre de 2007; como antiguo código de matrícula de Backnang, de nuevo en el Rems-Murr-Kreis desde el 2 de diciembre de 2013 y también en el distrito de Schwäbisch Hall desde el 1 de septiembre de 2018. |
| BKS | prefix | letters | Distrito de Bernkastel-Wittlich | Renania-Palatinado | sí | Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 26 de noviembre de 2012. |
| BL | prefix | letters | Zollernalbkreis | Baden-Wurtemberg | sí | Derivado de Balingen. |
| BLB | prefix | letters | Distrito de Siegen-Wittgenstein | Renania del Norte-Westfalia | sí | Derivado de Bad Berleburg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 13 de noviembre de 2012. |
| BLK | prefix | letters | Burgenlandkreis | Sajonia-Anhalt | sí | Asignado actualmente. |
| BM | prefix | letters | Rhein-Erft-Kreis | Renania del Norte-Westfalia | sí | Derivado de Bergheim. |
| BN | prefix | letters | Ciudad de Bonn | Renania del Norte-Westfalia | sí | Asignado actualmente. |
| BNA | prefix | letters | Distrito de Leipzig | Sajonia | sí | Derivado de Borna. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 9 de noviembre de 2012. |
| BO | prefix | letters | Ciudad de Bochum | Renania del Norte-Westfalia | sí | Asignado actualmente. |
| BÖ | prefix | letters | Distrito de Börde | Sajonia-Anhalt | sí | Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27 de noviembre de 2012. |
| BOG | prefix | letters | Distrito de Straubing-Bogen | Baviera | sí | Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 2 de julio de 2018. |
| BOH | prefix | letters | Distrito de Borken | Renania del Norte-Westfalia | sí | Derivado de Bocholt. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 1 de febrero de 2013. |
| BOR | prefix | letters | Distrito de Borken | Renania del Norte-Westfalia | sí | Asignado actualmente. |
| BOT | prefix | letters | Ciudad de Bottrop | Renania del Norte-Westfalia | sí | Asignado actualmente. |
| BR | prefix | letters | Distrito de Karlsruhe | Baden-Wurtemberg | sí | Derivado de Bruchsal. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 3 de febrero de 2025. |
| BRA | prefix | letters | Distrito de Wesermarsch | Baja Sajonia | sí | Derivado de Brake. |
| BRB | prefix | letters | Ciudad de Brandenburg an der Havel | Brandeburgo | sí | En proceso de retirada para el antiguo distrito (tramitación: autoridad de matriculación de Potsdam-Mittelmark). |
| BRG | prefix | letters | Distrito de Jerichower Land | Sajonia-Anhalt | sí | Derivado de Burg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27 de noviembre de 2012. |
| BRI | prefix | letters | Distrito de Brilon | Renania del Norte-Westfalia | no | En proceso de retirada (ya no se asigna desde el 1 de enero de 1975); tramitación: autoridad de matriculación del Hochsauerlandkreis. |
| BRK | prefix | letters | Distrito de Bad Kissingen | Baviera | sí | Derivado de Bad Brückenau. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10 de julio de 2013. |
| BRL | prefix | letters | Distrito de Goslar | Baja Sajonia | sí | Derivado de Braunlage. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 15 de noviembre de 2012. |
| BRV | prefix | letters | Distrito de Rotenburg (Wümme) | Baja Sajonia | sí | Derivado de Bremervörde. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 15 de noviembre de 2012. |
| BS | prefix | letters | Ciudad de Brunswick | Baja Sajonia | sí | Asignado actualmente. |
| BSB | prefix | letters | Distrito de Osnabrück | Baja Sajonia | sí | Derivado de Bersenbrück. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 11 de junio de 2018. |
| BSK | prefix | letters | Distrito de Oder-Spree | Brandeburgo | sí | Derivado de Beeskow. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 1 de septiembre de 2017. |
| BT | prefix | letters | Ciudad de Bayreuth / Distrito de Bayreuth | Baviera | sí | Utilizado por la ciudad y el distrito. |
| BTF | prefix | letters | Distrito de Anhalt-Bitterfeld | Sajonia-Anhalt | sí | Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27 de noviembre de 2012. |
| BU | prefix | letters | Distrito de Burgdorf | Baja Sajonia | no | En proceso de retirada (ya no se asigna desde el 1 de marzo de 1974); tramitación: autoridad de matriculación de la región de Hannover. Reintroducción anunciada en la región de Hannover (prevista para 2027), aún no asignado. |
| BÜD | prefix | letters | Wetteraukreis | Hessen | sí | Derivado de Büdingen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 2 de enero de 2013. |
| BUL | prefix | letters | Distrito de Amberg-Sulzbach / Distrito de Schwandorf | Baviera | sí | Derivado de Burglengenfeld. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10 de julio de 2013. Utilizado por varios distritos de matriculación. |
| BÜR | prefix | letters | Distrito de Paderborn | Renania del Norte-Westfalia | sí | Derivado de Büren. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 24 de noviembre de 2014. |
| BÜS | prefix | letters | Municipio de Büsingen am Hochrhein | Baden-Wurtemberg | sí | Solo el municipio de Büsingen am Hochrhein (exclave alemán en Suiza). |
| BÜZ | prefix | letters | Distrito de Rostock | Mecklemburgo-Pomerania Occidental | sí | Derivado de Bützow. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 18 de marzo de 2013. |
| BZ | prefix | letters | Distrito de Bautzen | Sajonia | sí | Asignado actualmente. |
| BZA | prefix | letters | Distrito de Bergzabern | Renania-Palatinado | no | En proceso de retirada (ya no se asigna desde el 7 de junio de 1969); tramitación: autoridad de matriculación de Südliche Weinstraße. |
| C | prefix | letters | Ciudad de Chemnitz | Sajonia | sí | En proceso de retirada para el antiguo distrito (tramitación: autoridad de matriculación de Zwickau). |
| CA | prefix | letters | Distrito de Oberspreewald-Lausitz | Brandeburgo | sí | Derivado de Calau. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 15 de marzo de 2013. |
| CAS | prefix | letters | Distrito de Recklinghausen | Renania del Norte-Westfalia | sí | Derivado de Castrop. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 13 de noviembre de 2012. |
| CB | prefix | letters | Ciudad de Cottbus | Brandeburgo | sí | En proceso de retirada para el antiguo distrito (tramitación: autoridad de matriculación de Spree-Neiße). |
| CE | prefix | letters | Distrito de Celle | Baja Sajonia | sí | Asignado actualmente. |
| CHA | prefix | letters | Distrito de Cham | Baviera | sí | Asignado actualmente. |
| CLP | prefix | letters | Distrito de Cloppenburg | Baja Sajonia | sí | Asignado actualmente. |
| CLZ | prefix | letters | Distrito de Goslar | Baja Sajonia | sí | Derivado de Clausthal-Zellerfeld. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 15 de noviembre de 2012. |
| CO | prefix | letters | Ciudad de Coburg / Distrito de Coburg | Baviera | sí | Utilizado por la ciudad y el distrito. Asignado por el Zweckverband Zulassungsstelle Coburg. |
| COC | prefix | letters | Distrito de Cochem-Zell | Renania-Palatinado | sí | Asignado actualmente. |
| COE | prefix | letters | Distrito de Coesfeld | Renania del Norte-Westfalia | sí | Asignado actualmente. |
| CR | prefix | letters | Distrito de Schwäbisch Hall | Baden-Wurtemberg | sí | Derivado de Crailsheim. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 28 de marzo de 2014. |
| CUX | prefix | letters | Distrito de Cuxhaven | Baja Sajonia | sí | Asignado actualmente. |
| CW | prefix | letters | Distrito de Calw | Baden-Wurtemberg | sí | Asignado actualmente. |
| D | prefix | letters | Ciudad de Düsseldorf | Renania del Norte-Westfalia | sí | Asignado actualmente. |
| DA | prefix | letters | Ciudad de Darmstadt / Distrito de Darmstadt-Dieburg | Hessen | sí | Utilizado por la ciudad y el distrito. |
| DAH | prefix | letters | Distrito de Dachau | Baviera | sí | Asignado actualmente. |
| DAN | prefix | letters | Distrito de Lüchow-Dannenberg | Baja Sajonia | sí | Asignado actualmente. |
| DAU | prefix | letters | Distrito de Vulkaneifel | Renania-Palatinado | sí | Derivado de Daun. |
| DBR | prefix | letters | Distrito de Rostock | Mecklemburgo-Pomerania Occidental | sí | Derivado de Doberan. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 18 de marzo de 2013. |
| DD | prefix | letters | Ciudad de Dresde | Sajonia | sí | También lo utiliza la policía de Sajonia. |
| DE | prefix | letters | Ciudad de Dessau-Roßlau | Sajonia-Anhalt | sí | Asignado actualmente. |
| DEG | prefix | letters | Distrito de Deggendorf | Baviera | sí | Asignado actualmente. |
| DEL | prefix | letters | Ciudad de Delmenhorst | Baja Sajonia | sí | Asignado actualmente. |
| DGF | prefix | letters | Distrito de Dingolfing-Landau | Baviera | sí | Asignado actualmente. |
| DH | prefix | letters | Distrito de Diepholz | Baja Sajonia | sí | Asignado actualmente. |
| DI | prefix | letters | Distrito de Darmstadt-Dieburg | Hessen | sí | Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 2 de enero de 2013. |
| DIL | prefix | letters | Lahn-Dill-Kreis | Hessen | sí | Derivado de Dillenburg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 2 de mayo de 2014. |
| DIN | prefix | letters | Distrito de Wesel | Renania del Norte-Westfalia | sí | Derivado de Dinslaken. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 3 de diciembre de 2012. |
| DIZ | prefix | letters | Rhein-Lahn-Kreis | Renania-Palatinado | sí | Derivado de Diez. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 8 de julio de 2013. |
| DKB | prefix | letters | Distrito de Ansbach | Baviera | sí | Derivado de Dinkelsbühl. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10 de julio de 2013. |
| DL | prefix | letters | Distrito de Mittelsachsen | Sajonia | sí | Derivado de Döbeln. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 9 de noviembre de 2012. |
| DLG | prefix | letters | Distrito de Dillingen an der Donau | Baviera | sí | Asignado actualmente. |
| DM | prefix | letters | Distrito de Mecklenburgische Seenplatte sin la ciudad de Neubrandenburg | Mecklemburgo-Pomerania Occidental | sí | Derivado de Demmin. Puede elegirse desde el 22 de julio de 2013 en el marco de la liberalización de las placas de matrícula. |
| DN | prefix | letters | Distrito de Düren | Renania del Norte-Westfalia | sí | Asignado actualmente. |
| DO | prefix | letters | Ciudad de Dortmund | Renania del Norte-Westfalia | sí | Asignado actualmente. |
| DON | prefix | letters | Distrito de Donau-Ries | Baviera | sí | Derivado de Donauwörth. |
| DS | prefix | letters | Schwarzwald-Baar-Kreis | Baden-Wurtemberg | sí | Derivado de Donaueschingen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 16 de septiembre de 2024. |
| DT | prefix | letters | Distrito de Lippe | Renania del Norte-Westfalia | sí | Derivado de Detmold. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 25 de abril de 2026. |
| DU | prefix | letters | Ciudad de Duisburg | Renania del Norte-Westfalia | sí | Asignado actualmente. |
| DUD | prefix | letters | Distrito de Gotinga sin la ciudad de Gotinga | Baja Sajonia | sí | Derivado de Duderstadt. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 15 de noviembre de 2012. |
| DÜW | prefix | letters | Distrito de Bad Dürkheim | Renania-Palatinado | sí | Asignado actualmente. |
| DW | prefix | letters | Distrito de Sächsische Schweiz-Osterzgebirge | Sajonia | sí | Derivado de Dippoldiswalde. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 12 de noviembre de 2012. |
| DZ | prefix | letters | Distrito de Nordsachsen | Sajonia | sí | Derivado de Delitzsch. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 9 de noviembre de 2012. |
| E | prefix | letters | Ciudad de Essen | Renania del Norte-Westfalia | sí | Asignado actualmente. |
| EA | prefix | letters | Wartburgkreis | Turingia | sí | Derivado de Eisenach. Puede elegirse desde el 1 de julio de 2021 en el marco de la liberalización de las placas de matrícula. |
| EB | prefix | letters | Distrito de Nordsachsen | Sajonia | sí | Derivado de Eilenburg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 9 de noviembre de 2012. |
| EBE | prefix | letters | Distrito de Ebersberg | Baviera | sí | Asignado actualmente. |
| EBN | prefix | letters | Distrito de Haßberge | Baviera | sí | Derivado de Ebern. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 1 de abril de 2014. |
| EBS | prefix | letters | Distrito de Bayreuth / Distrito de Forchheim / Distrito de Kulmbach | Baviera | sí | Derivado de Ebermannstadt. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10 de julio de 2013. Utilizado por varios distritos de matriculación. |
| ECK | prefix | letters | Distrito de Rendsburg-Eckernförde | Schleswig-Holstein | sí | Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 15 de noviembre de 2012. |
| ED | prefix | letters | Distrito de Erding | Baviera | sí | Asignado actualmente. |
| EE | prefix | letters | Distrito de Elbe-Elster | Brandeburgo | sí | Asignado actualmente. |
| EF | prefix | letters | Ciudad de Erfurt | Turingia | sí | En proceso de retirada para el antiguo distrito (tramitación: autoridad de matriculación de Sömmerda). |
| EG | prefix | letters | Distrito de Rottal-Inn | Baviera | sí | Derivado de Eggenfelden. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10 de julio de 2013. |
| EH | prefix | letters | Distrito de Oder-Spree | Brandeburgo | sí | Derivado de Eisenhüttenstadt. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 1 de septiembre de 2017. |
| EHI | prefix | letters | Distrito de Ehingen | Baden-Wurtemberg | no | En proceso de retirada (ya no se asigna desde el 1 de enero de 1973); tramitación: autoridad de matriculación del Alb-Donau-Kreis. |
| EI | prefix | letters | Distrito de Eichstätt | Baviera | sí | Asignado actualmente. |
| EIC | prefix | letters | Distrito de Eichsfeld | Turingia | sí | Asignado actualmente. |
| EIH | prefix | letters | Ciudad de Eichstätt / Distrito de Eichstätt | Baviera | no | En proceso de retirada (ya no se asigna desde el 12 de febrero de 1979); tramitación: autoridad de matriculación de Eichstätt. |
| EIL | prefix | letters | Distrito de Mansfeld-Südharz | Sajonia-Anhalt | sí | Derivado de Eisleben. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27 de noviembre de 2012. |
| EIN | prefix | letters | Distrito de Northeim | Baja Sajonia | sí | Derivado de Einbeck. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 15 de noviembre de 2012. |
| EIS | prefix | letters | Saale-Holzland-Kreis | Turingia | sí | Derivado de Eisenberg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 29 de noviembre de 2012. |
| EL | prefix | letters | Distrito de Emsland | Baja Sajonia | sí | Asignado actualmente. |
| EM | prefix | letters | Distrito de Emmendingen | Baden-Wurtemberg | sí | Asignado actualmente. |
| EMD | prefix | letters | Ciudad de Emden | Baja Sajonia | sí | Asignado actualmente. |
| EMS | prefix | letters | Rhein-Lahn-Kreis | Renania-Palatinado | sí | Derivado de Bad Ems. |
| EN | prefix | letters | Ennepe-Ruhr-Kreis | Renania del Norte-Westfalia | sí | Asignado actualmente. |
| ER | prefix | letters | Ciudad de Erlangen | Baviera | sí | En proceso de retirada para el antiguo distrito (tramitación: autoridad de matriculación de Erlangen-Höchstadt). |
| ERB | prefix | letters | Odenwaldkreis | Hessen | sí | Derivado de Erbach. |
| ERH | prefix | letters | Distrito de Erlangen-Höchstadt | Baviera | sí | Asignado actualmente. |
| ERK | prefix | letters | Distrito de Heinsberg | Renania del Norte-Westfalia | sí | Derivado de Erkelenz. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 2 de septiembre de 2013. |
| ERZ | prefix | letters | Erzgebirgskreis | Sajonia | sí | Derivado de Erzgebirge. |
| ES | prefix | letters | Distrito de Esslingen | Baden-Wurtemberg | sí | Asignado actualmente. |
| ESA | prefix | letters | Distrito de Eisenach | Turingia | no | En proceso de retirada (ya no se asigna desde el 1 de febrero de 1995); tramitación: autoridad de matriculación del Wartburgkreis. |
| ESB | prefix | letters | Distrito de Amberg-Sulzbach / Distrito de Bayreuth / Distrito de Neustadt an der Waldnaab / Distrito de Nürnberger Land | Baviera | sí | Derivado de Eschenbach. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10 de julio de 2013. Utilizado por varios distritos de matriculación. |
| ESW | prefix | letters | Werra-Meißner-Kreis | Hessen | sí | Derivado de Eschwege. |
| EU | prefix | letters | Distrito de Euskirchen | Renania del Norte-Westfalia | sí | Asignado actualmente. |
| EUT | prefix | letters | Distrito de Eutin | Schleswig-Holstein | no | En proceso de retirada (ya no se asigna desde el 26 de abril de 1970); tramitación: autoridad de matriculación de Ostholstein. |
| EW | prefix | letters | Distrito de Barnim | Brandeburgo | sí | Derivado de Eberswalde. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 19 de marzo de 2013. |
| F | prefix | letters | Ciudad de Fráncfort del Meno | Hessen | sí | Asignado actualmente. |
| FAL | prefix | letters | Distrito de Fallingbostel / Distrito de Soltau-Fallingbostel | Baja Sajonia | no | En proceso de retirada (ya no se asigna desde el 15 de enero de 1981); tramitación: autoridad de matriculación del Heidekreis. |
| FB | prefix | letters | Wetteraukreis | Hessen | sí | Derivado de Friedberg. |
| FD | prefix | letters | Distrito de Fulda | Hessen | sí | Asignado actualmente. |
| FDB | prefix | letters | Distrito de Aichach-Friedberg | Baviera | sí | Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 11 de julio de 2013. |
| FDS | prefix | letters | Distrito de Freudenstadt | Baden-Wurtemberg | sí | Asignado actualmente. |
| FEU | prefix | letters | Distrito de Ansbach | Baviera | sí | Derivado de Feuchtwangen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10 de julio de 2013. |
| FF | prefix | letters | Ciudad de Fráncfort del Óder | Brandeburgo | sí | Asignado actualmente. |
| FFB | prefix | letters | Distrito de Fürstenfeldbruck | Baviera | sí | Asignado actualmente. |
| FG | prefix | letters | Distrito de Mittelsachsen | Sajonia | sí | Derivado de Freiberg. |
| FH | prefix | letters | Main-Taunus-Kreis | Hessen | no | En proceso de retirada (ya no se asigna desde el 15 de enero de 1980); tramitación: autoridad de matriculación del Main-Taunus-Kreis. |
| FI | prefix | letters | Distrito de Elbe-Elster | Brandeburgo | sí | Derivado de Finsterwalde. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 2 de abril de 2013. |
| FKB | prefix | letters | Distrito de Waldeck-Frankenberg | Hessen | sí | Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 4 de noviembre de 2013. |
| FL | prefix | letters | Ciudad de Flensburg | Schleswig-Holstein | sí | Asignado actualmente. |
| FLÖ | prefix | letters | Distrito de Mittelsachsen | Sajonia | sí | Derivado de Flöha. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 9 de noviembre de 2012. |
| FN | prefix | letters | Bodenseekreis | Baden-Wurtemberg | sí | Derivado de Friedrichshafen. |
| FO | prefix | letters | Distrito de Forchheim | Baviera | sí | Asignado actualmente. |
| FOR | prefix | letters | Distrito de Spree-Neiße | Brandeburgo | sí | Derivado de Forst. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 19 de marzo de 2013. |
| FR | prefix | letters | Ciudad de Friburgo de Brisgovia / Distrito de Breisgau-Hochschwarzwald | Baden-Wurtemberg | sí | Utilizado por la ciudad y el distrito. |
| FRG | prefix | letters | Distrito de Freyung-Grafenau | Baviera | sí | Asignado actualmente. |
| FRI | prefix | letters | Distrito de Friesland | Baja Sajonia | sí | Asignado actualmente. |
| FRW | prefix | letters | Distrito de Märkisch-Oderland | Brandeburgo | sí | Derivado de Bad Freienwalde. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 18 de marzo de 2013. |
| FS | prefix | letters | Distrito de Freising | Baviera | sí | Asignado actualmente. |
| FT | prefix | letters | Ciudad de Frankenthal (Pfalz) | Renania-Palatinado | sí | En proceso de retirada para el antiguo distrito (tramitación: autoridades de matriculación de Bad Dürkheim y del Rhein-Pfalz-Kreis). |
| FTL | prefix | letters | Distrito de Sächsische Schweiz-Osterzgebirge | Sajonia | sí | Derivado de Freital. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 12 de noviembre de 2012. |
| FÜ | prefix | letters | Ciudad de Fürth / Distrito de Fürth | Baviera | sí | Utilizado por la ciudad y el distrito. |
| FÜS | prefix | letters | Distrito de Ostallgäu | Baviera | sí | Derivado de Füssen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10 de julio de 2013. |
| FW | prefix | letters | Distrito de Oder-Spree | Brandeburgo | sí | Derivado de Fürstenwalde. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 1 de septiembre de 2017. |
| FZ | prefix | letters | Schwalm-Eder-Kreis | Hessen | sí | Derivado de Fritzlar. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 16 de marzo de 2015. |
| G | prefix | letters | Ciudad de Gera | Turingia | sí | En proceso de retirada para el antiguo distrito (tramitación: autoridad de matriculación de Greiz). |
| GA | prefix | letters | Altmarkkreis Salzwedel | Sajonia-Anhalt | sí | Derivado de Gardelegen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27 de noviembre de 2012. |
| GAN | prefix | letters | Distrito de Northeim | Baja Sajonia | sí | Derivado de Gandersheim. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 15 de noviembre de 2012. |
| GAP | prefix | letters | Distrito de Garmisch-Partenkirchen | Baviera | sí | Asignado actualmente. |
| GC | prefix | letters | Distrito de Zwickau | Sajonia | sí | Derivado de Glauchau. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 9 de noviembre de 2012. |
| GD | prefix | letters | Ostalbkreis | Baden-Wurtemberg | sí | Derivado de Gmünd. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 25 de febrero de 2013. |
| GDB | prefix | letters | Distrito de Nordwestmecklenburg sin la ciudad de Wismar | Mecklemburgo-Pomerania Occidental | sí | Derivado de Gadebusch. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 2 de abril de 2013. |
| GE | prefix | letters | Ciudad de Gelsenkirchen | Renania del Norte-Westfalia | sí | Asignado actualmente. |
| GEL | prefix | letters | Distrito de Kleve | Renania del Norte-Westfalia | sí | Derivado de Geldern. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10 de junio de 2014. |
| GEM | prefix | letters | Distrito de Gemünden am Main | Baviera | no | En proceso de retirada (ya no se asigna desde el 4 de agosto de 1974); tramitación: autoridad de matriculación de Main-Spessart. |
| GEO | prefix | letters | Distrito de Haßberge / Distrito de Schweinfurt | Baviera | sí | Derivado de Gerolzhofen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10 de julio de 2013. Utilizado por varios distritos de matriculación. |
| GER | prefix | letters | Distrito de Germersheim | Renania-Palatinado | sí | Asignado actualmente. |
| GF | prefix | letters | Distrito de Gifhorn | Baja Sajonia | sí | Asignado actualmente. |
| GG | prefix | letters | Distrito de Groß-Gerau | Hessen | sí | Asignado actualmente. |
| GHA | prefix | letters | Distrito de Leipzig | Sajonia | sí | Derivado de Geithain. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 9 de noviembre de 2012. |
| GHC | prefix | letters | Distrito de Wittenberg | Sajonia-Anhalt | sí | Derivado de Gräfenhainichen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27 de noviembre de 2012. |
| GI | prefix | letters | Distrito de Gießen | Hessen | sí | Asignado actualmente. |
| GK | prefix | letters | Distrito de Heinsberg | Renania del Norte-Westfalia | sí | Derivado de Geilenkirchen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 2 de septiembre de 2013. |
| GL | prefix | letters | Rheinisch-Bergischer Kreis | Renania del Norte-Westfalia | sí | Derivado de Gladbach. |
| GLA | prefix | letters | Distrito de Recklinghausen | Renania del Norte-Westfalia | sí | Derivado de Gladbeck. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 13 de noviembre de 2012. |
| GM | prefix | letters | Oberbergischer Kreis | Renania del Norte-Westfalia | sí | Derivado de Gummersbach. |
| GMN | prefix | letters | Distrito de Vorpommern-Rügen sin la ciudad de Stralsund | Mecklemburgo-Pomerania Occidental | sí | Derivado de Grimmen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 15 de marzo de 2013. |
| GN | prefix | letters | Main-Kinzig-Kreis | Hessen | sí | Derivado de Gelnhausen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 2 de enero de 2013. |
| GNT | prefix | letters | Distrito de Jerichower Land | Sajonia-Anhalt | sí | Derivado de Genthin. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27 de noviembre de 2012. |
| GÖ | prefix | letters | Distrito de Gotinga | Baja Sajonia | sí | Válido para la ciudad y el distrito de Gotinga. |
| GOA | prefix | letters | Rhein-Hunsrück-Kreis | Renania-Palatinado | sí | Derivado de Sankt Goar. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 15 de noviembre de 2012. |
| GOH | prefix | letters | Rhein-Lahn-Kreis | Renania-Palatinado | sí | Derivado de Sankt Goarshausen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 8 de julio de 2013. |
| GP | prefix | letters | Distrito de Göppingen | Baden-Wurtemberg | sí | Asignado actualmente. |
| GR | prefix | letters | Distrito de Görlitz | Sajonia | sí | Asignado actualmente. |
| GRA | prefix | letters | Distrito de Freyung-Grafenau | Baviera | sí | Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10 de julio de 2013. |
| GRH | prefix | letters | Distrito de Meißen | Sajonia | sí | Derivado de Großenhain. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 9 de noviembre de 2012. |
| GRI | prefix | letters | Distrito de Rottal-Inn | Baviera | sí | Derivado de Griesbach. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10 de julio de 2013. |
| GRM | prefix | letters | Distrito de Leipzig | Sajonia | sí | Derivado de Grimma. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 9 de noviembre de 2012. |
| GRS | prefix | letters | Distrito de Gransee | Brandeburgo | no | En proceso de retirada (ya no se asigna desde el 1 de enero de 1994); tramitación: autoridad de matriculación de Oberhavel. |
| GRZ | prefix | letters | Distrito de Greiz | Turingia | sí | Asignado actualmente. |
| GS | prefix | letters | Distrito de Goslar | Baja Sajonia | sí | Asignado actualmente. |
| GT | prefix | letters | Distrito de Gütersloh | Renania del Norte-Westfalia | sí | Asignado actualmente. |
| GTH | prefix | letters | Distrito de Gotha | Turingia | sí | Asignado actualmente. |
| GÜ | prefix | letters | Distrito de Rostock | Mecklemburgo-Pomerania Occidental | sí | Derivado de Güstrow. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 18 de marzo de 2013. |
| GUB | prefix | letters | Distrito de Spree-Neiße | Brandeburgo | sí | Derivado de Guben. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 19 de marzo de 2013. |
| GUN | prefix | letters | Distrito de Weißenburg-Gunzenhausen | Baviera | sí | Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10 de julio de 2013. |
| GV | prefix | letters | Rhein-Kreis Neuss | Renania del Norte-Westfalia | sí | Derivado de Grevenbroich. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 19 de agosto de 2015. |
| GVM | prefix | letters | Distrito de Nordwestmecklenburg sin la ciudad de Wismar | Mecklemburgo-Pomerania Occidental | sí | Derivado de Grevesmühlen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 2 de abril de 2013. |
| GW | prefix | letters | Distrito de Vorpommern-Greifswald sin la ciudad de Greifswald | Mecklemburgo-Pomerania Occidental | sí | Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 14 de marzo de 2013. |
| GZ | prefix | letters | Distrito de Günzburg | Baviera | sí | Asignado actualmente. |
| H | prefix | letters | Región de Hannover | Baja Sajonia | sí | Asignado actualmente. |
| HA | prefix | letters | Ciudad de Hagen | Renania del Norte-Westfalia | sí | Asignado actualmente. |
| HAB | prefix | letters | Distrito de Bad Kissingen | Baviera | sí | Derivado de Hammelburg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10 de julio de 2013. |
| HAL | prefix | letters | Ciudad de Halle (Saale) | Sajonia-Anhalt | sí | Asignado actualmente. |
| HAM | prefix | letters | Ciudad de Hamm | Renania del Norte-Westfalia | sí | Asignado actualmente. |
| HAS | prefix | letters | Distrito de Haßberge | Baviera | sí | Derivado de Haßfurt. |
| HB | prefix | letters | Ciudad de Bremen / Ciudad de Bremerhaven | Bremen | sí | Derivado de Hansestadt Bremen. Utilizado por varios distritos de matriculación. Bremerhaven utiliza su propio rango de números. |
| HBN | prefix | letters | Distrito de Hildburghausen | Turingia | sí | Asignado actualmente. |
| HBS | prefix | letters | Distrito de Harz | Sajonia-Anhalt | sí | Derivado de Halberstadt. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27 de noviembre de 2012. |
| HC | prefix | letters | Distrito de Mittelsachsen | Sajonia | sí | Derivado de Hainichen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 9 de noviembre de 2012. |
| HCH | prefix | letters | Distrito de Freudenstadt / Zollernalbkreis | Baden-Wurtemberg | sí | Derivado de Hechingen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 25 de febrero de 2013. Utilizado por varios distritos de matriculación. |
| HD | prefix | letters | Ciudad de Heidelberg / Rhein-Neckar-Kreis | Baden-Wurtemberg | sí | Utilizado por la ciudad y el distrito. |
| HDH | prefix | letters | Distrito de Heidenheim | Baden-Wurtemberg | sí | Asignado actualmente. |
| HDL | prefix | letters | Distrito de Börde | Sajonia-Anhalt | sí | Derivado de Haldensleben. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27 de noviembre de 2012. |
| HE | prefix | letters | Distrito de Helmstedt | Baja Sajonia | sí | Asignado actualmente. |
| HEB | prefix | letters | Distrito de Nürnberger Land | Baviera | sí | Derivado de Hersbruck. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 15 de julio de 2013. |
| HEF | prefix | letters | Distrito de Hersfeld-Rotenburg | Hessen | sí | Asignado actualmente. |
| HEI | prefix | letters | Distrito de Dithmarschen | Schleswig-Holstein | sí | Derivado de Heide. |
| HER | prefix | letters | Ciudad de Herne | Renania del Norte-Westfalia | sí | Asignado actualmente. |
| HET | prefix | letters | Distrito de Mansfeld-Südharz | Sajonia-Anhalt | sí | Derivado de Hettstedt. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27 de noviembre de 2012. |
| HF | prefix | letters | Distrito de Herford | Renania del Norte-Westfalia | sí | Asignado actualmente. |
| HG | prefix | letters | Hochtaunuskreis | Hessen | sí | Derivado de Bad Homburg. |
| HGN | prefix | letters | Distrito de Ludwigslust-Parchim | Mecklemburgo-Pomerania Occidental | sí | Derivado de Hagenow. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 1 de agosto de 2013. |
| HGW | prefix | letters | Ciudad de Greifswald | Mecklemburgo-Pomerania Occidental | sí | Derivado de Hansestadt Greifswald. |
| HH | prefix | letters | Ciudad Libre y Hanseática de Hamburgo | Hamburgo | sí | Asignado actualmente. |
| HHM | prefix | letters | Burgenlandkreis | Sajonia-Anhalt | sí | Derivado de Hohenmölsen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27 de noviembre de 2012. |
| HI | prefix | letters | Distrito de Hildesheim | Baja Sajonia | sí | Asignado actualmente. |
| HIG | prefix | letters | Distrito de Eichsfeld | Turingia | sí | Derivado de Heiligenstadt. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 29 de noviembre de 2012. |
| HIP | prefix | letters | Distrito de Roth | Baviera | sí | Derivado de Hilpoltstein. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 11 de julio de 2013. |
| HK | prefix | letters | Distrito de Heidekreis | Baja Sajonia | sí | Asignado actualmente. |
| HL | prefix | letters | Ciudad de Lübeck | Schleswig-Holstein | sí | Derivado de Hansestadt Lübeck. |
| HM | prefix | letters | Distrito de Hameln-Pyrmont | Baja Sajonia | sí | Asignado actualmente. |
| HMÜ | prefix | letters | Distrito de Gotinga sin la ciudad de Gotinga | Baja Sajonia | sí | Derivado de Hann. Münden. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 15 de noviembre de 2012. |
| HN | prefix | letters | Ciudad de Heilbronn / Distrito de Heilbronn | Baden-Wurtemberg | sí | Utilizado por la ciudad y el distrito. |
| HO | prefix | letters | Ciudad de Hof / Distrito de Hof | Baviera | sí | Utilizado por la ciudad y el distrito. |
| HOG | prefix | letters | Distrito de Kassel | Hessen | sí | Derivado de Hofgeismar. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 2 de enero de 2013. |
| HOH | prefix | letters | Distrito de Haßberge | Baviera | sí | Derivado de Hofheim. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 1 de abril de 2014. |
| HOL | prefix | letters | Distrito de Holzminden | Baja Sajonia | sí | Asignado actualmente. |
| HOM | prefix | letters | Saarpfalz-Kreis sin la ciudad de St. Ingbert | Sarre | sí | Derivado de Homburg. |
| HOR | prefix | letters | Distrito de Freudenstadt | Baden-Wurtemberg | sí | Derivado de Horb. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 2 de diciembre de 2013. |
| HÖS | prefix | letters | Distrito de Erlangen-Höchstadt | Baviera | sí | Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 2 de febrero de 2015. |
| HOT | prefix | letters | Distrito de Zwickau | Sajonia | sí | Derivado de Hohenstein. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 9 de noviembre de 2012. |
| HP | prefix | letters | Distrito de Bergstraße | Hessen | sí | Derivado de Heppenheim. |
| HR | prefix | letters | Schwalm-Eder-Kreis | Hessen | sí | Derivado de Homberg. |
| HRO | prefix | letters | Ciudad de Rostock | Mecklemburgo-Pomerania Occidental | sí | Derivado de Hansestadt Rostock. |
| HS | prefix | letters | Distrito de Heinsberg | Renania del Norte-Westfalia | sí | Asignado actualmente. |
| HSK | prefix | letters | Hochsauerlandkreis | Renania del Norte-Westfalia | sí | Asignado actualmente. |
| HST | prefix | letters | Ciudad de Stralsund | Mecklemburgo-Pomerania Occidental | sí | Derivado de Hansestadt Stralsund. En proceso de retirada para el antiguo distrito (tramitación: autoridad de matriculación de Vorpommern-Rügen). |
| HU | prefix | letters | Ciudad de Hanau / Main-Kinzig-Kreis | Hessen | sí | Utilizado por la ciudad y el distrito. Hanau es una ciudad independiente desde el 1 de enero de 2026. |
| HÜN | prefix | letters | Distrito de Hünfeld | Hessen | no | En proceso de retirada (ya no se asigna desde el 1 de agosto de 1972); tramitación: autoridad de matriculación de Fulda. |
| HUS | prefix | letters | Distrito de Husum | Schleswig-Holstein | no | En proceso de retirada (ya no se asigna desde el 26 de abril de 1970); tramitación: autoridad de matriculación de Nordfriesland. |
| HV | prefix | letters | Distrito de Stendal | Sajonia-Anhalt | sí | Derivado de Havelberg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27 de noviembre de 2012. |
| HVL | prefix | letters | Distrito de Havelland | Brandeburgo | sí | Asignado actualmente. |
| HW | prefix | letters | Distrito de Halle (Westfalen) | Renania del Norte-Westfalia | no | En proceso de retirada (ya no se asigna desde el 1 de enero de 1973); tramitación: autoridad de matriculación de Gütersloh. |
| HWI | prefix | letters | Ciudad de Wismar | Mecklemburgo-Pomerania Occidental | sí | Derivado de Hansestadt Wismar. |
| HX | prefix | letters | Distrito de Höxter | Renania del Norte-Westfalia | sí | Asignado actualmente. |
| HY | prefix | letters | Distrito de Bautzen | Sajonia | sí | Derivado de Hoyerswerda. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 9 de noviembre de 2012. |
| HZ | prefix | letters | Distrito de Harz | Sajonia-Anhalt | sí | Además, en proceso de retirada para el antiguo distrito de Herzberg (tramitación: Elbe-Elster). |
| IGB | prefix | letters | Ciudad de St. Ingbert | Sarre | sí | Asignado actualmente. |
| IK | prefix | letters | Ilm-Kreis | Turingia | sí | Asignado actualmente. |
| IL | prefix | letters | Ilm-Kreis | Turingia | sí | Derivado de Ilmenau. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 29 de noviembre de 2012. |
| ILL | prefix | letters | Distrito de Neu-Ulm | Baviera | sí | Derivado de Illertissen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10 de julio de 2013. |
| IN | prefix | letters | Ciudad de Ingolstadt | Baviera | sí | En proceso de retirada para el antiguo distrito (tramitación: autoridad de matriculación de Eichstätt). |
| IS | prefix | letters | Ciudad de Iserlohn / Distrito de Iserlohn | Renania del Norte-Westfalia | no | En proceso de retirada (ya no se asigna desde el 1 de enero de 1975); tramitación: autoridad de matriculación del Märkischer Kreis. |
| IZ | prefix | letters | Distrito de Steinburg | Schleswig-Holstein | sí | Derivado de Itzehoe. |
| J | prefix | letters | Ciudad de Jena | Turingia | sí | En proceso de retirada para el antiguo distrito (tramitación: autoridad de matriculación de Saale-Holzland-Kreis). |
| JB | prefix | letters | Distrito de Teltow-Fläming | Brandeburgo | sí | Derivado de Jüterbog. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 3 de marzo de 2025. |
| JE | prefix | letters | Distrito de Wittenberg | Sajonia-Anhalt | sí | Derivado de Jessen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27 de noviembre de 2012. |
| JEV | prefix | letters | Distrito de Friesland (Jever) | Baja Sajonia | no | En proceso de retirada (ya no se asigna desde el 5 de abril de 1978); tramitación: autoridad de matriculación de Friesland. |
| JL | prefix | letters | Distrito de Jerichower Land | Sajonia-Anhalt | sí | Asignado actualmente. |
| JÜL | prefix | letters | Distrito de Düren | Renania del Norte-Westfalia | sí | Derivado de Jülich. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 17 de noviembre de 2012. |
| K | prefix | letters | Ciudad de Colonia | Renania del Norte-Westfalia | sí | Asignado actualmente. |
| KA | prefix | letters | Ciudad de Karlsruhe / Distrito de Karlsruhe | Baden-Wurtemberg | sí | Utilizado por la ciudad y el distrito. |
| KAR | prefix | letters | Distrito de Karlstadt / Distrito de Main-Spessart | Baviera | no | En proceso de retirada (ya no se asigna desde el 12 de febrero de 1979); tramitación: autoridad de matriculación de Main-Spessart. |
| KB | prefix | letters | Distrito de Waldeck-Frankenberg | Hessen | sí | Derivado de Korbach. |
| KC | prefix | letters | Distrito de Kronach | Baviera | sí | Asignado actualmente. |
| KE | prefix | letters | Ciudad de Kempten (Allgäu) | Baviera | sí | En proceso de retirada para el antiguo distrito (tramitación: autoridad de matriculación de Oberallgäu). |
| KEH | prefix | letters | Distrito de Kelheim | Baviera | sí | Asignado actualmente. |
| KEL | prefix | letters | Ortenaukreis | Baden-Wurtemberg | sí | Derivado de Kehl. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 31 de marzo de 2014. |
| KEM | prefix | letters | Distrito de Bayreuth / Distrito de Tirschenreuth | Baviera | sí | Derivado de Kemnath. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10 de julio de 2013. Utilizado por varios distritos de matriculación. |
| KF | prefix | letters | Ciudad de Kaufbeuren | Baviera | sí | En proceso de retirada para el antiguo distrito (tramitación: autoridad de matriculación de Ostallgäu). |
| KG | prefix | letters | Distrito de Bad Kissingen | Baviera | sí | Asignado actualmente. |
| KH | prefix | letters | Distrito de Bad Kreuznach | Renania-Palatinado | sí | Asignado actualmente. |
| KI | prefix | letters | Ciudad de Kiel | Schleswig-Holstein | sí | Asignado actualmente. |
| KIB | prefix | letters | Donnersbergkreis | Renania-Palatinado | sí | Derivado de Kirchheimbolanden. |
| KK | prefix | letters | Distrito de Viersen | Renania del Norte-Westfalia | sí | Derivado de Kempen, Krefeld. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 2 de marzo de 2015. |
| KL | prefix | letters | Ciudad de Kaiserslautern / Distrito de Kaiserslautern | Renania-Palatinado | sí | Utilizado por la ciudad y el distrito. |
| KLE | prefix | letters | Distrito de Kleve | Renania del Norte-Westfalia | sí | Asignado actualmente. |
| KLZ | prefix | letters | Altmarkkreis Salzwedel | Sajonia-Anhalt | sí | Derivado de Klötze. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27 de noviembre de 2012. |
| KM | prefix | letters | Distrito de Bautzen | Sajonia | sí | Derivado de Kamenz. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 9 de noviembre de 2012. |
| KN | prefix | letters | Distrito de Constanza sin el municipio de Büsingen am Hochrhein | Baden-Wurtemberg | sí | Asignado actualmente. |
| KO | prefix | letters | Ciudad de Coblenza | Renania-Palatinado | sí | En proceso de retirada para el antiguo distrito (tramitación: autoridad de matriculación de Mayen-Koblenz). |
| KÖN | prefix | letters | Distrito de Rhön-Grabfeld | Baviera | sí | Derivado de Bad Königshofen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10 de julio de 2013. |
| KÖT | prefix | letters | Distrito de Anhalt-Bitterfeld | Sajonia-Anhalt | sí | Derivado de Köthen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27 de noviembre de 2012. |
| KÖZ | prefix | letters | Distrito de Cham | Baviera | sí | Derivado de Kötzting. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10 de julio de 2013. |
| KR | prefix | letters | Ciudad de Krefeld | Renania del Norte-Westfalia | sí | Asignado actualmente. |
| KRU | prefix | letters | Distrito de Günzburg | Baviera | sí | Derivado de Krumbach. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 13 de julio de 2013. |
| KS | prefix | letters | Ciudad de Kassel / Distrito de Kassel | Hessen | sí | Utilizado por la ciudad y el distrito. |
| KT | prefix | letters | Distrito de Kitzingen | Baviera | sí | Asignado actualmente. |
| KU | prefix | letters | Distrito de Kulmbach | Baviera | sí | Asignado actualmente. |
| KÜN | prefix | letters | Hohenlohekreis | Baden-Wurtemberg | sí | Derivado de Künzelsau. |
| KUS | prefix | letters | Distrito de Kusel | Renania-Palatinado | sí | Asignado actualmente. |
| KW | prefix | letters | Distrito de Dahme-Spreewald | Brandeburgo | sí | Derivado de Königs Wusterhausen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 2 de julio de 2015. |
| KY | prefix | letters | Distrito de Ostprignitz-Ruppin | Brandeburgo | sí | Derivado de Kyritz. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 18 de marzo de 2013. |
| KYF | prefix | letters | Kyffhäuserkreis | Turingia | sí | Asignado actualmente. |
| L | prefix | letters | Ciudad de Leipzig / Distrito de Leipzig | Sajonia | sí | Utilizado por la ciudad y el distrito. Además, en proceso de retirada como antiguo código del Lahn-Dill-Kreis (tramitación: Gießen y Lahn-Dill-Kreis). |
| LA | prefix | letters | Ciudad de Landshut / Distrito de Landshut | Baviera | sí | Utilizado por la ciudad y el distrito. |
| LAN | prefix | letters | Distrito de Dingolfing-Landau | Baviera | sí | Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 1 de marzo de 2017. |
| LAT | prefix | letters | Distrito de Lauterbach | Hessen | no | En proceso de retirada (ya no se asigna desde el 12 de febrero de 1979); tramitación: autoridad de matriculación del Vogelsbergkreis. |
| LAU | prefix | letters | Distrito de Nürnberger Land | Baviera | sí | Derivado de Lauf. |
| LB | prefix | letters | Distrito de Ludwigsburg | Baden-Wurtemberg | sí | Asignado actualmente. |
| LBS | prefix | letters | Saale-Orla-Kreis | Turingia | sí | Derivado de Lobenstein. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 29 de noviembre de 2012. |
| LBZ | prefix | letters | Distrito de Ludwigslust-Parchim | Mecklemburgo-Pomerania Occidental | sí | Derivado de Lübz. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 1 de agosto de 2013. |
| LC | prefix | letters | Distrito de Dahme-Spreewald | Brandeburgo | sí | Derivado de Luckau. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 2 de julio de 2015. |
| LD | prefix | letters | Ciudad de Landau in der Pfalz | Renania-Palatinado | sí | En proceso de retirada para el antiguo distrito (tramitación: autoridad de matriculación de Südliche Weinstraße). |
| LDK | prefix | letters | Lahn-Dill-Kreis | Hessen | sí | Asignado actualmente. |
| LDS | prefix | letters | Distrito de Dahme-Spreewald | Brandeburgo | sí | Asignado actualmente. |
| LE | prefix | letters | Distrito de Lippe | Renania del Norte-Westfalia | sí | Derivado de Lemgo. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 25 de abril de 2026. |
| LEO | prefix | letters | Distrito de Böblingen | Baden-Wurtemberg | sí | Derivado de Leonberg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 25 de febrero de 2013. |
| LER | prefix | letters | Distrito de Leer | Baja Sajonia | sí | Asignado actualmente. |
| LEV | prefix | letters | Ciudad de Leverkusen | Renania del Norte-Westfalia | sí | Asignado actualmente. |
| LF | prefix | letters | Distrito de Altötting / Distrito de Berchtesgadener Land / Distrito de Traunstein | Baviera | sí | Derivado de Laufen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 15 de septiembre de 2016. Utilizado por varios distritos de matriculación. |
| LG | prefix | letters | Distrito de Lüneburg | Baja Sajonia | sí | Asignado actualmente. |
| LH | prefix | letters | Distrito de Coesfeld / Distrito de Unna | Renania del Norte-Westfalia | sí | Derivado de Lüdinghausen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 16 de mayo de 2014. Utilizado por varios distritos de matriculación. |
| LI | prefix | letters | Distrito de Lindau (Bodensee) | Baviera | sí | Asignado actualmente. |
| LIB | prefix | letters | Distrito de Elbe-Elster | Brandeburgo | sí | Derivado de Bad Liebenwerda. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 29 de mayo de 2013. |
| LIF | prefix | letters | Distrito de Lichtenfels | Baviera | sí | Asignado actualmente. |
| LIN | prefix | letters | Distrito de Lingen | Baja Sajonia | no | En proceso de retirada (ya no se asigna desde el 5 de abril de 1978); tramitación: autoridad de matriculación de Emsland. |
| LIP | prefix | letters | Distrito de Lippe | Renania del Norte-Westfalia | sí | Asignado actualmente. |
| LK | prefix | letters | Distrito de Minden-Lübbecke | Renania del Norte-Westfalia | sí | Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10 de mayo de 2025. |
| LL | prefix | letters | Distrito de Landsberg am Lech | Baviera | sí | Asignado actualmente. |
| LM | prefix | letters | Distrito de Limburg-Weilburg | Hessen | sí | Asignado actualmente. |
| LN | prefix | letters | Distrito de Dahme-Spreewald | Brandeburgo | sí | Derivado de Lübben. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 2 de julio de 2015. |
| LÖ | prefix | letters | Distrito de Lörrach | Baden-Wurtemberg | sí | Asignado actualmente. |
| LÖB | prefix | letters | Distrito de Görlitz | Sajonia | sí | Derivado de Löbau. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 9 de noviembre de 2012. |
| LOH | prefix | letters | Distrito de Lohr am Main | Baviera | no | En proceso de retirada (ya no se asigna desde el 4 de agosto de 1974); tramitación: autoridad de matriculación de Main-Spessart. |
| LOS | prefix | letters | Distrito de Oder-Spree | Brandeburgo | sí | Asignado actualmente. |
| LP | prefix | letters | Distrito de Soest | Renania del Norte-Westfalia | sí | Derivado de Lippstadt. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 3 de diciembre de 2012. |
| LR | prefix | letters | Ortenaukreis | Baden-Wurtemberg | sí | Derivado de Lahr. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 31 de marzo de 2014. |
| LRO | prefix | letters | Distrito de Rostock | Mecklemburgo-Pomerania Occidental | sí | Asignado actualmente. |
| LS | prefix | letters | Märkischer Kreis | Renania del Norte-Westfalia | no | En proceso de retirada (ya no se asigna desde el 12 de febrero de 1979); tramitación: autoridad de matriculación del Märkischer Kreis. |
| LSZ | prefix | letters | Unstrut-Hainich-Kreis | Turingia | sí | Derivado de Bad Langensalza. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 29 de noviembre de 2012. |
| LU | prefix | letters | Ciudad de Ludwigshafen am Rhein | Renania-Palatinado | sí | En proceso de retirada para el antiguo distrito (tramitación: autoridad de matriculación de Rhein-Pfalz-Kreis). |
| LÜD | prefix | letters | Ciudad de Lüdenscheid / Distrito de Lüdenscheid | Renania del Norte-Westfalia | no | En proceso de retirada (ya no se asigna desde el 1 de enero de 1975); tramitación: autoridad de matriculación del Märkischer Kreis. |
| LUK | prefix | letters | Distrito de Teltow-Fläming | Brandeburgo | sí | Derivado de Luckenwalde. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 3 de marzo de 2025. |
| LÜN | prefix | letters | Distrito de Unna | Renania del Norte-Westfalia | sí | Derivado de Lünen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 24 de noviembre de 2012. |
| LUP | prefix | letters | Distrito de Ludwigslust-Parchim | Mecklemburgo-Pomerania Occidental | sí | Asignado actualmente. |
| LWL | prefix | letters | Distrito de Ludwigslust-Parchim | Mecklemburgo-Pomerania Occidental | sí | Puede elegirse desde el 1 de agosto de 2013 en el marco de la liberalización de las placas de matrícula. |
| M | prefix | letters | Ciudad de Múnich / Distrito de Múnich | Baviera | sí | Utilizado por la ciudad y el distrito. |
| MA | prefix | letters | Ciudad de Mannheim | Baden-Wurtemberg | sí | En proceso de retirada para el antiguo distrito (tramitación: autoridad de matriculación de Rhein-Neckar-Kreis). |
| MAB | prefix | letters | Erzgebirgskreis | Sajonia | sí | Derivado de Marienberg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 9 de noviembre de 2012. |
| MAI | prefix | letters | Distrito de Kelheim / Distrito de Landshut | Baviera | sí | Derivado de Mainburg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10 de julio de 2013. Utilizado por varios distritos de matriculación. |
| MAK | prefix | letters | Distrito de Wunsiedel im Fichtelgebirge | Baviera | sí | Derivado de Marktredwitz. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10 de julio de 2013. |
| MAL | prefix | letters | Distrito de Landshut / Distrito de Straubing-Bogen | Baviera | sí | Derivado de Mallersdorf. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 25 de julio de 2014. Utilizado por varios distritos de matriculación. |
| MAR | prefix | letters | Distrito de Marktheidenfeld | Baviera | no | En proceso de retirada (ya no se asigna desde el 4 de agosto de 1974); tramitación: autoridad de matriculación de Main-Spessart. |
| MB | prefix | letters | Distrito de Miesbach | Baviera | sí | Asignado actualmente. |
| MC | prefix | letters | Distrito de Mecklenburgische Seenplatte sin la ciudad de Neubrandenburg | Mecklemburgo-Pomerania Occidental | sí | Derivado de Malchin. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 18 de marzo de 2013. |
| MD | prefix | letters | Ciudad de Magdeburgo | Sajonia-Anhalt | sí | Asignado actualmente. |
| ME | prefix | letters | Distrito de Mettmann | Renania del Norte-Westfalia | sí | Asignado actualmente. |
| MED | prefix | letters | Distrito de Dithmarschen | Schleswig-Holstein | sí | Derivado de Meldorf. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 20 de abril de 2015. |
| MEG | prefix | letters | Schwalm-Eder-Kreis | Hessen | sí | Derivado de Melsungen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 16 de marzo de 2015. |
| MEI | prefix | letters | Distrito de Meißen | Sajonia | sí | Asignado actualmente. |
| MEK | prefix | letters | Erzgebirgskreis | Sajonia | sí | Derivado de Mittlerer Erzgebirgskreis. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 9 de noviembre de 2012. |
| MEL | prefix | letters | Distrito de Osnabrück | Baja Sajonia | sí | Derivado de Melle. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 11 de junio de 2018. |
| MEP | prefix | letters | Distrito de Meppen | Baja Sajonia | no | En proceso de retirada (ya no se asigna desde el 5 de abril de 1978); tramitación: autoridad de matriculación de Emsland. |
| MER | prefix | letters | Saalekreis | Sajonia-Anhalt | sí | Derivado de Merseburg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27 de noviembre de 2012. |
| MES | prefix | letters | Distrito de Meschede / Hochsauerlandkreis | Renania del Norte-Westfalia | no | En proceso de retirada (ya no se asigna desde el 12 de febrero de 1979); tramitación: autoridad de matriculación del Hochsauerlandkreis. |
| MET | prefix | letters | Distrito de Rhön-Grabfeld | Baviera | sí | Derivado de Mellrichstadt. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10 de julio de 2013. |
| MG | prefix | letters | Ciudad de Mönchengladbach | Renania del Norte-Westfalia | sí | Asignado actualmente. |
| MGH | prefix | letters | Main-Tauber-Kreis | Baden-Wurtemberg | sí | Derivado de Bad Mergentheim. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 7 de enero de 2014. |
| MGN | prefix | letters | Distrito de Schmalkalden-Meiningen | Turingia | sí | Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 29 de noviembre de 2012. |
| MH | prefix | letters | Ciudad de Mülheim an der Ruhr | Renania del Norte-Westfalia | sí | Asignado actualmente. |
| MHL | prefix | letters | Unstrut-Hainich-Kreis | Turingia | sí | Derivado de Mühlhausen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 29 de noviembre de 2012. |
| MI | prefix | letters | Distrito de Minden-Lübbecke | Renania del Norte-Westfalia | sí | Asignado actualmente. |
| MIL | prefix | letters | Distrito de Miltenberg | Baviera | sí | Asignado actualmente. |
| MK | prefix | letters | Märkischer Kreis | Renania del Norte-Westfalia | sí | Asignado actualmente. |
| MKK | prefix | letters | Main-Kinzig-Kreis | Hessen | sí | Asignado actualmente. |
| ML | prefix | letters | Distrito de Mansfeld-Südharz | Sajonia-Anhalt | sí | Derivado de Mansfelder Land. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27 de noviembre de 2012. |
| MM | prefix | letters | Ciudad de Memmingen | Baviera | sí | En proceso de retirada para el antiguo distrito (tramitación: autoridad de matriculación de Unterallgäu). |
| MN | prefix | letters | Distrito de Unterallgäu | Baviera | sí | Derivado de Mindelheim. |
| MO | prefix | letters | Distrito de Wesel | Renania del Norte-Westfalia | sí | Derivado de Moers. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 3 de diciembre de 2012. |
| MOD | prefix | letters | Distrito de Ostallgäu | Baviera | sí | Derivado de Marktoberdorf. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10 de julio de 2013. |
| MOL | prefix | letters | Distrito de Märkisch-Oderland | Brandeburgo | sí | Asignado actualmente. |
| MON | prefix | letters | Región urbana de Aquisgrán / Distrito de Düren | Renania del Norte-Westfalia | sí | Derivado de Monschau. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 2 de julio de 2013. Utilizado por varios distritos de matriculación. |
| MOS | prefix | letters | Neckar-Odenwald-Kreis | Baden-Wurtemberg | sí | Derivado de Mosbach. |
| MQ | prefix | letters | Saalekreis | Sajonia-Anhalt | sí | Derivado de Merseburg, Querfurt. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27 de noviembre de 2012. |
| MR | prefix | letters | Distrito de Marburg-Biedenkopf | Hessen | sí | Asignado actualmente. |
| MS | prefix | letters | Ciudad de Münster | Renania del Norte-Westfalia | sí | Asignado actualmente. |
| MSE | prefix | letters | Distrito de Mecklenburgische Seenplatte sin la ciudad de Neubrandenburg | Mecklemburgo-Pomerania Occidental | sí | Asignado actualmente. |
| MSH | prefix | letters | Distrito de Mansfeld-Südharz | Sajonia-Anhalt | sí | Asignado actualmente. |
| MSP | prefix | letters | Distrito de Main-Spessart | Baviera | sí | Asignado actualmente. |
| MST | prefix | letters | Distrito de Mecklenburgische Seenplatte sin la ciudad de Neubrandenburg | Mecklemburgo-Pomerania Occidental | sí | Derivado de Mecklenburg-Strelitz. Puede elegirse desde el 22 de julio de 2013 en el marco de la liberalización de las placas de matrícula. |
| MT | prefix | letters | Unterwesterwaldkreis (Montabaur) / Westerwaldkreis | Renania-Palatinado | no | En proceso de retirada (ya no se asigna desde el 12 de febrero de 1979); tramitación: autoridad de matriculación del Westerwaldkreis. |
| MTK | prefix | letters | Main-Taunus-Kreis | Hessen | sí | Asignado actualmente. |
| MTL | prefix | letters | Distrito de Leipzig | Sajonia | sí | Derivado de Muldental. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 9 de noviembre de 2012. |
| MU | prefix | letters | Distrito de Múnich | Baviera | sí | Nuevo código («Münchner Umland»), asignado como placa personalizada desde el 19 de enero de 2026. |
| MÜ | prefix | letters | Distrito de Mühldorf am Inn | Baviera | sí | Asignado actualmente. |
| MÜB | prefix | letters | Distrito de Bayreuth / Distrito de Hof | Baviera | sí | Derivado de Münchberg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10 de julio de 2013. Utilizado por varios distritos de matriculación. |
| MUC | prefix | letters | Ciudad de Múnich | Baviera | sí | Segundo código de la ciudad de Múnich, asignado desde diciembre de 2023. |
| MÜL | prefix | letters | Distrito de Breisgau-Hochschwarzwald | Baden-Wurtemberg | sí | Derivado de Müllheim. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 2 de octubre de 2023. |
| MÜN | prefix | letters | Distrito de Münsingen | Baden-Wurtemberg | no | En proceso de retirada (ya no se asigna desde el 1 de enero de 1973); tramitación: autoridad de matriculación de Reutlingen. |
| MÜR | prefix | letters | Distrito de Mecklenburgische Seenplatte sin la ciudad de Neubrandenburg | Mecklemburgo-Pomerania Occidental | sí | Derivado de Müritz. Puede elegirse desde el 22 de julio de 2013 en el marco de la liberalización de las placas de matrícula. |
| MW | prefix | letters | Distrito de Mittelsachsen | Sajonia | sí | Derivado de Mittweida. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 9 de noviembre de 2012. |
| MY | prefix | letters | Distrito de Mayen-Koblenz | Renania-Palatinado | sí | Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 6 de mayo de 2013. |
| MYK | prefix | letters | Distrito de Mayen-Koblenz | Renania-Palatinado | sí | Asignado actualmente. |
| MZ | prefix | letters | Ciudad de Maguncia / Distrito de Mainz-Bingen | Renania-Palatinado | sí | Utilizado por la ciudad y el distrito. |
| MZG | prefix | letters | Distrito de Merzig-Wadern | Sarre | sí | Asignado actualmente. |
| N | prefix | letters | Ciudad de Núremberg / Distrito de Nürnberger Land | Baviera | sí | Utilizado por la ciudad y el distrito. |
| NAB | prefix | letters | Distrito de Amberg-Sulzbach / Distrito de Schwandorf | Baviera | sí | Derivado de Nabburg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 12 de julio de 2013. Utilizado por varios distritos de matriculación. |
| NAI | prefix | letters | Distrito de Hof | Baviera | sí | Derivado de Naila. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 4 de agosto de 2014. |
| NAU | prefix | letters | Distrito de Havelland | Brandeburgo | sí | Derivado de Nauen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 4 de enero de 2016. |
| NB | prefix | letters | Ciudad de Neubrandenburg | Mecklemburgo-Pomerania Occidental | sí | En proceso de retirada para el antiguo distrito (tramitación: autoridad de matriculación de Mecklenburg-Strelitz). |
| ND | prefix | letters | Distrito de Neuburg-Schrobenhausen | Baviera | sí | Derivado de Neuburg an der Donau. |
| NDH | prefix | letters | Distrito de Nordhausen | Turingia | sí | Asignado actualmente. |
| NE | prefix | letters | Rhein-Kreis Neuss | Renania del Norte-Westfalia | sí | Asignado actualmente. |
| NEA | prefix | letters | Distrito de Neustadt an der Aisch-Bad Windsheim | Baviera | sí | Asignado actualmente. |
| NEB | prefix | letters | Burgenlandkreis | Sajonia-Anhalt | sí | Derivado de Nebra. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27 de noviembre de 2012. |
| NEC | prefix | letters | Ciudad de Coburg / Distrito de Coburg | Baviera | sí | Derivado de Neustadt bei Coburg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10 de julio de 2013. Utilizado por la ciudad y el distrito. Asignado por el Zweckverband Zulassungsstelle Coburg. |
| NEN | prefix | letters | Distrito de Schwandorf | Baviera | sí | Derivado de Neunburg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10 de julio de 2013. |
| NES | prefix | letters | Distrito de Rhön-Grabfeld | Baviera | sí | Derivado de Neustadt an der Saale. |
| NEU | prefix | letters | Distrito de Breisgau-Hochschwarzwald | Baden-Wurtemberg | sí | Derivado de Neustadt. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 2 de octubre de 2023. |
| NEW | prefix | letters | Distrito de Neustadt an der Waldnaab | Baviera | sí | Asignado actualmente. |
| NF | prefix | letters | Distrito de Nordfriesland | Schleswig-Holstein | sí | Asignado actualmente. |
| NH | prefix | letters | Distrito de Sonneberg | Turingia | sí | Derivado de Neuhaus. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 29 de noviembre de 2012. |
| NI | prefix | letters | Distrito de Nienburg/Weser | Baja Sajonia | sí | Asignado actualmente. |
| NIB | prefix | letters | Distrito de Südtondern | Schleswig-Holstein | no | En proceso de retirada (ya no se asigna desde el 26 de abril de 1970); tramitación: autoridad de matriculación de Nordfriesland. |
| NK | prefix | letters | Distrito de Neunkirchen | Sarre | sí | Asignado actualmente. |
| NM | prefix | letters | Distrito de Neumarkt in der Oberpfalz | Baviera | sí | Asignado actualmente. |
| NMB | prefix | letters | Burgenlandkreis | Sajonia-Anhalt | sí | Derivado de Naumburg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27 de noviembre de 2012. |
| NMS | prefix | letters | Ciudad de Neumünster | Schleswig-Holstein | sí | Asignado actualmente. |
| NÖ | prefix | letters | Distrito de Donau-Ries | Baviera | sí | Derivado de Nördlingen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10 de julio de 2013. |
| NOH | prefix | letters | Distrito de Grafschaft Bentheim | Baja Sajonia | sí | Derivado de Nordhorn. |
| NOL | prefix | letters | Distrito de Görlitz | Sajonia | sí | Derivado de Niederschlesische Oberlausitz. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 9 de noviembre de 2012. |
| NOM | prefix | letters | Distrito de Northeim | Baja Sajonia | sí | Asignado actualmente. |
| NOR | prefix | letters | Distrito de Aurich | Baja Sajonia | sí | Derivado de Norden. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 15 de noviembre de 2012. |
| NP | prefix | letters | Distrito de Ostprignitz-Ruppin | Brandeburgo | sí | Derivado de Neuruppin. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 18 de marzo de 2013. |
| NR | prefix | letters | Distrito de Neuwied | Renania-Palatinado | sí | Derivado de Neuwied am Rhein. |
| NRÜ | prefix | letters | Distrito de Neustadt am Rübenberge | Baja Sajonia | no | En proceso de retirada (ya no se asigna desde el 1 de marzo de 1974); tramitación: autoridad de matriculación de la región de Hannover. Reintroducción anunciada en la región de Hannover (prevista para 2027), aún no asignado. |
| NT | prefix | letters | Distrito de Esslingen | Baden-Wurtemberg | sí | Derivado de Nürtingen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10 de noviembre de 2014. |
| NU | prefix | letters | Distrito de Neu-Ulm | Baviera | sí | Asignado actualmente. |
| NVP | prefix | letters | Distrito de Vorpommern-Rügen sin la ciudad de Stralsund | Mecklemburgo-Pomerania Occidental | sí | Derivado de Nordvorpommern. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 15 de marzo de 2013. |
| NW | prefix | letters | Ciudad de Neustadt an der Weinstraße | Renania-Palatinado | sí | En proceso de retirada para el antiguo distrito (tramitación: autoridad de matriculación de Bad Dürkheim). |
| NWM | prefix | letters | Distrito de Nordwestmecklenburg sin la ciudad de Wismar | Mecklemburgo-Pomerania Occidental | sí | Asignado actualmente. |
| NY | prefix | letters | Distrito de Görlitz | Sajonia | sí | Derivado de Niesky. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 9 de noviembre de 2012. |
| NZ | prefix | letters | Distrito de Mecklenburgische Seenplatte sin la ciudad de Neubrandenburg | Mecklemburgo-Pomerania Occidental | sí | Derivado de Neustrelitz. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 18 de marzo de 2013. |
| OA | prefix | letters | Distrito de Oberallgäu | Baviera | sí | Asignado actualmente. |
| OAL | prefix | letters | Distrito de Ostallgäu | Baviera | sí | Asignado actualmente. |
| OB | prefix | letters | Ciudad de Oberhausen | Renania del Norte-Westfalia | sí | Asignado actualmente. |
| OBB | prefix | letters | Distrito de Miltenberg | Baviera | sí | Derivado de Obernburg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 15 de enero de 2018. |
| OBG | prefix | letters | Distrito de Stendal | Sajonia-Anhalt | sí | Derivado de Osterburg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27 de noviembre de 2012. |
| OC | prefix | letters | Distrito de Börde | Sajonia-Anhalt | sí | Derivado de Oschersleben. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27 de noviembre de 2012. |
| OCH | prefix | letters | Distrito de Wurzburgo | Baviera | sí | Derivado de Ochsenfurt. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10 de julio de 2013. |
| OD | prefix | letters | Distrito de Stormarn | Schleswig-Holstein | sí | Derivado de Bad Oldesloe. |
| OE | prefix | letters | Distrito de Olpe | Renania del Norte-Westfalia | sí | Asignado actualmente. |
| OF | prefix | letters | Ciudad de Offenbach am Main / Distrito de Offenbach | Hessen | sí | Utilizado por la ciudad y el distrito. |
| OG | prefix | letters | Ortenaukreis | Baden-Wurtemberg | sí | Derivado de Offenburg. |
| OH | prefix | letters | Distrito de Ostholstein | Schleswig-Holstein | sí | Asignado actualmente. |
| OHA | prefix | letters | Distrito de Gotinga sin la ciudad de Gotinga | Baja Sajonia | sí | Derivado de Osterode am Harz. Puede elegirse desde el 1 de noviembre de 2016 en el marco de la liberalización de las placas de matrícula. |
| ÖHR | prefix | letters | Hohenlohekreis | Baden-Wurtemberg | sí | Derivado de Öhringen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10 de febrero de 2015. |
| OHV | prefix | letters | Distrito de Oberhavel | Brandeburgo | sí | Asignado actualmente. |
| OHZ | prefix | letters | Distrito de Osterholz | Baja Sajonia | sí | Asignado actualmente. |
| OK | prefix | letters | Distrito de Börde | Sajonia-Anhalt | sí | Derivado de Ohrekreis. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27 de noviembre de 2012. |
| OL | prefix | letters | Ciudad de Oldenburg / Distrito de Oldenburg | Baja Sajonia | sí | Utilizado por la ciudad y el distrito. |
| OLD | prefix | letters | Distrito de Oldenburg in Holstein | Schleswig-Holstein | no | En proceso de retirada (ya no se asigna desde el 26 de abril de 1970); tramitación: autoridad de matriculación de Ostholstein. |
| OP | prefix | letters | Ciudad de Leverkusen | Renania del Norte-Westfalia | sí | Derivado de Opladen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 3 de agosto de 2015. |
| OPR | prefix | letters | Distrito de Ostprignitz-Ruppin | Brandeburgo | sí | Asignado actualmente. |
| OR | prefix | letters | Distrito de Oranienburg | Brandeburgo | no | En proceso de retirada (ya no se asigna desde el 1 de enero de 1994); tramitación: autoridad de matriculación de Oberhavel. |
| OS | prefix | letters | Ciudad de Osnabrück / Distrito de Osnabrück | Baja Sajonia | sí | Utilizado por la ciudad y el distrito. |
| OSL | prefix | letters | Distrito de Oberspreewald-Lausitz | Brandeburgo | sí | Asignado actualmente. |
| OTT | prefix | letters | Distrito de Land Hadeln | Baja Sajonia | no | En proceso de retirada (ya no se asigna desde el 5 de abril de 1978); tramitación: autoridad de matriculación de Cuxhaven. |
| OTW | prefix | letters | Distrito de Neunkirchen | Sarre | sí | Derivado de Ottweiler. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 18 de octubre de 2021. |
| OVI | prefix | letters | Distrito de Schwandorf | Baviera | sí | Derivado de Oberviechtach. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10 de julio de 2013. |
| OVL | prefix | letters | Vogtlandkreis | Sajonia | sí | Derivado de Obervogtland. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 9 de noviembre de 2012. |
| OVP | prefix | letters | Distrito de Vorpommern-Greifswald | Mecklemburgo-Pomerania Occidental | no | Sigue establecido según el KBA, pero no se asigna. Antiguo código del distrito de Ostvorpommern, en proceso de retirada. |
| OZ | prefix | letters | Distrito de Nordsachsen | Sajonia | sí | Derivado de Oschatz. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 9 de noviembre de 2012. |
| P | prefix | letters | Ciudad de Potsdam | Brandeburgo | sí | En proceso de retirada para el antiguo distrito (tramitación: autoridad de matriculación de Potsdam-Mittelmark). |
| PA | prefix | letters | Ciudad de Passau / Distrito de Passau | Baviera | sí | Utilizado por la ciudad y el distrito. |
| PAF | prefix | letters | Distrito de Pfaffenhofen an der Ilm | Baviera | sí | Asignado actualmente. |
| PAN | prefix | letters | Distrito de Rottal-Inn | Baviera | sí | Derivado de Pfarrkirchen. |
| PAR | prefix | letters | Distrito de Kelheim / Distrito de Neumarkt in der Oberpfalz | Baviera | sí | Derivado de Parsberg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10 de julio de 2013. Utilizado por varios distritos de matriculación. |
| PB | prefix | letters | Distrito de Paderborn | Renania del Norte-Westfalia | sí | Asignado actualmente. |
| PCH | prefix | letters | Distrito de Ludwigslust-Parchim | Mecklemburgo-Pomerania Occidental | sí | Puede elegirse desde el 1 de agosto de 2013 en el marco de la liberalización de las placas de matrícula. |
| PE | prefix | letters | Distrito de Peine | Baja Sajonia | sí | Asignado actualmente. |
| PEG | prefix | letters | Distrito de Bayreuth / Distrito de Forchheim / Distrito de Nürnberger Land | Baviera | sí | Derivado de Pegnitz. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10 de julio de 2013. Utilizado por varios distritos de matriculación. |
| PER | prefix | letters | Distrito de Perleberg | Brandeburgo | no | En proceso de retirada (ya no se asigna desde el 1 de enero de 1994); tramitación: autoridad de matriculación de Prignitz. |
| PF | prefix | letters | Ciudad de Pforzheim / Enzkreis | Baden-Wurtemberg | sí | Utilizado por la ciudad y el distrito. |
| PI | prefix | letters | Distrito de Pinneberg | Schleswig-Holstein | sí | Asignado actualmente. |
| PIR | prefix | letters | Distrito de Sächsische Schweiz-Osterzgebirge | Sajonia | sí | Derivado de Pirna. |
| PK | prefix | letters | Distrito de Pritzwalk | Brandeburgo | no | En proceso de retirada (ya no se asigna desde el 1 de enero de 1994); tramitación: autoridad de matriculación de Prignitz. |
| PL | prefix | letters | Vogtlandkreis | Sajonia | sí | Derivado de Plauen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 9 de noviembre de 2012. |
| PLÖ | prefix | letters | Distrito de Plön | Schleswig-Holstein | sí | Asignado actualmente. |
| PM | prefix | letters | Distrito de Potsdam-Mittelmark | Brandeburgo | sí | Asignado actualmente. |
| PN | prefix | letters | Saale-Orla-Kreis | Turingia | sí | Derivado de Pößneck. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 29 de noviembre de 2012. |
| PR | prefix | letters | Distrito de Prignitz | Brandeburgo | sí | Asignado actualmente. |
| PRÜ | prefix | letters | Eifelkreis Bitburg-Prüm | Renania-Palatinado | sí | Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 14 de noviembre de 2012. |
| PS | prefix | letters | Ciudad de Pirmasens / Distrito de Südwestpfalz | Renania-Palatinado | sí | Utilizado por la ciudad y el distrito. |
| PW | prefix | letters | Distrito de Vorpommern-Greifswald sin la ciudad de Greifswald | Mecklemburgo-Pomerania Occidental | sí | Derivado de Pasewalk. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 14 de marzo de 2013. |
| PZ | prefix | letters | Distrito de Uckermark | Brandeburgo | sí | Derivado de Prenzlau. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 3 de abril de 2014. |
| QFT | prefix | letters | Saalekreis | Sajonia-Anhalt | sí | Derivado de Querfurt. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27 de noviembre de 2012. |
| QLB | prefix | letters | Distrito de Harz | Sajonia-Anhalt | sí | Derivado de Quedlinburg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27 de noviembre de 2012. |
| R | prefix | letters | Ciudad de Ratisbona / Distrito de Ratisbona | Baviera | sí | Utilizado por la ciudad y el distrito. |
| RA | prefix | letters | Distrito de Rastatt | Baden-Wurtemberg | sí | Asignado actualmente. |
| RC | prefix | letters | Vogtlandkreis | Sajonia | sí | Derivado de Reichenbach. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 9 de noviembre de 2012. |
| RD | prefix | letters | Distrito de Rendsburg-Eckernförde | Schleswig-Holstein | sí | Asignado actualmente. |
| RDG | prefix | letters | Distrito de Vorpommern-Rügen sin la ciudad de Stralsund | Mecklemburgo-Pomerania Occidental | sí | Derivado de Ribnitz-Damgarten. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 15 de marzo de 2013. |
| RE | prefix | letters | Distrito de Recklinghausen | Renania del Norte-Westfalia | sí | Asignado actualmente. |
| REG | prefix | letters | Distrito de Regen | Baviera | sí | Asignado actualmente. |
| REH | prefix | letters | Distrito de Hof / Distrito de Wunsiedel im Fichtelgebirge | Baviera | sí | Derivado de Rehau. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10 de julio de 2013. Utilizado por varios distritos de matriculación. |
| REI | prefix | letters | Distrito de Berchtesgadener Land | Baviera | sí | Derivado de Bad Reichenhall. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 15 de septiembre de 2016. |
| RG | prefix | letters | Distrito de Meißen | Sajonia | sí | Derivado de Riesa, Großenhain. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 9 de noviembre de 2012. |
| RH | prefix | letters | Distrito de Roth | Baviera | sí | Asignado actualmente. |
| RI | prefix | letters | Distrito de Schaumburg | Baja Sajonia | sí | Derivado de Rinteln. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 15 de noviembre de 2012. |
| RID | prefix | letters | Distrito de Kelheim | Baviera | sí | Derivado de Riedenburg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10 de julio de 2013. |
| RIE | prefix | letters | Distrito de Meißen | Sajonia | sí | Derivado de Riesa. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 9 de noviembre de 2012. |
| RL | prefix | letters | Distrito de Mittelsachsen | Sajonia | sí | Derivado de Rochlitz. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 9 de noviembre de 2012. |
| RM | prefix | letters | Distrito de Mecklenburgische Seenplatte sin la ciudad de Neubrandenburg | Mecklemburgo-Pomerania Occidental | sí | Derivado de Röbel/Müritz. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 18 de marzo de 2013. |
| RN | prefix | letters | Distrito de Havelland | Brandeburgo | sí | Derivado de Rathenow. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 4 de enero de 2016. |
| RO | prefix | letters | Ciudad de Rosenheim / Distrito de Rosenheim | Baviera | sí | Utilizado por la ciudad y el distrito. |
| ROD | prefix | letters | Distrito de Cham / Distrito de Schwandorf | Baviera | sí | Derivado de Roding. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10 de julio de 2013. Utilizado por varios distritos de matriculación. |
| ROF | prefix | letters | Distrito de Hersfeld-Rotenburg | Hessen | sí | Derivado de Rotenburg an der Fulda. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 1 de agosto de 2013. |
| ROK | prefix | letters | Donnersbergkreis | Renania-Palatinado | sí | Derivado de Rockenhausen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 15 de julio de 2013. |
| ROL | prefix | letters | Distrito de Kelheim / Distrito de Landshut | Baviera | sí | Derivado de Rottenburg an der Laaber. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10 de julio de 2013. Utilizado por varios distritos de matriculación. |
| ROS | prefix | letters | Distrito de Rostock | Mecklemburgo-Pomerania Occidental | sí | Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 18 de marzo de 2013. |
| ROT | prefix | letters | Distrito de Ansbach | Baviera | sí | Derivado de Rothenburg ob der Tauber. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10 de julio de 2013. |
| ROW | prefix | letters | Distrito de Rotenburg (Wümme) | Baja Sajonia | sí | Asignado actualmente. |
| RP | prefix | letters | Rhein-Pfalz-Kreis | Renania-Palatinado | sí | Asignado actualmente. |
| RS | prefix | letters | Ciudad de Remscheid | Renania del Norte-Westfalia | sí | Asignado actualmente. |
| RSL | prefix | letters | Ciudad de Dessau-Roßlau | Sajonia-Anhalt | sí | Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27 de noviembre de 2012. |
| RT | prefix | letters | Distrito de Reutlingen | Baden-Wurtemberg | sí | Asignado actualmente. |
| RU | prefix | letters | Distrito de Saalfeld-Rudolstadt | Turingia | sí | Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 29 de noviembre de 2012. |
| RÜD | prefix | letters | Rheingau-Taunus-Kreis | Hessen | sí | Derivado de Rüdesheim. |
| RÜG | prefix | letters | Distrito de Vorpommern-Rügen sin la ciudad de Stralsund | Mecklemburgo-Pomerania Occidental | sí | Puede elegirse desde el 15 de marzo de 2013 en el marco de la liberalización de las placas de matrícula. |
| RV | prefix | letters | Distrito de Ravensburg | Baden-Wurtemberg | sí | Asignado actualmente. |
| RW | prefix | letters | Distrito de Rottweil | Baden-Wurtemberg | sí | Asignado actualmente. |
| RY | prefix | letters | Ciudad de Rheydt | Renania del Norte-Westfalia | no | En proceso de retirada (ya no se asigna desde el 1 de enero de 1975); tramitación: autoridad de matriculación de la ciudad de Mönchengladbach. |
| RZ | prefix | letters | Distrito de Herzogtum Lauenburg | Schleswig-Holstein | sí | Derivado de Ratzeburg. |
| S | prefix | letters | Ciudad de Stuttgart | Baden-Wurtemberg | sí | Asignado actualmente. |
| SAB | prefix | letters | Distrito de Trier-Saarburg | Renania-Palatinado | sí | Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 19 de noviembre de 2012. |
| SAD | prefix | letters | Distrito de Schwandorf | Baviera | sí | Asignado actualmente. |
| SÄK | prefix | letters | Distrito de Waldshut | Baden-Wurtemberg | sí | Derivado de Bad Säckingen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 15 de marzo de 2021. |
| SAN | prefix | letters | Distrito de Hof / Distrito de Kronach / Distrito de Kulmbach | Baviera | sí | Derivado de Stadtsteinach. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10 de julio de 2013. Utilizado por varios distritos de matriculación. |
| SAW | prefix | letters | Altmarkkreis Salzwedel | Sajonia-Anhalt | sí | Asignado actualmente. |
| SB | prefix | letters | Asociación Regional de Saarbrücken sin la ciudad de Völklingen | Sarre | sí | Asignado actualmente. |
| SBG | prefix | letters | Distrito de Vorpommern-Greifswald sin la ciudad de Greifswald | Mecklemburgo-Pomerania Occidental | sí | Derivado de Strasburg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10 de julio de 2013. |
| SBK | prefix | letters | Salzlandkreis | Sajonia-Anhalt | sí | Derivado de Schönebeck. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27 de noviembre de 2012. |
| SC | prefix | letters | Ciudad de Schwabach | Baviera | sí | En proceso de retirada para el antiguo distrito (tramitación: autoridad de matriculación de Roth). |
| SCZ | prefix | letters | Saale-Orla-Kreis | Turingia | sí | Derivado de Schleiz. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 29 de noviembre de 2012. |
| SDH | prefix | letters | Kyffhäuserkreis | Turingia | sí | Derivado de Sondershausen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 29 de noviembre de 2012. |
| SDL | prefix | letters | Distrito de Stendal | Sajonia-Anhalt | sí | Asignado actualmente. |
| SDT | prefix | letters | Distrito de Uckermark | Brandeburgo | sí | Derivado de Schwedt. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 3 de abril de 2014. |
| SE | prefix | letters | Distrito de Segeberg | Schleswig-Holstein | sí | Asignado actualmente. |
| SEB | prefix | letters | Distrito de Sächsische Schweiz-Osterzgebirge | Sajonia | sí | Derivado de Sebnitz. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 12 de noviembre de 2012. |
| SEE | prefix | letters | Distrito de Märkisch-Oderland | Brandeburgo | sí | Derivado de Seelow. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 18 de marzo de 2013. |
| SEF | prefix | letters | Distrito de Neustadt an der Aisch-Bad Windsheim | Baviera | sí | Derivado de Scheinfeld. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10 de julio de 2013. |
| SEL | prefix | letters | Distrito de Wunsiedel im Fichtelgebirge | Baviera | sí | Derivado de Selb. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10 de julio de 2013. |
| SF | prefix | letters | Distrito de Sonthofen / Distrito de Oberallgäu | Baviera | no | En proceso de retirada (ya no se asigna desde el 12 de febrero de 1979); tramitación: autoridad de matriculación de Oberallgäu. |
| SFA | prefix | letters | Distrito de Soltau-Fallingbostel | Baja Sajonia | no | En proceso de retirada (ya no se asigna desde el 1 de agosto de 2011); tramitación: autoridad de matriculación del Heidekreis. |
| SFB | prefix | letters | Distrito de Oberspreewald-Lausitz | Brandeburgo | sí | Derivado de Senftenberg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 15 de marzo de 2013. |
| SFT | prefix | letters | Salzlandkreis | Sajonia-Anhalt | sí | Derivado de Staßfurt. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27 de noviembre de 2012. |
| SG | prefix | letters | Ciudad de Solingen | Renania del Norte-Westfalia | sí | Asignado actualmente. |
| SGH | prefix | letters | Distrito de Mansfeld-Südharz | Sajonia-Anhalt | sí | Derivado de Sangerhausen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27 de noviembre de 2012. |
| SHA | prefix | letters | Distrito de Schwäbisch Hall | Baden-Wurtemberg | sí | Asignado actualmente. |
| SHG | prefix | letters | Distrito de Schaumburg | Baja Sajonia | sí | Derivado de Stadthagen. |
| SHK | prefix | letters | Saale-Holzland-Kreis | Turingia | sí | Asignado actualmente. |
| SHL | prefix | letters | Ciudad de Suhl | Turingia | sí | En proceso de retirada para el antiguo distrito (tramitación: autoridad de matriculación de Hildburghausen). |
| SI | prefix | letters | Distrito de Siegen-Wittgenstein | Renania del Norte-Westfalia | sí | Asignado actualmente. |
| SIG | prefix | letters | Distrito de Sigmaringen | Baden-Wurtemberg | sí | Asignado actualmente. |
| SIM | prefix | letters | Rhein-Hunsrück-Kreis | Renania-Palatinado | sí | Derivado de Simmern. |
| SK | prefix | letters | Saalekreis | Sajonia-Anhalt | sí | Asignado actualmente. |
| SL | prefix | letters | Distrito de Schleswig-Flensburg | Schleswig-Holstein | sí | Asignado actualmente. |
| SLE | prefix | letters | Distrito de Düren / Distrito de Euskirchen | Renania del Norte-Westfalia | sí | Derivado de Schleiden. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 20 de febrero de 2013. Utilizado por varios distritos de matriculación. |
| SLF | prefix | letters | Distrito de Saalfeld-Rudolstadt | Turingia | sí | Asignado actualmente. |
| SLG | prefix | letters | Distrito de Ravensburg / Distrito de Sigmaringen | Baden-Wurtemberg | sí | Derivado de Saulgau. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 22 de julio de 2020. Utilizado por varios distritos de matriculación. |
| SLK | prefix | letters | Salzlandkreis | Sajonia-Anhalt | sí | Asignado actualmente. |
| SLN | prefix | letters | Distrito de Altenburger Land | Turingia | sí | Derivado de Schmölln. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 29 de noviembre de 2012. |
| SLS | prefix | letters | Distrito de Saarlouis | Sarre | sí | Asignado actualmente. |
| SLÜ | prefix | letters | Main-Kinzig-Kreis | Hessen | sí | Derivado de Schlüchtern. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 2 de enero de 2013. |
| SLZ | prefix | letters | Wartburgkreis | Turingia | sí | Derivado de Bad Salzungen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 29 de noviembre de 2012. |
| SM | prefix | letters | Distrito de Schmalkalden-Meiningen | Turingia | sí | Asignado actualmente. |
| SMÜ | prefix | letters | Distrito de Augsburgo | Baviera | sí | Derivado de Schwabmünchen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 1 de marzo de 2017. |
| SN | prefix | letters | Ciudad de Schwerin | Mecklemburgo-Pomerania Occidental | sí | En proceso de retirada para el antiguo distrito (tramitación: autoridad de matriculación de Ludwigslust-Parchim). |
| SNH | prefix | letters | Rhein-Neckar-Kreis | Baden-Wurtemberg | sí | Derivado de Sinsheim. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 1 de octubre de 2026. |
| SO | prefix | letters | Distrito de Soest | Renania del Norte-Westfalia | sí | Asignado actualmente. |
| SOB | prefix | letters | Distrito de Neuburg-Schrobenhausen | Baviera | sí | Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10 de julio de 2013. |
| SOG | prefix | letters | Distrito de Weilheim-Schongau | Baviera | sí | Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 16 de septiembre de 2013. |
| SOK | prefix | letters | Saale-Orla-Kreis | Turingia | sí | Asignado actualmente. |
| SOL | prefix | letters | Distrito de Soltau | Baja Sajonia | no | En proceso de retirada (ya no se asigna desde el 5 de abril de 1978); tramitación: autoridad de matriculación del Heidekreis. |
| SÖM | prefix | letters | Distrito de Sömmerda | Turingia | sí | Asignado actualmente. |
| SON | prefix | letters | Distrito de Sonneberg | Turingia | sí | Asignado actualmente. |
| SP | prefix | letters | Ciudad de Espira | Renania-Palatinado | sí | En proceso de retirada para el antiguo distrito (tramitación: autoridad de matriculación de Rhein-Pfalz-Kreis). |
| SPB | prefix | letters | Distrito de Spree-Neiße | Brandeburgo | sí | Derivado de Spremberg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 19 de marzo de 2013. |
| SPN | prefix | letters | Distrito de Spree-Neiße | Brandeburgo | sí | Asignado actualmente. |
| SPR | prefix | letters | Distrito de Springe | Baja Sajonia | no | En proceso de retirada (ya no se asigna desde el 1 de marzo de 1974); tramitación: autoridad de matriculación de la región de Hannover. Reintroducción anunciada en la región de Hannover (prevista para 2027), aún no asignado. |
| SR | prefix | letters | Distrito de Straubing-Bogen / Ciudad de Straubing | Baviera | sí | Utilizado por la ciudad y el distrito. |
| SRB | prefix | letters | Distrito de Märkisch-Oderland | Brandeburgo | sí | Derivado de Strausberg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 18 de marzo de 2013. |
| SRO | prefix | letters | Saale-Holzland-Kreis | Turingia | sí | Derivado de Stadtroda. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 29 de noviembre de 2012. |
| ST | prefix | letters | Distrito de Steinfurt | Renania del Norte-Westfalia | sí | Asignado actualmente. |
| STA | prefix | letters | Distrito de Starnberg | Baviera | sí | Asignado actualmente. |
| STB | prefix | letters | Distrito de Ludwigslust-Parchim | Mecklemburgo-Pomerania Occidental | sí | Derivado de Sternberg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 1 de agosto de 2013. |
| STD | prefix | letters | Distrito de Stade | Baja Sajonia | sí | Asignado actualmente. |
| STE | prefix | letters | Distrito de Lichtenfels | Baviera | sí | Derivado de Staffelstein. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 16 de julio de 2013. |
| STH | prefix | letters | Distrito de Schaumburg-Lippe | Baja Sajonia | no | En proceso de retirada (ya no se asigna desde el 5 de abril de 1978); tramitación: autoridad de matriculación de Schaumburg. |
| STL | prefix | letters | Erzgebirgskreis | Sajonia | sí | Derivado de Stollberg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 9 de noviembre de 2012. |
| STO | prefix | letters | Distrito de Constanza / Distrito de Sigmaringen | Baden-Wurtemberg | sí | Derivado de Stockach. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 1 de marzo de 2021. Utilizado por varios distritos de matriculación. |
| SU | prefix | letters | Rhein-Sieg-Kreis | Renania del Norte-Westfalia | sí | Derivado de Siegburg. |
| SUL | prefix | letters | Distrito de Amberg-Sulzbach | Baviera | sí | Derivado de Sulzbach-Rosenberg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 12 de julio de 2013. |
| SÜW | prefix | letters | Distrito de Südliche Weinstraße | Renania-Palatinado | sí | Asignado actualmente. |
| SW | prefix | letters | Ciudad de Schweinfurt / Distrito de Schweinfurt | Baviera | sí | Utilizado por la ciudad y el distrito. |
| SWA | prefix | letters | Rheingau-Taunus-Kreis | Hessen | sí | Derivado de Schwalbach. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 15 de agosto de 2013. |
| SY | prefix | letters | Distrito de Diepholz | Baja Sajonia | sí | Derivado de Syke. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 23 de abril de 2018. |
| SZ | prefix | letters | Ciudad de Salzgitter | Baja Sajonia | sí | Asignado actualmente. |
| SZB | prefix | letters | Erzgebirgskreis | Sajonia | sí | Derivado de Schwarzenberg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 9 de noviembre de 2012. |
| TBB | prefix | letters | Main-Tauber-Kreis | Baden-Wurtemberg | sí | Derivado de Tauberbischofsheim. |
| TDO | prefix | letters | Distrito de Nordsachsen | Sajonia | sí | Derivado de Torgau, Delitzsch, Oschatz. |
| TE | prefix | letters | Distrito de Steinfurt | Renania del Norte-Westfalia | sí | Derivado de Tecklenburg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 3 de julio de 2013. |
| TET | prefix | letters | Distrito de Rostock | Mecklemburgo-Pomerania Occidental | sí | Derivado de Teterow. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 18 de marzo de 2013. |
| TF | prefix | letters | Distrito de Teltow-Fläming | Brandeburgo | sí | Asignado actualmente. |
| TG | prefix | letters | Distrito de Nordsachsen | Sajonia | sí | Derivado de Torgau. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 9 de noviembre de 2012. |
| TIR | prefix | letters | Distrito de Tirschenreuth | Baviera | sí | Asignado actualmente. |
| TO | prefix | letters | Distrito de Nordsachsen | Sajonia | sí | Derivado de Torgau, Oschatz. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 9 de noviembre de 2012. |
| TÖL | prefix | letters | Distrito de Bad Tölz-Wolfratshausen | Baviera | sí | Asignado actualmente. |
| TÖN | prefix | letters | Distrito de Eiderstedt | Schleswig-Holstein | no | En proceso de retirada (ya no se asigna desde el 26 de abril de 1970); tramitación: autoridad de matriculación de Nordfriesland. |
| TP | prefix | letters | Distrito de Uckermark | Brandeburgo | sí | Derivado de Templin. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 3 de abril de 2014. |
| TR | prefix | letters | Ciudad de Tréveris / Distrito de Trier-Saarburg | Renania-Palatinado | sí | Utilizado por la ciudad y el distrito. |
| TS | prefix | letters | Distrito de Traunstein | Baviera | sí | Asignado actualmente. |
| TT | prefix | letters | Bodenseekreis | Baden-Wurtemberg | sí | Derivado de Tettnang. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 3 de febrero de 2020. |
| TÜ | prefix | letters | Distrito de Tubinga | Baden-Wurtemberg | sí | Asignado actualmente. |
| TUT | prefix | letters | Distrito de Tuttlingen | Baden-Wurtemberg | sí | Asignado actualmente. |
| ÜB | prefix | letters | Bodenseekreis / Distrito de Ravensburg / Distrito de Sigmaringen | Baden-Wurtemberg | sí | Derivado de Überlingen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 3 de febrero de 2020. Utilizado por varios distritos de matriculación. |
| UE | prefix | letters | Distrito de Uelzen | Baja Sajonia | sí | Asignado actualmente. |
| UEM | prefix | letters | Distrito de Vorpommern-Greifswald sin la ciudad de Greifswald | Mecklemburgo-Pomerania Occidental | sí | Derivado de Ueckermünde. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 14 de marzo de 2013. |
| UER | prefix | letters | Distrito de Vorpommern-Greifswald | Mecklemburgo-Pomerania Occidental | no | Sigue establecido según el KBA, pero no se asigna. Antiguo código del distrito de Uecker-Randow, en proceso de retirada. |
| UFF | prefix | letters | Distrito de Neustadt an der Aisch-Bad Windsheim | Baviera | sí | Derivado de Uffenheim. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10 de julio de 2013. |
| UH | prefix | letters | Unstrut-Hainich-Kreis | Turingia | sí | Asignado actualmente. |
| UL | prefix | letters | Ciudad de Ulm / Alb-Donau-Kreis | Baden-Wurtemberg | sí | Utilizado por la ciudad y el distrito. |
| UM | prefix | letters | Distrito de Uckermark | Brandeburgo | sí | Asignado actualmente. |
| UN | prefix | letters | Distrito de Unna | Renania del Norte-Westfalia | sí | Asignado actualmente. |
| USI | prefix | letters | Hochtaunuskreis | Hessen | sí | Derivado de Usingen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 2 de enero de 2013. |
| V | prefix | letters | Vogtlandkreis | Sajonia | sí | Asignado actualmente. |
| VAI | prefix | letters | Distrito de Ludwigsburg | Baden-Wurtemberg | sí | Derivado de Vaihingen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 14 de julio de 2014. |
| VB | prefix | letters | Vogelsbergkreis | Hessen | sí | Asignado actualmente. |
| VEC | prefix | letters | Distrito de Vechta | Baja Sajonia | sí | Asignado actualmente. |
| VER | prefix | letters | Distrito de Verden | Baja Sajonia | sí | Asignado actualmente. |
| VG | prefix | letters | Distrito de Vorpommern-Greifswald | Mecklemburgo-Pomerania Occidental | sí | Asignado actualmente. |
| VIB | prefix | letters | Distrito de Landshut / Distrito de Mühldorf a.Inn / Distrito de Rottal-Inn | Baviera | sí | Derivado de Vilsbiburg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10 de julio de 2013. Utilizado por varios distritos de matriculación. |
| VIE | prefix | letters | Distrito de Viersen | Renania del Norte-Westfalia | sí | Asignado actualmente. |
| VIT | prefix | letters | Distrito de Regen | Baviera | sí | Derivado de Viechtach. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 1 de marzo de 2018. |
| VK | prefix | letters | Ciudad de Völklingen | Sarre | sí | Asignado actualmente. |
| VL | prefix | letters | Distrito de Villingen | Baden-Wurtemberg | no | En proceso de retirada (ya no se asigna desde el 1 de enero de 1972); tramitación: autoridad de matriculación del Schwarzwald-Baar-Kreis. |
| VOF | prefix | letters | Distrito de Vilshofen | Baviera | no | En proceso de retirada (ya no se asigna desde el 1 de mayo de 1973); tramitación: autoridades de matriculación de Passau y Deggendorf. |
| VOH | prefix | letters | Distrito de Neustadt an der Waldnaab | Baviera | sí | Derivado de Vohenstrauß. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10 de julio de 2013. |
| VR | prefix | letters | Distrito de Vorpommern-Rügen sin la ciudad de Stralsund | Mecklemburgo-Pomerania Occidental | sí | Asignado actualmente. |
| VS | prefix | letters | Schwarzwald-Baar-Kreis | Baden-Wurtemberg | sí | Derivado de Villingen-Schwenningen. |
| W | prefix | letters | Ciudad de Wuppertal | Renania del Norte-Westfalia | sí | Asignado actualmente. |
| WA | prefix | letters | Distrito de Waldeck-Frankenberg | Hessen | sí | Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 4 de noviembre de 2013. |
| WAF | prefix | letters | Distrito de Warendorf | Renania del Norte-Westfalia | sí | Asignado actualmente. |
| WAK | prefix | letters | Wartburgkreis | Turingia | sí | Asignado actualmente. |
| WAN | prefix | letters | Ciudad de Herne | Renania del Norte-Westfalia | sí | Derivado de Wanne. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 12 de diciembre de 2012. |
| WAR | prefix | letters | Distrito de Höxter | Renania del Norte-Westfalia | sí | Derivado de Warburg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 8 de noviembre de 2019. |
| WAT | prefix | letters | Ciudad de Bochum | Renania del Norte-Westfalia | sí | Derivado de Wattenscheid. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 14 de noviembre de 2012. |
| WB | prefix | letters | Distrito de Wittenberg | Sajonia-Anhalt | sí | Asignado actualmente. |
| WBG | prefix | letters | Ciudad de Wolfsburg | Baja Sajonia | no | Establecido según el KBA, pero no se asigna (Wolfsburg utiliza WOB). |
| WBS | prefix | letters | Distrito de Eichsfeld | Turingia | sí | Derivado de Worbis. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 29 de noviembre de 2012. |
| WD | prefix | letters | Distrito de Wiedenbrück | Renania del Norte-Westfalia | no | En proceso de retirada (ya no se asigna desde el 1 de enero de 1973); tramitación: autoridad de matriculación de Gütersloh. |
| WDA | prefix | letters | Distrito de Zwickau | Sajonia | sí | Derivado de Werdau. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 9 de noviembre de 2012. |
| WE | prefix | letters | Ciudad de Weimar | Turingia | sí | En proceso de retirada para el antiguo distrito (tramitación: autoridad de matriculación de Weimarer Land). |
| WEB | prefix | letters | Oberwesterwaldkreis | Renania-Palatinado | no | En proceso de retirada (ya no se asigna desde el 16 de marzo de 1974); tramitación: autoridad de matriculación del Westerwaldkreis. |
| WEG | prefix | letters | Distrito de Wegscheid | Baviera | no | En proceso de retirada (ya no se asigna desde el 1 de mayo de 1973); tramitación: autoridad de matriculación de Passau. |
| WEL | prefix | letters | Distrito de Limburg-Weilburg | Hessen | sí | Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 2 de enero de 2013. |
| WEM | prefix | letters | Distrito de Wesermünde | Baja Sajonia | no | En proceso de retirada (ya no se asigna desde el 5 de abril de 1978); tramitación: autoridad de matriculación de Cuxhaven. |
| WEN | prefix | letters | Ciudad de Weiden in der Oberpfalz | Baviera | sí | Asignado actualmente. |
| WER | prefix | letters | Distrito de Augsburgo / Distrito de Dillingen an der Donau | Baviera | sí | Derivado de Wertingen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10 de julio de 2013. Utilizado por varios distritos de matriculación. |
| WES | prefix | letters | Distrito de Wesel | Renania del Norte-Westfalia | sí | Asignado actualmente. |
| WF | prefix | letters | Distrito de Wolfenbüttel | Baja Sajonia | sí | Asignado actualmente. |
| WG | prefix | letters | Distrito de Ravensburg | Baden-Wurtemberg | sí | Derivado de Wangen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 22 de julio de 2020. |
| WHV | prefix | letters | Ciudad de Wilhelmshaven | Baja Sajonia | sí | Asignado actualmente. |
| WI | prefix | letters | Ciudad de Wiesbaden | Hessen | sí | Asignado actualmente. |
| WIL | prefix | letters | Distrito de Bernkastel-Wittlich | Renania-Palatinado | sí | Asignado actualmente. |
| WIS | prefix | letters | Distrito de Nordwestmecklenburg sin la ciudad de Wismar | Mecklemburgo-Pomerania Occidental | sí | Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 2 de abril de 2013. |
| WIT | prefix | letters | Ennepe-Ruhr-Kreis | Renania del Norte-Westfalia | sí | Derivado de Witten. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 14 de noviembre de 2012. |
| WIZ | prefix | letters | Werra-Meißner-Kreis | Hessen | sí | Derivado de Witzenhausen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 16 de septiembre de 2013. |
| WK | prefix | letters | Distrito de Ostprignitz-Ruppin | Brandeburgo | sí | Derivado de Wittstock. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 18 de marzo de 2013. |
| WL | prefix | letters | Distrito de Harburg | Baja Sajonia | sí | Derivado de Winsen (Luhe). |
| WLG | prefix | letters | Distrito de Vorpommern-Greifswald sin la ciudad de Greifswald | Mecklemburgo-Pomerania Occidental | sí | Derivado de Wolgast. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 14 de marzo de 2013. |
| WM | prefix | letters | Distrito de Weilheim-Schongau | Baviera | sí | Asignado actualmente. |
| WMS | prefix | letters | Distrito de Börde | Sajonia-Anhalt | sí | Derivado de Wolmirstedt. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27 de noviembre de 2012. |
| WN | prefix | letters | Rems-Murr-Kreis | Baden-Wurtemberg | sí | Derivado de Waiblingen. |
| WND | prefix | letters | Distrito de St. Wendel | Sarre | sí | Asignado actualmente. |
| WO | prefix | letters | Ciudad de Worms | Renania-Palatinado | sí | Asignado actualmente. |
| WOB | prefix | letters | Ciudad de Wolfsburg | Baja Sajonia | sí | Asignado actualmente. |
| WOH | prefix | letters | Distrito de Kassel | Hessen | sí | Derivado de Wolfhagen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 2 de enero de 2013. |
| WOL | prefix | letters | Distrito de Freudenstadt / Ortenaukreis | Baden-Wurtemberg | sí | Derivado de Wolfach. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 31 de marzo de 2014. Utilizado por varios distritos de matriculación. |
| WOR | prefix | letters | Distrito de Bad Tölz-Wolfratshausen / Distrito de Múnich / Distrito de Starnberg | Baviera | sí | Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10 de julio de 2013. Utilizado por varios distritos de matriculación. |
| WOS | prefix | letters | Distrito de Freyung-Grafenau | Baviera | sí | Derivado de Wolfstein. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10 de julio de 2013. |
| WR | prefix | letters | Distrito de Harz | Sajonia-Anhalt | sí | Derivado de Wernigerode. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27 de noviembre de 2012. |
| WRN | prefix | letters | Distrito de Mecklenburgische Seenplatte sin la ciudad de Neubrandenburg | Mecklemburgo-Pomerania Occidental | sí | Derivado de Waren. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 18 de marzo de 2013. |
| WS | prefix | letters | Distrito de Mühldorf a.Inn / Distrito de Rosenheim | Baviera | sí | Derivado de Wasserburg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10 de julio de 2013. Utilizado por varios distritos de matriculación. |
| WSF | prefix | letters | Burgenlandkreis | Sajonia-Anhalt | sí | Derivado de Weißenfels. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27 de noviembre de 2012. |
| WST | prefix | letters | Distrito de Ammerland | Baja Sajonia | sí | Derivado de Westerstede. |
| WSW | prefix | letters | Distrito de Görlitz | Sajonia | sí | Derivado de Weißwasser. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 9 de noviembre de 2012. |
| WT | prefix | letters | Distrito de Waldshut | Baden-Wurtemberg | sí | Asignado actualmente. |
| WTL | prefix | letters | Distrito de Osnabrück | Baja Sajonia | sí | Derivado de Wittlage. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 11 de junio de 2018. |
| WTM | prefix | letters | Distrito de Wittmund | Baja Sajonia | sí | Asignado actualmente. |
| WÜ | prefix | letters | Ciudad de Wurzburgo / Distrito de Wurzburgo | Baviera | sí | Utilizado por la ciudad y el distrito. |
| WUG | prefix | letters | Distrito de Weißenburg-Gunzenhausen | Baviera | sí | Asignado actualmente. |
| WÜM | prefix | letters | Distrito de Cham | Baviera | sí | Derivado de Waldmünchen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10 de julio de 2013. |
| WUN | prefix | letters | Distrito de Wunsiedel im Fichtelgebirge | Baviera | sí | Asignado actualmente. |
| WUR | prefix | letters | Distrito de Leipzig | Sajonia | sí | Derivado de Wurzen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 9 de noviembre de 2012. |
| WW | prefix | letters | Westerwaldkreis | Renania-Palatinado | sí | Asignado actualmente. |
| WZ | prefix | letters | Lahn-Dill-Kreis | Hessen | sí | Derivado de Wetzlar. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 1 de julio de 2012. |
| WZL | prefix | letters | Distrito de Börde | Sajonia-Anhalt | sí | Derivado de Wanzleben. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27 de noviembre de 2012. |
| Z | prefix | letters | Distrito de Zwickau | Sajonia | sí | Asignado actualmente. |
| ZE | prefix | letters | Distrito de Anhalt-Bitterfeld | Sajonia-Anhalt | sí | Derivado de Zerbst. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27 de noviembre de 2012. |
| ZEL | prefix | letters | Distrito de Cochem-Zell | Renania-Palatinado | sí | Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 15 de noviembre de 2012. |
| ZI | prefix | letters | Distrito de Görlitz | Sajonia | sí | Derivado de Zittau. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 9 de noviembre de 2012. |
| ZIG | prefix | letters | Schwalm-Eder-Kreis | Hessen | sí | Derivado de Ziegenhain. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 16 de marzo de 2015. |
| ZP | prefix | letters | Erzgebirgskreis | Sajonia | sí | Derivado de Zschopau. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 9 de noviembre de 2012. |
| ZR | prefix | letters | Distrito de Greiz | Turingia | sí | Derivado de Zeulenroda. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 29 de noviembre de 2012. |
| ZS | prefix | letters | Distrito de Teltow-Fläming | Brandeburgo | sí | Derivado de Zossen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 3 de marzo de 2025. |
| ZW | prefix | letters | Ciudad de Zweibrücken / Distrito de Südwestpfalz | Renania-Palatinado | sí | Utilizado por la ciudad y el distrito. |
| ZZ | prefix | letters | Burgenlandkreis | Sajonia-Anhalt | sí | Derivado de Zeitz. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27 de noviembre de 2012. |
