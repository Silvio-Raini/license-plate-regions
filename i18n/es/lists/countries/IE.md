# Irlanda (IE)

- Continente: Europa
- Registros: 91 (31 activos, 60 inactivos)
- Datos: [`IE.json`](../../data/countries/IE.json)
- Notas: [`IE.md`](../../notes/IE.md)
- Fuentes: [`IE.md`](../../sources/IE.md)

## Información adicional

# IE (Irlanda)

91 registros: 31 activos, 60 históricos.

## Sistema actual
- Desde 2013, `261-D-12345` (año, semestre, código, número de serie); antes, a partir de 1987, `87-D-12345`. El código va en el centro (`embedded`).
- 26 códigos actuales. La placa lleva además el nombre en irlandés (en `notes`).
- LK, TN, TS, WD: suprimidos en 2014, pero se siguen asignando a vehículos importados con primera matriculación hasta 2013; por eso `is_active: true`.
- `parent_region` = provincia histórica (Leinster, Munster, Connacht, Ulster).

## Antes de 1987
- 60 códigos históricos según el esquema británico (`IF 1234`, `AIF 123`, `123 AIF`). Posición `embedded`; `prefix` en el caso del código de una letra Z.
- Base: S.I. 14/1958 (oficial), más SI, ZG, ZS, IV, IS, GI, añadidos en 1982–1985 (Wikipedia, dereklehane.ie).
- Los años que figuran en `notes` indican el inicio aproximado.
- Según S.I. 14/1958, ZX corresponde a Kerry (oldclassiccar.co.uk discrepa e indica Kildare).
- Hoy se puede elegir ZV en todo el país para vehículos de más de 30 años (`is_active: true`).

## No incluido
- ZZ (matriculación temporal, sin vinculación geográfica), placas de concesionario, CD.
- Los códigos de Irlanda del Norte figuran en GB.json.

## Fuentes

# Fuentes IE

- https://www.revenue.ie/en/vrt/documents/vrt/registration-number-format.pdf
- https://www.irishstatutebook.ie/eli/1992/si/318
- https://www.irishstatutebook.ie/eli/2013/si/452/made/en
- https://www.irishstatutebook.ie/eli/1958/si/14/made/en/print
- https://en.wikipedia.org/wiki/Vehicle_registration_plates_of_the_Republic_of_Ireland
- https://en.wikipedia.org/wiki/Provinces_of_Ireland
- http://dereklehane.ie/?p=50
- https://www.oldclassiccar.co.uk/registrations/ai.htm
- https://www.oldclassiccar.co.uk/registrations/bi.htm
- https://www.oldclassiccar.co.uk/registrations/ci.htm
- https://www.oldclassiccar.co.uk/registrations/di.htm
- https://www.oldclassiccar.co.uk/registrations/ei.htm
- https://www.oldclassiccar.co.uk/registrations/fi.htm
- https://www.oldclassiccar.co.uk/registrations/hi.htm
- https://www.oldclassiccar.co.uk/registrations/ic.htm
- https://www.oldclassiccar.co.uk/registrations/id.htm
- https://www.oldclassiccar.co.uk/registrations/ie.htm
- https://www.oldclassiccar.co.uk/registrations/if.htm
- https://www.oldclassiccar.co.uk/registrations/ih.htm
- https://www.oldclassiccar.co.uk/registrations/ik.htm
- https://www.oldclassiccar.co.uk/registrations/im.htm
- https://www.oldclassiccar.co.uk/registrations/in.htm
- https://www.oldclassiccar.co.uk/registrations/io.htm
- https://www.oldclassiccar.co.uk/registrations/ip.htm
- https://www.oldclassiccar.co.uk/registrations/ir.htm
- https://www.oldclassiccar.co.uk/registrations/it.htm
- https://www.oldclassiccar.co.uk/registrations/iu.htm
- https://www.oldclassiccar.co.uk/registrations/ix.htm
- https://www.oldclassiccar.co.uk/registrations/iy.htm
- https://www.oldclassiccar.co.uk/registrations/iz.htm
- https://www.oldclassiccar.co.uk/registrations/ki.htm
- https://www.oldclassiccar.co.uk/registrations/li.htm
- https://www.oldclassiccar.co.uk/registrations/mi.htm
- https://www.oldclassiccar.co.uk/registrations/ni.htm
- https://www.oldclassiccar.co.uk/registrations/pi.htm
- https://www.oldclassiccar.co.uk/registrations/ri.htm
- https://www.oldclassiccar.co.uk/registrations/ti.htm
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
- https://www.oldclassiccar.co.uk/registrations/zn.htm
- https://www.oldclassiccar.co.uk/registrations/zo.htm
- https://www.oldclassiccar.co.uk/registrations/zp.htm
- https://www.oldclassiccar.co.uk/registrations/zr.htm
- https://www.oldclassiccar.co.uk/registrations/zt.htm
- https://www.oldclassiccar.co.uk/registrations/zu.htm
- https://www.oldclassiccar.co.uk/registrations/zw.htm
- https://www.oldclassiccar.co.uk/registrations/zx.htm
- https://www.oldclassiccar.co.uk/registrations/zy.htm

