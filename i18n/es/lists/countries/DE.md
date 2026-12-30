# Alemania (DE)

- Continente: Europa
- Registros: 769 (714 activos, 55 inactivos)
- Datos: [`DE.json`](../../data/countries/DE.json)
- Notas: [`DE.md`](../../notes/DE.md)
- Fuentes: [`DE.md`](../../sources/DE.md)

## Información adicional

# Alemania (DE)

## Sistema

- El símbolo distintivo (1-3 letras, también con Ä, Ö, Ü) está al frente e indica el distrito de registro (distrito o ciudad independiente).
- Desde el 1 de noviembre de 2012, un distrito puede expedir varios caracteres (liberalización de matrículas, "matrículas antiguas"). Un carácter también puede pertenecer a varios distritos.

## Estado de los datos

769 caracteres: 714 activos, 55 no activos.

- No activo: 52 caracteres vencidos, así como OVP, UER y WBG (definidos según KBA, pero no emitidos).
- 28 caracteres activos también caducan en un distrito anterior (por ejemplo, AM, C, L, HZ). Esto está en `notes`.

## Modelado

- Un objeto por carácter. Varios distritos están separados por "/" en `region_name`, y en BK también hay dos países en `parent_region`.
- No se contabilizan las cancelaciones anteriores de un cartel que todavía hoy está activo en determinados distritos antiguos (aparte de los mencionados por la KBA).

## Casos especiales

- SNH: activo nuevamente desde el 1 de octubre de 2026 (aún expira en la lista de KBA desde el 16 de abril de 2026).
- VIB: Distrito de Mühldorf a.Inn añadido (problema documentado desde el 2 de enero de 2019, falta en la lista de KBA).
- MU (distrito de Múnich, desde el 19 de enero de 2026) y MUC (Ciudad de Múnich) son nuevas abreviaturas.
- BU, SPR, NRÜ: Se anuncia el regreso a la región de Hannover para 2027, todavía `is_active: false`.

## Excluido

- Matrículas federales, estatales, policiales, militares y diplomáticas (BD, BP, BW, BWL, BYL, BBL, HEL, LSA, LSN, MVL, NL, NRW, RPL, SAL, SH, THL, THW, X, Y, 0).
- ROH (Rotenburg en Hannover): completamente cambiado en 1995.
- Matrículas anteriores a 1956 y matrículas de la RDA.
- "AG": entrada vacía en una lista de Wikipedia, sin pruebas.

## Lagunas

- La última lista de KBA (al 5 de diciembre de 2026) no estaba disponible. Se utilizó el texto del número del 16 de abril de 2026; sólo se comparó el apartado A con la versión del 5 de diciembre de 2026 (idéntica).
- Los datos de reintroducción y derogación y los datos "derivados de" provienen únicamente de Wikipedia.

## Fuentes

# Fuentes DE (consultado el 30.12.2026)

## Oficial

- KBA, "Matrículas de vehículos de motor y matrículas vencidas en Alemania", a partir del 16 de abril de 2026: https://www.kba.de/SharedDocs/Downloads/DE/Presse/kfz_kennzeichenliste_faltblatt.pdf?__blob=publicationFile&v=24
- KBA, resumen de la A a la Z, a partir del 5 de diciembre de 2026 (sólo disponible la sección A): https://www.kba.de/DE/Service/Kennzeichen/kennzeichen_node.html
- Boletín Federal, DT y LE (extracto de búsqueda): https://www.bundesanzeiger.de/pub/publication/f3Kk9pI19sEw8ShV1dx/content/f3Kk9pI19sEw8ShV1dx/BAnz%20AT%2004.05.2026%20B3.pdf
- Distrito de Rin-neckar, SNH: https://www.rhein-neckar-kreis.de/altkennzeichen-snh-ist-zurueck
- Distrito de Múnich, MU: https://www.landkreis-muenchen.de/artikel/start-fuer-mu-neues-kfz-kennzeichen-ab-januar/

## Wikipedia (es)

- https://de.wikipedia.org/wiki/Liste_der_Kfz-Kennzeichen_in_Deutschland
- https://de.wikipedia.org/wiki/Liste_aller_Kfz-Kennzeichen_der_Bundesrepublik_Deutschland
- https://de.wikipedia.org/wiki/Liste_der_deutschen_Kfz-Kennzeichen,_die_nicht_mehr_ausgegeben_werden
- https://de.wikipedia.org/wiki/G%C3%BCltigkeitsbeginn_der_deutschen_Kfz-Kennzeichen
- https://de.wikipedia.org/wiki/Kennzeichenliberalisierung

## Presione

- VIB en el distrito de Mühldorf: https://news.muehldorf-tv.de/Newsarchiv/news2019/201901/MT_G0119001.html
- BU, SPR, NRÜ: https://www.radio-hannover.de/hannover-news/springe-neustadt-burgdorf-gruenes-licht-fuer-altkennzeichen

## Códigos

