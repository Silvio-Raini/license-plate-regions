# Vietnam (VN)

## Aktuelles System
Zulassung durch das Ministerium für öffentliche Sicherheit. Die ersten zwei Ziffern der Kennung sind der Provinz- bzw. Stadtcode (`position: prefix`, `code_type: numbers`). Seit dem 1.7.2025 gibt es 34 Provinzen und zentral verwaltete Städte; die Codes der zusammengelegten Einheiten bleiben gültig und werden weiter vergeben (Thông tư 51/2025/TT-BCA). Zuerst wird der Code der Einheit vergeben, die ihren Namen behalten hat, danach die übrigen Codes von niedrig nach hoch. Ausnahme: An Giang vergibt zuerst 68.

## Datensatz
- 80 aktive geografische Codes (11–99 ohne 13, 42, 44, 45, 46, 80, 87, 91, 96).
- 30 historische Zuordnungen derselben Codes zu den Provinzen vor dem 1.7.2025 (`is_active: false`).
- 13: historisch Hà Bắc bis 1997, danach nicht mehr neu vergeben.
- 33: historisch Hà Tây bis zur Eingliederung nach Hà Nội 2008; der Code bleibt aktiv für Hà Nội.
- 75: Die Regierungsmitteilung vom 9.7.2025 nennt noch Thừa Thiên Huế. Die spätere Wiedergabe von Thông tư 51/2025/TT-BCA nennt TP Huế. Im Datensatz steht für den aktiven Code Huế; der historische Eintrag bleibt Thừa Thiên Huế.

## Nicht erfasst
- 80: Zentrale Behörden, nicht geografisch.
- Militärkennzeichen (Buchstabenpaare wie AA, KA), Diplomaten- und Ausländerkennzeichen (NG, QT, NN, CV) sowie die Sonderserien LD, DA, HC und KT.
- Reservierte, nie vergebene Codes 42, 44, 45, 46, 87, 91, 96.

## Lücken
- Französische Kolonialzeit: Regionalcodes aus einem oder zwei Buchstaben; eine vollständige Liste fand sich nicht.
- 1978–1984: Kennzeichen mit Ziffern und drei Buchstaben des Stadtnamens; eine vollständige Liste der Buchstabencodes fand sich nicht.
- Ob 48 vor der Gründung von Đắk Nông (2004) bereits Bình Thuận bezeichnete, und ob 27 vor der Gründung von Điện Biên zu Lai Châu gehörte, ist nur in einer älteren Sammlerliste angedeutet und nicht übernommen.
- Die Angabe, der seit 2014 Hà Nội zugeteilte Code 40 sei früher ein Code von Hà Tây gewesen, widerspricht der amtlichen Zuordnung von 33 zu Hà Tây und wurde nicht übernommen.
