# Colombie (CO)

- Continent : Amérique du Sud
- Entrées : 230 (213 actives, 17 inactives)
- Données : [`CO.json`](../../data/countries/CO.json)
- Notes : [`CO.md`](../../notes/CO.md)
- Sources : [`CO.md`](../../sources/CO.md)

## Informations complémentaires

# Colombie (CO)

**Actuel :** Les plaques des voitures particulières portent trois lettres et trois chiffres. L'indication géographique est le nom, estampé en bas, du municipio où est tenu le dossier du véhicule (Ficha técnica MT-001). La Dirección General de Transporte abrège les noms longs. Les plaques de moto portent à la place COLOMBIA, sans nom de lieu. Aujourd'hui, la série de lettres n'est pas un indicateur géographique fiable.

La légende de lieu reste en vigueur (état en décembre 2026). Le projet de loi « Una placa, un país » (137/2022C) visant à supprimer le nom du municipio a été archivé. En octobre 2026, le ministère des Transports renvoie à la Ficha técnica MT-001.

**Jeu de données :** 230 entrées pour 217 municipios (dont Bogotá et San Andrés), parmi lesquelles 213 actives et 17 inactives. 229 entrées proviennent du catalogue de collectionneurs, une de Global License Plates.

- **Origine :** À l'exception de B/BMEJA, le texte de la plaque (`code`) provient de la colonne PLACA du catalogue public de collectionneurs du groupe Flickr « placas ». Sont incluses les lignes comportant un texte de plaque et au moins une URL de photo. Le texte est repris tel quel ; seuls les espaces de début et de fin ont été supprimés. Les entrées du catalogue sont pour la plupart datées de 2008–2009, la plus récente de 2014.
- **Vérification :** Les photos n'ont pas été examinées. Les abréviations qui s'écartent du nom de lieu (par exemple C. BOLIVAR, LA UNION V.) et les lignes distinctes consacrées à plusieurs graphies d'un même lieu montrent que la colonne reproduit le texte imprimé sur la plaque. 42 des 43 inscriptions de Global License Plates concordent exactement. La forme divergente B/BMEJA (catalogue : B/BERMEJA) est incluse comme variante supplémentaire pour Barrancabermeja.
- **Statut de la liste :** incomplète et non officielle. Aucune liste complète et officielle des légendes de municipios et des abréviations imprimées n'a été trouvée.
- **`position: suffix` :** La légende occupe une ligne distincte sous la combinaison de trois lettres et trois chiffres et ne fait pas partie de la combinaison elle-même. `code_type` vaut `letters`, même si le texte contient des points ou des barres obliques.
- **Noms :** `region_name` correspond à la ville et `parent_region` au departamento indiqués dans le catalogue, chacun dans la graphie officielle de la liste des communes DIVIPOLA du DANE. Bogotá constitue un district capitale à part (classé sous Cundinamarca dans le catalogue) et a donc pour `parent_region` « Colombie ».
- **Nettoyage :** Les deux lignes EL BORDO et PATIA (EL BORDO), qui ont le même texte EL BORDO, sont fusionnées en une seule entrée pour Patía. Dans le catalogue, Rivera figure sous Tolima ; selon le DANE, il n'existe de municipio de ce nom que dans le Huila, où il est donc classé. BARBOSA existe en Antioquia et dans le Santander et figure donc deux fois dans la liste. ARMERO/GUAYABAL est repris, car Carros y Clásicos confirme que les deux noms figurent ensemble sur la plaque.

**Règle pour `is_active` :**
- La base est le jeu de données RUNT des bureaux de la circulation (`tipo_actor = 'OT'`, consulté dans son intégralité avec 7 019 déclarations mensuelles, état au 14 octobre 2026). Les données RUNT servent uniquement au recoupement et ne fournissent aucun texte de plaque.
- Un municipio est considéré comme actif si au moins un bureau de la circulation y a effectué une certification au cours de l'un des mois de janvier à juillet 2026 (`certifico = 'SI'`). Juillet 2026 est le dernier mois complet ; les mois lacunaires d'août et de décembre 2026 ne sont pas pris en compte.
- Les 7 municipios sans correspondance ont été vérifiés un par un. Le recoupement n'a révélé aucune divergence de noms. Le critère déterminant a été le jeu de données RUNT sur le parc de véhicules (état au 22 décembre 2026) : s'il fait état de nouvelles immatriculations pour 2026, la légende est active.
- Également actifs de ce fait (3) : MARIQUITA (Tolima, 4 312 immatriculations), TULUA (Valle del Cauca, 4 740), TUNJA (Boyacá, 6 337).
- Restent inactifs, car aucun bureau de la circulation actuel chargé des immatriculations n'est attesté (4) :
  - AQUITANIA (Boyacá) : aucune immatriculation dans le parc de véhicules, aucun site de l'institut de la circulation ITBOY.
  - BARAYA (Huila) : aucune immatriculation dans le parc de véhicules ; un annuaire privé fait état de la fermeture de l'antenne en 2003.
  - CAMPOALEGRE (Huila) : l'institut ITTC est répertorié, mais n'a effectué aucune certification de janvier à juillet 2026 ; le parc de véhicules ne contient aucune immatriculation.
  - LA UNION (Antioquia) : dernières immatriculations dans le parc de véhicules en 2004.
