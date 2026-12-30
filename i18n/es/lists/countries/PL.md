# Polonia (PL)

- Continente: Europa
- Registros: 1.094 (703 activos, 391 inactivos)
- Datos: [`PL.json`](../../data/countries/PL.json)
- Notas: [`PL.md`](../../notes/PL.md)
- Fuentes: [`PL.md`](../../sources/PL.md)

## Información adicional

# Polonia (PL)

**Actual:** Los dos o tres primeros caracteres indican el voivodato (1.ª letra) y el powiat o la ciudad con estatus de powiat. La base jurídica es el anexo 13 del reglamento Dz.U. 2024 poz. 1709, con las modificaciones 2025 poz. 939 y 2026 poz. 891. Las placas de tamaño reducido llevan solo la letra del voivodato; las placas individuales y temporales, una letra más un dígito (0–9).

**Contenido:** Letras de los voivodatos, códigos de letra y dígito, todos los códigos de powiat (380 powiats), STY, NOG, DB (retirados) y los códigos del sistema 1976–2000 (`Polonia` como región superior).

**Sobre la regla para `is_active`:** Están activos la letra principal con el primer código de un powiat, así como otros códigos para los que wptr.pl indica una asignación. Los demás códigos adjudicados en el reglamento (sobre todo los que llevan la segunda letra del voivodato) figuran como reserva con `false`. Se trata de una interpretación propia. LVB, ICZ, JNT, MGN, MKA y MOS están activos y dados de alta en wptr.pl, pero todavía sin ninguna placa registrada.

**Casos especiales**
- Algunos códigos de distintas épocas aparecen por duplicado (p. ej., PL: Płock hasta 2000, hoy Leszno).
- Varsovia tiene muchos códigos W; los distritos de la ciudad figuran en `notes`.
- La Wikipedia en inglés menciona XD, VW, MO, YZ, IK, JR, AE para ciudades. wptr.pl no muestra ninguna asignación (al parecer, guardan relación con las placas de tamaño reducido), por lo que figuran como reserva.

**Lagunas**
- Faltan los sistemas anteriores a 1976 (entre otros, el de 1956–1976, sin validez desde 1983).
- Faltan los códigos temporales de 1976 (letra + dígito).
- Se han omitido las combinaciones de 1976 que nunca se utilizaron (BS, CO, EB, GR, KF, KY, PE, TE, TW, SB, SF, SO, ZC, OR, WM, WV).
- Las placas de servicio y de las autoridades (H…) quedan excluidas conforme a las directrices.

## Fuentes

# Fuentes PL (consultadas el 30 de diciembre de 2026)

- Reglamento Dz.U. 2024 poz. 1709, anexo 13 (oficial): https://api.sejm.gov.pl/eli/acts/DU/2024/1709/text.html
- Modificación 2025 poz. 939: https://api.sejm.gov.pl/eli/acts/DU/2025/939/text.pdf
- Modificación 2026 poz. 891: https://api.sejm.gov.pl/eli/acts/DU/2026/891/text.pdf
- Modificación 2026 poz. 1582 (anexo 13 sin cambios): https://api.sejm.gov.pl/eli/acts/DU/2026/1582/text.pdf
- https://pl.wikipedia.org/wiki/Tablice_rejestracyjne_w_Polsce
- https://pl.wikipedia.org/wiki/Historyczne_tablice_rejestracyjne_w_Polsce
- https://en.wikipedia.org/wiki/Vehicle_registration_plates_of_Poland
- Estado de asignación de cada código: https://wptr.pl/index.php?dz=praktyka&pdz=numery&sekcja=zo&ps=<letra>&powiat=1
- https://tvn24.pl/tvnwarszawa/najnowsze/nowe-tablice-rejestracyjne-7172120

## Códigos de matrícula

