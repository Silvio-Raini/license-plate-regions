# San Pedro y Miquelón (PM)

- Continente: América del Norte
- Registros: 3 (1 activo, 2 inactivos)
- Datos: [`PM.json`](../../data/countries/PM.json)
- Notas: [`PM.md`](../../notes/PM.md)
- Fuentes: [`PM.md`](../../sources/PM.md)

## Información adicional

# San Pedro y Miquelón (PM)

3 registros: 1 activo (`SPM` como prefijo), 2 históricos (`SPM` como sufijo, `975`).

**Actual:** Sistema propio, distinto del SIV francés. Desde el 7 de diciembre de 2000: `SPM` + 1–3 dígitos + letra de serie. No hay códigos separados para los municipios de Saint-Pierre y Miquelon-Langlade.

**Histórico:** Hasta 1952, solo números de serie sin código territorial. Del 2 de enero de 1952 a 2000, `SPM` iba detrás del número.

**975:** El código INSEE no aparece en la serie normal. Está documentado en la serie administrativa 1992–2008 y en una serie de garaje. La Wikipedia en alemán escribe que puede añadirse un campo a la derecha con `975`. La Wikipedia en inglés muestra una placa norteamericana con `975`. Con ello no queda documentada una asignación sistemática de `975` en las nuevas matriculaciones; por eso el registro tiene el valor `is_active: false`.

**No registrado:** `D` en la antigua serie administrativa `D 1 SPM` (letra de función), `W` para garajes, series diplomáticas y de organismos públicos.

**Lagunas:** No fue posible aclarar mediante fuentes oficiales si las placas nuevas llevan hoy habitualmente un campo a la derecha con `975`. En la Wikipedia en francés, sobre la serie `SPM … W` para garajes solo se dice que «estaría reservada».

## Fuentes

# Fuentes PM

- https://en.wikipedia.org/wiki/Saint_Pierre_and_Miquelon
- https://en.wikipedia.org/wiki/Vehicle_registration_plates_of_France
- https://fr.wikipedia.org/wiki/Plaque_d%27immatriculation_de_l%27outre-mer_fran%C3%A7ais
- https://de.wikipedia.org/wiki/Kfz-Kennzeichen_(Frankreich)
- https://de.wikipedia.org/wiki/Systematik_der_Kfz-Kennzeichen_(Frankreich)
- https://francoplaque.fr/site_html/spm.html
- https://francoplaque.fr/site_html/f_dom_f.html
- https://francoplaque.fr/site_html/f_dom_e.html
- https://francoplaque.fr/site_html/f_rec1f.html
- https://www.inaxys.com/ressources/domtom.php
- https://www.insee.fr/fr/information/7929495

## Códigos de matrícula

| Código | Posición | Tipo | Región | Región superior | Activo | Notas |
| --- | --- | --- | --- | --- | --- | --- |
| SPM | prefix | letters | Saint-Pierre-et-Miquelon | Saint-Pierre und Miquelon | sí | Desde el 7 de diciembre de 2000: SPM, seguido de uno a tres dígitos y una letra de serie (p. ej., SPM 1 A). Identifica a la colectividad territorial en su conjunto, no a Saint-Pierre o Miquelon-Langlade por separado. Se aparta del formato francés 000 A 975 porque los habitantes querían conservar SPM. |
| SPM | suffix | letters | Saint-Pierre-et-Miquelon | Saint-Pierre und Miquelon | no | Histórico del 2 de enero de 1952 a 2000: de uno a cuatro dígitos seguidos de SPM (p. ej., 9287 SPM). |
| 975 | embedded | numbers | Saint-Pierre-et-Miquelon | Saint-Pierre und Miquelon | no | Histórico: código territorial en series especiales, no en la serie SPM normal. Serie administrativa del 2 de enero de 1992 al 31 de diciembre de 2008 con el formato 975D-1001A. Serie de garaje con el sufijo 975 documentada (0409 W 975, observada en 2011). 975N-1265A fotografiado en Saint-Pierre. |
