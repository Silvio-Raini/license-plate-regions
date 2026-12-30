# Thailand (TH)

## Aktuelles System
Zulassung durch das Department of Land Transport. Pkw: Serienbuchstaben und bis zu vier Ziffern, darunter der voll ausgeschriebene Provinzname in Thaischrift; beim Motorrad steht er in der mittleren Zeile. Bus- und Lkw-Schilder tragen zusätzlich "THAILAND" und einen Zahlencode der Provinz.

## Datensatz
- 77 Provinznamen (76 Provinzen und Bangkok) plus Betong (Distrikt in Yala), `position: suffix` (unter der Nummer; die vier erlaubten Werte kennen kein "unten").
- 77 Zahlencodes für Bus/Lkw, `position: embedded`. Betong hat keinen Zahlencode.
- 3 belegte historische Abkürzungen.
- `parent_region` ist "Thailand" (keine Verwaltungsebene über der Provinz); bei Betong die Provinz Yala.

## Sonderfälle
- Die Serienbuchstaben bezeichnen die Fahrzeugklasse, nicht die Region, und sind nicht erfasst.
- Die Zahlencodes sind nicht mit ISO 3166-2:TH bzw. den Codes des Innenministeriums identisch.
- Auslandsschilder (lateinische Umschrift mit "THAILAND") zeigen den Provinz-Zahlencode unten rechts.

## Lücken
- Provinzabkürzungen vor 1975: belegt ist nur ก.ท.; eine vollständige Liste der damals auf Schildern verwendeten Abkürzungen fand sich nicht.
- 1997 bis 1998 waren abgekürzte Provinznamen in Gebrauch; belegt sind nur die Beispiele กทม und ชม.
- Zahlencodes: zweite Quelle ist eine Beobachtung von 2009 (Fuller). Für Bueng Kan (38, seit 2011) gibt es nur eine Schildquelle; das GPS-System der DLT nutzt eine andere, dreistellige Zählung (dort 309).
