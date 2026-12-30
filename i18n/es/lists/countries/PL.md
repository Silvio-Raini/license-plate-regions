# Polonia (PL)

- Continente: Europa
- Registros: 1094 (703 activos, 391 inactivos)
- Datos: [`PL.json`](../../data/countries/PL.json)
- Notas: [`PL.md`](../../notes/PL.md)
- Fuentes: [`PL.md`](../../sources/PL.md)

## Información adicional

# Polonia (PL)

**Actual:** Los primeros dos o tres caracteres indican Voivodato (primera letra) y Powiat o ciudad independiente. La base jurídica es el Apéndice 13 del Reglamento Dz.U. 2024 pos. 1709 con los cambios 2025 poz. 939 y 2026 pos. 891. Las matrículas reducidas sólo llevan la letra de voivodato, las individuales y temporales llevan la letra más un número (0-9).

**Contenido:** Letras de voivodato, códigos de letras y dígitos, todos los códigos de powiat (380 powiats), STY, NOG, DB (caducados) y los códigos del sistema 1976-2000 (`Polen` como región principal).

**Acerca de la regla para `is_active`:** La letra principal con el primer código de un condado, así como otros códigos para los cuales wptr.pl produce una salida, están activos. Los códigos restantes asignados en el reglamento (especialmente con la segunda letra de voivodato) están en reserva con `false`. Esta es mi propia interpretación. LVB, ICZ, JNT, MGN, MKA y MOS están activos, creados en wptr.pl, pero aún sin placa grabada.

**Casos especiales:**
- Los códigos de diferentes épocas aparecen dos veces (por ejemplo, PL: Płock hasta el año 2000, hoy Leszno).
- Varsovia tiene muchos códigos W; los distritos de la ciudad están en `notes`.
- La Wikipedia en inglés nombra XD, VW, MO, YZ, IK, JR, AE para las ciudades. wptr.pl no muestra ningún resultado (aparentemente relacionado con paneles reducidos), por lo que figura como reserva.

**Lagunas:**
- Faltan sistemas anteriores a 1976 (incluidos los de 1956 a 1976, inválidos desde 1983).
- Faltan códigos temporales de 1976 (letra + número).
- Se omiten las combinaciones que nunca se utilizaron en 1976 (BS, CO, EB, GR, KF, KY, PE, TE, TW, SB, SF, SO, ZC, OR, WM, WV).
- Se excluyen las matrículas de servicio y autoridad (H…) según se especifica.

## Fuentes

# Fuentes PL (consultado el 30.12.2026)

- Reglamento Dz.U. 2024 pos. 1709, Apéndice 13 (oficial): https://api.sejm.gov.pl/eli/acts/DU/2024/1709/text.html
- Cambio 2025 pos. 939: https://api.sejm.gov.pl/eli/acts/DU/2025/939/text.pdf
- Cambio 2026 pos. 891: https://api.sejm.gov.pl/eli/acts/DU/2026/891/text.pdf
- Cambio 2026 pos. 1582 (Apéndice 13 sin cambios): https://api.sejm.gov.pl/eli/acts/DU/2026/1582/text.pdf
- https://pl.wikipedia.org/wiki/Tablice_rejestracyjne_w_Polsce
- https://pl.wikipedia.org/wiki/Historyczne_tablice_rejestracyjne_w_Polsce
- https://en.wikipedia.org/wiki/Vehicle_registration_plates_of_Poland
- Estados de emisión por código: https://wptr.pl/index.php?dz=praktyka&pdz=numery&sekcja=zo&ps=<Buchstabe>&powiat=1
- https://tvn24.pl/tvnwarszawa/najnowsze/nowe-tablice-rejestracyjne-7172120

## Códigos

