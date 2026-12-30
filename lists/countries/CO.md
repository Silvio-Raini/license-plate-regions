# Colombia (CO)

- Continent: South America
- Records: 230 (213 active, 17 inactive)
- Data: [`CO.json`](../../data/countries/CO.json)
- Notes: [`CO.md`](../../notes/CO.md)
- Sources: [`CO.md`](../../sources/CO.md)

## Further information

# Colombia (CO)

**Current:** Passenger car plates bear three letters and three digits. The geographic indication is the name of the municipio in which the vehicle file is held, embossed at the bottom (Ficha técnica MT-001). Long names are abbreviated by the Dirección General de Transporte. Motorcycle plates bear COLOMBIA instead and no place name. Today the letter series is not a reliable geographic indicator.

The place legend remains in effect (as of December 2026). The bill “Una placa, un país” (137/2022C), which sought to remove the municipio name, was shelved. In October 2026 the Ministry of Transport refers to the Ficha técnica MT-001.

**Dataset:** 230 records for 217 municipios (including Bogotá and San Andrés); 213 of the records are active and 17 inactive. 229 records come from the collectors' catalog and one from Global License Plates.

- **Origin:** With the exception of B/BMEJA, the plate text (`code`) comes from the PLACA column of the public collectors' catalog of the Flickr group “placas”. Rows containing plate text and at least one photo URL are included. The text has been adopted unchanged; only leading and trailing spaces were removed. The catalog entries are mostly dated 2008–2009; the most recent dates from 2014.
- **Verification:** The photos were not examined. The abbreviations that differ from the place name (e.g. C. BOLIVAR, LA UNION V.) and the separate rows for multiple spellings of the same place show that the column reproduces the printed plate text. 42 of the 43 inscriptions on Global License Plates match exactly. The divergent form B/BMEJA (catalog: B/BERMEJA) is included as an additional variant for Barrancabermeja.
- **Status of the list:** incomplete and not official. No complete official list of the printed municipio legends and abbreviations was found.
- **`position: suffix`:** The legend appears on a separate line below the combination of three letters and three digits and does not form part of the combination itself. `code_type` is `letters`, even if the text contains dots or slashes.
- **Names:** `region_name` is the city and `parent_region` the departamento given in the catalog, each in the official spelling of the DANE list of municipalities, DIVIPOLA. Bogotá is a separate capital district (listed under Cundinamarca in the catalog) and therefore has `parent_region` “Colombia”.
- **Cleanup:** The two rows EL BORDO and PATIA (EL BORDO), which have the same text EL BORDO, have been merged into a single record for Patía. The catalog lists Rivera under Tolima; according to DANE, a municipio of that name exists only in Huila, so it has been placed there. BARBOSA occurs in Antioquia and Santander and therefore appears twice in the list. ARMERO/GUAYABAL has been adopted because Carros y Clásicos confirms that both names appear together on the plate.

**Rule for `is_active`:**
- The basis is the RUNT dataset of traffic offices (`tipo_actor = 'OT'`, retrieved in full with 7,019 monthly reports, as of 14 October 2026). The RUNT data serve only for cross-checking and do not provide any plate text.
- A municipio is considered active if at least one traffic office there carried out certification in any of the months from January to July 2026 (`certifico = 'SI'`). July 2026 is the last complete month; the months with incomplete data, August and December 2026, are not counted.
- The 7 municipios with no match were checked individually. The cross-check revealed no name discrepancies. The deciding factor was the RUNT dataset on the vehicle fleet (as of 22 December 2026): if it shows new registrations for 2026, the legend is active.
- Additionally active as a result (3): MARIQUITA (Tolima, 4,312 registrations), TULUA (Valle del Cauca, 4,740), TUNJA (Boyacá, 6,337).
- Still inactive because no current traffic office handling registrations is documented (4):
  - AQUITANIA (Boyacá): no registrations in the vehicle fleet, no office of the ITBOY traffic institute.
  - BARAYA (Huila): no registrations in the vehicle fleet; a private directory reports that the branch office closed in 2003.
  - CAMPOALEGRE (Huila): The ITTC institute is listed but carried out no certification from January to July 2026; the vehicle fleet contains no registrations.
  - LA UNION (Antioquia): most recent registrations in the vehicle fleet date from 2004.