- La règle de base reste applicable aux autres municipios. ARANZAZU (Caldas) est le seul d'entre eux à n'avoir aucune nouvelle immatriculation en 2026 (les dernières datent de 2024) et reste actif.
- Lorsqu'il existe plusieurs graphies pour un même municipio, seule celle qui compte le plus d'URL de photos dans le catalogue est active (9 municipios). Les 11 autres sont inactives : 10 formes plus rarement attestées dans le catalogue et B/BMEJA, qui ne figure que sur Global License Plates. La date du catalogue ne se prête pas à cet usage, car elle figure à côté du nom de la personne ayant mis la photo en ligne et n'atteste aucune année d'attribution. Dans tous ces cas, la forme attribuée aujourd'hui n'est pas attestée :
  - Barrancabermeja : active B/BERMEJA ; inactive B/BMEJA
  - Ciudad Bolívar : active C. BOLIVAR ; inactive CIUDAD BOLIVAR
  - Floridablanca : active FLORIDABLANCA ; inactive FDA. BLANCA
  - Puerto Asís : active PTO. ASIS ; inactive PUERTO ASIS
  - Santa Rosa de Cabal : active S. ROSA CABAL ; inactives STA. R. CABAL, STA. ROSA CABAL, STA R. DE CABAL
  - Santa Fé de Antioquia : active STAFE DE ANT. ; inactive STAFE ANT.
  - Socorro : active SOCORRO ; inactive EL SOCORRO
  - Villa de Leyva : active VILLADELEYVA ; inactive V. DE LEYVA
  - Villavicencio : active VILLAVICENCIO ; inactive V/VICENCIO
- Bogotá : BOGOTA D.C. est active ; BOGOTA D.E. et STFE DE BOGOTA sont historiques d'après les périodes attestées. Toutes deux figurent également dans le catalogue.

**Lignes du catalogue écartées (17 sur 247) :**
- Texte de plaque sans URL de photo (1) : EL GUAMO (Guamo, Tolima).
- Sans texte de plaque ni URL de photo (16) : AMBORCO-PALERMO (HUILA), BOLIVAR (CAUCA), CAREPA (ANTIOQUIA), CONVENCION (NORTE DE SANTANDER), EL ALISAL (ARAUCA), LA MACARENA (META), LERIDA (TOLIMA), MAICAO (GUAJIRA), MALAMBO (ATLANTICO), PUERTO INIRIDA (GUAINIA), ROVIRA (TOLIMA), SAN JOSE DEL GUAVIARE (GUAVIARE), SAN VICENTE DEL CAGUAN (CAQUETA), SANTA ROSA DEL SUR (BOLIVAR), SARAVENA (ARAUCA), TARQUI (HUILA).
- Aucune ligne n'a été écartée en raison d'un texte de plaque peu clair ou ambigu.

**Historique, impossible à enregistrer sous forme de liste complète :**
- Avant 1972, les departamentos et les municipios délivraient leurs propres plaques. 1967–1972 : une lettre pour les capitales de departamento, deux pour les bureaux municipaux de la circulation. Aucune liste complète des lettres.
- 1972–1988, plaques noires : deux lettres superposées désignaient la ville. Seuls AA Bogotá, KA Medellín et H pour l'Eje Cafetero, ou l'ancien Caldas, sont attestés à plusieurs reprises. Pour les véhicules de transport commercial de personnes et de marchandises (servicio público), Carros y Clásicos cite S Bogotá, T Antioquia, V Valle, W Viejo Caldas, X Santander. Il ne s'agit pas d'une table de correspondance complète.
- À partir de 1988, d'abord des séries initiales évoquant la ville (entre autres BAA Bogotá, MLA Medellín, CAA Cali). Abandonnées par la suite.
- Légendes de Bogotá : BOGOTA D.E. jusqu'en 1991, STFE DE BOGOTA 1991–2000, BOGOTA D.C. depuis 2000.

**Lacunes :**
- Il manque une légende pour 79 des 292 municipios actifs selon le RUNT (bureau de la circulation effectuant des certifications ou nouvelles immatriculations en 2026). Les graphies plus récentes, depuis 2010 environ, sont à peine enregistrées.
- Il n'est pas confirmé officiellement qu'une graphie marquée comme active soit encore délivrée aujourd'hui exactement sous cette forme.
- La liste de collectionneur publiée sur authorandbookinfo.com est incomplète, comporte des cases vides et des correspondances en « ou », et n'a pas été reprise.
- Un article d'El Tiempo (2025) cite d'autres lettres isolées, mais les présente comme n'ayant jamais été uniformes ni pleinement officielles, et a été rédigé avec l'aide de l'IA. Non repris.
- Les plaques de Cartagena peuvent porter CARTAGENA au-dessus de la série et COLOMBIA en bas ; il s'agit d'une variante de design, et non d'une seconde liste de codes.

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

## Catalogue de collectionneurs et recoupement
- https://docs.google.com/spreadsheets/d/1-1AgfQi1RigLdLw_znwSLvT2YrpxWrYqEx3g_oC_zLY/export?format=csv (catalogue de collectionneurs, texte de plaque)
- https://www.flickr.com/groups/placas/ (groupe Flickr associé au catalogue)
- https://www.datos.gov.co/resource/epfm-5fhb.json?$where=tipo_actor='OT'&$limit=50000 (bureaux de la circulation du RUNT, uniquement pour `is_active`)
- https://www.datos.gov.co/Transporte/CRECIMIENTO-DEL-PARQUE-AUTOMOTOR-RUNT2-0/u3vn-bdcy (parc de véhicules du RUNT, nouvelles immatriculations en 2026 à Mariquita, Tuluá et Tunja)
- https://simutsas.com/tarifas/ (Tuluá, tarifs 2026 de la première immatriculation)
- https://transitotunja.com/6-matricula-inicial-vehiculo-servicio-particular/ (Tunja, première immatriculation)
- https://sansebastiandemariquita-tolima.gov.co/NuestraAlcaldia/Funcionarios/Paginas/Secretar%C3%ADa-de-Transito-y-Movilidad.aspx (Mariquita, bureau de la circulation)
- https://www.itboy.gov.co/index.php?Itemid=778&catid=118&id=1626%3Anoticia4&option=com_content&view=article (sites de l'ITBOY, sans Aquitania)
- https://tecnoautos.com/actualidad/directorio/secretaria-de-transito-y-transporte-baraya-huila-codigo-dane-41078/ (Baraya, fermeture en 2003)
- https://campoalegre-huila.gov.co/NuestraAlcaldia/SaladePrensa/Paginas/MINISTERIO-DE-TRANSPORTE-RECLASIFICO-EL-TRANSITO-DE-CAMPOALEGRE.aspx (Campoalegre, ITTC 2022)
- https://www.datos.gov.co/resource/gdxc-w37w.json?$limit=2000 (DANE DIVIPOLA, noms officiels)
- https://www.camara.gov.co/una-placa-un-pais-1750/ (projet de loi archivé visant à abolir la légende de lieu)
- https://www.arielapp.co/es/biblioteca/documento/mintransporte-concepto-20261341554491-de-2026-ea8a59dc (Mintransporte 2026, Ficha técnica MT-001)