| Código | Posición | Tipo | Región | Región superior | Activo | Notas |
| --- | --- | --- | --- | --- | --- | --- |
| D | prefix | letters | województwo dolnośląskie | Polen | sí | Letra de voivodato (primera letra de cada matrícula); solo en tablas reducidas |
| D0 | prefix | alphanumeric | województwo dolnośląskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| D1 | prefix | alphanumeric | województwo dolnośląskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| D2 | prefix | alphanumeric | województwo dolnośląskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| D3 | prefix | alphanumeric | województwo dolnośląskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| D4 | prefix | alphanumeric | województwo dolnośląskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| D5 | prefix | alphanumeric | województwo dolnośląskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| D6 | prefix | alphanumeric | województwo dolnośląskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| D7 | prefix | alphanumeric | województwo dolnośląskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| D8 | prefix | alphanumeric | województwo dolnośląskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| D9 | prefix | alphanumeric | województwo dolnośląskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| V | prefix | letters | województwo dolnośląskie | Polen | sí | Segunda letra de voivodato; entre otras cosas en placas reducidas |
| V0 | prefix | alphanumeric | województwo dolnośląskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| V1 | prefix | alphanumeric | województwo dolnośląskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| V2 | prefix | alphanumeric | województwo dolnośląskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| V3 | prefix | alphanumeric | województwo dolnośląskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| V4 | prefix | alphanumeric | województwo dolnośląskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| V5 | prefix | alphanumeric | województwo dolnośląskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| V6 | prefix | alphanumeric | województwo dolnośląskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| V7 | prefix | alphanumeric | województwo dolnośląskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| V8 | prefix | alphanumeric | województwo dolnośląskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| V9 | prefix | alphanumeric | województwo dolnośląskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| C | prefix | letters | województwo kujawsko-pomorskie | Polen | sí | Letra de voivodato (primera letra de cada matrícula); solo en tablas reducidas |
| C0 | prefix | alphanumeric | województwo kujawsko-pomorskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| C1 | prefix | alphanumeric | województwo kujawsko-pomorskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| C2 | prefix | alphanumeric | województwo kujawsko-pomorskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| C3 | prefix | alphanumeric | województwo kujawsko-pomorskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| C4 | prefix | alphanumeric | województwo kujawsko-pomorskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| C5 | prefix | alphanumeric | województwo kujawsko-pomorskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| C6 | prefix | alphanumeric | województwo kujawsko-pomorskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| C7 | prefix | alphanumeric | województwo kujawsko-pomorskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| C8 | prefix | alphanumeric | województwo kujawsko-pomorskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| C9 | prefix | alphanumeric | województwo kujawsko-pomorskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| L | prefix | letters | województwo lubelskie | Polen | sí | Letra de voivodato (primera letra de cada matrícula); solo en tablas reducidas |
| L0 | prefix | alphanumeric | województwo lubelskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| L1 | prefix | alphanumeric | województwo lubelskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| L2 | prefix | alphanumeric | województwo lubelskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| L3 | prefix | alphanumeric | województwo lubelskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| L4 | prefix | alphanumeric | województwo lubelskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| L5 | prefix | alphanumeric | województwo lubelskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| L6 | prefix | alphanumeric | województwo lubelskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| L7 | prefix | alphanumeric | województwo lubelskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| L8 | prefix | alphanumeric | województwo lubelskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| L9 | prefix | alphanumeric | województwo lubelskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| F | prefix | letters | województwo lubuskie | Polen | sí | Letra de voivodato (primera letra de cada matrícula); solo en tablas reducidas |
| F0 | prefix | alphanumeric | województwo lubuskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| F1 | prefix | alphanumeric | województwo lubuskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| F2 | prefix | alphanumeric | województwo lubuskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| F3 | prefix | alphanumeric | województwo lubuskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| F4 | prefix | alphanumeric | województwo lubuskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| F5 | prefix | alphanumeric | województwo lubuskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| F6 | prefix | alphanumeric | województwo lubuskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| F7 | prefix | alphanumeric | województwo lubuskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| F8 | prefix | alphanumeric | województwo lubuskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| F9 | prefix | alphanumeric | województwo lubuskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| E | prefix | letters | województwo łódzkie | Polen | sí | Letra de voivodato (primera letra de cada matrícula); solo en tablas reducidas |
| E0 | prefix | alphanumeric | województwo łódzkie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| E1 | prefix | alphanumeric | województwo łódzkie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| E2 | prefix | alphanumeric | województwo łódzkie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| E3 | prefix | alphanumeric | województwo łódzkie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| E4 | prefix | alphanumeric | województwo łódzkie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| E5 | prefix | alphanumeric | województwo łódzkie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| E6 | prefix | alphanumeric | województwo łódzkie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| E7 | prefix | alphanumeric | województwo łódzkie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| E8 | prefix | alphanumeric | województwo łódzkie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| E9 | prefix | alphanumeric | województwo łódzkie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| K | prefix | letters | województwo małopolskie | Polen | sí | Letra de voivodato (primera letra de cada matrícula); solo en tablas reducidas |
| K0 | prefix | alphanumeric | województwo małopolskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| K1 | prefix | alphanumeric | województwo małopolskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| K2 | prefix | alphanumeric | województwo małopolskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| K3 | prefix | alphanumeric | województwo małopolskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| K4 | prefix | alphanumeric | województwo małopolskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| K5 | prefix | alphanumeric | województwo małopolskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| K6 | prefix | alphanumeric | województwo małopolskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| K7 | prefix | alphanumeric | województwo małopolskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| K8 | prefix | alphanumeric | województwo małopolskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| K9 | prefix | alphanumeric | województwo małopolskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| J | prefix | letters | województwo małopolskie | Polen | sí | Segunda letra de voivodato; entre otras cosas en placas reducidas |
| J0 | prefix | alphanumeric | województwo małopolskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| J1 | prefix | alphanumeric | województwo małopolskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| J2 | prefix | alphanumeric | województwo małopolskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| J3 | prefix | alphanumeric | województwo małopolskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| J4 | prefix | alphanumeric | województwo małopolskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| J5 | prefix | alphanumeric | województwo małopolskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| J6 | prefix | alphanumeric | województwo małopolskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| J7 | prefix | alphanumeric | województwo małopolskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| J8 | prefix | alphanumeric | województwo małopolskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| J9 | prefix | alphanumeric | województwo małopolskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| W | prefix | letters | województwo mazowieckie | Polen | sí | Letra de voivodato (primera letra de cada matrícula); solo en tablas reducidas |
| W0 | prefix | alphanumeric | województwo mazowieckie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| W1 | prefix | alphanumeric | województwo mazowieckie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| W2 | prefix | alphanumeric | województwo mazowieckie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| W3 | prefix | alphanumeric | województwo mazowieckie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| W4 | prefix | alphanumeric | województwo mazowieckie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| W5 | prefix | alphanumeric | województwo mazowieckie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| W6 | prefix | alphanumeric | województwo mazowieckie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| W7 | prefix | alphanumeric | województwo mazowieckie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| W8 | prefix | alphanumeric | województwo mazowieckie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| W9 | prefix | alphanumeric | województwo mazowieckie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| A | prefix | letters | województwo mazowieckie | Polen | sí | Segunda letra de voivodato; entre otras cosas en placas reducidas |
| A0 | prefix | alphanumeric | województwo mazowieckie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| A1 | prefix | alphanumeric | województwo mazowieckie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| A2 | prefix | alphanumeric | województwo mazowieckie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| A3 | prefix | alphanumeric | województwo mazowieckie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| A4 | prefix | alphanumeric | województwo mazowieckie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| A5 | prefix | alphanumeric | województwo mazowieckie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| A6 | prefix | alphanumeric | województwo mazowieckie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| A7 | prefix | alphanumeric | województwo mazowieckie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| A8 | prefix | alphanumeric | województwo mazowieckie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| A9 | prefix | alphanumeric | województwo mazowieckie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| O | prefix | letters | województwo opolskie | Polen | sí | Letra de voivodato (primera letra de cada matrícula); solo en tablas reducidas |
| O0 | prefix | alphanumeric | województwo opolskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| O1 | prefix | alphanumeric | województwo opolskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| O2 | prefix | alphanumeric | województwo opolskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| O3 | prefix | alphanumeric | województwo opolskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| O4 | prefix | alphanumeric | województwo opolskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| O5 | prefix | alphanumeric | województwo opolskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| O6 | prefix | alphanumeric | województwo opolskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| O7 | prefix | alphanumeric | województwo opolskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| O8 | prefix | alphanumeric | województwo opolskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| O9 | prefix | alphanumeric | województwo opolskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| R | prefix | letters | województwo podkarpackie | Polen | sí | Letra de voivodato (primera letra de cada matrícula); solo en tablas reducidas |
| R0 | prefix | alphanumeric | województwo podkarpackie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| R1 | prefix | alphanumeric | województwo podkarpackie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| R2 | prefix | alphanumeric | województwo podkarpackie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| R3 | prefix | alphanumeric | województwo podkarpackie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| R4 | prefix | alphanumeric | województwo podkarpackie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| R5 | prefix | alphanumeric | województwo podkarpackie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| R6 | prefix | alphanumeric | województwo podkarpackie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| R7 | prefix | alphanumeric | województwo podkarpackie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| R8 | prefix | alphanumeric | województwo podkarpackie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| R9 | prefix | alphanumeric | województwo podkarpackie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| Y | prefix | letters | województwo podkarpackie | Polen | sí | Segunda letra de voivodato; entre otras cosas en placas reducidas |
| Y0 | prefix | alphanumeric | województwo podkarpackie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| Y1 | prefix | alphanumeric | województwo podkarpackie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| Y2 | prefix | alphanumeric | województwo podkarpackie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| Y3 | prefix | alphanumeric | województwo podkarpackie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| Y4 | prefix | alphanumeric | województwo podkarpackie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| Y5 | prefix | alphanumeric | województwo podkarpackie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| Y6 | prefix | alphanumeric | województwo podkarpackie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| Y7 | prefix | alphanumeric | województwo podkarpackie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| Y8 | prefix | alphanumeric | województwo podkarpackie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| Y9 | prefix | alphanumeric | województwo podkarpackie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| B | prefix | letters | województwo podlaskie | Polen | sí | Letra de voivodato (primera letra de cada matrícula); solo en tablas reducidas |
| B0 | prefix | alphanumeric | województwo podlaskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| B1 | prefix | alphanumeric | województwo podlaskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| B2 | prefix | alphanumeric | województwo podlaskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| B3 | prefix | alphanumeric | województwo podlaskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| B4 | prefix | alphanumeric | województwo podlaskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| B5 | prefix | alphanumeric | województwo podlaskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| B6 | prefix | alphanumeric | województwo podlaskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| B7 | prefix | alphanumeric | województwo podlaskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| B8 | prefix | alphanumeric | województwo podlaskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| B9 | prefix | alphanumeric | województwo podlaskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| G | prefix | letters | województwo pomorskie | Polen | sí | Letra de voivodato (primera letra de cada matrícula); solo en tablas reducidas |
| G0 | prefix | alphanumeric | województwo pomorskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| G1 | prefix | alphanumeric | województwo pomorskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| G2 | prefix | alphanumeric | województwo pomorskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| G3 | prefix | alphanumeric | województwo pomorskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| G4 | prefix | alphanumeric | województwo pomorskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| G5 | prefix | alphanumeric | województwo pomorskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| G6 | prefix | alphanumeric | województwo pomorskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| G7 | prefix | alphanumeric | województwo pomorskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| G8 | prefix | alphanumeric | województwo pomorskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| G9 | prefix | alphanumeric | województwo pomorskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| X | prefix | letters | województwo pomorskie | Polen | sí | Segunda letra de voivodato; entre otras cosas en placas reducidas |
| X0 | prefix | alphanumeric | województwo pomorskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| X1 | prefix | alphanumeric | województwo pomorskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| X2 | prefix | alphanumeric | województwo pomorskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| X3 | prefix | alphanumeric | województwo pomorskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| X4 | prefix | alphanumeric | województwo pomorskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| X5 | prefix | alphanumeric | województwo pomorskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| X6 | prefix | alphanumeric | województwo pomorskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| X7 | prefix | alphanumeric | województwo pomorskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| X8 | prefix | alphanumeric | województwo pomorskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| X9 | prefix | alphanumeric | województwo pomorskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| S | prefix | letters | województwo śląskie | Polen | sí | Letra de voivodato (primera letra de cada matrícula); solo en tablas reducidas |
| S0 | prefix | alphanumeric | województwo śląskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| S1 | prefix | alphanumeric | województwo śląskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| S2 | prefix | alphanumeric | województwo śląskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| S3 | prefix | alphanumeric | województwo śląskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| S4 | prefix | alphanumeric | województwo śląskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| S5 | prefix | alphanumeric | województwo śląskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| S6 | prefix | alphanumeric | województwo śląskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| S7 | prefix | alphanumeric | województwo śląskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| S8 | prefix | alphanumeric | województwo śląskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| S9 | prefix | alphanumeric | województwo śląskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| I | prefix | letters | województwo śląskie | Polen | sí | Segunda letra de voivodato; entre otras cosas en placas reducidas |
| I0 | prefix | alphanumeric | województwo śląskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| I1 | prefix | alphanumeric | województwo śląskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| I2 | prefix | alphanumeric | województwo śląskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| I3 | prefix | alphanumeric | województwo śląskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| I4 | prefix | alphanumeric | województwo śląskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| I5 | prefix | alphanumeric | województwo śląskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| I6 | prefix | alphanumeric | województwo śląskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| I7 | prefix | alphanumeric | województwo śląskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| I8 | prefix | alphanumeric | województwo śląskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| I9 | prefix | alphanumeric | województwo śląskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| T | prefix | letters | województwo świętokrzyskie | Polen | sí | Letra de voivodato (primera letra de cada matrícula); solo en tablas reducidas |
| T0 | prefix | alphanumeric | województwo świętokrzyskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| T1 | prefix | alphanumeric | województwo świętokrzyskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| T2 | prefix | alphanumeric | województwo świętokrzyskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| T3 | prefix | alphanumeric | województwo świętokrzyskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| T4 | prefix | alphanumeric | województwo świętokrzyskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| T5 | prefix | alphanumeric | województwo świętokrzyskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| T6 | prefix | alphanumeric | województwo świętokrzyskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| T7 | prefix | alphanumeric | województwo świętokrzyskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| T8 | prefix | alphanumeric | województwo świętokrzyskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| T9 | prefix | alphanumeric | województwo świętokrzyskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| N | prefix | letters | województwo warmińsko-mazurskie | Polen | sí | Letra de voivodato (primera letra de cada matrícula); solo en tablas reducidas |
| N0 | prefix | alphanumeric | województwo warmińsko-mazurskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| N1 | prefix | alphanumeric | województwo warmińsko-mazurskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| N2 | prefix | alphanumeric | województwo warmińsko-mazurskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| N3 | prefix | alphanumeric | województwo warmińsko-mazurskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| N4 | prefix | alphanumeric | województwo warmińsko-mazurskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| N5 | prefix | alphanumeric | województwo warmińsko-mazurskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| N6 | prefix | alphanumeric | województwo warmińsko-mazurskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| N7 | prefix | alphanumeric | województwo warmińsko-mazurskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| N8 | prefix | alphanumeric | województwo warmińsko-mazurskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| N9 | prefix | alphanumeric | województwo warmińsko-mazurskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| P | prefix | letters | województwo wielkopolskie | Polen | sí | Letra de voivodato (primera letra de cada matrícula); solo en tablas reducidas |
| P0 | prefix | alphanumeric | województwo wielkopolskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| P1 | prefix | alphanumeric | województwo wielkopolskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| P2 | prefix | alphanumeric | województwo wielkopolskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| P3 | prefix | alphanumeric | województwo wielkopolskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| P4 | prefix | alphanumeric | województwo wielkopolskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| P5 | prefix | alphanumeric | województwo wielkopolskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| P6 | prefix | alphanumeric | województwo wielkopolskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| P7 | prefix | alphanumeric | województwo wielkopolskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| P8 | prefix | alphanumeric | województwo wielkopolskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| P9 | prefix | alphanumeric | województwo wielkopolskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| M | prefix | letters | województwo wielkopolskie | Polen | sí | Segunda letra de voivodato; entre otras cosas en placas reducidas |
| M0 | prefix | alphanumeric | województwo wielkopolskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| M1 | prefix | alphanumeric | województwo wielkopolskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| M2 | prefix | alphanumeric | województwo wielkopolskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| M3 | prefix | alphanumeric | województwo wielkopolskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| M4 | prefix | alphanumeric | województwo wielkopolskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| M5 | prefix | alphanumeric | województwo wielkopolskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| M6 | prefix | alphanumeric | województwo wielkopolskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| M7 | prefix | alphanumeric | województwo wielkopolskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| M8 | prefix | alphanumeric | województwo wielkopolskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| M9 | prefix | alphanumeric | województwo wielkopolskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| Z | prefix | letters | województwo zachodniopomorskie | Polen | sí | Letra de voivodato (primera letra de cada matrícula); solo en tablas reducidas |
| Z0 | prefix | alphanumeric | województwo zachodniopomorskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| Z1 | prefix | alphanumeric | województwo zachodniopomorskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| Z2 | prefix | alphanumeric | województwo zachodniopomorskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| Z3 | prefix | alphanumeric | województwo zachodniopomorskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| Z4 | prefix | alphanumeric | województwo zachodniopomorskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| Z5 | prefix | alphanumeric | województwo zachodniopomorskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| Z6 | prefix | alphanumeric | województwo zachodniopomorskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| Z7 | prefix | alphanumeric | województwo zachodniopomorskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| Z8 | prefix | alphanumeric | województwo zachodniopomorskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| Z9 | prefix | alphanumeric | województwo zachodniopomorskie | Polen | sí | Identificador de voivodato en las matrículas personalizadas y en las matrículas temporales |
| DJ | prefix | letters | Jelenia Góra | województwo dolnośląskie | sí |  |
| VJ | prefix | letters | Jelenia Góra | województwo dolnośląskie | no | Reserva con la letra V del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| DL | prefix | letters | Legnica | województwo dolnośląskie | sí |  |
| VL | prefix | letters | Legnica | województwo dolnośląskie | no | Reserva con la letra V del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| DB | prefix | letters | Wałbrzych | województwo dolnośląskie | sí |  |
| VB | prefix | letters | Wałbrzych | województwo dolnośląskie | no | Reserva con la letra V del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| DW | prefix | letters | Wrocław | województwo dolnośląskie | sí |  |
| VW | prefix | letters | Wrocław | województwo dolnośląskie | no | Reserva con la letra V del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| DX | prefix | letters | Wrocław | województwo dolnośląskie | sí | Desde mayo de 2024 para todo tipo de vehículos |
| VX | prefix | letters | Wrocław | województwo dolnośląskie | no | Reserva con la letra V del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| DBL | prefix | letters | powiat bolesławiecki | województwo dolnośląskie | sí |  |
| VBL | prefix | letters | powiat bolesławiecki | województwo dolnośląskie | no | Reserva con la letra V del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| DDZ | prefix | letters | powiat dzierżoniowski | województwo dolnośląskie | sí |  |
| VDZ | prefix | letters | powiat dzierżoniowski | województwo dolnośląskie | no | Reserva con la letra V del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| DGL | prefix | letters | powiat głogowski | województwo dolnośląskie | sí |  |
| VGL | prefix | letters | powiat głogowski | województwo dolnośląskie | no | Reserva con la letra V del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| DGR | prefix | letters | powiat górowski | województwo dolnośląskie | sí |  |
| VGR | prefix | letters | powiat górowski | województwo dolnośląskie | sí | Desde 2026, hasta ahora solo se han observado paneles individuales |
| DJA | prefix | letters | powiat jaworski | województwo dolnośląskie | sí |  |
| VJA | prefix | letters | powiat jaworski | województwo dolnośląskie | no | Reserva con la letra V del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| DJE | prefix | letters | powiat karkonoski | województwo dolnośląskie | sí |  |
| VJE | prefix | letters | powiat karkonoski | województwo dolnośląskie | no | Reserva con la letra V del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| DKA | prefix | letters | powiat kamiennogórski | województwo dolnośląskie | sí |  |
| VKA | prefix | letters | powiat kamiennogórski | województwo dolnośląskie | no | Reserva con la letra V del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| DKL | prefix | letters | powiat kłodzki | województwo dolnośląskie | sí |  |
| VKL | prefix | letters | powiat kłodzki | województwo dolnośląskie | no | Reserva con la letra V del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| DLE | prefix | letters | powiat legnicki | województwo dolnośląskie | sí |  |
| VLE | prefix | letters | powiat legnicki | województwo dolnośląskie | no | Reserva con la letra V del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| DLB | prefix | letters | powiat lubański | województwo dolnośląskie | sí |  |
| VLB | prefix | letters | powiat lubański | województwo dolnośląskie | no | Reserva con la letra V del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| DLU | prefix | letters | powiat lubiński | województwo dolnośląskie | sí |  |
| VLU | prefix | letters | powiat lubiński | województwo dolnośląskie | no | Reserva con la letra V del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| DLW | prefix | letters | powiat lwówecki | województwo dolnośląskie | sí |  |
| VLW | prefix | letters | powiat lwówecki | województwo dolnośląskie | no | Reserva con la letra V del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| DMI | prefix | letters | powiat milicki | województwo dolnośląskie | sí |  |
| VMI | prefix | letters | powiat milicki | województwo dolnośląskie | no | Reserva con la letra V del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| DOL | prefix | letters | powiat oleśnicki | województwo dolnośląskie | sí |  |
| VOL | prefix | letters | powiat oleśnicki | województwo dolnośląskie | no | Reserva con la letra V del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| DOA | prefix | letters | powiat oławski | województwo dolnośląskie | sí |  |
| VOA | prefix | letters | powiat oławski | województwo dolnośląskie | sí | Hasta ahora sólo en matrículas antiguas. |
| DPL | prefix | letters | powiat polkowicki | województwo dolnośląskie | sí |  |
| VPL | prefix | letters | powiat polkowicki | województwo dolnośląskie | no | Reserva con la letra V del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| DST | prefix | letters | powiat strzeliński | województwo dolnośląskie | sí |  |
| VST | prefix | letters | powiat strzeliński | województwo dolnośląskie | no | Reserva con la letra V del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| DSR | prefix | letters | powiat średzki | województwo dolnośląskie | sí |  |
| VSR | prefix | letters | powiat średzki | województwo dolnośląskie | no | Reserva con la letra V del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| DSW | prefix | letters | powiat świdnicki | województwo dolnośląskie | sí |  |
| VSW | prefix | letters | powiat świdnicki | województwo dolnośląskie | no | Reserva con la letra V del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| DTR | prefix | letters | powiat trzebnicki | województwo dolnośląskie | sí |  |
| VTR | prefix | letters | powiat trzebnicki | województwo dolnośląskie | no | Reserva con la letra V del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| DBA | prefix | letters | powiat wałbrzyski | województwo dolnośląskie | sí |  |
| VBA | prefix | letters | powiat wałbrzyski | województwo dolnośląskie | no | Reserva con la letra V del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| DWL | prefix | letters | powiat wołowski | województwo dolnośląskie | sí |  |
| VWL | prefix | letters | powiat wołowski | województwo dolnośląskie | no | Reserva con la letra V del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| DWR | prefix | letters | powiat wrocławski | województwo dolnośląskie | sí |  |
| VWR | prefix | letters | powiat wrocławski | województwo dolnośląskie | sí | Hasta ahora sólo en matrículas antiguas. |
| DWW | prefix | letters | powiat wrocławski | województwo dolnośląskie | sí | Hasta ahora sólo en matrículas antiguas. |
| VWW | prefix | letters | powiat wrocławski | województwo dolnośląskie | no | Reserva con la letra V del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| DZA | prefix | letters | powiat ząbkowicki | województwo dolnośląskie | sí |  |
| VZA | prefix | letters | powiat ząbkowicki | województwo dolnośląskie | no | Reserva con la letra V del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| DZG | prefix | letters | powiat zgorzelecki | województwo dolnośląskie | sí |  |
| VZG | prefix | letters | powiat zgorzelecki | województwo dolnośląskie | no | Reserva con la letra V del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| DZL | prefix | letters | powiat złotoryjski | województwo dolnośląskie | sí |  |
| VZL | prefix | letters | powiat złotoryjski | województwo dolnośląskie | no | Reserva con la letra V del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| CB | prefix | letters | Bydgoszcz | województwo kujawsko-pomorskie | sí |  |
| CG | prefix | letters | Grudziądz | województwo kujawsko-pomorskie | sí |  |
| CT | prefix | letters | Toruń | województwo kujawsko-pomorskie | sí |  |
| CW | prefix | letters | Włocławek | województwo kujawsko-pomorskie | sí |  |
| CAL | prefix | letters | powiat aleksandrowski | województwo kujawsko-pomorskie | sí |  |
| CBR | prefix | letters | powiat brodnicki | województwo kujawsko-pomorskie | sí |  |
| CBY | prefix | letters | powiat bydgoski | województwo kujawsko-pomorskie | sí |  |
| CBC | prefix | letters | powiat bydgoski | województwo kujawsko-pomorskie | sí | Hasta ahora sólo en matrículas antiguas. |
| CCH | prefix | letters | powiat chełmiński | województwo kujawsko-pomorskie | sí |  |
| CCE | prefix | letters | powiat chełmiński | województwo kujawsko-pomorskie | no | Código adicional según normativa; aún no se ha registrado producción (reserva) |
| CCM | prefix | letters | powiat chełmiński | województwo kujawsko-pomorskie | no | Código adicional según normativa; aún no se ha registrado producción (reserva) |
| CGD | prefix | letters | powiat golubsko-dobrzyński | województwo kujawsko-pomorskie | sí |  |
| CGR | prefix | letters | powiat grudziądzki | województwo kujawsko-pomorskie | sí |  |
| CIN | prefix | letters | powiat inowrocławski | województwo kujawsko-pomorskie | sí |  |
| CLI | prefix | letters | powiat lipnowski | województwo kujawsko-pomorskie | sí |  |
| CMG | prefix | letters | powiat mogileński | województwo kujawsko-pomorskie | sí |  |
| CNA | prefix | letters | powiat nakielski | województwo kujawsko-pomorskie | sí |  |
| CRA | prefix | letters | powiat radziejowski | województwo kujawsko-pomorskie | sí |  |
| CRY | prefix | letters | powiat rypiński | województwo kujawsko-pomorskie | sí |  |
| CSE | prefix | letters | powiat sępoleński | województwo kujawsko-pomorskie | sí |  |
| CSW | prefix | letters | powiat świecki | województwo kujawsko-pomorskie | sí |  |
| CTR | prefix | letters | powiat toruński | województwo kujawsko-pomorskie | sí |  |
| CTU | prefix | letters | powiat tucholski | województwo kujawsko-pomorskie | sí |  |
| CWA | prefix | letters | powiat wąbrzeski | województwo kujawsko-pomorskie | sí |  |
| CWL | prefix | letters | powiat włocławski | województwo kujawsko-pomorskie | sí |  |
| CZN | prefix | letters | powiat żniński | województwo kujawsko-pomorskie | sí |  |
| LB | prefix | letters | Biała Podlaska | województwo lubelskie | sí |  |
| LC | prefix | letters | Chełm | województwo lubelskie | sí |  |
| LU | prefix | letters | Lublin | województwo lubelskie | sí |  |
| LZ | prefix | letters | Zamość | województwo lubelskie | sí |  |
| LBI | prefix | letters | powiat bialski | województwo lubelskie | sí |  |
| LBL | prefix | letters | powiat biłgorajski | województwo lubelskie | sí |  |
| LCH | prefix | letters | powiat chełmski | województwo lubelskie | sí |  |
| LHR | prefix | letters | powiat hrubieszowski | województwo lubelskie | sí |  |
| LJA | prefix | letters | powiat janowski | województwo lubelskie | sí |  |
| LKS | prefix | letters | powiat krasnostawski | województwo lubelskie | sí |  |
| LKR | prefix | letters | powiat kraśnicki | województwo lubelskie | sí |  |
| LLB | prefix | letters | powiat lubartowski | województwo lubelskie | sí |  |
| LUB | prefix | letters | powiat lubelski | województwo lubelskie | sí |  |
| LVB | prefix | letters | powiat lubelski | województwo lubelskie | sí | Creado en wptr.pl, aún no se ha registrado ninguna placa emitida |
| LLE | prefix | letters | powiat łęczyński | województwo lubelskie | sí |  |
| LLU | prefix | letters | powiat łukowski | województwo lubelskie | sí |  |
| LOP | prefix | letters | powiat opolski | województwo lubelskie | sí |  |
| LPA | prefix | letters | powiat parczewski | województwo lubelskie | sí |  |
| LPU | prefix | letters | powiat puławski | województwo lubelskie | sí |  |
| LRA | prefix | letters | powiat radzyński | województwo lubelskie | sí |  |
| LRY | prefix | letters | powiat rycki | województwo lubelskie | sí |  |
| LSW | prefix | letters | powiat świdnicki | województwo lubelskie | sí |  |
| LTM | prefix | letters | powiat tomaszowski | województwo lubelskie | sí |  |
| LWL | prefix | letters | powiat włodawski | województwo lubelskie | sí |  |
| LZA | prefix | letters | powiat zamojski | województwo lubelskie | sí |  |
| FG | prefix | letters | Gorzów Wielkopolski | województwo lubuskie | sí |  |
| FZ | prefix | letters | Zielona Góra | województwo lubuskie | sí |  |
| FGW | prefix | letters | powiat gorzowski | województwo lubuskie | sí |  |
| FKR | prefix | letters | powiat krośnieński | województwo lubuskie | sí |  |
| FMI | prefix | letters | powiat międzyrzecki | województwo lubuskie | sí |  |
| FNW | prefix | letters | powiat nowosolski | województwo lubuskie | sí |  |
| FSL | prefix | letters | powiat słubicki | województwo lubuskie | sí |  |
| FSD | prefix | letters | powiat strzelecko-drezdenecki | województwo lubuskie | sí |  |
| FSU | prefix | letters | powiat sulęciński | województwo lubuskie | sí |  |
| FSW | prefix | letters | powiat świebodziński | województwo lubuskie | sí |  |
| FWS | prefix | letters | powiat wschowski | województwo lubuskie | sí |  |
| FZI | prefix | letters | powiat zielonogórski | województwo lubuskie | sí |  |
| FZG | prefix | letters | powiat żagański | województwo lubuskie | sí |  |
| FZA | prefix | letters | powiat żarski | województwo lubuskie | sí |  |
| EL | prefix | letters | Łódź | województwo łódzkie | sí |  |
| ED | prefix | letters | Łódź | województwo łódzkie | sí | Para motocicletas, tractores y ciclomotores. |
| EP | prefix | letters | Piotrków Trybunalski | województwo łódzkie | sí |  |
| ES | prefix | letters | Skierniewice | województwo łódzkie | sí |  |
| EBR | prefix | letters | powiat brzeziński | województwo łódzkie | sí |  |
| EBE | prefix | letters | powiat bełchatowski | województwo łódzkie | sí |  |
| EKU | prefix | letters | powiat kutnowski | województwo łódzkie | sí |  |
| ELA | prefix | letters | powiat łaski | województwo łódzkie | sí |  |
| ELE | prefix | letters | powiat łęczycki | województwo łódzkie | sí |  |
| ELC | prefix | letters | powiat łowicki | województwo łódzkie | sí |  |
| ELW | prefix | letters | powiat łódzki wschodni | województwo łódzkie | sí |  |
| EOP | prefix | letters | powiat opoczyński | województwo łódzkie | sí |  |
| EPA | prefix | letters | powiat pabianicki | województwo łódzkie | sí |  |
| EPJ | prefix | letters | powiat pajęczański | województwo łódzkie | sí |  |
| EPI | prefix | letters | powiat piotrkowski | województwo łódzkie | sí |  |
| EPD | prefix | letters | powiat poddębicki | województwo łódzkie | sí |  |
| ERA | prefix | letters | powiat radomszczański | województwo łódzkie | sí |  |
| ERW | prefix | letters | powiat rawski | województwo łódzkie | sí |  |
| ESI | prefix | letters | powiat sieradzki | województwo łódzkie | sí |  |
| ESK | prefix | letters | powiat skierniewicki | województwo łódzkie | sí |  |
| ETM | prefix | letters | powiat tomaszowski | województwo łódzkie | sí |  |
| EWI | prefix | letters | powiat wieluński | województwo łódzkie | sí |  |
| EWE | prefix | letters | powiat wieruszowski | województwo łódzkie | sí |  |
| EZD | prefix | letters | powiat zduńskowolski | województwo łódzkie | sí |  |
| EZG | prefix | letters | powiat zgierski | województwo łódzkie | sí |  |
| KR | prefix | letters | Kraków | województwo małopolskie | sí |  |
| JR | prefix | letters | Kraków | województwo małopolskie | no | Reserva con la letra J del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| KK | prefix | letters | Kraków | województwo małopolskie | sí | Desde marzo de 2022 para todo tipo de vehículos |
| JK | prefix | letters | Kraków | województwo małopolskie | no | Reserva con la letra J del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| KN | prefix | letters | Nowy Sącz | województwo małopolskie | sí |  |
| JN | prefix | letters | Nowy Sącz | województwo małopolskie | no | Reserva con la letra J del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| KT | prefix | letters | Tarnów | województwo małopolskie | sí |  |
| JT | prefix | letters | Tarnów | województwo małopolskie | no | Reserva con la letra J del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| KBC | prefix | letters | powiat bocheński | województwo małopolskie | sí |  |
| JBC | prefix | letters | powiat bocheński | województwo małopolskie | no | Reserva con la letra J del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| KBA | prefix | letters | powiat bocheński | województwo małopolskie | no | Código adicional según normativa; aún no se ha registrado producción (reserva) |
| JBA | prefix | letters | powiat bocheński | województwo małopolskie | no | Reserva con la letra J del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| KBR | prefix | letters | powiat brzeski | województwo małopolskie | sí |  |
| JBR | prefix | letters | powiat brzeski | województwo małopolskie | no | Reserva con la letra J del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| KCH | prefix | letters | powiat chrzanowski | województwo małopolskie | sí |  |
| JCH | prefix | letters | powiat chrzanowski | województwo małopolskie | no | Reserva con la letra J del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| KDA | prefix | letters | powiat dąbrowski | województwo małopolskie | sí |  |
| JDA | prefix | letters | powiat dąbrowski | województwo małopolskie | no | Reserva con la letra J del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| KGR | prefix | letters | powiat gorlicki | województwo małopolskie | sí |  |
| JGR | prefix | letters | powiat gorlicki | województwo małopolskie | no | Reserva con la letra J del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| KRA | prefix | letters | powiat krakowski | województwo małopolskie | sí |  |
| JRA | prefix | letters | powiat krakowski | województwo małopolskie | no | Reserva con la letra J del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| KRK | prefix | letters | powiat krakowski | województwo małopolskie | sí | Hasta ahora sólo en matrículas antiguas. |
| JRK | prefix | letters | powiat krakowski | województwo małopolskie | no | Reserva con la letra J del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| KLI | prefix | letters | powiat limanowski | województwo małopolskie | sí |  |
| JLI | prefix | letters | powiat limanowski | województwo małopolskie | no | Reserva con la letra J del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| KMI | prefix | letters | powiat miechowski | województwo małopolskie | sí |  |
| JMI | prefix | letters | powiat miechowski | województwo małopolskie | no | Reserva con la letra J del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| KMY | prefix | letters | powiat myślenicki | województwo małopolskie | sí |  |
| JMY | prefix | letters | powiat myślenicki | województwo małopolskie | no | Reserva con la letra J del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| KNS | prefix | letters | powiat nowosądecki | województwo małopolskie | sí |  |
| JNS | prefix | letters | powiat nowosądecki | województwo małopolskie | sí | Hasta ahora sólo en matrículas antiguas. |
| KNT | prefix | letters | powiat nowotarski | województwo małopolskie | sí |  |
| JNT | prefix | letters | powiat nowotarski | województwo małopolskie | sí | Creado en wptr.pl, aún no se ha registrado ninguna placa emitida |
| KOL | prefix | letters | powiat olkuski | województwo małopolskie | sí |  |
| JOL | prefix | letters | powiat olkuski | województwo małopolskie | no | Reserva con la letra J del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| KOS | prefix | letters | powiat oświęcimski | województwo małopolskie | sí |  |
| JOS | prefix | letters | powiat oświęcimski | województwo małopolskie | no | Reserva con la letra J del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| KPR | prefix | letters | powiat proszowicki | województwo małopolskie | sí |  |
| JPR | prefix | letters | powiat proszowicki | województwo małopolskie | no | Reserva con la letra J del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| KSU | prefix | letters | powiat suski | województwo małopolskie | sí |  |
| JSU | prefix | letters | powiat suski | województwo małopolskie | no | Reserva con la letra J del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| KTA | prefix | letters | powiat tarnowski | województwo małopolskie | sí |  |
| JTA | prefix | letters | powiat tarnowski | województwo małopolskie | sí | Hasta ahora sólo en matrículas antiguas. |
| KTT | prefix | letters | powiat tatrzański | województwo małopolskie | sí |  |
| JTT | prefix | letters | powiat tatrzański | województwo małopolskie | no | Reserva con la letra J del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| KWA | prefix | letters | powiat wadowicki | województwo małopolskie | sí |  |
| JWA | prefix | letters | powiat wadowicki | województwo małopolskie | sí | Hasta ahora sólo en matrículas antiguas. |
| KWI | prefix | letters | powiat wielicki | województwo małopolskie | sí |  |
| JWI | prefix | letters | powiat wielicki | województwo małopolskie | no | Reserva con la letra J del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| WO | prefix | letters | Ostrołęka | województwo mazowieckie | sí |  |
| AO | prefix | letters | Ostrołęka | województwo mazowieckie | no | Reserva con la letra A del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| WP | prefix | letters | Płock | województwo mazowieckie | sí |  |
| AP | prefix | letters | Płock | województwo mazowieckie | no | Reserva con la letra A del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| WR | prefix | letters | Radom | województwo mazowieckie | sí |  |
| AR | prefix | letters | Radom | województwo mazowieckie | no | Reserva con la letra A del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| WS | prefix | letters | Siedlce | województwo mazowieckie | sí |  |
| AS | prefix | letters | Siedlce | województwo mazowieckie | no | Reserva con la letra A del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| WBR | prefix | letters | powiat białobrzeski | województwo mazowieckie | sí |  |
| ABR | prefix | letters | powiat białobrzeski | województwo mazowieckie | no | Reserva con la letra A del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| WCI | prefix | letters | powiat ciechanowski | województwo mazowieckie | sí |  |
| ACI | prefix | letters | powiat ciechanowski | województwo mazowieckie | no | Reserva con la letra A del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| WG | prefix | letters | powiat garwoliński | województwo mazowieckie | sí |  |
| AG | prefix | letters | powiat garwoliński | województwo mazowieckie | no | Reserva con la letra A del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| WGS | prefix | letters | powiat gostyniński | województwo mazowieckie | sí |  |
| AGS | prefix | letters | powiat gostyniński | województwo mazowieckie | no | Reserva con la letra A del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| WGM | prefix | letters | powiat grodziski | województwo mazowieckie | sí |  |
| AGM | prefix | letters | powiat grodziski | województwo mazowieckie | sí | Hasta ahora sólo en matrículas antiguas. |
| WGR | prefix | letters | powiat grójecki | województwo mazowieckie | sí |  |
| AGR | prefix | letters | powiat grójecki | województwo mazowieckie | sí | Hasta ahora sólo en matrículas antiguas. |
| WKZ | prefix | letters | powiat kozienicki | województwo mazowieckie | sí |  |
| AKZ | prefix | letters | powiat kozienicki | województwo mazowieckie | no | Reserva con la letra A del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| WL | prefix | letters | powiat legionowski | województwo mazowieckie | sí |  |
| AL | prefix | letters | powiat legionowski | województwo mazowieckie | no | Reserva con la letra A del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| WLI | prefix | letters | powiat lipski | województwo mazowieckie | sí |  |
| ALI | prefix | letters | powiat lipski | województwo mazowieckie | no | Reserva con la letra A del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| WLS | prefix | letters | powiat łosicki | województwo mazowieckie | sí |  |
| ALS | prefix | letters | powiat łosicki | województwo mazowieckie | no | Reserva con la letra A del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| WMA | prefix | letters | powiat makowski | województwo mazowieckie | sí |  |
| AMA | prefix | letters | powiat makowski | województwo mazowieckie | no | Reserva con la letra A del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| WM | prefix | letters | powiat miński | województwo mazowieckie | sí |  |
| AM | prefix | letters | powiat miński | województwo mazowieckie | no | Reserva con la letra A del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| WML | prefix | letters | powiat mławski | województwo mazowieckie | sí |  |
| AML | prefix | letters | powiat mławski | województwo mazowieckie | no | Reserva con la letra A del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| WND | prefix | letters | powiat nowodworski | województwo mazowieckie | sí |  |
| AND | prefix | letters | powiat nowodworski | województwo mazowieckie | no | Reserva con la letra A del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| WOS | prefix | letters | powiat ostrołęcki | województwo mazowieckie | sí |  |
| AOS | prefix | letters | powiat ostrołęcki | województwo mazowieckie | no | Reserva con la letra A del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| WOR | prefix | letters | powiat ostrowski | województwo mazowieckie | sí |  |
| AOR | prefix | letters | powiat ostrowski | województwo mazowieckie | no | Reserva con la letra A del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| WOT | prefix | letters | powiat otwocki | województwo mazowieckie | sí |  |
| AOT | prefix | letters | powiat otwocki | województwo mazowieckie | sí | Hasta ahora sólo en matrículas antiguas. |
| WPI | prefix | letters | powiat piaseczyński | województwo mazowieckie | sí |  |
| API | prefix | letters | powiat piaseczyński | województwo mazowieckie | no | Reserva con la letra A del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| WPA | prefix | letters | powiat piaseczyński | województwo mazowieckie | sí | Hasta ahora sólo en matrículas antiguas. |
| APA | prefix | letters | powiat piaseczyński | województwo mazowieckie | no | Reserva con la letra A del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| WPW | prefix | letters | powiat piaseczyński | województwo mazowieckie | sí | Hasta ahora sólo en matrículas antiguas. |
| APW | prefix | letters | powiat piaseczyński | województwo mazowieckie | no | Reserva con la letra A del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| WPX | prefix | letters | powiat piaseczyński | województwo mazowieckie | sí | Hasta ahora sólo en matrículas antiguas. |
| APX | prefix | letters | powiat piaseczyński | województwo mazowieckie | no | Reserva con la letra A del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| WPL | prefix | letters | powiat płocki | województwo mazowieckie | sí |  |
| APL | prefix | letters | powiat płocki | województwo mazowieckie | sí | Hasta ahora sólo en matrículas antiguas. |
| WPN | prefix | letters | powiat płoński | województwo mazowieckie | sí |  |
| APN | prefix | letters | powiat płoński | województwo mazowieckie | no | Reserva con la letra A del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| WPR | prefix | letters | powiat pruszkowski | województwo mazowieckie | sí |  |
| APR | prefix | letters | powiat pruszkowski | województwo mazowieckie | sí | Hasta ahora sólo en matrículas antiguas. |
| WPP | prefix | letters | powiat pruszkowski | województwo mazowieckie | sí | Hasta ahora sólo en matrículas antiguas. |
| APP | prefix | letters | powiat pruszkowski | województwo mazowieckie | no | Reserva con la letra A del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| WPS | prefix | letters | powiat pruszkowski | województwo mazowieckie | sí | Hasta ahora sólo en matrículas antiguas. |
| APS | prefix | letters | powiat pruszkowski | województwo mazowieckie | no | Reserva con la letra A del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| WPZ | prefix | letters | powiat przasnyski | województwo mazowieckie | sí |  |
| APZ | prefix | letters | powiat przasnyski | województwo mazowieckie | no | Reserva con la letra A del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| WPY | prefix | letters | powiat przysuski | województwo mazowieckie | sí |  |
| APY | prefix | letters | powiat przysuski | województwo mazowieckie | no | Reserva con la letra A del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| WPU | prefix | letters | powiat pułtuski | województwo mazowieckie | sí |  |
| APU | prefix | letters | powiat pułtuski | województwo mazowieckie | no | Reserva con la letra A del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| WRA | prefix | letters | powiat radomski | województwo mazowieckie | sí |  |
| ARA | prefix | letters | powiat radomski | województwo mazowieckie | no | Reserva con la letra A del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| WSI | prefix | letters | powiat siedlecki | województwo mazowieckie | sí |  |
| ASI | prefix | letters | powiat siedlecki | województwo mazowieckie | no | Reserva con la letra A del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| WSE | prefix | letters | powiat sierpecki | województwo mazowieckie | sí |  |
| ASE | prefix | letters | powiat sierpecki | województwo mazowieckie | no | Reserva con la letra A del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| WSC | prefix | letters | powiat sochaczewski | województwo mazowieckie | sí |  |
| ASC | prefix | letters | powiat sochaczewski | województwo mazowieckie | no | Reserva con la letra A del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| WSK | prefix | letters | powiat sokołowski | województwo mazowieckie | sí |  |
| ASK | prefix | letters | powiat sokołowski | województwo mazowieckie | no | Reserva con la letra A del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| WSZ | prefix | letters | powiat szydłowiecki | województwo mazowieckie | sí |  |
| ASZ | prefix | letters | powiat szydłowiecki | województwo mazowieckie | no | Reserva con la letra A del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| WA | prefix | letters | m.st. Warszawa | województwo mazowieckie | sí | Utilizado en: Bemowo, Białołęka |
| AA | prefix | letters | m.st. Warszawa | województwo mazowieckie | no | Reserva con la letra A del segundo voivodato según el reglamento; no hay salida registrada en placas estándar |
| WB | prefix | letters | m.st. Warszawa | województwo mazowieckie | sí | Utilizado en: Bemowo, Białołęka, Bielany, Mokotów |
| AB | prefix | letters | m.st. Warszawa | województwo mazowieckie | no | Reserva con la letra A del segundo voivodato según el reglamento; no hay salida registrada en placas estándar |
| WD | prefix | letters | m.st. Warszawa | województwo mazowieckie | sí | Utilizado en: Bielany, Ochota, Śródmieście |
| AD | prefix | letters | m.st. Warszawa | województwo mazowieckie | no | Reserva con la letra A del segundo voivodato según el reglamento; no hay salida registrada en placas estándar |
| WE | prefix | letters | m.st. Warszawa | województwo mazowieckie | sí | Utilizado en: Mokotów, Praga-Południe, Praga-Północ |
| AE | prefix | letters | m.st. Warszawa | województwo mazowieckie | no | Reserva con la letra A del segundo voivodato según el reglamento; no hay salida registrada en placas estándar |
| WF | prefix | letters | m.st. Warszawa | województwo mazowieckie | sí | Utilizado en: Praga-Południe, Wola, Żoliborz, Biuro Administracji i Spraw Obywatelskich |
| AF | prefix | letters | m.st. Warszawa | województwo mazowieckie | no | Reserva con la letra A del segundo voivodato según el reglamento; no hay salida registrada en placas estándar |
| WH | prefix | letters | m.st. Warszawa | województwo mazowieckie | sí | Utilizado en: Praga-Południe, Praga-Północ, Targówek, Ursus |
| AH | prefix | letters | m.st. Warszawa | województwo mazowieckie | no | Reserva con la letra A del segundo voivodato según el reglamento; no hay salida registrada en placas estándar |
| WI | prefix | letters | m.st. Warszawa | województwo mazowieckie | sí | Utilizado en: Mokotów, Praga-Północ, Śródmieście |
| AI | prefix | letters | m.st. Warszawa | województwo mazowieckie | no | Reserva con la letra A del segundo voivodato según el reglamento; no hay salida registrada en placas estándar |
| WJ | prefix | letters | m.st. Warszawa | województwo mazowieckie | sí | Utilizado en: Bemowo, Mokotów, Praga-Południe, Śródmieście, Targówek |
| AJ | prefix | letters | m.st. Warszawa | województwo mazowieckie | no | Reserva con la letra A del segundo voivodato según el reglamento; no hay salida registrada en placas estándar |
| WK | prefix | letters | m.st. Warszawa | województwo mazowieckie | sí | Utilizado en: Ursus, Ursynów, Wawer, Wola |
| AK | prefix | letters | m.st. Warszawa | województwo mazowieckie | no | Reserva con la letra A del segundo voivodato según el reglamento; no hay salida registrada en placas estándar |
| WN | prefix | letters | m.st. Warszawa | województwo mazowieckie | sí | Utilizado en: Ochota, Ursynów, Żoliborz |
| AN | prefix | letters | m.st. Warszawa | województwo mazowieckie | no | Reserva con la letra A del segundo voivodato según el reglamento; no hay salida registrada en placas estándar |
| WT | prefix | letters | m.st. Warszawa | województwo mazowieckie | sí | Utilizado en: Targówek, Wawer, Wilanów |
| AT | prefix | letters | m.st. Warszawa | województwo mazowieckie | no | Reserva con la letra A del segundo voivodato según el reglamento; no hay salida registrada en placas estándar |
| WU | prefix | letters | m.st. Warszawa | województwo mazowieckie | sí | Utilizado en: Ochota, Praga-Południe, Ursynów, Wola, Sulejówek |
| AU | prefix | letters | m.st. Warszawa | województwo mazowieckie | no | Reserva con la letra A del segundo voivodato según el reglamento; no hay salida registrada en placas estándar |
| WW | prefix | letters | m.st. Warszawa | województwo mazowieckie | sí | Utilizado en: Białołęka, Bielany, Rembertów, Wilanów, Włochy |
| AW | prefix | letters | m.st. Warszawa | województwo mazowieckie | no | Reserva con la letra A del segundo voivodato según el reglamento; no hay salida registrada en placas estándar |
| WX | prefix | letters | m.st. Warszawa | województwo mazowieckie | sí | Utilizado en: Ursus, Wawer, Wesoła, Wilanów, Żoliborz |
| AX | prefix | letters | m.st. Warszawa | województwo mazowieckie | no | Reserva con la letra A del segundo voivodato según el reglamento; no hay salida registrada en placas estándar |
| WY | prefix | letters | m.st. Warszawa | województwo mazowieckie | sí | Utilizado en: Rembertów, Wesoła, Wilanów, Włochy, Wola, Sulejówek, Biuro Administracji i Spraw Obywatelskich |
| AY | prefix | letters | m.st. Warszawa | województwo mazowieckie | no | Reserva con la letra A del segundo voivodato según el reglamento; no hay salida registrada en placas estándar |
| WZ | prefix | letters | powiat warszawski zachodni | województwo mazowieckie | sí |  |
| AZ | prefix | letters | powiat warszawski zachodni | województwo mazowieckie | no | Reserva con la letra A del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| WWE | prefix | letters | powiat węgrowski | województwo mazowieckie | sí |  |
| AWE | prefix | letters | powiat węgrowski | województwo mazowieckie | no | Reserva con la letra A del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| WWL | prefix | letters | powiat wołomiński | województwo mazowieckie | sí |  |
| AWL | prefix | letters | powiat wołomiński | województwo mazowieckie | no | Reserva con la letra A del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| WV | prefix | letters | powiat wołomiński | województwo mazowieckie | sí | Hasta ahora sólo en matrículas antiguas. |
| AV | prefix | letters | powiat wołomiński | województwo mazowieckie | no | Reserva con la letra A del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| WWY | prefix | letters | powiat wyszkowski | województwo mazowieckie | sí |  |
| AWY | prefix | letters | powiat wyszkowski | województwo mazowieckie | no | Reserva con la letra A del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| WZW | prefix | letters | powiat zwoleński | województwo mazowieckie | sí |  |
| AZW | prefix | letters | powiat zwoleński | województwo mazowieckie | no | Reserva con la letra A del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| WZU | prefix | letters | powiat żuromiński | województwo mazowieckie | sí |  |
| AZU | prefix | letters | powiat żuromiński | województwo mazowieckie | no | Reserva con la letra A del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| WZY | prefix | letters | powiat żyrardowski | województwo mazowieckie | sí |  |
| AZY | prefix | letters | powiat żyrardowski | województwo mazowieckie | no | Reserva con la letra A del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| OP | prefix | letters | Opole | województwo opolskie | sí |  |
| OB | prefix | letters | powiat brzeski | województwo opolskie | sí |  |
| OGL | prefix | letters | powiat głubczycki | województwo opolskie | sí |  |
| OK | prefix | letters | powiat kędzierzyńsko-kozielski | województwo opolskie | sí |  |
| OKL | prefix | letters | powiat kluczborski | województwo opolskie | sí |  |
| OKR | prefix | letters | powiat krapkowicki | województwo opolskie | sí |  |
| ONA | prefix | letters | powiat namysłowski | województwo opolskie | sí |  |
| ONY | prefix | letters | powiat nyski | województwo opolskie | sí |  |
| ONX | prefix | letters | powiat nyski | województwo opolskie | sí | Hasta ahora sólo en matrículas antiguas. |
| OOL | prefix | letters | powiat oleski | województwo opolskie | sí |  |
| OPO | prefix | letters | powiat opolski | województwo opolskie | sí |  |
| OPR | prefix | letters | powiat prudnicki | województwo opolskie | sí |  |
| OST | prefix | letters | powiat strzelecki | województwo opolskie | sí |  |
| RK | prefix | letters | Krosno | województwo podkarpackie | sí |  |
| YK | prefix | letters | Krosno | województwo podkarpackie | no | Reserva con la letra Y del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| RP | prefix | letters | Przemyśl | województwo podkarpackie | sí |  |
| YP | prefix | letters | Przemyśl | województwo podkarpackie | no | Reserva con la letra Y del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| RZ | prefix | letters | Rzeszów | województwo podkarpackie | sí |  |
| YZ | prefix | letters | Rzeszów | województwo podkarpackie | no | Reserva con la letra Y del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| RT | prefix | letters | Tarnobrzeg | województwo podkarpackie | sí |  |
| YT | prefix | letters | Tarnobrzeg | województwo podkarpackie | no | Reserva con la letra Y del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| RBI | prefix | letters | powiat bieszczadzki | województwo podkarpackie | sí |  |
| YBI | prefix | letters | powiat bieszczadzki | województwo podkarpackie | no | Reserva con la letra Y del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| RBR | prefix | letters | powiat brzozowski | województwo podkarpackie | sí |  |
| YBR | prefix | letters | powiat brzozowski | województwo podkarpackie | no | Reserva con la letra Y del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| RDE | prefix | letters | powiat dębicki | województwo podkarpackie | sí |  |
| YDE | prefix | letters | powiat dębicki | województwo podkarpackie | no | Reserva con la letra Y del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| RJA | prefix | letters | powiat jarosławski | województwo podkarpackie | sí |  |
| YJA | prefix | letters | powiat jarosławski | województwo podkarpackie | no | Reserva con la letra Y del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| RJS | prefix | letters | powiat jasielski | województwo podkarpackie | sí |  |
| YJS | prefix | letters | powiat jasielski | województwo podkarpackie | sí | Hasta ahora sólo en matrículas antiguas. |
| RKL | prefix | letters | powiat kolbuszowski | województwo podkarpackie | sí |  |
| YKL | prefix | letters | powiat kolbuszowski | województwo podkarpackie | no | Reserva con la letra Y del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| RKR | prefix | letters | powiat krośnieński | województwo podkarpackie | sí |  |
| YKR | prefix | letters | powiat krośnieński | województwo podkarpackie | sí | Hasta ahora sólo en matrículas antiguas. |
| RLS | prefix | letters | powiat leski | województwo podkarpackie | sí |  |
| YLS | prefix | letters | powiat leski | województwo podkarpackie | no | Reserva con la letra Y del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| RLE | prefix | letters | powiat leżajski | województwo podkarpackie | sí |  |
| YLE | prefix | letters | powiat leżajski | województwo podkarpackie | no | Reserva con la letra Y del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| RLU | prefix | letters | powiat lubaczowski | województwo podkarpackie | sí |  |
| YLU | prefix | letters | powiat lubaczowski | województwo podkarpackie | no | Reserva con la letra Y del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| RLA | prefix | letters | powiat łańcucki | województwo podkarpackie | sí |  |
| YLA | prefix | letters | powiat łańcucki | województwo podkarpackie | no | Reserva con la letra Y del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| RMI | prefix | letters | powiat mielecki | województwo podkarpackie | sí |  |
| YMI | prefix | letters | powiat mielecki | województwo podkarpackie | no | Reserva con la letra Y del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| RNI | prefix | letters | powiat niżański | województwo podkarpackie | sí |  |
| YNI | prefix | letters | powiat niżański | województwo podkarpackie | no | Reserva con la letra Y del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| RPR | prefix | letters | powiat przemyski | województwo podkarpackie | sí |  |
| YPR | prefix | letters | powiat przemyski | województwo podkarpackie | no | Reserva con la letra Y del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| RPZ | prefix | letters | powiat przeworski | województwo podkarpackie | sí |  |
| YPZ | prefix | letters | powiat przeworski | województwo podkarpackie | no | Reserva con la letra Y del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| RRS | prefix | letters | powiat ropczycko-sędziszowski | województwo podkarpackie | sí |  |
| YRS | prefix | letters | powiat ropczycko-sędziszowski | województwo podkarpackie | no | Reserva con la letra Y del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| RZE | prefix | letters | powiat rzeszowski | województwo podkarpackie | sí |  |
| YZE | prefix | letters | powiat rzeszowski | województwo podkarpackie | no | Reserva con la letra Y del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| RZZ | prefix | letters | powiat rzeszowski | województwo podkarpackie | sí | Hasta ahora sólo en matrículas antiguas. |
| YZZ | prefix | letters | powiat rzeszowski | województwo podkarpackie | no | Reserva con la letra Y del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| RZR | prefix | letters | powiat rzeszowski | województwo podkarpackie | no | Código adicional según normativa; aún no se ha registrado producción (reserva) |
| YZR | prefix | letters | powiat rzeszowski | województwo podkarpackie | no | Reserva con la letra Y del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| RSA | prefix | letters | powiat sanocki | województwo podkarpackie | sí |  |
| YSA | prefix | letters | powiat sanocki | województwo podkarpackie | no | Reserva con la letra Y del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| RST | prefix | letters | powiat stalowowolski | województwo podkarpackie | sí |  |
| YST | prefix | letters | powiat stalowowolski | województwo podkarpackie | no | Reserva con la letra Y del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| RSR | prefix | letters | powiat strzyżowski | województwo podkarpackie | sí |  |
| YSR | prefix | letters | powiat strzyżowski | województwo podkarpackie | no | Reserva con la letra Y del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| RTA | prefix | letters | powiat tarnobrzeski | województwo podkarpackie | sí |  |
| YTA | prefix | letters | powiat tarnobrzeski | województwo podkarpackie | no | Reserva con la letra Y del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| BI | prefix | letters | Białystok | województwo podlaskie | sí |  |
| BL | prefix | letters | Łomża | województwo podlaskie | sí |  |
| BS | prefix | letters | Suwałki | województwo podlaskie | sí |  |
| BAU | prefix | letters | powiat augustowski | województwo podlaskie | sí |  |
| BIA | prefix | letters | powiat białostocki | województwo podlaskie | sí |  |
| BIB | prefix | letters | powiat białostocki | województwo podlaskie | sí | Hasta ahora sólo en matrículas antiguas. |
| BBI | prefix | letters | powiat bielski | województwo podlaskie | sí |  |
| BGR | prefix | letters | powiat grajewski | województwo podlaskie | sí |  |
| BHA | prefix | letters | powiat hajnowski | województwo podlaskie | sí |  |
| BKL | prefix | letters | powiat kolneński | województwo podlaskie | sí |  |
| BLM | prefix | letters | powiat łomżyński | województwo podlaskie | sí |  |
| BMN | prefix | letters | powiat moniecki | województwo podlaskie | sí |  |
| BSE | prefix | letters | powiat sejneński | województwo podlaskie | sí |  |
| BSI | prefix | letters | powiat siemiatycki | województwo podlaskie | sí |  |
| BSK | prefix | letters | powiat sokólski | województwo podlaskie | sí |  |
| BSU | prefix | letters | powiat suwalski | województwo podlaskie | sí |  |
| BWM | prefix | letters | powiat wysokomazowiecki | województwo podlaskie | sí |  |
| BZA | prefix | letters | powiat zambrowski | województwo podlaskie | sí |  |
| GD | prefix | letters | Gdańsk | województwo pomorskie | sí |  |
| XD | prefix | letters | Gdańsk | województwo pomorskie | no | Reserva con la letra X del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| GA | prefix | letters | Gdynia | województwo pomorskie | sí |  |
| XA | prefix | letters | Gdynia | województwo pomorskie | no | Reserva con la letra X del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| GS | prefix | letters | Słupsk | województwo pomorskie | sí |  |
| XS | prefix | letters | Słupsk | województwo pomorskie | no | Reserva con la letra X del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| GSP | prefix | letters | Sopot | województwo pomorskie | sí | Ciudad independiente con código de tres dígitos |
| XSP | prefix | letters | Sopot | województwo pomorskie | no | Reserva con la letra X del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| GBY | prefix | letters | powiat bytowski | województwo pomorskie | sí |  |
| XBY | prefix | letters | powiat bytowski | województwo pomorskie | no | Reserva con la letra X del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| GCH | prefix | letters | powiat chojnicki | województwo pomorskie | sí |  |
| XCH | prefix | letters | powiat chojnicki | województwo pomorskie | no | Reserva con la letra X del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| GCZ | prefix | letters | powiat człuchowski | województwo pomorskie | sí |  |
| XCZ | prefix | letters | powiat człuchowski | województwo pomorskie | no | Reserva con la letra X del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| GDA | prefix | letters | powiat gdański | województwo pomorskie | sí |  |
| XDA | prefix | letters | powiat gdański | województwo pomorskie | sí | Hasta ahora sólo en matrículas antiguas. |
| GKA | prefix | letters | powiat kartuski | województwo pomorskie | sí |  |
| XKA | prefix | letters | powiat kartuski | województwo pomorskie | no | Reserva con la letra X del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| GKY | prefix | letters | powiat kartuski | województwo pomorskie | sí | Hasta ahora sólo en matrículas antiguas. |
| XKY | prefix | letters | powiat kartuski | województwo pomorskie | no | Reserva con la letra X del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| GKZ | prefix | letters | powiat kartuski | województwo pomorskie | sí | Hasta ahora sólo en matrículas antiguas. |
| XKZ | prefix | letters | powiat kartuski | województwo pomorskie | no | Reserva con la letra X del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| GKS | prefix | letters | powiat kościerski | województwo pomorskie | sí |  |
| XKS | prefix | letters | powiat kościerski | województwo pomorskie | no | Reserva con la letra X del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| GKW | prefix | letters | powiat kwidzyński | województwo pomorskie | sí |  |
| XKW | prefix | letters | powiat kwidzyński | województwo pomorskie | no | Reserva con la letra X del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| GLE | prefix | letters | powiat lęborski | województwo pomorskie | sí |  |
| XLE | prefix | letters | powiat lęborski | województwo pomorskie | no | Reserva con la letra X del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| GMB | prefix | letters | powiat malborski | województwo pomorskie | sí |  |
| XMB | prefix | letters | powiat malborski | województwo pomorskie | no | Reserva con la letra X del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| GND | prefix | letters | powiat nowodworski | województwo pomorskie | sí |  |
| XND | prefix | letters | powiat nowodworski | województwo pomorskie | no | Reserva con la letra X del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| GPU | prefix | letters | powiat pucki | województwo pomorskie | sí |  |
| XPU | prefix | letters | powiat pucki | województwo pomorskie | no | Reserva con la letra X del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| GSL | prefix | letters | powiat słupski | województwo pomorskie | sí |  |
| XSL | prefix | letters | powiat słupski | województwo pomorskie | no | Reserva con la letra X del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| GST | prefix | letters | powiat starogardzki | województwo pomorskie | sí |  |
| XST | prefix | letters | powiat starogardzki | województwo pomorskie | sí | Hasta ahora sólo en matrículas antiguas. |
| GSZ | prefix | letters | powiat sztumski | województwo pomorskie | sí |  |
| XSZ | prefix | letters | powiat sztumski | województwo pomorskie | no | Reserva con la letra X del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| GTC | prefix | letters | powiat tczewski | województwo pomorskie | sí |  |
| XTC | prefix | letters | powiat tczewski | województwo pomorskie | no | Reserva con la letra X del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| GWE | prefix | letters | powiat wejherowski | województwo pomorskie | sí |  |
| XWE | prefix | letters | powiat wejherowski | województwo pomorskie | sí | Hasta ahora sólo en matrículas antiguas. |
| GWO | prefix | letters | powiat wejherowski | województwo pomorskie | sí | Hasta ahora sólo en matrículas antiguas. |
| XWO | prefix | letters | powiat wejherowski | województwo pomorskie | no | Reserva con la letra X del segundo voivodato según el reglamento; aún no se ha registrado ninguna salida |
| SB | prefix | letters | Bielsko-Biała | województwo śląskie | sí |  |
| IB | prefix | letters | Bielsko-Biała | województwo śląskie | no | Reserva con segunda letra de voivodato I según reglamento; aún no se ha registrado ninguna salida |
| SY | prefix | letters | Bytom | województwo śląskie | sí |  |
| IY | prefix | letters | Bytom | województwo śląskie | no | Reserva con segunda letra de voivodato I según reglamento; aún no se ha registrado ninguna salida |
| SH | prefix | letters | Chorzów | województwo śląskie | sí |  |
| IH | prefix | letters | Chorzów | województwo śląskie | no | Reserva con segunda letra de voivodato I según reglamento; aún no se ha registrado ninguna salida |
| SC | prefix | letters | Częstochowa | województwo śląskie | sí |  |
| IC | prefix | letters | Częstochowa | województwo śląskie | no | Reserva con segunda letra de voivodato I según reglamento; aún no se ha registrado ninguna salida |
| SD | prefix | letters | Dąbrowa Górnicza | województwo śląskie | sí |  |
| ID | prefix | letters | Dąbrowa Górnicza | województwo śląskie | no | Reserva con segunda letra de voivodato I según reglamento; aún no se ha registrado ninguna salida |
| SG | prefix | letters | Gliwice | województwo śląskie | sí |  |
| IG | prefix | letters | Gliwice | województwo śląskie | no | Reserva con segunda letra de voivodato I según reglamento; aún no se ha registrado ninguna salida |
| SJZ | prefix | letters | Jastrzębie-Zdrój | województwo śląskie | sí | Ciudad independiente con código de tres dígitos |
| IJZ | prefix | letters | Jastrzębie-Zdrój | województwo śląskie | no | Reserva con segunda letra de voivodato I según reglamento; aún no se ha registrado ninguna salida |
| SJ | prefix | letters | Jaworzno | województwo śląskie | sí |  |
| IJ | prefix | letters | Jaworzno | województwo śląskie | no | Reserva con segunda letra de voivodato I según reglamento; aún no se ha registrado ninguna salida |
| SK | prefix | letters | Katowice | województwo śląskie | sí |  |
| IK | prefix | letters | Katowice | województwo śląskie | no | Reserva con segunda letra de voivodato I según reglamento; aún no se ha registrado ninguna salida |
| SM | prefix | letters | Mysłowice | województwo śląskie | sí |  |
| IM | prefix | letters | Mysłowice | województwo śląskie | no | Reserva con segunda letra de voivodato I según reglamento; aún no se ha registrado ninguna salida |
| SPI | prefix | letters | Piekary Śląskie | województwo śląskie | sí | Ciudad independiente con código de tres dígitos |
| IPI | prefix | letters | Piekary Śląskie | województwo śląskie | no | Reserva con segunda letra de voivodato I según reglamento; aún no se ha registrado ninguna salida |
| SRS | prefix | letters | Ruda Śląska | województwo śląskie | sí | Tras la introducción del SL, sólo se pueden utilizar remolques, ciclomotores y coches antiguos. |
| IRS | prefix | letters | Ruda Śląska | województwo śląskie | no | Reserva con segunda letra de voivodato I según reglamento; aún no se ha registrado ninguna salida |
| SL | prefix | letters | Ruda Śląska | województwo śląskie | sí | Desde 2001 para turismos, motos y tractores. |
| IL | prefix | letters | Ruda Śląska | województwo śląskie | no | Reserva con segunda letra de voivodato I según reglamento; aún no se ha registrado ninguna salida |
| SR | prefix | letters | Rybnik | województwo śląskie | sí |  |
| IR | prefix | letters | Rybnik | województwo śląskie | no | Reserva con segunda letra de voivodato I según reglamento; aún no se ha registrado ninguna salida |
| SI | prefix | letters | Siemianowice Śląskie | województwo śląskie | sí |  |
| II | prefix | letters | Siemianowice Śląskie | województwo śląskie | no | Reserva con segunda letra de voivodato I según reglamento; aún no se ha registrado ninguna salida |
| SO | prefix | letters | Sosnowiec | województwo śląskie | sí |  |
| IO | prefix | letters | Sosnowiec | województwo śląskie | no | Reserva con segunda letra de voivodato I según reglamento; aún no se ha registrado ninguna salida |
| SW | prefix | letters | Świętochłowice | województwo śląskie | sí |  |
| IW | prefix | letters | Świętochłowice | województwo śląskie | no | Reserva con segunda letra de voivodato I según reglamento; aún no se ha registrado ninguna salida |
| ST | prefix | letters | Tychy | województwo śląskie | sí |  |
| IT | prefix | letters | Tychy | województwo śląskie | no | Reserva con segunda letra de voivodato I según reglamento; aún no se ha registrado ninguna salida |
| SZ | prefix | letters | Zabrze | województwo śląskie | sí |  |
| IZ | prefix | letters | Zabrze | województwo śląskie | no | Reserva con segunda letra de voivodato I según reglamento; aún no se ha registrado ninguna salida |
| SZO | prefix | letters | Żory | województwo śląskie | sí | Ciudad independiente con código de tres dígitos |
| IZO | prefix | letters | Żory | województwo śląskie | no | Reserva con segunda letra de voivodato I según reglamento; aún no se ha registrado ninguna salida |
| SBE | prefix | letters | powiat będziński | województwo śląskie | sí |  |
| IBE | prefix | letters | powiat będziński | województwo śląskie | no | Reserva con segunda letra de voivodato I según reglamento; aún no se ha registrado ninguna salida |
| SE | prefix | letters | powiat będziński | województwo śląskie | sí | Hasta ahora sólo en matrículas antiguas. |
| IE | prefix | letters | powiat będziński | województwo śląskie | no | Reserva con segunda letra de voivodato I según reglamento; aún no se ha registrado ninguna salida |
| SBN | prefix | letters | powiat będziński | województwo śląskie | no | Código adicional según normativa; aún no se ha registrado producción (reserva) |
| IBN | prefix | letters | powiat będziński | województwo śląskie | no | Reserva con segunda letra de voivodato I según reglamento; aún no se ha registrado ninguna salida |
| SBI | prefix | letters | powiat bielski | województwo śląskie | sí |  |
| IBI | prefix | letters | powiat bielski | województwo śląskie | sí | Hasta ahora sólo en matrículas antiguas. |
| SCI | prefix | letters | powiat cieszyński | województwo śląskie | sí |  |
| ICI | prefix | letters | powiat cieszyński | województwo śląskie | sí | Hasta ahora sólo en matrículas antiguas. |
| SCN | prefix | letters | powiat cieszyński | województwo śląskie | sí | Hasta ahora sólo en matrículas antiguas. |
| ICN | prefix | letters | powiat cieszyński | województwo śląskie | no | Reserva con segunda letra de voivodato I según reglamento; aún no se ha registrado ninguna salida |
| SCZ | prefix | letters | powiat częstochowski | województwo śląskie | sí |  |
| ICZ | prefix | letters | powiat częstochowski | województwo śląskie | sí | Creado en wptr.pl, aún no se ha registrado ninguna placa emitida |
| SGL | prefix | letters | powiat gliwicki | województwo śląskie | sí |  |
| IGL | prefix | letters | powiat gliwicki | województwo śląskie | sí | En motos desde julio de 2025 |
| SKL | prefix | letters | powiat kłobucki | województwo śląskie | sí |  |
| IKL | prefix | letters | powiat kłobucki | województwo śląskie | no | Reserva con segunda letra de voivodato I según reglamento; aún no se ha registrado ninguna salida |
| SLU | prefix | letters | powiat lubliniecki | województwo śląskie | sí |  |
| ILU | prefix | letters | powiat lubliniecki | województwo śląskie | no | Reserva con segunda letra de voivodato I según reglamento; aún no se ha registrado ninguna salida |
| SMI | prefix | letters | powiat mikołowski | województwo śląskie | sí |  |
| IMI | prefix | letters | powiat mikołowski | województwo śląskie | no | Reserva con segunda letra de voivodato I según reglamento; aún no se ha registrado ninguna salida |
| SMY | prefix | letters | powiat myszkowski | województwo śląskie | sí |  |
| IMY | prefix | letters | powiat myszkowski | województwo śląskie | no | Reserva con segunda letra de voivodato I según reglamento; aún no se ha registrado ninguna salida |
| SPS | prefix | letters | powiat pszczyński | województwo śląskie | sí |  |
| IPS | prefix | letters | powiat pszczyński | województwo śląskie | sí | Hasta ahora sólo en matrículas antiguas. |
| SRC | prefix | letters | powiat raciborski | województwo śląskie | sí |  |
| IRC | prefix | letters | powiat raciborski | województwo śląskie | sí | Sólo para motos históricas |
| SRB | prefix | letters | powiat rybnicki | województwo śląskie | sí |  |
| IRB | prefix | letters | powiat rybnicki | województwo śląskie | no | Reserva con segunda letra de voivodato I según reglamento; aún no se ha registrado ninguna salida |
| STA | prefix | letters | powiat tarnogórski | województwo śląskie | sí |  |
| ITA | prefix | letters | powiat tarnogórski | województwo śląskie | sí | Hasta ahora sólo en matrículas antiguas. |
| STR | prefix | letters | powiat tarnogórski | województwo śląskie | no | Código adicional según normativa; aún no se ha registrado producción (reserva) |
| ITR | prefix | letters | powiat tarnogórski | województwo śląskie | no | Reserva con segunda letra de voivodato I según reglamento; aún no se ha registrado ninguna salida |
| STN | prefix | letters | powiat tarnogórski | województwo śląskie | no | Código adicional según normativa; aún no se ha registrado producción (reserva) |
| ITN | prefix | letters | powiat tarnogórski | województwo śląskie | no | Reserva con segunda letra de voivodato I según reglamento; aún no se ha registrado ninguna salida |
| SBL | prefix | letters | powiat bieruńsko-lędziński | województwo śląskie | sí |  |
| IBL | prefix | letters | powiat bieruńsko-lędziński | województwo śląskie | no | Reserva con segunda letra de voivodato I según reglamento; aún no se ha registrado ninguna salida |
| SWD | prefix | letters | powiat wodzisławski | województwo śląskie | sí |  |
| IWD | prefix | letters | powiat wodzisławski | województwo śląskie | no | Reserva con segunda letra de voivodato I según reglamento; aún no se ha registrado ninguna salida |
| SWZ | prefix | letters | powiat wodzisławski | województwo śląskie | no | Código adicional según normativa; aún no se ha registrado producción (reserva) |
| IWZ | prefix | letters | powiat wodzisławski | województwo śląskie | no | Reserva con segunda letra de voivodato I según reglamento; aún no se ha registrado ninguna salida |
| SZA | prefix | letters | powiat zawierciański | województwo śląskie | sí |  |
| IZA | prefix | letters | powiat zawierciański | województwo śląskie | no | Reserva con segunda letra de voivodato I según reglamento; aún no se ha registrado ninguna salida |
| SZY | prefix | letters | powiat żywiecki | województwo śląskie | sí |  |
| IZY | prefix | letters | powiat żywiecki | województwo śląskie | no | Reserva con segunda letra de voivodato I según reglamento; aún no se ha registrado ninguna salida |
| TK | prefix | letters | Kielce | województwo świętokrzyskie | sí |  |
| TBU | prefix | letters | powiat buski | województwo świętokrzyskie | sí |  |
| TJE | prefix | letters | powiat jędrzejowski | województwo świętokrzyskie | sí |  |
| TKA | prefix | letters | powiat kazimierski | województwo świętokrzyskie | sí |  |
| TKI | prefix | letters | powiat kielecki | województwo świętokrzyskie | sí |  |
| TKC | prefix | letters | powiat kielecki | województwo świętokrzyskie | sí | Hasta ahora sólo en matrículas antiguas. |
| TKM | prefix | letters | powiat kielecki | województwo świętokrzyskie | no | Código adicional según normativa; aún no se ha registrado producción (reserva) |
| TKP | prefix | letters | powiat kielecki | województwo świętokrzyskie | no | Código adicional según normativa; aún no se ha registrado producción (reserva) |
| TKN | prefix | letters | powiat konecki | województwo świętokrzyskie | sí |  |
| TOP | prefix | letters | powiat opatowski | województwo świętokrzyskie | sí |  |
| TOS | prefix | letters | powiat ostrowiecki | województwo świętokrzyskie | sí |  |
| TPI | prefix | letters | powiat pińczowski | województwo świętokrzyskie | sí |  |
| TSA | prefix | letters | powiat sandomierski | województwo świętokrzyskie | sí |  |
| TSK | prefix | letters | powiat skarżyski | województwo świętokrzyskie | sí |  |
| TST | prefix | letters | powiat starachowicki | województwo świętokrzyskie | sí |  |
| TSZ | prefix | letters | powiat staszowski | województwo świętokrzyskie | sí |  |
| TLW | prefix | letters | powiat włoszczowski | województwo świętokrzyskie | sí |  |
| NE | prefix | letters | Elbląg | województwo warmińsko-mazurskie | sí |  |
| NO | prefix | letters | Olsztyn | województwo warmińsko-mazurskie | sí |  |
| NBA | prefix | letters | powiat bartoszycki | województwo warmińsko-mazurskie | sí |  |
| NBR | prefix | letters | powiat braniewski | województwo warmińsko-mazurskie | sí |  |
| NDZ | prefix | letters | powiat działdowski | województwo warmińsko-mazurskie | sí |  |
| NEB | prefix | letters | powiat elbląski | województwo warmińsko-mazurskie | sí |  |
| NEL | prefix | letters | powiat ełcki | województwo warmińsko-mazurskie | sí |  |
| NGI | prefix | letters | powiat giżycki | województwo warmińsko-mazurskie | sí |  |
| NIL | prefix | letters | powiat iławski | województwo warmińsko-mazurskie | sí |  |
| NKE | prefix | letters | powiat kętrzyński | województwo warmińsko-mazurskie | sí |  |
| NLI | prefix | letters | powiat lidzbarski | województwo warmińsko-mazurskie | sí |  |
| NMR | prefix | letters | powiat mrągowski | województwo warmińsko-mazurskie | sí |  |
| NNI | prefix | letters | powiat nidzicki | województwo warmińsko-mazurskie | sí |  |
| NNM | prefix | letters | powiat nowomiejski | województwo warmińsko-mazurskie | sí |  |
| NOE | prefix | letters | powiat olecki | województwo warmińsko-mazurskie | sí |  |
| NGO | prefix | letters | powiat gołdapski | województwo warmińsko-mazurskie | sí |  |
| NOL | prefix | letters | powiat olsztyński | województwo warmińsko-mazurskie | sí |  |
| NOZ | prefix | letters | powiat olsztyński | województwo warmińsko-mazurskie | sí | Hasta ahora sólo en matrículas antiguas. |
| NOP | prefix | letters | powiat olsztyński | województwo warmińsko-mazurskie | no | Código adicional según normativa; aún no se ha registrado producción (reserva) |
| NOS | prefix | letters | powiat ostródzki | województwo warmińsko-mazurskie | sí |  |
| NOT | prefix | letters | powiat ostródzki | województwo warmińsko-mazurskie | sí | Sólo para ciclomotores históricos. |
| NOX | prefix | letters | powiat ostródzki | województwo warmińsko-mazurskie | no | Código adicional según normativa; aún no se ha registrado producción (reserva) |
| NPI | prefix | letters | powiat piski | województwo warmińsko-mazurskie | sí |  |
| NSZ | prefix | letters | powiat szczycieński | województwo warmińsko-mazurskie | sí |  |
| NWE | prefix | letters | powiat węgorzewski | województwo warmińsko-mazurskie | sí |  |
| PK | prefix | letters | Kalisz | województwo wielkopolskie | sí |  |
| MK | prefix | letters | Kalisz | województwo wielkopolskie | no | Reserva con la letra M del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| PA | prefix | letters | Kalisz | województwo wielkopolskie | no | Código adicional según normativa; aún no se ha registrado producción (reserva) |
| MA | prefix | letters | Kalisz | województwo wielkopolskie | no | Reserva con la letra M del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| PKO | prefix | letters | Konin | województwo wielkopolskie | sí | Código antiguo de Konin, junto a PN |
| MKO | prefix | letters | Konin | województwo wielkopolskie | no | Reserva con la letra M del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| PN | prefix | letters | Konin | województwo wielkopolskie | sí |  |
| MN | prefix | letters | Konin | województwo wielkopolskie | no | Reserva con la letra M del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| PL | prefix | letters | Leszno | województwo wielkopolskie | sí |  |
| ML | prefix | letters | Leszno | województwo wielkopolskie | no | Reserva con la letra M del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| PO | prefix | letters | Poznań | województwo wielkopolskie | sí |  |
| MO | prefix | letters | Poznań | województwo wielkopolskie | no | Reserva con la letra M del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| PY | prefix | letters | Poznań | województwo wielkopolskie | sí | Posible para todo tipo de vehículos desde marzo de 2022 |
| MY | prefix | letters | Poznań | województwo wielkopolskie | no | Reserva con la letra M del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| PX | prefix | letters | Poznań | województwo wielkopolskie | no | Código adicional según normativa; aún no se ha registrado producción (reserva) |
| MX | prefix | letters | Poznań | województwo wielkopolskie | no | Reserva con la letra M del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| PCH | prefix | letters | powiat chodzieski | województwo wielkopolskie | sí |  |
| MCH | prefix | letters | powiat chodzieski | województwo wielkopolskie | no | Reserva con la letra M del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| PCT | prefix | letters | powiat czarnkowsko-trzcianecki | województwo wielkopolskie | sí |  |
| MCT | prefix | letters | powiat czarnkowsko-trzcianecki | województwo wielkopolskie | no | Reserva con la letra M del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| PGN | prefix | letters | powiat gnieźnieński | województwo wielkopolskie | sí |  |
| MGN | prefix | letters | powiat gnieźnieński | województwo wielkopolskie | sí | Creado en wptr.pl, aún no se ha registrado ninguna placa emitida |
| PGS | prefix | letters | powiat gostyński | województwo wielkopolskie | sí |  |
| MGS | prefix | letters | powiat gostyński | województwo wielkopolskie | no | Reserva con la letra M del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| PGO | prefix | letters | powiat grodziski | województwo wielkopolskie | sí |  |
| MGO | prefix | letters | powiat grodziski | województwo wielkopolskie | no | Reserva con la letra M del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| PJA | prefix | letters | powiat jarociński | województwo wielkopolskie | sí |  |
| MJA | prefix | letters | powiat jarociński | województwo wielkopolskie | no | Reserva con la letra M del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| PKA | prefix | letters | powiat kaliski | województwo wielkopolskie | sí |  |
| MKA | prefix | letters | powiat kaliski | województwo wielkopolskie | sí | Creado en wptr.pl, aún no se ha registrado ninguna placa emitida |
| PKE | prefix | letters | powiat kępiński | województwo wielkopolskie | sí |  |
| MKE | prefix | letters | powiat kępiński | województwo wielkopolskie | no | Reserva con la letra M del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| PKL | prefix | letters | powiat kolski | województwo wielkopolskie | sí |  |
| MKL | prefix | letters | powiat kolski | województwo wielkopolskie | no | Reserva con la letra M del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| PKN | prefix | letters | powiat koniński | województwo wielkopolskie | sí |  |
| MKN | prefix | letters | powiat koniński | województwo wielkopolskie | no | Reserva con la letra M del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| PKS | prefix | letters | powiat kościański | województwo wielkopolskie | sí |  |
| MKS | prefix | letters | powiat kościański | województwo wielkopolskie | no | Reserva con la letra M del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| PKR | prefix | letters | powiat krotoszyński | województwo wielkopolskie | sí |  |
| MKR | prefix | letters | powiat krotoszyński | województwo wielkopolskie | no | Reserva con la letra M del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| PLE | prefix | letters | powiat leszczyński | województwo wielkopolskie | sí |  |
| MLE | prefix | letters | powiat leszczyński | województwo wielkopolskie | no | Reserva con la letra M del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| PMI | prefix | letters | powiat międzychodzki | województwo wielkopolskie | sí |  |
| MMI | prefix | letters | powiat międzychodzki | województwo wielkopolskie | no | Reserva con la letra M del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| PNT | prefix | letters | powiat nowotomyski | województwo wielkopolskie | sí |  |
| MNT | prefix | letters | powiat nowotomyski | województwo wielkopolskie | no | Reserva con la letra M del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| POB | prefix | letters | powiat obornicki | województwo wielkopolskie | sí |  |
| MOB | prefix | letters | powiat obornicki | województwo wielkopolskie | no | Reserva con la letra M del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| POS | prefix | letters | powiat ostrowski | województwo wielkopolskie | sí |  |
| MOS | prefix | letters | powiat ostrowski | województwo wielkopolskie | sí | Creado en wptr.pl, aún no se ha registrado ninguna placa emitida |
| POT | prefix | letters | powiat ostrzeszowski | województwo wielkopolskie | sí |  |
| MOT | prefix | letters | powiat ostrzeszowski | województwo wielkopolskie | no | Reserva con la letra M del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| PP | prefix | letters | powiat pilski | województwo wielkopolskie | sí |  |
| MP | prefix | letters | powiat pilski | województwo wielkopolskie | no | Reserva con la letra M del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| PPL | prefix | letters | powiat pleszewski | województwo wielkopolskie | sí |  |
| MPL | prefix | letters | powiat pleszewski | województwo wielkopolskie | no | Reserva con la letra M del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| POZ | prefix | letters | powiat poznański | województwo wielkopolskie | sí | Además de PZ; sólo ciclomotores y coches antiguos |
| MOZ | prefix | letters | powiat poznański | województwo wielkopolskie | no | Reserva con la letra M del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| PZ | prefix | letters | powiat poznański | województwo wielkopolskie | sí |  |
| MZ | prefix | letters | powiat poznański | województwo wielkopolskie | no | Reserva con la letra M del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| PRA | prefix | letters | powiat rawicki | województwo wielkopolskie | sí |  |
| MRA | prefix | letters | powiat rawicki | województwo wielkopolskie | no | Reserva con la letra M del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| PSL | prefix | letters | powiat słupecki | województwo wielkopolskie | sí |  |
| MSL | prefix | letters | powiat słupecki | województwo wielkopolskie | no | Reserva con la letra M del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| PSZ | prefix | letters | powiat szamotulski | województwo wielkopolskie | sí |  |
| MSZ | prefix | letters | powiat szamotulski | województwo wielkopolskie | no | Reserva con la letra M del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| PSR | prefix | letters | powiat średzki | województwo wielkopolskie | sí |  |
| MSR | prefix | letters | powiat średzki | województwo wielkopolskie | no | Reserva con la letra M del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| PSE | prefix | letters | powiat śremski | województwo wielkopolskie | sí |  |
| MSE | prefix | letters | powiat śremski | województwo wielkopolskie | no | Reserva con la letra M del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| PTU | prefix | letters | powiat turecki | województwo wielkopolskie | sí |  |
| MTU | prefix | letters | powiat turecki | województwo wielkopolskie | sí | Desde 2023 para motocicletas y ciclomotores. |
| PWA | prefix | letters | powiat wągrowiecki | województwo wielkopolskie | sí |  |
| MWA | prefix | letters | powiat wągrowiecki | województwo wielkopolskie | no | Reserva con la letra M del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| PWL | prefix | letters | powiat wolsztyński | województwo wielkopolskie | sí |  |
| MWL | prefix | letters | powiat wolsztyński | województwo wielkopolskie | no | Reserva con la letra M del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| PWR | prefix | letters | powiat wrzesiński | województwo wielkopolskie | sí |  |
| MWR | prefix | letters | powiat wrzesiński | województwo wielkopolskie | no | Reserva con la letra M del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| PZL | prefix | letters | powiat złotowski | województwo wielkopolskie | sí |  |
| MZL | prefix | letters | powiat złotowski | województwo wielkopolskie | no | Reserva con la letra M del segundo voivodato según reglamento; aún no se ha registrado ninguna salida |
| ZK | prefix | letters | Koszalin | województwo zachodniopomorskie | sí |  |
| ZS | prefix | letters | Szczecin | województwo zachodniopomorskie | sí |  |
| ZZ | prefix | letters | Szczecin | województwo zachodniopomorskie | no | Código adicional según normativa; aún no se ha registrado producción (reserva) |
| ZSW | prefix | letters | Świnoujście | województwo zachodniopomorskie | sí | Ciudad independiente con código de tres dígitos |
| ZBI | prefix | letters | powiat białogardzki | województwo zachodniopomorskie | sí |  |
| ZCH | prefix | letters | powiat choszczeński | województwo zachodniopomorskie | sí |  |
| ZDR | prefix | letters | powiat drawski | województwo zachodniopomorskie | sí |  |
| ZGL | prefix | letters | powiat goleniowski | województwo zachodniopomorskie | sí |  |
| ZGY | prefix | letters | powiat gryficki | województwo zachodniopomorskie | sí |  |
| ZGR | prefix | letters | powiat gryfiński | województwo zachodniopomorskie | sí |  |
| ZKA | prefix | letters | powiat kamieński | województwo zachodniopomorskie | sí |  |
| ZKL | prefix | letters | powiat kołobrzeski | województwo zachodniopomorskie | sí |  |
| ZKO | prefix | letters | powiat koszaliński | województwo zachodniopomorskie | sí |  |
| ZLO | prefix | letters | powiat łobeski | województwo zachodniopomorskie | sí |  |
| ZMY | prefix | letters | powiat myśliborski | województwo zachodniopomorskie | sí |  |
| ZPL | prefix | letters | powiat policki | województwo zachodniopomorskie | sí |  |
| ZPY | prefix | letters | powiat pyrzycki | województwo zachodniopomorskie | sí |  |
| ZSL | prefix | letters | powiat sławieński | województwo zachodniopomorskie | sí |  |
| ZST | prefix | letters | powiat stargardzki | województwo zachodniopomorskie | sí |  |
| ZSZ | prefix | letters | powiat szczecinecki | województwo zachodniopomorskie | sí |  |
| ZSD | prefix | letters | powiat świdwiński | województwo zachodniopomorskie | sí |  |
| ZWA | prefix | letters | powiat wałecki | województwo zachodniopomorskie | sí |  |
| STY | prefix | letters | powiat tyski | województwo śląskie | no | Históricamente hasta 2001; Sucesor del powiat bieruńsko-lędziński (SBL) |
| NOG | prefix | letters | powiat olecko-gołdapski | województwo warmińsko-mazurskie | no | Histórico 1999-2001; Condado dividido en olecki (NOE) y gołdapski (ONG). |
| DB | prefix | letters | powiat wałbrzyski | województwo dolnośląskie | no | Históricamente, 2003-2012, cuando Wałbrzych pertenecía al powiat; DB hoy ciudad de Wałbrzych |
| BP | prefix | letters | województwo bialskopodlaskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| BA | prefix | letters | województwo bialskopodlaskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| BK | prefix | letters | województwo białostockie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| BT | prefix | letters | województwo białostockie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| BI | prefix | letters | województwo białostockie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| BB | prefix | letters | województwo bielskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| BL | prefix | letters | województwo bielskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| BO | prefix | letters | województwo bielskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| BY | prefix | letters | województwo bydgoskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| BG | prefix | letters | województwo bydgoskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| BD | prefix | letters | województwo bydgoskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| BC | prefix | letters | województwo bydgoskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| CH | prefix | letters | województwo chełmskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| CM | prefix | letters | województwo chełmskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| CU | prefix | letters | województwo chełmskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| CI | prefix | letters | województwo ciechanowskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| CN | prefix | letters | województwo ciechanowskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| CA | prefix | letters | województwo ciechanowskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| CZ | prefix | letters | województwo częstochowskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| CE | prefix | letters | województwo częstochowskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| EL | prefix | letters | województwo elbląskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| EG | prefix | letters | województwo elbląskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| GD | prefix | letters | województwo gdańskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| GK | prefix | letters | województwo gdańskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| GA | prefix | letters | województwo gdańskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| GN | prefix | letters | województwo gdańskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| GO | prefix | letters | województwo gorzowskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| GW | prefix | letters | województwo gorzowskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| JG | prefix | letters | województwo jeleniogórskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| JE | prefix | letters | województwo jeleniogórskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| JA | prefix | letters | województwo jeleniogórskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| KL | prefix | letters | województwo kaliskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| KZ | prefix | letters | województwo kaliskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| KP | prefix | letters | województwo kaliskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| KA | prefix | letters | województwo katowickie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| KT | prefix | letters | województwo katowickie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| KB | prefix | letters | województwo katowickie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| KC | prefix | letters | województwo katowickie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| KD | prefix | letters | województwo katowickie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| KX | prefix | letters | województwo katowickie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| KI | prefix | letters | województwo kieleckie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| KE | prefix | letters | województwo kieleckie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| KJ | prefix | letters | województwo kieleckie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| KN | prefix | letters | województwo konińskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| KM | prefix | letters | województwo konińskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| KO | prefix | letters | województwo koszalińskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| KG | prefix | letters | województwo koszalińskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| KR | prefix | letters | województwo krakowskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| KK | prefix | letters | województwo krakowskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| KW | prefix | letters | województwo krakowskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| KV | prefix | letters | województwo krakowskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| KS | prefix | letters | województwo krośnieńskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| KU | prefix | letters | województwo krośnieńskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| KH | prefix | letters | województwo krośnieńskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| LG | prefix | letters | województwo legnickie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| LC | prefix | letters | województwo legnickie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| LI | prefix | letters | województwo legnickie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| LE | prefix | letters | województwo leszczyńskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| LS | prefix | letters | województwo leszczyńskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| LN | prefix | letters | województwo leszczyńskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| LU | prefix | letters | województwo lubelskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| LL | prefix | letters | województwo lubelskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| LB | prefix | letters | województwo lubelskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| LO | prefix | letters | województwo łomżyńskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| LM | prefix | letters | województwo łomżyńskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| LA | prefix | letters | województwo łomżyńskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| LD | prefix | letters | województwo łódzkie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| LZ | prefix | letters | województwo łódzkie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| LF | prefix | letters | województwo łódzkie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| LW | prefix | letters | województwo łódzkie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| NS | prefix | letters | województwo nowosądeckie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| NO | prefix | letters | województwo nowosądeckie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| NA | prefix | letters | województwo nowosądeckie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| OL | prefix | letters | województwo olsztyńskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| ON | prefix | letters | województwo olsztyńskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| OT | prefix | letters | województwo olsztyńskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| OP | prefix | letters | województwo opolskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| OE | prefix | letters | województwo opolskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| OD | prefix | letters | województwo opolskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| OS | prefix | letters | województwo ostrołęckie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| OK | prefix | letters | województwo ostrołęckie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| PI | prefix | letters | województwo pilskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| PA | prefix | letters | województwo pilskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| PY | prefix | letters | województwo pilskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| PT | prefix | letters | województwo piotrkowskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| PK | prefix | letters | województwo piotrkowskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| PU | prefix | letters | województwo piotrkowskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| PL | prefix | letters | województwo płockie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| PC | prefix | letters | województwo płockie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| PB | prefix | letters | województwo płockie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| PO | prefix | letters | województwo poznańskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| PN | prefix | letters | województwo poznańskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| PZ | prefix | letters | województwo poznańskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| PW | prefix | letters | województwo poznańskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| PR | prefix | letters | województwo przemyskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| PM | prefix | letters | województwo przemyskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| RA | prefix | letters | województwo radomskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| RO | prefix | letters | województwo radomskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| RD | prefix | letters | województwo radomskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| RZ | prefix | letters | województwo rzeszowskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| RE | prefix | letters | województwo rzeszowskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| RW | prefix | letters | województwo rzeszowskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| SE | prefix | letters | województwo siedleckie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| SD | prefix | letters | województwo siedleckie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| ST | prefix | letters | województwo siedleckie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| SI | prefix | letters | województwo sieradzkie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| SA | prefix | letters | województwo sieradzkie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| SK | prefix | letters | województwo skierniewickie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| SN | prefix | letters | województwo skierniewickie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| SL | prefix | letters | województwo słupskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| SP | prefix | letters | województwo słupskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| SG | prefix | letters | województwo słupskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| SU | prefix | letters | województwo suwalskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| SW | prefix | letters | województwo suwalskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| SZ | prefix | letters | województwo szczecińskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| SC | prefix | letters | województwo szczecińskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| SM | prefix | letters | województwo szczecińskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| TG | prefix | letters | województwo tarnobrzeskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| TB | prefix | letters | województwo tarnobrzeskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| TA | prefix | letters | województwo tarnowskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| TN | prefix | letters | województwo tarnowskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| TO | prefix | letters | województwo toruńskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| TU | prefix | letters | województwo toruńskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| TY | prefix | letters | województwo toruńskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| WB | prefix | letters | województwo wałbrzyskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| WY | prefix | letters | województwo wałbrzyskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| WH | prefix | letters | województwo wałbrzyskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| WA | prefix | letters | województwo warszawskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| WS | prefix | letters | województwo warszawskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| WI | prefix | letters | województwo warszawskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| WU | prefix | letters | województwo warszawskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| WG | prefix | letters | województwo warszawskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| WF | prefix | letters | województwo warszawskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| WX | prefix | letters | województwo warszawskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| WZ | prefix | letters | województwo warszawskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| WT | prefix | letters | województwo warszawskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| WP | prefix | letters | województwo warszawskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| WL | prefix | letters | województwo włocławskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| WK | prefix | letters | województwo włocławskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| WE | prefix | letters | województwo włocławskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| WR | prefix | letters | województwo wrocławskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| WO | prefix | letters | województwo wrocławskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| WC | prefix | letters | województwo wrocławskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| WW | prefix | letters | województwo wrocławskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| ZA | prefix | letters | województwo zamojskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| ZM | prefix | letters | województwo zamojskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| ZG | prefix | letters | województwo zielonogórskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| ZE | prefix | letters | województwo zielonogórskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
| ZN | prefix | letters | województwo zielonogórskie | Polen | no | Histórico 1976–2000 (placa negra, aún válida): dos primeras de tres letras |