- The basic rule continues to apply to the other municipios. ARANZAZU (Caldas) is the only one of them with no new registrations in 2026 (most recently in 2024) and remains active.
- When there are several spellings for the same municipio, only the one with the most photo URLs in the catalog is active (9 municipios). The other 11 are inactive: 10 forms less frequently documented in the catalog and B/BMEJA, which appears only on Global License Plates. The catalog date is not suitable for this purpose, because it appears next to the uploader and does not document a year of issue. In all of these cases, there is no evidence of which form is issued today:
  - Barrancabermeja: active B/BERMEJA; inactive B/BMEJA
  - Ciudad Bolívar: active C. BOLIVAR; inactive CIUDAD BOLIVAR
  - Floridablanca: active FLORIDABLANCA; inactive FDA. BLANCA
  - Puerto Asís: active PTO. ASIS; inactive PUERTO ASIS
  - Santa Rosa de Cabal: active S. ROSA CABAL; inactive STA. R. CABAL, STA. ROSA CABAL, STA R. DE CABAL
  - Santa Fé de Antioquia: active STAFE DE ANT.; inactive STAFE ANT.
  - Socorro: active SOCORRO; inactive EL SOCORRO
  - Villa de Leyva: active VILLADELEYVA; inactive V. DE LEYVA
  - Villavicencio: active VILLAVICENCIO; inactive V/VICENCIO
- Bogotá: BOGOTA D.C. is active; BOGOTA D.E. and STFE DE BOGOTA are historical based on the documented periods. Both also appear in the catalog.

**Omitted catalog rows (17 of 247):**
- Plate text without a photo URL (1): EL GUAMO (Guamo, Tolima).
- Without plate text and without a photo URL (16): AMBORCO-PALERMO (HUILA), BOLIVAR (CAUCA), CAREPA (ANTIOQUIA), CONVENCION (NORTE DE SANTANDER), EL ALISAL (ARAUCA), LA MACARENA (META), LERIDA (TOLIMA), MAICAO (GUAJIRA), MALAMBO (ATLANTICO), PUERTO INIRIDA (GUAINIA), ROVIRA (TOLIMA), SAN JOSE DEL GUAVIARE (GUAVIARE), SAN VICENTE DEL CAGUAN (CAQUETA), SANTA ROSA DEL SUR (BOLIVAR), SARAVENA (ARAUCA), TARQUI (HUILA).
- No row was omitted on account of unclear or ambiguous plate text.

**Historical, cannot be recorded as a complete list:**
- Before 1972, departamentos and municipios issued their own plates. 1967–1972: one letter for departamento capitals, two for municipal traffic offices. No complete list of letters.
- 1972–1988, black plates: two letters stacked one above the other designated the city. Only AA Bogotá, KA Medellín and H for the Eje Cafetero, or the old Caldas, are documented more than once. For commercial passenger and freight transport vehicles (servicio público), Carros y Clásicos lists S Bogotá, T Antioquia, V Valle, W Viejo Caldas, X Santander. This is not a complete mapping.
- From 1988: initially, opening series that evoked the city (among others BAA Bogotá, MLA Medellín, CAA Cali). Later abandoned.
- Bogotá legends: BOGOTA D.E. until 1991, STFE DE BOGOTA 1991–2000, BOGOTA D.C. since 2000.

**Gaps:**
- A legend is missing for 79 of the 292 municipios that are active according to RUNT (a traffic office carrying out certification, or new registrations in 2026). More recent spellings from about 2010 onward are scarcely recorded.
- There is no official confirmation of whether a spelling marked as active is still issued in exactly that form today.
- The collector's list on authorandbookinfo.com is incomplete, contains blanks and “or” mappings, and has not been adopted.
- An article in El Tiempo (2025) names further individual letters, but describes them as never having been uniform or fully official, and was written with AI assistance. Not adopted.
- Cartagena plates may bear CARTAGENA above the series and COLOMBIA at the bottom; this is a design variant, not a second list of codes.

## Sources

# Sources CO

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

## Collectors' catalog and cross-checking
- https://docs.google.com/spreadsheets/d/1-1AgfQi1RigLdLw_znwSLvT2YrpxWrYqEx3g_oC_zLY/export?format=csv (collectors' catalog, plate text)
- https://www.flickr.com/groups/placas/ (Flickr group associated with the catalog)
- https://www.datos.gov.co/resource/epfm-5fhb.json?$where=tipo_actor='OT'&$limit=50000 (RUNT traffic offices, only for `is_active`)
- https://www.datos.gov.co/Transporte/CRECIMIENTO-DEL-PARQUE-AUTOMOTOR-RUNT2-0/u3vn-bdcy (RUNT vehicle fleet, new registrations in 2026 in Mariquita, Tuluá and Tunja)
- https://simutsas.com/tarifas/ (Tuluá, 2026 fees for first registration)
- https://transitotunja.com/6-matricula-inicial-vehiculo-servicio-particular/ (Tunja, first registration)
- https://sansebastiandemariquita-tolima.gov.co/NuestraAlcaldia/Funcionarios/Paginas/Secretar%C3%ADa-de-Transito-y-Movilidad.aspx (Mariquita, traffic office)
- https://www.itboy.gov.co/index.php?Itemid=778&catid=118&id=1626%3Anoticia4&option=com_content&view=article (ITBOY offices, without Aquitania)
- https://tecnoautos.com/actualidad/directorio/secretaria-de-transito-y-transporte-baraya-huila-codigo-dane-41078/ (Baraya, closure in 2003)
- https://campoalegre-huila.gov.co/NuestraAlcaldia/SaladePrensa/Paginas/MINISTERIO-DE-TRANSPORTE-RECLASIFICO-EL-TRANSITO-DE-CAMPOALEGRE.aspx (Campoalegre, ITTC 2022)
- https://www.datos.gov.co/resource/gdxc-w37w.json?$limit=2000 (DANE DIVIPOLA, official names)
- https://www.camara.gov.co/una-placa-un-pais-1750/ (shelved bill to abolish the place legend)
- https://www.arielapp.co/es/biblioteca/documento/mintransporte-concepto-20261341554491-de-2026-ea8a59dc (Mintransporte 2026, Ficha técnica MT-001)

