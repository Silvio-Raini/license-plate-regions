# Colombia (CO)

- Continente: América del Sur
- Registros: 230 (213 activos, 17 inactivos)
- Datos: [`CO.json`](../../data/countries/CO.json)
- Notas: [`CO.md`](../../notes/CO.md)
- Fuentes: [`CO.md`](../../sources/CO.md)

## Información adicional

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

## Fuentes

# Fuentes CO

- http://www.itboy.gov.co/attachments/article/1267/1267_ANEXO%20No.%203.pdf
- https://es.wikipedia.org/wiki/Matr%C3%ADcula_(autom%C3%B3viles)
- https://es.wikipedia.org/wiki/Anexo:Matr%C3%ADculas_automovil%C3%ADsticas_de_Colombia
- https://en.wikipedia.org/wiki/Vehicle_registration_plates_of_Colombia
- https://globallicenseplates.com/en/countries/colombia/region-codes/
- https://globallicenseplates.com/es/countries/colombia/
- https://matriculasdelmundo.com/colombia.html
- https://www.eltiempo.com/economia/cuando-se-empezaron-a-usar-las-placas-en-los-carros-790482
- https://www.eltiempo.com/cultura/gente/que-revela-la-primera-letra-de-las-placas-en-colombia-el-codigo-oculto-de-su-lugar-de-matricula-3461185
- https://www.carrosyclasicos.com/cronicas/item/2089-historia-de-las-placas-colombianas
- https://www.museodeltransporte.co/post/placas
- http://authorandbookinfo.com/kingkong/where/co.htm
- http://www.worldlicenseplates.com/world/SA_COLO.html

## Catálogo de coleccionistas y cotejo
- https://docs.google.com/spreadsheets/d/1-1AgfQi1RigLdLw_znwSLvT2YrpxWrYqEx3g_oC_zLY/export?format=csv (catálogo de coleccionistas, texto de placa)
- https://www.flickr.com/groups/placas/ (grupo de Flickr asociado al catálogo)
- https://www.datos.gov.co/resource/epfm-5fhb.json?$where=tipo_actor='OT'&$limit=50000 (organismos de tránsito del RUNT, solo para `is_active`)
- https://www.datos.gov.co/Transporte/CRECIMIENTO-DEL-PARQUE-AUTOMOTOR-RUNT2-0/u3vn-bdcy (parque automotor del RUNT, nuevas matriculaciones en 2026 en Mariquita, Tuluá y Tunja)
- https://simutsas.com/tarifas/ (Tuluá, tarifas de 2026 para la primera matriculación)
- https://transitotunja.com/6-matricula-inicial-vehiculo-servicio-particular/ (Tunja, primera matriculación)
- https://sansebastiandemariquita-tolima.gov.co/NuestraAlcaldia/Funcionarios/Paginas/Secretar%C3%ADa-de-Transito-y-Movilidad.aspx (Mariquita, organismo de tránsito)
- https://www.itboy.gov.co/index.php?Itemid=778&catid=118&id=1626%3Anoticia4&option=com_content&view=article (sedes del ITBOY, sin Aquitania)
- https://tecnoautos.com/actualidad/directorio/secretaria-de-transito-y-transporte-baraya-huila-codigo-dane-41078/ (Baraya, cierre en 2003)
- https://campoalegre-huila.gov.co/NuestraAlcaldia/SaladePrensa/Paginas/MINISTERIO-DE-TRANSPORTE-RECLASIFICO-EL-TRANSITO-DE-CAMPOALEGRE.aspx (Campoalegre, ITTC 2022)
- https://www.datos.gov.co/resource/gdxc-w37w.json?$limit=2000 (DANE DIVIPOLA, nombres oficiales)
- https://www.camara.gov.co/una-placa-un-pais-1750/ (proyecto de ley archivado para abolir la leyenda de lugar)
- https://www.arielapp.co/es/biblioteca/documento/mintransporte-concepto-20261341554491-de-2026-ea8a59dc (Mintransporte 2026, Ficha técnica MT-001)

