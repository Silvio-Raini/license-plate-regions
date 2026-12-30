# Estados Unidos (US)

Estas indicaciones reúnen las notas de investigación de la parte 1 y la parte 2. No se han añadido datos nuevos. Los conjuntos de datos de ambas partes figuran juntos en el archivo del país. Como se señala en la parte 2, Puerto Rico y las Islas Vírgenes de los Estados Unidos figuran en sus propios archivos, correspondientes a `PR` y `VI`.

## Parte 1: de Alabama a Montana y District of Columbia

`country_code` es `US` en todos los casos. Se registran los indicadores geográficos visibles: números de condado, letras de condado, nombres de condado, códigos municipales, letras de troop y letras documentadas de las oficinas de expedición. No se registran las placas gubernamentales, militares y diplomáticas ni las letras de peso y de mes.

Los nombres de condado usados como código siguen la grafía oficial de las listas de condados. La tipografía o la abreviatura exacta de cada placa no se ha comprobado condado por condado.

### Actualmente con indicador geográfico

- **Alabama:** número de condado 1–67 al principio. 1 Jefferson, 2 Mobile, 3 Montgomery, 4–67 por orden alfabético. Desde 1941, con una interrupción en 1976–1981.
- **Connecticut:** 140 códigos municipales en placas municipales, no en turismos estándar.
- **Florida:** nombre del condado en la parte inferior, disponible como opción en lugar de Sunshine State o In God We Trust. No disponible en Miami-Dade County. Nombre histórico Dade hasta aproximadamente 1994.
- **Georgia:** nombre del condado en la parte inferior desde 1971, con In God We Trust como opción.
- **Hawaii:** primera letra. H/Z Hawaiʻi, K Kauaʻi, M/L Maui, las demás letras salvo I, O, Q Honolulu.
- **Idaho:** código de condado desde 1945, p. ej. 1A Ada, 10B Butte, V Valley.
- **Indiana:** número de condado 01–92 en la esquina inferior.
- **Iowa:** nombre del condado en la parte inferior desde 1979.
- **Kansas:** código de condado de dos letras desde 1951, hoy preimpreso.
- **Kentucky:** nombre del condado desde 1927, hoy en una pegatina.
- **Michigan:** placas de sheriff con número de condado alfabético 1–83. Turismos estándar sin código de condado.
- **Mississippi:** nombre del condado en la parte inferior y prefijo de dos letras. La tercera letra forma parte del número de serie.
- **Montana:** número de condado 1–56 desde 1934, sin cambios. Placas opcionales sin código de condado.

### Sin indicador de condado actual en las placas estándar

Alaska, Arizona, Arkansas, California, Colorado, Delaware, District of Columbia, Illinois, Louisiana, Maine, Maryland, Massachusetts, Minnesota, Missouri. Los códigos históricos figuran en el JSON siempre que haya una lista documentada. Delaware, District of Columbia, Illinois, Maine, Maryland, Massachusetts, Minnesota y Missouri no tenían códigos de condado en las fuentes examinadas. Alaska: no se encontraron códigos de borough. District of Columbia muestra el nombre de la jurisdicción, sin subregiones.

### Histórico, registrado adicionalmente

Arizona: códigos de condado 1922–1944 y nombres de condado 1936–1938; Arkansas 1957–1967; California: oficinas de expedición 1929–1933; Colorado 1932–1999; Florida: números 1938–1977; Georgia: números 1957–1970; Hawaii 1940 y letras más antiguas de Honolulu; Idaho 1934–1944; Indiana: letras 1950–1962, números 1963–2008, desbordamiento 93–99, nombre del condado en una pegatina hacia 1987–1993; Iowa: códigos 1922–1984; Kansas: números 1930–1950; troop de la Louisiana State Police 1964–1996; Michigan 1939–1969; Mississippi: números y letras 1961–1973 y bloques de letras a partir de 1976.

### Lagunas

