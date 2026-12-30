# Canadá (CA)

- Continente: América del Norte
- Registros: 129 (0 activos, 129 inactivos)
- Datos: [`CA.json`](../../data/countries/CA.json)
- Notas: [`CA.md`](../../notes/CA.md)
- Fuentes: [`CA.md`](../../sources/CA.md)

## Información adicional

# Canadá (CA)

129 registros, todos históricos. Ningún código geográfico actual.

**Actual:** Cada provincia y cada territorio asigna sus propias series. El nombre de la provincia o del territorio en la placa indica la jurisdicción competente y no es un código regional, por lo que no se registra. Las series de turismos son correlativas dentro de cada provincia o territorio. Ontario, Québec, Saskatchewan, Manitoba, Alberta, Newfoundland and Labrador, Northwest Territories y Nunavut no tienen códigos de localidad actuales en las fuentes examinadas.

**Códigos históricos registrados:**
- Nova Scotia 1931–1952: primer dígito 2–9 = grupo de condados. Las placas de 1952 siguieron siendo válidas hasta 1956; las placas nuevas a partir de 1953 empezaban por 10.
- New Brunswick 1931–1936: prefijo alfabético = oficina de expedición. En 1937 se suprimieron los prefijos; después, las oficinas se abastecían mediante bloques de números.
- Prince Edward Island 1993–1997: K, P, Q = Kings, Prince, Queens County.
- Québec: placas de taxi con número de aglomeración 01–57 desde 1977 hasta el fin del plazo de canje el 31 de marzo de 2021. Las placas de turismo nunca tuvieron códigos de condado.
- Yukon 1976–1981: primera letra = lugar de expedición.
- British Columbia: prefijos de desbordamiento 1941–1948, letras de la serie Totem 1952–1954, primera letra 1970–1972.
- Alberta 1965: primera letra J, K, L.

**Mismo código, distinto significado:** Dentro de Canadá, la misma letra aparece en varias provincias y años. Por ello, `code` por sí solo no es unívoco; `parent_region` y `notes` indican la provincia y el período.

**No registrado:** Letras de clase, series gubernamentales, de concesionarios y diplomáticas, el sufijo `N` de Nunavut (1999–2012, identificador del territorio), `TR`/`TB`/`TS` (clases de taxi sin número de aglomeración), nombres de provincias.

**Lagunas:**
- Nova Scotia: allaboutlicenseplates indica 1931–1971; Wikipedia y marscan documentan el final con las placas de 1952 y la serie de 1953, respectivamente. La página de condados de allabout se contradice («never used county codes» y luego 1931–71). Queda abierta la cuestión de si los vehículos comerciales llevaban el mismo dígito. marscan sitúa una vez el inicio en 1930; las tablas anuales empiezan en 1931.
- New Brunswick 1931: A (quizá Moncton), K, V y Z no están asociadas con certeza a ninguna oficina. Prefijos de vehículos comerciales `CA`–`CZ` 1932–1936: la segunda letra podría indicar la oficina; no se encontró una correspondencia completa. A partir de 1937, solo bloques de números.
- British Columbia 1940: A, B y F están documentadas, pero no su significado geográfico. En 1947 se observó un prefijo J; el lugar se desconoce. 1948: información contradictoria sobre H (existencias o Vancouver Island); K, P, R, S, T y U se han observado, pero las oficinas no están documentadas. 1952–1954: el prefijo T correspondía a Vancouver solo hasta T4-000 y el resto eran existencias; cada uno de los segundos caracteres H y S era compartido por varias oficinas. En 1970–1972, la asignación a lugares y oficinas se hacía mediante bloques de números, a menudo dentro de un prefijo de tres letras; estos bloques no son códigos individuales. Las excepciones relativas a la primera letra figuran en los registros.
- Alberta: en 1925–1951 y en algunos años posteriores se repartieron bloques de números o de letras entre las oficinas. Las listas presentan lagunas («?»). Para el norte de Alberta en 1965, la noticia de Canadian Press indica M, mientras que allaboutlicenseplates y la serie efectivamente expedida indican N. Por eso no hay registro para el norte de Alberta. Las series KHH–KJH (1975, Red Deer) forman un bloque, no un código individual. No está documentado si J/K/L volvieron a ser regionales en 1968 y 1971.
- Ontario: las oficinas recibían cada año bloques de números o de series. Esto no constituye un código fijo en la placa. Una noticia de Canadian Press de 1965 afirma que Ontario enviaba determinadas series a las oficinas al comienzo de la temporada, pero que eso no servía como indicación fiable del lugar.
- Yukon 1976: platesyukon recoge G y U como letras de turismo de Whitehorse; allaboutlicenseplates indica G, R y U para vehículos distintos de turismos. Por eso G y U no se registran. R queda sin usar o para vehículos distintos de turismos.
- Yukon antes de 1976: bloques de números conocidos por lugar, sin letras de localidad en la placa.
- Happy Valley (Labrador) expidió sus propias placas pequeñas en el período aproximado 1954/55–1960. La inscripción exacta y la posible presencia de un código abreviado no pudieron comprobarse con una descripción de la placa.
- Québec 1974–1976: placas de taxi con el prefijo `TA` sin número de aglomeración. En 1977, Montréal sustituyó la A por M; el formato exacto y la posible presencia ya entonces de los dígitos de aglomeración no están documentados en ninguna placa. Por eso `TM` no se registra.
- Saskatchewan, Manitoba, Northwest Territories, Nunavut: ningún código de condado o de localidad en las fuentes examinadas.

## Fuentes

# Fuentes CA

