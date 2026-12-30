# San Pedro y Miquelón (PM)

- Continente: América del Norte
- Registros: 3 (1 activos, 2 inactivos)
- Datos: [`PM.json`](../../data/countries/PM.json)
- Notas: [`PM.md`](../../notes/PM.md)
- Fuentes: [`PM.md`](../../sources/PM.md)

## Información adicional

# San Pedro y Miquelón (PM)

3 entradas: 1 activa (`SPM` como prefijo), 2 históricas (`SPM` como sufijo, `975`).

**Actual:** Sistema propio, no el SIV francés. Desde el 7 de diciembre de 2000: `SPM` + 1-3 dígitos + letra serial. No existen códigos separados para los municipios de Saint-Pierre y Miquelon-Langlade.

**Histórico:** Hasta 1952 solo números de serie sin códigos de área. Del 2 de enero de 1952 al 2000, el número fue `SPM`.

**975:** El código INSEE no aparece en la serie normal. Está documentado en la serie administrativa 1992-2008 y en una serie de garaje. La Wikipedia alemana escribe que se puede insertar un campo derecho con `975`. La Wikipedia en inglés muestra un letrero norteamericano con `975`. Por lo tanto, no se demuestra una asignación coherente de `975` para nuevos registros; por lo tanto, la entrada se establece en `is_active: false`.

**No registrado:** `D` en la antigua serie administrativa `D 1 SPM` (carta funcional), `W` para garajes, series diplomáticas y de autoridad.

**Lagunas:** No se ha podido aclarar oficialmente si los nuevos carteles de hoy tienen regularmente un jardín derecho con `975`. La serie `SPM … W` para talleres sólo está formulada como “estaría reservada” en la Wikipedia francesa.

## Fuentes

# Fuentes PM

- https://en.wikipedia.org/wiki/Saint_Pierre_and_Miquelon
- https://en.wikipedia.org/wiki/Vehicle_registration_plates_of_France
- https://fr.wikipedia.org/wiki/Plaque_d%27immatriculation_de_l%27outre-mer_fran%C3%A7ais
- -https://de.wikipedia.org/wiki/Kfz-Kennzeichen_(Frankreich)
- -https://de.wikipedia.org/wiki/Systematik_der_Kfz-Kennzeichen_(Frankreich)
- https://francoplaque.fr/site_html/spm.html
- https://francoplaque.fr/site_html/f_dom_f.html
- https://francoplaque.fr/site_html/f_dom_e.html
- https://francoplaque.fr/site_html/f_rec1f.html
- https://www.inaxys.com/ressources/domtom.php
- https://www.insee.fr/fr/information/7929495

## Códigos

| Código | Posición | Tipo | Región | Región superior | Activo | Notas |
| --- | --- | --- | --- | --- | --- | --- |
| SPM | prefix | letters | Saint-Pierre-et-Miquelon | Saint-Pierre und Miquelon | sí | Desde el 7 de diciembre de 2000: SPM, luego de uno a tres dígitos y una letra de serie (por ejemplo, SPM 1 A). Denota toda la autoridad local, no Saint-Pierre o Miquelon-Langlade por separado. Desviación del formato francés 000 A 975 porque los residentes querían mantener SPM. |
| SPM | suffix | letters | Saint-Pierre-et-Miquelon | Saint-Pierre und Miquelon | no | Históricamente, del 2 de enero de 1952 al 2000: de uno a cuatro dígitos, luego SPM (por ejemplo, 9287 SPM). |
| 975 | embedded | numbers | Saint-Pierre-et-Miquelon | Saint-Pierre und Miquelon | no | Histórico: Código de área en serie especial, no en la serie SPM normal. Serie Administrativa del 2 de enero de 1992 al 31 de diciembre de 2008 en formato 975D-1001A. Serie de garaje con el sufijo asignado 975 (0409 W 975, observado en 2011). 975N-1265A fotografiado en Saint-Pierre. |
