# Reino Unido (GB)

- Continente: Europa
- Registros: 471 (441 activos, 30 inactivos)
- Datos: [`GB.json`](../../data/countries/GB.json)
- Notas: [`GB.md`](../../notes/GB.md)
- Fuentes: [`GB.md`](../../sources/GB.md)

## Información adicional

# GB (Gran Bretaña e Irlanda del Norte)

471 registros: 441 activos, 30 históricos.

## Gran Bretaña (433 códigos actuales + 4 históricos)
- Formato desde septiembre de 2001: `AB12 CDE`. Las dos primeras letras indican la región y el distrito de matriculación (`prefix`), el número indica el periodo y el resto es aleatorio.
- La asignación sigue el folleto INF104 de la DVLA (apartado 05). `region_name` = ubicación según la DVLA, `parent_region` = región de la letra inicial (K no tiene nombre).
- Las oficinas de la DVLA cerraron en 2013; los códigos siguen vigentes como indicación de la región.
- No asignados y, por tanto, no incluidos: FO, FU, NF, MN (reservado para Isle of Man). I, Q y Z nunca aparecen en los códigos.
- 21 códigos están reservados exclusivamente para las ventas especiales de la DVLA (marcados en `notes`; fuente no oficial).
- TF, TJ, TK, TN: solo el periodo 07 (2007), `is_active: false`. TN está documentado por la BBC; TF/TJ/TK, solo por Wikipedia.
- SU: INF104 lo asigna a Aberdeen y Wikipedia lo recoge como código de venta especial.
- YU: INF104 lo asigna a Beverley y la tabla de Wikipedia a Sheffield. Se ha seguido INF104.

## Irlanda del Norte (34 códigos)
- Formato `ABZ 1234`: las letras 2 y 3 indican el condado o la ciudad (`embedded`); la primera es una letra de serie. Formas más antiguas: `XZ 1234` y `1234 XZ`.
- Activo = serie que se asigna actualmente: IG, MZ, RZ, SZ, VI, VZ, XZ, YZ (datos de Wikipedia de noviembre de 2026). Todas las demás están cerradas. Las placas se pueden seguir transfiriendo.
- TZ, UZ, WZ: figuran como Belfast. La reasignación que, según Wikipedia, se produjo en 2025 (Downpatrick, Ballymena, Armagh) no está documentada oficialmente.
- No se ha encontrado ninguna lista oficial de los códigos NI. Documentados por Wikipedia y oldclassiccar.co.uk (IG y VI: Wikipedia y otros sitios web especializados).

## No incluido / lagunas
- Códigos británicos de los sistemas anteriores a 2001 (sin fecha, sufijo, prefijo) que siguen apareciendo en vehículos antiguos. El encargo indicaba el sistema actual; pueden entregarse más adelante.
- Códigos especiales sin vinculación geográfica: XA–XF (exportación), Q, LTZ como serie propia, QNI.
- Se ha informado de la existencia de TP07, pero no está documentado y falta.

## Fuentes

# Fuentes GB

- https://assets.publishing.service.gov.uk/media/6694e379fc8e12ac3edafc60/inf104-vehicle-registration-numbers-and-number-plates.pdf
- https://www.gov.uk/government/publications/vehicle-registration-numbers-and-number-plates
- https://en.wikipedia.org/wiki/Vehicle_registration_plates_of_the_United_Kingdom
- https://en.wikipedia.org/wiki/Vehicle_registration_plates_of_Northern_Ireland
- https://ukvehicleaudit.co.uk/number-plates/area-codes
- https://diamondgeezer.blogspot.com/2025/10/numberplate-update.html
- http://news.bbc.co.uk/2/hi/uk_news/scotland/edinburgh_and_east/6897494.stm
- https://www.privateplates.co.uk/guides/number-plate-area-codes
- https://www.privateplates.co.uk/number-plates/ni
- https://www.irishtimes.com/life-and-style/motors/il-plates-bow-out-after-a-century-1.1137733
- https://www.acereg.com/articles/ni-county-codes-in-alphabetical-order
- https://www.oldclassiccar.co.uk/registrations/az.htm
- https://www.oldclassiccar.co.uk/registrations/bz.htm
- https://www.oldclassiccar.co.uk/registrations/cz.htm
- https://www.oldclassiccar.co.uk/registrations/dz.htm
- https://www.oldclassiccar.co.uk/registrations/ez.htm
- https://www.oldclassiccar.co.uk/registrations/fz.htm
- https://www.oldclassiccar.co.uk/registrations/gz.htm
- https://www.oldclassiccar.co.uk/registrations/hz.htm
- https://www.oldclassiccar.co.uk/registrations/ia.htm
- https://www.oldclassiccar.co.uk/registrations/ib.htm
- https://www.oldclassiccar.co.uk/registrations/ij.htm
- https://www.oldclassiccar.co.uk/registrations/il.htm
- https://www.oldclassiccar.co.uk/registrations/iw.htm
- https://www.oldclassiccar.co.uk/registrations/ji.htm
- https://www.oldclassiccar.co.uk/registrations/jz.htm
- https://www.oldclassiccar.co.uk/registrations/kz.htm
- https://www.oldclassiccar.co.uk/registrations/lz.htm
- https://www.oldclassiccar.co.uk/registrations/mz.htm
- https://www.oldclassiccar.co.uk/registrations/nz.htm
- https://www.oldclassiccar.co.uk/registrations/oi.htm
- https://www.oldclassiccar.co.uk/registrations/oz.htm
- https://www.oldclassiccar.co.uk/registrations/pz.htm
- https://www.oldclassiccar.co.uk/registrations/rz.htm
- https://www.oldclassiccar.co.uk/registrations/sz.htm
- https://www.oldclassiccar.co.uk/registrations/tz.htm
- https://www.oldclassiccar.co.uk/registrations/ui.htm
- https://www.oldclassiccar.co.uk/registrations/uz.htm
- https://www.oldclassiccar.co.uk/registrations/vz.htm
- https://www.oldclassiccar.co.uk/registrations/wz.htm
- https://www.oldclassiccar.co.uk/registrations/xi.htm
- https://www.oldclassiccar.co.uk/registrations/xz.htm
- https://www.oldclassiccar.co.uk/registrations/yz.htm

## Códigos de matrícula

