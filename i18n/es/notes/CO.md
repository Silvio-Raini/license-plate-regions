# Colombia (CO)

**Actual:** Las placas de automóvil llevan tres letras y tres dígitos. La indicación geográfica es el nombre del municipio donde se lleva el expediente del vehículo, grabado en la parte inferior (Ficha técnica MT-001). La Dirección General de Transporte abrevia los nombres largos. Las placas de motocicleta llevan en su lugar COLOMBIA y ningún nombre de lugar. Hoy la serie de letras no es geográfica de forma fiable.

La leyenda del lugar sigue vigente (a diciembre de 2026). El proyecto de ley «Una placa, un país» (137/2022C) para eliminar el nombre del municipio fue archivado. En octubre de 2026 el Ministerio de Transporte remite a la Ficha técnica MT-001.

**Conjunto de datos:** 230 registros para 217 municipios (incluidos Bogotá y San Andrés), de los cuales 213 están activos y 17 inactivos. 229 registros proceden del catálogo de coleccionistas y uno de Global License Plates.

- **Origen:** Salvo B/BMEJA, el texto de la placa (`code`) procede de la columna PLACA del catálogo público de coleccionistas del grupo de Flickr «placas». Se incluyen las filas con texto de placa y al menos una URL de foto. El texto se toma sin cambios; solo se eliminaron los espacios al inicio y al final. Las entradas del catálogo están fechadas mayoritariamente en 2008–2009, la más reciente en 2014.
- **Verificación:** Las fotos no se revisaron. Que la columna reproduce el texto impreso en la placa lo muestran las abreviaturas que difieren del nombre del lugar (como C. BOLIVAR, LA UNION V.) y las filas separadas para varias grafías del mismo lugar. 42 de las 43 inscripciones de Global License Plates coinciden exactamente. La forma divergente B/BMEJA (catálogo: B/BERMEJA) se incluye como variante adicional para Barrancabermeja.
- **Estado de la lista:** incompleta y no oficial. No se encontró una lista completa y oficial de las leyendas de municipio y abreviaturas impresas.
- **`position: suffix`:** La leyenda ocupa una línea propia debajo de la combinación de tres letras y tres dígitos y no forma parte de la combinación misma. `code_type` es `letters`, aunque el texto contenga puntos o barras.
- **Nombres:** `region_name` es la ciudad y `parent_region` el departamento del catálogo, cada uno con la grafía oficial de la lista de municipios DANE DIVIPOLA. Bogotá es un distrito capital propio (en el catálogo bajo Cundinamarca) y por eso tiene `parent_region` «Kolumbien».
- **Depuración:** Las dos filas EL BORDO y PATIA (EL BORDO) con el mismo texto EL BORDO se fusionan en un registro para Patía. Rivera figura en el catálogo bajo Tolima; según el DANE solo existe un municipio con ese nombre en Huila, por lo que se asigna allí. BARBOSA existe en Antioquia y Santander y por eso aparece dos veces en la lista. ARMERO/GUAYABAL se incluye porque Carros y Clásicos confirma que ambos nombres figuran juntos en la placa.

**Regla para `is_active`:**
- La base es el conjunto de datos RUNT de los organismos de tránsito (`tipo_actor = 'OT'`, descargado completo con 7019 reportes mensuales, a 14.10.2026). Los datos del RUNT solo sirven para cotejar y no aportan texto de placa.
- Un municipio se considera activo si al menos un organismo de tránsito allí certificó en alguno de los meses de enero a julio de 2026 (`certifico = 'SI'`). Julio de 2026 es el último mes completo; los meses incompletos de agosto y diciembre de 2026 no cuentan.
- Los 7 municipios sin coincidencia se revisaron uno por uno. No hubo diferencias de nombre en el cotejo. Fue determinante el conjunto de datos RUNT del parque automotor (a 22.12.2026): si muestra nuevas matrículas para 2026, la leyenda está activa.
- Activos adicionalmente por ello (3): MARIQUITA (Tolima, 4312 matrículas), TULUA (Valle del Cauca, 4740), TUNJA (Boyacá, 6337).
- Siguen inactivos porque no consta un organismo de tránsito actual para matrículas (4):
  - AQUITANIA (Boyacá): sin matrículas en el parque automotor, sin sede del instituto de tránsito ITBOY.
  - BARAYA (Huila): sin matrículas en el parque automotor; un directorio privado menciona el cierre de la sede en 2003.
  - CAMPOALEGRE (Huila): El instituto ITTC figura en la lista, pero no certificó de enero a julio de 2026; el parque automotor no contiene matrículas.
  - LA UNION (Antioquia): últimas matrículas en el parque automotor en 2004.
