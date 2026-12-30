# Indien (IN)

- Kontinent: Asien
- Einträge: 1.793 (1.349 aktiv, 444 nicht aktiv)
- Daten: [`IN.json`](../../data/countries/IN.json)
- Hinweise: [`IN.md`](../../notes/IN.md)
- Quellen: [`IN.md`](../../sources/IN.md)

## Weitere Informationen

# Indien (IN)

## Aktuelles System
Seit 1. Juli 1989: zwei Buchstaben für Staat oder Unionsterritorium, dann die Nummer des Regional Transport Office, Serienbuchstaben und eine vierstellige Zahl. Beispiel auf dem Schild: `MH 12 AB 1234`. Delhi schreibt die Amtsnummer ohne führende Null (`DL 1`). Andhra Pradesh vergibt seit 2019 landesweit `AP 39` und seit 2023 zusätzlich `AP 40`.

`code` ist die Zeichenfolge auf dem Schild mit Leerzeichen zwischen Buchstaben und Amtsnummer. `parent_region` der Staatscodes ist „Indien“, bei den Amtscodes der Staat oder das Unionsterritorium.

## Datensatz
- Aktuelle und frühere Zwei-Buchstaben-Codes der Staaten und Unionsterritorien.
- RTO-Codes aus der englischen Wikipedia-Liste, abgeglichen mit trafficchallan und vehiclesdb.
- Ausgelaufen unter anderem: Distriktcodes von Andhra Pradesh bis 2019, `TS`-Ämter bis März 2024, `OR`-Ämter bis 2012, `UA`-Ämter bis 2007, `DN 09`, `JK 07` und `JK 10`, `GA 01`/`GA 02`, `TN 27`, eingestellte Westbengalen-Serien, `UP 01` bis `UP 10`.
- Historische Zwei-Buchstaben-Codes vor 1989. Historische Drei-Buchstaben-Codes nur für Rajasthan und Kerala, soweit Wikipedia sie vollständig auflistet.

## Nicht erfasst
Bharat-Serie (`BH`), Vintage-Serie (`VA`), Militär, Diplomaten, Polizei, Gouverneur und reine Regierungs- oder Staatsverkehrsserien (`CG 01`–`CG 03`, `MP 01`–`MP 03`, `ML 01`/`ML 02`, `AS 20`/`AS 30`, `KL 15`/`KL 90`/`KL 99`, `NL 09`/`NL 10`, `AP 18`). Ebenfalls weggelassen: `HR 70` (VIP- und Sondernummern), `HR 99` (vorläufige Nummern), `PB 01` (Mietwagen und Taxis), `KA 09` (nur Nutzfahrzeuge), nicht vergebene `GJ 28`/`GJ 29`, reserviertes `TG 14`.

## Lücken
- Die englische Wikipedia-Liste der RTO-Distrikte enthält Andaman und Nicobar nicht. `AN 01` und `AN 02` stammen aus der Hindi-Wikipedia bzw. aus Verzeichnissen.
- `DL 14`, `AS 28` und `ML 11` fehlen in der englischen Wikipedia-Liste und sind über Zweitquellen aufgenommen.
- Nur auf vehiclesdb mit „status not known“, nicht übernommen: unter anderem `AR 18`, `AR 21`, `AR 23`–`AR 26`, `AS 35`–`AS 37`, `ML 03` und weitere Manipur-Codes.
- Madhya Pradesh: Wikipedia listet `MP 23`–`MP 27`, `MP 29` und `MP 55`–`MP 59` nicht.
- Himachal-Untercodes der Form `HP 08AA` sind enthalten, weil Wikipedia sie als eigene Amtscodes führt.
- Vollständige Drei-Buchstaben-Distriktcodes vor 1989 fehlen außer für Rajasthan und Kerala.
- Ob jede nach 2012 neu geschaffene Odisha-Amtsnummer noch unter `OR` vergeben wurde, ist nicht einzeln belegt; die `OR`-Codes folgen der Angabe, dass beim Wechsel zu `OD` nur die Buchstaben getauscht wurden.
- Jammu und Kashmir, Ladakh und Arunachal Pradesh sind umstritten; der Hinweis steht in `notes`.

## Quellen

# Quellen IN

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

## Kennzeichen

