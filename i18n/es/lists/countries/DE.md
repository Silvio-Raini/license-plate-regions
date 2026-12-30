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

- Inactivos: 52 códigos en proceso de retirada, además de OVP, UER y WBG (establecidos según el KBA, pero no asignados).
- 28 códigos activos están además en proceso de retirada en un antiguo distrito (p. ej., AM, C, L, HZ). Esto se indica en `notes`.

## Modelado

- Un objeto por código. Cuando hay varios distritos, figuran en `region_name` separados por « / »; en el caso de BK, también figuran dos estados federados en `parent_region`.
- No están registradas las supresiones anteriores, en determinados distritos antiguos, de un código que hoy sigue activo (salvo las mencionadas por el KBA).

## Casos especiales

- SNH: de nuevo activo desde el 01.10.2026 (todavía en proceso de retirada en la lista del KBA del 16.04.2026).
- VIB: se ha añadido el distrito de Mühldorf a.Inn (asignación documentada desde el 02.01.2019; falta en la lista del KBA).
- MU (distrito de Múnich, desde el 19.01.2026) y MUC (ciudad de Múnich) son códigos nuevos.
- BU, SPR, NRÜ: regreso anunciado para 2027 en la Region Hannover; todavía `is_active: false`.

## Excluidos

- Placas federales, de los estados federados, policiales, militares y diplomáticas (BD, BP, BW, BWL, BYL, BBL, HEL, LSA, LSN, MVL, NL, NRW, RPL, SAL, SH, THL, THW, X, Y, 0).
- ROH (Rotenburg in Hannover): todas las placas se canjearon en 1995.
- Placas anteriores a 1956 y placas de la RDA.
- «AG»: registro vacío en una lista de Wikipedia, sin constancia.

## Lagunas

- No fue posible consultar la lista más reciente del KBA (datos del 05.12.2026). Se utilizó el texto de la edición del 16.04.2026; solo la sección A se comparó con la versión del 05.12.2026 (idéntica).
- Los datos sobre reintroducción y supresión, así como «Derivado de», proceden únicamente de Wikipedia.

## Fuentes

# Fuentes DE (consultadas el 30.12.2026)

## Oficial