## Attestations par légende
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
- BOGOTA D.C. (Bogotá, D.C., Colombie): http://www.flickr.com/photos/pattoncito/2471478157/
- BOGOTA D.E. (Bogotá, D.C., Colombie): http://www.flickr.com/photos/pattoncito/5470498248/
- STFE DE BOGOTA (Bogotá, D.C., Colombie): http://www.flickr.com/photos/pattoncito/2471461421/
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

## Codes d'immatriculation

| Code | Position | Type | Région | Région de rattachement | Actif | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| ACACIAS | suffix | letters | Acacías | Meta | oui | Graphie tirée du catalogue de collectionneurs. |
| AGUACHICA | suffix | letters | Aguachica | Cesar | oui | Graphie tirée du catalogue de collectionneurs. |
| AGUADAS | suffix | letters | Aguadas | Caldas | oui | Graphie tirée du catalogue de collectionneurs. |
| AGUAZUL | suffix | letters | Aguazul | Casanare | oui | Graphie tirée du catalogue de collectionneurs. |
| ALVARADO | suffix | letters | Alvarado | Tolima | oui | Graphie tirée du catalogue de collectionneurs. |
| ANDALUCIA | suffix | letters | Andalucía | Valle del Cauca | oui | Graphie tirée du catalogue de collectionneurs. |
| ANDES | suffix | letters | Andes | Antioquia | oui | Graphie tirée du catalogue de collectionneurs. |
| ANSERMA | suffix | letters | Anserma | Caldas | oui | Graphie tirée du catalogue de collectionneurs. |
| APARTADO | suffix | letters | Apartadó | Antioquia | oui | Graphie tirée du catalogue de collectionneurs. |
| AQUITANIA | suffix | letters | Aquitania | Boyacá | non | Aucun bureau de la circulation actuel chargé des immatriculations n'est attesté. Graphie tirée du catalogue de collectionneurs. |
| ARACATACA | suffix | letters | Aracataca | Magdalena | oui | Graphie tirée du catalogue de collectionneurs. |
| ARANZAZU | suffix | letters | Aranzazu | Caldas | oui | Graphie tirée du catalogue de collectionneurs. |
| ARAUCA | suffix | letters | Arauca | Arauca | oui | Graphie tirée du catalogue de collectionneurs. |
| ARJONA | suffix | letters | Arjona | Bolívar | oui | Graphie tirée du catalogue de collectionneurs. |
| ARMENIA | suffix | letters | Armenia | Quindío | oui | Graphie tirée du catalogue de collectionneurs. |
| ARMERO/GUAYABAL | suffix | letters | Armero | Tolima | oui | Graphie tirée du catalogue de collectionneurs. |
| BARANOA | suffix | letters | Baranoa | Atlántico | oui | Graphie tirée du catalogue de collectionneurs. |
| BARAYA | suffix | letters | Baraya | Huila | non | Aucun bureau de la circulation actuel chargé des immatriculations n'est attesté. Graphie tirée du catalogue de collectionneurs. |
| BARBOSA | suffix | letters | Barbosa | Antioquia | oui | Même texte dans plusieurs departamentos. Graphie tirée du catalogue de collectionneurs. |
| BARBOSA | suffix | letters | Barbosa | Santander | oui | Même texte dans plusieurs departamentos. Graphie tirée du catalogue de collectionneurs. |
| B/BERMEJA | suffix | letters | Barrancabermeja | Santander | oui | Graphie la plus souvent attestée dans le catalogue de collectionneurs ; forme attribuée aujourd'hui non attestée. |
| B/BMEJA | suffix | letters | Barrancabermeja | Santander | non | Autre graphie, attestée sur Global License Plates ; forme attribuée aujourd'hui non attestée. |
| BARRANQUILLA | suffix | letters | Barranquilla | Atlántico | oui | Graphie tirée du catalogue de collectionneurs. |
| BELEN | suffix | letters | Belén de los Andaquíes | Caquetá | oui | Graphie tirée du catalogue de collectionneurs. |
| BELLO | suffix | letters | Bello | Antioquia | oui | Graphie tirée du catalogue de collectionneurs. |
| BOGOTA D.C. | suffix | letters | Bogotá, D.C. | Colombie | oui | Graphie tirée du catalogue de collectionneurs. |
| BOGOTA D.E. | suffix | letters | Bogotá, D.C. | Colombie | non | Historique jusqu'en 1991. Graphie tirée du catalogue de collectionneurs. |
| STFE DE BOGOTA | suffix | letters | Bogotá, D.C. | Colombie | non | Historique 1991–2000. Graphie tirée du catalogue de collectionneurs. |
| BOSCONIA | suffix | letters | Bosconia | Cesar | oui | Graphie tirée du catalogue de collectionneurs. |
| BUCARAMANGA | suffix | letters | Bucaramanga | Santander | oui | Graphie tirée du catalogue de collectionneurs. |
| BUENAVENTURA | suffix | letters | Buenaventura | Valle del Cauca | oui | Graphie tirée du catalogue de collectionneurs. |
| BUESACO | suffix | letters | Buesaco | Nariño | oui | Graphie tirée du catalogue de collectionneurs. |
| BUGA | suffix | letters | Guadalajara de Buga | Valle del Cauca | oui | Graphie tirée du catalogue de collectionneurs. |
| CAICEDONIA | suffix | letters | Caicedonia | Valle del Cauca | oui | Graphie tirée du catalogue de collectionneurs. |
| CALARCA | suffix | letters | Calarcá | Quindío | oui | Graphie tirée du catalogue de collectionneurs. |
| CALDAS | suffix | letters | Caldas | Antioquia | oui | Graphie tirée du catalogue de collectionneurs. |
| CALI | suffix | letters | Santiago de Cali | Valle del Cauca | oui | Graphie tirée du catalogue de collectionneurs. |
| CAMPOALEGRE | suffix | letters | Campoalegre | Huila | non | Aucun bureau de la circulation actuel chargé des immatriculations n'est attesté. Graphie tirée du catalogue de collectionneurs. |
| CALOTO | suffix | letters | Caloto | Cauca | oui | Graphie tirée du catalogue de collectionneurs. |
| CANDELARIA | suffix | letters | Candelaria | Valle del Cauca | oui | Graphie tirée du catalogue de collectionneurs. |
| CAQUEZA | suffix | letters | Cáqueza | Cundinamarca | oui | Graphie tirée du catalogue de collectionneurs. |
| CARMEN BOL. | suffix | letters | El Carmen de Bolívar | Bolívar | oui | Graphie tirée du catalogue de collectionneurs. |
| CARTAGENA | suffix | letters | Cartagena de Indias | Bolívar | oui | Graphie tirée du catalogue de collectionneurs. |
| CARTAGO | suffix | letters | Cartago | Valle del Cauca | oui | Graphie tirée du catalogue de collectionneurs. |
| CAUCASIA | suffix | letters | Caucasia | Antioquia | oui | Graphie tirée du catalogue de collectionneurs. |
| CERETE | suffix | letters | Cereté | Córdoba | oui | Graphie tirée du catalogue de collectionneurs. |
| CHACHAGUI | suffix | letters | Chachagüí | Nariño | oui | Graphie tirée du catalogue de collectionneurs. |
| CHAPARRAL | suffix | letters | Chaparral | Tolima | oui | Graphie tirée du catalogue de collectionneurs. |
| CHARALA | suffix | letters | Charalá | Santander | oui | Graphie tirée du catalogue de collectionneurs. |
| CHIA | suffix | letters | Chía | Cundinamarca | oui | Graphie tirée du catalogue de collectionneurs. |
| CHINCHINA | suffix | letters | Chinchiná | Caldas | oui | Graphie tirée du catalogue de collectionneurs. |
| CHINU | suffix | letters | Chinú | Córdoba | oui | Graphie tirée du catalogue de collectionneurs. |
| CHIQUINQUIRA | suffix | letters | Chiquinquirá | Boyacá | oui | Graphie tirée du catalogue de collectionneurs. |
| CHOCONTA | suffix | letters | Chocontá | Cundinamarca | oui | Graphie tirée du catalogue de collectionneurs. |
| CIENAGA | suffix | letters | Ciénaga | Magdalena | oui | Graphie tirée du catalogue de collectionneurs. |
| CIRCASIA | suffix | letters | Circasia | Quindío | oui | Graphie tirée du catalogue de collectionneurs. |
| C. BOLIVAR | suffix | letters | Ciudad Bolívar | Antioquia | oui | Graphie la plus souvent attestée dans le catalogue de collectionneurs ; forme attribuée aujourd'hui non attestée. |
| CIUDAD BOLIVAR | suffix | letters | Ciudad Bolívar | Antioquia | non | Graphie plus rarement attestée dans le catalogue de collectionneurs ; forme attribuée aujourd'hui non attestée. |
| CLEMENCIA | suffix | letters | Clemencia | Bolívar | oui | Graphie tirée du catalogue de collectionneurs. |
| CODAZZI | suffix | letters | Agustín Codazzi | Cesar | oui | Graphie tirée du catalogue de collectionneurs. |
| COMBITA | suffix | letters | Cómbita | Boyacá | oui | Graphie tirée du catalogue de collectionneurs. |
| COPACABANA | suffix | letters | Copacabana | Antioquia | oui | Graphie tirée du catalogue de collectionneurs. |
| COROZAL | suffix | letters | Corozal | Sucre | oui | Graphie tirée du catalogue de collectionneurs. |
| COTA | suffix | letters | Cota | Cundinamarca | oui | Graphie tirée du catalogue de collectionneurs. |
| CUCUTA | suffix | letters | San José de Cúcuta | Norte de Santander | oui | Graphie tirée du catalogue de collectionneurs. |
| DOSQUEBRADAS | suffix | letters | Dosquebradas | Risaralda | oui | Graphie tirée du catalogue de collectionneurs. |
| DUITAMA | suffix | letters | Duitama | Boyacá | oui | Graphie tirée du catalogue de collectionneurs. |
| EL BANCO | suffix | letters | El Banco | Magdalena | oui | Graphie tirée du catalogue de collectionneurs. |
| EL BORDO | suffix | letters | Patía | Cauca | oui | Graphie tirée du catalogue de collectionneurs. |
| EL CERRITO | suffix | letters | El Cerrito | Valle del Cauca | oui | Graphie tirée du catalogue de collectionneurs. |
| EL ROSAL | suffix | letters | El Rosal | Cundinamarca | oui | Graphie tirée du catalogue de collectionneurs. |
| EL TAMBO | suffix | letters | El Tambo | Cauca | oui | Graphie tirée du catalogue de collectionneurs. |
| EL ZULIA | suffix | letters | El Zulia | Norte de Santander | oui | Graphie tirée du catalogue de collectionneurs. |
| ENVIGADO | suffix | letters | Envigado | Antioquia | oui | Graphie tirée du catalogue de collectionneurs. |
| ESPINAL | suffix | letters | Espinal | Tolima | oui | Graphie tirée du catalogue de collectionneurs. |
| FACATATIVA | suffix | letters | Facatativá | Cundinamarca | oui | Graphie tirée du catalogue de collectionneurs. |
| FLORENCIA | suffix | letters | Florencia | Caquetá | oui | Graphie tirée du catalogue de collectionneurs. |
| FLORIDA | suffix | letters | Florida | Valle del Cauca | oui | Graphie tirée du catalogue de collectionneurs. |
| FDA. BLANCA | suffix | letters | Floridablanca | Santander | non | Graphie plus rarement attestée dans le catalogue de collectionneurs ; forme attribuée aujourd'hui non attestée. |
| FLORIDABLANCA | suffix | letters | Floridablanca | Santander | oui | Graphie la plus souvent attestée dans le catalogue de collectionneurs ; forme attribuée aujourd'hui non attestée. |
| FRESNO | suffix | letters | Fresno | Tolima | oui | Graphie tirée du catalogue de collectionneurs. |
| FRONTINO | suffix | letters | Frontino | Antioquia | oui | Graphie tirée du catalogue de collectionneurs. |
| FUNDACION | suffix | letters | Fundación | Magdalena | oui | Graphie tirée du catalogue de collectionneurs. |
| FUNZA | suffix | letters | Funza | Cundinamarca | oui | Graphie tirée du catalogue de collectionneurs. |
| FUSAGASUGA | suffix | letters | Fusagasugá | Cundinamarca | oui | Graphie tirée du catalogue de collectionneurs. |
| GALAPA | suffix | letters | Galapa | Atlántico | oui | Graphie tirée du catalogue de collectionneurs. |
| GARZON | suffix | letters | Garzón | Huila | oui | Graphie tirée du catalogue de collectionneurs. |
| GIRARDOT | suffix | letters | Girardot | Cundinamarca | oui | Graphie tirée du catalogue de collectionneurs. |
| GIRARDOTA | suffix | letters | Girardota | Antioquia | oui | Graphie tirée du catalogue de collectionneurs. |
| GIRON | suffix | letters | Girón | Santander | oui | Graphie tirée du catalogue de collectionneurs. |
| GRANADA | suffix | letters | Granada | Meta | oui | Graphie tirée du catalogue de collectionneurs. |
| GUACARI | suffix | letters | Guacarí | Valle del Cauca | oui | Graphie tirée du catalogue de collectionneurs. |
| GUACHUCAL | suffix | letters | Guachucal | Nariño | oui | Graphie tirée du catalogue de collectionneurs. |
| GUADALUPE | suffix | letters | Guadalupe | Huila | oui | Graphie tirée du catalogue de collectionneurs. |
| GUAMAL | suffix | letters | Guamal | Meta | oui | Graphie tirée du catalogue de collectionneurs. |
| GUAMO | suffix | letters | Guamo | Tolima | oui | Graphie tirée du catalogue de collectionneurs. |
| GUARNE | suffix | letters | Guarne | Antioquia | oui | Graphie tirée du catalogue de collectionneurs. |
| GUATEQUE | suffix | letters | Guateque | Boyacá | oui | Graphie tirée du catalogue de collectionneurs. |
| HATONUEVO | suffix | letters | Hatonuevo | La Guajira | oui | Graphie tirée du catalogue de collectionneurs. |
| HONDA | suffix | letters | Honda | Tolima | oui | Graphie tirée du catalogue de collectionneurs. |
| IBAGUE | suffix | letters | Ibagué | Tolima | oui | Graphie tirée du catalogue de collectionneurs. |
| IMUES | suffix | letters | Imués | Nariño | oui | Graphie tirée du catalogue de collectionneurs. |
| IPIALES | suffix | letters | Ipiales | Nariño | oui | Graphie tirée du catalogue de collectionneurs. |
| ISTMINA | suffix | letters | Istmina | Chocó | oui | Graphie tirée du catalogue de collectionneurs. |
| ITAGUI | suffix | letters | Itagüí | Antioquia | oui | Graphie tirée du catalogue de collectionneurs. |
| JAMUNDI | suffix | letters | Jamundí | Valle del Cauca | oui | Graphie tirée du catalogue de collectionneurs. |
| LA CALERA | suffix | letters | La Calera | Cundinamarca | oui | Graphie tirée du catalogue de collectionneurs. |
| LA CEJA | suffix | letters | La Ceja | Antioquia | oui | Graphie tirée du catalogue de collectionneurs. |
| LA DORADA | suffix | letters | La Dorada | Caldas | oui | Graphie tirée du catalogue de collectionneurs. |
| LA ESTRELLA | suffix | letters | La Estrella | Antioquia | oui | Graphie tirée du catalogue de collectionneurs. |
| LA PAZ | suffix | letters | La Paz | Cesar | oui | Graphie tirée du catalogue de collectionneurs. |
| LA PLATA | suffix | letters | La Plata | Huila | oui | Graphie tirée du catalogue de collectionneurs. |
| LA TEBAIDA | suffix | letters | La Tebaida | Quindío | oui | Graphie tirée du catalogue de collectionneurs. |
| LA UNION | suffix | letters | La Unión | Antioquia | non | Aucun bureau de la circulation actuel chargé des immatriculations n'est attesté. Graphie tirée du catalogue de collectionneurs. |
| LA UNION V. | suffix | letters | La Unión | Valle del Cauca | oui | Graphie tirée du catalogue de collectionneurs. |
| LA VIRGINIA | suffix | letters | La Virginia | Risaralda | oui | Graphie tirée du catalogue de collectionneurs. |
| LETICIA | suffix | letters | Leticia | Amazonas | oui | Graphie tirée du catalogue de collectionneurs. |
| LIBANO | suffix | letters | Líbano | Tolima | oui | Graphie tirée du catalogue de collectionneurs. |
| LORICA | suffix | letters | Lorica | Córdoba | oui | Graphie tirée du catalogue de collectionneurs. |
| LOS PATIOS | suffix | letters | Los Patios | Norte de Santander | oui | Graphie tirée du catalogue de collectionneurs. |
| MAGANGUE | suffix | letters | Magangué | Bolívar | oui | Graphie tirée du catalogue de collectionneurs. |
| MALAGA | suffix | letters | Málaga | Santander | oui | Graphie tirée du catalogue de collectionneurs. |
| MANIZALES | suffix | letters | Manizales | Caldas | oui | Graphie tirée du catalogue de collectionneurs. |
| MANZANARES | suffix | letters | Manzanares | Caldas | oui | Graphie tirée du catalogue de collectionneurs. |
| MARINILLA | suffix | letters | Marinilla | Antioquia | oui | Graphie tirée du catalogue de collectionneurs. |
| MARIQUITA | suffix | letters | San Sebastián de Mariquita | Tolima | oui | Graphie tirée du catalogue de collectionneurs. |
| MEDELLIN | suffix | letters | Medellín | Antioquia | oui | Graphie tirée du catalogue de collectionneurs. |
| MELGAR | suffix | letters | Melgar | Tolima | oui | Graphie tirée du catalogue de collectionneurs. |
| MIRAFLORES | suffix | letters | Miraflores | Boyacá | oui | Graphie tirée du catalogue de collectionneurs. |
| MIRANDA | suffix | letters | Miranda | Cauca | oui | Graphie tirée du catalogue de collectionneurs. |
| MOCOA | suffix | letters | Mocoa | Putumayo | oui | Graphie tirée du catalogue de collectionneurs. |
| MOMPOS | suffix | letters | Santa Cruz de Mompox | Bolívar | oui | Graphie tirée du catalogue de collectionneurs. |
| MONIQUIRA | suffix | letters | Moniquirá | Boyacá | oui | Graphie tirée du catalogue de collectionneurs. |
| MONTERIA | suffix | letters | Montería | Córdoba | oui | Graphie tirée du catalogue de collectionneurs. |
| MOSQUERA | suffix | letters | Mosquera | Cundinamarca | oui | Graphie tirée du catalogue de collectionneurs. |
| NARINO N. | suffix | letters | Nariño | Nariño | oui | Graphie tirée du catalogue de collectionneurs. |
| NEIVA | suffix | letters | Neiva | Huila | oui | Graphie tirée du catalogue de collectionneurs. |
| NOBSA | suffix | letters | Nobsa | Boyacá | oui | Graphie tirée du catalogue de collectionneurs. |
| OCAÑA | suffix | letters | Ocaña | Norte de Santander | oui | Graphie tirée du catalogue de collectionneurs. |
| ORITO | suffix | letters | Orito | Putumayo | oui | Graphie tirée du catalogue de collectionneurs. |
| PACHO | suffix | letters | Pacho | Cundinamarca | oui | Graphie tirée du catalogue de collectionneurs. |
| PAIPA | suffix | letters | Paipa | Boyacá | oui | Graphie tirée du catalogue de collectionneurs. |
| PALERMO | suffix | letters | Palermo | Huila | oui | Graphie tirée du catalogue de collectionneurs. |
| PALMIRA | suffix | letters | Palmira | Valle del Cauca | oui | Graphie tirée du catalogue de collectionneurs. |
| PAMPLONA | suffix | letters | Pamplona | Norte de Santander | oui | Graphie tirée du catalogue de collectionneurs. |
| PASTO | suffix | letters | Pasto | Nariño | oui | Graphie tirée du catalogue de collectionneurs. |
| PAUJIL | suffix | letters | El Paujíl | Caquetá | oui | Graphie tirée du catalogue de collectionneurs. |
| PEREIRA | suffix | letters | Pereira | Risaralda | oui | Graphie tirée du catalogue de collectionneurs. |
| PIEDECUESTA | suffix | letters | Piedecuesta | Santander | oui | Graphie tirée du catalogue de collectionneurs. |
| PIENDAMO | suffix | letters | Piendamó-Tunía | Cauca | oui | Graphie tirée du catalogue de collectionneurs. |
| PITALITO | suffix | letters | Pitalito | Huila | oui | Graphie tirée du catalogue de collectionneurs. |
| PLANETA RICA | suffix | letters | Planeta Rica | Córdoba | oui | Graphie tirée du catalogue de collectionneurs. |
| PLATO | suffix | letters | Plato | Magdalena | oui | Graphie tirée du catalogue de collectionneurs. |
| POPAYAN | suffix | letters | Popayán | Cauca | oui | Graphie tirée du catalogue de collectionneurs. |
| PRADERA | suffix | letters | Pradera | Valle del Cauca | oui | Graphie tirée du catalogue de collectionneurs. |
| PTO. ASIS | suffix | letters | Puerto Asís | Putumayo | oui | Graphie la plus souvent attestée dans le catalogue de collectionneurs ; forme attribuée aujourd'hui non attestée. |
| PUERTO ASIS | suffix | letters | Puerto Asís | Putumayo | non | Graphie plus rarement attestée dans le catalogue de collectionneurs ; forme attribuée aujourd'hui non attestée. |
| PUERTO BERRIO | suffix | letters | Puerto Berrío | Antioquia | oui | Graphie tirée du catalogue de collectionneurs. |
| PTO. BOYACA | suffix | letters | Puerto Boyacá | Boyacá | oui | Graphie tirée du catalogue de collectionneurs. |
| PTO. CARREÑO | suffix | letters | Puerto Carreño | Vichada | oui | Graphie tirée du catalogue de collectionneurs. |
| PTO. COLOMBIA | suffix | letters | Puerto Colombia | Atlántico | oui | Graphie tirée du catalogue de collectionneurs. |
| PTO TEJADA | suffix | letters | Puerto Tejada | Cauca | oui | Graphie tirée du catalogue de collectionneurs. |
| PUPIALES | suffix | letters | Pupiales | Nariño | oui | Graphie tirée du catalogue de collectionneurs. |
| PURIFICACION | suffix | letters | Purificación | Tolima | oui | Graphie tirée du catalogue de collectionneurs. |
| QUIBDO | suffix | letters | Quibdó | Chocó | oui | Graphie tirée du catalogue de collectionneurs. |
| QUIMBAYA | suffix | letters | Quimbaya | Quindío | oui | Graphie tirée du catalogue de collectionneurs. |
| RAMIRIQUI | suffix | letters | Ramiriquí | Boyacá | oui | Graphie tirée du catalogue de collectionneurs. |
| RESTREPO | suffix | letters | Restrepo | Meta | oui | Graphie tirée du catalogue de collectionneurs. |
| RICAURTE | suffix | letters | Ricaurte | Cundinamarca | oui | Graphie tirée du catalogue de collectionneurs. |
| RIOHACHA | suffix | letters | Riohacha | La Guajira | oui | Graphie tirée du catalogue de collectionneurs. |
| RIONEGRO | suffix | letters | Rionegro | Antioquia | oui | Graphie tirée du catalogue de collectionneurs. |
| RIOSUCIO | suffix | letters | Riosucio | Caldas | oui | Graphie tirée du catalogue de collectionneurs. |
| RIVERA | suffix | letters | Rivera | Huila | oui | Graphie tirée du catalogue de collectionneurs. |
| ROLDANILLO | suffix | letters | Roldanillo | Valle del Cauca | oui | Graphie tirée du catalogue de collectionneurs. |
| SABANAGRANDE | suffix | letters | Sabanagrande | Atlántico | oui | Graphie tirée du catalogue de collectionneurs. |
| SABANETA | suffix | letters | Sabaneta | Antioquia | oui | Graphie tirée du catalogue de collectionneurs. |
| SABOYA | suffix | letters | Saboyá | Boyacá | oui | Graphie tirée du catalogue de collectionneurs. |
| SAHAGUN | suffix | letters | Sahagún | Córdoba | oui | Graphie tirée du catalogue de collectionneurs. |
| SALAMINA | suffix | letters | Salamina | Caldas | oui | Graphie tirée du catalogue de collectionneurs. |
| SAMANIEGO | suffix | letters | Samaniego | Nariño | oui | Graphie tirée du catalogue de collectionneurs. |
| SAMPUES | suffix | letters | Sampués | Sucre | oui | Graphie tirée du catalogue de collectionneurs. |
| EL SANTUARIO | suffix | letters | El Santuario | Antioquia | oui | Graphie tirée du catalogue de collectionneurs. |
| S. ANDRES ISLA | suffix | letters | San Andrés | Archipiélago de San Andrés, Providencia y Santa Catalina | oui | Graphie tirée du catalogue de collectionneurs. |
| SAN GIL | suffix | letters | San Gil | Santander | oui | Graphie tirée du catalogue de collectionneurs. |
| SAN JUAN NEP | suffix | letters | San Juan Nepomuceno | Bolívar | oui | Graphie tirée du catalogue de collectionneurs. |
| S. V. CHUCURI | suffix | letters | San Vicente de Chucurí | Santander | oui | Graphie tirée du catalogue de collectionneurs. |
| SANDONA | suffix | letters | Sandoná | Nariño | oui | Graphie tirée du catalogue de collectionneurs. |
| SANTA MARTA | suffix | letters | Santa Marta | Magdalena | oui | Graphie tirée du catalogue de collectionneurs. |
| S. ROSA CABAL | suffix | letters | Santa Rosa de Cabal | Risaralda | oui | Graphie la plus souvent attestée dans le catalogue de collectionneurs ; forme attribuée aujourd'hui non attestée. |
| STA. R. CABAL | suffix | letters | Santa Rosa de Cabal | Risaralda | non | Graphie plus rarement attestée dans le catalogue de collectionneurs ; forme attribuée aujourd'hui non attestée. |
| STA. ROSA CABAL | suffix | letters | Santa Rosa de Cabal | Risaralda | non | Graphie plus rarement attestée dans le catalogue de collectionneurs ; forme attribuée aujourd'hui non attestée. |
| STA R. DE CABAL | suffix | letters | Santa Rosa de Cabal | Risaralda | non | Graphie plus rarement attestée dans le catalogue de collectionneurs ; forme attribuée aujourd'hui non attestée. |
| STA. ROSA OSOS | suffix | letters | Santa Rosa de Osos | Antioquia | oui | Graphie tirée du catalogue de collectionneurs. |
| STA ROSA VTBO | suffix | letters | Santa Rosa de Viterbo | Boyacá | oui | Graphie tirée du catalogue de collectionneurs. |
| STAFE DE ANT. | suffix | letters | Santa Fé de Antioquia | Antioquia | oui | Graphie la plus souvent attestée dans le catalogue de collectionneurs ; forme attribuée aujourd'hui non attestée. |
| STAFE ANT. | suffix | letters | Santa Fé de Antioquia | Antioquia | non | Graphie plus rarement attestée dans le catalogue de collectionneurs ; forme attribuée aujourd'hui non attestée. |
| S. QUILICHAO | suffix | letters | Santander de Quilichao | Cauca | oui | Graphie tirée du catalogue de collectionneurs. |
| SEVILLA | suffix | letters | Sevilla | Valle del Cauca | oui | Graphie tirée du catalogue de collectionneurs. |
| SINCELEJO | suffix | letters | Sincelejo | Sucre | oui | Graphie tirée du catalogue de collectionneurs. |
| SOACHA | suffix | letters | Soacha | Cundinamarca | oui | Graphie tirée du catalogue de collectionneurs. |
| SOATA | suffix | letters | Soatá | Boyacá | oui | Graphie tirée du catalogue de collectionneurs. |
| SOCORRO | suffix | letters | Socorro | Santander | oui | Graphie la plus souvent attestée dans le catalogue de collectionneurs ; forme attribuée aujourd'hui non attestée. |
| EL SOCORRO | suffix | letters | Socorro | Santander | non | Graphie plus rarement attestée dans le catalogue de collectionneurs ; forme attribuée aujourd'hui non attestée. |
| SOGAMOSO | suffix | letters | Sogamoso | Boyacá | oui | Graphie tirée du catalogue de collectionneurs. |
| SOLEDAD | suffix | letters | Soledad | Atlántico | oui | Graphie tirée du catalogue de collectionneurs. |
| SONSON | suffix | letters | Sonsón | Antioquia | oui | Graphie tirée du catalogue de collectionneurs. |
| TIMANA | suffix | letters | Timaná | Huila | oui | Graphie tirée du catalogue de collectionneurs. |
| TIMBIO | suffix | letters | Timbío | Cauca | oui | Graphie tirée du catalogue de collectionneurs. |
| TULUA | suffix | letters | Tuluá | Valle del Cauca | oui | Graphie tirée du catalogue de collectionneurs. |
| TUMACO | suffix | letters | San Andrés de Tumaco | Nariño | oui | Graphie tirée du catalogue de collectionneurs. |
| TUNJA | suffix | letters | Tunja | Boyacá | oui | Graphie tirée du catalogue de collectionneurs. |
| TUQUERRES | suffix | letters | Túquerres | Nariño | oui | Graphie tirée du catalogue de collectionneurs. |
| TURBACO | suffix | letters | Turbaco | Bolívar | oui | Graphie tirée du catalogue de collectionneurs. |
| TURBO | suffix | letters | Turbo | Antioquia | oui | Graphie tirée du catalogue de collectionneurs. |
| UBATE | suffix | letters | Villa de San Diego de Ubaté | Cundinamarca | oui | Graphie tirée du catalogue de collectionneurs. |
| URRAO | suffix | letters | Urrao | Antioquia | oui | Graphie tirée du catalogue de collectionneurs. |
| VALLEDUPAR | suffix | letters | Valledupar | Cesar | oui | Graphie tirée du catalogue de collectionneurs. |
| VELEZ | suffix | letters | Vélez | Santander | oui | Graphie tirée du catalogue de collectionneurs. |
| VILLADELEYVA | suffix | letters | Villa de Leyva | Boyacá | oui | Graphie la plus souvent attestée dans le catalogue de collectionneurs ; forme attribuée aujourd'hui non attestée. |
| V. DE LEYVA | suffix | letters | Villa de Leyva | Boyacá | non | Graphie plus rarement attestée dans le catalogue de collectionneurs ; forme attribuée aujourd'hui non attestée. |
| V. DEL ROSARIO | suffix | letters | Villa del Rosario | Norte de Santander | oui | Graphie tirée du catalogue de collectionneurs. |
| VILLAMARIA | suffix | letters | Villamaría | Caldas | oui | Graphie tirée du catalogue de collectionneurs. |
| V/VICENCIO | suffix | letters | Villavicencio | Meta | non | Graphie plus rarement attestée dans le catalogue de collectionneurs ; forme attribuée aujourd'hui non attestée. |
| VILLAVICENCIO | suffix | letters | Villavicencio | Meta | oui | Graphie la plus souvent attestée dans le catalogue de collectionneurs ; forme attribuée aujourd'hui non attestée. |
| VILLETA | suffix | letters | Villeta | Cundinamarca | oui | Graphie tirée du catalogue de collectionneurs. |
| YARUMAL | suffix | letters | Yarumal | Antioquia | oui | Graphie tirée du catalogue de collectionneurs. |
| YOPAL | suffix | letters | Yopal | Casanare | oui | Graphie tirée du catalogue de collectionneurs. |
| YUMBO | suffix | letters | Yumbo | Valle del Cauca | oui | Graphie tirée du catalogue de collectionneurs. |
| ZARZAL | suffix | letters | Zarzal | Valle del Cauca | oui | Graphie tirée du catalogue de collectionneurs. |
| ZIPAQUIRA | suffix | letters | Zipaquirá | Cundinamarca | oui | Graphie tirée du catalogue de collectionneurs. |
