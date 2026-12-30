# Deutschland (DE)

## System

- Das Unterscheidungszeichen (1–3 Buchstaben, auch mit Ä, Ö, Ü) steht vorn und bezeichnet den Zulassungsbezirk (Landkreis oder kreisfreie Stadt).
- Seit dem 1. November 2012 kann ein Bezirk mehrere Zeichen ausgeben (Kennzeichenliberalisierung, "Altkennzeichen"). Ein Zeichen kann auch zu mehreren Bezirken gehören.

## Stand der Daten

769 Zeichen: 714 aktiv, 55 nicht aktiv.

- Nicht aktiv: 52 laut KBA auslaufende Zeichen sowie OVP, UER und WBG (laut KBA festgelegt, aber nicht ausgegeben; OVP und UER laufen dadurch faktisch ebenfalls aus).
- 28 aktive Zeichen laufen zusätzlich in einem früheren Kreis aus (z. B. AM, C, L, HZ). Das steht in `notes`.

## Modellierung

- Ein Objekt pro Zeichen. Mehrere Bezirke stehen in `region_name` mit " / " getrennt, bei BK auch zwei Länder in `parent_region`.
- Frühere Aufhebungen eines heute noch aktiven Zeichens in einzelnen Altkreisen (außer den vom KBA genannten) sind nicht erfasst.

## Sonderfälle

- SNH: seit 01.10.2026 wieder aktiv (in der KBA-Liste vom 16.04.2026 noch auslaufend).
- VIB: Landkreis Mühldorf a.Inn ergänzt (Ausgabe seit 02.01.2019 belegt, fehlt in der KBA-Liste).
- MU (Landkreis München, seit 19.01.2026) und MUC (Stadt München) sind neue Kürzel.
- BU, SPR, NRÜ: Rückkehr in der Region Hannover für 2027 angekündigt, noch `is_active: false`.

## Ausgeschlossen

- Bundes-, Landes-, Polizei-, Militär- und Diplomatenkennzeichen (BD, BP, BW, BWL, BYL, BBL, HEL, LSA, LSN, MVL, NL, NRW, RPL, SAL, SH, THL, THW, X, Y, 0).
- ROH (Rotenburg in Hannover): 1995 vollständig umgetauscht.
- Kennzeichen vor 1956 und DDR-Kennzeichen.
- "AG": leerer Eintrag in einer Wikipedia-Liste, ohne Beleg.

## Lücken

- Die neueste KBA-Liste (Stand 05.12.2026) war nicht vollständig abrufbar. Verwendet wurde der Text der Ausgabe vom 16.04.2026; nur der Abschnitt A wurde mit der Fassung vom 05.12.2026 verglichen (identisch).
- Daten zu Wiedereinführung und Aufhebung sowie "Abgeleitet von" stammen nur aus Wikipedia.
