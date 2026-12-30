# Colombie (CO)

**Actuellement:** Les plaques des voitures portent trois lettres et trois chiffres. L'indication géographique est le nom du municipio où est tenu le dossier du véhicule, embossé en bas (Ficha técnica MT-001). La Dirección General de Transporte abrège les noms longs. Les plaques de moto portent à la place COLOMBIA et aucun nom de lieu. Aujourd'hui, la série de lettres n'est pas géographique de façon fiable.

La légende de lieu reste en vigueur (état décembre 2026). Le projet de loi « Una placa, un país » (137/2022C) visant à supprimer le nom du municipio a été archivé. En octobre 2026, le ministère des Transports renvoie à la Ficha técnica MT-001.

**Jeu de données:** 230 entrées pour 217 municipios (y compris Bogotá et San Andrés), dont 213 actives et 17 inactives. 229 entrées proviennent du catalogue de collectionneurs, une de Global License Plates.

- **Origine:** Sauf pour B/BMEJA, le texte de la plaque (`code`) provient de la colonne PLACA du catalogue public de collectionneurs du groupe Flickr « placas ». Sont reprises les lignes comportant un texte de plaque et au moins une URL de photo. Le texte est repris sans modification ; seuls les espaces en début et en fin ont été supprimés. Les entrées du catalogue datent majoritairement de 2008–2009, la plus récente de 2014.
- **Vérification:** Les photos n'ont pas été examinées. Le fait que la colonne reproduit le texte imprimé sur la plaque ressort des abréviations qui diffèrent du nom de lieu (par exemple C. BOLIVAR, LA UNION V.) et des lignes distinctes pour plusieurs graphies du même lieu. 42 des 43 inscriptions de Global License Plates concordent exactement. La forme divergente B/BMEJA (catalogue : B/BERMEJA) est reprise comme variante supplémentaire pour Barrancabermeja.
- **Statut de la liste:** incomplète et non officielle. Aucune liste complète et officielle des légendes de municipio et des abréviations imprimées n'a été trouvée.
- **`position: suffix`:** La légende forme une ligne distincte sous la combinaison de trois lettres et trois chiffres et ne fait pas partie de la combinaison elle-même. `code_type` vaut `letters`, même lorsque le texte contient des points ou des barres obliques.
- **Noms:** `region_name` est la ville et `parent_region` le departamento du catalogue, chacun dans la graphie officielle de la liste des communes DANE DIVIPOLA. Bogotá est un district de la capitale distinct (classé sous Cundinamarca dans le catalogue) et a donc pour `parent_region` « Kolumbien ».
- **Nettoyage:** Les deux lignes EL BORDO et PATIA (EL BORDO) portant le même texte EL BORDO sont fusionnées en une entrée pour Patía. Rivera figure sous Tolima dans le catalogue ; selon le DANE, un municipio de ce nom n'existe que dans le Huila, il y est donc classé. BARBOSA existe en Antioquia et à Santander et figure donc deux fois dans la liste. ARMERO/GUAYABAL est repris car Carros y Clásicos confirme que les deux noms figurent ensemble sur la plaque.

**Règle pour `is_active`:**
- La base est le jeu de données RUNT des bureaux de la circulation (`tipo_actor = 'OT'`, récupéré intégralement avec 7019 déclarations mensuelles, état au 14.10.2026). Les données RUNT servent uniquement au recoupement et ne fournissent aucun texte de plaque.
- Un municipio est considéré comme actif si au moins un bureau de la circulation y a certifié au cours d'un des mois de janvier à juillet 2026 (`certifico = 'SI'`). Juillet 2026 est le dernier mois complet ; les mois incomplets d'août et de décembre 2026 ne comptent pas.
- Les 7 municipios sans correspondance ont été vérifiés individuellement. Il n'y avait aucune divergence de nom lors du recoupement. Le jeu de données RUNT du parc automobile a été déterminant (état au 22.12.2026) : s'il indique de nouvelles immatriculations pour 2026, la légende est active.
- Actifs en plus de ce fait (3): MARIQUITA (Tolima, 4312 immatriculations), TULUA (Valle del Cauca, 4740), TUNJA (Boyacá, 6337).
- Toujours inactifs, faute de bureau de la circulation actuel attesté pour les immatriculations (4):
  - AQUITANIA (Boyacá): aucune immatriculation dans le parc automobile, aucun site de l'institut de la circulation ITBOY.
  - BARAYA (Huila): aucune immatriculation dans le parc automobile ; un annuaire privé mentionne la fermeture de l'antenne en 2003.
  - CAMPOALEGRE (Huila): L'institut ITTC est répertorié mais n'a pas certifié de janvier à juillet 2026 ; le parc automobile ne contient aucune immatriculation.
  - LA UNION (Antioquia): dernières immatriculations dans le parc automobile en 2004.
