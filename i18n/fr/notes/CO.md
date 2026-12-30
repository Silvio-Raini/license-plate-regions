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