| Código | Posición | Tipo | Región | Región superior | Activo | Notas |
| --- | --- | --- | --- | --- | --- | --- |
| AA | prefix | letters | Peterborough | Anglia | sí | Sistema actual desde septiembre de 2001 (p. ej. AA26 ABC). |
| AB | prefix | letters | Peterborough | Anglia | sí | Sistema actual desde septiembre de 2001 (p. ej. AB26 ABC). |
| AC | prefix | letters | Peterborough | Anglia | sí | Sistema actual desde septiembre de 2001 (p. ej. AC26 ABC). |
| AD | prefix | letters | Peterborough | Anglia | sí | Sistema actual desde septiembre de 2001 (p. ej. AD26 ABC). |
| AE | prefix | letters | Peterborough | Anglia | sí | Sistema actual desde septiembre de 2001 (p. ej. AE26 ABC). |
| AF | prefix | letters | Peterborough | Anglia | sí | Sistema actual desde septiembre de 2001 (p. ej. AF26 ABC). |
| AG | prefix | letters | Peterborough | Anglia | sí | Sistema actual desde septiembre de 2001 (p. ej. AG26 ABC). |
| AH | prefix | letters | Peterborough | Anglia | sí | Sistema actual desde septiembre de 2001 (p. ej. AH26 ABC). No se asigna a los concesionarios por la vía ordinaria, sino que está reservado para la venta especial de la DVLA (placas personalizadas). |
| AJ | prefix | letters | Peterborough | Anglia | sí | Sistema actual desde septiembre de 2001 (p. ej. AJ26 ABC). |
| AK | prefix | letters | Peterborough | Anglia | sí | Sistema actual desde septiembre de 2001 (p. ej. AK26 ABC). |
| AL | prefix | letters | Peterborough | Anglia | sí | Sistema actual desde septiembre de 2001 (p. ej. AL26 ABC). No se asigna a los concesionarios por la vía ordinaria, sino que está reservado para la venta especial de la DVLA (placas personalizadas). |
| AM | prefix | letters | Peterborough | Anglia | sí | Sistema actual desde septiembre de 2001 (p. ej. AM26 ABC). |
| AN | prefix | letters | Peterborough | Anglia | sí | Sistema actual desde septiembre de 2001 (p. ej. AN26 ABC). |
| AO | prefix | letters | Norwich | Anglia | sí | Sistema actual desde septiembre de 2001 (p. ej. AO26 ABC). |
| AP | prefix | letters | Norwich | Anglia | sí | Sistema actual desde septiembre de 2001 (p. ej. AP26 ABC). |
| AR | prefix | letters | Norwich | Anglia | sí | Sistema actual desde septiembre de 2001 (p. ej. AR26 ABC). |
| AS | prefix | letters | Norwich | Anglia | sí | Sistema actual desde septiembre de 2001 (p. ej. AS26 ABC). |
| AT | prefix | letters | Norwich | Anglia | sí | Sistema actual desde septiembre de 2001 (p. ej. AT26 ABC). |
| AU | prefix | letters | Norwich | Anglia | sí | Sistema actual desde septiembre de 2001 (p. ej. AU26 ABC). |
| AV | prefix | letters | Ipswich | Anglia | sí | Sistema actual desde septiembre de 2001 (p. ej. AV26 ABC). |
| AW | prefix | letters | Ipswich | Anglia | sí | Sistema actual desde septiembre de 2001 (p. ej. AW26 ABC). |
| AX | prefix | letters | Ipswich | Anglia | sí | Sistema actual desde septiembre de 2001 (p. ej. AX26 ABC). |
| AY | prefix | letters | Ipswich | Anglia | sí | Sistema actual desde septiembre de 2001 (p. ej. AY26 ABC). |
| BA | prefix | letters | Birmingham | Birmingham | sí | Sistema actual desde septiembre de 2001 (p. ej. BA26 ABC). |
| BB | prefix | letters | Birmingham | Birmingham | sí | Sistema actual desde septiembre de 2001 (p. ej. BB26 ABC). |
| BC | prefix | letters | Birmingham | Birmingham | sí | Sistema actual desde septiembre de 2001 (p. ej. BC26 ABC). |
| BD | prefix | letters | Birmingham | Birmingham | sí | Sistema actual desde septiembre de 2001 (p. ej. BD26 ABC). |
| BE | prefix | letters | Birmingham | Birmingham | sí | Sistema actual desde septiembre de 2001 (p. ej. BE26 ABC). |
| BF | prefix | letters | Birmingham | Birmingham | sí | Sistema actual desde septiembre de 2001 (p. ej. BF26 ABC). |
| BG | prefix | letters | Birmingham | Birmingham | sí | Sistema actual desde septiembre de 2001 (p. ej. BG26 ABC). |
| BH | prefix | letters | Birmingham | Birmingham | sí | Sistema actual desde septiembre de 2001 (p. ej. BH26 ABC). |
| BJ | prefix | letters | Birmingham | Birmingham | sí | Sistema actual desde septiembre de 2001 (p. ej. BJ26 ABC). |
| BK | prefix | letters | Birmingham | Birmingham | sí | Sistema actual desde septiembre de 2001 (p. ej. BK26 ABC). |
| BL | prefix | letters | Birmingham | Birmingham | sí | Sistema actual desde septiembre de 2001 (p. ej. BL26 ABC). |
| BM | prefix | letters | Birmingham | Birmingham | sí | Sistema actual desde septiembre de 2001 (p. ej. BM26 ABC). |
| BN | prefix | letters | Birmingham | Birmingham | sí | Sistema actual desde septiembre de 2001 (p. ej. BN26 ABC). |
| BO | prefix | letters | Birmingham | Birmingham | sí | Sistema actual desde septiembre de 2001 (p. ej. BO26 ABC). |
| BP | prefix | letters | Birmingham | Birmingham | sí | Sistema actual desde septiembre de 2001 (p. ej. BP26 ABC). |
| BR | prefix | letters | Birmingham | Birmingham | sí | Sistema actual desde septiembre de 2001 (p. ej. BR26 ABC). |
| BS | prefix | letters | Birmingham | Birmingham | sí | Sistema actual desde septiembre de 2001 (p. ej. BS26 ABC). |
| BT | prefix | letters | Birmingham | Birmingham | sí | Sistema actual desde septiembre de 2001 (p. ej. BT26 ABC). |
| BU | prefix | letters | Birmingham | Birmingham | sí | Sistema actual desde septiembre de 2001 (p. ej. BU26 ABC). |
| BV | prefix | letters | Birmingham | Birmingham | sí | Sistema actual desde septiembre de 2001 (p. ej. BV26 ABC). |
| BW | prefix | letters | Birmingham | Birmingham | sí | Sistema actual desde septiembre de 2001 (p. ej. BW26 ABC). |
| BX | prefix | letters | Birmingham | Birmingham | sí | Sistema actual desde septiembre de 2001 (p. ej. BX26 ABC). |
| BY | prefix | letters | Birmingham | Birmingham | sí | Sistema actual desde septiembre de 2001 (p. ej. BY26 ABC). No se asigna a los concesionarios por la vía ordinaria, sino que está reservado para la venta especial de la DVLA (placas personalizadas). |
| CA | prefix | letters | Cardiff | Cymru | sí | Sistema actual desde septiembre de 2001 (p. ej. CA26 ABC). |
| CB | prefix | letters | Cardiff | Cymru | sí | Sistema actual desde septiembre de 2001 (p. ej. CB26 ABC). |
| CC | prefix | letters | Cardiff | Cymru | sí | Sistema actual desde septiembre de 2001 (p. ej. CC26 ABC). |
| CD | prefix | letters | Cardiff | Cymru | sí | Sistema actual desde septiembre de 2001 (p. ej. CD26 ABC). |
| CE | prefix | letters | Cardiff | Cymru | sí | Sistema actual desde septiembre de 2001 (p. ej. CE26 ABC). |
| CF | prefix | letters | Cardiff | Cymru | sí | Sistema actual desde septiembre de 2001 (p. ej. CF26 ABC). |
| CG | prefix | letters | Cardiff | Cymru | sí | Sistema actual desde septiembre de 2001 (p. ej. CG26 ABC). |
| CH | prefix | letters | Cardiff | Cymru | sí | Sistema actual desde septiembre de 2001 (p. ej. CH26 ABC). |
| CJ | prefix | letters | Cardiff | Cymru | sí | Sistema actual desde septiembre de 2001 (p. ej. CJ26 ABC). |
| CK | prefix | letters | Cardiff | Cymru | sí | Sistema actual desde septiembre de 2001 (p. ej. CK26 ABC). |
| CL | prefix | letters | Cardiff | Cymru | sí | Sistema actual desde septiembre de 2001 (p. ej. CL26 ABC). |
| CM | prefix | letters | Cardiff | Cymru | sí | Sistema actual desde septiembre de 2001 (p. ej. CM26 ABC). |
| CN | prefix | letters | Cardiff | Cymru | sí | Sistema actual desde septiembre de 2001 (p. ej. CN26 ABC). |
| CO | prefix | letters | Cardiff | Cymru | sí | Sistema actual desde septiembre de 2001 (p. ej. CO26 ABC). |
| CP | prefix | letters | Swansea | Cymru | sí | Sistema actual desde septiembre de 2001 (p. ej. CP26 ABC). |
| CR | prefix | letters | Swansea | Cymru | sí | Sistema actual desde septiembre de 2001 (p. ej. CR26 ABC). |
| CS | prefix | letters | Swansea | Cymru | sí | Sistema actual desde septiembre de 2001 (p. ej. CS26 ABC). |
| CT | prefix | letters | Swansea | Cymru | sí | Sistema actual desde septiembre de 2001 (p. ej. CT26 ABC). |
| CU | prefix | letters | Swansea | Cymru | sí | Sistema actual desde septiembre de 2001 (p. ej. CU26 ABC). |
| CV | prefix | letters | Swansea | Cymru | sí | Sistema actual desde septiembre de 2001 (p. ej. CV26 ABC). |
| CW | prefix | letters | Bangor | Cymru | sí | Sistema actual desde septiembre de 2001 (p. ej. CW26 ABC). |
| CX | prefix | letters | Bangor | Cymru | sí | Sistema actual desde septiembre de 2001 (p. ej. CX26 ABC). |
| CY | prefix | letters | Bangor | Cymru | sí | Sistema actual desde septiembre de 2001 (p. ej. CY26 ABC). |
| DA | prefix | letters | Chester | De Deeside a Shrewsbury | sí | Sistema actual desde septiembre de 2001 (p. ej. DA26 ABC). |
| DB | prefix | letters | Chester | De Deeside a Shrewsbury | sí | Sistema actual desde septiembre de 2001 (p. ej. DB26 ABC). |
| DC | prefix | letters | Chester | De Deeside a Shrewsbury | sí | Sistema actual desde septiembre de 2001 (p. ej. DC26 ABC). |
| DD | prefix | letters | Chester | De Deeside a Shrewsbury | sí | Sistema actual desde septiembre de 2001 (p. ej. DD26 ABC). |
| DE | prefix | letters | Chester | De Deeside a Shrewsbury | sí | Sistema actual desde septiembre de 2001 (p. ej. DE26 ABC). |
| DF | prefix | letters | Chester | De Deeside a Shrewsbury | sí | Sistema actual desde septiembre de 2001 (p. ej. DF26 ABC). |
| DG | prefix | letters | Chester | De Deeside a Shrewsbury | sí | Sistema actual desde septiembre de 2001 (p. ej. DG26 ABC). |
| DH | prefix | letters | Chester | De Deeside a Shrewsbury | sí | Sistema actual desde septiembre de 2001 (p. ej. DH26 ABC). |
| DJ | prefix | letters | Chester | De Deeside a Shrewsbury | sí | Sistema actual desde septiembre de 2001 (p. ej. DJ26 ABC). |
| DK | prefix | letters | Chester | De Deeside a Shrewsbury | sí | Sistema actual desde septiembre de 2001 (p. ej. DK26 ABC). |
| DL | prefix | letters | Shrewsbury | De Deeside a Shrewsbury | sí | Sistema actual desde septiembre de 2001 (p. ej. DL26 ABC). |
| DM | prefix | letters | Shrewsbury | De Deeside a Shrewsbury | sí | Sistema actual desde septiembre de 2001 (p. ej. DM26 ABC). |
| DN | prefix | letters | Shrewsbury | De Deeside a Shrewsbury | sí | Sistema actual desde septiembre de 2001 (p. ej. DN26 ABC). |
| DO | prefix | letters | Shrewsbury | De Deeside a Shrewsbury | sí | Sistema actual desde septiembre de 2001 (p. ej. DO26 ABC). |
| DP | prefix | letters | Shrewsbury | De Deeside a Shrewsbury | sí | Sistema actual desde septiembre de 2001 (p. ej. DP26 ABC). |
| DR | prefix | letters | Shrewsbury | De Deeside a Shrewsbury | sí | Sistema actual desde septiembre de 2001 (p. ej. DR26 ABC). No se asigna a los concesionarios por la vía ordinaria, sino que está reservado para la venta especial de la DVLA (placas personalizadas). |
| DS | prefix | letters | Shrewsbury | De Deeside a Shrewsbury | sí | Sistema actual desde septiembre de 2001 (p. ej. DS26 ABC). |
| DT | prefix | letters | Shrewsbury | De Deeside a Shrewsbury | sí | Sistema actual desde septiembre de 2001 (p. ej. DT26 ABC). |
| DU | prefix | letters | Shrewsbury | De Deeside a Shrewsbury | sí | Sistema actual desde septiembre de 2001 (p. ej. DU26 ABC). |
| DV | prefix | letters | Shrewsbury | De Deeside a Shrewsbury | sí | Sistema actual desde septiembre de 2001 (p. ej. DV26 ABC). |
| DW | prefix | letters | Shrewsbury | De Deeside a Shrewsbury | sí | Sistema actual desde septiembre de 2001 (p. ej. DW26 ABC). |
| DX | prefix | letters | Shrewsbury | De Deeside a Shrewsbury | sí | Sistema actual desde septiembre de 2001 (p. ej. DX26 ABC). |
| DY | prefix | letters | Shrewsbury | De Deeside a Shrewsbury | sí | Sistema actual desde septiembre de 2001 (p. ej. DY26 ABC). |
| EA | prefix | letters | Chelmsford | Essex | sí | Sistema actual desde septiembre de 2001 (p. ej. EA26 ABC). |
| EB | prefix | letters | Chelmsford | Essex | sí | Sistema actual desde septiembre de 2001 (p. ej. EB26 ABC). |
| EC | prefix | letters | Chelmsford | Essex | sí | Sistema actual desde septiembre de 2001 (p. ej. EC26 ABC). |
| ED | prefix | letters | Chelmsford | Essex | sí | Sistema actual desde septiembre de 2001 (p. ej. ED26 ABC). No se asigna a los concesionarios por la vía ordinaria, sino que está reservado para la venta especial de la DVLA (placas personalizadas). |
| EE | prefix | letters | Chelmsford | Essex | sí | Sistema actual desde septiembre de 2001 (p. ej. EE26 ABC). |
| EF | prefix | letters | Chelmsford | Essex | sí | Sistema actual desde septiembre de 2001 (p. ej. EF26 ABC). |
| EG | prefix | letters | Chelmsford | Essex | sí | Sistema actual desde septiembre de 2001 (p. ej. EG26 ABC). |
| EH | prefix | letters | Chelmsford | Essex | sí | Sistema actual desde septiembre de 2001 (p. ej. EH26 ABC). No se asigna a los concesionarios por la vía ordinaria, sino que está reservado para la venta especial de la DVLA (placas personalizadas). |
| EJ | prefix | letters | Chelmsford | Essex | sí | Sistema actual desde septiembre de 2001 (p. ej. EJ26 ABC). |
| EK | prefix | letters | Chelmsford | Essex | sí | Sistema actual desde septiembre de 2001 (p. ej. EK26 ABC). |
| EL | prefix | letters | Chelmsford | Essex | sí | Sistema actual desde septiembre de 2001 (p. ej. EL26 ABC). |
| EM | prefix | letters | Chelmsford | Essex | sí | Sistema actual desde septiembre de 2001 (p. ej. EM26 ABC). |
| EN | prefix | letters | Chelmsford | Essex | sí | Sistema actual desde septiembre de 2001 (p. ej. EN26 ABC). |
| EO | prefix | letters | Chelmsford | Essex | sí | Sistema actual desde septiembre de 2001 (p. ej. EO26 ABC). |
| EP | prefix | letters | Chelmsford | Essex | sí | Sistema actual desde septiembre de 2001 (p. ej. EP26 ABC). |
| ER | prefix | letters | Chelmsford | Essex | sí | Sistema actual desde septiembre de 2001 (p. ej. ER26 ABC). |
| ES | prefix | letters | Chelmsford | Essex | sí | Sistema actual desde septiembre de 2001 (p. ej. ES26 ABC). |
| ET | prefix | letters | Chelmsford | Essex | sí | Sistema actual desde septiembre de 2001 (p. ej. ET26 ABC). |
| EU | prefix | letters | Chelmsford | Essex | sí | Sistema actual desde septiembre de 2001 (p. ej. EU26 ABC). |
| EV | prefix | letters | Chelmsford | Essex | sí | Sistema actual desde septiembre de 2001 (p. ej. EV26 ABC). |
| EW | prefix | letters | Chelmsford | Essex | sí | Sistema actual desde septiembre de 2001 (p. ej. EW26 ABC). |
| EX | prefix | letters | Chelmsford | Essex | sí | Sistema actual desde septiembre de 2001 (p. ej. EX26 ABC). |
| EY | prefix | letters | Chelmsford | Essex | sí | Sistema actual desde septiembre de 2001 (p. ej. EY26 ABC). |
| FA | prefix | letters | Nottingham | Bosque y Fens | sí | Sistema actual desde septiembre de 2001 (p. ej. FA26 ABC). |
| FB | prefix | letters | Nottingham | Bosque y Fens | sí | Sistema actual desde septiembre de 2001 (p. ej. FB26 ABC). |
| FC | prefix | letters | Nottingham | Bosque y Fens | sí | Sistema actual desde septiembre de 2001 (p. ej. FC26 ABC). |
| FD | prefix | letters | Nottingham | Bosque y Fens | sí | Sistema actual desde septiembre de 2001 (p. ej. FD26 ABC). |
| FE | prefix | letters | Nottingham | Bosque y Fens | sí | Sistema actual desde septiembre de 2001 (p. ej. FE26 ABC). |
| FF | prefix | letters | Nottingham | Bosque y Fens | sí | Sistema actual desde septiembre de 2001 (p. ej. FF26 ABC). |
| FG | prefix | letters | Nottingham | Bosque y Fens | sí | Sistema actual desde septiembre de 2001 (p. ej. FG26 ABC). |
| FH | prefix | letters | Nottingham | Bosque y Fens | sí | Sistema actual desde septiembre de 2001 (p. ej. FH26 ABC). |
| FJ | prefix | letters | Nottingham | Bosque y Fens | sí | Sistema actual desde septiembre de 2001 (p. ej. FJ26 ABC). |
| FK | prefix | letters | Nottingham | Bosque y Fens | sí | Sistema actual desde septiembre de 2001 (p. ej. FK26 ABC). |
| FL | prefix | letters | Nottingham | Bosque y Fens | sí | Sistema actual desde septiembre de 2001 (p. ej. FL26 ABC). |
| FM | prefix | letters | Nottingham | Bosque y Fens | sí | Sistema actual desde septiembre de 2001 (p. ej. FM26 ABC). |
| FN | prefix | letters | Nottingham | Bosque y Fens | sí | Sistema actual desde septiembre de 2001 (p. ej. FN26 ABC). |
| FP | prefix | letters | Nottingham | Bosque y Fens | sí | Sistema actual desde septiembre de 2001 (p. ej. FP26 ABC). |
| FR | prefix | letters | Lincoln | Bosque y Fens | sí | Sistema actual desde septiembre de 2001 (p. ej. FR26 ABC). |
| FS | prefix | letters | Lincoln | Bosque y Fens | sí | Sistema actual desde septiembre de 2001 (p. ej. FS26 ABC). |
| FT | prefix | letters | Lincoln | Bosque y Fens | sí | Sistema actual desde septiembre de 2001 (p. ej. FT26 ABC). |
| FV | prefix | letters | Lincoln | Bosque y Fens | sí | Sistema actual desde septiembre de 2001 (p. ej. FV26 ABC). |
| FW | prefix | letters | Lincoln | Bosque y Fens | sí | Sistema actual desde septiembre de 2001 (p. ej. FW26 ABC). |
| FX | prefix | letters | Lincoln | Bosque y Fens | sí | Sistema actual desde septiembre de 2001 (p. ej. FX26 ABC). |
| FY | prefix | letters | Lincoln | Bosque y Fens | sí | Sistema actual desde septiembre de 2001 (p. ej. FY26 ABC). |
| GA | prefix | letters | Maidstone | Jardín de Inglaterra | sí | Sistema actual desde septiembre de 2001 (p. ej. GA26 ABC). |
| GB | prefix | letters | Maidstone | Jardín de Inglaterra | sí | Sistema actual desde septiembre de 2001 (p. ej. GB26 ABC). |
| GC | prefix | letters | Maidstone | Jardín de Inglaterra | sí | Sistema actual desde septiembre de 2001 (p. ej. GC26 ABC). |
| GD | prefix | letters | Maidstone | Jardín de Inglaterra | sí | Sistema actual desde septiembre de 2001 (p. ej. GD26 ABC). |
| GE | prefix | letters | Maidstone | Jardín de Inglaterra | sí | Sistema actual desde septiembre de 2001 (p. ej. GE26 ABC). |
| GF | prefix | letters | Maidstone | Jardín de Inglaterra | sí | Sistema actual desde septiembre de 2001 (p. ej. GF26 ABC). |
| GG | prefix | letters | Maidstone | Jardín de Inglaterra | sí | Sistema actual desde septiembre de 2001 (p. ej. GG26 ABC). |
| GH | prefix | letters | Maidstone | Jardín de Inglaterra | sí | Sistema actual desde septiembre de 2001 (p. ej. GH26 ABC). |
| GJ | prefix | letters | Maidstone | Jardín de Inglaterra | sí | Sistema actual desde septiembre de 2001 (p. ej. GJ26 ABC). |
| GK | prefix | letters | Maidstone | Jardín de Inglaterra | sí | Sistema actual desde septiembre de 2001 (p. ej. GK26 ABC). |
| GL | prefix | letters | Maidstone | Jardín de Inglaterra | sí | Sistema actual desde septiembre de 2001 (p. ej. GL26 ABC). |
| GM | prefix | letters | Maidstone | Jardín de Inglaterra | sí | Sistema actual desde septiembre de 2001 (p. ej. GM26 ABC). |
| GN | prefix | letters | Maidstone | Jardín de Inglaterra | sí | Sistema actual desde septiembre de 2001 (p. ej. GN26 ABC). |
| GO | prefix | letters | Maidstone | Jardín de Inglaterra | sí | Sistema actual desde septiembre de 2001 (p. ej. GO26 ABC). No se asigna a los concesionarios por la vía ordinaria, sino que está reservado para la venta especial de la DVLA (placas personalizadas). |
| GP | prefix | letters | Brighton | Jardín de Inglaterra | sí | Sistema actual desde septiembre de 2001 (p. ej. GP26 ABC). |
| GR | prefix | letters | Brighton | Jardín de Inglaterra | sí | Sistema actual desde septiembre de 2001 (p. ej. GR26 ABC). |
| GS | prefix | letters | Brighton | Jardín de Inglaterra | sí | Sistema actual desde septiembre de 2001 (p. ej. GS26 ABC). |
| GT | prefix | letters | Brighton | Jardín de Inglaterra | sí | Sistema actual desde septiembre de 2001 (p. ej. GT26 ABC). |
| GU | prefix | letters | Brighton | Jardín de Inglaterra | sí | Sistema actual desde septiembre de 2001 (p. ej. GU26 ABC). |
| GV | prefix | letters | Brighton | Jardín de Inglaterra | sí | Sistema actual desde septiembre de 2001 (p. ej. GV26 ABC). |
| GW | prefix | letters | Brighton | Jardín de Inglaterra | sí | Sistema actual desde septiembre de 2001 (p. ej. GW26 ABC). |
| GX | prefix | letters | Brighton | Jardín de Inglaterra | sí | Sistema actual desde septiembre de 2001 (p. ej. GX26 ABC). |
| GY | prefix | letters | Brighton | Jardín de Inglaterra | sí | Sistema actual desde septiembre de 2001 (p. ej. GY26 ABC). |
| HA | prefix | letters | Bournemouth | Hampshire y Dorset | sí | Sistema actual desde septiembre de 2001 (p. ej. HA26 ABC). |
| HB | prefix | letters | Bournemouth | Hampshire y Dorset | sí | Sistema actual desde septiembre de 2001 (p. ej. HB26 ABC). |
| HC | prefix | letters | Bournemouth | Hampshire y Dorset | sí | Sistema actual desde septiembre de 2001 (p. ej. HC26 ABC). |
| HD | prefix | letters | Bournemouth | Hampshire y Dorset | sí | Sistema actual desde septiembre de 2001 (p. ej. HD26 ABC). |
| HE | prefix | letters | Bournemouth | Hampshire y Dorset | sí | Sistema actual desde septiembre de 2001 (p. ej. HE26 ABC). |
| HF | prefix | letters | Bournemouth | Hampshire y Dorset | sí | Sistema actual desde septiembre de 2001 (p. ej. HF26 ABC). |
| HG | prefix | letters | Bournemouth | Hampshire y Dorset | sí | Sistema actual desde septiembre de 2001 (p. ej. HG26 ABC). |
| HH | prefix | letters | Bournemouth | Hampshire y Dorset | sí | Sistema actual desde septiembre de 2001 (p. ej. HH26 ABC). |
| HJ | prefix | letters | Bournemouth | Hampshire y Dorset | sí | Sistema actual desde septiembre de 2001 (p. ej. HJ26 ABC). |
| HK | prefix | letters | Portsmouth | Hampshire y Dorset | sí | Sistema actual desde septiembre de 2001 (p. ej. HK26 ABC). |
| HL | prefix | letters | Portsmouth | Hampshire y Dorset | sí | Sistema actual desde septiembre de 2001 (p. ej. HL26 ABC). |
| HM | prefix | letters | Portsmouth | Hampshire y Dorset | sí | Sistema actual desde septiembre de 2001 (p. ej. HM26 ABC). |
| HN | prefix | letters | Portsmouth | Hampshire y Dorset | sí | Sistema actual desde septiembre de 2001 (p. ej. HN26 ABC). |
| HO | prefix | letters | Portsmouth | Hampshire y Dorset | sí | Sistema actual desde septiembre de 2001 (p. ej. HO26 ABC). No se asigna a los concesionarios por la vía ordinaria, sino que está reservado para la venta especial de la DVLA (placas personalizadas). |
| HP | prefix | letters | Portsmouth | Hampshire y Dorset | sí | Sistema actual desde septiembre de 2001 (p. ej. HP26 ABC). |
| HR | prefix | letters | Portsmouth | Hampshire y Dorset | sí | Sistema actual desde septiembre de 2001 (p. ej. HR26 ABC). |
| HS | prefix | letters | Portsmouth | Hampshire y Dorset | sí | Sistema actual desde septiembre de 2001 (p. ej. HS26 ABC). |
| HT | prefix | letters | Portsmouth | Hampshire y Dorset | sí | Sistema actual desde septiembre de 2001 (p. ej. HT26 ABC). |
| HU | prefix | letters | Portsmouth | Hampshire y Dorset | sí | Sistema actual desde septiembre de 2001 (p. ej. HU26 ABC). |
| HV | prefix | letters | Portsmouth | Hampshire y Dorset | sí | Sistema actual desde septiembre de 2001 (p. ej. HV26 ABC). |
| HX | prefix | letters | Portsmouth | Hampshire y Dorset | sí | Sistema actual desde septiembre de 2001 (p. ej. HX26 ABC). |
| HY | prefix | letters | Portsmouth | Hampshire y Dorset | sí | Sistema actual desde septiembre de 2001 (p. ej. HY26 ABC). |
| HW | prefix | letters | Isla de Wight | Hampshire y Dorset | sí | Sistema actual desde septiembre de 2001 (p. ej. HW26 ABC). Exclusivamente para residentes de Isle of Wight (expedido a través de Portsmouth). |
| KA | prefix | letters | Borehamwood | Reino Unido | sí | Sistema actual desde septiembre de 2001 (p. ej. KA26 ABC). No existe un nombre de región oficial para la letra inicial K. |
| KB | prefix | letters | Borehamwood | Reino Unido | sí | Sistema actual desde septiembre de 2001 (p. ej. KB26 ABC). No existe un nombre de región oficial para la letra inicial K. |
| KC | prefix | letters | Borehamwood | Reino Unido | sí | Sistema actual desde septiembre de 2001 (p. ej. KC26 ABC). No existe un nombre de región oficial para la letra inicial K. |
| KD | prefix | letters | Borehamwood | Reino Unido | sí | Sistema actual desde septiembre de 2001 (p. ej. KD26 ABC). No existe un nombre de región oficial para la letra inicial K. |
| KE | prefix | letters | Borehamwood | Reino Unido | sí | Sistema actual desde septiembre de 2001 (p. ej. KE26 ABC). No existe un nombre de región oficial para la letra inicial K. |
| KF | prefix | letters | Borehamwood | Reino Unido | sí | Sistema actual desde septiembre de 2001 (p. ej. KF26 ABC). No existe un nombre de región oficial para la letra inicial K. |
| KG | prefix | letters | Borehamwood | Reino Unido | sí | Sistema actual desde septiembre de 2001 (p. ej. KG26 ABC). No existe un nombre de región oficial para la letra inicial K. |
| KH | prefix | letters | Borehamwood | Reino Unido | sí | Sistema actual desde septiembre de 2001 (p. ej. KH26 ABC). No existe un nombre de región oficial para la letra inicial K. |
| KJ | prefix | letters | Borehamwood | Reino Unido | sí | Sistema actual desde septiembre de 2001 (p. ej. KJ26 ABC). No existe un nombre de región oficial para la letra inicial K. |
| KK | prefix | letters | Borehamwood | Reino Unido | sí | Sistema actual desde septiembre de 2001 (p. ej. KK26 ABC). No existe un nombre de región oficial para la letra inicial K. |
| KL | prefix | letters | Borehamwood | Reino Unido | sí | Sistema actual desde septiembre de 2001 (p. ej. KL26 ABC). No existe un nombre de región oficial para la letra inicial K. |
| KM | prefix | letters | Northampton | Reino Unido | sí | Sistema actual desde septiembre de 2001 (p. ej. KM26 ABC). No existe un nombre de región oficial para la letra inicial K. |
| KN | prefix | letters | Northampton | Reino Unido | sí | Sistema actual desde septiembre de 2001 (p. ej. KN26 ABC). No existe un nombre de región oficial para la letra inicial K. |
| KO | prefix | letters | Northampton | Reino Unido | sí | Sistema actual desde septiembre de 2001 (p. ej. KO26 ABC). No existe un nombre de región oficial para la letra inicial K. |
| KP | prefix | letters | Northampton | Reino Unido | sí | Sistema actual desde septiembre de 2001 (p. ej. KP26 ABC). No existe un nombre de región oficial para la letra inicial K. |
| KR | prefix | letters | Northampton | Reino Unido | sí | Sistema actual desde septiembre de 2001 (p. ej. KR26 ABC). No existe un nombre de región oficial para la letra inicial K. |
| KS | prefix | letters | Northampton | Reino Unido | sí | Sistema actual desde septiembre de 2001 (p. ej. KS26 ABC). No existe un nombre de región oficial para la letra inicial K. |
| KT | prefix | letters | Northampton | Reino Unido | sí | Sistema actual desde septiembre de 2001 (p. ej. KT26 ABC). No existe un nombre de región oficial para la letra inicial K. |
| KU | prefix | letters | Northampton | Reino Unido | sí | Sistema actual desde septiembre de 2001 (p. ej. KU26 ABC). No existe un nombre de región oficial para la letra inicial K. |
| KV | prefix | letters | Northampton | Reino Unido | sí | Sistema actual desde septiembre de 2001 (p. ej. KV26 ABC). No existe un nombre de región oficial para la letra inicial K. |
| KW | prefix | letters | Northampton | Reino Unido | sí | Sistema actual desde septiembre de 2001 (p. ej. KW26 ABC). No existe un nombre de región oficial para la letra inicial K. |
| KX | prefix | letters | Northampton | Reino Unido | sí | Sistema actual desde septiembre de 2001 (p. ej. KX26 ABC). No existe un nombre de región oficial para la letra inicial K. |
| KY | prefix | letters | Northampton | Reino Unido | sí | Sistema actual desde septiembre de 2001 (p. ej. KY26 ABC). No existe un nombre de región oficial para la letra inicial K. |
| LA | prefix | letters | Wimbledon | London | sí | Sistema actual desde septiembre de 2001 (p. ej. LA26 ABC). |
| LB | prefix | letters | Wimbledon | London | sí | Sistema actual desde septiembre de 2001 (p. ej. LB26 ABC). |
| LC | prefix | letters | Wimbledon | London | sí | Sistema actual desde septiembre de 2001 (p. ej. LC26 ABC). |
| LD | prefix | letters | Wimbledon | London | sí | Sistema actual desde septiembre de 2001 (p. ej. LD26 ABC). |
| LE | prefix | letters | Wimbledon | London | sí | Sistema actual desde septiembre de 2001 (p. ej. LE26 ABC). |
| LF | prefix | letters | Wimbledon | London | sí | Sistema actual desde septiembre de 2001 (p. ej. LF26 ABC). |
| LG | prefix | letters | Wimbledon | London | sí | Sistema actual desde septiembre de 2001 (p. ej. LG26 ABC). |
| LH | prefix | letters | Wimbledon | London | sí | Sistema actual desde septiembre de 2001 (p. ej. LH26 ABC). |
| LJ | prefix | letters | Wimbledon | London | sí | Sistema actual desde septiembre de 2001 (p. ej. LJ26 ABC). |
| LK | prefix | letters | Borehamwood | London | sí | Sistema actual desde septiembre de 2001 (p. ej. LK26 ABC). |
| LL | prefix | letters | Borehamwood | London | sí | Sistema actual desde septiembre de 2001 (p. ej. LL26 ABC). |
| LM | prefix | letters | Borehamwood | London | sí | Sistema actual desde septiembre de 2001 (p. ej. LM26 ABC). |
| LN | prefix | letters | Borehamwood | London | sí | Sistema actual desde septiembre de 2001 (p. ej. LN26 ABC). |
| LO | prefix | letters | Borehamwood | London | sí | Sistema actual desde septiembre de 2001 (p. ej. LO26 ABC). |
| LP | prefix | letters | Borehamwood | London | sí | Sistema actual desde septiembre de 2001 (p. ej. LP26 ABC). |
| LR | prefix | letters | Borehamwood | London | sí | Sistema actual desde septiembre de 2001 (p. ej. LR26 ABC). |
| LS | prefix | letters | Borehamwood | London | sí | Sistema actual desde septiembre de 2001 (p. ej. LS26 ABC). |
| LT | prefix | letters | Borehamwood | London | sí | Sistema actual desde septiembre de 2001 (p. ej. LT26 ABC). |
| LU | prefix | letters | Sidcup | London | sí | Sistema actual desde septiembre de 2001 (p. ej. LU26 ABC). |
| LV | prefix | letters | Sidcup | London | sí | Sistema actual desde septiembre de 2001 (p. ej. LV26 ABC). |
| LW | prefix | letters | Sidcup | London | sí | Sistema actual desde septiembre de 2001 (p. ej. LW26 ABC). |
| LX | prefix | letters | Sidcup | London | sí | Sistema actual desde septiembre de 2001 (p. ej. LX26 ABC). |
| LY | prefix | letters | Sidcup | London | sí | Sistema actual desde septiembre de 2001 (p. ej. LY26 ABC). |
| MA | prefix | letters | Manchester | Manchester y Merseyside | sí | Sistema actual desde septiembre de 2001 (p. ej. MA26 ABC). |
| MB | prefix | letters | Manchester | Manchester y Merseyside | sí | Sistema actual desde septiembre de 2001 (p. ej. MB26 ABC). |
| MC | prefix | letters | Manchester | Manchester y Merseyside | sí | Sistema actual desde septiembre de 2001 (p. ej. MC26 ABC). |
| MD | prefix | letters | Manchester | Manchester y Merseyside | sí | Sistema actual desde septiembre de 2001 (p. ej. MD26 ABC). |
| ME | prefix | letters | Manchester | Manchester y Merseyside | sí | Sistema actual desde septiembre de 2001 (p. ej. ME26 ABC). |
| MF | prefix | letters | Manchester | Manchester y Merseyside | sí | Sistema actual desde septiembre de 2001 (p. ej. MF26 ABC). |
| MG | prefix | letters | Manchester | Manchester y Merseyside | sí | Sistema actual desde septiembre de 2001 (p. ej. MG26 ABC). |
| MH | prefix | letters | Manchester | Manchester y Merseyside | sí | Sistema actual desde septiembre de 2001 (p. ej. MH26 ABC). |
| MJ | prefix | letters | Manchester | Manchester y Merseyside | sí | Sistema actual desde septiembre de 2001 (p. ej. MJ26 ABC). |
| MK | prefix | letters | Manchester | Manchester y Merseyside | sí | Sistema actual desde septiembre de 2001 (p. ej. MK26 ABC). |
| ML | prefix | letters | Manchester | Manchester y Merseyside | sí | Sistema actual desde septiembre de 2001 (p. ej. ML26 ABC). |
| MM | prefix | letters | Manchester | Manchester y Merseyside | sí | Sistema actual desde septiembre de 2001 (p. ej. MM26 ABC). |
| MO | prefix | letters | Manchester | Manchester y Merseyside | sí | Sistema actual desde septiembre de 2001 (p. ej. MO26 ABC). No se asigna a los concesionarios por la vía ordinaria, sino que está reservado para la venta especial de la DVLA (placas personalizadas). |
| MP | prefix | letters | Manchester | Manchester y Merseyside | sí | Sistema actual desde septiembre de 2001 (p. ej. MP26 ABC). |
| MR | prefix | letters | Manchester | Manchester y Merseyside | sí | Sistema actual desde septiembre de 2001 (p. ej. MR26 ABC). No se asigna a los concesionarios por la vía ordinaria, sino que está reservado para la venta especial de la DVLA (placas personalizadas). |
| MS | prefix | letters | Manchester | Manchester y Merseyside | sí | Sistema actual desde septiembre de 2001 (p. ej. MS26 ABC). No se asigna a los concesionarios por la vía ordinaria, sino que está reservado para la venta especial de la DVLA (placas personalizadas). |
| MT | prefix | letters | Manchester | Manchester y Merseyside | sí | Sistema actual desde septiembre de 2001 (p. ej. MT26 ABC). |
| MU | prefix | letters | Manchester | Manchester y Merseyside | sí | Sistema actual desde septiembre de 2001 (p. ej. MU26 ABC). |
| MV | prefix | letters | Manchester | Manchester y Merseyside | sí | Sistema actual desde septiembre de 2001 (p. ej. MV26 ABC). |
| MW | prefix | letters | Manchester | Manchester y Merseyside | sí | Sistema actual desde septiembre de 2001 (p. ej. MW26 ABC). |
| MX | prefix | letters | Manchester | Manchester y Merseyside | sí | Sistema actual desde septiembre de 2001 (p. ej. MX26 ABC). |
| MY | prefix | letters | Manchester | Manchester y Merseyside | sí | Sistema actual desde septiembre de 2001 (p. ej. MY26 ABC). No se asigna a los concesionarios por la vía ordinaria, sino que está reservado para la venta especial de la DVLA (placas personalizadas). |
| NA | prefix | letters | Newcastle | Norte | sí | Sistema actual desde septiembre de 2001 (p. ej. NA26 ABC). |
| NB | prefix | letters | Newcastle | Norte | sí | Sistema actual desde septiembre de 2001 (p. ej. NB26 ABC). |
| NC | prefix | letters | Newcastle | Norte | sí | Sistema actual desde septiembre de 2001 (p. ej. NC26 ABC). |
| ND | prefix | letters | Newcastle | Norte | sí | Sistema actual desde septiembre de 2001 (p. ej. ND26 ABC). |
| NE | prefix | letters | Newcastle | Norte | sí | Sistema actual desde septiembre de 2001 (p. ej. NE26 ABC). |
| NG | prefix | letters | Newcastle | Norte | sí | Sistema actual desde septiembre de 2001 (p. ej. NG26 ABC). |
| NH | prefix | letters | Newcastle | Norte | sí | Sistema actual desde septiembre de 2001 (p. ej. NH26 ABC). |
| NJ | prefix | letters | Newcastle | Norte | sí | Sistema actual desde septiembre de 2001 (p. ej. NJ26 ABC). |
| NK | prefix | letters | Newcastle | Norte | sí | Sistema actual desde septiembre de 2001 (p. ej. NK26 ABC). |
| NL | prefix | letters | Newcastle | Norte | sí | Sistema actual desde septiembre de 2001 (p. ej. NL26 ABC). |
| NM | prefix | letters | Newcastle | Norte | sí | Sistema actual desde septiembre de 2001 (p. ej. NM26 ABC). |
| NN | prefix | letters | Newcastle | Norte | sí | Sistema actual desde septiembre de 2001 (p. ej. NN26 ABC). |
| NO | prefix | letters | Newcastle | Norte | sí | Sistema actual desde septiembre de 2001 (p. ej. NO26 ABC). |
| NP | prefix | letters | Stockton | Norte | sí | Sistema actual desde septiembre de 2001 (p. ej. NP26 ABC). |
| NR | prefix | letters | Stockton | Norte | sí | Sistema actual desde septiembre de 2001 (p. ej. NR26 ABC). |
| NS | prefix | letters | Stockton | Norte | sí | Sistema actual desde septiembre de 2001 (p. ej. NS26 ABC). |
| NT | prefix | letters | Stockton | Norte | sí | Sistema actual desde septiembre de 2001 (p. ej. NT26 ABC). |
| NU | prefix | letters | Stockton | Norte | sí | Sistema actual desde septiembre de 2001 (p. ej. NU26 ABC). |
| NV | prefix | letters | Stockton | Norte | sí | Sistema actual desde septiembre de 2001 (p. ej. NV26 ABC). |
| NW | prefix | letters | Stockton | Norte | sí | Sistema actual desde septiembre de 2001 (p. ej. NW26 ABC). |
| NX | prefix | letters | Stockton | Norte | sí | Sistema actual desde septiembre de 2001 (p. ej. NX26 ABC). |
| NY | prefix | letters | Stockton | Norte | sí | Sistema actual desde septiembre de 2001 (p. ej. NY26 ABC). |
| OA | prefix | letters | Oxford | Oxford | sí | Sistema actual desde septiembre de 2001 (p. ej. OA26 ABC). |
| OB | prefix | letters | Oxford | Oxford | sí | Sistema actual desde septiembre de 2001 (p. ej. OB26 ABC). |
| OC | prefix | letters | Oxford | Oxford | sí | Sistema actual desde septiembre de 2001 (p. ej. OC26 ABC). |
| OD | prefix | letters | Oxford | Oxford | sí | Sistema actual desde septiembre de 2001 (p. ej. OD26 ABC). |
| OE | prefix | letters | Oxford | Oxford | sí | Sistema actual desde septiembre de 2001 (p. ej. OE26 ABC). |
| OF | prefix | letters | Oxford | Oxford | sí | Sistema actual desde septiembre de 2001 (p. ej. OF26 ABC). |
| OG | prefix | letters | Oxford | Oxford | sí | Sistema actual desde septiembre de 2001 (p. ej. OG26 ABC). |
| OH | prefix | letters | Oxford | Oxford | sí | Sistema actual desde septiembre de 2001 (p. ej. OH26 ABC). |
| OJ | prefix | letters | Oxford | Oxford | sí | Sistema actual desde septiembre de 2001 (p. ej. OJ26 ABC). |
| OK | prefix | letters | Oxford | Oxford | sí | Sistema actual desde septiembre de 2001 (p. ej. OK26 ABC). No se asigna a los concesionarios por la vía ordinaria, sino que está reservado para la venta especial de la DVLA (placas personalizadas). |
| OL | prefix | letters | Oxford | Oxford | sí | Sistema actual desde septiembre de 2001 (p. ej. OL26 ABC). |
| OM | prefix | letters | Oxford | Oxford | sí | Sistema actual desde septiembre de 2001 (p. ej. OM26 ABC). |
| ON | prefix | letters | Oxford | Oxford | sí | Sistema actual desde septiembre de 2001 (p. ej. ON26 ABC). No se asigna a los concesionarios por la vía ordinaria, sino que está reservado para la venta especial de la DVLA (placas personalizadas). |
| OO | prefix | letters | Oxford | Oxford | sí | Sistema actual desde septiembre de 2001 (p. ej. OO26 ABC). |
| OP | prefix | letters | Oxford | Oxford | sí | Sistema actual desde septiembre de 2001 (p. ej. OP26 ABC). |
| OR | prefix | letters | Oxford | Oxford | sí | Sistema actual desde septiembre de 2001 (p. ej. OR26 ABC). No se asigna a los concesionarios por la vía ordinaria, sino que está reservado para la venta especial de la DVLA (placas personalizadas). |
| OS | prefix | letters | Oxford | Oxford | sí | Sistema actual desde septiembre de 2001 (p. ej. OS26 ABC). No se asigna a los concesionarios por la vía ordinaria, sino que está reservado para la venta especial de la DVLA (placas personalizadas). |
| OT | prefix | letters | Oxford | Oxford | sí | Sistema actual desde septiembre de 2001 (p. ej. OT26 ABC). |
| OU | prefix | letters | Oxford | Oxford | sí | Sistema actual desde septiembre de 2001 (p. ej. OU26 ABC). |
| OV | prefix | letters | Oxford | Oxford | sí | Sistema actual desde septiembre de 2001 (p. ej. OV26 ABC). |
| OW | prefix | letters | Oxford | Oxford | sí | Sistema actual desde septiembre de 2001 (p. ej. OW26 ABC). |
| OX | prefix | letters | Oxford | Oxford | sí | Sistema actual desde septiembre de 2001 (p. ej. OX26 ABC). |
| OY | prefix | letters | Oxford | Oxford | sí | Sistema actual desde septiembre de 2001 (p. ej. OY26 ABC). |
| PA | prefix | letters | Preston | Preston | sí | Sistema actual desde septiembre de 2001 (p. ej. PA26 ABC). |
| PB | prefix | letters | Preston | Preston | sí | Sistema actual desde septiembre de 2001 (p. ej. PB26 ABC). |
| PC | prefix | letters | Preston | Preston | sí | Sistema actual desde septiembre de 2001 (p. ej. PC26 ABC). |
| PD | prefix | letters | Preston | Preston | sí | Sistema actual desde septiembre de 2001 (p. ej. PD26 ABC). |
| PE | prefix | letters | Preston | Preston | sí | Sistema actual desde septiembre de 2001 (p. ej. PE26 ABC). |
| PF | prefix | letters | Preston | Preston | sí | Sistema actual desde septiembre de 2001 (p. ej. PF26 ABC). |
| PG | prefix | letters | Preston | Preston | sí | Sistema actual desde septiembre de 2001 (p. ej. PG26 ABC). |
| PH | prefix | letters | Preston | Preston | sí | Sistema actual desde septiembre de 2001 (p. ej. PH26 ABC). |
| PJ | prefix | letters | Preston | Preston | sí | Sistema actual desde septiembre de 2001 (p. ej. PJ26 ABC). |
| PK | prefix | letters | Preston | Preston | sí | Sistema actual desde septiembre de 2001 (p. ej. PK26 ABC). |
| PL | prefix | letters | Preston | Preston | sí | Sistema actual desde septiembre de 2001 (p. ej. PL26 ABC). |
| PM | prefix | letters | Preston | Preston | sí | Sistema actual desde septiembre de 2001 (p. ej. PM26 ABC). |
| PN | prefix | letters | Preston | Preston | sí | Sistema actual desde septiembre de 2001 (p. ej. PN26 ABC). |
| PO | prefix | letters | Preston | Preston | sí | Sistema actual desde septiembre de 2001 (p. ej. PO26 ABC). |
| PP | prefix | letters | Preston | Preston | sí | Sistema actual desde septiembre de 2001 (p. ej. PP26 ABC). |
| PR | prefix | letters | Preston | Preston | sí | Sistema actual desde septiembre de 2001 (p. ej. PR26 ABC). |
| PS | prefix | letters | Preston | Preston | sí | Sistema actual desde septiembre de 2001 (p. ej. PS26 ABC). |
| PT | prefix | letters | Preston | Preston | sí | Sistema actual desde septiembre de 2001 (p. ej. PT26 ABC). |
| PU | prefix | letters | Carlisle | Preston | sí | Sistema actual desde septiembre de 2001 (p. ej. PU26 ABC). |
| PV | prefix | letters | Carlisle | Preston | sí | Sistema actual desde septiembre de 2001 (p. ej. PV26 ABC). |
| PW | prefix | letters | Carlisle | Preston | sí | Sistema actual desde septiembre de 2001 (p. ej. PW26 ABC). |
| PX | prefix | letters | Carlisle | Preston | sí | Sistema actual desde septiembre de 2001 (p. ej. PX26 ABC). |
| PY | prefix | letters | Carlisle | Preston | sí | Sistema actual desde septiembre de 2001 (p. ej. PY26 ABC). |
| RA | prefix | letters | Reading (Theale) | Reading | sí | Sistema actual desde septiembre de 2001 (p. ej. RA26 ABC). |
| RB | prefix | letters | Reading (Theale) | Reading | sí | Sistema actual desde septiembre de 2001 (p. ej. RB26 ABC). |
| RC | prefix | letters | Reading (Theale) | Reading | sí | Sistema actual desde septiembre de 2001 (p. ej. RC26 ABC). |
| RD | prefix | letters | Reading (Theale) | Reading | sí | Sistema actual desde septiembre de 2001 (p. ej. RD26 ABC). |
| RE | prefix | letters | Reading (Theale) | Reading | sí | Sistema actual desde septiembre de 2001 (p. ej. RE26 ABC). |
| RF | prefix | letters | Reading (Theale) | Reading | sí | Sistema actual desde septiembre de 2001 (p. ej. RF26 ABC). |
| RG | prefix | letters | Reading (Theale) | Reading | sí | Sistema actual desde septiembre de 2001 (p. ej. RG26 ABC). |
| RH | prefix | letters | Reading (Theale) | Reading | sí | Sistema actual desde septiembre de 2001 (p. ej. RH26 ABC). |
| RJ | prefix | letters | Reading (Theale) | Reading | sí | Sistema actual desde septiembre de 2001 (p. ej. RJ26 ABC). |
| RK | prefix | letters | Reading (Theale) | Reading | sí | Sistema actual desde septiembre de 2001 (p. ej. RK26 ABC). |
| RL | prefix | letters | Reading (Theale) | Reading | sí | Sistema actual desde septiembre de 2001 (p. ej. RL26 ABC). |
| RM | prefix | letters | Reading (Theale) | Reading | sí | Sistema actual desde septiembre de 2001 (p. ej. RM26 ABC). |
| RN | prefix | letters | Reading (Theale) | Reading | sí | Sistema actual desde septiembre de 2001 (p. ej. RN26 ABC). |
| RO | prefix | letters | Reading (Theale) | Reading | sí | Sistema actual desde septiembre de 2001 (p. ej. RO26 ABC). |
| RP | prefix | letters | Reading (Theale) | Reading | sí | Sistema actual desde septiembre de 2001 (p. ej. RP26 ABC). |
| RR | prefix | letters | Reading (Theale) | Reading | sí | Sistema actual desde septiembre de 2001 (p. ej. RR26 ABC). |
| RS | prefix | letters | Reading (Theale) | Reading | sí | Sistema actual desde septiembre de 2001 (p. ej. RS26 ABC). |
| RT | prefix | letters | Reading (Theale) | Reading | sí | Sistema actual desde septiembre de 2001 (p. ej. RT26 ABC). |
| RU | prefix | letters | Reading (Theale) | Reading | sí | Sistema actual desde septiembre de 2001 (p. ej. RU26 ABC). No se asigna a los concesionarios por la vía ordinaria, sino que está reservado para la venta especial de la DVLA (placas personalizadas). |
| RV | prefix | letters | Reading (Theale) | Reading | sí | Sistema actual desde septiembre de 2001 (p. ej. RV26 ABC). |
| RW | prefix | letters | Reading (Theale) | Reading | sí | Sistema actual desde septiembre de 2001 (p. ej. RW26 ABC). |
| RX | prefix | letters | Reading (Theale) | Reading | sí | Sistema actual desde septiembre de 2001 (p. ej. RX26 ABC). |
| RY | prefix | letters | Reading (Theale) | Reading | sí | Sistema actual desde septiembre de 2001 (p. ej. RY26 ABC). |
| SA | prefix | letters | Glasgow | Escocia | sí | Sistema actual desde septiembre de 2001 (p. ej. SA26 ABC). |
| SB | prefix | letters | Glasgow | Escocia | sí | Sistema actual desde septiembre de 2001 (p. ej. SB26 ABC). |
| SC | prefix | letters | Glasgow | Escocia | sí | Sistema actual desde septiembre de 2001 (p. ej. SC26 ABC). |
| SD | prefix | letters | Glasgow | Escocia | sí | Sistema actual desde septiembre de 2001 (p. ej. SD26 ABC). |
| SE | prefix | letters | Glasgow | Escocia | sí | Sistema actual desde septiembre de 2001 (p. ej. SE26 ABC). |
| SF | prefix | letters | Glasgow | Escocia | sí | Sistema actual desde septiembre de 2001 (p. ej. SF26 ABC). |
| SG | prefix | letters | Glasgow | Escocia | sí | Sistema actual desde septiembre de 2001 (p. ej. SG26 ABC). |
| SH | prefix | letters | Glasgow | Escocia | sí | Sistema actual desde septiembre de 2001 (p. ej. SH26 ABC). |
| SJ | prefix | letters | Glasgow | Escocia | sí | Sistema actual desde septiembre de 2001 (p. ej. SJ26 ABC). |
| SK | prefix | letters | Edinburgh | Escocia | sí | Sistema actual desde septiembre de 2001 (p. ej. SK26 ABC). |
| SL | prefix | letters | Edinburgh | Escocia | sí | Sistema actual desde septiembre de 2001 (p. ej. SL26 ABC). |
| SM | prefix | letters | Edinburgh | Escocia | sí | Sistema actual desde septiembre de 2001 (p. ej. SM26 ABC). |
| SN | prefix | letters | Edinburgh | Escocia | sí | Sistema actual desde septiembre de 2001 (p. ej. SN26 ABC). |
| SO | prefix | letters | Edinburgh | Escocia | sí | Sistema actual desde septiembre de 2001 (p. ej. SO26 ABC). |
| SP | prefix | letters | Dundee | Escocia | sí | Sistema actual desde septiembre de 2001 (p. ej. SP26 ABC). |
| SR | prefix | letters | Dundee | Escocia | sí | Sistema actual desde septiembre de 2001 (p. ej. SR26 ABC). |
| SS | prefix | letters | Dundee | Escocia | sí | Sistema actual desde septiembre de 2001 (p. ej. SS26 ABC). |
| ST | prefix | letters | Dundee | Escocia | sí | Sistema actual desde septiembre de 2001 (p. ej. ST26 ABC). |
| SU | prefix | letters | Aberdeen | Escocia | sí | Sistema actual desde septiembre de 2001 (p. ej. SU26 ABC). No se asigna a los concesionarios por la vía ordinaria, sino que está reservado para la venta especial de la DVLA (placas personalizadas). |
| SV | prefix | letters | Aberdeen | Escocia | sí | Sistema actual desde septiembre de 2001 (p. ej. SV26 ABC). |
| SW | prefix | letters | Aberdeen | Escocia | sí | Sistema actual desde septiembre de 2001 (p. ej. SW26 ABC). |
| SX | prefix | letters | Inverness | Escocia | sí | Sistema actual desde septiembre de 2001 (p. ej. SX26 ABC). |
| SY | prefix | letters | Inverness | Escocia | sí | Sistema actual desde septiembre de 2001 (p. ej. SY26 ABC). |
| VA | prefix | letters | Worcester | Valle del Severn | sí | Sistema actual desde septiembre de 2001 (p. ej. VA26 ABC). |
| VB | prefix | letters | Worcester | Valle del Severn | sí | Sistema actual desde septiembre de 2001 (p. ej. VB26 ABC). |
| VC | prefix | letters | Worcester | Valle del Severn | sí | Sistema actual desde septiembre de 2001 (p. ej. VC26 ABC). |
| VD | prefix | letters | Worcester | Valle del Severn | sí | Sistema actual desde septiembre de 2001 (p. ej. VD26 ABC). No se asigna a los concesionarios por la vía ordinaria, sino que está reservado para la venta especial de la DVLA (placas personalizadas). |
| VE | prefix | letters | Worcester | Valle del Severn | sí | Sistema actual desde septiembre de 2001 (p. ej. VE26 ABC). |
| VF | prefix | letters | Worcester | Valle del Severn | sí | Sistema actual desde septiembre de 2001 (p. ej. VF26 ABC). |
| VG | prefix | letters | Worcester | Valle del Severn | sí | Sistema actual desde septiembre de 2001 (p. ej. VG26 ABC). |
| VH | prefix | letters | Worcester | Valle del Severn | sí | Sistema actual desde septiembre de 2001 (p. ej. VH26 ABC). |
| VJ | prefix | letters | Worcester | Valle del Severn | sí | Sistema actual desde septiembre de 2001 (p. ej. VJ26 ABC). |
| VK | prefix | letters | Worcester | Valle del Severn | sí | Sistema actual desde septiembre de 2001 (p. ej. VK26 ABC). |
| VL | prefix | letters | Worcester | Valle del Severn | sí | Sistema actual desde septiembre de 2001 (p. ej. VL26 ABC). |
| VM | prefix | letters | Worcester | Valle del Severn | sí | Sistema actual desde septiembre de 2001 (p. ej. VM26 ABC). |
| VN | prefix | letters | Worcester | Valle del Severn | sí | Sistema actual desde septiembre de 2001 (p. ej. VN26 ABC). |
| VO | prefix | letters | Worcester | Valle del Severn | sí | Sistema actual desde septiembre de 2001 (p. ej. VO26 ABC). |
| VP | prefix | letters | Worcester | Valle del Severn | sí | Sistema actual desde septiembre de 2001 (p. ej. VP26 ABC). |
| VR | prefix | letters | Worcester | Valle del Severn | sí | Sistema actual desde septiembre de 2001 (p. ej. VR26 ABC). |
| VS | prefix | letters | Worcester | Valle del Severn | sí | Sistema actual desde septiembre de 2001 (p. ej. VS26 ABC). |
| VT | prefix | letters | Worcester | Valle del Severn | sí | Sistema actual desde septiembre de 2001 (p. ej. VT26 ABC). |
| VU | prefix | letters | Worcester | Valle del Severn | sí | Sistema actual desde septiembre de 2001 (p. ej. VU26 ABC). |
| VV | prefix | letters | Worcester | Valle del Severn | sí | Sistema actual desde septiembre de 2001 (p. ej. VV26 ABC). |
| VW | prefix | letters | Worcester | Valle del Severn | sí | Sistema actual desde septiembre de 2001 (p. ej. VW26 ABC). No se asigna a los concesionarios por la vía ordinaria, sino que está reservado para la venta especial de la DVLA (placas personalizadas). |
| VX | prefix | letters | Worcester | Valle del Severn | sí | Sistema actual desde septiembre de 2001 (p. ej. VX26 ABC). |
| VY | prefix | letters | Worcester | Valle del Severn | sí | Sistema actual desde septiembre de 2001 (p. ej. VY26 ABC). |
| WA | prefix | letters | Exeter | Oeste de Inglaterra | sí | Sistema actual desde septiembre de 2001 (p. ej. WA26 ABC). |
| WB | prefix | letters | Exeter | Oeste de Inglaterra | sí | Sistema actual desde septiembre de 2001 (p. ej. WB26 ABC). |
| WC | prefix | letters | Exeter | Oeste de Inglaterra | sí | Sistema actual desde septiembre de 2001 (p. ej. WC26 ABC). No se asigna a los concesionarios por la vía ordinaria, sino que está reservado para la venta especial de la DVLA (placas personalizadas). |
| WD | prefix | letters | Exeter | Oeste de Inglaterra | sí | Sistema actual desde septiembre de 2001 (p. ej. WD26 ABC). |
| WE | prefix | letters | Exeter | Oeste de Inglaterra | sí | Sistema actual desde septiembre de 2001 (p. ej. WE26 ABC). |
| WF | prefix | letters | Exeter | Oeste de Inglaterra | sí | Sistema actual desde septiembre de 2001 (p. ej. WF26 ABC). |
| WG | prefix | letters | Exeter | Oeste de Inglaterra | sí | Sistema actual desde septiembre de 2001 (p. ej. WG26 ABC). |
| WH | prefix | letters | Exeter | Oeste de Inglaterra | sí | Sistema actual desde septiembre de 2001 (p. ej. WH26 ABC). |
| WJ | prefix | letters | Exeter | Oeste de Inglaterra | sí | Sistema actual desde septiembre de 2001 (p. ej. WJ26 ABC). |
| WK | prefix | letters | Truro | Oeste de Inglaterra | sí | Sistema actual desde septiembre de 2001 (p. ej. WK26 ABC). |
| WL | prefix | letters | Truro | Oeste de Inglaterra | sí | Sistema actual desde septiembre de 2001 (p. ej. WL26 ABC). |
| WM | prefix | letters | Bristol | Oeste de Inglaterra | sí | Sistema actual desde septiembre de 2001 (p. ej. WM26 ABC). |
| WN | prefix | letters | Bristol | Oeste de Inglaterra | sí | Sistema actual desde septiembre de 2001 (p. ej. WN26 ABC). |
| WO | prefix | letters | Bristol | Oeste de Inglaterra | sí | Sistema actual desde septiembre de 2001 (p. ej. WO26 ABC). |
| WP | prefix | letters | Bristol | Oeste de Inglaterra | sí | Sistema actual desde septiembre de 2001 (p. ej. WP26 ABC). |
| WR | prefix | letters | Bristol | Oeste de Inglaterra | sí | Sistema actual desde septiembre de 2001 (p. ej. WR26 ABC). |
| WS | prefix | letters | Bristol | Oeste de Inglaterra | sí | Sistema actual desde septiembre de 2001 (p. ej. WS26 ABC). |
| WT | prefix | letters | Bristol | Oeste de Inglaterra | sí | Sistema actual desde septiembre de 2001 (p. ej. WT26 ABC). |
| WU | prefix | letters | Bristol | Oeste de Inglaterra | sí | Sistema actual desde septiembre de 2001 (p. ej. WU26 ABC). |
| WV | prefix | letters | Bristol | Oeste de Inglaterra | sí | Sistema actual desde septiembre de 2001 (p. ej. WV26 ABC). |
| WW | prefix | letters | Bristol | Oeste de Inglaterra | sí | Sistema actual desde septiembre de 2001 (p. ej. WW26 ABC). |
| WX | prefix | letters | Bristol | Oeste de Inglaterra | sí | Sistema actual desde septiembre de 2001 (p. ej. WX26 ABC). |
| WY | prefix | letters | Bristol | Oeste de Inglaterra | sí | Sistema actual desde septiembre de 2001 (p. ej. WY26 ABC). |
| YA | prefix | letters | Leeds | Yorkshire | sí | Sistema actual desde septiembre de 2001 (p. ej. YA26 ABC). |
| YB | prefix | letters | Leeds | Yorkshire | sí | Sistema actual desde septiembre de 2001 (p. ej. YB26 ABC). |
| YC | prefix | letters | Leeds | Yorkshire | sí | Sistema actual desde septiembre de 2001 (p. ej. YC26 ABC). |
| YD | prefix | letters | Leeds | Yorkshire | sí | Sistema actual desde septiembre de 2001 (p. ej. YD26 ABC). |
| YE | prefix | letters | Leeds | Yorkshire | sí | Sistema actual desde septiembre de 2001 (p. ej. YE26 ABC). |
| YF | prefix | letters | Leeds | Yorkshire | sí | Sistema actual desde septiembre de 2001 (p. ej. YF26 ABC). |
| YG | prefix | letters | Leeds | Yorkshire | sí | Sistema actual desde septiembre de 2001 (p. ej. YG26 ABC). |
| YH | prefix | letters | Leeds | Yorkshire | sí | Sistema actual desde septiembre de 2001 (p. ej. YH26 ABC). |
| YJ | prefix | letters | Leeds | Yorkshire | sí | Sistema actual desde septiembre de 2001 (p. ej. YJ26 ABC). |
| YK | prefix | letters | Leeds | Yorkshire | sí | Sistema actual desde septiembre de 2001 (p. ej. YK26 ABC). |
| YL | prefix | letters | Leeds | Yorkshire | sí | Sistema actual desde septiembre de 2001 (p. ej. YL26 ABC). Hoy Leeds según INF104; asignado a Sheffield en 2001/02 y en ediciones anteriores. |
| YM | prefix | letters | Sheffield | Yorkshire | sí | Sistema actual desde septiembre de 2001 (p. ej. YM26 ABC). |
| YN | prefix | letters | Sheffield | Yorkshire | sí | Sistema actual desde septiembre de 2001 (p. ej. YN26 ABC). |
| YO | prefix | letters | Sheffield | Yorkshire | sí | Sistema actual desde septiembre de 2001 (p. ej. YO26 ABC). |
| YP | prefix | letters | Sheffield | Yorkshire | sí | Sistema actual desde septiembre de 2001 (p. ej. YP26 ABC). |
| YR | prefix | letters | Sheffield | Yorkshire | sí | Sistema actual desde septiembre de 2001 (p. ej. YR26 ABC). |
| YS | prefix | letters | Sheffield | Yorkshire | sí | Sistema actual desde septiembre de 2001 (p. ej. YS26 ABC). |
| YT | prefix | letters | Sheffield | Yorkshire | sí | Sistema actual desde septiembre de 2001 (p. ej. YT26 ABC). |
| YV | prefix | letters | Sheffield | Yorkshire | sí | Sistema actual desde septiembre de 2001 (p. ej. YV26 ABC). Hoy Sheffield según INF104; asignado a Beverley en 2001/02 y en ediciones anteriores. |
| YU | prefix | letters | Beverley | Yorkshire | sí | Sistema actual desde septiembre de 2001 (p. ej. YU26 ABC). Hoy Beverley según INF104; asignado a Sheffield en ediciones anteriores. |
| YW | prefix | letters | Beverley | Yorkshire | sí | Sistema actual desde septiembre de 2001 (p. ej. YW26 ABC). |
| YX | prefix | letters | Beverley | Yorkshire | sí | Sistema actual desde septiembre de 2001 (p. ej. YX26 ABC). |
| YY | prefix | letters | Beverley | Yorkshire | sí | Sistema actual desde septiembre de 2001 (p. ej. YY26 ABC). |
| TF | prefix | letters | Glasgow | Escocia | no | Histórico: solo en el periodo de asignación 07 (de marzo a agosto de 2007), como complemento de los códigos con S. |
| TJ | prefix | letters | Glasgow | Escocia | no | Histórico: solo en el periodo de asignación 07 (de marzo a agosto de 2007), como complemento de los códigos con S. |
| TK | prefix | letters | Edinburgh | Escocia | no | Histórico: solo en el periodo de asignación 07 (de marzo a agosto de 2007), como complemento de los códigos con S. |
| TN | prefix | letters | Edinburgh | Escocia | no | Histórico: solo en el periodo de asignación 07 (de marzo a agosto de 2007), como complemento de los códigos con S. Sustituyó a SN07, que se consideraba ofensivo. |
| AZ | embedded | letters | Belfast | Irlanda del Norte | no | Irlanda del Norte, formato p. ej. AAZ 1234. En proceso de retirada: serie cerrada (asignación 1928–1999), solo placas existentes y transferencias. |
| BZ | embedded | letters | County Down | Irlanda del Norte | no | Irlanda del Norte, formato p. ej. ABZ 1234. En proceso de retirada: serie cerrada (asignación 1930–2000), solo placas existentes y transferencias. |
| CZ | embedded | letters | Belfast | Irlanda del Norte | no | Irlanda del Norte, formato p. ej. ACZ 1234. En proceso de retirada: serie cerrada (asignación 1932–2004), solo placas existentes y transferencias. |
| DZ | embedded | letters | County Antrim | Irlanda del Norte | no | Irlanda del Norte, formato p. ej. ADZ 1234. En proceso de retirada: serie cerrada (asignación 1932–1998), solo placas existentes y transferencias. |
| EZ | embedded | letters | Belfast | Irlanda del Norte | no | Irlanda del Norte, formato p. ej. AEZ 1234. En proceso de retirada: serie cerrada (asignación 1935–2009), solo placas existentes y transferencias. |
| FZ | embedded | letters | Belfast | Irlanda del Norte | no | Irlanda del Norte, formato p. ej. AFZ 1234. En proceso de retirada: serie cerrada (asignación 1938–2015), solo placas existentes y transferencias. |
| GZ | embedded | letters | Belfast | Irlanda del Norte | no | Irlanda del Norte, formato p. ej. AGZ 1234. En proceso de retirada: serie cerrada (asignación 1942–2023), solo placas existentes y transferencias. |
| HZ | embedded | letters | County Tyrone | Irlanda del Norte | no | Irlanda del Norte, formato p. ej. AHZ 1234. En proceso de retirada: serie cerrada (asignación 1944–2021), solo placas existentes y transferencias. |
| IA | embedded | letters | County Antrim | Irlanda del Norte | no | Irlanda del Norte, formato p. ej. AIA 1234. En proceso de retirada: serie cerrada (asignación 1903–1985), solo placas existentes y transferencias. |
| IB | embedded | letters | County Armagh | Irlanda del Norte | no | Irlanda del Norte, formato p. ej. AIB 1234. En proceso de retirada: serie cerrada (asignación 1903–1996), solo placas existentes y transferencias. |
| IG | embedded | letters | County Fermanagh | Irlanda del Norte | sí | Irlanda del Norte, formato p. ej. AIG 1234. Serie que se asigna actualmente. Sucede a IL desde diciembre de 2004. |
| IJ | embedded | letters | County Down | Irlanda del Norte | no | Irlanda del Norte, formato p. ej. AIJ 1234. En proceso de retirada: serie cerrada (asignación 1903–1987), solo placas existentes y transferencias. |
| IL | embedded | letters | County Fermanagh | Irlanda del Norte | no | Irlanda del Norte, formato p. ej. AIL 1234. En proceso de retirada: serie cerrada (asignación 1904–2004), solo placas existentes y transferencias. |
| IW | embedded | letters | County Londonderry | Irlanda del Norte | no | Irlanda del Norte, formato p. ej. AIW 1234. En proceso de retirada: serie cerrada (asignación 1903–2000), solo placas existentes y transferencias. |
| JI | embedded | letters | County Tyrone | Irlanda del Norte | no | Irlanda del Norte, formato p. ej. AJI 1234. En proceso de retirada: serie cerrada (asignación 1903–1999), solo placas existentes y transferencias. |
| JZ | embedded | letters | County Down | Irlanda del Norte | no | Irlanda del Norte, formato p. ej. AJZ 1234. En proceso de retirada: serie cerrada (asignación 1946–2016), solo placas existentes y transferencias. |
| KZ | embedded | letters | County Antrim | Irlanda del Norte | no | Irlanda del Norte, formato p. ej. AKZ 1234. En proceso de retirada: serie cerrada (asignación 1947–2010), solo placas existentes y transferencias. |
| LZ | embedded | letters | County Armagh | Irlanda del Norte | no | Irlanda del Norte, formato p. ej. ALZ 1234. En proceso de retirada: serie cerrada (asignación 1947–2010), solo placas existentes y transferencias. |
| MZ | embedded | letters | Belfast | Irlanda del Norte | sí | Irlanda del Norte, formato p. ej. AMZ 1234. Serie que se asigna actualmente. |
| NZ | embedded | letters | County Londonderry | Irlanda del Norte | no | Irlanda del Norte, formato p. ej. ANZ 1234. En proceso de retirada: serie cerrada (asignación 1949–2020), solo placas existentes y transferencias. |
| OI | embedded | letters | Belfast | Irlanda del Norte | no | Irlanda del Norte, formato p. ej. AOI 1234. En proceso de retirada: serie cerrada (asignación 1904–1982), solo placas existentes y transferencias. |
| OZ | embedded | letters | Belfast | Irlanda del Norte | no | Irlanda del Norte, formato p. ej. AOZ 1234. En proceso de retirada: serie cerrada (asignación 1950–1966), solo placas existentes y transferencias. Según Wikipedia, se prevé que sea la próxima serie de Belfast. |
| PZ | embedded | letters | Belfast | Irlanda del Norte | no | Irlanda del Norte, formato p. ej. APZ 1234. En proceso de retirada: serie cerrada (asignación 1953–1967), solo placas existentes y transferencias. |
| RZ | embedded | letters | County Antrim | Irlanda del Norte | sí | Irlanda del Norte, formato p. ej. ARZ 1234. Serie que se asigna actualmente. |
| SZ | embedded | letters | County Down | Irlanda del Norte | sí | Irlanda del Norte, formato p. ej. ASZ 1234. Serie que se asigna actualmente. |
| TZ | embedded | letters | Belfast | Irlanda del Norte | no | Irlanda del Norte, formato p. ej. ATZ 1234. En proceso de retirada: serie cerrada (asignación 1954–1967), solo placas existentes y transferencias. La serie especial LTZ se utiliza desde 2013 para autobuses londinenses fabricados en Irlanda del Norte. Según Wikipedia, reasignado a County Down (Downpatrick) desde 2025; sin confirmación oficial. |
| UI | embedded | letters | Derry / Londonderry | Irlanda del Norte | no | Irlanda del Norte, formato p. ej. AUI 1234. En proceso de retirada: serie cerrada (asignación 1904–2023), solo placas existentes y transferencias. |
| UZ | embedded | letters | Belfast | Irlanda del Norte | no | Irlanda del Norte, formato p. ej. AUZ 1234. En proceso de retirada: serie cerrada (asignación 1955–1968), solo placas existentes y transferencias. Según Wikipedia, reasignado a County Antrim (Ballymena) desde 2025; sin confirmación oficial. |
| VI | embedded | letters | Derry / Londonderry | Irlanda del Norte | sí | Irlanda del Norte, formato p. ej. AVI 1234. Serie que se asigna actualmente. Sucede a UI desde octubre de 2023. |
| VZ | embedded | letters | County Tyrone | Irlanda del Norte | sí | Irlanda del Norte, formato p. ej. AVZ 1234. Serie que se asigna actualmente. |
| WZ | embedded | letters | Belfast | Irlanda del Norte | no | Irlanda del Norte, formato p. ej. AWZ 1234. En proceso de retirada: serie cerrada (asignación 1957–1969), solo placas existentes y transferencias. Según Wikipedia, reasignado a County Armagh desde 2025; sin confirmación oficial. |
| XI | embedded | letters | Belfast | Irlanda del Norte | no | Irlanda del Norte, formato p. ej. AXI 1234. En proceso de retirada: serie cerrada (asignación 1921–1993), solo placas existentes y transferencias. |
| XZ | embedded | letters | County Armagh | Irlanda del Norte | sí | Irlanda del Norte, formato p. ej. AXZ 1234. Serie que se asigna actualmente. |
| YZ | embedded | letters | County Londonderry | Irlanda del Norte | sí | Irlanda del Norte, formato p. ej. AYZ 1234. Serie que se asigna actualmente. |
