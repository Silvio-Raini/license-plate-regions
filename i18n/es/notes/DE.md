# Alemania (DE)

## Sistema

- El código distintivo (1–3 letras, que pueden incluir Ä, Ö, Ü) va al principio y designa el distrito de matriculación (distrito rural o ciudad independiente).
- Desde el 1 de noviembre de 2012, un distrito puede asignar varios códigos (liberalización de las placas de matrícula, «antiguos códigos de matrícula»). Un código también puede pertenecer a varios distritos.

## Estado de los datos

769 códigos: 714 activos, 55 inactivos.

- Inactivos: 52 códigos en proceso de retirada según el KBA, además de OVP, UER y WBG (establecidos según el KBA, pero no asignados; por ello, OVP y UER también están de hecho en proceso de retirada).
- 28 códigos activos están además en proceso de retirada en un antiguo distrito (p. ej., AM, C, L, HZ). Esto se indica en `notes`.

## Modelado

- Un objeto por código. Cuando hay varios distritos, figuran en `region_name` separados por « / »; en el caso de BK, también figuran dos estados federados en `parent_region`.
- No están registradas las supresiones anteriores, en determinados distritos antiguos, de un código que hoy sigue activo (salvo las mencionadas por el KBA).

## Casos especiales

- SNH: de nuevo activo desde el 1 de octubre de 2026 (todavía en proceso de retirada en la lista del KBA del 16 de abril de 2026).
- VIB: se ha añadido el distrito de Mühldorf a.Inn (asignación documentada desde el 2 de enero de 2019; falta en la lista del KBA).
- MU (distrito de Múnich, desde el 19 de enero de 2026) y MUC (ciudad de Múnich) son códigos nuevos.
- BU, SPR, NRÜ: regreso anunciado para 2027 en la región de Hannover; todavía `is_active: false`.

## Excluidos

- Placas federales, de los estados federados, policiales, militares y diplomáticas (BD, BP, BW, BWL, BYL, BBL, HEL, LSA, LSN, MVL, NL, NRW, RPL, SAL, SH, THL, THW, X, Y, 0).
- ROH (Rotenburg in Hannover): todas las placas se canjearon en 1995.
- Placas anteriores a 1956 y placas de la RDA.
- «AG»: registro vacío en una lista de Wikipedia, sin constancia.

## Lagunas

- No fue posible consultar íntegramente la lista más reciente del KBA (datos del 5 de diciembre de 2026). Se utilizó el texto de la edición del 16 de abril de 2026; solo la sección A se comparó con la versión del 5 de diciembre de 2026 (idéntica).
- Los datos sobre reintroducción y supresión, así como «Derivado de», proceden únicamente de Wikipedia.
