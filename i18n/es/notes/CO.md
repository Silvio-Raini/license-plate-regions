# Colombia (CO)

**Actual:** Las placas de turismo llevan tres letras y tres dígitos. La indicación geográfica es el nombre, estampado en relieve abajo, del municipio en el que se lleva el expediente del vehículo (Ficha técnica MT-001). La Dirección General de Transporte abrevia los nombres largos. Las placas de motocicleta llevan en su lugar COLOMBIA y ningún nombre de lugar. Hoy en día, la serie de letras no es un indicador geográfico fiable.

La leyenda de lugar sigue vigente (datos de diciembre de 2026). El proyecto de ley «Una placa, un país» (137/2022C) para suprimir el nombre del municipio fue archivado. En octubre de 2026, el Ministerio de Transporte remite a la Ficha técnica MT-001.

**Conjunto de datos:** 230 registros para 217 municipios (incluidos Bogotá y San Andrés); de esos registros, 213 están activos y 17 inactivos. 229 registros proceden del catálogo de coleccionistas y uno de Global License Plates.

- **Origen:** Salvo en el caso de B/BMEJA, el texto de la placa (`code`) procede de la columna PLACA del catálogo público de coleccionistas del grupo de Flickr «placas». Se incluyen las filas con texto de placa y al menos una URL de foto. El texto se ha tomado sin modificaciones; solo se eliminaron los espacios iniciales y finales. Los registros del catálogo están fechados en su mayoría en 2008–2009; el más reciente, en 2014.
- **Verificación:** No se examinaron las fotos. Las abreviaturas que difieren del nombre del lugar (por ejemplo, C. BOLIVAR, LA UNION V.) y las filas separadas para varias grafías de un mismo lugar demuestran que la columna reproduce el texto impreso en la placa. 42 de las 43 inscripciones de Global License Plates coinciden exactamente. La forma divergente B/BMEJA (catálogo: B/BERMEJA) se incluye como variante adicional para Barrancabermeja.
- **Estado de la lista:** incompleta y no oficial. No se encontró ninguna lista completa y oficial de las leyendas de municipios y abreviaturas impresas.
- **`position: suffix`:** La leyenda figura en una línea aparte debajo de la combinación de tres letras y tres dígitos y no forma parte de la combinación en sí. `code_type` es `letters`, aunque el texto contenga puntos o barras oblicuas.
- **Nombres:** `region_name` es la ciudad y `parent_region` el departamento que figuran en el catálogo, cada uno con la grafía oficial de la lista de municipios DIVIPOLA del DANE. Bogotá es un distrito capital independiente (en el catálogo figura bajo Cundinamarca) y por ello tiene como `parent_region` «Colombia».
- **Depuración:** Las dos filas EL BORDO y PATIA (EL BORDO), que tienen el mismo texto EL BORDO, se han fusionado en un solo registro para Patía. En el catálogo, Rivera figura bajo Tolima; según el DANE, un municipio con ese nombre existe únicamente en Huila, por lo que se ha clasificado allí. BARBOSA existe en Antioquia y en Santander y por eso aparece dos veces en la lista. ARMERO/GUAYABAL se ha incorporado porque Carros y Clásicos confirma que ambos nombres figuran juntos en la placa.

**Regla para `is_active`:**
- La base es el conjunto de datos del RUNT sobre los organismos de tránsito (`tipo_actor = 'OT'`, consultado en su totalidad con 7.019 reportes mensuales, datos del 14 de octubre de 2026). Los datos del RUNT sirven solo para el cotejo y no aportan ningún texto de placa.
- Un municipio se considera activo si al menos uno de sus organismos de tránsito certificó en alguno de los meses de enero a julio de 2026 (`certifico = 'SI'`). Julio de 2026 es el último mes completo; los meses con datos incompletos, agosto y diciembre de 2026, no se tienen en cuenta.
- Los 7 municipios sin coincidencias se comprobaron uno por uno. En el cotejo no hubo discrepancias de nombres. El criterio decisivo fue el conjunto de datos del RUNT sobre el parque automotor (datos del 22 de diciembre de 2026): si muestra nuevas matriculaciones para 2026, la leyenda está activa.
- Activos adicionalmente por este motivo (3): MARIQUITA (Tolima, 4.312 matriculaciones), TULUA (Valle del Cauca, 4.740), TUNJA (Boyacá, 6.337).
- Siguen inactivos porque no hay documentado ningún organismo de tránsito actual que realice matriculaciones (4):
  - AQUITANIA (Boyacá): ninguna matriculación en el parque automotor, ninguna sede del instituto de tránsito ITBOY.
  - BARAYA (Huila): ninguna matriculación en el parque automotor; un directorio privado menciona el cierre de la sucursal en 2003.
  - CAMPOALEGRE (Huila): el instituto ITTC figura en la lista, pero no certificó de enero a julio de 2026; el parque automotor no contiene matriculaciones.
  - LA UNION (Antioquia): últimas matriculaciones en el parque automotor en 2004.