## Códigos de matrícula

| Código | Posición | Tipo | Región | Región superior | Activo | Notas |
| --- | --- | --- | --- | --- | --- | --- |
| C | embedded | letters | Cork | Munster | sí | Sistema actual (p. ej. 261-C-123); la placa lleva «Corcaigh». Ciudad y condado. |
| CE | embedded | letters | County Clare | Munster | sí | Sistema actual (p. ej. 261-CE-123); la placa lleva «An Clár». |
| CN | embedded | letters | County Cavan | Ulster | sí | Sistema actual (p. ej. 261-CN-123); la placa lleva «An Cabhán». |
| CW | embedded | letters | County Carlow | Leinster | sí | Sistema actual (p. ej. 261-CW-123); la placa lleva «Ceatharlach». |
| D | embedded | letters | Dublin | Leinster | sí | Sistema actual (p. ej. 261-D-123); la placa lleva «Baile Átha Cliath». Todo Dublín (la ciudad y los tres condados). |
| DL | embedded | letters | County Donegal | Ulster | sí | Sistema actual (p. ej. 261-DL-123); la placa lleva «Dún na nGall». |
| G | embedded | letters | Galway | Connacht | sí | Sistema actual (p. ej. 261-G-123); la placa lleva «Gaillimh». Ciudad y condado. |
| KE | embedded | letters | County Kildare | Leinster | sí | Sistema actual (p. ej. 261-KE-123); la placa lleva «Cill Dara». |
| KK | embedded | letters | County Kilkenny | Leinster | sí | Sistema actual (p. ej. 261-KK-123); la placa lleva «Cill Chainnigh». |
| KY | embedded | letters | County Kerry | Munster | sí | Sistema actual (p. ej. 261-KY-123); la placa lleva «Ciarraí». |
| L | embedded | letters | Limerick | Munster | sí | Sistema actual (p. ej. 261-L-123); la placa lleva «Luimneach». Ciudad y condado desde 2014; hasta 2013, solo Limerick City. |
| LD | embedded | letters | County Longford | Leinster | sí | Sistema actual (p. ej. 261-LD-123); la placa lleva «An Longfort». |
| LH | embedded | letters | County Louth | Leinster | sí | Sistema actual (p. ej. 261-LH-123); la placa lleva «Lú». |
| LM | embedded | letters | County Leitrim | Connacht | sí | Sistema actual (p. ej. 261-LM-123); la placa lleva «Liatroim». |
| LS | embedded | letters | County Laois | Leinster | sí | Sistema actual (p. ej. 261-LS-123); la placa lleva «Laois». |
| MH | embedded | letters | County Meath | Leinster | sí | Sistema actual (p. ej. 261-MH-123); la placa lleva «An Mhí». |
| MN | embedded | letters | County Monaghan | Ulster | sí | Sistema actual (p. ej. 261-MN-123); la placa lleva «Muineachán». |
| MO | embedded | letters | County Mayo | Connacht | sí | Sistema actual (p. ej. 261-MO-123); la placa lleva «Maigh Eo». |
| OY | embedded | letters | County Offaly | Leinster | sí | Sistema actual (p. ej. 261-OY-123); la placa lleva «Uíbh Fhailí». |
| RN | embedded | letters | County Roscommon | Connacht | sí | Sistema actual (p. ej. 261-RN-123); la placa lleva «Ros Comáin». |
| SO | embedded | letters | County Sligo | Connacht | sí | Sistema actual (p. ej. 261-SO-123); la placa lleva «Sligeach». |
| T | embedded | letters | County Tipperary | Munster | sí | Sistema actual (p. ej. 261-T-123); la placa lleva «Tiobraid Árann». Desde 2014; sustituye a TN y TS. |
| W | embedded | letters | Waterford | Munster | sí | Sistema actual (p. ej. 261-W-123); la placa lleva «Port Láirge». Ciudad y condado desde 2014; hasta 2013, solo Waterford City. |
| WH | embedded | letters | County Westmeath | Leinster | sí | Sistema actual (p. ej. 261-WH-123); la placa lleva «An Iarmhí». |
| WW | embedded | letters | County Wicklow | Leinster | sí | Sistema actual (p. ej. 261-WW-123); la placa lleva «Cill Mhantáin». |
| WX | embedded | letters | County Wexford | Leinster | sí | Sistema actual (p. ej. 261-WX-123); la placa lleva «Loch Garman». |
| LK | embedded | letters | County Limerick | Munster | sí | En proceso de retirada (sistema 1987–2013): desde 2014 solo se asigna al matricular vehículos importados con primera matriculación hasta el 31 de diciembre de 2013. |
| TN | embedded | letters | County Tipperary North Riding | Munster | sí | En proceso de retirada (sistema 1987–2013): desde 2014 solo se asigna al matricular vehículos importados con primera matriculación hasta el 31 de diciembre de 2013. |
| TS | embedded | letters | County Tipperary South Riding | Munster | sí | En proceso de retirada (sistema 1987–2013): desde 2014 solo se asigna al matricular vehículos importados con primera matriculación hasta el 31 de diciembre de 2013. |
| WD | embedded | letters | County Waterford | Munster | sí | En proceso de retirada (sistema 1987–2013): desde 2014 solo se asigna al matricular vehículos importados con primera matriculación hasta el 31 de diciembre de 2013. |
| IC | embedded | letters | County Carlow | Leinster | no | Histórico (sistema anterior a 1987, 1903–1986). |
| ID | embedded | letters | County Cavan | Ulster | no | Histórico (sistema anterior a 1987, 1904–1986). |
| IE | embedded | letters | County Clare | Munster | no | Histórico (sistema anterior a 1987, 1904–1986). |
| IF | embedded | letters | County Cork | Munster | no | Histórico (sistema anterior a 1987, desde 1903). |
| ZB | embedded | letters | County Cork | Munster | no | Histórico (sistema anterior a 1987, desde 1935). |
| ZK | embedded | letters | County Cork | Munster | no | Histórico (sistema anterior a 1987, desde 1949). |
| ZT | embedded | letters | County Cork | Munster | no | Histórico (sistema anterior a 1987, desde 1953). |
| PI | embedded | letters | Ciudad de Cork | Munster | no | Histórico (sistema anterior a 1987, desde 1903). |
| ZF | embedded | letters | Ciudad de Cork | Munster | no | Histórico (sistema anterior a 1987, desde 1946). |
| IH | embedded | letters | County Donegal | Ulster | no | Histórico (sistema anterior a 1987, desde 1903). |
| ZP | embedded | letters | County Donegal | Ulster | no | Histórico (sistema anterior a 1987, desde 1952). |
| IK | embedded | letters | County Dublin | Leinster | no | Histórico (sistema anterior a 1987, desde 1903). |
| Z | prefix | letters | County Dublin | Leinster | no | Histórico (sistema anterior a 1987, desde 1927). |
| ZE | embedded | letters | County Dublin | Leinster | no | Histórico (sistema anterior a 1987, desde 1938). |
| RI | embedded | letters | Ciudad de Dublín | Leinster | no | Histórico (sistema anterior a 1987, desde 1903). |
| YI | embedded | letters | Ciudad de Dublín | Leinster | no | Histórico (sistema anterior a 1987, desde 1921). |
| ZI | embedded | letters | Ciudad de Dublín | Leinster | no | Histórico (sistema anterior a 1987, desde 1927). |
| ZA | embedded | letters | Ciudad de Dublín | Leinster | no | Histórico (sistema anterior a 1987, desde 1933). |
| ZC | embedded | letters | Ciudad de Dublín | Leinster | no | Histórico (sistema anterior a 1987, desde 1937). |
| ZD | embedded | letters | Ciudad de Dublín | Leinster | no | Histórico (sistema anterior a 1987, desde 1940). |
| ZH | embedded | letters | Ciudad de Dublín | Leinster | no | Histórico (sistema anterior a 1987, desde 1947). |
| ZJ | embedded | letters | Ciudad de Dublín | Leinster | no | Histórico (sistema anterior a 1987, desde 1949). |
| ZL | embedded | letters | Ciudad de Dublín | Leinster | no | Histórico (sistema anterior a 1987, desde 1950). |
| ZO | embedded | letters | Ciudad y condado de Dublín | Leinster | no | Histórico (sistema anterior a 1987, desde 1952). |
| ZU | embedded | letters | Ciudad y condado de Dublín | Leinster | no | Histórico (sistema anterior a 1987, desde 1953). |
| SI | embedded | letters | Ciudad y condado de Dublín | Leinster | no | Histórico (sistema anterior a 1987, desde 1982). |
| ZG | embedded | letters | Ciudad y condado de Dublín | Leinster | no | Histórico (sistema anterior a 1987, desde 1983). |
| ZS | embedded | letters | Ciudad y condado de Dublín | Leinster | no | Histórico (sistema anterior a 1987, desde 1984). |
| IM | embedded | letters | County Galway | Connacht | no | Histórico (sistema anterior a 1987, desde 1904). |
| ZM | embedded | letters | County Galway | Connacht | no | Histórico (sistema anterior a 1987, desde 1950). |
| IN | embedded | letters | County Kerry | Munster | no | Histórico (sistema anterior a 1987, desde 1903). |
| ZX | embedded | letters | County Kerry | Munster | no | Histórico (sistema anterior a 1987, desde 1954). |
| IO | embedded | letters | County Kildare | Leinster | no | Histórico (sistema anterior a 1987, desde 1903). |
| ZW | embedded | letters | County Kildare | Leinster | no | Histórico (sistema anterior a 1987, desde 1953). |
| IP | embedded | letters | County Kilkenny | Leinster | no | Histórico (sistema anterior a 1987, 1904–1986). |
| CI | embedded | letters | County Laois | Leinster | no | Histórico (sistema anterior a 1987, 1903–1986). |
| IT | embedded | letters | County Leitrim | Connacht | no | Histórico (sistema anterior a 1987, 1903–1986). |
| IU | embedded | letters | County Limerick | Munster | no | Histórico (sistema anterior a 1987, desde 1903). |
| IV | embedded | letters | County Limerick | Munster | no | Histórico (sistema anterior a 1987, desde 1982). |
| TI | embedded | letters | Ciudad de Limerick | Munster | no | Histórico (sistema anterior a 1987, 1904–1986). |
| IX | embedded | letters | County Longford | Leinster | no | Histórico (sistema anterior a 1987, 1903–1986). |
| IY | embedded | letters | County Louth | Leinster | no | Histórico (sistema anterior a 1987, desde 1903). |
| ZY | embedded | letters | County Louth | Leinster | no | Histórico (sistema anterior a 1987, desde 1954). |
| IZ | embedded | letters | County Mayo | Connacht | no | Histórico (sistema anterior a 1987, desde 1904). |
| IS | embedded | letters | County Mayo | Connacht | no | Histórico (sistema anterior a 1987, desde 1983). |
| AI | embedded | letters | County Meath | Leinster | no | Histórico (sistema anterior a 1987, desde 1903). |
| ZN | embedded | letters | County Meath | Leinster | no | Histórico (sistema anterior a 1987, desde 1951). |
| BI | embedded | letters | County Monaghan | Ulster | no | Histórico (sistema anterior a 1987, 1903–1986). |
| IR | embedded | letters | County Offaly | Leinster | no | Histórico (sistema anterior a 1987, 1904–1986). |
| DI | embedded | letters | County Roscommon | Connacht | no | Histórico (sistema anterior a 1987, 1903–1986). |
| EI | embedded | letters | County Sligo | Connacht | no | Histórico (sistema anterior a 1987, 1903–1986). |
| FI | embedded | letters | County Tipperary North Riding | Munster | no | Histórico (sistema anterior a 1987, 1903–1986). |
| HI | embedded | letters | County Tipperary South Riding | Munster | no | Histórico (sistema anterior a 1987, desde 1903). |
| GI | embedded | letters | County Tipperary South Riding | Munster | no | Histórico (sistema anterior a 1987, desde 1985). |
| KI | embedded | letters | County Waterford | Munster | no | Histórico (sistema anterior a 1987, 1904–1986). |
| WI | embedded | letters | Ciudad de Waterford | Munster | no | Histórico (sistema anterior a 1987, 1904–1986). |
| LI | embedded | letters | County Westmeath | Leinster | no | Histórico (sistema anterior a 1987, 1903–1986). |
| MI | embedded | letters | County Wexford | Leinster | no | Histórico (sistema anterior a 1987, desde 1904). |
| ZR | embedded | letters | County Wexford | Leinster | no | Histórico (sistema anterior a 1987, desde 1952). |
| NI | embedded | letters | County Wicklow | Leinster | no | Histórico (sistema anterior a 1987, 1904–1986). |
| ZV | prefix | letters | Ciudad y condado de Dublín | Leinster | sí | Dublín desde 1985; hoy se puede elegir en todo el país como alternativa para vehículos de más de 30 años en su primera matriculación en Irlanda (sin significado regional). |