| Code | Position | Art | Region | Übergeordnete Region | Aktiv | Hinweise |
| --- | --- | --- | --- | --- | --- | --- |
| AA | prefix | letters | Andhra Pradesh | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| AB | prefix | letters | Andhra Pradesh | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| AD | prefix | letters | Andhra State | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| AI | prefix | letters | Andhra Pradesh | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| AJ | prefix | letters | Ajmer State | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| AN | prefix | letters | Andaman and Nicobar Islands | Indien | ja | Staatscode seit 1. Juli 1989. |
| AP | prefix | letters | Andhra Pradesh | Indien | ja | Staatscode seit 1. Juli 1989. |
| AR | prefix | letters | Arunachal Pradesh | Indien | ja | Staatscode seit 1. Juli 1989. Arunachal Pradesh wird von Indien verwaltet; China beansprucht das Gebiet. |
| AS | prefix | letters | Assam | Indien | ja | Staatscode seit 1. Juli 1989. |
| AT | prefix | letters | Andhra Pradesh | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| BE | prefix | letters | Bihar | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| BH | prefix | letters | Bihar | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| BI | prefix | letters | Bihar | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| BL | prefix | letters | Maharashtra | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. Bombay Stadt; Ausnahme von der Regel des einheitlichen Anfangsbuchstabens. |
| BM | prefix | letters | Bombay Province / Bombay State | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. Bombay Stadt. |
| BP | prefix | letters | Bihar | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| BR | prefix | letters | Bihar | Indien | ja | Staatscode seit 1. Juli 1989. |
| BY | prefix | letters | Bombay Province / Bombay State | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. Übriger Staat außer Bombay Stadt. |
| CA | prefix | letters | Karnataka | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| CG | prefix | letters | Chhattisgarh | Indien | ja | Staatscode seit 2000, nach der Teilung von Madhya Pradesh. |
| CG | prefix | letters | Coorg State | Indien | nein | Historischer Provinzcode vor 1989 für Coorg. Seit 2000 ist CG der Code von Chhattisgarh. |
| CH | prefix | letters | Chandigarh | Indien | ja | Code des Unionsterritoriums seit 1. Juli 1989. |
| CK | prefix | letters | Karnataka | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| CM | prefix | letters | Karnataka | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| CN | prefix | letters | Karnataka | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| CP | prefix | letters | Central Provinces | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. Später auch in Madhya Pradesh weiterverwendet. |
| CR | prefix | letters | Karnataka | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| CT | prefix | letters | Karnataka | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| DA | prefix | letters | Delhi | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| DB | prefix | letters | Delhi | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| DD | prefix | letters | Dadra and Nagar Haveli and Daman and Diu | Indien | ja | Seit 26. Januar 2020 Code des zusammengelegten Unionsterritoriums; zuvor Daman und Diu. |
| DD | prefix | letters | Delhi | Indien | nein | Ausgelaufen. |
| DE | prefix | letters | Delhi | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| DH | prefix | letters | Delhi | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| DI | prefix | letters | Delhi | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| DL | prefix | letters | Delhi | Indien | ja | Code des National Capital Territory seit 1. Juli 1989. Die Amtsnummer wird ohne führende Null geschrieben. |
| DM | prefix | letters | Daman and Diu | Indien | nein | Ausgelaufen. |
| DN | prefix | letters | Dadra and Nagar Haveli | Indien | nein | Historisch 1. Juli 1989 bis 25. Januar 2020; nach der Zusammenlegung durch DD ersetzt. |
| DN | prefix | letters | Delhi | Indien | nein | Ausgelaufen. |
| GA | prefix | letters | Goa | Indien | ja | Staatscode seit 1. Juli 1989. |
| GA | prefix | letters | Gujarat | Indien | nein | Historischer Code Gujarats vor 1989. Heute ist GA der Code von Goa. |
| GB | prefix | letters | Gujarat | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| GC | prefix | letters | Gujarat | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| GD | prefix | letters | Goa, Daman and Diu | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| GJ | prefix | letters | Gujarat | Indien | ja | Staatscode seit 1. Juli 1989. |
| GR | prefix | letters | Gujarat | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| HD | prefix | letters | Hyderabad State | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| HN | prefix | letters | Haryana | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| HP | prefix | letters | Himachal Pradesh | Indien | ja | Staatscode seit 1. Juli 1989. |
| HR | prefix | letters | Haryana | Indien | ja | Staatscode seit 1. Juli 1989. |
| HT | prefix | letters | Hyderabad State | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| HY | prefix | letters | Hyderabad State | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| JH | prefix | letters | Jharkhand | Indien | ja | Staatscode seit 2001. |
| JK | prefix | letters | Jammu and Kashmir | Indien | ja | Jammu und Kashmir wird von Indien als Unionsterritorium verwaltet; Pakistan und China beanspruchen Teile des Gebiets. |
| KA | prefix | letters | Karnataka | Indien | ja | Staatscode seit 1. Juli 1989. |
| KB | prefix | letters | Kerala | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| KBE | prefix | letters | Ernakulam | Kerala | nein | Historischer Drei-Buchstaben-Code Keralas vor 1989; der dritte Buchstabe bezeichnete den Distrikt. |
| KBF | prefix | letters | Ernakulam | Kerala | nein | Historischer Drei-Buchstaben-Code Keralas vor 1989; der dritte Buchstabe bezeichnete den Distrikt. |
| KBR | prefix | letters | Thrissur | Kerala | nein | Historischer Drei-Buchstaben-Code Keralas vor 1989; der dritte Buchstabe bezeichnete den Distrikt. |
| KBT | prefix | letters | Thiruvananthapuram | Kerala | nein | Historischer Drei-Buchstaben-Code Keralas vor 1989; der dritte Buchstabe bezeichnete den Distrikt. |
| KBV | prefix | letters | Thiruvananthapuram | Kerala | nein | Historischer Drei-Buchstaben-Code Keralas vor 1989; der dritte Buchstabe bezeichnete den Distrikt. |
| KC | prefix | letters | Kerala | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| KCE | prefix | letters | Ernakulam | Kerala | nein | Historischer Drei-Buchstaben-Code Keralas vor 1989; der dritte Buchstabe bezeichnete den Distrikt. |
| KCF | prefix | letters | Ernakulam | Kerala | nein | Historischer Drei-Buchstaben-Code Keralas vor 1989; der dritte Buchstabe bezeichnete den Distrikt. |
| KCT | prefix | letters | Thiruvananthapuram | Kerala | nein | Historischer Drei-Buchstaben-Code Keralas vor 1989; der dritte Buchstabe bezeichnete den Distrikt. |
| KCV | prefix | letters | Thiruvananthapuram | Kerala | nein | Historischer Drei-Buchstaben-Code Keralas vor 1989; der dritte Buchstabe bezeichnete den Distrikt. |
| KD | prefix | letters | Kerala | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| KDE | prefix | letters | Ernakulam | Kerala | nein | Historischer Drei-Buchstaben-Code Keralas vor 1989; der dritte Buchstabe bezeichnete den Distrikt. |
| KE | prefix | letters | Kerala | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| KED | prefix | letters | Kozhikode | Kerala | nein | Historischer Drei-Buchstaben-Code Keralas vor 1989; der dritte Buchstabe bezeichnete den Distrikt. |
| KEE | prefix | letters | Ernakulam | Kerala | nein | Historischer Drei-Buchstaben-Code Keralas vor 1989; der dritte Buchstabe bezeichnete den Distrikt. |
| KEF | prefix | letters | Ernakulam | Kerala | nein | Historischer Drei-Buchstaben-Code Keralas vor 1989; der dritte Buchstabe bezeichnete den Distrikt. |
| KEH | prefix | letters | Thrissur | Kerala | nein | Historischer Drei-Buchstaben-Code Keralas vor 1989; der dritte Buchstabe bezeichnete den Distrikt. |
| KEK | prefix | letters | Kottayam | Kerala | nein | Historischer Drei-Buchstaben-Code Keralas vor 1989; der dritte Buchstabe bezeichnete den Distrikt. |
| KEO | prefix | letters | Kottayam | Kerala | nein | Historischer Drei-Buchstaben-Code Keralas vor 1989; der dritte Buchstabe bezeichnete den Distrikt. |
| KEQ | prefix | letters | Kollam | Kerala | nein | Historischer Drei-Buchstaben-Code Keralas vor 1989; der dritte Buchstabe bezeichnete den Distrikt. |
| KER | prefix | letters | Thrissur | Kerala | nein | Historischer Drei-Buchstaben-Code Keralas vor 1989; der dritte Buchstabe bezeichnete den Distrikt. |
| KET | prefix | letters | Thiruvananthapuram | Kerala | nein | Historischer Drei-Buchstaben-Code Keralas vor 1989; der dritte Buchstabe bezeichnete den Distrikt. |
| KEV | prefix | letters | Thiruvananthapuram | Kerala | nein | Historischer Drei-Buchstaben-Code Keralas vor 1989; der dritte Buchstabe bezeichnete den Distrikt. |
| KEZ | prefix | letters | Kozhikode | Kerala | nein | Historischer Drei-Buchstaben-Code Keralas vor 1989; der dritte Buchstabe bezeichnete den Distrikt. |
| KH | prefix | letters | Kutch State | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| KL | prefix | letters | Kerala | Indien | ja | Staatscode seit 1. Juli 1989. |
| KLA | prefix | letters | Alappuzha | Kerala | nein | Historischer Drei-Buchstaben-Code Keralas vor 1989; der dritte Buchstabe bezeichnete den Distrikt. |
| KLB | prefix | letters | Pathanamthitta | Kerala | nein | Historischer Drei-Buchstaben-Code Keralas vor 1989; der dritte Buchstabe bezeichnete den Distrikt. |
| KLC | prefix | letters | Kannur | Kerala | nein | Historischer Drei-Buchstaben-Code Keralas vor 1989; der dritte Buchstabe bezeichnete den Distrikt. |
| KLD | prefix | letters | Kozhikode | Kerala | nein | Historischer Drei-Buchstaben-Code Keralas vor 1989; der dritte Buchstabe bezeichnete den Distrikt. |
| KLE | prefix | letters | Ernakulam | Kerala | nein | Historischer Drei-Buchstaben-Code Keralas vor 1989; der dritte Buchstabe bezeichnete den Distrikt. |
| KLF | prefix | letters | Ernakulam | Kerala | nein | Historischer Drei-Buchstaben-Code Keralas vor 1989; der dritte Buchstabe bezeichnete den Distrikt. |
| KLG | prefix | letters | Palakkad | Kerala | nein | Historischer Drei-Buchstaben-Code Keralas vor 1989; der dritte Buchstabe bezeichnete den Distrikt. |
| KLH | prefix | letters | Thrissur | Kerala | nein | Historischer Drei-Buchstaben-Code Keralas vor 1989; der dritte Buchstabe bezeichnete den Distrikt. |
| KLI | prefix | letters | Idukki | Kerala | nein | Historischer Drei-Buchstaben-Code Keralas vor 1989; der dritte Buchstabe bezeichnete den Distrikt. |
| KLK | prefix | letters | Kottayam | Kerala | nein | Historischer Drei-Buchstaben-Code Keralas vor 1989; der dritte Buchstabe bezeichnete den Distrikt. |
| KLL | prefix | letters | Malappuram | Kerala | nein | Historischer Drei-Buchstaben-Code Keralas vor 1989; der dritte Buchstabe bezeichnete den Distrikt. |
| KLM | prefix | letters | Malappuram | Kerala | nein | Historischer Drei-Buchstaben-Code Keralas vor 1989; der dritte Buchstabe bezeichnete den Distrikt. |
| KLN | prefix | letters | Kannur | Kerala | nein | Historischer Drei-Buchstaben-Code Keralas vor 1989; der dritte Buchstabe bezeichnete den Distrikt. |
| KLO | prefix | letters | Kottayam | Kerala | nein | Historischer Drei-Buchstaben-Code Keralas vor 1989; der dritte Buchstabe bezeichnete den Distrikt. |
| KLP | prefix | letters | Palakkad | Kerala | nein | Historischer Drei-Buchstaben-Code Keralas vor 1989; der dritte Buchstabe bezeichnete den Distrikt. |
| KLQ | prefix | letters | Kollam | Kerala | nein | Historischer Drei-Buchstaben-Code Keralas vor 1989; der dritte Buchstabe bezeichnete den Distrikt. |
| KLR | prefix | letters | Thrissur | Kerala | nein | Historischer Drei-Buchstaben-Code Keralas vor 1989; der dritte Buchstabe bezeichnete den Distrikt. |
| KLS | prefix | letters | Kasaragod | Kerala | nein | Historischer Drei-Buchstaben-Code Keralas vor 1989; der dritte Buchstabe bezeichnete den Distrikt. |
| KLT | prefix | letters | Thiruvananthapuram | Kerala | nein | Historischer Drei-Buchstaben-Code Keralas vor 1989; der dritte Buchstabe bezeichnete den Distrikt. |
| KLU | prefix | letters | Kollam | Kerala | nein | Historischer Drei-Buchstaben-Code Keralas vor 1989; der dritte Buchstabe bezeichnete den Distrikt. |
| KLV | prefix | letters | Thiruvananthapuram | Kerala | nein | Historischer Drei-Buchstaben-Code Keralas vor 1989; der dritte Buchstabe bezeichnete den Distrikt. |
| KLW | prefix | letters | Wayanad | Kerala | nein | Historischer Drei-Buchstaben-Code Keralas vor 1989; der dritte Buchstabe bezeichnete den Distrikt. |
| KLY | prefix | letters | Alappuzha | Kerala | nein | Historischer Drei-Buchstaben-Code Keralas vor 1989; der dritte Buchstabe bezeichnete den Distrikt. |
| KLZ | prefix | letters | Kozhikode | Kerala | nein | Historischer Drei-Buchstaben-Code Keralas vor 1989; der dritte Buchstabe bezeichnete den Distrikt. |
| KR | prefix | letters | Kerala | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| KRA | prefix | letters | Alappuzha | Kerala | nein | Historischer Drei-Buchstaben-Code Keralas vor 1989; der dritte Buchstabe bezeichnete den Distrikt. |
| KRB | prefix | letters | Pathanamthitta | Kerala | nein | Historischer Drei-Buchstaben-Code Keralas vor 1989; der dritte Buchstabe bezeichnete den Distrikt. |
| KRC | prefix | letters | Kannur | Kerala | nein | Historischer Drei-Buchstaben-Code Keralas vor 1989; der dritte Buchstabe bezeichnete den Distrikt. |
| KRD | prefix | letters | Kozhikode | Kerala | nein | Historischer Drei-Buchstaben-Code Keralas vor 1989; der dritte Buchstabe bezeichnete den Distrikt. |
| KRE | prefix | letters | Ernakulam | Kerala | nein | Historischer Drei-Buchstaben-Code Keralas vor 1989; der dritte Buchstabe bezeichnete den Distrikt. |
| KRF | prefix | letters | Ernakulam | Kerala | nein | Historischer Drei-Buchstaben-Code Keralas vor 1989; der dritte Buchstabe bezeichnete den Distrikt. |
| KRG | prefix | letters | Palakkad | Kerala | nein | Historischer Drei-Buchstaben-Code Keralas vor 1989; der dritte Buchstabe bezeichnete den Distrikt. |
| KRH | prefix | letters | Thrissur | Kerala | nein | Historischer Drei-Buchstaben-Code Keralas vor 1989; der dritte Buchstabe bezeichnete den Distrikt. |
| KRK | prefix | letters | Kottayam | Kerala | nein | Historischer Drei-Buchstaben-Code Keralas vor 1989; der dritte Buchstabe bezeichnete den Distrikt. |
| KRM | prefix | letters | Malappuram | Kerala | nein | Historischer Drei-Buchstaben-Code Keralas vor 1989; der dritte Buchstabe bezeichnete den Distrikt. |
| KRN | prefix | letters | Kannur | Kerala | nein | Historischer Drei-Buchstaben-Code Keralas vor 1989; der dritte Buchstabe bezeichnete den Distrikt. |
| KRO | prefix | letters | Kottayam | Kerala | nein | Historischer Drei-Buchstaben-Code Keralas vor 1989; der dritte Buchstabe bezeichnete den Distrikt. |
| KRP | prefix | letters | Palakkad | Kerala | nein | Historischer Drei-Buchstaben-Code Keralas vor 1989; der dritte Buchstabe bezeichnete den Distrikt. |
| KRQ | prefix | letters | Kollam | Kerala | nein | Historischer Drei-Buchstaben-Code Keralas vor 1989; der dritte Buchstabe bezeichnete den Distrikt. |
| KRR | prefix | letters | Thrissur | Kerala | nein | Historischer Drei-Buchstaben-Code Keralas vor 1989; der dritte Buchstabe bezeichnete den Distrikt. |
| KRT | prefix | letters | Thiruvananthapuram | Kerala | nein | Historischer Drei-Buchstaben-Code Keralas vor 1989; der dritte Buchstabe bezeichnete den Distrikt. |
| KRU | prefix | letters | Kollam | Kerala | nein | Historischer Drei-Buchstaben-Code Keralas vor 1989; der dritte Buchstabe bezeichnete den Distrikt. |
| KRV | prefix | letters | Thiruvananthapuram | Kerala | nein | Historischer Drei-Buchstaben-Code Keralas vor 1989; der dritte Buchstabe bezeichnete den Distrikt. |
| KRY | prefix | letters | Alappuzha | Kerala | nein | Historischer Drei-Buchstaben-Code Keralas vor 1989; der dritte Buchstabe bezeichnete den Distrikt. |
| KRZ | prefix | letters | Kozhikode | Kerala | nein | Historischer Drei-Buchstaben-Code Keralas vor 1989; der dritte Buchstabe bezeichnete den Distrikt. |
| LA | prefix | letters | Ladakh | Indien | ja | Ladakh wird von Indien als Unionsterritorium verwaltet; Pakistan und China beanspruchen Teile des Gebiets. |
| LD | prefix | letters | Lakshadweep | Indien | ja | Code des Unionsterritoriums seit 1. Juli 1989. |
| MA | prefix | letters | Maharashtra | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| MB | prefix | letters | Madhya Bharat / Madhya Pradesh | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| MD | prefix | letters | Madras State | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| ME | prefix | letters | Mysore State | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| MF | prefix | letters | Maharashtra | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| MG | prefix | letters | Maharashtra | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| MH | prefix | letters | Maharashtra | Indien | ja | Staatscode seit 1. Juli 1989. |
| MI | prefix | letters | Madhya Bharat / Madhya Pradesh | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| MJ | prefix | letters | Maharashtra | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| MK | prefix | letters | Madhya Bharat / Madhya Pradesh | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| ML | prefix | letters | Meghalaya | Indien | ja | Staatscode seit 1. Juli 1989. |
| MM | prefix | letters | Maharashtra | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| MN | prefix | letters | Manipur | Indien | ja | Staatscode seit 1. Juli 1989. |
| MO | prefix | letters | Madhya Bharat / Madhya Pradesh | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| MP | prefix | letters | Madhya Pradesh | Indien | ja | Staatscode seit 1. Juli 1989. |
| MR | prefix | letters | Maharashtra | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| MS | prefix | letters | Madras State | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| MT | prefix | letters | Maharashtra | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| MU | prefix | letters | Madhya Bharat / Madhya Pradesh | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| MV | prefix | letters | Maharashtra | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| MW | prefix | letters | Maharashtra | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| MX | prefix | letters | Maharashtra | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| MY | prefix | letters | Mysore State | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| MZ | prefix | letters | Maharashtra | Indien | nein | Historischer Code Maharashtras vor 1989. Heute ist MZ der Code von Mizoram. |
| MZ | prefix | letters | Mizoram | Indien | ja | Staatscode seit 1. Juli 1989. |
| NL | prefix | letters | Nagaland | Indien | ja | Staatscode seit 1. Juli 1989. |
| OD | prefix | letters | Odisha | Indien | ja | Staatscode seit 1. September 2012, ersetzt OR. |
| OR | prefix | letters | Orissa | Indien | nein | Historisch 1. Juli 1989 bis 30. August 2012; Staatsname und Code wurden zu Odisha/OD. |
| PB | prefix | letters | Punjab | Indien | ja | Staatscode seit 1. Juli 1989. |
| PC | prefix | letters | Punjab | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| PJ | prefix | letters | Punjab | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| PN | prefix | letters | Punjab | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| PU | prefix | letters | Punjab | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| PY | prefix | letters | Puducherry | Indien | ja | Code des Unionsterritoriums seit 1. Juli 1989. |
| RJ | prefix | letters | Rajasthan | Indien | ja | Staatscode seit 1. Juli 1989. |
| RJA | prefix | letters | Alwar | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Alwar (heute RJ 02). |
| RJB | prefix | letters | Banswara | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Banswara (heute RJ 03). |
| RJB | prefix | letters | Sikar | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Sikar (heute RJ 23). |
| RJC | prefix | letters | Barmer | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Barmer (heute RJ 04). |
| RJD | prefix | letters | Bharatpur | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Bharatpur (heute RJ 05). |
| RJE | prefix | letters | Bhilwara | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Bhilwara (heute RJ 06). |
| RJF | prefix | letters | Bikaner | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Bikaner (heute RJ 07). |
| RJG | prefix | letters | Bundi | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Bundi (heute RJ 08). |
| RJH | prefix | letters | Chittorgarh | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Chittorgarh (heute RJ 09). |
| RJI | prefix | letters | Churu | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Churu (heute RJ 10). |
| RJJ | prefix | letters | Dungarpur | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Dungarpur (heute RJ 12). |
| RJK | prefix | letters | Sri Ganganagar | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Sri Ganganagar (heute RJ 13). |
| RJL | prefix | letters | Jaipur (South) | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Jaipur (South) (heute RJ 14). |
| RJM | prefix | letters | Jaisalmer | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Jaisalmer (heute RJ 15). |
| RJN | prefix | letters | Jalore | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Jalore (heute RJ 16). |
| RJO | prefix | letters | Jhalawar | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Jhalawar (heute RJ 17). |
| RJP | prefix | letters | Jhunjhunu | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Jhunjhunu (heute RJ 18). |
| RJQ | prefix | letters | Jodhpur | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Jodhpur (heute RJ 19). |
| RJR | prefix | letters | Kota | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Kota (heute RJ 20). |
| RJS | prefix | letters | Nagaur | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Nagaur (heute RJ 21). |
| RJT | prefix | letters | Pali | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Pali (heute RJ 22). |
| RJU | prefix | letters | Sawai Madhopur | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Sawai Madhopur (heute RJ 25). |
| RJW | prefix | letters | Sirohi | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Sirohi (heute RJ 24). |
| RJX | prefix | letters | Tonk | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Tonk (heute RJ 26). |
| RJY | prefix | letters | Udaipur | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Udaipur (heute RJ 27). |
| RJZ | prefix | letters | Ajmer | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Ajmer (heute RJ 01). |
| RN | prefix | letters | Rajasthan | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| RNA | prefix | letters | Alwar | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Alwar (heute RJ 02). |
| RNB | prefix | letters | Jaipur (South) | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Jaipur (South) (heute RJ 14). |
| RNC | prefix | letters | Sri Ganganagar | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Sri Ganganagar (heute RJ 13). |
| RND | prefix | letters | Jaipur (South) | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Jaipur (South) (heute RJ 14). |
| RNE | prefix | letters | Jaipur (South) | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Jaipur (South) (heute RJ 14). |
| RNG | prefix | letters | Jaipur (South) | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Jaipur (South) (heute RJ 14). |
| RNH | prefix | letters | Jaipur (South) | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Jaipur (South) (heute RJ 14). |
| RNI | prefix | letters | Jaipur (South) | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Jaipur (South) (heute RJ 14). |
| RNJ | prefix | letters | Jodhpur | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Jodhpur (heute RJ 19). |
| RNK | prefix | letters | Sri Ganganagar | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Sri Ganganagar (heute RJ 13). |
| RNL | prefix | letters | Jaipur (South) | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Jaipur (South) (heute RJ 14). |
| RNM | prefix | letters | Jodhpur | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Jodhpur (heute RJ 19). |
| RNN | prefix | letters | Jodhpur | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Jodhpur (heute RJ 19). |
| RNO | prefix | letters | Kota | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Kota (heute RJ 20). |
| RNP | prefix | letters | Jaipur (South) | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Jaipur (South) (heute RJ 14). |
| RNQ | prefix | letters | Jodhpur | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Jodhpur (heute RJ 19). |
| RNR | prefix | letters | Kota | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Kota (heute RJ 20). |
| RNS | prefix | letters | Jodhpur | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Jodhpur (heute RJ 19). |
| RNT | prefix | letters | Dholpur | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Dholpur (heute RJ 11). |
| RNU | prefix | letters | Sri Ganganagar | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Sri Ganganagar (heute RJ 13). |
| RNV | prefix | letters | Jaipur (South) | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Jaipur (South) (heute RJ 14). |
| RNW | prefix | letters | Ajmer | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Ajmer (heute RJ 01). |
| RNX | prefix | letters | Jaipur (South) | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Jaipur (South) (heute RJ 14). |
| RNY | prefix | letters | Udaipur | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Udaipur (heute RJ 27). |
| RNZ | prefix | letters | Ajmer | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Ajmer (heute RJ 01). |
| RP | prefix | letters | Rajasthan | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| RPA | prefix | letters | Pali | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Pali (heute RJ 22). |
| RPB | prefix | letters | Banswara | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Banswara (heute RJ 03). |
| RPC | prefix | letters | Pali | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Pali (heute RJ 22). |
| RPD | prefix | letters | Alwar | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Alwar (heute RJ 02). |
| RPE | prefix | letters | Jaipur (South) | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Jaipur (South) (heute RJ 14). |
| RPF | prefix | letters | Kota | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Kota (heute RJ 20). |
| RPH | prefix | letters | Jaipur (South) | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Jaipur (South) (heute RJ 14). |
| RPI | prefix | letters | Churu | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Churu (heute RJ 10). |
| RPI | prefix | letters | Jaipur (South) | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Jaipur (South) (heute RJ 14). |
| RPJ | prefix | letters | Udaipur | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Udaipur (heute RJ 27). |
| RPK | prefix | letters | Jodhpur | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Jodhpur (heute RJ 19). |
| RPL | prefix | letters | Jodhpur | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Jodhpur (heute RJ 19). |
| RPM | prefix | letters | Kota | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Kota (heute RJ 20). |
| RPN | prefix | letters | Kota | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Kota (heute RJ 20). |
| RPO | prefix | letters | Udaipur | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Udaipur (heute RJ 27). |
| RPP | prefix | letters | Jaipur (South) | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Jaipur (South) (heute RJ 14). |
| RPZ | prefix | letters | Ajmer | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Ajmer (heute RJ 01). |
| RR | prefix | letters | Rajasthan | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| RRA | prefix | letters | Alwar | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Alwar (heute RJ 02). |
| RRB | prefix | letters | Jaipur (South) | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Jaipur (South) (heute RJ 14). |
| RRB | prefix | letters | Sikar | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Sikar (heute RJ 23). |
| RRC | prefix | letters | Sri Ganganagar | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Sri Ganganagar (heute RJ 13). |
| RRD | prefix | letters | Bharatpur | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Bharatpur (heute RJ 05). |
| RRE | prefix | letters | Bhilwara | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Bhilwara (heute RJ 06). |
| RRF | prefix | letters | Bikaner | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Bikaner (heute RJ 07). |
| RRG | prefix | letters | Jaipur (South) | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Jaipur (South) (heute RJ 14). |
| RRH | prefix | letters | Chittorgarh | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Chittorgarh (heute RJ 09). |
| RRJ | prefix | letters | Udaipur | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Udaipur (heute RJ 27). |
| RRK | prefix | letters | Sri Ganganagar | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Sri Ganganagar (heute RJ 13). |
| RRL | prefix | letters | Jaipur (South) | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Jaipur (South) (heute RJ 14). |
| RRM | prefix | letters | Jaipur (South) | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Jaipur (South) (heute RJ 14). |
| RRN | prefix | letters | Jodhpur | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Jodhpur (heute RJ 19). |
| RRP | prefix | letters | Jhunjhunu | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Jhunjhunu (heute RJ 18). |
| RRQ | prefix | letters | Jodhpur | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Jodhpur (heute RJ 19). |
| RRQ | prefix | letters | Kota | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Kota (heute RJ 20). |
| RRR | prefix | letters | Kota | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Kota (heute RJ 20). |
| RRU | prefix | letters | Sawai Madhopur | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Sawai Madhopur (heute RJ 25). |
| RRW | prefix | letters | Sirohi | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Sirohi (heute RJ 24). |
| RRY | prefix | letters | Udaipur | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Udaipur (heute RJ 27). |
| RRZ | prefix | letters | Ajmer | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Ajmer (heute RJ 01). |
| RS | prefix | letters | Rajasthan | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| RSA | prefix | letters | Alwar | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Alwar (heute RJ 02). |
| RSB | prefix | letters | Jaipur (South) | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Jaipur (South) (heute RJ 14). |
| RSB | prefix | letters | Sikar | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Sikar (heute RJ 23). |
| RSC | prefix | letters | Sri Ganganagar | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Sri Ganganagar (heute RJ 13). |
| RSD | prefix | letters | Bharatpur | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Bharatpur (heute RJ 05). |
| RSE | prefix | letters | Bhilwara | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Bhilwara (heute RJ 06). |
| RSF | prefix | letters | Bikaner | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Bikaner (heute RJ 07). |
| RSG | prefix | letters | Jaipur (South) | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Jaipur (South) (heute RJ 14). |
| RSH | prefix | letters | Chittorgarh | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Chittorgarh (heute RJ 09). |
| RSI | prefix | letters | Churu | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Churu (heute RJ 10). |
| RSJ | prefix | letters | Udaipur | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Udaipur (heute RJ 27). |
| RSK | prefix | letters | Sri Ganganagar | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Sri Ganganagar (heute RJ 13). |
| RSL | prefix | letters | Jaipur (South) | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Jaipur (South) (heute RJ 14). |
| RSM | prefix | letters | Jaipur (South) | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Jaipur (South) (heute RJ 14). |
| RSN | prefix | letters | Jodhpur | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Jodhpur (heute RJ 19). |
| RSO | prefix | letters | Kota | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Kota (heute RJ 20). |
| RSP | prefix | letters | Jhunjhunu | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Jhunjhunu (heute RJ 18). |
| RSQ | prefix | letters | Jodhpur | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Jodhpur (heute RJ 19). |
| RSR | prefix | letters | Kota | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Kota (heute RJ 20). |
| RSS | prefix | letters | Nagaur | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Nagaur (heute RJ 21). |
| RSU | prefix | letters | Sawai Madhopur | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Sawai Madhopur (heute RJ 25). |
| RSW | prefix | letters | Sirohi | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Sirohi (heute RJ 24). |
| RSX | prefix | letters | Tonk | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Tonk (heute RJ 26). |
| RSY | prefix | letters | Udaipur | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Udaipur (heute RJ 27). |
| RSZ | prefix | letters | Ajmer | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Ajmer (heute RJ 01). |
| SK | prefix | letters | Sikkim | Indien | ja | Staatscode seit 1. Juli 1989. |
| SS | prefix | letters | Saurashtra State | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| TA | prefix | letters | Tamil Nadu | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| TC | prefix | letters | Tamil Nadu | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| TC | prefix | letters | Travancore / Travancore-Cochin | Indien | nein | Historischer Code bis 1956. TC erscheint außerdem als historischer Code Tamil Nadus. |
| TD | prefix | letters | Tamil Nadu | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| TG | prefix | letters | Telangana | Indien | ja | Staatscode seit 12. März 2024; zuvor kurz 2014 vergeben und durch TS ersetzt. |
| TL | prefix | letters | Tamil Nadu | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| TM | prefix | letters | Tamil Nadu | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| TN | prefix | letters | Tamil Nadu | Indien | ja | Staatscode seit 1. Juli 1989. |
| TPG | prefix | letters | Jaipur (South) | Rajasthan | nein | Historischer Drei-Buchstaben-Code vor 1989, zugeordnet Jaipur (South) (heute RJ 14). |
| TR | prefix | letters | Tripura | Indien | ja | Staatscode seit 1. Juli 1989. |
| TS | prefix | letters | Tamil Nadu | Indien | nein | Historischer Code Tamil Nadus vor 1989. Von 2014 bis 2024 war TS der Code Telanganas. |
| TS | prefix | letters | Telangana | Indien | nein | Historisch 18. Juni 2014 bis 14. März 2024; neue Zulassungen tragen wieder TG. Die Amtsnummern blieben gleich. |
| UA | prefix | letters | United Provinces / Uttar Pradesh | Indien | nein | Historischer Code der United Provinces bzw. Uttar Pradeshs vor 1989. Von 2000 bis 2007 war UA der Code Uttaranchals. |
| UA | prefix | letters | Uttaranchal | Indien | nein | Historisch 22. November 2000 bis 31. Oktober 2007; nach der Umbenennung durch UK ersetzt. |
| UG | prefix | letters | United Provinces / Uttar Pradesh | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| UH | prefix | letters | United Provinces / Uttar Pradesh | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| UK | prefix | letters | Uttarakhand | Indien | ja | Staatscode seit 1. November 2007, ersetzt UA. |
| UP | prefix | letters | Uttar Pradesh | Indien | ja | Staatscode seit 1. Juli 1989. |
| UR | prefix | letters | United Provinces / Uttar Pradesh | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| US | prefix | letters | United Provinces / Uttar Pradesh | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| UT | prefix | letters | United Provinces / Uttar Pradesh | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| VP | prefix | letters | Vindhya Pradesh | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| WB | prefix | letters | West Bengal | Indien | ja | Staatscode seit 1. Juli 1989. |
| WG | prefix | letters | West Bengal | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| WM | prefix | letters | West Bengal | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| WN | prefix | letters | West Bengal | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| WR | prefix | letters | West Bengal | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| ZR | prefix | letters | Mizoram | Indien | nein | Historischer Zwei-Buchstaben-Code vor dem 1. Juli 1989. |
| AN 01 | prefix | alphanumeric | Port Blair | Andaman and Nicobar Islands | ja | Regional Transport Office Port Blair (Sri Vijaya Puram), Süd-Andaman. Die englische Wikipedia-Liste der RTO-Distrikte führt Andaman nicht; belegt durch die Hindi-Wikipedia und Coverfox. |
| AN 02 | prefix | alphanumeric | Car Nicobar | Andaman and Nicobar Islands | ja | Nicobar-Distrikt. In Verzeichnissen (Coverfox, vehiclesdb) geführt; die Hindi-Wikipedia nennt nur AN 01. |
| AP 01 | prefix | alphanumeric | Adilabad | Andhra Pradesh | nein | Historisch im ungeteilten Andhra Pradesh bis 2014; das Gebiet liegt heute in Telangana. |
| AP 02 | prefix | alphanumeric | Ananthapur | Andhra Pradesh | nein | Historisch bis 2019 bzw. bis zur Teilung 2014; keine Neuzulassungen unter diesem Distriktcode. |
| AP 03 | prefix | alphanumeric | Chittoor | Andhra Pradesh | nein | Historisch bis 2019 bzw. bis zur Teilung 2014; keine Neuzulassungen unter diesem Distriktcode. |
| AP 04 | prefix | alphanumeric | Kadapa | Andhra Pradesh | nein | Historisch bis 2019 bzw. bis zur Teilung 2014; keine Neuzulassungen unter diesem Distriktcode. |
| AP 05 | prefix | alphanumeric | East Godavari | Andhra Pradesh | nein | Historisch bis 2019 bzw. bis zur Teilung 2014; keine Neuzulassungen unter diesem Distriktcode. |
| AP 06 | prefix | alphanumeric | East Godavari | Andhra Pradesh | nein | Historisch bis 2019 bzw. bis zur Teilung 2014; keine Neuzulassungen unter diesem Distriktcode. |
| AP 07 | prefix | alphanumeric | Guntur | Andhra Pradesh | nein | Historisch bis 2019 bzw. bis zur Teilung 2014; keine Neuzulassungen unter diesem Distriktcode. |
| AP 08 | prefix | alphanumeric | Guntur | Andhra Pradesh | nein | Historisch bis 2019 bzw. bis zur Teilung 2014; keine Neuzulassungen unter diesem Distriktcode. |
| AP 09 | prefix | alphanumeric | Hyderabad | Andhra Pradesh | nein | Historisch im ungeteilten Andhra Pradesh bis 2014; das Gebiet liegt heute in Telangana. |
| AP 10 | prefix | alphanumeric | Hyderabad | Andhra Pradesh | nein | Historisch im ungeteilten Andhra Pradesh bis 2014; das Gebiet liegt heute in Telangana. |
| AP 11 | prefix | alphanumeric | Hyderabad | Andhra Pradesh | nein | Historisch im ungeteilten Andhra Pradesh bis 2014; das Gebiet liegt heute in Telangana. |
| AP 12 | prefix | alphanumeric | Hyderabad | Andhra Pradesh | nein | Historisch im ungeteilten Andhra Pradesh bis 2014; das Gebiet liegt heute in Telangana. |
| AP 13 | prefix | alphanumeric | Hyderabad | Andhra Pradesh | nein | Historisch im ungeteilten Andhra Pradesh bis 2014; das Gebiet liegt heute in Telangana. |
| AP 14 | prefix | alphanumeric | Hyderabad | Andhra Pradesh | nein | Historisch im ungeteilten Andhra Pradesh bis 2014; das Gebiet liegt heute in Telangana. |
| AP 15 | prefix | alphanumeric | Karimnagar | Andhra Pradesh | nein | Historisch im ungeteilten Andhra Pradesh bis 2014; das Gebiet liegt heute in Telangana. |
| AP 16 | prefix | alphanumeric | Krishna | Andhra Pradesh | nein | Historisch bis 2019 bzw. bis zur Teilung 2014; keine Neuzulassungen unter diesem Distriktcode. |
| AP 17 | prefix | alphanumeric | Krishna | Andhra Pradesh | nein | Historisch bis 2019 bzw. bis zur Teilung 2014; keine Neuzulassungen unter diesem Distriktcode. |
| AP 18 | prefix | alphanumeric | Krishna | Andhra Pradesh | nein | Historisch bis 2019 bzw. bis zur Teilung 2014; keine Neuzulassungen unter diesem Distriktcode. |
| AP 19 | prefix | alphanumeric | Krishna | Andhra Pradesh | nein | Historisch bis 2019 bzw. bis zur Teilung 2014; keine Neuzulassungen unter diesem Distriktcode. |
| AP 20 | prefix | alphanumeric | Khammam | Andhra Pradesh | nein | Historisch im ungeteilten Andhra Pradesh bis 2014; das Gebiet liegt heute in Telangana. |
| AP 21 | prefix | alphanumeric | Kurnool | Andhra Pradesh | nein | Historisch bis 2019 bzw. bis zur Teilung 2014; keine Neuzulassungen unter diesem Distriktcode. |
| AP 22 | prefix | alphanumeric | Mahaboobnagar | Andhra Pradesh | nein | Historisch im ungeteilten Andhra Pradesh bis 2014; das Gebiet liegt heute in Telangana. |
| AP 23 | prefix | alphanumeric | Medak | Andhra Pradesh | nein | Historisch im ungeteilten Andhra Pradesh bis 2014; das Gebiet liegt heute in Telangana. |
| AP 24 | prefix | alphanumeric | Nalgonda | Andhra Pradesh | nein | Historisch im ungeteilten Andhra Pradesh bis 2014; das Gebiet liegt heute in Telangana. |
| AP 25 | prefix | alphanumeric | Nizamabad | Andhra Pradesh | nein | Historisch im ungeteilten Andhra Pradesh bis 2014; das Gebiet liegt heute in Telangana. |
| AP 26 | prefix | alphanumeric | Nellore | Andhra Pradesh | nein | Historisch bis 2019 bzw. bis zur Teilung 2014; keine Neuzulassungen unter diesem Distriktcode. |
| AP 27 | prefix | alphanumeric | Prakasam | Andhra Pradesh | nein | Historisch bis 2019 bzw. bis zur Teilung 2014; keine Neuzulassungen unter diesem Distriktcode. |
| AP 28 | prefix | alphanumeric | Rangareddy | Andhra Pradesh | nein | Historisch im ungeteilten Andhra Pradesh bis 2014; das Gebiet liegt heute in Telangana. |
| AP 29 | prefix | alphanumeric | Rangareddy | Andhra Pradesh | nein | Historisch im ungeteilten Andhra Pradesh bis 2014; das Gebiet liegt heute in Telangana. |
| AP 30 | prefix | alphanumeric | Srikakulam | Andhra Pradesh | nein | Historisch bis 2019 bzw. bis zur Teilung 2014; keine Neuzulassungen unter diesem Distriktcode. |
| AP 31 | prefix | alphanumeric | Visakhapatnam | Andhra Pradesh | nein | Historisch bis 2019 bzw. bis zur Teilung 2014; keine Neuzulassungen unter diesem Distriktcode. |
| AP 32 | prefix | alphanumeric | Visakhapatnam | Andhra Pradesh | nein | Historisch für Visakhapatnam reserviert; Wikipedia: nur wenige Fahrzeuge erhielten diese Nummern. Seit 2019 keine Neuzulassung. |
| AP 33 | prefix | alphanumeric | Visakhapatnam | Andhra Pradesh | nein | Historisch für Visakhapatnam reserviert; Wikipedia: nur wenige Fahrzeuge erhielten diese Nummern. Seit 2019 keine Neuzulassung. |
| AP 34 | prefix | alphanumeric | Visakhapatnam | Andhra Pradesh | nein | Historisch für Visakhapatnam reserviert; Wikipedia: nur wenige Fahrzeuge erhielten diese Nummern. Seit 2019 keine Neuzulassung. |
| AP 35 | prefix | alphanumeric | Vizianagaram | Andhra Pradesh | nein | Historisch bis 2019 bzw. bis zur Teilung 2014; keine Neuzulassungen unter diesem Distriktcode. |
| AP 36 | prefix | alphanumeric | Warangal | Andhra Pradesh | nein | Historisch im ungeteilten Andhra Pradesh bis 2014; das Gebiet liegt heute in Telangana. |
| AP 37 | prefix | alphanumeric | West Godavari | Andhra Pradesh | nein | Historisch bis 2019 bzw. bis zur Teilung 2014; keine Neuzulassungen unter diesem Distriktcode. |
| AP 38 | prefix | alphanumeric | West Godavari | Andhra Pradesh | nein | Historisch bis 2019 bzw. bis zur Teilung 2014; keine Neuzulassungen unter diesem Distriktcode. |
| AP 39 | prefix | alphanumeric | Andhra Pradesh | Andhra Pradesh | ja | Seit Februar 2019 landesweiter Code für neue Zulassungen; Andhra Pradesh vergibt keine distriktweisen Nummern mehr. |
| AP 40 | prefix | alphanumeric | Andhra Pradesh | Andhra Pradesh | ja | Seit 2023 weitere landesweite Serie. Wikipedia nennt die Einführung; die Amtszuordnung ist dieselbe wie bei AP 39. |
| AR 01 | prefix | alphanumeric | Itanagar | Arunachal Pradesh | ja | Arunachal Pradesh wird von Indien verwaltet; China beansprucht das Gebiet. |
| AR 02 | prefix | alphanumeric | Itanagar | Arunachal Pradesh | ja | Arunachal Pradesh wird von Indien verwaltet; China beansprucht das Gebiet. |
| AR 03 | prefix | alphanumeric | Tawang | Arunachal Pradesh | ja | Arunachal Pradesh wird von Indien verwaltet; China beansprucht das Gebiet. |
| AR 04 | prefix | alphanumeric | Bomdila | Arunachal Pradesh | ja | Arunachal Pradesh wird von Indien verwaltet; China beansprucht das Gebiet. |
| AR 05 | prefix | alphanumeric | Seppa | Arunachal Pradesh | ja | Arunachal Pradesh wird von Indien verwaltet; China beansprucht das Gebiet. |
| AR 06 | prefix | alphanumeric | Ziro | Arunachal Pradesh | ja | Arunachal Pradesh wird von Indien verwaltet; China beansprucht das Gebiet. |
| AR 07 | prefix | alphanumeric | Daporijo | Arunachal Pradesh | ja | Arunachal Pradesh wird von Indien verwaltet; China beansprucht das Gebiet. |
| AR 08 | prefix | alphanumeric | Along | Arunachal Pradesh | ja | Arunachal Pradesh wird von Indien verwaltet; China beansprucht das Gebiet. |
| AR 09 | prefix | alphanumeric | Pasighat | Arunachal Pradesh | ja | Arunachal Pradesh wird von Indien verwaltet; China beansprucht das Gebiet. |
| AR 10 | prefix | alphanumeric | Anini | Arunachal Pradesh | ja | Arunachal Pradesh wird von Indien verwaltet; China beansprucht das Gebiet. |
| AR 11 | prefix | alphanumeric | Tezu | Arunachal Pradesh | ja | Arunachal Pradesh wird von Indien verwaltet; China beansprucht das Gebiet. |
| AR 12 | prefix | alphanumeric | Changlang | Arunachal Pradesh | ja | Arunachal Pradesh wird von Indien verwaltet; China beansprucht das Gebiet. |
| AR 13 | prefix | alphanumeric | Khonsa | Arunachal Pradesh | ja | Arunachal Pradesh wird von Indien verwaltet; China beansprucht das Gebiet. |
| AR 14 | prefix | alphanumeric | Yingkiong | Arunachal Pradesh | ja | Arunachal Pradesh wird von Indien verwaltet; China beansprucht das Gebiet. |
| AR 15 | prefix | alphanumeric | Koloriang | Arunachal Pradesh | ja | Arunachal Pradesh wird von Indien verwaltet; China beansprucht das Gebiet. |
| AR 16 | prefix | alphanumeric | Roing | Arunachal Pradesh | ja | Arunachal Pradesh wird von Indien verwaltet; China beansprucht das Gebiet. |
| AR 17 | prefix | alphanumeric | Hawai | Arunachal Pradesh | ja | Arunachal Pradesh wird von Indien verwaltet; China beansprucht das Gebiet. |
| AR 19 | prefix | alphanumeric | Palin | Arunachal Pradesh | ja | Arunachal Pradesh wird von Indien verwaltet; China beansprucht das Gebiet. |
| AR 20 | prefix | alphanumeric | Namsai | Arunachal Pradesh | ja | Arunachal Pradesh wird von Indien verwaltet; China beansprucht das Gebiet. |
| AR 22 | prefix | alphanumeric | Siji | Arunachal Pradesh | ja | Arunachal Pradesh wird von Indien verwaltet; China beansprucht das Gebiet. |
| AS 01 | prefix | alphanumeric | Guwahati | Assam | ja |  |
| AS 02 | prefix | alphanumeric | Nagaon | Assam | ja |  |
| AS 03 | prefix | alphanumeric | Jorhat | Assam | ja |  |
| AS 04 | prefix | alphanumeric | Sivasagar | Assam | ja |  |
| AS 05 | prefix | alphanumeric | Golaghat | Assam | ja |  |
| AS 06 | prefix | alphanumeric | Dibrugarh | Assam | ja |  |
| AS 07 | prefix | alphanumeric | Lakhimpur | Assam | ja |  |
| AS 08 | prefix | alphanumeric | Haflong | Assam | ja |  |
| AS 09 | prefix | alphanumeric | Karbi Anglong | Assam | ja |  |
| AS 10 | prefix | alphanumeric | Karimganj | Assam | ja |  |
| AS 11 | prefix | alphanumeric | Silchar | Assam | ja |  |
| AS 12 | prefix | alphanumeric | Tezpur | Assam | ja |  |
| AS 13 | prefix | alphanumeric | Darrang | Assam | ja |  |
| AS 14 | prefix | alphanumeric | Nalbari | Assam | ja |  |
| AS 15 | prefix | alphanumeric | Barpeta | Assam | ja |  |
| AS 16 | prefix | alphanumeric | Kokrajhar | Assam | ja |  |
| AS 17 | prefix | alphanumeric | Dhubri | Assam | ja |  |
| AS 18 | prefix | alphanumeric | Goalpara | Assam | ja |  |
| AS 19 | prefix | alphanumeric | Bongaigaon | Assam | ja |  |
| AS 21 | prefix | alphanumeric | Morigaon | Assam | ja |  |
| AS 22 | prefix | alphanumeric | Dhemaji | Assam | ja |  |
| AS 23 | prefix | alphanumeric | Tinsukia | Assam | ja |  |
| AS 24 | prefix | alphanumeric | Hailakandi | Assam | ja |  |
| AS 25 | prefix | alphanumeric | Kamrup | Assam | ja |  |
| AS 26 | prefix | alphanumeric | Kajalgaon | Assam | ja |  |
| AS 27 | prefix | alphanumeric | Udalguri | Assam | ja |  |
| AS 28 | prefix | alphanumeric | Mushalpur | Assam | ja | Baksa-Distrikt. Nicht in der englischen Wikipedia-Liste; übereinstimmend bei trafficchallan und vehiclesdb. |
| AS 29 | prefix | alphanumeric | Majuli | Assam | ja |  |
| AS 31 | prefix | alphanumeric | Hojai | Assam | ja |  |
| AS 32 | prefix | alphanumeric | Biswanath Chariali | Assam | ja |  |
| AS 33 | prefix | alphanumeric | Charaideo | Assam | ja |  |
| AS 34 | prefix | alphanumeric | Hatsingimari | Assam | ja |  |
| BR 01 | prefix | alphanumeric | Patna | Bihar | ja |  |
| BR 02 | prefix | alphanumeric | Gaya | Bihar | ja |  |
| BR 03 | prefix | alphanumeric | Arrah | Bihar | ja |  |
| BR 04 | prefix | alphanumeric | Chhapra | Bihar | ja |  |
| BR 05 | prefix | alphanumeric | Motihari | Bihar | ja |  |
| BR 06 | prefix | alphanumeric | Muzaffarpur | Bihar | ja |  |
| BR 07 | prefix | alphanumeric | Darbhanga | Bihar | ja |  |
| BR 08 | prefix | alphanumeric | Munger | Bihar | ja |  |
| BR 09 | prefix | alphanumeric | Begusarai | Bihar | ja |  |
| BR 10 | prefix | alphanumeric | Bhagalpur | Bihar | ja |  |
| BR 11 | prefix | alphanumeric | Purnia | Bihar | ja |  |
| BR 19 | prefix | alphanumeric | Saharsa | Bihar | ja |  |
| BR 21 | prefix | alphanumeric | Bihar Sharif | Bihar | ja |  |
| BR 22 | prefix | alphanumeric | Bettiah | Bihar | ja |  |
| BR 24 | prefix | alphanumeric | Dehri | Bihar | ja |  |
| BR 25 | prefix | alphanumeric | Jehanabad | Bihar | ja |  |
| BR 26 | prefix | alphanumeric | Aurangabad | Bihar | ja |  |
| BR 27 | prefix | alphanumeric | Nawada | Bihar | ja |  |
| BR 28 | prefix | alphanumeric | Gopalganj | Bihar | ja |  |
| BR 29 | prefix | alphanumeric | Siwan | Bihar | ja |  |
| BR 30 | prefix | alphanumeric | Sitamarhi | Bihar | ja |  |
| BR 31 | prefix | alphanumeric | Hajipur | Bihar | ja |  |
| BR 32 | prefix | alphanumeric | Madhubani | Bihar | ja |  |
| BR 33 | prefix | alphanumeric | Samastipur | Bihar | ja |  |
| BR 34 | prefix | alphanumeric | Khagaria | Bihar | ja |  |
| BR 37 | prefix | alphanumeric | Kishanganj | Bihar | ja |  |
| BR 38 | prefix | alphanumeric | Araria | Bihar | ja |  |
| BR 39 | prefix | alphanumeric | Katihar | Bihar | ja |  |
| BR 43 | prefix | alphanumeric | Madhepura | Bihar | ja |  |
| BR 44 | prefix | alphanumeric | Buxar | Bihar | ja |  |
| BR 45 | prefix | alphanumeric | Bhabua | Bihar | ja |  |
| BR 46 | prefix | alphanumeric | Jamui | Bihar | ja |  |
| BR 50 | prefix | alphanumeric | Supaul | Bihar | ja |  |
| BR 51 | prefix | alphanumeric | Banka | Bihar | ja |  |
| BR 52 | prefix | alphanumeric | Sheikhpura | Bihar | ja |  |
| BR 53 | prefix | alphanumeric | Lakhisarai | Bihar | ja |  |
| BR 55 | prefix | alphanumeric | Sheohar | Bihar | ja |  |
| BR 56 | prefix | alphanumeric | Arwal | Bihar | ja |  |
| CG 04 | prefix | alphanumeric | Raipur | Chhattisgarh | ja |  |
| CG 05 | prefix | alphanumeric | Dhamtari | Chhattisgarh | ja |  |
| CG 06 | prefix | alphanumeric | Mahasamund | Chhattisgarh | ja |  |
| CG 07 | prefix | alphanumeric | Durg | Chhattisgarh | ja |  |
| CG 08 | prefix | alphanumeric | Rajnandgaon | Chhattisgarh | ja |  |
| CG 09 | prefix | alphanumeric | Kawardha | Chhattisgarh | ja |  |
| CG 10 | prefix | alphanumeric | Bilaspur | Chhattisgarh | ja |  |
| CG 11 | prefix | alphanumeric | Janjgir | Chhattisgarh | ja |  |
| CG 12 | prefix | alphanumeric | Korba | Chhattisgarh | ja |  |
| CG 13 | prefix | alphanumeric | Raigarh | Chhattisgarh | ja |  |
| CG 14 | prefix | alphanumeric | Jashpur Nagar | Chhattisgarh | ja |  |
| CG 15 | prefix | alphanumeric | Ambikapur | Chhattisgarh | ja |  |
| CG 16 | prefix | alphanumeric | Baikunthpur | Chhattisgarh | ja |  |
| CG 17 | prefix | alphanumeric | Jagdalpur | Chhattisgarh | ja |  |
| CG 18 | prefix | alphanumeric | Dantewada | Chhattisgarh | ja |  |
| CG 19 | prefix | alphanumeric | Kanker | Chhattisgarh | ja |  |
| CG 20 | prefix | alphanumeric | Bijapur | Chhattisgarh | ja |  |
| CG 21 | prefix | alphanumeric | Narayanpur | Chhattisgarh | ja |  |
| CG 22 | prefix | alphanumeric | Baloda Bazar | Chhattisgarh | ja |  |
| CG 23 | prefix | alphanumeric | Gariaband | Chhattisgarh | ja |  |
| CG 24 | prefix | alphanumeric | Balod | Chhattisgarh | ja |  |
| CG 25 | prefix | alphanumeric | Bemetara | Chhattisgarh | ja |  |
| CG 26 | prefix | alphanumeric | Sukma | Chhattisgarh | ja |  |
| CG 27 | prefix | alphanumeric | Kondagaon | Chhattisgarh | ja |  |
| CG 28 | prefix | alphanumeric | Mungeli | Chhattisgarh | ja |  |
| CG 29 | prefix | alphanumeric | Surajpur | Chhattisgarh | ja |  |
| CG 30 | prefix | alphanumeric | Balrampur | Chhattisgarh | ja |  |
| CH 01 | prefix | alphanumeric | Chandigarh | Chandigarh | ja |  |
| CH 02 | prefix | alphanumeric | Chandigarh | Chandigarh | ja |  |
| CH 03 | prefix | alphanumeric | Chandigarh | Chandigarh | ja |  |
| CH 04 | prefix | alphanumeric | Chandigarh | Chandigarh | ja |  |
| DD 01 | prefix | alphanumeric | Silvassa | Dadra and Nagar Haveli and Daman and Diu | ja | Nachfolger von DN 09 nach der Zusammenlegung der Unionsterritorien. |
| DD 02 | prefix | alphanumeric | Diu | Dadra and Nagar Haveli and Daman and Diu | ja |  |
| DD 03 | prefix | alphanumeric | Daman | Dadra and Nagar Haveli and Daman and Diu | ja |  |
| DL 1 | prefix | alphanumeric | Mall Road, Vishwavidyalaya | Delhi | ja | Delhi schreibt die Amtsnummer ohne führende Null. |
| DL 10 | prefix | alphanumeric | Raja Garden | Delhi | ja | Delhi schreibt die Amtsnummer ohne führende Null. |
| DL 11 | prefix | alphanumeric | DTC Depot, Rohini | Delhi | ja | Delhi schreibt die Amtsnummer ohne führende Null. also DL-8CE to DL-8CX, DL-8SAA to DL-8SAY |
| DL 12 | prefix | alphanumeric | DTC Depot, Vasant Vihar | Delhi | ja | Delhi schreibt die Amtsnummer ohne führende Null. |
| DL 13 | prefix | alphanumeric | CBD Ground, Surajmal Vihar | Delhi | ja | Delhi schreibt die Amtsnummer ohne führende Null. also DL-7C (up to 8705), DL-7CH (0632 onwards), DL-7CG, DL-7CF (3543 onwards), DL-7S to DL-7SQ, DL-7SY (up to 7773), DL-7SAF (up to 5122), DL-7SAG, DL-7SAY (up to 1494) |
| DL 14 | prefix | alphanumeric | Surajmal Vihar | Delhi | ja | East Delhi District-II, gleiche Zone wie DL 13. Belegt durch das Verkehrsverzeichnis von Delhi (vehiclesdb, Verkehrsamt) und trafficchallan; die englische Wikipedia-Liste endet bei DL 13. |
| DL 2 | prefix | alphanumeric | Indraprastha Depot | Delhi | ja | Delhi schreibt die Amtsnummer ohne führende Null. |
| DL 3 | prefix | alphanumeric | DDA Market, Sheikh Sarai | Delhi | ja | Delhi schreibt die Amtsnummer ohne führende Null. |
| DL 4 | prefix | alphanumeric | Janakpuri | Delhi | ja | Delhi schreibt die Amtsnummer ohne führende Null. |
| DL 5 | prefix | alphanumeric | Loni Road, Shahdara | Delhi | ja | Delhi schreibt die Amtsnummer ohne führende Null. |
| DL 6 | prefix | alphanumeric | ISBT Sarai Kale Khan | Delhi | ja | Delhi schreibt die Amtsnummer ohne führende Null. |
| DL 7 | prefix | alphanumeric | DTC Depot, Mayur Vihar | Delhi | ja | Delhi schreibt die Amtsnummer ohne führende Null. |
| DL 8 | prefix | alphanumeric | DTC Depot, Wazirpur | Delhi | ja | Delhi schreibt die Amtsnummer ohne führende Null. |
| DL 9 | prefix | alphanumeric | Sector-10, Dwarka | Delhi | ja | Delhi schreibt die Amtsnummer ohne führende Null. |
| DN 09 | prefix | alphanumeric | Silvassa | Dadra and Nagar Haveli | nein | Historisch bis zur Zusammenlegung 2020; Nachfolger DD 01. |
| GA 01 | prefix | alphanumeric | Panaji | Goa | nein | Nicht mehr in Gebrauch. |
| GA 02 | prefix | alphanumeric | Margao | Goa | nein | Nicht mehr in Gebrauch. |
| GA 03 | prefix | alphanumeric | Mapusa | Goa | ja |  |
| GA 04 | prefix | alphanumeric | Bicholim | Goa | ja |  |
| GA 05 | prefix | alphanumeric | Ponda | Goa | ja |  |
| GA 06 | prefix | alphanumeric | Vasco da Gama | Goa | ja |  |
| GA 07 | prefix | alphanumeric | Panaji | Goa | ja |  |
| GA 08 | prefix | alphanumeric | Margao | Goa | ja |  |
| GA 09 | prefix | alphanumeric | Quepem | Goa | ja |  |
| GA 10 | prefix | alphanumeric | Canacona | Goa | ja |  |
| GA 11 | prefix | alphanumeric | Pernem | Goa | ja |  |
| GA 12 | prefix | alphanumeric | Dharbandora | Goa | ja |  |
| GJ 01 | prefix | alphanumeric | Ahmedabad (West), Subhash Bridge | Gujarat | ja |  |
| GJ 02 | prefix | alphanumeric | Mehsana | Gujarat | ja |  |
| GJ 03 | prefix | alphanumeric | Rajkot | Gujarat | ja |  |
| GJ 04 | prefix | alphanumeric | Bhavnagar | Gujarat | ja |  |
| GJ 05 | prefix | alphanumeric | Surat | Gujarat | ja |  |
| GJ 06 | prefix | alphanumeric | Vadodara | Gujarat | ja |  |
| GJ 07 | prefix | alphanumeric | Nadiad, Kheda District | Gujarat | ja |  |
| GJ 08 | prefix | alphanumeric | Palanpur, Banaskantha District | Gujarat | ja |  |
| GJ 09 | prefix | alphanumeric | Himmatnagar, Sabarkantha District | Gujarat | ja |  |
| GJ 10 | prefix | alphanumeric | Jamnagar | Gujarat | ja |  |
| GJ 11 | prefix | alphanumeric | Junagadh | Gujarat | ja |  |
| GJ 12 | prefix | alphanumeric | Bhuj, Kutch District (West) | Gujarat | ja |  |
| GJ 13 | prefix | alphanumeric | Surendranagar | Gujarat | ja |  |
| GJ 14 | prefix | alphanumeric | Amreli | Gujarat | ja |  |
| GJ 15 | prefix | alphanumeric | Valsad | Gujarat | ja |  |
| GJ 16 | prefix | alphanumeric | Bharuch | Gujarat | ja |  |
| GJ 17 | prefix | alphanumeric | Godhra, Panchmahal District | Gujarat | ja |  |
| GJ 18 | prefix | alphanumeric | Gandhinagar | Gujarat | ja |  |
| GJ 19 | prefix | alphanumeric | Bardoli, Surat District (East) | Gujarat | ja |  |
| GJ 20 | prefix | alphanumeric | Dahod | Gujarat | ja |  |
| GJ 21 | prefix | alphanumeric | Navsari | Gujarat | ja |  |
| GJ 22 | prefix | alphanumeric | Rajpipla, Narmada District | Gujarat | ja |  |
| GJ 23 | prefix | alphanumeric | Anand | Gujarat | ja |  |
| GJ 24 | prefix | alphanumeric | Patan | Gujarat | ja |  |
| GJ 25 | prefix | alphanumeric | Porbandar | Gujarat | ja |  |
| GJ 26 | prefix | alphanumeric | Vyara, Tapi District | Gujarat | ja |  |
| GJ 27 | prefix | alphanumeric | Ahmedabad (East), Vastral | Gujarat | ja |  |
| GJ 30 | prefix | alphanumeric | Ahwa, Dang District | Gujarat | ja |  |
| GJ 31 | prefix | alphanumeric | Modasa, Aravalli District | Gujarat | ja |  |
| GJ 32 | prefix | alphanumeric | Veraval, Gir Somnath District | Gujarat | ja |  |
| GJ 33 | prefix | alphanumeric | Botad | Gujarat | ja |  |
| GJ 34 | prefix | alphanumeric | Chhota Udaipur | Gujarat | ja |  |
| GJ 35 | prefix | alphanumeric | Lunawada, Mahisagar District | Gujarat | ja |  |
| GJ 36 | prefix | alphanumeric | Morbi | Gujarat | ja |  |
| GJ 37 | prefix | alphanumeric | Khambhaliya, Devbhoomi Dwarka District | Gujarat | ja |  |
| GJ 38 | prefix | alphanumeric | Bavla, Ahmedabad District (Rural) | Gujarat | ja |  |
| GJ 39 | prefix | alphanumeric | Anjar, Kutch District (East) | Gujarat | ja |  |
| GJ 40 | prefix | alphanumeric | Tharad | Gujarat | ja |  |
| HP 01 | prefix | alphanumeric | Himachal Pradesh | Himachal Pradesh | ja | Landesweite Serie für Touristenbusse und Taxis. |
| HP 02 | prefix | alphanumeric | Himachal Pradesh | Himachal Pradesh | ja | Landesweite Serie für Touristenbusse und Taxis. |
| HP 03 | prefix | alphanumeric | Shimla (Urban) | Himachal Pradesh | ja |  |
| HP 04 | prefix | alphanumeric | Kangra, Dharamsala | Himachal Pradesh | ja |  |
| HP 05 | prefix | alphanumeric | Mandi | Himachal Pradesh | ja |  |
| HP 06 | prefix | alphanumeric | Rampur Bushahr | Himachal Pradesh | ja |  |
| HP 07 | prefix | alphanumeric | Shimla (Urban) | Himachal Pradesh | ja |  |
| HP 08 | prefix | alphanumeric | Chaupal | Himachal Pradesh | ja |  |
| HP 08AA | prefix | alphanumeric | Kupvi | Himachal Pradesh | ja |  |
| HP 09 | prefix | alphanumeric | Theog | Himachal Pradesh | ja |  |
| HP 10 | prefix | alphanumeric | Rohru | Himachal Pradesh | ja |  |
| HP 11 | prefix | alphanumeric | Arki | Himachal Pradesh | ja |  |
| HP 12 | prefix | alphanumeric | Nalagarh | Himachal Pradesh | ja |  |
| HP 12AA | prefix | alphanumeric | Baddi | Himachal Pradesh | ja |  |
| HP 13 | prefix | alphanumeric | Kandaghat | Himachal Pradesh | ja |  |
| HP 14 | prefix | alphanumeric | Solan | Himachal Pradesh | ja |  |
| HP 15 | prefix | alphanumeric | Parwanoo | Himachal Pradesh | ja |  |
| HP 16 | prefix | alphanumeric | Rajgarh | Himachal Pradesh | ja |  |
| HP 16AA | prefix | alphanumeric | Pachhad, Sirmaur | Himachal Pradesh | ja |  |
| HP 17 | prefix | alphanumeric | Paonta Sahib | Himachal Pradesh | ja |  |
| HP 18 | prefix | alphanumeric | Nahan | Himachal Pradesh | ja |  |
| HP 19 | prefix | alphanumeric | Amb | Himachal Pradesh | ja |  |
| HP 19AA | prefix | alphanumeric | Gagret, Una | Himachal Pradesh | ja |  |
| HP 20 | prefix | alphanumeric | Una | Himachal Pradesh | ja |  |
| HP 21 | prefix | alphanumeric | Barsar, Hamirpur | Himachal Pradesh | ja |  |
| HP 22 | prefix | alphanumeric | Hamirpur | Himachal Pradesh | ja |  |
| HP 23 | prefix | alphanumeric | Ghumarwin | Himachal Pradesh | ja |  |
| HP 24 | prefix | alphanumeric | Bilaspur | Himachal Pradesh | ja |  |
| HP 25 | prefix | alphanumeric | Kalpa | Himachal Pradesh | ja |  |
| HP 26 | prefix | alphanumeric | Nichar, Bhaba Nagar | Himachal Pradesh | ja |  |
| HP 27 | prefix | alphanumeric | Pooh | Himachal Pradesh | ja |  |
| HP 28 | prefix | alphanumeric | Sarkaghat | Himachal Pradesh | ja |  |
| HP 29 | prefix | alphanumeric | Jogindernagar | Himachal Pradesh | ja |  |
| HP 30 | prefix | alphanumeric | Karsog | Himachal Pradesh | ja |  |
| HP 31 | prefix | alphanumeric | Sundernagar | Himachal Pradesh | ja |  |
| HP 32 | prefix | alphanumeric | Gohar, Mandi | Himachal Pradesh | ja |  |
| HP 33 | prefix | alphanumeric | Mandi | Himachal Pradesh | ja |  |
| HP 33AA | prefix | alphanumeric | Kotli | Himachal Pradesh | ja |  |
| HP 34 | prefix | alphanumeric | Kullu | Himachal Pradesh | ja |  |
| HP 35 | prefix | alphanumeric | Anni, Kullu | Himachal Pradesh | ja |  |
| HP 35AA | prefix | alphanumeric | Nirmand | Himachal Pradesh | ja |  |
| HP 36 | prefix | alphanumeric | Dehra | Himachal Pradesh | ja |  |
| HP 37 | prefix | alphanumeric | Palampur | Himachal Pradesh | ja |  |
| HP 38 | prefix | alphanumeric | Nurpur | Himachal Pradesh | ja |  |
| HP 39 | prefix | alphanumeric | Dharamshala | Himachal Pradesh | ja |  |
| HP 40 | prefix | alphanumeric | Kangra | Himachal Pradesh | ja |  |
| HP 41 | prefix | alphanumeric | Kaza | Himachal Pradesh | ja |  |
| HP 42 | prefix | alphanumeric | Keylong | Himachal Pradesh | ja |  |
| HP 43 | prefix | alphanumeric | Udaipur, Lahaul and Spiti | Himachal Pradesh | ja |  |
| HP 44 | prefix | alphanumeric | Churah, Chamba | Himachal Pradesh | ja |  |
| HP 45 | prefix | alphanumeric | Pangi | Himachal Pradesh | ja |  |
| HP 46 | prefix | alphanumeric | Bharmour | Himachal Pradesh | ja |  |
| HP 47 | prefix | alphanumeric | Dalhousie | Himachal Pradesh | ja |  |
| HP 48 | prefix | alphanumeric | Chamba | Himachal Pradesh | ja |  |
| HP 49 | prefix | alphanumeric | Banjar | Himachal Pradesh | ja |  |
| HP 50 | prefix | alphanumeric | Shimla | Himachal Pradesh | ja |  |
| HP 51 | prefix | alphanumeric | Shimla (Rural) | Himachal Pradesh | ja |  |
| HP 52 | prefix | alphanumeric | Shimla (Rural) | Himachal Pradesh | ja |  |
| HP 52AA | prefix | alphanumeric | Sunni Shimla | Himachal Pradesh | ja |  |
| HP 53 | prefix | alphanumeric | Baijnath | Himachal Pradesh | ja |  |
| HP 54 | prefix | alphanumeric | Jawali | Himachal Pradesh | ja |  |
| HP 55 | prefix | alphanumeric | Nadaun | Himachal Pradesh | ja |  |
| HP 56 | prefix | alphanumeric | Jaisinghpur | Himachal Pradesh | ja |  |
| HP 57 | prefix | alphanumeric | Chowari | Himachal Pradesh | ja |  |
| HP 58 | prefix | alphanumeric | Manali | Himachal Pradesh | ja |  |
| HP 59 | prefix | alphanumeric | Solan | Himachal Pradesh | ja |  |
| HP 60 | prefix | alphanumeric | Hamirpur | Himachal Pradesh | ja |  |
| HP 61 | prefix | alphanumeric | Kullu | Himachal Pradesh | ja |  |
| HP 62 | prefix | alphanumeric | Shimla | Himachal Pradesh | ja |  |
| HP 63 | prefix | alphanumeric | Shimla | Himachal Pradesh | ja |  |
| HP 64 | prefix | alphanumeric | Solan | Himachal Pradesh | ja |  |
| HP 65 | prefix | alphanumeric | Mandi | Himachal Pradesh | ja |  |
| HP 66 | prefix | alphanumeric | Kullu | Himachal Pradesh | ja |  |
| HP 67 | prefix | alphanumeric | Hamirpur | Himachal Pradesh | ja |  |
| HP 68 | prefix | alphanumeric | Kangra, Dharmsala | Himachal Pradesh | ja |  |
| HP 69 | prefix | alphanumeric | Bilaspur | Himachal Pradesh | ja |  |
| HP 70 | prefix | alphanumeric | Bilaspur | Himachal Pradesh | ja |  |
| HP 71 | prefix | alphanumeric | Nahan | Himachal Pradesh | ja |  |
| HP 72 | prefix | alphanumeric | Una | Himachal Pradesh | ja |  |
| HP 73 | prefix | alphanumeric | Chamba | Himachal Pradesh | ja |  |
| HP 74 | prefix | alphanumeric | Bhoranj, Hamirpur | Himachal Pradesh | ja |  |
| HP 75 | prefix | alphanumeric | Jubbal | Himachal Pradesh | ja |  |
| HP 76 | prefix | alphanumeric | Paddhar, Mandi | Himachal Pradesh | ja |  |
| HP 77 | prefix | alphanumeric | Dodra Kawar, Shimla | Himachal Pradesh | ja |  |
| HP 78 | prefix | alphanumeric | Bangana, Una | Himachal Pradesh | ja |  |
| HP 79 | prefix | alphanumeric | Sangrah, Sirmaur | Himachal Pradesh | ja |  |
| HP 80 | prefix | alphanumeric | Haroli, Una | Himachal Pradesh | ja |  |
| HP 81 | prefix | alphanumeric | Salooni | Himachal Pradesh | ja |  |
| HP 82 | prefix | alphanumeric | Balh, Mandi | Himachal Pradesh | ja |  |
| HP 83 | prefix | alphanumeric | Jawalaji, Kangra | Himachal Pradesh | ja |  |
| HP 84 | prefix | alphanumeric | Sujanpur Tihra, Hamirpur | Himachal Pradesh | ja |  |
| HP 85 | prefix | alphanumeric | Shillai, Sirmaur | Himachal Pradesh | ja |  |
| HP 85AA | prefix | alphanumeric | Kaffota, Sirmaur | Himachal Pradesh | ja |  |
| HP 86 | prefix | alphanumeric | Dharampur, Mandi | Himachal Pradesh | ja |  |
| HP 87 | prefix | alphanumeric | Janjehli, Mandi | Himachal Pradesh | ja |  |
| HP 87AA | prefix | alphanumeric | Bali Chowki, Mandi | Himachal Pradesh | ja |  |
| HP 88 | prefix | alphanumeric | Fatehpur, Kangra | Himachal Pradesh | ja |  |
| HP 89 | prefix | alphanumeric | Jhandutta, Bilaspur | Himachal Pradesh | ja |  |
| HP 90 | prefix | alphanumeric | Shahpur, Kangra | Himachal Pradesh | ja |  |
| HP 91 | prefix | alphanumeric | Naina Devi, Swarghat, Bilaspur | Himachal Pradesh | ja |  |
| HP 92 | prefix | alphanumeric | Rampur Bushahr | Himachal Pradesh | ja |  |
| HP 93 | prefix | alphanumeric | Nalagarh | Himachal Pradesh | ja |  |
| HP 94 | prefix | alphanumeric | Nagrota Bagwan | Himachal Pradesh | ja |  |
| HP 95 | prefix | alphanumeric | Kumarsain | Himachal Pradesh | ja |  |
| HP 96 | prefix | alphanumeric | Dheera, Kangra | Himachal Pradesh | ja |  |
| HP 97 | prefix | alphanumeric | Indora | Himachal Pradesh | ja |  |
| HP 98 | prefix | alphanumeric | Kasauli | Himachal Pradesh | ja |  |
| HP 99 | prefix | alphanumeric | Kotkhai | Himachal Pradesh | ja |  |
| HR 01 | prefix | alphanumeric | Ambala | Haryana | ja |  |
| HR 02 | prefix | alphanumeric | Jagadhari | Haryana | ja |  |
| HR 03 | prefix | alphanumeric | Panchkula | Haryana | ja |  |
| HR 04 | prefix | alphanumeric | Naraingarh | Haryana | ja |  |
| HR 05 | prefix | alphanumeric | Karnal | Haryana | ja |  |
| HR 06 | prefix | alphanumeric | Panipat | Haryana | ja |  |
| HR 07 | prefix | alphanumeric | Thanesar | Haryana | ja |  |
| HR 08 | prefix | alphanumeric | Kaithal | Haryana | ja |  |
| HR 09 | prefix | alphanumeric | Guhla | Haryana | ja |  |
| HR 10 | prefix | alphanumeric | Sonipat | Haryana | ja |  |
| HR 11 | prefix | alphanumeric | Gohana | Haryana | ja |  |
| HR 12 | prefix | alphanumeric | Rohtak | Haryana | ja |  |
| HR 13 | prefix | alphanumeric | Bahadurgarh | Haryana | ja |  |
| HR 14 | prefix | alphanumeric | Jhajjar | Haryana | ja |  |
| HR 15 | prefix | alphanumeric | Meham | Haryana | ja |  |
| HR 16 | prefix | alphanumeric | Bhiwani | Haryana | ja |  |
| HR 17 | prefix | alphanumeric | Siwani | Haryana | ja |  |
| HR 18 | prefix | alphanumeric | Loharu | Haryana | ja |  |
| HR 19 | prefix | alphanumeric | Charkhi Dadri | Haryana | ja |  |
| HR 20 | prefix | alphanumeric | Hisar | Haryana | ja |  |
| HR 21 | prefix | alphanumeric | Hansi | Haryana | ja |  |
| HR 22 | prefix | alphanumeric | Fatehabad | Haryana | ja |  |
| HR 23 | prefix | alphanumeric | Tohana, Jakhal Mandi | Haryana | ja |  |
| HR 24 | prefix | alphanumeric | Sirsa | Haryana | ja |  |
| HR 25 | prefix | alphanumeric | Mandi Dabwali | Haryana | ja |  |
| HR 26 | prefix | alphanumeric | Gurugram (Gurugram North) | Haryana | ja |  |
| HR 27 | prefix | alphanumeric | Nuh | Haryana | ja |  |
| HR 28 | prefix | alphanumeric | Ferozepur Jhirka | Haryana | ja |  |
| HR 29 | prefix | alphanumeric | Ballabgarh (Faridabad South) | Haryana | ja |  |
| HR 30 | prefix | alphanumeric | Palwal | Haryana | ja |  |
| HR 31 | prefix | alphanumeric | Jind | Haryana | ja |  |
| HR 32 | prefix | alphanumeric | Narwana | Haryana | ja |  |
| HR 33 | prefix | alphanumeric | Safidon | Haryana | ja |  |
| HR 34 | prefix | alphanumeric | Mahendragarh | Haryana | ja |  |
| HR 35 | prefix | alphanumeric | Narnaul | Haryana | ja |  |
| HR 36 | prefix | alphanumeric | Rewari | Haryana | ja |  |
| HR 37 | prefix | alphanumeric | Ambala | Haryana | ja |  |
| HR 38 | prefix | alphanumeric | Faridabad | Haryana | ja |  |
| HR 39 | prefix | alphanumeric | Hisar | Haryana | ja |  |
| HR 40 | prefix | alphanumeric | Assandh | Haryana | ja |  |
| HR 41 | prefix | alphanumeric | Pehowa | Haryana | ja |  |
| HR 42 | prefix | alphanumeric | Ganaur | Haryana | ja |  |
| HR 43 | prefix | alphanumeric | Kosli | Haryana | ja |  |
| HR 44 | prefix | alphanumeric | Ellenabad | Haryana | ja |  |
| HR 45 | prefix | alphanumeric | Karnal | Haryana | ja |  |
| HR 46 | prefix | alphanumeric | Rohtak | Haryana | ja |  |
| HR 47 | prefix | alphanumeric | Rewari | Haryana | ja |  |
| HR 48 | prefix | alphanumeric | Tosham | Haryana | ja |  |
| HR 49 | prefix | alphanumeric | Kalka | Haryana | ja |  |
| HR 50 | prefix | alphanumeric | Hodal | Haryana | ja |  |
| HR 51 | prefix | alphanumeric | Faridabad (Faridabad North) | Haryana | ja |  |
| HR 52 | prefix | alphanumeric | Hathin | Haryana | ja |  |
| HR 53 | prefix | alphanumeric | Adampur | Haryana | ja |  |
| HR 54 | prefix | alphanumeric | Barara | Haryana | ja |  |
| HR 55 | prefix | alphanumeric | Gurugram | Haryana | ja |  |
| HR 56 | prefix | alphanumeric | Jind | Haryana | ja |  |
| HR 57 | prefix | alphanumeric | Sirsa | Haryana | ja |  |
| HR 58 | prefix | alphanumeric | Yamunanagar | Haryana | ja |  |
| HR 59 | prefix | alphanumeric | Ratia | Haryana | ja |  |
| HR 60 | prefix | alphanumeric | Samalkha | Haryana | ja |  |
| HR 61 | prefix | alphanumeric | Bhiwani | Haryana | ja |  |
| HR 62 | prefix | alphanumeric | Fatehabad | Haryana | ja |  |
| HR 63 | prefix | alphanumeric | Jhajjar | Haryana | ja |  |
| HR 64 | prefix | alphanumeric | Kaithal | Haryana | ja |  |
| HR 65 | prefix | alphanumeric | Kurukshetra | Haryana | ja |  |
| HR 66 | prefix | alphanumeric | Narnaul | Haryana | ja |  |
| HR 67 | prefix | alphanumeric | Panipat | Haryana | ja |  |
| HR 68 | prefix | alphanumeric | Panchkula | Haryana | ja |  |
| HR 69 | prefix | alphanumeric | Sonipat | Haryana | ja |  |
| HR 71 | prefix | alphanumeric | Bilaspur | Haryana | ja |  |
| HR 72 | prefix | alphanumeric | Sohna | Haryana | ja |  |
| HR 73 | prefix | alphanumeric | Palwal | Haryana | ja |  |
| HR 74 | prefix | alphanumeric | Nuh | Haryana | ja |  |
| HR 75 | prefix | alphanumeric | Indri | Haryana | ja |  |
| HR 76 | prefix | alphanumeric | Pataudi | Haryana | ja |  |
| HR 77 | prefix | alphanumeric | Beri | Haryana | ja |  |
| HR 78 | prefix | alphanumeric | Shahabad Markanda | Haryana | ja |  |
| HR 79 | prefix | alphanumeric | Kharkhoda | Haryana | ja |  |
| HR 80 | prefix | alphanumeric | Barwala | Haryana | ja |  |
| HR 81 | prefix | alphanumeric | Bawal | Haryana | ja |  |
| HR 82 | prefix | alphanumeric | Kanina | Haryana | ja |  |
| HR 83 | prefix | alphanumeric | Kalayat | Haryana | ja |  |
| HR 84 | prefix | alphanumeric | Charkhi Dadri | Haryana | ja |  |
| HR 85 | prefix | alphanumeric | Ambala Cantt | Haryana | ja |  |
| HR 86 | prefix | alphanumeric | Narnaund | Haryana | ja |  |
| HR 87 | prefix | alphanumeric | Badkhal (Faridabad West) | Haryana | ja |  |
| HR 88 | prefix | alphanumeric | Badhra | Haryana | ja |  |
| HR 89 | prefix | alphanumeric | Badli | Haryana | ja |  |
| HR 90 | prefix | alphanumeric | Uchana | Haryana | ja |  |
| HR 91 | prefix | alphanumeric | Gharaunda | Haryana | ja |  |
| HR 92 | prefix | alphanumeric | Radaur | Haryana | ja |  |
| HR 93 | prefix | alphanumeric | Punhana | Haryana | ja |  |
| HR 94 | prefix | alphanumeric | Kalanwali | Haryana | ja |  |
| HR 95 | prefix | alphanumeric | Sampla | Haryana | ja |  |
| HR 96 | prefix | alphanumeric | Taoru | Haryana | ja |  |
| HR 97 | prefix | alphanumeric | Ladwa | Haryana | ja |  |
| HR 98 | prefix | alphanumeric | Badshahpur (Gurugram South) | Haryana | ja |  |
| JH 01 | prefix | alphanumeric | Ranchi | Jharkhand | ja |  |
| JH 02 | prefix | alphanumeric | Hazaribagh | Jharkhand | ja |  |
| JH 03 | prefix | alphanumeric | Daltonganj | Jharkhand | ja |  |
| JH 04 | prefix | alphanumeric | Dumka | Jharkhand | ja |  |
| JH 05 | prefix | alphanumeric | Jamshedpur | Jharkhand | ja |  |
| JH 06 | prefix | alphanumeric | Chaibasa | Jharkhand | ja |  |
| JH 07 | prefix | alphanumeric | Gumla | Jharkhand | ja |  |
| JH 08 | prefix | alphanumeric | Lohardaga | Jharkhand | ja |  |
| JH 09 | prefix | alphanumeric | Bokaro | Jharkhand | ja |  |
| JH 10 | prefix | alphanumeric | Dhanbad | Jharkhand | ja |  |
| JH 11 | prefix | alphanumeric | Giridih | Jharkhand | ja |  |
| JH 12 | prefix | alphanumeric | Koderma | Jharkhand | ja |  |
| JH 13 | prefix | alphanumeric | Chatra | Jharkhand | ja |  |
| JH 14 | prefix | alphanumeric | Garhwa | Jharkhand | ja |  |
| JH 15 | prefix | alphanumeric | Deoghar | Jharkhand | ja |  |
| JH 16 | prefix | alphanumeric | Pakur | Jharkhand | ja |  |
| JH 17 | prefix | alphanumeric | Godda | Jharkhand | ja |  |
| JH 18 | prefix | alphanumeric | Sahibganj | Jharkhand | ja |  |
| JH 19 | prefix | alphanumeric | Latehar | Jharkhand | ja |  |
| JH 20 | prefix | alphanumeric | Simdega | Jharkhand | ja |  |
| JH 21 | prefix | alphanumeric | Jamtara | Jharkhand | ja |  |
| JH 22 | prefix | alphanumeric | Seraikela Kharsawan | Jharkhand | ja |  |
| JH 23 | prefix | alphanumeric | Khunti | Jharkhand | ja |  |
| JH 24 | prefix | alphanumeric | Ramgarh | Jharkhand | ja |  |
| JK 01 | prefix | alphanumeric | Srinagar | Jammu and Kashmir | ja | Jammu und Kashmir wird von Indien als Unionsterritorium verwaltet; Pakistan und China beanspruchen Teile des Gebiets. |
| JK 02 | prefix | alphanumeric | Jammu | Jammu and Kashmir | ja | Jammu und Kashmir wird von Indien als Unionsterritorium verwaltet; Pakistan und China beanspruchen Teile des Gebiets. |
| JK 03 | prefix | alphanumeric | Anantnag | Jammu and Kashmir | ja | Jammu und Kashmir wird von Indien als Unionsterritorium verwaltet; Pakistan und China beanspruchen Teile des Gebiets. |
| JK 04 | prefix | alphanumeric | Budgam | Jammu and Kashmir | ja | Jammu und Kashmir wird von Indien als Unionsterritorium verwaltet; Pakistan und China beanspruchen Teile des Gebiets. |
| JK 05 | prefix | alphanumeric | Baramulla | Jammu and Kashmir | ja | Jammu und Kashmir wird von Indien als Unionsterritorium verwaltet; Pakistan und China beanspruchen Teile des Gebiets. |
| JK 06 | prefix | alphanumeric | Doda | Jammu and Kashmir | ja | Jammu und Kashmir wird von Indien als Unionsterritorium verwaltet; Pakistan und China beanspruchen Teile des Gebiets. |
| JK 07 | prefix | alphanumeric | Kargil | Jammu and Kashmir | nein | Historisch bis zur Bildung des Unionsterritoriums Ladakh; Nachfolger LA 01. Jammu und Kashmir wird von Indien als Unionsterritorium verwaltet; Pakistan und China beanspruchen Teile des Gebiets. |
| JK 08 | prefix | alphanumeric | Lakhanpur, Kathua | Jammu and Kashmir | ja | Jammu und Kashmir wird von Indien als Unionsterritorium verwaltet; Pakistan und China beanspruchen Teile des Gebiets. |
| JK 09 | prefix | alphanumeric | Kupwara | Jammu and Kashmir | ja | Jammu und Kashmir wird von Indien als Unionsterritorium verwaltet; Pakistan und China beanspruchen Teile des Gebiets. |
| JK 10 | prefix | alphanumeric | Leh | Jammu and Kashmir | nein | Historisch bis zur Bildung des Unionsterritoriums Ladakh; Nachfolger LA 02. Jammu und Kashmir wird von Indien als Unionsterritorium verwaltet; Pakistan und China beanspruchen Teile des Gebiets. |
| JK 11 | prefix | alphanumeric | Rajouri | Jammu and Kashmir | ja | Jammu und Kashmir wird von Indien als Unionsterritorium verwaltet; Pakistan und China beanspruchen Teile des Gebiets. |
| JK 12 | prefix | alphanumeric | Poonch | Jammu and Kashmir | ja | Jammu und Kashmir wird von Indien als Unionsterritorium verwaltet; Pakistan und China beanspruchen Teile des Gebiets. |
| JK 13 | prefix | alphanumeric | Pulwama | Jammu and Kashmir | ja | Jammu und Kashmir wird von Indien als Unionsterritorium verwaltet; Pakistan und China beanspruchen Teile des Gebiets. |
| JK 14 | prefix | alphanumeric | Udhampur | Jammu and Kashmir | ja | Jammu und Kashmir wird von Indien als Unionsterritorium verwaltet; Pakistan und China beanspruchen Teile des Gebiets. |
| JK 15 | prefix | alphanumeric | Bandipora | Jammu and Kashmir | ja | Jammu und Kashmir wird von Indien als Unionsterritorium verwaltet; Pakistan und China beanspruchen Teile des Gebiets. |
| JK 16 | prefix | alphanumeric | Ganderbal | Jammu and Kashmir | ja | Jammu und Kashmir wird von Indien als Unionsterritorium verwaltet; Pakistan und China beanspruchen Teile des Gebiets. |
| JK 17 | prefix | alphanumeric | Kishtwar | Jammu and Kashmir | ja | Jammu und Kashmir wird von Indien als Unionsterritorium verwaltet; Pakistan und China beanspruchen Teile des Gebiets. |
| JK 18 | prefix | alphanumeric | Kulgam | Jammu and Kashmir | ja | Jammu und Kashmir wird von Indien als Unionsterritorium verwaltet; Pakistan und China beanspruchen Teile des Gebiets. |
| JK 19 | prefix | alphanumeric | Ramban | Jammu and Kashmir | ja | Jammu und Kashmir wird von Indien als Unionsterritorium verwaltet; Pakistan und China beanspruchen Teile des Gebiets. |
| JK 20 | prefix | alphanumeric | Reasi | Jammu and Kashmir | ja | Jammu und Kashmir wird von Indien als Unionsterritorium verwaltet; Pakistan und China beanspruchen Teile des Gebiets. |
| JK 21 | prefix | alphanumeric | Samba | Jammu and Kashmir | ja | Jammu und Kashmir wird von Indien als Unionsterritorium verwaltet; Pakistan und China beanspruchen Teile des Gebiets. |
| JK 22 | prefix | alphanumeric | Shopian | Jammu and Kashmir | ja | Jammu und Kashmir wird von Indien als Unionsterritorium verwaltet; Pakistan und China beanspruchen Teile des Gebiets. |
| KA 01 | prefix | alphanumeric | Bengaluru Central, HSR Layout (Previously located in Koramangala) | Karnataka | ja |  |
| KA 02 | prefix | alphanumeric | Bengaluru West, Rajajinagar | Karnataka | ja |  |
| KA 03 | prefix | alphanumeric | Bengaluru East, Kasturinagar (Previously located in Indiranagar) | Karnataka | ja |  |
| KA 04 | prefix | alphanumeric | Bengaluru North, Yeshwantpur | Karnataka | ja |  |
| KA 05 | prefix | alphanumeric | Bengaluru South, Jayaprakash Nagara (Previously located in Jayanagar) | Karnataka | ja |  |
| KA 06 | prefix | alphanumeric | Tumakuru | Karnataka | ja |  |
| KA 07 | prefix | alphanumeric | Kolar | Karnataka | ja |  |
| KA 08 | prefix | alphanumeric | Kolar (KGF region) | Karnataka | ja |  |
| KA 10 | prefix | alphanumeric | Chamarajanagar | Karnataka | ja |  |
| KA 11 | prefix | alphanumeric | Mandya | Karnataka | ja |  |
| KA 12 | prefix | alphanumeric | Madikeri | Karnataka | ja |  |
| KA 13 | prefix | alphanumeric | Hassan | Karnataka | ja |  |
| KA 14 | prefix | alphanumeric | Shivamogga | Karnataka | ja |  |
| KA 15 | prefix | alphanumeric | Sagara | Karnataka | ja |  |
| KA 16 | prefix | alphanumeric | Chitradurga | Karnataka | ja |  |
| KA 17 | prefix | alphanumeric | Davanagere | Karnataka | ja |  |
| KA 18 | prefix | alphanumeric | Chikkamagaluru | Karnataka | ja |  |
| KA 19 | prefix | alphanumeric | Mangaluru | Karnataka | ja |  |
| KA 20 | prefix | alphanumeric | Udupi | Karnataka | ja |  |
| KA 21 | prefix | alphanumeric | Puttur | Karnataka | ja |  |
| KA 22 | prefix | alphanumeric | Belagavi | Karnataka | ja |  |
| KA 23 | prefix | alphanumeric | Chikkodi | Karnataka | ja |  |
| KA 24 | prefix | alphanumeric | Bailhongal | Karnataka | ja |  |
| KA 25 | prefix | alphanumeric | Dharwad | Karnataka | ja |  |
| KA 26 | prefix | alphanumeric | Gadag | Karnataka | ja |  |
| KA 27 | prefix | alphanumeric | Haveri | Karnataka | ja |  |
| KA 28 | prefix | alphanumeric | Vijayapura | Karnataka | ja |  |
| KA 29 | prefix | alphanumeric | Bagalkote | Karnataka | ja |  |
| KA 30 | prefix | alphanumeric | Karwar | Karnataka | ja |  |
| KA 31 | prefix | alphanumeric | Sirsi | Karnataka | ja |  |
| KA 32 | prefix | alphanumeric | Kalaburagi | Karnataka | ja |  |
| KA 33 | prefix | alphanumeric | Yadgir | Karnataka | ja |  |
| KA 34 | prefix | alphanumeric | Ballari | Karnataka | ja |  |
| KA 35 | prefix | alphanumeric | Hosapete | Karnataka | ja |  |
| KA 36 | prefix | alphanumeric | Raichur | Karnataka | ja |  |
| KA 37 | prefix | alphanumeric | Koppal | Karnataka | ja |  |
| KA 38 | prefix | alphanumeric | Bidar | Karnataka | ja |  |
| KA 39 | prefix | alphanumeric | Bhalki | Karnataka | ja |  |
| KA 40 | prefix | alphanumeric | Chikkaballapura | Karnataka | ja |  |
| KA 41 | prefix | alphanumeric | Jnana Bharathi (Bengaluru Western Suburbs) | Karnataka | ja |  |
| KA 42 | prefix | alphanumeric | Ramanagara | Karnataka | ja |  |
| KA 43 | prefix | alphanumeric | Devanahalli | Karnataka | ja |  |
| KA 44 | prefix | alphanumeric | Tiptur | Karnataka | ja |  |
| KA 45 | prefix | alphanumeric | Hunsur | Karnataka | ja |  |
| KA 46 | prefix | alphanumeric | Sakleshpura, Hassan District | Karnataka | ja |  |
| KA 47 | prefix | alphanumeric | Honnavar, Uttara Kannada District | Karnataka | ja |  |
| KA 48 | prefix | alphanumeric | Jamkhandi, Bagalkote District | Karnataka | ja |  |
| KA 49 | prefix | alphanumeric | Gokak, Belagavi District | Karnataka | ja |  |
| KA 50 | prefix | alphanumeric | Yelahanka, Bengaluru (Bengaluru Northern Suburbs) | Karnataka | ja |  |
| KA 51 | prefix | alphanumeric | Electronic City, Bengaluru (Bengaluru Southern Suburbs) | Karnataka | ja |  |
| KA 52 | prefix | alphanumeric | Nelamangala, Bengaluru Rural District | Karnataka | ja |  |
| KA 53 | prefix | alphanumeric | Krishnarajapuram, Bengaluru (Bengaluru Eastern Suburbs) | Karnataka | ja |  |
| KA 54 | prefix | alphanumeric | Nagamangala, Mandya District | Karnataka | ja |  |
| KA 55 | prefix | alphanumeric | Mysuru East | Karnataka | ja |  |
| KA 56 | prefix | alphanumeric | Basavakalyan, Bidar District | Karnataka | ja |  |
| KA 57 | prefix | alphanumeric | Shantinagara, KSRTC and BMTC buses | Karnataka | ja |  |
| KA 59 | prefix | alphanumeric | Chandapura, Bengaluru Urban District | Karnataka | ja |  |
| KA 63 | prefix | alphanumeric | Dharwad East | Karnataka | ja |  |
| KA 64 | prefix | alphanumeric | Madhugiri, Tumkur District | Karnataka | ja |  |
| KA 65 | prefix | alphanumeric | Dandeli, Uttara Kannada District | Karnataka | ja |  |
| KA 66 | prefix | alphanumeric | Tarikere, Chikkamagaluru District | Karnataka | ja |  |
| KA 67 | prefix | alphanumeric | Chintamani, Chikkaballapura District | Karnataka | ja |  |
| KA 68 | prefix | alphanumeric | Ranebennur, Haveri District | Karnataka | ja |  |
| KA 69 | prefix | alphanumeric | Ramdurg, Belagavi District | Karnataka | ja |  |
| KA 70 | prefix | alphanumeric | Bantwal, Dakshina Kannada District | Karnataka | ja |  |
| KA 71 | prefix | alphanumeric | Athani, Belagavi District | Karnataka | ja |  |
| KL 01 | prefix | alphanumeric | Thiruvananthapuram | Kerala | ja |  |
| KL 02 | prefix | alphanumeric | Kollam | Kerala | ja |  |
| KL 03 | prefix | alphanumeric | Pathanamthitta | Kerala | ja |  |
| KL 04 | prefix | alphanumeric | Alappuzha | Kerala | ja |  |
| KL 05 | prefix | alphanumeric | Kottayam | Kerala | ja |  |
| KL 06 | prefix | alphanumeric | Idukki | Kerala | ja |  |
| KL 07 | prefix | alphanumeric | Kochi, Ernakulam District. | Kerala | ja |  |
| KL 08 | prefix | alphanumeric | Thrissur | Kerala | ja |  |
| KL 09 | prefix | alphanumeric | Palakkad | Kerala | ja |  |
| KL 10 | prefix | alphanumeric | Malappuram (part of Ernad, Perintalmanna & Tirur Taluks) | Kerala | ja |  |
| KL 11 | prefix | alphanumeric | Kozhikode | Kerala | ja |  |
| KL 12 | prefix | alphanumeric | Kalpetta, Wayanad District | Kerala | ja |  |
| KL 13 | prefix | alphanumeric | Kannur | Kerala | ja |  |
| KL 14 | prefix | alphanumeric | Kasaragod | Kerala | ja |  |
| KL 16 | prefix | alphanumeric | Attingal, Thiruvananthapuram District | Kerala | ja |  |
| KL 17 | prefix | alphanumeric | Muvattupuzha, Ernakulam District | Kerala | ja |  |
| KL 18 | prefix | alphanumeric | Vadakara, Kozhikode District | Kerala | ja |  |
| KL 19 | prefix | alphanumeric | Parassala, Thiruvananthapuram District | Kerala | ja |  |
| KL 20 | prefix | alphanumeric | Neyyattinkara, Thiruvananthapuram District | Kerala | ja |  |
| KL 21 | prefix | alphanumeric | Nedumangad, Thiruvananthapuram District | Kerala | ja |  |
| KL 22 | prefix | alphanumeric | Kazhakkoottam, Thiruvananthapuram | Kerala | ja |  |
| KL 23 | prefix | alphanumeric | Karunagappalli, Kollam District | Kerala | ja |  |
| KL 24 | prefix | alphanumeric | Kottarakkara, Kollam District | Kerala | ja |  |
| KL 25 | prefix | alphanumeric | Punalur, Kollam District | Kerala | ja |  |
| KL 26 | prefix | alphanumeric | Adoor, Pathanamthitta District | Kerala | ja |  |
| KL 27 | prefix | alphanumeric | Tiruvalla, Pathanamthitta District | Kerala | ja |  |
| KL 28 | prefix | alphanumeric | Mallappally, Pathanamthitta District | Kerala | ja |  |
| KL 29 | prefix | alphanumeric | Kayamkulam, Alappuzha District | Kerala | ja |  |
| KL 30 | prefix | alphanumeric | Chengannur, Alappuzha District | Kerala | ja |  |
| KL 31 | prefix | alphanumeric | Mavelikkara, Alappuzha District | Kerala | ja |  |
| KL 32 | prefix | alphanumeric | Cherthala, Alappuzha District | Kerala | ja |  |
| KL 33 | prefix | alphanumeric | Changanassery, Kottayam District | Kerala | ja |  |
| KL 34 | prefix | alphanumeric | Kanjirapalli, Kottayam District | Kerala | ja |  |
| KL 35 | prefix | alphanumeric | Pala, Kottayam District | Kerala | ja |  |
| KL 36 | prefix | alphanumeric | Vaikom, Kottayam District | Kerala | ja |  |
| KL 37 | prefix | alphanumeric | Vandiperiyar, Idukki District | Kerala | ja |  |
| KL 38 | prefix | alphanumeric | Thodupuzha, Idukki District | Kerala | ja |  |
| KL 39 | prefix | alphanumeric | Thripunithura, Ernakulam District | Kerala | ja |  |
| KL 40 | prefix | alphanumeric | Perumbavoor, Ernakulam District | Kerala | ja |  |
| KL 41 | prefix | alphanumeric | Aluva, Ernakulam District | Kerala | ja |  |
| KL 42 | prefix | alphanumeric | North Paravur, Ernakulam District | Kerala | ja |  |
| KL 43 | prefix | alphanumeric | Fort Kochi & Mattancherry, Ernakulam District | Kerala | ja |  |
| KL 44 | prefix | alphanumeric | Kothamangalam, Ernakulam District | Kerala | ja |  |
| KL 45 | prefix | alphanumeric | Irinjalakuda, Thrissur District | Kerala | ja |  |
| KL 46 | prefix | alphanumeric | Guruvayur, Thrissur District | Kerala | ja |  |
| KL 47 | prefix | alphanumeric | Kodungallur, Thrissur District | Kerala | ja |  |
| KL 48 | prefix | alphanumeric | Wadakkancherry, Thrissur District | Kerala | ja |  |
| KL 49 | prefix | alphanumeric | Alathur, Palakkad District | Kerala | ja |  |
| KL 50 | prefix | alphanumeric | Mannarkkad, Palakkad District | Kerala | ja |  |
| KL 51 | prefix | alphanumeric | Ottapalam, Palakkad District | Kerala | ja |  |
| KL 52 | prefix | alphanumeric | Pattambi, Palakkad District | Kerala | ja |  |
| KL 53 | prefix | alphanumeric | Perinthalmanna, Malappuram District | Kerala | ja |  |
| KL 54 | prefix | alphanumeric | Ponnani, Malappuram District | Kerala | ja |  |
| KL 55 | prefix | alphanumeric | Tirur, Malappuram District | Kerala | ja |  |
| KL 56 | prefix | alphanumeric | Koyilandy, Kozhikode District | Kerala | ja |  |
| KL 57 | prefix | alphanumeric | Koduvally, Kozhikode District | Kerala | ja |  |
| KL 58 | prefix | alphanumeric | Thalassery, Kannur District | Kerala | ja |  |
| KL 59 | prefix | alphanumeric | Taliparamba, Kannur District | Kerala | ja |  |
| KL 60 | prefix | alphanumeric | Kanhangad, Kasargod District | Kerala | ja |  |
| KL 61 | prefix | alphanumeric | Kunnathur, Kollam District | Kerala | ja |  |
| KL 62 | prefix | alphanumeric | Ranni, Pathanamthitta District | Kerala | ja |  |
| KL 63 | prefix | alphanumeric | Angamaly, Ernakulam District | Kerala | ja |  |
| KL 64 | prefix | alphanumeric | Chalakkudy, Thrissur District | Kerala | ja |  |
| KL 65 | prefix | alphanumeric | Tirurangadi, Malappuram District | Kerala | ja |  |
| KL 66 | prefix | alphanumeric | Kuttanad, Alappuzha District | Kerala | ja |  |
| KL 67 | prefix | alphanumeric | Uzhavoor, Kottayam District | Kerala | ja |  |
| KL 68 | prefix | alphanumeric | Devikulam, Idukki District | Kerala | ja |  |
| KL 69 | prefix | alphanumeric | Udumbanchola, Idukki District | Kerala | ja |  |
| KL 70 | prefix | alphanumeric | Chittur, Palakkad District | Kerala | ja |  |
| KL 71 | prefix | alphanumeric | Nilambur, Malappuram District | Kerala | ja |  |
| KL 72 | prefix | alphanumeric | Mananthavady, Wayanad District | Kerala | ja |  |
| KL 73 | prefix | alphanumeric | Sulthan Bathery, Wayanad District | Kerala | ja |  |
| KL 74 | prefix | alphanumeric | Kattakada, Thiruvananthapuram District | Kerala | ja |  |
| KL 75 | prefix | alphanumeric | Thriprayar, Thrissur District | Kerala | ja |  |
| KL 76 | prefix | alphanumeric | Nanmanda, Kozhikode District | Kerala | ja |  |
| KL 77 | prefix | alphanumeric | Perambra, Kozhikode District | Kerala | ja |  |
| KL 78 | prefix | alphanumeric | Iritty, Kannur District | Kerala | ja |  |
| KL 79 | prefix | alphanumeric | Vellarikundu, Kasargod District | Kerala | ja |  |
| KL 80 | prefix | alphanumeric | Pathanapuram, Kollam District | Kerala | ja |  |
| KL 81 | prefix | alphanumeric | Varkala, Thiruvananthapuram District | Kerala | ja |  |
| KL 82 | prefix | alphanumeric | Chadayamangalam, Kollam District | Kerala | ja |  |
| KL 83 | prefix | alphanumeric | Konni, Pathanamthitta District | Kerala | ja |  |
| KL 84 | prefix | alphanumeric | Kondotty, Malappuram District | Kerala | ja |  |
| KL 85 | prefix | alphanumeric | Ramanattukara-Feroke, Kozhikode District | Kerala | ja |  |
| KL 86 | prefix | alphanumeric | Payyannur, Kannur District | Kerala | ja |  |
| LA 01 | prefix | alphanumeric | Kargil, Padum und Dras | Ladakh | ja | Zuvor JK 07 für Kargil. Ladakh wird von Indien als Unionsterritorium verwaltet; Pakistan und China beanspruchen Teile des Gebiets. |
| LA 02 | prefix | alphanumeric | Leh, Nyoma, Diskit und Khalatse | Ladakh | ja | Zuvor JK 10 für Leh. Ladakh wird von Indien als Unionsterritorium verwaltet; Pakistan und China beanspruchen Teile des Gebiets. |
| LD 01 | prefix | alphanumeric | Kavaratti | Lakshadweep | ja |  |
| LD 02 | prefix | alphanumeric | Agatti | Lakshadweep | ja |  |
| LD 03 | prefix | alphanumeric | Amini | Lakshadweep | ja |  |
| LD 04 | prefix | alphanumeric | Androth | Lakshadweep | ja |  |
| LD 05 | prefix | alphanumeric | Kadmat | Lakshadweep | ja |  |
| LD 06 | prefix | alphanumeric | Kiltan | Lakshadweep | ja |  |
| LD 07 | prefix | alphanumeric | Kalpeni | Lakshadweep | ja |  |
| LD 08 | prefix | alphanumeric | Kalpeni | Lakshadweep | ja |  |
| LD 09 | prefix | alphanumeric | Minicoy | Lakshadweep | ja |  |
| MH 01 | prefix | alphanumeric | Mumbai Central (Tardeo) | Maharashtra | ja |  |
| MH 02 | prefix | alphanumeric | Mumbai West (Andheri) | Maharashtra | ja |  |
| MH 03 | prefix | alphanumeric | Mumbai East (Wadala) | Maharashtra | ja |  |
| MH 04 | prefix | alphanumeric | Thane | Maharashtra | ja |  |
| MH 05 | prefix | alphanumeric | Kalyan | Maharashtra | ja |  |
| MH 06 | prefix | alphanumeric | Raigad | Maharashtra | ja |  |
| MH 07 | prefix | alphanumeric | Sindhudurg | Maharashtra | ja |  |
| MH 08 | prefix | alphanumeric | Ratnagiri | Maharashtra | ja |  |
| MH 09 | prefix | alphanumeric | Kolhapur | Maharashtra | ja |  |
| MH 10 | prefix | alphanumeric | Sangli | Maharashtra | ja |  |
| MH 11 | prefix | alphanumeric | Satara | Maharashtra | ja |  |
| MH 12 | prefix | alphanumeric | Pune | Maharashtra | ja | Serie ausgeschöpft; für dieselbe Zuständigkeit wurde MH 61 vergeben. |
| MH 13 | prefix | alphanumeric | Solapur | Maharashtra | ja |  |
| MH 14 | prefix | alphanumeric | Pimpri-Chinchwad | Maharashtra | ja |  |
| MH 15 | prefix | alphanumeric | Nashik | Maharashtra | ja |  |
| MH 16 | prefix | alphanumeric | Ahmednagar | Maharashtra | ja |  |
| MH 17 | prefix | alphanumeric | Shrirampur | Maharashtra | ja |  |
| MH 18 | prefix | alphanumeric | Dhule | Maharashtra | ja |  |
| MH 19 | prefix | alphanumeric | Jalgaon | Maharashtra | ja |  |
| MH 20 | prefix | alphanumeric | Chhatrapati Sambhajinagar | Maharashtra | ja |  |
| MH 21 | prefix | alphanumeric | Jalna | Maharashtra | ja |  |
| MH 22 | prefix | alphanumeric | Parbhani | Maharashtra | ja |  |
| MH 23 | prefix | alphanumeric | Beed | Maharashtra | ja |  |
| MH 24 | prefix | alphanumeric | Latur | Maharashtra | ja |  |
| MH 25 | prefix | alphanumeric | Dharashiv | Maharashtra | ja |  |
| MH 26 | prefix | alphanumeric | Nanded | Maharashtra | ja |  |
| MH 27 | prefix | alphanumeric | Amravati | Maharashtra | ja |  |
| MH 28 | prefix | alphanumeric | Buldhana | Maharashtra | ja |  |
| MH 29 | prefix | alphanumeric | Yavatmal | Maharashtra | ja |  |
| MH 30 | prefix | alphanumeric | Akola | Maharashtra | ja |  |
| MH 31 | prefix | alphanumeric | Nagpur West | Maharashtra | ja |  |
| MH 32 | prefix | alphanumeric | Wardha | Maharashtra | ja |  |
| MH 33 | prefix | alphanumeric | Gadchiroli | Maharashtra | ja |  |
| MH 34 | prefix | alphanumeric | Chandrapur | Maharashtra | ja |  |
| MH 35 | prefix | alphanumeric | Gondia | Maharashtra | ja |  |
| MH 36 | prefix | alphanumeric | Bhandara | Maharashtra | ja |  |
| MH 37 | prefix | alphanumeric | Washim | Maharashtra | ja |  |
| MH 38 | prefix | alphanumeric | Hingoli | Maharashtra | ja |  |
| MH 39 | prefix | alphanumeric | Nandurbar | Maharashtra | ja |  |
| MH 40 | prefix | alphanumeric | Nagpur Rural | Maharashtra | ja |  |
| MH 41 | prefix | alphanumeric | Malegaon | Maharashtra | ja |  |
| MH 42 | prefix | alphanumeric | Baramati | Maharashtra | ja |  |
| MH 43 | prefix | alphanumeric | Navi Mumbai | Maharashtra | ja |  |
| MH 44 | prefix | alphanumeric | Ambajogai | Maharashtra | ja |  |
| MH 45 | prefix | alphanumeric | Akluj | Maharashtra | ja |  |
| MH 46 | prefix | alphanumeric | Panvel | Maharashtra | ja |  |
| MH 47 | prefix | alphanumeric | Mumbai North (Borivali) | Maharashtra | ja |  |
| MH 48 | prefix | alphanumeric | Vasai | Maharashtra | ja |  |
| MH 49 | prefix | alphanumeric | Nagpur East | Maharashtra | ja |  |
| MH 50 | prefix | alphanumeric | Karad | Maharashtra | ja |  |
| MH 51 | prefix | alphanumeric | Ichalkaranji | Maharashtra | ja |  |
| MH 52 | prefix | alphanumeric | Chalisgaon | Maharashtra | ja |  |
| MH 53 | prefix | alphanumeric | Phaltan | Maharashtra | ja |  |
| MH 54 | prefix | alphanumeric | Bhadgaon | Maharashtra | ja |  |
| MH 55 | prefix | alphanumeric | Udgir | Maharashtra | ja |  |
| MH 56 | prefix | alphanumeric | Khamgaon | Maharashtra | ja |  |
| MH 57 | prefix | alphanumeric | Vaijapur | Maharashtra | ja |  |
| MH 58 | prefix | alphanumeric | Mira-Bhayandar | Maharashtra | ja |  |
| MH 59 | prefix | alphanumeric | Jat | Maharashtra | ja |  |
| MH 60 | prefix | alphanumeric | Palghar | Maharashtra | ja |  |
| MH 61 | prefix | alphanumeric | Pune (New) | Maharashtra | ja |  |
| ML 04 | prefix | alphanumeric | Jowai | Meghalaya | ja |  |
| ML 05 | prefix | alphanumeric | Shillong | Meghalaya | ja |  |
| ML 06 | prefix | alphanumeric | Nongstoin | Meghalaya | ja |  |
| ML 07 | prefix | alphanumeric | William Nagar | Meghalaya | ja |  |
| ML 08 | prefix | alphanumeric | Tura | Meghalaya | ja |  |
| ML 09 | prefix | alphanumeric | Baghmara | Meghalaya | ja |  |
| ML 10 | prefix | alphanumeric | Nongpoh | Meghalaya | ja |  |
| ML 11 | prefix | alphanumeric | Khliehriat | Meghalaya | ja | East Jaintia Hills. Nicht in der englischen Wikipedia-Liste; trafficchallan verweist auf megtransport.gov.in, vehiclesdb auf eine Amtsquelle. |
| MN 01 | prefix | alphanumeric | Imphal West | Manipur | ja |  |
| MN 02 | prefix | alphanumeric | Churachandpur | Manipur | ja |  |
| MN 03 | prefix | alphanumeric | Kangpokpi | Manipur | ja |  |
| MN 04 | prefix | alphanumeric | Thoubal | Manipur | ja |  |
| MN 05 | prefix | alphanumeric | Bishnupur | Manipur | ja |  |
| MN 06 | prefix | alphanumeric | Imphal East | Manipur | ja |  |
| MN 07 | prefix | alphanumeric | Ukhrul | Manipur | ja |  |
| MN 08 | prefix | alphanumeric | Senapati | Manipur | ja |  |
| MP 04 | prefix | alphanumeric | Bhopal | Madhya Pradesh | ja |  |
| MP 05 | prefix | alphanumeric | Hoshangabad | Madhya Pradesh | ja |  |
| MP 06 | prefix | alphanumeric | Morena | Madhya Pradesh | ja |  |
| MP 07 | prefix | alphanumeric | Gwalior | Madhya Pradesh | ja |  |
| MP 08 | prefix | alphanumeric | Guna | Madhya Pradesh | ja |  |
| MP 09 | prefix | alphanumeric | Indore | Madhya Pradesh | ja |  |
| MP 10 | prefix | alphanumeric | Khargone | Madhya Pradesh | ja |  |
| MP 11 | prefix | alphanumeric | Dhar | Madhya Pradesh | ja |  |
| MP 12 | prefix | alphanumeric | Khandwa | Madhya Pradesh | ja |  |
| MP 13 | prefix | alphanumeric | Ujjain | Madhya Pradesh | ja |  |
| MP 14 | prefix | alphanumeric | Mandsaur | Madhya Pradesh | ja |  |
| MP 15 | prefix | alphanumeric | Sagar | Madhya Pradesh | ja |  |
| MP 16 | prefix | alphanumeric | Chhatarpur | Madhya Pradesh | ja |  |
| MP 17 | prefix | alphanumeric | Rewa | Madhya Pradesh | ja |  |
| MP 18 | prefix | alphanumeric | Shahdol | Madhya Pradesh | ja |  |
| MP 19 | prefix | alphanumeric | Satna | Madhya Pradesh | ja |  |
| MP 20 | prefix | alphanumeric | Jabalpur | Madhya Pradesh | ja |  |
| MP 21 | prefix | alphanumeric | Katni | Madhya Pradesh | ja |  |
| MP 22 | prefix | alphanumeric | Seoni | Madhya Pradesh | ja |  |
| MP 28 | prefix | alphanumeric | Chhindwara | Madhya Pradesh | ja |  |
| MP 30 | prefix | alphanumeric | Bhind | Madhya Pradesh | ja |  |
| MP 31 | prefix | alphanumeric | Sheopur | Madhya Pradesh | ja |  |
| MP 32 | prefix | alphanumeric | Datia | Madhya Pradesh | ja |  |
| MP 33 | prefix | alphanumeric | Shivpuri | Madhya Pradesh | ja |  |
| MP 34 | prefix | alphanumeric | Damoh | Madhya Pradesh | ja |  |
| MP 35 | prefix | alphanumeric | Panna | Madhya Pradesh | ja |  |
| MP 36 | prefix | alphanumeric | Tikamgarh | Madhya Pradesh | ja |  |
| MP 37 | prefix | alphanumeric | Sehore | Madhya Pradesh | ja |  |
| MP 38 | prefix | alphanumeric | Raisen | Madhya Pradesh | ja |  |
| MP 39 | prefix | alphanumeric | Rajgarh | Madhya Pradesh | ja |  |
| MP 40 | prefix | alphanumeric | Vidisha | Madhya Pradesh | ja |  |
| MP 41 | prefix | alphanumeric | Dewas | Madhya Pradesh | ja |  |
| MP 42 | prefix | alphanumeric | Shajapur | Madhya Pradesh | ja |  |
| MP 43 | prefix | alphanumeric | Ratlam | Madhya Pradesh | ja |  |
| MP 44 | prefix | alphanumeric | Neemuch | Madhya Pradesh | ja |  |
| MP 45 | prefix | alphanumeric | Jhabua | Madhya Pradesh | ja |  |
| MP 46 | prefix | alphanumeric | Barwani | Madhya Pradesh | ja |  |
| MP 47 | prefix | alphanumeric | Harda | Madhya Pradesh | ja |  |
| MP 48 | prefix | alphanumeric | Betul | Madhya Pradesh | ja |  |
| MP 49 | prefix | alphanumeric | Narsinghpur | Madhya Pradesh | ja |  |
| MP 50 | prefix | alphanumeric | Balaghat | Madhya Pradesh | ja |  |
| MP 51 | prefix | alphanumeric | Mandla | Madhya Pradesh | ja |  |
| MP 52 | prefix | alphanumeric | Dindori | Madhya Pradesh | ja |  |
| MP 53 | prefix | alphanumeric | Sidhi | Madhya Pradesh | ja |  |
| MP 54 | prefix | alphanumeric | Umaria | Madhya Pradesh | ja |  |
| MP 65 | prefix | alphanumeric | Anuppur | Madhya Pradesh | ja |  |
| MP 66 | prefix | alphanumeric | Singrauli | Madhya Pradesh | ja |  |
| MP 67 | prefix | alphanumeric | Ashoknagar | Madhya Pradesh | ja |  |
| MP 68 | prefix | alphanumeric | Burhanpur | Madhya Pradesh | ja |  |
| MP 69 | prefix | alphanumeric | Alirajpur | Madhya Pradesh | ja |  |
| MP 70 | prefix | alphanumeric | Agar | Madhya Pradesh | ja |  |
| MP 71 | prefix | alphanumeric | Niwari | Madhya Pradesh | ja |  |
| MP 73 | prefix | alphanumeric | Maihar | Madhya Pradesh | ja |  |
| MP 74 | prefix | alphanumeric | Pandhurna | Madhya Pradesh | ja |  |
| MP 79 | prefix | alphanumeric | Mauganj | Madhya Pradesh | ja |  |
| MZ 01 | prefix | alphanumeric | Aizawl | Mizoram | ja |  |
| MZ 02 | prefix | alphanumeric | Lunglei | Mizoram | ja |  |
| MZ 03 | prefix | alphanumeric | Saiha | Mizoram | ja |  |
| MZ 04 | prefix | alphanumeric | Champhai | Mizoram | ja |  |
| MZ 05 | prefix | alphanumeric | Kolasib | Mizoram | ja |  |
| MZ 06 | prefix | alphanumeric | Serchhip | Mizoram | ja |  |
| MZ 07 | prefix | alphanumeric | Lawngtlai | Mizoram | ja |  |
| MZ 08 | prefix | alphanumeric | Mamit | Mizoram | ja |  |
| NL 01 | prefix | alphanumeric | Kohima | Nagaland | ja |  |
| NL 02 | prefix | alphanumeric | Mokokchung District | Nagaland | ja |  |
| NL 03 | prefix | alphanumeric | Tuensang District | Nagaland | ja |  |
| NL 04 | prefix | alphanumeric | Mon District | Nagaland | ja |  |
| NL 05 | prefix | alphanumeric | Wokha District | Nagaland | ja |  |
| NL 06 | prefix | alphanumeric | Zünheboto District | Nagaland | ja |  |
| NL 07 | prefix | alphanumeric | Chümoukedima District Dimapur District Niuland District | Nagaland | ja |  |
| NL 08 | prefix | alphanumeric | Phek District | Nagaland | ja |  |
| OD 01 | prefix | alphanumeric | Balasore | Odisha | ja |  |
| OD 02 | prefix | alphanumeric | Bhubaneswar | Odisha | ja |  |
| OD 03 | prefix | alphanumeric | Bolangir | Odisha | ja |  |
| OD 04 | prefix | alphanumeric | Chandikhol | Odisha | ja |  |
| OD 05 | prefix | alphanumeric | Cuttack | Odisha | ja |  |
| OD 06 | prefix | alphanumeric | Dhenkanal | Odisha | ja |  |
| OD 07 | prefix | alphanumeric | Chatrapur | Odisha | ja |  |
| OD 08 | prefix | alphanumeric | Bhawanipatna | Odisha | ja |  |
| OD 09 | prefix | alphanumeric | Keonjhar | Odisha | ja |  |
| OD 10 | prefix | alphanumeric | Koraput | Odisha | ja |  |
| OD 11 | prefix | alphanumeric | Baripada | Odisha | ja |  |
| OD 12 | prefix | alphanumeric | Phulbani | Odisha | ja |  |
| OD 13 | prefix | alphanumeric | Puri | Odisha | ja |  |
| OD 14 | prefix | alphanumeric | Rourkela | Odisha | ja |  |
| OD 15 | prefix | alphanumeric | Sambalpur | Odisha | ja |  |
| OD 16 | prefix | alphanumeric | Sundargarh | Odisha | ja |  |
| OD 17 | prefix | alphanumeric | Bargarh | Odisha | ja |  |
| OD 18 | prefix | alphanumeric | Rayagada | Odisha | ja |  |
| OD 19 | prefix | alphanumeric | Angul | Odisha | ja |  |
| OD 20 | prefix | alphanumeric | Paralakhemundi | Odisha | ja |  |
| OD 21 | prefix | alphanumeric | Jagatsinghpur | Odisha | ja |  |
| OD 22 | prefix | alphanumeric | Bhadrak | Odisha | ja |  |
| OD 23 | prefix | alphanumeric | Jharsuguda | Odisha | ja |  |
| OD 24 | prefix | alphanumeric | Nabarangpur | Odisha | ja |  |
| OD 25 | prefix | alphanumeric | Nayagarh | Odisha | ja |  |
| OD 26 | prefix | alphanumeric | Nuapada | Odisha | ja |  |
| OD 27 | prefix | alphanumeric | Boudh | Odisha | ja |  |
| OD 28 | prefix | alphanumeric | Debagarh | Odisha | ja |  |
| OD 29 | prefix | alphanumeric | Kendrapara | Odisha | ja |  |
| OD 30 | prefix | alphanumeric | Malkangiri | Odisha | ja |  |
| OD 31 | prefix | alphanumeric | Subarnapur | Odisha | ja |  |
| OD 32 | prefix | alphanumeric | Bhanjanagar | Odisha | ja |  |
| OD 33 | prefix | alphanumeric | Bhubaneswar-II | Odisha | ja |  |
| OD 34 | prefix | alphanumeric | Jajpur | Odisha | ja |  |
| OD 35 | prefix | alphanumeric | Talcher | Odisha | ja |  |
| OR 01 | prefix | alphanumeric | Balasore | Odisha | nein | Historisch bis 31. August 2012; die Amtsnummer blieb beim Wechsel von OR zu OD gleich. |
| OR 02 | prefix | alphanumeric | Bhubaneswar | Odisha | nein | Historisch bis 31. August 2012; die Amtsnummer blieb beim Wechsel von OR zu OD gleich. |
| OR 03 | prefix | alphanumeric | Bolangir | Odisha | nein | Historisch bis 31. August 2012; die Amtsnummer blieb beim Wechsel von OR zu OD gleich. |
| OR 04 | prefix | alphanumeric | Chandikhol | Odisha | nein | Historisch bis 31. August 2012; die Amtsnummer blieb beim Wechsel von OR zu OD gleich. |
| OR 05 | prefix | alphanumeric | Cuttack | Odisha | nein | Historisch bis 31. August 2012; die Amtsnummer blieb beim Wechsel von OR zu OD gleich. |
| OR 06 | prefix | alphanumeric | Dhenkanal | Odisha | nein | Historisch bis 31. August 2012; die Amtsnummer blieb beim Wechsel von OR zu OD gleich. |
| OR 07 | prefix | alphanumeric | Chatrapur | Odisha | nein | Historisch bis 31. August 2012; die Amtsnummer blieb beim Wechsel von OR zu OD gleich. |
| OR 08 | prefix | alphanumeric | Bhawanipatna | Odisha | nein | Historisch bis 31. August 2012; die Amtsnummer blieb beim Wechsel von OR zu OD gleich. |
| OR 09 | prefix | alphanumeric | Keonjhar | Odisha | nein | Historisch bis 31. August 2012; die Amtsnummer blieb beim Wechsel von OR zu OD gleich. |
| OR 10 | prefix | alphanumeric | Koraput | Odisha | nein | Historisch bis 31. August 2012; die Amtsnummer blieb beim Wechsel von OR zu OD gleich. |
| OR 11 | prefix | alphanumeric | Baripada | Odisha | nein | Historisch bis 31. August 2012; die Amtsnummer blieb beim Wechsel von OR zu OD gleich. |
| OR 12 | prefix | alphanumeric | Phulbani | Odisha | nein | Historisch bis 31. August 2012; die Amtsnummer blieb beim Wechsel von OR zu OD gleich. |
| OR 13 | prefix | alphanumeric | Puri | Odisha | nein | Historisch bis 31. August 2012; die Amtsnummer blieb beim Wechsel von OR zu OD gleich. |
| OR 14 | prefix | alphanumeric | Rourkela | Odisha | nein | Historisch bis 31. August 2012; die Amtsnummer blieb beim Wechsel von OR zu OD gleich. |
| OR 15 | prefix | alphanumeric | Sambalpur | Odisha | nein | Historisch bis 31. August 2012; die Amtsnummer blieb beim Wechsel von OR zu OD gleich. |
| OR 16 | prefix | alphanumeric | Sundargarh | Odisha | nein | Historisch bis 31. August 2012; die Amtsnummer blieb beim Wechsel von OR zu OD gleich. |
| OR 17 | prefix | alphanumeric | Bargarh | Odisha | nein | Historisch bis 31. August 2012; die Amtsnummer blieb beim Wechsel von OR zu OD gleich. |
| OR 18 | prefix | alphanumeric | Rayagada | Odisha | nein | Historisch bis 31. August 2012; die Amtsnummer blieb beim Wechsel von OR zu OD gleich. |
| OR 19 | prefix | alphanumeric | Angul | Odisha | nein | Historisch bis 31. August 2012; die Amtsnummer blieb beim Wechsel von OR zu OD gleich. |
| OR 20 | prefix | alphanumeric | Paralakhemundi | Odisha | nein | Historisch bis 31. August 2012; die Amtsnummer blieb beim Wechsel von OR zu OD gleich. |
| OR 21 | prefix | alphanumeric | Jagatsinghpur | Odisha | nein | Historisch bis 31. August 2012; die Amtsnummer blieb beim Wechsel von OR zu OD gleich. |
| OR 22 | prefix | alphanumeric | Bhadrak | Odisha | nein | Historisch bis 31. August 2012; die Amtsnummer blieb beim Wechsel von OR zu OD gleich. |
| OR 23 | prefix | alphanumeric | Jharsuguda | Odisha | nein | Historisch bis 31. August 2012; die Amtsnummer blieb beim Wechsel von OR zu OD gleich. |
| OR 24 | prefix | alphanumeric | Nabarangpur | Odisha | nein | Historisch bis 31. August 2012; die Amtsnummer blieb beim Wechsel von OR zu OD gleich. |
| OR 25 | prefix | alphanumeric | Nayagarh | Odisha | nein | Historisch bis 31. August 2012; die Amtsnummer blieb beim Wechsel von OR zu OD gleich. |
| OR 26 | prefix | alphanumeric | Nuapada | Odisha | nein | Historisch bis 31. August 2012; die Amtsnummer blieb beim Wechsel von OR zu OD gleich. |
| OR 27 | prefix | alphanumeric | Boudh | Odisha | nein | Historisch bis 31. August 2012; die Amtsnummer blieb beim Wechsel von OR zu OD gleich. |
| OR 28 | prefix | alphanumeric | Debagarh | Odisha | nein | Historisch bis 31. August 2012; die Amtsnummer blieb beim Wechsel von OR zu OD gleich. |
| OR 29 | prefix | alphanumeric | Kendrapara | Odisha | nein | Historisch bis 31. August 2012; die Amtsnummer blieb beim Wechsel von OR zu OD gleich. |
| OR 30 | prefix | alphanumeric | Malkangiri | Odisha | nein | Historisch bis 31. August 2012; die Amtsnummer blieb beim Wechsel von OR zu OD gleich. |
| OR 31 | prefix | alphanumeric | Subarnapur | Odisha | nein | Historisch bis 31. August 2012; die Amtsnummer blieb beim Wechsel von OR zu OD gleich. |
| OR 32 | prefix | alphanumeric | Bhanjanagar | Odisha | nein | Historisch bis 31. August 2012; die Amtsnummer blieb beim Wechsel von OR zu OD gleich. |
| OR 33 | prefix | alphanumeric | Bhubaneswar-II | Odisha | nein | Historisch bis 31. August 2012; die Amtsnummer blieb beim Wechsel von OR zu OD gleich. |
| OR 34 | prefix | alphanumeric | Jajpur | Odisha | nein | Historisch bis 31. August 2012; die Amtsnummer blieb beim Wechsel von OR zu OD gleich. |
| OR 35 | prefix | alphanumeric | Talcher | Odisha | nein | Historisch bis 31. August 2012; die Amtsnummer blieb beim Wechsel von OR zu OD gleich. |
| PB 02 | prefix | alphanumeric | Amritsar (1) | Punjab | ja |  |
| PB 03 | prefix | alphanumeric | Bathinda | Punjab | ja |  |
| PB 04 | prefix | alphanumeric | Faridkot | Punjab | ja |  |
| PB 05 | prefix | alphanumeric | Ferozpur | Punjab | ja |  |
| PB 06 | prefix | alphanumeric | Gurdaspur | Punjab | ja |  |
| PB 07 | prefix | alphanumeric | Hoshiarpur | Punjab | ja |  |
| PB 08 | prefix | alphanumeric | Jalandhar (1) | Punjab | ja |  |
| PB 09 | prefix | alphanumeric | Kapurthala | Punjab | ja |  |
| PB 10 | prefix | alphanumeric | Ludhiana (West) | Punjab | ja |  |
| PB 11 | prefix | alphanumeric | Patiala | Punjab | ja |  |
| PB 12 | prefix | alphanumeric | Rupnagar | Punjab | ja |  |
| PB 13 | prefix | alphanumeric | Sangrur | Punjab | ja |  |
| PB 14 | prefix | alphanumeric | Ajnala | Punjab | ja |  |
| PB 15 | prefix | alphanumeric | Abohar | Punjab | ja |  |
| PB 16 | prefix | alphanumeric | Anandpur Sahib | Punjab | ja |  |
| PB 17 | prefix | alphanumeric | Baba Bakala | Punjab | ja |  |
| PB 18 | prefix | alphanumeric | Batala | Punjab | ja |  |
| PB 19 | prefix | alphanumeric | Barnala | Punjab | ja |  |
| PB 20 | prefix | alphanumeric | Balachaur | Punjab | ja |  |
| PB 21 | prefix | alphanumeric | Dasuya | Punjab | ja |  |
| PB 22 | prefix | alphanumeric | Fazilka | Punjab | ja |  |
| PB 23 | prefix | alphanumeric | Fatehgarh Sahib | Punjab | ja |  |
| PB 24 | prefix | alphanumeric | Garhshankar | Punjab | ja |  |
| PB 25 | prefix | alphanumeric | Jagraon | Punjab | ja |  |
| PB 26 | prefix | alphanumeric | Khanna | Punjab | ja |  |
| PB 27 | prefix | alphanumeric | Kharar | Punjab | ja |  |
| PB 28 | prefix | alphanumeric | Malerkotla | Punjab | ja |  |
| PB 29 | prefix | alphanumeric | Moga | Punjab | ja |  |
| PB 30 | prefix | alphanumeric | Muktsar | Punjab | ja |  |
| PB 31 | prefix | alphanumeric | Mansa | Punjab | ja |  |
| PB 32 | prefix | alphanumeric | Nawanshahar | Punjab | ja |  |
| PB 33 | prefix | alphanumeric | Nakodar | Punjab | ja |  |
| PB 34 | prefix | alphanumeric | Nabha | Punjab | ja |  |
| PB 35 | prefix | alphanumeric | Pathankot | Punjab | ja |  |
| PB 36 | prefix | alphanumeric | Phagwara | Punjab | ja |  |
| PB 37 | prefix | alphanumeric | Phillaur | Punjab | ja |  |
| PB 38 | prefix | alphanumeric | Patti | Punjab | ja |  |
| PB 39 | prefix | alphanumeric | Rajpura | Punjab | ja |  |
| PB 40 | prefix | alphanumeric | Rampura Phul | Punjab | ja |  |
| PB 41 | prefix | alphanumeric | Sultanpur Lodhi | Punjab | ja |  |
| PB 42 | prefix | alphanumeric | Samana | Punjab | ja |  |
| PB 43 | prefix | alphanumeric | Samrala | Punjab | ja |  |
| PB 44 | prefix | alphanumeric | Sunam | Punjab | ja |  |
| PB 45 | prefix | alphanumeric | Talwandi Sabo | Punjab | ja |  |
| PB 46 | prefix | alphanumeric | Tarn Taran | Punjab | ja |  |
| PB 47 | prefix | alphanumeric | Zira | Punjab | ja |  |
| PB 48 | prefix | alphanumeric | Amloh | Punjab | ja |  |
| PB 49 | prefix | alphanumeric | Khamanon | Punjab | ja |  |
| PB 50 | prefix | alphanumeric | Budhlada | Punjab | ja |  |
| PB 51 | prefix | alphanumeric | Sardulgarh | Punjab | ja |  |
| PB 52 | prefix | alphanumeric | Bassi Pathana | Punjab | ja |  |
| PB 53 | prefix | alphanumeric | Malout | Punjab | ja |  |
| PB 54 | prefix | alphanumeric | Mukerian | Punjab | ja |  |
| PB 55 | prefix | alphanumeric | Payal | Punjab | ja |  |
| PB 56 | prefix | alphanumeric | Raikot | Punjab | ja |  |
| PB 57 | prefix | alphanumeric | Bhulath | Punjab | ja |  |
| PB 58 | prefix | alphanumeric | Dera Baba Nanak | Punjab | ja |  |
| PB 59 | prefix | alphanumeric | Dhuri | Punjab | ja |  |
| PB 60 | prefix | alphanumeric | Gidderbaha | Punjab | ja |  |
| PB 61 | prefix | alphanumeric | Jalalabad | Punjab | ja |  |
| PB 62 | prefix | alphanumeric | Jaitu | Punjab | ja |  |
| PB 63 | prefix | alphanumeric | Khadoor Sahib | Punjab | ja |  |
| PB 64 | prefix | alphanumeric | Moonak | Punjab | ja |  |
| PB 65 | prefix | alphanumeric | Mohali | Punjab | ja |  |
| PB 66 | prefix | alphanumeric | Nihal Singh Wala | Punjab | ja |  |
| PB 67 | prefix | alphanumeric | Shahkot | Punjab | ja |  |
| PB 68 | prefix | alphanumeric | Dhar Kalan | Punjab | ja |  |
| PB 69 | prefix | alphanumeric | Bagha Purana | Punjab | ja |  |
| PB 70 | prefix | alphanumeric | Dera Bassi | Punjab | ja |  |
| PB 71 | prefix | alphanumeric | Chamkaur Sahib | Punjab | ja |  |
| PB 72 | prefix | alphanumeric | Pattran | Punjab | ja |  |
| PB 73 | prefix | alphanumeric | Tappa Mandi | Punjab | ja |  |
| PB 74 | prefix | alphanumeric | Nangal | Punjab | ja |  |
| PB 75 | prefix | alphanumeric | Lehragaga | Punjab | ja |  |
| PB 76 | prefix | alphanumeric | Dharamkot | Punjab | ja |  |
| PB 77 | prefix | alphanumeric | Guru Har Sahai | Punjab | ja |  |
| PB 78 | prefix | alphanumeric | Banga | Punjab | ja |  |
| PB 79 | prefix | alphanumeric | Kotkapura | Punjab | ja |  |
| PB 80 | prefix | alphanumeric | Maur | Punjab | ja |  |
| PB 81 | prefix | alphanumeric | Majitha | Punjab | ja |  |
| PB 82 | prefix | alphanumeric | Ahmedgarh | Punjab | ja |  |
| PB 83 | prefix | alphanumeric | Dudhan Sadhan | Punjab | ja |  |
| PB 84 | prefix | alphanumeric | Bhawanigarh | Punjab | ja |  |
| PB 85 | prefix | alphanumeric | Kalanaur | Punjab | ja |  |
| PB 86 | prefix | alphanumeric | Dirba | Punjab | ja |  |
| PB 87 | prefix | alphanumeric | Morinda | Punjab | ja |  |
| PB 88 | prefix | alphanumeric | Bhikhiwind | Punjab | ja |  |
| PB 89 | prefix | alphanumeric | Amritsar (2) | Punjab | ja |  |
| PB 90 | prefix | alphanumeric | Jalandhar (2) | Punjab | ja |  |
| PB 91 | prefix | alphanumeric | Ludhiana (East) | Punjab | ja |  |
| PB 92 | prefix | alphanumeric | Amargarh | Punjab | ja |  |
| PB 93 | prefix | alphanumeric | Lopoke | Punjab | ja |  |
| PB 99 | prefix | alphanumeric | Dinanagar | Punjab | ja |  |
| PY 01 | prefix | alphanumeric | Puducherry | Puducherry | ja |  |
| PY 02 | prefix | alphanumeric | Karaikal | Puducherry | ja |  |
| PY 03 | prefix | alphanumeric | Mahe | Puducherry | ja |  |
| PY 04 | prefix | alphanumeric | Yanam | Puducherry | ja |  |
| PY 05 | prefix | alphanumeric | Oulgaret | Puducherry | ja |  |
| RJ 01 | prefix | alphanumeric | Ajmer | Rajasthan | ja |  |
| RJ 02 | prefix | alphanumeric | Alwar | Rajasthan | ja |  |
| RJ 03 | prefix | alphanumeric | Banswara | Rajasthan | ja |  |
| RJ 04 | prefix | alphanumeric | Barmer | Rajasthan | ja |  |
| RJ 05 | prefix | alphanumeric | Bharatpur | Rajasthan | ja |  |
| RJ 06 | prefix | alphanumeric | Bhilwara | Rajasthan | ja |  |
| RJ 07 | prefix | alphanumeric | Bikaner | Rajasthan | ja |  |
| RJ 08 | prefix | alphanumeric | Bundi | Rajasthan | ja |  |
| RJ 09 | prefix | alphanumeric | Chittorgarh | Rajasthan | ja |  |
| RJ 10 | prefix | alphanumeric | Churu | Rajasthan | ja |  |
| RJ 11 | prefix | alphanumeric | Dholpur | Rajasthan | ja |  |
| RJ 12 | prefix | alphanumeric | Dungarpur | Rajasthan | ja |  |
| RJ 13 | prefix | alphanumeric | Sri Ganganagar | Rajasthan | ja |  |
| RJ 14 | prefix | alphanumeric | Jaipur (South) | Rajasthan | ja |  |
| RJ 15 | prefix | alphanumeric | Jaisalmer | Rajasthan | ja |  |
| RJ 16 | prefix | alphanumeric | Jalore | Rajasthan | ja |  |
| RJ 17 | prefix | alphanumeric | Jhalawar | Rajasthan | ja |  |
| RJ 18 | prefix | alphanumeric | Jhunjhunu | Rajasthan | ja |  |
| RJ 19 | prefix | alphanumeric | Jodhpur | Rajasthan | ja |  |
| RJ 20 | prefix | alphanumeric | Kota | Rajasthan | ja |  |
| RJ 21 | prefix | alphanumeric | Nagaur | Rajasthan | ja |  |
| RJ 22 | prefix | alphanumeric | Pali | Rajasthan | ja |  |
| RJ 23 | prefix | alphanumeric | Sikar | Rajasthan | ja |  |
| RJ 24 | prefix | alphanumeric | Sirohi | Rajasthan | ja |  |
| RJ 25 | prefix | alphanumeric | Sawai Madhopur | Rajasthan | ja |  |
| RJ 26 | prefix | alphanumeric | Tonk | Rajasthan | ja |  |
| RJ 27 | prefix | alphanumeric | Udaipur | Rajasthan | ja |  |
| RJ 28 | prefix | alphanumeric | Baran | Rajasthan | ja |  |
| RJ 29 | prefix | alphanumeric | Dausa | Rajasthan | ja |  |
| RJ 30 | prefix | alphanumeric | Rajsamand | Rajasthan | ja |  |
| RJ 31 | prefix | alphanumeric | Hanumangarh | Rajasthan | ja |  |
| RJ 32 | prefix | alphanumeric | Kotputli | Rajasthan | ja |  |
| RJ 33 | prefix | alphanumeric | Ramganj Mandi | Rajasthan | ja |  |
| RJ 34 | prefix | alphanumeric | Karauli | Rajasthan | ja |  |
| RJ 35 | prefix | alphanumeric | Pratapgarh | Rajasthan | ja |  |
| RJ 36 | prefix | alphanumeric | Beawar | Rajasthan | ja |  |
| RJ 37 | prefix | alphanumeric | Didwana | Rajasthan | ja |  |
| RJ 38 | prefix | alphanumeric | Abu Road | Rajasthan | ja |  |
| RJ 39 | prefix | alphanumeric | Balotra | Rajasthan | ja |  |
| RJ 40 | prefix | alphanumeric | Bhiwadi | Rajasthan | ja |  |
| RJ 41 | prefix | alphanumeric | Chomu | Rajasthan | ja |  |
| RJ 42 | prefix | alphanumeric | Kishangarh | Rajasthan | ja |  |
| RJ 43 | prefix | alphanumeric | Phalodi | Rajasthan | ja |  |
| RJ 44 | prefix | alphanumeric | Sujangarh | Rajasthan | ja |  |
| RJ 45 | prefix | alphanumeric | Jaipur (North) | Rajasthan | ja |  |
| RJ 46 | prefix | alphanumeric | Bhinmal | Rajasthan | ja |  |
| RJ 47 | prefix | alphanumeric | Dudu | Rajasthan | ja |  |
| RJ 48 | prefix | alphanumeric | Kekri | Rajasthan | ja |  |
| RJ 49 | prefix | alphanumeric | Nohar | Rajasthan | ja |  |
| RJ 50 | prefix | alphanumeric | Nokha | Rajasthan | ja |  |
| RJ 51 | prefix | alphanumeric | Shahpura | Rajasthan | ja |  |
| RJ 52 | prefix | alphanumeric | Shahpura | Rajasthan | ja |  |
| RJ 53 | prefix | alphanumeric | Khetri | Rajasthan | ja |  |
| RJ 54 | prefix | alphanumeric | Piparcity | Rajasthan | ja |  |
| RJ 55 | prefix | alphanumeric | Pokhran | Rajasthan | ja |  |
| RJ 56 | prefix | alphanumeric | Sadulshahar | Rajasthan | ja |  |
| RJ 57 | prefix | alphanumeric | Sumerpur | Rajasthan | ja |  |
| RJ 58 | prefix | alphanumeric | Salumbar | Rajasthan | ja |  |
| RJ 59 | prefix | alphanumeric | Shahpura | Rajasthan | ja |  |
| RJ 60 | prefix | alphanumeric | Jaipur(Additional) | Rajasthan | ja |  |
| SK 01 | prefix | alphanumeric | Gangtok | Sikkim | ja |  |
| SK 02 | prefix | alphanumeric | Gyalshing | Sikkim | ja |  |
| SK 03 | prefix | alphanumeric | Mangan | Sikkim | ja |  |
| SK 04 | prefix | alphanumeric | Jorethang | Sikkim | ja |  |
| SK 05 | prefix | alphanumeric | Namchi | Sikkim | ja |  |
| SK 06 | prefix | alphanumeric | Soreng | Sikkim | ja |  |
| SK 07 | prefix | alphanumeric | Pakyong | Sikkim | ja |  |
| SK 08 | prefix | alphanumeric | Singtam | Sikkim | ja |  |
| TG 01 | prefix | alphanumeric | Adilabad | Telangana | ja |  |
| TG 02 | prefix | alphanumeric | Karimnagar | Telangana | ja |  |
| TG 03 | prefix | alphanumeric | Warangal | Telangana | ja |  |
| TG 04 | prefix | alphanumeric | Khammam | Telangana | ja |  |
| TG 05 | prefix | alphanumeric | Nalgonda | Telangana | ja |  |
| TG 06 | prefix | alphanumeric | Mahbubnagar | Telangana | ja |  |
| TG 07 | prefix | alphanumeric | Attapur (Hyderabad)* | Telangana | ja |  |
| TG 08 | prefix | alphanumeric | Medchal (Hyderabad)* | Telangana | ja |  |
| TG 09 | prefix | alphanumeric | TG-09-P of Hyderabad Central RTO is specifically used for Telangana Police ve | Telangana | ja |  |
| TG 10 | prefix | alphanumeric | Secunderabad (Hyderabad) | Telangana | ja |  |
| TG 11 | prefix | alphanumeric | Malakpet (Hyderabad) | Telangana | ja |  |
| TG 12 | prefix | alphanumeric | Kishanbagh (Hyderabad) | Telangana | ja |  |
| TG 13 | prefix | alphanumeric | Tolichowki (Hyderabad) | Telangana | ja |  |
| TG 15 | prefix | alphanumeric | Sangareddy | Telangana | ja |  |
| TG 16 | prefix | alphanumeric | Nizamabad | Telangana | ja |  |
| TG 17 | prefix | alphanumeric | Kamareddy | Telangana | ja |  |
| TG 18 | prefix | alphanumeric | Nirmal | Telangana | ja |  |
| TG 19 | prefix | alphanumeric | Mancherial | Telangana | ja |  |
| TG 20 | prefix | alphanumeric | Asifabad | Telangana | ja |  |
| TG 21 | prefix | alphanumeric | Jagtial | Telangana | ja |  |
| TG 22 | prefix | alphanumeric | Peddapalli | Telangana | ja |  |
| TG 23 | prefix | alphanumeric | Sircilla | Telangana | ja |  |
| TG 24 | prefix | alphanumeric | Warangal | Telangana | ja |  |
| TG 25 | prefix | alphanumeric | Bhupalpalle | Telangana | ja |  |
| TG 26 | prefix | alphanumeric | Mahabubabad | Telangana | ja |  |
| TG 27 | prefix | alphanumeric | Jangaon | Telangana | ja |  |
| TG 28 | prefix | alphanumeric | Kothagudem | Telangana | ja |  |
| TG 29 | prefix | alphanumeric | Suryapet | Telangana | ja |  |
| TG 30 | prefix | alphanumeric | Bhuvanagiri | Telangana | ja |  |
| TG 31 | prefix | alphanumeric | Nagarkurnool | Telangana | ja |  |
| TG 32 | prefix | alphanumeric | Wanaparthy | Telangana | ja |  |
| TG 33 | prefix | alphanumeric | Gadwal | Telangana | ja |  |
| TG 34 | prefix | alphanumeric | Vikarabad | Telangana | ja |  |
| TG 35 | prefix | alphanumeric | Medak | Telangana | ja |  |
| TG 36 | prefix | alphanumeric | Siddipet | Telangana | ja |  |
| TG 37 | prefix | alphanumeric | Mulugu | Telangana | ja |  |
| TG 38 | prefix | alphanumeric | Narayanpet | Telangana | ja |  |
| TN 01 | prefix | alphanumeric | Chennai (Central): Ayanavaram | Tamil Nadu | ja |  |
| TN 02 | prefix | alphanumeric | Chennai (North West): Anna Nagar | Tamil Nadu | ja |  |
| TN 03 | prefix | alphanumeric | Chennai (North East): Tondiarpet | Tamil Nadu | ja |  |
| TN 04 | prefix | alphanumeric | Chennai (East): Royapuram | Tamil Nadu | ja |  |
| TN 05 | prefix | alphanumeric | Chennai (North): Kolathur | Tamil Nadu | ja |  |
| TN 06 | prefix | alphanumeric | Chennai (South East): Mandavelli | Tamil Nadu | ja |  |
| TN 07 | prefix | alphanumeric | Chennai (South): Adyar | Tamil Nadu | ja |  |
| TN 09 | prefix | alphanumeric | Chennai (West): K. K. Nagar | Tamil Nadu | ja |  |
| TN 10 | prefix | alphanumeric | Chennai (South West): Virugambakkam | Tamil Nadu | ja |  |
| TN 11 | prefix | alphanumeric | Tambaram | Tamil Nadu | ja |  |
| TN 12 | prefix | alphanumeric | Poonamallee | Tamil Nadu | ja |  |
| TN 13 | prefix | alphanumeric | Ambattur | Tamil Nadu | ja |  |
| TN 14 | prefix | alphanumeric | Sholinganallur | Tamil Nadu | ja |  |
| TN 15 | prefix | alphanumeric | Ulundurpet | Tamil Nadu | ja |  |
| TN 15M | prefix | alphanumeric | Kallakurichi | Tamil Nadu | ja |  |
| TN 16 | prefix | alphanumeric | Tindivanam | Tamil Nadu | ja |  |
| TN 16Z | prefix | alphanumeric | Gingee | Tamil Nadu | ja |  |
| TN 18 | prefix | alphanumeric | Red Hills | Tamil Nadu | ja |  |
| TN 18Y | prefix | alphanumeric | Gummidipoondi | Tamil Nadu | ja |  |
| TN 19 | prefix | alphanumeric | Chengalpattu | Tamil Nadu | ja |  |
| TN 19Y | prefix | alphanumeric | Thirukazhugundram | Tamil Nadu | ja |  |
| TN 19Z | prefix | alphanumeric | Madurantakam | Tamil Nadu | ja |  |
| TN 20 | prefix | alphanumeric | Tiruvallur | Tamil Nadu | ja |  |
| TN 20X | prefix | alphanumeric | Thiruthani | Tamil Nadu | ja |  |
| TN 21 | prefix | alphanumeric | Kanchipuram | Tamil Nadu | ja |  |
| TN 22 | prefix | alphanumeric | Meenambakkam | Tamil Nadu | ja |  |
| TN 23 | prefix | alphanumeric | Vellore | Tamil Nadu | ja |  |
| TN 23T | prefix | alphanumeric | Gudiyatham | Tamil Nadu | ja |  |
| TN 24 | prefix | alphanumeric | Krishnagiri | Tamil Nadu | ja |  |
| TN 25 | prefix | alphanumeric | Thiruvannamalai | Tamil Nadu | ja |  |
| TN 27 | prefix | alphanumeric | Salem | Tamil Nadu | nein | Nicht mehr in Gebrauch. |
| TN 28 | prefix | alphanumeric | Namakkal (North) | Tamil Nadu | ja |  |
| TN 28Z | prefix | alphanumeric | Rasipuram | Tamil Nadu | ja |  |
| TN 29 | prefix | alphanumeric | Dharmapuri | Tamil Nadu | ja |  |
| TN 29W | prefix | alphanumeric | Palacode | Tamil Nadu | ja |  |
| TN 29Z | prefix | alphanumeric | Harur | Tamil Nadu | ja |  |
| TN 30 | prefix | alphanumeric | Salem (West) | Tamil Nadu | ja |  |
| TN 30W | prefix | alphanumeric | Omalur | Tamil Nadu | ja |  |
| TN 31 | prefix | alphanumeric | Cuddalore | Tamil Nadu | ja |  |
| TN 31Y | prefix | alphanumeric | Neyveli | Tamil Nadu | ja |  |
| TN 31Z | prefix | alphanumeric | Panruti | Tamil Nadu | ja |  |
| TN 32 | prefix | alphanumeric | Villupuram | Tamil Nadu | ja |  |
| TN 33 | prefix | alphanumeric | Erode (East) | Tamil Nadu | ja |  |
| TN 34 | prefix | alphanumeric | Tiruchengode | Tamil Nadu | ja |  |
| TN 34M | prefix | alphanumeric | Kumarapalayam | Tamil Nadu | ja |  |
| TN 36 | prefix | alphanumeric | Gobichettipalayam | Tamil Nadu | ja |  |
| TN 36W | prefix | alphanumeric | Bhavani | Tamil Nadu | ja |  |
| TN 36Z | prefix | alphanumeric | Sathyamangalam | Tamil Nadu | ja |  |
| TN 37 | prefix | alphanumeric | Coimbatore (South) | Tamil Nadu | ja |  |
| TN 37Z | prefix | alphanumeric | Sulur | Tamil Nadu | ja |  |
| TN 38 | prefix | alphanumeric | Coimbatore (North) | Tamil Nadu | ja |  |
| TN 39 | prefix | alphanumeric | Tirupur (North) | Tamil Nadu | ja |  |
| TN 39Z | prefix | alphanumeric | Avinashi | Tamil Nadu | ja |  |
| TN 40 | prefix | alphanumeric | Mettupalayam | Tamil Nadu | ja |  |
| TN 41 | prefix | alphanumeric | Pollachi | Tamil Nadu | ja |  |
| TN 41W | prefix | alphanumeric | Valparai | Tamil Nadu | ja |  |
| TN 42 | prefix | alphanumeric | Tirupur (South) | Tamil Nadu | ja |  |
| TN 42Y | prefix | alphanumeric | Kangayam | Tamil Nadu | ja |  |
| TN 43 | prefix | alphanumeric | Ooty | Tamil Nadu | ja |  |
| TN 43Z | prefix | alphanumeric | Gudalur | Tamil Nadu | ja |  |
| TN 45 | prefix | alphanumeric | Tiruchirapalli (West) | Tamil Nadu | ja |  |
| TN 45Z | prefix | alphanumeric | Manapparai | Tamil Nadu | ja |  |
| TN 46 | prefix | alphanumeric | Perambalur | Tamil Nadu | ja |  |
| TN 47 | prefix | alphanumeric | Karur | Tamil Nadu | ja |  |
| TN 47X | prefix | alphanumeric | Manmangalam | Tamil Nadu | ja |  |
| TN 47Y | prefix | alphanumeric | Aravakurichi | Tamil Nadu | ja |  |
| TN 47Z | prefix | alphanumeric | Kulithalai | Tamil Nadu | ja |  |
| TN 48 | prefix | alphanumeric | Srirangam | Tamil Nadu | ja |  |
| TN 48X | prefix | alphanumeric | Lalgudi | Tamil Nadu | ja |  |
| TN 48Y | prefix | alphanumeric | Musiri | Tamil Nadu | ja |  |
| TN 48Z | prefix | alphanumeric | Thuraiyur | Tamil Nadu | ja |  |
| TN 49 | prefix | alphanumeric | Thanjavur | Tamil Nadu | ja |  |
| TN 49Y | prefix | alphanumeric | Pattukottai | Tamil Nadu | ja |  |
| TN 50 | prefix | alphanumeric | Tiruvarur | Tamil Nadu | ja |  |
| TN 50Y | prefix | alphanumeric | Thiruthuraipoondi | Tamil Nadu | ja |  |
| TN 50Z | prefix | alphanumeric | Mannargudi | Tamil Nadu | ja |  |
| TN 51 | prefix | alphanumeric | Nagapattinam | Tamil Nadu | ja |  |
| TN 52 | prefix | alphanumeric | Sankagiri | Tamil Nadu | ja |  |
| TN 54 | prefix | alphanumeric | Salem (East) | Tamil Nadu | ja |  |
| TN 55 | prefix | alphanumeric | Pudukottai | Tamil Nadu | ja |  |
| TN 55BQ | prefix | alphanumeric | Alangudi | Tamil Nadu | ja |  |
| TN 55Y | prefix | alphanumeric | Iluppur | Tamil Nadu | ja |  |
| TN 55Z | prefix | alphanumeric | Aranthangi | Tamil Nadu | ja |  |
| TN 56 | prefix | alphanumeric | Perundurai | Tamil Nadu | ja |  |
| TN 57 | prefix | alphanumeric | Dindigul | Tamil Nadu | ja |  |
| TN 57V | prefix | alphanumeric | Vedasandur | Tamil Nadu | ja |  |
| TN 57W | prefix | alphanumeric | Batlagundu | Tamil Nadu | ja |  |
| TN 58 | prefix | alphanumeric | Madurai (South) | Tamil Nadu | ja |  |
| TN 58Y | prefix | alphanumeric | Usilampatti | Tamil Nadu | ja |  |
| TN 58Z | prefix | alphanumeric | Thirumangalam | Tamil Nadu | ja |  |
| TN 59 | prefix | alphanumeric | Madurai (North) | Tamil Nadu | ja |  |
| TN 59V | prefix | alphanumeric | Vadipatti | Tamil Nadu | ja |  |
| TN 59Z | prefix | alphanumeric | Melur | Tamil Nadu | ja |  |
| TN 60 | prefix | alphanumeric | Theni | Tamil Nadu | ja |  |
| TN 60Z | prefix | alphanumeric | Uthamapalayam | Tamil Nadu | ja |  |
| TN 61 | prefix | alphanumeric | Ariyalur | Tamil Nadu | ja |  |
| TN 63 | prefix | alphanumeric | Sivaganga | Tamil Nadu | ja |  |
| TN 63Z | prefix | alphanumeric | Karaikudi | Tamil Nadu | ja |  |
| TN 64 | prefix | alphanumeric | Madurai (Central) | Tamil Nadu | ja |  |
| TN 65 | prefix | alphanumeric | Ramanathapuram | Tamil Nadu | ja |  |
| TN 65Z | prefix | alphanumeric | Paramakudi | Tamil Nadu | ja |  |
| TN 66 | prefix | alphanumeric | Coimbatore (Central) | Tamil Nadu | ja |  |
| TN 67 | prefix | alphanumeric | Virudhunagar | Tamil Nadu | ja |  |
| TN 67W | prefix | alphanumeric | Aruppukottai | Tamil Nadu | ja |  |
| TN 68 | prefix | alphanumeric | Kumbakonam | Tamil Nadu | ja |  |
| TN 69 | prefix | alphanumeric | Thoothukudi | Tamil Nadu | ja |  |
| TN 70 | prefix | alphanumeric | Hosur | Tamil Nadu | ja |  |
| TN 72 | prefix | alphanumeric | Tirunelveli | Tamil Nadu | ja |  |
| TN 72V | prefix | alphanumeric | Valliyur | Tamil Nadu | ja |  |
| TN 73 | prefix | alphanumeric | Ranipet | Tamil Nadu | ja |  |
| TN 73Z | prefix | alphanumeric | Arakkonam | Tamil Nadu | ja |  |
| TN 74 | prefix | alphanumeric | Nagercoil | Tamil Nadu | ja |  |
| TN 75 | prefix | alphanumeric | Marthandam | Tamil Nadu | ja |  |
| TN 76 | prefix | alphanumeric | Tenkasi | Tamil Nadu | ja |  |
| TN 76Y | prefix | alphanumeric | Ambasamudram | Tamil Nadu | ja |  |
| TN 77 | prefix | alphanumeric | Attur | Tamil Nadu | ja |  |
| TN 77Z | prefix | alphanumeric | Vazhapadi | Tamil Nadu | ja |  |
| TN 78 | prefix | alphanumeric | Dharapuram | Tamil Nadu | ja |  |
| TN 78M | prefix | alphanumeric | Udumalpet | Tamil Nadu | ja |  |
| TN 79 | prefix | alphanumeric | Sankarankovil | Tamil Nadu | ja |  |
| TN 81 | prefix | alphanumeric | Tiruchirapalli (East) | Tamil Nadu | ja |  |
| TN 81Z | prefix | alphanumeric | Thiruverumbur | Tamil Nadu | ja |  |
| TN 82 | prefix | alphanumeric | Mayiladuthurai | Tamil Nadu | ja |  |
| TN 82Z | prefix | alphanumeric | Sirkazhi | Tamil Nadu | ja |  |
| TN 83 | prefix | alphanumeric | Vaniyambadi | Tamil Nadu | ja |  |
| TN 83M | prefix | alphanumeric | Thirupattur | Tamil Nadu | ja |  |
| TN 83Y | prefix | alphanumeric | Ambur | Tamil Nadu | ja |  |
| TN 84 | prefix | alphanumeric | Srivilliputhur | Tamil Nadu | ja |  |
| TN 84U | prefix | alphanumeric | Rajapalayam | Tamil Nadu | ja |  |
| TN 85 | prefix | alphanumeric | Kundrathur | Tamil Nadu | ja |  |
| TN 86 | prefix | alphanumeric | Erode (West) | Tamil Nadu | ja |  |
| TN 87 | prefix | alphanumeric | Sriperumbudur | Tamil Nadu | ja |  |
| TN 88 | prefix | alphanumeric | Namakkal (South) | Tamil Nadu | ja |  |
| TN 88Z | prefix | alphanumeric | Paramathi Velur | Tamil Nadu | ja |  |
| TN 90 | prefix | alphanumeric | Salem (South) | Tamil Nadu | ja |  |
| TN 91 | prefix | alphanumeric | Chidambaram | Tamil Nadu | ja |  |
| TN 91Z | prefix | alphanumeric | Virudhachalam | Tamil Nadu | ja |  |
| TN 92 | prefix | alphanumeric | Thiruchendur | Tamil Nadu | ja |  |
| TN 93 | prefix | alphanumeric | Mettur | Tamil Nadu | ja |  |
| TN 94 | prefix | alphanumeric | Palani | Tamil Nadu | ja |  |
| TN 94Z | prefix | alphanumeric | Oddanchatram | Tamil Nadu | ja |  |
| TN 95 | prefix | alphanumeric | Sivakasi | Tamil Nadu | ja |  |
| TN 96 | prefix | alphanumeric | Kovilpatti | Tamil Nadu | ja |  |
| TN 97 | prefix | alphanumeric | Arani | Tamil Nadu | ja |  |
| TN 97Z | prefix | alphanumeric | Cheyyar | Tamil Nadu | ja |  |
| TN 99 | prefix | alphanumeric | Coimbatore (West) | Tamil Nadu | ja |  |
| TR 01 | prefix | alphanumeric | Agartala | Tripura | ja |  |
| TR 02 | prefix | alphanumeric | Kailasahar | Tripura | ja |  |
| TR 03 | prefix | alphanumeric | Udaipur | Tripura | ja |  |
| TR 04 | prefix | alphanumeric | Ambassa | Tripura | ja |  |
| TR 05 | prefix | alphanumeric | Dharmanagar | Tripura | ja |  |
| TR 06 | prefix | alphanumeric | Teliamura | Tripura | ja |  |
| TR 07 | prefix | alphanumeric | Bishramganj | Tripura | ja |  |
| TR 08 | prefix | alphanumeric | Santirbazar | Tripura | ja |  |
| TS 01 | prefix | alphanumeric | Adilabad | Telangana | nein | Historisch bis 14. März 2024; dieselbe Amtsnummer wie TG 01. Bestehende TS-Schilder bleiben gültig. |
| TS 02 | prefix | alphanumeric | Karimnagar | Telangana | nein | Historisch bis 14. März 2024; dieselbe Amtsnummer wie TG 02. Bestehende TS-Schilder bleiben gültig. |
| TS 03 | prefix | alphanumeric | Warangal | Telangana | nein | Historisch bis 14. März 2024; dieselbe Amtsnummer wie TG 03. Bestehende TS-Schilder bleiben gültig. |
| TS 04 | prefix | alphanumeric | Khammam | Telangana | nein | Historisch bis 14. März 2024; dieselbe Amtsnummer wie TG 04. Bestehende TS-Schilder bleiben gültig. |
| TS 05 | prefix | alphanumeric | Nalgonda | Telangana | nein | Historisch bis 14. März 2024; dieselbe Amtsnummer wie TG 05. Bestehende TS-Schilder bleiben gültig. |
| TS 06 | prefix | alphanumeric | Mahbubnagar | Telangana | nein | Historisch bis 14. März 2024; dieselbe Amtsnummer wie TG 06. Bestehende TS-Schilder bleiben gültig. |
| TS 07 | prefix | alphanumeric | Attapur (Hyderabad)* | Telangana | nein | Historisch bis 14. März 2024; dieselbe Amtsnummer wie TG 07. Bestehende TS-Schilder bleiben gültig. |
| TS 08 | prefix | alphanumeric | Medchal (Hyderabad)* | Telangana | nein | Historisch bis 14. März 2024; dieselbe Amtsnummer wie TG 08. Bestehende TS-Schilder bleiben gültig. |
| TS 09 | prefix | alphanumeric | TG-09-P of Hyderabad Central RTO is specifically used for Telangana Police ve | Telangana | nein | Historisch bis 14. März 2024; dieselbe Amtsnummer wie TG 09. Bestehende TS-Schilder bleiben gültig. |
| TS 10 | prefix | alphanumeric | Secunderabad (Hyderabad) | Telangana | nein | Historisch bis 14. März 2024; dieselbe Amtsnummer wie TG 10. Bestehende TS-Schilder bleiben gültig. |
| TS 11 | prefix | alphanumeric | Malakpet (Hyderabad) | Telangana | nein | Historisch bis 14. März 2024; dieselbe Amtsnummer wie TG 11. Bestehende TS-Schilder bleiben gültig. |
| TS 12 | prefix | alphanumeric | Kishanbagh (Hyderabad) | Telangana | nein | Historisch bis 14. März 2024; dieselbe Amtsnummer wie TG 12. Bestehende TS-Schilder bleiben gültig. |
| TS 13 | prefix | alphanumeric | Tolichowki (Hyderabad) | Telangana | nein | Historisch bis 14. März 2024; dieselbe Amtsnummer wie TG 13. Bestehende TS-Schilder bleiben gültig. |
| TS 15 | prefix | alphanumeric | Sangareddy | Telangana | nein | Historisch bis 14. März 2024; dieselbe Amtsnummer wie TG 15. Bestehende TS-Schilder bleiben gültig. |
| TS 16 | prefix | alphanumeric | Nizamabad | Telangana | nein | Historisch bis 14. März 2024; dieselbe Amtsnummer wie TG 16. Bestehende TS-Schilder bleiben gültig. |
| TS 17 | prefix | alphanumeric | Kamareddy | Telangana | nein | Historisch bis 14. März 2024; dieselbe Amtsnummer wie TG 17. Bestehende TS-Schilder bleiben gültig. |
| TS 18 | prefix | alphanumeric | Nirmal | Telangana | nein | Historisch bis 14. März 2024; dieselbe Amtsnummer wie TG 18. Bestehende TS-Schilder bleiben gültig. |
| TS 19 | prefix | alphanumeric | Mancherial | Telangana | nein | Historisch bis 14. März 2024; dieselbe Amtsnummer wie TG 19. Bestehende TS-Schilder bleiben gültig. |
| TS 20 | prefix | alphanumeric | Asifabad | Telangana | nein | Historisch bis 14. März 2024; dieselbe Amtsnummer wie TG 20. Bestehende TS-Schilder bleiben gültig. |
| TS 21 | prefix | alphanumeric | Jagtial | Telangana | nein | Historisch bis 14. März 2024; dieselbe Amtsnummer wie TG 21. Bestehende TS-Schilder bleiben gültig. |
| TS 22 | prefix | alphanumeric | Peddapalli | Telangana | nein | Historisch bis 14. März 2024; dieselbe Amtsnummer wie TG 22. Bestehende TS-Schilder bleiben gültig. |
| TS 23 | prefix | alphanumeric | Sircilla | Telangana | nein | Historisch bis 14. März 2024; dieselbe Amtsnummer wie TG 23. Bestehende TS-Schilder bleiben gültig. |
| TS 24 | prefix | alphanumeric | Warangal | Telangana | nein | Historisch bis 14. März 2024; dieselbe Amtsnummer wie TG 24. Bestehende TS-Schilder bleiben gültig. |
| TS 25 | prefix | alphanumeric | Bhupalpalle | Telangana | nein | Historisch bis 14. März 2024; dieselbe Amtsnummer wie TG 25. Bestehende TS-Schilder bleiben gültig. |
| TS 26 | prefix | alphanumeric | Mahabubabad | Telangana | nein | Historisch bis 14. März 2024; dieselbe Amtsnummer wie TG 26. Bestehende TS-Schilder bleiben gültig. |
| TS 27 | prefix | alphanumeric | Jangaon | Telangana | nein | Historisch bis 14. März 2024; dieselbe Amtsnummer wie TG 27. Bestehende TS-Schilder bleiben gültig. |
| TS 28 | prefix | alphanumeric | Kothagudem | Telangana | nein | Historisch bis 14. März 2024; dieselbe Amtsnummer wie TG 28. Bestehende TS-Schilder bleiben gültig. |
| TS 29 | prefix | alphanumeric | Suryapet | Telangana | nein | Historisch bis 14. März 2024; dieselbe Amtsnummer wie TG 29. Bestehende TS-Schilder bleiben gültig. |
| TS 30 | prefix | alphanumeric | Bhuvanagiri | Telangana | nein | Historisch bis 14. März 2024; dieselbe Amtsnummer wie TG 30. Bestehende TS-Schilder bleiben gültig. |
| TS 31 | prefix | alphanumeric | Nagarkurnool | Telangana | nein | Historisch bis 14. März 2024; dieselbe Amtsnummer wie TG 31. Bestehende TS-Schilder bleiben gültig. |
| TS 32 | prefix | alphanumeric | Wanaparthy | Telangana | nein | Historisch bis 14. März 2024; dieselbe Amtsnummer wie TG 32. Bestehende TS-Schilder bleiben gültig. |
| TS 33 | prefix | alphanumeric | Gadwal | Telangana | nein | Historisch bis 14. März 2024; dieselbe Amtsnummer wie TG 33. Bestehende TS-Schilder bleiben gültig. |
| TS 34 | prefix | alphanumeric | Vikarabad | Telangana | nein | Historisch bis 14. März 2024; dieselbe Amtsnummer wie TG 34. Bestehende TS-Schilder bleiben gültig. |
| TS 35 | prefix | alphanumeric | Medak | Telangana | nein | Historisch bis 14. März 2024; dieselbe Amtsnummer wie TG 35. Bestehende TS-Schilder bleiben gültig. |
| TS 36 | prefix | alphanumeric | Siddipet | Telangana | nein | Historisch bis 14. März 2024; dieselbe Amtsnummer wie TG 36. Bestehende TS-Schilder bleiben gültig. |
| TS 37 | prefix | alphanumeric | Mulugu | Telangana | nein | Historisch bis 14. März 2024; dieselbe Amtsnummer wie TG 37. Bestehende TS-Schilder bleiben gültig. |
| TS 38 | prefix | alphanumeric | Narayanpet | Telangana | nein | Historisch bis 14. März 2024; dieselbe Amtsnummer wie TG 38. Bestehende TS-Schilder bleiben gültig. |
| UA 01 | prefix | alphanumeric | Almora | Uttarakhand | nein | Historisch unter Uttaranchal bis 31. Oktober 2007; die Amtsnummer blieb beim Wechsel von UA zu UK gleich. |
| UA 02 | prefix | alphanumeric | Bageshwar | Uttarakhand | nein | Historisch unter Uttaranchal bis 31. Oktober 2007; die Amtsnummer blieb beim Wechsel von UA zu UK gleich. |
| UA 03 | prefix | alphanumeric | Champawat | Uttarakhand | nein | Historisch unter Uttaranchal bis 31. Oktober 2007; die Amtsnummer blieb beim Wechsel von UA zu UK gleich. |
| UA 04 | prefix | alphanumeric | Haldwani | Uttarakhand | nein | Historisch unter Uttaranchal bis 31. Oktober 2007; die Amtsnummer blieb beim Wechsel von UA zu UK gleich. |
| UA 05 | prefix | alphanumeric | Pithoragarh | Uttarakhand | nein | Historisch unter Uttaranchal bis 31. Oktober 2007; die Amtsnummer blieb beim Wechsel von UA zu UK gleich. |
| UA 06 | prefix | alphanumeric | Rudrapur | Uttarakhand | nein | Historisch unter Uttaranchal bis 31. Oktober 2007; die Amtsnummer blieb beim Wechsel von UA zu UK gleich. |
| UA 07 | prefix | alphanumeric | Dehradun | Uttarakhand | nein | Historisch unter Uttaranchal bis 31. Oktober 2007; die Amtsnummer blieb beim Wechsel von UA zu UK gleich. |
| UA 08 | prefix | alphanumeric | Haridwar | Uttarakhand | nein | Historisch unter Uttaranchal bis 31. Oktober 2007; die Amtsnummer blieb beim Wechsel von UA zu UK gleich. |
| UA 09 | prefix | alphanumeric | Tehri | Uttarakhand | nein | Historisch unter Uttaranchal bis 31. Oktober 2007; die Amtsnummer blieb beim Wechsel von UA zu UK gleich. |
| UA 10 | prefix | alphanumeric | Uttarkashi | Uttarakhand | nein | Historisch unter Uttaranchal bis 31. Oktober 2007; die Amtsnummer blieb beim Wechsel von UA zu UK gleich. |
| UA 11 | prefix | alphanumeric | Gopeshwar | Uttarakhand | nein | Historisch unter Uttaranchal bis 31. Oktober 2007; die Amtsnummer blieb beim Wechsel von UA zu UK gleich. |
| UA 12 | prefix | alphanumeric | Pauri | Uttarakhand | nein | Historisch unter Uttaranchal bis 31. Oktober 2007; die Amtsnummer blieb beim Wechsel von UA zu UK gleich. |
| UA 13 | prefix | alphanumeric | Rudraprayag | Uttarakhand | nein | Historisch unter Uttaranchal bis 31. Oktober 2007; die Amtsnummer blieb beim Wechsel von UA zu UK gleich. |
| UA 14 | prefix | alphanumeric | Rishikesh | Uttarakhand | nein | Historisch unter Uttaranchal bis 31. Oktober 2007; die Amtsnummer blieb beim Wechsel von UA zu UK gleich. |
| UA 15 | prefix | alphanumeric | Kotdwar | Uttarakhand | nein | Historisch unter Uttaranchal bis 31. Oktober 2007; die Amtsnummer blieb beim Wechsel von UA zu UK gleich. |
| UA 16 | prefix | alphanumeric | Vikasnagar | Uttarakhand | nein | Historisch unter Uttaranchal bis 31. Oktober 2007; die Amtsnummer blieb beim Wechsel von UA zu UK gleich. |
| UA 17 | prefix | alphanumeric | Roorkee | Uttarakhand | nein | Historisch unter Uttaranchal bis 31. Oktober 2007; die Amtsnummer blieb beim Wechsel von UA zu UK gleich. |
| UA 18 | prefix | alphanumeric | Kashipur | Uttarakhand | nein | Historisch unter Uttaranchal bis 31. Oktober 2007; die Amtsnummer blieb beim Wechsel von UA zu UK gleich. |
| UA 19 | prefix | alphanumeric | Ramnagar | Uttarakhand | nein | Historisch unter Uttaranchal bis 31. Oktober 2007; die Amtsnummer blieb beim Wechsel von UA zu UK gleich. |
| UA 20 | prefix | alphanumeric | Ranikhet | Uttarakhand | nein | Historisch unter Uttaranchal bis 31. Oktober 2007; die Amtsnummer blieb beim Wechsel von UA zu UK gleich. |
| UK 01 | prefix | alphanumeric | Almora | Uttarakhand | ja |  |
| UK 02 | prefix | alphanumeric | Bageshwar | Uttarakhand | ja |  |
| UK 03 | prefix | alphanumeric | Champawat | Uttarakhand | ja |  |
| UK 04 | prefix | alphanumeric | Haldwani | Uttarakhand | ja |  |
| UK 05 | prefix | alphanumeric | Pithoragarh | Uttarakhand | ja |  |
| UK 06 | prefix | alphanumeric | Rudrapur | Uttarakhand | ja |  |
| UK 07 | prefix | alphanumeric | Dehradun | Uttarakhand | ja |  |
| UK 08 | prefix | alphanumeric | Haridwar | Uttarakhand | ja |  |
| UK 09 | prefix | alphanumeric | Tehri | Uttarakhand | ja |  |
| UK 10 | prefix | alphanumeric | Uttarkashi | Uttarakhand | ja |  |
| UK 11 | prefix | alphanumeric | Gopeshwar | Uttarakhand | ja |  |
| UK 12 | prefix | alphanumeric | Pauri | Uttarakhand | ja |  |
| UK 13 | prefix | alphanumeric | Rudraprayag | Uttarakhand | ja |  |
| UK 14 | prefix | alphanumeric | Rishikesh | Uttarakhand | ja |  |
| UK 15 | prefix | alphanumeric | Kotdwar | Uttarakhand | ja |  |
| UK 16 | prefix | alphanumeric | Vikasnagar | Uttarakhand | ja |  |
| UK 17 | prefix | alphanumeric | Roorkee | Uttarakhand | ja |  |
| UK 18 | prefix | alphanumeric | Kashipur | Uttarakhand | ja |  |
| UK 19 | prefix | alphanumeric | Ramnagar | Uttarakhand | ja |  |
| UK 20 | prefix | alphanumeric | Ranikhet | Uttarakhand | ja |  |
| UP 01 | prefix | alphanumeric | Almora | Uttar Pradesh | nein | Ausgelaufen. Wikipedia: die Codes UP-1 bis UP-10 gehörten zu Distrikten, die heute in Uttarakhand liegen. |
| UP 02 | prefix | alphanumeric | Nainital | Uttar Pradesh | nein | Ausgelaufen. Wikipedia: die Codes UP-1 bis UP-10 gehörten zu Distrikten, die heute in Uttarakhand liegen. |
| UP 03 | prefix | alphanumeric | Pithoragarh | Uttar Pradesh | nein | Ausgelaufen. Wikipedia: die Codes UP-1 bis UP-10 gehörten zu Distrikten, die heute in Uttarakhand liegen. |
| UP 04 | prefix | alphanumeric | Udham Singh Nagar | Uttar Pradesh | nein | Ausgelaufen. Wikipedia: die Codes UP-1 bis UP-10 gehörten zu Distrikten, die heute in Uttarakhand liegen. |
| UP 05 | prefix | alphanumeric | Chamoli | Uttar Pradesh | nein | Ausgelaufen. Wikipedia: die Codes UP-1 bis UP-10 gehörten zu Distrikten, die heute in Uttarakhand liegen. |
| UP 06 | prefix | alphanumeric | Pauri | Uttar Pradesh | nein | Ausgelaufen. Wikipedia: die Codes UP-1 bis UP-10 gehörten zu Distrikten, die heute in Uttarakhand liegen. |
| UP 07 | prefix | alphanumeric | Dehradun | Uttar Pradesh | nein | Ausgelaufen. Wikipedia: die Codes UP-1 bis UP-10 gehörten zu Distrikten, die heute in Uttarakhand liegen. |
| UP 08 | prefix | alphanumeric | Tehri | Uttar Pradesh | nein | Ausgelaufen. Wikipedia: die Codes UP-1 bis UP-10 gehörten zu Distrikten, die heute in Uttarakhand liegen. |
| UP 09 | prefix | alphanumeric | Uttarkashi | Uttar Pradesh | nein | Ausgelaufen. Wikipedia: die Codes UP-1 bis UP-10 gehörten zu Distrikten, die heute in Uttarakhand liegen. |
| UP 10 | prefix | alphanumeric | Haridwar | Uttar Pradesh | nein | Ausgelaufen. Wikipedia: die Codes UP-1 bis UP-10 gehörten zu Distrikten, die heute in Uttarakhand liegen. |
| UP 11 | prefix | alphanumeric | Saharanpur | Uttar Pradesh | ja |  |
| UP 12 | prefix | alphanumeric | Muzaffarnagar | Uttar Pradesh | ja |  |
| UP 13 | prefix | alphanumeric | Bulandshahr | Uttar Pradesh | ja |  |
| UP 14 | prefix | alphanumeric | Ghaziabad | Uttar Pradesh | ja |  |
| UP 15 | prefix | alphanumeric | Meerut | Uttar Pradesh | ja |  |
| UP 16 | prefix | alphanumeric | Noida | Uttar Pradesh | ja |  |
| UP 17 | prefix | alphanumeric | Baghpat | Uttar Pradesh | ja |  |
| UP 19 | prefix | alphanumeric | Shamli | Uttar Pradesh | ja |  |
| UP 20 | prefix | alphanumeric | Bijnor | Uttar Pradesh | ja |  |
| UP 21 | prefix | alphanumeric | Moradabad | Uttar Pradesh | ja |  |
| UP 22 | prefix | alphanumeric | Rampur | Uttar Pradesh | ja |  |
| UP 23 | prefix | alphanumeric | Amroha | Uttar Pradesh | ja |  |
| UP 24 | prefix | alphanumeric | Badaun | Uttar Pradesh | ja |  |
| UP 25 | prefix | alphanumeric | Bareilly | Uttar Pradesh | ja |  |
| UP 26 | prefix | alphanumeric | Pilibhit | Uttar Pradesh | ja |  |
| UP 27 | prefix | alphanumeric | Shahjahanpur | Uttar Pradesh | ja |  |
| UP 30 | prefix | alphanumeric | Hardoi | Uttar Pradesh | ja |  |
| UP 31 | prefix | alphanumeric | Lakhimpur | Uttar Pradesh | ja |  |
| UP 32 | prefix | alphanumeric | Lucknow | Uttar Pradesh | ja |  |
| UP 33 | prefix | alphanumeric | Raebareli | Uttar Pradesh | ja |  |
| UP 34 | prefix | alphanumeric | Sitapur | Uttar Pradesh | ja |  |
| UP 35 | prefix | alphanumeric | Unnao | Uttar Pradesh | ja |  |
| UP 36 | prefix | alphanumeric | Amethi | Uttar Pradesh | ja |  |
| UP 37 | prefix | alphanumeric | Hapur | Uttar Pradesh | ja |  |
| UP 38 | prefix | alphanumeric | Bahjoi | Uttar Pradesh | ja |  |
| UP 40 | prefix | alphanumeric | Bahraich | Uttar Pradesh | ja |  |
| UP 41 | prefix | alphanumeric | Barabanki | Uttar Pradesh | ja |  |
| UP 42 | prefix | alphanumeric | Ayodhya | Uttar Pradesh | ja |  |
| UP 43 | prefix | alphanumeric | Gonda | Uttar Pradesh | ja |  |
| UP 44 | prefix | alphanumeric | Sultanpur | Uttar Pradesh | ja |  |
| UP 45 | prefix | alphanumeric | Akbarpur | Uttar Pradesh | ja |  |
| UP 46 | prefix | alphanumeric | Shravasti | Uttar Pradesh | ja |  |
| UP 47 | prefix | alphanumeric | Balrampur | Uttar Pradesh | ja |  |
| UP 50 | prefix | alphanumeric | Azamgarh | Uttar Pradesh | ja |  |
| UP 51 | prefix | alphanumeric | Basti | Uttar Pradesh | ja |  |
| UP 52 | prefix | alphanumeric | Deoria | Uttar Pradesh | ja |  |
| UP 53 | prefix | alphanumeric | Gorakhpur | Uttar Pradesh | ja |  |
| UP 54 | prefix | alphanumeric | Mau | Uttar Pradesh | ja |  |
| UP 55 | prefix | alphanumeric | Siddharthnagar | Uttar Pradesh | ja |  |
| UP 56 | prefix | alphanumeric | Maharajganj | Uttar Pradesh | ja |  |
| UP 57 | prefix | alphanumeric | Padrauna | Uttar Pradesh | ja |  |
| UP 58 | prefix | alphanumeric | Khalilabad | Uttar Pradesh | ja |  |
| UP 60 | prefix | alphanumeric | Ballia | Uttar Pradesh | ja |  |
| UP 61 | prefix | alphanumeric | Ghazipur | Uttar Pradesh | ja |  |
| UP 62 | prefix | alphanumeric | Jaunpur | Uttar Pradesh | ja |  |
| UP 63 | prefix | alphanumeric | Mirzapur | Uttar Pradesh | ja |  |
| UP 64 | prefix | alphanumeric | Robertsganj | Uttar Pradesh | ja |  |
| UP 65 | prefix | alphanumeric | Varanasi | Uttar Pradesh | ja |  |
| UP 66 | prefix | alphanumeric | Gyanpur | Uttar Pradesh | ja |  |
| UP 67 | prefix | alphanumeric | Chandauli | Uttar Pradesh | ja |  |
| UP 70 | prefix | alphanumeric | Prayagraj | Uttar Pradesh | ja |  |
| UP 71 | prefix | alphanumeric | Fatehpur | Uttar Pradesh | ja |  |
| UP 72 | prefix | alphanumeric | Pratapgarh | Uttar Pradesh | ja |  |
| UP 73 | prefix | alphanumeric | Manjhanpur | Uttar Pradesh | ja |  |
| UP 74 | prefix | alphanumeric | Kannauj | Uttar Pradesh | ja |  |
| UP 75 | prefix | alphanumeric | Etawah | Uttar Pradesh | ja |  |
| UP 76 | prefix | alphanumeric | Farrukhabad | Uttar Pradesh | ja |  |
| UP 77 | prefix | alphanumeric | Akbarpur | Uttar Pradesh | ja |  |
| UP 78 | prefix | alphanumeric | Kanpur | Uttar Pradesh | ja |  |
| UP 79 | prefix | alphanumeric | Auraiya | Uttar Pradesh | ja |  |
| UP 80 | prefix | alphanumeric | Agra | Uttar Pradesh | ja |  |
| UP 81 | prefix | alphanumeric | Aligarh | Uttar Pradesh | ja |  |
| UP 82 | prefix | alphanumeric | Etah | Uttar Pradesh | ja |  |
| UP 83 | prefix | alphanumeric | Firozabad | Uttar Pradesh | ja |  |
| UP 84 | prefix | alphanumeric | Mainpuri | Uttar Pradesh | ja |  |
| UP 85 | prefix | alphanumeric | Mathura | Uttar Pradesh | ja |  |
| UP 86 | prefix | alphanumeric | Hathras | Uttar Pradesh | ja |  |
| UP 87 | prefix | alphanumeric | Kasganj | Uttar Pradesh | ja |  |
| UP 90 | prefix | alphanumeric | Banda | Uttar Pradesh | ja |  |
| UP 91 | prefix | alphanumeric | Hamirpur | Uttar Pradesh | ja |  |
| UP 92 | prefix | alphanumeric | Jalaun | Uttar Pradesh | ja |  |
| UP 93 | prefix | alphanumeric | Jhansi | Uttar Pradesh | ja |  |
| UP 94 | prefix | alphanumeric | Lalitpur | Uttar Pradesh | ja |  |
| UP 95 | prefix | alphanumeric | Mahoba | Uttar Pradesh | ja |  |
| UP 96 | prefix | alphanumeric | Chitrakoot Dham | Uttar Pradesh | ja |  |
| WB 01 | prefix | alphanumeric | Beltala (two Wheelers) | West Bengal | ja |  |
| WB 02 | prefix | alphanumeric | Beltala (four Wheelers private vehicles) | West Bengal | nein | Ausgelaufen; die Wikipedia-Liste vermerkt die Einstellung oder Ablösung dieser Serie. |
| WB 03 | prefix | alphanumeric | Beltala (commercial goods carriages) | West Bengal | nein | Ausgelaufen; die Wikipedia-Liste vermerkt die Einstellung oder Ablösung dieser Serie. |
| WB 04 | prefix | alphanumeric | Beltala (commercial passenger vehicles) | West Bengal | ja |  |
| WB 05 | prefix | alphanumeric | Kasba (commercial vehicles) | West Bengal | ja |  |
| WB 06 | prefix | alphanumeric | Kasba (private vehicles) | West Bengal | nein | Ausgelaufen; die Wikipedia-Liste vermerkt die Einstellung oder Ablösung dieser Serie. |
| WB 07 | prefix | alphanumeric | Salt Lake (commercial vehicles) | West Bengal | nein | Ausgelaufen; die Wikipedia-Liste vermerkt die Einstellung oder Ablösung dieser Serie. |
| WB 08 | prefix | alphanumeric | Salt Lake (private vehicles) | West Bengal | nein | Ausgelaufen; die Wikipedia-Liste vermerkt die Einstellung oder Ablösung dieser Serie. |
| WB 09 | prefix | alphanumeric | Behala (commercial vehicles) | West Bengal | nein | Ausgelaufen; die Wikipedia-Liste vermerkt die Einstellung oder Ablösung dieser Serie. |
| WB 10 | prefix | alphanumeric | Behala (private vehicles) | West Bengal | nein | Ausgelaufen; die Wikipedia-Liste vermerkt die Einstellung oder Ablösung dieser Serie. |
| WB 11 | prefix | alphanumeric | Howrah (commercial vehicles) | West Bengal | nein | Ausgelaufen; die Wikipedia-Liste vermerkt die Einstellung oder Ablösung dieser Serie. |
| WB 12 | prefix | alphanumeric | Howrah (private vehicles) | West Bengal | nein | Ausgelaufen; die Wikipedia-Liste vermerkt die Einstellung oder Ablösung dieser Serie. |
| WB 13 | prefix | alphanumeric | Uluberia (commercial vehicles) | West Bengal | nein | Ausgelaufen; die Wikipedia-Liste vermerkt die Einstellung oder Ablösung dieser Serie. |
| WB 14 | prefix | alphanumeric | Uluberia (private vehicles) | West Bengal | nein | Ausgelaufen; die Wikipedia-Liste vermerkt die Einstellung oder Ablösung dieser Serie. |
| WB 15 | prefix | alphanumeric | Chinsurah (commercial vehicles) | West Bengal | nein | Ausgelaufen; die Wikipedia-Liste vermerkt die Einstellung oder Ablösung dieser Serie. |
| WB 16 | prefix | alphanumeric | Chinsurah (private vehicles) | West Bengal | nein | Ausgelaufen; die Wikipedia-Liste vermerkt die Einstellung oder Ablösung dieser Serie. |
| WB 17 | prefix | alphanumeric | Serampore (commercial vehicles) | West Bengal | ja |  |
| WB 18 | prefix | alphanumeric | Serampore (private vehicles) | West Bengal | nein | Ausgelaufen; die Wikipedia-Liste vermerkt die Einstellung oder Ablösung dieser Serie. |
| WB 19 | prefix | alphanumeric | Alipore (commercial vehicles) | West Bengal | ja |  |
| WB 20 | prefix | alphanumeric | Alipore (private vehicles) | West Bengal | nein | Ausgelaufen; die Wikipedia-Liste vermerkt die Einstellung oder Ablösung dieser Serie. |
| WB 21 | prefix | alphanumeric | Basirhat (commercial vehicles) | West Bengal | ja |  |
| WB 22 | prefix | alphanumeric | Basirhat (private vehicles) | West Bengal | ja |  |
| WB 23 | prefix | alphanumeric | Barrackpore (commercial vehicles) | West Bengal | ja |  |
| WB 24 | prefix | alphanumeric | Barrackpore (private vehicles) | West Bengal | nein | Ausgelaufen; die Wikipedia-Liste vermerkt die Einstellung oder Ablösung dieser Serie. |
| WB 25 | prefix | alphanumeric | Barasat (commercial vehicles) | West Bengal | nein | Ausgelaufen; die Wikipedia-Liste vermerkt die Einstellung oder Ablösung dieser Serie. |
| WB 26 | prefix | alphanumeric | Barasat (private vehicles) | West Bengal | nein | Ausgelaufen; die Wikipedia-Liste vermerkt die Einstellung oder Ablösung dieser Serie. |
| WB 27 | prefix | alphanumeric | Bangaon (commercial vehicles) | West Bengal | ja |  |
| WB 28 | prefix | alphanumeric | Bangaon (private vehicles) | West Bengal | ja |  |
| WB 29 | prefix | alphanumeric | Tamluk (commercial vehicles) | West Bengal | ja |  |
| WB 30 | prefix | alphanumeric | Tamluk (private vehicles) | West Bengal | ja |  |
| WB 31 | prefix | alphanumeric | Contai (commercial vehicles) | West Bengal | nein | Ausgelaufen; die Wikipedia-Liste vermerkt die Einstellung oder Ablösung dieser Serie. |
| WB 32 | prefix | alphanumeric | Contai (private vehicles) | West Bengal | ja |  |
| WB 33 | prefix | alphanumeric | Medinipur (commercial vehicles) | West Bengal | ja |  |
| WB 34 | prefix | alphanumeric | Medinipur (private vehicles) | West Bengal | ja |  |
| WB 35 | prefix | alphanumeric | Kharagpur (commercial vehicles) | West Bengal | ja |  |
| WB 36 | prefix | alphanumeric | Kharagpur (private vehicles) | West Bengal | ja |  |
| WB 37 | prefix | alphanumeric | Asansol (commercial vehicles) | West Bengal | ja |  |
| WB 38 | prefix | alphanumeric | Asansol (private vehicles) | West Bengal | ja |  |
| WB 39 | prefix | alphanumeric | Durgapur (commercial vehicles), also SBSTC buses are registered here. | West Bengal | ja |  |
| WB 40 | prefix | alphanumeric | Durgapur (private vehicles) | West Bengal | ja |  |
| WB 41 | prefix | alphanumeric | Bardhaman (commercial vehicles) | West Bengal | ja |  |
| WB 42 | prefix | alphanumeric | Bardhaman (private vehicles) | West Bengal | ja |  |
| WB 43 | prefix | alphanumeric | Kalna (commercial vehicles) | West Bengal | ja |  |
| WB 44 | prefix | alphanumeric | Kalna (private vehicles) | West Bengal | ja |  |
| WB 45 | prefix | alphanumeric | Rampurhat (commercial vehicles) | West Bengal | ja |  |
| WB 46 | prefix | alphanumeric | Rampurhat (private vehicles) | West Bengal | ja |  |
| WB 47 | prefix | alphanumeric | Bolpur (commercial vehicles) | West Bengal | ja |  |
| WB 48 | prefix | alphanumeric | Bolpur (private vehicles) | West Bengal | ja |  |
| WB 49 | prefix | alphanumeric | Jhargram (commercial vehicles) | West Bengal | ja |  |
| WB 50 | prefix | alphanumeric | Jhargram (private vehicles) | West Bengal | ja |  |
| WB 51 | prefix | alphanumeric | Krishnanagar (commercial vehicles) | West Bengal | ja |  |
| WB 52 | prefix | alphanumeric | Krishnanagar (private vehicles) | West Bengal | ja |  |
| WB 53 | prefix | alphanumeric | Birbhum (commercial vehicles) | West Bengal | ja |  |
| WB 54 | prefix | alphanumeric | Birbhum (private vehicles) | West Bengal | ja |  |
| WB 55 | prefix | alphanumeric | Purulia (commercial vehicles) | West Bengal | ja |  |
| WB 56 | prefix | alphanumeric | Purulia (private vehicles) | West Bengal | ja |  |
| WB 57 | prefix | alphanumeric | Murshidabad (commercial vehicles) | West Bengal | ja |  |
| WB 58 | prefix | alphanumeric | Murshidabad (private vehicles) | West Bengal | ja |  |
| WB 59 | prefix | alphanumeric | Raiganj (commercial vehicles) | West Bengal | ja |  |
| WB 60 | prefix | alphanumeric | Raiganj (private vehicles) | West Bengal | ja |  |
| WB 61 | prefix | alphanumeric | Balurghat (commercial vehicles) | West Bengal | ja |  |
| WB 62 | prefix | alphanumeric | Balurghat (private vehicles) | West Bengal | ja |  |
| WB 63 | prefix | alphanumeric | Cooch Behar (commercial vehicles), also NBSTC buses are registered here. | West Bengal | ja |  |
| WB 64 | prefix | alphanumeric | Cooch Behar (private vehicles) | West Bengal | ja |  |
| WB 65 | prefix | alphanumeric | Malda City (commercial vehicles) | West Bengal | ja |  |
| WB 66 | prefix | alphanumeric | Malda City (private vehicles) | West Bengal | ja |  |
| WB 67 | prefix | alphanumeric | Bankura (commercial vehicles) | West Bengal | ja |  |
| WB 68 | prefix | alphanumeric | Bankura (private vehicles) | West Bengal | ja |  |
| WB 69 | prefix | alphanumeric | Alipurduar (commercial vehicles) | West Bengal | ja |  |
| WB 70 | prefix | alphanumeric | Alipurduar (private vehicles) | West Bengal | ja |  |
| WB 71 | prefix | alphanumeric | Jalpaiguri (commercial vehicles) | West Bengal | ja |  |
| WB 72 | prefix | alphanumeric | Jalpaiguri (private vehicles) | West Bengal | ja |  |
| WB 73 | prefix | alphanumeric | Siliguri (commercial vehicles) | West Bengal | nein | Ausgelaufen; die Wikipedia-Liste vermerkt die Einstellung oder Ablösung dieser Serie. |
| WB 74 | prefix | alphanumeric | Siliguri (private vehicles) | West Bengal | nein | Ausgelaufen; die Wikipedia-Liste vermerkt die Einstellung oder Ablösung dieser Serie. |
| WB 75 | prefix | alphanumeric | Katwa (private and commercial vehicles) | West Bengal | ja |  |
| WB 76 | prefix | alphanumeric | Darjeeling (commercial vehicles) | West Bengal | ja |  |
| WB 77 | prefix | alphanumeric | Darjeeling (private vehicles) | West Bengal | ja |  |
| WB 78 | prefix | alphanumeric | Kalimpong (commercial vehicles) | West Bengal | ja |  |
| WB 79 | prefix | alphanumeric | Kalimpong (private vehicles) | West Bengal | ja |  |
| WB 80 | prefix | alphanumeric | Manbazar (private and commercial vehicles) | West Bengal | ja |  |
| WB 81 | prefix | alphanumeric | Raghunathpur (commercial vehicles) | West Bengal | ja |  |
| WB 82 | prefix | alphanumeric | Raghunathpur (private vehicles) | West Bengal | ja |  |
| WB 83 | prefix | alphanumeric | Chanchal (commercial vehicles) | West Bengal | ja |  |
| WB 84 | prefix | alphanumeric | Chanchal (private vehicles) | West Bengal | ja |  |
| WB 85 | prefix | alphanumeric | Mathabhanga (commercial vehicles) | West Bengal | ja |  |
| WB 86 | prefix | alphanumeric | Mathabhanga (private vehicles) | West Bengal | ja |  |
| WB 87 | prefix | alphanumeric | Bishnupur (commercial vehicles) | West Bengal | ja |  |
| WB 88 | prefix | alphanumeric | Bishnupur (private vehicles) | West Bengal | ja |  |
| WB 89 | prefix | alphanumeric | Kalyani (commercial vehicles) | West Bengal | ja |  |
| WB 90 | prefix | alphanumeric | Kalyani (private vehicles) | West Bengal | ja |  |
| WB 91 | prefix | alphanumeric | Islampur (commercial vehicles) | West Bengal | ja |  |
| WB 92 | prefix | alphanumeric | Islampur (private vehicles) | West Bengal | ja |  |
| WB 93 | prefix | alphanumeric | Jangipur (commercial vehicles) | West Bengal | ja |  |
| WB 94 | prefix | alphanumeric | Jangipur (private vehicles) | West Bengal | ja |  |
| WB 95 | prefix | alphanumeric | Baruipur (commercial vehicles) | West Bengal | ja |  |
| WB 96 | prefix | alphanumeric | Baruipur (private vehicles) | West Bengal | ja |  |
| WB 97 | prefix | alphanumeric | Diamond Harbour (commercial vehicles) | West Bengal | ja |  |
| WB 98 | prefix | alphanumeric | Canning (All vehicles) | West Bengal | ja |  |
| WB 99 | prefix | alphanumeric | Kandi (Private and Commercial vehicles) | West Bengal | ja |  |
