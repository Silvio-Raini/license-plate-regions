# IE (Irland)

91 Einträge: 31 aktiv, 60 historisch.

## Aktuelles System
- Seit 2013 `261-D-12345` (Jahr, Halbjahr, Kürzel, laufende Nummer), davor ab 1987 `87-D-12345`. Kürzel steht in der Mitte (`embedded`).
- 26 aktuelle Kürzel. Auf dem Schild steht zusätzlich der irische Name (in `notes`).
- LK, TN, TS, WD: 2014 abgeschafft, werden aber für Importe mit Erstzulassung bis 2013 weiter vergeben, deshalb `is_active: true`.
- `parent_region` = historische Provinz (Leinster, Munster, Connacht, Ulster).

## Vor 1987
- 60 historische Kürzel nach britischem Schema (`IF 1234`, `AIF 123`, `123 AIF`). Position `embedded`, beim Einbuchstaben-Kürzel Z `prefix`.
- Grundlage: S.I. 14/1958 (amtlich) plus die 1982–1985 ergänzten SI, ZG, ZS, IV, IS, GI (Wikipedia, dereklehane.ie).
- Jahreszahlen in `notes` geben den ungefähren Beginn an.
- ZX gehört laut S.I. 14/1958 zu Kerry (oldclassiccar.co.uk nennt abweichend Kildare).
- ZV ist heute landesweit für Fahrzeuge über 30 Jahre wählbar (`is_active: true`).

## Nicht enthalten
- ZZ (temporäre Zulassung, ohne Ortsbezug), Händlerkennzeichen, CD.
- Nordirische Kürzel stehen in GB.json.