| Código | Posición | Tipo | Región | Región superior | Activo | Notas |
| --- | --- | --- | --- | --- | --- | --- |
| D | prefix | letters | województwo dolnośląskie | Polonia | sí | Letra del voivodato (primera letra de cada placa); aparece sola en las placas de tamaño reducido |
| D0 | prefix | alphanumeric | województwo dolnośląskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| D1 | prefix | alphanumeric | województwo dolnośląskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| D2 | prefix | alphanumeric | województwo dolnośląskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| D3 | prefix | alphanumeric | województwo dolnośląskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| D4 | prefix | alphanumeric | województwo dolnośląskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| D5 | prefix | alphanumeric | województwo dolnośląskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| D6 | prefix | alphanumeric | województwo dolnośląskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| D7 | prefix | alphanumeric | województwo dolnośląskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| D8 | prefix | alphanumeric | województwo dolnośląskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| D9 | prefix | alphanumeric | województwo dolnośląskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| V | prefix | letters | województwo dolnośląskie | Polonia | sí | Segunda letra del voivodato; entre otras, en placas de tamaño reducido |
| V0 | prefix | alphanumeric | województwo dolnośląskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| V1 | prefix | alphanumeric | województwo dolnośląskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| V2 | prefix | alphanumeric | województwo dolnośląskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| V3 | prefix | alphanumeric | województwo dolnośląskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| V4 | prefix | alphanumeric | województwo dolnośląskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| V5 | prefix | alphanumeric | województwo dolnośląskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| V6 | prefix | alphanumeric | województwo dolnośląskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| V7 | prefix | alphanumeric | województwo dolnośląskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| V8 | prefix | alphanumeric | województwo dolnośląskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| V9 | prefix | alphanumeric | województwo dolnośląskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| C | prefix | letters | województwo kujawsko-pomorskie | Polonia | sí | Letra del voivodato (primera letra de cada placa); aparece sola en las placas de tamaño reducido |
| C0 | prefix | alphanumeric | województwo kujawsko-pomorskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| C1 | prefix | alphanumeric | województwo kujawsko-pomorskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| C2 | prefix | alphanumeric | województwo kujawsko-pomorskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| C3 | prefix | alphanumeric | województwo kujawsko-pomorskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| C4 | prefix | alphanumeric | województwo kujawsko-pomorskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| C5 | prefix | alphanumeric | województwo kujawsko-pomorskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| C6 | prefix | alphanumeric | województwo kujawsko-pomorskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| C7 | prefix | alphanumeric | województwo kujawsko-pomorskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| C8 | prefix | alphanumeric | województwo kujawsko-pomorskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| C9 | prefix | alphanumeric | województwo kujawsko-pomorskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| L | prefix | letters | województwo lubelskie | Polonia | sí | Letra del voivodato (primera letra de cada placa); aparece sola en las placas de tamaño reducido |
| L0 | prefix | alphanumeric | województwo lubelskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| L1 | prefix | alphanumeric | województwo lubelskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| L2 | prefix | alphanumeric | województwo lubelskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| L3 | prefix | alphanumeric | województwo lubelskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| L4 | prefix | alphanumeric | województwo lubelskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| L5 | prefix | alphanumeric | województwo lubelskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| L6 | prefix | alphanumeric | województwo lubelskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| L7 | prefix | alphanumeric | województwo lubelskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| L8 | prefix | alphanumeric | województwo lubelskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| L9 | prefix | alphanumeric | województwo lubelskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| F | prefix | letters | województwo lubuskie | Polonia | sí | Letra del voivodato (primera letra de cada placa); aparece sola en las placas de tamaño reducido |
| F0 | prefix | alphanumeric | województwo lubuskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| F1 | prefix | alphanumeric | województwo lubuskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| F2 | prefix | alphanumeric | województwo lubuskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| F3 | prefix | alphanumeric | województwo lubuskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| F4 | prefix | alphanumeric | województwo lubuskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| F5 | prefix | alphanumeric | województwo lubuskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| F6 | prefix | alphanumeric | województwo lubuskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| F7 | prefix | alphanumeric | województwo lubuskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| F8 | prefix | alphanumeric | województwo lubuskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| F9 | prefix | alphanumeric | województwo lubuskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| E | prefix | letters | województwo łódzkie | Polonia | sí | Letra del voivodato (primera letra de cada placa); aparece sola en las placas de tamaño reducido |
| E0 | prefix | alphanumeric | województwo łódzkie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| E1 | prefix | alphanumeric | województwo łódzkie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| E2 | prefix | alphanumeric | województwo łódzkie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| E3 | prefix | alphanumeric | województwo łódzkie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| E4 | prefix | alphanumeric | województwo łódzkie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| E5 | prefix | alphanumeric | województwo łódzkie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| E6 | prefix | alphanumeric | województwo łódzkie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| E7 | prefix | alphanumeric | województwo łódzkie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| E8 | prefix | alphanumeric | województwo łódzkie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| E9 | prefix | alphanumeric | województwo łódzkie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| K | prefix | letters | województwo małopolskie | Polonia | sí | Letra del voivodato (primera letra de cada placa); aparece sola en las placas de tamaño reducido |
| K0 | prefix | alphanumeric | województwo małopolskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| K1 | prefix | alphanumeric | województwo małopolskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| K2 | prefix | alphanumeric | województwo małopolskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| K3 | prefix | alphanumeric | województwo małopolskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| K4 | prefix | alphanumeric | województwo małopolskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| K5 | prefix | alphanumeric | województwo małopolskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| K6 | prefix | alphanumeric | województwo małopolskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| K7 | prefix | alphanumeric | województwo małopolskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| K8 | prefix | alphanumeric | województwo małopolskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| K9 | prefix | alphanumeric | województwo małopolskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| J | prefix | letters | województwo małopolskie | Polonia | sí | Segunda letra del voivodato; entre otras, en placas de tamaño reducido |
| J0 | prefix | alphanumeric | województwo małopolskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| J1 | prefix | alphanumeric | województwo małopolskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| J2 | prefix | alphanumeric | województwo małopolskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| J3 | prefix | alphanumeric | województwo małopolskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| J4 | prefix | alphanumeric | województwo małopolskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| J5 | prefix | alphanumeric | województwo małopolskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| J6 | prefix | alphanumeric | województwo małopolskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| J7 | prefix | alphanumeric | województwo małopolskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| J8 | prefix | alphanumeric | województwo małopolskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| J9 | prefix | alphanumeric | województwo małopolskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| W | prefix | letters | województwo mazowieckie | Polonia | sí | Letra del voivodato (primera letra de cada placa); aparece sola en las placas de tamaño reducido |
| W0 | prefix | alphanumeric | województwo mazowieckie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| W1 | prefix | alphanumeric | województwo mazowieckie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| W2 | prefix | alphanumeric | województwo mazowieckie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| W3 | prefix | alphanumeric | województwo mazowieckie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| W4 | prefix | alphanumeric | województwo mazowieckie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| W5 | prefix | alphanumeric | województwo mazowieckie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| W6 | prefix | alphanumeric | województwo mazowieckie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| W7 | prefix | alphanumeric | województwo mazowieckie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| W8 | prefix | alphanumeric | województwo mazowieckie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| W9 | prefix | alphanumeric | województwo mazowieckie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| A | prefix | letters | województwo mazowieckie | Polonia | sí | Segunda letra del voivodato; entre otras, en placas de tamaño reducido |
| A0 | prefix | alphanumeric | województwo mazowieckie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| A1 | prefix | alphanumeric | województwo mazowieckie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| A2 | prefix | alphanumeric | województwo mazowieckie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| A3 | prefix | alphanumeric | województwo mazowieckie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| A4 | prefix | alphanumeric | województwo mazowieckie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| A5 | prefix | alphanumeric | województwo mazowieckie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| A6 | prefix | alphanumeric | województwo mazowieckie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| A7 | prefix | alphanumeric | województwo mazowieckie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| A8 | prefix | alphanumeric | województwo mazowieckie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| A9 | prefix | alphanumeric | województwo mazowieckie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| O | prefix | letters | województwo opolskie | Polonia | sí | Letra del voivodato (primera letra de cada placa); aparece sola en las placas de tamaño reducido |
| O0 | prefix | alphanumeric | województwo opolskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| O1 | prefix | alphanumeric | województwo opolskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| O2 | prefix | alphanumeric | województwo opolskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| O3 | prefix | alphanumeric | województwo opolskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| O4 | prefix | alphanumeric | województwo opolskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| O5 | prefix | alphanumeric | województwo opolskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| O6 | prefix | alphanumeric | województwo opolskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| O7 | prefix | alphanumeric | województwo opolskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| O8 | prefix | alphanumeric | województwo opolskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| O9 | prefix | alphanumeric | województwo opolskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| R | prefix | letters | województwo podkarpackie | Polonia | sí | Letra del voivodato (primera letra de cada placa); aparece sola en las placas de tamaño reducido |
| R0 | prefix | alphanumeric | województwo podkarpackie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| R1 | prefix | alphanumeric | województwo podkarpackie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| R2 | prefix | alphanumeric | województwo podkarpackie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| R3 | prefix | alphanumeric | województwo podkarpackie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| R4 | prefix | alphanumeric | województwo podkarpackie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| R5 | prefix | alphanumeric | województwo podkarpackie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| R6 | prefix | alphanumeric | województwo podkarpackie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| R7 | prefix | alphanumeric | województwo podkarpackie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| R8 | prefix | alphanumeric | województwo podkarpackie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| R9 | prefix | alphanumeric | województwo podkarpackie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| Y | prefix | letters | województwo podkarpackie | Polonia | sí | Segunda letra del voivodato; entre otras, en placas de tamaño reducido |
| Y0 | prefix | alphanumeric | województwo podkarpackie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| Y1 | prefix | alphanumeric | województwo podkarpackie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| Y2 | prefix | alphanumeric | województwo podkarpackie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| Y3 | prefix | alphanumeric | województwo podkarpackie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| Y4 | prefix | alphanumeric | województwo podkarpackie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| Y5 | prefix | alphanumeric | województwo podkarpackie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| Y6 | prefix | alphanumeric | województwo podkarpackie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| Y7 | prefix | alphanumeric | województwo podkarpackie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| Y8 | prefix | alphanumeric | województwo podkarpackie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| Y9 | prefix | alphanumeric | województwo podkarpackie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| B | prefix | letters | województwo podlaskie | Polonia | sí | Letra del voivodato (primera letra de cada placa); aparece sola en las placas de tamaño reducido |
| B0 | prefix | alphanumeric | województwo podlaskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| B1 | prefix | alphanumeric | województwo podlaskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| B2 | prefix | alphanumeric | województwo podlaskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| B3 | prefix | alphanumeric | województwo podlaskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| B4 | prefix | alphanumeric | województwo podlaskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| B5 | prefix | alphanumeric | województwo podlaskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| B6 | prefix | alphanumeric | województwo podlaskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| B7 | prefix | alphanumeric | województwo podlaskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| B8 | prefix | alphanumeric | województwo podlaskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| B9 | prefix | alphanumeric | województwo podlaskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| G | prefix | letters | województwo pomorskie | Polonia | sí | Letra del voivodato (primera letra de cada placa); aparece sola en las placas de tamaño reducido |
| G0 | prefix | alphanumeric | województwo pomorskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| G1 | prefix | alphanumeric | województwo pomorskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| G2 | prefix | alphanumeric | województwo pomorskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| G3 | prefix | alphanumeric | województwo pomorskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| G4 | prefix | alphanumeric | województwo pomorskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| G5 | prefix | alphanumeric | województwo pomorskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| G6 | prefix | alphanumeric | województwo pomorskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| G7 | prefix | alphanumeric | województwo pomorskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| G8 | prefix | alphanumeric | województwo pomorskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| G9 | prefix | alphanumeric | województwo pomorskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| X | prefix | letters | województwo pomorskie | Polonia | sí | Segunda letra del voivodato; entre otras, en placas de tamaño reducido |
| X0 | prefix | alphanumeric | województwo pomorskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| X1 | prefix | alphanumeric | województwo pomorskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| X2 | prefix | alphanumeric | województwo pomorskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| X3 | prefix | alphanumeric | województwo pomorskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| X4 | prefix | alphanumeric | województwo pomorskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| X5 | prefix | alphanumeric | województwo pomorskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| X6 | prefix | alphanumeric | województwo pomorskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| X7 | prefix | alphanumeric | województwo pomorskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| X8 | prefix | alphanumeric | województwo pomorskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| X9 | prefix | alphanumeric | województwo pomorskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| S | prefix | letters | województwo śląskie | Polonia | sí | Letra del voivodato (primera letra de cada placa); aparece sola en las placas de tamaño reducido |
| S0 | prefix | alphanumeric | województwo śląskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| S1 | prefix | alphanumeric | województwo śląskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| S2 | prefix | alphanumeric | województwo śląskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| S3 | prefix | alphanumeric | województwo śląskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| S4 | prefix | alphanumeric | województwo śląskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| S5 | prefix | alphanumeric | województwo śląskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| S6 | prefix | alphanumeric | województwo śląskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| S7 | prefix | alphanumeric | województwo śląskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| S8 | prefix | alphanumeric | województwo śląskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| S9 | prefix | alphanumeric | województwo śląskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| I | prefix | letters | województwo śląskie | Polonia | sí | Segunda letra del voivodato; entre otras, en placas de tamaño reducido |
| I0 | prefix | alphanumeric | województwo śląskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| I1 | prefix | alphanumeric | województwo śląskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| I2 | prefix | alphanumeric | województwo śląskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| I3 | prefix | alphanumeric | województwo śląskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| I4 | prefix | alphanumeric | województwo śląskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| I5 | prefix | alphanumeric | województwo śląskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| I6 | prefix | alphanumeric | województwo śląskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| I7 | prefix | alphanumeric | województwo śląskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| I8 | prefix | alphanumeric | województwo śląskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| I9 | prefix | alphanumeric | województwo śląskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| T | prefix | letters | województwo świętokrzyskie | Polonia | sí | Letra del voivodato (primera letra de cada placa); aparece sola en las placas de tamaño reducido |
| T0 | prefix | alphanumeric | województwo świętokrzyskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| T1 | prefix | alphanumeric | województwo świętokrzyskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| T2 | prefix | alphanumeric | województwo świętokrzyskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| T3 | prefix | alphanumeric | województwo świętokrzyskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| T4 | prefix | alphanumeric | województwo świętokrzyskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| T5 | prefix | alphanumeric | województwo świętokrzyskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| T6 | prefix | alphanumeric | województwo świętokrzyskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| T7 | prefix | alphanumeric | województwo świętokrzyskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| T8 | prefix | alphanumeric | województwo świętokrzyskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| T9 | prefix | alphanumeric | województwo świętokrzyskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| N | prefix | letters | województwo warmińsko-mazurskie | Polonia | sí | Letra del voivodato (primera letra de cada placa); aparece sola en las placas de tamaño reducido |
| N0 | prefix | alphanumeric | województwo warmińsko-mazurskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| N1 | prefix | alphanumeric | województwo warmińsko-mazurskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| N2 | prefix | alphanumeric | województwo warmińsko-mazurskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| N3 | prefix | alphanumeric | województwo warmińsko-mazurskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| N4 | prefix | alphanumeric | województwo warmińsko-mazurskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| N5 | prefix | alphanumeric | województwo warmińsko-mazurskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| N6 | prefix | alphanumeric | województwo warmińsko-mazurskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| N7 | prefix | alphanumeric | województwo warmińsko-mazurskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| N8 | prefix | alphanumeric | województwo warmińsko-mazurskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| N9 | prefix | alphanumeric | województwo warmińsko-mazurskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| P | prefix | letters | województwo wielkopolskie | Polonia | sí | Letra del voivodato (primera letra de cada placa); aparece sola en las placas de tamaño reducido |
| P0 | prefix | alphanumeric | województwo wielkopolskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| P1 | prefix | alphanumeric | województwo wielkopolskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| P2 | prefix | alphanumeric | województwo wielkopolskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| P3 | prefix | alphanumeric | województwo wielkopolskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| P4 | prefix | alphanumeric | województwo wielkopolskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| P5 | prefix | alphanumeric | województwo wielkopolskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| P6 | prefix | alphanumeric | województwo wielkopolskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| P7 | prefix | alphanumeric | województwo wielkopolskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| P8 | prefix | alphanumeric | województwo wielkopolskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| P9 | prefix | alphanumeric | województwo wielkopolskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| M | prefix | letters | województwo wielkopolskie | Polonia | sí | Segunda letra del voivodato; entre otras, en placas de tamaño reducido |
| M0 | prefix | alphanumeric | województwo wielkopolskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| M1 | prefix | alphanumeric | województwo wielkopolskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| M2 | prefix | alphanumeric | województwo wielkopolskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| M3 | prefix | alphanumeric | województwo wielkopolskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| M4 | prefix | alphanumeric | województwo wielkopolskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| M5 | prefix | alphanumeric | województwo wielkopolskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| M6 | prefix | alphanumeric | województwo wielkopolskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| M7 | prefix | alphanumeric | województwo wielkopolskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| M8 | prefix | alphanumeric | województwo wielkopolskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| M9 | prefix | alphanumeric | województwo wielkopolskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| Z | prefix | letters | województwo zachodniopomorskie | Polonia | sí | Letra del voivodato (primera letra de cada placa); aparece sola en las placas de tamaño reducido |
| Z0 | prefix | alphanumeric | województwo zachodniopomorskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| Z1 | prefix | alphanumeric | województwo zachodniopomorskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| Z2 | prefix | alphanumeric | województwo zachodniopomorskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| Z3 | prefix | alphanumeric | województwo zachodniopomorskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| Z4 | prefix | alphanumeric | województwo zachodniopomorskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| Z5 | prefix | alphanumeric | województwo zachodniopomorskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| Z6 | prefix | alphanumeric | województwo zachodniopomorskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| Z7 | prefix | alphanumeric | województwo zachodniopomorskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| Z8 | prefix | alphanumeric | województwo zachodniopomorskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| Z9 | prefix | alphanumeric | województwo zachodniopomorskie | Polonia | sí | Identificador del voivodato en placas personalizadas y placas temporales |
| DJ | prefix | letters | Jelenia Góra | województwo dolnośląskie | sí |  |
| VJ | prefix | letters | Jelenia Góra | województwo dolnośląskie | no | Reserva con la segunda letra de voivodato V según el reglamento; todavía no se ha registrado ninguna asignación |
| DL | prefix | letters | Legnica | województwo dolnośląskie | sí |  |
| VL | prefix | letters | Legnica | województwo dolnośląskie | no | Reserva con la segunda letra de voivodato V según el reglamento; todavía no se ha registrado ninguna asignación |
| DB | prefix | letters | Wałbrzych | województwo dolnośląskie | sí |  |
| VB | prefix | letters | Wałbrzych | województwo dolnośląskie | no | Reserva con la segunda letra de voivodato V según el reglamento; todavía no se ha registrado ninguna asignación |
| DW | prefix | letters | Wrocław | województwo dolnośląskie | sí |  |
| VW | prefix | letters | Wrocław | województwo dolnośląskie | no | Reserva con la segunda letra de voivodato V según el reglamento; todavía no se ha registrado ninguna asignación |
| DX | prefix | letters | Wrocław | województwo dolnośląskie | sí | Desde mayo de 2024 para todos los tipos de vehículos |
| VX | prefix | letters | Wrocław | województwo dolnośląskie | no | Reserva con la segunda letra de voivodato V según el reglamento; todavía no se ha registrado ninguna asignación |
| DBL | prefix | letters | powiat bolesławiecki | województwo dolnośląskie | sí |  |
| VBL | prefix | letters | powiat bolesławiecki | województwo dolnośląskie | no | Reserva con la segunda letra de voivodato V según el reglamento; todavía no se ha registrado ninguna asignación |
| DDZ | prefix | letters | powiat dzierżoniowski | województwo dolnośląskie | sí |  |
| VDZ | prefix | letters | powiat dzierżoniowski | województwo dolnośląskie | no | Reserva con la segunda letra de voivodato V según el reglamento; todavía no se ha registrado ninguna asignación |
| DGL | prefix | letters | powiat głogowski | województwo dolnośląskie | sí |  |
| VGL | prefix | letters | powiat głogowski | województwo dolnośląskie | no | Reserva con la segunda letra de voivodato V según el reglamento; todavía no se ha registrado ninguna asignación |
| DGR | prefix | letters | powiat górowski | województwo dolnośląskie | sí |  |
| VGR | prefix | letters | powiat górowski | województwo dolnośląskie | sí | Desde 2026; hasta ahora solo se han observado unas pocas placas |
| DJA | prefix | letters | powiat jaworski | województwo dolnośląskie | sí |  |
| VJA | prefix | letters | powiat jaworski | województwo dolnośląskie | no | Reserva con la segunda letra de voivodato V según el reglamento; todavía no se ha registrado ninguna asignación |
| DJE | prefix | letters | powiat karkonoski | województwo dolnośląskie | sí |  |
| VJE | prefix | letters | powiat karkonoski | województwo dolnośląskie | no | Reserva con la segunda letra de voivodato V según el reglamento; todavía no se ha registrado ninguna asignación |
| DKA | prefix | letters | powiat kamiennogórski | województwo dolnośląskie | sí |  |
| VKA | prefix | letters | powiat kamiennogórski | województwo dolnośląskie | no | Reserva con la segunda letra de voivodato V según el reglamento; todavía no se ha registrado ninguna asignación |
| DKL | prefix | letters | powiat kłodzki | województwo dolnośląskie | sí |  |
| VKL | prefix | letters | powiat kłodzki | województwo dolnośląskie | no | Reserva con la segunda letra de voivodato V según el reglamento; todavía no se ha registrado ninguna asignación |
| DLE | prefix | letters | powiat legnicki | województwo dolnośląskie | sí |  |
| VLE | prefix | letters | powiat legnicki | województwo dolnośląskie | no | Reserva con la segunda letra de voivodato V según el reglamento; todavía no se ha registrado ninguna asignación |
| DLB | prefix | letters | powiat lubański | województwo dolnośląskie | sí |  |
| VLB | prefix | letters | powiat lubański | województwo dolnośląskie | no | Reserva con la segunda letra de voivodato V según el reglamento; todavía no se ha registrado ninguna asignación |
| DLU | prefix | letters | powiat lubiński | województwo dolnośląskie | sí |  |
| VLU | prefix | letters | powiat lubiński | województwo dolnośląskie | no | Reserva con la segunda letra de voivodato V según el reglamento; todavía no se ha registrado ninguna asignación |
| DLW | prefix | letters | powiat lwówecki | województwo dolnośląskie | sí |  |
| VLW | prefix | letters | powiat lwówecki | województwo dolnośląskie | no | Reserva con la segunda letra de voivodato V según el reglamento; todavía no se ha registrado ninguna asignación |
| DMI | prefix | letters | powiat milicki | województwo dolnośląskie | sí |  |
| VMI | prefix | letters | powiat milicki | województwo dolnośląskie | no | Reserva con la segunda letra de voivodato V según el reglamento; todavía no se ha registrado ninguna asignación |
| DOL | prefix | letters | powiat oleśnicki | województwo dolnośląskie | sí |  |
| VOL | prefix | letters | powiat oleśnicki | województwo dolnośląskie | no | Reserva con la segunda letra de voivodato V según el reglamento; todavía no se ha registrado ninguna asignación |
| DOA | prefix | letters | powiat oławski | województwo dolnośląskie | sí |  |
| VOA | prefix | letters | powiat oławski | województwo dolnośląskie | sí | Hasta ahora solo en placas de vehículos clásicos |
| DPL | prefix | letters | powiat polkowicki | województwo dolnośląskie | sí |  |
| VPL | prefix | letters | powiat polkowicki | województwo dolnośląskie | no | Reserva con la segunda letra de voivodato V según el reglamento; todavía no se ha registrado ninguna asignación |
| DST | prefix | letters | powiat strzeliński | województwo dolnośląskie | sí |  |
| VST | prefix | letters | powiat strzeliński | województwo dolnośląskie | no | Reserva con la segunda letra de voivodato V según el reglamento; todavía no se ha registrado ninguna asignación |
| DSR | prefix | letters | powiat średzki | województwo dolnośląskie | sí |  |
| VSR | prefix | letters | powiat średzki | województwo dolnośląskie | no | Reserva con la segunda letra de voivodato V según el reglamento; todavía no se ha registrado ninguna asignación |
| DSW | prefix | letters | powiat świdnicki | województwo dolnośląskie | sí |  |
| VSW | prefix | letters | powiat świdnicki | województwo dolnośląskie | no | Reserva con la segunda letra de voivodato V según el reglamento; todavía no se ha registrado ninguna asignación |
| DTR | prefix | letters | powiat trzebnicki | województwo dolnośląskie | sí |  |
| VTR | prefix | letters | powiat trzebnicki | województwo dolnośląskie | no | Reserva con la segunda letra de voivodato V según el reglamento; todavía no se ha registrado ninguna asignación |
| DBA | prefix | letters | powiat wałbrzyski | województwo dolnośląskie | sí |  |
| VBA | prefix | letters | powiat wałbrzyski | województwo dolnośląskie | no | Reserva con la segunda letra de voivodato V según el reglamento; todavía no se ha registrado ninguna asignación |
| DWL | prefix | letters | powiat wołowski | województwo dolnośląskie | sí |  |
| VWL | prefix | letters | powiat wołowski | województwo dolnośląskie | no | Reserva con la segunda letra de voivodato V según el reglamento; todavía no se ha registrado ninguna asignación |
| DWR | prefix | letters | powiat wrocławski | województwo dolnośląskie | sí |  |
| VWR | prefix | letters | powiat wrocławski | województwo dolnośląskie | sí | Hasta ahora solo en placas de vehículos clásicos |
| DWW | prefix | letters | powiat wrocławski | województwo dolnośląskie | sí | Hasta ahora solo en placas de vehículos clásicos |
| VWW | prefix | letters | powiat wrocławski | województwo dolnośląskie | no | Reserva con la segunda letra de voivodato V según el reglamento; todavía no se ha registrado ninguna asignación |
| DZA | prefix | letters | powiat ząbkowicki | województwo dolnośląskie | sí |  |
| VZA | prefix | letters | powiat ząbkowicki | województwo dolnośląskie | no | Reserva con la segunda letra de voivodato V según el reglamento; todavía no se ha registrado ninguna asignación |
| DZG | prefix | letters | powiat zgorzelecki | województwo dolnośląskie | sí |  |
| VZG | prefix | letters | powiat zgorzelecki | województwo dolnośląskie | no | Reserva con la segunda letra de voivodato V según el reglamento; todavía no se ha registrado ninguna asignación |
| DZL | prefix | letters | powiat złotoryjski | województwo dolnośląskie | sí |  |
| VZL | prefix | letters | powiat złotoryjski | województwo dolnośląskie | no | Reserva con la segunda letra de voivodato V según el reglamento; todavía no se ha registrado ninguna asignación |
| CB | prefix | letters | Bydgoszcz | województwo kujawsko-pomorskie | sí |  |
| CG | prefix | letters | Grudziądz | województwo kujawsko-pomorskie | sí |  |
| CT | prefix | letters | Toruń | województwo kujawsko-pomorskie | sí |  |
| CW | prefix | letters | Włocławek | województwo kujawsko-pomorskie | sí |  |
| CAL | prefix | letters | powiat aleksandrowski | województwo kujawsko-pomorskie | sí |  |
| CBR | prefix | letters | powiat brodnicki | województwo kujawsko-pomorskie | sí |  |
| CBY | prefix | letters | powiat bydgoski | województwo kujawsko-pomorskie | sí |  |
| CBC | prefix | letters | powiat bydgoski | województwo kujawsko-pomorskie | sí | Hasta ahora solo en placas de vehículos clásicos |
| CCH | prefix | letters | powiat chełmiński | województwo kujawsko-pomorskie | sí |  |
| CCE | prefix | letters | powiat chełmiński | województwo kujawsko-pomorskie | no | Código adicional según el reglamento; todavía no se ha registrado ninguna asignación (reserva) |
| CCM | prefix | letters | powiat chełmiński | województwo kujawsko-pomorskie | no | Código adicional según el reglamento; todavía no se ha registrado ninguna asignación (reserva) |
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
| LVB | prefix | letters | powiat lubelski | województwo lubelskie | sí | Dado de alta en wptr.pl; todavía no se ha registrado ninguna placa expedida |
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
| ED | prefix | letters | Łódź | województwo łódzkie | sí | Para motocicletas, tractores y ciclomotores |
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
| JR | prefix | letters | Kraków | województwo małopolskie | no | Reserva con la segunda letra de voivodato J según el reglamento; todavía no se ha registrado ninguna asignación |
| KK | prefix | letters | Kraków | województwo małopolskie | sí | Desde marzo de 2022 para todos los tipos de vehículos |
| JK | prefix | letters | Kraków | województwo małopolskie | no | Reserva con la segunda letra de voivodato J según el reglamento; todavía no se ha registrado ninguna asignación |
| KN | prefix | letters | Nowy Sącz | województwo małopolskie | sí |  |
| JN | prefix | letters | Nowy Sącz | województwo małopolskie | no | Reserva con la segunda letra de voivodato J según el reglamento; todavía no se ha registrado ninguna asignación |
| KT | prefix | letters | Tarnów | województwo małopolskie | sí |  |
| JT | prefix | letters | Tarnów | województwo małopolskie | no | Reserva con la segunda letra de voivodato J según el reglamento; todavía no se ha registrado ninguna asignación |
| KBC | prefix | letters | powiat bocheński | województwo małopolskie | sí |  |
| JBC | prefix | letters | powiat bocheński | województwo małopolskie | no | Reserva con la segunda letra de voivodato J según el reglamento; todavía no se ha registrado ninguna asignación |
| KBA | prefix | letters | powiat bocheński | województwo małopolskie | no | Código adicional según el reglamento; todavía no se ha registrado ninguna asignación (reserva) |
| JBA | prefix | letters | powiat bocheński | województwo małopolskie | no | Reserva con la segunda letra de voivodato J según el reglamento; todavía no se ha registrado ninguna asignación |
| KBR | prefix | letters | powiat brzeski | województwo małopolskie | sí |  |
| JBR | prefix | letters | powiat brzeski | województwo małopolskie | no | Reserva con la segunda letra de voivodato J según el reglamento; todavía no se ha registrado ninguna asignación |
| KCH | prefix | letters | powiat chrzanowski | województwo małopolskie | sí |  |
| JCH | prefix | letters | powiat chrzanowski | województwo małopolskie | no | Reserva con la segunda letra de voivodato J según el reglamento; todavía no se ha registrado ninguna asignación |
| KDA | prefix | letters | powiat dąbrowski | województwo małopolskie | sí |  |
| JDA | prefix | letters | powiat dąbrowski | województwo małopolskie | no | Reserva con la segunda letra de voivodato J según el reglamento; todavía no se ha registrado ninguna asignación |
| KGR | prefix | letters | powiat gorlicki | województwo małopolskie | sí |  |
| JGR | prefix | letters | powiat gorlicki | województwo małopolskie | no | Reserva con la segunda letra de voivodato J según el reglamento; todavía no se ha registrado ninguna asignación |
| KRA | prefix | letters | powiat krakowski | województwo małopolskie | sí |  |
| JRA | prefix | letters | powiat krakowski | województwo małopolskie | no | Reserva con la segunda letra de voivodato J según el reglamento; todavía no se ha registrado ninguna asignación |
| KRK | prefix | letters | powiat krakowski | województwo małopolskie | sí | Hasta ahora solo en placas de vehículos clásicos |
| JRK | prefix | letters | powiat krakowski | województwo małopolskie | no | Reserva con la segunda letra de voivodato J según el reglamento; todavía no se ha registrado ninguna asignación |
| KLI | prefix | letters | powiat limanowski | województwo małopolskie | sí |  |
| JLI | prefix | letters | powiat limanowski | województwo małopolskie | no | Reserva con la segunda letra de voivodato J según el reglamento; todavía no se ha registrado ninguna asignación |
| KMI | prefix | letters | powiat miechowski | województwo małopolskie | sí |  |
| JMI | prefix | letters | powiat miechowski | województwo małopolskie | no | Reserva con la segunda letra de voivodato J según el reglamento; todavía no se ha registrado ninguna asignación |
| KMY | prefix | letters | powiat myślenicki | województwo małopolskie | sí |  |
| JMY | prefix | letters | powiat myślenicki | województwo małopolskie | no | Reserva con la segunda letra de voivodato J según el reglamento; todavía no se ha registrado ninguna asignación |
| KNS | prefix | letters | powiat nowosądecki | województwo małopolskie | sí |  |
| JNS | prefix | letters | powiat nowosądecki | województwo małopolskie | sí | Hasta ahora solo en placas de vehículos clásicos |
| KNT | prefix | letters | powiat nowotarski | województwo małopolskie | sí |  |
| JNT | prefix | letters | powiat nowotarski | województwo małopolskie | sí | Dado de alta en wptr.pl; todavía no se ha registrado ninguna placa expedida |
| KOL | prefix | letters | powiat olkuski | województwo małopolskie | sí |  |
| JOL | prefix | letters | powiat olkuski | województwo małopolskie | no | Reserva con la segunda letra de voivodato J según el reglamento; todavía no se ha registrado ninguna asignación |
| KOS | prefix | letters | powiat oświęcimski | województwo małopolskie | sí |  |
| JOS | prefix | letters | powiat oświęcimski | województwo małopolskie | no | Reserva con la segunda letra de voivodato J según el reglamento; todavía no se ha registrado ninguna asignación |
| KPR | prefix | letters | powiat proszowicki | województwo małopolskie | sí |  |
| JPR | prefix | letters | powiat proszowicki | województwo małopolskie | no | Reserva con la segunda letra de voivodato J según el reglamento; todavía no se ha registrado ninguna asignación |
| KSU | prefix | letters | powiat suski | województwo małopolskie | sí |  |
| JSU | prefix | letters | powiat suski | województwo małopolskie | no | Reserva con la segunda letra de voivodato J según el reglamento; todavía no se ha registrado ninguna asignación |
| KTA | prefix | letters | powiat tarnowski | województwo małopolskie | sí |  |
| JTA | prefix | letters | powiat tarnowski | województwo małopolskie | sí | Hasta ahora solo en placas de vehículos clásicos |
| KTT | prefix | letters | powiat tatrzański | województwo małopolskie | sí |  |
| JTT | prefix | letters | powiat tatrzański | województwo małopolskie | no | Reserva con la segunda letra de voivodato J según el reglamento; todavía no se ha registrado ninguna asignación |
| KWA | prefix | letters | powiat wadowicki | województwo małopolskie | sí |  |
| JWA | prefix | letters | powiat wadowicki | województwo małopolskie | sí | Hasta ahora solo en placas de vehículos clásicos |
| KWI | prefix | letters | powiat wielicki | województwo małopolskie | sí |  |
| JWI | prefix | letters | powiat wielicki | województwo małopolskie | no | Reserva con la segunda letra de voivodato J según el reglamento; todavía no se ha registrado ninguna asignación |
| WO | prefix | letters | Ostrołęka | województwo mazowieckie | sí |  |
| AO | prefix | letters | Ostrołęka | województwo mazowieckie | no | Reserva con la segunda letra de voivodato A según el reglamento; todavía no se ha registrado ninguna asignación |
| WP | prefix | letters | Płock | województwo mazowieckie | sí |  |
| AP | prefix | letters | Płock | województwo mazowieckie | no | Reserva con la segunda letra de voivodato A según el reglamento; todavía no se ha registrado ninguna asignación |
| WR | prefix | letters | Radom | województwo mazowieckie | sí |  |
| AR | prefix | letters | Radom | województwo mazowieckie | no | Reserva con la segunda letra de voivodato A según el reglamento; todavía no se ha registrado ninguna asignación |
| WS | prefix | letters | Siedlce | województwo mazowieckie | sí |  |
| AS | prefix | letters | Siedlce | województwo mazowieckie | no | Reserva con la segunda letra de voivodato A según el reglamento; todavía no se ha registrado ninguna asignación |
| WBR | prefix | letters | powiat białobrzeski | województwo mazowieckie | sí |  |
| ABR | prefix | letters | powiat białobrzeski | województwo mazowieckie | no | Reserva con la segunda letra de voivodato A según el reglamento; todavía no se ha registrado ninguna asignación |
| WCI | prefix | letters | powiat ciechanowski | województwo mazowieckie | sí |  |
| ACI | prefix | letters | powiat ciechanowski | województwo mazowieckie | no | Reserva con la segunda letra de voivodato A según el reglamento; todavía no se ha registrado ninguna asignación |
| WG | prefix | letters | powiat garwoliński | województwo mazowieckie | sí |  |
| AG | prefix | letters | powiat garwoliński | województwo mazowieckie | no | Reserva con la segunda letra de voivodato A según el reglamento; todavía no se ha registrado ninguna asignación |
| WGS | prefix | letters | powiat gostyniński | województwo mazowieckie | sí |  |
| AGS | prefix | letters | powiat gostyniński | województwo mazowieckie | no | Reserva con la segunda letra de voivodato A según el reglamento; todavía no se ha registrado ninguna asignación |
| WGM | prefix | letters | powiat grodziski | województwo mazowieckie | sí |  |
| AGM | prefix | letters | powiat grodziski | województwo mazowieckie | sí | Hasta ahora solo en placas de vehículos clásicos |
| WGR | prefix | letters | powiat grójecki | województwo mazowieckie | sí |  |
| AGR | prefix | letters | powiat grójecki | województwo mazowieckie | sí | Hasta ahora solo en placas de vehículos clásicos |
| WKZ | prefix | letters | powiat kozienicki | województwo mazowieckie | sí |  |
| AKZ | prefix | letters | powiat kozienicki | województwo mazowieckie | no | Reserva con la segunda letra de voivodato A según el reglamento; todavía no se ha registrado ninguna asignación |
| WL | prefix | letters | powiat legionowski | województwo mazowieckie | sí |  |
| AL | prefix | letters | powiat legionowski | województwo mazowieckie | no | Reserva con la segunda letra de voivodato A según el reglamento; todavía no se ha registrado ninguna asignación |
| WLI | prefix | letters | powiat lipski | województwo mazowieckie | sí |  |
| ALI | prefix | letters | powiat lipski | województwo mazowieckie | no | Reserva con la segunda letra de voivodato A según el reglamento; todavía no se ha registrado ninguna asignación |
| WLS | prefix | letters | powiat łosicki | województwo mazowieckie | sí |  |
| ALS | prefix | letters | powiat łosicki | województwo mazowieckie | no | Reserva con la segunda letra de voivodato A según el reglamento; todavía no se ha registrado ninguna asignación |
| WMA | prefix | letters | powiat makowski | województwo mazowieckie | sí |  |
| AMA | prefix | letters | powiat makowski | województwo mazowieckie | no | Reserva con la segunda letra de voivodato A según el reglamento; todavía no se ha registrado ninguna asignación |
| WM | prefix | letters | powiat miński | województwo mazowieckie | sí |  |
| AM | prefix | letters | powiat miński | województwo mazowieckie | no | Reserva con la segunda letra de voivodato A según el reglamento; todavía no se ha registrado ninguna asignación |
| WML | prefix | letters | powiat mławski | województwo mazowieckie | sí |  |
| AML | prefix | letters | powiat mławski | województwo mazowieckie | no | Reserva con la segunda letra de voivodato A según el reglamento; todavía no se ha registrado ninguna asignación |
| WND | prefix | letters | powiat nowodworski | województwo mazowieckie | sí |  |
| AND | prefix | letters | powiat nowodworski | województwo mazowieckie | no | Reserva con la segunda letra de voivodato A según el reglamento; todavía no se ha registrado ninguna asignación |
| WOS | prefix | letters | powiat ostrołęcki | województwo mazowieckie | sí |  |
| AOS | prefix | letters | powiat ostrołęcki | województwo mazowieckie | no | Reserva con la segunda letra de voivodato A según el reglamento; todavía no se ha registrado ninguna asignación |
| WOR | prefix | letters | powiat ostrowski | województwo mazowieckie | sí |  |
| AOR | prefix | letters | powiat ostrowski | województwo mazowieckie | no | Reserva con la segunda letra de voivodato A según el reglamento; todavía no se ha registrado ninguna asignación |
| WOT | prefix | letters | powiat otwocki | województwo mazowieckie | sí |  |
| AOT | prefix | letters | powiat otwocki | województwo mazowieckie | sí | Hasta ahora solo en placas de vehículos clásicos |
| WPI | prefix | letters | powiat piaseczyński | województwo mazowieckie | sí |  |
| API | prefix | letters | powiat piaseczyński | województwo mazowieckie | no | Reserva con la segunda letra de voivodato A según el reglamento; todavía no se ha registrado ninguna asignación |
| WPA | prefix | letters | powiat piaseczyński | województwo mazowieckie | sí | Hasta ahora solo en placas de vehículos clásicos |
| APA | prefix | letters | powiat piaseczyński | województwo mazowieckie | no | Reserva con la segunda letra de voivodato A según el reglamento; todavía no se ha registrado ninguna asignación |
| WPW | prefix | letters | powiat piaseczyński | województwo mazowieckie | sí | Hasta ahora solo en placas de vehículos clásicos |
| APW | prefix | letters | powiat piaseczyński | województwo mazowieckie | no | Reserva con la segunda letra de voivodato A según el reglamento; todavía no se ha registrado ninguna asignación |
| WPX | prefix | letters | powiat piaseczyński | województwo mazowieckie | sí | Hasta ahora solo en placas de vehículos clásicos |
| APX | prefix | letters | powiat piaseczyński | województwo mazowieckie | no | Reserva con la segunda letra de voivodato A según el reglamento; todavía no se ha registrado ninguna asignación |
| WPL | prefix | letters | powiat płocki | województwo mazowieckie | sí |  |
| APL | prefix | letters | powiat płocki | województwo mazowieckie | sí | Hasta ahora solo en placas de vehículos clásicos |
| WPN | prefix | letters | powiat płoński | województwo mazowieckie | sí |  |
| APN | prefix | letters | powiat płoński | województwo mazowieckie | no | Reserva con la segunda letra de voivodato A según el reglamento; todavía no se ha registrado ninguna asignación |
| WPR | prefix | letters | powiat pruszkowski | województwo mazowieckie | sí |  |
| APR | prefix | letters | powiat pruszkowski | województwo mazowieckie | sí | Hasta ahora solo en placas de vehículos clásicos |
| WPP | prefix | letters | powiat pruszkowski | województwo mazowieckie | sí | Hasta ahora solo en placas de vehículos clásicos |
| APP | prefix | letters | powiat pruszkowski | województwo mazowieckie | no | Reserva con la segunda letra de voivodato A según el reglamento; todavía no se ha registrado ninguna asignación |
| WPS | prefix | letters | powiat pruszkowski | województwo mazowieckie | sí | Hasta ahora solo en placas de vehículos clásicos |
| APS | prefix | letters | powiat pruszkowski | województwo mazowieckie | no | Reserva con la segunda letra de voivodato A según el reglamento; todavía no se ha registrado ninguna asignación |
| WPZ | prefix | letters | powiat przasnyski | województwo mazowieckie | sí |  |
| APZ | prefix | letters | powiat przasnyski | województwo mazowieckie | no | Reserva con la segunda letra de voivodato A según el reglamento; todavía no se ha registrado ninguna asignación |
| WPY | prefix | letters | powiat przysuski | województwo mazowieckie | sí |  |
| APY | prefix | letters | powiat przysuski | województwo mazowieckie | no | Reserva con la segunda letra de voivodato A según el reglamento; todavía no se ha registrado ninguna asignación |
| WPU | prefix | letters | powiat pułtuski | województwo mazowieckie | sí |  |
| APU | prefix | letters | powiat pułtuski | województwo mazowieckie | no | Reserva con la segunda letra de voivodato A según el reglamento; todavía no se ha registrado ninguna asignación |
| WRA | prefix | letters | powiat radomski | województwo mazowieckie | sí |  |
| ARA | prefix | letters | powiat radomski | województwo mazowieckie | no | Reserva con la segunda letra de voivodato A según el reglamento; todavía no se ha registrado ninguna asignación |
| WSI | prefix | letters | powiat siedlecki | województwo mazowieckie | sí |  |
| ASI | prefix | letters | powiat siedlecki | województwo mazowieckie | no | Reserva con la segunda letra de voivodato A según el reglamento; todavía no se ha registrado ninguna asignación |
| WSE | prefix | letters | powiat sierpecki | województwo mazowieckie | sí |  |
| ASE | prefix | letters | powiat sierpecki | województwo mazowieckie | no | Reserva con la segunda letra de voivodato A según el reglamento; todavía no se ha registrado ninguna asignación |
| WSC | prefix | letters | powiat sochaczewski | województwo mazowieckie | sí |  |
| ASC | prefix | letters | powiat sochaczewski | województwo mazowieckie | no | Reserva con la segunda letra de voivodato A según el reglamento; todavía no se ha registrado ninguna asignación |
| WSK | prefix | letters | powiat sokołowski | województwo mazowieckie | sí |  |
| ASK | prefix | letters | powiat sokołowski | województwo mazowieckie | no | Reserva con la segunda letra de voivodato A según el reglamento; todavía no se ha registrado ninguna asignación |
| WSZ | prefix | letters | powiat szydłowiecki | województwo mazowieckie | sí |  |
| ASZ | prefix | letters | powiat szydłowiecki | województwo mazowieckie | no | Reserva con la segunda letra de voivodato A según el reglamento; todavía no se ha registrado ninguna asignación |
| WA | prefix | letters | m.st. Warszawa | województwo mazowieckie | sí | Utilizado en: Bemowo, Białołęka |
| AA | prefix | letters | m.st. Warszawa | województwo mazowieckie | no | Reserva con la segunda letra de voivodato A según el reglamento; no se ha registrado ninguna asignación en placas estándar |
| WB | prefix | letters | m.st. Warszawa | województwo mazowieckie | sí | Utilizado en: Bemowo, Białołęka, Bielany, Mokotów |
| AB | prefix | letters | m.st. Warszawa | województwo mazowieckie | no | Reserva con la segunda letra de voivodato A según el reglamento; no se ha registrado ninguna asignación en placas estándar |
| WD | prefix | letters | m.st. Warszawa | województwo mazowieckie | sí | Utilizado en: Bielany, Ochota, Śródmieście |
| AD | prefix | letters | m.st. Warszawa | województwo mazowieckie | no | Reserva con la segunda letra de voivodato A según el reglamento; no se ha registrado ninguna asignación en placas estándar |
| WE | prefix | letters | m.st. Warszawa | województwo mazowieckie | sí | Utilizado en: Mokotów, Praga-Południe, Praga-Północ |
| AE | prefix | letters | m.st. Warszawa | województwo mazowieckie | no | Reserva con la segunda letra de voivodato A según el reglamento; no se ha registrado ninguna asignación en placas estándar |
| WF | prefix | letters | m.st. Warszawa | województwo mazowieckie | sí | Utilizado en: Praga-Południe, Wola, Żoliborz, Biuro Administracji i Spraw Obywatelskich |
| AF | prefix | letters | m.st. Warszawa | województwo mazowieckie | no | Reserva con la segunda letra de voivodato A según el reglamento; no se ha registrado ninguna asignación en placas estándar |
| WH | prefix | letters | m.st. Warszawa | województwo mazowieckie | sí | Utilizado en: Praga-Południe, Praga-Północ, Targówek, Ursus |
| AH | prefix | letters | m.st. Warszawa | województwo mazowieckie | no | Reserva con la segunda letra de voivodato A según el reglamento; no se ha registrado ninguna asignación en placas estándar |
| WI | prefix | letters | m.st. Warszawa | województwo mazowieckie | sí | Utilizado en: Mokotów, Praga-Północ, Śródmieście |
| AI | prefix | letters | m.st. Warszawa | województwo mazowieckie | no | Reserva con la segunda letra de voivodato A según el reglamento; no se ha registrado ninguna asignación en placas estándar |
| WJ | prefix | letters | m.st. Warszawa | województwo mazowieckie | sí | Utilizado en: Bemowo, Mokotów, Praga-Południe, Śródmieście, Targówek |
| AJ | prefix | letters | m.st. Warszawa | województwo mazowieckie | no | Reserva con la segunda letra de voivodato A según el reglamento; no se ha registrado ninguna asignación en placas estándar |
| WK | prefix | letters | m.st. Warszawa | województwo mazowieckie | sí | Utilizado en: Ursus, Ursynów, Wawer, Wola |
| AK | prefix | letters | m.st. Warszawa | województwo mazowieckie | no | Reserva con la segunda letra de voivodato A según el reglamento; no se ha registrado ninguna asignación en placas estándar |
| WN | prefix | letters | m.st. Warszawa | województwo mazowieckie | sí | Utilizado en: Ochota, Ursynów, Żoliborz |
| AN | prefix | letters | m.st. Warszawa | województwo mazowieckie | no | Reserva con la segunda letra de voivodato A según el reglamento; no se ha registrado ninguna asignación en placas estándar |
| WT | prefix | letters | m.st. Warszawa | województwo mazowieckie | sí | Utilizado en: Targówek, Wawer, Wilanów |
| AT | prefix | letters | m.st. Warszawa | województwo mazowieckie | no | Reserva con la segunda letra de voivodato A según el reglamento; no se ha registrado ninguna asignación en placas estándar |
| WU | prefix | letters | m.st. Warszawa | województwo mazowieckie | sí | Utilizado en: Ochota, Praga-Południe, Ursynów, Wola, Sulejówek |
| AU | prefix | letters | m.st. Warszawa | województwo mazowieckie | no | Reserva con la segunda letra de voivodato A según el reglamento; no se ha registrado ninguna asignación en placas estándar |
| WW | prefix | letters | m.st. Warszawa | województwo mazowieckie | sí | Utilizado en: Białołęka, Bielany, Rembertów, Wilanów, Włochy |
| AW | prefix | letters | m.st. Warszawa | województwo mazowieckie | no | Reserva con la segunda letra de voivodato A según el reglamento; no se ha registrado ninguna asignación en placas estándar |
| WX | prefix | letters | m.st. Warszawa | województwo mazowieckie | sí | Utilizado en: Ursus, Wawer, Wesoła, Wilanów, Żoliborz |
| AX | prefix | letters | m.st. Warszawa | województwo mazowieckie | no | Reserva con la segunda letra de voivodato A según el reglamento; no se ha registrado ninguna asignación en placas estándar |
| WY | prefix | letters | m.st. Warszawa | województwo mazowieckie | sí | Utilizado en: Rembertów, Wesoła, Wilanów, Włochy, Wola, Sulejówek, Biuro Administracji i Spraw Obywatelskich |
| AY | prefix | letters | m.st. Warszawa | województwo mazowieckie | no | Reserva con la segunda letra de voivodato A según el reglamento; no se ha registrado ninguna asignación en placas estándar |
| WZ | prefix | letters | powiat warszawski zachodni | województwo mazowieckie | sí |  |
| AZ | prefix | letters | powiat warszawski zachodni | województwo mazowieckie | no | Reserva con la segunda letra de voivodato A según el reglamento; todavía no se ha registrado ninguna asignación |
| WWE | prefix | letters | powiat węgrowski | województwo mazowieckie | sí |  |
| AWE | prefix | letters | powiat węgrowski | województwo mazowieckie | no | Reserva con la segunda letra de voivodato A según el reglamento; todavía no se ha registrado ninguna asignación |
| WWL | prefix | letters | powiat wołomiński | województwo mazowieckie | sí |  |
| AWL | prefix | letters | powiat wołomiński | województwo mazowieckie | no | Reserva con la segunda letra de voivodato A según el reglamento; todavía no se ha registrado ninguna asignación |
| WV | prefix | letters | powiat wołomiński | województwo mazowieckie | sí | Hasta ahora solo en placas de vehículos clásicos |
| AV | prefix | letters | powiat wołomiński | województwo mazowieckie | no | Reserva con la segunda letra de voivodato A según el reglamento; todavía no se ha registrado ninguna asignación |
| WWY | prefix | letters | powiat wyszkowski | województwo mazowieckie | sí |  |
| AWY | prefix | letters | powiat wyszkowski | województwo mazowieckie | no | Reserva con la segunda letra de voivodato A según el reglamento; todavía no se ha registrado ninguna asignación |
| WZW | prefix | letters | powiat zwoleński | województwo mazowieckie | sí |  |
| AZW | prefix | letters | powiat zwoleński | województwo mazowieckie | no | Reserva con la segunda letra de voivodato A según el reglamento; todavía no se ha registrado ninguna asignación |
| WZU | prefix | letters | powiat żuromiński | województwo mazowieckie | sí |  |
| AZU | prefix | letters | powiat żuromiński | województwo mazowieckie | no | Reserva con la segunda letra de voivodato A según el reglamento; todavía no se ha registrado ninguna asignación |
| WZY | prefix | letters | powiat żyrardowski | województwo mazowieckie | sí |  |
| AZY | prefix | letters | powiat żyrardowski | województwo mazowieckie | no | Reserva con la segunda letra de voivodato A según el reglamento; todavía no se ha registrado ninguna asignación |
| OP | prefix | letters | Opole | województwo opolskie | sí |  |
| OB | prefix | letters | powiat brzeski | województwo opolskie | sí |  |
| OGL | prefix | letters | powiat głubczycki | województwo opolskie | sí |  |
| OK | prefix | letters | powiat kędzierzyńsko-kozielski | województwo opolskie | sí |  |
| OKL | prefix | letters | powiat kluczborski | województwo opolskie | sí |  |
| OKR | prefix | letters | powiat krapkowicki | województwo opolskie | sí |  |
| ONA | prefix | letters | powiat namysłowski | województwo opolskie | sí |  |
| ONY | prefix | letters | powiat nyski | województwo opolskie | sí |  |
| ONX | prefix | letters | powiat nyski | województwo opolskie | sí | Hasta ahora solo en placas de vehículos clásicos |
| OOL | prefix | letters | powiat oleski | województwo opolskie | sí |  |
| OPO | prefix | letters | powiat opolski | województwo opolskie | sí |  |
| OPR | prefix | letters | powiat prudnicki | województwo opolskie | sí |  |
| OST | prefix | letters | powiat strzelecki | województwo opolskie | sí |  |
| RK | prefix | letters | Krosno | województwo podkarpackie | sí |  |
| YK | prefix | letters | Krosno | województwo podkarpackie | no | Reserva con la segunda letra de voivodato Y según el reglamento; todavía no se ha registrado ninguna asignación |
| RP | prefix | letters | Przemyśl | województwo podkarpackie | sí |  |
| YP | prefix | letters | Przemyśl | województwo podkarpackie | no | Reserva con la segunda letra de voivodato Y según el reglamento; todavía no se ha registrado ninguna asignación |
| RZ | prefix | letters | Rzeszów | województwo podkarpackie | sí |  |
| YZ | prefix | letters | Rzeszów | województwo podkarpackie | no | Reserva con la segunda letra de voivodato Y según el reglamento; todavía no se ha registrado ninguna asignación |
| RT | prefix | letters | Tarnobrzeg | województwo podkarpackie | sí |  |
| YT | prefix | letters | Tarnobrzeg | województwo podkarpackie | no | Reserva con la segunda letra de voivodato Y según el reglamento; todavía no se ha registrado ninguna asignación |
| RBI | prefix | letters | powiat bieszczadzki | województwo podkarpackie | sí |  |
| YBI | prefix | letters | powiat bieszczadzki | województwo podkarpackie | no | Reserva con la segunda letra de voivodato Y según el reglamento; todavía no se ha registrado ninguna asignación |
| RBR | prefix | letters | powiat brzozowski | województwo podkarpackie | sí |  |
| YBR | prefix | letters | powiat brzozowski | województwo podkarpackie | no | Reserva con la segunda letra de voivodato Y según el reglamento; todavía no se ha registrado ninguna asignación |
| RDE | prefix | letters | powiat dębicki | województwo podkarpackie | sí |  |
| YDE | prefix | letters | powiat dębicki | województwo podkarpackie | no | Reserva con la segunda letra de voivodato Y según el reglamento; todavía no se ha registrado ninguna asignación |
| RJA | prefix | letters | powiat jarosławski | województwo podkarpackie | sí |  |
| YJA | prefix | letters | powiat jarosławski | województwo podkarpackie | no | Reserva con la segunda letra de voivodato Y según el reglamento; todavía no se ha registrado ninguna asignación |
| RJS | prefix | letters | powiat jasielski | województwo podkarpackie | sí |  |
| YJS | prefix | letters | powiat jasielski | województwo podkarpackie | sí | Hasta ahora solo en placas de vehículos clásicos |
| RKL | prefix | letters | powiat kolbuszowski | województwo podkarpackie | sí |  |
| YKL | prefix | letters | powiat kolbuszowski | województwo podkarpackie | no | Reserva con la segunda letra de voivodato Y según el reglamento; todavía no se ha registrado ninguna asignación |
| RKR | prefix | letters | powiat krośnieński | województwo podkarpackie | sí |  |
| YKR | prefix | letters | powiat krośnieński | województwo podkarpackie | sí | Hasta ahora solo en placas de vehículos clásicos |
| RLS | prefix | letters | powiat leski | województwo podkarpackie | sí |  |
| YLS | prefix | letters | powiat leski | województwo podkarpackie | no | Reserva con la segunda letra de voivodato Y según el reglamento; todavía no se ha registrado ninguna asignación |
| RLE | prefix | letters | powiat leżajski | województwo podkarpackie | sí |  |
| YLE | prefix | letters | powiat leżajski | województwo podkarpackie | no | Reserva con la segunda letra de voivodato Y según el reglamento; todavía no se ha registrado ninguna asignación |
| RLU | prefix | letters | powiat lubaczowski | województwo podkarpackie | sí |  |
| YLU | prefix | letters | powiat lubaczowski | województwo podkarpackie | no | Reserva con la segunda letra de voivodato Y según el reglamento; todavía no se ha registrado ninguna asignación |
| RLA | prefix | letters | powiat łańcucki | województwo podkarpackie | sí |  |
| YLA | prefix | letters | powiat łańcucki | województwo podkarpackie | no | Reserva con la segunda letra de voivodato Y según el reglamento; todavía no se ha registrado ninguna asignación |
| RMI | prefix | letters | powiat mielecki | województwo podkarpackie | sí |  |
| YMI | prefix | letters | powiat mielecki | województwo podkarpackie | no | Reserva con la segunda letra de voivodato Y según el reglamento; todavía no se ha registrado ninguna asignación |
| RNI | prefix | letters | powiat niżański | województwo podkarpackie | sí |  |
| YNI | prefix | letters | powiat niżański | województwo podkarpackie | no | Reserva con la segunda letra de voivodato Y según el reglamento; todavía no se ha registrado ninguna asignación |
| RPR | prefix | letters | powiat przemyski | województwo podkarpackie | sí |  |
| YPR | prefix | letters | powiat przemyski | województwo podkarpackie | no | Reserva con la segunda letra de voivodato Y según el reglamento; todavía no se ha registrado ninguna asignación |
| RPZ | prefix | letters | powiat przeworski | województwo podkarpackie | sí |  |
| YPZ | prefix | letters | powiat przeworski | województwo podkarpackie | no | Reserva con la segunda letra de voivodato Y según el reglamento; todavía no se ha registrado ninguna asignación |
| RRS | prefix | letters | powiat ropczycko-sędziszowski | województwo podkarpackie | sí |  |
| YRS | prefix | letters | powiat ropczycko-sędziszowski | województwo podkarpackie | no | Reserva con la segunda letra de voivodato Y según el reglamento; todavía no se ha registrado ninguna asignación |
| RZE | prefix | letters | powiat rzeszowski | województwo podkarpackie | sí |  |
| YZE | prefix | letters | powiat rzeszowski | województwo podkarpackie | no | Reserva con la segunda letra de voivodato Y según el reglamento; todavía no se ha registrado ninguna asignación |
| RZZ | prefix | letters | powiat rzeszowski | województwo podkarpackie | sí | Hasta ahora solo en placas de vehículos clásicos |
| YZZ | prefix | letters | powiat rzeszowski | województwo podkarpackie | no | Reserva con la segunda letra de voivodato Y según el reglamento; todavía no se ha registrado ninguna asignación |
| RZR | prefix | letters | powiat rzeszowski | województwo podkarpackie | no | Código adicional según el reglamento; todavía no se ha registrado ninguna asignación (reserva) |
| YZR | prefix | letters | powiat rzeszowski | województwo podkarpackie | no | Reserva con la segunda letra de voivodato Y según el reglamento; todavía no se ha registrado ninguna asignación |
| RSA | prefix | letters | powiat sanocki | województwo podkarpackie | sí |  |
| YSA | prefix | letters | powiat sanocki | województwo podkarpackie | no | Reserva con la segunda letra de voivodato Y según el reglamento; todavía no se ha registrado ninguna asignación |
| RST | prefix | letters | powiat stalowowolski | województwo podkarpackie | sí |  |
| YST | prefix | letters | powiat stalowowolski | województwo podkarpackie | no | Reserva con la segunda letra de voivodato Y según el reglamento; todavía no se ha registrado ninguna asignación |
| RSR | prefix | letters | powiat strzyżowski | województwo podkarpackie | sí |  |
| YSR | prefix | letters | powiat strzyżowski | województwo podkarpackie | no | Reserva con la segunda letra de voivodato Y según el reglamento; todavía no se ha registrado ninguna asignación |
| RTA | prefix | letters | powiat tarnobrzeski | województwo podkarpackie | sí |  |
| YTA | prefix | letters | powiat tarnobrzeski | województwo podkarpackie | no | Reserva con la segunda letra de voivodato Y según el reglamento; todavía no se ha registrado ninguna asignación |
| BI | prefix | letters | Białystok | województwo podlaskie | sí |  |
| BL | prefix | letters | Łomża | województwo podlaskie | sí |  |
| BS | prefix | letters | Suwałki | województwo podlaskie | sí |  |
| BAU | prefix | letters | powiat augustowski | województwo podlaskie | sí |  |
| BIA | prefix | letters | powiat białostocki | województwo podlaskie | sí |  |
| BIB | prefix | letters | powiat białostocki | województwo podlaskie | sí | Hasta ahora solo en placas de vehículos clásicos |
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
| XD | prefix | letters | Gdańsk | województwo pomorskie | no | Reserva con la segunda letra de voivodato X según el reglamento; todavía no se ha registrado ninguna asignación |
| GA | prefix | letters | Gdynia | województwo pomorskie | sí |  |
| XA | prefix | letters | Gdynia | województwo pomorskie | no | Reserva con la segunda letra de voivodato X según el reglamento; todavía no se ha registrado ninguna asignación |
| GS | prefix | letters | Słupsk | województwo pomorskie | sí |  |
| XS | prefix | letters | Słupsk | województwo pomorskie | no | Reserva con la segunda letra de voivodato X según el reglamento; todavía no se ha registrado ninguna asignación |
| GSP | prefix | letters | Sopot | województwo pomorskie | sí | Ciudad con estatus de powiat que usa un código de tres letras |
| XSP | prefix | letters | Sopot | województwo pomorskie | no | Reserva con la segunda letra de voivodato X según el reglamento; todavía no se ha registrado ninguna asignación |
| GBY | prefix | letters | powiat bytowski | województwo pomorskie | sí |  |
| XBY | prefix | letters | powiat bytowski | województwo pomorskie | no | Reserva con la segunda letra de voivodato X según el reglamento; todavía no se ha registrado ninguna asignación |
| GCH | prefix | letters | powiat chojnicki | województwo pomorskie | sí |  |
| XCH | prefix | letters | powiat chojnicki | województwo pomorskie | no | Reserva con la segunda letra de voivodato X según el reglamento; todavía no se ha registrado ninguna asignación |
| GCZ | prefix | letters | powiat człuchowski | województwo pomorskie | sí |  |
| XCZ | prefix | letters | powiat człuchowski | województwo pomorskie | no | Reserva con la segunda letra de voivodato X según el reglamento; todavía no se ha registrado ninguna asignación |
| GDA | prefix | letters | powiat gdański | województwo pomorskie | sí |  |
| XDA | prefix | letters | powiat gdański | województwo pomorskie | sí | Hasta ahora solo en placas de vehículos clásicos |
| GKA | prefix | letters | powiat kartuski | województwo pomorskie | sí |  |
| XKA | prefix | letters | powiat kartuski | województwo pomorskie | no | Reserva con la segunda letra de voivodato X según el reglamento; todavía no se ha registrado ninguna asignación |
| GKY | prefix | letters | powiat kartuski | województwo pomorskie | sí | Hasta ahora solo en placas de vehículos clásicos |
| XKY | prefix | letters | powiat kartuski | województwo pomorskie | no | Reserva con la segunda letra de voivodato X según el reglamento; todavía no se ha registrado ninguna asignación |
| GKZ | prefix | letters | powiat kartuski | województwo pomorskie | sí | Hasta ahora solo en placas de vehículos clásicos |
| XKZ | prefix | letters | powiat kartuski | województwo pomorskie | no | Reserva con la segunda letra de voivodato X según el reglamento; todavía no se ha registrado ninguna asignación |
| GKS | prefix | letters | powiat kościerski | województwo pomorskie | sí |  |
| XKS | prefix | letters | powiat kościerski | województwo pomorskie | no | Reserva con la segunda letra de voivodato X según el reglamento; todavía no se ha registrado ninguna asignación |
| GKW | prefix | letters | powiat kwidzyński | województwo pomorskie | sí |  |
| XKW | prefix | letters | powiat kwidzyński | województwo pomorskie | no | Reserva con la segunda letra de voivodato X según el reglamento; todavía no se ha registrado ninguna asignación |
| GLE | prefix | letters | powiat lęborski | województwo pomorskie | sí |  |
| XLE | prefix | letters | powiat lęborski | województwo pomorskie | no | Reserva con la segunda letra de voivodato X según el reglamento; todavía no se ha registrado ninguna asignación |
| GMB | prefix | letters | powiat malborski | województwo pomorskie | sí |  |
| XMB | prefix | letters | powiat malborski | województwo pomorskie | no | Reserva con la segunda letra de voivodato X según el reglamento; todavía no se ha registrado ninguna asignación |
| GND | prefix | letters | powiat nowodworski | województwo pomorskie | sí |  |
| XND | prefix | letters | powiat nowodworski | województwo pomorskie | no | Reserva con la segunda letra de voivodato X según el reglamento; todavía no se ha registrado ninguna asignación |
| GPU | prefix | letters | powiat pucki | województwo pomorskie | sí |  |
| XPU | prefix | letters | powiat pucki | województwo pomorskie | no | Reserva con la segunda letra de voivodato X según el reglamento; todavía no se ha registrado ninguna asignación |
| GSL | prefix | letters | powiat słupski | województwo pomorskie | sí |  |
| XSL | prefix | letters | powiat słupski | województwo pomorskie | no | Reserva con la segunda letra de voivodato X según el reglamento; todavía no se ha registrado ninguna asignación |
| GST | prefix | letters | powiat starogardzki | województwo pomorskie | sí |  |
| XST | prefix | letters | powiat starogardzki | województwo pomorskie | sí | Hasta ahora solo en placas de vehículos clásicos |
| GSZ | prefix | letters | powiat sztumski | województwo pomorskie | sí |  |
| XSZ | prefix | letters | powiat sztumski | województwo pomorskie | no | Reserva con la segunda letra de voivodato X según el reglamento; todavía no se ha registrado ninguna asignación |
| GTC | prefix | letters | powiat tczewski | województwo pomorskie | sí |  |
| XTC | prefix | letters | powiat tczewski | województwo pomorskie | no | Reserva con la segunda letra de voivodato X según el reglamento; todavía no se ha registrado ninguna asignación |
| GWE | prefix | letters | powiat wejherowski | województwo pomorskie | sí |  |
| XWE | prefix | letters | powiat wejherowski | województwo pomorskie | sí | Hasta ahora solo en placas de vehículos clásicos |
| GWO | prefix | letters | powiat wejherowski | województwo pomorskie | sí | Hasta ahora solo en placas de vehículos clásicos |
| XWO | prefix | letters | powiat wejherowski | województwo pomorskie | no | Reserva con la segunda letra de voivodato X según el reglamento; todavía no se ha registrado ninguna asignación |
| SB | prefix | letters | Bielsko-Biała | województwo śląskie | sí |  |
| IB | prefix | letters | Bielsko-Biała | województwo śląskie | no | Reserva con la segunda letra de voivodato I según el reglamento; todavía no se ha registrado ninguna asignación |
| SY | prefix | letters | Bytom | województwo śląskie | sí |  |
| IY | prefix | letters | Bytom | województwo śląskie | no | Reserva con la segunda letra de voivodato I según el reglamento; todavía no se ha registrado ninguna asignación |
| SH | prefix | letters | Chorzów | województwo śląskie | sí |  |
| IH | prefix | letters | Chorzów | województwo śląskie | no | Reserva con la segunda letra de voivodato I según el reglamento; todavía no se ha registrado ninguna asignación |
| SC | prefix | letters | Częstochowa | województwo śląskie | sí |  |
| IC | prefix | letters | Częstochowa | województwo śląskie | no | Reserva con la segunda letra de voivodato I según el reglamento; todavía no se ha registrado ninguna asignación |
| SD | prefix | letters | Dąbrowa Górnicza | województwo śląskie | sí |  |
| ID | prefix | letters | Dąbrowa Górnicza | województwo śląskie | no | Reserva con la segunda letra de voivodato I según el reglamento; todavía no se ha registrado ninguna asignación |
| SG | prefix | letters | Gliwice | województwo śląskie | sí |  |
| IG | prefix | letters | Gliwice | województwo śląskie | no | Reserva con la segunda letra de voivodato I según el reglamento; todavía no se ha registrado ninguna asignación |
| SJZ | prefix | letters | Jastrzębie-Zdrój | województwo śląskie | sí | Ciudad con estatus de powiat que usa un código de tres letras |
| IJZ | prefix | letters | Jastrzębie-Zdrój | województwo śląskie | no | Reserva con la segunda letra de voivodato I según el reglamento; todavía no se ha registrado ninguna asignación |
| SJ | prefix | letters | Jaworzno | województwo śląskie | sí |  |
| IJ | prefix | letters | Jaworzno | województwo śląskie | no | Reserva con la segunda letra de voivodato I según el reglamento; todavía no se ha registrado ninguna asignación |
| SK | prefix | letters | Katowice | województwo śląskie | sí |  |
| IK | prefix | letters | Katowice | województwo śląskie | no | Reserva con la segunda letra de voivodato I según el reglamento; todavía no se ha registrado ninguna asignación |
| SM | prefix | letters | Mysłowice | województwo śląskie | sí |  |
| IM | prefix | letters | Mysłowice | województwo śląskie | no | Reserva con la segunda letra de voivodato I según el reglamento; todavía no se ha registrado ninguna asignación |
| SPI | prefix | letters | Piekary Śląskie | województwo śląskie | sí | Ciudad con estatus de powiat que usa un código de tres letras |
| IPI | prefix | letters | Piekary Śląskie | województwo śląskie | no | Reserva con la segunda letra de voivodato I según el reglamento; todavía no se ha registrado ninguna asignación |
| SRS | prefix | letters | Ruda Śląska | województwo śląskie | sí | Tras la introducción de SL, solo para remolques, ciclomotores y vehículos clásicos |
| IRS | prefix | letters | Ruda Śląska | województwo śląskie | no | Reserva con la segunda letra de voivodato I según el reglamento; todavía no se ha registrado ninguna asignación |
| SL | prefix | letters | Ruda Śląska | województwo śląskie | sí | Desde 2001 para turismos, motocicletas y tractores |
| IL | prefix | letters | Ruda Śląska | województwo śląskie | no | Reserva con la segunda letra de voivodato I según el reglamento; todavía no se ha registrado ninguna asignación |
| SR | prefix | letters | Rybnik | województwo śląskie | sí |  |
| IR | prefix | letters | Rybnik | województwo śląskie | no | Reserva con la segunda letra de voivodato I según el reglamento; todavía no se ha registrado ninguna asignación |
| SI | prefix | letters | Siemianowice Śląskie | województwo śląskie | sí |  |
| II | prefix | letters | Siemianowice Śląskie | województwo śląskie | no | Reserva con la segunda letra de voivodato I según el reglamento; todavía no se ha registrado ninguna asignación |
| SO | prefix | letters | Sosnowiec | województwo śląskie | sí |  |
| IO | prefix | letters | Sosnowiec | województwo śląskie | no | Reserva con la segunda letra de voivodato I según el reglamento; todavía no se ha registrado ninguna asignación |
| SW | prefix | letters | Świętochłowice | województwo śląskie | sí |  |
| IW | prefix | letters | Świętochłowice | województwo śląskie | no | Reserva con la segunda letra de voivodato I según el reglamento; todavía no se ha registrado ninguna asignación |
| ST | prefix | letters | Tychy | województwo śląskie | sí |  |
| IT | prefix | letters | Tychy | województwo śląskie | no | Reserva con la segunda letra de voivodato I según el reglamento; todavía no se ha registrado ninguna asignación |
| SZ | prefix | letters | Zabrze | województwo śląskie | sí |  |
| IZ | prefix | letters | Zabrze | województwo śląskie | no | Reserva con la segunda letra de voivodato I según el reglamento; todavía no se ha registrado ninguna asignación |
| SZO | prefix | letters | Żory | województwo śląskie | sí | Ciudad con estatus de powiat que usa un código de tres letras |
| IZO | prefix | letters | Żory | województwo śląskie | no | Reserva con la segunda letra de voivodato I según el reglamento; todavía no se ha registrado ninguna asignación |
| SBE | prefix | letters | powiat będziński | województwo śląskie | sí |  |
| IBE | prefix | letters | powiat będziński | województwo śląskie | no | Reserva con la segunda letra de voivodato I según el reglamento; todavía no se ha registrado ninguna asignación |
| SE | prefix | letters | powiat będziński | województwo śląskie | sí | Hasta ahora solo en placas de vehículos clásicos |
| IE | prefix | letters | powiat będziński | województwo śląskie | no | Reserva con la segunda letra de voivodato I según el reglamento; todavía no se ha registrado ninguna asignación |
| SBN | prefix | letters | powiat będziński | województwo śląskie | no | Código adicional según el reglamento; todavía no se ha registrado ninguna asignación (reserva) |
| IBN | prefix | letters | powiat będziński | województwo śląskie | no | Reserva con la segunda letra de voivodato I según el reglamento; todavía no se ha registrado ninguna asignación |
| SBI | prefix | letters | powiat bielski | województwo śląskie | sí |  |
| IBI | prefix | letters | powiat bielski | województwo śląskie | sí | Hasta ahora solo en placas de vehículos clásicos |
| SCI | prefix | letters | powiat cieszyński | województwo śląskie | sí |  |
| ICI | prefix | letters | powiat cieszyński | województwo śląskie | sí | Hasta ahora solo en placas de vehículos clásicos |
| SCN | prefix | letters | powiat cieszyński | województwo śląskie | sí | Hasta ahora solo en placas de vehículos clásicos |
| ICN | prefix | letters | powiat cieszyński | województwo śląskie | no | Reserva con la segunda letra de voivodato I según el reglamento; todavía no se ha registrado ninguna asignación |
| SCZ | prefix | letters | powiat częstochowski | województwo śląskie | sí |  |
| ICZ | prefix | letters | powiat częstochowski | województwo śląskie | sí | Dado de alta en wptr.pl; todavía no se ha registrado ninguna placa expedida |
| SGL | prefix | letters | powiat gliwicki | województwo śląskie | sí |  |
| IGL | prefix | letters | powiat gliwicki | województwo śląskie | sí | Desde julio de 2025 en placas de motocicleta |
| SKL | prefix | letters | powiat kłobucki | województwo śląskie | sí |  |
| IKL | prefix | letters | powiat kłobucki | województwo śląskie | no | Reserva con la segunda letra de voivodato I según el reglamento; todavía no se ha registrado ninguna asignación |
| SLU | prefix | letters | powiat lubliniecki | województwo śląskie | sí |  |
| ILU | prefix | letters | powiat lubliniecki | województwo śląskie | no | Reserva con la segunda letra de voivodato I según el reglamento; todavía no se ha registrado ninguna asignación |
| SMI | prefix | letters | powiat mikołowski | województwo śląskie | sí |  |
| IMI | prefix | letters | powiat mikołowski | województwo śląskie | no | Reserva con la segunda letra de voivodato I según el reglamento; todavía no se ha registrado ninguna asignación |
| SMY | prefix | letters | powiat myszkowski | województwo śląskie | sí |  |
| IMY | prefix | letters | powiat myszkowski | województwo śląskie | no | Reserva con la segunda letra de voivodato I según el reglamento; todavía no se ha registrado ninguna asignación |
| SPS | prefix | letters | powiat pszczyński | województwo śląskie | sí |  |
| IPS | prefix | letters | powiat pszczyński | województwo śląskie | sí | Hasta ahora solo en placas de vehículos clásicos |
| SRC | prefix | letters | powiat raciborski | województwo śląskie | sí |  |
| IRC | prefix | letters | powiat raciborski | województwo śląskie | sí | Solo para motocicletas históricas |
| SRB | prefix | letters | powiat rybnicki | województwo śląskie | sí |  |
| IRB | prefix | letters | powiat rybnicki | województwo śląskie | no | Reserva con la segunda letra de voivodato I según el reglamento; todavía no se ha registrado ninguna asignación |
| STA | prefix | letters | powiat tarnogórski | województwo śląskie | sí |  |
| ITA | prefix | letters | powiat tarnogórski | województwo śląskie | sí | Hasta ahora solo en placas de vehículos clásicos |
| STR | prefix | letters | powiat tarnogórski | województwo śląskie | no | Código adicional según el reglamento; todavía no se ha registrado ninguna asignación (reserva) |
| ITR | prefix | letters | powiat tarnogórski | województwo śląskie | no | Reserva con la segunda letra de voivodato I según el reglamento; todavía no se ha registrado ninguna asignación |
| STN | prefix | letters | powiat tarnogórski | województwo śląskie | no | Código adicional según el reglamento; todavía no se ha registrado ninguna asignación (reserva) |
| ITN | prefix | letters | powiat tarnogórski | województwo śląskie | no | Reserva con la segunda letra de voivodato I según el reglamento; todavía no se ha registrado ninguna asignación |
| SBL | prefix | letters | powiat bieruńsko-lędziński | województwo śląskie | sí |  |
| IBL | prefix | letters | powiat bieruńsko-lędziński | województwo śląskie | no | Reserva con la segunda letra de voivodato I según el reglamento; todavía no se ha registrado ninguna asignación |
| SWD | prefix | letters | powiat wodzisławski | województwo śląskie | sí |  |
| IWD | prefix | letters | powiat wodzisławski | województwo śląskie | no | Reserva con la segunda letra de voivodato I según el reglamento; todavía no se ha registrado ninguna asignación |
| SWZ | prefix | letters | powiat wodzisławski | województwo śląskie | no | Código adicional según el reglamento; todavía no se ha registrado ninguna asignación (reserva) |
| IWZ | prefix | letters | powiat wodzisławski | województwo śląskie | no | Reserva con la segunda letra de voivodato I según el reglamento; todavía no se ha registrado ninguna asignación |
| SZA | prefix | letters | powiat zawierciański | województwo śląskie | sí |  |
| IZA | prefix | letters | powiat zawierciański | województwo śląskie | no | Reserva con la segunda letra de voivodato I según el reglamento; todavía no se ha registrado ninguna asignación |
| SZY | prefix | letters | powiat żywiecki | województwo śląskie | sí |  |
| IZY | prefix | letters | powiat żywiecki | województwo śląskie | no | Reserva con la segunda letra de voivodato I según el reglamento; todavía no se ha registrado ninguna asignación |
| TK | prefix | letters | Kielce | województwo świętokrzyskie | sí |  |
| TBU | prefix | letters | powiat buski | województwo świętokrzyskie | sí |  |
| TJE | prefix | letters | powiat jędrzejowski | województwo świętokrzyskie | sí |  |
| TKA | prefix | letters | powiat kazimierski | województwo świętokrzyskie | sí |  |
| TKI | prefix | letters | powiat kielecki | województwo świętokrzyskie | sí |  |
| TKC | prefix | letters | powiat kielecki | województwo świętokrzyskie | sí | Hasta ahora solo en placas de vehículos clásicos |
| TKM | prefix | letters | powiat kielecki | województwo świętokrzyskie | no | Código adicional según el reglamento; todavía no se ha registrado ninguna asignación (reserva) |
| TKP | prefix | letters | powiat kielecki | województwo świętokrzyskie | no | Código adicional según el reglamento; todavía no se ha registrado ninguna asignación (reserva) |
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
| NOZ | prefix | letters | powiat olsztyński | województwo warmińsko-mazurskie | sí | Hasta ahora solo en placas de vehículos clásicos |
| NOP | prefix | letters | powiat olsztyński | województwo warmińsko-mazurskie | no | Código adicional según el reglamento; todavía no se ha registrado ninguna asignación (reserva) |
| NOS | prefix | letters | powiat ostródzki | województwo warmińsko-mazurskie | sí |  |
| NOT | prefix | letters | powiat ostródzki | województwo warmińsko-mazurskie | sí | Solo para ciclomotores históricos |
| NOX | prefix | letters | powiat ostródzki | województwo warmińsko-mazurskie | no | Código adicional según el reglamento; todavía no se ha registrado ninguna asignación (reserva) |
| NPI | prefix | letters | powiat piski | województwo warmińsko-mazurskie | sí |  |
| NSZ | prefix | letters | powiat szczycieński | województwo warmińsko-mazurskie | sí |  |
| NWE | prefix | letters | powiat węgorzewski | województwo warmińsko-mazurskie | sí |  |
| PK | prefix | letters | Kalisz | województwo wielkopolskie | sí |  |
| MK | prefix | letters | Kalisz | województwo wielkopolskie | no | Reserva con la segunda letra de voivodato M según el reglamento; todavía no se ha registrado ninguna asignación |
| PA | prefix | letters | Kalisz | województwo wielkopolskie | no | Código adicional según el reglamento; todavía no se ha registrado ninguna asignación (reserva) |
| MA | prefix | letters | Kalisz | województwo wielkopolskie | no | Reserva con la segunda letra de voivodato M según el reglamento; todavía no se ha registrado ninguna asignación |
| PKO | prefix | letters | Konin | województwo wielkopolskie | sí | Código más antiguo de Konin, junto con PN |
| MKO | prefix | letters | Konin | województwo wielkopolskie | no | Reserva con la segunda letra de voivodato M según el reglamento; todavía no se ha registrado ninguna asignación |
| PN | prefix | letters | Konin | województwo wielkopolskie | sí |  |
| MN | prefix | letters | Konin | województwo wielkopolskie | no | Reserva con la segunda letra de voivodato M según el reglamento; todavía no se ha registrado ninguna asignación |
| PL | prefix | letters | Leszno | województwo wielkopolskie | sí |  |
| ML | prefix | letters | Leszno | województwo wielkopolskie | no | Reserva con la segunda letra de voivodato M según el reglamento; todavía no se ha registrado ninguna asignación |
| PO | prefix | letters | Poznań | województwo wielkopolskie | sí |  |
| MO | prefix | letters | Poznań | województwo wielkopolskie | no | Reserva con la segunda letra de voivodato M según el reglamento; todavía no se ha registrado ninguna asignación |
| PY | prefix | letters | Poznań | województwo wielkopolskie | sí | Disponible para todos los tipos de vehículos desde marzo de 2022 |
| MY | prefix | letters | Poznań | województwo wielkopolskie | no | Reserva con la segunda letra de voivodato M según el reglamento; todavía no se ha registrado ninguna asignación |
| PX | prefix | letters | Poznań | województwo wielkopolskie | no | Código adicional según el reglamento; todavía no se ha registrado ninguna asignación (reserva) |
| MX | prefix | letters | Poznań | województwo wielkopolskie | no | Reserva con la segunda letra de voivodato M según el reglamento; todavía no se ha registrado ninguna asignación |
| PCH | prefix | letters | powiat chodzieski | województwo wielkopolskie | sí |  |
| MCH | prefix | letters | powiat chodzieski | województwo wielkopolskie | no | Reserva con la segunda letra de voivodato M según el reglamento; todavía no se ha registrado ninguna asignación |
| PCT | prefix | letters | powiat czarnkowsko-trzcianecki | województwo wielkopolskie | sí |  |
| MCT | prefix | letters | powiat czarnkowsko-trzcianecki | województwo wielkopolskie | no | Reserva con la segunda letra de voivodato M según el reglamento; todavía no se ha registrado ninguna asignación |
| PGN | prefix | letters | powiat gnieźnieński | województwo wielkopolskie | sí |  |
| MGN | prefix | letters | powiat gnieźnieński | województwo wielkopolskie | sí | Dado de alta en wptr.pl; todavía no se ha registrado ninguna placa expedida |
| PGS | prefix | letters | powiat gostyński | województwo wielkopolskie | sí |  |
| MGS | prefix | letters | powiat gostyński | województwo wielkopolskie | no | Reserva con la segunda letra de voivodato M según el reglamento; todavía no se ha registrado ninguna asignación |
| PGO | prefix | letters | powiat grodziski | województwo wielkopolskie | sí |  |
| MGO | prefix | letters | powiat grodziski | województwo wielkopolskie | no | Reserva con la segunda letra de voivodato M según el reglamento; todavía no se ha registrado ninguna asignación |
| PJA | prefix | letters | powiat jarociński | województwo wielkopolskie | sí |  |
| MJA | prefix | letters | powiat jarociński | województwo wielkopolskie | no | Reserva con la segunda letra de voivodato M según el reglamento; todavía no se ha registrado ninguna asignación |
| PKA | prefix | letters | powiat kaliski | województwo wielkopolskie | sí |  |
| MKA | prefix | letters | powiat kaliski | województwo wielkopolskie | sí | Dado de alta en wptr.pl; todavía no se ha registrado ninguna placa expedida |
| PKE | prefix | letters | powiat kępiński | województwo wielkopolskie | sí |  |
| MKE | prefix | letters | powiat kępiński | województwo wielkopolskie | no | Reserva con la segunda letra de voivodato M según el reglamento; todavía no se ha registrado ninguna asignación |
| PKL | prefix | letters | powiat kolski | województwo wielkopolskie | sí |  |
| MKL | prefix | letters | powiat kolski | województwo wielkopolskie | no | Reserva con la segunda letra de voivodato M según el reglamento; todavía no se ha registrado ninguna asignación |
| PKN | prefix | letters | powiat koniński | województwo wielkopolskie | sí |  |
| MKN | prefix | letters | powiat koniński | województwo wielkopolskie | no | Reserva con la segunda letra de voivodato M según el reglamento; todavía no se ha registrado ninguna asignación |
| PKS | prefix | letters | powiat kościański | województwo wielkopolskie | sí |  |
| MKS | prefix | letters | powiat kościański | województwo wielkopolskie | no | Reserva con la segunda letra de voivodato M según el reglamento; todavía no se ha registrado ninguna asignación |
| PKR | prefix | letters | powiat krotoszyński | województwo wielkopolskie | sí |  |
| MKR | prefix | letters | powiat krotoszyński | województwo wielkopolskie | no | Reserva con la segunda letra de voivodato M según el reglamento; todavía no se ha registrado ninguna asignación |
| PLE | prefix | letters | powiat leszczyński | województwo wielkopolskie | sí |  |
| MLE | prefix | letters | powiat leszczyński | województwo wielkopolskie | no | Reserva con la segunda letra de voivodato M según el reglamento; todavía no se ha registrado ninguna asignación |
| PMI | prefix | letters | powiat międzychodzki | województwo wielkopolskie | sí |  |
| MMI | prefix | letters | powiat międzychodzki | województwo wielkopolskie | no | Reserva con la segunda letra de voivodato M según el reglamento; todavía no se ha registrado ninguna asignación |
| PNT | prefix | letters | powiat nowotomyski | województwo wielkopolskie | sí |  |
| MNT | prefix | letters | powiat nowotomyski | województwo wielkopolskie | no | Reserva con la segunda letra de voivodato M según el reglamento; todavía no se ha registrado ninguna asignación |
| POB | prefix | letters | powiat obornicki | województwo wielkopolskie | sí |  |
| MOB | prefix | letters | powiat obornicki | województwo wielkopolskie | no | Reserva con la segunda letra de voivodato M según el reglamento; todavía no se ha registrado ninguna asignación |
| POS | prefix | letters | powiat ostrowski | województwo wielkopolskie | sí |  |
| MOS | prefix | letters | powiat ostrowski | województwo wielkopolskie | sí | Dado de alta en wptr.pl; todavía no se ha registrado ninguna placa expedida |
| POT | prefix | letters | powiat ostrzeszowski | województwo wielkopolskie | sí |  |
| MOT | prefix | letters | powiat ostrzeszowski | województwo wielkopolskie | no | Reserva con la segunda letra de voivodato M según el reglamento; todavía no se ha registrado ninguna asignación |
| PP | prefix | letters | powiat pilski | województwo wielkopolskie | sí |  |
| MP | prefix | letters | powiat pilski | województwo wielkopolskie | no | Reserva con la segunda letra de voivodato M según el reglamento; todavía no se ha registrado ninguna asignación |
| PPL | prefix | letters | powiat pleszewski | województwo wielkopolskie | sí |  |
| MPL | prefix | letters | powiat pleszewski | województwo wielkopolskie | no | Reserva con la segunda letra de voivodato M según el reglamento; todavía no se ha registrado ninguna asignación |
| POZ | prefix | letters | powiat poznański | województwo wielkopolskie | sí | Junto con PZ; ahora solo para ciclomotores y vehículos clásicos |
| MOZ | prefix | letters | powiat poznański | województwo wielkopolskie | no | Reserva con la segunda letra de voivodato M según el reglamento; todavía no se ha registrado ninguna asignación |
| PZ | prefix | letters | powiat poznański | województwo wielkopolskie | sí |  |
| MZ | prefix | letters | powiat poznański | województwo wielkopolskie | no | Reserva con la segunda letra de voivodato M según el reglamento; todavía no se ha registrado ninguna asignación |
| PRA | prefix | letters | powiat rawicki | województwo wielkopolskie | sí |  |
| MRA | prefix | letters | powiat rawicki | województwo wielkopolskie | no | Reserva con la segunda letra de voivodato M según el reglamento; todavía no se ha registrado ninguna asignación |
| PSL | prefix | letters | powiat słupecki | województwo wielkopolskie | sí |  |
| MSL | prefix | letters | powiat słupecki | województwo wielkopolskie | no | Reserva con la segunda letra de voivodato M según el reglamento; todavía no se ha registrado ninguna asignación |
| PSZ | prefix | letters | powiat szamotulski | województwo wielkopolskie | sí |  |
| MSZ | prefix | letters | powiat szamotulski | województwo wielkopolskie | no | Reserva con la segunda letra de voivodato M según el reglamento; todavía no se ha registrado ninguna asignación |
| PSR | prefix | letters | powiat średzki | województwo wielkopolskie | sí |  |
| MSR | prefix | letters | powiat średzki | województwo wielkopolskie | no | Reserva con la segunda letra de voivodato M según el reglamento; todavía no se ha registrado ninguna asignación |
| PSE | prefix | letters | powiat śremski | województwo wielkopolskie | sí |  |
| MSE | prefix | letters | powiat śremski | województwo wielkopolskie | no | Reserva con la segunda letra de voivodato M según el reglamento; todavía no se ha registrado ninguna asignación |
| PTU | prefix | letters | powiat turecki | województwo wielkopolskie | sí |  |
| MTU | prefix | letters | powiat turecki | województwo wielkopolskie | sí | Desde 2023 para motocicletas y ciclomotores |
| PWA | prefix | letters | powiat wągrowiecki | województwo wielkopolskie | sí |  |
| MWA | prefix | letters | powiat wągrowiecki | województwo wielkopolskie | no | Reserva con la segunda letra de voivodato M según el reglamento; todavía no se ha registrado ninguna asignación |
| PWL | prefix | letters | powiat wolsztyński | województwo wielkopolskie | sí |  |
| MWL | prefix | letters | powiat wolsztyński | województwo wielkopolskie | no | Reserva con la segunda letra de voivodato M según el reglamento; todavía no se ha registrado ninguna asignación |
| PWR | prefix | letters | powiat wrzesiński | województwo wielkopolskie | sí |  |
| MWR | prefix | letters | powiat wrzesiński | województwo wielkopolskie | no | Reserva con la segunda letra de voivodato M según el reglamento; todavía no se ha registrado ninguna asignación |
| PZL | prefix | letters | powiat złotowski | województwo wielkopolskie | sí |  |
| MZL | prefix | letters | powiat złotowski | województwo wielkopolskie | no | Reserva con la segunda letra de voivodato M según el reglamento; todavía no se ha registrado ninguna asignación |
| ZK | prefix | letters | Koszalin | województwo zachodniopomorskie | sí |  |
| ZS | prefix | letters | Szczecin | województwo zachodniopomorskie | sí |  |
| ZZ | prefix | letters | Szczecin | województwo zachodniopomorskie | no | Código adicional según el reglamento; todavía no se ha registrado ninguna asignación (reserva) |
| ZSW | prefix | letters | Świnoujście | województwo zachodniopomorskie | sí | Ciudad con estatus de powiat que usa un código de tres letras |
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
| STY | prefix | letters | powiat tyski | województwo śląskie | no | Histórico, hasta 2001; sucesor: powiat bieruńsko-lędziński (SBL) |
| NOG | prefix | letters | powiat olecko-gołdapski | województwo warmińsko-mazurskie | no | Histórico, 1999–2001; powiat dividido en olecki (NOE) y gołdapski (NGO) |
| DB | prefix | letters | powiat wałbrzyski | województwo dolnośląskie | no | Histórico, 2003–2012, cuando Wałbrzych pertenecía al powiat; hoy DB corresponde a la ciudad de Wałbrzych |
| BP | prefix | letters | województwo bialskopodlaskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| BA | prefix | letters | województwo bialskopodlaskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| BK | prefix | letters | województwo białostockie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| BT | prefix | letters | województwo białostockie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| BI | prefix | letters | województwo białostockie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| BB | prefix | letters | województwo bielskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| BL | prefix | letters | województwo bielskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| BO | prefix | letters | województwo bielskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| BY | prefix | letters | województwo bydgoskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| BG | prefix | letters | województwo bydgoskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| BD | prefix | letters | województwo bydgoskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| BC | prefix | letters | województwo bydgoskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| CH | prefix | letters | województwo chełmskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| CM | prefix | letters | województwo chełmskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| CU | prefix | letters | województwo chełmskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| CI | prefix | letters | województwo ciechanowskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| CN | prefix | letters | województwo ciechanowskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| CA | prefix | letters | województwo ciechanowskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| CZ | prefix | letters | województwo częstochowskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| CE | prefix | letters | województwo częstochowskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| EL | prefix | letters | województwo elbląskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| EG | prefix | letters | województwo elbląskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| GD | prefix | letters | województwo gdańskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| GK | prefix | letters | województwo gdańskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| GA | prefix | letters | województwo gdańskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| GN | prefix | letters | województwo gdańskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| GO | prefix | letters | województwo gorzowskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| GW | prefix | letters | województwo gorzowskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| JG | prefix | letters | województwo jeleniogórskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| JE | prefix | letters | województwo jeleniogórskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| JA | prefix | letters | województwo jeleniogórskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| KL | prefix | letters | województwo kaliskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| KZ | prefix | letters | województwo kaliskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| KP | prefix | letters | województwo kaliskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| KA | prefix | letters | województwo katowickie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| KT | prefix | letters | województwo katowickie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| KB | prefix | letters | województwo katowickie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| KC | prefix | letters | województwo katowickie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| KD | prefix | letters | województwo katowickie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| KX | prefix | letters | województwo katowickie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| KI | prefix | letters | województwo kieleckie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| KE | prefix | letters | województwo kieleckie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| KJ | prefix | letters | województwo kieleckie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| KN | prefix | letters | województwo konińskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| KM | prefix | letters | województwo konińskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| KO | prefix | letters | województwo koszalińskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| KG | prefix | letters | województwo koszalińskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| KR | prefix | letters | województwo krakowskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| KK | prefix | letters | województwo krakowskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| KW | prefix | letters | województwo krakowskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| KV | prefix | letters | województwo krakowskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| KS | prefix | letters | województwo krośnieńskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| KU | prefix | letters | województwo krośnieńskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| KH | prefix | letters | województwo krośnieńskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| LG | prefix | letters | województwo legnickie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| LC | prefix | letters | województwo legnickie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| LI | prefix | letters | województwo legnickie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| LE | prefix | letters | województwo leszczyńskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| LS | prefix | letters | województwo leszczyńskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| LN | prefix | letters | województwo leszczyńskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| LU | prefix | letters | województwo lubelskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| LL | prefix | letters | województwo lubelskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| LB | prefix | letters | województwo lubelskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| LO | prefix | letters | województwo łomżyńskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| LM | prefix | letters | województwo łomżyńskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| LA | prefix | letters | województwo łomżyńskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| LD | prefix | letters | województwo łódzkie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| LZ | prefix | letters | województwo łódzkie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| LF | prefix | letters | województwo łódzkie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| LW | prefix | letters | województwo łódzkie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| NS | prefix | letters | województwo nowosądeckie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| NO | prefix | letters | województwo nowosądeckie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| NA | prefix | letters | województwo nowosądeckie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| OL | prefix | letters | województwo olsztyńskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| ON | prefix | letters | województwo olsztyńskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| OT | prefix | letters | województwo olsztyńskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| OP | prefix | letters | województwo opolskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| OE | prefix | letters | województwo opolskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| OD | prefix | letters | województwo opolskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| OS | prefix | letters | województwo ostrołęckie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| OK | prefix | letters | województwo ostrołęckie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| PI | prefix | letters | województwo pilskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| PA | prefix | letters | województwo pilskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| PY | prefix | letters | województwo pilskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| PT | prefix | letters | województwo piotrkowskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| PK | prefix | letters | województwo piotrkowskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| PU | prefix | letters | województwo piotrkowskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| PL | prefix | letters | województwo płockie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| PC | prefix | letters | województwo płockie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| PB | prefix | letters | województwo płockie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| PO | prefix | letters | województwo poznańskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| PN | prefix | letters | województwo poznańskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| PZ | prefix | letters | województwo poznańskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| PW | prefix | letters | województwo poznańskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| PR | prefix | letters | województwo przemyskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| PM | prefix | letters | województwo przemyskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| RA | prefix | letters | województwo radomskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| RO | prefix | letters | województwo radomskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| RD | prefix | letters | województwo radomskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| RZ | prefix | letters | województwo rzeszowskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| RE | prefix | letters | województwo rzeszowskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| RW | prefix | letters | województwo rzeszowskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| SE | prefix | letters | województwo siedleckie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| SD | prefix | letters | województwo siedleckie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| ST | prefix | letters | województwo siedleckie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| SI | prefix | letters | województwo sieradzkie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| SA | prefix | letters | województwo sieradzkie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| SK | prefix | letters | województwo skierniewickie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| SN | prefix | letters | województwo skierniewickie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| SL | prefix | letters | województwo słupskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| SP | prefix | letters | województwo słupskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| SG | prefix | letters | województwo słupskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| SU | prefix | letters | województwo suwalskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| SW | prefix | letters | województwo suwalskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| SZ | prefix | letters | województwo szczecińskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| SC | prefix | letters | województwo szczecińskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| SM | prefix | letters | województwo szczecińskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| TG | prefix | letters | województwo tarnobrzeskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| TB | prefix | letters | województwo tarnobrzeskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| TA | prefix | letters | województwo tarnowskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| TN | prefix | letters | województwo tarnowskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| TO | prefix | letters | województwo toruńskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| TU | prefix | letters | województwo toruńskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| TY | prefix | letters | województwo toruńskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| WB | prefix | letters | województwo wałbrzyskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| WY | prefix | letters | województwo wałbrzyskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| WH | prefix | letters | województwo wałbrzyskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| WA | prefix | letters | województwo warszawskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| WS | prefix | letters | województwo warszawskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| WI | prefix | letters | województwo warszawskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| WU | prefix | letters | województwo warszawskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| WG | prefix | letters | województwo warszawskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| WF | prefix | letters | województwo warszawskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| WX | prefix | letters | województwo warszawskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| WZ | prefix | letters | województwo warszawskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| WT | prefix | letters | województwo warszawskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| WP | prefix | letters | województwo warszawskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| WL | prefix | letters | województwo włocławskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| WK | prefix | letters | województwo włocławskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| WE | prefix | letters | województwo włocławskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| WR | prefix | letters | województwo wrocławskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| WO | prefix | letters | województwo wrocławskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| WC | prefix | letters | województwo wrocławskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| WW | prefix | letters | województwo wrocławskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| ZA | prefix | letters | województwo zamojskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| ZM | prefix | letters | województwo zamojskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| ZG | prefix | letters | województwo zielonogórskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| ZE | prefix | letters | województwo zielonogórskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
| ZN | prefix | letters | województwo zielonogórskie | Polonia | no | Histórico 1976–2000 (placa negra, todavía válida): las dos primeras de las tres letras |