- KBA, «Kfz-Kennzeichen und auslaufende Kennzeichen in Deutschland», datos del 16.04.2026: https://www.kba.de/SharedDocs/Downloads/DE/Presse/kfz_kennzeichenliste_faltblatt.pdf?__blob=publicationFile&v=24
- KBA, vista general de la A a la Z, datos del 05.12.2026 (solo se pudo consultar la sección A): https://www.kba.de/DE/Service/Kennzeichen/kennzeichen_node.html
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
| A | prefix | letters | Stadt Augsburg / Landkreis Augsburg | Bayern | sí | Utilizado por la ciudad y el distrito. |
| AA | prefix | letters | Ostalbkreis | Baden-Württemberg | sí | Derivado de Aalen. |
| AB | prefix | letters | Stadt Aschaffenburg / Landkreis Aschaffenburg | Bayern | sí | Utilizado por la ciudad y el distrito. |
| ABG | prefix | letters | Landkreis Altenburger Land | Thüringen | sí | Asignado actualmente. |
| ABI | prefix | letters | Landkreis Anhalt-Bitterfeld | Sachsen-Anhalt | sí | Asignado actualmente. |
| AC | prefix | letters | Städteregion Aachen | Nordrhein-Westfalen | sí | Asignado actualmente. |
| AE | prefix | letters | Vogtlandkreis | Sachsen | sí | Derivado de Auerbach. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 09.11.2012. |
| AH | prefix | letters | Kreis Borken | Nordrhein-Westfalen | sí | Derivado de Ahaus. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 01.02.2013. |
| AIB | prefix | letters | Landkreis München / Landkreis Rosenheim | Bayern | sí | Derivado de Bad Aibling. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10.07.2013. Utilizado por varios distritos de matriculación. |
| AIC | prefix | letters | Landkreis Aichach-Friedberg | Bayern | sí | Asignado actualmente. |
| AK | prefix | letters | Landkreis Altenkirchen (Westerwald) | Rheinland-Pfalz | sí | Asignado actualmente. |
| AL | prefix | letters | Landkreis Altena | Nordrhein-Westfalen | no | En proceso de retirada (ya no se asigna desde el 01.01.1969); tramitación: autoridad de matriculación del Märkischer Kreis. |
| ALF | prefix | letters | Landkreis Hildesheim | Niedersachsen | sí | Derivado de Alfeld. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 15.11.2012. |
| ALS | prefix | letters | Landkreis Alsfeld | Hessen | no | En proceso de retirada (ya no se asigna desde el 12.02.1979); tramitación: autoridad de matriculación del Vogelsbergkreis. |
| ALZ | prefix | letters | Landkreis Aschaffenburg | Bayern | sí | Derivado de Alzenau. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 11.07.2013. |
| AM | prefix | letters | Stadt Amberg | Bayern | sí | En proceso de retirada para el antiguo distrito (tramitación: autoridad de matriculación de Amberg-Sulzbach). |
| AN | prefix | letters | Stadt Ansbach / Landkreis Ansbach | Bayern | sí | Utilizado por la ciudad y el distrito. |
| ANA | prefix | letters | Erzgebirgskreis | Sachsen | sí | Derivado de Annaberg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 09.11.2012. |
| ANG | prefix | letters | Landkreis Uckermark | Brandenburg | sí | Derivado de Angermünde. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 03.04.2014. |
| ANK | prefix | letters | Landkreis Vorpommern-Greifswald ohne die Stadt Greifswald | Mecklenburg-Vorpommern | sí | Derivado de Anklam. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 14.03.2013. |
| AÖ | prefix | letters | Landkreis Altötting | Bayern | sí | Asignado actualmente. |
| AP | prefix | letters | Landkreis Weimarer Land | Thüringen | sí | Derivado de Apolda. |
| APD | prefix | letters | Landkreis Weimarer Land | Thüringen | sí | Derivado de Apolda. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 29.11.2012. |
| AR | prefix | letters | Kreis Arnsberg | Nordrhein-Westfalen | no | En proceso de retirada (ya no se asigna desde el 01.01.1975); tramitación: autoridad de matriculación del Hochsauerlandkreis. |
| ARN | prefix | letters | Ilm-Kreis | Thüringen | sí | Derivado de Arnstadt. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 29.11.2012. |
| ART | prefix | letters | Kyffhäuserkreis | Thüringen | sí | Derivado de Artern. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 29.11.2012. |
| AS | prefix | letters | Landkreis Amberg-Sulzbach | Bayern | sí | Asignado actualmente. |
| ASD | prefix | letters | Landkreis Aschendorf-Hümmling | Niedersachsen | no | En proceso de retirada (ya no se asigna desde el 05.04.1978); tramitación: autoridad de matriculación de Emsland. |
| ASL | prefix | letters | Salzlandkreis | Sachsen-Anhalt | sí | Derivado de Aschersleben. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27.11.2012. |
| ASZ | prefix | letters | Erzgebirgskreis | Sachsen | sí | Derivado de Aue, Schwarzenberg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 09.11.2012. |
| AT | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | sí | Derivado de Altentreptow. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 18.03.2013. |
| AU | prefix | letters | Erzgebirgskreis | Sachsen | sí | Derivado de Aue. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 09.11.2012. |
| AUR | prefix | letters | Landkreis Aurich | Niedersachsen | sí | Asignado actualmente. |
| AW | prefix | letters | Landkreis Ahrweiler | Rheinland-Pfalz | sí | Asignado actualmente. |
| AZ | prefix | letters | Landkreis Alzey-Worms | Rheinland-Pfalz | sí | Asignado actualmente. |
| AZE | prefix | letters | Landkreis Anhalt-Bitterfeld | Sachsen-Anhalt | sí | Derivado de Anhalt-Zerbst. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27.11.2012. |
| B | prefix | letters | Berlin | Berlin | sí | Asignado actualmente. |
| BA | prefix | letters | Stadt Bamberg / Landkreis Bamberg | Bayern | sí | Utilizado por la ciudad y el distrito. |
| BAD | prefix | letters | Stadt Baden-Baden | Baden-Württemberg | sí | Asignado actualmente. |
| BAR | prefix | letters | Landkreis Barnim | Brandenburg | sí | Asignado actualmente. |
| BB | prefix | letters | Landkreis Böblingen | Baden-Württemberg | sí | Asignado actualmente. |
| BBG | prefix | letters | Salzlandkreis | Sachsen-Anhalt | sí | Derivado de Bernburg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27.11.2012. |
| BC | prefix | letters | Landkreis Biberach | Baden-Württemberg | sí | Asignado actualmente. |
| BCH | prefix | letters | Neckar-Odenwald-Kreis | Baden-Württemberg | sí | Derivado de Buchen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 25.02.2013. |
| BE | prefix | letters | Kreis Warendorf | Nordrhein-Westfalen | sí | Derivado de Beckum. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 22.04.2014. |
| BED | prefix | letters | Landkreis Mittelsachsen | Sachsen | sí | Derivado de Brand-Erbisdorf. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 09.11.2012. |
| BEI | prefix | letters | Landkreis Beilngries | Bayern | no | En proceso de retirada (ya no se asigna desde el 04.08.1974); tramitación: autoridad de matriculación de Eichstätt. |
| BEL | prefix | letters | Landkreis Potsdam-Mittelmark | Brandenburg | sí | Derivado de Bad Belzig. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 05.11.2025. |
| BER | prefix | letters | Landkreis Barnim | Brandenburg | sí | Derivado de Bernau. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 19.03.2013. |
| BF | prefix | letters | Kreis Steinfurt | Nordrhein-Westfalen | sí | Derivado de Burgsteinfurt. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 03.07.2013. |
| BGD | prefix | letters | Landkreis Berchtesgadener Land | Bayern | sí | Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 15.09.2016. |
| BGL | prefix | letters | Landkreis Berchtesgadener Land | Bayern | sí | Asignado actualmente. |
| BH | prefix | letters | Ortenaukreis / Landkreis Rastatt | Baden-Württemberg | sí | Derivado de Bühl. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 09.12.2013. Utilizado por varios distritos de matriculación. |
| BI | prefix | letters | Stadt Bielefeld | Nordrhein-Westfalen | sí | Asignado actualmente. |
| BID | prefix | letters | Landkreis Marburg-Biedenkopf | Hessen | sí | Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 02.01.2013. |
| BIN | prefix | letters | Landkreis Mainz-Bingen | Rheinland-Pfalz | sí | Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 15.11.2012. |
| BIR | prefix | letters | Landkreis Birkenfeld | Rheinland-Pfalz | sí | Asignado actualmente. |
| BIT | prefix | letters | Eifelkreis Bitburg-Prüm | Rheinland-Pfalz | sí | Asignado actualmente. |
| BIW | prefix | letters | Landkreis Bautzen | Sachsen | sí | Derivado de Bischofswerda. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 09.11.2012. |
| BK | prefix | letters | Rems-Murr-Kreis / Landkreis Schwäbisch Hall / Landkreis Börde | Baden-Württemberg / Sachsen-Anhalt | sí | Código del distrito de Börde desde el 01.10.2007; como antiguo código de matrícula de Backnang, de nuevo en el Rems-Murr-Kreis desde el 02.12.2013 y también en el distrito de Schwäbisch Hall desde el 01.09.2018. |
| BKS | prefix | letters | Landkreis Bernkastel-Wittlich | Rheinland-Pfalz | sí | Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 26.11.2012. |
| BL | prefix | letters | Zollernalbkreis | Baden-Württemberg | sí | Derivado de Balingen. |
| BLB | prefix | letters | Kreis Siegen-Wittgenstein | Nordrhein-Westfalen | sí | Derivado de Bad Berleburg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 13.11.2012. |
| BLK | prefix | letters | Burgenlandkreis | Sachsen-Anhalt | sí | Asignado actualmente. |
| BM | prefix | letters | Rhein-Erft-Kreis | Nordrhein-Westfalen | sí | Derivado de Bergheim. |
| BN | prefix | letters | Stadt Bonn | Nordrhein-Westfalen | sí | Asignado actualmente. |
| BNA | prefix | letters | Landkreis Leipzig | Sachsen | sí | Derivado de Borna. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 09.11.2012. |
| BO | prefix | letters | Stadt Bochum | Nordrhein-Westfalen | sí | Asignado actualmente. |
| BÖ | prefix | letters | Landkreis Börde | Sachsen-Anhalt | sí | Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27.11.2012. |
| BOG | prefix | letters | Landkreis Straubing-Bogen | Bayern | sí | Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 02.07.2018. |
| BOH | prefix | letters | Kreis Borken | Nordrhein-Westfalen | sí | Derivado de Bocholt. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 01.02.2013. |
| BOR | prefix | letters | Kreis Borken | Nordrhein-Westfalen | sí | Asignado actualmente. |
| BOT | prefix | letters | Stadt Bottrop | Nordrhein-Westfalen | sí | Asignado actualmente. |
| BR | prefix | letters | Landkreis Karlsruhe | Baden-Württemberg | sí | Derivado de Bruchsal. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 03.02.2025. |
| BRA | prefix | letters | Landkreis Wesermarsch | Niedersachsen | sí | Derivado de Brake. |
| BRB | prefix | letters | Stadt Brandenburg an der Havel | Brandenburg | sí | En proceso de retirada para el antiguo distrito (tramitación: autoridad de matriculación de Potsdam-Mittelmark). |
| BRG | prefix | letters | Landkreis Jerichower Land | Sachsen-Anhalt | sí | Derivado de Burg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27.11.2012. |
| BRI | prefix | letters | Kreis Brilon | Nordrhein-Westfalen | no | En proceso de retirada (ya no se asigna desde el 01.01.1975); tramitación: autoridad de matriculación del Hochsauerlandkreis. |
| BRK | prefix | letters | Landkreis Bad Kissingen | Bayern | sí | Derivado de Bad Brückenau. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10.07.2013. |
| BRL | prefix | letters | Landkreis Goslar | Niedersachsen | sí | Derivado de Braunlage. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 15.11.2012. |
| BRV | prefix | letters | Landkreis Rotenburg (Wümme) | Niedersachsen | sí | Derivado de Bremervörde. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 15.11.2012. |
| BS | prefix | letters | Stadt Braunschweig | Niedersachsen | sí | Asignado actualmente. |
| BSB | prefix | letters | Landkreis Osnabrück | Niedersachsen | sí | Derivado de Bersenbrück. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 11.06.2018. |
| BSK | prefix | letters | Landkreis Oder-Spree | Brandenburg | sí | Derivado de Beeskow. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 01.09.2017. |
| BT | prefix | letters | Stadt Bayreuth / Landkreis Bayreuth | Bayern | sí | Utilizado por la ciudad y el distrito. |
| BTF | prefix | letters | Landkreis Anhalt-Bitterfeld | Sachsen-Anhalt | sí | Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27.11.2012. |
| BU | prefix | letters | Landkreis Burgdorf | Niedersachsen | no | En proceso de retirada (ya no se asigna desde el 01.03.1974); tramitación: autoridad de matriculación de la Region Hannover. Reintroducción anunciada en la Region Hannover (prevista para 2027), aún no asignado. |
| BÜD | prefix | letters | Wetteraukreis | Hessen | sí | Derivado de Büdingen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 02.01.2013. |
| BUL | prefix | letters | Landkreis Amberg-Sulzbach / Landkreis Schwandorf | Bayern | sí | Derivado de Burglengenfeld. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10.07.2013. Utilizado por varios distritos de matriculación. |
| BÜR | prefix | letters | Kreis Paderborn | Nordrhein-Westfalen | sí | Derivado de Büren. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 24.11.2014. |
| BÜS | prefix | letters | Gemeinde Büsingen am Hochrhein | Baden-Württemberg | sí | Solo el municipio de Büsingen am Hochrhein (exclave alemán en Suiza). |
| BÜZ | prefix | letters | Landkreis Rostock | Mecklenburg-Vorpommern | sí | Derivado de Bützow. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 18.03.2013. |
| BZ | prefix | letters | Landkreis Bautzen | Sachsen | sí | Asignado actualmente. |
| BZA | prefix | letters | Landkreis Bergzabern | Rheinland-Pfalz | no | En proceso de retirada (ya no se asigna desde el 07.06.1969); tramitación: autoridad de matriculación de Südliche Weinstraße. |
| C | prefix | letters | Stadt Chemnitz | Sachsen | sí | En proceso de retirada para el antiguo distrito (tramitación: autoridad de matriculación de Zwickau). |
| CA | prefix | letters | Landkreis Oberspreewald-Lausitz | Brandenburg | sí | Derivado de Calau. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 15.03.2013. |
| CAS | prefix | letters | Kreis Recklinghausen | Nordrhein-Westfalen | sí | Derivado de Castrop. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 13.11.2012. |
| CB | prefix | letters | Stadt Cottbus | Brandenburg | sí | En proceso de retirada para el antiguo distrito (tramitación: autoridad de matriculación de Spree-Neiße). |
| CE | prefix | letters | Landkreis Celle | Niedersachsen | sí | Asignado actualmente. |
| CHA | prefix | letters | Landkreis Cham | Bayern | sí | Asignado actualmente. |
| CLP | prefix | letters | Landkreis Cloppenburg | Niedersachsen | sí | Asignado actualmente. |
| CLZ | prefix | letters | Landkreis Goslar | Niedersachsen | sí | Derivado de Clausthal-Zellerfeld. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 15.11.2012. |
| CO | prefix | letters | Stadt Coburg / Landkreis Coburg | Bayern | sí | Utilizado por la ciudad y el distrito. Asignado por el Zweckverband Zulassungsstelle Coburg. |
| COC | prefix | letters | Landkreis Cochem-Zell | Rheinland-Pfalz | sí | Asignado actualmente. |
| COE | prefix | letters | Kreis Coesfeld | Nordrhein-Westfalen | sí | Asignado actualmente. |
| CR | prefix | letters | Landkreis Schwäbisch Hall | Baden-Württemberg | sí | Derivado de Crailsheim. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 28.03.2014. |
| CUX | prefix | letters | Landkreis Cuxhaven | Niedersachsen | sí | Asignado actualmente. |
| CW | prefix | letters | Landkreis Calw | Baden-Württemberg | sí | Asignado actualmente. |
| D | prefix | letters | Stadt Düsseldorf | Nordrhein-Westfalen | sí | Asignado actualmente. |
| DA | prefix | letters | Stadt Darmstadt / Landkreis Darmstadt-Dieburg | Hessen | sí | Utilizado por la ciudad y el distrito. |
| DAH | prefix | letters | Landkreis Dachau | Bayern | sí | Asignado actualmente. |
| DAN | prefix | letters | Landkreis Lüchow-Dannenberg | Niedersachsen | sí | Asignado actualmente. |
| DAU | prefix | letters | Landkreis Vulkaneifel | Rheinland-Pfalz | sí | Derivado de Daun. |
| DBR | prefix | letters | Landkreis Rostock | Mecklenburg-Vorpommern | sí | Derivado de Doberan. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 18.03.2013. |
| DD | prefix | letters | Stadt Dresden | Sachsen | sí | También lo utiliza la policía de Sajonia. |
| DE | prefix | letters | Stadt Dessau-Roßlau | Sachsen-Anhalt | sí | Asignado actualmente. |
| DEG | prefix | letters | Landkreis Deggendorf | Bayern | sí | Asignado actualmente. |
| DEL | prefix | letters | Stadt Delmenhorst | Niedersachsen | sí | Asignado actualmente. |
| DGF | prefix | letters | Landkreis Dingolfing-Landau | Bayern | sí | Asignado actualmente. |
| DH | prefix | letters | Landkreis Diepholz | Niedersachsen | sí | Asignado actualmente. |
| DI | prefix | letters | Landkreis Darmstadt-Dieburg | Hessen | sí | Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 02.01.2013. |
| DIL | prefix | letters | Lahn-Dill-Kreis | Hessen | sí | Derivado de Dillenburg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 02.05.2014. |
| DIN | prefix | letters | Kreis Wesel | Nordrhein-Westfalen | sí | Derivado de Dinslaken. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 03.12.2012. |
| DIZ | prefix | letters | Rhein-Lahn-Kreis | Rheinland-Pfalz | sí | Derivado de Diez. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 08.07.2013. |
| DKB | prefix | letters | Landkreis Ansbach | Bayern | sí | Derivado de Dinkelsbühl. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10.07.2013. |
| DL | prefix | letters | Landkreis Mittelsachsen | Sachsen | sí | Derivado de Döbeln. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 09.11.2012. |
| DLG | prefix | letters | Landkreis Dillingen an der Donau | Bayern | sí | Asignado actualmente. |
| DM | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | sí | Derivado de Demmin. Puede elegirse desde el 22.07.2013 en el marco de la liberalización de las placas de matrícula. |
| DN | prefix | letters | Kreis Düren | Nordrhein-Westfalen | sí | Asignado actualmente. |
| DO | prefix | letters | Stadt Dortmund | Nordrhein-Westfalen | sí | Asignado actualmente. |
| DON | prefix | letters | Landkreis Donau-Ries | Bayern | sí | Derivado de Donauwörth. |
| DS | prefix | letters | Schwarzwald-Baar-Kreis | Baden-Württemberg | sí | Derivado de Donaueschingen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 16.09.2024. |
| DT | prefix | letters | Kreis Lippe | Nordrhein-Westfalen | sí | Derivado de Detmold. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 25.04.2026. |
| DU | prefix | letters | Stadt Duisburg | Nordrhein-Westfalen | sí | Asignado actualmente. |
| DUD | prefix | letters | Landkreis Göttingen ohne die Stadt Göttingen | Niedersachsen | sí | Derivado de Duderstadt. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 15.11.2012. |
| DÜW | prefix | letters | Landkreis Bad Dürkheim | Rheinland-Pfalz | sí | Asignado actualmente. |
| DW | prefix | letters | Landkreis Sächsische Schweiz-Osterzgebirge | Sachsen | sí | Derivado de Dippoldiswalde. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 12.11.2012. |
| DZ | prefix | letters | Landkreis Nordsachsen | Sachsen | sí | Derivado de Delitzsch. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 09.11.2012. |
| E | prefix | letters | Stadt Essen | Nordrhein-Westfalen | sí | Asignado actualmente. |
| EA | prefix | letters | Wartburgkreis | Thüringen | sí | Derivado de Eisenach. Puede elegirse desde el 01.07.2021 en el marco de la liberalización de las placas de matrícula. |
| EB | prefix | letters | Landkreis Nordsachsen | Sachsen | sí | Derivado de Eilenburg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 09.11.2012. |
| EBE | prefix | letters | Landkreis Ebersberg | Bayern | sí | Asignado actualmente. |
| EBN | prefix | letters | Landkreis Haßberge | Bayern | sí | Derivado de Ebern. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 01.04.2014. |
| EBS | prefix | letters | Landkreis Bayreuth / Landkreis Forchheim / Landkreis Kulmbach | Bayern | sí | Derivado de Ebermannstadt. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10.07.2013. Utilizado por varios distritos de matriculación. |
| ECK | prefix | letters | Kreis Rendsburg-Eckernförde | Schleswig-Holstein | sí | Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 15.11.2012. |
| ED | prefix | letters | Landkreis Erding | Bayern | sí | Asignado actualmente. |
| EE | prefix | letters | Landkreis Elbe-Elster | Brandenburg | sí | Asignado actualmente. |
| EF | prefix | letters | Stadt Erfurt | Thüringen | sí | En proceso de retirada para el antiguo distrito (tramitación: autoridad de matriculación de Sömmerda). |
| EG | prefix | letters | Landkreis Rottal-Inn | Bayern | sí | Derivado de Eggenfelden. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10.07.2013. |
| EH | prefix | letters | Landkreis Oder-Spree | Brandenburg | sí | Derivado de Eisenhüttenstadt. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 01.09.2017. |
| EHI | prefix | letters | Landkreis Ehingen | Baden-Württemberg | no | En proceso de retirada (ya no se asigna desde el 01.01.1973); tramitación: autoridad de matriculación del Alb-Donau-Kreis. |
| EI | prefix | letters | Landkreis Eichstätt | Bayern | sí | Asignado actualmente. |
| EIC | prefix | letters | Landkreis Eichsfeld | Thüringen | sí | Asignado actualmente. |
| EIH | prefix | letters | Stadt Eichstätt / Landkreis Eichstätt | Bayern | no | En proceso de retirada (ya no se asigna desde el 12.02.1979); tramitación: autoridad de matriculación de Eichstätt. |
| EIL | prefix | letters | Landkreis Mansfeld-Südharz | Sachsen-Anhalt | sí | Derivado de Eisleben. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27.11.2012. |
| EIN | prefix | letters | Landkreis Northeim | Niedersachsen | sí | Derivado de Einbeck. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 15.11.2012. |
| EIS | prefix | letters | Saale-Holzland-Kreis | Thüringen | sí | Derivado de Eisenberg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 29.11.2012. |
| EL | prefix | letters | Landkreis Emsland | Niedersachsen | sí | Asignado actualmente. |
| EM | prefix | letters | Landkreis Emmendingen | Baden-Württemberg | sí | Asignado actualmente. |
| EMD | prefix | letters | Stadt Emden | Niedersachsen | sí | Asignado actualmente. |
| EMS | prefix | letters | Rhein-Lahn-Kreis | Rheinland-Pfalz | sí | Derivado de Bad Ems. |
| EN | prefix | letters | Ennepe-Ruhr-Kreis | Nordrhein-Westfalen | sí | Asignado actualmente. |
| ER | prefix | letters | Stadt Erlangen | Bayern | sí | En proceso de retirada para el antiguo distrito (tramitación: autoridad de matriculación de Erlangen-Höchstadt). |
| ERB | prefix | letters | Odenwaldkreis | Hessen | sí | Derivado de Erbach. |
| ERH | prefix | letters | Landkreis Erlangen-Höchstadt | Bayern | sí | Asignado actualmente. |
| ERK | prefix | letters | Kreis Heinsberg | Nordrhein-Westfalen | sí | Derivado de Erkelenz. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 02.09.2013. |
| ERZ | prefix | letters | Erzgebirgskreis | Sachsen | sí | Derivado de Erzgebirge. |
| ES | prefix | letters | Landkreis Esslingen | Baden-Württemberg | sí | Asignado actualmente. |
| ESA | prefix | letters | Landkreis Eisenach | Thüringen | no | En proceso de retirada (ya no se asigna desde el 01.02.1995); tramitación: autoridad de matriculación del Wartburgkreis. |
| ESB | prefix | letters | Landkreis Amberg-Sulzbach / Landkreis Bayreuth / Landkreis Neustadt an der Waldnaab / Landkreis Nürnberger Land | Bayern | sí | Derivado de Eschenbach. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10.07.2013. Utilizado por varios distritos de matriculación. |
| ESW | prefix | letters | Werra-Meißner-Kreis | Hessen | sí | Derivado de Eschwege. |
| EU | prefix | letters | Kreis Euskirchen | Nordrhein-Westfalen | sí | Asignado actualmente. |
| EUT | prefix | letters | Kreis Eutin | Schleswig-Holstein | no | En proceso de retirada (ya no se asigna desde el 26.04.1970); tramitación: autoridad de matriculación de Ostholstein. |
| EW | prefix | letters | Landkreis Barnim | Brandenburg | sí | Derivado de Eberswalde. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 19.03.2013. |
| F | prefix | letters | Stadt Frankfurt am Main | Hessen | sí | Asignado actualmente. |
| FAL | prefix | letters | Landkreis Fallingbostel / Landkreis Soltau-Fallingbostel | Niedersachsen | no | En proceso de retirada (ya no se asigna desde el 15.01.1981); tramitación: autoridad de matriculación del Heidekreis. |
| FB | prefix | letters | Wetteraukreis | Hessen | sí | Derivado de Friedberg. |
| FD | prefix | letters | Landkreis Fulda | Hessen | sí | Asignado actualmente. |
| FDB | prefix | letters | Landkreis Aichach-Friedberg | Bayern | sí | Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 11.07.2013. |
| FDS | prefix | letters | Landkreis Freudenstadt | Baden-Württemberg | sí | Asignado actualmente. |
| FEU | prefix | letters | Landkreis Ansbach | Bayern | sí | Derivado de Feuchtwangen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10.07.2013. |
| FF | prefix | letters | Stadt Frankfurt (Oder) | Brandenburg | sí | Asignado actualmente. |
| FFB | prefix | letters | Landkreis Fürstenfeldbruck | Bayern | sí | Asignado actualmente. |
| FG | prefix | letters | Landkreis Mittelsachsen | Sachsen | sí | Derivado de Freiberg. |
| FH | prefix | letters | Main-Taunus-Kreis | Hessen | no | En proceso de retirada (ya no se asigna desde el 15.01.1980); tramitación: autoridad de matriculación del Main-Taunus-Kreis. |
| FI | prefix | letters | Landkreis Elbe-Elster | Brandenburg | sí | Derivado de Finsterwalde. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 02.04.2013. |
| FKB | prefix | letters | Landkreis Waldeck-Frankenberg | Hessen | sí | Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 04.11.2013. |
| FL | prefix | letters | Stadt Flensburg | Schleswig-Holstein | sí | Asignado actualmente. |
| FLÖ | prefix | letters | Landkreis Mittelsachsen | Sachsen | sí | Derivado de Flöha. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 09.11.2012. |
| FN | prefix | letters | Bodenseekreis | Baden-Württemberg | sí | Derivado de Friedrichshafen. |
| FO | prefix | letters | Landkreis Forchheim | Bayern | sí | Asignado actualmente. |
| FOR | prefix | letters | Landkreis Spree-Neiße | Brandenburg | sí | Derivado de Forst. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 19.03.2013. |
| FR | prefix | letters | Stadt Freiburg im Breisgau / Landkreis Breisgau-Hochschwarzwald | Baden-Württemberg | sí | Utilizado por la ciudad y el distrito. |
| FRG | prefix | letters | Landkreis Freyung-Grafenau | Bayern | sí | Asignado actualmente. |
| FRI | prefix | letters | Landkreis Friesland | Niedersachsen | sí | Asignado actualmente. |
| FRW | prefix | letters | Landkreis Märkisch-Oderland | Brandenburg | sí | Derivado de Bad Freienwalde. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 18.03.2013. |
| FS | prefix | letters | Landkreis Freising | Bayern | sí | Asignado actualmente. |
| FT | prefix | letters | Stadt Frankenthal (Pfalz) | Rheinland-Pfalz | sí | En proceso de retirada para el antiguo distrito (tramitación: autoridades de matriculación de Bad Dürkheim y del Rhein-Pfalz-Kreis). |
| FTL | prefix | letters | Landkreis Sächsische Schweiz-Osterzgebirge | Sachsen | sí | Derivado de Freital. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 12.11.2012. |
| FÜ | prefix | letters | Stadt Fürth / Landkreis Fürth | Bayern | sí | Utilizado por la ciudad y el distrito. |
| FÜS | prefix | letters | Landkreis Ostallgäu | Bayern | sí | Derivado de Füssen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10.07.2013. |
| FW | prefix | letters | Landkreis Oder-Spree | Brandenburg | sí | Derivado de Fürstenwalde. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 01.09.2017. |
| FZ | prefix | letters | Schwalm-Eder-Kreis | Hessen | sí | Derivado de Fritzlar. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 16.03.2015. |
| G | prefix | letters | Stadt Gera | Thüringen | sí | En proceso de retirada para el antiguo distrito (tramitación: autoridad de matriculación de Greiz). |
| GA | prefix | letters | Altmarkkreis Salzwedel | Sachsen-Anhalt | sí | Derivado de Gardelegen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27.11.2012. |
| GAN | prefix | letters | Landkreis Northeim | Niedersachsen | sí | Derivado de Gandersheim. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 15.11.2012. |
| GAP | prefix | letters | Landkreis Garmisch-Partenkirchen | Bayern | sí | Asignado actualmente. |
| GC | prefix | letters | Landkreis Zwickau | Sachsen | sí | Derivado de Glauchau. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 09.11.2012. |
| GD | prefix | letters | Ostalbkreis | Baden-Württemberg | sí | Derivado de Gmünd. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 25.02.2013. |
| GDB | prefix | letters | Landkreis Nordwestmecklenburg ohne die Stadt Wismar | Mecklenburg-Vorpommern | sí | Derivado de Gadebusch. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 02.04.2013. |
| GE | prefix | letters | Stadt Gelsenkirchen | Nordrhein-Westfalen | sí | Asignado actualmente. |
| GEL | prefix | letters | Kreis Kleve | Nordrhein-Westfalen | sí | Derivado de Geldern. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10.06.2014. |
| GEM | prefix | letters | Landkreis Gemünden am Main | Bayern | no | En proceso de retirada (ya no se asigna desde el 04.08.1974); tramitación: autoridad de matriculación de Main-Spessart. |
| GEO | prefix | letters | Landkreis Haßberge / Landkreis Schweinfurt | Bayern | sí | Derivado de Gerolzhofen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10.07.2013. Utilizado por varios distritos de matriculación. |
| GER | prefix | letters | Landkreis Germersheim | Rheinland-Pfalz | sí | Asignado actualmente. |
| GF | prefix | letters | Landkreis Gifhorn | Niedersachsen | sí | Asignado actualmente. |
| GG | prefix | letters | Kreis Groß-Gerau | Hessen | sí | Asignado actualmente. |
| GHA | prefix | letters | Landkreis Leipzig | Sachsen | sí | Derivado de Geithain. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 09.11.2012. |
| GHC | prefix | letters | Landkreis Wittenberg | Sachsen-Anhalt | sí | Derivado de Gräfenhainichen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27.11.2012. |
| GI | prefix | letters | Landkreis Gießen | Hessen | sí | Asignado actualmente. |
| GK | prefix | letters | Kreis Heinsberg | Nordrhein-Westfalen | sí | Derivado de Geilenkirchen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 02.09.2013. |
| GL | prefix | letters | Rheinisch-Bergischer Kreis | Nordrhein-Westfalen | sí | Derivado de Gladbach. |
| GLA | prefix | letters | Kreis Recklinghausen | Nordrhein-Westfalen | sí | Derivado de Gladbeck. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 13.11.2012. |
| GM | prefix | letters | Oberbergischer Kreis | Nordrhein-Westfalen | sí | Derivado de Gummersbach. |
| GMN | prefix | letters | Landkreis Vorpommern-Rügen ohne die Stadt Stralsund | Mecklenburg-Vorpommern | sí | Derivado de Grimmen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 15.03.2013. |
| GN | prefix | letters | Main-Kinzig-Kreis | Hessen | sí | Derivado de Gelnhausen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 02.01.2013. |
| GNT | prefix | letters | Landkreis Jerichower Land | Sachsen-Anhalt | sí | Derivado de Genthin. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27.11.2012. |
| GÖ | prefix | letters | Landkreis Göttingen | Niedersachsen | sí | Válido para la ciudad y el distrito de Göttingen. |
| GOA | prefix | letters | Rhein-Hunsrück-Kreis | Rheinland-Pfalz | sí | Derivado de Sankt Goar. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 15.11.2012. |
| GOH | prefix | letters | Rhein-Lahn-Kreis | Rheinland-Pfalz | sí | Derivado de Sankt Goarshausen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 08.07.2013. |
| GP | prefix | letters | Landkreis Göppingen | Baden-Württemberg | sí | Asignado actualmente. |
| GR | prefix | letters | Landkreis Görlitz | Sachsen | sí | Asignado actualmente. |
| GRA | prefix | letters | Landkreis Freyung-Grafenau | Bayern | sí | Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10.07.2013. |
| GRH | prefix | letters | Landkreis Meißen | Sachsen | sí | Derivado de Großenhain. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 09.11.2012. |
| GRI | prefix | letters | Landkreis Rottal-Inn | Bayern | sí | Derivado de Griesbach. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10.07.2013. |
| GRM | prefix | letters | Landkreis Leipzig | Sachsen | sí | Derivado de Grimma. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 09.11.2012. |
| GRS | prefix | letters | Landkreis Gransee | Brandenburg | no | En proceso de retirada (ya no se asigna desde el 01.01.1994); tramitación: autoridad de matriculación de Oberhavel. |
| GRZ | prefix | letters | Landkreis Greiz | Thüringen | sí | Asignado actualmente. |
| GS | prefix | letters | Landkreis Goslar | Niedersachsen | sí | Asignado actualmente. |
| GT | prefix | letters | Kreis Gütersloh | Nordrhein-Westfalen | sí | Asignado actualmente. |
| GTH | prefix | letters | Landkreis Gotha | Thüringen | sí | Asignado actualmente. |
| GÜ | prefix | letters | Landkreis Rostock | Mecklenburg-Vorpommern | sí | Derivado de Güstrow. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 18.03.2013. |
| GUB | prefix | letters | Landkreis Spree-Neiße | Brandenburg | sí | Derivado de Guben. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 19.03.2013. |
| GUN | prefix | letters | Landkreis Weißenburg-Gunzenhausen | Bayern | sí | Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10.07.2013. |
| GV | prefix | letters | Rhein-Kreis Neuss | Nordrhein-Westfalen | sí | Derivado de Grevenbroich. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 19.08.2015. |
| GVM | prefix | letters | Landkreis Nordwestmecklenburg ohne die Stadt Wismar | Mecklenburg-Vorpommern | sí | Derivado de Grevesmühlen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 02.04.2013. |
| GW | prefix | letters | Landkreis Vorpommern-Greifswald ohne die Stadt Greifswald | Mecklenburg-Vorpommern | sí | Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 14.03.2013. |
| GZ | prefix | letters | Landkreis Günzburg | Bayern | sí | Asignado actualmente. |
| H | prefix | letters | Region Hannover | Niedersachsen | sí | Asignado actualmente. |
| HA | prefix | letters | Stadt Hagen | Nordrhein-Westfalen | sí | Asignado actualmente. |
| HAB | prefix | letters | Landkreis Bad Kissingen | Bayern | sí | Derivado de Hammelburg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10.07.2013. |
| HAL | prefix | letters | Stadt Halle (Saale) | Sachsen-Anhalt | sí | Asignado actualmente. |
| HAM | prefix | letters | Stadt Hamm | Nordrhein-Westfalen | sí | Asignado actualmente. |
| HAS | prefix | letters | Landkreis Haßberge | Bayern | sí | Derivado de Haßfurt. |
| HB | prefix | letters | Stadt Bremen / Stadt Bremerhaven | Bremen | sí | Derivado de Hansestadt Bremen. Utilizado por varios distritos de matriculación. Bremerhaven utiliza su propio rango de números. |
| HBN | prefix | letters | Landkreis Hildburghausen | Thüringen | sí | Asignado actualmente. |
| HBS | prefix | letters | Landkreis Harz | Sachsen-Anhalt | sí | Derivado de Halberstadt. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27.11.2012. |
| HC | prefix | letters | Landkreis Mittelsachsen | Sachsen | sí | Derivado de Hainichen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 09.11.2012. |
| HCH | prefix | letters | Landkreis Freudenstadt / Zollernalbkreis | Baden-Württemberg | sí | Derivado de Hechingen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 25.02.2013. Utilizado por varios distritos de matriculación. |
| HD | prefix | letters | Stadt Heidelberg / Rhein-Neckar-Kreis | Baden-Württemberg | sí | Utilizado por la ciudad y el distrito. |
| HDH | prefix | letters | Landkreis Heidenheim | Baden-Württemberg | sí | Asignado actualmente. |
| HDL | prefix | letters | Landkreis Börde | Sachsen-Anhalt | sí | Derivado de Haldensleben. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27.11.2012. |
| HE | prefix | letters | Landkreis Helmstedt | Niedersachsen | sí | Asignado actualmente. |
| HEB | prefix | letters | Landkreis Nürnberger Land | Bayern | sí | Derivado de Hersbruck. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 15.07.2013. |
| HEF | prefix | letters | Landkreis Hersfeld-Rotenburg | Hessen | sí | Asignado actualmente. |
| HEI | prefix | letters | Kreis Dithmarschen | Schleswig-Holstein | sí | Derivado de Heide. |
| HER | prefix | letters | Stadt Herne | Nordrhein-Westfalen | sí | Asignado actualmente. |
| HET | prefix | letters | Landkreis Mansfeld-Südharz | Sachsen-Anhalt | sí | Derivado de Hettstedt. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27.11.2012. |
| HF | prefix | letters | Kreis Herford | Nordrhein-Westfalen | sí | Asignado actualmente. |
| HG | prefix | letters | Hochtaunuskreis | Hessen | sí | Derivado de Bad Homburg. |
| HGN | prefix | letters | Landkreis Ludwigslust-Parchim | Mecklenburg-Vorpommern | sí | Derivado de Hagenow. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 01.08.2013. |
| HGW | prefix | letters | Stadt Greifswald | Mecklenburg-Vorpommern | sí | Derivado de Hansestadt Greifswald. |
| HH | prefix | letters | Freie und Hansestadt Hamburg | Hamburg | sí | Asignado actualmente. |
| HHM | prefix | letters | Burgenlandkreis | Sachsen-Anhalt | sí | Derivado de Hohenmölsen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27.11.2012. |
| HI | prefix | letters | Landkreis Hildesheim | Niedersachsen | sí | Asignado actualmente. |
| HIG | prefix | letters | Landkreis Eichsfeld | Thüringen | sí | Derivado de Heiligenstadt. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 29.11.2012. |
| HIP | prefix | letters | Landkreis Roth | Bayern | sí | Derivado de Hilpoltstein. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 11.07.2013. |
| HK | prefix | letters | Landkreis Heidekreis | Niedersachsen | sí | Asignado actualmente. |
| HL | prefix | letters | Stadt Lübeck | Schleswig-Holstein | sí | Derivado de Hansestadt Lübeck. |
| HM | prefix | letters | Landkreis Hameln-Pyrmont | Niedersachsen | sí | Asignado actualmente. |
| HMÜ | prefix | letters | Landkreis Göttingen ohne die Stadt Göttingen | Niedersachsen | sí | Derivado de Hann. Münden. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 15.11.2012. |
| HN | prefix | letters | Stadt Heilbronn / Landkreis Heilbronn | Baden-Württemberg | sí | Utilizado por la ciudad y el distrito. |
| HO | prefix | letters | Stadt Hof / Landkreis Hof | Bayern | sí | Utilizado por la ciudad y el distrito. |
| HOG | prefix | letters | Landkreis Kassel | Hessen | sí | Derivado de Hofgeismar. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 02.01.2013. |
| HOH | prefix | letters | Landkreis Haßberge | Bayern | sí | Derivado de Hofheim. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 01.04.2014. |
| HOL | prefix | letters | Landkreis Holzminden | Niedersachsen | sí | Asignado actualmente. |
| HOM | prefix | letters | Saarpfalz-Kreis ohne die Stadt St. Ingbert | Saarland | sí | Derivado de Homburg. |
| HOR | prefix | letters | Landkreis Freudenstadt | Baden-Württemberg | sí | Derivado de Horb. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 02.12.2013. |
| HÖS | prefix | letters | Landkreis Erlangen-Höchstadt | Bayern | sí | Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 02.02.2015. |
| HOT | prefix | letters | Landkreis Zwickau | Sachsen | sí | Derivado de Hohenstein. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 09.11.2012. |
| HP | prefix | letters | Landkreis Bergstraße | Hessen | sí | Derivado de Heppenheim. |
| HR | prefix | letters | Schwalm-Eder-Kreis | Hessen | sí | Derivado de Homberg. |
| HRO | prefix | letters | Stadt Rostock | Mecklenburg-Vorpommern | sí | Derivado de Hansestadt Rostock. |
| HS | prefix | letters | Kreis Heinsberg | Nordrhein-Westfalen | sí | Asignado actualmente. |
| HSK | prefix | letters | Hochsauerlandkreis | Nordrhein-Westfalen | sí | Asignado actualmente. |
| HST | prefix | letters | Stadt Stralsund | Mecklenburg-Vorpommern | sí | Derivado de Hansestadt Stralsund. En proceso de retirada para el antiguo distrito (tramitación: autoridad de matriculación de Vorpommern-Rügen). |
| HU | prefix | letters | Stadt Hanau / Main-Kinzig-Kreis | Hessen | sí | Utilizado por la ciudad y el distrito. Hanau es una ciudad independiente desde el 01.01.2026. |
| HÜN | prefix | letters | Landkreis Hünfeld | Hessen | no | En proceso de retirada (ya no se asigna desde el 01.08.1972); tramitación: autoridad de matriculación de Fulda. |
| HUS | prefix | letters | Kreis Husum | Schleswig-Holstein | no | En proceso de retirada (ya no se asigna desde el 26.04.1970); tramitación: autoridad de matriculación de Nordfriesland. |
| HV | prefix | letters | Landkreis Stendal | Sachsen-Anhalt | sí | Derivado de Havelberg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27.11.2012. |
| HVL | prefix | letters | Landkreis Havelland | Brandenburg | sí | Asignado actualmente. |
| HW | prefix | letters | Kreis Halle (Westfalen) | Nordrhein-Westfalen | no | En proceso de retirada (ya no se asigna desde el 01.01.1973); tramitación: autoridad de matriculación de Gütersloh. |
| HWI | prefix | letters | Stadt Wismar | Mecklenburg-Vorpommern | sí | Derivado de Hansestadt Wismar. |
| HX | prefix | letters | Kreis Höxter | Nordrhein-Westfalen | sí | Asignado actualmente. |
| HY | prefix | letters | Landkreis Bautzen | Sachsen | sí | Derivado de Hoyerswerda. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 09.11.2012. |
| HZ | prefix | letters | Landkreis Harz | Sachsen-Anhalt | sí | Además, en proceso de retirada para el antiguo distrito de Herzberg (tramitación: Elbe-Elster). |
| IGB | prefix | letters | Stadt St. Ingbert | Saarland | sí | Asignado actualmente. |
| IK | prefix | letters | Ilm-Kreis | Thüringen | sí | Asignado actualmente. |
| IL | prefix | letters | Ilm-Kreis | Thüringen | sí | Derivado de Ilmenau. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 29.11.2012. |
| ILL | prefix | letters | Landkreis Neu-Ulm | Bayern | sí | Derivado de Illertissen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10.07.2013. |
| IN | prefix | letters | Stadt Ingolstadt | Bayern | sí | En proceso de retirada para el antiguo distrito (tramitación: autoridad de matriculación de Eichstätt). |
| IS | prefix | letters | Stadt Iserlohn / Kreis Iserlohn | Nordrhein-Westfalen | no | En proceso de retirada (ya no se asigna desde el 01.01.1975); tramitación: autoridad de matriculación del Märkischer Kreis. |
| IZ | prefix | letters | Kreis Steinburg | Schleswig-Holstein | sí | Derivado de Itzehoe. |
| J | prefix | letters | Stadt Jena | Thüringen | sí | En proceso de retirada para el antiguo distrito (tramitación: autoridad de matriculación de Saale-Holzland-Kreis). |
| JB | prefix | letters | Landkreis Teltow-Fläming | Brandenburg | sí | Derivado de Jüterbog. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 03.03.2025. |
| JE | prefix | letters | Landkreis Wittenberg | Sachsen-Anhalt | sí | Derivado de Jessen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27.11.2012. |
| JEV | prefix | letters | Landkreis Friesland (Jever) | Niedersachsen | no | En proceso de retirada (ya no se asigna desde el 05.04.1978); tramitación: autoridad de matriculación de Friesland. |
| JL | prefix | letters | Landkreis Jerichower Land | Sachsen-Anhalt | sí | Asignado actualmente. |
| JÜL | prefix | letters | Kreis Düren | Nordrhein-Westfalen | sí | Derivado de Jülich. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 17.11.2012. |
| K | prefix | letters | Stadt Köln | Nordrhein-Westfalen | sí | Asignado actualmente. |
| KA | prefix | letters | Stadt Karlsruhe / Landkreis Karlsruhe | Baden-Württemberg | sí | Utilizado por la ciudad y el distrito. |
| KAR | prefix | letters | Landkreis Karlstadt / Landkreis Main-Spessart | Bayern | no | En proceso de retirada (ya no se asigna desde el 12.02.1979); tramitación: autoridad de matriculación de Main-Spessart. |
| KB | prefix | letters | Landkreis Waldeck-Frankenberg | Hessen | sí | Derivado de Korbach. |
| KC | prefix | letters | Landkreis Kronach | Bayern | sí | Asignado actualmente. |
| KE | prefix | letters | Stadt Kempten (Allgäu) | Bayern | sí | En proceso de retirada para el antiguo distrito (tramitación: autoridad de matriculación de Oberallgäu). |
| KEH | prefix | letters | Landkreis Kelheim | Bayern | sí | Asignado actualmente. |
| KEL | prefix | letters | Ortenaukreis | Baden-Württemberg | sí | Derivado de Kehl. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 31.03.2014. |
| KEM | prefix | letters | Landkreis Bayreuth / Landkreis Tirschenreuth | Bayern | sí | Derivado de Kemnath. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10.07.2013. Utilizado por varios distritos de matriculación. |
| KF | prefix | letters | Stadt Kaufbeuren | Bayern | sí | En proceso de retirada para el antiguo distrito (tramitación: autoridad de matriculación de Ostallgäu). |
| KG | prefix | letters | Landkreis Bad Kissingen | Bayern | sí | Asignado actualmente. |
| KH | prefix | letters | Landkreis Bad Kreuznach | Rheinland-Pfalz | sí | Asignado actualmente. |
| KI | prefix | letters | Stadt Kiel | Schleswig-Holstein | sí | Asignado actualmente. |
| KIB | prefix | letters | Donnersbergkreis | Rheinland-Pfalz | sí | Derivado de Kirchheimbolanden. |
| KK | prefix | letters | Kreis Viersen | Nordrhein-Westfalen | sí | Derivado de Kempen, Krefeld. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 02.03.2015. |
| KL | prefix | letters | Stadt Kaiserslautern / Landkreis Kaiserslautern | Rheinland-Pfalz | sí | Utilizado por la ciudad y el distrito. |
| KLE | prefix | letters | Kreis Kleve | Nordrhein-Westfalen | sí | Asignado actualmente. |
| KLZ | prefix | letters | Altmarkkreis Salzwedel | Sachsen-Anhalt | sí | Derivado de Klötze. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27.11.2012. |
| KM | prefix | letters | Landkreis Bautzen | Sachsen | sí | Derivado de Kamenz. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 09.11.2012. |
| KN | prefix | letters | Landkreis Konstanz ohne die Gemeinde Büsingen am Hochrhein | Baden-Württemberg | sí | Asignado actualmente. |
| KO | prefix | letters | Stadt Koblenz | Rheinland-Pfalz | sí | En proceso de retirada para el antiguo distrito (tramitación: autoridad de matriculación de Mayen-Koblenz). |
| KÖN | prefix | letters | Landkreis Rhön-Grabfeld | Bayern | sí | Derivado de Bad Königshofen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10.07.2013. |
| KÖT | prefix | letters | Landkreis Anhalt-Bitterfeld | Sachsen-Anhalt | sí | Derivado de Köthen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27.11.2012. |
| KÖZ | prefix | letters | Landkreis Cham | Bayern | sí | Derivado de Kötzting. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10.07.2013. |
| KR | prefix | letters | Stadt Krefeld | Nordrhein-Westfalen | sí | Asignado actualmente. |
| KRU | prefix | letters | Landkreis Günzburg | Bayern | sí | Derivado de Krumbach. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 13.07.2013. |
| KS | prefix | letters | Stadt Kassel / Landkreis Kassel | Hessen | sí | Utilizado por la ciudad y el distrito. |
| KT | prefix | letters | Landkreis Kitzingen | Bayern | sí | Asignado actualmente. |
| KU | prefix | letters | Landkreis Kulmbach | Bayern | sí | Asignado actualmente. |
| KÜN | prefix | letters | Hohenlohekreis | Baden-Württemberg | sí | Derivado de Künzelsau. |
| KUS | prefix | letters | Landkreis Kusel | Rheinland-Pfalz | sí | Asignado actualmente. |
| KW | prefix | letters | Landkreis Dahme-Spreewald | Brandenburg | sí | Derivado de Königs Wusterhausen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 02.07.2015. |
| KY | prefix | letters | Landkreis Ostprignitz-Ruppin | Brandenburg | sí | Derivado de Kyritz. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 18.03.2013. |
| KYF | prefix | letters | Kyffhäuserkreis | Thüringen | sí | Asignado actualmente. |
| L | prefix | letters | Stadt Leipzig / Landkreis Leipzig | Sachsen | sí | Utilizado por la ciudad y el distrito. Además, en proceso de retirada como antiguo código del Lahn-Dill-Kreis (tramitación: Gießen y Lahn-Dill-Kreis). |
| LA | prefix | letters | Stadt Landshut / Landkreis Landshut | Bayern | sí | Utilizado por la ciudad y el distrito. |
| LAN | prefix | letters | Landkreis Dingolfing-Landau | Bayern | sí | Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 01.03.2017. |
| LAT | prefix | letters | Landkreis Lauterbach | Hessen | no | En proceso de retirada (ya no se asigna desde el 12.02.1979); tramitación: autoridad de matriculación del Vogelsbergkreis. |
| LAU | prefix | letters | Landkreis Nürnberger Land | Bayern | sí | Derivado de Lauf. |
| LB | prefix | letters | Landkreis Ludwigsburg | Baden-Württemberg | sí | Asignado actualmente. |
| LBS | prefix | letters | Saale-Orla-Kreis | Thüringen | sí | Derivado de Lobenstein. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 29.11.2012. |
| LBZ | prefix | letters | Landkreis Ludwigslust-Parchim | Mecklenburg-Vorpommern | sí | Derivado de Lübz. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 01.08.2013. |
| LC | prefix | letters | Landkreis Dahme-Spreewald | Brandenburg | sí | Derivado de Luckau. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 02.07.2015. |
| LD | prefix | letters | Stadt Landau in der Pfalz | Rheinland-Pfalz | sí | En proceso de retirada para el antiguo distrito (tramitación: autoridad de matriculación de Südliche Weinstraße). |
| LDK | prefix | letters | Lahn-Dill-Kreis | Hessen | sí | Asignado actualmente. |
| LDS | prefix | letters | Landkreis Dahme-Spreewald | Brandenburg | sí | Asignado actualmente. |
| LE | prefix | letters | Kreis Lippe | Nordrhein-Westfalen | sí | Derivado de Lemgo. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 25.04.2026. |
| LEO | prefix | letters | Landkreis Böblingen | Baden-Württemberg | sí | Derivado de Leonberg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 25.02.2013. |
| LER | prefix | letters | Landkreis Leer | Niedersachsen | sí | Asignado actualmente. |
| LEV | prefix | letters | Stadt Leverkusen | Nordrhein-Westfalen | sí | Asignado actualmente. |
| LF | prefix | letters | Landkreis Altötting / Landkreis Berchtesgadener Land / Landkreis Traunstein | Bayern | sí | Derivado de Laufen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 15.09.2016. Utilizado por varios distritos de matriculación. |
| LG | prefix | letters | Landkreis Lüneburg | Niedersachsen | sí | Asignado actualmente. |
| LH | prefix | letters | Kreis Coesfeld / Kreis Unna | Nordrhein-Westfalen | sí | Derivado de Lüdinghausen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 16.05.2014. Utilizado por varios distritos de matriculación. |
| LI | prefix | letters | Landkreis Lindau (Bodensee) | Bayern | sí | Asignado actualmente. |
| LIB | prefix | letters | Landkreis Elbe-Elster | Brandenburg | sí | Derivado de Bad Liebenwerda. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 29.05.2013. |
| LIF | prefix | letters | Landkreis Lichtenfels | Bayern | sí | Asignado actualmente. |
| LIN | prefix | letters | Landkreis Lingen | Niedersachsen | no | En proceso de retirada (ya no se asigna desde el 05.04.1978); tramitación: autoridad de matriculación de Emsland. |
| LIP | prefix | letters | Kreis Lippe | Nordrhein-Westfalen | sí | Asignado actualmente. |
| LK | prefix | letters | Kreis Minden-Lübbecke | Nordrhein-Westfalen | sí | Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10.05.2025. |
| LL | prefix | letters | Landkreis Landsberg am Lech | Bayern | sí | Asignado actualmente. |
| LM | prefix | letters | Landkreis Limburg-Weilburg | Hessen | sí | Asignado actualmente. |
| LN | prefix | letters | Landkreis Dahme-Spreewald | Brandenburg | sí | Derivado de Lübben. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 02.07.2015. |
| LÖ | prefix | letters | Landkreis Lörrach | Baden-Württemberg | sí | Asignado actualmente. |
| LÖB | prefix | letters | Landkreis Görlitz | Sachsen | sí | Derivado de Löbau. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 09.11.2012. |
| LOH | prefix | letters | Landkreis Lohr am Main | Bayern | no | En proceso de retirada (ya no se asigna desde el 04.08.1974); tramitación: autoridad de matriculación de Main-Spessart. |
| LOS | prefix | letters | Landkreis Oder-Spree | Brandenburg | sí | Asignado actualmente. |
| LP | prefix | letters | Kreis Soest | Nordrhein-Westfalen | sí | Derivado de Lippstadt. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 03.12.2012. |
| LR | prefix | letters | Ortenaukreis | Baden-Württemberg | sí | Derivado de Lahr. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 31.03.2014. |
| LRO | prefix | letters | Landkreis Rostock | Mecklenburg-Vorpommern | sí | Asignado actualmente. |
| LS | prefix | letters | Märkischer Kreis | Nordrhein-Westfalen | no | En proceso de retirada (ya no se asigna desde el 12.02.1979); tramitación: autoridad de matriculación del Märkischer Kreis. |
| LSZ | prefix | letters | Unstrut-Hainich-Kreis | Thüringen | sí | Derivado de Bad Langensalza. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 29.11.2012. |
| LU | prefix | letters | Stadt Ludwigshafen am Rhein | Rheinland-Pfalz | sí | En proceso de retirada para el antiguo distrito (tramitación: autoridad de matriculación de Rhein-Pfalz-Kreis). |
| LÜD | prefix | letters | Stadt Lüdenscheid / Kreis Lüdenscheid | Nordrhein-Westfalen | no | En proceso de retirada (ya no se asigna desde el 01.01.1975); tramitación: autoridad de matriculación del Märkischer Kreis. |
| LUK | prefix | letters | Landkreis Teltow-Fläming | Brandenburg | sí | Derivado de Luckenwalde. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 03.03.2025. |
| LÜN | prefix | letters | Kreis Unna | Nordrhein-Westfalen | sí | Derivado de Lünen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 24.11.2012. |
| LUP | prefix | letters | Landkreis Ludwigslust-Parchim | Mecklenburg-Vorpommern | sí | Asignado actualmente. |
| LWL | prefix | letters | Landkreis Ludwigslust-Parchim | Mecklenburg-Vorpommern | sí | Puede elegirse desde el 01.08.2013 en el marco de la liberalización de las placas de matrícula. |
| M | prefix | letters | Stadt München / Landkreis München | Bayern | sí | Utilizado por la ciudad y el distrito. |
| MA | prefix | letters | Stadt Mannheim | Baden-Württemberg | sí | En proceso de retirada para el antiguo distrito (tramitación: autoridad de matriculación de Rhein-Neckar-Kreis). |
| MAB | prefix | letters | Erzgebirgskreis | Sachsen | sí | Derivado de Marienberg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 09.11.2012. |
| MAI | prefix | letters | Landkreis Kelheim / Landkreis Landshut | Bayern | sí | Derivado de Mainburg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10.07.2013. Utilizado por varios distritos de matriculación. |
| MAK | prefix | letters | Landkreis Wunsiedel im Fichtelgebirge | Bayern | sí | Derivado de Marktredwitz. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10.07.2013. |
| MAL | prefix | letters | Landkreis Landshut / Landkreis Straubing-Bogen | Bayern | sí | Derivado de Mallersdorf. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 25.07.2014. Utilizado por varios distritos de matriculación. |
| MAR | prefix | letters | Landkreis Marktheidenfeld | Bayern | no | En proceso de retirada (ya no se asigna desde el 04.08.1974); tramitación: autoridad de matriculación de Main-Spessart. |
| MB | prefix | letters | Landkreis Miesbach | Bayern | sí | Asignado actualmente. |
| MC | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | sí | Derivado de Malchin. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 18.03.2013. |
| MD | prefix | letters | Stadt Magdeburg | Sachsen-Anhalt | sí | Asignado actualmente. |
| ME | prefix | letters | Kreis Mettmann | Nordrhein-Westfalen | sí | Asignado actualmente. |
| MED | prefix | letters | Kreis Dithmarschen | Schleswig-Holstein | sí | Derivado de Meldorf. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 20.04.2015. |
| MEG | prefix | letters | Schwalm-Eder-Kreis | Hessen | sí | Derivado de Melsungen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 16.03.2015. |
| MEI | prefix | letters | Landkreis Meißen | Sachsen | sí | Asignado actualmente. |
| MEK | prefix | letters | Erzgebirgskreis | Sachsen | sí | Derivado de Mittlerer Erzgebirgskreis. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 09.11.2012. |
| MEL | prefix | letters | Landkreis Osnabrück | Niedersachsen | sí | Derivado de Melle. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 11.06.2018. |
| MEP | prefix | letters | Landkreis Meppen | Niedersachsen | no | En proceso de retirada (ya no se asigna desde el 05.04.1978); tramitación: autoridad de matriculación de Emsland. |
| MER | prefix | letters | Saalekreis | Sachsen-Anhalt | sí | Derivado de Merseburg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27.11.2012. |
| MES | prefix | letters | Kreis Meschede / Hochsauerlandkreis | Nordrhein-Westfalen | no | En proceso de retirada (ya no se asigna desde el 12.02.1979); tramitación: autoridad de matriculación del Hochsauerlandkreis. |
| MET | prefix | letters | Landkreis Rhön-Grabfeld | Bayern | sí | Derivado de Mellrichstadt. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10.07.2013. |
| MG | prefix | letters | Stadt Mönchengladbach | Nordrhein-Westfalen | sí | Asignado actualmente. |
| MGH | prefix | letters | Main-Tauber-Kreis | Baden-Württemberg | sí | Derivado de Bad Mergentheim. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 07.01.2014. |
| MGN | prefix | letters | Landkreis Schmalkalden-Meiningen | Thüringen | sí | Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 29.11.2012. |
| MH | prefix | letters | Stadt Mülheim an der Ruhr | Nordrhein-Westfalen | sí | Asignado actualmente. |
| MHL | prefix | letters | Unstrut-Hainich-Kreis | Thüringen | sí | Derivado de Mühlhausen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 29.11.2012. |
| MI | prefix | letters | Kreis Minden-Lübbecke | Nordrhein-Westfalen | sí | Asignado actualmente. |
| MIL | prefix | letters | Landkreis Miltenberg | Bayern | sí | Asignado actualmente. |
| MK | prefix | letters | Märkischer Kreis | Nordrhein-Westfalen | sí | Asignado actualmente. |
| MKK | prefix | letters | Main-Kinzig-Kreis | Hessen | sí | Asignado actualmente. |
| ML | prefix | letters | Landkreis Mansfeld-Südharz | Sachsen-Anhalt | sí | Derivado de Mansfelder Land. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27.11.2012. |
| MM | prefix | letters | Stadt Memmingen | Bayern | sí | En proceso de retirada para el antiguo distrito (tramitación: autoridad de matriculación de Unterallgäu). |
| MN | prefix | letters | Landkreis Unterallgäu | Bayern | sí | Derivado de Mindelheim. |
| MO | prefix | letters | Kreis Wesel | Nordrhein-Westfalen | sí | Derivado de Moers. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 03.12.2012. |
| MOD | prefix | letters | Landkreis Ostallgäu | Bayern | sí | Derivado de Marktoberdorf. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10.07.2013. |
| MOL | prefix | letters | Landkreis Märkisch-Oderland | Brandenburg | sí | Asignado actualmente. |
| MON | prefix | letters | Städteregion Aachen / Kreis Düren | Nordrhein-Westfalen | sí | Derivado de Monschau. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 02.07.2013. Utilizado por varios distritos de matriculación. |
| MOS | prefix | letters | Neckar-Odenwald-Kreis | Baden-Württemberg | sí | Derivado de Mosbach. |
| MQ | prefix | letters | Saalekreis | Sachsen-Anhalt | sí | Derivado de Merseburg, Querfurt. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27.11.2012. |
| MR | prefix | letters | Landkreis Marburg-Biedenkopf | Hessen | sí | Asignado actualmente. |
| MS | prefix | letters | Stadt Münster | Nordrhein-Westfalen | sí | Asignado actualmente. |
| MSE | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | sí | Asignado actualmente. |
| MSH | prefix | letters | Landkreis Mansfeld-Südharz | Sachsen-Anhalt | sí | Asignado actualmente. |
| MSP | prefix | letters | Landkreis Main-Spessart | Bayern | sí | Asignado actualmente. |
| MST | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | sí | Derivado de Mecklenburg-Strelitz. Puede elegirse desde el 22.07.2013 en el marco de la liberalización de las placas de matrícula. |
| MT | prefix | letters | Unterwesterwaldkreis (Montabaur) / Westerwaldkreis | Rheinland-Pfalz | no | En proceso de retirada (ya no se asigna desde el 12.02.1979); tramitación: autoridad de matriculación del Westerwaldkreis. |
| MTK | prefix | letters | Main-Taunus-Kreis | Hessen | sí | Asignado actualmente. |
| MTL | prefix | letters | Landkreis Leipzig | Sachsen | sí | Derivado de Muldental. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 09.11.2012. |
| MU | prefix | letters | Landkreis München | Bayern | sí | Nuevo código («Münchner Umland»), asignado como placa personalizada desde el 19.01.2026. |
| MÜ | prefix | letters | Landkreis Mühldorf am Inn | Bayern | sí | Asignado actualmente. |
| MÜB | prefix | letters | Landkreis Bayreuth / Landkreis Hof | Bayern | sí | Derivado de Münchberg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10.07.2013. Utilizado por varios distritos de matriculación. |
| MUC | prefix | letters | Stadt München | Bayern | sí | Segundo código de la ciudad de Múnich, asignado desde diciembre de 2023. |
| MÜL | prefix | letters | Landkreis Breisgau-Hochschwarzwald | Baden-Württemberg | sí | Derivado de Müllheim. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 02.10.2023. |
| MÜN | prefix | letters | Landkreis Münsingen | Baden-Württemberg | no | En proceso de retirada (ya no se asigna desde el 01.01.1973); tramitación: autoridad de matriculación de Reutlingen. |
| MÜR | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | sí | Derivado de Müritz. Puede elegirse desde el 22.07.2013 en el marco de la liberalización de las placas de matrícula. |
| MW | prefix | letters | Landkreis Mittelsachsen | Sachsen | sí | Derivado de Mittweida. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 09.11.2012. |
| MY | prefix | letters | Landkreis Mayen-Koblenz | Rheinland-Pfalz | sí | Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 06.05.2013. |
| MYK | prefix | letters | Landkreis Mayen-Koblenz | Rheinland-Pfalz | sí | Asignado actualmente. |
| MZ | prefix | letters | Stadt Mainz / Landkreis Mainz-Bingen | Rheinland-Pfalz | sí | Utilizado por la ciudad y el distrito. |
| MZG | prefix | letters | Landkreis Merzig-Wadern | Saarland | sí | Asignado actualmente. |
| N | prefix | letters | Stadt Nürnberg / Landkreis Nürnberger Land | Bayern | sí | Utilizado por la ciudad y el distrito. |
| NAB | prefix | letters | Landkreis Amberg-Sulzbach / Landkreis Schwandorf | Bayern | sí | Derivado de Nabburg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 12.07.2013. Utilizado por varios distritos de matriculación. |
| NAI | prefix | letters | Landkreis Hof | Bayern | sí | Derivado de Naila. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 04.08.2014. |
| NAU | prefix | letters | Landkreis Havelland | Brandenburg | sí | Derivado de Nauen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 04.01.2016. |
| NB | prefix | letters | Stadt Neubrandenburg | Mecklenburg-Vorpommern | sí | En proceso de retirada para el antiguo distrito (tramitación: autoridad de matriculación de Mecklenburg-Strelitz). |
| ND | prefix | letters | Landkreis Neuburg-Schrobenhausen | Bayern | sí | Derivado de Neuburg an der Donau. |
| NDH | prefix | letters | Landkreis Nordhausen | Thüringen | sí | Asignado actualmente. |
| NE | prefix | letters | Rhein-Kreis Neuss | Nordrhein-Westfalen | sí | Asignado actualmente. |
| NEA | prefix | letters | Landkreis Neustadt an der Aisch-Bad Windsheim | Bayern | sí | Asignado actualmente. |
| NEB | prefix | letters | Burgenlandkreis | Sachsen-Anhalt | sí | Derivado de Nebra. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27.11.2012. |
| NEC | prefix | letters | Stadt Coburg / Landkreis Coburg | Bayern | sí | Derivado de Neustadt bei Coburg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10.07.2013. Utilizado por la ciudad y el distrito. Asignado por el Zweckverband Zulassungsstelle Coburg. |
| NEN | prefix | letters | Landkreis Schwandorf | Bayern | sí | Derivado de Neunburg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10.07.2013. |
| NES | prefix | letters | Landkreis Rhön-Grabfeld | Bayern | sí | Derivado de Neustadt an der Saale. |
| NEU | prefix | letters | Landkreis Breisgau-Hochschwarzwald | Baden-Württemberg | sí | Derivado de Neustadt. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 02.10.2023. |
| NEW | prefix | letters | Landkreis Neustadt an der Waldnaab | Bayern | sí | Asignado actualmente. |
| NF | prefix | letters | Kreis Nordfriesland | Schleswig-Holstein | sí | Asignado actualmente. |
| NH | prefix | letters | Landkreis Sonneberg | Thüringen | sí | Derivado de Neuhaus. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 29.11.2012. |
| NI | prefix | letters | Landkreis Nienburg/Weser | Niedersachsen | sí | Asignado actualmente. |
| NIB | prefix | letters | Kreis Südtondern | Schleswig-Holstein | no | En proceso de retirada (ya no se asigna desde el 26.04.1970); tramitación: autoridad de matriculación de Nordfriesland. |
| NK | prefix | letters | Landkreis Neunkirchen | Saarland | sí | Asignado actualmente. |
| NM | prefix | letters | Landkreis Neumarkt in der Oberpfalz | Bayern | sí | Asignado actualmente. |
| NMB | prefix | letters | Burgenlandkreis | Sachsen-Anhalt | sí | Derivado de Naumburg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27.11.2012. |
| NMS | prefix | letters | Stadt Neumünster | Schleswig-Holstein | sí | Asignado actualmente. |
| NÖ | prefix | letters | Landkreis Donau-Ries | Bayern | sí | Derivado de Nördlingen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10.07.2013. |
| NOH | prefix | letters | Landkreis Grafschaft Bentheim | Niedersachsen | sí | Derivado de Nordhorn. |
| NOL | prefix | letters | Landkreis Görlitz | Sachsen | sí | Derivado de Niederschlesische Oberlausitz. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 09.11.2012. |
| NOM | prefix | letters | Landkreis Northeim | Niedersachsen | sí | Asignado actualmente. |
| NOR | prefix | letters | Landkreis Aurich | Niedersachsen | sí | Derivado de Norden. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 15.11.2012. |
| NP | prefix | letters | Landkreis Ostprignitz-Ruppin | Brandenburg | sí | Derivado de Neuruppin. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 18.03.2013. |
| NR | prefix | letters | Landkreis Neuwied | Rheinland-Pfalz | sí | Derivado de Neuwied am Rhein. |
| NRÜ | prefix | letters | Landkreis Neustadt am Rübenberge | Niedersachsen | no | En proceso de retirada (ya no se asigna desde el 01.03.1974); tramitación: autoridad de matriculación de la Region Hannover. Reintroducción anunciada en la Region Hannover (prevista para 2027), aún no asignado. |
| NT | prefix | letters | Landkreis Esslingen | Baden-Württemberg | sí | Derivado de Nürtingen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10.11.2014. |
| NU | prefix | letters | Landkreis Neu-Ulm | Bayern | sí | Asignado actualmente. |
| NVP | prefix | letters | Landkreis Vorpommern-Rügen ohne die Stadt Stralsund | Mecklenburg-Vorpommern | sí | Derivado de Nordvorpommern. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 15.03.2013. |
| NW | prefix | letters | Stadt Neustadt an der Weinstraße | Rheinland-Pfalz | sí | En proceso de retirada para el antiguo distrito (tramitación: autoridad de matriculación de Bad Dürkheim). |
| NWM | prefix | letters | Landkreis Nordwestmecklenburg ohne die Stadt Wismar | Mecklenburg-Vorpommern | sí | Asignado actualmente. |
| NY | prefix | letters | Landkreis Görlitz | Sachsen | sí | Derivado de Niesky. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 09.11.2012. |
| NZ | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | sí | Derivado de Neustrelitz. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 18.03.2013. |
| OA | prefix | letters | Landkreis Oberallgäu | Bayern | sí | Asignado actualmente. |
| OAL | prefix | letters | Landkreis Ostallgäu | Bayern | sí | Asignado actualmente. |
| OB | prefix | letters | Stadt Oberhausen | Nordrhein-Westfalen | sí | Asignado actualmente. |
| OBB | prefix | letters | Landkreis Miltenberg | Bayern | sí | Derivado de Obernburg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 15.01.2018. |
| OBG | prefix | letters | Landkreis Stendal | Sachsen-Anhalt | sí | Derivado de Osterburg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27.11.2012. |
| OC | prefix | letters | Landkreis Börde | Sachsen-Anhalt | sí | Derivado de Oschersleben. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27.11.2012. |
| OCH | prefix | letters | Landkreis Würzburg | Bayern | sí | Derivado de Ochsenfurt. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10.07.2013. |
| OD | prefix | letters | Kreis Stormarn | Schleswig-Holstein | sí | Derivado de Bad Oldesloe. |
| OE | prefix | letters | Kreis Olpe | Nordrhein-Westfalen | sí | Asignado actualmente. |
| OF | prefix | letters | Stadt Offenbach am Main / Landkreis Offenbach | Hessen | sí | Utilizado por la ciudad y el distrito. |
| OG | prefix | letters | Ortenaukreis | Baden-Württemberg | sí | Derivado de Offenburg. |
| OH | prefix | letters | Kreis Ostholstein | Schleswig-Holstein | sí | Asignado actualmente. |
| OHA | prefix | letters | Landkreis Göttingen ohne die Stadt Göttingen | Niedersachsen | sí | Derivado de Osterode am Harz. Puede elegirse desde el 01.11.2016 en el marco de la liberalización de las placas de matrícula. |
| ÖHR | prefix | letters | Hohenlohekreis | Baden-Württemberg | sí | Derivado de Öhringen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10.02.2015. |
| OHV | prefix | letters | Landkreis Oberhavel | Brandenburg | sí | Asignado actualmente. |
| OHZ | prefix | letters | Landkreis Osterholz | Niedersachsen | sí | Asignado actualmente. |
| OK | prefix | letters | Landkreis Börde | Sachsen-Anhalt | sí | Derivado de Ohrekreis. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27.11.2012. |
| OL | prefix | letters | Stadt Oldenburg / Landkreis Oldenburg | Niedersachsen | sí | Utilizado por la ciudad y el distrito. |
| OLD | prefix | letters | Kreis Oldenburg in Holstein | Schleswig-Holstein | no | En proceso de retirada (ya no se asigna desde el 26.04.1970); tramitación: autoridad de matriculación de Ostholstein. |
| OP | prefix | letters | Stadt Leverkusen | Nordrhein-Westfalen | sí | Derivado de Opladen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 03.08.2015. |
| OPR | prefix | letters | Landkreis Ostprignitz-Ruppin | Brandenburg | sí | Asignado actualmente. |
| OR | prefix | letters | Landkreis Oranienburg | Brandenburg | no | En proceso de retirada (ya no se asigna desde el 01.01.1994); tramitación: autoridad de matriculación de Oberhavel. |
| OS | prefix | letters | Stadt Osnabrück / Landkreis Osnabrück | Niedersachsen | sí | Utilizado por la ciudad y el distrito. |
| OSL | prefix | letters | Landkreis Oberspreewald-Lausitz | Brandenburg | sí | Asignado actualmente. |
| OTT | prefix | letters | Landkreis Land Hadeln | Niedersachsen | no | En proceso de retirada (ya no se asigna desde el 05.04.1978); tramitación: autoridad de matriculación de Cuxhaven. |
| OTW | prefix | letters | Landkreis Neunkirchen | Saarland | sí | Derivado de Ottweiler. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 18.10.2021. |
| OVI | prefix | letters | Landkreis Schwandorf | Bayern | sí | Derivado de Oberviechtach. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10.07.2013. |
| OVL | prefix | letters | Vogtlandkreis | Sachsen | sí | Derivado de Obervogtland. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 09.11.2012. |
| OVP | prefix | letters | Landkreis Vorpommern-Greifswald | Mecklenburg-Vorpommern | no | Sigue establecido según el KBA, pero no se asigna. Antiguo código del distrito de Ostvorpommern, en proceso de retirada. |
| OZ | prefix | letters | Landkreis Nordsachsen | Sachsen | sí | Derivado de Oschatz. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 09.11.2012. |
| P | prefix | letters | Stadt Potsdam | Brandenburg | sí | En proceso de retirada para el antiguo distrito (tramitación: autoridad de matriculación de Potsdam-Mittelmark). |
| PA | prefix | letters | Stadt Passau / Landkreis Passau | Bayern | sí | Utilizado por la ciudad y el distrito. |
| PAF | prefix | letters | Landkreis Pfaffenhofen an der Ilm | Bayern | sí | Asignado actualmente. |
| PAN | prefix | letters | Landkreis Rottal-Inn | Bayern | sí | Derivado de Pfarrkirchen. |
| PAR | prefix | letters | Landkreis Kelheim / Landkreis Neumarkt in der Oberpfalz | Bayern | sí | Derivado de Parsberg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10.07.2013. Utilizado por varios distritos de matriculación. |
| PB | prefix | letters | Kreis Paderborn | Nordrhein-Westfalen | sí | Asignado actualmente. |
| PCH | prefix | letters | Landkreis Ludwigslust-Parchim | Mecklenburg-Vorpommern | sí | Puede elegirse desde el 01.08.2013 en el marco de la liberalización de las placas de matrícula. |
| PE | prefix | letters | Landkreis Peine | Niedersachsen | sí | Asignado actualmente. |
| PEG | prefix | letters | Landkreis Bayreuth / Landkreis Forchheim / Landkreis Nürnberger Land | Bayern | sí | Derivado de Pegnitz. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10.07.2013. Utilizado por varios distritos de matriculación. |
| PER | prefix | letters | Landkreis Perleberg | Brandenburg | no | En proceso de retirada (ya no se asigna desde el 01.01.1994); tramitación: autoridad de matriculación de Prignitz. |
| PF | prefix | letters | Stadt Pforzheim / Enzkreis | Baden-Württemberg | sí | Utilizado por la ciudad y el distrito. |
| PI | prefix | letters | Kreis Pinneberg | Schleswig-Holstein | sí | Asignado actualmente. |
| PIR | prefix | letters | Landkreis Sächsische Schweiz-Osterzgebirge | Sachsen | sí | Derivado de Pirna. |
| PK | prefix | letters | Landkreis Pritzwalk | Brandenburg | no | En proceso de retirada (ya no se asigna desde el 01.01.1994); tramitación: autoridad de matriculación de Prignitz. |
| PL | prefix | letters | Vogtlandkreis | Sachsen | sí | Derivado de Plauen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 09.11.2012. |
| PLÖ | prefix | letters | Kreis Plön | Schleswig-Holstein | sí | Asignado actualmente. |
| PM | prefix | letters | Landkreis Potsdam-Mittelmark | Brandenburg | sí | Asignado actualmente. |
| PN | prefix | letters | Saale-Orla-Kreis | Thüringen | sí | Derivado de Pößneck. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 29.11.2012. |
| PR | prefix | letters | Landkreis Prignitz | Brandenburg | sí | Asignado actualmente. |
| PRÜ | prefix | letters | Eifelkreis Bitburg-Prüm | Rheinland-Pfalz | sí | Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 14.11.2012. |
| PS | prefix | letters | Stadt Pirmasens / Landkreis Südwestpfalz | Rheinland-Pfalz | sí | Utilizado por la ciudad y el distrito. |
| PW | prefix | letters | Landkreis Vorpommern-Greifswald ohne die Stadt Greifswald | Mecklenburg-Vorpommern | sí | Derivado de Pasewalk. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 14.03.2013. |
| PZ | prefix | letters | Landkreis Uckermark | Brandenburg | sí | Derivado de Prenzlau. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 03.04.2014. |
| QFT | prefix | letters | Saalekreis | Sachsen-Anhalt | sí | Derivado de Querfurt. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27.11.2012. |
| QLB | prefix | letters | Landkreis Harz | Sachsen-Anhalt | sí | Derivado de Quedlinburg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27.11.2012. |
| R | prefix | letters | Stadt Regensburg / Landkreis Regensburg | Bayern | sí | Utilizado por la ciudad y el distrito. |
| RA | prefix | letters | Landkreis Rastatt | Baden-Württemberg | sí | Asignado actualmente. |
| RC | prefix | letters | Vogtlandkreis | Sachsen | sí | Derivado de Reichenbach. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 09.11.2012. |
| RD | prefix | letters | Kreis Rendsburg-Eckernförde | Schleswig-Holstein | sí | Asignado actualmente. |
| RDG | prefix | letters | Landkreis Vorpommern-Rügen ohne die Stadt Stralsund | Mecklenburg-Vorpommern | sí | Derivado de Ribnitz-Damgarten. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 15.03.2013. |
| RE | prefix | letters | Kreis Recklinghausen | Nordrhein-Westfalen | sí | Asignado actualmente. |
| REG | prefix | letters | Landkreis Regen | Bayern | sí | Asignado actualmente. |
| REH | prefix | letters | Landkreis Hof / Landkreis Wunsiedel im Fichtelgebirge | Bayern | sí | Derivado de Rehau. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10.07.2013. Utilizado por varios distritos de matriculación. |
| REI | prefix | letters | Landkreis Berchtesgadener Land | Bayern | sí | Derivado de Bad Reichenhall. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 15.09.2016. |
| RG | prefix | letters | Landkreis Meißen | Sachsen | sí | Derivado de Riesa, Großenhain. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 09.11.2012. |
| RH | prefix | letters | Landkreis Roth | Bayern | sí | Asignado actualmente. |
| RI | prefix | letters | Landkreis Schaumburg | Niedersachsen | sí | Derivado de Rinteln. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 15.11.2012. |
| RID | prefix | letters | Landkreis Kelheim | Bayern | sí | Derivado de Riedenburg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10.07.2013. |
| RIE | prefix | letters | Landkreis Meißen | Sachsen | sí | Derivado de Riesa. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 09.11.2012. |
| RL | prefix | letters | Landkreis Mittelsachsen | Sachsen | sí | Derivado de Rochlitz. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 09.11.2012. |
| RM | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | sí | Derivado de Röbel/Müritz. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 18.03.2013. |
| RN | prefix | letters | Landkreis Havelland | Brandenburg | sí | Derivado de Rathenow. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 04.01.2016. |
| RO | prefix | letters | Stadt Rosenheim / Landkreis Rosenheim | Bayern | sí | Utilizado por la ciudad y el distrito. |
| ROD | prefix | letters | Landkreis Cham / Landkreis Schwandorf | Bayern | sí | Derivado de Roding. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10.07.2013. Utilizado por varios distritos de matriculación. |
| ROF | prefix | letters | Landkreis Hersfeld-Rotenburg | Hessen | sí | Derivado de Rotenburg an der Fulda. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 01.08.2013. |
| ROK | prefix | letters | Donnersbergkreis | Rheinland-Pfalz | sí | Derivado de Rockenhausen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 15.07.2013. |
| ROL | prefix | letters | Landkreis Kelheim / Landkreis Landshut | Bayern | sí | Derivado de Rottenburg an der Laaber. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10.07.2013. Utilizado por varios distritos de matriculación. |
| ROS | prefix | letters | Landkreis Rostock | Mecklenburg-Vorpommern | sí | Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 18.03.2013. |
| ROT | prefix | letters | Landkreis Ansbach | Bayern | sí | Derivado de Rothenburg ob der Tauber. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10.07.2013. |
| ROW | prefix | letters | Landkreis Rotenburg (Wümme) | Niedersachsen | sí | Asignado actualmente. |
| RP | prefix | letters | Rhein-Pfalz-Kreis | Rheinland-Pfalz | sí | Asignado actualmente. |
| RS | prefix | letters | Stadt Remscheid | Nordrhein-Westfalen | sí | Asignado actualmente. |
| RSL | prefix | letters | Stadt Dessau-Roßlau | Sachsen-Anhalt | sí | Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27.11.2012. |
| RT | prefix | letters | Landkreis Reutlingen | Baden-Württemberg | sí | Asignado actualmente. |
| RU | prefix | letters | Landkreis Saalfeld-Rudolstadt | Thüringen | sí | Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 29.11.2012. |
| RÜD | prefix | letters | Rheingau-Taunus-Kreis | Hessen | sí | Derivado de Rüdesheim. |
| RÜG | prefix | letters | Landkreis Vorpommern-Rügen ohne die Stadt Stralsund | Mecklenburg-Vorpommern | sí | Puede elegirse desde el 15.03.2013 en el marco de la liberalización de las placas de matrícula. |
| RV | prefix | letters | Landkreis Ravensburg | Baden-Württemberg | sí | Asignado actualmente. |
| RW | prefix | letters | Landkreis Rottweil | Baden-Württemberg | sí | Asignado actualmente. |
| RY | prefix | letters | Stadt Rheydt | Nordrhein-Westfalen | no | En proceso de retirada (ya no se asigna desde el 01.01.1975); tramitación: autoridad de matriculación de la ciudad de Mönchengladbach. |
| RZ | prefix | letters | Kreis Herzogtum Lauenburg | Schleswig-Holstein | sí | Derivado de Ratzeburg. |
| S | prefix | letters | Stadt Stuttgart | Baden-Württemberg | sí | Asignado actualmente. |
| SAB | prefix | letters | Landkreis Trier-Saarburg | Rheinland-Pfalz | sí | Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 19.11.2012. |
| SAD | prefix | letters | Landkreis Schwandorf | Bayern | sí | Asignado actualmente. |
| SÄK | prefix | letters | Landkreis Waldshut | Baden-Württemberg | sí | Derivado de Bad Säckingen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 15.03.2021. |
| SAN | prefix | letters | Landkreis Hof / Landkreis Kronach / Landkreis Kulmbach | Bayern | sí | Derivado de Stadtsteinach. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10.07.2013. Utilizado por varios distritos de matriculación. |
| SAW | prefix | letters | Altmarkkreis Salzwedel | Sachsen-Anhalt | sí | Asignado actualmente. |
| SB | prefix | letters | Regionalverband Saarbrücken ohne die Stadt Völklingen | Saarland | sí | Asignado actualmente. |
| SBG | prefix | letters | Landkreis Vorpommern-Greifswald ohne die Stadt Greifswald | Mecklenburg-Vorpommern | sí | Derivado de Strasburg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10.07.2013. |
| SBK | prefix | letters | Salzlandkreis | Sachsen-Anhalt | sí | Derivado de Schönebeck. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27.11.2012. |
| SC | prefix | letters | Stadt Schwabach | Bayern | sí | En proceso de retirada para el antiguo distrito (tramitación: autoridad de matriculación de Roth). |
| SCZ | prefix | letters | Saale-Orla-Kreis | Thüringen | sí | Derivado de Schleiz. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 29.11.2012. |
| SDH | prefix | letters | Kyffhäuserkreis | Thüringen | sí | Derivado de Sondershausen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 29.11.2012. |
| SDL | prefix | letters | Landkreis Stendal | Sachsen-Anhalt | sí | Asignado actualmente. |
| SDT | prefix | letters | Landkreis Uckermark | Brandenburg | sí | Derivado de Schwedt. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 03.04.2014. |
| SE | prefix | letters | Kreis Segeberg | Schleswig-Holstein | sí | Asignado actualmente. |
| SEB | prefix | letters | Landkreis Sächsische Schweiz-Osterzgebirge | Sachsen | sí | Derivado de Sebnitz. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 12.11.2012. |
| SEE | prefix | letters | Landkreis Märkisch-Oderland | Brandenburg | sí | Derivado de Seelow. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 18.03.2013. |
| SEF | prefix | letters | Landkreis Neustadt an der Aisch-Bad Windsheim | Bayern | sí | Derivado de Scheinfeld. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10.07.2013. |
| SEL | prefix | letters | Landkreis Wunsiedel im Fichtelgebirge | Bayern | sí | Derivado de Selb. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10.07.2013. |
| SF | prefix | letters | Landkreis Sonthofen / Landkreis Oberallgäu | Bayern | no | En proceso de retirada (ya no se asigna desde el 12.02.1979); tramitación: autoridad de matriculación de Oberallgäu. |
| SFA | prefix | letters | Landkreis Soltau-Fallingbostel | Niedersachsen | no | En proceso de retirada (ya no se asigna desde el 01.08.2011); tramitación: autoridad de matriculación del Heidekreis. |
| SFB | prefix | letters | Landkreis Oberspreewald-Lausitz | Brandenburg | sí | Derivado de Senftenberg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 15.03.2013. |
| SFT | prefix | letters | Salzlandkreis | Sachsen-Anhalt | sí | Derivado de Staßfurt. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27.11.2012. |
| SG | prefix | letters | Stadt Solingen | Nordrhein-Westfalen | sí | Asignado actualmente. |
| SGH | prefix | letters | Landkreis Mansfeld-Südharz | Sachsen-Anhalt | sí | Derivado de Sangerhausen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27.11.2012. |
| SHA | prefix | letters | Landkreis Schwäbisch Hall | Baden-Württemberg | sí | Asignado actualmente. |
| SHG | prefix | letters | Landkreis Schaumburg | Niedersachsen | sí | Derivado de Stadthagen. |
| SHK | prefix | letters | Saale-Holzland-Kreis | Thüringen | sí | Asignado actualmente. |
| SHL | prefix | letters | Stadt Suhl | Thüringen | sí | En proceso de retirada para el antiguo distrito (tramitación: autoridad de matriculación de Hildburghausen). |
| SI | prefix | letters | Kreis Siegen-Wittgenstein | Nordrhein-Westfalen | sí | Asignado actualmente. |
| SIG | prefix | letters | Landkreis Sigmaringen | Baden-Württemberg | sí | Asignado actualmente. |
| SIM | prefix | letters | Rhein-Hunsrück-Kreis | Rheinland-Pfalz | sí | Derivado de Simmern. |
| SK | prefix | letters | Saalekreis | Sachsen-Anhalt | sí | Asignado actualmente. |
| SL | prefix | letters | Kreis Schleswig-Flensburg | Schleswig-Holstein | sí | Asignado actualmente. |
| SLE | prefix | letters | Kreis Düren / Kreis Euskirchen | Nordrhein-Westfalen | sí | Derivado de Schleiden. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 20.02.2013. Utilizado por varios distritos de matriculación. |
| SLF | prefix | letters | Landkreis Saalfeld-Rudolstadt | Thüringen | sí | Asignado actualmente. |
| SLG | prefix | letters | Landkreis Ravensburg / Landkreis Sigmaringen | Baden-Württemberg | sí | Derivado de Saulgau. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 22.07.2020. Utilizado por varios distritos de matriculación. |
| SLK | prefix | letters | Salzlandkreis | Sachsen-Anhalt | sí | Asignado actualmente. |
| SLN | prefix | letters | Landkreis Altenburger Land | Thüringen | sí | Derivado de Schmölln. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 29.11.2012. |
| SLS | prefix | letters | Landkreis Saarlouis | Saarland | sí | Asignado actualmente. |
| SLÜ | prefix | letters | Main-Kinzig-Kreis | Hessen | sí | Derivado de Schlüchtern. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 02.01.2013. |
| SLZ | prefix | letters | Wartburgkreis | Thüringen | sí | Derivado de Bad Salzungen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 29.11.2012. |
| SM | prefix | letters | Landkreis Schmalkalden-Meiningen | Thüringen | sí | Asignado actualmente. |
| SMÜ | prefix | letters | Landkreis Augsburg | Bayern | sí | Derivado de Schwabmünchen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 01.03.2017. |
| SN | prefix | letters | Stadt Schwerin | Mecklenburg-Vorpommern | sí | En proceso de retirada para el antiguo distrito (tramitación: autoridad de matriculación de Ludwigslust-Parchim). |
| SNH | prefix | letters | Rhein-Neckar-Kreis | Baden-Württemberg | sí | Derivado de Sinsheim. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 01.10.2026. |
| SO | prefix | letters | Kreis Soest | Nordrhein-Westfalen | sí | Asignado actualmente. |
| SOB | prefix | letters | Landkreis Neuburg-Schrobenhausen | Bayern | sí | Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10.07.2013. |
| SOG | prefix | letters | Landkreis Weilheim-Schongau | Bayern | sí | Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 16.09.2013. |
| SOK | prefix | letters | Saale-Orla-Kreis | Thüringen | sí | Asignado actualmente. |
| SOL | prefix | letters | Landkreis Soltau | Niedersachsen | no | En proceso de retirada (ya no se asigna desde el 05.04.1978); tramitación: autoridad de matriculación del Heidekreis. |
| SÖM | prefix | letters | Landkreis Sömmerda | Thüringen | sí | Asignado actualmente. |
| SON | prefix | letters | Landkreis Sonneberg | Thüringen | sí | Asignado actualmente. |
| SP | prefix | letters | Stadt Speyer | Rheinland-Pfalz | sí | En proceso de retirada para el antiguo distrito (tramitación: autoridad de matriculación de Rhein-Pfalz-Kreis). |
| SPB | prefix | letters | Landkreis Spree-Neiße | Brandenburg | sí | Derivado de Spremberg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 19.03.2013. |
| SPN | prefix | letters | Landkreis Spree-Neiße | Brandenburg | sí | Asignado actualmente. |
| SPR | prefix | letters | Landkreis Springe | Niedersachsen | no | En proceso de retirada (ya no se asigna desde el 01.03.1974); tramitación: autoridad de matriculación de la Region Hannover. Reintroducción anunciada en la Region Hannover (prevista para 2027), aún no asignado. |
| SR | prefix | letters | Landkreis Straubing-Bogen / Stadt Straubing | Bayern | sí | Utilizado por la ciudad y el distrito. |
| SRB | prefix | letters | Landkreis Märkisch-Oderland | Brandenburg | sí | Derivado de Strausberg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 18.03.2013. |
| SRO | prefix | letters | Saale-Holzland-Kreis | Thüringen | sí | Derivado de Stadtroda. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 29.11.2012. |
| ST | prefix | letters | Kreis Steinfurt | Nordrhein-Westfalen | sí | Asignado actualmente. |
| STA | prefix | letters | Landkreis Starnberg | Bayern | sí | Asignado actualmente. |
| STB | prefix | letters | Landkreis Ludwigslust-Parchim | Mecklenburg-Vorpommern | sí | Derivado de Sternberg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 01.08.2013. |
| STD | prefix | letters | Landkreis Stade | Niedersachsen | sí | Asignado actualmente. |
| STE | prefix | letters | Landkreis Lichtenfels | Bayern | sí | Derivado de Staffelstein. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 16.07.2013. |
| STH | prefix | letters | Landkreis Schaumburg-Lippe | Niedersachsen | no | En proceso de retirada (ya no se asigna desde el 05.04.1978); tramitación: autoridad de matriculación de Schaumburg. |
| STL | prefix | letters | Erzgebirgskreis | Sachsen | sí | Derivado de Stollberg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 09.11.2012. |
| STO | prefix | letters | Landkreis Konstanz / Landkreis Sigmaringen | Baden-Württemberg | sí | Derivado de Stockach. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 01.03.2021. Utilizado por varios distritos de matriculación. |
| SU | prefix | letters | Rhein-Sieg-Kreis | Nordrhein-Westfalen | sí | Derivado de Siegburg. |
| SUL | prefix | letters | Landkreis Amberg-Sulzbach | Bayern | sí | Derivado de Sulzbach-Rosenberg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 12.07.2013. |
| SÜW | prefix | letters | Landkreis Südliche Weinstraße | Rheinland-Pfalz | sí | Asignado actualmente. |
| SW | prefix | letters | Stadt Schweinfurt / Landkreis Schweinfurt | Bayern | sí | Utilizado por la ciudad y el distrito. |
| SWA | prefix | letters | Rheingau-Taunus-Kreis | Hessen | sí | Derivado de Schwalbach. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 15.08.2013. |
| SY | prefix | letters | Landkreis Diepholz | Niedersachsen | sí | Derivado de Syke. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 23.04.2018. |
| SZ | prefix | letters | Stadt Salzgitter | Niedersachsen | sí | Asignado actualmente. |
| SZB | prefix | letters | Erzgebirgskreis | Sachsen | sí | Derivado de Schwarzenberg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 09.11.2012. |
| TBB | prefix | letters | Main-Tauber-Kreis | Baden-Württemberg | sí | Derivado de Tauberbischofsheim. |
| TDO | prefix | letters | Landkreis Nordsachsen | Sachsen | sí | Derivado de Torgau, Delitzsch, Oschatz. |
| TE | prefix | letters | Kreis Steinfurt | Nordrhein-Westfalen | sí | Derivado de Tecklenburg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 03.07.2013. |
| TET | prefix | letters | Landkreis Rostock | Mecklenburg-Vorpommern | sí | Derivado de Teterow. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 18.03.2013. |
| TF | prefix | letters | Landkreis Teltow-Fläming | Brandenburg | sí | Asignado actualmente. |
| TG | prefix | letters | Landkreis Nordsachsen | Sachsen | sí | Derivado de Torgau. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 09.11.2012. |
| TIR | prefix | letters | Landkreis Tirschenreuth | Bayern | sí | Asignado actualmente. |
| TO | prefix | letters | Landkreis Nordsachsen | Sachsen | sí | Derivado de Torgau, Oschatz. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 09.11.2012. |
| TÖL | prefix | letters | Landkreis Bad Tölz-Wolfratshausen | Bayern | sí | Asignado actualmente. |
| TÖN | prefix | letters | Kreis Eiderstedt | Schleswig-Holstein | no | En proceso de retirada (ya no se asigna desde el 26.04.1970); tramitación: autoridad de matriculación de Nordfriesland. |
| TP | prefix | letters | Landkreis Uckermark | Brandenburg | sí | Derivado de Templin. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 03.04.2014. |
| TR | prefix | letters | Stadt Trier / Landkreis Trier-Saarburg | Rheinland-Pfalz | sí | Utilizado por la ciudad y el distrito. |
| TS | prefix | letters | Landkreis Traunstein | Bayern | sí | Asignado actualmente. |
| TT | prefix | letters | Bodenseekreis | Baden-Württemberg | sí | Derivado de Tettnang. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 03.02.2020. |
| TÜ | prefix | letters | Landkreis Tübingen | Baden-Württemberg | sí | Asignado actualmente. |
| TUT | prefix | letters | Landkreis Tuttlingen | Baden-Württemberg | sí | Asignado actualmente. |
| ÜB | prefix | letters | Bodenseekreis / Landkreis Ravensburg / Landkreis Sigmaringen | Baden-Württemberg | sí | Derivado de Überlingen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 03.02.2020. Utilizado por varios distritos de matriculación. |
| UE | prefix | letters | Landkreis Uelzen | Niedersachsen | sí | Asignado actualmente. |
| UEM | prefix | letters | Landkreis Vorpommern-Greifswald ohne die Stadt Greifswald | Mecklenburg-Vorpommern | sí | Derivado de Ueckermünde. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 14.03.2013. |
| UER | prefix | letters | Landkreis Vorpommern-Greifswald | Mecklenburg-Vorpommern | no | Sigue establecido según el KBA, pero no se asigna. Antiguo código del distrito de Uecker-Randow, en proceso de retirada. |
| UFF | prefix | letters | Landkreis Neustadt an der Aisch-Bad Windsheim | Bayern | sí | Derivado de Uffenheim. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10.07.2013. |
| UH | prefix | letters | Unstrut-Hainich-Kreis | Thüringen | sí | Asignado actualmente. |
| UL | prefix | letters | Stadt Ulm / Alb-Donau-Kreis | Baden-Württemberg | sí | Utilizado por la ciudad y el distrito. |
| UM | prefix | letters | Landkreis Uckermark | Brandenburg | sí | Asignado actualmente. |
| UN | prefix | letters | Kreis Unna | Nordrhein-Westfalen | sí | Asignado actualmente. |
| USI | prefix | letters | Hochtaunuskreis | Hessen | sí | Derivado de Usingen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 02.01.2013. |
| V | prefix | letters | Vogtlandkreis | Sachsen | sí | Asignado actualmente. |
| VAI | prefix | letters | Landkreis Ludwigsburg | Baden-Württemberg | sí | Derivado de Vaihingen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 14.07.2014. |
| VB | prefix | letters | Vogelsbergkreis | Hessen | sí | Asignado actualmente. |
| VEC | prefix | letters | Landkreis Vechta | Niedersachsen | sí | Asignado actualmente. |
| VER | prefix | letters | Landkreis Verden | Niedersachsen | sí | Asignado actualmente. |
| VG | prefix | letters | Landkreis Vorpommern-Greifswald | Mecklenburg-Vorpommern | sí | Asignado actualmente. |
| VIB | prefix | letters | Landkreis Landshut / Landkreis Mühldorf a.Inn / Landkreis Rottal-Inn | Bayern | sí | Derivado de Vilsbiburg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10.07.2013. Utilizado por varios distritos de matriculación. |
| VIE | prefix | letters | Kreis Viersen | Nordrhein-Westfalen | sí | Asignado actualmente. |
| VIT | prefix | letters | Landkreis Regen | Bayern | sí | Derivado de Viechtach. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 01.03.2018. |
| VK | prefix | letters | Stadt Völklingen | Saarland | sí | Asignado actualmente. |
| VL | prefix | letters | Landkreis Villingen | Baden-Württemberg | no | En proceso de retirada (ya no se asigna desde el 01.01.1972); tramitación: autoridad de matriculación del Schwarzwald-Baar-Kreis. |
| VOF | prefix | letters | Landkreis Vilshofen | Bayern | no | En proceso de retirada (ya no se asigna desde el 01.05.1973); tramitación: autoridades de matriculación de Passau y Deggendorf. |
| VOH | prefix | letters | Landkreis Neustadt an der Waldnaab | Bayern | sí | Derivado de Vohenstrauß. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10.07.2013. |
| VR | prefix | letters | Landkreis Vorpommern-Rügen ohne die Stadt Stralsund | Mecklenburg-Vorpommern | sí | Asignado actualmente. |
| VS | prefix | letters | Schwarzwald-Baar-Kreis | Baden-Württemberg | sí | Derivado de Villingen-Schwenningen. |
| W | prefix | letters | Stadt Wuppertal | Nordrhein-Westfalen | sí | Asignado actualmente. |
| WA | prefix | letters | Landkreis Waldeck-Frankenberg | Hessen | sí | Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 04.11.2013. |
| WAF | prefix | letters | Kreis Warendorf | Nordrhein-Westfalen | sí | Asignado actualmente. |
| WAK | prefix | letters | Wartburgkreis | Thüringen | sí | Asignado actualmente. |
| WAN | prefix | letters | Stadt Herne | Nordrhein-Westfalen | sí | Derivado de Wanne. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 12.12.2012. |
| WAR | prefix | letters | Kreis Höxter | Nordrhein-Westfalen | sí | Derivado de Warburg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 08.11.2019. |
| WAT | prefix | letters | Stadt Bochum | Nordrhein-Westfalen | sí | Derivado de Wattenscheid. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 14.11.2012. |
| WB | prefix | letters | Landkreis Wittenberg | Sachsen-Anhalt | sí | Asignado actualmente. |
| WBG | prefix | letters | Stadt Wolfsburg | Niedersachsen | no | Establecido según el KBA, pero no se asigna (Wolfsburg utiliza WOB). |
| WBS | prefix | letters | Landkreis Eichsfeld | Thüringen | sí | Derivado de Worbis. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 29.11.2012. |
| WD | prefix | letters | Kreis Wiedenbrück | Nordrhein-Westfalen | no | En proceso de retirada (ya no se asigna desde el 01.01.1973); tramitación: autoridad de matriculación de Gütersloh. |
| WDA | prefix | letters | Landkreis Zwickau | Sachsen | sí | Derivado de Werdau. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 09.11.2012. |
| WE | prefix | letters | Stadt Weimar | Thüringen | sí | En proceso de retirada para el antiguo distrito (tramitación: autoridad de matriculación de Weimarer Land). |
| WEB | prefix | letters | Oberwesterwaldkreis | Rheinland-Pfalz | no | En proceso de retirada (ya no se asigna desde el 16.03.1974); tramitación: autoridad de matriculación del Westerwaldkreis. |
| WEG | prefix | letters | Landkreis Wegscheid | Bayern | no | En proceso de retirada (ya no se asigna desde el 01.05.1973); tramitación: autoridad de matriculación de Passau. |
| WEL | prefix | letters | Landkreis Limburg-Weilburg | Hessen | sí | Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 02.01.2013. |
| WEM | prefix | letters | Landkreis Wesermünde | Niedersachsen | no | En proceso de retirada (ya no se asigna desde el 05.04.1978); tramitación: autoridad de matriculación de Cuxhaven. |
| WEN | prefix | letters | Stadt Weiden in der Oberpfalz | Bayern | sí | Asignado actualmente. |
| WER | prefix | letters | Landkreis Augsburg / Landkreis Dillingen an der Donau | Bayern | sí | Derivado de Wertingen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10.07.2013. Utilizado por varios distritos de matriculación. |
| WES | prefix | letters | Kreis Wesel | Nordrhein-Westfalen | sí | Asignado actualmente. |
| WF | prefix | letters | Landkreis Wolfenbüttel | Niedersachsen | sí | Asignado actualmente. |
| WG | prefix | letters | Landkreis Ravensburg | Baden-Württemberg | sí | Derivado de Wangen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 22.07.2020. |
| WHV | prefix | letters | Stadt Wilhelmshaven | Niedersachsen | sí | Asignado actualmente. |
| WI | prefix | letters | Stadt Wiesbaden | Hessen | sí | Asignado actualmente. |
| WIL | prefix | letters | Landkreis Bernkastel-Wittlich | Rheinland-Pfalz | sí | Asignado actualmente. |
| WIS | prefix | letters | Landkreis Nordwestmecklenburg ohne die Stadt Wismar | Mecklenburg-Vorpommern | sí | Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 02.04.2013. |
| WIT | prefix | letters | Ennepe-Ruhr-Kreis | Nordrhein-Westfalen | sí | Derivado de Witten. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 14.11.2012. |
| WIZ | prefix | letters | Werra-Meißner-Kreis | Hessen | sí | Derivado de Witzenhausen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 16.09.2013. |
| WK | prefix | letters | Landkreis Ostprignitz-Ruppin | Brandenburg | sí | Derivado de Wittstock. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 18.03.2013. |
| WL | prefix | letters | Landkreis Harburg | Niedersachsen | sí | Derivado de Winsen (Luhe). |
| WLG | prefix | letters | Landkreis Vorpommern-Greifswald ohne die Stadt Greifswald | Mecklenburg-Vorpommern | sí | Derivado de Wolgast. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 14.03.2013. |
| WM | prefix | letters | Landkreis Weilheim-Schongau | Bayern | sí | Asignado actualmente. |
| WMS | prefix | letters | Landkreis Börde | Sachsen-Anhalt | sí | Derivado de Wolmirstedt. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27.11.2012. |
| WN | prefix | letters | Rems-Murr-Kreis | Baden-Württemberg | sí | Derivado de Waiblingen. |
| WND | prefix | letters | Landkreis St. Wendel | Saarland | sí | Asignado actualmente. |
| WO | prefix | letters | Stadt Worms | Rheinland-Pfalz | sí | Asignado actualmente. |
| WOB | prefix | letters | Stadt Wolfsburg | Niedersachsen | sí | Asignado actualmente. |
| WOH | prefix | letters | Landkreis Kassel | Hessen | sí | Derivado de Wolfhagen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 02.01.2013. |
| WOL | prefix | letters | Landkreis Freudenstadt / Ortenaukreis | Baden-Württemberg | sí | Derivado de Wolfach. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 31.03.2014. Utilizado por varios distritos de matriculación. |
| WOR | prefix | letters | Landkreis Bad Tölz-Wolfratshausen / Landkreis München / Landkreis Starnberg | Bayern | sí | Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10.07.2013. Utilizado por varios distritos de matriculación. |
| WOS | prefix | letters | Landkreis Freyung-Grafenau | Bayern | sí | Derivado de Wolfstein. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10.07.2013. |
| WR | prefix | letters | Landkreis Harz | Sachsen-Anhalt | sí | Derivado de Wernigerode. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27.11.2012. |
| WRN | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | sí | Derivado de Waren. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 18.03.2013. |
| WS | prefix | letters | Landkreis Mühldorf a.Inn / Landkreis Rosenheim | Bayern | sí | Derivado de Wasserburg. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10.07.2013. Utilizado por varios distritos de matriculación. |
| WSF | prefix | letters | Burgenlandkreis | Sachsen-Anhalt | sí | Derivado de Weißenfels. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27.11.2012. |
| WST | prefix | letters | Landkreis Ammerland | Niedersachsen | sí | Derivado de Westerstede. |
| WSW | prefix | letters | Landkreis Görlitz | Sachsen | sí | Derivado de Weißwasser. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 09.11.2012. |
| WT | prefix | letters | Landkreis Waldshut | Baden-Württemberg | sí | Asignado actualmente. |
| WTL | prefix | letters | Landkreis Osnabrück | Niedersachsen | sí | Derivado de Wittlage. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 11.06.2018. |
| WTM | prefix | letters | Landkreis Wittmund | Niedersachsen | sí | Asignado actualmente. |
| WÜ | prefix | letters | Stadt Würzburg / Landkreis Würzburg | Bayern | sí | Utilizado por la ciudad y el distrito. |
| WUG | prefix | letters | Landkreis Weißenburg-Gunzenhausen | Bayern | sí | Asignado actualmente. |
| WÜM | prefix | letters | Landkreis Cham | Bayern | sí | Derivado de Waldmünchen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 10.07.2013. |
| WUN | prefix | letters | Landkreis Wunsiedel im Fichtelgebirge | Bayern | sí | Asignado actualmente. |
| WUR | prefix | letters | Landkreis Leipzig | Sachsen | sí | Derivado de Wurzen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 09.11.2012. |
| WW | prefix | letters | Westerwaldkreis | Rheinland-Pfalz | sí | Asignado actualmente. |
| WZ | prefix | letters | Lahn-Dill-Kreis | Hessen | sí | Derivado de Wetzlar. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 01.07.2012. |
| WZL | prefix | letters | Landkreis Börde | Sachsen-Anhalt | sí | Derivado de Wanzleben. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27.11.2012. |
| Z | prefix | letters | Landkreis Zwickau | Sachsen | sí | Asignado actualmente. |
| ZE | prefix | letters | Landkreis Anhalt-Bitterfeld | Sachsen-Anhalt | sí | Derivado de Zerbst. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27.11.2012. |
| ZEL | prefix | letters | Landkreis Cochem-Zell | Rheinland-Pfalz | sí | Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 15.11.2012. |
| ZI | prefix | letters | Landkreis Görlitz | Sachsen | sí | Derivado de Zittau. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 09.11.2012. |
| ZIG | prefix | letters | Schwalm-Eder-Kreis | Hessen | sí | Derivado de Ziegenhain. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 16.03.2015. |
| ZP | prefix | letters | Erzgebirgskreis | Sachsen | sí | Derivado de Zschopau. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 09.11.2012. |
| ZR | prefix | letters | Landkreis Greiz | Thüringen | sí | Derivado de Zeulenroda. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 29.11.2012. |
| ZS | prefix | letters | Landkreis Teltow-Fläming | Brandenburg | sí | Derivado de Zossen. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 03.03.2025. |
| ZW | prefix | letters | Stadt Zweibrücken / Landkreis Südwestpfalz | Rheinland-Pfalz | sí | Utilizado por la ciudad y el distrito. |
| ZZ | prefix | letters | Burgenlandkreis | Sachsen-Anhalt | sí | Derivado de Zeitz. Antiguo código de matrícula reactivado (liberalización de las placas de matrícula), asignado de nuevo desde el 27.11.2012. |