| Código | Posición | Tipo | Región | Región superior | Activo | Notas |
| --- | --- | --- | --- | --- | --- | --- |
| A | prefix | letters | Stadt Augsburg / Landkreis Augsburg | Bayern | sí | Utilizado por la ciudad y el distrito. |
| AA | prefix | letters | Ostalbkreis | Baden-Württemberg | sí | Derivado de Aalen. |
| AB | prefix | letters | Stadt Aschaffenburg / Landkreis Aschaffenburg | Bayern | sí | Utilizado por la ciudad y el distrito. |
| ABG | prefix | letters | Landkreis Altenburger Land | Thüringen | sí | Actualmente emitido. |
| ABI | prefix | letters | Landkreis Anhalt-Bitterfeld | Sachsen-Anhalt | sí | Actualmente emitido. |
| AC | prefix | letters | Städteregion Aachen | Nordrhein-Westfalen | sí | Actualmente emitido. |
| AE | prefix | letters | Vogtlandkreis | Sachsen | sí | Derivado de Auerbach. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 09.11.2012. |
| AH | prefix | letters | Kreis Borken | Nordrhein-Westfalen | sí | Derivado de Ahaus. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 01.02.2013. |
| AIB | prefix | letters | Landkreis München / Landkreis Rosenheim | Bayern | sí | Derivado de Bad Aibling. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 10.07.2013. Usado por varios distritos de matriculación. |
| AIC | prefix | letters | Landkreis Aichach-Friedberg | Bayern | sí | Actualmente emitido. |
| AK | prefix | letters | Landkreis Altenkirchen (Westerwald) | Rheinland-Pfalz | sí | Actualmente emitido. |
| AL | prefix | letters | Landkreis Altena | Nordrhein-Westfalen | no | Discontinuado (ya no se emite desde el 1 de enero de 1969); Tramitación: autoridad de matriculación del Märkischer Kreis. |
| ALF | prefix | letters | Landkreis Hildesheim | Niedersachsen | sí | Derivado de Alfeld. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 15.11.2012. |
| ALS | prefix | letters | Landkreis Alsfeld | Hessen | no | Discontinuado (ya no se publica desde el 12 de febrero de 1979); Procesamiento: autoridad de matriculación Vogelsbergkreis. |
| ALZ | prefix | letters | Landkreis Aschaffenburg | Bayern | sí | Derivado de Alzenau. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 11.07.2013. |
| AM | prefix | letters | Stadt Amberg | Bayern | sí | En extinción para el antiguo distrito (gestión: autoridad de matriculación Amberg-Sulzbach). |
| AN | prefix | letters | Stadt Ansbach / Landkreis Ansbach | Bayern | sí | Utilizado por la ciudad y el distrito. |
| ANA | prefix | letters | Erzgebirgskreis | Sachsen | sí | Derivado de Annaberg. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 09.11.2012. |
| ANG | prefix | letters | Landkreis Uckermark | Brandenburg | sí | Derivado de Angermünde. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 03.04.2014. |
| ANK | prefix | letters | Landkreis Vorpommern-Greifswald ohne die Stadt Greifswald | Mecklenburg-Vorpommern | sí | Derivado de Anklam. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 14.03.2013. |
| AÖ | prefix | letters | Landkreis Altötting | Bayern | sí | Actualmente emitido. |
| AP | prefix | letters | Landkreis Weimarer Land | Thüringen | sí | Derivado de Apolda. |
| APD | prefix | letters | Landkreis Weimarer Land | Thüringen | sí | Derivado de Apolda. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 29.11.2012. |
| AR | prefix | letters | Kreis Arnsberg | Nordrhein-Westfalen | no | Discontinuado (ya no se emite desde el 1 de enero de 1975); Procesamiento: autoridad de registro Hochsauerlandkreis. |
| ARN | prefix | letters | Ilm-Kreis | Thüringen | sí | Derivado de Arnstadt. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 29.11.2012. |
| ART | prefix | letters | Kyffhäuserkreis | Thüringen | sí | Derivado de Artern. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 29.11.2012. |
| AS | prefix | letters | Landkreis Amberg-Sulzbach | Bayern | sí | Actualmente emitido. |
| ASD | prefix | letters | Landkreis Aschendorf-Hümmling | Niedersachsen | no | Discontinuado (ya no se publica desde el 5 de abril de 1978); Tramitación: Autoridad de registro de Emsland. |
| ASL | prefix | letters | Salzlandkreis | Sachsen-Anhalt | sí | Derivado de Aschersleben. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 27.11.2012. |
| ASZ | prefix | letters | Erzgebirgskreis | Sachsen | sí | Derivado de Aue, Schwarzenberg. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 09.11.2012. |
| AT | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | sí | Derivado de Altentreptow. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 18.03.2013. |
| AU | prefix | letters | Erzgebirgskreis | Sachsen | sí | Derivado de Aue. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 09.11.2012. |
| AUR | prefix | letters | Landkreis Aurich | Niedersachsen | sí | Actualmente emitido. |
| AW | prefix | letters | Landkreis Ahrweiler | Rheinland-Pfalz | sí | Actualmente emitido. |
| AZ | prefix | letters | Landkreis Alzey-Worms | Rheinland-Pfalz | sí | Actualmente emitido. |
| AZE | prefix | letters | Landkreis Anhalt-Bitterfeld | Sachsen-Anhalt | sí | Derivado de Anhalt-Zerbst. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 27.11.2012. |
| B | prefix | letters | Berlin | Berlin | sí | Actualmente emitido. |
| BA | prefix | letters | Stadt Bamberg / Landkreis Bamberg | Bayern | sí | Utilizado por la ciudad y el distrito. |
| BAD | prefix | letters | Stadt Baden-Baden | Baden-Württemberg | sí | Actualmente emitido. |
| BAR | prefix | letters | Landkreis Barnim | Brandenburg | sí | Actualmente emitido. |
| BB | prefix | letters | Landkreis Böblingen | Baden-Württemberg | sí | Actualmente emitido. |
| BBG | prefix | letters | Salzlandkreis | Sachsen-Anhalt | sí | Derivado de Bernburg. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 27.11.2012. |
| BC | prefix | letters | Landkreis Biberach | Baden-Württemberg | sí | Actualmente emitido. |
| BCH | prefix | letters | Neckar-Odenwald-Kreis | Baden-Württemberg | sí | Derivado de Buchen. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 25.02.2013. |
| BE | prefix | letters | Kreis Warendorf | Nordrhein-Westfalen | sí | Derivado de Beckum. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 22.04.2014. |
| BED | prefix | letters | Landkreis Mittelsachsen | Sachsen | sí | Derivado de Brand-Erbisdorf. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 09.11.2012. |
| BEI | prefix | letters | Landkreis Beilngries | Bayern | no | Discontinuado (ya no se publica desde el 4 de agosto de 1974); Procesamiento: autoridad de matriculación Eichstätt. |
| BEL | prefix | letters | Landkreis Potsdam-Mittelmark | Brandenburg | sí | Derivado de Bad Belzig. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 05.11.2025. |
| BER | prefix | letters | Landkreis Barnim | Brandenburg | sí | Derivado de Bernau. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 19.03.2013. |
| BF | prefix | letters | Kreis Steinfurt | Nordrhein-Westfalen | sí | Derivado de Burgsteinfurt. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 03.07.2013. |
| BGD | prefix | letters | Landkreis Berchtesgadener Land | Bayern | sí | Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 15.09.2016. |
| BGL | prefix | letters | Landkreis Berchtesgadener Land | Bayern | sí | Actualmente emitido. |
| BH | prefix | letters | Ortenaukreis / Landkreis Rastatt | Baden-Württemberg | sí | Derivado de Bühl. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 09.12.2013. Usado por varios distritos de matriculación. |
| BI | prefix | letters | Stadt Bielefeld | Nordrhein-Westfalen | sí | Actualmente emitido. |
| BID | prefix | letters | Landkreis Marburg-Biedenkopf | Hessen | sí | Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 02.01.2013. |
| BIN | prefix | letters | Landkreis Mainz-Bingen | Rheinland-Pfalz | sí | Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 15.11.2012. |
| BIR | prefix | letters | Landkreis Birkenfeld | Rheinland-Pfalz | sí | Actualmente emitido. |
| BIT | prefix | letters | Eifelkreis Bitburg-Prüm | Rheinland-Pfalz | sí | Actualmente emitido. |
| BIW | prefix | letters | Landkreis Bautzen | Sachsen | sí | Derivado de Bischofswerda. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 09.11.2012. |
| BK | prefix | letters | Rems-Murr-Kreis / Landkreis Schwäbisch Hall / Landkreis Börde | Baden-Württemberg / Sachsen-Anhalt | sí | Desde el 1 de octubre de 2007, señal del distrito de Börde; como la antigua matrícula Backnang desde el 2 de diciembre de 2013 nuevamente en el distrito de Rems-Murr y desde el 1 de septiembre de 2018 también en el distrito de Schwäbisch Hall. |
| BKS | prefix | letters | Landkreis Bernkastel-Wittlich | Rheinland-Pfalz | sí | Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 26.11.2012. |
| BL | prefix | letters | Zollernalbkreis | Baden-Württemberg | sí | Derivado de Balingen. |
| BLB | prefix | letters | Kreis Siegen-Wittgenstein | Nordrhein-Westfalen | sí | Derivado de Bad Berleburg. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 13.11.2012. |
| BLK | prefix | letters | Burgenlandkreis | Sachsen-Anhalt | sí | Actualmente emitido. |
| BM | prefix | letters | Rhein-Erft-Kreis | Nordrhein-Westfalen | sí | Derivado de Bergheim. |
| BN | prefix | letters | Stadt Bonn | Nordrhein-Westfalen | sí | Actualmente emitido. |
| BNA | prefix | letters | Landkreis Leipzig | Sachsen | sí | Derivado de Borna. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 09.11.2012. |
| BO | prefix | letters | Stadt Bochum | Nordrhein-Westfalen | sí | Actualmente emitido. |
| BÖ | prefix | letters | Landkreis Börde | Sachsen-Anhalt | sí | Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 27.11.2012. |
| BOG | prefix | letters | Landkreis Straubing-Bogen | Bayern | sí | Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 02.07.2018. |
| BOH | prefix | letters | Kreis Borken | Nordrhein-Westfalen | sí | Derivado de Bocholt. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 01.02.2013. |
| BOR | prefix | letters | Kreis Borken | Nordrhein-Westfalen | sí | Actualmente emitido. |
| BOT | prefix | letters | Stadt Bottrop | Nordrhein-Westfalen | sí | Actualmente emitido. |
| BR | prefix | letters | Landkreis Karlsruhe | Baden-Württemberg | sí | Derivado de Bruchsal. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 03.02.2025. |
| BRA | prefix | letters | Landkreis Wesermarsch | Niedersachsen | sí | Derivado de Brake. |
| BRB | prefix | letters | Stadt Brandenburg an der Havel | Brandenburg | sí | En extinción para el antiguo distrito (gestión: autoridad de matriculación Potsdam-Mittelmark). |
| BRG | prefix | letters | Landkreis Jerichower Land | Sachsen-Anhalt | sí | Derivado de Burg. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 27.11.2012. |
| BRI | prefix | letters | Kreis Brilon | Nordrhein-Westfalen | no | Discontinuado (ya no se emite desde el 1 de enero de 1975); Procesamiento: autoridad de registro Hochsauerlandkreis. |
| BRK | prefix | letters | Landkreis Bad Kissingen | Bayern | sí | Derivado de Bad Brückenau. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 10.07.2013. |
| BRL | prefix | letters | Landkreis Goslar | Niedersachsen | sí | Derivado de Braunlage. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 15.11.2012. |
| BRV | prefix | letters | Landkreis Rotenburg (Wümme) | Niedersachsen | sí | Derivado de Bremervörde. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 15.11.2012. |
| BS | prefix | letters | Stadt Braunschweig | Niedersachsen | sí | Actualmente emitido. |
| BSB | prefix | letters | Landkreis Osnabrück | Niedersachsen | sí | Derivado de Bersenbrück. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 11.06.2018. |
| BSK | prefix | letters | Landkreis Oder-Spree | Brandenburg | sí | Derivado de Beeskow. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 01.09.2017. |
| BT | prefix | letters | Stadt Bayreuth / Landkreis Bayreuth | Bayern | sí | Utilizado por la ciudad y el distrito. |
| BTF | prefix | letters | Landkreis Anhalt-Bitterfeld | Sachsen-Anhalt | sí | Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 27.11.2012. |
| BU | prefix | letters | Landkreis Burgdorf | Niedersachsen | no | Discontinuado (ya no se emite desde el 1 de marzo de 1974); Tramitación: autoridad de matriculación de la región de Hannover. Reintroducción anunciada en la región de Hannover (prevista para 2027), aún no publicada. |
| BÜD | prefix | letters | Wetteraukreis | Hessen | sí | Derivado de Büdingen. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 02.01.2013. |
| BUL | prefix | letters | Landkreis Amberg-Sulzbach / Landkreis Schwandorf | Bayern | sí | Derivado de Burglengenfeld. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 10.07.2013. Usado por varios distritos de matriculación. |
| BÜR | prefix | letters | Kreis Paderborn | Nordrhein-Westfalen | sí | Derivado de Büren. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 24.11.2014. |
| BÜS | prefix | letters | Gemeinde Büsingen am Hochrhein | Baden-Württemberg | sí | Sólo el municipio de Büsingen am Hochrhein (enclave alemán en Suiza). |
| BÜZ | prefix | letters | Landkreis Rostock | Mecklenburg-Vorpommern | sí | Derivado de Bützow. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 18.03.2013. |
| BZ | prefix | letters | Landkreis Bautzen | Sachsen | sí | Actualmente emitido. |
| BZA | prefix | letters | Landkreis Bergzabern | Rheinland-Pfalz | no | Discontinuado (ya no se publica desde el 7 de junio de 1969); Tramitación: Autoridad de autorización Südliche Weinstrasse. |
| C | prefix | letters | Stadt Chemnitz | Sachsen | sí | En extinción para el antiguo distrito (gestión: autoridad de matriculación Zwickau). |
| CA | prefix | letters | Landkreis Oberspreewald-Lausitz | Brandenburg | sí | Derivado de Calau. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 15.03.2013. |
| CAS | prefix | letters | Kreis Recklinghausen | Nordrhein-Westfalen | sí | Derivado de Castrop. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 13.11.2012. |
| CB | prefix | letters | Stadt Cottbus | Brandenburg | sí | En extinción para el antiguo distrito (gestión: autoridad de matriculación Spree-Neiße). |
| CE | prefix | letters | Landkreis Celle | Niedersachsen | sí | Actualmente emitido. |
| CHA | prefix | letters | Landkreis Cham | Bayern | sí | Actualmente emitido. |
| CLP | prefix | letters | Landkreis Cloppenburg | Niedersachsen | sí | Actualmente emitido. |
| CLZ | prefix | letters | Landkreis Goslar | Niedersachsen | sí | Derivado de Clausthal-Zellerfeld. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 15.11.2012. |
| CO | prefix | letters | Stadt Coburg / Landkreis Coburg | Bayern | sí | Utilizado por la ciudad y el distrito. Emitido por la Asociación de Oficinas de Registro de Coburgo. |
| COC | prefix | letters | Landkreis Cochem-Zell | Rheinland-Pfalz | sí | Actualmente emitido. |
| COE | prefix | letters | Kreis Coesfeld | Nordrhein-Westfalen | sí | Actualmente emitido. |
| CR | prefix | letters | Landkreis Schwäbisch Hall | Baden-Württemberg | sí | Derivado de Crailsheim. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 28.03.2014. |
| CUX | prefix | letters | Landkreis Cuxhaven | Niedersachsen | sí | Actualmente emitido. |
| CW | prefix | letters | Landkreis Calw | Baden-Württemberg | sí | Actualmente emitido. |
| D | prefix | letters | Stadt Düsseldorf | Nordrhein-Westfalen | sí | Actualmente emitido. |
| DA | prefix | letters | Stadt Darmstadt / Landkreis Darmstadt-Dieburg | Hessen | sí | Utilizado por la ciudad y el distrito. |
| DAH | prefix | letters | Landkreis Dachau | Bayern | sí | Actualmente emitido. |
| DAN | prefix | letters | Landkreis Lüchow-Dannenberg | Niedersachsen | sí | Actualmente emitido. |
| DAU | prefix | letters | Landkreis Vulkaneifel | Rheinland-Pfalz | sí | Derivado de Daun. |
| DBR | prefix | letters | Landkreis Rostock | Mecklenburg-Vorpommern | sí | Derivado de Doberan. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 18.03.2013. |
| DD | prefix | letters | Stadt Dresden | Sachsen | sí | También utilizado por la policía de Sajonia. |
| DE | prefix | letters | Stadt Dessau-Roßlau | Sachsen-Anhalt | sí | Actualmente emitido. |
| DEG | prefix | letters | Landkreis Deggendorf | Bayern | sí | Actualmente emitido. |
| DEL | prefix | letters | Stadt Delmenhorst | Niedersachsen | sí | Actualmente emitido. |
| DGF | prefix | letters | Landkreis Dingolfing-Landau | Bayern | sí | Actualmente emitido. |
| DH | prefix | letters | Landkreis Diepholz | Niedersachsen | sí | Actualmente emitido. |
| DI | prefix | letters | Landkreis Darmstadt-Dieburg | Hessen | sí | Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 02.01.2013. |
| DIL | prefix | letters | Lahn-Dill-Kreis | Hessen | sí | Derivado de Dillenburg. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 02.05.2014. |
| DIN | prefix | letters | Kreis Wesel | Nordrhein-Westfalen | sí | Derivado de Dinslaken. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 03.12.2012. |
| DIZ | prefix | letters | Rhein-Lahn-Kreis | Rheinland-Pfalz | sí | Derivado de Diez. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 08.07.2013. |
| DKB | prefix | letters | Landkreis Ansbach | Bayern | sí | Derivado de Dinkelsbühl. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 10.07.2013. |
| DL | prefix | letters | Landkreis Mittelsachsen | Sachsen | sí | Derivado de Döbeln. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 09.11.2012. |
| DLG | prefix | letters | Landkreis Dillingen an der Donau | Bayern | sí | Actualmente emitido. |
| DM | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | sí | Derivado de Demmin. Elegible como parte de la liberalización de matrículas desde el 22 de julio de 2013. |
| DN | prefix | letters | Kreis Düren | Nordrhein-Westfalen | sí | Actualmente emitido. |
| DO | prefix | letters | Stadt Dortmund | Nordrhein-Westfalen | sí | Actualmente emitido. |
| DON | prefix | letters | Landkreis Donau-Ries | Bayern | sí | Derivado de Donauwörth. |
| DS | prefix | letters | Schwarzwald-Baar-Kreis | Baden-Württemberg | sí | Derivado de Donaueschingen. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 16.09.2024. |
| DT | prefix | letters | Kreis Lippe | Nordrhein-Westfalen | sí | Derivado de Detmold. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 25.04.2026. |
| DU | prefix | letters | Stadt Duisburg | Nordrhein-Westfalen | sí | Actualmente emitido. |
| DUD | prefix | letters | Landkreis Göttingen ohne die Stadt Göttingen | Niedersachsen | sí | Derivado de Duderstadt. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 15.11.2012. |
| DÜW | prefix | letters | Landkreis Bad Dürkheim | Rheinland-Pfalz | sí | Actualmente emitido. |
| DW | prefix | letters | Landkreis Sächsische Schweiz-Osterzgebirge | Sachsen | sí | Derivado de Dippoldiswalde. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 12.11.2012. |
| DZ | prefix | letters | Landkreis Nordsachsen | Sachsen | sí | Derivado de Delitzsch. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 09.11.2012. |
| E | prefix | letters | Stadt Essen | Nordrhein-Westfalen | sí | Actualmente emitido. |
| EA | prefix | letters | Wartburgkreis | Thüringen | sí | Derivado de Eisenach. Elegible como parte de la liberalización de matrículas desde el 1 de julio de 2021. |
| EB | prefix | letters | Landkreis Nordsachsen | Sachsen | sí | Derivado de Eilenburg. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 09.11.2012. |
| EBE | prefix | letters | Landkreis Ebersberg | Bayern | sí | Actualmente emitido. |
| EBN | prefix | letters | Landkreis Haßberge | Bayern | sí | Derivado de Ebern. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 01.04.2014. |
| EBS | prefix | letters | Landkreis Bayreuth / Landkreis Forchheim / Landkreis Kulmbach | Bayern | sí | Derivado de Ebermannstadt. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 10.07.2013. Usado por varios distritos de matriculación. |
| ECK | prefix | letters | Kreis Rendsburg-Eckernförde | Schleswig-Holstein | sí | Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 15.11.2012. |
| ED | prefix | letters | Landkreis Erding | Bayern | sí | Actualmente emitido. |
| EE | prefix | letters | Landkreis Elbe-Elster | Brandenburg | sí | Actualmente emitido. |
| EF | prefix | letters | Stadt Erfurt | Thüringen | sí | En extinción para el antiguo distrito (gestión: autoridad de matriculación Sömmerda). |
| EG | prefix | letters | Landkreis Rottal-Inn | Bayern | sí | Derivado de Eggenfelden. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 10.07.2013. |
| EH | prefix | letters | Landkreis Oder-Spree | Brandenburg | sí | Derivado de Eisenhüttenstadt. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 01.09.2017. |
| EHI | prefix | letters | Landkreis Ehingen | Baden-Württemberg | no | Discontinuado (ya no se emite desde el 1 de enero de 1973); Tramitación: Autoridad de registro Alb-Donau-Kreis. |
| EI | prefix | letters | Landkreis Eichstätt | Bayern | sí | Actualmente emitido. |
| EIC | prefix | letters | Landkreis Eichsfeld | Thüringen | sí | Actualmente emitido. |
| EIH | prefix | letters | Stadt Eichstätt / Landkreis Eichstätt | Bayern | no | Discontinuado (ya no se publica desde el 12 de febrero de 1979); Procesamiento: autoridad de matriculación Eichstätt. |
| EIL | prefix | letters | Landkreis Mansfeld-Südharz | Sachsen-Anhalt | sí | Derivado de Eisleben. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 27.11.2012. |
| EIN | prefix | letters | Landkreis Northeim | Niedersachsen | sí | Derivado de Einbeck. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 15.11.2012. |
| EIS | prefix | letters | Saale-Holzland-Kreis | Thüringen | sí | Derivado de Eisenberg. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 29.11.2012. |
| EL | prefix | letters | Landkreis Emsland | Niedersachsen | sí | Actualmente emitido. |
| EM | prefix | letters | Landkreis Emmendingen | Baden-Württemberg | sí | Actualmente emitido. |
| EMD | prefix | letters | Stadt Emden | Niedersachsen | sí | Actualmente emitido. |
| EMS | prefix | letters | Rhein-Lahn-Kreis | Rheinland-Pfalz | sí | Derivado de Bad Ems. |
| EN | prefix | letters | Ennepe-Ruhr-Kreis | Nordrhein-Westfalen | sí | Actualmente emitido. |
| ER | prefix | letters | Stadt Erlangen | Bayern | sí | En extinción para el antiguo distrito (gestión: autoridad de matriculación Erlangen-Höchstadt). |
| ERB | prefix | letters | Odenwaldkreis | Hessen | sí | Derivado de Erbach. |
| ERH | prefix | letters | Landkreis Erlangen-Höchstadt | Bayern | sí | Actualmente emitido. |
| ERK | prefix | letters | Kreis Heinsberg | Nordrhein-Westfalen | sí | Derivado de Erkelenz. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 02.09.2013. |
| ERZ | prefix | letters | Erzgebirgskreis | Sachsen | sí | Derivado de Erzgebirge. |
| ES | prefix | letters | Landkreis Esslingen | Baden-Württemberg | sí | Actualmente emitido. |
| ESA | prefix | letters | Landkreis Eisenach | Thüringen | no | Discontinuado (ya no se publica desde el 1 de febrero de 1995); Procesamiento: autoridad de registro Wartburgkreis. |
| ESB | prefix | letters | Landkreis Amberg-Sulzbach / Landkreis Bayreuth / Landkreis Neustadt an der Waldnaab / Landkreis Nürnberger Land | Bayern | sí | Derivado de Eschenbach. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 10.07.2013. Usado por varios distritos de matriculación. |
| ESW | prefix | letters | Werra-Meißner-Kreis | Hessen | sí | Derivado de Eschwege. |
| EU | prefix | letters | Kreis Euskirchen | Nordrhein-Westfalen | sí | Actualmente emitido. |
| EUT | prefix | letters | Kreis Eutin | Schleswig-Holstein | no | Discontinuado (ya no se publica desde el 26 de abril de 1970); Procesamiento: autoridad de registro de Ostholstein. |
| EW | prefix | letters | Landkreis Barnim | Brandenburg | sí | Derivado de Eberswalde. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 19.03.2013. |
| F | prefix | letters | Stadt Frankfurt am Main | Hessen | sí | Actualmente emitido. |
| FAL | prefix | letters | Landkreis Fallingbostel / Landkreis Soltau-Fallingbostel | Niedersachsen | no | Discontinuado (ya no se emite desde el 15 de enero de 1981); Procesamiento: autoridad de matriculación Heidekreis. |
| FB | prefix | letters | Wetteraukreis | Hessen | sí | Derivado de Friedberg. |
| FD | prefix | letters | Landkreis Fulda | Hessen | sí | Actualmente emitido. |
| FDB | prefix | letters | Landkreis Aichach-Friedberg | Bayern | sí | Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 11.07.2013. |
| FDS | prefix | letters | Landkreis Freudenstadt | Baden-Württemberg | sí | Actualmente emitido. |
| FEU | prefix | letters | Landkreis Ansbach | Bayern | sí | Derivado de Feuchtwangen. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 10.07.2013. |
| FF | prefix | letters | Stadt Frankfurt (Oder) | Brandenburg | sí | Actualmente emitido. |
| FFB | prefix | letters | Landkreis Fürstenfeldbruck | Bayern | sí | Actualmente emitido. |
| FG | prefix | letters | Landkreis Mittelsachsen | Sachsen | sí | Derivado de Freiberg. |
| FH | prefix | letters | Main-Taunus-Kreis | Hessen | no | Discontinuado (ya no se emite desde el 15 de enero de 1980); Tramitación: Autoridad de registro Main-Taunus-Kreis. |
| FI | prefix | letters | Landkreis Elbe-Elster | Brandenburg | sí | Derivado de Finsterwalde. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 02.04.2013. |
| FKB | prefix | letters | Landkreis Waldeck-Frankenberg | Hessen | sí | Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 04.11.2013. |
| FL | prefix | letters | Stadt Flensburg | Schleswig-Holstein | sí | Actualmente emitido. |
| FLÖ | prefix | letters | Landkreis Mittelsachsen | Sachsen | sí | Derivado de Flöha. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 09.11.2012. |
| FN | prefix | letters | Bodenseekreis | Baden-Württemberg | sí | Derivado de Friedrichshafen. |
| FO | prefix | letters | Landkreis Forchheim | Bayern | sí | Actualmente emitido. |
| FOR | prefix | letters | Landkreis Spree-Neiße | Brandenburg | sí | Derivado de Forst. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 19.03.2013. |
| FR | prefix | letters | Stadt Freiburg im Breisgau / Landkreis Breisgau-Hochschwarzwald | Baden-Württemberg | sí | Utilizado por la ciudad y el distrito. |
| FRG | prefix | letters | Landkreis Freyung-Grafenau | Bayern | sí | Actualmente emitido. |
| FRI | prefix | letters | Landkreis Friesland | Niedersachsen | sí | Actualmente emitido. |
| FRW | prefix | letters | Landkreis Märkisch-Oderland | Brandenburg | sí | Derivado de Bad Freienwalde. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 18.03.2013. |
| FS | prefix | letters | Landkreis Freising | Bayern | sí | Actualmente emitido. |
| FT | prefix | letters | Stadt Frankenthal (Pfalz) | Rheinland-Pfalz | sí | Vence para el distrito anterior (tramitación: autoridades de matriculación Bad Dürkheim y Rhein-Pfalz-Kreis). |
| FTL | prefix | letters | Landkreis Sächsische Schweiz-Osterzgebirge | Sachsen | sí | Derivado de Freital. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 12.11.2012. |
| FÜ | prefix | letters | Stadt Fürth / Landkreis Fürth | Bayern | sí | Utilizado por la ciudad y el distrito. |
| FÜS | prefix | letters | Landkreis Ostallgäu | Bayern | sí | Derivado de Füssen. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 10.07.2013. |
| FW | prefix | letters | Landkreis Oder-Spree | Brandenburg | sí | Derivado de Fürstenwalde. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 01.09.2017. |
| FZ | prefix | letters | Schwalm-Eder-Kreis | Hessen | sí | Derivado de Fritzlar. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 16.03.2015. |
| G | prefix | letters | Stadt Gera | Thüringen | sí | En extinción para el antiguo distrito (gestión: autoridad de matriculación Greiz). |
| GA | prefix | letters | Altmarkkreis Salzwedel | Sachsen-Anhalt | sí | Derivado de Gardelegen. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 27.11.2012. |
| GAN | prefix | letters | Landkreis Northeim | Niedersachsen | sí | Derivado de Gandersheim. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 15.11.2012. |
| GAP | prefix | letters | Landkreis Garmisch-Partenkirchen | Bayern | sí | Actualmente emitido. |
| GC | prefix | letters | Landkreis Zwickau | Sachsen | sí | Derivado de Glauchau. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 09.11.2012. |
| GD | prefix | letters | Ostalbkreis | Baden-Württemberg | sí | Derivado de Gmünd. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 25.02.2013. |
| GDB | prefix | letters | Landkreis Nordwestmecklenburg ohne die Stadt Wismar | Mecklenburg-Vorpommern | sí | Derivado de Gadebusch. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 02.04.2013. |
| GE | prefix | letters | Stadt Gelsenkirchen | Nordrhein-Westfalen | sí | Actualmente emitido. |
| GEL | prefix | letters | Kreis Kleve | Nordrhein-Westfalen | sí | Derivado de Geldern. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 10.06.2014. |
| GEM | prefix | letters | Landkreis Gemünden am Main | Bayern | no | Discontinuado (ya no se publica desde el 4 de agosto de 1974); Tramitación: Autoridad de registro Main-Spessart. |
| GEO | prefix | letters | Landkreis Haßberge / Landkreis Schweinfurt | Bayern | sí | Derivado de Gerolzhofen. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 10.07.2013. Usado por varios distritos de matriculación. |
| GER | prefix | letters | Landkreis Germersheim | Rheinland-Pfalz | sí | Actualmente emitido. |
| GF | prefix | letters | Landkreis Gifhorn | Niedersachsen | sí | Actualmente emitido. |
| GG | prefix | letters | Kreis Groß-Gerau | Hessen | sí | Actualmente emitido. |
| GHA | prefix | letters | Landkreis Leipzig | Sachsen | sí | Derivado de Geithain. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 09.11.2012. |
| GHC | prefix | letters | Landkreis Wittenberg | Sachsen-Anhalt | sí | Derivado de Gräfenhainichen. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 27.11.2012. |
| GI | prefix | letters | Landkreis Gießen | Hessen | sí | Actualmente emitido. |
| GK | prefix | letters | Kreis Heinsberg | Nordrhein-Westfalen | sí | Derivado de Geilenkirchen. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 02.09.2013. |
| GL | prefix | letters | Rheinisch-Bergischer Kreis | Nordrhein-Westfalen | sí | Derivado de Gladbach. |
| GLA | prefix | letters | Kreis Recklinghausen | Nordrhein-Westfalen | sí | Derivado de Gladbeck. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 13.11.2012. |
| GM | prefix | letters | Oberbergischer Kreis | Nordrhein-Westfalen | sí | Derivado de Gummersbach. |
| GMN | prefix | letters | Landkreis Vorpommern-Rügen ohne die Stadt Stralsund | Mecklenburg-Vorpommern | sí | Derivado de Grimmen. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 15.03.2013. |
| GN | prefix | letters | Main-Kinzig-Kreis | Hessen | sí | Derivado de Gelnhausen. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 02.01.2013. |
| GNT | prefix | letters | Landkreis Jerichower Land | Sachsen-Anhalt | sí | Derivado de Genthin. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 27.11.2012. |
| GÖ | prefix | letters | Landkreis Göttingen | Niedersachsen | sí | Se aplica a la ciudad y al distrito de Göttingen. |
| GOA | prefix | letters | Rhein-Hunsrück-Kreis | Rheinland-Pfalz | sí | Derivado de Sankt Goar. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 15.11.2012. |
| GOH | prefix | letters | Rhein-Lahn-Kreis | Rheinland-Pfalz | sí | Derivado de Sankt Goarshausen. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 08.07.2013. |
| GP | prefix | letters | Landkreis Göppingen | Baden-Württemberg | sí | Actualmente emitido. |
| GR | prefix | letters | Landkreis Görlitz | Sachsen | sí | Actualmente emitido. |
| GRA | prefix | letters | Landkreis Freyung-Grafenau | Bayern | sí | Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 10.07.2013. |
| GRH | prefix | letters | Landkreis Meißen | Sachsen | sí | Derivado de Großenhain. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 09.11.2012. |
| GRI | prefix | letters | Landkreis Rottal-Inn | Bayern | sí | Derivado de Griesbach. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 10.07.2013. |
| GRM | prefix | letters | Landkreis Leipzig | Sachsen | sí | Derivado de Grimma. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 09.11.2012. |
| GRS | prefix | letters | Landkreis Gransee | Brandenburg | no | Discontinuado (ya no se emite desde el 1 de enero de 1994); Procesamiento: autoridad de matriculación de Oberhavel. |
| GRZ | prefix | letters | Landkreis Greiz | Thüringen | sí | Actualmente emitido. |
| GS | prefix | letters | Landkreis Goslar | Niedersachsen | sí | Actualmente emitido. |
| GT | prefix | letters | Kreis Gütersloh | Nordrhein-Westfalen | sí | Actualmente emitido. |
| GTH | prefix | letters | Landkreis Gotha | Thüringen | sí | Actualmente emitido. |
| GÜ | prefix | letters | Landkreis Rostock | Mecklenburg-Vorpommern | sí | Derivado de Güstrow. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 18.03.2013. |
| GUB | prefix | letters | Landkreis Spree-Neiße | Brandenburg | sí | Derivado de Guben. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 19.03.2013. |
| GUN | prefix | letters | Landkreis Weißenburg-Gunzenhausen | Bayern | sí | Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 10.07.2013. |
| GV | prefix | letters | Rhein-Kreis Neuss | Nordrhein-Westfalen | sí | Derivado de Grevenbroich. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 19.08.2015. |
| GVM | prefix | letters | Landkreis Nordwestmecklenburg ohne die Stadt Wismar | Mecklenburg-Vorpommern | sí | Derivado de Grevesmühlen. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 02.04.2013. |
| GW | prefix | letters | Landkreis Vorpommern-Greifswald ohne die Stadt Greifswald | Mecklenburg-Vorpommern | sí | Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 14.03.2013. |
| GZ | prefix | letters | Landkreis Günzburg | Bayern | sí | Actualmente emitido. |
| H | prefix | letters | Region Hannover | Niedersachsen | sí | Actualmente emitido. |
| HA | prefix | letters | Stadt Hagen | Nordrhein-Westfalen | sí | Actualmente emitido. |
| HAB | prefix | letters | Landkreis Bad Kissingen | Bayern | sí | Derivado de Hammelburg. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 10.07.2013. |
| HAL | prefix | letters | Stadt Halle (Saale) | Sachsen-Anhalt | sí | Actualmente emitido. |
| HAM | prefix | letters | Stadt Hamm | Nordrhein-Westfalen | sí | Actualmente emitido. |
| HAS | prefix | letters | Landkreis Haßberge | Bayern | sí | Derivado de Haßfurt. |
| HB | prefix | letters | Stadt Bremen / Stadt Bremerhaven | Bremen | sí | Derivado de la ciudad hanseática de Bremen. Utilizado por múltiples distritos de licencias. Bremerhaven utiliza su propio rango de números. |
| HBN | prefix | letters | Landkreis Hildburghausen | Thüringen | sí | Actualmente emitido. |
| HBS | prefix | letters | Landkreis Harz | Sachsen-Anhalt | sí | Derivado de Halberstadt. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 27.11.2012. |
| HC | prefix | letters | Landkreis Mittelsachsen | Sachsen | sí | Derivado de Hainichen. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 09.11.2012. |
| HCH | prefix | letters | Landkreis Freudenstadt / Zollernalbkreis | Baden-Württemberg | sí | Derivado de Hechingen. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 25.02.2013. Usado por varios distritos de matriculación. |
| HD | prefix | letters | Stadt Heidelberg / Rhein-Neckar-Kreis | Baden-Württemberg | sí | Utilizado por la ciudad y el distrito. |
| HDH | prefix | letters | Landkreis Heidenheim | Baden-Württemberg | sí | Actualmente emitido. |
| HDL | prefix | letters | Landkreis Börde | Sachsen-Anhalt | sí | Derivado de Haldensleben. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 27.11.2012. |
| HE | prefix | letters | Landkreis Helmstedt | Niedersachsen | sí | Actualmente emitido. |
| HEB | prefix | letters | Landkreis Nürnberger Land | Bayern | sí | Derivado de Hersbruck. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 15.07.2013. |
| HEF | prefix | letters | Landkreis Hersfeld-Rotenburg | Hessen | sí | Actualmente emitido. |
| HEI | prefix | letters | Kreis Dithmarschen | Schleswig-Holstein | sí | Derivado de Heide. |
| HER | prefix | letters | Stadt Herne | Nordrhein-Westfalen | sí | Actualmente emitido. |
| HET | prefix | letters | Landkreis Mansfeld-Südharz | Sachsen-Anhalt | sí | Derivado de Hettstedt. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 27.11.2012. |
| HF | prefix | letters | Kreis Herford | Nordrhein-Westfalen | sí | Actualmente emitido. |
| HG | prefix | letters | Hochtaunuskreis | Hessen | sí | Derivado de Bad Homburg. |
| HGN | prefix | letters | Landkreis Ludwigslust-Parchim | Mecklenburg-Vorpommern | sí | Derivado de Hagenow. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 01.08.2013. |
| HGW | prefix | letters | Stadt Greifswald | Mecklenburg-Vorpommern | sí | Derivado de Hansestadt Greifswald. |
| HH | prefix | letters | Freie und Hansestadt Hamburg | Hamburg | sí | Actualmente emitido. |
| HHM | prefix | letters | Burgenlandkreis | Sachsen-Anhalt | sí | Derivado de Hohenmölsen. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 27.11.2012. |
| HI | prefix | letters | Landkreis Hildesheim | Niedersachsen | sí | Actualmente emitido. |
| HIG | prefix | letters | Landkreis Eichsfeld | Thüringen | sí | Derivado de Heiligenstadt. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 29.11.2012. |
| HIP | prefix | letters | Landkreis Roth | Bayern | sí | Derivado de Hilpoltstein. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 11.07.2013. |
| HK | prefix | letters | Landkreis Heidekreis | Niedersachsen | sí | Actualmente emitido. |
| HL | prefix | letters | Stadt Lübeck | Schleswig-Holstein | sí | Derivado de Hansestadt Lübeck. |
| HM | prefix | letters | Landkreis Hameln-Pyrmont | Niedersachsen | sí | Actualmente emitido. |
| HMÜ | prefix | letters | Landkreis Göttingen ohne die Stadt Göttingen | Niedersachsen | sí | Derivado de Hann. Munden. Matrícula antigua reactivada (liberalización de matrículas), emitida nuevamente desde el 15 de noviembre de 2012. |
| HN | prefix | letters | Stadt Heilbronn / Landkreis Heilbronn | Baden-Württemberg | sí | Utilizado por la ciudad y el distrito. |
| HO | prefix | letters | Stadt Hof / Landkreis Hof | Bayern | sí | Utilizado por la ciudad y el distrito. |
| HOG | prefix | letters | Landkreis Kassel | Hessen | sí | Derivado de Hofgeismar. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 02.01.2013. |
| HOH | prefix | letters | Landkreis Haßberge | Bayern | sí | Derivado de Hofheim. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 01.04.2014. |
| HOL | prefix | letters | Landkreis Holzminden | Niedersachsen | sí | Actualmente emitido. |
| HOM | prefix | letters | Saarpfalz-Kreis ohne die Stadt St. Ingbert | Saarland | sí | Derivado de Homburg. |
| HOR | prefix | letters | Landkreis Freudenstadt | Baden-Württemberg | sí | Derivado de Horb. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 02.12.2013. |
| HÖS | prefix | letters | Landkreis Erlangen-Höchstadt | Bayern | sí | Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 02.02.2015. |
| HOT | prefix | letters | Landkreis Zwickau | Sachsen | sí | Derivado de Hohenstein. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 09.11.2012. |
| HP | prefix | letters | Landkreis Bergstraße | Hessen | sí | Derivado de Heppenheim. |
| HR | prefix | letters | Schwalm-Eder-Kreis | Hessen | sí | Derivado de Homberg. |
| HRO | prefix | letters | Stadt Rostock | Mecklenburg-Vorpommern | sí | Derivado de Hansestadt Rostock. |
| HS | prefix | letters | Kreis Heinsberg | Nordrhein-Westfalen | sí | Actualmente emitido. |
| HSK | prefix | letters | Hochsauerlandkreis | Nordrhein-Westfalen | sí | Actualmente emitido. |
| HST | prefix | letters | Stadt Stralsund | Mecklenburg-Vorpommern | sí | Derivado de Hansestadt Stralsund. En extinción para el antiguo distrito (gestión: autoridad de matriculación Vorpommern-Rügen). |
| HU | prefix | letters | Stadt Hanau / Main-Kinzig-Kreis | Hessen | sí | Utilizado por la ciudad y el distrito. Hanau es independiente desde el 1 de enero de 2026. |
| HÜN | prefix | letters | Landkreis Hünfeld | Hessen | no | Discontinuado (ya no se publica desde el 1 de agosto de 1972); Tramitación: Autoridad de registro de Fulda. |
| HUS | prefix | letters | Kreis Husum | Schleswig-Holstein | no | Discontinuado (ya no se publica desde el 26 de abril de 1970); Tramitación: autoridad de registro de Frisia septentrional. |
| HV | prefix | letters | Landkreis Stendal | Sachsen-Anhalt | sí | Derivado de Havelberg. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 27.11.2012. |
| HVL | prefix | letters | Landkreis Havelland | Brandenburg | sí | Actualmente emitido. |
| HW | prefix | letters | Kreis Halle (Westfalen) | Nordrhein-Westfalen | no | Discontinuado (ya no se emite desde el 1 de enero de 1973); Tramitación: autoridad de registro de Gütersloh. |
| HWI | prefix | letters | Stadt Wismar | Mecklenburg-Vorpommern | sí | Derivado de Hansestadt Wismar. |
| HX | prefix | letters | Kreis Höxter | Nordrhein-Westfalen | sí | Actualmente emitido. |
| HY | prefix | letters | Landkreis Bautzen | Sachsen | sí | Derivado de Hoyerswerda. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 09.11.2012. |
| HZ | prefix | letters | Landkreis Harz | Sachsen-Anhalt | sí | Además, se está eliminando progresivamente en el antiguo distrito de Herzberg (tramitación: Elbe-Elster). |
| IGB | prefix | letters | Stadt St. Ingbert | Saarland | sí | Actualmente emitido. |
| IK | prefix | letters | Ilm-Kreis | Thüringen | sí | Actualmente emitido. |
| IL | prefix | letters | Ilm-Kreis | Thüringen | sí | Derivado de Ilmenau. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 29.11.2012. |
| ILL | prefix | letters | Landkreis Neu-Ulm | Bayern | sí | Derivado de Illertissen. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 10.07.2013. |
| IN | prefix | letters | Stadt Ingolstadt | Bayern | sí | En extinción para el antiguo distrito (gestión: autoridad de matriculación Eichstätt). |
| IS | prefix | letters | Stadt Iserlohn / Kreis Iserlohn | Nordrhein-Westfalen | no | Discontinuado (ya no se emite desde el 1 de enero de 1975); Tramitación: autoridad de matriculación del Märkischer Kreis. |
| IZ | prefix | letters | Kreis Steinburg | Schleswig-Holstein | sí | Derivado de Itzehoe. |
| J | prefix | letters | Stadt Jena | Thüringen | sí | En extinción para el antiguo distrito (gestión: autoridad de matriculación Saale-Holzland-Kreis). |
| JB | prefix | letters | Landkreis Teltow-Fläming | Brandenburg | sí | Derivado de Jüterbog. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 03.03.2025. |
| JE | prefix | letters | Landkreis Wittenberg | Sachsen-Anhalt | sí | Derivado de Jessen. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 27.11.2012. |
| JEV | prefix | letters | Landkreis Friesland (Jever) | Niedersachsen | no | Discontinuado (ya no se publica desde el 5 de abril de 1978); Tramitación: Autoridad de registro de Frisia. |
| JL | prefix | letters | Landkreis Jerichower Land | Sachsen-Anhalt | sí | Actualmente emitido. |
| JÜL | prefix | letters | Kreis Düren | Nordrhein-Westfalen | sí | Derivado de Jülich. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 17.11.2012. |
| K | prefix | letters | Stadt Köln | Nordrhein-Westfalen | sí | Actualmente emitido. |
| KA | prefix | letters | Stadt Karlsruhe / Landkreis Karlsruhe | Baden-Württemberg | sí | Utilizado por la ciudad y el distrito. |
| KAR | prefix | letters | Landkreis Karlstadt / Landkreis Main-Spessart | Bayern | no | Discontinuado (ya no se publica desde el 12 de febrero de 1979); Tramitación: Autoridad de registro Main-Spessart. |
| KB | prefix | letters | Landkreis Waldeck-Frankenberg | Hessen | sí | Derivado de Korbach. |
| KC | prefix | letters | Landkreis Kronach | Bayern | sí | Actualmente emitido. |
| KE | prefix | letters | Stadt Kempten (Allgäu) | Bayern | sí | En extinción para el antiguo distrito (gestión: autoridad de matriculación Oberallgäu). |
| KEH | prefix | letters | Landkreis Kelheim | Bayern | sí | Actualmente emitido. |
| KEL | prefix | letters | Ortenaukreis | Baden-Württemberg | sí | Derivado de Kehl. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 31.03.2014. |
| KEM | prefix | letters | Landkreis Bayreuth / Landkreis Tirschenreuth | Bayern | sí | Derivado de Kemnath. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 10.07.2013. Usado por varios distritos de matriculación. |
| KF | prefix | letters | Stadt Kaufbeuren | Bayern | sí | En extinción para el antiguo distrito (gestión: autoridad de matriculación Ostallgäu). |
| KG | prefix | letters | Landkreis Bad Kissingen | Bayern | sí | Actualmente emitido. |
| KH | prefix | letters | Landkreis Bad Kreuznach | Rheinland-Pfalz | sí | Actualmente emitido. |
| KI | prefix | letters | Stadt Kiel | Schleswig-Holstein | sí | Actualmente emitido. |
| KIB | prefix | letters | Donnersbergkreis | Rheinland-Pfalz | sí | Derivado de Kirchheimbolanden. |
| KK | prefix | letters | Kreis Viersen | Nordrhein-Westfalen | sí | Derivado de Kempen, Krefeld. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 02.03.2015. |
| KL | prefix | letters | Stadt Kaiserslautern / Landkreis Kaiserslautern | Rheinland-Pfalz | sí | Utilizado por la ciudad y el distrito. |
| KLE | prefix | letters | Kreis Kleve | Nordrhein-Westfalen | sí | Actualmente emitido. |
| KLZ | prefix | letters | Altmarkkreis Salzwedel | Sachsen-Anhalt | sí | Derivado de Klötze. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 27.11.2012. |
| KM | prefix | letters | Landkreis Bautzen | Sachsen | sí | Derivado de Kamenz. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 09.11.2012. |
| KN | prefix | letters | Landkreis Konstanz ohne die Gemeinde Büsingen am Hochrhein | Baden-Württemberg | sí | Actualmente emitido. |
| KO | prefix | letters | Stadt Koblenz | Rheinland-Pfalz | sí | En extinción para el antiguo distrito (gestión: autoridad de matriculación Mayen-Koblenz). |
| KÖN | prefix | letters | Landkreis Rhön-Grabfeld | Bayern | sí | Derivado de Bad Königshofen. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 10.07.2013. |
| KÖT | prefix | letters | Landkreis Anhalt-Bitterfeld | Sachsen-Anhalt | sí | Derivado de Köthen. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 27.11.2012. |
| KÖZ | prefix | letters | Landkreis Cham | Bayern | sí | Derivado de Kötzting. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 10.07.2013. |
| KR | prefix | letters | Stadt Krefeld | Nordrhein-Westfalen | sí | Actualmente emitido. |
| KRU | prefix | letters | Landkreis Günzburg | Bayern | sí | Derivado de Krumbach. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 13.07.2013. |
| KS | prefix | letters | Stadt Kassel / Landkreis Kassel | Hessen | sí | Utilizado por la ciudad y el distrito. |
| KT | prefix | letters | Landkreis Kitzingen | Bayern | sí | Actualmente emitido. |
| KU | prefix | letters | Landkreis Kulmbach | Bayern | sí | Actualmente emitido. |
| KÜN | prefix | letters | Hohenlohekreis | Baden-Württemberg | sí | Derivado de Künzelsau. |
| KUS | prefix | letters | Landkreis Kusel | Rheinland-Pfalz | sí | Actualmente emitido. |
| KW | prefix | letters | Landkreis Dahme-Spreewald | Brandenburg | sí | Derivado de Königs Wusterhausen. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 02.07.2015. |
| KY | prefix | letters | Landkreis Ostprignitz-Ruppin | Brandenburg | sí | Derivado de Kyritz. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 18.03.2013. |
| KYF | prefix | letters | Kyffhäuserkreis | Thüringen | sí | Actualmente emitido. |
| L | prefix | letters | Stadt Leipzig / Landkreis Leipzig | Sachsen | sí | Utilizado por la ciudad y el distrito. Junto a él expira como antiguo símbolo del Lahn-Dill-Kreis (proceso: Gießen y Lahn-Dill-Kreis). |
| LA | prefix | letters | Stadt Landshut / Landkreis Landshut | Bayern | sí | Utilizado por la ciudad y el distrito. |
| LAN | prefix | letters | Landkreis Dingolfing-Landau | Bayern | sí | Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 01.03.2017. |
| LAT | prefix | letters | Landkreis Lauterbach | Hessen | no | Discontinuado (ya no se publica desde el 12 de febrero de 1979); Procesamiento: autoridad de matriculación Vogelsbergkreis. |
| LAU | prefix | letters | Landkreis Nürnberger Land | Bayern | sí | Derivado de Lauf. |
| LB | prefix | letters | Landkreis Ludwigsburg | Baden-Württemberg | sí | Actualmente emitido. |
| LBS | prefix | letters | Saale-Orla-Kreis | Thüringen | sí | Derivado de Lobenstein. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 29.11.2012. |
| LBZ | prefix | letters | Landkreis Ludwigslust-Parchim | Mecklenburg-Vorpommern | sí | Derivado de Lübz. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 01.08.2013. |
| LC | prefix | letters | Landkreis Dahme-Spreewald | Brandenburg | sí | Derivado de Luckau. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 02.07.2015. |
| LD | prefix | letters | Stadt Landau in der Pfalz | Rheinland-Pfalz | sí | En extinción para el antiguo distrito (gestión: autoridad de matriculación Südliche Weinstraße). |
| LDK | prefix | letters | Lahn-Dill-Kreis | Hessen | sí | Actualmente emitido. |
| LDS | prefix | letters | Landkreis Dahme-Spreewald | Brandenburg | sí | Actualmente emitido. |
| LE | prefix | letters | Kreis Lippe | Nordrhein-Westfalen | sí | Derivado de Lemgo. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 25.04.2026. |
| LEO | prefix | letters | Landkreis Böblingen | Baden-Württemberg | sí | Derivado de Leonberg. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 25.02.2013. |
| LER | prefix | letters | Landkreis Leer | Niedersachsen | sí | Actualmente emitido. |
| LEV | prefix | letters | Stadt Leverkusen | Nordrhein-Westfalen | sí | Actualmente emitido. |
| LF | prefix | letters | Landkreis Altötting / Landkreis Berchtesgadener Land / Landkreis Traunstein | Bayern | sí | Derivado de Laufen. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 15.09.2016. Usado por varios distritos de matriculación. |
| LG | prefix | letters | Landkreis Lüneburg | Niedersachsen | sí | Actualmente emitido. |
| LH | prefix | letters | Kreis Coesfeld / Kreis Unna | Nordrhein-Westfalen | sí | Derivado de Lüdinghausen. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 16.05.2014. Usado por varios distritos de matriculación. |
| LI | prefix | letters | Landkreis Lindau (Bodensee) | Bayern | sí | Actualmente emitido. |
| LIB | prefix | letters | Landkreis Elbe-Elster | Brandenburg | sí | Derivado de Bad Liebenwerda. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 29.05.2013. |
| LIF | prefix | letters | Landkreis Lichtenfels | Bayern | sí | Actualmente emitido. |
| LIN | prefix | letters | Landkreis Lingen | Niedersachsen | no | Discontinuado (ya no se publica desde el 5 de abril de 1978); Tramitación: Autoridad de registro de Emsland. |
| LIP | prefix | letters | Kreis Lippe | Nordrhein-Westfalen | sí | Actualmente emitido. |
| LK | prefix | letters | Kreis Minden-Lübbecke | Nordrhein-Westfalen | sí | Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 10.05.2025. |
| LL | prefix | letters | Landkreis Landsberg am Lech | Bayern | sí | Actualmente emitido. |
| LM | prefix | letters | Landkreis Limburg-Weilburg | Hessen | sí | Actualmente emitido. |
| LN | prefix | letters | Landkreis Dahme-Spreewald | Brandenburg | sí | Derivado de Lübben. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 02.07.2015. |
| LÖ | prefix | letters | Landkreis Lörrach | Baden-Württemberg | sí | Actualmente emitido. |
| LÖB | prefix | letters | Landkreis Görlitz | Sachsen | sí | Derivado de Löbau. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 09.11.2012. |
| LOH | prefix | letters | Landkreis Lohr am Main | Bayern | no | Discontinuado (ya no se publica desde el 4 de agosto de 1974); Tramitación: Autoridad de registro Main-Spessart. |
| LOS | prefix | letters | Landkreis Oder-Spree | Brandenburg | sí | Actualmente emitido. |
| LP | prefix | letters | Kreis Soest | Nordrhein-Westfalen | sí | Derivado de Lippstadt. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 03.12.2012. |
| LR | prefix | letters | Ortenaukreis | Baden-Württemberg | sí | Derivado de Lahr. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 31.03.2014. |
| LRO | prefix | letters | Landkreis Rostock | Mecklenburg-Vorpommern | sí | Actualmente emitido. |
| LS | prefix | letters | Märkischer Kreis | Nordrhein-Westfalen | no | Discontinuado (ya no se publica desde el 12 de febrero de 1979); Tramitación: autoridad de matriculación del Märkischer Kreis. |
| LSZ | prefix | letters | Unstrut-Hainich-Kreis | Thüringen | sí | Derivado de Bad Langensalza. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 29.11.2012. |
| LU | prefix | letters | Stadt Ludwigshafen am Rhein | Rheinland-Pfalz | sí | En extinción para el antiguo distrito (gestión: autoridad de matriculación Rhein-Pfalz-Kreis). |
| LÜD | prefix | letters | Stadt Lüdenscheid / Kreis Lüdenscheid | Nordrhein-Westfalen | no | Discontinuado (ya no se emite desde el 1 de enero de 1975); Tramitación: autoridad de matriculación del Märkischer Kreis. |
| LUK | prefix | letters | Landkreis Teltow-Fläming | Brandenburg | sí | Derivado de Luckenwalde. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 03.03.2025. |
| LÜN | prefix | letters | Kreis Unna | Nordrhein-Westfalen | sí | Derivado de Lünen. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 24.11.2012. |
| LUP | prefix | letters | Landkreis Ludwigslust-Parchim | Mecklenburg-Vorpommern | sí | Actualmente emitido. |
| LWL | prefix | letters | Landkreis Ludwigslust-Parchim | Mecklenburg-Vorpommern | sí | Elegible desde el 1 de agosto de 2013 como parte de la liberalización de matrículas. |
| M | prefix | letters | Stadt München / Landkreis München | Bayern | sí | Utilizado por la ciudad y el distrito. |
| MA | prefix | letters | Stadt Mannheim | Baden-Württemberg | sí | En extinción para el antiguo distrito (gestión: autoridad de matriculación Rhein-Neckar-Kreis). |
| MAB | prefix | letters | Erzgebirgskreis | Sachsen | sí | Derivado de Marienberg. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 09.11.2012. |
| MAI | prefix | letters | Landkreis Kelheim / Landkreis Landshut | Bayern | sí | Derivado de Mainburg. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 10.07.2013. Usado por varios distritos de matriculación. |
| MAK | prefix | letters | Landkreis Wunsiedel im Fichtelgebirge | Bayern | sí | Derivado de Marktredwitz. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 10.07.2013. |
| MAL | prefix | letters | Landkreis Landshut / Landkreis Straubing-Bogen | Bayern | sí | Derivado de Mallersdorf. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 25.07.2014. Usado por varios distritos de matriculación. |
| MAR | prefix | letters | Landkreis Marktheidenfeld | Bayern | no | Discontinuado (ya no se publica desde el 4 de agosto de 1974); Tramitación: Autoridad de registro Main-Spessart. |
| MB | prefix | letters | Landkreis Miesbach | Bayern | sí | Actualmente emitido. |
| MC | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | sí | Derivado de Malchin. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 18.03.2013. |
| MD | prefix | letters | Stadt Magdeburg | Sachsen-Anhalt | sí | Actualmente emitido. |
| ME | prefix | letters | Kreis Mettmann | Nordrhein-Westfalen | sí | Actualmente emitido. |
| MED | prefix | letters | Kreis Dithmarschen | Schleswig-Holstein | sí | Derivado de Meldorf. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 20.04.2015. |
| MEG | prefix | letters | Schwalm-Eder-Kreis | Hessen | sí | Derivado de Melsungen. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 16.03.2015. |
| MEI | prefix | letters | Landkreis Meißen | Sachsen | sí | Actualmente emitido. |
| MEK | prefix | letters | Erzgebirgskreis | Sachsen | sí | Derivado de Mittlerer Erzgebirgskreis. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 09.11.2012. |
| MEL | prefix | letters | Landkreis Osnabrück | Niedersachsen | sí | Derivado de Melle. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 11.06.2018. |
| MEP | prefix | letters | Landkreis Meppen | Niedersachsen | no | Discontinuado (ya no se publica desde el 5 de abril de 1978); Tramitación: Autoridad de registro de Emsland. |
| MER | prefix | letters | Saalekreis | Sachsen-Anhalt | sí | Derivado de Merseburg. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 27.11.2012. |
| MES | prefix | letters | Kreis Meschede / Hochsauerlandkreis | Nordrhein-Westfalen | no | Discontinuado (ya no se publica desde el 12 de febrero de 1979); Procesamiento: autoridad de registro Hochsauerlandkreis. |
| MET | prefix | letters | Landkreis Rhön-Grabfeld | Bayern | sí | Derivado de Mellrichstadt. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 10.07.2013. |
| MG | prefix | letters | Stadt Mönchengladbach | Nordrhein-Westfalen | sí | Actualmente emitido. |
| MGH | prefix | letters | Main-Tauber-Kreis | Baden-Württemberg | sí | Derivado de Bad Mergentheim. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 07.01.2014. |
| MGN | prefix | letters | Landkreis Schmalkalden-Meiningen | Thüringen | sí | Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 29.11.2012. |
| MH | prefix | letters | Stadt Mülheim an der Ruhr | Nordrhein-Westfalen | sí | Actualmente emitido. |
| MHL | prefix | letters | Unstrut-Hainich-Kreis | Thüringen | sí | Derivado de Mühlhausen. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 29.11.2012. |
| MI | prefix | letters | Kreis Minden-Lübbecke | Nordrhein-Westfalen | sí | Actualmente emitido. |
| MIL | prefix | letters | Landkreis Miltenberg | Bayern | sí | Actualmente emitido. |
| MK | prefix | letters | Märkischer Kreis | Nordrhein-Westfalen | sí | Actualmente emitido. |
| MKK | prefix | letters | Main-Kinzig-Kreis | Hessen | sí | Actualmente emitido. |
| ML | prefix | letters | Landkreis Mansfeld-Südharz | Sachsen-Anhalt | sí | Derivado de Mansfelder Land. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 27.11.2012. |
| MM | prefix | letters | Stadt Memmingen | Bayern | sí | En extinción para el antiguo distrito (gestión: autoridad de matriculación Unterallgäu). |
| MN | prefix | letters | Landkreis Unterallgäu | Bayern | sí | Derivado de Mindelheim. |
| MO | prefix | letters | Kreis Wesel | Nordrhein-Westfalen | sí | Derivado de Moers. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 03.12.2012. |
| MOD | prefix | letters | Landkreis Ostallgäu | Bayern | sí | Derivado de Marktoberdorf. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 10.07.2013. |
| MOL | prefix | letters | Landkreis Märkisch-Oderland | Brandenburg | sí | Actualmente emitido. |
| MON | prefix | letters | Städteregion Aachen / Kreis Düren | Nordrhein-Westfalen | sí | Derivado de Monschau. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 02.07.2013. Usado por varios distritos de matriculación. |
| MOS | prefix | letters | Neckar-Odenwald-Kreis | Baden-Württemberg | sí | Derivado de Mosbach. |
| MQ | prefix | letters | Saalekreis | Sachsen-Anhalt | sí | Derivado de Merseburg, Querfurt. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 27.11.2012. |
| MR | prefix | letters | Landkreis Marburg-Biedenkopf | Hessen | sí | Actualmente emitido. |
| MS | prefix | letters | Stadt Münster | Nordrhein-Westfalen | sí | Actualmente emitido. |
| MSE | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | sí | Actualmente emitido. |
| MSH | prefix | letters | Landkreis Mansfeld-Südharz | Sachsen-Anhalt | sí | Actualmente emitido. |
| MSP | prefix | letters | Landkreis Main-Spessart | Bayern | sí | Actualmente emitido. |
| MST | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | sí | Derivado de Mecklemburgo-Strelitz. Elegible como parte de la liberalización de matrículas desde el 22 de julio de 2013. |
| MT | prefix | letters | Unterwesterwaldkreis (Montabaur) / Westerwaldkreis | Rheinland-Pfalz | no | Discontinuado (ya no se publica desde el 12 de febrero de 1979); Procesamiento: autoridad de matriculación de Westerwaldkreis. |
| MTK | prefix | letters | Main-Taunus-Kreis | Hessen | sí | Actualmente emitido. |
| MTL | prefix | letters | Landkreis Leipzig | Sachsen | sí | Derivado de Muldental. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 09.11.2012. |
| MU | prefix | letters | Landkreis München | Bayern | sí | Nueva abreviatura (“área de Múnich”), emitida como matrícula personalizada desde el 19 de enero de 2026. |
| MÜ | prefix | letters | Landkreis Mühldorf am Inn | Bayern | sí | Actualmente emitido. |
| MÜB | prefix | letters | Landkreis Bayreuth / Landkreis Hof | Bayern | sí | Derivado de Münchberg. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 10.07.2013. Usado por varios distritos de matriculación. |
| MUC | prefix | letters | Stadt München | Bayern | sí | Segunda abreviatura de la ciudad de Munich, emitida desde diciembre de 2023. |
| MÜL | prefix | letters | Landkreis Breisgau-Hochschwarzwald | Baden-Württemberg | sí | Derivado de Müllheim. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 02.10.2023. |
| MÜN | prefix | letters | Landkreis Münsingen | Baden-Württemberg | no | Discontinuado (ya no se emite desde el 1 de enero de 1973); Procesamiento: autoridad de registro de Reutlingen. |
| MÜR | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | sí | Derivado de Müritz. Elegible como parte de la liberalización de matrículas desde el 22 de julio de 2013. |
| MW | prefix | letters | Landkreis Mittelsachsen | Sachsen | sí | Derivado de Mittweida. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 09.11.2012. |
| MY | prefix | letters | Landkreis Mayen-Koblenz | Rheinland-Pfalz | sí | Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 06.05.2013. |
| MYK | prefix | letters | Landkreis Mayen-Koblenz | Rheinland-Pfalz | sí | Actualmente emitido. |
| MZ | prefix | letters | Stadt Mainz / Landkreis Mainz-Bingen | Rheinland-Pfalz | sí | Utilizado por la ciudad y el distrito. |
| MZG | prefix | letters | Landkreis Merzig-Wadern | Saarland | sí | Actualmente emitido. |
| N | prefix | letters | Stadt Nürnberg / Landkreis Nürnberger Land | Bayern | sí | Utilizado por la ciudad y el distrito. |
| NAB | prefix | letters | Landkreis Amberg-Sulzbach / Landkreis Schwandorf | Bayern | sí | Derivado de Nabburg. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 12.07.2013. Usado por varios distritos de matriculación. |
| NAI | prefix | letters | Landkreis Hof | Bayern | sí | Derivado de Naila. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 04.08.2014. |
| NAU | prefix | letters | Landkreis Havelland | Brandenburg | sí | Derivado de Nauen. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 04.01.2016. |
| NB | prefix | letters | Stadt Neubrandenburg | Mecklenburg-Vorpommern | sí | En extinción para el antiguo distrito (gestión: autoridad de matriculación Mecklenburg-Strelitz). |
| ND | prefix | letters | Landkreis Neuburg-Schrobenhausen | Bayern | sí | Derivado de Neuburg an der Donau. |
| NDH | prefix | letters | Landkreis Nordhausen | Thüringen | sí | Actualmente emitido. |
| NE | prefix | letters | Rhein-Kreis Neuss | Nordrhein-Westfalen | sí | Actualmente emitido. |
| NEA | prefix | letters | Landkreis Neustadt an der Aisch-Bad Windsheim | Bayern | sí | Actualmente emitido. |
| NEB | prefix | letters | Burgenlandkreis | Sachsen-Anhalt | sí | Derivado de Nebra. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 27.11.2012. |
| NEC | prefix | letters | Stadt Coburg / Landkreis Coburg | Bayern | sí | Derivado de Neustadt bei Coburg. Matrícula antigua reactivada (liberalización de matrículas), emitida nuevamente desde el 10 de julio de 2013. Utilizada por la ciudad y distrito. Emitido por la Asociación de Oficinas de Registro de Coburgo. |
| NEN | prefix | letters | Landkreis Schwandorf | Bayern | sí | Derivado de Neunburg. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 10.07.2013. |
| NES | prefix | letters | Landkreis Rhön-Grabfeld | Bayern | sí | Derivado de Neustadt an der Saale. |
| NEU | prefix | letters | Landkreis Breisgau-Hochschwarzwald | Baden-Württemberg | sí | Derivado de Neustadt. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 02.10.2023. |
| NEW | prefix | letters | Landkreis Neustadt an der Waldnaab | Bayern | sí | Actualmente emitido. |
| NF | prefix | letters | Kreis Nordfriesland | Schleswig-Holstein | sí | Actualmente emitido. |
| NH | prefix | letters | Landkreis Sonneberg | Thüringen | sí | Derivado de Neuhaus. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 29.11.2012. |
| NI | prefix | letters | Landkreis Nienburg/Weser | Niedersachsen | sí | Actualmente emitido. |
| NIB | prefix | letters | Kreis Südtondern | Schleswig-Holstein | no | Discontinuado (ya no se publica desde el 26 de abril de 1970); Tramitación: autoridad de registro de Frisia septentrional. |
| NK | prefix | letters | Landkreis Neunkirchen | Saarland | sí | Actualmente emitido. |
| NM | prefix | letters | Landkreis Neumarkt in der Oberpfalz | Bayern | sí | Actualmente emitido. |
| NMB | prefix | letters | Burgenlandkreis | Sachsen-Anhalt | sí | Derivado de Naumburg. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 27.11.2012. |
| NMS | prefix | letters | Stadt Neumünster | Schleswig-Holstein | sí | Actualmente emitido. |
| NÖ | prefix | letters | Landkreis Donau-Ries | Bayern | sí | Derivado de Nördlingen. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 10.07.2013. |
| NOH | prefix | letters | Landkreis Grafschaft Bentheim | Niedersachsen | sí | Derivado de Nordhorn. |
| NOL | prefix | letters | Landkreis Görlitz | Sachsen | sí | Derivado de Niederschlesische Oberlausitz. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 09.11.2012. |
| NOM | prefix | letters | Landkreis Northeim | Niedersachsen | sí | Actualmente emitido. |
| NOR | prefix | letters | Landkreis Aurich | Niedersachsen | sí | Derivado de Norden. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 15.11.2012. |
| NP | prefix | letters | Landkreis Ostprignitz-Ruppin | Brandenburg | sí | Derivado de Neuruppin. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 18.03.2013. |
| NR | prefix | letters | Landkreis Neuwied | Rheinland-Pfalz | sí | Derivado de Neuwied am Rhein. |
| NRÜ | prefix | letters | Landkreis Neustadt am Rübenberge | Niedersachsen | no | Discontinuado (ya no se emite desde el 1 de marzo de 1974); Tramitación: autoridad de matriculación de la región de Hannover. Reintroducción anunciada en la región de Hannover (prevista para 2027), aún no publicada. |
| NT | prefix | letters | Landkreis Esslingen | Baden-Württemberg | sí | Derivado de Nürtingen. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 10.11.2014. |
| NU | prefix | letters | Landkreis Neu-Ulm | Bayern | sí | Actualmente emitido. |
| NVP | prefix | letters | Landkreis Vorpommern-Rügen ohne die Stadt Stralsund | Mecklenburg-Vorpommern | sí | Derivado de Nordvorpommern. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 15.03.2013. |
| NW | prefix | letters | Stadt Neustadt an der Weinstraße | Rheinland-Pfalz | sí | En extinción para el antiguo distrito (gestión: autoridad de matriculación Bad Dürkheim). |
| NWM | prefix | letters | Landkreis Nordwestmecklenburg ohne die Stadt Wismar | Mecklenburg-Vorpommern | sí | Actualmente emitido. |
| NY | prefix | letters | Landkreis Görlitz | Sachsen | sí | Derivado de Niesky. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 09.11.2012. |
| NZ | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | sí | Derivado de Neustrelitz. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 18.03.2013. |
| OA | prefix | letters | Landkreis Oberallgäu | Bayern | sí | Actualmente emitido. |
| OAL | prefix | letters | Landkreis Ostallgäu | Bayern | sí | Actualmente emitido. |
| OB | prefix | letters | Stadt Oberhausen | Nordrhein-Westfalen | sí | Actualmente emitido. |
| OBB | prefix | letters | Landkreis Miltenberg | Bayern | sí | Derivado de Obernburg. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 15.01.2018. |
| OBG | prefix | letters | Landkreis Stendal | Sachsen-Anhalt | sí | Derivado de Osterburg. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 27.11.2012. |
| OC | prefix | letters | Landkreis Börde | Sachsen-Anhalt | sí | Derivado de Oschersleben. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 27.11.2012. |
| OCH | prefix | letters | Landkreis Würzburg | Bayern | sí | Derivado de Ochsenfurt. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 10.07.2013. |
| OD | prefix | letters | Kreis Stormarn | Schleswig-Holstein | sí | Derivado de Bad Oldesloe. |
| OE | prefix | letters | Kreis Olpe | Nordrhein-Westfalen | sí | Actualmente emitido. |
| OF | prefix | letters | Stadt Offenbach am Main / Landkreis Offenbach | Hessen | sí | Utilizado por la ciudad y el distrito. |
| OG | prefix | letters | Ortenaukreis | Baden-Württemberg | sí | Derivado de Offenburg. |
| OH | prefix | letters | Kreis Ostholstein | Schleswig-Holstein | sí | Actualmente emitido. |
| OHA | prefix | letters | Landkreis Göttingen ohne die Stadt Göttingen | Niedersachsen | sí | Derivado de Osterode am Harz. Disponible como parte de la liberalización de matrículas desde el 1 de noviembre de 2016. |
| ÖHR | prefix | letters | Hohenlohekreis | Baden-Württemberg | sí | Derivado de Öhringen. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 10.02.2015. |
| OHV | prefix | letters | Landkreis Oberhavel | Brandenburg | sí | Actualmente emitido. |
| OHZ | prefix | letters | Landkreis Osterholz | Niedersachsen | sí | Actualmente emitido. |
| OK | prefix | letters | Landkreis Börde | Sachsen-Anhalt | sí | Derivado de Ohrekreis. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 27.11.2012. |
| OL | prefix | letters | Stadt Oldenburg / Landkreis Oldenburg | Niedersachsen | sí | Utilizado por la ciudad y el distrito. |
| OLD | prefix | letters | Kreis Oldenburg in Holstein | Schleswig-Holstein | no | Discontinuado (ya no se publica desde el 26 de abril de 1970); Procesamiento: autoridad de registro de Ostholstein. |
| OP | prefix | letters | Stadt Leverkusen | Nordrhein-Westfalen | sí | Derivado de Opladen. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 03.08.2015. |
| OPR | prefix | letters | Landkreis Ostprignitz-Ruppin | Brandenburg | sí | Actualmente emitido. |
| OR | prefix | letters | Landkreis Oranienburg | Brandenburg | no | Discontinuado (ya no se emite desde el 1 de enero de 1994); Procesamiento: autoridad de matriculación de Oberhavel. |
| OS | prefix | letters | Stadt Osnabrück / Landkreis Osnabrück | Niedersachsen | sí | Utilizado por la ciudad y el distrito. |
| OSL | prefix | letters | Landkreis Oberspreewald-Lausitz | Brandenburg | sí | Actualmente emitido. |
| OTT | prefix | letters | Landkreis Land Hadeln | Niedersachsen | no | Discontinuado (ya no se publica desde el 5 de abril de 1978); Tramitación: Autoridad de registro Cuxhaven. |
| OTW | prefix | letters | Landkreis Neunkirchen | Saarland | sí | Derivado de Ottweiler. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 18.10.2021. |
| OVI | prefix | letters | Landkreis Schwandorf | Bayern | sí | Derivado de Oberviechtach. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 10.07.2013. |
| OVL | prefix | letters | Vogtlandkreis | Sachsen | sí | Derivado de Obervogtland. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 09.11.2012. |
| OVP | prefix | letters | Landkreis Vorpommern-Greifswald | Mecklenburg-Vorpommern | no | Todavía está determinado según la KBA, pero no se emitirá. Antiguo símbolo del distrito de Ostvorpommern, en desuso. |
| OZ | prefix | letters | Landkreis Nordsachsen | Sachsen | sí | Derivado de Oschatz. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 09.11.2012. |
| P | prefix | letters | Stadt Potsdam | Brandenburg | sí | En extinción para el antiguo distrito (gestión: autoridad de matriculación Potsdam-Mittelmark). |
| PA | prefix | letters | Stadt Passau / Landkreis Passau | Bayern | sí | Utilizado por la ciudad y el distrito. |
| PAF | prefix | letters | Landkreis Pfaffenhofen an der Ilm | Bayern | sí | Actualmente emitido. |
| PAN | prefix | letters | Landkreis Rottal-Inn | Bayern | sí | Derivado de Pfarrkirchen. |
| PAR | prefix | letters | Landkreis Kelheim / Landkreis Neumarkt in der Oberpfalz | Bayern | sí | Derivado de Parsberg. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 10.07.2013. Usado por varios distritos de matriculación. |
| PB | prefix | letters | Kreis Paderborn | Nordrhein-Westfalen | sí | Actualmente emitido. |
| PCH | prefix | letters | Landkreis Ludwigslust-Parchim | Mecklenburg-Vorpommern | sí | Elegible desde el 1 de agosto de 2013 como parte de la liberalización de matrículas. |
| PE | prefix | letters | Landkreis Peine | Niedersachsen | sí | Actualmente emitido. |
| PEG | prefix | letters | Landkreis Bayreuth / Landkreis Forchheim / Landkreis Nürnberger Land | Bayern | sí | Derivado de Pegnitz. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 10.07.2013. Usado por varios distritos de matriculación. |
| PER | prefix | letters | Landkreis Perleberg | Brandenburg | no | Discontinuado (ya no se emite desde el 1 de enero de 1994); Procesamiento: autoridad de matriculación de Prignitz. |
| PF | prefix | letters | Stadt Pforzheim / Enzkreis | Baden-Württemberg | sí | Utilizado por la ciudad y el distrito. |
| PI | prefix | letters | Kreis Pinneberg | Schleswig-Holstein | sí | Actualmente emitido. |
| PIR | prefix | letters | Landkreis Sächsische Schweiz-Osterzgebirge | Sachsen | sí | Derivado de Pirna. |
| PK | prefix | letters | Landkreis Pritzwalk | Brandenburg | no | Discontinuado (ya no se emite desde el 1 de enero de 1994); Procesamiento: autoridad de matriculación de Prignitz. |
| PL | prefix | letters | Vogtlandkreis | Sachsen | sí | Derivado de Plauen. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 09.11.2012. |
| PLÖ | prefix | letters | Kreis Plön | Schleswig-Holstein | sí | Actualmente emitido. |
| PM | prefix | letters | Landkreis Potsdam-Mittelmark | Brandenburg | sí | Actualmente emitido. |
| PN | prefix | letters | Saale-Orla-Kreis | Thüringen | sí | Derivado de Pößneck. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 29.11.2012. |
| PR | prefix | letters | Landkreis Prignitz | Brandenburg | sí | Actualmente emitido. |
| PRÜ | prefix | letters | Eifelkreis Bitburg-Prüm | Rheinland-Pfalz | sí | Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 14.11.2012. |
| PS | prefix | letters | Stadt Pirmasens / Landkreis Südwestpfalz | Rheinland-Pfalz | sí | Utilizado por la ciudad y el distrito. |
| PW | prefix | letters | Landkreis Vorpommern-Greifswald ohne die Stadt Greifswald | Mecklenburg-Vorpommern | sí | Derivado de Pasewalk. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 14.03.2013. |
| PZ | prefix | letters | Landkreis Uckermark | Brandenburg | sí | Derivado de Prenzlau. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 03.04.2014. |
| QFT | prefix | letters | Saalekreis | Sachsen-Anhalt | sí | Derivado de Querfurt. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 27.11.2012. |
| QLB | prefix | letters | Landkreis Harz | Sachsen-Anhalt | sí | Derivado de Quedlinburg. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 27.11.2012. |
| R | prefix | letters | Stadt Regensburg / Landkreis Regensburg | Bayern | sí | Utilizado por la ciudad y el distrito. |
| RA | prefix | letters | Landkreis Rastatt | Baden-Württemberg | sí | Actualmente emitido. |
| RC | prefix | letters | Vogtlandkreis | Sachsen | sí | Derivado de Reichenbach. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 09.11.2012. |
| RD | prefix | letters | Kreis Rendsburg-Eckernförde | Schleswig-Holstein | sí | Actualmente emitido. |
| RDG | prefix | letters | Landkreis Vorpommern-Rügen ohne die Stadt Stralsund | Mecklenburg-Vorpommern | sí | Derivado de Ribnitz-Damgarten. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 15.03.2013. |
| RE | prefix | letters | Kreis Recklinghausen | Nordrhein-Westfalen | sí | Actualmente emitido. |
| REG | prefix | letters | Landkreis Regen | Bayern | sí | Actualmente emitido. |
| REH | prefix | letters | Landkreis Hof / Landkreis Wunsiedel im Fichtelgebirge | Bayern | sí | Derivado de Rehau. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 10.07.2013. Usado por varios distritos de matriculación. |
| REI | prefix | letters | Landkreis Berchtesgadener Land | Bayern | sí | Derivado de Bad Reichenhall. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 15.09.2016. |
| RG | prefix | letters | Landkreis Meißen | Sachsen | sí | Derivado de Riesa, Großenhain. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 09.11.2012. |
| RH | prefix | letters | Landkreis Roth | Bayern | sí | Actualmente emitido. |
| RI | prefix | letters | Landkreis Schaumburg | Niedersachsen | sí | Derivado de Rinteln. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 15.11.2012. |
| RID | prefix | letters | Landkreis Kelheim | Bayern | sí | Derivado de Riedenburg. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 10.07.2013. |
| RIE | prefix | letters | Landkreis Meißen | Sachsen | sí | Derivado de Riesa. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 09.11.2012. |
| RL | prefix | letters | Landkreis Mittelsachsen | Sachsen | sí | Derivado de Rochlitz. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 09.11.2012. |
| RM | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | sí | Derivado de Röbel/Müritz. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 18.03.2013. |
| RN | prefix | letters | Landkreis Havelland | Brandenburg | sí | Derivado de Rathenow. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 04.01.2016. |
| RO | prefix | letters | Stadt Rosenheim / Landkreis Rosenheim | Bayern | sí | Utilizado por la ciudad y el distrito. |
| ROD | prefix | letters | Landkreis Cham / Landkreis Schwandorf | Bayern | sí | Derivado de Roding. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 10.07.2013. Usado por varios distritos de matriculación. |
| ROF | prefix | letters | Landkreis Hersfeld-Rotenburg | Hessen | sí | Derivado de Rotenburg an der Fulda. Matrícula antigua reactivada (liberalización de matrículas), emitida nuevamente desde el 1 de agosto de 2013. |
| ROK | prefix | letters | Donnersbergkreis | Rheinland-Pfalz | sí | Derivado de Rockenhausen. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 15.07.2013. |
| ROL | prefix | letters | Landkreis Kelheim / Landkreis Landshut | Bayern | sí | Derivado de Rottenburg an der Laaber. Matrícula antigua reactivada (liberalización de matrículas), emitida nuevamente desde el 10 de julio de 2013. Utilizada por múltiples distritos de licencias. |
| ROS | prefix | letters | Landkreis Rostock | Mecklenburg-Vorpommern | sí | Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 18.03.2013. |
| ROT | prefix | letters | Landkreis Ansbach | Bayern | sí | Derivado de Rothenburg ob der Tauber. Matrícula antigua reactivada (liberalización de matrículas), emitida nuevamente desde el 10 de julio de 2013. |
| ROW | prefix | letters | Landkreis Rotenburg (Wümme) | Niedersachsen | sí | Actualmente emitido. |
| RP | prefix | letters | Rhein-Pfalz-Kreis | Rheinland-Pfalz | sí | Actualmente emitido. |
| RS | prefix | letters | Stadt Remscheid | Nordrhein-Westfalen | sí | Actualmente emitido. |
| RSL | prefix | letters | Stadt Dessau-Roßlau | Sachsen-Anhalt | sí | Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 27.11.2012. |
| RT | prefix | letters | Landkreis Reutlingen | Baden-Württemberg | sí | Actualmente emitido. |
| RU | prefix | letters | Landkreis Saalfeld-Rudolstadt | Thüringen | sí | Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 29.11.2012. |
| RÜD | prefix | letters | Rheingau-Taunus-Kreis | Hessen | sí | Derivado de Rüdesheim. |
| RÜG | prefix | letters | Landkreis Vorpommern-Rügen ohne die Stadt Stralsund | Mecklenburg-Vorpommern | sí | Disponible como parte de la liberalización de matrículas desde el 15 de marzo de 2013. |
| RV | prefix | letters | Landkreis Ravensburg | Baden-Württemberg | sí | Actualmente emitido. |
| RW | prefix | letters | Landkreis Rottweil | Baden-Württemberg | sí | Actualmente emitido. |
| RY | prefix | letters | Stadt Rheydt | Nordrhein-Westfalen | no | Discontinuado (ya no se emite desde el 1 de enero de 1975); Tramitación: Autoridad de concesión de licencias de la ciudad de Mönchengladbach. |
| RZ | prefix | letters | Kreis Herzogtum Lauenburg | Schleswig-Holstein | sí | Derivado de Ratzeburg. |
| S | prefix | letters | Stadt Stuttgart | Baden-Württemberg | sí | Actualmente emitido. |
| SAB | prefix | letters | Landkreis Trier-Saarburg | Rheinland-Pfalz | sí | Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 19.11.2012. |
| SAD | prefix | letters | Landkreis Schwandorf | Bayern | sí | Actualmente emitido. |
| SÄK | prefix | letters | Landkreis Waldshut | Baden-Württemberg | sí | Derivado de Bad Säckingen. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 15.03.2021. |
| SAN | prefix | letters | Landkreis Hof / Landkreis Kronach / Landkreis Kulmbach | Bayern | sí | Derivado de Stadtsteinach. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 10.07.2013. Usado por varios distritos de matriculación. |
| SAW | prefix | letters | Altmarkkreis Salzwedel | Sachsen-Anhalt | sí | Actualmente emitido. |
| SB | prefix | letters | Regionalverband Saarbrücken ohne die Stadt Völklingen | Saarland | sí | Actualmente emitido. |
| SBG | prefix | letters | Landkreis Vorpommern-Greifswald ohne die Stadt Greifswald | Mecklenburg-Vorpommern | sí | Derivado de Strasburg. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 10.07.2013. |
| SBK | prefix | letters | Salzlandkreis | Sachsen-Anhalt | sí | Derivado de Schönebeck. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 27.11.2012. |
| SC | prefix | letters | Stadt Schwabach | Bayern | sí | En extinción para el antiguo distrito (gestión: autoridad de matriculación Roth). |
| SCZ | prefix | letters | Saale-Orla-Kreis | Thüringen | sí | Derivado de Schleiz. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 29.11.2012. |
| SDH | prefix | letters | Kyffhäuserkreis | Thüringen | sí | Derivado de Sondershausen. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 29.11.2012. |
| SDL | prefix | letters | Landkreis Stendal | Sachsen-Anhalt | sí | Actualmente emitido. |
| SDT | prefix | letters | Landkreis Uckermark | Brandenburg | sí | Derivado de Schwedt. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 03.04.2014. |
| SE | prefix | letters | Kreis Segeberg | Schleswig-Holstein | sí | Actualmente emitido. |
| SEB | prefix | letters | Landkreis Sächsische Schweiz-Osterzgebirge | Sachsen | sí | Derivado de Sebnitz. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 12.11.2012. |
| SEE | prefix | letters | Landkreis Märkisch-Oderland | Brandenburg | sí | Derivado de Seelow. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 18.03.2013. |
| SEF | prefix | letters | Landkreis Neustadt an der Aisch-Bad Windsheim | Bayern | sí | Derivado de Scheinfeld. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 10.07.2013. |
| SEL | prefix | letters | Landkreis Wunsiedel im Fichtelgebirge | Bayern | sí | Derivado de Selb. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 10.07.2013. |
| SF | prefix | letters | Landkreis Sonthofen / Landkreis Oberallgäu | Bayern | no | Discontinuado (ya no se publica desde el 12 de febrero de 1979); Procesamiento: autoridad de matriculación de Oberallgäu. |
| SFA | prefix | letters | Landkreis Soltau-Fallingbostel | Niedersachsen | no | Discontinuado (ya no se emite desde el 1 de agosto de 2011); Procesamiento: autoridad de matriculación Heidekreis. |
| SFB | prefix | letters | Landkreis Oberspreewald-Lausitz | Brandenburg | sí | Derivado de Senftenberg. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 15.03.2013. |
| SFT | prefix | letters | Salzlandkreis | Sachsen-Anhalt | sí | Derivado de Staßfurt. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 27.11.2012. |
| SG | prefix | letters | Stadt Solingen | Nordrhein-Westfalen | sí | Actualmente emitido. |
| SGH | prefix | letters | Landkreis Mansfeld-Südharz | Sachsen-Anhalt | sí | Derivado de Sangerhausen. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 27.11.2012. |
| SHA | prefix | letters | Landkreis Schwäbisch Hall | Baden-Württemberg | sí | Actualmente emitido. |
| SHG | prefix | letters | Landkreis Schaumburg | Niedersachsen | sí | Derivado de Stadthagen. |
| SHK | prefix | letters | Saale-Holzland-Kreis | Thüringen | sí | Actualmente emitido. |
| SHL | prefix | letters | Stadt Suhl | Thüringen | sí | En extinción para el antiguo distrito (gestión: autoridad de matriculación Hildburghausen). |
| SI | prefix | letters | Kreis Siegen-Wittgenstein | Nordrhein-Westfalen | sí | Actualmente emitido. |
| SIG | prefix | letters | Landkreis Sigmaringen | Baden-Württemberg | sí | Actualmente emitido. |
| SIM | prefix | letters | Rhein-Hunsrück-Kreis | Rheinland-Pfalz | sí | Derivado de Simmern. |
| SK | prefix | letters | Saalekreis | Sachsen-Anhalt | sí | Actualmente emitido. |
| SL | prefix | letters | Kreis Schleswig-Flensburg | Schleswig-Holstein | sí | Actualmente emitido. |
| SLE | prefix | letters | Kreis Düren / Kreis Euskirchen | Nordrhein-Westfalen | sí | Derivado de Schleiden. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 20.02.2013. Usado por varios distritos de matriculación. |
| SLF | prefix | letters | Landkreis Saalfeld-Rudolstadt | Thüringen | sí | Actualmente emitido. |
| SLG | prefix | letters | Landkreis Ravensburg / Landkreis Sigmaringen | Baden-Württemberg | sí | Derivado de Saulgau. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 22.07.2020. Usado por varios distritos de matriculación. |
| SLK | prefix | letters | Salzlandkreis | Sachsen-Anhalt | sí | Actualmente emitido. |
| SLN | prefix | letters | Landkreis Altenburger Land | Thüringen | sí | Derivado de Schmölln. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 29.11.2012. |
| SLS | prefix | letters | Landkreis Saarlouis | Saarland | sí | Actualmente emitido. |
| SLÜ | prefix | letters | Main-Kinzig-Kreis | Hessen | sí | Derivado de Schlüchtern. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 02.01.2013. |
| SLZ | prefix | letters | Wartburgkreis | Thüringen | sí | Derivado de Bad Salzungen. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 29.11.2012. |
| SM | prefix | letters | Landkreis Schmalkalden-Meiningen | Thüringen | sí | Actualmente emitido. |
| SMÜ | prefix | letters | Landkreis Augsburg | Bayern | sí | Derivado de Schwabmünchen. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 01.03.2017. |
| SN | prefix | letters | Stadt Schwerin | Mecklenburg-Vorpommern | sí | En extinción para el antiguo distrito (gestión: autoridad de matriculación Ludwigslust-Parchim). |
| SNH | prefix | letters | Rhein-Neckar-Kreis | Baden-Württemberg | sí | Derivado de Sinsheim. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 01.10.2026. |
| SO | prefix | letters | Kreis Soest | Nordrhein-Westfalen | sí | Actualmente emitido. |
| SOB | prefix | letters | Landkreis Neuburg-Schrobenhausen | Bayern | sí | Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 10.07.2013. |
| SOG | prefix | letters | Landkreis Weilheim-Schongau | Bayern | sí | Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 16.09.2013. |
| SOK | prefix | letters | Saale-Orla-Kreis | Thüringen | sí | Actualmente emitido. |
| SOL | prefix | letters | Landkreis Soltau | Niedersachsen | no | Discontinuado (ya no se publica desde el 5 de abril de 1978); Procesamiento: autoridad de matriculación Heidekreis. |
| SÖM | prefix | letters | Landkreis Sömmerda | Thüringen | sí | Actualmente emitido. |
| SON | prefix | letters | Landkreis Sonneberg | Thüringen | sí | Actualmente emitido. |
| SP | prefix | letters | Stadt Speyer | Rheinland-Pfalz | sí | En extinción para el antiguo distrito (gestión: autoridad de matriculación Rhein-Pfalz-Kreis). |
| SPB | prefix | letters | Landkreis Spree-Neiße | Brandenburg | sí | Derivado de Spremberg. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 19.03.2013. |
| SPN | prefix | letters | Landkreis Spree-Neiße | Brandenburg | sí | Actualmente emitido. |
| SPR | prefix | letters | Landkreis Springe | Niedersachsen | no | Discontinuado (ya no se emite desde el 1 de marzo de 1974); Tramitación: autoridad de matriculación de la región de Hannover. Reintroducción anunciada en la región de Hannover (prevista para 2027), aún no publicada. |
| SR | prefix | letters | Landkreis Straubing-Bogen / Stadt Straubing | Bayern | sí | Utilizado por la ciudad y el distrito. |
| SRB | prefix | letters | Landkreis Märkisch-Oderland | Brandenburg | sí | Derivado de Strausberg. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 18.03.2013. |
| SRO | prefix | letters | Saale-Holzland-Kreis | Thüringen | sí | Derivado de Stadtroda. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 29.11.2012. |
| ST | prefix | letters | Kreis Steinfurt | Nordrhein-Westfalen | sí | Actualmente emitido. |
| STA | prefix | letters | Landkreis Starnberg | Bayern | sí | Actualmente emitido. |
| STB | prefix | letters | Landkreis Ludwigslust-Parchim | Mecklenburg-Vorpommern | sí | Derivado de Sternberg. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 01.08.2013. |
| STD | prefix | letters | Landkreis Stade | Niedersachsen | sí | Actualmente emitido. |
| STE | prefix | letters | Landkreis Lichtenfels | Bayern | sí | Derivado de Staffelstein. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 16.07.2013. |
| STH | prefix | letters | Landkreis Schaumburg-Lippe | Niedersachsen | no | Discontinuado (ya no se publica desde el 5 de abril de 1978); Procesamiento: autoridad de matriculación de Schaumburg. |
| STL | prefix | letters | Erzgebirgskreis | Sachsen | sí | Derivado de Stollberg. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 09.11.2012. |
| STO | prefix | letters | Landkreis Konstanz / Landkreis Sigmaringen | Baden-Württemberg | sí | Derivado de Stockach. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 01.03.2021. Usado por varios distritos de matriculación. |
| SU | prefix | letters | Rhein-Sieg-Kreis | Nordrhein-Westfalen | sí | Derivado de Siegburg. |
| SUL | prefix | letters | Landkreis Amberg-Sulzbach | Bayern | sí | Derivado de Sulzbach-Rosenberg. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 12.07.2013. |
| SÜW | prefix | letters | Landkreis Südliche Weinstraße | Rheinland-Pfalz | sí | Actualmente emitido. |
| SW | prefix | letters | Stadt Schweinfurt / Landkreis Schweinfurt | Bayern | sí | Utilizado por la ciudad y el distrito. |
| SWA | prefix | letters | Rheingau-Taunus-Kreis | Hessen | sí | Derivado de Schwalbach. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 15.08.2013. |
| SY | prefix | letters | Landkreis Diepholz | Niedersachsen | sí | Derivado de Syke. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 23.04.2018. |
| SZ | prefix | letters | Stadt Salzgitter | Niedersachsen | sí | Actualmente emitido. |
| SZB | prefix | letters | Erzgebirgskreis | Sachsen | sí | Derivado de Schwarzenberg. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 09.11.2012. |
| TBB | prefix | letters | Main-Tauber-Kreis | Baden-Württemberg | sí | Derivado de Tauberbischofsheim. |
| TDO | prefix | letters | Landkreis Nordsachsen | Sachsen | sí | Derivado de Torgau, Delitzsch, Oschatz. |
| TE | prefix | letters | Kreis Steinfurt | Nordrhein-Westfalen | sí | Derivado de Tecklenburg. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 03.07.2013. |
| TET | prefix | letters | Landkreis Rostock | Mecklenburg-Vorpommern | sí | Derivado de Teterow. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 18.03.2013. |
| TF | prefix | letters | Landkreis Teltow-Fläming | Brandenburg | sí | Actualmente emitido. |
| TG | prefix | letters | Landkreis Nordsachsen | Sachsen | sí | Derivado de Torgau. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 09.11.2012. |
| TIR | prefix | letters | Landkreis Tirschenreuth | Bayern | sí | Actualmente emitido. |
| TO | prefix | letters | Landkreis Nordsachsen | Sachsen | sí | Derivado de Torgau, Oschatz. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 09.11.2012. |
| TÖL | prefix | letters | Landkreis Bad Tölz-Wolfratshausen | Bayern | sí | Actualmente emitido. |
| TÖN | prefix | letters | Kreis Eiderstedt | Schleswig-Holstein | no | Discontinuado (ya no se publica desde el 26 de abril de 1970); Tramitación: autoridad de registro de Frisia septentrional. |
| TP | prefix | letters | Landkreis Uckermark | Brandenburg | sí | Derivado de Templin. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 03.04.2014. |
| TR | prefix | letters | Stadt Trier / Landkreis Trier-Saarburg | Rheinland-Pfalz | sí | Utilizado por la ciudad y el distrito. |
| TS | prefix | letters | Landkreis Traunstein | Bayern | sí | Actualmente emitido. |
| TT | prefix | letters | Bodenseekreis | Baden-Württemberg | sí | Derivado de Tettnang. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 03.02.2020. |
| TÜ | prefix | letters | Landkreis Tübingen | Baden-Württemberg | sí | Actualmente emitido. |
| TUT | prefix | letters | Landkreis Tuttlingen | Baden-Württemberg | sí | Actualmente emitido. |
| ÜB | prefix | letters | Bodenseekreis / Landkreis Ravensburg / Landkreis Sigmaringen | Baden-Württemberg | sí | Derivado de Überlingen. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 03.02.2020. Usado por varios distritos de matriculación. |
| UE | prefix | letters | Landkreis Uelzen | Niedersachsen | sí | Actualmente emitido. |
| UEM | prefix | letters | Landkreis Vorpommern-Greifswald ohne die Stadt Greifswald | Mecklenburg-Vorpommern | sí | Derivado de Ueckermünde. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 14.03.2013. |
| UER | prefix | letters | Landkreis Vorpommern-Greifswald | Mecklenburg-Vorpommern | no | Todavía está determinado según la KBA, pero no se emitirá. Antiguo cartel del distrito de Uecker-Randow, en desuso. |
| UFF | prefix | letters | Landkreis Neustadt an der Aisch-Bad Windsheim | Bayern | sí | Derivado de Uffenheim. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 10.07.2013. |
| UH | prefix | letters | Unstrut-Hainich-Kreis | Thüringen | sí | Actualmente emitido. |
| UL | prefix | letters | Stadt Ulm / Alb-Donau-Kreis | Baden-Württemberg | sí | Utilizado por la ciudad y el distrito. |
| UM | prefix | letters | Landkreis Uckermark | Brandenburg | sí | Actualmente emitido. |
| UN | prefix | letters | Kreis Unna | Nordrhein-Westfalen | sí | Actualmente emitido. |
| USI | prefix | letters | Hochtaunuskreis | Hessen | sí | Derivado de Usingen. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 02.01.2013. |
| V | prefix | letters | Vogtlandkreis | Sachsen | sí | Actualmente emitido. |
| VAI | prefix | letters | Landkreis Ludwigsburg | Baden-Württemberg | sí | Derivado de Vaihingen. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 14.07.2014. |
| VB | prefix | letters | Vogelsbergkreis | Hessen | sí | Actualmente emitido. |
| VEC | prefix | letters | Landkreis Vechta | Niedersachsen | sí | Actualmente emitido. |
| VER | prefix | letters | Landkreis Verden | Niedersachsen | sí | Actualmente emitido. |
| VG | prefix | letters | Landkreis Vorpommern-Greifswald | Mecklenburg-Vorpommern | sí | Actualmente emitido. |
| VIB | prefix | letters | Landkreis Landshut / Landkreis Mühldorf a.Inn / Landkreis Rottal-Inn | Bayern | sí | Derivado de Vilsbiburg. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 10.07.2013. Usado por varios distritos de matriculación. |
| VIE | prefix | letters | Kreis Viersen | Nordrhein-Westfalen | sí | Actualmente emitido. |
| VIT | prefix | letters | Landkreis Regen | Bayern | sí | Derivado de Viechtach. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 01.03.2018. |
| VK | prefix | letters | Stadt Völklingen | Saarland | sí | Actualmente emitido. |
| VL | prefix | letters | Landkreis Villingen | Baden-Württemberg | no | Discontinuado (ya no se emite desde el 1 de enero de 1972); Tramitación: Autoridad de registro Schwarzwald-Baar-Kreis. |
| VOF | prefix | letters | Landkreis Vilshofen | Bayern | no | Discontinuado (ya no se emite desde el 1 de mayo de 1973); Tramitación: Autoridades de registro Passau y Deggendorf. |
| VOH | prefix | letters | Landkreis Neustadt an der Waldnaab | Bayern | sí | Derivado de Vohenstrauß. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 10.07.2013. |
| VR | prefix | letters | Landkreis Vorpommern-Rügen ohne die Stadt Stralsund | Mecklenburg-Vorpommern | sí | Actualmente emitido. |
| VS | prefix | letters | Schwarzwald-Baar-Kreis | Baden-Württemberg | sí | Derivado de Villingen-Schwenningen. |
| W | prefix | letters | Stadt Wuppertal | Nordrhein-Westfalen | sí | Actualmente emitido. |
| WA | prefix | letters | Landkreis Waldeck-Frankenberg | Hessen | sí | Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 04.11.2013. |
| WAF | prefix | letters | Kreis Warendorf | Nordrhein-Westfalen | sí | Actualmente emitido. |
| WAK | prefix | letters | Wartburgkreis | Thüringen | sí | Actualmente emitido. |
| WAN | prefix | letters | Stadt Herne | Nordrhein-Westfalen | sí | Derivado de Wanne. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 12.12.2012. |
| WAR | prefix | letters | Kreis Höxter | Nordrhein-Westfalen | sí | Derivado de Warburg. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 08.11.2019. |
| WAT | prefix | letters | Stadt Bochum | Nordrhein-Westfalen | sí | Derivado de Wattenscheid. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 14.11.2012. |
| WB | prefix | letters | Landkreis Wittenberg | Sachsen-Anhalt | sí | Actualmente emitido. |
| WBG | prefix | letters | Stadt Wolfsburg | Niedersachsen | no | Configurado según KBA, pero no expedido (Wolfsburgo utiliza WOB). |
| WBS | prefix | letters | Landkreis Eichsfeld | Thüringen | sí | Derivado de Worbis. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 29.11.2012. |
| WD | prefix | letters | Kreis Wiedenbrück | Nordrhein-Westfalen | no | Discontinuado (ya no se emite desde el 1 de enero de 1973); Tramitación: autoridad de registro de Gütersloh. |
| WDA | prefix | letters | Landkreis Zwickau | Sachsen | sí | Derivado de Werdau. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 09.11.2012. |
| WE | prefix | letters | Stadt Weimar | Thüringen | sí | En extinción para el antiguo distrito (gestión: autoridad de matriculación Weimarer Land). |
| WEB | prefix | letters | Oberwesterwaldkreis | Rheinland-Pfalz | no | Discontinuado (ya no se publica desde el 16 de marzo de 1974); Procesamiento: autoridad de matriculación de Westerwaldkreis. |
| WEG | prefix | letters | Landkreis Wegscheid | Bayern | no | Discontinuado (ya no se emite desde el 1 de mayo de 1973); Tramitación: Autoridad de registro de Passau. |
| WEL | prefix | letters | Landkreis Limburg-Weilburg | Hessen | sí | Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 02.01.2013. |
| WEM | prefix | letters | Landkreis Wesermünde | Niedersachsen | no | Discontinuado (ya no se publica desde el 5 de abril de 1978); Tramitación: Autoridad de registro Cuxhaven. |
| WEN | prefix | letters | Stadt Weiden in der Oberpfalz | Bayern | sí | Actualmente emitido. |
| WER | prefix | letters | Landkreis Augsburg / Landkreis Dillingen an der Donau | Bayern | sí | Derivado de Wertingen. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 10.07.2013. Usado por varios distritos de matriculación. |
| WES | prefix | letters | Kreis Wesel | Nordrhein-Westfalen | sí | Actualmente emitido. |
| WF | prefix | letters | Landkreis Wolfenbüttel | Niedersachsen | sí | Actualmente emitido. |
| WG | prefix | letters | Landkreis Ravensburg | Baden-Württemberg | sí | Derivado de Wangen. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 22.07.2020. |
| WHV | prefix | letters | Stadt Wilhelmshaven | Niedersachsen | sí | Actualmente emitido. |
| WI | prefix | letters | Stadt Wiesbaden | Hessen | sí | Actualmente emitido. |
| WIL | prefix | letters | Landkreis Bernkastel-Wittlich | Rheinland-Pfalz | sí | Actualmente emitido. |
| WIS | prefix | letters | Landkreis Nordwestmecklenburg ohne die Stadt Wismar | Mecklenburg-Vorpommern | sí | Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 02.04.2013. |
| WIT | prefix | letters | Ennepe-Ruhr-Kreis | Nordrhein-Westfalen | sí | Derivado de Witten. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 14.11.2012. |
| WIZ | prefix | letters | Werra-Meißner-Kreis | Hessen | sí | Derivado de Witzenhausen. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 16.09.2013. |
| WK | prefix | letters | Landkreis Ostprignitz-Ruppin | Brandenburg | sí | Derivado de Wittstock. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 18.03.2013. |
| WL | prefix | letters | Landkreis Harburg | Niedersachsen | sí | Derivado de Winsen (Luhe). |
| WLG | prefix | letters | Landkreis Vorpommern-Greifswald ohne die Stadt Greifswald | Mecklenburg-Vorpommern | sí | Derivado de Wolgast. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 14.03.2013. |
| WM | prefix | letters | Landkreis Weilheim-Schongau | Bayern | sí | Actualmente emitido. |
| WMS | prefix | letters | Landkreis Börde | Sachsen-Anhalt | sí | Derivado de Wolmirstedt. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 27.11.2012. |
| WN | prefix | letters | Rems-Murr-Kreis | Baden-Württemberg | sí | Derivado de Waiblingen. |
| WND | prefix | letters | Landkreis St. Wendel | Saarland | sí | Actualmente emitido. |
| WO | prefix | letters | Stadt Worms | Rheinland-Pfalz | sí | Actualmente emitido. |
| WOB | prefix | letters | Stadt Wolfsburg | Niedersachsen | sí | Actualmente emitido. |
| WOH | prefix | letters | Landkreis Kassel | Hessen | sí | Derivado de Wolfhagen. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 02.01.2013. |
| WOL | prefix | letters | Landkreis Freudenstadt / Ortenaukreis | Baden-Württemberg | sí | Derivado de Wolfach. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 31.03.2014. Usado por varios distritos de matriculación. |
| WOR | prefix | letters | Landkreis Bad Tölz-Wolfratshausen / Landkreis München / Landkreis Starnberg | Bayern | sí | Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 10.07.2013. Usado por varios distritos de matriculación. |
| WOS | prefix | letters | Landkreis Freyung-Grafenau | Bayern | sí | Derivado de Wolfstein. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 10.07.2013. |
| WR | prefix | letters | Landkreis Harz | Sachsen-Anhalt | sí | Derivado de Wernigerode. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 27.11.2012. |
| WRN | prefix | letters | Landkreis Mecklenburgische Seenplatte ohne die Stadt Neubrandenburg | Mecklenburg-Vorpommern | sí | Derivado de Waren. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 18.03.2013. |
| WS | prefix | letters | Landkreis Mühldorf a.Inn / Landkreis Rosenheim | Bayern | sí | Derivado de Wasserburg. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 10.07.2013. Usado por varios distritos de matriculación. |
| WSF | prefix | letters | Burgenlandkreis | Sachsen-Anhalt | sí | Derivado de Weißenfels. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 27.11.2012. |
| WST | prefix | letters | Landkreis Ammerland | Niedersachsen | sí | Derivado de Westerstede. |
| WSW | prefix | letters | Landkreis Görlitz | Sachsen | sí | Derivado de Weißwasser. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 09.11.2012. |
| WT | prefix | letters | Landkreis Waldshut | Baden-Württemberg | sí | Actualmente emitido. |
| WTL | prefix | letters | Landkreis Osnabrück | Niedersachsen | sí | Derivado de Wittlage. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 11.06.2018. |
| WTM | prefix | letters | Landkreis Wittmund | Niedersachsen | sí | Actualmente emitido. |
| WÜ | prefix | letters | Stadt Würzburg / Landkreis Würzburg | Bayern | sí | Utilizado por la ciudad y el distrito. |
| WUG | prefix | letters | Landkreis Weißenburg-Gunzenhausen | Bayern | sí | Actualmente emitido. |
| WÜM | prefix | letters | Landkreis Cham | Bayern | sí | Derivado de Waldmünchen. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 10.07.2013. |
| WUN | prefix | letters | Landkreis Wunsiedel im Fichtelgebirge | Bayern | sí | Actualmente emitido. |
| WUR | prefix | letters | Landkreis Leipzig | Sachsen | sí | Derivado de Wurzen. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 09.11.2012. |
| WW | prefix | letters | Westerwaldkreis | Rheinland-Pfalz | sí | Actualmente emitido. |
| WZ | prefix | letters | Lahn-Dill-Kreis | Hessen | sí | Derivado de Wetzlar. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 01.07.2012. |
| WZL | prefix | letters | Landkreis Börde | Sachsen-Anhalt | sí | Derivado de Wanzleben. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 27.11.2012. |
| Z | prefix | letters | Landkreis Zwickau | Sachsen | sí | Actualmente emitido. |
| ZE | prefix | letters | Landkreis Anhalt-Bitterfeld | Sachsen-Anhalt | sí | Derivado de Zerbst. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 27.11.2012. |
| ZEL | prefix | letters | Landkreis Cochem-Zell | Rheinland-Pfalz | sí | Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 15.11.2012. |
| ZI | prefix | letters | Landkreis Görlitz | Sachsen | sí | Derivado de Zittau. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 09.11.2012. |
| ZIG | prefix | letters | Schwalm-Eder-Kreis | Hessen | sí | Derivado de Ziegenhain. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 16.03.2015. |
| ZP | prefix | letters | Erzgebirgskreis | Sachsen | sí | Derivado de Zschopau. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 09.11.2012. |
| ZR | prefix | letters | Landkreis Greiz | Thüringen | sí | Derivado de Zeulenroda. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 29.11.2012. |
| ZS | prefix | letters | Landkreis Teltow-Fläming | Brandenburg | sí | Derivado de Zossen. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 03.03.2025. |
| ZW | prefix | letters | Stadt Zweibrücken / Landkreis Südwestpfalz | Rheinland-Pfalz | sí | Utilizado por la ciudad y el distrito. |
| ZZ | prefix | letters | Burgenlandkreis | Sachsen-Anhalt | sí | Derivado de Zeitz. Código antiguo reactivado (liberalización de matrículas), emitido de nuevo desde el 27.11.2012. |