- Para los demás municipios sigue aplicándose la regla básica. ARANZAZU (Caldas) es el único de ellos sin nuevas matrículas en 2026 (las últimas en 2024) y sigue activo.
- Cuando hay varias grafías para el mismo municipio, solo está activa la que tiene más URL de fotos en el catálogo (9 municipios). Las 11 restantes están inactivas: 10 formas documentadas con menos frecuencia en el catálogo y B/BMEJA, que solo figura en Global License Plates. La fecha del catálogo no sirve para ello porque aparece junto a quien subió la foto y no acredita un año de emisión. Qué forma se emite hoy no está documentado en ninguno de estos casos:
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
- Sin texto de placa y sin URL de foto (16): AMBORCO-PALERMO (HUILA), BOLIVAR (CAUCA), CAREPA (ANTIOQUIA), CONVENCION (NORTE DE SANTANDER), EL ALISAL (ARAUCA), LA MACARENA (META), LERIDA (TOLIMA), MAICAO (GUAJIRA), MALAMBO (ATLANTICO), PUERTO INIRIDA (GUAINIA), ROVIRA (TOLIMA), SAN JOSE DEL GUAVIARE (GUAVIARE), SAN VICENTE DEL CAGUAN (CAQUETA), SANTA ROSA DEL SUR (BOLIVAR), SARAVENA (ARAUCA), TARQUI (HUILA).
- No se omitió ninguna fila por texto de placa poco claro o ambiguo.

**Histórico, no registrable como lista completa:**
- Antes de 1972, departamentos y municipios emitían sus propias placas. 1967–1972: una letra en las capitales de departamento, dos en los organismos de tránsito municipales. No hay lista completa de letras.
- 1972–1988, placas negras: dos letras superpuestas designaban la ciudad. Solo están documentadas varias veces AA Bogotá, KA Medellín y H para el Eje Cafetero o el antiguo Caldas. Para el servicio público, Carros y Clásicos menciona S Bogotá, T Antioquia, V Valle, W Viejo Caldas, X Santander. No es una asignación completa.
- Desde 1988, al principio series iniciales vinculadas a ciudades (entre otras BAA Bogotá, MLA Medellín, CAA Cali). Abandonadas más tarde.
- Leyendas de Bogotá: BOGOTA D.E. hasta 1991, STFE DE BOGOTA 1991–2000, BOGOTA D.C. desde 2000.

**Lagunas:**
- Falta una leyenda para 79 de los 292 municipios activos según el RUNT (organismo de tránsito certificador o nuevas matrículas en 2026). Las grafías más recientes desde aproximadamente 2010 apenas están recogidas.
- No está confirmado oficialmente si una grafía marcada como activa se sigue emitiendo hoy exactamente así.
- La lista de coleccionistas de authorandbookinfo.com está incompleta, contiene huecos y asignaciones alternativas y no se incorporó.
- Un artículo de El Tiempo (2025) menciona otras letras sueltas, pero las señala como nunca uniformes ni plenamente oficiales y fue elaborado con apoyo de IA. No incorporado.
- Las placas de Cartagena pueden llevar CARTAGENA encima de la serie y COLOMBIA abajo; es una variante de diseño, no una segunda lista de códigos.
