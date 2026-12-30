# India (IN)

- Continente: Asia
- Registros: 1.789 (1.349 activos, 440 inactivos)
- Datos: [`IN.json`](../../data/countries/IN.json)
- Notas: [`IN.md`](../../notes/IN.md)
- Fuentes: [`IN.md`](../../sources/IN.md)

## Información adicional

# India (IN)

## Sistema actual
Desde el 1 de julio de 1989: dos letras para el estado o territorio de la Unión, luego el número de la Regional Transport Office, letras de serie y un número de cuatro dígitos. Ejemplo en la placa: `MH 12 AB 1234`. Delhi escribe el número de oficina sin cero inicial (`DL 1`). Andhra Pradesh asigna `AP 39` en todo el estado desde 2019 y, además, `AP 40` desde 2023.

`code` es la cadena de caracteres que figura en la placa, con un espacio entre las letras y el número de oficina. En los códigos de estado, `parent_region` es «India»; en los códigos de oficina, es el estado o el territorio de la Unión.

## Conjunto de datos
- Códigos de dos letras actuales y anteriores de los estados y territorios de la Unión.
- Códigos RTO de la lista de Wikipedia en inglés, cotejados con trafficchallan y vehiclesdb.
- Códigos retirados, entre otros: códigos de distrito de Andhra Pradesh hasta 2019, oficinas `TS` hasta marzo de 2024, oficinas `OR` hasta 2012, oficinas `UA` hasta 2007, `DN 09`, `JK 07` y `JK 10`, `GA 01`/`GA 02`, `TN 27`, series suprimidas de Bengala Occidental, `UP 01` a `UP 10`.
- Códigos históricos de dos letras anteriores a 1989. Códigos históricos de tres letras solo para Rajasthan y Kerala, en la medida en que Wikipedia los enumera completos.

## No registrado
Serie Bharat (`BH`), serie Vintage (`VA`), ejército, diplomáticos, policía, gobernador y series exclusivas del gobierno o del transporte estatal (`CG 01`–`CG 03`, `MP 01`–`MP 03`, `ML 01`/`ML 02`, `AS 20`/`AS 30`, `KL 15`/`KL 90`/`KL 99`, `NL 09`/`NL 10`, `AP 18`). También omitidos: `HR 70` (números VIP y especiales), `HR 99` (números provisionales), `PB 01` (vehículos de alquiler y taxis), `KA 09` (solo vehículos comerciales), `GJ 28`/`GJ 29` no asignados, `TG 14` reservado.

## Lagunas
- La lista de distritos RTO de Wikipedia en inglés no incluye Andamán y Nicobar. `AN 01` y `AN 02` proceden de Wikipedia en hindi y de directorios, respectivamente.
- `DL 14`, `AS 28` y `ML 11` faltan en la lista de Wikipedia en inglés y se han incluido a partir de fuentes secundarias.
- Solo en vehiclesdb con «status not known», no adoptados: entre otros, `AR 18`, `AR 21`, `AR 23`–`AR 26`, `AS 35`–`AS 37`, `ML 03` y otros códigos de Manipur.
- Madhya Pradesh: Wikipedia no enumera `MP 23`–`MP 27`, `MP 29` ni `MP 55`–`MP 59`.
- Se incluyen los subcódigos de Himachal de la forma `HP 08AA`, porque Wikipedia los recoge como códigos de oficina independientes.
- Faltan los códigos de distrito completos de tres letras anteriores a 1989, salvo para Rajasthan y Kerala.
- Cuando se cambió de `OR` a `OD` el 1 de septiembre de 2012, Odisha tenía 31 regiones RTO. Las oficinas con los números 32 a 35 se crearon más tarde; `OR 32` a `OR 35` solo figuran en listas no oficiales y nunca se asignaron, por lo que no se registran.
- Jammu y Cachemira, Ladakh y Arunachal Pradesh están en disputa; la observación figura en `notes`.

## Fuentes

# Fuentes IN

- https://en.wikipedia.org/wiki/Vehicle_registration_plates_of_India
- https://en.wikipedia.org/wiki/List_of_Regional_Transport_Office_districts_in_India
- https://en.wikipedia.org/wiki/List_of_Regional_Transport_Office_districts_in_Kerala
- https://hi.wikipedia.org/wiki/भारत_में_क्षेत्रीय_परिवहन_कार्यालय_जिलों_की_सूची
- https://trafficchallan.com/rto-codes/
- https://trafficchallan.com/api/rto-codes.json
- https://trafficchallan.com/rto-codes/maharashtra/
- https://trafficchallan.com/rto-codes/assam/
- https://trafficchallan.com/rto-codes/meghalaya/
- https://vehiclesdb.com/rto-code
- https://transport.maharashtra.gov.in/1203/Organization-Structure
- https://www.coverfox.com/rto/andaman-and-nicobar-islands/
- http://rtoaifmvd.in/andaman.php
- https://rcmitra.com/rto/telangana
- https://parivahansewa-in.com/number-plates/ts-number-plate/
- https://rcmitra.com/rto/odisha
- https://parivahansewa-in.com/rto/od-33-which-district/
- https://study.odiaportal.in/2016/04/Odisha-RTO-Vehicle-Registration-Number-Codes.html
- https://www.policybazaar.com/rto/uttarakhand/dehradun/
- https://parivahansewa-in.com/rto/rto-office-dehradun/
- https://dailypioneer.com/dehradun/paperless-office-idea-alien-to-doon-rto
- https://timesofindia.indiatimes.com/city/bhubaneswar/new-number-plates-in-odisha-from-today/articleshow/16099553.cms
- https://www.newindianexpress.com/states/odisha/2012/Sep/01/vehicle-registration-number-od-to-replace-or-from-today-402096.html
- https://sambadenglish.com/second-rto-office-inaugurated-city/
- https://www.telegraphindia.com/odisha/transport-office-to-get-new-address-second-rto-to-be-inaugurated-on-jan-17/cid/225186

## Códigos de matrícula