## Constancias de cada leyenda
- ACACIAS (Acacías, Meta): http://www.flickr.com/photos/pattoncito/2657958778/
- AGUACHICA (Aguachica, Cesar): http://www.flickr.com/photos/28970769@N02/3666382063/
- AGUADAS (Aguadas, Caldas): http://www.flickr.com/photos/28970769@N02/3437170262/
- AGUAZUL (Aguazul, Casanare): http://www.flickr.com/photos/28970769@N02/4385047379
- ALVARADO (Alvarado, Tolima): http://www.flickr.com/photos/gerente/2532438412/
- ANDALUCIA (Andalucía, Valle del Cauca): http://www.flickr.com/photos/proximacosecha/2559559670
- ANDES (Andes, Antioquia): http://www.flickr.com/photos/pattoncito/5379789560/
- ANSERMA (Anserma, Caldas): http://www.flickr.com/photos/gerente/2532418502/
- APARTADO (Apartadó, Antioquia): http://www.flickr.com/photos/pattoncito/2665555852/
- AQUITANIA (Aquitania, Boyacá): http://www.flickr.com/photos/pattoncito/7170663099
- ARACATACA (Aracataca, Magdalena): http://www.flickr.com/photos/gerente/2480009108/
- ARANZAZU (Aranzazu, Caldas): http://www.flickr.com/photos/28970769@N02/3437136442/
- ARAUCA (Arauca, Arauca): http://www.flickr.com/photos/28970769@N02/3436298259
- ARJONA (Arjona, Bolívar): http://www.flickr.com/photos/gerente/2477737374/
- ARMENIA (Armenia, Quindío): http://www.flickr.com/photos/pattoncito/5671132269/
- ARMERO/GUAYABAL (Armero, Tolima): http://www.flickr.com/photos/pattoncito/2829835921/
- BARANOA (Baranoa, Atlántico): http://www.flickr.com/photos/pattoncito/3641525158/
- BARAYA (Baraya, Huila): http://www.flickr.com/photos/14999691@N00/2800988907/
- BARBOSA (Barbosa, Antioquia): http://www.flickr.com/photos/36824071@N04/3454127706/
- BARBOSA (Barbosa, Santander): http://www.flickr.com/photos/pattoncito/2805457022/
- B/BERMEJA (Barrancabermeja, Santander): http://www.flickr.com/photos/pattoncito/2505232927/
- B/BMEJA (Barrancabermeja, Santander): https://globallicenseplates.com/en/countries/colombia/region-codes/
- BARRANQUILLA (Barranquilla, Atlántico): http://www.flickr.com/photos/gerente/2475676507/
- BELEN (Belén de los Andaquíes, Caquetá): http://www.flickr.com/photos/pattoncito/3730628651
- BELLO (Bello, Antioquia): http://www.flickr.com/photos/pattoncito/2665822794
- BOGOTA D.C. (Bogotá, D.C., Colombia): http://www.flickr.com/photos/pattoncito/2471478157/
- BOGOTA D.E. (Bogotá, D.C., Colombia): http://www.flickr.com/photos/pattoncito/5470498248/
- STFE DE BOGOTA (Bogotá, D.C., Colombia): http://www.flickr.com/photos/pattoncito/2471461421/
- BOSCONIA (Bosconia, Cesar): http://www.flickr.com/photos/28970769@N02/3436295717/
- BUCARAMANGA (Bucaramanga, Santander): http://www.flickr.com/photos/pattoncito/2472312100/
- BUENAVENTURA (Buenaventura, Valle del Cauca): http://www.flickr.com/photos/pattoncito/2894931415/
- BUESACO (Buesaco, Nariño): http://www.flickr.com/photos/28970769@N02/4281597995
- BUGA (Guadalajara de Buga, Valle del Cauca): http://www.flickr.com/photos/proximacosecha/2558760383
- CAICEDONIA (Caicedonia, Valle del Cauca): http://www.flickr.com/photos/pattoncito/2492380491
- CALARCA (Calarcá, Quindío): http://www.flickr.com/photos/proximacosecha/2554793188/
- CALDAS (Caldas, Antioquia): http://www.flickr.com/photos/13254483@N04/2656754518/
- CALI (Santiago de Cali, Valle del Cauca): http://www.flickr.com/photos/vik407/1589351525/
- CAMPOALEGRE (Campoalegre, Huila): http://www.flickr.com/photos/pattoncito/2657131569/
- CALOTO (Caloto, Cauca): http://www.flickr.com/photos/aposada/3285191534
- CANDELARIA (Candelaria, Valle del Cauca): http://www.flickr.com/photos/pattoncito/3770197359
- CAQUEZA (Cáqueza, Cundinamarca): http://www.flickr.com/photos/pattoncito/2797811397
- CARMEN BOL. (El Carmen de Bolívar, Bolívar): http://www.flickr.com/photos/gerente/2534877208/
- CARTAGENA (Cartagena de Indias, Bolívar): http://www.flickr.com/photos/pattoncito/5470497956/
- CARTAGO (Cartago, Valle del Cauca): http://www.flickr.com/photos/pattoncito/2496821277/
- CAUCASIA (Caucasia, Antioquia): http://www.flickr.com/photos/pattoncito/5379790230/
- CERETE (Cereté, Córdoba): http://www.flickr.com/photos/gerente/2534087965/
- CHACHAGUI (Chachagüí, Nariño): http://www.flickr.com/photos/aposada/3344231772/
- CHAPARRAL (Chaparral, Tolima): http://www.flickr.com/photos/pattoncito/3770478332/
- CHARALA (Charalá, Santander): http://www.flickr.com/photos/pattoncito/4870952174
- CHIA (Chía, Cundinamarca): http://www.flickr.com/photos/pattoncito/2471542175/
- CHINCHINA (Chinchiná, Caldas): http://www.flickr.com/photos/proximacosecha/2635312486/
- CHINU (Chinú, Córdoba): http://www.flickr.com/photos/gerente/2506086456/
- CHIQUINQUIRA (Chiquinquirá, Boyacá): http://www.flickr.com/photos/pattoncito/3391150583/
- CHOCONTA (Chocontá, Cundinamarca): http://www.flickr.com/photos/pattoncito/2744622881/
- CIENAGA (Ciénaga, Magdalena): http://www.flickr.com/photos/gerente/2506051050/
- CIRCASIA (Circasia, Quindío): http://www.flickr.com/photos/gerente/2548760861/
- C. BOLIVAR (Ciudad Bolívar, Antioquia): http://www.flickr.com/photos/13254483@N04/2655926667/
- CIUDAD BOLIVAR (Ciudad Bolívar, Antioquia): http://www.flickr.com/photos/pattoncito/5379790190/
- CLEMENCIA (Clemencia, Bolívar): http://www.flickr.com/photos/30196265@N02/2941316705
- CODAZZI (Agustín Codazzi, Cesar): http://www.flickr.com/photos/28970769@N02/3679640939/
- COMBITA (Cómbita, Boyacá): http://www.flickr.com/photos/pattoncito/2472345960/
- COPACABANA (Copacabana, Antioquia): http://www.flickr.com/photos/36824071@N04/3907122026
- COROZAL (Corozal, Sucre): http://www.flickr.com/photos/gerente/2480008468/
- COTA (Cota, Cundinamarca): http://www.flickr.com/photos/pattoncito/2797807191/
- CUCUTA (San José de Cúcuta, Norte de Santander): http://www.flickr.com/photos/pattoncito/2805435006/
- DOSQUEBRADAS (Dosquebradas, Risaralda): http://www.flickr.com/photos/proximacosecha/2680893520
- DUITAMA (Duitama, Boyacá): http://www.flickr.com/photos/pattoncito/2472282480/
- EL BANCO (El Banco, Magdalena): http://www.flickr.com/photos/28970769@N02/4141432927
- EL BORDO (Patía, Cauca): http://www.flickr.com/photos/28970769@N02/4281564705
- EL CERRITO (El Cerrito, Valle del Cauca): http://www.flickr.com/photos/proximacosecha/2559565534/
- EL ROSAL (El Rosal, Cundinamarca): http://www.flickr.com/photos/28970769@N02/2956317159/
- EL TAMBO (El Tambo, Cauca): http://www.flickr.com/photos/28970769@N02/4281630121
- EL ZULIA (El Zulia, Norte de Santander): http://www.flickr.com/photos/pattoncito/3010004674/
- ENVIGADO (Envigado, Antioquia): http://www.flickr.com/photos/pattoncito/2471539657/
- ESPINAL (Espinal, Tolima): http://www.flickr.com/photos/proximacosecha/2570941255/
- FACATATIVA (Facatativá, Cundinamarca): http://www.flickr.com/photos/pattoncito/2471501825
- FLORENCIA (Florencia, Caquetá): http://www.flickr.com/photos/14999691@N00/2545980798/
- FLORIDA (Florida, Valle del Cauca): http://www.flickr.com/photos/proximacosecha/2559582072
- FDA. BLANCA (Floridablanca, Santander): http://www.flickr.com/photos/pattoncito/5845913195/
- FLORIDABLANCA (Floridablanca, Santander): http://www.flickr.com/photos/pattoncito/2506061844/
- FRESNO (Fresno, Tolima): http://www.flickr.com/photos/28970769@N02/3202287802/
- FRONTINO (Frontino, Antioquia): http://www.flickr.com/photos/36824071@N04/6011456639
- FUNDACION (Fundación, Magdalena): http://www.flickr.com/photos/28970769@N02/4141421331
- FUNZA (Funza, Cundinamarca): http://www.flickr.com/photos/pattoncito/4938144204/
- FUSAGASUGA (Fusagasugá, Cundinamarca): http://www.flickr.com/photos/pattoncito/2493214272/
- GALAPA (Galapa, Atlántico): http://www.flickr.com/photos/gerente/2505221187/
- GARZON (Garzón, Huila): http://www.flickr.com/photos/14999691@N00/2864631688
- GIRARDOT (Girardot, Cundinamarca): http://www.flickr.com/photos/pattoncito/2798659698/
- GIRARDOTA (Girardota, Antioquia): http://www.flickr.com/photos/13254483@N04/2656754658/
- GIRON (Girón, Santander): http://www.flickr.com/photos/pattoncito/2506062156/
- GRANADA (Granada, Meta): http://www.flickr.com/photos/28970769@N02/3402130037
- GUACARI (Guacarí, Valle del Cauca): http://www.flickr.com/photos/proximacosecha/2558729399/
- GUACHUCAL (Guachucal, Nariño): http://www.flickr.com/photos/madame_web/2721842583
- GUADALUPE (Guadalupe, Huila): http://www.flickr.com/photos/14999691@N00/2800989755/
- GUAMAL (Guamal, Meta): http://www.flickr.com/photos/28970769@N02/2942575265/
- GUAMO (Guamo, Tolima): http://www.flickr.com/photos/pattoncito/2551643365/
- GUARNE (Guarne, Antioquia): http://www.flickr.com/photos/36824071@N04/3446617600/
- GUATEQUE (Guateque, Boyacá): http://www.flickr.com/photos/pattoncito/2492388503/
- HATONUEVO (Hatonuevo, La Guajira): http://www.flickr.com/photos/pattoncito/3067403834
- HONDA (Honda, Tolima): http://www.flickr.com/photos/pattoncito/2537885028/
- IBAGUE (Ibagué, Tolima): http://www.flickr.com/photos/pattoncito/2111574217/
- IMUES (Imués, Nariño): http://www.flickr.com/photos/pattoncito/2657131417/
- IPIALES (Ipiales, Nariño): http://www.flickr.com/photos/proximacosecha/2900200156/
- ISTMINA (Istmina, Chocó): https://www.flickr.com/photos/123874280@N02/14000921915/
- ITAGUI (Itagüí, Antioquia): http://www.flickr.com/photos/pattoncito/2665823596/
- JAMUNDI (Jamundí, Valle del Cauca): http://www.flickr.com/photos/vik407/2499558967/
- LA CALERA (La Calera, Cundinamarca): http://www.flickr.com/photos/pattoncito/2471532555/
- LA CEJA (La Ceja, Antioquia): http://www.flickr.com/photos/pattoncito/5379186463/
- LA DORADA (La Dorada, Caldas): http://www.flickr.com/photos/pattoncito/2492367325/
- LA ESTRELLA (La Estrella, Antioquia): http://www.flickr.com/photos/pattoncito/2633057477/
- LA PAZ (La Paz, Cesar): http://www.flickr.com/photos/13254483@N04/2657972950/
- LA PLATA (La Plata, Huila): http://www.flickr.com/photos/14999691@N00/2863797475/
- LA TEBAIDA (La Tebaida, Quindío): http://www.flickr.com/photos/pattoncito/3770217131
- LA UNION (La Unión, Antioquia): http://www.flickr.com/photos/28970769@N02/3188203177/
- LA UNION V. (La Unión, Valle del Cauca): http://www.flickr.com/photos/proximacosecha/2565524147
- LA VIRGINIA (La Virginia, Risaralda): http://www.flickr.com/photos/proximacosecha/2559568456
- LETICIA (Leticia, Amazonas): http://flickr.com/photos/28970769@N02/2833572931/
- LIBANO (Líbano, Tolima): http://www.flickr.com/photos/28970769@N02/2937658319/
- LORICA (Lorica, Córdoba): http://www.flickr.com/photos/gerente/2534891428/
- LOS PATIOS (Los Patios, Norte de Santander): http://www.flickr.com/photos/nomeacuerdo/3229184811
- MAGANGUE (Magangué, Bolívar): http://www.flickr.com/photos/gerente/2513839705/
- MALAGA (Málaga, Santander): http://www.flickr.com/photos/pattoncito/2506062336/
- MANIZALES (Manizales, Caldas): http://www.flickr.com/photos/pattoncito/2471491961/
- MANZANARES (Manzanares, Caldas): http://www.flickr.com/photos/pattoncito/3024170208/
- MARINILLA (Marinilla, Antioquia): http://www.flickr.com/photos/28970769@N02/3436336155/
- MARIQUITA (San Sebastián de Mariquita, Tolima): http://www.flickr.com/photos/28970769@N02/3436210253/
- MEDELLIN (Medellín, Antioquia): http://www.flickr.com/photos/pattoncito/2665001685
- MELGAR (Melgar, Tolima): http://www.flickr.com/photos/pattoncito/2785429042
- MIRAFLORES (Miraflores, Boyacá): http://www.flickr.com/photos/pattoncito/3641453366/
- MIRANDA (Miranda, Cauca): http://www.flickr.com/photos/proximacosecha/2570943259/
- MOCOA (Mocoa, Putumayo): http://www.flickr.com/photos/pattoncito/2657131599/
- MOMPOS (Santa Cruz de Mompox, Bolívar): http://www.flickr.com/photos/gerente/2505221563/
- MONIQUIRA (Moniquirá, Boyacá): http://www.flickr.com/photos/pattoncito/3383232807/
- MONTERIA (Montería, Córdoba): http://www.flickr.com/photos/gerente/2506052952/
- MOSQUERA (Mosquera, Cundinamarca): http://www.flickr.com/photos/pattoncito/2492383203/
- NARINO N. (Nariño, Nariño): http://www.flickr.com/photos/madame_web/2722683044/
- NEIVA (Neiva, Huila): http://www.flickr.com/photos/pattoncito/2505231657/
- NOBSA (Nobsa, Boyacá): http://www.flickr.com/photos/pattoncito/2882211209/
- OCAÑA (Ocaña, Norte de Santander): http://www.flickr.com/photos/pattoncito/3354678906/
- ORITO (Orito, Putumayo): http://www.flickr.com/photos/pattoncito/4870925496
- PACHO (Pacho, Cundinamarca): http://www.flickr.com/photos/pattoncito/7677271230/
- PAIPA (Paipa, Boyacá): http://www.flickr.com/photos/pattoncito/3384103242/
- PALERMO (Palermo, Huila): http://www.flickr.com/photos/pattoncito/2493207154/
- PALMIRA (Palmira, Valle del Cauca): http://www.flickr.com/photos/pattoncito/5385195403/
- PAMPLONA (Pamplona, Norte de Santander): http://www.flickr.com/photos/pattoncito/2472421030/
- PASTO (Pasto, Nariño): http://www.flickr.com/photos/madame_web/2566111617
- PAUJIL (El Paujíl, Caquetá): http://www.flickr.com/photos/pattoncito/4870938988
- PEREIRA (Pereira, Risaralda): http://www.flickr.com/photos/pattoncito/5385195199/
- PIEDECUESTA (Piedecuesta, Santander): http://www.flickr.com/photos/pattoncito/2505232119/
- PIENDAMO (Piendamó-Tunía, Cauca): http://www.flickr.com/photos/aposada/3372893472/
- PITALITO (Pitalito, Huila): http://www.flickr.com/photos/14999691@N00/2800988591/
- PLANETA RICA (Planeta Rica, Córdoba): http://www.flickr.com/photos/gerente/2548759777/
- PLATO (Plato, Magdalena): http://www.flickr.com/photos/gerente/2940026161
- POPAYAN (Popayán, Cauca): http://www.flickr.com/photos/proximacosecha/2559576576
- PRADERA (Pradera, Valle del Cauca): http://www.flickr.com/photos/28970769@N02/3201446009/
- PTO. ASIS (Puerto Asís, Putumayo): http://www.flickr.com/photos/proximacosecha/2571764650/
- PUERTO ASIS (Puerto Asís, Putumayo): http://www.flickr.com/photos/28970769@N02/2937651551/
- PUERTO BERRIO (Puerto Berrío, Antioquia): http://www.flickr.com/photos/pattoncito/5469904039/
- PTO. BOYACA (Puerto Boyacá, Boyacá): http://www.flickr.com/photos/pattoncito/4870966166
- PTO. CARREÑO (Puerto Carreño, Vichada): http://www.flickr.com/photos/34875924@N07/5355309400/
- PTO. COLOMBIA (Puerto Colombia, Atlántico): http://www.flickr.com/photos/pattoncito/2472321928/
- PTO TEJADA (Puerto Tejada, Cauca): http://www.flickr.com/photos/proximacosecha/2654145678/
- PUPIALES (Pupiales, Nariño): http://www.flickr.com/photos/28970769@N02/4281573875
- PURIFICACION (Purificación, Tolima): http://www.flickr.com/photos/fabricadecosas/2550555826/
- QUIBDO (Quibdó, Chocó): http://www.flickr.com/photos/pattoncito/5470497368/
- QUIMBAYA (Quimbaya, Quindío): http://www.flickr.com/photos/proximacosecha/2680077769/
- RAMIRIQUI (Ramiriquí, Boyacá): http://www.flickr.com/photos/pattoncito/2472414756/
- RESTREPO (Restrepo, Meta): http://www.flickr.com/photos/pattoncito/2493216796/
- RICAURTE (Ricaurte, Cundinamarca): http://www.flickr.com/photos/pattoncito/2497644434/
- RIOHACHA (Riohacha, La Guajira): http://www.flickr.com/photos/gerente/2505221393/
- RIONEGRO (Rionegro, Antioquia): http://www.flickr.com/photos/pattoncito/5379788828/
- RIOSUCIO (Riosucio, Caldas): http://www.flickr.com/photos/28970769@N02/3201437859
- RIVERA (Rivera, Huila): http://www.flickr.com/photos/pattoncito/5469903687/
- ROLDANILLO (Roldanillo, Valle del Cauca): http://www.flickr.com/photos/vik407/2499559711/
- SABANAGRANDE (Sabanagrande, Atlántico): http://www.flickr.com/photos/gerente/3267920596
- SABANETA (Sabaneta, Antioquia): http://www.flickr.com/photos/36824071@N04/3391663121/
- SABOYA (Saboyá, Boyacá): http://www.flickr.com/photos/pattoncito/3391104215/
- SAHAGUN (Sahagún, Córdoba): http://www.flickr.com/photos/gamgeek/2953346336/
- SALAMINA (Salamina, Caldas): http://www.flickr.com/photos/pattoncito/4870318381
- SAMANIEGO (Samaniego, Nariño): http://www.flickr.com/photos/58501026@N05/5959652851
- SAMPUES (Sampués, Sucre): http://www.flickr.com/photos/28970769@N02/3437158660/
- EL SANTUARIO (El Santuario, Antioquia): http://www.flickr.com/photos/36824071@N04/4889725090
- S. ANDRES ISLA (San Andrés, Archipiélago de San Andrés, Providencia y Santa Catalina): http://www.flickr.com/photos/gerente/2616165332/
- SAN GIL (San Gil, Santander): http://www.flickr.com/photos/pattoncito/2506061660/
- SAN JUAN NEP (San Juan Nepomuceno, Bolívar): http://www.flickr.com/photos/pattoncito/3067518444
- S. V. CHUCURI (San Vicente de Chucurí, Santander): http://www.flickr.com/photos/28970769@N02/3437076528/
- SANDONA (Sandoná, Nariño): http://www.flickr.com/photos/proximacosecha/2680881196
- SANTA MARTA (Santa Marta, Magdalena): http://www.flickr.com/photos/gerente/2480008734/
- S. ROSA CABAL (Santa Rosa de Cabal, Risaralda): http://www.flickr.com/photos/pattoncito/2505231255/
- STA. R. CABAL (Santa Rosa de Cabal, Risaralda): http://www.flickr.com/photos/28970769@N02/3379685542/
- STA. ROSA CABAL (Santa Rosa de Cabal, Risaralda): http://www.flickr.com/photos/proximacosecha/2559587584
- STA R. DE CABAL (Santa Rosa de Cabal, Risaralda): http://www.flickr.com/photos/pattoncito/5883041611
- STA. ROSA OSOS (Santa Rosa de Osos, Antioquia): http://www.flickr.com/photos/13254483@N04/2656754782/
- STA ROSA VTBO (Santa Rosa de Viterbo, Boyacá): http://www.flickr.com/photos/pattoncito/3067508438
- STAFE DE ANT. (Santa Fé de Antioquia, Antioquia): http://www.flickr.com/photos/pattoncito/5604334471
- STAFE ANT. (Santa Fé de Antioquia, Antioquia): http://www.flickr.com/photos/pattoncito/4870931868
- S. QUILICHAO (Santander de Quilichao, Cauca): http://www.flickr.com/photos/aposada/3285191536/
- SEVILLA (Sevilla, Valle del Cauca): http://www.flickr.com/photos/28177474@N06/2629666408
- SINCELEJO (Sincelejo, Sucre): http://www.flickr.com/photos/gerente/2505222395/
- SOACHA (Soacha, Cundinamarca): http://www.flickr.com/photos/vik407/2040740566/
- SOATA (Soatá, Boyacá): http://www.flickr.com/photos/pattoncito/2927505992/
- SOCORRO (Socorro, Santander): http://www.flickr.com/photos/pattoncito/2505232773/
- EL SOCORRO (Socorro, Santander): http://www.flickr.com/photos/gerente/2549587044/
- SOGAMOSO (Sogamoso, Boyacá): http://www.flickr.com/photos/pattoncito/2472357420/
- SOLEDAD (Soledad, Atlántico): http://www.flickr.com/photos/pattoncito/3066974248/
- SONSON (Sonsón, Antioquia): http://flickr.com/photos/fabricadecosas/2510951499
- TIMANA (Timaná, Huila): http://www.flickr.com/photos/14999691@N00/2800989525/
- TIMBIO (Timbío, Cauca): http://www.flickr.com/photos/proximacosecha/2650581951/
- TULUA (Tuluá, Valle del Cauca): http://www.flickr.com/photos/proximacosecha/2559573828
- TUMACO (San Andrés de Tumaco, Nariño): http://www.flickr.com/photos/pattoncito/2971932914
- TUNJA (Tunja, Boyacá): http://www.flickr.com/photos/pattoncito/2471494721/
- TUQUERRES (Túquerres, Nariño): http://www.flickr.com/photos/madame_web/2581922450
- TURBACO (Turbaco, Bolívar): http://www.flickr.com/photos/gerente/2477737728
- TURBO (Turbo, Antioquia): http://www.flickr.com/photos/28970769@N02/4385868982
- UBATE (Villa de San Diego de Ubaté, Cundinamarca): http://www.flickr.com/photos/pattoncito/2518760506
- URRAO (Urrao, Antioquia): http://www.flickr.com/photos/36824071@N04/5056296330
- VALLEDUPAR (Valledupar, Cesar): http://www.flickr.com/photos/pattoncito/3009846488
- VELEZ (Vélez, Santander): http://www.flickr.com/photos/pattoncito/2537875854/
- VILLADELEYVA (Villa de Leyva, Boyacá): http://www.flickr.com/photos/pattoncito/3384048276/
- V. DE LEYVA (Villa de Leyva, Boyacá): http://www.flickr.com/photos/pattoncito/3391002535
- V. DEL ROSARIO (Villa del Rosario, Norte de Santander): http://www.flickr.com/photos/pattoncito/4870965464
- VILLAMARIA (Villamaría, Caldas): http://www.flickr.com/photos/pattoncito/3769947393
- V/VICENCIO (Villavicencio, Meta): http://www.flickr.com/photos/pattoncito/2493211682/
- VILLAVICENCIO (Villavicencio, Meta): http://www.flickr.com/photos/pattoncito/2805452350/
- VILLETA (Villeta, Cundinamarca): http://www.flickr.com/photos/pattoncito/2497641880
- YARUMAL (Yarumal, Antioquia): http://www.flickr.com/photos/36824071@N04/3454127562/
- YOPAL (Yopal, Casanare): http://www.flickr.com/photos/35670539@N04/3302680886/
- YUMBO (Yumbo, Valle del Cauca): http://www.flickr.com/photos/pattoncito/2492403523/
- ZARZAL (Zarzal, Valle del Cauca): http://www.flickr.com/photos/proximacosecha/2553866665
- ZIPAQUIRA (Zipaquirá, Cundinamarca): http://www.flickr.com/photos/pattoncito/2537026231/

