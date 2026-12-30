# Norwegen (NO)

**Aktuell:** Zwei Buchstaben geben die Zulassungsstelle an, danach fünf Ziffern.

**Regel für `is_active`:** `true` nur für die laufende fünfstellige Pkw-Serie jeder Zulassungsstelle (Stand der Höchstsichtungen bei olavsplates, 29.12.2026). Vorgängerserien, reine Vierziffern- und Händlerschild-Codes sowie historische Buchstaben stehen auf `false`.

**Sonderfälle:**
- Elektroserien (EL-Familie) gelten landesweit; ES/EX/EY/EZ sind als frühere Regionalcodes mit `false` erfasst. Seit 2025 können Elektroautos laut SNL wieder Bezirksnummern erhalten.
- Händlerschilder werden seit 2015 zentral vergeben, Vierziffernschilder seit 2017 landesweit.
- Provisorische Schilder sind seit 2013 ohne Regionalbezug.
- 1913–1971: einzelne Buchstaben (nur noch Oldtimer).
- Svalbard (eigener ISO-Code SJ) ist unter NO geführt (ZN, FH, P).

**Lücken / bewusst ausgeschlossen:** CD, EL, FE (Militär), GA, HY, JW (nur landesweit), Exportschilder mit Ziffern-Polizeicodes, Ortsnamenschilder 1900–1913.