| Código | Posición | Tipo | Región | Región superior | Activo | Notas |
| --- | --- | --- | --- | --- | --- | --- |
| AA | prefix | letters | Andhra Pradesh | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| AB | prefix | letters | Andhra Pradesh | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| AD | prefix | letters | Estado de Andhra | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| AI | prefix | letters | Andhra Pradesh | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| AJ | prefix | letters | Estado de Ajmer | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| AN | prefix | letters | Islas Andamán y Nicobar | India | sí | Código del territorio de la Unión desde el 1 de julio de 1989. |
| AP | prefix | letters | Andhra Pradesh | India | sí | Código de estado desde el 1 de julio de 1989. |
| AR | prefix | letters | Arunachal Pradesh | India | sí | Código de estado desde el 1 de julio de 1989. Arunachal Pradesh está administrado por la India; China reclama el territorio. |
| AS | prefix | letters | Assam | India | sí | Código de estado desde el 1 de julio de 1989. |
| AT | prefix | letters | Andhra Pradesh | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| BE | prefix | letters | Bihar | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| BH | prefix | letters | Bihar | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| BI | prefix | letters | Bihar | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| BL | prefix | letters | Maharashtra | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. Ciudad de Bombay; excepción a la regla de la letra inicial uniforme. |
| BM | prefix | letters | Provincia de Bombay / Estado de Bombay | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. Ciudad de Bombay. |
| BP | prefix | letters | Bihar | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| BR | prefix | letters | Bihar | India | sí | Código de estado desde el 1 de julio de 1989. |
| BY | prefix | letters | Provincia de Bombay / Estado de Bombay | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. Resto del estado, excepto la ciudad de Bombay. |
| CA | prefix | letters | Karnataka | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| CG | prefix | letters | Chhattisgarh | India | sí | Código de estado desde 2000, tras la división de Madhya Pradesh. |
| CG | prefix | letters | Estado de Coorg | India | no | Código provincial histórico anterior a 1989 para Coorg. Desde 2000, CG es el código de Chhattisgarh. |
| CH | prefix | letters | Chandigarh | India | sí | Código del territorio de la Unión desde el 1 de julio de 1989. |
| CK | prefix | letters | Karnataka | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| CM | prefix | letters | Karnataka | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| CN | prefix | letters | Karnataka | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| CP | prefix | letters | Provincias Centrales | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. Más tarde siguió utilizándose también en Madhya Pradesh. |
| CR | prefix | letters | Karnataka | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| CT | prefix | letters | Karnataka | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| DA | prefix | letters | Delhi | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| DB | prefix | letters | Delhi | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| DD | prefix | letters | Dadra y Nagar Haveli y Damán y Diu | India | sí | Desde el 26 de enero de 2020, código del territorio de la Unión unificado; antes Damán y Diu. |
| DD | prefix | letters | Delhi | India | no | Retirado. |
| DE | prefix | letters | Delhi | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| DH | prefix | letters | Delhi | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| DI | prefix | letters | Delhi | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| DL | prefix | letters | Delhi | India | sí | Código del National Capital Territory desde el 1 de julio de 1989. El número de oficina se escribe sin cero inicial. |
| DM | prefix | letters | Damán y Diu | India | no | Retirado. |
| DN | prefix | letters | Dadra y Nagar Haveli | India | no | Histórico, del 1 de julio de 1989 al 25 de enero de 2020; sustituido por DD tras la unificación. |
| DN | prefix | letters | Delhi | India | no | Retirado. |
| GA | prefix | letters | Goa | India | sí | Código de estado desde el 1 de julio de 1989. |
| GA | prefix | letters | Gujarat | India | no | Código histórico de Gujarat anterior a 1989. Hoy GA es el código de Goa. |
| GB | prefix | letters | Gujarat | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| GC | prefix | letters | Gujarat | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| GD | prefix | letters | Goa, Damán y Diu | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| GJ | prefix | letters | Gujarat | India | sí | Código de estado desde el 1 de julio de 1989. |
| GR | prefix | letters | Gujarat | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| HD | prefix | letters | Estado de Hyderabad | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| HN | prefix | letters | Haryana | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| HP | prefix | letters | Himachal Pradesh | India | sí | Código de estado desde el 1 de julio de 1989. |
| HR | prefix | letters | Haryana | India | sí | Código de estado desde el 1 de julio de 1989. |
| HT | prefix | letters | Estado de Hyderabad | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| HY | prefix | letters | Estado de Hyderabad | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| JH | prefix | letters | Jharkhand | India | sí | Código de estado desde 2001. |
| JK | prefix | letters | Jammu y Cachemira | India | sí | Jammu y Cachemira está administrado por la India como territorio de la Unión; Pakistán y China reclaman partes del territorio. |
| KA | prefix | letters | Karnataka | India | sí | Código de estado desde el 1 de julio de 1989. |
| KB | prefix | letters | Kerala | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| KBE | prefix | letters | Ernakulam | Kerala | no | Código histórico de tres letras de Kerala anterior a 1989; la tercera letra designaba el distrito. |
| KBF | prefix | letters | Ernakulam | Kerala | no | Código histórico de tres letras de Kerala anterior a 1989; la tercera letra designaba el distrito. |
| KBR | prefix | letters | Thrissur | Kerala | no | Código histórico de tres letras de Kerala anterior a 1989; la tercera letra designaba el distrito. |
| KBT | prefix | letters | Thiruvananthapuram | Kerala | no | Código histórico de tres letras de Kerala anterior a 1989; la tercera letra designaba el distrito. |
| KBV | prefix | letters | Thiruvananthapuram | Kerala | no | Código histórico de tres letras de Kerala anterior a 1989; la tercera letra designaba el distrito. |
| KC | prefix | letters | Kerala | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| KCE | prefix | letters | Ernakulam | Kerala | no | Código histórico de tres letras de Kerala anterior a 1989; la tercera letra designaba el distrito. |
| KCF | prefix | letters | Ernakulam | Kerala | no | Código histórico de tres letras de Kerala anterior a 1989; la tercera letra designaba el distrito. |
| KCT | prefix | letters | Thiruvananthapuram | Kerala | no | Código histórico de tres letras de Kerala anterior a 1989; la tercera letra designaba el distrito. |
| KCV | prefix | letters | Thiruvananthapuram | Kerala | no | Código histórico de tres letras de Kerala anterior a 1989; la tercera letra designaba el distrito. |
| KD | prefix | letters | Kerala | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| KDE | prefix | letters | Ernakulam | Kerala | no | Código histórico de tres letras de Kerala anterior a 1989; la tercera letra designaba el distrito. |
| KE | prefix | letters | Kerala | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| KED | prefix | letters | Kozhikode | Kerala | no | Código histórico de tres letras de Kerala anterior a 1989; la tercera letra designaba el distrito. |
| KEE | prefix | letters | Ernakulam | Kerala | no | Código histórico de tres letras de Kerala anterior a 1989; la tercera letra designaba el distrito. |
| KEF | prefix | letters | Ernakulam | Kerala | no | Código histórico de tres letras de Kerala anterior a 1989; la tercera letra designaba el distrito. |
| KEH | prefix | letters | Thrissur | Kerala | no | Código histórico de tres letras de Kerala anterior a 1989; la tercera letra designaba el distrito. |
| KEK | prefix | letters | Kottayam | Kerala | no | Código histórico de tres letras de Kerala anterior a 1989; la tercera letra designaba el distrito. |
| KEO | prefix | letters | Kottayam | Kerala | no | Código histórico de tres letras de Kerala anterior a 1989; la tercera letra designaba el distrito. |
| KEQ | prefix | letters | Kollam | Kerala | no | Código histórico de tres letras de Kerala anterior a 1989; la tercera letra designaba el distrito. |
| KER | prefix | letters | Thrissur | Kerala | no | Código histórico de tres letras de Kerala anterior a 1989; la tercera letra designaba el distrito. |
| KET | prefix | letters | Thiruvananthapuram | Kerala | no | Código histórico de tres letras de Kerala anterior a 1989; la tercera letra designaba el distrito. |
| KEV | prefix | letters | Thiruvananthapuram | Kerala | no | Código histórico de tres letras de Kerala anterior a 1989; la tercera letra designaba el distrito. |
| KEZ | prefix | letters | Kozhikode | Kerala | no | Código histórico de tres letras de Kerala anterior a 1989; la tercera letra designaba el distrito. |
| KH | prefix | letters | Estado de Kutch | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| KL | prefix | letters | Kerala | India | sí | Código de estado desde el 1 de julio de 1989. |
| KLA | prefix | letters | Alappuzha | Kerala | no | Código histórico de tres letras de Kerala anterior a 1989; la tercera letra designaba el distrito. |
| KLB | prefix | letters | Pathanamthitta | Kerala | no | Código histórico de tres letras de Kerala anterior a 1989; la tercera letra designaba el distrito. |
| KLC | prefix | letters | Kannur | Kerala | no | Código histórico de tres letras de Kerala anterior a 1989; la tercera letra designaba el distrito. |
| KLD | prefix | letters | Kozhikode | Kerala | no | Código histórico de tres letras de Kerala anterior a 1989; la tercera letra designaba el distrito. |
| KLE | prefix | letters | Ernakulam | Kerala | no | Código histórico de tres letras de Kerala anterior a 1989; la tercera letra designaba el distrito. |
| KLF | prefix | letters | Ernakulam | Kerala | no | Código histórico de tres letras de Kerala anterior a 1989; la tercera letra designaba el distrito. |
| KLG | prefix | letters | Palakkad | Kerala | no | Código histórico de tres letras de Kerala anterior a 1989; la tercera letra designaba el distrito. |
| KLH | prefix | letters | Thrissur | Kerala | no | Código histórico de tres letras de Kerala anterior a 1989; la tercera letra designaba el distrito. |
| KLI | prefix | letters | Idukki | Kerala | no | Código histórico de tres letras de Kerala anterior a 1989; la tercera letra designaba el distrito. |
| KLK | prefix | letters | Kottayam | Kerala | no | Código histórico de tres letras de Kerala anterior a 1989; la tercera letra designaba el distrito. |
| KLL | prefix | letters | Malappuram | Kerala | no | Código histórico de tres letras de Kerala anterior a 1989; la tercera letra designaba el distrito. |
| KLM | prefix | letters | Malappuram | Kerala | no | Código histórico de tres letras de Kerala anterior a 1989; la tercera letra designaba el distrito. |
| KLN | prefix | letters | Kannur | Kerala | no | Código histórico de tres letras de Kerala anterior a 1989; la tercera letra designaba el distrito. |
| KLO | prefix | letters | Kottayam | Kerala | no | Código histórico de tres letras de Kerala anterior a 1989; la tercera letra designaba el distrito. |
| KLP | prefix | letters | Palakkad | Kerala | no | Código histórico de tres letras de Kerala anterior a 1989; la tercera letra designaba el distrito. |
| KLQ | prefix | letters | Kollam | Kerala | no | Código histórico de tres letras de Kerala anterior a 1989; la tercera letra designaba el distrito. |
| KLR | prefix | letters | Thrissur | Kerala | no | Código histórico de tres letras de Kerala anterior a 1989; la tercera letra designaba el distrito. |
| KLS | prefix | letters | Kasaragod | Kerala | no | Código histórico de tres letras de Kerala anterior a 1989; la tercera letra designaba el distrito. |
| KLT | prefix | letters | Thiruvananthapuram | Kerala | no | Código histórico de tres letras de Kerala anterior a 1989; la tercera letra designaba el distrito. |
| KLU | prefix | letters | Kollam | Kerala | no | Código histórico de tres letras de Kerala anterior a 1989; la tercera letra designaba el distrito. |
| KLV | prefix | letters | Thiruvananthapuram | Kerala | no | Código histórico de tres letras de Kerala anterior a 1989; la tercera letra designaba el distrito. |
| KLW | prefix | letters | Wayanad | Kerala | no | Código histórico de tres letras de Kerala anterior a 1989; la tercera letra designaba el distrito. |
| KLY | prefix | letters | Alappuzha | Kerala | no | Código histórico de tres letras de Kerala anterior a 1989; la tercera letra designaba el distrito. |
| KLZ | prefix | letters | Kozhikode | Kerala | no | Código histórico de tres letras de Kerala anterior a 1989; la tercera letra designaba el distrito. |
| KR | prefix | letters | Kerala | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| KRA | prefix | letters | Alappuzha | Kerala | no | Código histórico de tres letras de Kerala anterior a 1989; la tercera letra designaba el distrito. |
| KRB | prefix | letters | Pathanamthitta | Kerala | no | Código histórico de tres letras de Kerala anterior a 1989; la tercera letra designaba el distrito. |
| KRC | prefix | letters | Kannur | Kerala | no | Código histórico de tres letras de Kerala anterior a 1989; la tercera letra designaba el distrito. |
| KRD | prefix | letters | Kozhikode | Kerala | no | Código histórico de tres letras de Kerala anterior a 1989; la tercera letra designaba el distrito. |
| KRE | prefix | letters | Ernakulam | Kerala | no | Código histórico de tres letras de Kerala anterior a 1989; la tercera letra designaba el distrito. |
| KRF | prefix | letters | Ernakulam | Kerala | no | Código histórico de tres letras de Kerala anterior a 1989; la tercera letra designaba el distrito. |
| KRG | prefix | letters | Palakkad | Kerala | no | Código histórico de tres letras de Kerala anterior a 1989; la tercera letra designaba el distrito. |
| KRH | prefix | letters | Thrissur | Kerala | no | Código histórico de tres letras de Kerala anterior a 1989; la tercera letra designaba el distrito. |
| KRK | prefix | letters | Kottayam | Kerala | no | Código histórico de tres letras de Kerala anterior a 1989; la tercera letra designaba el distrito. |
| KRM | prefix | letters | Malappuram | Kerala | no | Código histórico de tres letras de Kerala anterior a 1989; la tercera letra designaba el distrito. |
| KRN | prefix | letters | Kannur | Kerala | no | Código histórico de tres letras de Kerala anterior a 1989; la tercera letra designaba el distrito. |
| KRO | prefix | letters | Kottayam | Kerala | no | Código histórico de tres letras de Kerala anterior a 1989; la tercera letra designaba el distrito. |
| KRP | prefix | letters | Palakkad | Kerala | no | Código histórico de tres letras de Kerala anterior a 1989; la tercera letra designaba el distrito. |
| KRQ | prefix | letters | Kollam | Kerala | no | Código histórico de tres letras de Kerala anterior a 1989; la tercera letra designaba el distrito. |
| KRR | prefix | letters | Thrissur | Kerala | no | Código histórico de tres letras de Kerala anterior a 1989; la tercera letra designaba el distrito. |
| KRT | prefix | letters | Thiruvananthapuram | Kerala | no | Código histórico de tres letras de Kerala anterior a 1989; la tercera letra designaba el distrito. |
| KRU | prefix | letters | Kollam | Kerala | no | Código histórico de tres letras de Kerala anterior a 1989; la tercera letra designaba el distrito. |
| KRV | prefix | letters | Thiruvananthapuram | Kerala | no | Código histórico de tres letras de Kerala anterior a 1989; la tercera letra designaba el distrito. |
| KRY | prefix | letters | Alappuzha | Kerala | no | Código histórico de tres letras de Kerala anterior a 1989; la tercera letra designaba el distrito. |
| KRZ | prefix | letters | Kozhikode | Kerala | no | Código histórico de tres letras de Kerala anterior a 1989; la tercera letra designaba el distrito. |
| LA | prefix | letters | Ladakh | India | sí | Ladakh está administrado por la India como territorio de la Unión; Pakistán y China reclaman partes del territorio. |
| LD | prefix | letters | Lakshadweep | India | sí | Código del territorio de la Unión desde el 1 de julio de 1989. |
| MA | prefix | letters | Maharashtra | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| MB | prefix | letters | Madhya Bharat / Madhya Pradesh | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| MD | prefix | letters | Estado de Madras | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| ME | prefix | letters | Estado de Mysore | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| MF | prefix | letters | Maharashtra | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| MG | prefix | letters | Maharashtra | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| MH | prefix | letters | Maharashtra | India | sí | Código de estado desde el 1 de julio de 1989. |
| MI | prefix | letters | Madhya Bharat / Madhya Pradesh | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| MJ | prefix | letters | Maharashtra | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| MK | prefix | letters | Madhya Bharat / Madhya Pradesh | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| ML | prefix | letters | Meghalaya | India | sí | Código de estado desde el 1 de julio de 1989. |
| MM | prefix | letters | Maharashtra | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| MN | prefix | letters | Manipur | India | sí | Código de estado desde el 1 de julio de 1989. |
| MO | prefix | letters | Madhya Bharat / Madhya Pradesh | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| MP | prefix | letters | Madhya Pradesh | India | sí | Código de estado desde el 1 de julio de 1989. |
| MR | prefix | letters | Maharashtra | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| MS | prefix | letters | Estado de Madras | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| MT | prefix | letters | Maharashtra | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| MU | prefix | letters | Madhya Bharat / Madhya Pradesh | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| MV | prefix | letters | Maharashtra | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| MW | prefix | letters | Maharashtra | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| MX | prefix | letters | Maharashtra | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| MY | prefix | letters | Estado de Mysore | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| MZ | prefix | letters | Maharashtra | India | no | Código histórico de Maharashtra anterior a 1989. Hoy MZ es el código de Mizoram. |
| MZ | prefix | letters | Mizoram | India | sí | Código de estado desde el 1 de julio de 1989. |
| NL | prefix | letters | Nagaland | India | sí | Código de estado desde el 1 de julio de 1989. |
| OD | prefix | letters | Odisha | India | sí | Código de estado desde el 1 de septiembre de 2012, sustituye a OR. |
| OR | prefix | letters | Orissa | India | no | Histórico, del 1 de julio de 1989 al 31 de agosto de 2012; el nombre del estado y el código pasaron a ser Odisha/OD. |
| PB | prefix | letters | Punjab | India | sí | Código de estado desde el 1 de julio de 1989. |
| PC | prefix | letters | Punjab | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| PJ | prefix | letters | Punjab | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| PN | prefix | letters | Punjab | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| PU | prefix | letters | Punjab | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| PY | prefix | letters | Puducherry | India | sí | Código del territorio de la Unión desde el 1 de julio de 1989. |
| RJ | prefix | letters | Rajasthan | India | sí | Código de estado desde el 1 de julio de 1989. |
| RJA | prefix | letters | Alwar | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Alwar (actualmente RJ 02). |
| RJB | prefix | letters | Banswara | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Banswara (actualmente RJ 03). |
| RJB | prefix | letters | Sikar | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Sikar (actualmente RJ 23). |
| RJC | prefix | letters | Barmer | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Barmer (actualmente RJ 04). |
| RJD | prefix | letters | Bharatpur | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Bharatpur (actualmente RJ 05). |
| RJE | prefix | letters | Bhilwara | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Bhilwara (actualmente RJ 06). |
| RJF | prefix | letters | Bikaner | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Bikaner (actualmente RJ 07). |
| RJG | prefix | letters | Bundi | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Bundi (actualmente RJ 08). |
| RJH | prefix | letters | Chittorgarh | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Chittorgarh (actualmente RJ 09). |
| RJI | prefix | letters | Churu | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Churu (actualmente RJ 10). |
| RJJ | prefix | letters | Dungarpur | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Dungarpur (actualmente RJ 12). |
| RJK | prefix | letters | Sri Ganganagar | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Sri Ganganagar (actualmente RJ 13). |
| RJL | prefix | letters | Jaipur (Sur) | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Jaipur (South) (actualmente RJ 14). |
| RJM | prefix | letters | Jaisalmer | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Jaisalmer (actualmente RJ 15). |
| RJN | prefix | letters | Jalore | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Jalore (actualmente RJ 16). |
| RJO | prefix | letters | Jhalawar | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Jhalawar (actualmente RJ 17). |
| RJP | prefix | letters | Jhunjhunu | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Jhunjhunu (actualmente RJ 18). |
| RJQ | prefix | letters | Jodhpur | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Jodhpur (actualmente RJ 19). |
| RJR | prefix | letters | Kota | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Kota (actualmente RJ 20). |
| RJS | prefix | letters | Nagaur | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Nagaur (actualmente RJ 21). |
| RJT | prefix | letters | Pali | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Pali (actualmente RJ 22). |
| RJU | prefix | letters | Sawai Madhopur | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Sawai Madhopur (actualmente RJ 25). |
| RJW | prefix | letters | Sirohi | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Sirohi (actualmente RJ 24). |
| RJX | prefix | letters | Tonk | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Tonk (actualmente RJ 26). |
| RJY | prefix | letters | Udaipur | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Udaipur (actualmente RJ 27). |
| RJZ | prefix | letters | Ajmer | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Ajmer (actualmente RJ 01). |
| RN | prefix | letters | Rajasthan | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| RNA | prefix | letters | Alwar | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Alwar (actualmente RJ 02). |
| RNB | prefix | letters | Jaipur (Sur) | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Jaipur (South) (actualmente RJ 14). |
| RNC | prefix | letters | Sri Ganganagar | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Sri Ganganagar (actualmente RJ 13). |
| RND | prefix | letters | Jaipur (Sur) | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Jaipur (South) (actualmente RJ 14). |
| RNE | prefix | letters | Jaipur (Sur) | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Jaipur (South) (actualmente RJ 14). |
| RNG | prefix | letters | Jaipur (Sur) | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Jaipur (South) (actualmente RJ 14). |
| RNH | prefix | letters | Jaipur (Sur) | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Jaipur (South) (actualmente RJ 14). |
| RNI | prefix | letters | Jaipur (Sur) | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Jaipur (South) (actualmente RJ 14). |
| RNJ | prefix | letters | Jodhpur | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Jodhpur (actualmente RJ 19). |
| RNK | prefix | letters | Sri Ganganagar | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Sri Ganganagar (actualmente RJ 13). |
| RNL | prefix | letters | Jaipur (Sur) | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Jaipur (South) (actualmente RJ 14). |
| RNM | prefix | letters | Jodhpur | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Jodhpur (actualmente RJ 19). |
| RNN | prefix | letters | Jodhpur | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Jodhpur (actualmente RJ 19). |
| RNO | prefix | letters | Kota | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Kota (actualmente RJ 20). |
| RNP | prefix | letters | Jaipur (Sur) | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Jaipur (South) (actualmente RJ 14). |
| RNQ | prefix | letters | Jodhpur | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Jodhpur (actualmente RJ 19). |
| RNR | prefix | letters | Kota | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Kota (actualmente RJ 20). |
| RNS | prefix | letters | Jodhpur | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Jodhpur (actualmente RJ 19). |
| RNT | prefix | letters | Dholpur | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Dholpur (actualmente RJ 11). |
| RNU | prefix | letters | Sri Ganganagar | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Sri Ganganagar (actualmente RJ 13). |
| RNV | prefix | letters | Jaipur (Sur) | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Jaipur (South) (actualmente RJ 14). |
| RNW | prefix | letters | Ajmer | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Ajmer (actualmente RJ 01). |
| RNX | prefix | letters | Jaipur (Sur) | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Jaipur (South) (actualmente RJ 14). |
| RNY | prefix | letters | Udaipur | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Udaipur (actualmente RJ 27). |
| RNZ | prefix | letters | Ajmer | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Ajmer (actualmente RJ 01). |
| RP | prefix | letters | Rajasthan | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| RPA | prefix | letters | Pali | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Pali (actualmente RJ 22). |
| RPB | prefix | letters | Banswara | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Banswara (actualmente RJ 03). |
| RPC | prefix | letters | Pali | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Pali (actualmente RJ 22). |
| RPD | prefix | letters | Alwar | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Alwar (actualmente RJ 02). |
| RPE | prefix | letters | Jaipur (Sur) | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Jaipur (South) (actualmente RJ 14). |
| RPF | prefix | letters | Kota | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Kota (actualmente RJ 20). |
| RPH | prefix | letters | Jaipur (Sur) | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Jaipur (South) (actualmente RJ 14). |
| RPI | prefix | letters | Churu | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Churu (actualmente RJ 10). |
| RPI | prefix | letters | Jaipur (Sur) | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Jaipur (South) (actualmente RJ 14). |
| RPJ | prefix | letters | Udaipur | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Udaipur (actualmente RJ 27). |
| RPK | prefix | letters | Jodhpur | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Jodhpur (actualmente RJ 19). |
| RPL | prefix | letters | Jodhpur | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Jodhpur (actualmente RJ 19). |
| RPM | prefix | letters | Kota | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Kota (actualmente RJ 20). |
| RPN | prefix | letters | Kota | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Kota (actualmente RJ 20). |
| RPO | prefix | letters | Udaipur | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Udaipur (actualmente RJ 27). |
| RPP | prefix | letters | Jaipur (Sur) | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Jaipur (South) (actualmente RJ 14). |
| RPZ | prefix | letters | Ajmer | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Ajmer (actualmente RJ 01). |
| RR | prefix | letters | Rajasthan | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| RRA | prefix | letters | Alwar | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Alwar (actualmente RJ 02). |
| RRB | prefix | letters | Jaipur (Sur) | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Jaipur (South) (actualmente RJ 14). |
| RRB | prefix | letters | Sikar | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Sikar (actualmente RJ 23). |
| RRC | prefix | letters | Sri Ganganagar | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Sri Ganganagar (actualmente RJ 13). |
| RRD | prefix | letters | Bharatpur | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Bharatpur (actualmente RJ 05). |
| RRE | prefix | letters | Bhilwara | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Bhilwara (actualmente RJ 06). |
| RRF | prefix | letters | Bikaner | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Bikaner (actualmente RJ 07). |
| RRG | prefix | letters | Jaipur (Sur) | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Jaipur (South) (actualmente RJ 14). |
| RRH | prefix | letters | Chittorgarh | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Chittorgarh (actualmente RJ 09). |
| RRJ | prefix | letters | Udaipur | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Udaipur (actualmente RJ 27). |
| RRK | prefix | letters | Sri Ganganagar | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Sri Ganganagar (actualmente RJ 13). |
| RRL | prefix | letters | Jaipur (Sur) | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Jaipur (South) (actualmente RJ 14). |
| RRM | prefix | letters | Jaipur (Sur) | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Jaipur (South) (actualmente RJ 14). |
| RRN | prefix | letters | Jodhpur | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Jodhpur (actualmente RJ 19). |
| RRP | prefix | letters | Jhunjhunu | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Jhunjhunu (actualmente RJ 18). |
| RRQ | prefix | letters | Jodhpur | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Jodhpur (actualmente RJ 19). |
| RRQ | prefix | letters | Kota | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Kota (actualmente RJ 20). |
| RRR | prefix | letters | Kota | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Kota (actualmente RJ 20). |
| RRU | prefix | letters | Sawai Madhopur | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Sawai Madhopur (actualmente RJ 25). |
| RRW | prefix | letters | Sirohi | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Sirohi (actualmente RJ 24). |
| RRY | prefix | letters | Udaipur | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Udaipur (actualmente RJ 27). |
| RRZ | prefix | letters | Ajmer | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Ajmer (actualmente RJ 01). |
| RS | prefix | letters | Rajasthan | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| RSA | prefix | letters | Alwar | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Alwar (actualmente RJ 02). |
| RSB | prefix | letters | Jaipur (Sur) | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Jaipur (South) (actualmente RJ 14). |
| RSB | prefix | letters | Sikar | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Sikar (actualmente RJ 23). |
| RSC | prefix | letters | Sri Ganganagar | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Sri Ganganagar (actualmente RJ 13). |
| RSD | prefix | letters | Bharatpur | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Bharatpur (actualmente RJ 05). |
| RSE | prefix | letters | Bhilwara | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Bhilwara (actualmente RJ 06). |
| RSF | prefix | letters | Bikaner | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Bikaner (actualmente RJ 07). |
| RSG | prefix | letters | Jaipur (Sur) | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Jaipur (South) (actualmente RJ 14). |
| RSH | prefix | letters | Chittorgarh | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Chittorgarh (actualmente RJ 09). |
| RSI | prefix | letters | Churu | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Churu (actualmente RJ 10). |
| RSJ | prefix | letters | Udaipur | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Udaipur (actualmente RJ 27). |
| RSK | prefix | letters | Sri Ganganagar | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Sri Ganganagar (actualmente RJ 13). |
| RSL | prefix | letters | Jaipur (Sur) | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Jaipur (South) (actualmente RJ 14). |
| RSM | prefix | letters | Jaipur (Sur) | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Jaipur (South) (actualmente RJ 14). |
| RSN | prefix | letters | Jodhpur | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Jodhpur (actualmente RJ 19). |
| RSO | prefix | letters | Kota | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Kota (actualmente RJ 20). |
| RSP | prefix | letters | Jhunjhunu | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Jhunjhunu (actualmente RJ 18). |
| RSQ | prefix | letters | Jodhpur | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Jodhpur (actualmente RJ 19). |
| RSR | prefix | letters | Kota | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Kota (actualmente RJ 20). |
| RSS | prefix | letters | Nagaur | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Nagaur (actualmente RJ 21). |
| RSU | prefix | letters | Sawai Madhopur | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Sawai Madhopur (actualmente RJ 25). |
| RSW | prefix | letters | Sirohi | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Sirohi (actualmente RJ 24). |
| RSX | prefix | letters | Tonk | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Tonk (actualmente RJ 26). |
| RSY | prefix | letters | Udaipur | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Udaipur (actualmente RJ 27). |
| RSZ | prefix | letters | Ajmer | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Ajmer (actualmente RJ 01). |
| SK | prefix | letters | Sikkim | India | sí | Código de estado desde el 1 de julio de 1989. |
| SS | prefix | letters | Estado de Saurashtra | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| TA | prefix | letters | Tamil Nadu | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| TC | prefix | letters | Tamil Nadu | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| TC | prefix | letters | Travancore / Travancore-Cochin | India | no | Código histórico hasta 1956. TC aparece además como código histórico de Tamil Nadu. |
| TD | prefix | letters | Tamil Nadu | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| TG | prefix | letters | Telangana | India | sí | Código de estado desde el 12 de marzo de 2024; antes asignado brevemente en 2014 y sustituido por TS. |
| TL | prefix | letters | Tamil Nadu | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| TM | prefix | letters | Tamil Nadu | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| TN | prefix | letters | Tamil Nadu | India | sí | Código de estado desde el 1 de julio de 1989. |
| TPG | prefix | letters | Jaipur (Sur) | Rajasthan | no | Código histórico de tres letras anterior a 1989, asignado a Jaipur (South) (actualmente RJ 14). |
| TR | prefix | letters | Tripura | India | sí | Código de estado desde el 1 de julio de 1989. |
| TS | prefix | letters | Tamil Nadu | India | no | Código histórico de Tamil Nadu anterior a 1989. De 2014 a 2024, TS fue el código de Telangana. |
| TS | prefix | letters | Telangana | India | no | Histórico, del 18 de junio de 2014 al 14 de marzo de 2024; las nuevas matriculaciones vuelven a llevar TG. Los números de oficina se mantuvieron iguales. |
| UA | prefix | letters | Provincias Unidas / Uttar Pradesh | India | no | Código histórico de las United Provinces o de Uttar Pradesh, anterior a 1989. De 2000 a 2007, UA fue el código de Uttaranchal. |
| UA | prefix | letters | Uttaranchal | India | no | Histórico, del 22 de noviembre de 2000 al 31 de octubre de 2007; sustituido por UK tras el cambio de nombre. |
| UG | prefix | letters | Provincias Unidas / Uttar Pradesh | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| UH | prefix | letters | Provincias Unidas / Uttar Pradesh | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| UK | prefix | letters | Uttarakhand | India | sí | Código de estado desde el 1 de noviembre de 2007, sustituye a UA. |
| UP | prefix | letters | Uttar Pradesh | India | sí | Código de estado desde el 1 de julio de 1989. |
| UR | prefix | letters | Provincias Unidas / Uttar Pradesh | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| US | prefix | letters | Provincias Unidas / Uttar Pradesh | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| UT | prefix | letters | Provincias Unidas / Uttar Pradesh | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| VP | prefix | letters | Vindhya Pradesh | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| WB | prefix | letters | Bengala Occidental | India | sí | Código de estado desde el 1 de julio de 1989. |
| WG | prefix | letters | Bengala Occidental | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| WM | prefix | letters | Bengala Occidental | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| WN | prefix | letters | Bengala Occidental | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| WR | prefix | letters | Bengala Occidental | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| ZR | prefix | letters | Mizoram | India | no | Código histórico de dos letras anterior al 1 de julio de 1989. |
| AN 01 | prefix | alphanumeric | Port Blair | Islas Andamán y Nicobar | sí | Regional Transport Office de Port Blair (Sri Vijaya Puram), Andamán del Sur. La lista de distritos RTO de Wikipedia en inglés no recoge Andamán; documentado por Wikipedia en hindi y Coverfox. |
| AN 02 | prefix | alphanumeric | Car Nicobar | Islas Andamán y Nicobar | sí | Distrito de Nicobar. Recogido en directorios (Coverfox, vehiclesdb); Wikipedia en hindi solo menciona AN 01. |
| AP 01 | prefix | alphanumeric | Adilabad | Andhra Pradesh | no | Histórico en el Andhra Pradesh indiviso hasta 2014; el territorio se encuentra hoy en Telangana. |
| AP 02 | prefix | alphanumeric | Ananthapur | Andhra Pradesh | no | Histórico hasta 2019 o, en su caso, hasta la división de 2014; no hay nuevas matriculaciones con este código de distrito. |
| AP 03 | prefix | alphanumeric | Chittoor | Andhra Pradesh | no | Histórico hasta 2019 o, en su caso, hasta la división de 2014; no hay nuevas matriculaciones con este código de distrito. |
| AP 04 | prefix | alphanumeric | Kadapa | Andhra Pradesh | no | Histórico hasta 2019 o, en su caso, hasta la división de 2014; no hay nuevas matriculaciones con este código de distrito. |
| AP 05 | prefix | alphanumeric | Godavari Oriental | Andhra Pradesh | no | Histórico hasta 2019 o, en su caso, hasta la división de 2014; no hay nuevas matriculaciones con este código de distrito. |
| AP 06 | prefix | alphanumeric | Godavari Oriental | Andhra Pradesh | no | Histórico hasta 2019 o, en su caso, hasta la división de 2014; no hay nuevas matriculaciones con este código de distrito. |
| AP 07 | prefix | alphanumeric | Guntur | Andhra Pradesh | no | Histórico hasta 2019 o, en su caso, hasta la división de 2014; no hay nuevas matriculaciones con este código de distrito. |
| AP 08 | prefix | alphanumeric | Guntur | Andhra Pradesh | no | Histórico hasta 2019 o, en su caso, hasta la división de 2014; no hay nuevas matriculaciones con este código de distrito. |
| AP 09 | prefix | alphanumeric | Hyderabad | Andhra Pradesh | no | Histórico en el Andhra Pradesh indiviso hasta 2014; el territorio se encuentra hoy en Telangana. |
| AP 10 | prefix | alphanumeric | Hyderabad | Andhra Pradesh | no | Histórico en el Andhra Pradesh indiviso hasta 2014; el territorio se encuentra hoy en Telangana. |
| AP 11 | prefix | alphanumeric | Hyderabad | Andhra Pradesh | no | Histórico en el Andhra Pradesh indiviso hasta 2014; el territorio se encuentra hoy en Telangana. |
| AP 12 | prefix | alphanumeric | Hyderabad | Andhra Pradesh | no | Histórico en el Andhra Pradesh indiviso hasta 2014; el territorio se encuentra hoy en Telangana. |
| AP 13 | prefix | alphanumeric | Hyderabad | Andhra Pradesh | no | Histórico en el Andhra Pradesh indiviso hasta 2014; el territorio se encuentra hoy en Telangana. |
| AP 14 | prefix | alphanumeric | Hyderabad | Andhra Pradesh | no | Histórico en el Andhra Pradesh indiviso hasta 2014; el territorio se encuentra hoy en Telangana. |
| AP 15 | prefix | alphanumeric | Karimnagar | Andhra Pradesh | no | Histórico en el Andhra Pradesh indiviso hasta 2014; el territorio se encuentra hoy en Telangana. |
| AP 16 | prefix | alphanumeric | Krishna | Andhra Pradesh | no | Histórico hasta 2019 o, en su caso, hasta la división de 2014; no hay nuevas matriculaciones con este código de distrito. |
| AP 17 | prefix | alphanumeric | Krishna | Andhra Pradesh | no | Histórico hasta 2019 o, en su caso, hasta la división de 2014; no hay nuevas matriculaciones con este código de distrito. |
| AP 18 | prefix | alphanumeric | Krishna | Andhra Pradesh | no | Histórico hasta 2019 o, en su caso, hasta la división de 2014; no hay nuevas matriculaciones con este código de distrito. |
| AP 19 | prefix | alphanumeric | Krishna | Andhra Pradesh | no | Histórico hasta 2019 o, en su caso, hasta la división de 2014; no hay nuevas matriculaciones con este código de distrito. |
| AP 20 | prefix | alphanumeric | Khammam | Andhra Pradesh | no | Histórico en el Andhra Pradesh indiviso hasta 2014; el territorio se encuentra hoy en Telangana. |
| AP 21 | prefix | alphanumeric | Kurnool | Andhra Pradesh | no | Histórico hasta 2019 o, en su caso, hasta la división de 2014; no hay nuevas matriculaciones con este código de distrito. |
| AP 22 | prefix | alphanumeric | Mahaboobnagar | Andhra Pradesh | no | Histórico en el Andhra Pradesh indiviso hasta 2014; el territorio se encuentra hoy en Telangana. |
| AP 23 | prefix | alphanumeric | Medak | Andhra Pradesh | no | Histórico en el Andhra Pradesh indiviso hasta 2014; el territorio se encuentra hoy en Telangana. |
| AP 24 | prefix | alphanumeric | Nalgonda | Andhra Pradesh | no | Histórico en el Andhra Pradesh indiviso hasta 2014; el territorio se encuentra hoy en Telangana. |
| AP 25 | prefix | alphanumeric | Nizamabad | Andhra Pradesh | no | Histórico en el Andhra Pradesh indiviso hasta 2014; el territorio se encuentra hoy en Telangana. |
| AP 26 | prefix | alphanumeric | Nellore | Andhra Pradesh | no | Histórico hasta 2019 o, en su caso, hasta la división de 2014; no hay nuevas matriculaciones con este código de distrito. |
| AP 27 | prefix | alphanumeric | Prakasam | Andhra Pradesh | no | Histórico hasta 2019 o, en su caso, hasta la división de 2014; no hay nuevas matriculaciones con este código de distrito. |
| AP 28 | prefix | alphanumeric | Rangareddy | Andhra Pradesh | no | Histórico en el Andhra Pradesh indiviso hasta 2014; el territorio se encuentra hoy en Telangana. |
| AP 29 | prefix | alphanumeric | Rangareddy | Andhra Pradesh | no | Histórico en el Andhra Pradesh indiviso hasta 2014; el territorio se encuentra hoy en Telangana. |
| AP 30 | prefix | alphanumeric | Srikakulam | Andhra Pradesh | no | Histórico hasta 2019 o, en su caso, hasta la división de 2014; no hay nuevas matriculaciones con este código de distrito. |
| AP 31 | prefix | alphanumeric | Visakhapatnam | Andhra Pradesh | no | Histórico hasta 2019 o, en su caso, hasta la división de 2014; no hay nuevas matriculaciones con este código de distrito. |
| AP 32 | prefix | alphanumeric | Visakhapatnam | Andhra Pradesh | no | Históricamente reservado para Visakhapatnam; Wikipedia: solo unos pocos vehículos recibieron estos números. Sin nuevas matriculaciones desde 2019. |
| AP 33 | prefix | alphanumeric | Visakhapatnam | Andhra Pradesh | no | Históricamente reservado para Visakhapatnam; Wikipedia: solo unos pocos vehículos recibieron estos números. Sin nuevas matriculaciones desde 2019. |
| AP 34 | prefix | alphanumeric | Visakhapatnam | Andhra Pradesh | no | Históricamente reservado para Visakhapatnam; Wikipedia: solo unos pocos vehículos recibieron estos números. Sin nuevas matriculaciones desde 2019. |
| AP 35 | prefix | alphanumeric | Vizianagaram | Andhra Pradesh | no | Histórico hasta 2019 o, en su caso, hasta la división de 2014; no hay nuevas matriculaciones con este código de distrito. |
| AP 36 | prefix | alphanumeric | Warangal | Andhra Pradesh | no | Histórico en el Andhra Pradesh indiviso hasta 2014; el territorio se encuentra hoy en Telangana. |
| AP 37 | prefix | alphanumeric | Godavari Occidental | Andhra Pradesh | no | Histórico hasta 2019 o, en su caso, hasta la división de 2014; no hay nuevas matriculaciones con este código de distrito. |
| AP 38 | prefix | alphanumeric | Godavari Occidental | Andhra Pradesh | no | Histórico hasta 2019 o, en su caso, hasta la división de 2014; no hay nuevas matriculaciones con este código de distrito. |
| AP 39 | prefix | alphanumeric | Andhra Pradesh | Andhra Pradesh | sí | Desde febrero de 2019, código para nuevas matriculaciones en todo el estado; Andhra Pradesh ya no asigna números por distrito. |
| AP 40 | prefix | alphanumeric | Andhra Pradesh | Andhra Pradesh | sí | Otra serie para todo el estado desde 2023. Wikipedia menciona su introducción; la asignación a las oficinas es la misma que en AP 39. |
| AR 01 | prefix | alphanumeric | Itanagar | Arunachal Pradesh | sí | Arunachal Pradesh está administrado por la India; China reclama el territorio. |
| AR 02 | prefix | alphanumeric | Itanagar | Arunachal Pradesh | sí | Arunachal Pradesh está administrado por la India; China reclama el territorio. |
| AR 03 | prefix | alphanumeric | Tawang | Arunachal Pradesh | sí | Arunachal Pradesh está administrado por la India; China reclama el territorio. |
| AR 04 | prefix | alphanumeric | Bomdila | Arunachal Pradesh | sí | Arunachal Pradesh está administrado por la India; China reclama el territorio. |
| AR 05 | prefix | alphanumeric | Seppa | Arunachal Pradesh | sí | Arunachal Pradesh está administrado por la India; China reclama el territorio. |
| AR 06 | prefix | alphanumeric | Ziro | Arunachal Pradesh | sí | Arunachal Pradesh está administrado por la India; China reclama el territorio. |
| AR 07 | prefix | alphanumeric | Daporijo | Arunachal Pradesh | sí | Arunachal Pradesh está administrado por la India; China reclama el territorio. |
| AR 08 | prefix | alphanumeric | Along | Arunachal Pradesh | sí | Arunachal Pradesh está administrado por la India; China reclama el territorio. |
| AR 09 | prefix | alphanumeric | Pasighat | Arunachal Pradesh | sí | Arunachal Pradesh está administrado por la India; China reclama el territorio. |
| AR 10 | prefix | alphanumeric | Anini | Arunachal Pradesh | sí | Arunachal Pradesh está administrado por la India; China reclama el territorio. |
| AR 11 | prefix | alphanumeric | Tezu | Arunachal Pradesh | sí | Arunachal Pradesh está administrado por la India; China reclama el territorio. |
| AR 12 | prefix | alphanumeric | Changlang | Arunachal Pradesh | sí | Arunachal Pradesh está administrado por la India; China reclama el territorio. |
| AR 13 | prefix | alphanumeric | Khonsa | Arunachal Pradesh | sí | Arunachal Pradesh está administrado por la India; China reclama el territorio. |
| AR 14 | prefix | alphanumeric | Yingkiong | Arunachal Pradesh | sí | Arunachal Pradesh está administrado por la India; China reclama el territorio. |
| AR 15 | prefix | alphanumeric | Koloriang | Arunachal Pradesh | sí | Arunachal Pradesh está administrado por la India; China reclama el territorio. |
| AR 16 | prefix | alphanumeric | Roing | Arunachal Pradesh | sí | Arunachal Pradesh está administrado por la India; China reclama el territorio. |
| AR 17 | prefix | alphanumeric | Hawai | Arunachal Pradesh | sí | Arunachal Pradesh está administrado por la India; China reclama el territorio. |
| AR 19 | prefix | alphanumeric | Palin | Arunachal Pradesh | sí | Arunachal Pradesh está administrado por la India; China reclama el territorio. |
| AR 20 | prefix | alphanumeric | Namsai | Arunachal Pradesh | sí | Arunachal Pradesh está administrado por la India; China reclama el territorio. |
| AR 22 | prefix | alphanumeric | Siji | Arunachal Pradesh | sí | Arunachal Pradesh está administrado por la India; China reclama el territorio. |
| AS 01 | prefix | alphanumeric | Guwahati | Assam | sí |  |
| AS 02 | prefix | alphanumeric | Nagaon | Assam | sí |  |
| AS 03 | prefix | alphanumeric | Jorhat | Assam | sí |  |
| AS 04 | prefix | alphanumeric | Sivasagar | Assam | sí |  |
| AS 05 | prefix | alphanumeric | Golaghat | Assam | sí |  |
| AS 06 | prefix | alphanumeric | Dibrugarh | Assam | sí |  |
| AS 07 | prefix | alphanumeric | Lakhimpur | Assam | sí |  |
| AS 08 | prefix | alphanumeric | Haflong | Assam | sí |  |
| AS 09 | prefix | alphanumeric | Karbi Anglong | Assam | sí |  |
| AS 10 | prefix | alphanumeric | Karimganj | Assam | sí |  |
| AS 11 | prefix | alphanumeric | Silchar | Assam | sí |  |
| AS 12 | prefix | alphanumeric | Tezpur | Assam | sí |  |
| AS 13 | prefix | alphanumeric | Darrang | Assam | sí |  |
| AS 14 | prefix | alphanumeric | Nalbari | Assam | sí |  |
| AS 15 | prefix | alphanumeric | Barpeta | Assam | sí |  |
| AS 16 | prefix | alphanumeric | Kokrajhar | Assam | sí |  |
| AS 17 | prefix | alphanumeric | Dhubri | Assam | sí |  |
| AS 18 | prefix | alphanumeric | Goalpara | Assam | sí |  |
| AS 19 | prefix | alphanumeric | Bongaigaon | Assam | sí |  |
| AS 21 | prefix | alphanumeric | Morigaon | Assam | sí |  |
| AS 22 | prefix | alphanumeric | Dhemaji | Assam | sí |  |
| AS 23 | prefix | alphanumeric | Tinsukia | Assam | sí |  |
| AS 24 | prefix | alphanumeric | Hailakandi | Assam | sí |  |
| AS 25 | prefix | alphanumeric | Kamrup | Assam | sí |  |
| AS 26 | prefix | alphanumeric | Kajalgaon | Assam | sí |  |
| AS 27 | prefix | alphanumeric | Udalguri | Assam | sí |  |
| AS 28 | prefix | alphanumeric | Mushalpur | Assam | sí | Distrito de Baksa. No figura en la lista de Wikipedia en inglés; trafficchallan y vehiclesdb coinciden. |
| AS 29 | prefix | alphanumeric | Majuli | Assam | sí |  |
| AS 31 | prefix | alphanumeric | Hojai | Assam | sí |  |
| AS 32 | prefix | alphanumeric | Biswanath Chariali | Assam | sí |  |
| AS 33 | prefix | alphanumeric | Charaideo | Assam | sí |  |
| AS 34 | prefix | alphanumeric | Hatsingimari | Assam | sí |  |
| BR 01 | prefix | alphanumeric | Patna | Bihar | sí |  |
| BR 02 | prefix | alphanumeric | Gaya | Bihar | sí |  |
| BR 03 | prefix | alphanumeric | Arrah | Bihar | sí |  |
| BR 04 | prefix | alphanumeric | Chhapra | Bihar | sí |  |
| BR 05 | prefix | alphanumeric | Motihari | Bihar | sí |  |
| BR 06 | prefix | alphanumeric | Muzaffarpur | Bihar | sí |  |
| BR 07 | prefix | alphanumeric | Darbhanga | Bihar | sí |  |
| BR 08 | prefix | alphanumeric | Munger | Bihar | sí |  |
| BR 09 | prefix | alphanumeric | Begusarai | Bihar | sí |  |
| BR 10 | prefix | alphanumeric | Bhagalpur | Bihar | sí |  |
| BR 11 | prefix | alphanumeric | Purnia | Bihar | sí |  |
| BR 19 | prefix | alphanumeric | Saharsa | Bihar | sí |  |
| BR 21 | prefix | alphanumeric | Bihar Sharif | Bihar | sí |  |
| BR 22 | prefix | alphanumeric | Bettiah | Bihar | sí |  |
| BR 24 | prefix | alphanumeric | Dehri | Bihar | sí |  |
| BR 25 | prefix | alphanumeric | Jehanabad | Bihar | sí |  |
| BR 26 | prefix | alphanumeric | Aurangabad | Bihar | sí |  |
| BR 27 | prefix | alphanumeric | Nawada | Bihar | sí |  |
| BR 28 | prefix | alphanumeric | Gopalganj | Bihar | sí |  |
| BR 29 | prefix | alphanumeric | Siwan | Bihar | sí |  |
| BR 30 | prefix | alphanumeric | Sitamarhi | Bihar | sí |  |
| BR 31 | prefix | alphanumeric | Hajipur | Bihar | sí |  |
| BR 32 | prefix | alphanumeric | Madhubani | Bihar | sí |  |
| BR 33 | prefix | alphanumeric | Samastipur | Bihar | sí |  |
| BR 34 | prefix | alphanumeric | Khagaria | Bihar | sí |  |
| BR 37 | prefix | alphanumeric | Kishanganj | Bihar | sí |  |
| BR 38 | prefix | alphanumeric | Araria | Bihar | sí |  |
| BR 39 | prefix | alphanumeric | Katihar | Bihar | sí |  |
| BR 43 | prefix | alphanumeric | Madhepura | Bihar | sí |  |
| BR 44 | prefix | alphanumeric | Buxar | Bihar | sí |  |
| BR 45 | prefix | alphanumeric | Bhabua | Bihar | sí |  |
| BR 46 | prefix | alphanumeric | Jamui | Bihar | sí |  |
| BR 50 | prefix | alphanumeric | Supaul | Bihar | sí |  |
| BR 51 | prefix | alphanumeric | Banka | Bihar | sí |  |
| BR 52 | prefix | alphanumeric | Sheikhpura | Bihar | sí |  |
| BR 53 | prefix | alphanumeric | Lakhisarai | Bihar | sí |  |
| BR 55 | prefix | alphanumeric | Sheohar | Bihar | sí |  |
| BR 56 | prefix | alphanumeric | Arwal | Bihar | sí |  |
| CG 04 | prefix | alphanumeric | Raipur | Chhattisgarh | sí |  |
| CG 05 | prefix | alphanumeric | Dhamtari | Chhattisgarh | sí |  |
| CG 06 | prefix | alphanumeric | Mahasamund | Chhattisgarh | sí |  |
| CG 07 | prefix | alphanumeric | Durg | Chhattisgarh | sí |  |
| CG 08 | prefix | alphanumeric | Rajnandgaon | Chhattisgarh | sí |  |
| CG 09 | prefix | alphanumeric | Kawardha | Chhattisgarh | sí |  |
| CG 10 | prefix | alphanumeric | Bilaspur | Chhattisgarh | sí |  |
| CG 11 | prefix | alphanumeric | Janjgir | Chhattisgarh | sí |  |
| CG 12 | prefix | alphanumeric | Korba | Chhattisgarh | sí |  |
| CG 13 | prefix | alphanumeric | Raigarh | Chhattisgarh | sí |  |
| CG 14 | prefix | alphanumeric | Jashpur Nagar | Chhattisgarh | sí |  |
| CG 15 | prefix | alphanumeric | Ambikapur | Chhattisgarh | sí |  |
| CG 16 | prefix | alphanumeric | Baikunthpur | Chhattisgarh | sí |  |
| CG 17 | prefix | alphanumeric | Jagdalpur | Chhattisgarh | sí |  |
| CG 18 | prefix | alphanumeric | Dantewada | Chhattisgarh | sí |  |
| CG 19 | prefix | alphanumeric | Kanker | Chhattisgarh | sí |  |
| CG 20 | prefix | alphanumeric | Bijapur | Chhattisgarh | sí |  |
| CG 21 | prefix | alphanumeric | Narayanpur | Chhattisgarh | sí |  |
| CG 22 | prefix | alphanumeric | Baloda Bazar | Chhattisgarh | sí |  |
| CG 23 | prefix | alphanumeric | Gariaband | Chhattisgarh | sí |  |
| CG 24 | prefix | alphanumeric | Balod | Chhattisgarh | sí |  |
| CG 25 | prefix | alphanumeric | Bemetara | Chhattisgarh | sí |  |
| CG 26 | prefix | alphanumeric | Sukma | Chhattisgarh | sí |  |
| CG 27 | prefix | alphanumeric | Kondagaon | Chhattisgarh | sí |  |
| CG 28 | prefix | alphanumeric | Mungeli | Chhattisgarh | sí |  |
| CG 29 | prefix | alphanumeric | Surajpur | Chhattisgarh | sí |  |
| CG 30 | prefix | alphanumeric | Balrampur | Chhattisgarh | sí |  |
| CH 01 | prefix | alphanumeric | Chandigarh | Chandigarh | sí |  |
| CH 02 | prefix | alphanumeric | Chandigarh | Chandigarh | sí |  |
| CH 03 | prefix | alphanumeric | Chandigarh | Chandigarh | sí |  |
| CH 04 | prefix | alphanumeric | Chandigarh | Chandigarh | sí |  |
| DD 01 | prefix | alphanumeric | Silvassa | Dadra y Nagar Haveli y Damán y Diu | sí | Sucesor de DN 09 tras la unificación de los territorios de la Unión. |
| DD 02 | prefix | alphanumeric | Diu | Dadra y Nagar Haveli y Damán y Diu | sí |  |
| DD 03 | prefix | alphanumeric | Daman | Dadra y Nagar Haveli y Damán y Diu | sí |  |
| DL 1 | prefix | alphanumeric | Mall Road, Vishwavidyalaya | Delhi | sí | Delhi escribe el número de oficina sin cero inicial. |
| DL 10 | prefix | alphanumeric | Raja Garden | Delhi | sí | Delhi escribe el número de oficina sin cero inicial. |
| DL 11 | prefix | alphanumeric | Depósito de DTC, Rohini | Delhi | sí | Delhi escribe el número de oficina sin cero inicial. También DL-8CE a DL-8CX, DL-8SAA a DL-8SAY. |
| DL 12 | prefix | alphanumeric | Depósito de DTC, Vasant Vihar | Delhi | sí | Delhi escribe el número de oficina sin cero inicial. |
| DL 13 | prefix | alphanumeric | CBD Ground, Surajmal Vihar | Delhi | sí | Delhi escribe el número de oficina sin cero inicial. También DL-7C (hasta 8705), DL-7CH (desde 0632), DL-7CG, DL-7CF (desde 3543), DL-7S a DL-7SQ, DL-7SY (hasta 7773), DL-7SAF (hasta 5122), DL-7SAG, DL-7SAY (hasta 1494). |
| DL 14 | prefix | alphanumeric | Surajmal Vihar | Delhi | sí | East Delhi District-II, misma zona que DL 13. Documentado por el directorio de transporte de Delhi (vehiclesdb, departamento de transporte) y trafficchallan; la lista de Wikipedia en inglés termina en DL 13. |
| DL 2 | prefix | alphanumeric | Depósito de Indraprastha | Delhi | sí | Delhi escribe el número de oficina sin cero inicial. |
| DL 3 | prefix | alphanumeric | DDA Market, Sheikh Sarai | Delhi | sí | Delhi escribe el número de oficina sin cero inicial. |
| DL 4 | prefix | alphanumeric | Janakpuri | Delhi | sí | Delhi escribe el número de oficina sin cero inicial. |
| DL 5 | prefix | alphanumeric | Loni Road, Shahdara | Delhi | sí | Delhi escribe el número de oficina sin cero inicial. |
| DL 6 | prefix | alphanumeric | ISBT Sarai Kale Khan | Delhi | sí | Delhi escribe el número de oficina sin cero inicial. |
| DL 7 | prefix | alphanumeric | Depósito de DTC, Mayur Vihar | Delhi | sí | Delhi escribe el número de oficina sin cero inicial. |
| DL 8 | prefix | alphanumeric | Depósito de DTC, Wazirpur | Delhi | sí | Delhi escribe el número de oficina sin cero inicial. |
| DL 9 | prefix | alphanumeric | Sector-10, Dwarka | Delhi | sí | Delhi escribe el número de oficina sin cero inicial. |
| DN 09 | prefix | alphanumeric | Silvassa | Dadra y Nagar Haveli | no | Histórico hasta la unificación de 2020; sucesor DD 01. |
| GA 01 | prefix | alphanumeric | Panaji | Goa | no | Ya no está en uso. |
| GA 02 | prefix | alphanumeric | Margao | Goa | no | Ya no está en uso. |
| GA 03 | prefix | alphanumeric | Mapusa | Goa | sí |  |
| GA 04 | prefix | alphanumeric | Bicholim | Goa | sí |  |
| GA 05 | prefix | alphanumeric | Ponda | Goa | sí |  |
| GA 06 | prefix | alphanumeric | Vasco da Gama | Goa | sí |  |
| GA 07 | prefix | alphanumeric | Panaji | Goa | sí |  |
| GA 08 | prefix | alphanumeric | Margao | Goa | sí |  |
| GA 09 | prefix | alphanumeric | Quepem | Goa | sí |  |
| GA 10 | prefix | alphanumeric | Canacona | Goa | sí |  |
| GA 11 | prefix | alphanumeric | Pernem | Goa | sí |  |
| GA 12 | prefix | alphanumeric | Dharbandora | Goa | sí |  |
| GJ 01 | prefix | alphanumeric | Ahmedabad (Oeste), Subhash Bridge | Gujarat | sí |  |
| GJ 02 | prefix | alphanumeric | Mehsana | Gujarat | sí |  |
| GJ 03 | prefix | alphanumeric | Rajkot | Gujarat | sí |  |
| GJ 04 | prefix | alphanumeric | Bhavnagar | Gujarat | sí |  |
| GJ 05 | prefix | alphanumeric | Surat | Gujarat | sí |  |
| GJ 06 | prefix | alphanumeric | Vadodara | Gujarat | sí |  |
| GJ 07 | prefix | alphanumeric | Nadiad, distrito de Kheda | Gujarat | sí |  |
| GJ 08 | prefix | alphanumeric | Palanpur, distrito de Banaskantha | Gujarat | sí |  |
| GJ 09 | prefix | alphanumeric | Himmatnagar, distrito de Sabarkantha | Gujarat | sí |  |
| GJ 10 | prefix | alphanumeric | Jamnagar | Gujarat | sí |  |
| GJ 11 | prefix | alphanumeric | Junagadh | Gujarat | sí |  |
| GJ 12 | prefix | alphanumeric | Bhuj, distrito de Kutch (Oeste) | Gujarat | sí |  |
| GJ 13 | prefix | alphanumeric | Surendranagar | Gujarat | sí |  |
| GJ 14 | prefix | alphanumeric | Amreli | Gujarat | sí |  |
| GJ 15 | prefix | alphanumeric | Valsad | Gujarat | sí |  |
| GJ 16 | prefix | alphanumeric | Bharuch | Gujarat | sí |  |
| GJ 17 | prefix | alphanumeric | Godhra, distrito de Panchmahal | Gujarat | sí |  |
| GJ 18 | prefix | alphanumeric | Gandhinagar | Gujarat | sí |  |
| GJ 19 | prefix | alphanumeric | Bardoli, distrito de Surat (Este) | Gujarat | sí |  |
| GJ 20 | prefix | alphanumeric | Dahod | Gujarat | sí |  |
| GJ 21 | prefix | alphanumeric | Navsari | Gujarat | sí |  |
| GJ 22 | prefix | alphanumeric | Rajpipla, distrito de Narmada | Gujarat | sí |  |
| GJ 23 | prefix | alphanumeric | Anand | Gujarat | sí |  |
| GJ 24 | prefix | alphanumeric | Patan | Gujarat | sí |  |
| GJ 25 | prefix | alphanumeric | Porbandar | Gujarat | sí |  |
| GJ 26 | prefix | alphanumeric | Vyara, distrito de Tapi | Gujarat | sí |  |
| GJ 27 | prefix | alphanumeric | Ahmedabad (Este), Vastral | Gujarat | sí |  |
| GJ 30 | prefix | alphanumeric | Ahwa, distrito de Dang | Gujarat | sí |  |
| GJ 31 | prefix | alphanumeric | Modasa, distrito de Aravalli | Gujarat | sí |  |
| GJ 32 | prefix | alphanumeric | Veraval, distrito de Gir Somnath | Gujarat | sí |  |
| GJ 33 | prefix | alphanumeric | Botad | Gujarat | sí |  |
| GJ 34 | prefix | alphanumeric | Chhota Udaipur | Gujarat | sí |  |
| GJ 35 | prefix | alphanumeric | Lunawada, distrito de Mahisagar | Gujarat | sí |  |
| GJ 36 | prefix | alphanumeric | Morbi | Gujarat | sí |  |
| GJ 37 | prefix | alphanumeric | Khambhaliya, distrito de Devbhoomi Dwarka | Gujarat | sí |  |
| GJ 38 | prefix | alphanumeric | Bavla, distrito de Ahmedabad (rural) | Gujarat | sí |  |
| GJ 39 | prefix | alphanumeric | Anjar, distrito de Kutch (Este) | Gujarat | sí |  |
| GJ 40 | prefix | alphanumeric | Tharad | Gujarat | sí |  |
| HP 01 | prefix | alphanumeric | Himachal Pradesh | Himachal Pradesh | sí | Serie para todo el estado destinada a autobuses turísticos y taxis. |
| HP 02 | prefix | alphanumeric | Himachal Pradesh | Himachal Pradesh | sí | Serie para todo el estado destinada a autobuses turísticos y taxis. |
| HP 03 | prefix | alphanumeric | Shimla (urbano) | Himachal Pradesh | sí |  |
| HP 04 | prefix | alphanumeric | Kangra, Dharamsala | Himachal Pradesh | sí |  |
| HP 05 | prefix | alphanumeric | Mandi | Himachal Pradesh | sí |  |
| HP 06 | prefix | alphanumeric | Rampur Bushahr | Himachal Pradesh | sí |  |
| HP 07 | prefix | alphanumeric | Shimla (urbano) | Himachal Pradesh | sí |  |
| HP 08 | prefix | alphanumeric | Chaupal | Himachal Pradesh | sí |  |
| HP 08AA | prefix | alphanumeric | Kupvi | Himachal Pradesh | sí |  |
| HP 09 | prefix | alphanumeric | Theog | Himachal Pradesh | sí |  |
| HP 10 | prefix | alphanumeric | Rohru | Himachal Pradesh | sí |  |
| HP 11 | prefix | alphanumeric | Arki | Himachal Pradesh | sí |  |
| HP 12 | prefix | alphanumeric | Nalagarh | Himachal Pradesh | sí |  |
| HP 12AA | prefix | alphanumeric | Baddi | Himachal Pradesh | sí |  |
| HP 13 | prefix | alphanumeric | Kandaghat | Himachal Pradesh | sí |  |
| HP 14 | prefix | alphanumeric | Solan | Himachal Pradesh | sí |  |
| HP 15 | prefix | alphanumeric | Parwanoo | Himachal Pradesh | sí |  |
| HP 16 | prefix | alphanumeric | Rajgarh | Himachal Pradesh | sí |  |
| HP 16AA | prefix | alphanumeric | Pachhad, Sirmaur | Himachal Pradesh | sí |  |
| HP 17 | prefix | alphanumeric | Paonta Sahib | Himachal Pradesh | sí |  |
| HP 18 | prefix | alphanumeric | Nahan | Himachal Pradesh | sí |  |
| HP 19 | prefix | alphanumeric | Amb | Himachal Pradesh | sí |  |
| HP 19AA | prefix | alphanumeric | Gagret, Una | Himachal Pradesh | sí |  |
| HP 20 | prefix | alphanumeric | Una | Himachal Pradesh | sí |  |
| HP 21 | prefix | alphanumeric | Barsar, Hamirpur | Himachal Pradesh | sí |  |
| HP 22 | prefix | alphanumeric | Hamirpur | Himachal Pradesh | sí |  |
| HP 23 | prefix | alphanumeric | Ghumarwin | Himachal Pradesh | sí |  |
| HP 24 | prefix | alphanumeric | Bilaspur | Himachal Pradesh | sí |  |
| HP 25 | prefix | alphanumeric | Kalpa | Himachal Pradesh | sí |  |
| HP 26 | prefix | alphanumeric | Nichar, Bhaba Nagar | Himachal Pradesh | sí |  |
| HP 27 | prefix | alphanumeric | Pooh | Himachal Pradesh | sí |  |
| HP 28 | prefix | alphanumeric | Sarkaghat | Himachal Pradesh | sí |  |
| HP 29 | prefix | alphanumeric | Jogindernagar | Himachal Pradesh | sí |  |
| HP 30 | prefix | alphanumeric | Karsog | Himachal Pradesh | sí |  |
| HP 31 | prefix | alphanumeric | Sundernagar | Himachal Pradesh | sí |  |
| HP 32 | prefix | alphanumeric | Gohar, Mandi | Himachal Pradesh | sí |  |
| HP 33 | prefix | alphanumeric | Mandi | Himachal Pradesh | sí |  |
| HP 33AA | prefix | alphanumeric | Kotli | Himachal Pradesh | sí |  |
| HP 34 | prefix | alphanumeric | Kullu | Himachal Pradesh | sí |  |
| HP 35 | prefix | alphanumeric | Anni, Kullu | Himachal Pradesh | sí |  |
| HP 35AA | prefix | alphanumeric | Nirmand | Himachal Pradesh | sí |  |
| HP 36 | prefix | alphanumeric | Dehra | Himachal Pradesh | sí |  |
| HP 37 | prefix | alphanumeric | Palampur | Himachal Pradesh | sí |  |
| HP 38 | prefix | alphanumeric | Nurpur | Himachal Pradesh | sí |  |
| HP 39 | prefix | alphanumeric | Dharamshala | Himachal Pradesh | sí |  |
| HP 40 | prefix | alphanumeric | Kangra | Himachal Pradesh | sí |  |
| HP 41 | prefix | alphanumeric | Kaza | Himachal Pradesh | sí |  |
| HP 42 | prefix | alphanumeric | Keylong | Himachal Pradesh | sí |  |
| HP 43 | prefix | alphanumeric | Udaipur, Lahaul y Spiti | Himachal Pradesh | sí |  |
| HP 44 | prefix | alphanumeric | Churah, Chamba | Himachal Pradesh | sí |  |
| HP 45 | prefix | alphanumeric | Pangi | Himachal Pradesh | sí |  |
| HP 46 | prefix | alphanumeric | Bharmour | Himachal Pradesh | sí |  |
| HP 47 | prefix | alphanumeric | Dalhousie | Himachal Pradesh | sí |  |
| HP 48 | prefix | alphanumeric | Chamba | Himachal Pradesh | sí |  |
| HP 49 | prefix | alphanumeric | Banjar | Himachal Pradesh | sí |  |
| HP 50 | prefix | alphanumeric | Shimla | Himachal Pradesh | sí |  |
| HP 51 | prefix | alphanumeric | Shimla (rural) | Himachal Pradesh | sí |  |
| HP 52 | prefix | alphanumeric | Shimla (rural) | Himachal Pradesh | sí |  |
| HP 52AA | prefix | alphanumeric | Sunni Shimla | Himachal Pradesh | sí |  |
| HP 53 | prefix | alphanumeric | Baijnath | Himachal Pradesh | sí |  |
| HP 54 | prefix | alphanumeric | Jawali | Himachal Pradesh | sí |  |
| HP 55 | prefix | alphanumeric | Nadaun | Himachal Pradesh | sí |  |
| HP 56 | prefix | alphanumeric | Jaisinghpur | Himachal Pradesh | sí |  |
| HP 57 | prefix | alphanumeric | Chowari | Himachal Pradesh | sí |  |
| HP 58 | prefix | alphanumeric | Manali | Himachal Pradesh | sí |  |
| HP 59 | prefix | alphanumeric | Solan | Himachal Pradesh | sí |  |
| HP 60 | prefix | alphanumeric | Hamirpur | Himachal Pradesh | sí |  |
| HP 61 | prefix | alphanumeric | Kullu | Himachal Pradesh | sí |  |
| HP 62 | prefix | alphanumeric | Shimla | Himachal Pradesh | sí |  |
| HP 63 | prefix | alphanumeric | Shimla | Himachal Pradesh | sí |  |
| HP 64 | prefix | alphanumeric | Solan | Himachal Pradesh | sí |  |
| HP 65 | prefix | alphanumeric | Mandi | Himachal Pradesh | sí |  |
| HP 66 | prefix | alphanumeric | Kullu | Himachal Pradesh | sí |  |
| HP 67 | prefix | alphanumeric | Hamirpur | Himachal Pradesh | sí |  |
| HP 68 | prefix | alphanumeric | Kangra, Dharmsala | Himachal Pradesh | sí |  |
| HP 69 | prefix | alphanumeric | Bilaspur | Himachal Pradesh | sí |  |
| HP 70 | prefix | alphanumeric | Bilaspur | Himachal Pradesh | sí |  |
| HP 71 | prefix | alphanumeric | Nahan | Himachal Pradesh | sí |  |
| HP 72 | prefix | alphanumeric | Una | Himachal Pradesh | sí |  |
| HP 73 | prefix | alphanumeric | Chamba | Himachal Pradesh | sí |  |
| HP 74 | prefix | alphanumeric | Bhoranj, Hamirpur | Himachal Pradesh | sí |  |
| HP 75 | prefix | alphanumeric | Jubbal | Himachal Pradesh | sí |  |
| HP 76 | prefix | alphanumeric | Paddhar, Mandi | Himachal Pradesh | sí |  |
| HP 77 | prefix | alphanumeric | Dodra Kawar, Shimla | Himachal Pradesh | sí |  |
| HP 78 | prefix | alphanumeric | Bangana, Una | Himachal Pradesh | sí |  |
| HP 79 | prefix | alphanumeric | Sangrah, Sirmaur | Himachal Pradesh | sí |  |
| HP 80 | prefix | alphanumeric | Haroli, Una | Himachal Pradesh | sí |  |
| HP 81 | prefix | alphanumeric | Salooni | Himachal Pradesh | sí |  |
| HP 82 | prefix | alphanumeric | Balh, Mandi | Himachal Pradesh | sí |  |
| HP 83 | prefix | alphanumeric | Jawalaji, Kangra | Himachal Pradesh | sí |  |
| HP 84 | prefix | alphanumeric | Sujanpur Tihra, Hamirpur | Himachal Pradesh | sí |  |
| HP 85 | prefix | alphanumeric | Shillai, Sirmaur | Himachal Pradesh | sí |  |
| HP 85AA | prefix | alphanumeric | Kaffota, Sirmaur | Himachal Pradesh | sí |  |
| HP 86 | prefix | alphanumeric | Dharampur, Mandi | Himachal Pradesh | sí |  |
| HP 87 | prefix | alphanumeric | Janjehli, Mandi | Himachal Pradesh | sí |  |
| HP 87AA | prefix | alphanumeric | Bali Chowki, Mandi | Himachal Pradesh | sí |  |
| HP 88 | prefix | alphanumeric | Fatehpur, Kangra | Himachal Pradesh | sí |  |
| HP 89 | prefix | alphanumeric | Jhandutta, Bilaspur | Himachal Pradesh | sí |  |
| HP 90 | prefix | alphanumeric | Shahpur, Kangra | Himachal Pradesh | sí |  |
| HP 91 | prefix | alphanumeric | Naina Devi, Swarghat, Bilaspur | Himachal Pradesh | sí |  |
| HP 92 | prefix | alphanumeric | Rampur Bushahr | Himachal Pradesh | sí |  |
| HP 93 | prefix | alphanumeric | Nalagarh | Himachal Pradesh | sí |  |
| HP 94 | prefix | alphanumeric | Nagrota Bagwan | Himachal Pradesh | sí |  |
| HP 95 | prefix | alphanumeric | Kumarsain | Himachal Pradesh | sí |  |
| HP 96 | prefix | alphanumeric | Dheera, Kangra | Himachal Pradesh | sí |  |
| HP 97 | prefix | alphanumeric | Indora | Himachal Pradesh | sí |  |
| HP 98 | prefix | alphanumeric | Kasauli | Himachal Pradesh | sí |  |
| HP 99 | prefix | alphanumeric | Kotkhai | Himachal Pradesh | sí |  |
| HR 01 | prefix | alphanumeric | Ambala | Haryana | sí |  |
| HR 02 | prefix | alphanumeric | Jagadhari | Haryana | sí |  |
| HR 03 | prefix | alphanumeric | Panchkula | Haryana | sí |  |
| HR 04 | prefix | alphanumeric | Naraingarh | Haryana | sí |  |
| HR 05 | prefix | alphanumeric | Karnal | Haryana | sí |  |
| HR 06 | prefix | alphanumeric | Panipat | Haryana | sí |  |
| HR 07 | prefix | alphanumeric | Thanesar | Haryana | sí |  |
| HR 08 | prefix | alphanumeric | Kaithal | Haryana | sí |  |
| HR 09 | prefix | alphanumeric | Guhla | Haryana | sí |  |
| HR 10 | prefix | alphanumeric | Sonipat | Haryana | sí |  |
| HR 11 | prefix | alphanumeric | Gohana | Haryana | sí |  |
| HR 12 | prefix | alphanumeric | Rohtak | Haryana | sí |  |
| HR 13 | prefix | alphanumeric | Bahadurgarh | Haryana | sí |  |
| HR 14 | prefix | alphanumeric | Jhajjar | Haryana | sí |  |
| HR 15 | prefix | alphanumeric | Meham | Haryana | sí |  |
| HR 16 | prefix | alphanumeric | Bhiwani | Haryana | sí |  |
| HR 17 | prefix | alphanumeric | Siwani | Haryana | sí |  |
| HR 18 | prefix | alphanumeric | Loharu | Haryana | sí |  |
| HR 19 | prefix | alphanumeric | Charkhi Dadri | Haryana | sí |  |
| HR 20 | prefix | alphanumeric | Hisar | Haryana | sí |  |
| HR 21 | prefix | alphanumeric | Hansi | Haryana | sí |  |
| HR 22 | prefix | alphanumeric | Fatehabad | Haryana | sí |  |
| HR 23 | prefix | alphanumeric | Tohana, Jakhal Mandi | Haryana | sí |  |
| HR 24 | prefix | alphanumeric | Sirsa | Haryana | sí |  |
| HR 25 | prefix | alphanumeric | Mandi Dabwali | Haryana | sí |  |
| HR 26 | prefix | alphanumeric | Gurugram (Gurugram Norte) | Haryana | sí |  |
| HR 27 | prefix | alphanumeric | Nuh | Haryana | sí |  |
| HR 28 | prefix | alphanumeric | Ferozepur Jhirka | Haryana | sí |  |
| HR 29 | prefix | alphanumeric | Ballabgarh (Faridabad Sur) | Haryana | sí |  |
| HR 30 | prefix | alphanumeric | Palwal | Haryana | sí |  |
| HR 31 | prefix | alphanumeric | Jind | Haryana | sí |  |
| HR 32 | prefix | alphanumeric | Narwana | Haryana | sí |  |
| HR 33 | prefix | alphanumeric | Safidon | Haryana | sí |  |
| HR 34 | prefix | alphanumeric | Mahendragarh | Haryana | sí |  |
| HR 35 | prefix | alphanumeric | Narnaul | Haryana | sí |  |
| HR 36 | prefix | alphanumeric | Rewari | Haryana | sí |  |
| HR 37 | prefix | alphanumeric | Ambala | Haryana | sí |  |
| HR 38 | prefix | alphanumeric | Faridabad | Haryana | sí |  |
| HR 39 | prefix | alphanumeric | Hisar | Haryana | sí |  |
| HR 40 | prefix | alphanumeric | Assandh | Haryana | sí |  |
| HR 41 | prefix | alphanumeric | Pehowa | Haryana | sí |  |
| HR 42 | prefix | alphanumeric | Ganaur | Haryana | sí |  |
| HR 43 | prefix | alphanumeric | Kosli | Haryana | sí |  |
| HR 44 | prefix | alphanumeric | Ellenabad | Haryana | sí |  |
| HR 45 | prefix | alphanumeric | Karnal | Haryana | sí |  |
| HR 46 | prefix | alphanumeric | Rohtak | Haryana | sí |  |
| HR 47 | prefix | alphanumeric | Rewari | Haryana | sí |  |
| HR 48 | prefix | alphanumeric | Tosham | Haryana | sí |  |
| HR 49 | prefix | alphanumeric | Kalka | Haryana | sí |  |
| HR 50 | prefix | alphanumeric | Hodal | Haryana | sí |  |
| HR 51 | prefix | alphanumeric | Faridabad (Faridabad Norte) | Haryana | sí |  |
| HR 52 | prefix | alphanumeric | Hathin | Haryana | sí |  |
| HR 53 | prefix | alphanumeric | Adampur | Haryana | sí |  |
| HR 54 | prefix | alphanumeric | Barara | Haryana | sí |  |
| HR 55 | prefix | alphanumeric | Gurugram | Haryana | sí |  |
| HR 56 | prefix | alphanumeric | Jind | Haryana | sí |  |
| HR 57 | prefix | alphanumeric | Sirsa | Haryana | sí |  |
| HR 58 | prefix | alphanumeric | Yamunanagar | Haryana | sí |  |
| HR 59 | prefix | alphanumeric | Ratia | Haryana | sí |  |
| HR 60 | prefix | alphanumeric | Samalkha | Haryana | sí |  |
| HR 61 | prefix | alphanumeric | Bhiwani | Haryana | sí |  |
| HR 62 | prefix | alphanumeric | Fatehabad | Haryana | sí |  |
| HR 63 | prefix | alphanumeric | Jhajjar | Haryana | sí |  |
| HR 64 | prefix | alphanumeric | Kaithal | Haryana | sí |  |
| HR 65 | prefix | alphanumeric | Kurukshetra | Haryana | sí |  |
| HR 66 | prefix | alphanumeric | Narnaul | Haryana | sí |  |
| HR 67 | prefix | alphanumeric | Panipat | Haryana | sí |  |
| HR 68 | prefix | alphanumeric | Panchkula | Haryana | sí |  |
| HR 69 | prefix | alphanumeric | Sonipat | Haryana | sí |  |
| HR 71 | prefix | alphanumeric | Bilaspur | Haryana | sí |  |
| HR 72 | prefix | alphanumeric | Sohna | Haryana | sí |  |
| HR 73 | prefix | alphanumeric | Palwal | Haryana | sí |  |
| HR 74 | prefix | alphanumeric | Nuh | Haryana | sí |  |
| HR 75 | prefix | alphanumeric | Indri | Haryana | sí |  |
| HR 76 | prefix | alphanumeric | Pataudi | Haryana | sí |  |
| HR 77 | prefix | alphanumeric | Beri | Haryana | sí |  |
| HR 78 | prefix | alphanumeric | Shahabad Markanda | Haryana | sí |  |
| HR 79 | prefix | alphanumeric | Kharkhoda | Haryana | sí |  |
| HR 80 | prefix | alphanumeric | Barwala | Haryana | sí |  |
| HR 81 | prefix | alphanumeric | Bawal | Haryana | sí |  |
| HR 82 | prefix | alphanumeric | Kanina | Haryana | sí |  |
| HR 83 | prefix | alphanumeric | Kalayat | Haryana | sí |  |
| HR 84 | prefix | alphanumeric | Charkhi Dadri | Haryana | sí |  |
| HR 85 | prefix | alphanumeric | Ambala Cantt | Haryana | sí |  |
| HR 86 | prefix | alphanumeric | Narnaund | Haryana | sí |  |
| HR 87 | prefix | alphanumeric | Badkhal (Faridabad Oeste) | Haryana | sí |  |
| HR 88 | prefix | alphanumeric | Badhra | Haryana | sí |  |
| HR 89 | prefix | alphanumeric | Badli | Haryana | sí |  |
| HR 90 | prefix | alphanumeric | Uchana | Haryana | sí |  |
| HR 91 | prefix | alphanumeric | Gharaunda | Haryana | sí |  |
| HR 92 | prefix | alphanumeric | Radaur | Haryana | sí |  |
| HR 93 | prefix | alphanumeric | Punhana | Haryana | sí |  |
| HR 94 | prefix | alphanumeric | Kalanwali | Haryana | sí |  |
| HR 95 | prefix | alphanumeric | Sampla | Haryana | sí |  |
| HR 96 | prefix | alphanumeric | Taoru | Haryana | sí |  |
| HR 97 | prefix | alphanumeric | Ladwa | Haryana | sí |  |
| HR 98 | prefix | alphanumeric | Badshahpur (Gurugram Sur) | Haryana | sí |  |
| JH 01 | prefix | alphanumeric | Ranchi | Jharkhand | sí |  |
| JH 02 | prefix | alphanumeric | Hazaribagh | Jharkhand | sí |  |
| JH 03 | prefix | alphanumeric | Daltonganj | Jharkhand | sí |  |
| JH 04 | prefix | alphanumeric | Dumka | Jharkhand | sí |  |
| JH 05 | prefix | alphanumeric | Jamshedpur | Jharkhand | sí |  |
| JH 06 | prefix | alphanumeric | Chaibasa | Jharkhand | sí |  |
| JH 07 | prefix | alphanumeric | Gumla | Jharkhand | sí |  |
| JH 08 | prefix | alphanumeric | Lohardaga | Jharkhand | sí |  |
| JH 09 | prefix | alphanumeric | Bokaro | Jharkhand | sí |  |
| JH 10 | prefix | alphanumeric | Dhanbad | Jharkhand | sí |  |
| JH 11 | prefix | alphanumeric | Giridih | Jharkhand | sí |  |
| JH 12 | prefix | alphanumeric | Koderma | Jharkhand | sí |  |
| JH 13 | prefix | alphanumeric | Chatra | Jharkhand | sí |  |
| JH 14 | prefix | alphanumeric | Garhwa | Jharkhand | sí |  |
| JH 15 | prefix | alphanumeric | Deoghar | Jharkhand | sí |  |
| JH 16 | prefix | alphanumeric | Pakur | Jharkhand | sí |  |
| JH 17 | prefix | alphanumeric | Godda | Jharkhand | sí |  |
| JH 18 | prefix | alphanumeric | Sahibganj | Jharkhand | sí |  |
| JH 19 | prefix | alphanumeric | Latehar | Jharkhand | sí |  |
| JH 20 | prefix | alphanumeric | Simdega | Jharkhand | sí |  |
| JH 21 | prefix | alphanumeric | Jamtara | Jharkhand | sí |  |
| JH 22 | prefix | alphanumeric | Seraikela Kharsawan | Jharkhand | sí |  |
| JH 23 | prefix | alphanumeric | Khunti | Jharkhand | sí |  |
| JH 24 | prefix | alphanumeric | Ramgarh | Jharkhand | sí |  |
| JK 01 | prefix | alphanumeric | Srinagar | Jammu y Cachemira | sí | Jammu y Cachemira está administrado por la India como territorio de la Unión; Pakistán y China reclaman partes del territorio. |
| JK 02 | prefix | alphanumeric | Jammu | Jammu y Cachemira | sí | Jammu y Cachemira está administrado por la India como territorio de la Unión; Pakistán y China reclaman partes del territorio. |
| JK 03 | prefix | alphanumeric | Anantnag | Jammu y Cachemira | sí | Jammu y Cachemira está administrado por la India como territorio de la Unión; Pakistán y China reclaman partes del territorio. |
| JK 04 | prefix | alphanumeric | Budgam | Jammu y Cachemira | sí | Jammu y Cachemira está administrado por la India como territorio de la Unión; Pakistán y China reclaman partes del territorio. |
| JK 05 | prefix | alphanumeric | Baramulla | Jammu y Cachemira | sí | Jammu y Cachemira está administrado por la India como territorio de la Unión; Pakistán y China reclaman partes del territorio. |
| JK 06 | prefix | alphanumeric | Doda | Jammu y Cachemira | sí | Jammu y Cachemira está administrado por la India como territorio de la Unión; Pakistán y China reclaman partes del territorio. |
| JK 07 | prefix | alphanumeric | Kargil | Jammu y Cachemira | no | Histórico hasta la creación del territorio de la Unión de Ladakh; sucesor LA 01. Jammu y Cachemira está administrado por la India como territorio de la Unión; Pakistán y China reclaman partes del territorio. |
| JK 08 | prefix | alphanumeric | Lakhanpur, Kathua | Jammu y Cachemira | sí | Jammu y Cachemira está administrado por la India como territorio de la Unión; Pakistán y China reclaman partes del territorio. |
| JK 09 | prefix | alphanumeric | Kupwara | Jammu y Cachemira | sí | Jammu y Cachemira está administrado por la India como territorio de la Unión; Pakistán y China reclaman partes del territorio. |
| JK 10 | prefix | alphanumeric | Leh | Jammu y Cachemira | no | Histórico hasta la creación del territorio de la Unión de Ladakh; sucesor LA 02. Jammu y Cachemira está administrado por la India como territorio de la Unión; Pakistán y China reclaman partes del territorio. |
| JK 11 | prefix | alphanumeric | Rajouri | Jammu y Cachemira | sí | Jammu y Cachemira está administrado por la India como territorio de la Unión; Pakistán y China reclaman partes del territorio. |
| JK 12 | prefix | alphanumeric | Poonch | Jammu y Cachemira | sí | Jammu y Cachemira está administrado por la India como territorio de la Unión; Pakistán y China reclaman partes del territorio. |
| JK 13 | prefix | alphanumeric | Pulwama | Jammu y Cachemira | sí | Jammu y Cachemira está administrado por la India como territorio de la Unión; Pakistán y China reclaman partes del territorio. |
| JK 14 | prefix | alphanumeric | Udhampur | Jammu y Cachemira | sí | Jammu y Cachemira está administrado por la India como territorio de la Unión; Pakistán y China reclaman partes del territorio. |
| JK 15 | prefix | alphanumeric | Bandipora | Jammu y Cachemira | sí | Jammu y Cachemira está administrado por la India como territorio de la Unión; Pakistán y China reclaman partes del territorio. |
| JK 16 | prefix | alphanumeric | Ganderbal | Jammu y Cachemira | sí | Jammu y Cachemira está administrado por la India como territorio de la Unión; Pakistán y China reclaman partes del territorio. |
| JK 17 | prefix | alphanumeric | Kishtwar | Jammu y Cachemira | sí | Jammu y Cachemira está administrado por la India como territorio de la Unión; Pakistán y China reclaman partes del territorio. |
| JK 18 | prefix | alphanumeric | Kulgam | Jammu y Cachemira | sí | Jammu y Cachemira está administrado por la India como territorio de la Unión; Pakistán y China reclaman partes del territorio. |
| JK 19 | prefix | alphanumeric | Ramban | Jammu y Cachemira | sí | Jammu y Cachemira está administrado por la India como territorio de la Unión; Pakistán y China reclaman partes del territorio. |
| JK 20 | prefix | alphanumeric | Reasi | Jammu y Cachemira | sí | Jammu y Cachemira está administrado por la India como territorio de la Unión; Pakistán y China reclaman partes del territorio. |
| JK 21 | prefix | alphanumeric | Samba | Jammu y Cachemira | sí | Jammu y Cachemira está administrado por la India como territorio de la Unión; Pakistán y China reclaman partes del territorio. |
| JK 22 | prefix | alphanumeric | Shopian | Jammu y Cachemira | sí | Jammu y Cachemira está administrado por la India como territorio de la Unión; Pakistán y China reclaman partes del territorio. |
| KA 01 | prefix | alphanumeric | Bengaluru Centro, HSR Layout (anteriormente ubicado en Koramangala) | Karnataka | sí |  |
| KA 02 | prefix | alphanumeric | Bengaluru Oeste, Rajajinagar | Karnataka | sí |  |
| KA 03 | prefix | alphanumeric | Bengaluru Este, Kasturinagar (anteriormente ubicado en Indiranagar) | Karnataka | sí |  |
| KA 04 | prefix | alphanumeric | Bengaluru Norte, Yeshwantpur | Karnataka | sí |  |
| KA 05 | prefix | alphanumeric | Bengaluru Sur, Jayaprakash Nagara (anteriormente ubicado en Jayanagar) | Karnataka | sí |  |
| KA 06 | prefix | alphanumeric | Tumakuru | Karnataka | sí |  |
| KA 07 | prefix | alphanumeric | Kolar | Karnataka | sí |  |
| KA 08 | prefix | alphanumeric | Kolar (región de KGF) | Karnataka | sí |  |
| KA 10 | prefix | alphanumeric | Chamarajanagar | Karnataka | sí |  |
| KA 11 | prefix | alphanumeric | Mandya | Karnataka | sí |  |
| KA 12 | prefix | alphanumeric | Madikeri | Karnataka | sí |  |
| KA 13 | prefix | alphanumeric | Hassan | Karnataka | sí |  |
| KA 14 | prefix | alphanumeric | Shivamogga | Karnataka | sí |  |
| KA 15 | prefix | alphanumeric | Sagara | Karnataka | sí |  |
| KA 16 | prefix | alphanumeric | Chitradurga | Karnataka | sí |  |
| KA 17 | prefix | alphanumeric | Davanagere | Karnataka | sí |  |
| KA 18 | prefix | alphanumeric | Chikkamagaluru | Karnataka | sí |  |
| KA 19 | prefix | alphanumeric | Mangaluru | Karnataka | sí |  |
| KA 20 | prefix | alphanumeric | Udupi | Karnataka | sí |  |
| KA 21 | prefix | alphanumeric | Puttur | Karnataka | sí |  |
| KA 22 | prefix | alphanumeric | Belagavi | Karnataka | sí |  |
| KA 23 | prefix | alphanumeric | Chikkodi | Karnataka | sí |  |
| KA 24 | prefix | alphanumeric | Bailhongal | Karnataka | sí |  |
| KA 25 | prefix | alphanumeric | Dharwad | Karnataka | sí |  |
| KA 26 | prefix | alphanumeric | Gadag | Karnataka | sí |  |
| KA 27 | prefix | alphanumeric | Haveri | Karnataka | sí |  |
| KA 28 | prefix | alphanumeric | Vijayapura | Karnataka | sí |  |
| KA 29 | prefix | alphanumeric | Bagalkote | Karnataka | sí |  |
| KA 30 | prefix | alphanumeric | Karwar | Karnataka | sí |  |
| KA 31 | prefix | alphanumeric | Sirsi | Karnataka | sí |  |
| KA 32 | prefix | alphanumeric | Kalaburagi | Karnataka | sí |  |
| KA 33 | prefix | alphanumeric | Yadgir | Karnataka | sí |  |
| KA 34 | prefix | alphanumeric | Ballari | Karnataka | sí |  |
| KA 35 | prefix | alphanumeric | Hosapete | Karnataka | sí |  |
| KA 36 | prefix | alphanumeric | Raichur | Karnataka | sí |  |
| KA 37 | prefix | alphanumeric | Koppal | Karnataka | sí |  |
| KA 38 | prefix | alphanumeric | Bidar | Karnataka | sí |  |
| KA 39 | prefix | alphanumeric | Bhalki | Karnataka | sí |  |
| KA 40 | prefix | alphanumeric | Chikkaballapura | Karnataka | sí |  |
| KA 41 | prefix | alphanumeric | Jnana Bharathi (suburbios occidentales de Bengaluru) | Karnataka | sí |  |
| KA 42 | prefix | alphanumeric | Ramanagara | Karnataka | sí |  |
| KA 43 | prefix | alphanumeric | Devanahalli | Karnataka | sí |  |
| KA 44 | prefix | alphanumeric | Tiptur | Karnataka | sí |  |
| KA 45 | prefix | alphanumeric | Hunsur | Karnataka | sí |  |
| KA 46 | prefix | alphanumeric | Sakleshpura, distrito de Hassan | Karnataka | sí |  |
| KA 47 | prefix | alphanumeric | Honnavar, distrito de Uttara Kannada | Karnataka | sí |  |
| KA 48 | prefix | alphanumeric | Jamkhandi, distrito de Bagalkote | Karnataka | sí |  |
| KA 49 | prefix | alphanumeric | Gokak, distrito de Belagavi | Karnataka | sí |  |
| KA 50 | prefix | alphanumeric | Yelahanka, Bengaluru (suburbios septentrionales de Bengaluru) | Karnataka | sí |  |
| KA 51 | prefix | alphanumeric | Electronic City, Bengaluru (suburbios meridionales de Bengaluru) | Karnataka | sí |  |
| KA 52 | prefix | alphanumeric | Nelamangala, distrito de Bengaluru Rural | Karnataka | sí |  |
| KA 53 | prefix | alphanumeric | Krishnarajapuram, Bengaluru (suburbios orientales de Bengaluru) | Karnataka | sí |  |
| KA 54 | prefix | alphanumeric | Nagamangala, distrito de Mandya | Karnataka | sí |  |
| KA 55 | prefix | alphanumeric | Mysuru Este | Karnataka | sí |  |
| KA 56 | prefix | alphanumeric | Basavakalyan, distrito de Bidar | Karnataka | sí |  |
| KA 57 | prefix | alphanumeric | Shantinagara, autobuses de KSRTC y BMTC | Karnataka | sí |  |
| KA 59 | prefix | alphanumeric | Chandapura, distrito de Bengaluru Urban | Karnataka | sí |  |
| KA 63 | prefix | alphanumeric | Dharwad Este | Karnataka | sí |  |
| KA 64 | prefix | alphanumeric | Madhugiri, distrito de Tumkur | Karnataka | sí |  |
| KA 65 | prefix | alphanumeric | Dandeli, distrito de Uttara Kannada | Karnataka | sí |  |
| KA 66 | prefix | alphanumeric | Tarikere, distrito de Chikkamagaluru | Karnataka | sí |  |
| KA 67 | prefix | alphanumeric | Chintamani, distrito de Chikkaballapura | Karnataka | sí |  |
| KA 68 | prefix | alphanumeric | Ranebennur, distrito de Haveri | Karnataka | sí |  |
| KA 69 | prefix | alphanumeric | Ramdurg, distrito de Belagavi | Karnataka | sí |  |
| KA 70 | prefix | alphanumeric | Bantwal, distrito de Dakshina Kannada | Karnataka | sí |  |
| KA 71 | prefix | alphanumeric | Athani, distrito de Belagavi | Karnataka | sí |  |
| KL 01 | prefix | alphanumeric | Thiruvananthapuram | Kerala | sí |  |
| KL 02 | prefix | alphanumeric | Kollam | Kerala | sí |  |
| KL 03 | prefix | alphanumeric | Pathanamthitta | Kerala | sí |  |
| KL 04 | prefix | alphanumeric | Alappuzha | Kerala | sí |  |
| KL 05 | prefix | alphanumeric | Kottayam | Kerala | sí |  |
| KL 06 | prefix | alphanumeric | Idukki | Kerala | sí |  |
| KL 07 | prefix | alphanumeric | Kochi, distrito de Ernakulam | Kerala | sí |  |
| KL 08 | prefix | alphanumeric | Thrissur | Kerala | sí |  |
| KL 09 | prefix | alphanumeric | Palakkad | Kerala | sí |  |
| KL 10 | prefix | alphanumeric | Malappuram (parte de los taluks de Ernad, Perintalmanna y Tirur) | Kerala | sí |  |
| KL 11 | prefix | alphanumeric | Kozhikode | Kerala | sí |  |
| KL 12 | prefix | alphanumeric | Kalpetta, distrito de Wayanad | Kerala | sí |  |
| KL 13 | prefix | alphanumeric | Kannur | Kerala | sí |  |
| KL 14 | prefix | alphanumeric | Kasaragod | Kerala | sí |  |
| KL 16 | prefix | alphanumeric | Attingal, distrito de Thiruvananthapuram | Kerala | sí |  |
| KL 17 | prefix | alphanumeric | Muvattupuzha, distrito de Ernakulam | Kerala | sí |  |
| KL 18 | prefix | alphanumeric | Vadakara, distrito de Kozhikode | Kerala | sí |  |
| KL 19 | prefix | alphanumeric | Parassala, distrito de Thiruvananthapuram | Kerala | sí |  |
| KL 20 | prefix | alphanumeric | Neyyattinkara, distrito de Thiruvananthapuram | Kerala | sí |  |
| KL 21 | prefix | alphanumeric | Nedumangad, distrito de Thiruvananthapuram | Kerala | sí |  |
| KL 22 | prefix | alphanumeric | Kazhakkoottam, Thiruvananthapuram | Kerala | sí |  |
| KL 23 | prefix | alphanumeric | Karunagappalli, distrito de Kollam | Kerala | sí |  |
| KL 24 | prefix | alphanumeric | Kottarakkara, distrito de Kollam | Kerala | sí |  |
| KL 25 | prefix | alphanumeric | Punalur, distrito de Kollam | Kerala | sí |  |
| KL 26 | prefix | alphanumeric | Adoor, distrito de Pathanamthitta | Kerala | sí |  |
| KL 27 | prefix | alphanumeric | Tiruvalla, distrito de Pathanamthitta | Kerala | sí |  |
| KL 28 | prefix | alphanumeric | Mallappally, distrito de Pathanamthitta | Kerala | sí |  |
| KL 29 | prefix | alphanumeric | Kayamkulam, distrito de Alappuzha | Kerala | sí |  |
| KL 30 | prefix | alphanumeric | Chengannur, distrito de Alappuzha | Kerala | sí |  |
| KL 31 | prefix | alphanumeric | Mavelikkara, distrito de Alappuzha | Kerala | sí |  |
| KL 32 | prefix | alphanumeric | Cherthala, distrito de Alappuzha | Kerala | sí |  |
| KL 33 | prefix | alphanumeric | Changanassery, distrito de Kottayam | Kerala | sí |  |
| KL 34 | prefix | alphanumeric | Kanjirapalli, distrito de Kottayam | Kerala | sí |  |
| KL 35 | prefix | alphanumeric | Pala, distrito de Kottayam | Kerala | sí |  |
| KL 36 | prefix | alphanumeric | Vaikom, distrito de Kottayam | Kerala | sí |  |
| KL 37 | prefix | alphanumeric | Vandiperiyar, distrito de Idukki | Kerala | sí |  |
| KL 38 | prefix | alphanumeric | Thodupuzha, distrito de Idukki | Kerala | sí |  |
| KL 39 | prefix | alphanumeric | Thripunithura, distrito de Ernakulam | Kerala | sí |  |
| KL 40 | prefix | alphanumeric | Perumbavoor, distrito de Ernakulam | Kerala | sí |  |
| KL 41 | prefix | alphanumeric | Aluva, distrito de Ernakulam | Kerala | sí |  |
| KL 42 | prefix | alphanumeric | North Paravur, distrito de Ernakulam | Kerala | sí |  |
| KL 43 | prefix | alphanumeric | Fort Kochi y Mattancherry, distrito de Ernakulam | Kerala | sí |  |
| KL 44 | prefix | alphanumeric | Kothamangalam, distrito de Ernakulam | Kerala | sí |  |
| KL 45 | prefix | alphanumeric | Irinjalakuda, distrito de Thrissur | Kerala | sí |  |
| KL 46 | prefix | alphanumeric | Guruvayur, distrito de Thrissur | Kerala | sí |  |
| KL 47 | prefix | alphanumeric | Kodungallur, distrito de Thrissur | Kerala | sí |  |
| KL 48 | prefix | alphanumeric | Wadakkancherry, distrito de Thrissur | Kerala | sí |  |
| KL 49 | prefix | alphanumeric | Alathur, distrito de Palakkad | Kerala | sí |  |
| KL 50 | prefix | alphanumeric | Mannarkkad, distrito de Palakkad | Kerala | sí |  |
| KL 51 | prefix | alphanumeric | Ottapalam, distrito de Palakkad | Kerala | sí |  |
| KL 52 | prefix | alphanumeric | Pattambi, distrito de Palakkad | Kerala | sí |  |
| KL 53 | prefix | alphanumeric | Perinthalmanna, distrito de Malappuram | Kerala | sí |  |
| KL 54 | prefix | alphanumeric | Ponnani, distrito de Malappuram | Kerala | sí |  |
| KL 55 | prefix | alphanumeric | Tirur, distrito de Malappuram | Kerala | sí |  |
| KL 56 | prefix | alphanumeric | Koyilandy, distrito de Kozhikode | Kerala | sí |  |
| KL 57 | prefix | alphanumeric | Koduvally, distrito de Kozhikode | Kerala | sí |  |
| KL 58 | prefix | alphanumeric | Thalassery, distrito de Kannur | Kerala | sí |  |
| KL 59 | prefix | alphanumeric | Taliparamba, distrito de Kannur | Kerala | sí |  |
| KL 60 | prefix | alphanumeric | Kanhangad, distrito de Kasargod | Kerala | sí |  |
| KL 61 | prefix | alphanumeric | Kunnathur, distrito de Kollam | Kerala | sí |  |
| KL 62 | prefix | alphanumeric | Ranni, distrito de Pathanamthitta | Kerala | sí |  |
| KL 63 | prefix | alphanumeric | Angamaly, distrito de Ernakulam | Kerala | sí |  |
| KL 64 | prefix | alphanumeric | Chalakkudy, distrito de Thrissur | Kerala | sí |  |
| KL 65 | prefix | alphanumeric | Tirurangadi, distrito de Malappuram | Kerala | sí |  |
| KL 66 | prefix | alphanumeric | Kuttanad, distrito de Alappuzha | Kerala | sí |  |
| KL 67 | prefix | alphanumeric | Uzhavoor, distrito de Kottayam | Kerala | sí |  |
| KL 68 | prefix | alphanumeric | Devikulam, distrito de Idukki | Kerala | sí |  |
| KL 69 | prefix | alphanumeric | Udumbanchola, distrito de Idukki | Kerala | sí |  |
| KL 70 | prefix | alphanumeric | Chittur, distrito de Palakkad | Kerala | sí |  |
| KL 71 | prefix | alphanumeric | Nilambur, distrito de Malappuram | Kerala | sí |  |
| KL 72 | prefix | alphanumeric | Mananthavady, distrito de Wayanad | Kerala | sí |  |
| KL 73 | prefix | alphanumeric | Sulthan Bathery, distrito de Wayanad | Kerala | sí |  |
| KL 74 | prefix | alphanumeric | Kattakada, distrito de Thiruvananthapuram | Kerala | sí |  |
| KL 75 | prefix | alphanumeric | Thriprayar, distrito de Thrissur | Kerala | sí |  |
| KL 76 | prefix | alphanumeric | Nanmanda, distrito de Kozhikode | Kerala | sí |  |
| KL 77 | prefix | alphanumeric | Perambra, distrito de Kozhikode | Kerala | sí |  |
| KL 78 | prefix | alphanumeric | Iritty, distrito de Kannur | Kerala | sí |  |
| KL 79 | prefix | alphanumeric | Vellarikundu, distrito de Kasargod | Kerala | sí |  |
| KL 80 | prefix | alphanumeric | Pathanapuram, distrito de Kollam | Kerala | sí |  |
| KL 81 | prefix | alphanumeric | Varkala, distrito de Thiruvananthapuram | Kerala | sí |  |
| KL 82 | prefix | alphanumeric | Chadayamangalam, distrito de Kollam | Kerala | sí |  |
| KL 83 | prefix | alphanumeric | Konni, distrito de Pathanamthitta | Kerala | sí |  |
| KL 84 | prefix | alphanumeric | Kondotty, distrito de Malappuram | Kerala | sí |  |
| KL 85 | prefix | alphanumeric | Ramanattukara-Feroke, distrito de Kozhikode | Kerala | sí |  |
| KL 86 | prefix | alphanumeric | Payyannur, distrito de Kannur | Kerala | sí |  |
| LA 01 | prefix | alphanumeric | Kargil, Padum y Dras | Ladakh | sí | Antes JK 07 para Kargil. Ladakh está administrado por la India como territorio de la Unión; Pakistán y China reclaman partes del territorio. |
| LA 02 | prefix | alphanumeric | Leh, Nyoma, Diskit y Khalatse | Ladakh | sí | Antes JK 10 para Leh. Ladakh está administrado por la India como territorio de la Unión; Pakistán y China reclaman partes del territorio. |
| LD 01 | prefix | alphanumeric | Kavaratti | Lakshadweep | sí |  |
| LD 02 | prefix | alphanumeric | Agatti | Lakshadweep | sí |  |
| LD 03 | prefix | alphanumeric | Amini | Lakshadweep | sí |  |
| LD 04 | prefix | alphanumeric | Androth | Lakshadweep | sí |  |
| LD 05 | prefix | alphanumeric | Kadmat | Lakshadweep | sí |  |
| LD 06 | prefix | alphanumeric | Kiltan | Lakshadweep | sí |  |
| LD 07 | prefix | alphanumeric | Kalpeni | Lakshadweep | sí |  |
| LD 08 | prefix | alphanumeric | Kalpeni | Lakshadweep | sí |  |
| LD 09 | prefix | alphanumeric | Minicoy | Lakshadweep | sí |  |
| MH 01 | prefix | alphanumeric | Mumbai Centro (Tardeo) | Maharashtra | sí |  |
| MH 02 | prefix | alphanumeric | Mumbai Oeste (Andheri) | Maharashtra | sí |  |
| MH 03 | prefix | alphanumeric | Mumbai Este (Wadala) | Maharashtra | sí |  |
| MH 04 | prefix | alphanumeric | Thane | Maharashtra | sí |  |
| MH 05 | prefix | alphanumeric | Kalyan | Maharashtra | sí |  |
| MH 06 | prefix | alphanumeric | Raigad | Maharashtra | sí |  |
| MH 07 | prefix | alphanumeric | Sindhudurg | Maharashtra | sí |  |
| MH 08 | prefix | alphanumeric | Ratnagiri | Maharashtra | sí |  |
| MH 09 | prefix | alphanumeric | Kolhapur | Maharashtra | sí |  |
| MH 10 | prefix | alphanumeric | Sangli | Maharashtra | sí |  |
| MH 11 | prefix | alphanumeric | Satara | Maharashtra | sí |  |
| MH 12 | prefix | alphanumeric | Pune | Maharashtra | sí | Serie agotada; se asignó MH 61 para la misma jurisdicción. |
| MH 13 | prefix | alphanumeric | Solapur | Maharashtra | sí |  |
| MH 14 | prefix | alphanumeric | Pimpri-Chinchwad | Maharashtra | sí |  |
| MH 15 | prefix | alphanumeric | Nashik | Maharashtra | sí |  |
| MH 16 | prefix | alphanumeric | Ahmednagar | Maharashtra | sí |  |
| MH 17 | prefix | alphanumeric | Shrirampur | Maharashtra | sí |  |
| MH 18 | prefix | alphanumeric | Dhule | Maharashtra | sí |  |
| MH 19 | prefix | alphanumeric | Jalgaon | Maharashtra | sí |  |
| MH 20 | prefix | alphanumeric | Chhatrapati Sambhajinagar | Maharashtra | sí |  |
| MH 21 | prefix | alphanumeric | Jalna | Maharashtra | sí |  |
| MH 22 | prefix | alphanumeric | Parbhani | Maharashtra | sí |  |
| MH 23 | prefix | alphanumeric | Beed | Maharashtra | sí |  |
| MH 24 | prefix | alphanumeric | Latur | Maharashtra | sí |  |
| MH 25 | prefix | alphanumeric | Dharashiv | Maharashtra | sí |  |
| MH 26 | prefix | alphanumeric | Nanded | Maharashtra | sí |  |
| MH 27 | prefix | alphanumeric | Amravati | Maharashtra | sí |  |
| MH 28 | prefix | alphanumeric | Buldhana | Maharashtra | sí |  |
| MH 29 | prefix | alphanumeric | Yavatmal | Maharashtra | sí |  |
| MH 30 | prefix | alphanumeric | Akola | Maharashtra | sí |  |
| MH 31 | prefix | alphanumeric | Nagpur Oeste | Maharashtra | sí |  |
| MH 32 | prefix | alphanumeric | Wardha | Maharashtra | sí |  |
| MH 33 | prefix | alphanumeric | Gadchiroli | Maharashtra | sí |  |
| MH 34 | prefix | alphanumeric | Chandrapur | Maharashtra | sí |  |
| MH 35 | prefix | alphanumeric | Gondia | Maharashtra | sí |  |
| MH 36 | prefix | alphanumeric | Bhandara | Maharashtra | sí |  |
| MH 37 | prefix | alphanumeric | Washim | Maharashtra | sí |  |
| MH 38 | prefix | alphanumeric | Hingoli | Maharashtra | sí |  |
| MH 39 | prefix | alphanumeric | Nandurbar | Maharashtra | sí |  |
| MH 40 | prefix | alphanumeric | Nagpur rural | Maharashtra | sí |  |
| MH 41 | prefix | alphanumeric | Malegaon | Maharashtra | sí |  |
| MH 42 | prefix | alphanumeric | Baramati | Maharashtra | sí |  |
| MH 43 | prefix | alphanumeric | Navi Mumbai | Maharashtra | sí |  |
| MH 44 | prefix | alphanumeric | Ambajogai | Maharashtra | sí |  |
| MH 45 | prefix | alphanumeric | Akluj | Maharashtra | sí |  |
| MH 46 | prefix | alphanumeric | Panvel | Maharashtra | sí |  |
| MH 47 | prefix | alphanumeric | Mumbai Norte (Borivali) | Maharashtra | sí |  |
| MH 48 | prefix | alphanumeric | Vasai | Maharashtra | sí |  |
| MH 49 | prefix | alphanumeric | Nagpur Este | Maharashtra | sí |  |
| MH 50 | prefix | alphanumeric | Karad | Maharashtra | sí |  |
| MH 51 | prefix | alphanumeric | Ichalkaranji | Maharashtra | sí |  |
| MH 52 | prefix | alphanumeric | Chalisgaon | Maharashtra | sí |  |
| MH 53 | prefix | alphanumeric | Phaltan | Maharashtra | sí |  |
| MH 54 | prefix | alphanumeric | Bhadgaon | Maharashtra | sí |  |
| MH 55 | prefix | alphanumeric | Udgir | Maharashtra | sí |  |
| MH 56 | prefix | alphanumeric | Khamgaon | Maharashtra | sí |  |
| MH 57 | prefix | alphanumeric | Vaijapur | Maharashtra | sí |  |
| MH 58 | prefix | alphanumeric | Mira-Bhayandar | Maharashtra | sí |  |
| MH 59 | prefix | alphanumeric | Jat | Maharashtra | sí |  |
| MH 60 | prefix | alphanumeric | Palghar | Maharashtra | sí |  |
| MH 61 | prefix | alphanumeric | Pune (nuevo) | Maharashtra | sí |  |
| ML 04 | prefix | alphanumeric | Jowai | Meghalaya | sí |  |
| ML 05 | prefix | alphanumeric | Shillong | Meghalaya | sí |  |
| ML 06 | prefix | alphanumeric | Nongstoin | Meghalaya | sí |  |
| ML 07 | prefix | alphanumeric | William Nagar | Meghalaya | sí |  |
| ML 08 | prefix | alphanumeric | Tura | Meghalaya | sí |  |
| ML 09 | prefix | alphanumeric | Baghmara | Meghalaya | sí |  |
| ML 10 | prefix | alphanumeric | Nongpoh | Meghalaya | sí |  |
| ML 11 | prefix | alphanumeric | Khliehriat | Meghalaya | sí | East Jaintia Hills. No figura en la lista de Wikipedia en inglés; trafficchallan remite a megtransport.gov.in y vehiclesdb, a una fuente administrativa. |
| MN 01 | prefix | alphanumeric | Imphal Oeste | Manipur | sí |  |
| MN 02 | prefix | alphanumeric | Churachandpur | Manipur | sí |  |
| MN 03 | prefix | alphanumeric | Kangpokpi | Manipur | sí |  |
| MN 04 | prefix | alphanumeric | Thoubal | Manipur | sí |  |
| MN 05 | prefix | alphanumeric | Bishnupur | Manipur | sí |  |
| MN 06 | prefix | alphanumeric | Imphal Este | Manipur | sí |  |
| MN 07 | prefix | alphanumeric | Ukhrul | Manipur | sí |  |
| MN 08 | prefix | alphanumeric | Senapati | Manipur | sí |  |
| MP 04 | prefix | alphanumeric | Bhopal | Madhya Pradesh | sí |  |
| MP 05 | prefix | alphanumeric | Hoshangabad | Madhya Pradesh | sí |  |
| MP 06 | prefix | alphanumeric | Morena | Madhya Pradesh | sí |  |
| MP 07 | prefix | alphanumeric | Gwalior | Madhya Pradesh | sí |  |
| MP 08 | prefix | alphanumeric | Guna | Madhya Pradesh | sí |  |
| MP 09 | prefix | alphanumeric | Indore | Madhya Pradesh | sí |  |
| MP 10 | prefix | alphanumeric | Khargone | Madhya Pradesh | sí |  |
| MP 11 | prefix | alphanumeric | Dhar | Madhya Pradesh | sí |  |
| MP 12 | prefix | alphanumeric | Khandwa | Madhya Pradesh | sí |  |
| MP 13 | prefix | alphanumeric | Ujjain | Madhya Pradesh | sí |  |
| MP 14 | prefix | alphanumeric | Mandsaur | Madhya Pradesh | sí |  |
| MP 15 | prefix | alphanumeric | Sagar | Madhya Pradesh | sí |  |
| MP 16 | prefix | alphanumeric | Chhatarpur | Madhya Pradesh | sí |  |
| MP 17 | prefix | alphanumeric | Rewa | Madhya Pradesh | sí |  |
| MP 18 | prefix | alphanumeric | Shahdol | Madhya Pradesh | sí |  |
| MP 19 | prefix | alphanumeric | Satna | Madhya Pradesh | sí |  |
| MP 20 | prefix | alphanumeric | Jabalpur | Madhya Pradesh | sí |  |
| MP 21 | prefix | alphanumeric | Katni | Madhya Pradesh | sí |  |
| MP 22 | prefix | alphanumeric | Seoni | Madhya Pradesh | sí |  |
| MP 28 | prefix | alphanumeric | Chhindwara | Madhya Pradesh | sí |  |
| MP 30 | prefix | alphanumeric | Bhind | Madhya Pradesh | sí |  |
| MP 31 | prefix | alphanumeric | Sheopur | Madhya Pradesh | sí |  |
| MP 32 | prefix | alphanumeric | Datia | Madhya Pradesh | sí |  |
| MP 33 | prefix | alphanumeric | Shivpuri | Madhya Pradesh | sí |  |
| MP 34 | prefix | alphanumeric | Damoh | Madhya Pradesh | sí |  |
| MP 35 | prefix | alphanumeric | Panna | Madhya Pradesh | sí |  |
| MP 36 | prefix | alphanumeric | Tikamgarh | Madhya Pradesh | sí |  |
| MP 37 | prefix | alphanumeric | Sehore | Madhya Pradesh | sí |  |
| MP 38 | prefix | alphanumeric | Raisen | Madhya Pradesh | sí |  |
| MP 39 | prefix | alphanumeric | Rajgarh | Madhya Pradesh | sí |  |
| MP 40 | prefix | alphanumeric | Vidisha | Madhya Pradesh | sí |  |
| MP 41 | prefix | alphanumeric | Dewas | Madhya Pradesh | sí |  |
| MP 42 | prefix | alphanumeric | Shajapur | Madhya Pradesh | sí |  |
| MP 43 | prefix | alphanumeric | Ratlam | Madhya Pradesh | sí |  |
| MP 44 | prefix | alphanumeric | Neemuch | Madhya Pradesh | sí |  |
| MP 45 | prefix | alphanumeric | Jhabua | Madhya Pradesh | sí |  |
| MP 46 | prefix | alphanumeric | Barwani | Madhya Pradesh | sí |  |
| MP 47 | prefix | alphanumeric | Harda | Madhya Pradesh | sí |  |
| MP 48 | prefix | alphanumeric | Betul | Madhya Pradesh | sí |  |
| MP 49 | prefix | alphanumeric | Narsinghpur | Madhya Pradesh | sí |  |
| MP 50 | prefix | alphanumeric | Balaghat | Madhya Pradesh | sí |  |
| MP 51 | prefix | alphanumeric | Mandla | Madhya Pradesh | sí |  |
| MP 52 | prefix | alphanumeric | Dindori | Madhya Pradesh | sí |  |
| MP 53 | prefix | alphanumeric | Sidhi | Madhya Pradesh | sí |  |
| MP 54 | prefix | alphanumeric | Umaria | Madhya Pradesh | sí |  |
| MP 65 | prefix | alphanumeric | Anuppur | Madhya Pradesh | sí |  |
| MP 66 | prefix | alphanumeric | Singrauli | Madhya Pradesh | sí |  |
| MP 67 | prefix | alphanumeric | Ashoknagar | Madhya Pradesh | sí |  |
| MP 68 | prefix | alphanumeric | Burhanpur | Madhya Pradesh | sí |  |
| MP 69 | prefix | alphanumeric | Alirajpur | Madhya Pradesh | sí |  |
| MP 70 | prefix | alphanumeric | Agar | Madhya Pradesh | sí |  |
| MP 71 | prefix | alphanumeric | Niwari | Madhya Pradesh | sí |  |
| MP 73 | prefix | alphanumeric | Maihar | Madhya Pradesh | sí |  |
| MP 74 | prefix | alphanumeric | Pandhurna | Madhya Pradesh | sí |  |
| MP 79 | prefix | alphanumeric | Mauganj | Madhya Pradesh | sí |  |
| MZ 01 | prefix | alphanumeric | Aizawl | Mizoram | sí |  |
| MZ 02 | prefix | alphanumeric | Lunglei | Mizoram | sí |  |
| MZ 03 | prefix | alphanumeric | Saiha | Mizoram | sí |  |
| MZ 04 | prefix | alphanumeric | Champhai | Mizoram | sí |  |
| MZ 05 | prefix | alphanumeric | Kolasib | Mizoram | sí |  |
| MZ 06 | prefix | alphanumeric | Serchhip | Mizoram | sí |  |
| MZ 07 | prefix | alphanumeric | Lawngtlai | Mizoram | sí |  |
| MZ 08 | prefix | alphanumeric | Mamit | Mizoram | sí |  |
| NL 01 | prefix | alphanumeric | Kohima | Nagaland | sí |  |
| NL 02 | prefix | alphanumeric | Distrito de Mokokchung | Nagaland | sí |  |
| NL 03 | prefix | alphanumeric | Distrito de Tuensang | Nagaland | sí |  |
| NL 04 | prefix | alphanumeric | Distrito de Mon | Nagaland | sí |  |
| NL 05 | prefix | alphanumeric | Distrito de Wokha | Nagaland | sí |  |
| NL 06 | prefix | alphanumeric | Distrito de Zünheboto | Nagaland | sí |  |
| NL 07 | prefix | alphanumeric | Distrito de Chümoukedima, distrito de Dimapur, distrito de Niuland | Nagaland | sí |  |
| NL 08 | prefix | alphanumeric | Distrito de Phek | Nagaland | sí |  |
| OD 01 | prefix | alphanumeric | Balasore | Odisha | sí |  |
| OD 02 | prefix | alphanumeric | Bhubaneswar | Odisha | sí |  |
| OD 03 | prefix | alphanumeric | Bolangir | Odisha | sí |  |
| OD 04 | prefix | alphanumeric | Chandikhol | Odisha | sí |  |
| OD 05 | prefix | alphanumeric | Cuttack | Odisha | sí |  |
| OD 06 | prefix | alphanumeric | Dhenkanal | Odisha | sí |  |
| OD 07 | prefix | alphanumeric | Chatrapur | Odisha | sí |  |
| OD 08 | prefix | alphanumeric | Bhawanipatna | Odisha | sí |  |
| OD 09 | prefix | alphanumeric | Keonjhar | Odisha | sí |  |
| OD 10 | prefix | alphanumeric | Koraput | Odisha | sí |  |
| OD 11 | prefix | alphanumeric | Baripada | Odisha | sí |  |
| OD 12 | prefix | alphanumeric | Phulbani | Odisha | sí |  |
| OD 13 | prefix | alphanumeric | Puri | Odisha | sí |  |
| OD 14 | prefix | alphanumeric | Rourkela | Odisha | sí |  |
| OD 15 | prefix | alphanumeric | Sambalpur | Odisha | sí |  |
| OD 16 | prefix | alphanumeric | Sundargarh | Odisha | sí |  |
| OD 17 | prefix | alphanumeric | Bargarh | Odisha | sí |  |
| OD 18 | prefix | alphanumeric | Rayagada | Odisha | sí |  |
| OD 19 | prefix | alphanumeric | Angul | Odisha | sí |  |
| OD 20 | prefix | alphanumeric | Paralakhemundi | Odisha | sí |  |
| OD 21 | prefix | alphanumeric | Jagatsinghpur | Odisha | sí |  |
| OD 22 | prefix | alphanumeric | Bhadrak | Odisha | sí |  |
| OD 23 | prefix | alphanumeric | Jharsuguda | Odisha | sí |  |
| OD 24 | prefix | alphanumeric | Nabarangpur | Odisha | sí |  |
| OD 25 | prefix | alphanumeric | Nayagarh | Odisha | sí |  |
| OD 26 | prefix | alphanumeric | Nuapada | Odisha | sí |  |
| OD 27 | prefix | alphanumeric | Boudh | Odisha | sí |  |
| OD 28 | prefix | alphanumeric | Debagarh | Odisha | sí |  |
| OD 29 | prefix | alphanumeric | Kendrapara | Odisha | sí |  |
| OD 30 | prefix | alphanumeric | Malkangiri | Odisha | sí |  |
| OD 31 | prefix | alphanumeric | Subarnapur | Odisha | sí |  |
| OD 32 | prefix | alphanumeric | Bhanjanagar | Odisha | sí |  |
| OD 33 | prefix | alphanumeric | Bhubaneswar-II | Odisha | sí |  |
| OD 34 | prefix | alphanumeric | Jajpur | Odisha | sí |  |
| OD 35 | prefix | alphanumeric | Talcher | Odisha | sí |  |
| OR 01 | prefix | alphanumeric | Balasore | Odisha | no | Histórico hasta el 31 de agosto de 2012; el número de oficina se mantuvo igual en el cambio de OR a OD. |
| OR 02 | prefix | alphanumeric | Bhubaneswar | Odisha | no | Histórico hasta el 31 de agosto de 2012; el número de oficina se mantuvo igual en el cambio de OR a OD. |
| OR 03 | prefix | alphanumeric | Bolangir | Odisha | no | Histórico hasta el 31 de agosto de 2012; el número de oficina se mantuvo igual en el cambio de OR a OD. |
| OR 04 | prefix | alphanumeric | Chandikhol | Odisha | no | Histórico hasta el 31 de agosto de 2012; el número de oficina se mantuvo igual en el cambio de OR a OD. |
| OR 05 | prefix | alphanumeric | Cuttack | Odisha | no | Histórico hasta el 31 de agosto de 2012; el número de oficina se mantuvo igual en el cambio de OR a OD. |
| OR 06 | prefix | alphanumeric | Dhenkanal | Odisha | no | Histórico hasta el 31 de agosto de 2012; el número de oficina se mantuvo igual en el cambio de OR a OD. |
| OR 07 | prefix | alphanumeric | Chatrapur | Odisha | no | Histórico hasta el 31 de agosto de 2012; el número de oficina se mantuvo igual en el cambio de OR a OD. |
| OR 08 | prefix | alphanumeric | Bhawanipatna | Odisha | no | Histórico hasta el 31 de agosto de 2012; el número de oficina se mantuvo igual en el cambio de OR a OD. |
| OR 09 | prefix | alphanumeric | Keonjhar | Odisha | no | Histórico hasta el 31 de agosto de 2012; el número de oficina se mantuvo igual en el cambio de OR a OD. |
| OR 10 | prefix | alphanumeric | Koraput | Odisha | no | Histórico hasta el 31 de agosto de 2012; el número de oficina se mantuvo igual en el cambio de OR a OD. |
| OR 11 | prefix | alphanumeric | Baripada | Odisha | no | Histórico hasta el 31 de agosto de 2012; el número de oficina se mantuvo igual en el cambio de OR a OD. |
| OR 12 | prefix | alphanumeric | Phulbani | Odisha | no | Histórico hasta el 31 de agosto de 2012; el número de oficina se mantuvo igual en el cambio de OR a OD. |
| OR 13 | prefix | alphanumeric | Puri | Odisha | no | Histórico hasta el 31 de agosto de 2012; el número de oficina se mantuvo igual en el cambio de OR a OD. |
| OR 14 | prefix | alphanumeric | Rourkela | Odisha | no | Histórico hasta el 31 de agosto de 2012; el número de oficina se mantuvo igual en el cambio de OR a OD. |
| OR 15 | prefix | alphanumeric | Sambalpur | Odisha | no | Histórico hasta el 31 de agosto de 2012; el número de oficina se mantuvo igual en el cambio de OR a OD. |
| OR 16 | prefix | alphanumeric | Sundargarh | Odisha | no | Histórico hasta el 31 de agosto de 2012; el número de oficina se mantuvo igual en el cambio de OR a OD. |
| OR 17 | prefix | alphanumeric | Bargarh | Odisha | no | Histórico hasta el 31 de agosto de 2012; el número de oficina se mantuvo igual en el cambio de OR a OD. |
| OR 18 | prefix | alphanumeric | Rayagada | Odisha | no | Histórico hasta el 31 de agosto de 2012; el número de oficina se mantuvo igual en el cambio de OR a OD. |
| OR 19 | prefix | alphanumeric | Angul | Odisha | no | Histórico hasta el 31 de agosto de 2012; el número de oficina se mantuvo igual en el cambio de OR a OD. |
| OR 20 | prefix | alphanumeric | Paralakhemundi | Odisha | no | Histórico hasta el 31 de agosto de 2012; el número de oficina se mantuvo igual en el cambio de OR a OD. |
| OR 21 | prefix | alphanumeric | Jagatsinghpur | Odisha | no | Histórico hasta el 31 de agosto de 2012; el número de oficina se mantuvo igual en el cambio de OR a OD. |
| OR 22 | prefix | alphanumeric | Bhadrak | Odisha | no | Histórico hasta el 31 de agosto de 2012; el número de oficina se mantuvo igual en el cambio de OR a OD. |
| OR 23 | prefix | alphanumeric | Jharsuguda | Odisha | no | Histórico hasta el 31 de agosto de 2012; el número de oficina se mantuvo igual en el cambio de OR a OD. |
| OR 24 | prefix | alphanumeric | Nabarangpur | Odisha | no | Histórico hasta el 31 de agosto de 2012; el número de oficina se mantuvo igual en el cambio de OR a OD. |
| OR 25 | prefix | alphanumeric | Nayagarh | Odisha | no | Histórico hasta el 31 de agosto de 2012; el número de oficina se mantuvo igual en el cambio de OR a OD. |
| OR 26 | prefix | alphanumeric | Nuapada | Odisha | no | Histórico hasta el 31 de agosto de 2012; el número de oficina se mantuvo igual en el cambio de OR a OD. |
| OR 27 | prefix | alphanumeric | Boudh | Odisha | no | Histórico hasta el 31 de agosto de 2012; el número de oficina se mantuvo igual en el cambio de OR a OD. |
| OR 28 | prefix | alphanumeric | Debagarh | Odisha | no | Histórico hasta el 31 de agosto de 2012; el número de oficina se mantuvo igual en el cambio de OR a OD. |
| OR 29 | prefix | alphanumeric | Kendrapara | Odisha | no | Histórico hasta el 31 de agosto de 2012; el número de oficina se mantuvo igual en el cambio de OR a OD. |
| OR 30 | prefix | alphanumeric | Malkangiri | Odisha | no | Histórico hasta el 31 de agosto de 2012; el número de oficina se mantuvo igual en el cambio de OR a OD. |
| OR 31 | prefix | alphanumeric | Subarnapur | Odisha | no | Histórico hasta el 31 de agosto de 2012; el número de oficina se mantuvo igual en el cambio de OR a OD. |
| PB 02 | prefix | alphanumeric | Amritsar (1) | Punjab | sí |  |
| PB 03 | prefix | alphanumeric | Bathinda | Punjab | sí |  |
| PB 04 | prefix | alphanumeric | Faridkot | Punjab | sí |  |
| PB 05 | prefix | alphanumeric | Ferozpur | Punjab | sí |  |
| PB 06 | prefix | alphanumeric | Gurdaspur | Punjab | sí |  |
| PB 07 | prefix | alphanumeric | Hoshiarpur | Punjab | sí |  |
| PB 08 | prefix | alphanumeric | Jalandhar (1) | Punjab | sí |  |
| PB 09 | prefix | alphanumeric | Kapurthala | Punjab | sí |  |
| PB 10 | prefix | alphanumeric | Ludhiana (Oeste) | Punjab | sí |  |
| PB 11 | prefix | alphanumeric | Patiala | Punjab | sí |  |
| PB 12 | prefix | alphanumeric | Rupnagar | Punjab | sí |  |
| PB 13 | prefix | alphanumeric | Sangrur | Punjab | sí |  |
| PB 14 | prefix | alphanumeric | Ajnala | Punjab | sí |  |
| PB 15 | prefix | alphanumeric | Abohar | Punjab | sí |  |
| PB 16 | prefix | alphanumeric | Anandpur Sahib | Punjab | sí |  |
| PB 17 | prefix | alphanumeric | Baba Bakala | Punjab | sí |  |
| PB 18 | prefix | alphanumeric | Batala | Punjab | sí |  |
| PB 19 | prefix | alphanumeric | Barnala | Punjab | sí |  |
| PB 20 | prefix | alphanumeric | Balachaur | Punjab | sí |  |
| PB 21 | prefix | alphanumeric | Dasuya | Punjab | sí |  |
| PB 22 | prefix | alphanumeric | Fazilka | Punjab | sí |  |
| PB 23 | prefix | alphanumeric | Fatehgarh Sahib | Punjab | sí |  |
| PB 24 | prefix | alphanumeric | Garhshankar | Punjab | sí |  |
| PB 25 | prefix | alphanumeric | Jagraon | Punjab | sí |  |
| PB 26 | prefix | alphanumeric | Khanna | Punjab | sí |  |
| PB 27 | prefix | alphanumeric | Kharar | Punjab | sí |  |
| PB 28 | prefix | alphanumeric | Malerkotla | Punjab | sí |  |
| PB 29 | prefix | alphanumeric | Moga | Punjab | sí |  |
| PB 30 | prefix | alphanumeric | Muktsar | Punjab | sí |  |
| PB 31 | prefix | alphanumeric | Mansa | Punjab | sí |  |
| PB 32 | prefix | alphanumeric | Nawanshahar | Punjab | sí |  |
| PB 33 | prefix | alphanumeric | Nakodar | Punjab | sí |  |
| PB 34 | prefix | alphanumeric | Nabha | Punjab | sí |  |
| PB 35 | prefix | alphanumeric | Pathankot | Punjab | sí |  |
| PB 36 | prefix | alphanumeric | Phagwara | Punjab | sí |  |
| PB 37 | prefix | alphanumeric | Phillaur | Punjab | sí |  |
| PB 38 | prefix | alphanumeric | Patti | Punjab | sí |  |
| PB 39 | prefix | alphanumeric | Rajpura | Punjab | sí |  |
| PB 40 | prefix | alphanumeric | Rampura Phul | Punjab | sí |  |
| PB 41 | prefix | alphanumeric | Sultanpur Lodhi | Punjab | sí |  |
| PB 42 | prefix | alphanumeric | Samana | Punjab | sí |  |
| PB 43 | prefix | alphanumeric | Samrala | Punjab | sí |  |
| PB 44 | prefix | alphanumeric | Sunam | Punjab | sí |  |
| PB 45 | prefix | alphanumeric | Talwandi Sabo | Punjab | sí |  |
| PB 46 | prefix | alphanumeric | Tarn Taran | Punjab | sí |  |
| PB 47 | prefix | alphanumeric | Zira | Punjab | sí |  |
| PB 48 | prefix | alphanumeric | Amloh | Punjab | sí |  |
| PB 49 | prefix | alphanumeric | Khamanon | Punjab | sí |  |
| PB 50 | prefix | alphanumeric | Budhlada | Punjab | sí |  |
| PB 51 | prefix | alphanumeric | Sardulgarh | Punjab | sí |  |
| PB 52 | prefix | alphanumeric | Bassi Pathana | Punjab | sí |  |
| PB 53 | prefix | alphanumeric | Malout | Punjab | sí |  |
| PB 54 | prefix | alphanumeric | Mukerian | Punjab | sí |  |
| PB 55 | prefix | alphanumeric | Payal | Punjab | sí |  |
| PB 56 | prefix | alphanumeric | Raikot | Punjab | sí |  |
| PB 57 | prefix | alphanumeric | Bhulath | Punjab | sí |  |
| PB 58 | prefix | alphanumeric | Dera Baba Nanak | Punjab | sí |  |
| PB 59 | prefix | alphanumeric | Dhuri | Punjab | sí |  |
| PB 60 | prefix | alphanumeric | Gidderbaha | Punjab | sí |  |
| PB 61 | prefix | alphanumeric | Jalalabad | Punjab | sí |  |
| PB 62 | prefix | alphanumeric | Jaitu | Punjab | sí |  |
| PB 63 | prefix | alphanumeric | Khadoor Sahib | Punjab | sí |  |
| PB 64 | prefix | alphanumeric | Moonak | Punjab | sí |  |
| PB 65 | prefix | alphanumeric | Mohali | Punjab | sí |  |
| PB 66 | prefix | alphanumeric | Nihal Singh Wala | Punjab | sí |  |
| PB 67 | prefix | alphanumeric | Shahkot | Punjab | sí |  |
| PB 68 | prefix | alphanumeric | Dhar Kalan | Punjab | sí |  |
| PB 69 | prefix | alphanumeric | Bagha Purana | Punjab | sí |  |
| PB 70 | prefix | alphanumeric | Dera Bassi | Punjab | sí |  |
| PB 71 | prefix | alphanumeric | Chamkaur Sahib | Punjab | sí |  |
| PB 72 | prefix | alphanumeric | Pattran | Punjab | sí |  |
| PB 73 | prefix | alphanumeric | Tappa Mandi | Punjab | sí |  |
| PB 74 | prefix | alphanumeric | Nangal | Punjab | sí |  |
| PB 75 | prefix | alphanumeric | Lehragaga | Punjab | sí |  |
| PB 76 | prefix | alphanumeric | Dharamkot | Punjab | sí |  |
| PB 77 | prefix | alphanumeric | Guru Har Sahai | Punjab | sí |  |
| PB 78 | prefix | alphanumeric | Banga | Punjab | sí |  |
| PB 79 | prefix | alphanumeric | Kotkapura | Punjab | sí |  |
| PB 80 | prefix | alphanumeric | Maur | Punjab | sí |  |
| PB 81 | prefix | alphanumeric | Majitha | Punjab | sí |  |
| PB 82 | prefix | alphanumeric | Ahmedgarh | Punjab | sí |  |
| PB 83 | prefix | alphanumeric | Dudhan Sadhan | Punjab | sí |  |
| PB 84 | prefix | alphanumeric | Bhawanigarh | Punjab | sí |  |
| PB 85 | prefix | alphanumeric | Kalanaur | Punjab | sí |  |
| PB 86 | prefix | alphanumeric | Dirba | Punjab | sí |  |
| PB 87 | prefix | alphanumeric | Morinda | Punjab | sí |  |
| PB 88 | prefix | alphanumeric | Bhikhiwind | Punjab | sí |  |
| PB 89 | prefix | alphanumeric | Amritsar (2) | Punjab | sí |  |
| PB 90 | prefix | alphanumeric | Jalandhar (2) | Punjab | sí |  |
| PB 91 | prefix | alphanumeric | Ludhiana (Este) | Punjab | sí |  |
| PB 92 | prefix | alphanumeric | Amargarh | Punjab | sí |  |
| PB 93 | prefix | alphanumeric | Lopoke | Punjab | sí |  |
| PB 99 | prefix | alphanumeric | Dinanagar | Punjab | sí |  |
| PY 01 | prefix | alphanumeric | Puducherry | Puducherry | sí |  |
| PY 02 | prefix | alphanumeric | Karaikal | Puducherry | sí |  |
| PY 03 | prefix | alphanumeric | Mahe | Puducherry | sí |  |
| PY 04 | prefix | alphanumeric | Yanam | Puducherry | sí |  |
| PY 05 | prefix | alphanumeric | Oulgaret | Puducherry | sí |  |
| RJ 01 | prefix | alphanumeric | Ajmer | Rajasthan | sí |  |
| RJ 02 | prefix | alphanumeric | Alwar | Rajasthan | sí |  |
| RJ 03 | prefix | alphanumeric | Banswara | Rajasthan | sí |  |
| RJ 04 | prefix | alphanumeric | Barmer | Rajasthan | sí |  |
| RJ 05 | prefix | alphanumeric | Bharatpur | Rajasthan | sí |  |
| RJ 06 | prefix | alphanumeric | Bhilwara | Rajasthan | sí |  |
| RJ 07 | prefix | alphanumeric | Bikaner | Rajasthan | sí |  |
| RJ 08 | prefix | alphanumeric | Bundi | Rajasthan | sí |  |
| RJ 09 | prefix | alphanumeric | Chittorgarh | Rajasthan | sí |  |
| RJ 10 | prefix | alphanumeric | Churu | Rajasthan | sí |  |
| RJ 11 | prefix | alphanumeric | Dholpur | Rajasthan | sí |  |
| RJ 12 | prefix | alphanumeric | Dungarpur | Rajasthan | sí |  |
| RJ 13 | prefix | alphanumeric | Sri Ganganagar | Rajasthan | sí |  |
| RJ 14 | prefix | alphanumeric | Jaipur (Sur) | Rajasthan | sí |  |
| RJ 15 | prefix | alphanumeric | Jaisalmer | Rajasthan | sí |  |
| RJ 16 | prefix | alphanumeric | Jalore | Rajasthan | sí |  |
| RJ 17 | prefix | alphanumeric | Jhalawar | Rajasthan | sí |  |
| RJ 18 | prefix | alphanumeric | Jhunjhunu | Rajasthan | sí |  |
| RJ 19 | prefix | alphanumeric | Jodhpur | Rajasthan | sí |  |
| RJ 20 | prefix | alphanumeric | Kota | Rajasthan | sí |  |
| RJ 21 | prefix | alphanumeric | Nagaur | Rajasthan | sí |  |
| RJ 22 | prefix | alphanumeric | Pali | Rajasthan | sí |  |
| RJ 23 | prefix | alphanumeric | Sikar | Rajasthan | sí |  |
| RJ 24 | prefix | alphanumeric | Sirohi | Rajasthan | sí |  |
| RJ 25 | prefix | alphanumeric | Sawai Madhopur | Rajasthan | sí |  |
| RJ 26 | prefix | alphanumeric | Tonk | Rajasthan | sí |  |
| RJ 27 | prefix | alphanumeric | Udaipur | Rajasthan | sí |  |
| RJ 28 | prefix | alphanumeric | Baran | Rajasthan | sí |  |
| RJ 29 | prefix | alphanumeric | Dausa | Rajasthan | sí |  |
| RJ 30 | prefix | alphanumeric | Rajsamand | Rajasthan | sí |  |
| RJ 31 | prefix | alphanumeric | Hanumangarh | Rajasthan | sí |  |
| RJ 32 | prefix | alphanumeric | Kotputli | Rajasthan | sí |  |
| RJ 33 | prefix | alphanumeric | Ramganj Mandi | Rajasthan | sí |  |
| RJ 34 | prefix | alphanumeric | Karauli | Rajasthan | sí |  |
| RJ 35 | prefix | alphanumeric | Pratapgarh | Rajasthan | sí |  |
| RJ 36 | prefix | alphanumeric | Beawar | Rajasthan | sí |  |
| RJ 37 | prefix | alphanumeric | Didwana | Rajasthan | sí |  |
| RJ 38 | prefix | alphanumeric | Abu Road | Rajasthan | sí |  |
| RJ 39 | prefix | alphanumeric | Balotra | Rajasthan | sí |  |
| RJ 40 | prefix | alphanumeric | Bhiwadi | Rajasthan | sí |  |
| RJ 41 | prefix | alphanumeric | Chomu | Rajasthan | sí |  |
| RJ 42 | prefix | alphanumeric | Kishangarh | Rajasthan | sí |  |
| RJ 43 | prefix | alphanumeric | Phalodi | Rajasthan | sí |  |
| RJ 44 | prefix | alphanumeric | Sujangarh | Rajasthan | sí |  |
| RJ 45 | prefix | alphanumeric | Jaipur (Norte) | Rajasthan | sí |  |
| RJ 46 | prefix | alphanumeric | Bhinmal | Rajasthan | sí |  |
| RJ 47 | prefix | alphanumeric | Dudu | Rajasthan | sí |  |
| RJ 48 | prefix | alphanumeric | Kekri | Rajasthan | sí |  |
| RJ 49 | prefix | alphanumeric | Nohar | Rajasthan | sí |  |
| RJ 50 | prefix | alphanumeric | Nokha | Rajasthan | sí |  |
| RJ 51 | prefix | alphanumeric | Shahpura | Rajasthan | sí |  |
| RJ 52 | prefix | alphanumeric | Shahpura | Rajasthan | sí |  |
| RJ 53 | prefix | alphanumeric | Khetri | Rajasthan | sí |  |
| RJ 54 | prefix | alphanumeric | Piparcity | Rajasthan | sí |  |
| RJ 55 | prefix | alphanumeric | Pokhran | Rajasthan | sí |  |
| RJ 56 | prefix | alphanumeric | Sadulshahar | Rajasthan | sí |  |
| RJ 57 | prefix | alphanumeric | Sumerpur | Rajasthan | sí |  |
| RJ 58 | prefix | alphanumeric | Salumbar | Rajasthan | sí |  |
| RJ 59 | prefix | alphanumeric | Shahpura | Rajasthan | sí |  |
| RJ 60 | prefix | alphanumeric | Jaipur (adicional) | Rajasthan | sí |  |
| SK 01 | prefix | alphanumeric | Gangtok | Sikkim | sí |  |
| SK 02 | prefix | alphanumeric | Gyalshing | Sikkim | sí |  |
| SK 03 | prefix | alphanumeric | Mangan | Sikkim | sí |  |
| SK 04 | prefix | alphanumeric | Jorethang | Sikkim | sí |  |
| SK 05 | prefix | alphanumeric | Namchi | Sikkim | sí |  |
| SK 06 | prefix | alphanumeric | Soreng | Sikkim | sí |  |
| SK 07 | prefix | alphanumeric | Pakyong | Sikkim | sí |  |
| SK 08 | prefix | alphanumeric | Singtam | Sikkim | sí |  |
| TG 01 | prefix | alphanumeric | Adilabad | Telangana | sí |  |
| TG 02 | prefix | alphanumeric | Karimnagar | Telangana | sí |  |
| TG 03 | prefix | alphanumeric | Warangal | Telangana | sí |  |
| TG 04 | prefix | alphanumeric | Khammam | Telangana | sí |  |
| TG 05 | prefix | alphanumeric | Nalgonda | Telangana | sí |  |
| TG 06 | prefix | alphanumeric | Mahbubnagar | Telangana | sí |  |
| TG 07 | prefix | alphanumeric | Attapur (Hyderabad)* | Telangana | sí |  |
| TG 08 | prefix | alphanumeric | Medchal (Hyderabad)* | Telangana | sí |  |
| TG 09 | prefix | alphanumeric | Khairatabad (Hyderabad) | Telangana | sí |  |
| TG 10 | prefix | alphanumeric | Secunderabad (Hyderabad) | Telangana | sí |  |
| TG 11 | prefix | alphanumeric | Malakpet (Hyderabad) | Telangana | sí |  |
| TG 12 | prefix | alphanumeric | Kishanbagh (Hyderabad) | Telangana | sí |  |
| TG 13 | prefix | alphanumeric | Tolichowki (Hyderabad) | Telangana | sí |  |
| TG 15 | prefix | alphanumeric | Sangareddy | Telangana | sí |  |
| TG 16 | prefix | alphanumeric | Nizamabad | Telangana | sí |  |
| TG 17 | prefix | alphanumeric | Kamareddy | Telangana | sí |  |
| TG 18 | prefix | alphanumeric | Nirmal | Telangana | sí |  |
| TG 19 | prefix | alphanumeric | Mancherial | Telangana | sí |  |
| TG 20 | prefix | alphanumeric | Asifabad | Telangana | sí |  |
| TG 21 | prefix | alphanumeric | Jagtial | Telangana | sí |  |
| TG 22 | prefix | alphanumeric | Peddapalli | Telangana | sí |  |
| TG 23 | prefix | alphanumeric | Sircilla | Telangana | sí |  |
| TG 24 | prefix | alphanumeric | Warangal | Telangana | sí |  |
| TG 25 | prefix | alphanumeric | Bhupalpalle | Telangana | sí |  |
| TG 26 | prefix | alphanumeric | Mahabubabad | Telangana | sí |  |
| TG 27 | prefix | alphanumeric | Jangaon | Telangana | sí |  |
| TG 28 | prefix | alphanumeric | Kothagudem | Telangana | sí |  |
| TG 29 | prefix | alphanumeric | Suryapet | Telangana | sí |  |
| TG 30 | prefix | alphanumeric | Bhuvanagiri | Telangana | sí |  |
| TG 31 | prefix | alphanumeric | Nagarkurnool | Telangana | sí |  |
| TG 32 | prefix | alphanumeric | Wanaparthy | Telangana | sí |  |
| TG 33 | prefix | alphanumeric | Gadwal | Telangana | sí |  |
| TG 34 | prefix | alphanumeric | Vikarabad | Telangana | sí |  |
| TG 35 | prefix | alphanumeric | Medak | Telangana | sí |  |
| TG 36 | prefix | alphanumeric | Siddipet | Telangana | sí |  |
| TG 37 | prefix | alphanumeric | Mulugu | Telangana | sí |  |
| TG 38 | prefix | alphanumeric | Narayanpet | Telangana | sí |  |
| TN 01 | prefix | alphanumeric | Chennai (Centro): Ayanavaram | Tamil Nadu | sí |  |
| TN 02 | prefix | alphanumeric | Chennai (Noroeste): Anna Nagar | Tamil Nadu | sí |  |
| TN 03 | prefix | alphanumeric | Chennai (Noreste): Tondiarpet | Tamil Nadu | sí |  |
| TN 04 | prefix | alphanumeric | Chennai (Este): Royapuram | Tamil Nadu | sí |  |
| TN 05 | prefix | alphanumeric | Chennai (Norte): Kolathur | Tamil Nadu | sí |  |
| TN 06 | prefix | alphanumeric | Chennai (Sureste): Mandavelli | Tamil Nadu | sí |  |
| TN 07 | prefix | alphanumeric | Chennai (Sur): Adyar | Tamil Nadu | sí |  |
| TN 09 | prefix | alphanumeric | Chennai (Oeste): K. K. Nagar | Tamil Nadu | sí |  |
| TN 10 | prefix | alphanumeric | Chennai (Suroeste): Virugambakkam | Tamil Nadu | sí |  |
| TN 11 | prefix | alphanumeric | Tambaram | Tamil Nadu | sí |  |
| TN 12 | prefix | alphanumeric | Poonamallee | Tamil Nadu | sí |  |
| TN 13 | prefix | alphanumeric | Ambattur | Tamil Nadu | sí |  |
| TN 14 | prefix | alphanumeric | Sholinganallur | Tamil Nadu | sí |  |
| TN 15 | prefix | alphanumeric | Ulundurpet | Tamil Nadu | sí |  |
| TN 15M | prefix | alphanumeric | Kallakurichi | Tamil Nadu | sí |  |
| TN 16 | prefix | alphanumeric | Tindivanam | Tamil Nadu | sí |  |
| TN 16Z | prefix | alphanumeric | Gingee | Tamil Nadu | sí |  |
| TN 18 | prefix | alphanumeric | Red Hills | Tamil Nadu | sí |  |
| TN 18Y | prefix | alphanumeric | Gummidipoondi | Tamil Nadu | sí |  |
| TN 19 | prefix | alphanumeric | Chengalpattu | Tamil Nadu | sí |  |
| TN 19Y | prefix | alphanumeric | Thirukazhugundram | Tamil Nadu | sí |  |
| TN 19Z | prefix | alphanumeric | Madurantakam | Tamil Nadu | sí |  |
| TN 20 | prefix | alphanumeric | Tiruvallur | Tamil Nadu | sí |  |
| TN 20X | prefix | alphanumeric | Thiruthani | Tamil Nadu | sí |  |
| TN 21 | prefix | alphanumeric | Kanchipuram | Tamil Nadu | sí |  |
| TN 22 | prefix | alphanumeric | Meenambakkam | Tamil Nadu | sí |  |
| TN 23 | prefix | alphanumeric | Vellore | Tamil Nadu | sí |  |
| TN 23T | prefix | alphanumeric | Gudiyatham | Tamil Nadu | sí |  |
| TN 24 | prefix | alphanumeric | Krishnagiri | Tamil Nadu | sí |  |
| TN 25 | prefix | alphanumeric | Thiruvannamalai | Tamil Nadu | sí |  |
| TN 27 | prefix | alphanumeric | Salem | Tamil Nadu | no | Ya no está en uso. |
| TN 28 | prefix | alphanumeric | Namakkal (Norte) | Tamil Nadu | sí |  |
| TN 28Z | prefix | alphanumeric | Rasipuram | Tamil Nadu | sí |  |
| TN 29 | prefix | alphanumeric | Dharmapuri | Tamil Nadu | sí |  |
| TN 29W | prefix | alphanumeric | Palacode | Tamil Nadu | sí |  |
| TN 29Z | prefix | alphanumeric | Harur | Tamil Nadu | sí |  |
| TN 30 | prefix | alphanumeric | Salem (Oeste) | Tamil Nadu | sí |  |
| TN 30W | prefix | alphanumeric | Omalur | Tamil Nadu | sí |  |
| TN 31 | prefix | alphanumeric | Cuddalore | Tamil Nadu | sí |  |
| TN 31Y | prefix | alphanumeric | Neyveli | Tamil Nadu | sí |  |
| TN 31Z | prefix | alphanumeric | Panruti | Tamil Nadu | sí |  |
| TN 32 | prefix | alphanumeric | Villupuram | Tamil Nadu | sí |  |
| TN 33 | prefix | alphanumeric | Erode (Este) | Tamil Nadu | sí |  |
| TN 34 | prefix | alphanumeric | Tiruchengode | Tamil Nadu | sí |  |
| TN 34M | prefix | alphanumeric | Kumarapalayam | Tamil Nadu | sí |  |
| TN 36 | prefix | alphanumeric | Gobichettipalayam | Tamil Nadu | sí |  |
| TN 36W | prefix | alphanumeric | Bhavani | Tamil Nadu | sí |  |
| TN 36Z | prefix | alphanumeric | Sathyamangalam | Tamil Nadu | sí |  |
| TN 37 | prefix | alphanumeric | Coimbatore (Sur) | Tamil Nadu | sí |  |
| TN 37Z | prefix | alphanumeric | Sulur | Tamil Nadu | sí |  |
| TN 38 | prefix | alphanumeric | Coimbatore (Norte) | Tamil Nadu | sí |  |
| TN 39 | prefix | alphanumeric | Tirupur (Norte) | Tamil Nadu | sí |  |
| TN 39Z | prefix | alphanumeric | Avinashi | Tamil Nadu | sí |  |
| TN 40 | prefix | alphanumeric | Mettupalayam | Tamil Nadu | sí |  |
| TN 41 | prefix | alphanumeric | Pollachi | Tamil Nadu | sí |  |
| TN 41W | prefix | alphanumeric | Valparai | Tamil Nadu | sí |  |
| TN 42 | prefix | alphanumeric | Tirupur (Sur) | Tamil Nadu | sí |  |
| TN 42Y | prefix | alphanumeric | Kangayam | Tamil Nadu | sí |  |
| TN 43 | prefix | alphanumeric | Ooty | Tamil Nadu | sí |  |
| TN 43Z | prefix | alphanumeric | Gudalur | Tamil Nadu | sí |  |
| TN 45 | prefix | alphanumeric | Tiruchirapalli (Oeste) | Tamil Nadu | sí |  |
| TN 45Z | prefix | alphanumeric | Manapparai | Tamil Nadu | sí |  |
| TN 46 | prefix | alphanumeric | Perambalur | Tamil Nadu | sí |  |
| TN 47 | prefix | alphanumeric | Karur | Tamil Nadu | sí |  |
| TN 47X | prefix | alphanumeric | Manmangalam | Tamil Nadu | sí |  |
| TN 47Y | prefix | alphanumeric | Aravakurichi | Tamil Nadu | sí |  |
| TN 47Z | prefix | alphanumeric | Kulithalai | Tamil Nadu | sí |  |
| TN 48 | prefix | alphanumeric | Srirangam | Tamil Nadu | sí |  |
| TN 48X | prefix | alphanumeric | Lalgudi | Tamil Nadu | sí |  |
| TN 48Y | prefix | alphanumeric | Musiri | Tamil Nadu | sí |  |
| TN 48Z | prefix | alphanumeric | Thuraiyur | Tamil Nadu | sí |  |
| TN 49 | prefix | alphanumeric | Thanjavur | Tamil Nadu | sí |  |
| TN 49Y | prefix | alphanumeric | Pattukottai | Tamil Nadu | sí |  |
| TN 50 | prefix | alphanumeric | Tiruvarur | Tamil Nadu | sí |  |
| TN 50Y | prefix | alphanumeric | Thiruthuraipoondi | Tamil Nadu | sí |  |
| TN 50Z | prefix | alphanumeric | Mannargudi | Tamil Nadu | sí |  |
| TN 51 | prefix | alphanumeric | Nagapattinam | Tamil Nadu | sí |  |
| TN 52 | prefix | alphanumeric | Sankagiri | Tamil Nadu | sí |  |
| TN 54 | prefix | alphanumeric | Salem (Este) | Tamil Nadu | sí |  |
| TN 55 | prefix | alphanumeric | Pudukottai | Tamil Nadu | sí |  |
| TN 55BQ | prefix | alphanumeric | Alangudi | Tamil Nadu | sí |  |
| TN 55Y | prefix | alphanumeric | Iluppur | Tamil Nadu | sí |  |
| TN 55Z | prefix | alphanumeric | Aranthangi | Tamil Nadu | sí |  |
| TN 56 | prefix | alphanumeric | Perundurai | Tamil Nadu | sí |  |
| TN 57 | prefix | alphanumeric | Dindigul | Tamil Nadu | sí |  |
| TN 57V | prefix | alphanumeric | Vedasandur | Tamil Nadu | sí |  |
| TN 57W | prefix | alphanumeric | Batlagundu | Tamil Nadu | sí |  |
| TN 58 | prefix | alphanumeric | Madurai (Sur) | Tamil Nadu | sí |  |
| TN 58Y | prefix | alphanumeric | Usilampatti | Tamil Nadu | sí |  |
| TN 58Z | prefix | alphanumeric | Thirumangalam | Tamil Nadu | sí |  |
| TN 59 | prefix | alphanumeric | Madurai (Norte) | Tamil Nadu | sí |  |
| TN 59V | prefix | alphanumeric | Vadipatti | Tamil Nadu | sí |  |
| TN 59Z | prefix | alphanumeric | Melur | Tamil Nadu | sí |  |
| TN 60 | prefix | alphanumeric | Theni | Tamil Nadu | sí |  |
| TN 60Z | prefix | alphanumeric | Uthamapalayam | Tamil Nadu | sí |  |
| TN 61 | prefix | alphanumeric | Ariyalur | Tamil Nadu | sí |  |
| TN 63 | prefix | alphanumeric | Sivaganga | Tamil Nadu | sí |  |
| TN 63Z | prefix | alphanumeric | Karaikudi | Tamil Nadu | sí |  |
| TN 64 | prefix | alphanumeric | Madurai (Centro) | Tamil Nadu | sí |  |
| TN 65 | prefix | alphanumeric | Ramanathapuram | Tamil Nadu | sí |  |
| TN 65Z | prefix | alphanumeric | Paramakudi | Tamil Nadu | sí |  |
| TN 66 | prefix | alphanumeric | Coimbatore (Centro) | Tamil Nadu | sí |  |
| TN 67 | prefix | alphanumeric | Virudhunagar | Tamil Nadu | sí |  |
| TN 67W | prefix | alphanumeric | Aruppukottai | Tamil Nadu | sí |  |
| TN 68 | prefix | alphanumeric | Kumbakonam | Tamil Nadu | sí |  |
| TN 69 | prefix | alphanumeric | Thoothukudi | Tamil Nadu | sí |  |
| TN 70 | prefix | alphanumeric | Hosur | Tamil Nadu | sí |  |
| TN 72 | prefix | alphanumeric | Tirunelveli | Tamil Nadu | sí |  |
| TN 72V | prefix | alphanumeric | Valliyur | Tamil Nadu | sí |  |
| TN 73 | prefix | alphanumeric | Ranipet | Tamil Nadu | sí |  |
| TN 73Z | prefix | alphanumeric | Arakkonam | Tamil Nadu | sí |  |
| TN 74 | prefix | alphanumeric | Nagercoil | Tamil Nadu | sí |  |
| TN 75 | prefix | alphanumeric | Marthandam | Tamil Nadu | sí |  |
| TN 76 | prefix | alphanumeric | Tenkasi | Tamil Nadu | sí |  |
| TN 76Y | prefix | alphanumeric | Ambasamudram | Tamil Nadu | sí |  |
| TN 77 | prefix | alphanumeric | Attur | Tamil Nadu | sí |  |
| TN 77Z | prefix | alphanumeric | Vazhapadi | Tamil Nadu | sí |  |
| TN 78 | prefix | alphanumeric | Dharapuram | Tamil Nadu | sí |  |
| TN 78M | prefix | alphanumeric | Udumalpet | Tamil Nadu | sí |  |
| TN 79 | prefix | alphanumeric | Sankarankovil | Tamil Nadu | sí |  |
| TN 81 | prefix | alphanumeric | Tiruchirapalli (Este) | Tamil Nadu | sí |  |
| TN 81Z | prefix | alphanumeric | Thiruverumbur | Tamil Nadu | sí |  |
| TN 82 | prefix | alphanumeric | Mayiladuthurai | Tamil Nadu | sí |  |
| TN 82Z | prefix | alphanumeric | Sirkazhi | Tamil Nadu | sí |  |
| TN 83 | prefix | alphanumeric | Vaniyambadi | Tamil Nadu | sí |  |
| TN 83M | prefix | alphanumeric | Thirupattur | Tamil Nadu | sí |  |
| TN 83Y | prefix | alphanumeric | Ambur | Tamil Nadu | sí |  |
| TN 84 | prefix | alphanumeric | Srivilliputhur | Tamil Nadu | sí |  |
| TN 84U | prefix | alphanumeric | Rajapalayam | Tamil Nadu | sí |  |
| TN 85 | prefix | alphanumeric | Kundrathur | Tamil Nadu | sí |  |
| TN 86 | prefix | alphanumeric | Erode (Oeste) | Tamil Nadu | sí |  |
| TN 87 | prefix | alphanumeric | Sriperumbudur | Tamil Nadu | sí |  |
| TN 88 | prefix | alphanumeric | Namakkal (Sur) | Tamil Nadu | sí |  |
| TN 88Z | prefix | alphanumeric | Paramathi Velur | Tamil Nadu | sí |  |
| TN 90 | prefix | alphanumeric | Salem (Sur) | Tamil Nadu | sí |  |
| TN 91 | prefix | alphanumeric | Chidambaram | Tamil Nadu | sí |  |
| TN 91Z | prefix | alphanumeric | Virudhachalam | Tamil Nadu | sí |  |
| TN 92 | prefix | alphanumeric | Thiruchendur | Tamil Nadu | sí |  |
| TN 93 | prefix | alphanumeric | Mettur | Tamil Nadu | sí |  |
| TN 94 | prefix | alphanumeric | Palani | Tamil Nadu | sí |  |
| TN 94Z | prefix | alphanumeric | Oddanchatram | Tamil Nadu | sí |  |
| TN 95 | prefix | alphanumeric | Sivakasi | Tamil Nadu | sí |  |
| TN 96 | prefix | alphanumeric | Kovilpatti | Tamil Nadu | sí |  |
| TN 97 | prefix | alphanumeric | Arani | Tamil Nadu | sí |  |
| TN 97Z | prefix | alphanumeric | Cheyyar | Tamil Nadu | sí |  |
| TN 99 | prefix | alphanumeric | Coimbatore (Oeste) | Tamil Nadu | sí |  |
| TR 01 | prefix | alphanumeric | Agartala | Tripura | sí |  |
| TR 02 | prefix | alphanumeric | Kailasahar | Tripura | sí |  |
| TR 03 | prefix | alphanumeric | Udaipur | Tripura | sí |  |
| TR 04 | prefix | alphanumeric | Ambassa | Tripura | sí |  |
| TR 05 | prefix | alphanumeric | Dharmanagar | Tripura | sí |  |
| TR 06 | prefix | alphanumeric | Teliamura | Tripura | sí |  |
| TR 07 | prefix | alphanumeric | Bishramganj | Tripura | sí |  |
| TR 08 | prefix | alphanumeric | Santirbazar | Tripura | sí |  |
| TS 01 | prefix | alphanumeric | Adilabad | Telangana | no | Histórico hasta el 14 de marzo de 2024; mismo número de oficina que TG 01. Las placas TS existentes siguen siendo válidas. |
| TS 02 | prefix | alphanumeric | Karimnagar | Telangana | no | Histórico hasta el 14 de marzo de 2024; mismo número de oficina que TG 02. Las placas TS existentes siguen siendo válidas. |
| TS 03 | prefix | alphanumeric | Warangal | Telangana | no | Histórico hasta el 14 de marzo de 2024; mismo número de oficina que TG 03. Las placas TS existentes siguen siendo válidas. |
| TS 04 | prefix | alphanumeric | Khammam | Telangana | no | Histórico hasta el 14 de marzo de 2024; mismo número de oficina que TG 04. Las placas TS existentes siguen siendo válidas. |
| TS 05 | prefix | alphanumeric | Nalgonda | Telangana | no | Histórico hasta el 14 de marzo de 2024; mismo número de oficina que TG 05. Las placas TS existentes siguen siendo válidas. |
| TS 06 | prefix | alphanumeric | Mahbubnagar | Telangana | no | Histórico hasta el 14 de marzo de 2024; mismo número de oficina que TG 06. Las placas TS existentes siguen siendo válidas. |
| TS 07 | prefix | alphanumeric | Attapur (Hyderabad)* | Telangana | no | Histórico hasta el 14 de marzo de 2024; mismo número de oficina que TG 07. Las placas TS existentes siguen siendo válidas. |
| TS 08 | prefix | alphanumeric | Medchal (Hyderabad)* | Telangana | no | Histórico hasta el 14 de marzo de 2024; mismo número de oficina que TG 08. Las placas TS existentes siguen siendo válidas. |
| TS 09 | prefix | alphanumeric | Khairatabad (Hyderabad) | Telangana | no | Histórico hasta el 14 de marzo de 2024; mismo número de oficina que TG 09. Las placas TS existentes siguen siendo válidas. |
| TS 10 | prefix | alphanumeric | Secunderabad (Hyderabad) | Telangana | no | Histórico hasta el 14 de marzo de 2024; mismo número de oficina que TG 10. Las placas TS existentes siguen siendo válidas. |
| TS 11 | prefix | alphanumeric | Malakpet (Hyderabad) | Telangana | no | Histórico hasta el 14 de marzo de 2024; mismo número de oficina que TG 11. Las placas TS existentes siguen siendo válidas. |
| TS 12 | prefix | alphanumeric | Kishanbagh (Hyderabad) | Telangana | no | Histórico hasta el 14 de marzo de 2024; mismo número de oficina que TG 12. Las placas TS existentes siguen siendo válidas. |
| TS 13 | prefix | alphanumeric | Tolichowki (Hyderabad) | Telangana | no | Histórico hasta el 14 de marzo de 2024; mismo número de oficina que TG 13. Las placas TS existentes siguen siendo válidas. |
| TS 15 | prefix | alphanumeric | Sangareddy | Telangana | no | Histórico hasta el 14 de marzo de 2024; mismo número de oficina que TG 15. Las placas TS existentes siguen siendo válidas. |
| TS 16 | prefix | alphanumeric | Nizamabad | Telangana | no | Histórico hasta el 14 de marzo de 2024; mismo número de oficina que TG 16. Las placas TS existentes siguen siendo válidas. |
| TS 17 | prefix | alphanumeric | Kamareddy | Telangana | no | Histórico hasta el 14 de marzo de 2024; mismo número de oficina que TG 17. Las placas TS existentes siguen siendo válidas. |
| TS 18 | prefix | alphanumeric | Nirmal | Telangana | no | Histórico hasta el 14 de marzo de 2024; mismo número de oficina que TG 18. Las placas TS existentes siguen siendo válidas. |
| TS 19 | prefix | alphanumeric | Mancherial | Telangana | no | Histórico hasta el 14 de marzo de 2024; mismo número de oficina que TG 19. Las placas TS existentes siguen siendo válidas. |
| TS 20 | prefix | alphanumeric | Asifabad | Telangana | no | Histórico hasta el 14 de marzo de 2024; mismo número de oficina que TG 20. Las placas TS existentes siguen siendo válidas. |
| TS 21 | prefix | alphanumeric | Jagtial | Telangana | no | Histórico hasta el 14 de marzo de 2024; mismo número de oficina que TG 21. Las placas TS existentes siguen siendo válidas. |
| TS 22 | prefix | alphanumeric | Peddapalli | Telangana | no | Histórico hasta el 14 de marzo de 2024; mismo número de oficina que TG 22. Las placas TS existentes siguen siendo válidas. |
| TS 23 | prefix | alphanumeric | Sircilla | Telangana | no | Histórico hasta el 14 de marzo de 2024; mismo número de oficina que TG 23. Las placas TS existentes siguen siendo válidas. |
| TS 24 | prefix | alphanumeric | Warangal | Telangana | no | Histórico hasta el 14 de marzo de 2024; mismo número de oficina que TG 24. Las placas TS existentes siguen siendo válidas. |
| TS 25 | prefix | alphanumeric | Bhupalpalle | Telangana | no | Histórico hasta el 14 de marzo de 2024; mismo número de oficina que TG 25. Las placas TS existentes siguen siendo válidas. |
| TS 26 | prefix | alphanumeric | Mahabubabad | Telangana | no | Histórico hasta el 14 de marzo de 2024; mismo número de oficina que TG 26. Las placas TS existentes siguen siendo válidas. |
| TS 27 | prefix | alphanumeric | Jangaon | Telangana | no | Histórico hasta el 14 de marzo de 2024; mismo número de oficina que TG 27. Las placas TS existentes siguen siendo válidas. |
| TS 28 | prefix | alphanumeric | Kothagudem | Telangana | no | Histórico hasta el 14 de marzo de 2024; mismo número de oficina que TG 28. Las placas TS existentes siguen siendo válidas. |
| TS 29 | prefix | alphanumeric | Suryapet | Telangana | no | Histórico hasta el 14 de marzo de 2024; mismo número de oficina que TG 29. Las placas TS existentes siguen siendo válidas. |
| TS 30 | prefix | alphanumeric | Bhuvanagiri | Telangana | no | Histórico hasta el 14 de marzo de 2024; mismo número de oficina que TG 30. Las placas TS existentes siguen siendo válidas. |
| TS 31 | prefix | alphanumeric | Nagarkurnool | Telangana | no | Histórico hasta el 14 de marzo de 2024; mismo número de oficina que TG 31. Las placas TS existentes siguen siendo válidas. |
| TS 32 | prefix | alphanumeric | Wanaparthy | Telangana | no | Histórico hasta el 14 de marzo de 2024; mismo número de oficina que TG 32. Las placas TS existentes siguen siendo válidas. |
| TS 33 | prefix | alphanumeric | Gadwal | Telangana | no | Histórico hasta el 14 de marzo de 2024; mismo número de oficina que TG 33. Las placas TS existentes siguen siendo válidas. |
| TS 34 | prefix | alphanumeric | Vikarabad | Telangana | no | Histórico hasta el 14 de marzo de 2024; mismo número de oficina que TG 34. Las placas TS existentes siguen siendo válidas. |
| TS 35 | prefix | alphanumeric | Medak | Telangana | no | Histórico hasta el 14 de marzo de 2024; mismo número de oficina que TG 35. Las placas TS existentes siguen siendo válidas. |
| TS 36 | prefix | alphanumeric | Siddipet | Telangana | no | Histórico hasta el 14 de marzo de 2024; mismo número de oficina que TG 36. Las placas TS existentes siguen siendo válidas. |
| TS 37 | prefix | alphanumeric | Mulugu | Telangana | no | Histórico hasta el 14 de marzo de 2024; mismo número de oficina que TG 37. Las placas TS existentes siguen siendo válidas. |
| TS 38 | prefix | alphanumeric | Narayanpet | Telangana | no | Histórico hasta el 14 de marzo de 2024; mismo número de oficina que TG 38. Las placas TS existentes siguen siendo válidas. |
| UA 01 | prefix | alphanumeric | Almora | Uttarakhand | no | Histórico bajo Uttaranchal hasta el 31 de octubre de 2007; el número de oficina se mantuvo igual en el cambio de UA a UK. |
| UA 02 | prefix | alphanumeric | Bageshwar | Uttarakhand | no | Histórico bajo Uttaranchal hasta el 31 de octubre de 2007; el número de oficina se mantuvo igual en el cambio de UA a UK. |
| UA 03 | prefix | alphanumeric | Champawat | Uttarakhand | no | Histórico bajo Uttaranchal hasta el 31 de octubre de 2007; el número de oficina se mantuvo igual en el cambio de UA a UK. |
| UA 04 | prefix | alphanumeric | Haldwani | Uttarakhand | no | Histórico bajo Uttaranchal hasta el 31 de octubre de 2007; el número de oficina se mantuvo igual en el cambio de UA a UK. |
| UA 05 | prefix | alphanumeric | Pithoragarh | Uttarakhand | no | Histórico bajo Uttaranchal hasta el 31 de octubre de 2007; el número de oficina se mantuvo igual en el cambio de UA a UK. |
| UA 06 | prefix | alphanumeric | Rudrapur | Uttarakhand | no | Histórico bajo Uttaranchal hasta el 31 de octubre de 2007; el número de oficina se mantuvo igual en el cambio de UA a UK. |
| UA 07 | prefix | alphanumeric | Dehradun | Uttarakhand | no | Histórico bajo Uttaranchal hasta el 31 de octubre de 2007; el número de oficina se mantuvo igual en el cambio de UA a UK. |
| UA 08 | prefix | alphanumeric | Haridwar | Uttarakhand | no | Histórico bajo Uttaranchal hasta el 31 de octubre de 2007; el número de oficina se mantuvo igual en el cambio de UA a UK. |
| UA 09 | prefix | alphanumeric | Tehri | Uttarakhand | no | Histórico bajo Uttaranchal hasta el 31 de octubre de 2007; el número de oficina se mantuvo igual en el cambio de UA a UK. |
| UA 10 | prefix | alphanumeric | Uttarkashi | Uttarakhand | no | Histórico bajo Uttaranchal hasta el 31 de octubre de 2007; el número de oficina se mantuvo igual en el cambio de UA a UK. |
| UA 11 | prefix | alphanumeric | Gopeshwar | Uttarakhand | no | Histórico bajo Uttaranchal hasta el 31 de octubre de 2007; el número de oficina se mantuvo igual en el cambio de UA a UK. |
| UA 12 | prefix | alphanumeric | Pauri | Uttarakhand | no | Histórico bajo Uttaranchal hasta el 31 de octubre de 2007; el número de oficina se mantuvo igual en el cambio de UA a UK. |
| UA 13 | prefix | alphanumeric | Rudraprayag | Uttarakhand | no | Histórico bajo Uttaranchal hasta el 31 de octubre de 2007; el número de oficina se mantuvo igual en el cambio de UA a UK. |
| UA 14 | prefix | alphanumeric | Rishikesh | Uttarakhand | no | Histórico bajo Uttaranchal hasta el 31 de octubre de 2007; el número de oficina se mantuvo igual en el cambio de UA a UK. |
| UA 15 | prefix | alphanumeric | Kotdwar | Uttarakhand | no | Histórico bajo Uttaranchal hasta el 31 de octubre de 2007; el número de oficina se mantuvo igual en el cambio de UA a UK. |
| UA 16 | prefix | alphanumeric | Vikasnagar | Uttarakhand | no | Histórico bajo Uttaranchal hasta el 31 de octubre de 2007; el número de oficina se mantuvo igual en el cambio de UA a UK. |
| UA 17 | prefix | alphanumeric | Roorkee | Uttarakhand | no | Histórico bajo Uttaranchal hasta el 31 de octubre de 2007; el número de oficina se mantuvo igual en el cambio de UA a UK. |
| UA 18 | prefix | alphanumeric | Kashipur | Uttarakhand | no | Histórico bajo Uttaranchal hasta el 31 de octubre de 2007; el número de oficina se mantuvo igual en el cambio de UA a UK. |
| UA 19 | prefix | alphanumeric | Ramnagar | Uttarakhand | no | Histórico bajo Uttaranchal hasta el 31 de octubre de 2007; el número de oficina se mantuvo igual en el cambio de UA a UK. |
| UA 20 | prefix | alphanumeric | Ranikhet | Uttarakhand | no | Histórico bajo Uttaranchal hasta el 31 de octubre de 2007; el número de oficina se mantuvo igual en el cambio de UA a UK. |
| UK 01 | prefix | alphanumeric | Almora | Uttarakhand | sí |  |
| UK 02 | prefix | alphanumeric | Bageshwar | Uttarakhand | sí |  |
| UK 03 | prefix | alphanumeric | Champawat | Uttarakhand | sí |  |
| UK 04 | prefix | alphanumeric | Haldwani | Uttarakhand | sí |  |
| UK 05 | prefix | alphanumeric | Pithoragarh | Uttarakhand | sí |  |
| UK 06 | prefix | alphanumeric | Rudrapur | Uttarakhand | sí |  |
| UK 07 | prefix | alphanumeric | Dehradun | Uttarakhand | sí |  |
| UK 08 | prefix | alphanumeric | Haridwar | Uttarakhand | sí |  |
| UK 09 | prefix | alphanumeric | Tehri | Uttarakhand | sí |  |
| UK 10 | prefix | alphanumeric | Uttarkashi | Uttarakhand | sí |  |
| UK 11 | prefix | alphanumeric | Gopeshwar | Uttarakhand | sí |  |
| UK 12 | prefix | alphanumeric | Pauri | Uttarakhand | sí |  |
| UK 13 | prefix | alphanumeric | Rudraprayag | Uttarakhand | sí |  |
| UK 14 | prefix | alphanumeric | Rishikesh | Uttarakhand | sí |  |
| UK 15 | prefix | alphanumeric | Kotdwar | Uttarakhand | sí |  |
| UK 16 | prefix | alphanumeric | Vikasnagar | Uttarakhand | sí |  |
| UK 17 | prefix | alphanumeric | Roorkee | Uttarakhand | sí |  |
| UK 18 | prefix | alphanumeric | Kashipur | Uttarakhand | sí |  |
| UK 19 | prefix | alphanumeric | Ramnagar | Uttarakhand | sí |  |
| UK 20 | prefix | alphanumeric | Ranikhet | Uttarakhand | sí |  |
| UP 01 | prefix | alphanumeric | Almora | Uttar Pradesh | no | Retirado. Wikipedia: los códigos UP-1 a UP-10 pertenecían a distritos que hoy se encuentran en Uttarakhand. |
| UP 02 | prefix | alphanumeric | Nainital | Uttar Pradesh | no | Retirado. Wikipedia: los códigos UP-1 a UP-10 pertenecían a distritos que hoy se encuentran en Uttarakhand. |
| UP 03 | prefix | alphanumeric | Pithoragarh | Uttar Pradesh | no | Retirado. Wikipedia: los códigos UP-1 a UP-10 pertenecían a distritos que hoy se encuentran en Uttarakhand. |
| UP 04 | prefix | alphanumeric | Udham Singh Nagar | Uttar Pradesh | no | Retirado. Wikipedia: los códigos UP-1 a UP-10 pertenecían a distritos que hoy se encuentran en Uttarakhand. |
| UP 05 | prefix | alphanumeric | Chamoli | Uttar Pradesh | no | Retirado. Wikipedia: los códigos UP-1 a UP-10 pertenecían a distritos que hoy se encuentran en Uttarakhand. |
| UP 06 | prefix | alphanumeric | Pauri | Uttar Pradesh | no | Retirado. Wikipedia: los códigos UP-1 a UP-10 pertenecían a distritos que hoy se encuentran en Uttarakhand. |
| UP 07 | prefix | alphanumeric | Dehradun | Uttar Pradesh | no | Retirado. Wikipedia: los códigos UP-1 a UP-10 pertenecían a distritos que hoy se encuentran en Uttarakhand. |
| UP 08 | prefix | alphanumeric | Tehri | Uttar Pradesh | no | Retirado. Wikipedia: los códigos UP-1 a UP-10 pertenecían a distritos que hoy se encuentran en Uttarakhand. |
| UP 09 | prefix | alphanumeric | Uttarkashi | Uttar Pradesh | no | Retirado. Wikipedia: los códigos UP-1 a UP-10 pertenecían a distritos que hoy se encuentran en Uttarakhand. |
| UP 10 | prefix | alphanumeric | Haridwar | Uttar Pradesh | no | Retirado. Wikipedia: los códigos UP-1 a UP-10 pertenecían a distritos que hoy se encuentran en Uttarakhand. |
| UP 11 | prefix | alphanumeric | Saharanpur | Uttar Pradesh | sí |  |
| UP 12 | prefix | alphanumeric | Muzaffarnagar | Uttar Pradesh | sí |  |
| UP 13 | prefix | alphanumeric | Bulandshahr | Uttar Pradesh | sí |  |
| UP 14 | prefix | alphanumeric | Ghaziabad | Uttar Pradesh | sí |  |
| UP 15 | prefix | alphanumeric | Meerut | Uttar Pradesh | sí |  |
| UP 16 | prefix | alphanumeric | Noida | Uttar Pradesh | sí |  |
| UP 17 | prefix | alphanumeric | Baghpat | Uttar Pradesh | sí |  |
| UP 19 | prefix | alphanumeric | Shamli | Uttar Pradesh | sí |  |
| UP 20 | prefix | alphanumeric | Bijnor | Uttar Pradesh | sí |  |
| UP 21 | prefix | alphanumeric | Moradabad | Uttar Pradesh | sí |  |
| UP 22 | prefix | alphanumeric | Rampur | Uttar Pradesh | sí |  |
| UP 23 | prefix | alphanumeric | Amroha | Uttar Pradesh | sí |  |
| UP 24 | prefix | alphanumeric | Badaun | Uttar Pradesh | sí |  |
| UP 25 | prefix | alphanumeric | Bareilly | Uttar Pradesh | sí |  |
| UP 26 | prefix | alphanumeric | Pilibhit | Uttar Pradesh | sí |  |
| UP 27 | prefix | alphanumeric | Shahjahanpur | Uttar Pradesh | sí |  |
| UP 30 | prefix | alphanumeric | Hardoi | Uttar Pradesh | sí |  |
| UP 31 | prefix | alphanumeric | Lakhimpur | Uttar Pradesh | sí |  |
| UP 32 | prefix | alphanumeric | Lucknow | Uttar Pradesh | sí |  |
| UP 33 | prefix | alphanumeric | Raebareli | Uttar Pradesh | sí |  |
| UP 34 | prefix | alphanumeric | Sitapur | Uttar Pradesh | sí |  |
| UP 35 | prefix | alphanumeric | Unnao | Uttar Pradesh | sí |  |
| UP 36 | prefix | alphanumeric | Amethi | Uttar Pradesh | sí |  |
| UP 37 | prefix | alphanumeric | Hapur | Uttar Pradesh | sí |  |
| UP 38 | prefix | alphanumeric | Bahjoi | Uttar Pradesh | sí |  |
| UP 40 | prefix | alphanumeric | Bahraich | Uttar Pradesh | sí |  |
| UP 41 | prefix | alphanumeric | Barabanki | Uttar Pradesh | sí |  |
| UP 42 | prefix | alphanumeric | Ayodhya | Uttar Pradesh | sí |  |
| UP 43 | prefix | alphanumeric | Gonda | Uttar Pradesh | sí |  |
| UP 44 | prefix | alphanumeric | Sultanpur | Uttar Pradesh | sí |  |
| UP 45 | prefix | alphanumeric | Akbarpur | Uttar Pradesh | sí |  |
| UP 46 | prefix | alphanumeric | Shravasti | Uttar Pradesh | sí |  |
| UP 47 | prefix | alphanumeric | Balrampur | Uttar Pradesh | sí |  |
| UP 50 | prefix | alphanumeric | Azamgarh | Uttar Pradesh | sí |  |
| UP 51 | prefix | alphanumeric | Basti | Uttar Pradesh | sí |  |
| UP 52 | prefix | alphanumeric | Deoria | Uttar Pradesh | sí |  |
| UP 53 | prefix | alphanumeric | Gorakhpur | Uttar Pradesh | sí |  |
| UP 54 | prefix | alphanumeric | Mau | Uttar Pradesh | sí |  |
| UP 55 | prefix | alphanumeric | Siddharthnagar | Uttar Pradesh | sí |  |
| UP 56 | prefix | alphanumeric | Maharajganj | Uttar Pradesh | sí |  |
| UP 57 | prefix | alphanumeric | Padrauna | Uttar Pradesh | sí |  |
| UP 58 | prefix | alphanumeric | Khalilabad | Uttar Pradesh | sí |  |
| UP 60 | prefix | alphanumeric | Ballia | Uttar Pradesh | sí |  |
| UP 61 | prefix | alphanumeric | Ghazipur | Uttar Pradesh | sí |  |
| UP 62 | prefix | alphanumeric | Jaunpur | Uttar Pradesh | sí |  |
| UP 63 | prefix | alphanumeric | Mirzapur | Uttar Pradesh | sí |  |
| UP 64 | prefix | alphanumeric | Robertsganj | Uttar Pradesh | sí |  |
| UP 65 | prefix | alphanumeric | Varanasi | Uttar Pradesh | sí |  |
| UP 66 | prefix | alphanumeric | Gyanpur | Uttar Pradesh | sí |  |
| UP 67 | prefix | alphanumeric | Chandauli | Uttar Pradesh | sí |  |
| UP 70 | prefix | alphanumeric | Prayagraj | Uttar Pradesh | sí |  |
| UP 71 | prefix | alphanumeric | Fatehpur | Uttar Pradesh | sí |  |
| UP 72 | prefix | alphanumeric | Pratapgarh | Uttar Pradesh | sí |  |
| UP 73 | prefix | alphanumeric | Manjhanpur | Uttar Pradesh | sí |  |
| UP 74 | prefix | alphanumeric | Kannauj | Uttar Pradesh | sí |  |
| UP 75 | prefix | alphanumeric | Etawah | Uttar Pradesh | sí |  |
| UP 76 | prefix | alphanumeric | Farrukhabad | Uttar Pradesh | sí |  |
| UP 77 | prefix | alphanumeric | Akbarpur | Uttar Pradesh | sí |  |
| UP 78 | prefix | alphanumeric | Kanpur | Uttar Pradesh | sí |  |
| UP 79 | prefix | alphanumeric | Auraiya | Uttar Pradesh | sí |  |
| UP 80 | prefix | alphanumeric | Agra | Uttar Pradesh | sí |  |
| UP 81 | prefix | alphanumeric | Aligarh | Uttar Pradesh | sí |  |
| UP 82 | prefix | alphanumeric | Etah | Uttar Pradesh | sí |  |
| UP 83 | prefix | alphanumeric | Firozabad | Uttar Pradesh | sí |  |
| UP 84 | prefix | alphanumeric | Mainpuri | Uttar Pradesh | sí |  |
| UP 85 | prefix | alphanumeric | Mathura | Uttar Pradesh | sí |  |
| UP 86 | prefix | alphanumeric | Hathras | Uttar Pradesh | sí |  |
| UP 87 | prefix | alphanumeric | Kasganj | Uttar Pradesh | sí |  |
| UP 90 | prefix | alphanumeric | Banda | Uttar Pradesh | sí |  |
| UP 91 | prefix | alphanumeric | Hamirpur | Uttar Pradesh | sí |  |
| UP 92 | prefix | alphanumeric | Jalaun | Uttar Pradesh | sí |  |
| UP 93 | prefix | alphanumeric | Jhansi | Uttar Pradesh | sí |  |
| UP 94 | prefix | alphanumeric | Lalitpur | Uttar Pradesh | sí |  |
| UP 95 | prefix | alphanumeric | Mahoba | Uttar Pradesh | sí |  |
| UP 96 | prefix | alphanumeric | Chitrakoot Dham | Uttar Pradesh | sí |  |
| WB 01 | prefix | alphanumeric | Beltala (vehículos de dos ruedas) | Bengala Occidental | sí |  |
| WB 02 | prefix | alphanumeric | Beltala (vehículos particulares de cuatro ruedas) | Bengala Occidental | no | Retirado; la lista de Wikipedia indica la supresión o sustitución de esta serie. |
| WB 03 | prefix | alphanumeric | Beltala (vehículos comerciales de transporte de mercancías) | Bengala Occidental | no | Retirado; la lista de Wikipedia indica la supresión o sustitución de esta serie. |
| WB 04 | prefix | alphanumeric | Beltala (vehículos comerciales de transporte de pasajeros) | Bengala Occidental | sí |  |
| WB 05 | prefix | alphanumeric | Kasba (vehículos comerciales) | Bengala Occidental | sí |  |
| WB 06 | prefix | alphanumeric | Kasba (vehículos particulares) | Bengala Occidental | no | Retirado; la lista de Wikipedia indica la supresión o sustitución de esta serie. |
| WB 07 | prefix | alphanumeric | Salt Lake (vehículos comerciales) | Bengala Occidental | no | Retirado; la lista de Wikipedia indica la supresión o sustitución de esta serie. |
| WB 08 | prefix | alphanumeric | Salt Lake (vehículos particulares) | Bengala Occidental | no | Retirado; la lista de Wikipedia indica la supresión o sustitución de esta serie. |
| WB 09 | prefix | alphanumeric | Behala (vehículos comerciales) | Bengala Occidental | no | Retirado; la lista de Wikipedia indica la supresión o sustitución de esta serie. |
| WB 10 | prefix | alphanumeric | Behala (vehículos particulares) | Bengala Occidental | no | Retirado; la lista de Wikipedia indica la supresión o sustitución de esta serie. |
| WB 11 | prefix | alphanumeric | Howrah (vehículos comerciales) | Bengala Occidental | no | Retirado; la lista de Wikipedia indica la supresión o sustitución de esta serie. |
| WB 12 | prefix | alphanumeric | Howrah (vehículos particulares) | Bengala Occidental | no | Retirado; la lista de Wikipedia indica la supresión o sustitución de esta serie. |
| WB 13 | prefix | alphanumeric | Uluberia (vehículos comerciales) | Bengala Occidental | no | Retirado; la lista de Wikipedia indica la supresión o sustitución de esta serie. |
| WB 14 | prefix | alphanumeric | Uluberia (vehículos particulares) | Bengala Occidental | no | Retirado; la lista de Wikipedia indica la supresión o sustitución de esta serie. |
| WB 15 | prefix | alphanumeric | Chinsurah (vehículos comerciales) | Bengala Occidental | no | Retirado; la lista de Wikipedia indica la supresión o sustitución de esta serie. |
| WB 16 | prefix | alphanumeric | Chinsurah (vehículos particulares) | Bengala Occidental | no | Retirado; la lista de Wikipedia indica la supresión o sustitución de esta serie. |
| WB 17 | prefix | alphanumeric | Serampore (vehículos comerciales) | Bengala Occidental | sí |  |
| WB 18 | prefix | alphanumeric | Serampore (vehículos particulares) | Bengala Occidental | no | Retirado; la lista de Wikipedia indica la supresión o sustitución de esta serie. |
| WB 19 | prefix | alphanumeric | Alipore (vehículos comerciales) | Bengala Occidental | sí |  |
| WB 20 | prefix | alphanumeric | Alipore (vehículos particulares) | Bengala Occidental | no | Retirado; la lista de Wikipedia indica la supresión o sustitución de esta serie. |
| WB 21 | prefix | alphanumeric | Basirhat (vehículos comerciales) | Bengala Occidental | sí |  |
| WB 22 | prefix | alphanumeric | Basirhat (vehículos particulares) | Bengala Occidental | sí |  |
| WB 23 | prefix | alphanumeric | Barrackpore (vehículos comerciales) | Bengala Occidental | sí |  |
| WB 24 | prefix | alphanumeric | Barrackpore (vehículos particulares) | Bengala Occidental | no | Retirado; la lista de Wikipedia indica la supresión o sustitución de esta serie. |
| WB 25 | prefix | alphanumeric | Barasat (vehículos comerciales) | Bengala Occidental | no | Retirado; la lista de Wikipedia indica la supresión o sustitución de esta serie. |
| WB 26 | prefix | alphanumeric | Barasat (vehículos particulares) | Bengala Occidental | no | Retirado; la lista de Wikipedia indica la supresión o sustitución de esta serie. |
| WB 27 | prefix | alphanumeric | Bangaon (vehículos comerciales) | Bengala Occidental | sí |  |
| WB 28 | prefix | alphanumeric | Bangaon (vehículos particulares) | Bengala Occidental | sí |  |
| WB 29 | prefix | alphanumeric | Tamluk (vehículos comerciales) | Bengala Occidental | sí |  |
| WB 30 | prefix | alphanumeric | Tamluk (vehículos particulares) | Bengala Occidental | sí |  |
| WB 31 | prefix | alphanumeric | Contai (vehículos comerciales) | Bengala Occidental | no | Retirado; la lista de Wikipedia indica la supresión o sustitución de esta serie. |
| WB 32 | prefix | alphanumeric | Contai (vehículos particulares) | Bengala Occidental | sí |  |
| WB 33 | prefix | alphanumeric | Medinipur (vehículos comerciales) | Bengala Occidental | sí |  |
| WB 34 | prefix | alphanumeric | Medinipur (vehículos particulares) | Bengala Occidental | sí |  |
| WB 35 | prefix | alphanumeric | Kharagpur (vehículos comerciales) | Bengala Occidental | sí |  |
| WB 36 | prefix | alphanumeric | Kharagpur (vehículos particulares) | Bengala Occidental | sí |  |
| WB 37 | prefix | alphanumeric | Asansol (vehículos comerciales) | Bengala Occidental | sí |  |
| WB 38 | prefix | alphanumeric | Asansol (vehículos particulares) | Bengala Occidental | sí |  |
| WB 39 | prefix | alphanumeric | Durgapur (vehículos comerciales); aquí también se matriculan los autobuses de SBSTC. | Bengala Occidental | sí |  |
| WB 40 | prefix | alphanumeric | Durgapur (vehículos particulares) | Bengala Occidental | sí |  |
| WB 41 | prefix | alphanumeric | Bardhaman (vehículos comerciales) | Bengala Occidental | sí |  |
| WB 42 | prefix | alphanumeric | Bardhaman (vehículos particulares) | Bengala Occidental | sí |  |
| WB 43 | prefix | alphanumeric | Kalna (vehículos comerciales) | Bengala Occidental | sí |  |
| WB 44 | prefix | alphanumeric | Kalna (vehículos particulares) | Bengala Occidental | sí |  |
| WB 45 | prefix | alphanumeric | Rampurhat (vehículos comerciales) | Bengala Occidental | sí |  |
| WB 46 | prefix | alphanumeric | Rampurhat (vehículos particulares) | Bengala Occidental | sí |  |
| WB 47 | prefix | alphanumeric | Bolpur (vehículos comerciales) | Bengala Occidental | sí |  |
| WB 48 | prefix | alphanumeric | Bolpur (vehículos particulares) | Bengala Occidental | sí |  |
| WB 49 | prefix | alphanumeric | Jhargram (vehículos comerciales) | Bengala Occidental | sí |  |
| WB 50 | prefix | alphanumeric | Jhargram (vehículos particulares) | Bengala Occidental | sí |  |
| WB 51 | prefix | alphanumeric | Krishnanagar (vehículos comerciales) | Bengala Occidental | sí |  |
| WB 52 | prefix | alphanumeric | Krishnanagar (vehículos particulares) | Bengala Occidental | sí |  |
| WB 53 | prefix | alphanumeric | Birbhum (vehículos comerciales) | Bengala Occidental | sí |  |
| WB 54 | prefix | alphanumeric | Birbhum (vehículos particulares) | Bengala Occidental | sí |  |
| WB 55 | prefix | alphanumeric | Purulia (vehículos comerciales) | Bengala Occidental | sí |  |
| WB 56 | prefix | alphanumeric | Purulia (vehículos particulares) | Bengala Occidental | sí |  |
| WB 57 | prefix | alphanumeric | Murshidabad (vehículos comerciales) | Bengala Occidental | sí |  |
| WB 58 | prefix | alphanumeric | Murshidabad (vehículos particulares) | Bengala Occidental | sí |  |
| WB 59 | prefix | alphanumeric | Raiganj (vehículos comerciales) | Bengala Occidental | sí |  |
| WB 60 | prefix | alphanumeric | Raiganj (vehículos particulares) | Bengala Occidental | sí |  |
| WB 61 | prefix | alphanumeric | Balurghat (vehículos comerciales) | Bengala Occidental | sí |  |
| WB 62 | prefix | alphanumeric | Balurghat (vehículos particulares) | Bengala Occidental | sí |  |
| WB 63 | prefix | alphanumeric | Cooch Behar (vehículos comerciales); aquí también se matriculan los autobuses de NBSTC. | Bengala Occidental | sí |  |
| WB 64 | prefix | alphanumeric | Cooch Behar (vehículos particulares) | Bengala Occidental | sí |  |
| WB 65 | prefix | alphanumeric | Ciudad de Malda (vehículos comerciales) | Bengala Occidental | sí |  |
| WB 66 | prefix | alphanumeric | Ciudad de Malda (vehículos particulares) | Bengala Occidental | sí |  |
| WB 67 | prefix | alphanumeric | Bankura (vehículos comerciales) | Bengala Occidental | sí |  |
| WB 68 | prefix | alphanumeric | Bankura (vehículos particulares) | Bengala Occidental | sí |  |
| WB 69 | prefix | alphanumeric | Alipurduar (vehículos comerciales) | Bengala Occidental | sí |  |
| WB 70 | prefix | alphanumeric | Alipurduar (vehículos particulares) | Bengala Occidental | sí |  |
| WB 71 | prefix | alphanumeric | Jalpaiguri (vehículos comerciales) | Bengala Occidental | sí |  |
| WB 72 | prefix | alphanumeric | Jalpaiguri (vehículos particulares) | Bengala Occidental | sí |  |
| WB 73 | prefix | alphanumeric | Siliguri (vehículos comerciales) | Bengala Occidental | no | Retirado; la lista de Wikipedia indica la supresión o sustitución de esta serie. |
| WB 74 | prefix | alphanumeric | Siliguri (vehículos particulares) | Bengala Occidental | no | Retirado; la lista de Wikipedia indica la supresión o sustitución de esta serie. |
| WB 75 | prefix | alphanumeric | Katwa (vehículos particulares y comerciales) | Bengala Occidental | sí |  |
| WB 76 | prefix | alphanumeric | Darjeeling (vehículos comerciales) | Bengala Occidental | sí |  |
| WB 77 | prefix | alphanumeric | Darjeeling (vehículos particulares) | Bengala Occidental | sí |  |
| WB 78 | prefix | alphanumeric | Kalimpong (vehículos comerciales) | Bengala Occidental | sí |  |
| WB 79 | prefix | alphanumeric | Kalimpong (vehículos particulares) | Bengala Occidental | sí |  |
| WB 80 | prefix | alphanumeric | Manbazar (vehículos particulares y comerciales) | Bengala Occidental | sí |  |
| WB 81 | prefix | alphanumeric | Raghunathpur (vehículos comerciales) | Bengala Occidental | sí |  |
| WB 82 | prefix | alphanumeric | Raghunathpur (vehículos particulares) | Bengala Occidental | sí |  |
| WB 83 | prefix | alphanumeric | Chanchal (vehículos comerciales) | Bengala Occidental | sí |  |
| WB 84 | prefix | alphanumeric | Chanchal (vehículos particulares) | Bengala Occidental | sí |  |
| WB 85 | prefix | alphanumeric | Mathabhanga (vehículos comerciales) | Bengala Occidental | sí |  |
| WB 86 | prefix | alphanumeric | Mathabhanga (vehículos particulares) | Bengala Occidental | sí |  |
| WB 87 | prefix | alphanumeric | Bishnupur (vehículos comerciales) | Bengala Occidental | sí |  |
| WB 88 | prefix | alphanumeric | Bishnupur (vehículos particulares) | Bengala Occidental | sí |  |
| WB 89 | prefix | alphanumeric | Kalyani (vehículos comerciales) | Bengala Occidental | sí |  |
| WB 90 | prefix | alphanumeric | Kalyani (vehículos particulares) | Bengala Occidental | sí |  |
| WB 91 | prefix | alphanumeric | Islampur (vehículos comerciales) | Bengala Occidental | sí |  |
| WB 92 | prefix | alphanumeric | Islampur (vehículos particulares) | Bengala Occidental | sí |  |
| WB 93 | prefix | alphanumeric | Jangipur (vehículos comerciales) | Bengala Occidental | sí |  |
| WB 94 | prefix | alphanumeric | Jangipur (vehículos particulares) | Bengala Occidental | sí |  |
| WB 95 | prefix | alphanumeric | Baruipur (vehículos comerciales) | Bengala Occidental | sí |  |
| WB 96 | prefix | alphanumeric | Baruipur (vehículos particulares) | Bengala Occidental | sí |  |
| WB 97 | prefix | alphanumeric | Diamond Harbour (vehículos comerciales) | Bengala Occidental | sí |  |
| WB 98 | prefix | alphanumeric | Canning (todos los vehículos) | Bengala Occidental | sí |  |
| WB 99 | prefix | alphanumeric | Kandi (vehículos particulares y comerciales) | Bengala Occidental | sí |  |