- Alabama 1976–1981: condado en una pegatina, texto exacto no documentado.
- Arizona 1929: bloques de números sin lista de códigos; 1930–31: la letra de arriba a la izquierda está registrada; 1945–1946: codificación por condado, pero sin lista; 1947–1958: solo allaboutlicenseplates.
- Arkansas: ShopLicensePlates y allaboutlicenseplates coinciden en la asignación de los números, pero no en el año del cambio (1961 y 1963, respectivamente).
- California: 1921–1928 solo bloques de números, no registrados como códigos. 1930 tomado de California Highways and Public Works. 1932–1933 solo allaboutlicenseplates. 1934–1940 y las oficinas posteriores solo se conocen de forma fragmentaria, por lo que no se han incluido. allaboutlicenseplates escribe además que California nunca usó códigos de condado; las letras de las oficinas no son códigos de condado.
- Colorado: la tabla de Wikipedia de los bloques efectivamente asignados no contiene I, O ni Q. No se detalla por separado si a partir de julio de 1992 aparecieron algunas combinaciones con I/O.
- Iowa 1922–1927: solo allaboutlicenseplates. La lista de condados de Wikipedia afirma que el número alfabético ya estuvo vigente en 1922–1978; la tabla de placas lo contradice para los primeros años. Los bloques de letras de Iowa 1985–1996 no se han incluido porque las listas de coleccionistas son contradictorias.
- Michigan 1933–1939: bloques de números sin asignación completa, salvo los códigos de letras de 1939. 1979–1982: series por condado, sin lista de códigos. Wikipedia da HJ-HH para Macomb en 1942–1943; se ha utilizado el rango de allabout.
- Mississippi: asignación de letras 1963–1968 solo según allaboutlicenseplates. La tabla de bloques de Wikipedia está marcada como incompleta; la columna 2018–actualidad recoge los 82 condados.
- Kentucky: el indicador visible es el nombre del condado. No está documentado ningún número de condado impreso.
- Louisiana antes de 1964: asignación en bloques por oficina, ningún código visible documentado.
- La grafía exacta de los nombres de condado en las placas de Florida, Georgia, Iowa, Kentucky y Mississippi no se ha comprobado caso por caso.

## Parte 2: de Nebraska a Wyoming

Datos del 30 de diciembre de 2026. 26.043 registros, de los cuales 729 son activos y 25.314 históricos.

Los estados sin registro propio en el archivo JSON no tienen en las placas estándar códigos de condado actuales ni históricamente documentados. Es el caso de North Dakota, Oregon, Pennsylvania, Rhode Island, South Carolina, Utah, Vermont, Virginia, West Virginia y Wisconsin. West Virginia codifica el mes de vencimiento, no el condado. Wisconsin codificaba antes las clases de peso.

### Sistemas actuales

- **Nebraska:** número de condado antes del guion en 90 condados. Douglas (1), Lancaster (2) y Sarpy (59) utilizan el formato ABC 123 desde 2002. Los mismos números siguen activos en las County Message Plates.
- **Wyoming:** número de condado 1–23 en el borde izquierdo, se sigue asignando. El 99 es una placa de coche de alquiler y no está incluido.
- **South Dakota:** número de condado desde 1987, con el esquema de 1956. 66 números activos. Washabaugh (66) terminó en 1983.
- **Ohio:** lo habitual es el nombre del condado en la pegatina inferior. El número 01–88 sigue disponible previa solicitud y en las placas especiales. Ambas formas están activas.
- **Tennessee:** nombre del condado en la pegatina inferior, actual.
- **Texas:** nombre del condado en la pegatina de matriculación, no en la serie de la placa. 254 condados. En los turismos la pegatina va en el parabrisas; en los demás casos, en la placa trasera.
- **New Jersey:** placas estándar sin código de condado desde 1959. La primera letra de las «courtesy plates» sigue siendo un código de condado.
- **North Carolina:** serie especial OBX para Dare County desde 1999.

### Sistemas históricos

