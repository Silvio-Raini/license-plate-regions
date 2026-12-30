# Myanmar (MM)

## Aktuelles System
Zulassung durch die Road Transport Administration Department. Seit dem 1.7.2021 steht in der oberen Zeile ein dreibuchstabiger Regionscode, ein Bindestrich und die Township-Nummer, zum Beispiel YGN-38. Darunter folgen Seriennummer und Fahrzeugbezeichnung. Lateinische Regionscodes gelten seit September 2013; von 2013 bis 2021 ohne Township-Nummer. Es gibt 15 Regionscodes: sieben Regionen, sieben Staaten und Naypyidaw.

## Datensatz
- 15 Regionscodes, `position: prefix`, `code_type: letters`.
- 330 Township-Codes, Bereiche laut Wikipedia und den Township-Listen: AYY 1–26, BGO 1–28, CHN 1–9, KYH 1–7, KCN 1–18, KYN 1–7, MGY 1–25, MDY 1–28, MON 1–10, NPW 1–8, RKE 1–17, SGG 1–37, SHN 1–55, TNI 1–10, YGN 1–45. `position: prefix`, `code_type: alphanumeric`.
- `parent_region` der Regionscodes ist "Myanmar"; bei den Township-Codes die Region bzw. der Staat.
- Naypyidaw: NPW. OpenVan nennt daneben NPT; Wikipedia, globallicenseplates und die Township-Listen verwenden NPW.

## Listenkorrekturen
- BGO wurde in den Township-Listen teilweise als BG0 gedruckt. Übernommen ist BGO.
- MGY-16 Salin: beide Listen drucken MGY-15; die Ordnungszahl ist 16, der nächste Code MGY-17.
- AYY-23 Myanaung: beide Listen drucken AYY32; die Ordnungszahl ist 23, die Nachbarn sind AYY-22 und AYY-24.
- SHN-4 steht in der Liste als ခင်ချို. City Population nennt die Township Nawnghkio mit နောင်ချို. Die Gleichsetzung ist nicht belegt; `region_name` wiederholt den Code.

## Nicht erfasst
- Diplomaten (CD), Vereinte Nationen (UN), andere internationale Organisationen (IO), religiöse Serien RLG und Leichenwagen HSE.
- Wa-State-Schilder, die mit W beginnen und ein eigenes Design haben.
- Serienbuchstaben und Farben der Fahrzeugklasse.

## Lücken
- 1999–2013: Schilder in birmanischer Schrift. OpenVan sagt, der Regionsname stand auf dem Schild. Eine vollständige Liste der damaligen Schildzeichen fand sich nicht.
- Die Township-Liste vom 1.7.2021 ist als Vorschlag überschrieben. Die Wikipedia-Beispiele und die Liste vom 12.2.2023 stimmen für die übrigen Regionen überein. Die Liste von 2023 lässt Shan und Tanintharyi weg; dafür gibt es nur die Liste von 2021.
- YGN-6 Hlaingthaya: seit 2020 in East und West geteilt. Die Schildlisten und die Yangon-Regierungsseite führen den ungeteilten Namen. Eigene Schildcodes fehlen.
- YGN-37 Seikkan: Wikipedia nennt die Auflösung 2020. Die Schildlisten und die Yangon-Regierungsseite führen den Namen weiter.
- Einige Township-Namen weichen in der Schildliste von der Verwaltungsschreibweise ab; die Abweichungen stehen in `notes`.