- https://en.wikipedia.org/wiki/Vehicle_registration_plates_of_Canada
- https://en.wikipedia.org/wiki/Vehicle_registration_plates_of_Nova_Scotia
- https://marscan.com/licenceplatesnsearly.htm
- https://marscan.com/licenceplatesnsmiddle.htm
- https://allaboutlicenseplates.com/displayPage.asp?code=ns&country=CANADA&jurisdiction=Nova+Scotia&p=County+Codes
- https://en.wikipedia.org/wiki/Vehicle_registration_plates_of_New_Brunswick
- https://allaboutlicenseplates.com/displayPage.asp?code=nb&country=CANADA&jurisdiction=New+Brunswick&p=Passenger
- https://allaboutlicenseplates.com/displayPage.asp?code=nb&country=CANADA&jurisdiction=New+Brunswick&p=County+Codes
- https://allaboutlicenseplates.com/displayPage.asp?code=nb&country=CANADA&jurisdiction=New+Brunswick&p=Non-passenger
- https://en.wikipedia.org/wiki/Vehicle_registration_plates_of_Prince_Edward_Island
- https://allaboutlicenseplates.com/displayPage.asp?code=pe&country=CANADA&jurisdiction=Prince+Edward+Island&p=County+Codes
- https://www.15q.net/pei.html
- https://en.wikipedia.org/wiki/Vehicle_registration_plates_of_Quebec
- https://fr.wikipedia.org/wiki/Plaque_d%27immatriculation_qu%C3%A9b%C3%A9coise
- https://cipiq.ca/plaques-taxi-agglomeration/
- https://allaboutlicenseplates.com/displayPage.asp?code=qc&country=CANADA&jurisdiction=Quebec&p=County+Codes
- https://en.wikipedia.org/wiki/Vehicle_registration_plates_of_Yukon
- https://allaboutlicenseplates.com/displayPage.asp?code=yt&country=CANADA&jurisdiction=Yukon&p=Passenger
- https://allaboutlicenseplates.com/displayPage.asp?code=yt&country=CANADA&jurisdiction=Yukon&p=County+Codes
- https://platesyukon.ca/197n/1976.shtml
- https://en.wikipedia.org/wiki/Vehicle_registration_plates_of_British_Columbia
- https://www.bcpl8s.ca/Passenger-1940-1948.html
- https://www.bcpl8s.ca/Passenger-1952-1954.html
- https://www.bcpl8s.ca/BC-Registration-Data-1952.html
- https://www.bcpl8s.ca/Passenger-1970-1972.html
- https://www.bcpl8s.ca/BC-Registration-Data-1970.htm
- https://www.bcpl8s.ca/Passenger-1973-1978.html
- https://allaboutlicenseplates.com/displayPage.asp?code=bc&country=CANADA&jurisdiction=British+Columbia&p=Passenger
- https://allaboutlicenseplates.com/displayPage.asp?code=bc&country=CANADA&jurisdiction=British+Columbia&p=County+Codes
- https://en.wikipedia.org/wiki/Vehicle_registration_plates_of_Alberta
- https://allaboutlicenseplates.com/displayPage.asp?code=ab&country=CANADA&jurisdiction=Alberta&p=Branch+Offices
- https://allaboutlicenseplates.com/displayPage.asp?code=ab&country=CANADA&jurisdiction=Alberta&p=County+Codes
- https://digitallibrary.uleth.ca/digital/api/collection/herald2/id/115416/download
- https://en.wikipedia.org/wiki/Vehicle_registration_plates_of_Ontario
- https://allaboutlicenseplates.com/displayPage.asp?code=on&country=CANADA&jurisdiction=Ontario&p=County+Codes
- https://allaboutlicenseplates.com/displayPage.asp?code=sk&country=CANADA&jurisdiction=Saskatchewan&p=County+Codes
- https://allaboutlicenseplates.com/displayPage.asp?code=mb&country=CANADA&jurisdiction=Manitoba&p=County+Codes
- https://en.wikipedia.org/wiki/Vehicle_registration_plates_of_Newfoundland_and_Labrador
- https://allaboutlicenseplates.com/displayPage.asp?code=nl&country=CANADA&jurisdiction=Newfoundland+and+Labrador&p=County+Codes
- http://www.worldlicenseplates.com/world/CN_NEWF.html
- https://en.wikipedia.org/wiki/Vehicle_registration_plates_of_the_Northwest_Territories
- https://allaboutlicenseplates.com/displayPage.asp?code=nt&country=CANADA&jurisdiction=Northwest+Territories&p=County+Codes
- https://en.wikipedia.org/wiki/Vehicle_registration_plates_of_Nunavut

## Códigos de matrícula