- Para los demás municipios sigue rigiendo la regla básica. ARANZAZU (Caldas) es el único de ellos sin nuevas matriculaciones en 2026 (las últimas, en 2024) y permanece activo.
- Cuando hay varias grafías para un mismo municipio, solo está activa la que tiene más URL de fotos en el catálogo (9 municipios). Las otras 11 están inactivas: 10 formas documentadas con menor frecuencia en el catálogo y B/BMEJA, que solo figura en Global License Plates. La fecha del catálogo no sirve para este fin, porque aparece junto al usuario que subió la foto y no documenta ningún año de expedición. En todos estos casos no está documentado qué forma se expide hoy:
  - Barrancabermeja: activa B/BERMEJA; inactiva B/BMEJA
  - Ciudad Bolívar: activa C. BOLIVAR; inactiva CIUDAD BOLIVAR
  - Floridablanca: activa FLORIDABLANCA; inactiva FDA. BLANCA
  - Puerto Asís: activa PTO. ASIS; inactiva PUERTO ASIS
  - Santa Rosa de Cabal: activa S. ROSA CABAL; inactivas STA. R. CABAL, STA. ROSA CABAL, STA R. DE CABAL
  - Santa Fé de Antioquia: activa STAFE DE ANT.; inactiva STAFE ANT.
  - Socorro: activa SOCORRO; inactiva EL SOCORRO
  - Villa de Leyva: activa VILLADELEYVA; inactiva V. DE LEYVA
  - Villavicencio: activa VILLAVICENCIO; inactiva V/VICENCIO
- Bogotá: BOGOTA D.C. está activa; BOGOTA D.E. y STFE DE BOGOTA son históricas según los periodos documentados. Ambas figuran también en el catálogo.

**Filas del catálogo omitidas (17 de 247):**
- Texto de placa sin URL de foto (1): EL GUAMO (Guamo, Tolima).
- Sin texto de placa ni URL de foto (16): AMBORCO-PALERMO (HUILA), BOLIVAR (CAUCA), CAREPA (ANTIOQUIA), CONVENCION (NORTE DE SANTANDER), EL ALISAL (ARAUCA), LA MACARENA (META), LERIDA (TOLIMA), MAICAO (GUAJIRA), MALAMBO (ATLANTICO), PUERTO INIRIDA (GUAINIA), ROVIRA (TOLIMA), SAN JOSE DEL GUAVIARE (GUAVIARE), SAN VICENTE DEL CAGUAN (CAQUETA), SANTA ROSA DEL SUR (BOLIVAR), SARAVENA (ARAUCA), TARQUI (HUILA).
- No se omitió ninguna fila a causa de un texto de placa poco claro o ambiguo.

**Histórico, imposible de registrar como lista completa:**
- Antes de 1972, los departamentos y municipios expedían sus propias placas. 1967–1972: una letra en las capitales de departamento y dos en los organismos de tránsito municipales. Sin lista completa de letras.
- 1972–1988, placas negras: dos letras colocadas una encima de la otra designaban la ciudad. Solo están documentados en más de una ocasión AA Bogotá, KA Medellín y H para el Eje Cafetero o antiguo Caldas. Para los vehículos de transporte comercial de pasajeros y carga (servicio público), Carros y Clásicos menciona S Bogotá, T Antioquia, V Valle, W Viejo Caldas, X Santander. No se trata de una tabla de correspondencias completa.
- A partir de 1988, en un principio series iniciales que evocaban la ciudad (entre otras, BAA Bogotá, MLA Medellín, CAA Cali). Abandonadas posteriormente.
- Leyendas de Bogotá: BOGOTA D.E. hasta 1991, STFE DE BOGOTA 1991–2000, BOGOTA D.C. desde 2000.

**Lagunas:**
- Falta una leyenda para 79 de los 292 municipios activos según el RUNT (organismo de tránsito que certifica o nuevas matriculaciones en 2026). Las grafías más recientes, desde aproximadamente 2010, apenas están registradas.
- No está confirmado oficialmente si una grafía marcada como activa se sigue expidiendo hoy exactamente de esa forma.
- La lista de coleccionista de authorandbookinfo.com está incompleta, contiene espacios en blanco y correspondencias con «o», y no se ha incorporado.
- Un artículo de El Tiempo (2025) menciona otras letras sueltas, pero las describe como letras que nunca fueron uniformes ni plenamente oficiales, y fue elaborado con ayuda de IA. No incorporado.
- Las placas de Cartagena pueden llevar CARTAGENA encima de la serie y COLOMBIA en la parte inferior; se trata de una variante de diseño, no de una segunda lista de códigos.