- La règle de base continue de s'appliquer aux autres municipios. ARANZAZU (Caldas) est le seul d'entre eux sans nouvelles immatriculations en 2026 (dernières en 2024) et reste actif.
- En cas de plusieurs graphies pour le même municipio, seule celle qui compte le plus d'URL de photos dans le catalogue est active (9 municipios). Les 11 autres sont inactives : 10 formes plus rarement attestées dans le catalogue et B/BMEJA, qui ne figure que sur Global License Plates. La date du catalogue ne convient pas pour cela, car elle figure à côté de l'auteur du téléversement et n'atteste aucune année d'émission. La forme émise aujourd'hui n'est attestée dans aucun de ces cas :
  - Barrancabermeja: actif B/BERMEJA; inactif B/BMEJA
  - Ciudad Bolívar: actif C. BOLIVAR; inactif CIUDAD BOLIVAR
  - Floridablanca: actif FLORIDABLANCA; inactif FDA. BLANCA
  - Puerto Asís: actif PTO. ASIS; inactif PUERTO ASIS
  - Santa Rosa de Cabal: actif S. ROSA CABAL; inactif STA. R. CABAL, STA. ROSA CABAL, STA R. DE CABAL
  - Santa Fé de Antioquia: actif STAFE DE ANT.; inactif STAFE ANT.
  - Socorro: actif SOCORRO; inactif EL SOCORRO
  - Villa de Leyva: actif VILLADELEYVA; inactif V. DE LEYVA
  - Villavicencio: actif VILLAVICENCIO; inactif V/VICENCIO
- Bogotá: BOGOTA D.C. est actif ; BOGOTA D.E. et STFE DE BOGOTA sont historiques d'après les périodes attestées. Les deux figurent aussi dans le catalogue.

**Lignes du catalogue écartées (17 sur 247):**
- Texte de plaque sans URL de photo (1): EL GUAMO (Guamo, Tolima).
- Sans texte de plaque et sans URL de photo (16): AMBORCO-PALERMO (HUILA), BOLIVAR (CAUCA), CAREPA (ANTIOQUIA), CONVENCION (NORTE DE SANTANDER), EL ALISAL (ARAUCA), LA MACARENA (META), LERIDA (TOLIMA), MAICAO (GUAJIRA), MALAMBO (ATLANTICO), PUERTO INIRIDA (GUAINIA), ROVIRA (TOLIMA), SAN JOSE DEL GUAVIARE (GUAVIARE), SAN VICENTE DEL CAGUAN (CAQUETA), SANTA ROSA DEL SUR (BOLIVAR), SARAVENA (ARAUCA), TARQUI (HUILA).
- Aucune ligne n'a été écartée pour un texte de plaque peu clair ou ambigu.

**Historique, impossible à recenser sous forme de liste complète:**
- Avant 1972, les departamentos et les municipios émettaient leurs propres plaques. 1967–1972 : une lettre pour les capitales de departamento, deux pour les bureaux municipaux de la circulation. Pas de liste complète des lettres.
- 1972–1988, plaques noires : deux lettres superposées désignaient la ville. Seuls AA Bogotá, KA Medellín et H pour l'Eje Cafetero ou l'ancien Caldas sont attestés plusieurs fois. Pour le service public, Carros y Clásicos cite S Bogotá, T Antioquia, V Valle, W Viejo Caldas, X Santander. Ce n'est pas une correspondance complète.
- À partir de 1988, d'abord des séries initiales liées aux villes (entre autres BAA Bogotá, MLA Medellín, CAA Cali). Abandonnées plus tard.
- Légendes de Bogotá: BOGOTA D.E. jusqu'en 1991, STFE DE BOGOTA 1991–2000, BOGOTA D.C. depuis 2000.

**Lacunes:**
- Une légende manque pour 79 des 292 municipios actifs selon le RUNT (bureau de la circulation certifiant ou nouvelles immatriculations en 2026). Les graphies plus récentes depuis environ 2010 sont à peine recensées.
- Il n'est pas officiellement confirmé qu'une graphie marquée comme active soit encore émise aujourd'hui sous cette forme exacte.
- La liste de collectionneurs sur authorandbookinfo.com est incomplète, contient des blancs et des correspondances alternatives, et n'a pas été reprise.
- Un article d'El Tiempo (2025) cite d'autres lettres isolées, mais les signale comme jamais uniformes ni entièrement officielles, et a été rédigé avec l'aide de l'IA. Non repris.
- Les plaques de Cartagena peuvent porter CARTAGENA au-dessus de la série et COLOMBIA en bas ; il s'agit d'une variante de présentation, pas d'une seconde liste de codes.
