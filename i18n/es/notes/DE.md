# Alemania (DE)

## Sistema

- El símbolo distintivo (1-3 letras, también con Ä, Ö, Ü) está al frente e indica el distrito de registro (distrito o ciudad independiente).
- Desde el 1 de noviembre de 2012, un distrito puede expedir varios caracteres (liberalización de matrículas, "matrículas antiguas"). Un personaje también puede pertenecer a varios distritos.

## Estado de los datos

769 caracteres: 714 activos, 55 no activos.

- No activo: 52 caracteres vencidos, así como OVP, UER y WBG (definidos según KBA, pero no emitidos).
- 28 caracteres activos también caducan en un círculo anterior (por ejemplo, AM, C, L, HZ). Esto está en `notes`.

## Modelado

- Un objeto por personaje. Varios distritos están separados por "/" en `region_name`, y en BK también hay dos países en `parent_region`.
- No se contabilizan las cancelaciones anteriores de un cartel que todavía hoy está activo en determinados distritos antiguos (aparte de los mencionados por la KBA).

## Casos especiales

- SNH: activo nuevamente desde el 1 de octubre de 2026 (aún expira en la lista de KBA desde el 16 de abril de 2026).
- VIB: Distrito de Mühldorf a.Inn añadido (problema documentado desde el 2 de enero de 2019, falta en la lista de KBA).
- MU (distrito de Múnich, desde el 19 de enero de 2026) y MUC (Ciudad de Múnich) son nuevas abreviaturas.
- BU, SPR, NRÜ: Se anuncia el regreso a la región de Hannover para 2027, todavía `is_active: false`.

## Excluido

- Matrículas federales, estatales, policiales, militares y diplomáticas (BD, BP, BW, BWL, BYL, BBL, HEL, LSA, LSN, MVL, NL, NRW, RPL, SAL, SH, THL, THW, X, Y, 0).
- ROH (Rotenburg en Hannover): completamente cambiado en 1995.
- Matrículas anteriores a 1956 y matrículas de la RDA.
- "AG": entrada vacía en una lista de Wikipedia, sin pruebas.

## Lagunas

- La última lista de KBA (al 5 de diciembre de 2026) no estaba disponible. Se utilizó el texto del número del 16 de abril de 2026; sólo se comparó el apartado A con la versión del 5 de diciembre de 2026 (idéntica).
- Los datos de reintroducción y derogación y los datos "derivados de" provienen únicamente de Wikipedia.
