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
