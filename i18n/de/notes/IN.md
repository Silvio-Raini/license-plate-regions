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
- Beim Wechsel von `OR` zu `OD` am 1. September 2012 gab es in Odisha 31 RTO-Regionen. Die Ämter mit den Nummern 32 bis 35 wurden erst danach eingerichtet; `OR 32` bis `OR 35` stehen nur in inoffiziellen Listen und wurden nie vergeben; sie sind deshalb nicht erfasst.
- Jammu und Kashmir, Ladakh und Arunachal Pradesh sind umstritten; der Hinweis steht in `notes`.