- Nebraska: códigos de letras en 1951 y después de nuevo números. Más tarde, números de condado apilados: 5/9 para Sarpy (desde la base 1972–75 hasta 2001) y 2/1 para Scotts Bluff (solo 1976–83).
- Nevada 1954–1981, New Hampshire 1949–1979, Washington 1935–1981: códigos de letras, rangos desglosados por completo.
- New Jersey 1926–1938: letras sueltas; 1939–1958: bloques de dos letras.
- New Mexico: números 1947–1974 y después nombre del condado en la pegatina superior hasta después de 1996. Cibola no se creó hasta 1981.
- New York: en 1922–1970 el condado iba implícito en las series asignadas, con muchas excepciones. Se ha desglosado por completo la asignación inicial de 1973.
- Oklahoma: números 1940–1962, dos letras 1963–1982, tres letras hasta 2009, abreviatura del condado en la pegatina del mes hasta 2024. En 1939 se asignaban bloques de series por condado y delegación.
- Tennessee: números de condado 1939–1965 y 1971–1988; entre ambos periodos, nombre del condado en la pegatina.
- South Dakota: números 1925–1955, letras 1976–1980, nombre del condado en la pegatina superior 1981–1986.

### Casos especiales

- En Oklahoma, Tennessee y South Dakota, un mismo número puede designar condados distintos según el periodo. Cada periodo figura en `notes`.
- New Jersey 1939: allaboutlicenseplates y la lista de Moini difieren en varios límites de bloque. Ambas asignaciones están incluidas y señaladas en `notes`.
- South Dakota: Wikipedia recoge Shannon / Oglala Lakota. allaboutlicenseplates sitúa el cambio de nombre en 2023 y menciona los códigos adicionales HG, LC y UO para 1976–1980.
- Pegatinas de Oklahoma: según Wikipedia, las abreviaturas de condado figuraron en la pegatina a partir de 2010; desde 2024 ya no se expiden. allaboutlicenseplates sitúa el inicio de las pegatinas en 2011. `is_active` es false porque las abreviaturas ya no se asignan.
- Tennessee: Wikipedia fecha los bloques de números posteriores en 1976–1983 y 1983–1988, y allaboutlicenseplates en 1977–1983 y 1984–1988. Los números en sí coinciden; se utilizan los años de Wikipedia.
- New York: en la tabla de Wikipedia, CTT figura tanto para Cattaraugus como para St. Lawrence.

### Lagunas

- New York antes de 1973: no se ha consultado ninguna lista completa de series por condado. allaboutlicenseplates menciona innumerables excepciones y solo da ejemplos de asignaciones.
- Oklahoma 1981–2009: las indicaciones con asterisco o doble asterisco de la tabla de Wikipedia (`AI*`, `Q**`, `I**`, `T**`) no se han desglosado por completo porque la tabla no define el asterisco. Se han desglosado por completo los códigos de dos letras, la adición de otra letra señalada con «…» y los rangos indicados expresamente.
- Oklahoma 1939: Oklahoma County, Osage, Washington, Nowata y Rogers usaban series mixtas con dígitos, no prefijos formados solo por dos letras. Estos bloques no se han incluido como códigos.
- New Mexico y South Dakota: la inscripción exacta del nombre del condado en la pegatina (con o sin «County») no está documentada mediante una foto de la placa. Se ha incluido el nombre del condado.
- Virginia: la lista de códigos de tipo consultada menciona, entre otros, CH para Chesterfield County y CK para Chesapeake City. Se trata de una lista de placas especiales, no de un sistema completo por condados, por lo que esos códigos no se han incorporado como códigos de condado.
- Wisconsin: las placas tribales, entre ellas la de Menominee, no son códigos de condado de la serie estándar. No se ha incorporado una lista completa de tribus.
- South Dakota: Armstrong County y Washington County no tenían números propios; sus placas se expedían desde otros condados. allaboutlicenseplates menciona además los códigos sin aclarar BB, MB, MF, MG, MK y MM.
- Ohio antes de 1983: las series se asignaban en bloques por condado; no se ha consultado ninguna lista de bloques.
