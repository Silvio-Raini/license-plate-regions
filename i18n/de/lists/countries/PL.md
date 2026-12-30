# Polen (PL)

- Kontinent: Europa
- Einträge: 1094 (703 aktiv, 391 nicht aktiv)
- Daten: [`PL.json`](../../data/countries/PL.json)
- Hinweise: [`PL.md`](../../notes/PL.md)
- Quellen: [`PL.md`](../../sources/PL.md)

## Weitere Informationen

# Polen (PL)

**Aktuell:** Die ersten zwei oder drei Zeichen bezeichnen Woiwodschaft (1. Buchstabe) und Powiat bzw. kreisfreie Stadt. Rechtsgrundlage ist Anlage 13 der Verordnung Dz.U. 2024 poz. 1709 mit den Änderungen 2025 poz. 939 und 2026 poz. 891. Verkleinerte Kennzeichen tragen nur den Woiwodschaftsbuchstaben, individuelle und befristete Kennzeichen Buchstabe plus Ziffer (0–9).

**Inhalt:** Woiwodschaftsbuchstaben, Buchstabe-Ziffer-Codes, alle Powiat-Codes (380 Powiats), STY, NOG, DB (ausgelaufen) und die Codes des Systems 1976–2000 (`Polen` als übergeordnete Region).

**Zur Regel für `is_active`:** Aktiv sind der Hauptbuchstabe mit dem ersten Code eines Powiats sowie weitere Codes, für die wptr.pl eine Ausgabe führt. Die übrigen in der Verordnung zugeteilten Codes (vor allem mit zweitem Woiwodschaftsbuchstaben) stehen als Reserve mit `false`. Das ist eine eigene Auslegung. LVB, ICZ, JNT, MGN, MKA und MOS sind aktiv, bei wptr.pl angelegt, aber noch ohne erfasste Tafel.

**Sonderfälle**
- Codes aus verschiedenen Epochen kommen doppelt vor (z. B. PL: Płock bis 2000, heute Leszno).
- Warschau hat viele W-Codes; die Stadtbezirke stehen in `notes`.
- Die englische Wikipedia nennt XD, VW, MO, YZ, IK, JR, AE für Städte. wptr.pl zeigt keine Ausgabe (offenbar Bezug zu verkleinerten Tafeln), daher als Reserve geführt.

**Lücken**
- Systeme vor 1976 (u. a. 1956–1976, seit 1983 ungültig) fehlen.
- Befristete Codes von 1976 (Buchstabe + Ziffer) fehlen.
- 1976 nie genutzte Kombinationen (BS, CO, EB, GR, KF, KY, PE, TE, TW, SB, SF, SO, ZC, OR, WM, WV) sind weggelassen.
- Dienst- und Behördenkennzeichen (H…) sind nach Vorgabe ausgeschlossen.

## Quellen

# Quellen PL (abgerufen am 30.12.2026)

- Verordnung Dz.U. 2024 poz. 1709, Anlage 13 (amtlich): https://api.sejm.gov.pl/eli/acts/DU/2024/1709/text.html
- Änderung 2025 poz. 939: https://api.sejm.gov.pl/eli/acts/DU/2025/939/text.pdf
- Änderung 2026 poz. 891: https://api.sejm.gov.pl/eli/acts/DU/2026/891/text.pdf
- Änderung 2026 poz. 1582 (Anlage 13 unverändert): https://api.sejm.gov.pl/eli/acts/DU/2026/1582/text.pdf
- https://pl.wikipedia.org/wiki/Tablice_rejestracyjne_w_Polsce
- https://pl.wikipedia.org/wiki/Historyczne_tablice_rejestracyjne_w_Polsce
- https://en.wikipedia.org/wiki/Vehicle_registration_plates_of_Poland
- Ausgabestände je Code: https://wptr.pl/index.php?dz=praktyka&pdz=numery&sekcja=zo&ps=<Buchstabe>&powiat=1
- https://tvn24.pl/tvnwarszawa/najnowsze/nowe-tablice-rejestracyjne-7172120

## Kennzeichen

