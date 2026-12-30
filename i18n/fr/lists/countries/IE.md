# Irlande (IE)

- Continent: Europe
- Entrées: 91 (31 actifs, 60 inactifs)
- Données: [`IE.json`](../../data/countries/IE.json)
- Notes: [`IE.md`](../../notes/IE.md)
- Sources: [`IE.md`](../../sources/IE.md)

## Informations complémentaires

# Irlande (IE)

91sculpt 91 Detectioncritères: 31 actifs, 60 historiques.

## Système actuel
- Depuis 2013 `261-D-12345` (année, demi-année, abréviation, numéro de série), avant 1987 `87-D-12345`. L'abréviation est au milieu (`embedded`).
- Le nom irlandais est également écrit sur le signe (en `notes`).
- LK, TN, TS, WD : aboli en 2014, mais continuera d'être utilisé pour les importations avec enregistrement initial jusqu'en 2013, donc `is_active: true`.
- `parent_region` = province historique (Leinster, Munster, Connacht, Ulster).

## Avant 1987
- 60 abréviations historiques selon le schéma britannique (`IF 1234`, `AIF 123`, `123 AIF`). Position `embedded`, pour l'abréviation à lettre unique Z `prefix`.
- Fondement: S.I. 14/1958 (officiel) plus le SI, ZG, ZS, IV, IS, GI ajouté en 1982-1985 (Wikipedia, dereklehane.ie).
- sculpt Detection - Les numéros de l'année dans `notes` indiquent le début approximatif.
- Selon S.I. 14/1958, ZX appartient à Kerry (l'ancien classiccar.co.uk nomme Kildare différemment).
- -sculpt - Detection- ZV peut maintenant être sélectionné à l'échelle nationale pour les véhicules de plus de 30 ans (`is_active: true`).

## Non inclus
- Zsculpt Z Detection ZZ (enregistrement temporaire, sans référence locale), plaque d'immatriculation de concessionnaire, CD.
- sculpt - Detection - Les abréviations d'Irlande du Nord sont en GB.json.

## Sources

# Sources IE

- https://www.revenue.ie/en/vrt/documents/vrt/registration-number-format.pdf
- https://www.irishstatutebook.ie/eli/1992/si/318
- https://www.irishstatutebook.ie/eli/2013/si/452/made/en
- https://www.irishstatutebook.ie/eli/1958/si/14/made/en/print
- -regular - XX de 0XX
- https://en.wikipedia.org/wiki/Provinces_of_Ireland
- http://dereklehane.ie/?p=50
- https://www.oldclassiccar.co.uk/registrations/ai.htm
- https://www.oldclassiccar.co.uk/registrations/bi.htm
- -sculpt - Detectionimprimé
- -regular - XX DEPUIS 0XX
- -regular - XX DEPUIS 0XX
- -regular - XX DEPUIS 0XX
- -regular - XX DEPUIS 0XX
- -sculpt - Detectionimprimé
- -sculpt - Detectionimprimé
- -sculpt - Detectionimprimé
- -sculpt - Detectionimprimé
- -sculpt - Detectionimprimé
- -regular - XX de 0XX
- -regular - XX de 0XX
- -regular - XX de 0XX
- -regular - XX de 0XX
- -regular - XX de 0XX
- -regular - XX de 0XX
- -regular - XX de 0XX
- -regular - XX de 0XX
- -regular - XX de 0XX
- -regular - XX de 0XX
- -regular - XX de 0XX
- https://www.oldclassiccar.co.uk/registrations/ki.htm
- https://www.oldclassiccar.co.uk/registrations/li.htm
- https://www.oldclassiccar.co.uk/registrations/mi.htm
- https://www.oldclassiccar.co.uk/registrations/ni.htm
- https://www.oldclassiccar.co.uk/registrations/pi.htm
- Oui, oui.
- Oui, oui.
- https://www.oldclassiccar.co.uk/registrations/wi.htm
- https://www.oldclassiccar.co.uk/registrations/yi.htm
- https://www.oldclassiccar.co.uk/registrations/z.htm
- https://www.oldclassiccar.co.uk/registrations/za.htm
- https://www.oldclassiccar.co.uk/registrations/zb.htm
- https://www.oldclassiccar.co.uk/registrations/zc.htm
- https://www.oldclassiccar.co.uk/registrations/zd.htm
- https://www.oldclassiccar.co.uk/registrations/ze.htm
- https://www.oldclassiccar.co.uk/registrations/zf.htm
- https://www.oldclassiccar.co.uk/registrations/zh.htm
- https://www.oldclassiccar.co.uk/registrations/zi.htm
- https://www.oldclassiccar.co.uk/registrations/zj.htm
- https://www.oldclassiccar.co.uk/registrations/zk.htm
- https://www.oldclassiccar.co.uk/registrations/zl.htm
- https://www.oldclassiccar.co.uk/registrations/zm.htm
- XXOLD0XX
- XXOLD0XX
- XXOLD0XX
- XXOLD0XX
- XXOLD0XX
- XXOLD0XX
- XXOLD0XX
- XXOLD0XX
- https://www.oldclassiccar.co.uk/registrations/zy.htm

## Codes

| Code | Position | Type | Région | Région parente | Actif | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| C | embedded | letters | Cork | Munster | oui | Système actuel (par exemple 261-C-123)zar. |
| CE | embedded | letters | County Clare | Munster | oui | Système actuel (par exemple 261-CE-123), signe dit -An Clár. |
| CN | embedded | letters | County Cavan | Ulster | oui | Le système actuel (p. ex. 261-CN-123), signe dit : « An Cabhán ». |
| CW | embedded | letters | County Carlow | Leinster | oui | Système actuel (par exemple 261-CW-12zar), signe dit -Ceatharrach. |
| D | embedded | letters | Dublin | Leinster | oui | Le système actuel (par exemple 261-D-12zar). |
| DL | embedded | letters | County Donegal | Ulster | oui | Système actuel (par exemple 261-DL-123)uld Le panneau lit : |
| G | embedded | letters | Galway | Connacht | oui | Système actuel (par exemple 261-G-123)zar. |
| KE | embedded | letters | County Kildare | Leinster | oui | Système actuel (par exemple 261-KE-123), signe dit -Cill Dara. |
| KK | embedded | letters | County Kilkenny | Leinster | oui | Système actuel (par exemple 261-KK-12zar), signe dit -Cill Chainnigh. |
| KY | embedded | letters | County Kerry | Munster | oui | Système actuel (par exemple 261-KY-12zar), signe dit -Ciarraí. |
| L | embedded | letters | Limerick | Munster | oui | Système actuel (par exemple 261-L-123)uld , signe dit . Ville et comté depuis 2014; jusqu'en 2013 seulement Limerick City. |
| LD | embedded | letters | County Longford | Leinster | oui | Système actuel (par exemple 261-LD-123), signe dit -Un Longfort. |
| LH | embedded | letters | County Louth | Leinster | oui | Système actuel (par exemple 261-LH-123), porte-signaux. |
| LM | embedded | letters | County Leitrim | Connacht | oui | Système courant (par exemple 261-LM-123), signe dit -Liatroim. |
| LS | embedded | letters | County Laois | Leinster | oui | Système actuel (par exemple 261-LS-123), signe dit -Laois. |
| MH | embedded | letters | County Meath | Leinster | oui | Système actuel (par exemple 261-MH-12zar), signe dit . |
| MN | embedded | letters | County Monaghan | Ulster | oui | Système actuel (par exemple 261-MN-123)uld , signe dit -Muineachán. |
| MO | embedded | letters | County Mayo | Connacht | oui | Le système actuel (p. ex. 261-MO-123), signe dit : "Maigh Eo". |
| OY | embedded | letters | County Offaly | Leinster | oui | Système actuel (par exemple 261-OY-123)uld Signe dit Uíbh Fhailí. |
| RN | embedded | letters | County Roscommon | Connacht | oui | Système actuel (par exemple 261-RN-123)uld , signe dit -Ros Comáin. |
| SO | embedded | letters | County Sligo | Connacht | oui | Système actuel (par exemple 261-SO-123), signe dit -Sligeach. |
| T | embedded | letters | County Tipperary | Munster | oui | Le système actuel (p. ex. 261-uld 261-T-123), signe dit : Tiobraid Árann. Depuis 2014; remplace TN et TS. |
| W | embedded | letters | Waterford | Munster | oui | Système actuel (par exemple 261-W-123)uld , signe dit ..Port Láirge. Ville et comté depuis 2014; jusqu'en 2013 seulement Waterford City. |
| WH | embedded | letters | County Westmeath | Leinster | oui | Système actuel (par exemple 261-WH-12zar), signe dit -Un Iarmhí. |
| WW | embedded | letters | County Wicklow | Leinster | oui | Système actuel (par exemple 261-WW-12uld , signe dit Cill Mhantáin. |
| WX | embedded | letters | County Wexford | Leinster | oui | Système actuel (par exemple 261-WX-123), signe dit -Loch Garman. |
| LK | embedded | letters | County Limerick | Munster | oui | Déclassé (système 1987–2013): depuis 2014 seulement disponible pour les importations avec enregistrement initial jusqu'au 31 décembre 2013. |
| TN | embedded | letters | County Tipperary North Riding | Munster | oui | Déclassé (système 1987–2013): depuis 2014 seulement disponible pour les importations avec enregistrement initial jusqu'au 31 décembre 2013. |
| TS | embedded | letters | County Tipperary South Riding | Munster | oui | Déclassé (système 1987–2013): depuis 2014 seulement disponible pour les importations avec enregistrement initial jusqu'au 31 décembre 2013. |
| WD | embedded | letters | County Waterford | Munster | oui | Déclassé (système 1987–2013): depuis 2014 seulement disponible pour les importations avec enregistrement initial jusqu'au 31 décembre 2013. |
| IC | embedded | letters | County Carlow | Leinster | non | Historique (système avant 1987, 1903–1986). |
| ID | embedded | letters | County Cavan | Ulster | non | Historique (système avant 1987, 1904–1986). |
| IE | embedded | letters | County Clare | Munster | non | Historique (système avant 1987, 1904–1986). |
| IF | embedded | letters | County Cork | Munster | non | Historique (système avant 1987, à partir de 1903). |
| ZB | embedded | letters | County Cork | Munster | non | Historique (système avant 1987, à partir de 1935). |
| ZK | embedded | letters | County Cork | Munster | non | Historique (système avant 1987, à partir de 1949). |
| ZT | embedded | letters | County Cork | Munster | non | Historique (système avant 1987, à partir de 1953). |
| PI | embedded | letters | Cork City | Munster | non | Historique (système avant 1987, à partir de 1903). |
| ZF | embedded | letters | Cork City | Munster | non | Historique (système avant 1987, à partir de 1946). |
| IH | embedded | letters | County Donegal | Ulster | non | Historique (système avant 1987, à partir de 1903). |
| ZP | embedded | letters | County Donegal | Ulster | non | Historique (système avant 1987, à partir de 1952). |
| IK | embedded | letters | County Dublin | Leinster | non | Historique (système avant 1987, à partir de 1903). |
| Z | prefix | letters | County Dublin | Leinster | non | Historique (système avant 1987, à partir de 1927). |
| ZE | embedded | letters | County Dublin | Leinster | non | Historique (système avant 1987, à partir de 1938). |
| RI | embedded | letters | Dublin City | Leinster | non | Historique (système avant 1987, à partir de 1903). |
| YI | embedded | letters | Dublin City | Leinster | non | Historique (système avant 1987, à partir de 1921). |
| ZI | embedded | letters | Dublin City | Leinster | non | Historique (système avant 1987, à partir de 1927). |
| ZA | embedded | letters | Dublin City | Leinster | non | Historique (système avant 1987, à partir de 1933). |
| ZC | embedded | letters | Dublin City | Leinster | non | Historique (système avant 1987, à partir de 1937). |
| ZD | embedded | letters | Dublin City | Leinster | non | Historique (système avant 1987, à partir de 1940). |
| ZH | embedded | letters | Dublin City | Leinster | non | Historique (système avant 1987, à partir de 1947). |
| ZJ | embedded | letters | Dublin City | Leinster | non | Historique (système avant 1987, à partir de 1949). |
| ZL | embedded | letters | Dublin City | Leinster | non | Historique (système avant 1987, à partir de 1950). |
| ZO | embedded | letters | Dublin City and County | Leinster | non | Historique (système avant 1987, à partir de 1952). |
| ZU | embedded | letters | Dublin City and County | Leinster | non | Historique (système avant 1987, à partir de 1953). |
| SI | embedded | letters | Dublin City and County | Leinster | non | Historique (système avant 1987, à partir de 1982). |
| ZG | embedded | letters | Dublin City and County | Leinster | non | Historique (système avant 1987, à partir de 1983). |
| ZS | embedded | letters | Dublin City and County | Leinster | non | Historique (système avant 1987, à partir de 1984). |
| IM | embedded | letters | County Galway | Connacht | non | Historique (système avant 1987, à partir de 1904). |
| ZM | embedded | letters | County Galway | Connacht | non | Historique (système avant 1987, à partir de 1950). |
| IN | embedded | letters | County Kerry | Munster | non | Historique (système avant 1987, à partir de 1903). |
| ZX | embedded | letters | County Kerry | Munster | non | Historique (système avant 1987, à partir de 1954). |
| IO | embedded | letters | County Kildare | Leinster | non | Historique (système avant 1987, à partir de 1903). |
| ZW | embedded | letters | County Kildare | Leinster | non | Historique (système avant 1987, à partir de 1953). |
| IP | embedded | letters | County Kilkenny | Leinster | non | Historique (système avant 1987, 1904–1986). |
| CI | embedded | letters | County Laois | Leinster | non | Historique (système avant 1987, 1903–1986). |
| IT | embedded | letters | County Leitrim | Connacht | non | Historique (système avant 1987, 1903–1986). |
| IU | embedded | letters | County Limerick | Munster | non | Historique (système avant 1987, à partir de 1903). |
| IV | embedded | letters | County Limerick | Munster | non | Historique (système avant 1987, à partir de 1982). |
| TI | embedded | letters | Limerick City | Munster | non | Historique (système avant 1987, 1904–1986). |
| IX | embedded | letters | County Longford | Leinster | non | Historique (système avant 1987, 1903–1986). |
| IY | embedded | letters | County Louth | Leinster | non | Historique (système avant 1987, à partir de 1903). |
| ZY | embedded | letters | County Louth | Leinster | non | Historique (système avant 1987, à partir de 1954). |
| IZ | embedded | letters | County Mayo | Connacht | non | Historique (système avant 1987, à partir de 1904). |
| IS | embedded | letters | County Mayo | Connacht | non | Historique (système avant 1987, à partir de 1983). |
| AI | embedded | letters | County Meath | Leinster | non | Historique (système avant 1987, à partir de 1903). |
| ZN | embedded | letters | County Meath | Leinster | non | Historique (système avant 1987, à partir de 1951). |
| BI | embedded | letters | County Monaghan | Ulster | non | Historique (système avant 1987, 1903–1986). |
| IR | embedded | letters | County Offaly | Leinster | non | Historique (système avant 1987, 1904–1986). |
| DI | embedded | letters | County Roscommon | Connacht | non | Historique (système avant 1987, 1903–1986). |
| EI | embedded | letters | County Sligo | Connacht | non | Historique (système avant 1987, 1903–1986). |
| FI | embedded | letters | County Tipperary North Riding | Munster | non | Historique (système avant 1987, 1903–1986). |
| HI | embedded | letters | County Tipperary South Riding | Munster | non | Historique (système avant 1987, à partir de 1903). |
| GI | embedded | letters | County Tipperary South Riding | Munster | non | Historique (système avant 1987, à partir de 1985). |
| KI | embedded | letters | County Waterford | Munster | non | Historique (système avant 1987, 1904–1986). |
| WI | embedded | letters | Waterford City | Munster | non | Historique (système avant 1987, 1904–1986). |
| LI | embedded | letters | County Westmeath | Leinster | non | Historique (système avant 1987, 1903–1986). |
| MI | embedded | letters | County Wexford | Leinster | non | Historique (système avant 1987, à partir de 1904). |
| ZR | embedded | letters | County Wexford | Leinster | non | Historique (système avant 1987, à partir de 1952). |
| NI | embedded | letters | County Wicklow | Leinster | non | Historique (système avant 1987, 1904–1986). |
| ZV | prefix | letters | Dublin City and County | Leinster | oui | Depuis 1985 Dublin, peut désormais être choisi à l'échelle nationale comme alternative pour les véhicules de plus de 30 ans lorsqu'ils sont immatriculés pour la première fois en Irlande (sans référence régionale). |