| Código | Posición | Tipo | Región | Región superior | Activo | Notas |
| --- | --- | --- | --- | --- | --- | --- |
| 2 | prefix | numbers | Kings County y Hants County | Nova Scotia | no | Histórico 1931–1952: el primer dígito del número de los turismos indicaba el grupo de condados. Suprimido a partir de 1953. |
| 3 | prefix | numbers | Yarmouth County, Digby County y Annapolis County | Nova Scotia | no | Histórico 1931–1952: el primer dígito del número de los turismos indicaba el grupo de condados. Suprimido a partir de 1953. |
| 4 | prefix | numbers | Shelburne County, Queens County y Lunenburg County | Nova Scotia | no | Histórico 1931–1952: el primer dígito del número de los turismos indicaba el grupo de condados. Suprimido a partir de 1953. |
| 5 | prefix | numbers | Colchester County y Cumberland County | Nova Scotia | no | Histórico 1931–1952: el primer dígito del número de los turismos indicaba el grupo de condados. Suprimido a partir de 1953. |
| 6 | prefix | numbers | Pictou County, Antigonish County y Guysborough County | Nova Scotia | no | Histórico 1931–1952: el primer dígito del número de los turismos indicaba el grupo de condados. Suprimido a partir de 1953. |
| 7 | prefix | numbers | Cape Breton County, Victoria County, Inverness County y Richmond County | Nova Scotia | no | Histórico 1931–1952: el primer dígito del número de los turismos indicaba el grupo de condados. Suprimido a partir de 1953. |
| 8 | prefix | numbers | Halifax County | Nova Scotia | no | Histórico 1931–1952: el primer dígito del número de los turismos indicaba el grupo de condados. Suprimido a partir de 1953. |
| 9 | prefix | numbers | Halifax County | Nova Scotia | no | Histórico 1931–1952: el primer dígito del número de los turismos indicaba el grupo de condados. Suprimido a partir de 1953. |
| D | prefix | letters | Fredericton | New Brunswick | no | Histórico, solo 1931: prefijo de la oficina de expedición de Fredericton, expedido por concesionarios. |
| E | prefix | letters | Fredericton | New Brunswick | no | Histórico, solo 1931: prefijo de la oficina de expedición de Fredericton, envío por correo. |
| F | prefix | letters | Fredericton | New Brunswick | no | Histórico 1931–1936: prefijo de la oficina de expedición de Fredericton. En 1936 todos los prefijos se asignaron desde Fredericton tras el cierre de las oficinas auxiliares. |
| J | prefix | letters | Saint John | New Brunswick | no | Histórico 1931–1936: prefijo de la oficina de expedición de Saint John. Asignado de forma centralizada desde Fredericton en 1936. |
| T | prefix | letters | Saint John | New Brunswick | no | Histórico, solo 1931: segundo prefijo de la oficina de expedición de Saint John. |
| M | prefix | letters | Moncton | New Brunswick | no | Histórico 1931–1936: prefijo de la oficina de expedición de Moncton. Asignado de forma centralizada desde Fredericton en 1936. |
| N | prefix | letters | Chatham | New Brunswick | no | Histórico 1931–1936: prefijo de la oficina de expedición de Chatham (Northumberland County). Asignado de forma centralizada desde Fredericton en 1936. |
| R | prefix | letters | Campbellton | New Brunswick | no | Histórico 1931–1936: prefijo de la oficina de expedición de Campbellton (Restigouche County). Asignado de forma centralizada desde Fredericton en 1936. |
| S | prefix | letters | St. Stephen | New Brunswick | no | Histórico 1931–1936: prefijo de la oficina de expedición de St. Stephen. Asignado de forma centralizada desde Fredericton en 1936. |
| W | prefix | letters | Woodstock | New Brunswick | no | Histórico 1931–1936: prefijo de la oficina de expedición de Woodstock. Asignado de forma centralizada desde Fredericton en 1936. |
| K | prefix | letters | Kings County | Isla del Príncipe Eduardo | no | Histórico 1993–1997: primera letra de la serie Anne of Green Gables. La identificación por condado se suprimió en 1997. Tras agotar su serie, Queens también utilizó formatos que empezaban por Q seguida de un dígito u otra letra. |
| P | prefix | letters | Prince County | Isla del Príncipe Eduardo | no | Histórico 1993–1997: primera letra de la serie Anne of Green Gables. La identificación por condado se suprimió en 1997. Tras agotar su serie, Queens también utilizó formatos que empezaban por Q seguida de un dígito u otra letra. |
| Q | prefix | letters | Queens County | Isla del Príncipe Eduardo | no | Histórico 1993–1997: primera letra de la serie Anne of Green Gables. La identificación por condado se suprimió en 1997. Tras agotar su serie, Queens también utilizó formatos que empezaban por Q seguida de un dígito u otra letra. |
| 01 | embedded | numbers | Boucherville | Québec | no | Histórico: aglomeración de taxi. Desde 1977 los dos dígitos figuraban en la placa después del prefijo de taxi; desde 1979, formato T y seis dígitos. La expedición de placas T terminó el 10 de octubre de 2020, con canje hasta el 31 de marzo de 2021. La zona a menudo abarcaba municipios vecinos. |
| 02 | embedded | numbers | Longueuil | Québec | no | Histórico: aglomeración de taxi. Desde 1977 los dos dígitos figuraban en la placa después del prefijo de taxi; desde 1979, formato T y seis dígitos. La expedición de placas T terminó el 10 de octubre de 2020, con canje hasta el 31 de marzo de 2021. La zona a menudo abarcaba municipios vecinos. |
| 03 | embedded | numbers | Candiac et La Prairie | Québec | no | Histórico: aglomeración de taxi. Desde 1977 los dos dígitos figuraban en la placa después del prefijo de taxi; desde 1979, formato T y seis dígitos. La expedición de placas T terminó el 10 de octubre de 2020, con canje hasta el 31 de marzo de 2021. La zona a menudo abarcaba municipios vecinos. |
| 04 | embedded | numbers | Cowansville | Québec | no | Histórico: aglomeración de taxi. Desde 1977 los dos dígitos figuraban en la placa después del prefijo de taxi; desde 1979, formato T y seis dígitos. La expedición de placas T terminó el 10 de octubre de 2020, con canje hasta el 31 de marzo de 2021. La zona a menudo abarcaba municipios vecinos. |
| 05 | embedded | numbers | Montréal (Est) | Québec | no | Histórico: aglomeración de taxi. Desde 1977 los dos dígitos figuraban en la placa después del prefijo de taxi; desde 1979, formato T y seis dígitos. La expedición de placas T terminó el 10 de octubre de 2020, con canje hasta el 31 de marzo de 2021. La zona a menudo abarcaba municipios vecinos. |
| 06 | embedded | numbers | Joliette | Québec | no | Histórico: aglomeración de taxi. Desde 1977 los dos dígitos figuraban en la placa después del prefijo de taxi; desde 1979, formato T y seis dígitos. La expedición de placas T terminó el 10 de octubre de 2020, con canje hasta el 31 de marzo de 2021. La zona a menudo abarcaba municipios vecinos. |
| 07 | embedded | numbers | Lachute | Québec | no | Histórico: aglomeración de taxi. Desde 1977 los dos dígitos figuraban en la placa después del prefijo de taxi; desde 1979, formato T y seis dígitos. La expedición de placas T terminó el 10 de octubre de 2020, con canje hasta el 31 de marzo de 2021. La zona a menudo abarcaba municipios vecinos. |
| 08 | embedded | numbers | Laval | Québec | no | Histórico: aglomeración de taxi. Desde 1977 los dos dígitos figuraban en la placa después del prefijo de taxi; desde 1979, formato T y seis dígitos. La expedición de placas T terminó el 10 de octubre de 2020, con canje hasta el 31 de marzo de 2021. La zona a menudo abarcaba municipios vecinos. |
| 09 | embedded | numbers | Matane | Québec | no | Histórico: aglomeración de taxi. Desde 1977 los dos dígitos figuraban en la placa después del prefijo de taxi; desde 1979, formato T y seis dígitos. La expedición de placas T terminó el 10 de octubre de 2020, con canje hasta el 31 de marzo de 2021. La zona a menudo abarcaba municipios vecinos. |
| 10 | embedded | numbers | Mont-Joli | Québec | no | Histórico: aglomeración de taxi. Desde 1977 los dos dígitos figuraban en la placa después del prefijo de taxi; desde 1979, formato T y seis dígitos. La expedición de placas T terminó el 10 de octubre de 2020, con canje hasta el 31 de marzo de 2021. La zona a menudo abarcaba municipios vecinos. |
| 11 | embedded | numbers | Montréal (Centre-ville) | Québec | no | Histórico: aglomeración de taxi. Desde 1977 los dos dígitos figuraban en la placa después del prefijo de taxi; desde 1979, formato T y seis dígitos. La expedición de placas T terminó el 10 de octubre de 2020, con canje hasta el 31 de marzo de 2021. La zona a menudo abarcaba municipios vecinos. |
| 12 | embedded | numbers | Montréal (Ouest) | Québec | no | Histórico: aglomeración de taxi. Desde 1977 los dos dígitos figuraban en la placa después del prefijo de taxi; desde 1979, formato T y seis dígitos. La expedición de placas T terminó el 10 de octubre de 2020, con canje hasta el 31 de marzo de 2021. La zona a menudo abarcaba municipios vecinos. |
| 13 | embedded | numbers | Rivière-du-Loup | Québec | no | Histórico: aglomeración de taxi. Desde 1977 los dos dígitos figuraban en la placa después del prefijo de taxi; desde 1979, formato T y seis dígitos. La expedición de placas T terminó el 10 de octubre de 2020, con canje hasta el 31 de marzo de 2021. La zona a menudo abarcaba municipios vecinos. |
| 14 | embedded | numbers | Saint-Eustache | Québec | no | Histórico: aglomeración de taxi. Desde 1977 los dos dígitos figuraban en la placa después del prefijo de taxi; desde 1979, formato T y seis dígitos. La expedición de placas T terminó el 10 de octubre de 2020, con canje hasta el 31 de marzo de 2021. La zona a menudo abarcaba municipios vecinos. |
| 15 | embedded | numbers | Saint-Jérôme | Québec | no | Histórico: aglomeración de taxi. Desde 1977 los dos dígitos figuraban en la placa después del prefijo de taxi; desde 1979, formato T y seis dígitos. La expedición de placas T terminó el 10 de octubre de 2020, con canje hasta el 31 de marzo de 2021. La zona a menudo abarcaba municipios vecinos. |
| 16 | embedded | numbers | Sorel-Tracy | Québec | no | Histórico: aglomeración de taxi. Desde 1977 los dos dígitos figuraban en la placa después del prefijo de taxi; desde 1979, formato T y seis dígitos. La expedición de placas T terminó el 10 de octubre de 2020, con canje hasta el 31 de marzo de 2021. La zona a menudo abarcaba municipios vecinos. |
| 17 | embedded | numbers | Terrebonne | Québec | no | Histórico: aglomeración de taxi. Desde 1977 los dos dígitos figuraban en la placa después del prefijo de taxi; desde 1979, formato T y seis dígitos. La expedición de placas T terminó el 10 de octubre de 2020, con canje hasta el 31 de marzo de 2021. La zona a menudo abarcaba municipios vecinos. |
| 18 | embedded | numbers | Thetford Mines | Québec | no | Histórico: aglomeración de taxi. Desde 1977 los dos dígitos figuraban en la placa después del prefijo de taxi; desde 1979, formato T y seis dígitos. La expedición de placas T terminó el 10 de octubre de 2020, con canje hasta el 31 de marzo de 2021. La zona a menudo abarcaba municipios vecinos. |
| 19 | embedded | numbers | Victoriaville | Québec | no | Histórico: aglomeración de taxi. Desde 1977 los dos dígitos figuraban en la placa después del prefijo de taxi; desde 1979, formato T y seis dígitos. La expedición de placas T terminó el 10 de octubre de 2020, con canje hasta el 31 de marzo de 2021. La zona a menudo abarcaba municipios vecinos. |
| 20 | embedded | numbers | Alma | Québec | no | Histórico: aglomeración de taxi. Desde 1977 los dos dígitos figuraban en la placa después del prefijo de taxi; desde 1979, formato T y seis dígitos. La expedición de placas T terminó el 10 de octubre de 2020, con canje hasta el 31 de marzo de 2021. La zona a menudo abarcaba municipios vecinos. |
| 21 | embedded | numbers | Baie-Comeau | Québec | no | Histórico: aglomeración de taxi. Desde 1977 los dos dígitos figuraban en la placa después del prefijo de taxi; desde 1979, formato T y seis dígitos. La expedición de placas T terminó el 10 de octubre de 2020, con canje hasta el 31 de marzo de 2021. La zona a menudo abarcaba municipios vecinos. |
| 22 | embedded | numbers | Beauharnois | Québec | no | Histórico: aglomeración de taxi. Desde 1977 los dos dígitos figuraban en la placa después del prefijo de taxi; desde 1979, formato T y seis dígitos. La expedición de placas T terminó el 10 de octubre de 2020, con canje hasta el 31 de marzo de 2021. La zona a menudo abarcaba municipios vecinos. |
| 23 | embedded | numbers | Beloeil | Québec | no | Histórico: aglomeración de taxi. Desde 1977 los dos dígitos figuraban en la placa después del prefijo de taxi; desde 1979, formato T y seis dígitos. La expedición de placas T terminó el 10 de octubre de 2020, con canje hasta el 31 de marzo de 2021. La zona a menudo abarcaba municipios vecinos. |
| 24 | embedded | numbers | Saint-Bruno-de-Montarville | Québec | no | Histórico: aglomeración de taxi. Desde 1977 los dos dígitos figuraban en la placa después del prefijo de taxi; desde 1979, formato T y seis dígitos. La expedición de placas T terminó el 10 de octubre de 2020, con canje hasta el 31 de marzo de 2021. La zona a menudo abarcaba municipios vecinos. |
| 25 | embedded | numbers | Québec (Charlesbourg) | Québec | no | Histórico: aglomeración de taxi. Desde 1977 los dos dígitos figuraban en la placa después del prefijo de taxi; desde 1979, formato T y seis dígitos. La expedición de placas T terminó el 10 de octubre de 2020, con canje hasta el 31 de marzo de 2021. La zona a menudo abarcaba municipios vecinos. |
| 26 | embedded | numbers | Châteauguay | Québec | no | Histórico: aglomeración de taxi. Desde 1977 los dos dígitos figuraban en la placa después del prefijo de taxi; desde 1979, formato T y seis dígitos. La expedición de placas T terminó el 10 de octubre de 2020, con canje hasta el 31 de marzo de 2021. La zona a menudo abarcaba municipios vecinos. |
| 27 | embedded | numbers | Saguenay (La Baie) | Québec | no | Histórico: aglomeración de taxi. Desde 1977 los dos dígitos figuraban en la placa después del prefijo de taxi; desde 1979, formato T y seis dígitos. La expedición de placas T terminó el 10 de octubre de 2020, con canje hasta el 31 de marzo de 2021. La zona a menudo abarcaba municipios vecinos. |
| 28 | embedded | numbers | Dolbeau-Mistassini | Québec | no | Histórico: aglomeración de taxi. Desde 1977 los dos dígitos figuraban en la placa después del prefijo de taxi; desde 1979, formato T y seis dígitos. La expedición de placas T terminó el 10 de octubre de 2020, con canje hasta el 31 de marzo de 2021. La zona a menudo abarcaba municipios vecinos. |
| 29 | embedded | numbers | Drummondville | Québec | no | Histórico: aglomeración de taxi. Desde 1977 los dos dígitos figuraban en la placa después del prefijo de taxi; desde 1979, formato T y seis dígitos. La expedición de placas T terminó el 10 de octubre de 2020, con canje hasta el 31 de marzo de 2021. La zona a menudo abarcaba municipios vecinos. |
| 30 | embedded | numbers | Québec (Beauport) | Québec | no | Histórico: aglomeración de taxi. Desde 1977 los dos dígitos figuraban en la placa después del prefijo de taxi; desde 1979, formato T y seis dígitos. La expedición de placas T terminó el 10 de octubre de 2020, con canje hasta el 31 de marzo de 2021. La zona a menudo abarcaba municipios vecinos. |
| 31 | embedded | numbers | Gaspé | Québec | no | Histórico: aglomeración de taxi. Desde 1977 los dos dígitos figuraban en la placa después del prefijo de taxi; desde 1979, formato T y seis dígitos. La expedición de placas T terminó el 10 de octubre de 2020, con canje hasta el 31 de marzo de 2021. La zona a menudo abarcaba municipios vecinos. |
| 32 | embedded | numbers | Repentigny (Repentigny) | Québec | no | Histórico: aglomeración de taxi. Desde 1977 los dos dígitos figuraban en la placa después del prefijo de taxi; desde 1979, formato T y seis dígitos. La expedición de placas T terminó el 10 de octubre de 2020, con canje hasta el 31 de marzo de 2021. La zona a menudo abarcaba municipios vecinos. |
| 33 | embedded | numbers | Granby | Québec | no | Histórico: aglomeración de taxi. Desde 1977 los dos dígitos figuraban en la placa después del prefijo de taxi; desde 1979, formato T y seis dígitos. La expedición de placas T terminó el 10 de octubre de 2020, con canje hasta el 31 de marzo de 2021. La zona a menudo abarcaba municipios vecinos. |
| 34 | embedded | numbers | Gatineau (Hull) | Québec | no | Histórico: aglomeración de taxi. Desde 1977 los dos dígitos figuraban en la placa después del prefijo de taxi; desde 1979, formato T y seis dígitos. La expedición de placas T terminó el 10 de octubre de 2020, con canje hasta el 31 de marzo de 2021. La zona a menudo abarcaba municipios vecinos. |
| 35 | embedded | numbers | Lévis (Centre-ville) | Québec | no | Histórico: aglomeración de taxi. Desde 1977 los dos dígitos figuraban en la placa después del prefijo de taxi; desde 1979, formato T y seis dígitos. La expedición de placas T terminó el 10 de octubre de 2020, con canje hasta el 31 de marzo de 2021. La zona a menudo abarcaba municipios vecinos. |
| 36 | embedded | numbers | Québec (Centre-ville) | Québec | no | Histórico: aglomeración de taxi. Desde 1977 los dos dígitos figuraban en la placa después del prefijo de taxi; desde 1979, formato T y seis dígitos. La expedición de placas T terminó el 10 de octubre de 2020, con canje hasta el 31 de marzo de 2021. La zona a menudo abarcaba municipios vecinos. |
| 37 | embedded | numbers | Rimouski | Québec | no | Histórico: aglomeración de taxi. Desde 1977 los dos dígitos figuraban en la placa después del prefijo de taxi; desde 1979, formato T y seis dígitos. La expedición de placas T terminó el 10 de octubre de 2020, con canje hasta el 31 de marzo de 2021. La zona a menudo abarcaba municipios vecinos. |
| 38 | embedded | numbers | Québec (Sainte-Foy–Sillery) | Québec | no | Histórico: aglomeración de taxi. Desde 1977 los dos dígitos figuraban en la placa después del prefijo de taxi; desde 1979, formato T y seis dígitos. La expedición de placas T terminó el 10 de octubre de 2020, con canje hasta el 31 de marzo de 2021. La zona a menudo abarcaba municipios vecinos. |
| 39 | embedded | numbers | Saint-Hyacinthe | Québec | no | Histórico: aglomeración de taxi. Desde 1977 los dos dígitos figuraban en la placa después del prefijo de taxi; desde 1979, formato T y seis dígitos. La expedición de placas T terminó el 10 de octubre de 2020, con canje hasta el 31 de marzo de 2021. La zona a menudo abarcaba municipios vecinos. |
| 40 | embedded | numbers | Trois-Rivières | Québec | no | Histórico: aglomeración de taxi. Desde 1977 los dos dígitos figuraban en la placa después del prefijo de taxi; desde 1979, formato T y seis dígitos. La expedición de placas T terminó el 10 de octubre de 2020, con canje hasta el 31 de marzo de 2021. La zona a menudo abarcaba municipios vecinos. |
| 41 | embedded | numbers | Saint-Jean-sur-Richelieu | Québec | no | Histórico: aglomeración de taxi. Desde 1977 los dos dígitos figuraban en la placa después del prefijo de taxi; desde 1979, formato T y seis dígitos. La expedición de placas T terminó el 10 de octubre de 2020, con canje hasta el 31 de marzo de 2021. La zona a menudo abarcaba municipios vecinos. |
| 42 | embedded | numbers | Shawinigan | Québec | no | Histórico: aglomeración de taxi. Desde 1977 los dos dígitos figuraban en la placa después del prefijo de taxi; desde 1979, formato T y seis dígitos. La expedición de placas T terminó el 10 de octubre de 2020, con canje hasta el 31 de marzo de 2021. La zona a menudo abarcaba municipios vecinos. |
| 43 | embedded | numbers | Sherbrooke | Québec | no | Histórico: aglomeración de taxi. Desde 1977 los dos dígitos figuraban en la placa después del prefijo de taxi; desde 1979, formato T y seis dígitos. La expedición de placas T terminó el 10 de octubre de 2020, con canje hasta el 31 de marzo de 2021. La zona a menudo abarcaba municipios vecinos. |
| 44 | embedded | numbers | Salaberry-de-Valleyfield | Québec | no | Histórico: aglomeración de taxi. Desde 1977 los dos dígitos figuraban en la placa después del prefijo de taxi; desde 1979, formato T y seis dígitos. La expedición de placas T terminó el 10 de octubre de 2020, con canje hasta el 31 de marzo de 2021. La zona a menudo abarcaba municipios vecinos. |
| 45 | embedded | numbers | Amos | Québec | no | Histórico: aglomeración de taxi. Desde 1977 los dos dígitos figuraban en la placa después del prefijo de taxi; desde 1979, formato T y seis dígitos. La expedición de placas T terminó el 10 de octubre de 2020, con canje hasta el 31 de marzo de 2021. La zona a menudo abarcaba municipios vecinos. |
| 46 | embedded | numbers | Chibougamau | Québec | no | Histórico: aglomeración de taxi. Desde 1977 los dos dígitos figuraban en la placa después del prefijo de taxi; desde 1979, formato T y seis dígitos. La expedición de placas T terminó el 10 de octubre de 2020, con canje hasta el 31 de marzo de 2021. La zona a menudo abarcaba municipios vecinos. |
| 47 | embedded | numbers | Matagami | Québec | no | Histórico: aglomeración de taxi. Desde 1977 los dos dígitos figuraban en la placa después del prefijo de taxi; desde 1979, formato T y seis dígitos. La expedición de placas T terminó el 10 de octubre de 2020, con canje hasta el 31 de marzo de 2021. La zona a menudo abarcaba municipios vecinos. |
| 48 | embedded | numbers | Rouyn-Noranda (Centre-ville) | Québec | no | Histórico: aglomeración de taxi. Desde 1977 los dos dígitos figuraban en la placa después del prefijo de taxi; desde 1979, formato T y seis dígitos. La expedición de placas T terminó el 10 de octubre de 2020, con canje hasta el 31 de marzo de 2021. La zona a menudo abarcaba municipios vecinos. |
| 49 | embedded | numbers | Val-d'Or | Québec | no | Histórico: aglomeración de taxi. Desde 1977 los dos dígitos figuraban en la placa después del prefijo de taxi; desde 1979, formato T y seis dígitos. La expedición de placas T terminó el 10 de octubre de 2020, con canje hasta el 31 de marzo de 2021. La zona a menudo abarcaba municipios vecinos. |
| 50 | embedded | numbers | La Tuque | Québec | no | Histórico: aglomeración de taxi. Desde 1977 los dos dígitos figuraban en la placa después del prefijo de taxi; desde 1979, formato T y seis dígitos. La expedición de placas T terminó el 10 de octubre de 2020, con canje hasta el 31 de marzo de 2021. La zona a menudo abarcaba municipios vecinos. |
| 51 | embedded | numbers | Saguenay (Jonquière) | Québec | no | Histórico: aglomeración de taxi. Desde 1977 los dos dígitos figuraban en la placa después del prefijo de taxi; desde 1979, formato T y seis dígitos. La expedición de placas T terminó el 10 de octubre de 2020, con canje hasta el 31 de marzo de 2021. La zona a menudo abarcaba municipios vecinos. |
| 52 | embedded | numbers | Saguenay (Chicoutimi) | Québec | no | Histórico: aglomeración de taxi. Desde 1977 los dos dígitos figuraban en la placa después del prefijo de taxi; desde 1979, formato T y seis dígitos. La expedición de placas T terminó el 10 de octubre de 2020, con canje hasta el 31 de marzo de 2021. La zona a menudo abarcaba municipios vecinos. |
| 53 | embedded | numbers | Sept-Îles | Québec | no | Histórico: aglomeración de taxi. Desde 1977 los dos dígitos figuraban en la placa después del prefijo de taxi; desde 1979, formato T y seis dígitos. La expedición de placas T terminó el 10 de octubre de 2020, con canje hasta el 31 de marzo de 2021. La zona a menudo abarcaba municipios vecinos. |
| 54 | embedded | numbers | Sainte-Thérèse | Québec | no | Histórico: aglomeración de taxi. Desde 1977 los dos dígitos figuraban en la placa después del prefijo de taxi; desde 1979, formato T y seis dígitos. La expedición de placas T terminó el 10 de octubre de 2020, con canje hasta el 31 de marzo de 2021. La zona a menudo abarcaba municipios vecinos. |
| 55 | embedded | numbers | Gatineau (Gatineau) | Québec | no | Histórico: aglomeración de taxi. Desde 1977 los dos dígitos figuraban en la placa después del prefijo de taxi; desde 1979, formato T y seis dígitos. La expedición de placas T terminó el 10 de octubre de 2020, con canje hasta el 31 de marzo de 2021. La zona a menudo abarcaba municipios vecinos. |
| 56 | embedded | numbers | Repentigny (Le Gardeur) | Québec | no | Histórico: aglomeración de taxi. Desde 1977 los dos dígitos figuraban en la placa después del prefijo de taxi; desde 1979, formato T y seis dígitos. La expedición de placas T terminó el 10 de octubre de 2020, con canje hasta el 31 de marzo de 2021. La zona a menudo abarcaba municipios vecinos. |
| 57 | embedded | numbers | Vaudreuil-Dorion | Québec | no | Histórico: aglomeración de taxi. Desde 1977 los dos dígitos figuraban en la placa después del prefijo de taxi; desde 1979, formato T y seis dígitos. La expedición de placas T terminó el 10 de octubre de 2020, con canje hasta el 31 de marzo de 2021. La zona a menudo abarcaba municipios vecinos. |
| A | prefix | letters | Whitehorse | Yukon | no | Histórico 1976–1981: la primera letra indicaba Whitehorse como lugar de expedición. 1976–1977 formato A 123, 1978–1981 formato AB-12. Sin letras de localidad a partir de 1982. |
| B | prefix | letters | Whitehorse | Yukon | no | Histórico 1976–1981: la primera letra indicaba Whitehorse como lugar de expedición. 1976–1977 formato A 123, 1978–1981 formato AB-12. Sin letras de localidad a partir de 1982. |
| C | prefix | letters | Whitehorse | Yukon | no | Histórico 1976–1981: la primera letra indicaba Whitehorse como lugar de expedición. 1976–1977 formato A 123, 1978–1981 formato AB-12. Sin letras de localidad a partir de 1982. |
| E | prefix | letters | Whitehorse | Yukon | no | Histórico 1976–1981: la primera letra indicaba Whitehorse como lugar de expedición. 1976–1977 formato A 123, 1978–1981 formato AB-12. Sin letras de localidad a partir de 1982. |
| J | prefix | letters | Whitehorse | Yukon | no | Histórico 1976–1981: la primera letra indicaba Whitehorse como lugar de expedición. 1976–1977 formato A 123, 1978–1981 formato AB-12. Sin letras de localidad a partir de 1982. |
| K | prefix | letters | Whitehorse | Yukon | no | Histórico 1976–1981: la primera letra indicaba Whitehorse como lugar de expedición. 1976–1977 formato A 123, 1978–1981 formato AB-12. Sin letras de localidad a partir de 1982. |
| L | prefix | letters | Whitehorse | Yukon | no | Histórico 1976–1981: la primera letra indicaba Whitehorse como lugar de expedición. 1976–1977 formato A 123, 1978–1981 formato AB-12. Sin letras de localidad a partir de 1982. |
| N | prefix | letters | Whitehorse | Yukon | no | Histórico 1976–1981: la primera letra indicaba Whitehorse como lugar de expedición. 1976–1977 formato A 123, 1978–1981 formato AB-12. Sin letras de localidad a partir de 1982. |
| P | prefix | letters | Whitehorse | Yukon | no | Histórico 1976–1981: la primera letra indicaba Whitehorse como lugar de expedición. 1976–1977 formato A 123, 1978–1981 formato AB-12. Sin letras de localidad a partir de 1982. |
| T | prefix | letters | Whitehorse | Yukon | no | Histórico 1976–1981: la primera letra indicaba Whitehorse como lugar de expedición. 1976–1977 formato A 123, 1978–1981 formato AB-12. Sin letras de localidad a partir de 1982. |
| X | prefix | letters | Whitehorse | Yukon | no | Histórico 1976–1981: la primera letra indicaba Whitehorse como lugar de expedición. 1976–1977 formato A 123, 1978–1981 formato AB-12. Sin letras de localidad a partir de 1982. Wikipedia no menciona X; allaboutlicenseplates y platesyukon recogen X para Whitehorse. |
| D | prefix | letters | Dawson | Yukon | no | Histórico 1976–1981: la primera letra indicaba el lugar de expedición. 1976–1977 formato A 123, 1978–1981 formato AB-12. Sin letras de localidad a partir de 1982. |
| F | prefix | letters | Faro | Yukon | no | Histórico 1976–1981: la primera letra indicaba el lugar de expedición. 1976–1977 formato A 123, 1978–1981 formato AB-12. Sin letras de localidad a partir de 1982. |
| H | prefix | letters | Haines Junction | Yukon | no | Histórico 1976–1981: la primera letra indicaba el lugar de expedición. 1976–1977 formato A 123, 1978–1981 formato AB-12. Sin letras de localidad a partir de 1982. |
| M | prefix | letters | Mayo | Yukon | no | Histórico 1976–1981: la primera letra indicaba el lugar de expedición. 1976–1977 formato A 123, 1978–1981 formato AB-12. Sin letras de localidad a partir de 1982. |
| W | prefix | letters | Watson Lake | Yukon | no | Histórico 1976–1981: la primera letra indicaba el lugar de expedición. 1976–1977 formato A 123, 1978–1981 formato AB-12. Sin letras de localidad a partir de 1982. |
| A | prefix | letters | Isla de Vancouver | Columbia Británica | no | Histórico 1941–1947: prefijo de desbordamiento tras agotarse la serie puramente numérica. Victoria y Vancouver Island. Para 1940, el significado geográfico de A no está confirmado. |
| B | prefix | letters | Vancouver | Columbia Británica | no | Histórico 1941–1947: prefijo de desbordamiento para Vancouver tras agotarse la serie numérica. Para 1940, el significado geográfico de B no está confirmado. |
| F | prefix | letters | New Westminster | Columbia Británica | no | Histórico 1941–1947: prefijo de desbordamiento para New Westminster. En 1948 F se utilizó para tractores agrícolas y dejó de usarse como prefijo regional de turismos. |
| H | prefix | letters | Lower Mainland excepto Vancouver y New Westminster | Columbia Británica | no | Histórico 1946–1947: prefijo de desbordamiento para las oficinas del Mainland, excepto Vancouver (B) y New Westminster (F). |
| A | prefix | letters | Victoria | Columbia Británica | no | Histórico 1948: prefijo de Victoria (A1–A3000) según la lista de asignación de la Motor Vehicle Branch. Para 1948, allaboutlicenseplates asocia A a Vancouver Island en general. |
| J | prefix | letters | Vancouver | Columbia Británica | no | Histórico 1948: prefijo de Vancouver (J1–J9999) según la lista de asignación. |
| W | prefix | letters | New Westminster | Columbia Británica | no | Histórico 1948: prefijo de New Westminster (W1–W2500) según la lista de asignación. |
| A | prefix | letters | Vancouver | Columbia Británica | no | Histórico 1952–1954: prefijo alfabético de la serie Totem, asignado exclusivamente a Vancouver. Las placas siguieron utilizándose en 1953 y 1954 con lengüetas de validación. |
| E | prefix | letters | Vancouver | Columbia Británica | no | Histórico 1952–1954: prefijo alfabético de la serie Totem, asignado exclusivamente a Vancouver. Las placas siguieron utilizándose en 1953 y 1954 con lengüetas de validación. |
| H | prefix | letters | Vancouver | Columbia Británica | no | Histórico 1952–1954: prefijo alfabético de la serie Totem, asignado exclusivamente a Vancouver. Las placas siguieron utilizándose en 1953 y 1954 con lengüetas de validación. |
| J | prefix | letters | Vancouver | Columbia Británica | no | Histórico 1952–1954: prefijo alfabético de la serie Totem, asignado exclusivamente a Vancouver. Las placas siguieron utilizándose en 1953 y 1954 con lengüetas de validación. |
| K | prefix | letters | Vancouver | Columbia Británica | no | Histórico 1952–1954: prefijo alfabético de la serie Totem, asignado exclusivamente a Vancouver. Las placas siguieron utilizándose en 1953 y 1954 con lengüetas de validación. |
| P | prefix | letters | Vancouver | Columbia Británica | no | Histórico 1952–1954: prefijo alfabético de la serie Totem, asignado exclusivamente a Vancouver. Las placas siguieron utilizándose en 1953 y 1954 con lengüetas de validación. |
| R | prefix | letters | Vancouver | Columbia Británica | no | Histórico 1952–1954: prefijo alfabético de la serie Totem, asignado exclusivamente a Vancouver. Las placas siguieron utilizándose en 1953 y 1954 con lengüetas de validación. |
| S | prefix | letters | Vancouver | Columbia Británica | no | Histórico 1952–1954: prefijo alfabético de la serie Totem, asignado exclusivamente a Vancouver. Las placas siguieron utilizándose en 1953 y 1954 con lengüetas de validación. |
| A | embedded | letters | New Westminster | Columbia Británica | no | Histórico 1952–1954: letra como segundo carácter, formato 1A-1 a 9A-999, oficina de New Westminster. |
| E | embedded | letters | New Westminster | Columbia Británica | no | Histórico 1952–1954: letra como segundo carácter, oficina de New Westminster. |
| J | embedded | letters | Chilliwack | Columbia Británica | no | Histórico 1952–1954: letra como segundo carácter, oficina de Chilliwack (1J–6J). |
| K | embedded | letters | Kamloops | Columbia Británica | no | Histórico 1952–1954: letra como segundo carácter, oficina de Kamloops (1K–4K-500). |
| P | embedded | letters | Abbotsford | Columbia Británica | no | Histórico 1952–1954: letra como segundo carácter, oficina de Abbotsford. |
| R | embedded | letters | Mission | Columbia Británica | no | Histórico 1952–1954: letra como segundo carácter, oficina de Mission. |
| T | embedded | letters | Trail | Columbia Británica | no | Histórico 1952–1954: letra como segundo carácter, oficina de Trail. |
| A | prefix | letters | Isla de Vancouver | Columbia Británica | no | Histórico 1970–1972: primera letra. Principalmente Vancouver Island; algunos bloques fueron a Alert Bay y Bella Coola. |
| B | prefix | letters | Isla de Vancouver | Columbia Británica | no | Histórico 1970–1972: primera letra. Principalmente Vancouver Island; el bloque BKA fue a Cranbrook. |
| C | prefix | letters | Centro y norte de Columbia Británica | Columbia Británica | no | Histórico 1970–1972: primera letra para el centro y el norte de British Columbia, incluido Kamloops. |
| D | prefix | letters | Lower Mainland | Columbia Británica | no | Histórico 1970–1972: primera letra para el Lower Mainland. |
| E | prefix | letters | Lower Mainland | Columbia Británica | no | Histórico 1970–1972: primera letra para el Lower Mainland. |
| F | prefix | letters | Lower Mainland | Columbia Británica | no | Histórico 1970–1972: primera letra para el Lower Mainland. |
| G | prefix | letters | Lower Mainland | Columbia Británica | no | Histórico 1970–1972: primera letra para el Lower Mainland. |
| H | prefix | letters | Lower Mainland | Columbia Británica | no | Histórico 1970–1972: primera letra para el Lower Mainland. |
| J | prefix | letters | Lower Mainland | Columbia Británica | no | Histórico 1970–1972: primera letra principalmente para el Lower Mainland. Los bloques J posteriores se distribuyeron desde New Westminster o a escala provincial. |
| K | prefix | letters | Okanagan y Kootenays | Columbia Británica | no | Histórico 1970–1972: primera letra para Okanagan y los Kootenays. Como excepción, Cranbrook recibió el bloque BKA. |
| J | prefix | letters | Sur de Alberta | Alberta | no | Histórico 1965: primera letra de la serie JA–JZ para el sur de Alberta. Una noticia de Canadian Press de 1965 confirma J para el sur de Alberta. No está documentado si J tuvo el mismo significado en 1968 y 1971. |
| K | prefix | letters | Calgary | Alberta | no | Histórico 1965: primera letra de la serie KA–KZ para Calgary. Una noticia de Canadian Press de 1965 confirma K para Calgary. No está documentado si K tuvo el mismo significado en 1968 y 1971. |
| L | prefix | letters | Edmonton | Alberta | no | Histórico 1965: primera letra de la serie LA–LZ para Edmonton. Una noticia de Canadian Press de 1965 confirma L para Edmonton. No está documentado si L tuvo el mismo significado en 1968 y 1971. |