| Code | Position | Art | Region | Übergeordnete Region | Aktiv | Hinweise |
| --- | --- | --- | --- | --- | --- | --- |
| D | prefix | letters | województwo dolnośląskie | Polen | ja | Woiwodschaftsbuchstabe (erster Buchstabe jedes Kennzeichens); allein auf verkleinerten Tafeln |
| D0 | prefix | alphanumeric | województwo dolnośląskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| D1 | prefix | alphanumeric | województwo dolnośląskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| D2 | prefix | alphanumeric | województwo dolnośląskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| D3 | prefix | alphanumeric | województwo dolnośląskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| D4 | prefix | alphanumeric | województwo dolnośląskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| D5 | prefix | alphanumeric | województwo dolnośląskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| D6 | prefix | alphanumeric | województwo dolnośląskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| D7 | prefix | alphanumeric | województwo dolnośląskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| D8 | prefix | alphanumeric | województwo dolnośląskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| D9 | prefix | alphanumeric | województwo dolnośląskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| V | prefix | letters | województwo dolnośląskie | Polen | ja | Zweiter Woiwodschaftsbuchstabe; u.a. auf verkleinerten Tafeln |
| V0 | prefix | alphanumeric | województwo dolnośląskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| V1 | prefix | alphanumeric | województwo dolnośląskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| V2 | prefix | alphanumeric | województwo dolnośląskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| V3 | prefix | alphanumeric | województwo dolnośląskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| V4 | prefix | alphanumeric | województwo dolnośląskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| V5 | prefix | alphanumeric | województwo dolnośląskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| V6 | prefix | alphanumeric | województwo dolnośląskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| V7 | prefix | alphanumeric | województwo dolnośląskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| V8 | prefix | alphanumeric | województwo dolnośląskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| V9 | prefix | alphanumeric | województwo dolnośląskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| C | prefix | letters | województwo kujawsko-pomorskie | Polen | ja | Woiwodschaftsbuchstabe (erster Buchstabe jedes Kennzeichens); allein auf verkleinerten Tafeln |
| C0 | prefix | alphanumeric | województwo kujawsko-pomorskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| C1 | prefix | alphanumeric | województwo kujawsko-pomorskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| C2 | prefix | alphanumeric | województwo kujawsko-pomorskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| C3 | prefix | alphanumeric | województwo kujawsko-pomorskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| C4 | prefix | alphanumeric | województwo kujawsko-pomorskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| C5 | prefix | alphanumeric | województwo kujawsko-pomorskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| C6 | prefix | alphanumeric | województwo kujawsko-pomorskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| C7 | prefix | alphanumeric | województwo kujawsko-pomorskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| C8 | prefix | alphanumeric | województwo kujawsko-pomorskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| C9 | prefix | alphanumeric | województwo kujawsko-pomorskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| L | prefix | letters | województwo lubelskie | Polen | ja | Woiwodschaftsbuchstabe (erster Buchstabe jedes Kennzeichens); allein auf verkleinerten Tafeln |
| L0 | prefix | alphanumeric | województwo lubelskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| L1 | prefix | alphanumeric | województwo lubelskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| L2 | prefix | alphanumeric | województwo lubelskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| L3 | prefix | alphanumeric | województwo lubelskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| L4 | prefix | alphanumeric | województwo lubelskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| L5 | prefix | alphanumeric | województwo lubelskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| L6 | prefix | alphanumeric | województwo lubelskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| L7 | prefix | alphanumeric | województwo lubelskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| L8 | prefix | alphanumeric | województwo lubelskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| L9 | prefix | alphanumeric | województwo lubelskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| F | prefix | letters | województwo lubuskie | Polen | ja | Woiwodschaftsbuchstabe (erster Buchstabe jedes Kennzeichens); allein auf verkleinerten Tafeln |
| F0 | prefix | alphanumeric | województwo lubuskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| F1 | prefix | alphanumeric | województwo lubuskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| F2 | prefix | alphanumeric | województwo lubuskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| F3 | prefix | alphanumeric | województwo lubuskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| F4 | prefix | alphanumeric | województwo lubuskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| F5 | prefix | alphanumeric | województwo lubuskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| F6 | prefix | alphanumeric | województwo lubuskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| F7 | prefix | alphanumeric | województwo lubuskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| F8 | prefix | alphanumeric | województwo lubuskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| F9 | prefix | alphanumeric | województwo lubuskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| E | prefix | letters | województwo łódzkie | Polen | ja | Woiwodschaftsbuchstabe (erster Buchstabe jedes Kennzeichens); allein auf verkleinerten Tafeln |
| E0 | prefix | alphanumeric | województwo łódzkie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| E1 | prefix | alphanumeric | województwo łódzkie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| E2 | prefix | alphanumeric | województwo łódzkie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| E3 | prefix | alphanumeric | województwo łódzkie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| E4 | prefix | alphanumeric | województwo łódzkie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| E5 | prefix | alphanumeric | województwo łódzkie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| E6 | prefix | alphanumeric | województwo łódzkie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| E7 | prefix | alphanumeric | województwo łódzkie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| E8 | prefix | alphanumeric | województwo łódzkie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| E9 | prefix | alphanumeric | województwo łódzkie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| K | prefix | letters | województwo małopolskie | Polen | ja | Woiwodschaftsbuchstabe (erster Buchstabe jedes Kennzeichens); allein auf verkleinerten Tafeln |
| K0 | prefix | alphanumeric | województwo małopolskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| K1 | prefix | alphanumeric | województwo małopolskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| K2 | prefix | alphanumeric | województwo małopolskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| K3 | prefix | alphanumeric | województwo małopolskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| K4 | prefix | alphanumeric | województwo małopolskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| K5 | prefix | alphanumeric | województwo małopolskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| K6 | prefix | alphanumeric | województwo małopolskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| K7 | prefix | alphanumeric | województwo małopolskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| K8 | prefix | alphanumeric | województwo małopolskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| K9 | prefix | alphanumeric | województwo małopolskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| J | prefix | letters | województwo małopolskie | Polen | ja | Zweiter Woiwodschaftsbuchstabe; u.a. auf verkleinerten Tafeln |
| J0 | prefix | alphanumeric | województwo małopolskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| J1 | prefix | alphanumeric | województwo małopolskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| J2 | prefix | alphanumeric | województwo małopolskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| J3 | prefix | alphanumeric | województwo małopolskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| J4 | prefix | alphanumeric | województwo małopolskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| J5 | prefix | alphanumeric | województwo małopolskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| J6 | prefix | alphanumeric | województwo małopolskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| J7 | prefix | alphanumeric | województwo małopolskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| J8 | prefix | alphanumeric | województwo małopolskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| J9 | prefix | alphanumeric | województwo małopolskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| W | prefix | letters | województwo mazowieckie | Polen | ja | Woiwodschaftsbuchstabe (erster Buchstabe jedes Kennzeichens); allein auf verkleinerten Tafeln |
| W0 | prefix | alphanumeric | województwo mazowieckie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| W1 | prefix | alphanumeric | województwo mazowieckie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| W2 | prefix | alphanumeric | województwo mazowieckie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| W3 | prefix | alphanumeric | województwo mazowieckie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| W4 | prefix | alphanumeric | województwo mazowieckie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| W5 | prefix | alphanumeric | województwo mazowieckie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| W6 | prefix | alphanumeric | województwo mazowieckie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| W7 | prefix | alphanumeric | województwo mazowieckie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| W8 | prefix | alphanumeric | województwo mazowieckie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| W9 | prefix | alphanumeric | województwo mazowieckie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| A | prefix | letters | województwo mazowieckie | Polen | ja | Zweiter Woiwodschaftsbuchstabe; u.a. auf verkleinerten Tafeln |
| A0 | prefix | alphanumeric | województwo mazowieckie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| A1 | prefix | alphanumeric | województwo mazowieckie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| A2 | prefix | alphanumeric | województwo mazowieckie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| A3 | prefix | alphanumeric | województwo mazowieckie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| A4 | prefix | alphanumeric | województwo mazowieckie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| A5 | prefix | alphanumeric | województwo mazowieckie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| A6 | prefix | alphanumeric | województwo mazowieckie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| A7 | prefix | alphanumeric | województwo mazowieckie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| A8 | prefix | alphanumeric | województwo mazowieckie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| A9 | prefix | alphanumeric | województwo mazowieckie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| O | prefix | letters | województwo opolskie | Polen | ja | Woiwodschaftsbuchstabe (erster Buchstabe jedes Kennzeichens); allein auf verkleinerten Tafeln |
| O0 | prefix | alphanumeric | województwo opolskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| O1 | prefix | alphanumeric | województwo opolskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| O2 | prefix | alphanumeric | województwo opolskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| O3 | prefix | alphanumeric | województwo opolskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| O4 | prefix | alphanumeric | województwo opolskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| O5 | prefix | alphanumeric | województwo opolskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| O6 | prefix | alphanumeric | województwo opolskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| O7 | prefix | alphanumeric | województwo opolskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| O8 | prefix | alphanumeric | województwo opolskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| O9 | prefix | alphanumeric | województwo opolskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| R | prefix | letters | województwo podkarpackie | Polen | ja | Woiwodschaftsbuchstabe (erster Buchstabe jedes Kennzeichens); allein auf verkleinerten Tafeln |
| R0 | prefix | alphanumeric | województwo podkarpackie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| R1 | prefix | alphanumeric | województwo podkarpackie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| R2 | prefix | alphanumeric | województwo podkarpackie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| R3 | prefix | alphanumeric | województwo podkarpackie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| R4 | prefix | alphanumeric | województwo podkarpackie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| R5 | prefix | alphanumeric | województwo podkarpackie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| R6 | prefix | alphanumeric | województwo podkarpackie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| R7 | prefix | alphanumeric | województwo podkarpackie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| R8 | prefix | alphanumeric | województwo podkarpackie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| R9 | prefix | alphanumeric | województwo podkarpackie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| Y | prefix | letters | województwo podkarpackie | Polen | ja | Zweiter Woiwodschaftsbuchstabe; u.a. auf verkleinerten Tafeln |
| Y0 | prefix | alphanumeric | województwo podkarpackie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| Y1 | prefix | alphanumeric | województwo podkarpackie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| Y2 | prefix | alphanumeric | województwo podkarpackie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| Y3 | prefix | alphanumeric | województwo podkarpackie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| Y4 | prefix | alphanumeric | województwo podkarpackie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| Y5 | prefix | alphanumeric | województwo podkarpackie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| Y6 | prefix | alphanumeric | województwo podkarpackie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| Y7 | prefix | alphanumeric | województwo podkarpackie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| Y8 | prefix | alphanumeric | województwo podkarpackie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| Y9 | prefix | alphanumeric | województwo podkarpackie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| B | prefix | letters | województwo podlaskie | Polen | ja | Woiwodschaftsbuchstabe (erster Buchstabe jedes Kennzeichens); allein auf verkleinerten Tafeln |
| B0 | prefix | alphanumeric | województwo podlaskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| B1 | prefix | alphanumeric | województwo podlaskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| B2 | prefix | alphanumeric | województwo podlaskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| B3 | prefix | alphanumeric | województwo podlaskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| B4 | prefix | alphanumeric | województwo podlaskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| B5 | prefix | alphanumeric | województwo podlaskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| B6 | prefix | alphanumeric | województwo podlaskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| B7 | prefix | alphanumeric | województwo podlaskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| B8 | prefix | alphanumeric | województwo podlaskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| B9 | prefix | alphanumeric | województwo podlaskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| G | prefix | letters | województwo pomorskie | Polen | ja | Woiwodschaftsbuchstabe (erster Buchstabe jedes Kennzeichens); allein auf verkleinerten Tafeln |
| G0 | prefix | alphanumeric | województwo pomorskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| G1 | prefix | alphanumeric | województwo pomorskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| G2 | prefix | alphanumeric | województwo pomorskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| G3 | prefix | alphanumeric | województwo pomorskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| G4 | prefix | alphanumeric | województwo pomorskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| G5 | prefix | alphanumeric | województwo pomorskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| G6 | prefix | alphanumeric | województwo pomorskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| G7 | prefix | alphanumeric | województwo pomorskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| G8 | prefix | alphanumeric | województwo pomorskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| G9 | prefix | alphanumeric | województwo pomorskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| X | prefix | letters | województwo pomorskie | Polen | ja | Zweiter Woiwodschaftsbuchstabe; u.a. auf verkleinerten Tafeln |
| X0 | prefix | alphanumeric | województwo pomorskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| X1 | prefix | alphanumeric | województwo pomorskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| X2 | prefix | alphanumeric | województwo pomorskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| X3 | prefix | alphanumeric | województwo pomorskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| X4 | prefix | alphanumeric | województwo pomorskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| X5 | prefix | alphanumeric | województwo pomorskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| X6 | prefix | alphanumeric | województwo pomorskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| X7 | prefix | alphanumeric | województwo pomorskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| X8 | prefix | alphanumeric | województwo pomorskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| X9 | prefix | alphanumeric | województwo pomorskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| S | prefix | letters | województwo śląskie | Polen | ja | Woiwodschaftsbuchstabe (erster Buchstabe jedes Kennzeichens); allein auf verkleinerten Tafeln |
| S0 | prefix | alphanumeric | województwo śląskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| S1 | prefix | alphanumeric | województwo śląskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| S2 | prefix | alphanumeric | województwo śląskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| S3 | prefix | alphanumeric | województwo śląskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| S4 | prefix | alphanumeric | województwo śląskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| S5 | prefix | alphanumeric | województwo śląskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| S6 | prefix | alphanumeric | województwo śląskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| S7 | prefix | alphanumeric | województwo śląskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| S8 | prefix | alphanumeric | województwo śląskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| S9 | prefix | alphanumeric | województwo śląskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| I | prefix | letters | województwo śląskie | Polen | ja | Zweiter Woiwodschaftsbuchstabe; u.a. auf verkleinerten Tafeln |
| I0 | prefix | alphanumeric | województwo śląskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| I1 | prefix | alphanumeric | województwo śląskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| I2 | prefix | alphanumeric | województwo śląskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| I3 | prefix | alphanumeric | województwo śląskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| I4 | prefix | alphanumeric | województwo śląskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| I5 | prefix | alphanumeric | województwo śląskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| I6 | prefix | alphanumeric | województwo śląskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| I7 | prefix | alphanumeric | województwo śląskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| I8 | prefix | alphanumeric | województwo śląskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| I9 | prefix | alphanumeric | województwo śląskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| T | prefix | letters | województwo świętokrzyskie | Polen | ja | Woiwodschaftsbuchstabe (erster Buchstabe jedes Kennzeichens); allein auf verkleinerten Tafeln |
| T0 | prefix | alphanumeric | województwo świętokrzyskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| T1 | prefix | alphanumeric | województwo świętokrzyskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| T2 | prefix | alphanumeric | województwo świętokrzyskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| T3 | prefix | alphanumeric | województwo świętokrzyskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| T4 | prefix | alphanumeric | województwo świętokrzyskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| T5 | prefix | alphanumeric | województwo świętokrzyskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| T6 | prefix | alphanumeric | województwo świętokrzyskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| T7 | prefix | alphanumeric | województwo świętokrzyskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| T8 | prefix | alphanumeric | województwo świętokrzyskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| T9 | prefix | alphanumeric | województwo świętokrzyskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| N | prefix | letters | województwo warmińsko-mazurskie | Polen | ja | Woiwodschaftsbuchstabe (erster Buchstabe jedes Kennzeichens); allein auf verkleinerten Tafeln |
| N0 | prefix | alphanumeric | województwo warmińsko-mazurskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| N1 | prefix | alphanumeric | województwo warmińsko-mazurskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| N2 | prefix | alphanumeric | województwo warmińsko-mazurskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| N3 | prefix | alphanumeric | województwo warmińsko-mazurskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| N4 | prefix | alphanumeric | województwo warmińsko-mazurskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| N5 | prefix | alphanumeric | województwo warmińsko-mazurskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| N6 | prefix | alphanumeric | województwo warmińsko-mazurskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| N7 | prefix | alphanumeric | województwo warmińsko-mazurskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| N8 | prefix | alphanumeric | województwo warmińsko-mazurskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| N9 | prefix | alphanumeric | województwo warmińsko-mazurskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| P | prefix | letters | województwo wielkopolskie | Polen | ja | Woiwodschaftsbuchstabe (erster Buchstabe jedes Kennzeichens); allein auf verkleinerten Tafeln |
| P0 | prefix | alphanumeric | województwo wielkopolskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| P1 | prefix | alphanumeric | województwo wielkopolskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| P2 | prefix | alphanumeric | województwo wielkopolskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| P3 | prefix | alphanumeric | województwo wielkopolskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| P4 | prefix | alphanumeric | województwo wielkopolskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| P5 | prefix | alphanumeric | województwo wielkopolskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| P6 | prefix | alphanumeric | województwo wielkopolskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| P7 | prefix | alphanumeric | województwo wielkopolskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| P8 | prefix | alphanumeric | województwo wielkopolskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| P9 | prefix | alphanumeric | województwo wielkopolskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| M | prefix | letters | województwo wielkopolskie | Polen | ja | Zweiter Woiwodschaftsbuchstabe; u.a. auf verkleinerten Tafeln |
| M0 | prefix | alphanumeric | województwo wielkopolskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| M1 | prefix | alphanumeric | województwo wielkopolskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| M2 | prefix | alphanumeric | województwo wielkopolskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| M3 | prefix | alphanumeric | województwo wielkopolskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| M4 | prefix | alphanumeric | województwo wielkopolskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| M5 | prefix | alphanumeric | województwo wielkopolskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| M6 | prefix | alphanumeric | województwo wielkopolskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| M7 | prefix | alphanumeric | województwo wielkopolskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| M8 | prefix | alphanumeric | województwo wielkopolskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| M9 | prefix | alphanumeric | województwo wielkopolskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| Z | prefix | letters | województwo zachodniopomorskie | Polen | ja | Woiwodschaftsbuchstabe (erster Buchstabe jedes Kennzeichens); allein auf verkleinerten Tafeln |
| Z0 | prefix | alphanumeric | województwo zachodniopomorskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| Z1 | prefix | alphanumeric | województwo zachodniopomorskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| Z2 | prefix | alphanumeric | województwo zachodniopomorskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| Z3 | prefix | alphanumeric | województwo zachodniopomorskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| Z4 | prefix | alphanumeric | województwo zachodniopomorskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| Z5 | prefix | alphanumeric | województwo zachodniopomorskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| Z6 | prefix | alphanumeric | województwo zachodniopomorskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| Z7 | prefix | alphanumeric | województwo zachodniopomorskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| Z8 | prefix | alphanumeric | województwo zachodniopomorskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| Z9 | prefix | alphanumeric | województwo zachodniopomorskie | Polen | ja | Woiwodschaftskennung auf Wunschkennzeichen und temporären Kennzeichen |
| DJ | prefix | letters | Jelenia Góra | województwo dolnośląskie | ja |  |
| VJ | prefix | letters | Jelenia Góra | województwo dolnośląskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben V laut Verordnung; noch keine Ausgabe erfasst |
| DL | prefix | letters | Legnica | województwo dolnośląskie | ja |  |
| VL | prefix | letters | Legnica | województwo dolnośląskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben V laut Verordnung; noch keine Ausgabe erfasst |
| DB | prefix | letters | Wałbrzych | województwo dolnośląskie | ja |  |
| VB | prefix | letters | Wałbrzych | województwo dolnośląskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben V laut Verordnung; noch keine Ausgabe erfasst |
| DW | prefix | letters | Wrocław | województwo dolnośląskie | ja |  |
| VW | prefix | letters | Wrocław | województwo dolnośląskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben V laut Verordnung; noch keine Ausgabe erfasst |
| DX | prefix | letters | Wrocław | województwo dolnośląskie | ja | Seit Mai 2024 für alle Fahrzeugarten |
| VX | prefix | letters | Wrocław | województwo dolnośląskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben V laut Verordnung; noch keine Ausgabe erfasst |
| DBL | prefix | letters | powiat bolesławiecki | województwo dolnośląskie | ja |  |
| VBL | prefix | letters | powiat bolesławiecki | województwo dolnośląskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben V laut Verordnung; noch keine Ausgabe erfasst |
| DDZ | prefix | letters | powiat dzierżoniowski | województwo dolnośląskie | ja |  |
| VDZ | prefix | letters | powiat dzierżoniowski | województwo dolnośląskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben V laut Verordnung; noch keine Ausgabe erfasst |
| DGL | prefix | letters | powiat głogowski | województwo dolnośląskie | ja |  |
| VGL | prefix | letters | powiat głogowski | województwo dolnośląskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben V laut Verordnung; noch keine Ausgabe erfasst |
| DGR | prefix | letters | powiat górowski | województwo dolnośląskie | ja |  |
| VGR | prefix | letters | powiat górowski | województwo dolnośląskie | ja | Seit 2026, bisher nur einzelne Tafeln beobachtet |
| DJA | prefix | letters | powiat jaworski | województwo dolnośląskie | ja |  |
| VJA | prefix | letters | powiat jaworski | województwo dolnośląskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben V laut Verordnung; noch keine Ausgabe erfasst |
| DJE | prefix | letters | powiat karkonoski | województwo dolnośląskie | ja |  |
| VJE | prefix | letters | powiat karkonoski | województwo dolnośląskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben V laut Verordnung; noch keine Ausgabe erfasst |
| DKA | prefix | letters | powiat kamiennogórski | województwo dolnośląskie | ja |  |
| VKA | prefix | letters | powiat kamiennogórski | województwo dolnośląskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben V laut Verordnung; noch keine Ausgabe erfasst |
| DKL | prefix | letters | powiat kłodzki | województwo dolnośląskie | ja |  |
| VKL | prefix | letters | powiat kłodzki | województwo dolnośląskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben V laut Verordnung; noch keine Ausgabe erfasst |
| DLE | prefix | letters | powiat legnicki | województwo dolnośląskie | ja |  |
| VLE | prefix | letters | powiat legnicki | województwo dolnośląskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben V laut Verordnung; noch keine Ausgabe erfasst |
| DLB | prefix | letters | powiat lubański | województwo dolnośląskie | ja |  |
| VLB | prefix | letters | powiat lubański | województwo dolnośląskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben V laut Verordnung; noch keine Ausgabe erfasst |
| DLU | prefix | letters | powiat lubiński | województwo dolnośląskie | ja |  |
| VLU | prefix | letters | powiat lubiński | województwo dolnośląskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben V laut Verordnung; noch keine Ausgabe erfasst |
| DLW | prefix | letters | powiat lwówecki | województwo dolnośląskie | ja |  |
| VLW | prefix | letters | powiat lwówecki | województwo dolnośląskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben V laut Verordnung; noch keine Ausgabe erfasst |
| DMI | prefix | letters | powiat milicki | województwo dolnośląskie | ja |  |
| VMI | prefix | letters | powiat milicki | województwo dolnośląskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben V laut Verordnung; noch keine Ausgabe erfasst |
| DOL | prefix | letters | powiat oleśnicki | województwo dolnośląskie | ja |  |
| VOL | prefix | letters | powiat oleśnicki | województwo dolnośląskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben V laut Verordnung; noch keine Ausgabe erfasst |
| DOA | prefix | letters | powiat oławski | województwo dolnośląskie | ja |  |
| VOA | prefix | letters | powiat oławski | województwo dolnośląskie | ja | Bisher nur auf Oldtimerkennzeichen |
| DPL | prefix | letters | powiat polkowicki | województwo dolnośląskie | ja |  |
| VPL | prefix | letters | powiat polkowicki | województwo dolnośląskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben V laut Verordnung; noch keine Ausgabe erfasst |
| DST | prefix | letters | powiat strzeliński | województwo dolnośląskie | ja |  |
| VST | prefix | letters | powiat strzeliński | województwo dolnośląskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben V laut Verordnung; noch keine Ausgabe erfasst |
| DSR | prefix | letters | powiat średzki | województwo dolnośląskie | ja |  |
| VSR | prefix | letters | powiat średzki | województwo dolnośląskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben V laut Verordnung; noch keine Ausgabe erfasst |
| DSW | prefix | letters | powiat świdnicki | województwo dolnośląskie | ja |  |
| VSW | prefix | letters | powiat świdnicki | województwo dolnośląskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben V laut Verordnung; noch keine Ausgabe erfasst |
| DTR | prefix | letters | powiat trzebnicki | województwo dolnośląskie | ja |  |
| VTR | prefix | letters | powiat trzebnicki | województwo dolnośląskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben V laut Verordnung; noch keine Ausgabe erfasst |
| DBA | prefix | letters | powiat wałbrzyski | województwo dolnośląskie | ja |  |
| VBA | prefix | letters | powiat wałbrzyski | województwo dolnośląskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben V laut Verordnung; noch keine Ausgabe erfasst |
| DWL | prefix | letters | powiat wołowski | województwo dolnośląskie | ja |  |
| VWL | prefix | letters | powiat wołowski | województwo dolnośląskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben V laut Verordnung; noch keine Ausgabe erfasst |
| DWR | prefix | letters | powiat wrocławski | województwo dolnośląskie | ja |  |
| VWR | prefix | letters | powiat wrocławski | województwo dolnośląskie | ja | Bisher nur auf Oldtimerkennzeichen |
| DWW | prefix | letters | powiat wrocławski | województwo dolnośląskie | ja | Bisher nur auf Oldtimerkennzeichen |
| VWW | prefix | letters | powiat wrocławski | województwo dolnośląskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben V laut Verordnung; noch keine Ausgabe erfasst |
| DZA | prefix | letters | powiat ząbkowicki | województwo dolnośląskie | ja |  |
| VZA | prefix | letters | powiat ząbkowicki | województwo dolnośląskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben V laut Verordnung; noch keine Ausgabe erfasst |
| DZG | prefix | letters | powiat zgorzelecki | województwo dolnośląskie | ja |  |
| VZG | prefix | letters | powiat zgorzelecki | województwo dolnośląskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben V laut Verordnung; noch keine Ausgabe erfasst |
| DZL | prefix | letters | powiat złotoryjski | województwo dolnośląskie | ja |  |
| VZL | prefix | letters | powiat złotoryjski | województwo dolnośląskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben V laut Verordnung; noch keine Ausgabe erfasst |
| CB | prefix | letters | Bydgoszcz | województwo kujawsko-pomorskie | ja |  |
| CG | prefix | letters | Grudziądz | województwo kujawsko-pomorskie | ja |  |
| CT | prefix | letters | Toruń | województwo kujawsko-pomorskie | ja |  |
| CW | prefix | letters | Włocławek | województwo kujawsko-pomorskie | ja |  |
| CAL | prefix | letters | powiat aleksandrowski | województwo kujawsko-pomorskie | ja |  |
| CBR | prefix | letters | powiat brodnicki | województwo kujawsko-pomorskie | ja |  |
| CBY | prefix | letters | powiat bydgoski | województwo kujawsko-pomorskie | ja |  |
| CBC | prefix | letters | powiat bydgoski | województwo kujawsko-pomorskie | ja | Bisher nur auf Oldtimerkennzeichen |
| CCH | prefix | letters | powiat chełmiński | województwo kujawsko-pomorskie | ja |  |
| CCE | prefix | letters | powiat chełmiński | województwo kujawsko-pomorskie | nein | Zusätzlicher Code laut Verordnung; noch keine Ausgabe erfasst (Reserve) |
| CCM | prefix | letters | powiat chełmiński | województwo kujawsko-pomorskie | nein | Zusätzlicher Code laut Verordnung; noch keine Ausgabe erfasst (Reserve) |
| CGD | prefix | letters | powiat golubsko-dobrzyński | województwo kujawsko-pomorskie | ja |  |
| CGR | prefix | letters | powiat grudziądzki | województwo kujawsko-pomorskie | ja |  |
| CIN | prefix | letters | powiat inowrocławski | województwo kujawsko-pomorskie | ja |  |
| CLI | prefix | letters | powiat lipnowski | województwo kujawsko-pomorskie | ja |  |
| CMG | prefix | letters | powiat mogileński | województwo kujawsko-pomorskie | ja |  |
| CNA | prefix | letters | powiat nakielski | województwo kujawsko-pomorskie | ja |  |
| CRA | prefix | letters | powiat radziejowski | województwo kujawsko-pomorskie | ja |  |
| CRY | prefix | letters | powiat rypiński | województwo kujawsko-pomorskie | ja |  |
| CSE | prefix | letters | powiat sępoleński | województwo kujawsko-pomorskie | ja |  |
| CSW | prefix | letters | powiat świecki | województwo kujawsko-pomorskie | ja |  |
| CTR | prefix | letters | powiat toruński | województwo kujawsko-pomorskie | ja |  |
| CTU | prefix | letters | powiat tucholski | województwo kujawsko-pomorskie | ja |  |
| CWA | prefix | letters | powiat wąbrzeski | województwo kujawsko-pomorskie | ja |  |
| CWL | prefix | letters | powiat włocławski | województwo kujawsko-pomorskie | ja |  |
| CZN | prefix | letters | powiat żniński | województwo kujawsko-pomorskie | ja |  |
| LB | prefix | letters | Biała Podlaska | województwo lubelskie | ja |  |
| LC | prefix | letters | Chełm | województwo lubelskie | ja |  |
| LU | prefix | letters | Lublin | województwo lubelskie | ja |  |
| LZ | prefix | letters | Zamość | województwo lubelskie | ja |  |
| LBI | prefix | letters | powiat bialski | województwo lubelskie | ja |  |
| LBL | prefix | letters | powiat biłgorajski | województwo lubelskie | ja |  |
| LCH | prefix | letters | powiat chełmski | województwo lubelskie | ja |  |
| LHR | prefix | letters | powiat hrubieszowski | województwo lubelskie | ja |  |
| LJA | prefix | letters | powiat janowski | województwo lubelskie | ja |  |
| LKS | prefix | letters | powiat krasnostawski | województwo lubelskie | ja |  |
| LKR | prefix | letters | powiat kraśnicki | województwo lubelskie | ja |  |
| LLB | prefix | letters | powiat lubartowski | województwo lubelskie | ja |  |
| LUB | prefix | letters | powiat lubelski | województwo lubelskie | ja |  |
| LVB | prefix | letters | powiat lubelski | województwo lubelskie | ja | In wptr.pl angelegt, noch keine ausgegebene Tafel erfasst |
| LLE | prefix | letters | powiat łęczyński | województwo lubelskie | ja |  |
| LLU | prefix | letters | powiat łukowski | województwo lubelskie | ja |  |
| LOP | prefix | letters | powiat opolski | województwo lubelskie | ja |  |
| LPA | prefix | letters | powiat parczewski | województwo lubelskie | ja |  |
| LPU | prefix | letters | powiat puławski | województwo lubelskie | ja |  |
| LRA | prefix | letters | powiat radzyński | województwo lubelskie | ja |  |
| LRY | prefix | letters | powiat rycki | województwo lubelskie | ja |  |
| LSW | prefix | letters | powiat świdnicki | województwo lubelskie | ja |  |
| LTM | prefix | letters | powiat tomaszowski | województwo lubelskie | ja |  |
| LWL | prefix | letters | powiat włodawski | województwo lubelskie | ja |  |
| LZA | prefix | letters | powiat zamojski | województwo lubelskie | ja |  |
| FG | prefix | letters | Gorzów Wielkopolski | województwo lubuskie | ja |  |
| FZ | prefix | letters | Zielona Góra | województwo lubuskie | ja |  |
| FGW | prefix | letters | powiat gorzowski | województwo lubuskie | ja |  |
| FKR | prefix | letters | powiat krośnieński | województwo lubuskie | ja |  |
| FMI | prefix | letters | powiat międzyrzecki | województwo lubuskie | ja |  |
| FNW | prefix | letters | powiat nowosolski | województwo lubuskie | ja |  |
| FSL | prefix | letters | powiat słubicki | województwo lubuskie | ja |  |
| FSD | prefix | letters | powiat strzelecko-drezdenecki | województwo lubuskie | ja |  |
| FSU | prefix | letters | powiat sulęciński | województwo lubuskie | ja |  |
| FSW | prefix | letters | powiat świebodziński | województwo lubuskie | ja |  |
| FWS | prefix | letters | powiat wschowski | województwo lubuskie | ja |  |
| FZI | prefix | letters | powiat zielonogórski | województwo lubuskie | ja |  |
| FZG | prefix | letters | powiat żagański | województwo lubuskie | ja |  |
| FZA | prefix | letters | powiat żarski | województwo lubuskie | ja |  |
| EL | prefix | letters | Łódź | województwo łódzkie | ja |  |
| ED | prefix | letters | Łódź | województwo łódzkie | ja | Für Motorräder, Traktoren und Mopeds |
| EP | prefix | letters | Piotrków Trybunalski | województwo łódzkie | ja |  |
| ES | prefix | letters | Skierniewice | województwo łódzkie | ja |  |
| EBR | prefix | letters | powiat brzeziński | województwo łódzkie | ja |  |
| EBE | prefix | letters | powiat bełchatowski | województwo łódzkie | ja |  |
| EKU | prefix | letters | powiat kutnowski | województwo łódzkie | ja |  |
| ELA | prefix | letters | powiat łaski | województwo łódzkie | ja |  |
| ELE | prefix | letters | powiat łęczycki | województwo łódzkie | ja |  |
| ELC | prefix | letters | powiat łowicki | województwo łódzkie | ja |  |
| ELW | prefix | letters | powiat łódzki wschodni | województwo łódzkie | ja |  |
| EOP | prefix | letters | powiat opoczyński | województwo łódzkie | ja |  |
| EPA | prefix | letters | powiat pabianicki | województwo łódzkie | ja |  |
| EPJ | prefix | letters | powiat pajęczański | województwo łódzkie | ja |  |
| EPI | prefix | letters | powiat piotrkowski | województwo łódzkie | ja |  |
| EPD | prefix | letters | powiat poddębicki | województwo łódzkie | ja |  |
| ERA | prefix | letters | powiat radomszczański | województwo łódzkie | ja |  |
| ERW | prefix | letters | powiat rawski | województwo łódzkie | ja |  |
| ESI | prefix | letters | powiat sieradzki | województwo łódzkie | ja |  |
| ESK | prefix | letters | powiat skierniewicki | województwo łódzkie | ja |  |
| ETM | prefix | letters | powiat tomaszowski | województwo łódzkie | ja |  |
| EWI | prefix | letters | powiat wieluński | województwo łódzkie | ja |  |
| EWE | prefix | letters | powiat wieruszowski | województwo łódzkie | ja |  |
| EZD | prefix | letters | powiat zduńskowolski | województwo łódzkie | ja |  |
| EZG | prefix | letters | powiat zgierski | województwo łódzkie | ja |  |
| KR | prefix | letters | Kraków | województwo małopolskie | ja |  |
| JR | prefix | letters | Kraków | województwo małopolskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben J laut Verordnung; noch keine Ausgabe erfasst |
| KK | prefix | letters | Kraków | województwo małopolskie | ja | Seit März 2022 für alle Fahrzeugarten |
| JK | prefix | letters | Kraków | województwo małopolskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben J laut Verordnung; noch keine Ausgabe erfasst |
| KN | prefix | letters | Nowy Sącz | województwo małopolskie | ja |  |
| JN | prefix | letters | Nowy Sącz | województwo małopolskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben J laut Verordnung; noch keine Ausgabe erfasst |
| KT | prefix | letters | Tarnów | województwo małopolskie | ja |  |
| JT | prefix | letters | Tarnów | województwo małopolskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben J laut Verordnung; noch keine Ausgabe erfasst |
| KBC | prefix | letters | powiat bocheński | województwo małopolskie | ja |  |
| JBC | prefix | letters | powiat bocheński | województwo małopolskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben J laut Verordnung; noch keine Ausgabe erfasst |
| KBA | prefix | letters | powiat bocheński | województwo małopolskie | nein | Zusätzlicher Code laut Verordnung; noch keine Ausgabe erfasst (Reserve) |
| JBA | prefix | letters | powiat bocheński | województwo małopolskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben J laut Verordnung; noch keine Ausgabe erfasst |
| KBR | prefix | letters | powiat brzeski | województwo małopolskie | ja |  |
| JBR | prefix | letters | powiat brzeski | województwo małopolskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben J laut Verordnung; noch keine Ausgabe erfasst |
| KCH | prefix | letters | powiat chrzanowski | województwo małopolskie | ja |  |
| JCH | prefix | letters | powiat chrzanowski | województwo małopolskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben J laut Verordnung; noch keine Ausgabe erfasst |
| KDA | prefix | letters | powiat dąbrowski | województwo małopolskie | ja |  |
| JDA | prefix | letters | powiat dąbrowski | województwo małopolskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben J laut Verordnung; noch keine Ausgabe erfasst |
| KGR | prefix | letters | powiat gorlicki | województwo małopolskie | ja |  |
| JGR | prefix | letters | powiat gorlicki | województwo małopolskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben J laut Verordnung; noch keine Ausgabe erfasst |
| KRA | prefix | letters | powiat krakowski | województwo małopolskie | ja |  |
| JRA | prefix | letters | powiat krakowski | województwo małopolskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben J laut Verordnung; noch keine Ausgabe erfasst |
| KRK | prefix | letters | powiat krakowski | województwo małopolskie | ja | Bisher nur auf Oldtimerkennzeichen |
| JRK | prefix | letters | powiat krakowski | województwo małopolskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben J laut Verordnung; noch keine Ausgabe erfasst |
| KLI | prefix | letters | powiat limanowski | województwo małopolskie | ja |  |
| JLI | prefix | letters | powiat limanowski | województwo małopolskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben J laut Verordnung; noch keine Ausgabe erfasst |
| KMI | prefix | letters | powiat miechowski | województwo małopolskie | ja |  |
| JMI | prefix | letters | powiat miechowski | województwo małopolskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben J laut Verordnung; noch keine Ausgabe erfasst |
| KMY | prefix | letters | powiat myślenicki | województwo małopolskie | ja |  |
| JMY | prefix | letters | powiat myślenicki | województwo małopolskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben J laut Verordnung; noch keine Ausgabe erfasst |
| KNS | prefix | letters | powiat nowosądecki | województwo małopolskie | ja |  |
| JNS | prefix | letters | powiat nowosądecki | województwo małopolskie | ja | Bisher nur auf Oldtimerkennzeichen |
| KNT | prefix | letters | powiat nowotarski | województwo małopolskie | ja |  |
| JNT | prefix | letters | powiat nowotarski | województwo małopolskie | ja | In wptr.pl angelegt, noch keine ausgegebene Tafel erfasst |
| KOL | prefix | letters | powiat olkuski | województwo małopolskie | ja |  |
| JOL | prefix | letters | powiat olkuski | województwo małopolskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben J laut Verordnung; noch keine Ausgabe erfasst |
| KOS | prefix | letters | powiat oświęcimski | województwo małopolskie | ja |  |
| JOS | prefix | letters | powiat oświęcimski | województwo małopolskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben J laut Verordnung; noch keine Ausgabe erfasst |
| KPR | prefix | letters | powiat proszowicki | województwo małopolskie | ja |  |
| JPR | prefix | letters | powiat proszowicki | województwo małopolskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben J laut Verordnung; noch keine Ausgabe erfasst |
| KSU | prefix | letters | powiat suski | województwo małopolskie | ja |  |
| JSU | prefix | letters | powiat suski | województwo małopolskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben J laut Verordnung; noch keine Ausgabe erfasst |
| KTA | prefix | letters | powiat tarnowski | województwo małopolskie | ja |  |
| JTA | prefix | letters | powiat tarnowski | województwo małopolskie | ja | Bisher nur auf Oldtimerkennzeichen |
| KTT | prefix | letters | powiat tatrzański | województwo małopolskie | ja |  |
| JTT | prefix | letters | powiat tatrzański | województwo małopolskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben J laut Verordnung; noch keine Ausgabe erfasst |
| KWA | prefix | letters | powiat wadowicki | województwo małopolskie | ja |  |
| JWA | prefix | letters | powiat wadowicki | województwo małopolskie | ja | Bisher nur auf Oldtimerkennzeichen |
| KWI | prefix | letters | powiat wielicki | województwo małopolskie | ja |  |
| JWI | prefix | letters | powiat wielicki | województwo małopolskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben J laut Verordnung; noch keine Ausgabe erfasst |
| WO | prefix | letters | Ostrołęka | województwo mazowieckie | ja |  |
| AO | prefix | letters | Ostrołęka | województwo mazowieckie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben A laut Verordnung; noch keine Ausgabe erfasst |
| WP | prefix | letters | Płock | województwo mazowieckie | ja |  |
| AP | prefix | letters | Płock | województwo mazowieckie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben A laut Verordnung; noch keine Ausgabe erfasst |
| WR | prefix | letters | Radom | województwo mazowieckie | ja |  |
| AR | prefix | letters | Radom | województwo mazowieckie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben A laut Verordnung; noch keine Ausgabe erfasst |
| WS | prefix | letters | Siedlce | województwo mazowieckie | ja |  |
| AS | prefix | letters | Siedlce | województwo mazowieckie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben A laut Verordnung; noch keine Ausgabe erfasst |
| WBR | prefix | letters | powiat białobrzeski | województwo mazowieckie | ja |  |
| ABR | prefix | letters | powiat białobrzeski | województwo mazowieckie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben A laut Verordnung; noch keine Ausgabe erfasst |
| WCI | prefix | letters | powiat ciechanowski | województwo mazowieckie | ja |  |
| ACI | prefix | letters | powiat ciechanowski | województwo mazowieckie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben A laut Verordnung; noch keine Ausgabe erfasst |
| WG | prefix | letters | powiat garwoliński | województwo mazowieckie | ja |  |
| AG | prefix | letters | powiat garwoliński | województwo mazowieckie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben A laut Verordnung; noch keine Ausgabe erfasst |
| WGS | prefix | letters | powiat gostyniński | województwo mazowieckie | ja |  |
| AGS | prefix | letters | powiat gostyniński | województwo mazowieckie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben A laut Verordnung; noch keine Ausgabe erfasst |
| WGM | prefix | letters | powiat grodziski | województwo mazowieckie | ja |  |
| AGM | prefix | letters | powiat grodziski | województwo mazowieckie | ja | Bisher nur auf Oldtimerkennzeichen |
| WGR | prefix | letters | powiat grójecki | województwo mazowieckie | ja |  |
| AGR | prefix | letters | powiat grójecki | województwo mazowieckie | ja | Bisher nur auf Oldtimerkennzeichen |
| WKZ | prefix | letters | powiat kozienicki | województwo mazowieckie | ja |  |
| AKZ | prefix | letters | powiat kozienicki | województwo mazowieckie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben A laut Verordnung; noch keine Ausgabe erfasst |
| WL | prefix | letters | powiat legionowski | województwo mazowieckie | ja |  |
| AL | prefix | letters | powiat legionowski | województwo mazowieckie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben A laut Verordnung; noch keine Ausgabe erfasst |
| WLI | prefix | letters | powiat lipski | województwo mazowieckie | ja |  |
| ALI | prefix | letters | powiat lipski | województwo mazowieckie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben A laut Verordnung; noch keine Ausgabe erfasst |
| WLS | prefix | letters | powiat łosicki | województwo mazowieckie | ja |  |
| ALS | prefix | letters | powiat łosicki | województwo mazowieckie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben A laut Verordnung; noch keine Ausgabe erfasst |
| WMA | prefix | letters | powiat makowski | województwo mazowieckie | ja |  |
| AMA | prefix | letters | powiat makowski | województwo mazowieckie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben A laut Verordnung; noch keine Ausgabe erfasst |
| WM | prefix | letters | powiat miński | województwo mazowieckie | ja |  |
| AM | prefix | letters | powiat miński | województwo mazowieckie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben A laut Verordnung; noch keine Ausgabe erfasst |
| WML | prefix | letters | powiat mławski | województwo mazowieckie | ja |  |
| AML | prefix | letters | powiat mławski | województwo mazowieckie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben A laut Verordnung; noch keine Ausgabe erfasst |
| WND | prefix | letters | powiat nowodworski | województwo mazowieckie | ja |  |
| AND | prefix | letters | powiat nowodworski | województwo mazowieckie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben A laut Verordnung; noch keine Ausgabe erfasst |
| WOS | prefix | letters | powiat ostrołęcki | województwo mazowieckie | ja |  |
| AOS | prefix | letters | powiat ostrołęcki | województwo mazowieckie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben A laut Verordnung; noch keine Ausgabe erfasst |
| WOR | prefix | letters | powiat ostrowski | województwo mazowieckie | ja |  |
| AOR | prefix | letters | powiat ostrowski | województwo mazowieckie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben A laut Verordnung; noch keine Ausgabe erfasst |
| WOT | prefix | letters | powiat otwocki | województwo mazowieckie | ja |  |
| AOT | prefix | letters | powiat otwocki | województwo mazowieckie | ja | Bisher nur auf Oldtimerkennzeichen |
| WPI | prefix | letters | powiat piaseczyński | województwo mazowieckie | ja |  |
| API | prefix | letters | powiat piaseczyński | województwo mazowieckie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben A laut Verordnung; noch keine Ausgabe erfasst |
| WPA | prefix | letters | powiat piaseczyński | województwo mazowieckie | ja | Bisher nur auf Oldtimerkennzeichen |
| APA | prefix | letters | powiat piaseczyński | województwo mazowieckie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben A laut Verordnung; noch keine Ausgabe erfasst |
| WPW | prefix | letters | powiat piaseczyński | województwo mazowieckie | ja | Bisher nur auf Oldtimerkennzeichen |
| APW | prefix | letters | powiat piaseczyński | województwo mazowieckie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben A laut Verordnung; noch keine Ausgabe erfasst |
| WPX | prefix | letters | powiat piaseczyński | województwo mazowieckie | ja | Bisher nur auf Oldtimerkennzeichen |
| APX | prefix | letters | powiat piaseczyński | województwo mazowieckie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben A laut Verordnung; noch keine Ausgabe erfasst |
| WPL | prefix | letters | powiat płocki | województwo mazowieckie | ja |  |
| APL | prefix | letters | powiat płocki | województwo mazowieckie | ja | Bisher nur auf Oldtimerkennzeichen |
| WPN | prefix | letters | powiat płoński | województwo mazowieckie | ja |  |
| APN | prefix | letters | powiat płoński | województwo mazowieckie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben A laut Verordnung; noch keine Ausgabe erfasst |
| WPR | prefix | letters | powiat pruszkowski | województwo mazowieckie | ja |  |
| APR | prefix | letters | powiat pruszkowski | województwo mazowieckie | ja | Bisher nur auf Oldtimerkennzeichen |
| WPP | prefix | letters | powiat pruszkowski | województwo mazowieckie | ja | Bisher nur auf Oldtimerkennzeichen |
| APP | prefix | letters | powiat pruszkowski | województwo mazowieckie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben A laut Verordnung; noch keine Ausgabe erfasst |
| WPS | prefix | letters | powiat pruszkowski | województwo mazowieckie | ja | Bisher nur auf Oldtimerkennzeichen |
| APS | prefix | letters | powiat pruszkowski | województwo mazowieckie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben A laut Verordnung; noch keine Ausgabe erfasst |
| WPZ | prefix | letters | powiat przasnyski | województwo mazowieckie | ja |  |
| APZ | prefix | letters | powiat przasnyski | województwo mazowieckie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben A laut Verordnung; noch keine Ausgabe erfasst |
| WPY | prefix | letters | powiat przysuski | województwo mazowieckie | ja |  |
| APY | prefix | letters | powiat przysuski | województwo mazowieckie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben A laut Verordnung; noch keine Ausgabe erfasst |
| WPU | prefix | letters | powiat pułtuski | województwo mazowieckie | ja |  |
| APU | prefix | letters | powiat pułtuski | województwo mazowieckie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben A laut Verordnung; noch keine Ausgabe erfasst |
| WRA | prefix | letters | powiat radomski | województwo mazowieckie | ja |  |
| ARA | prefix | letters | powiat radomski | województwo mazowieckie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben A laut Verordnung; noch keine Ausgabe erfasst |
| WSI | prefix | letters | powiat siedlecki | województwo mazowieckie | ja |  |
| ASI | prefix | letters | powiat siedlecki | województwo mazowieckie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben A laut Verordnung; noch keine Ausgabe erfasst |
| WSE | prefix | letters | powiat sierpecki | województwo mazowieckie | ja |  |
| ASE | prefix | letters | powiat sierpecki | województwo mazowieckie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben A laut Verordnung; noch keine Ausgabe erfasst |
| WSC | prefix | letters | powiat sochaczewski | województwo mazowieckie | ja |  |
| ASC | prefix | letters | powiat sochaczewski | województwo mazowieckie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben A laut Verordnung; noch keine Ausgabe erfasst |
| WSK | prefix | letters | powiat sokołowski | województwo mazowieckie | ja |  |
| ASK | prefix | letters | powiat sokołowski | województwo mazowieckie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben A laut Verordnung; noch keine Ausgabe erfasst |
| WSZ | prefix | letters | powiat szydłowiecki | województwo mazowieckie | ja |  |
| ASZ | prefix | letters | powiat szydłowiecki | województwo mazowieckie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben A laut Verordnung; noch keine Ausgabe erfasst |
| WA | prefix | letters | m.st. Warszawa | województwo mazowieckie | ja | Genutzt in: Bemowo, Białołęka |
| AA | prefix | letters | m.st. Warszawa | województwo mazowieckie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben A laut Verordnung; keine Ausgabe auf Standardtafeln erfasst |
| WB | prefix | letters | m.st. Warszawa | województwo mazowieckie | ja | Genutzt in: Bemowo, Białołęka, Bielany, Mokotów |
| AB | prefix | letters | m.st. Warszawa | województwo mazowieckie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben A laut Verordnung; keine Ausgabe auf Standardtafeln erfasst |
| WD | prefix | letters | m.st. Warszawa | województwo mazowieckie | ja | Genutzt in: Bielany, Ochota, Śródmieście |
| AD | prefix | letters | m.st. Warszawa | województwo mazowieckie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben A laut Verordnung; keine Ausgabe auf Standardtafeln erfasst |
| WE | prefix | letters | m.st. Warszawa | województwo mazowieckie | ja | Genutzt in: Mokotów, Praga-Południe, Praga-Północ |
| AE | prefix | letters | m.st. Warszawa | województwo mazowieckie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben A laut Verordnung; keine Ausgabe auf Standardtafeln erfasst |
| WF | prefix | letters | m.st. Warszawa | województwo mazowieckie | ja | Genutzt in: Praga-Południe, Wola, Żoliborz, Biuro Administracji i Spraw Obywatelskich |
| AF | prefix | letters | m.st. Warszawa | województwo mazowieckie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben A laut Verordnung; keine Ausgabe auf Standardtafeln erfasst |
| WH | prefix | letters | m.st. Warszawa | województwo mazowieckie | ja | Genutzt in: Praga-Południe, Praga-Północ, Targówek, Ursus |
| AH | prefix | letters | m.st. Warszawa | województwo mazowieckie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben A laut Verordnung; keine Ausgabe auf Standardtafeln erfasst |
| WI | prefix | letters | m.st. Warszawa | województwo mazowieckie | ja | Genutzt in: Mokotów, Praga-Północ, Śródmieście |
| AI | prefix | letters | m.st. Warszawa | województwo mazowieckie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben A laut Verordnung; keine Ausgabe auf Standardtafeln erfasst |
| WJ | prefix | letters | m.st. Warszawa | województwo mazowieckie | ja | Genutzt in: Bemowo, Mokotów, Praga-Południe, Śródmieście, Targówek |
| AJ | prefix | letters | m.st. Warszawa | województwo mazowieckie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben A laut Verordnung; keine Ausgabe auf Standardtafeln erfasst |
| WK | prefix | letters | m.st. Warszawa | województwo mazowieckie | ja | Genutzt in: Ursus, Ursynów, Wawer, Wola |
| AK | prefix | letters | m.st. Warszawa | województwo mazowieckie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben A laut Verordnung; keine Ausgabe auf Standardtafeln erfasst |
| WN | prefix | letters | m.st. Warszawa | województwo mazowieckie | ja | Genutzt in: Ochota, Ursynów, Żoliborz |
| AN | prefix | letters | m.st. Warszawa | województwo mazowieckie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben A laut Verordnung; keine Ausgabe auf Standardtafeln erfasst |
| WT | prefix | letters | m.st. Warszawa | województwo mazowieckie | ja | Genutzt in: Targówek, Wawer, Wilanów |
| AT | prefix | letters | m.st. Warszawa | województwo mazowieckie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben A laut Verordnung; keine Ausgabe auf Standardtafeln erfasst |
| WU | prefix | letters | m.st. Warszawa | województwo mazowieckie | ja | Genutzt in: Ochota, Praga-Południe, Ursynów, Wola, Sulejówek |
| AU | prefix | letters | m.st. Warszawa | województwo mazowieckie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben A laut Verordnung; keine Ausgabe auf Standardtafeln erfasst |
| WW | prefix | letters | m.st. Warszawa | województwo mazowieckie | ja | Genutzt in: Białołęka, Bielany, Rembertów, Wilanów, Włochy |
| AW | prefix | letters | m.st. Warszawa | województwo mazowieckie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben A laut Verordnung; keine Ausgabe auf Standardtafeln erfasst |
| WX | prefix | letters | m.st. Warszawa | województwo mazowieckie | ja | Genutzt in: Ursus, Wawer, Wesoła, Wilanów, Żoliborz |
| AX | prefix | letters | m.st. Warszawa | województwo mazowieckie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben A laut Verordnung; keine Ausgabe auf Standardtafeln erfasst |
| WY | prefix | letters | m.st. Warszawa | województwo mazowieckie | ja | Genutzt in: Rembertów, Wesoła, Wilanów, Włochy, Wola, Sulejówek, Biuro Administracji i Spraw Obywatelskich |
| AY | prefix | letters | m.st. Warszawa | województwo mazowieckie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben A laut Verordnung; keine Ausgabe auf Standardtafeln erfasst |
| WZ | prefix | letters | powiat warszawski zachodni | województwo mazowieckie | ja |  |
| AZ | prefix | letters | powiat warszawski zachodni | województwo mazowieckie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben A laut Verordnung; noch keine Ausgabe erfasst |
| WWE | prefix | letters | powiat węgrowski | województwo mazowieckie | ja |  |
| AWE | prefix | letters | powiat węgrowski | województwo mazowieckie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben A laut Verordnung; noch keine Ausgabe erfasst |
| WWL | prefix | letters | powiat wołomiński | województwo mazowieckie | ja |  |
| AWL | prefix | letters | powiat wołomiński | województwo mazowieckie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben A laut Verordnung; noch keine Ausgabe erfasst |
| WV | prefix | letters | powiat wołomiński | województwo mazowieckie | ja | Bisher nur auf Oldtimerkennzeichen |
| AV | prefix | letters | powiat wołomiński | województwo mazowieckie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben A laut Verordnung; noch keine Ausgabe erfasst |
| WWY | prefix | letters | powiat wyszkowski | województwo mazowieckie | ja |  |
| AWY | prefix | letters | powiat wyszkowski | województwo mazowieckie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben A laut Verordnung; noch keine Ausgabe erfasst |
| WZW | prefix | letters | powiat zwoleński | województwo mazowieckie | ja |  |
| AZW | prefix | letters | powiat zwoleński | województwo mazowieckie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben A laut Verordnung; noch keine Ausgabe erfasst |
| WZU | prefix | letters | powiat żuromiński | województwo mazowieckie | ja |  |
| AZU | prefix | letters | powiat żuromiński | województwo mazowieckie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben A laut Verordnung; noch keine Ausgabe erfasst |
| WZY | prefix | letters | powiat żyrardowski | województwo mazowieckie | ja |  |
| AZY | prefix | letters | powiat żyrardowski | województwo mazowieckie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben A laut Verordnung; noch keine Ausgabe erfasst |
| OP | prefix | letters | Opole | województwo opolskie | ja |  |
| OB | prefix | letters | powiat brzeski | województwo opolskie | ja |  |
| OGL | prefix | letters | powiat głubczycki | województwo opolskie | ja |  |
| OK | prefix | letters | powiat kędzierzyńsko-kozielski | województwo opolskie | ja |  |
| OKL | prefix | letters | powiat kluczborski | województwo opolskie | ja |  |
| OKR | prefix | letters | powiat krapkowicki | województwo opolskie | ja |  |
| ONA | prefix | letters | powiat namysłowski | województwo opolskie | ja |  |
| ONY | prefix | letters | powiat nyski | województwo opolskie | ja |  |
| ONX | prefix | letters | powiat nyski | województwo opolskie | ja | Bisher nur auf Oldtimerkennzeichen |
| OOL | prefix | letters | powiat oleski | województwo opolskie | ja |  |
| OPO | prefix | letters | powiat opolski | województwo opolskie | ja |  |
| OPR | prefix | letters | powiat prudnicki | województwo opolskie | ja |  |
| OST | prefix | letters | powiat strzelecki | województwo opolskie | ja |  |
| RK | prefix | letters | Krosno | województwo podkarpackie | ja |  |
| YK | prefix | letters | Krosno | województwo podkarpackie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben Y laut Verordnung; noch keine Ausgabe erfasst |
| RP | prefix | letters | Przemyśl | województwo podkarpackie | ja |  |
| YP | prefix | letters | Przemyśl | województwo podkarpackie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben Y laut Verordnung; noch keine Ausgabe erfasst |
| RZ | prefix | letters | Rzeszów | województwo podkarpackie | ja |  |
| YZ | prefix | letters | Rzeszów | województwo podkarpackie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben Y laut Verordnung; noch keine Ausgabe erfasst |
| RT | prefix | letters | Tarnobrzeg | województwo podkarpackie | ja |  |
| YT | prefix | letters | Tarnobrzeg | województwo podkarpackie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben Y laut Verordnung; noch keine Ausgabe erfasst |
| RBI | prefix | letters | powiat bieszczadzki | województwo podkarpackie | ja |  |
| YBI | prefix | letters | powiat bieszczadzki | województwo podkarpackie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben Y laut Verordnung; noch keine Ausgabe erfasst |
| RBR | prefix | letters | powiat brzozowski | województwo podkarpackie | ja |  |
| YBR | prefix | letters | powiat brzozowski | województwo podkarpackie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben Y laut Verordnung; noch keine Ausgabe erfasst |
| RDE | prefix | letters | powiat dębicki | województwo podkarpackie | ja |  |
| YDE | prefix | letters | powiat dębicki | województwo podkarpackie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben Y laut Verordnung; noch keine Ausgabe erfasst |
| RJA | prefix | letters | powiat jarosławski | województwo podkarpackie | ja |  |
| YJA | prefix | letters | powiat jarosławski | województwo podkarpackie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben Y laut Verordnung; noch keine Ausgabe erfasst |
| RJS | prefix | letters | powiat jasielski | województwo podkarpackie | ja |  |
| YJS | prefix | letters | powiat jasielski | województwo podkarpackie | ja | Bisher nur auf Oldtimerkennzeichen |
| RKL | prefix | letters | powiat kolbuszowski | województwo podkarpackie | ja |  |
| YKL | prefix | letters | powiat kolbuszowski | województwo podkarpackie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben Y laut Verordnung; noch keine Ausgabe erfasst |
| RKR | prefix | letters | powiat krośnieński | województwo podkarpackie | ja |  |
| YKR | prefix | letters | powiat krośnieński | województwo podkarpackie | ja | Bisher nur auf Oldtimerkennzeichen |
| RLS | prefix | letters | powiat leski | województwo podkarpackie | ja |  |
| YLS | prefix | letters | powiat leski | województwo podkarpackie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben Y laut Verordnung; noch keine Ausgabe erfasst |
| RLE | prefix | letters | powiat leżajski | województwo podkarpackie | ja |  |
| YLE | prefix | letters | powiat leżajski | województwo podkarpackie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben Y laut Verordnung; noch keine Ausgabe erfasst |
| RLU | prefix | letters | powiat lubaczowski | województwo podkarpackie | ja |  |
| YLU | prefix | letters | powiat lubaczowski | województwo podkarpackie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben Y laut Verordnung; noch keine Ausgabe erfasst |
| RLA | prefix | letters | powiat łańcucki | województwo podkarpackie | ja |  |
| YLA | prefix | letters | powiat łańcucki | województwo podkarpackie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben Y laut Verordnung; noch keine Ausgabe erfasst |
| RMI | prefix | letters | powiat mielecki | województwo podkarpackie | ja |  |
| YMI | prefix | letters | powiat mielecki | województwo podkarpackie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben Y laut Verordnung; noch keine Ausgabe erfasst |
| RNI | prefix | letters | powiat niżański | województwo podkarpackie | ja |  |
| YNI | prefix | letters | powiat niżański | województwo podkarpackie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben Y laut Verordnung; noch keine Ausgabe erfasst |
| RPR | prefix | letters | powiat przemyski | województwo podkarpackie | ja |  |
| YPR | prefix | letters | powiat przemyski | województwo podkarpackie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben Y laut Verordnung; noch keine Ausgabe erfasst |
| RPZ | prefix | letters | powiat przeworski | województwo podkarpackie | ja |  |
| YPZ | prefix | letters | powiat przeworski | województwo podkarpackie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben Y laut Verordnung; noch keine Ausgabe erfasst |
| RRS | prefix | letters | powiat ropczycko-sędziszowski | województwo podkarpackie | ja |  |
| YRS | prefix | letters | powiat ropczycko-sędziszowski | województwo podkarpackie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben Y laut Verordnung; noch keine Ausgabe erfasst |
| RZE | prefix | letters | powiat rzeszowski | województwo podkarpackie | ja |  |
| YZE | prefix | letters | powiat rzeszowski | województwo podkarpackie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben Y laut Verordnung; noch keine Ausgabe erfasst |
| RZZ | prefix | letters | powiat rzeszowski | województwo podkarpackie | ja | Bisher nur auf Oldtimerkennzeichen |
| YZZ | prefix | letters | powiat rzeszowski | województwo podkarpackie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben Y laut Verordnung; noch keine Ausgabe erfasst |
| RZR | prefix | letters | powiat rzeszowski | województwo podkarpackie | nein | Zusätzlicher Code laut Verordnung; noch keine Ausgabe erfasst (Reserve) |
| YZR | prefix | letters | powiat rzeszowski | województwo podkarpackie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben Y laut Verordnung; noch keine Ausgabe erfasst |
| RSA | prefix | letters | powiat sanocki | województwo podkarpackie | ja |  |
| YSA | prefix | letters | powiat sanocki | województwo podkarpackie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben Y laut Verordnung; noch keine Ausgabe erfasst |
| RST | prefix | letters | powiat stalowowolski | województwo podkarpackie | ja |  |
| YST | prefix | letters | powiat stalowowolski | województwo podkarpackie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben Y laut Verordnung; noch keine Ausgabe erfasst |
| RSR | prefix | letters | powiat strzyżowski | województwo podkarpackie | ja |  |
| YSR | prefix | letters | powiat strzyżowski | województwo podkarpackie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben Y laut Verordnung; noch keine Ausgabe erfasst |
| RTA | prefix | letters | powiat tarnobrzeski | województwo podkarpackie | ja |  |
| YTA | prefix | letters | powiat tarnobrzeski | województwo podkarpackie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben Y laut Verordnung; noch keine Ausgabe erfasst |
| BI | prefix | letters | Białystok | województwo podlaskie | ja |  |
| BL | prefix | letters | Łomża | województwo podlaskie | ja |  |
| BS | prefix | letters | Suwałki | województwo podlaskie | ja |  |
| BAU | prefix | letters | powiat augustowski | województwo podlaskie | ja |  |
| BIA | prefix | letters | powiat białostocki | województwo podlaskie | ja |  |
| BIB | prefix | letters | powiat białostocki | województwo podlaskie | ja | Bisher nur auf Oldtimerkennzeichen |
| BBI | prefix | letters | powiat bielski | województwo podlaskie | ja |  |
| BGR | prefix | letters | powiat grajewski | województwo podlaskie | ja |  |
| BHA | prefix | letters | powiat hajnowski | województwo podlaskie | ja |  |
| BKL | prefix | letters | powiat kolneński | województwo podlaskie | ja |  |
| BLM | prefix | letters | powiat łomżyński | województwo podlaskie | ja |  |
| BMN | prefix | letters | powiat moniecki | województwo podlaskie | ja |  |
| BSE | prefix | letters | powiat sejneński | województwo podlaskie | ja |  |
| BSI | prefix | letters | powiat siemiatycki | województwo podlaskie | ja |  |
| BSK | prefix | letters | powiat sokólski | województwo podlaskie | ja |  |
| BSU | prefix | letters | powiat suwalski | województwo podlaskie | ja |  |
| BWM | prefix | letters | powiat wysokomazowiecki | województwo podlaskie | ja |  |
| BZA | prefix | letters | powiat zambrowski | województwo podlaskie | ja |  |
| GD | prefix | letters | Gdańsk | województwo pomorskie | ja |  |
| XD | prefix | letters | Gdańsk | województwo pomorskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben X laut Verordnung; noch keine Ausgabe erfasst |
| GA | prefix | letters | Gdynia | województwo pomorskie | ja |  |
| XA | prefix | letters | Gdynia | województwo pomorskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben X laut Verordnung; noch keine Ausgabe erfasst |
| GS | prefix | letters | Słupsk | województwo pomorskie | ja |  |
| XS | prefix | letters | Słupsk | województwo pomorskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben X laut Verordnung; noch keine Ausgabe erfasst |
| GSP | prefix | letters | Sopot | województwo pomorskie | ja | Kreisfreie Stadt mit dreistelligem Code |
| XSP | prefix | letters | Sopot | województwo pomorskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben X laut Verordnung; noch keine Ausgabe erfasst |
| GBY | prefix | letters | powiat bytowski | województwo pomorskie | ja |  |
| XBY | prefix | letters | powiat bytowski | województwo pomorskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben X laut Verordnung; noch keine Ausgabe erfasst |
| GCH | prefix | letters | powiat chojnicki | województwo pomorskie | ja |  |
| XCH | prefix | letters | powiat chojnicki | województwo pomorskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben X laut Verordnung; noch keine Ausgabe erfasst |
| GCZ | prefix | letters | powiat człuchowski | województwo pomorskie | ja |  |
| XCZ | prefix | letters | powiat człuchowski | województwo pomorskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben X laut Verordnung; noch keine Ausgabe erfasst |
| GDA | prefix | letters | powiat gdański | województwo pomorskie | ja |  |
| XDA | prefix | letters | powiat gdański | województwo pomorskie | ja | Bisher nur auf Oldtimerkennzeichen |
| GKA | prefix | letters | powiat kartuski | województwo pomorskie | ja |  |
| XKA | prefix | letters | powiat kartuski | województwo pomorskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben X laut Verordnung; noch keine Ausgabe erfasst |
| GKY | prefix | letters | powiat kartuski | województwo pomorskie | ja | Bisher nur auf Oldtimerkennzeichen |
| XKY | prefix | letters | powiat kartuski | województwo pomorskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben X laut Verordnung; noch keine Ausgabe erfasst |
| GKZ | prefix | letters | powiat kartuski | województwo pomorskie | ja | Bisher nur auf Oldtimerkennzeichen |
| XKZ | prefix | letters | powiat kartuski | województwo pomorskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben X laut Verordnung; noch keine Ausgabe erfasst |
| GKS | prefix | letters | powiat kościerski | województwo pomorskie | ja |  |
| XKS | prefix | letters | powiat kościerski | województwo pomorskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben X laut Verordnung; noch keine Ausgabe erfasst |
| GKW | prefix | letters | powiat kwidzyński | województwo pomorskie | ja |  |
| XKW | prefix | letters | powiat kwidzyński | województwo pomorskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben X laut Verordnung; noch keine Ausgabe erfasst |
| GLE | prefix | letters | powiat lęborski | województwo pomorskie | ja |  |
| XLE | prefix | letters | powiat lęborski | województwo pomorskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben X laut Verordnung; noch keine Ausgabe erfasst |
| GMB | prefix | letters | powiat malborski | województwo pomorskie | ja |  |
| XMB | prefix | letters | powiat malborski | województwo pomorskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben X laut Verordnung; noch keine Ausgabe erfasst |
| GND | prefix | letters | powiat nowodworski | województwo pomorskie | ja |  |
| XND | prefix | letters | powiat nowodworski | województwo pomorskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben X laut Verordnung; noch keine Ausgabe erfasst |
| GPU | prefix | letters | powiat pucki | województwo pomorskie | ja |  |
| XPU | prefix | letters | powiat pucki | województwo pomorskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben X laut Verordnung; noch keine Ausgabe erfasst |
| GSL | prefix | letters | powiat słupski | województwo pomorskie | ja |  |
| XSL | prefix | letters | powiat słupski | województwo pomorskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben X laut Verordnung; noch keine Ausgabe erfasst |
| GST | prefix | letters | powiat starogardzki | województwo pomorskie | ja |  |
| XST | prefix | letters | powiat starogardzki | województwo pomorskie | ja | Bisher nur auf Oldtimerkennzeichen |
| GSZ | prefix | letters | powiat sztumski | województwo pomorskie | ja |  |
| XSZ | prefix | letters | powiat sztumski | województwo pomorskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben X laut Verordnung; noch keine Ausgabe erfasst |
| GTC | prefix | letters | powiat tczewski | województwo pomorskie | ja |  |
| XTC | prefix | letters | powiat tczewski | województwo pomorskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben X laut Verordnung; noch keine Ausgabe erfasst |
| GWE | prefix | letters | powiat wejherowski | województwo pomorskie | ja |  |
| XWE | prefix | letters | powiat wejherowski | województwo pomorskie | ja | Bisher nur auf Oldtimerkennzeichen |
| GWO | prefix | letters | powiat wejherowski | województwo pomorskie | ja | Bisher nur auf Oldtimerkennzeichen |
| XWO | prefix | letters | powiat wejherowski | województwo pomorskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben X laut Verordnung; noch keine Ausgabe erfasst |
| SB | prefix | letters | Bielsko-Biała | województwo śląskie | ja |  |
| IB | prefix | letters | Bielsko-Biała | województwo śląskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben I laut Verordnung; noch keine Ausgabe erfasst |
| SY | prefix | letters | Bytom | województwo śląskie | ja |  |
| IY | prefix | letters | Bytom | województwo śląskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben I laut Verordnung; noch keine Ausgabe erfasst |
| SH | prefix | letters | Chorzów | województwo śląskie | ja |  |
| IH | prefix | letters | Chorzów | województwo śląskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben I laut Verordnung; noch keine Ausgabe erfasst |
| SC | prefix | letters | Częstochowa | województwo śląskie | ja |  |
| IC | prefix | letters | Częstochowa | województwo śląskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben I laut Verordnung; noch keine Ausgabe erfasst |
| SD | prefix | letters | Dąbrowa Górnicza | województwo śląskie | ja |  |
| ID | prefix | letters | Dąbrowa Górnicza | województwo śląskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben I laut Verordnung; noch keine Ausgabe erfasst |
| SG | prefix | letters | Gliwice | województwo śląskie | ja |  |
| IG | prefix | letters | Gliwice | województwo śląskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben I laut Verordnung; noch keine Ausgabe erfasst |
| SJZ | prefix | letters | Jastrzębie-Zdrój | województwo śląskie | ja | Kreisfreie Stadt mit dreistelligem Code |
| IJZ | prefix | letters | Jastrzębie-Zdrój | województwo śląskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben I laut Verordnung; noch keine Ausgabe erfasst |
| SJ | prefix | letters | Jaworzno | województwo śląskie | ja |  |
| IJ | prefix | letters | Jaworzno | województwo śląskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben I laut Verordnung; noch keine Ausgabe erfasst |
| SK | prefix | letters | Katowice | województwo śląskie | ja |  |
| IK | prefix | letters | Katowice | województwo śląskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben I laut Verordnung; noch keine Ausgabe erfasst |
| SM | prefix | letters | Mysłowice | województwo śląskie | ja |  |
| IM | prefix | letters | Mysłowice | województwo śląskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben I laut Verordnung; noch keine Ausgabe erfasst |
| SPI | prefix | letters | Piekary Śląskie | województwo śląskie | ja | Kreisfreie Stadt mit dreistelligem Code |
| IPI | prefix | letters | Piekary Śląskie | województwo śląskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben I laut Verordnung; noch keine Ausgabe erfasst |
| SRS | prefix | letters | Ruda Śląska | województwo śląskie | ja | Nach Einführung von SL nur noch Anhänger, Mopeds und Oldtimer |
| IRS | prefix | letters | Ruda Śląska | województwo śląskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben I laut Verordnung; noch keine Ausgabe erfasst |
| SL | prefix | letters | Ruda Śląska | województwo śląskie | ja | Seit 2001 für Pkw, Motorräder und Traktoren |
| IL | prefix | letters | Ruda Śląska | województwo śląskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben I laut Verordnung; noch keine Ausgabe erfasst |
| SR | prefix | letters | Rybnik | województwo śląskie | ja |  |
| IR | prefix | letters | Rybnik | województwo śląskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben I laut Verordnung; noch keine Ausgabe erfasst |
| SI | prefix | letters | Siemianowice Śląskie | województwo śląskie | ja |  |
| II | prefix | letters | Siemianowice Śląskie | województwo śląskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben I laut Verordnung; noch keine Ausgabe erfasst |
| SO | prefix | letters | Sosnowiec | województwo śląskie | ja |  |
| IO | prefix | letters | Sosnowiec | województwo śląskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben I laut Verordnung; noch keine Ausgabe erfasst |
| SW | prefix | letters | Świętochłowice | województwo śląskie | ja |  |
| IW | prefix | letters | Świętochłowice | województwo śląskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben I laut Verordnung; noch keine Ausgabe erfasst |
| ST | prefix | letters | Tychy | województwo śląskie | ja |  |
| IT | prefix | letters | Tychy | województwo śląskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben I laut Verordnung; noch keine Ausgabe erfasst |
| SZ | prefix | letters | Zabrze | województwo śląskie | ja |  |
| IZ | prefix | letters | Zabrze | województwo śląskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben I laut Verordnung; noch keine Ausgabe erfasst |
| SZO | prefix | letters | Żory | województwo śląskie | ja | Kreisfreie Stadt mit dreistelligem Code |
| IZO | prefix | letters | Żory | województwo śląskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben I laut Verordnung; noch keine Ausgabe erfasst |
| SBE | prefix | letters | powiat będziński | województwo śląskie | ja |  |
| IBE | prefix | letters | powiat będziński | województwo śląskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben I laut Verordnung; noch keine Ausgabe erfasst |
| SE | prefix | letters | powiat będziński | województwo śląskie | ja | Bisher nur auf Oldtimerkennzeichen |
| IE | prefix | letters | powiat będziński | województwo śląskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben I laut Verordnung; noch keine Ausgabe erfasst |
| SBN | prefix | letters | powiat będziński | województwo śląskie | nein | Zusätzlicher Code laut Verordnung; noch keine Ausgabe erfasst (Reserve) |
| IBN | prefix | letters | powiat będziński | województwo śląskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben I laut Verordnung; noch keine Ausgabe erfasst |
| SBI | prefix | letters | powiat bielski | województwo śląskie | ja |  |
| IBI | prefix | letters | powiat bielski | województwo śląskie | ja | Bisher nur auf Oldtimerkennzeichen |
| SCI | prefix | letters | powiat cieszyński | województwo śląskie | ja |  |
| ICI | prefix | letters | powiat cieszyński | województwo śląskie | ja | Bisher nur auf Oldtimerkennzeichen |
| SCN | prefix | letters | powiat cieszyński | województwo śląskie | ja | Bisher nur auf Oldtimerkennzeichen |
| ICN | prefix | letters | powiat cieszyński | województwo śląskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben I laut Verordnung; noch keine Ausgabe erfasst |
| SCZ | prefix | letters | powiat częstochowski | województwo śląskie | ja |  |
| ICZ | prefix | letters | powiat częstochowski | województwo śląskie | ja | In wptr.pl angelegt, noch keine ausgegebene Tafel erfasst |
| SGL | prefix | letters | powiat gliwicki | województwo śląskie | ja |  |
| IGL | prefix | letters | powiat gliwicki | województwo śląskie | ja | Seit Juli 2025 auf Motorradtafeln |
| SKL | prefix | letters | powiat kłobucki | województwo śląskie | ja |  |
| IKL | prefix | letters | powiat kłobucki | województwo śląskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben I laut Verordnung; noch keine Ausgabe erfasst |
| SLU | prefix | letters | powiat lubliniecki | województwo śląskie | ja |  |
| ILU | prefix | letters | powiat lubliniecki | województwo śląskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben I laut Verordnung; noch keine Ausgabe erfasst |
| SMI | prefix | letters | powiat mikołowski | województwo śląskie | ja |  |
| IMI | prefix | letters | powiat mikołowski | województwo śląskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben I laut Verordnung; noch keine Ausgabe erfasst |
| SMY | prefix | letters | powiat myszkowski | województwo śląskie | ja |  |
| IMY | prefix | letters | powiat myszkowski | województwo śląskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben I laut Verordnung; noch keine Ausgabe erfasst |
| SPS | prefix | letters | powiat pszczyński | województwo śląskie | ja |  |
| IPS | prefix | letters | powiat pszczyński | województwo śląskie | ja | Bisher nur auf Oldtimerkennzeichen |
| SRC | prefix | letters | powiat raciborski | województwo śląskie | ja |  |
| IRC | prefix | letters | powiat raciborski | województwo śląskie | ja | Nur für historische Motorräder |
| SRB | prefix | letters | powiat rybnicki | województwo śląskie | ja |  |
| IRB | prefix | letters | powiat rybnicki | województwo śląskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben I laut Verordnung; noch keine Ausgabe erfasst |
| STA | prefix | letters | powiat tarnogórski | województwo śląskie | ja |  |
| ITA | prefix | letters | powiat tarnogórski | województwo śląskie | ja | Bisher nur auf Oldtimerkennzeichen |
| STR | prefix | letters | powiat tarnogórski | województwo śląskie | nein | Zusätzlicher Code laut Verordnung; noch keine Ausgabe erfasst (Reserve) |
| ITR | prefix | letters | powiat tarnogórski | województwo śląskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben I laut Verordnung; noch keine Ausgabe erfasst |
| STN | prefix | letters | powiat tarnogórski | województwo śląskie | nein | Zusätzlicher Code laut Verordnung; noch keine Ausgabe erfasst (Reserve) |
| ITN | prefix | letters | powiat tarnogórski | województwo śląskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben I laut Verordnung; noch keine Ausgabe erfasst |
| SBL | prefix | letters | powiat bieruńsko-lędziński | województwo śląskie | ja |  |
| IBL | prefix | letters | powiat bieruńsko-lędziński | województwo śląskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben I laut Verordnung; noch keine Ausgabe erfasst |
| SWD | prefix | letters | powiat wodzisławski | województwo śląskie | ja |  |
| IWD | prefix | letters | powiat wodzisławski | województwo śląskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben I laut Verordnung; noch keine Ausgabe erfasst |
| SWZ | prefix | letters | powiat wodzisławski | województwo śląskie | nein | Zusätzlicher Code laut Verordnung; noch keine Ausgabe erfasst (Reserve) |
| IWZ | prefix | letters | powiat wodzisławski | województwo śląskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben I laut Verordnung; noch keine Ausgabe erfasst |
| SZA | prefix | letters | powiat zawierciański | województwo śląskie | ja |  |
| IZA | prefix | letters | powiat zawierciański | województwo śląskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben I laut Verordnung; noch keine Ausgabe erfasst |
| SZY | prefix | letters | powiat żywiecki | województwo śląskie | ja |  |
| IZY | prefix | letters | powiat żywiecki | województwo śląskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben I laut Verordnung; noch keine Ausgabe erfasst |
| TK | prefix | letters | Kielce | województwo świętokrzyskie | ja |  |
| TBU | prefix | letters | powiat buski | województwo świętokrzyskie | ja |  |
| TJE | prefix | letters | powiat jędrzejowski | województwo świętokrzyskie | ja |  |
| TKA | prefix | letters | powiat kazimierski | województwo świętokrzyskie | ja |  |
| TKI | prefix | letters | powiat kielecki | województwo świętokrzyskie | ja |  |
| TKC | prefix | letters | powiat kielecki | województwo świętokrzyskie | ja | Bisher nur auf Oldtimerkennzeichen |
| TKM | prefix | letters | powiat kielecki | województwo świętokrzyskie | nein | Zusätzlicher Code laut Verordnung; noch keine Ausgabe erfasst (Reserve) |
| TKP | prefix | letters | powiat kielecki | województwo świętokrzyskie | nein | Zusätzlicher Code laut Verordnung; noch keine Ausgabe erfasst (Reserve) |
| TKN | prefix | letters | powiat konecki | województwo świętokrzyskie | ja |  |
| TOP | prefix | letters | powiat opatowski | województwo świętokrzyskie | ja |  |
| TOS | prefix | letters | powiat ostrowiecki | województwo świętokrzyskie | ja |  |
| TPI | prefix | letters | powiat pińczowski | województwo świętokrzyskie | ja |  |
| TSA | prefix | letters | powiat sandomierski | województwo świętokrzyskie | ja |  |
| TSK | prefix | letters | powiat skarżyski | województwo świętokrzyskie | ja |  |
| TST | prefix | letters | powiat starachowicki | województwo świętokrzyskie | ja |  |
| TSZ | prefix | letters | powiat staszowski | województwo świętokrzyskie | ja |  |
| TLW | prefix | letters | powiat włoszczowski | województwo świętokrzyskie | ja |  |
| NE | prefix | letters | Elbląg | województwo warmińsko-mazurskie | ja |  |
| NO | prefix | letters | Olsztyn | województwo warmińsko-mazurskie | ja |  |
| NBA | prefix | letters | powiat bartoszycki | województwo warmińsko-mazurskie | ja |  |
| NBR | prefix | letters | powiat braniewski | województwo warmińsko-mazurskie | ja |  |
| NDZ | prefix | letters | powiat działdowski | województwo warmińsko-mazurskie | ja |  |
| NEB | prefix | letters | powiat elbląski | województwo warmińsko-mazurskie | ja |  |
| NEL | prefix | letters | powiat ełcki | województwo warmińsko-mazurskie | ja |  |
| NGI | prefix | letters | powiat giżycki | województwo warmińsko-mazurskie | ja |  |
| NIL | prefix | letters | powiat iławski | województwo warmińsko-mazurskie | ja |  |
| NKE | prefix | letters | powiat kętrzyński | województwo warmińsko-mazurskie | ja |  |
| NLI | prefix | letters | powiat lidzbarski | województwo warmińsko-mazurskie | ja |  |
| NMR | prefix | letters | powiat mrągowski | województwo warmińsko-mazurskie | ja |  |
| NNI | prefix | letters | powiat nidzicki | województwo warmińsko-mazurskie | ja |  |
| NNM | prefix | letters | powiat nowomiejski | województwo warmińsko-mazurskie | ja |  |
| NOE | prefix | letters | powiat olecki | województwo warmińsko-mazurskie | ja |  |
| NGO | prefix | letters | powiat gołdapski | województwo warmińsko-mazurskie | ja |  |
| NOL | prefix | letters | powiat olsztyński | województwo warmińsko-mazurskie | ja |  |
| NOZ | prefix | letters | powiat olsztyński | województwo warmińsko-mazurskie | ja | Bisher nur auf Oldtimerkennzeichen |
| NOP | prefix | letters | powiat olsztyński | województwo warmińsko-mazurskie | nein | Zusätzlicher Code laut Verordnung; noch keine Ausgabe erfasst (Reserve) |
| NOS | prefix | letters | powiat ostródzki | województwo warmińsko-mazurskie | ja |  |
| NOT | prefix | letters | powiat ostródzki | województwo warmińsko-mazurskie | ja | Nur für historische Mopeds |
| NOX | prefix | letters | powiat ostródzki | województwo warmińsko-mazurskie | nein | Zusätzlicher Code laut Verordnung; noch keine Ausgabe erfasst (Reserve) |
| NPI | prefix | letters | powiat piski | województwo warmińsko-mazurskie | ja |  |
| NSZ | prefix | letters | powiat szczycieński | województwo warmińsko-mazurskie | ja |  |
| NWE | prefix | letters | powiat węgorzewski | województwo warmińsko-mazurskie | ja |  |
| PK | prefix | letters | Kalisz | województwo wielkopolskie | ja |  |
| MK | prefix | letters | Kalisz | województwo wielkopolskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben M laut Verordnung; noch keine Ausgabe erfasst |
| PA | prefix | letters | Kalisz | województwo wielkopolskie | nein | Zusätzlicher Code laut Verordnung; noch keine Ausgabe erfasst (Reserve) |
| MA | prefix | letters | Kalisz | województwo wielkopolskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben M laut Verordnung; noch keine Ausgabe erfasst |
| PKO | prefix | letters | Konin | województwo wielkopolskie | ja | Älterer Code von Konin, neben PN |
| MKO | prefix | letters | Konin | województwo wielkopolskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben M laut Verordnung; noch keine Ausgabe erfasst |
| PN | prefix | letters | Konin | województwo wielkopolskie | ja |  |
| MN | prefix | letters | Konin | województwo wielkopolskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben M laut Verordnung; noch keine Ausgabe erfasst |
| PL | prefix | letters | Leszno | województwo wielkopolskie | ja |  |
| ML | prefix | letters | Leszno | województwo wielkopolskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben M laut Verordnung; noch keine Ausgabe erfasst |
| PO | prefix | letters | Poznań | województwo wielkopolskie | ja |  |
| MO | prefix | letters | Poznań | województwo wielkopolskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben M laut Verordnung; noch keine Ausgabe erfasst |
| PY | prefix | letters | Poznań | województwo wielkopolskie | ja | Seit März 2022 für alle Fahrzeugarten möglich |
| MY | prefix | letters | Poznań | województwo wielkopolskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben M laut Verordnung; noch keine Ausgabe erfasst |
| PX | prefix | letters | Poznań | województwo wielkopolskie | nein | Zusätzlicher Code laut Verordnung; noch keine Ausgabe erfasst (Reserve) |
| MX | prefix | letters | Poznań | województwo wielkopolskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben M laut Verordnung; noch keine Ausgabe erfasst |
| PCH | prefix | letters | powiat chodzieski | województwo wielkopolskie | ja |  |
| MCH | prefix | letters | powiat chodzieski | województwo wielkopolskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben M laut Verordnung; noch keine Ausgabe erfasst |
| PCT | prefix | letters | powiat czarnkowsko-trzcianecki | województwo wielkopolskie | ja |  |
| MCT | prefix | letters | powiat czarnkowsko-trzcianecki | województwo wielkopolskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben M laut Verordnung; noch keine Ausgabe erfasst |
| PGN | prefix | letters | powiat gnieźnieński | województwo wielkopolskie | ja |  |
| MGN | prefix | letters | powiat gnieźnieński | województwo wielkopolskie | ja | In wptr.pl angelegt, noch keine ausgegebene Tafel erfasst |
| PGS | prefix | letters | powiat gostyński | województwo wielkopolskie | ja |  |
| MGS | prefix | letters | powiat gostyński | województwo wielkopolskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben M laut Verordnung; noch keine Ausgabe erfasst |
| PGO | prefix | letters | powiat grodziski | województwo wielkopolskie | ja |  |
| MGO | prefix | letters | powiat grodziski | województwo wielkopolskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben M laut Verordnung; noch keine Ausgabe erfasst |
| PJA | prefix | letters | powiat jarociński | województwo wielkopolskie | ja |  |
| MJA | prefix | letters | powiat jarociński | województwo wielkopolskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben M laut Verordnung; noch keine Ausgabe erfasst |
| PKA | prefix | letters | powiat kaliski | województwo wielkopolskie | ja |  |
| MKA | prefix | letters | powiat kaliski | województwo wielkopolskie | ja | In wptr.pl angelegt, noch keine ausgegebene Tafel erfasst |
| PKE | prefix | letters | powiat kępiński | województwo wielkopolskie | ja |  |
| MKE | prefix | letters | powiat kępiński | województwo wielkopolskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben M laut Verordnung; noch keine Ausgabe erfasst |
| PKL | prefix | letters | powiat kolski | województwo wielkopolskie | ja |  |
| MKL | prefix | letters | powiat kolski | województwo wielkopolskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben M laut Verordnung; noch keine Ausgabe erfasst |
| PKN | prefix | letters | powiat koniński | województwo wielkopolskie | ja |  |
| MKN | prefix | letters | powiat koniński | województwo wielkopolskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben M laut Verordnung; noch keine Ausgabe erfasst |
| PKS | prefix | letters | powiat kościański | województwo wielkopolskie | ja |  |
| MKS | prefix | letters | powiat kościański | województwo wielkopolskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben M laut Verordnung; noch keine Ausgabe erfasst |
| PKR | prefix | letters | powiat krotoszyński | województwo wielkopolskie | ja |  |
| MKR | prefix | letters | powiat krotoszyński | województwo wielkopolskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben M laut Verordnung; noch keine Ausgabe erfasst |
| PLE | prefix | letters | powiat leszczyński | województwo wielkopolskie | ja |  |
| MLE | prefix | letters | powiat leszczyński | województwo wielkopolskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben M laut Verordnung; noch keine Ausgabe erfasst |
| PMI | prefix | letters | powiat międzychodzki | województwo wielkopolskie | ja |  |
| MMI | prefix | letters | powiat międzychodzki | województwo wielkopolskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben M laut Verordnung; noch keine Ausgabe erfasst |
| PNT | prefix | letters | powiat nowotomyski | województwo wielkopolskie | ja |  |
| MNT | prefix | letters | powiat nowotomyski | województwo wielkopolskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben M laut Verordnung; noch keine Ausgabe erfasst |
| POB | prefix | letters | powiat obornicki | województwo wielkopolskie | ja |  |
| MOB | prefix | letters | powiat obornicki | województwo wielkopolskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben M laut Verordnung; noch keine Ausgabe erfasst |
| POS | prefix | letters | powiat ostrowski | województwo wielkopolskie | ja |  |
| MOS | prefix | letters | powiat ostrowski | województwo wielkopolskie | ja | In wptr.pl angelegt, noch keine ausgegebene Tafel erfasst |
| POT | prefix | letters | powiat ostrzeszowski | województwo wielkopolskie | ja |  |
| MOT | prefix | letters | powiat ostrzeszowski | województwo wielkopolskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben M laut Verordnung; noch keine Ausgabe erfasst |
| PP | prefix | letters | powiat pilski | województwo wielkopolskie | ja |  |
| MP | prefix | letters | powiat pilski | województwo wielkopolskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben M laut Verordnung; noch keine Ausgabe erfasst |
| PPL | prefix | letters | powiat pleszewski | województwo wielkopolskie | ja |  |
| MPL | prefix | letters | powiat pleszewski | województwo wielkopolskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben M laut Verordnung; noch keine Ausgabe erfasst |
| POZ | prefix | letters | powiat poznański | województwo wielkopolskie | ja | Neben PZ; nur noch Mopeds und Oldtimer |
| MOZ | prefix | letters | powiat poznański | województwo wielkopolskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben M laut Verordnung; noch keine Ausgabe erfasst |
| PZ | prefix | letters | powiat poznański | województwo wielkopolskie | ja |  |
| MZ | prefix | letters | powiat poznański | województwo wielkopolskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben M laut Verordnung; noch keine Ausgabe erfasst |
| PRA | prefix | letters | powiat rawicki | województwo wielkopolskie | ja |  |
| MRA | prefix | letters | powiat rawicki | województwo wielkopolskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben M laut Verordnung; noch keine Ausgabe erfasst |
| PSL | prefix | letters | powiat słupecki | województwo wielkopolskie | ja |  |
| MSL | prefix | letters | powiat słupecki | województwo wielkopolskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben M laut Verordnung; noch keine Ausgabe erfasst |
| PSZ | prefix | letters | powiat szamotulski | województwo wielkopolskie | ja |  |
| MSZ | prefix | letters | powiat szamotulski | województwo wielkopolskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben M laut Verordnung; noch keine Ausgabe erfasst |
| PSR | prefix | letters | powiat średzki | województwo wielkopolskie | ja |  |
| MSR | prefix | letters | powiat średzki | województwo wielkopolskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben M laut Verordnung; noch keine Ausgabe erfasst |
| PSE | prefix | letters | powiat śremski | województwo wielkopolskie | ja |  |
| MSE | prefix | letters | powiat śremski | województwo wielkopolskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben M laut Verordnung; noch keine Ausgabe erfasst |
| PTU | prefix | letters | powiat turecki | województwo wielkopolskie | ja |  |
| MTU | prefix | letters | powiat turecki | województwo wielkopolskie | ja | Seit 2023 für Motorräder und Mopeds |
| PWA | prefix | letters | powiat wągrowiecki | województwo wielkopolskie | ja |  |
| MWA | prefix | letters | powiat wągrowiecki | województwo wielkopolskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben M laut Verordnung; noch keine Ausgabe erfasst |
| PWL | prefix | letters | powiat wolsztyński | województwo wielkopolskie | ja |  |
| MWL | prefix | letters | powiat wolsztyński | województwo wielkopolskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben M laut Verordnung; noch keine Ausgabe erfasst |
| PWR | prefix | letters | powiat wrzesiński | województwo wielkopolskie | ja |  |
| MWR | prefix | letters | powiat wrzesiński | województwo wielkopolskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben M laut Verordnung; noch keine Ausgabe erfasst |
| PZL | prefix | letters | powiat złotowski | województwo wielkopolskie | ja |  |
| MZL | prefix | letters | powiat złotowski | województwo wielkopolskie | nein | Reserve mit zweitem Woiwodschaftsbuchstaben M laut Verordnung; noch keine Ausgabe erfasst |
| ZK | prefix | letters | Koszalin | województwo zachodniopomorskie | ja |  |
| ZS | prefix | letters | Szczecin | województwo zachodniopomorskie | ja |  |
| ZZ | prefix | letters | Szczecin | województwo zachodniopomorskie | nein | Zusätzlicher Code laut Verordnung; noch keine Ausgabe erfasst (Reserve) |
| ZSW | prefix | letters | Świnoujście | województwo zachodniopomorskie | ja | Kreisfreie Stadt mit dreistelligem Code |
| ZBI | prefix | letters | powiat białogardzki | województwo zachodniopomorskie | ja |  |
| ZCH | prefix | letters | powiat choszczeński | województwo zachodniopomorskie | ja |  |
| ZDR | prefix | letters | powiat drawski | województwo zachodniopomorskie | ja |  |
| ZGL | prefix | letters | powiat goleniowski | województwo zachodniopomorskie | ja |  |
| ZGY | prefix | letters | powiat gryficki | województwo zachodniopomorskie | ja |  |
| ZGR | prefix | letters | powiat gryfiński | województwo zachodniopomorskie | ja |  |
| ZKA | prefix | letters | powiat kamieński | województwo zachodniopomorskie | ja |  |
| ZKL | prefix | letters | powiat kołobrzeski | województwo zachodniopomorskie | ja |  |
| ZKO | prefix | letters | powiat koszaliński | województwo zachodniopomorskie | ja |  |
| ZLO | prefix | letters | powiat łobeski | województwo zachodniopomorskie | ja |  |
| ZMY | prefix | letters | powiat myśliborski | województwo zachodniopomorskie | ja |  |
| ZPL | prefix | letters | powiat policki | województwo zachodniopomorskie | ja |  |
| ZPY | prefix | letters | powiat pyrzycki | województwo zachodniopomorskie | ja |  |
| ZSL | prefix | letters | powiat sławieński | województwo zachodniopomorskie | ja |  |
| ZST | prefix | letters | powiat stargardzki | województwo zachodniopomorskie | ja |  |
| ZSZ | prefix | letters | powiat szczecinecki | województwo zachodniopomorskie | ja |  |
| ZSD | prefix | letters | powiat świdwiński | województwo zachodniopomorskie | ja |  |
| ZWA | prefix | letters | powiat wałecki | województwo zachodniopomorskie | ja |  |
| STY | prefix | letters | powiat tyski | województwo śląskie | nein | Historisch bis 2001; Nachfolger powiat bieruńsko-lędziński (SBL) |
| NOG | prefix | letters | powiat olecko-gołdapski | województwo warmińsko-mazurskie | nein | Historisch 1999–2001; Landkreis in olecki (NOE) und gołdapski (NGO) geteilt |
| DB | prefix | letters | powiat wałbrzyski | województwo dolnośląskie | nein | Historisch 2003–2012, als Wałbrzych zum powiat gehörte; DB heute Stadt Wałbrzych |
| BP | prefix | letters | województwo bialskopodlaskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| BA | prefix | letters | województwo bialskopodlaskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| BK | prefix | letters | województwo białostockie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| BT | prefix | letters | województwo białostockie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| BI | prefix | letters | województwo białostockie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| BB | prefix | letters | województwo bielskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| BL | prefix | letters | województwo bielskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| BO | prefix | letters | województwo bielskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| BY | prefix | letters | województwo bydgoskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| BG | prefix | letters | województwo bydgoskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| BD | prefix | letters | województwo bydgoskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| BC | prefix | letters | województwo bydgoskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| CH | prefix | letters | województwo chełmskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| CM | prefix | letters | województwo chełmskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| CU | prefix | letters | województwo chełmskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| CI | prefix | letters | województwo ciechanowskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| CN | prefix | letters | województwo ciechanowskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| CA | prefix | letters | województwo ciechanowskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| CZ | prefix | letters | województwo częstochowskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| CE | prefix | letters | województwo częstochowskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| EL | prefix | letters | województwo elbląskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| EG | prefix | letters | województwo elbląskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| GD | prefix | letters | województwo gdańskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| GK | prefix | letters | województwo gdańskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| GA | prefix | letters | województwo gdańskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| GN | prefix | letters | województwo gdańskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| GO | prefix | letters | województwo gorzowskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| GW | prefix | letters | województwo gorzowskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| JG | prefix | letters | województwo jeleniogórskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| JE | prefix | letters | województwo jeleniogórskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| JA | prefix | letters | województwo jeleniogórskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| KL | prefix | letters | województwo kaliskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| KZ | prefix | letters | województwo kaliskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| KP | prefix | letters | województwo kaliskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| KA | prefix | letters | województwo katowickie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| KT | prefix | letters | województwo katowickie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| KB | prefix | letters | województwo katowickie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| KC | prefix | letters | województwo katowickie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| KD | prefix | letters | województwo katowickie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| KX | prefix | letters | województwo katowickie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| KI | prefix | letters | województwo kieleckie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| KE | prefix | letters | województwo kieleckie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| KJ | prefix | letters | województwo kieleckie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| KN | prefix | letters | województwo konińskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| KM | prefix | letters | województwo konińskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| KO | prefix | letters | województwo koszalińskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| KG | prefix | letters | województwo koszalińskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| KR | prefix | letters | województwo krakowskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| KK | prefix | letters | województwo krakowskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| KW | prefix | letters | województwo krakowskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| KV | prefix | letters | województwo krakowskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| KS | prefix | letters | województwo krośnieńskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| KU | prefix | letters | województwo krośnieńskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| KH | prefix | letters | województwo krośnieńskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| LG | prefix | letters | województwo legnickie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| LC | prefix | letters | województwo legnickie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| LI | prefix | letters | województwo legnickie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| LE | prefix | letters | województwo leszczyńskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| LS | prefix | letters | województwo leszczyńskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| LN | prefix | letters | województwo leszczyńskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| LU | prefix | letters | województwo lubelskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| LL | prefix | letters | województwo lubelskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| LB | prefix | letters | województwo lubelskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| LO | prefix | letters | województwo łomżyńskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| LM | prefix | letters | województwo łomżyńskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| LA | prefix | letters | województwo łomżyńskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| LD | prefix | letters | województwo łódzkie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| LZ | prefix | letters | województwo łódzkie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| LF | prefix | letters | województwo łódzkie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| LW | prefix | letters | województwo łódzkie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| NS | prefix | letters | województwo nowosądeckie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| NO | prefix | letters | województwo nowosądeckie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| NA | prefix | letters | województwo nowosądeckie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| OL | prefix | letters | województwo olsztyńskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| ON | prefix | letters | województwo olsztyńskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| OT | prefix | letters | województwo olsztyńskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| OP | prefix | letters | województwo opolskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| OE | prefix | letters | województwo opolskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| OD | prefix | letters | województwo opolskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| OS | prefix | letters | województwo ostrołęckie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| OK | prefix | letters | województwo ostrołęckie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| PI | prefix | letters | województwo pilskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| PA | prefix | letters | województwo pilskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| PY | prefix | letters | województwo pilskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| PT | prefix | letters | województwo piotrkowskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| PK | prefix | letters | województwo piotrkowskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| PU | prefix | letters | województwo piotrkowskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| PL | prefix | letters | województwo płockie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| PC | prefix | letters | województwo płockie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| PB | prefix | letters | województwo płockie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| PO | prefix | letters | województwo poznańskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| PN | prefix | letters | województwo poznańskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| PZ | prefix | letters | województwo poznańskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| PW | prefix | letters | województwo poznańskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| PR | prefix | letters | województwo przemyskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| PM | prefix | letters | województwo przemyskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| RA | prefix | letters | województwo radomskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| RO | prefix | letters | województwo radomskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| RD | prefix | letters | województwo radomskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| RZ | prefix | letters | województwo rzeszowskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| RE | prefix | letters | województwo rzeszowskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| RW | prefix | letters | województwo rzeszowskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| SE | prefix | letters | województwo siedleckie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| SD | prefix | letters | województwo siedleckie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| ST | prefix | letters | województwo siedleckie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| SI | prefix | letters | województwo sieradzkie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| SA | prefix | letters | województwo sieradzkie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| SK | prefix | letters | województwo skierniewickie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| SN | prefix | letters | województwo skierniewickie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| SL | prefix | letters | województwo słupskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| SP | prefix | letters | województwo słupskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| SG | prefix | letters | województwo słupskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| SU | prefix | letters | województwo suwalskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| SW | prefix | letters | województwo suwalskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| SZ | prefix | letters | województwo szczecińskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| SC | prefix | letters | województwo szczecińskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| SM | prefix | letters | województwo szczecińskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| TG | prefix | letters | województwo tarnobrzeskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| TB | prefix | letters | województwo tarnobrzeskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| TA | prefix | letters | województwo tarnowskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| TN | prefix | letters | województwo tarnowskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| TO | prefix | letters | województwo toruńskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| TU | prefix | letters | województwo toruńskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| TY | prefix | letters | województwo toruńskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| WB | prefix | letters | województwo wałbrzyskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| WY | prefix | letters | województwo wałbrzyskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| WH | prefix | letters | województwo wałbrzyskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| WA | prefix | letters | województwo warszawskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| WS | prefix | letters | województwo warszawskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| WI | prefix | letters | województwo warszawskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| WU | prefix | letters | województwo warszawskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| WG | prefix | letters | województwo warszawskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| WF | prefix | letters | województwo warszawskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| WX | prefix | letters | województwo warszawskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| WZ | prefix | letters | województwo warszawskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| WT | prefix | letters | województwo warszawskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| WP | prefix | letters | województwo warszawskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| WL | prefix | letters | województwo włocławskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| WK | prefix | letters | województwo włocławskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| WE | prefix | letters | województwo włocławskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| WR | prefix | letters | województwo wrocławskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| WO | prefix | letters | województwo wrocławskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| WC | prefix | letters | województwo wrocławskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| WW | prefix | letters | województwo wrocławskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| ZA | prefix | letters | województwo zamojskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| ZM | prefix | letters | województwo zamojskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| ZG | prefix | letters | województwo zielonogórskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| ZE | prefix | letters | województwo zielonogórskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
| ZN | prefix | letters | województwo zielonogórskie | Polen | nein | Historisch 1976–2000 (schwarze Tafel, weiterhin gültig): erste zwei von drei Buchstaben |