## Evidence for each legend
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

## License plate codes

| Code | Position | Type | Region | Parent region | Active | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| ACACIAS | suffix | letters | Acacías | Meta | yes | Spelling from the collectors' catalog. |
| AGUACHICA | suffix | letters | Aguachica | Cesar | yes | Spelling from the collectors' catalog. |
| AGUADAS | suffix | letters | Aguadas | Caldas | yes | Spelling from the collectors' catalog. |
| AGUAZUL | suffix | letters | Aguazul | Casanare | yes | Spelling from the collectors' catalog. |
| ALVARADO | suffix | letters | Alvarado | Tolima | yes | Spelling from the collectors' catalog. |
| ANDALUCIA | suffix | letters | Andalucía | Valle del Cauca | yes | Spelling from the collectors' catalog. |
| ANDES | suffix | letters | Andes | Antioquia | yes | Spelling from the collectors' catalog. |
| ANSERMA | suffix | letters | Anserma | Caldas | yes | Spelling from the collectors' catalog. |
| APARTADO | suffix | letters | Apartadó | Antioquia | yes | Spelling from the collectors' catalog. |
| AQUITANIA | suffix | letters | Aquitania | Boyacá | no | No current traffic office handling registrations is documented. Spelling from the collectors' catalog. |
| ARACATACA | suffix | letters | Aracataca | Magdalena | yes | Spelling from the collectors' catalog. |
| ARANZAZU | suffix | letters | Aranzazu | Caldas | yes | Spelling from the collectors' catalog. |
| ARAUCA | suffix | letters | Arauca | Arauca | yes | Spelling from the collectors' catalog. |
| ARJONA | suffix | letters | Arjona | Bolívar | yes | Spelling from the collectors' catalog. |
| ARMENIA | suffix | letters | Armenia | Quindío | yes | Spelling from the collectors' catalog. |
| ARMERO/GUAYABAL | suffix | letters | Armero | Tolima | yes | Spelling from the collectors' catalog. |
| BARANOA | suffix | letters | Baranoa | Atlántico | yes | Spelling from the collectors' catalog. |
| BARAYA | suffix | letters | Baraya | Huila | no | No current traffic office handling registrations is documented. Spelling from the collectors' catalog. |
| BARBOSA | suffix | letters | Barbosa | Antioquia | yes | Same text in several departamentos. Spelling from the collectors' catalog. |
| BARBOSA | suffix | letters | Barbosa | Santander | yes | Same text in several departamentos. Spelling from the collectors' catalog. |
| B/BERMEJA | suffix | letters | Barrancabermeja | Santander | yes | Spelling most frequently documented in the collectors' catalog; form issued today undocumented. |
| B/BMEJA | suffix | letters | Barrancabermeja | Santander | no | Another spelling, documented on Global License Plates; form issued today undocumented. |
| BARRANQUILLA | suffix | letters | Barranquilla | Atlántico | yes | Spelling from the collectors' catalog. |
| BELEN | suffix | letters | Belén de los Andaquíes | Caquetá | yes | Spelling from the collectors' catalog. |
| BELLO | suffix | letters | Bello | Antioquia | yes | Spelling from the collectors' catalog. |
| BOGOTA D.C. | suffix | letters | Bogotá, D.C. | Colombia | yes | Spelling from the collectors' catalog. |
| BOGOTA D.E. | suffix | letters | Bogotá, D.C. | Colombia | no | Historical, until 1991. Spelling from the collectors' catalog. |
| STFE DE BOGOTA | suffix | letters | Bogotá, D.C. | Colombia | no | Historical 1991–2000. Spelling from the collectors' catalog. |
| BOSCONIA | suffix | letters | Bosconia | Cesar | yes | Spelling from the collectors' catalog. |
| BUCARAMANGA | suffix | letters | Bucaramanga | Santander | yes | Spelling from the collectors' catalog. |
| BUENAVENTURA | suffix | letters | Buenaventura | Valle del Cauca | yes | Spelling from the collectors' catalog. |
| BUESACO | suffix | letters | Buesaco | Nariño | yes | Spelling from the collectors' catalog. |
| BUGA | suffix | letters | Guadalajara de Buga | Valle del Cauca | yes | Spelling from the collectors' catalog. |
| CAICEDONIA | suffix | letters | Caicedonia | Valle del Cauca | yes | Spelling from the collectors' catalog. |
| CALARCA | suffix | letters | Calarcá | Quindío | yes | Spelling from the collectors' catalog. |
| CALDAS | suffix | letters | Caldas | Antioquia | yes | Spelling from the collectors' catalog. |
| CALI | suffix | letters | Santiago de Cali | Valle del Cauca | yes | Spelling from the collectors' catalog. |
| CAMPOALEGRE | suffix | letters | Campoalegre | Huila | no | No current traffic office handling registrations is documented. Spelling from the collectors' catalog. |
| CALOTO | suffix | letters | Caloto | Cauca | yes | Spelling from the collectors' catalog. |
| CANDELARIA | suffix | letters | Candelaria | Valle del Cauca | yes | Spelling from the collectors' catalog. |
| CAQUEZA | suffix | letters | Cáqueza | Cundinamarca | yes | Spelling from the collectors' catalog. |
| CARMEN BOL. | suffix | letters | El Carmen de Bolívar | Bolívar | yes | Spelling from the collectors' catalog. |
| CARTAGENA | suffix | letters | Cartagena de Indias | Bolívar | yes | Spelling from the collectors' catalog. |
| CARTAGO | suffix | letters | Cartago | Valle del Cauca | yes | Spelling from the collectors' catalog. |
| CAUCASIA | suffix | letters | Caucasia | Antioquia | yes | Spelling from the collectors' catalog. |
| CERETE | suffix | letters | Cereté | Córdoba | yes | Spelling from the collectors' catalog. |
| CHACHAGUI | suffix | letters | Chachagüí | Nariño | yes | Spelling from the collectors' catalog. |
| CHAPARRAL | suffix | letters | Chaparral | Tolima | yes | Spelling from the collectors' catalog. |
| CHARALA | suffix | letters | Charalá | Santander | yes | Spelling from the collectors' catalog. |
| CHIA | suffix | letters | Chía | Cundinamarca | yes | Spelling from the collectors' catalog. |
| CHINCHINA | suffix | letters | Chinchiná | Caldas | yes | Spelling from the collectors' catalog. |
| CHINU | suffix | letters | Chinú | Córdoba | yes | Spelling from the collectors' catalog. |
| CHIQUINQUIRA | suffix | letters | Chiquinquirá | Boyacá | yes | Spelling from the collectors' catalog. |
| CHOCONTA | suffix | letters | Chocontá | Cundinamarca | yes | Spelling from the collectors' catalog. |
| CIENAGA | suffix | letters | Ciénaga | Magdalena | yes | Spelling from the collectors' catalog. |
| CIRCASIA | suffix | letters | Circasia | Quindío | yes | Spelling from the collectors' catalog. |
| C. BOLIVAR | suffix | letters | Ciudad Bolívar | Antioquia | yes | Spelling most frequently documented in the collectors' catalog; form issued today undocumented. |
| CIUDAD BOLIVAR | suffix | letters | Ciudad Bolívar | Antioquia | no | Spelling less frequently documented in the collectors' catalog; form issued today undocumented. |
| CLEMENCIA | suffix | letters | Clemencia | Bolívar | yes | Spelling from the collectors' catalog. |
| CODAZZI | suffix | letters | Agustín Codazzi | Cesar | yes | Spelling from the collectors' catalog. |
| COMBITA | suffix | letters | Cómbita | Boyacá | yes | Spelling from the collectors' catalog. |
| COPACABANA | suffix | letters | Copacabana | Antioquia | yes | Spelling from the collectors' catalog. |
| COROZAL | suffix | letters | Corozal | Sucre | yes | Spelling from the collectors' catalog. |
| COTA | suffix | letters | Cota | Cundinamarca | yes | Spelling from the collectors' catalog. |
| CUCUTA | suffix | letters | San José de Cúcuta | Norte de Santander | yes | Spelling from the collectors' catalog. |
| DOSQUEBRADAS | suffix | letters | Dosquebradas | Risaralda | yes | Spelling from the collectors' catalog. |
| DUITAMA | suffix | letters | Duitama | Boyacá | yes | Spelling from the collectors' catalog. |
| EL BANCO | suffix | letters | El Banco | Magdalena | yes | Spelling from the collectors' catalog. |
| EL BORDO | suffix | letters | Patía | Cauca | yes | Spelling from the collectors' catalog. |
| EL CERRITO | suffix | letters | El Cerrito | Valle del Cauca | yes | Spelling from the collectors' catalog. |
| EL ROSAL | suffix | letters | El Rosal | Cundinamarca | yes | Spelling from the collectors' catalog. |
| EL TAMBO | suffix | letters | El Tambo | Cauca | yes | Spelling from the collectors' catalog. |
| EL ZULIA | suffix | letters | El Zulia | Norte de Santander | yes | Spelling from the collectors' catalog. |
| ENVIGADO | suffix | letters | Envigado | Antioquia | yes | Spelling from the collectors' catalog. |
| ESPINAL | suffix | letters | Espinal | Tolima | yes | Spelling from the collectors' catalog. |
| FACATATIVA | suffix | letters | Facatativá | Cundinamarca | yes | Spelling from the collectors' catalog. |
| FLORENCIA | suffix | letters | Florencia | Caquetá | yes | Spelling from the collectors' catalog. |
| FLORIDA | suffix | letters | Florida | Valle del Cauca | yes | Spelling from the collectors' catalog. |
| FDA. BLANCA | suffix | letters | Floridablanca | Santander | no | Spelling less frequently documented in the collectors' catalog; form issued today undocumented. |
| FLORIDABLANCA | suffix | letters | Floridablanca | Santander | yes | Spelling most frequently documented in the collectors' catalog; form issued today undocumented. |
| FRESNO | suffix | letters | Fresno | Tolima | yes | Spelling from the collectors' catalog. |
| FRONTINO | suffix | letters | Frontino | Antioquia | yes | Spelling from the collectors' catalog. |
| FUNDACION | suffix | letters | Fundación | Magdalena | yes | Spelling from the collectors' catalog. |
| FUNZA | suffix | letters | Funza | Cundinamarca | yes | Spelling from the collectors' catalog. |
| FUSAGASUGA | suffix | letters | Fusagasugá | Cundinamarca | yes | Spelling from the collectors' catalog. |
| GALAPA | suffix | letters | Galapa | Atlántico | yes | Spelling from the collectors' catalog. |
| GARZON | suffix | letters | Garzón | Huila | yes | Spelling from the collectors' catalog. |
| GIRARDOT | suffix | letters | Girardot | Cundinamarca | yes | Spelling from the collectors' catalog. |
| GIRARDOTA | suffix | letters | Girardota | Antioquia | yes | Spelling from the collectors' catalog. |
| GIRON | suffix | letters | Girón | Santander | yes | Spelling from the collectors' catalog. |
| GRANADA | suffix | letters | Granada | Meta | yes | Spelling from the collectors' catalog. |
| GUACARI | suffix | letters | Guacarí | Valle del Cauca | yes | Spelling from the collectors' catalog. |
| GUACHUCAL | suffix | letters | Guachucal | Nariño | yes | Spelling from the collectors' catalog. |
| GUADALUPE | suffix | letters | Guadalupe | Huila | yes | Spelling from the collectors' catalog. |
| GUAMAL | suffix | letters | Guamal | Meta | yes | Spelling from the collectors' catalog. |
| GUAMO | suffix | letters | Guamo | Tolima | yes | Spelling from the collectors' catalog. |
| GUARNE | suffix | letters | Guarne | Antioquia | yes | Spelling from the collectors' catalog. |
| GUATEQUE | suffix | letters | Guateque | Boyacá | yes | Spelling from the collectors' catalog. |
| HATONUEVO | suffix | letters | Hatonuevo | La Guajira | yes | Spelling from the collectors' catalog. |
| HONDA | suffix | letters | Honda | Tolima | yes | Spelling from the collectors' catalog. |
| IBAGUE | suffix | letters | Ibagué | Tolima | yes | Spelling from the collectors' catalog. |
| IMUES | suffix | letters | Imués | Nariño | yes | Spelling from the collectors' catalog. |
| IPIALES | suffix | letters | Ipiales | Nariño | yes | Spelling from the collectors' catalog. |
| ISTMINA | suffix | letters | Istmina | Chocó | yes | Spelling from the collectors' catalog. |
| ITAGUI | suffix | letters | Itagüí | Antioquia | yes | Spelling from the collectors' catalog. |
| JAMUNDI | suffix | letters | Jamundí | Valle del Cauca | yes | Spelling from the collectors' catalog. |
| LA CALERA | suffix | letters | La Calera | Cundinamarca | yes | Spelling from the collectors' catalog. |
| LA CEJA | suffix | letters | La Ceja | Antioquia | yes | Spelling from the collectors' catalog. |
| LA DORADA | suffix | letters | La Dorada | Caldas | yes | Spelling from the collectors' catalog. |
| LA ESTRELLA | suffix | letters | La Estrella | Antioquia | yes | Spelling from the collectors' catalog. |
| LA PAZ | suffix | letters | La Paz | Cesar | yes | Spelling from the collectors' catalog. |
| LA PLATA | suffix | letters | La Plata | Huila | yes | Spelling from the collectors' catalog. |
| LA TEBAIDA | suffix | letters | La Tebaida | Quindío | yes | Spelling from the collectors' catalog. |
| LA UNION | suffix | letters | La Unión | Antioquia | no | No current traffic office handling registrations is documented. Spelling from the collectors' catalog. |
| LA UNION V. | suffix | letters | La Unión | Valle del Cauca | yes | Spelling from the collectors' catalog. |
| LA VIRGINIA | suffix | letters | La Virginia | Risaralda | yes | Spelling from the collectors' catalog. |
| LETICIA | suffix | letters | Leticia | Amazonas | yes | Spelling from the collectors' catalog. |
| LIBANO | suffix | letters | Líbano | Tolima | yes | Spelling from the collectors' catalog. |
| LORICA | suffix | letters | Lorica | Córdoba | yes | Spelling from the collectors' catalog. |
| LOS PATIOS | suffix | letters | Los Patios | Norte de Santander | yes | Spelling from the collectors' catalog. |
| MAGANGUE | suffix | letters | Magangué | Bolívar | yes | Spelling from the collectors' catalog. |
| MALAGA | suffix | letters | Málaga | Santander | yes | Spelling from the collectors' catalog. |
| MANIZALES | suffix | letters | Manizales | Caldas | yes | Spelling from the collectors' catalog. |
| MANZANARES | suffix | letters | Manzanares | Caldas | yes | Spelling from the collectors' catalog. |
| MARINILLA | suffix | letters | Marinilla | Antioquia | yes | Spelling from the collectors' catalog. |
| MARIQUITA | suffix | letters | San Sebastián de Mariquita | Tolima | yes | Spelling from the collectors' catalog. |
| MEDELLIN | suffix | letters | Medellín | Antioquia | yes | Spelling from the collectors' catalog. |
| MELGAR | suffix | letters | Melgar | Tolima | yes | Spelling from the collectors' catalog. |
| MIRAFLORES | suffix | letters | Miraflores | Boyacá | yes | Spelling from the collectors' catalog. |
| MIRANDA | suffix | letters | Miranda | Cauca | yes | Spelling from the collectors' catalog. |
| MOCOA | suffix | letters | Mocoa | Putumayo | yes | Spelling from the collectors' catalog. |
| MOMPOS | suffix | letters | Santa Cruz de Mompox | Bolívar | yes | Spelling from the collectors' catalog. |
| MONIQUIRA | suffix | letters | Moniquirá | Boyacá | yes | Spelling from the collectors' catalog. |
| MONTERIA | suffix | letters | Montería | Córdoba | yes | Spelling from the collectors' catalog. |
| MOSQUERA | suffix | letters | Mosquera | Cundinamarca | yes | Spelling from the collectors' catalog. |
| NARINO N. | suffix | letters | Nariño | Nariño | yes | Spelling from the collectors' catalog. |
| NEIVA | suffix | letters | Neiva | Huila | yes | Spelling from the collectors' catalog. |
| NOBSA | suffix | letters | Nobsa | Boyacá | yes | Spelling from the collectors' catalog. |
| OCAÑA | suffix | letters | Ocaña | Norte de Santander | yes | Spelling from the collectors' catalog. |
| ORITO | suffix | letters | Orito | Putumayo | yes | Spelling from the collectors' catalog. |
| PACHO | suffix | letters | Pacho | Cundinamarca | yes | Spelling from the collectors' catalog. |
| PAIPA | suffix | letters | Paipa | Boyacá | yes | Spelling from the collectors' catalog. |
| PALERMO | suffix | letters | Palermo | Huila | yes | Spelling from the collectors' catalog. |
| PALMIRA | suffix | letters | Palmira | Valle del Cauca | yes | Spelling from the collectors' catalog. |
| PAMPLONA | suffix | letters | Pamplona | Norte de Santander | yes | Spelling from the collectors' catalog. |
| PASTO | suffix | letters | Pasto | Nariño | yes | Spelling from the collectors' catalog. |
| PAUJIL | suffix | letters | El Paujíl | Caquetá | yes | Spelling from the collectors' catalog. |
| PEREIRA | suffix | letters | Pereira | Risaralda | yes | Spelling from the collectors' catalog. |
| PIEDECUESTA | suffix | letters | Piedecuesta | Santander | yes | Spelling from the collectors' catalog. |
| PIENDAMO | suffix | letters | Piendamó-Tunía | Cauca | yes | Spelling from the collectors' catalog. |
| PITALITO | suffix | letters | Pitalito | Huila | yes | Spelling from the collectors' catalog. |
| PLANETA RICA | suffix | letters | Planeta Rica | Córdoba | yes | Spelling from the collectors' catalog. |
| PLATO | suffix | letters | Plato | Magdalena | yes | Spelling from the collectors' catalog. |
| POPAYAN | suffix | letters | Popayán | Cauca | yes | Spelling from the collectors' catalog. |
| PRADERA | suffix | letters | Pradera | Valle del Cauca | yes | Spelling from the collectors' catalog. |
| PTO. ASIS | suffix | letters | Puerto Asís | Putumayo | yes | Spelling most frequently documented in the collectors' catalog; form issued today undocumented. |
| PUERTO ASIS | suffix | letters | Puerto Asís | Putumayo | no | Spelling less frequently documented in the collectors' catalog; form issued today undocumented. |
| PUERTO BERRIO | suffix | letters | Puerto Berrío | Antioquia | yes | Spelling from the collectors' catalog. |
| PTO. BOYACA | suffix | letters | Puerto Boyacá | Boyacá | yes | Spelling from the collectors' catalog. |
| PTO. CARREÑO | suffix | letters | Puerto Carreño | Vichada | yes | Spelling from the collectors' catalog. |
| PTO. COLOMBIA | suffix | letters | Puerto Colombia | Atlántico | yes | Spelling from the collectors' catalog. |
| PTO TEJADA | suffix | letters | Puerto Tejada | Cauca | yes | Spelling from the collectors' catalog. |
| PUPIALES | suffix | letters | Pupiales | Nariño | yes | Spelling from the collectors' catalog. |
| PURIFICACION | suffix | letters | Purificación | Tolima | yes | Spelling from the collectors' catalog. |
| QUIBDO | suffix | letters | Quibdó | Chocó | yes | Spelling from the collectors' catalog. |
| QUIMBAYA | suffix | letters | Quimbaya | Quindío | yes | Spelling from the collectors' catalog. |
| RAMIRIQUI | suffix | letters | Ramiriquí | Boyacá | yes | Spelling from the collectors' catalog. |
| RESTREPO | suffix | letters | Restrepo | Meta | yes | Spelling from the collectors' catalog. |
| RICAURTE | suffix | letters | Ricaurte | Cundinamarca | yes | Spelling from the collectors' catalog. |
| RIOHACHA | suffix | letters | Riohacha | La Guajira | yes | Spelling from the collectors' catalog. |
| RIONEGRO | suffix | letters | Rionegro | Antioquia | yes | Spelling from the collectors' catalog. |
| RIOSUCIO | suffix | letters | Riosucio | Caldas | yes | Spelling from the collectors' catalog. |
| RIVERA | suffix | letters | Rivera | Huila | yes | Spelling from the collectors' catalog. |
| ROLDANILLO | suffix | letters | Roldanillo | Valle del Cauca | yes | Spelling from the collectors' catalog. |
| SABANAGRANDE | suffix | letters | Sabanagrande | Atlántico | yes | Spelling from the collectors' catalog. |
| SABANETA | suffix | letters | Sabaneta | Antioquia | yes | Spelling from the collectors' catalog. |
| SABOYA | suffix | letters | Saboyá | Boyacá | yes | Spelling from the collectors' catalog. |
| SAHAGUN | suffix | letters | Sahagún | Córdoba | yes | Spelling from the collectors' catalog. |
| SALAMINA | suffix | letters | Salamina | Caldas | yes | Spelling from the collectors' catalog. |
| SAMANIEGO | suffix | letters | Samaniego | Nariño | yes | Spelling from the collectors' catalog. |
| SAMPUES | suffix | letters | Sampués | Sucre | yes | Spelling from the collectors' catalog. |
| EL SANTUARIO | suffix | letters | El Santuario | Antioquia | yes | Spelling from the collectors' catalog. |
| S. ANDRES ISLA | suffix | letters | San Andrés | Archipiélago de San Andrés, Providencia y Santa Catalina | yes | Spelling from the collectors' catalog. |
| SAN GIL | suffix | letters | San Gil | Santander | yes | Spelling from the collectors' catalog. |
| SAN JUAN NEP | suffix | letters | San Juan Nepomuceno | Bolívar | yes | Spelling from the collectors' catalog. |
| S. V. CHUCURI | suffix | letters | San Vicente de Chucurí | Santander | yes | Spelling from the collectors' catalog. |
| SANDONA | suffix | letters | Sandoná | Nariño | yes | Spelling from the collectors' catalog. |
| SANTA MARTA | suffix | letters | Santa Marta | Magdalena | yes | Spelling from the collectors' catalog. |
| S. ROSA CABAL | suffix | letters | Santa Rosa de Cabal | Risaralda | yes | Spelling most frequently documented in the collectors' catalog; form issued today undocumented. |
| STA. R. CABAL | suffix | letters | Santa Rosa de Cabal | Risaralda | no | Spelling less frequently documented in the collectors' catalog; form issued today undocumented. |
| STA. ROSA CABAL | suffix | letters | Santa Rosa de Cabal | Risaralda | no | Spelling less frequently documented in the collectors' catalog; form issued today undocumented. |
| STA R. DE CABAL | suffix | letters | Santa Rosa de Cabal | Risaralda | no | Spelling less frequently documented in the collectors' catalog; form issued today undocumented. |
| STA. ROSA OSOS | suffix | letters | Santa Rosa de Osos | Antioquia | yes | Spelling from the collectors' catalog. |
| STA ROSA VTBO | suffix | letters | Santa Rosa de Viterbo | Boyacá | yes | Spelling from the collectors' catalog. |
| STAFE DE ANT. | suffix | letters | Santa Fé de Antioquia | Antioquia | yes | Spelling most frequently documented in the collectors' catalog; form issued today undocumented. |
| STAFE ANT. | suffix | letters | Santa Fé de Antioquia | Antioquia | no | Spelling less frequently documented in the collectors' catalog; form issued today undocumented. |
| S. QUILICHAO | suffix | letters | Santander de Quilichao | Cauca | yes | Spelling from the collectors' catalog. |
| SEVILLA | suffix | letters | Sevilla | Valle del Cauca | yes | Spelling from the collectors' catalog. |
| SINCELEJO | suffix | letters | Sincelejo | Sucre | yes | Spelling from the collectors' catalog. |
| SOACHA | suffix | letters | Soacha | Cundinamarca | yes | Spelling from the collectors' catalog. |
| SOATA | suffix | letters | Soatá | Boyacá | yes | Spelling from the collectors' catalog. |
| SOCORRO | suffix | letters | Socorro | Santander | yes | Spelling most frequently documented in the collectors' catalog; form issued today undocumented. |
| EL SOCORRO | suffix | letters | Socorro | Santander | no | Spelling less frequently documented in the collectors' catalog; form issued today undocumented. |
| SOGAMOSO | suffix | letters | Sogamoso | Boyacá | yes | Spelling from the collectors' catalog. |
| SOLEDAD | suffix | letters | Soledad | Atlántico | yes | Spelling from the collectors' catalog. |
| SONSON | suffix | letters | Sonsón | Antioquia | yes | Spelling from the collectors' catalog. |
| TIMANA | suffix | letters | Timaná | Huila | yes | Spelling from the collectors' catalog. |
| TIMBIO | suffix | letters | Timbío | Cauca | yes | Spelling from the collectors' catalog. |
| TULUA | suffix | letters | Tuluá | Valle del Cauca | yes | Spelling from the collectors' catalog. |
| TUMACO | suffix | letters | San Andrés de Tumaco | Nariño | yes | Spelling from the collectors' catalog. |
| TUNJA | suffix | letters | Tunja | Boyacá | yes | Spelling from the collectors' catalog. |
| TUQUERRES | suffix | letters | Túquerres | Nariño | yes | Spelling from the collectors' catalog. |
| TURBACO | suffix | letters | Turbaco | Bolívar | yes | Spelling from the collectors' catalog. |
| TURBO | suffix | letters | Turbo | Antioquia | yes | Spelling from the collectors' catalog. |
| UBATE | suffix | letters | Villa de San Diego de Ubaté | Cundinamarca | yes | Spelling from the collectors' catalog. |
| URRAO | suffix | letters | Urrao | Antioquia | yes | Spelling from the collectors' catalog. |
| VALLEDUPAR | suffix | letters | Valledupar | Cesar | yes | Spelling from the collectors' catalog. |
| VELEZ | suffix | letters | Vélez | Santander | yes | Spelling from the collectors' catalog. |
| VILLADELEYVA | suffix | letters | Villa de Leyva | Boyacá | yes | Spelling most frequently documented in the collectors' catalog; form issued today undocumented. |
| V. DE LEYVA | suffix | letters | Villa de Leyva | Boyacá | no | Spelling less frequently documented in the collectors' catalog; form issued today undocumented. |
| V. DEL ROSARIO | suffix | letters | Villa del Rosario | Norte de Santander | yes | Spelling from the collectors' catalog. |
| VILLAMARIA | suffix | letters | Villamaría | Caldas | yes | Spelling from the collectors' catalog. |
| V/VICENCIO | suffix | letters | Villavicencio | Meta | no | Spelling less frequently documented in the collectors' catalog; form issued today undocumented. |
| VILLAVICENCIO | suffix | letters | Villavicencio | Meta | yes | Spelling most frequently documented in the collectors' catalog; form issued today undocumented. |
| VILLETA | suffix | letters | Villeta | Cundinamarca | yes | Spelling from the collectors' catalog. |
| YARUMAL | suffix | letters | Yarumal | Antioquia | yes | Spelling from the collectors' catalog. |
| YOPAL | suffix | letters | Yopal | Casanare | yes | Spelling from the collectors' catalog. |
| YUMBO | suffix | letters | Yumbo | Valle del Cauca | yes | Spelling from the collectors' catalog. |
| ZARZAL | suffix | letters | Zarzal | Valle del Cauca | yes | Spelling from the collectors' catalog. |
| ZIPAQUIRA | suffix | letters | Zipaquirá | Cundinamarca | yes | Spelling from the collectors' catalog. |