## Códigos de matrícula

| Código | Posición | Tipo | Región | Región superior | Activo | Notas |
| --- | --- | --- | --- | --- | --- | --- |
| ACACIAS | suffix | letters | Acacías | Meta | sí | Grafía tomada del catálogo de coleccionistas. |
| AGUACHICA | suffix | letters | Aguachica | Cesar | sí | Grafía tomada del catálogo de coleccionistas. |
| AGUADAS | suffix | letters | Aguadas | Caldas | sí | Grafía tomada del catálogo de coleccionistas. |
| AGUAZUL | suffix | letters | Aguazul | Casanare | sí | Grafía tomada del catálogo de coleccionistas. |
| ALVARADO | suffix | letters | Alvarado | Tolima | sí | Grafía tomada del catálogo de coleccionistas. |
| ANDALUCIA | suffix | letters | Andalucía | Valle del Cauca | sí | Grafía tomada del catálogo de coleccionistas. |
| ANDES | suffix | letters | Andes | Antioquia | sí | Grafía tomada del catálogo de coleccionistas. |
| ANSERMA | suffix | letters | Anserma | Caldas | sí | Grafía tomada del catálogo de coleccionistas. |
| APARTADO | suffix | letters | Apartadó | Antioquia | sí | Grafía tomada del catálogo de coleccionistas. |
| AQUITANIA | suffix | letters | Aquitania | Boyacá | no | No hay documentado ningún organismo de tránsito actual que realice matriculaciones. Grafía tomada del catálogo de coleccionistas. |
| ARACATACA | suffix | letters | Aracataca | Magdalena | sí | Grafía tomada del catálogo de coleccionistas. |
| ARANZAZU | suffix | letters | Aranzazu | Caldas | sí | Grafía tomada del catálogo de coleccionistas. |
| ARAUCA | suffix | letters | Arauca | Arauca | sí | Grafía tomada del catálogo de coleccionistas. |
| ARJONA | suffix | letters | Arjona | Bolívar | sí | Grafía tomada del catálogo de coleccionistas. |
| ARMENIA | suffix | letters | Armenia | Quindío | sí | Grafía tomada del catálogo de coleccionistas. |
| ARMERO/GUAYABAL | suffix | letters | Armero | Tolima | sí | Grafía tomada del catálogo de coleccionistas. |
| BARANOA | suffix | letters | Baranoa | Atlántico | sí | Grafía tomada del catálogo de coleccionistas. |
| BARAYA | suffix | letters | Baraya | Huila | no | No hay documentado ningún organismo de tránsito actual que realice matriculaciones. Grafía tomada del catálogo de coleccionistas. |
| BARBOSA | suffix | letters | Barbosa | Antioquia | sí | Mismo texto en varios departamentos. Grafía tomada del catálogo de coleccionistas. |
| BARBOSA | suffix | letters | Barbosa | Santander | sí | Mismo texto en varios departamentos. Grafía tomada del catálogo de coleccionistas. |
| B/BERMEJA | suffix | letters | Barrancabermeja | Santander | sí | Grafía documentada con mayor frecuencia en el catálogo de coleccionistas; forma expedida hoy no documentada. |
| B/BMEJA | suffix | letters | Barrancabermeja | Santander | no | Otra grafía, documentada en Global License Plates; forma expedida hoy no documentada. |
| BARRANQUILLA | suffix | letters | Barranquilla | Atlántico | sí | Grafía tomada del catálogo de coleccionistas. |
| BELEN | suffix | letters | Belén de los Andaquíes | Caquetá | sí | Grafía tomada del catálogo de coleccionistas. |
| BELLO | suffix | letters | Bello | Antioquia | sí | Grafía tomada del catálogo de coleccionistas. |
| BOGOTA D.C. | suffix | letters | Bogotá, D.C. | Colombia | sí | Grafía tomada del catálogo de coleccionistas. |
| BOGOTA D.E. | suffix | letters | Bogotá, D.C. | Colombia | no | Histórico hasta 1991. Grafía tomada del catálogo de coleccionistas. |
| STFE DE BOGOTA | suffix | letters | Bogotá, D.C. | Colombia | no | Histórico 1991–2000. Grafía tomada del catálogo de coleccionistas. |
| BOSCONIA | suffix | letters | Bosconia | Cesar | sí | Grafía tomada del catálogo de coleccionistas. |
| BUCARAMANGA | suffix | letters | Bucaramanga | Santander | sí | Grafía tomada del catálogo de coleccionistas. |
| BUENAVENTURA | suffix | letters | Buenaventura | Valle del Cauca | sí | Grafía tomada del catálogo de coleccionistas. |
| BUESACO | suffix | letters | Buesaco | Nariño | sí | Grafía tomada del catálogo de coleccionistas. |
| BUGA | suffix | letters | Guadalajara de Buga | Valle del Cauca | sí | Grafía tomada del catálogo de coleccionistas. |
| CAICEDONIA | suffix | letters | Caicedonia | Valle del Cauca | sí | Grafía tomada del catálogo de coleccionistas. |
| CALARCA | suffix | letters | Calarcá | Quindío | sí | Grafía tomada del catálogo de coleccionistas. |
| CALDAS | suffix | letters | Caldas | Antioquia | sí | Grafía tomada del catálogo de coleccionistas. |
| CALI | suffix | letters | Santiago de Cali | Valle del Cauca | sí | Grafía tomada del catálogo de coleccionistas. |
| CAMPOALEGRE | suffix | letters | Campoalegre | Huila | no | No hay documentado ningún organismo de tránsito actual que realice matriculaciones. Grafía tomada del catálogo de coleccionistas. |
| CALOTO | suffix | letters | Caloto | Cauca | sí | Grafía tomada del catálogo de coleccionistas. |
| CANDELARIA | suffix | letters | Candelaria | Valle del Cauca | sí | Grafía tomada del catálogo de coleccionistas. |
| CAQUEZA | suffix | letters | Cáqueza | Cundinamarca | sí | Grafía tomada del catálogo de coleccionistas. |
| CARMEN BOL. | suffix | letters | El Carmen de Bolívar | Bolívar | sí | Grafía tomada del catálogo de coleccionistas. |
| CARTAGENA | suffix | letters | Cartagena de Indias | Bolívar | sí | Grafía tomada del catálogo de coleccionistas. |
| CARTAGO | suffix | letters | Cartago | Valle del Cauca | sí | Grafía tomada del catálogo de coleccionistas. |
| CAUCASIA | suffix | letters | Caucasia | Antioquia | sí | Grafía tomada del catálogo de coleccionistas. |
| CERETE | suffix | letters | Cereté | Córdoba | sí | Grafía tomada del catálogo de coleccionistas. |
| CHACHAGUI | suffix | letters | Chachagüí | Nariño | sí | Grafía tomada del catálogo de coleccionistas. |
| CHAPARRAL | suffix | letters | Chaparral | Tolima | sí | Grafía tomada del catálogo de coleccionistas. |
| CHARALA | suffix | letters | Charalá | Santander | sí | Grafía tomada del catálogo de coleccionistas. |
| CHIA | suffix | letters | Chía | Cundinamarca | sí | Grafía tomada del catálogo de coleccionistas. |
| CHINCHINA | suffix | letters | Chinchiná | Caldas | sí | Grafía tomada del catálogo de coleccionistas. |
| CHINU | suffix | letters | Chinú | Córdoba | sí | Grafía tomada del catálogo de coleccionistas. |
| CHIQUINQUIRA | suffix | letters | Chiquinquirá | Boyacá | sí | Grafía tomada del catálogo de coleccionistas. |
| CHOCONTA | suffix | letters | Chocontá | Cundinamarca | sí | Grafía tomada del catálogo de coleccionistas. |
| CIENAGA | suffix | letters | Ciénaga | Magdalena | sí | Grafía tomada del catálogo de coleccionistas. |
| CIRCASIA | suffix | letters | Circasia | Quindío | sí | Grafía tomada del catálogo de coleccionistas. |
| C. BOLIVAR | suffix | letters | Ciudad Bolívar | Antioquia | sí | Grafía documentada con mayor frecuencia en el catálogo de coleccionistas; forma expedida hoy no documentada. |
| CIUDAD BOLIVAR | suffix | letters | Ciudad Bolívar | Antioquia | no | Grafía documentada con menor frecuencia en el catálogo de coleccionistas; forma expedida hoy no documentada. |
| CLEMENCIA | suffix | letters | Clemencia | Bolívar | sí | Grafía tomada del catálogo de coleccionistas. |
| CODAZZI | suffix | letters | Agustín Codazzi | Cesar | sí | Grafía tomada del catálogo de coleccionistas. |
| COMBITA | suffix | letters | Cómbita | Boyacá | sí | Grafía tomada del catálogo de coleccionistas. |
| COPACABANA | suffix | letters | Copacabana | Antioquia | sí | Grafía tomada del catálogo de coleccionistas. |
| COROZAL | suffix | letters | Corozal | Sucre | sí | Grafía tomada del catálogo de coleccionistas. |
| COTA | suffix | letters | Cota | Cundinamarca | sí | Grafía tomada del catálogo de coleccionistas. |
| CUCUTA | suffix | letters | San José de Cúcuta | Norte de Santander | sí | Grafía tomada del catálogo de coleccionistas. |
| DOSQUEBRADAS | suffix | letters | Dosquebradas | Risaralda | sí | Grafía tomada del catálogo de coleccionistas. |
| DUITAMA | suffix | letters | Duitama | Boyacá | sí | Grafía tomada del catálogo de coleccionistas. |
| EL BANCO | suffix | letters | El Banco | Magdalena | sí | Grafía tomada del catálogo de coleccionistas. |
| EL BORDO | suffix | letters | Patía | Cauca | sí | Grafía tomada del catálogo de coleccionistas. |
| EL CERRITO | suffix | letters | El Cerrito | Valle del Cauca | sí | Grafía tomada del catálogo de coleccionistas. |
| EL ROSAL | suffix | letters | El Rosal | Cundinamarca | sí | Grafía tomada del catálogo de coleccionistas. |
| EL TAMBO | suffix | letters | El Tambo | Cauca | sí | Grafía tomada del catálogo de coleccionistas. |
| EL ZULIA | suffix | letters | El Zulia | Norte de Santander | sí | Grafía tomada del catálogo de coleccionistas. |
| ENVIGADO | suffix | letters | Envigado | Antioquia | sí | Grafía tomada del catálogo de coleccionistas. |
| ESPINAL | suffix | letters | Espinal | Tolima | sí | Grafía tomada del catálogo de coleccionistas. |
| FACATATIVA | suffix | letters | Facatativá | Cundinamarca | sí | Grafía tomada del catálogo de coleccionistas. |
| FLORENCIA | suffix | letters | Florencia | Caquetá | sí | Grafía tomada del catálogo de coleccionistas. |
| FLORIDA | suffix | letters | Florida | Valle del Cauca | sí | Grafía tomada del catálogo de coleccionistas. |
| FDA. BLANCA | suffix | letters | Floridablanca | Santander | no | Grafía documentada con menor frecuencia en el catálogo de coleccionistas; forma expedida hoy no documentada. |
| FLORIDABLANCA | suffix | letters | Floridablanca | Santander | sí | Grafía documentada con mayor frecuencia en el catálogo de coleccionistas; forma expedida hoy no documentada. |
| FRESNO | suffix | letters | Fresno | Tolima | sí | Grafía tomada del catálogo de coleccionistas. |
| FRONTINO | suffix | letters | Frontino | Antioquia | sí | Grafía tomada del catálogo de coleccionistas. |
| FUNDACION | suffix | letters | Fundación | Magdalena | sí | Grafía tomada del catálogo de coleccionistas. |
| FUNZA | suffix | letters | Funza | Cundinamarca | sí | Grafía tomada del catálogo de coleccionistas. |
| FUSAGASUGA | suffix | letters | Fusagasugá | Cundinamarca | sí | Grafía tomada del catálogo de coleccionistas. |
| GALAPA | suffix | letters | Galapa | Atlántico | sí | Grafía tomada del catálogo de coleccionistas. |
| GARZON | suffix | letters | Garzón | Huila | sí | Grafía tomada del catálogo de coleccionistas. |
| GIRARDOT | suffix | letters | Girardot | Cundinamarca | sí | Grafía tomada del catálogo de coleccionistas. |
| GIRARDOTA | suffix | letters | Girardota | Antioquia | sí | Grafía tomada del catálogo de coleccionistas. |
| GIRON | suffix | letters | Girón | Santander | sí | Grafía tomada del catálogo de coleccionistas. |
| GRANADA | suffix | letters | Granada | Meta | sí | Grafía tomada del catálogo de coleccionistas. |
| GUACARI | suffix | letters | Guacarí | Valle del Cauca | sí | Grafía tomada del catálogo de coleccionistas. |
| GUACHUCAL | suffix | letters | Guachucal | Nariño | sí | Grafía tomada del catálogo de coleccionistas. |
| GUADALUPE | suffix | letters | Guadalupe | Huila | sí | Grafía tomada del catálogo de coleccionistas. |
| GUAMAL | suffix | letters | Guamal | Meta | sí | Grafía tomada del catálogo de coleccionistas. |
| GUAMO | suffix | letters | Guamo | Tolima | sí | Grafía tomada del catálogo de coleccionistas. |
| GUARNE | suffix | letters | Guarne | Antioquia | sí | Grafía tomada del catálogo de coleccionistas. |
| GUATEQUE | suffix | letters | Guateque | Boyacá | sí | Grafía tomada del catálogo de coleccionistas. |
| HATONUEVO | suffix | letters | Hatonuevo | La Guajira | sí | Grafía tomada del catálogo de coleccionistas. |
| HONDA | suffix | letters | Honda | Tolima | sí | Grafía tomada del catálogo de coleccionistas. |
| IBAGUE | suffix | letters | Ibagué | Tolima | sí | Grafía tomada del catálogo de coleccionistas. |
| IMUES | suffix | letters | Imués | Nariño | sí | Grafía tomada del catálogo de coleccionistas. |
| IPIALES | suffix | letters | Ipiales | Nariño | sí | Grafía tomada del catálogo de coleccionistas. |
| ISTMINA | suffix | letters | Istmina | Chocó | sí | Grafía tomada del catálogo de coleccionistas. |
| ITAGUI | suffix | letters | Itagüí | Antioquia | sí | Grafía tomada del catálogo de coleccionistas. |
| JAMUNDI | suffix | letters | Jamundí | Valle del Cauca | sí | Grafía tomada del catálogo de coleccionistas. |
| LA CALERA | suffix | letters | La Calera | Cundinamarca | sí | Grafía tomada del catálogo de coleccionistas. |
| LA CEJA | suffix | letters | La Ceja | Antioquia | sí | Grafía tomada del catálogo de coleccionistas. |
| LA DORADA | suffix | letters | La Dorada | Caldas | sí | Grafía tomada del catálogo de coleccionistas. |
| LA ESTRELLA | suffix | letters | La Estrella | Antioquia | sí | Grafía tomada del catálogo de coleccionistas. |
| LA PAZ | suffix | letters | La Paz | Cesar | sí | Grafía tomada del catálogo de coleccionistas. |
| LA PLATA | suffix | letters | La Plata | Huila | sí | Grafía tomada del catálogo de coleccionistas. |
| LA TEBAIDA | suffix | letters | La Tebaida | Quindío | sí | Grafía tomada del catálogo de coleccionistas. |
| LA UNION | suffix | letters | La Unión | Antioquia | no | No hay documentado ningún organismo de tránsito actual que realice matriculaciones. Grafía tomada del catálogo de coleccionistas. |
| LA UNION V. | suffix | letters | La Unión | Valle del Cauca | sí | Grafía tomada del catálogo de coleccionistas. |
| LA VIRGINIA | suffix | letters | La Virginia | Risaralda | sí | Grafía tomada del catálogo de coleccionistas. |
| LETICIA | suffix | letters | Leticia | Amazonas | sí | Grafía tomada del catálogo de coleccionistas. |
| LIBANO | suffix | letters | Líbano | Tolima | sí | Grafía tomada del catálogo de coleccionistas. |
| LORICA | suffix | letters | Lorica | Córdoba | sí | Grafía tomada del catálogo de coleccionistas. |
| LOS PATIOS | suffix | letters | Los Patios | Norte de Santander | sí | Grafía tomada del catálogo de coleccionistas. |
| MAGANGUE | suffix | letters | Magangué | Bolívar | sí | Grafía tomada del catálogo de coleccionistas. |
| MALAGA | suffix | letters | Málaga | Santander | sí | Grafía tomada del catálogo de coleccionistas. |
| MANIZALES | suffix | letters | Manizales | Caldas | sí | Grafía tomada del catálogo de coleccionistas. |
| MANZANARES | suffix | letters | Manzanares | Caldas | sí | Grafía tomada del catálogo de coleccionistas. |
| MARINILLA | suffix | letters | Marinilla | Antioquia | sí | Grafía tomada del catálogo de coleccionistas. |
| MARIQUITA | suffix | letters | San Sebastián de Mariquita | Tolima | sí | Grafía tomada del catálogo de coleccionistas. |
| MEDELLIN | suffix | letters | Medellín | Antioquia | sí | Grafía tomada del catálogo de coleccionistas. |
| MELGAR | suffix | letters | Melgar | Tolima | sí | Grafía tomada del catálogo de coleccionistas. |
| MIRAFLORES | suffix | letters | Miraflores | Boyacá | sí | Grafía tomada del catálogo de coleccionistas. |
| MIRANDA | suffix | letters | Miranda | Cauca | sí | Grafía tomada del catálogo de coleccionistas. |
| MOCOA | suffix | letters | Mocoa | Putumayo | sí | Grafía tomada del catálogo de coleccionistas. |
| MOMPOS | suffix | letters | Santa Cruz de Mompox | Bolívar | sí | Grafía tomada del catálogo de coleccionistas. |
| MONIQUIRA | suffix | letters | Moniquirá | Boyacá | sí | Grafía tomada del catálogo de coleccionistas. |
| MONTERIA | suffix | letters | Montería | Córdoba | sí | Grafía tomada del catálogo de coleccionistas. |
| MOSQUERA | suffix | letters | Mosquera | Cundinamarca | sí | Grafía tomada del catálogo de coleccionistas. |
| NARINO N. | suffix | letters | Nariño | Nariño | sí | Grafía tomada del catálogo de coleccionistas. |
| NEIVA | suffix | letters | Neiva | Huila | sí | Grafía tomada del catálogo de coleccionistas. |
| NOBSA | suffix | letters | Nobsa | Boyacá | sí | Grafía tomada del catálogo de coleccionistas. |
| OCAÑA | suffix | letters | Ocaña | Norte de Santander | sí | Grafía tomada del catálogo de coleccionistas. |
| ORITO | suffix | letters | Orito | Putumayo | sí | Grafía tomada del catálogo de coleccionistas. |
| PACHO | suffix | letters | Pacho | Cundinamarca | sí | Grafía tomada del catálogo de coleccionistas. |
| PAIPA | suffix | letters | Paipa | Boyacá | sí | Grafía tomada del catálogo de coleccionistas. |
| PALERMO | suffix | letters | Palermo | Huila | sí | Grafía tomada del catálogo de coleccionistas. |
| PALMIRA | suffix | letters | Palmira | Valle del Cauca | sí | Grafía tomada del catálogo de coleccionistas. |
| PAMPLONA | suffix | letters | Pamplona | Norte de Santander | sí | Grafía tomada del catálogo de coleccionistas. |
| PASTO | suffix | letters | Pasto | Nariño | sí | Grafía tomada del catálogo de coleccionistas. |
| PAUJIL | suffix | letters | El Paujíl | Caquetá | sí | Grafía tomada del catálogo de coleccionistas. |
| PEREIRA | suffix | letters | Pereira | Risaralda | sí | Grafía tomada del catálogo de coleccionistas. |
| PIEDECUESTA | suffix | letters | Piedecuesta | Santander | sí | Grafía tomada del catálogo de coleccionistas. |
| PIENDAMO | suffix | letters | Piendamó-Tunía | Cauca | sí | Grafía tomada del catálogo de coleccionistas. |
| PITALITO | suffix | letters | Pitalito | Huila | sí | Grafía tomada del catálogo de coleccionistas. |
| PLANETA RICA | suffix | letters | Planeta Rica | Córdoba | sí | Grafía tomada del catálogo de coleccionistas. |
| PLATO | suffix | letters | Plato | Magdalena | sí | Grafía tomada del catálogo de coleccionistas. |
| POPAYAN | suffix | letters | Popayán | Cauca | sí | Grafía tomada del catálogo de coleccionistas. |
| PRADERA | suffix | letters | Pradera | Valle del Cauca | sí | Grafía tomada del catálogo de coleccionistas. |
| PTO. ASIS | suffix | letters | Puerto Asís | Putumayo | sí | Grafía documentada con mayor frecuencia en el catálogo de coleccionistas; forma expedida hoy no documentada. |
| PUERTO ASIS | suffix | letters | Puerto Asís | Putumayo | no | Grafía documentada con menor frecuencia en el catálogo de coleccionistas; forma expedida hoy no documentada. |
| PUERTO BERRIO | suffix | letters | Puerto Berrío | Antioquia | sí | Grafía tomada del catálogo de coleccionistas. |
| PTO. BOYACA | suffix | letters | Puerto Boyacá | Boyacá | sí | Grafía tomada del catálogo de coleccionistas. |
| PTO. CARREÑO | suffix | letters | Puerto Carreño | Vichada | sí | Grafía tomada del catálogo de coleccionistas. |
| PTO. COLOMBIA | suffix | letters | Puerto Colombia | Atlántico | sí | Grafía tomada del catálogo de coleccionistas. |
| PTO TEJADA | suffix | letters | Puerto Tejada | Cauca | sí | Grafía tomada del catálogo de coleccionistas. |
| PUPIALES | suffix | letters | Pupiales | Nariño | sí | Grafía tomada del catálogo de coleccionistas. |
| PURIFICACION | suffix | letters | Purificación | Tolima | sí | Grafía tomada del catálogo de coleccionistas. |
| QUIBDO | suffix | letters | Quibdó | Chocó | sí | Grafía tomada del catálogo de coleccionistas. |
| QUIMBAYA | suffix | letters | Quimbaya | Quindío | sí | Grafía tomada del catálogo de coleccionistas. |
| RAMIRIQUI | suffix | letters | Ramiriquí | Boyacá | sí | Grafía tomada del catálogo de coleccionistas. |
| RESTREPO | suffix | letters | Restrepo | Meta | sí | Grafía tomada del catálogo de coleccionistas. |
| RICAURTE | suffix | letters | Ricaurte | Cundinamarca | sí | Grafía tomada del catálogo de coleccionistas. |
| RIOHACHA | suffix | letters | Riohacha | La Guajira | sí | Grafía tomada del catálogo de coleccionistas. |
| RIONEGRO | suffix | letters | Rionegro | Antioquia | sí | Grafía tomada del catálogo de coleccionistas. |
| RIOSUCIO | suffix | letters | Riosucio | Caldas | sí | Grafía tomada del catálogo de coleccionistas. |
| RIVERA | suffix | letters | Rivera | Huila | sí | Grafía tomada del catálogo de coleccionistas. |
| ROLDANILLO | suffix | letters | Roldanillo | Valle del Cauca | sí | Grafía tomada del catálogo de coleccionistas. |
| SABANAGRANDE | suffix | letters | Sabanagrande | Atlántico | sí | Grafía tomada del catálogo de coleccionistas. |
| SABANETA | suffix | letters | Sabaneta | Antioquia | sí | Grafía tomada del catálogo de coleccionistas. |
| SABOYA | suffix | letters | Saboyá | Boyacá | sí | Grafía tomada del catálogo de coleccionistas. |
| SAHAGUN | suffix | letters | Sahagún | Córdoba | sí | Grafía tomada del catálogo de coleccionistas. |
| SALAMINA | suffix | letters | Salamina | Caldas | sí | Grafía tomada del catálogo de coleccionistas. |
| SAMANIEGO | suffix | letters | Samaniego | Nariño | sí | Grafía tomada del catálogo de coleccionistas. |
| SAMPUES | suffix | letters | Sampués | Sucre | sí | Grafía tomada del catálogo de coleccionistas. |
| EL SANTUARIO | suffix | letters | El Santuario | Antioquia | sí | Grafía tomada del catálogo de coleccionistas. |
| S. ANDRES ISLA | suffix | letters | San Andrés | Archipiélago de San Andrés, Providencia y Santa Catalina | sí | Grafía tomada del catálogo de coleccionistas. |
| SAN GIL | suffix | letters | San Gil | Santander | sí | Grafía tomada del catálogo de coleccionistas. |
| SAN JUAN NEP | suffix | letters | San Juan Nepomuceno | Bolívar | sí | Grafía tomada del catálogo de coleccionistas. |
| S. V. CHUCURI | suffix | letters | San Vicente de Chucurí | Santander | sí | Grafía tomada del catálogo de coleccionistas. |
| SANDONA | suffix | letters | Sandoná | Nariño | sí | Grafía tomada del catálogo de coleccionistas. |
| SANTA MARTA | suffix | letters | Santa Marta | Magdalena | sí | Grafía tomada del catálogo de coleccionistas. |
| S. ROSA CABAL | suffix | letters | Santa Rosa de Cabal | Risaralda | sí | Grafía documentada con mayor frecuencia en el catálogo de coleccionistas; forma expedida hoy no documentada. |
| STA. R. CABAL | suffix | letters | Santa Rosa de Cabal | Risaralda | no | Grafía documentada con menor frecuencia en el catálogo de coleccionistas; forma expedida hoy no documentada. |
| STA. ROSA CABAL | suffix | letters | Santa Rosa de Cabal | Risaralda | no | Grafía documentada con menor frecuencia en el catálogo de coleccionistas; forma expedida hoy no documentada. |
| STA R. DE CABAL | suffix | letters | Santa Rosa de Cabal | Risaralda | no | Grafía documentada con menor frecuencia en el catálogo de coleccionistas; forma expedida hoy no documentada. |
| STA. ROSA OSOS | suffix | letters | Santa Rosa de Osos | Antioquia | sí | Grafía tomada del catálogo de coleccionistas. |
| STA ROSA VTBO | suffix | letters | Santa Rosa de Viterbo | Boyacá | sí | Grafía tomada del catálogo de coleccionistas. |
| STAFE DE ANT. | suffix | letters | Santa Fé de Antioquia | Antioquia | sí | Grafía documentada con mayor frecuencia en el catálogo de coleccionistas; forma expedida hoy no documentada. |
| STAFE ANT. | suffix | letters | Santa Fé de Antioquia | Antioquia | no | Grafía documentada con menor frecuencia en el catálogo de coleccionistas; forma expedida hoy no documentada. |
| S. QUILICHAO | suffix | letters | Santander de Quilichao | Cauca | sí | Grafía tomada del catálogo de coleccionistas. |
| SEVILLA | suffix | letters | Sevilla | Valle del Cauca | sí | Grafía tomada del catálogo de coleccionistas. |
| SINCELEJO | suffix | letters | Sincelejo | Sucre | sí | Grafía tomada del catálogo de coleccionistas. |
| SOACHA | suffix | letters | Soacha | Cundinamarca | sí | Grafía tomada del catálogo de coleccionistas. |
| SOATA | suffix | letters | Soatá | Boyacá | sí | Grafía tomada del catálogo de coleccionistas. |
| SOCORRO | suffix | letters | Socorro | Santander | sí | Grafía documentada con mayor frecuencia en el catálogo de coleccionistas; forma expedida hoy no documentada. |
| EL SOCORRO | suffix | letters | Socorro | Santander | no | Grafía documentada con menor frecuencia en el catálogo de coleccionistas; forma expedida hoy no documentada. |
| SOGAMOSO | suffix | letters | Sogamoso | Boyacá | sí | Grafía tomada del catálogo de coleccionistas. |
| SOLEDAD | suffix | letters | Soledad | Atlántico | sí | Grafía tomada del catálogo de coleccionistas. |
| SONSON | suffix | letters | Sonsón | Antioquia | sí | Grafía tomada del catálogo de coleccionistas. |
| TIMANA | suffix | letters | Timaná | Huila | sí | Grafía tomada del catálogo de coleccionistas. |
| TIMBIO | suffix | letters | Timbío | Cauca | sí | Grafía tomada del catálogo de coleccionistas. |
| TULUA | suffix | letters | Tuluá | Valle del Cauca | sí | Grafía tomada del catálogo de coleccionistas. |
| TUMACO | suffix | letters | San Andrés de Tumaco | Nariño | sí | Grafía tomada del catálogo de coleccionistas. |
| TUNJA | suffix | letters | Tunja | Boyacá | sí | Grafía tomada del catálogo de coleccionistas. |
| TUQUERRES | suffix | letters | Túquerres | Nariño | sí | Grafía tomada del catálogo de coleccionistas. |
| TURBACO | suffix | letters | Turbaco | Bolívar | sí | Grafía tomada del catálogo de coleccionistas. |
| TURBO | suffix | letters | Turbo | Antioquia | sí | Grafía tomada del catálogo de coleccionistas. |
| UBATE | suffix | letters | Villa de San Diego de Ubaté | Cundinamarca | sí | Grafía tomada del catálogo de coleccionistas. |
| URRAO | suffix | letters | Urrao | Antioquia | sí | Grafía tomada del catálogo de coleccionistas. |
| VALLEDUPAR | suffix | letters | Valledupar | Cesar | sí | Grafía tomada del catálogo de coleccionistas. |
| VELEZ | suffix | letters | Vélez | Santander | sí | Grafía tomada del catálogo de coleccionistas. |
| VILLADELEYVA | suffix | letters | Villa de Leyva | Boyacá | sí | Grafía documentada con mayor frecuencia en el catálogo de coleccionistas; forma expedida hoy no documentada. |
| V. DE LEYVA | suffix | letters | Villa de Leyva | Boyacá | no | Grafía documentada con menor frecuencia en el catálogo de coleccionistas; forma expedida hoy no documentada. |
| V. DEL ROSARIO | suffix | letters | Villa del Rosario | Norte de Santander | sí | Grafía tomada del catálogo de coleccionistas. |
| VILLAMARIA | suffix | letters | Villamaría | Caldas | sí | Grafía tomada del catálogo de coleccionistas. |
| V/VICENCIO | suffix | letters | Villavicencio | Meta | no | Grafía documentada con menor frecuencia en el catálogo de coleccionistas; forma expedida hoy no documentada. |
| VILLAVICENCIO | suffix | letters | Villavicencio | Meta | sí | Grafía documentada con mayor frecuencia en el catálogo de coleccionistas; forma expedida hoy no documentada. |
| VILLETA | suffix | letters | Villeta | Cundinamarca | sí | Grafía tomada del catálogo de coleccionistas. |
| YARUMAL | suffix | letters | Yarumal | Antioquia | sí | Grafía tomada del catálogo de coleccionistas. |
| YOPAL | suffix | letters | Yopal | Casanare | sí | Grafía tomada del catálogo de coleccionistas. |
| YUMBO | suffix | letters | Yumbo | Valle del Cauca | sí | Grafía tomada del catálogo de coleccionistas. |
| ZARZAL | suffix | letters | Zarzal | Valle del Cauca | sí | Grafía tomada del catálogo de coleccionistas. |
| ZIPAQUIRA | suffix | letters | Zipaquirá | Cundinamarca | sí | Grafía tomada del catálogo de coleccionistas. |
