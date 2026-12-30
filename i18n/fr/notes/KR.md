# Corée du Sud (KR)

**Actuellement :** les véhicules privés n'ont plus d'indication régionale depuis 2004. Seules les plaques jaunes des véhicules commerciaux (hors voitures de location) portent encore l'une des 17 abréviations de province et de ville (`is_active: true`). D'anciennes plaques privées avec région circulent encore.

**Motos:** Plaques avec province et district (p. ex. 서울 강남 ; l'unité 시/군/구 est omise). Depuis le 20.03.2026, plaques nationales sans région ; l'ancien format n'existe plus qu'à titre exceptionnel. C'est pourquoi tous sont `is_active: false`. 세종 n'a pas de complément de district et ne figure dans le JSON que comme abréviation de province. La liste des 229 districts a été vérifiée par rapport à Namuwiki et à Wikipédia en coréen.

**Cas particuliers:**
- Gwangju et le Jeolla du Sud forment depuis le 01.07.2026 Jeonnam-Gwangju. L'avis officiel sur les plaques conserve 광주 et 전남 ; aucune nouvelle abréviation n'est fixée.
- Pour les camions commerciaux, une plaque nationale sans région est à l'étude, mais pas encore décidée.
- Les engins de chantier utilisaient les mêmes abréviations de province jusqu'au 25.11.2022.

**Lacunes:**
- Noms de district historiques : les changements de nom de 1984–1994 (sauf ceux dus à l'accession au statut de ville en 1986–1989) ne sont pas entièrement enregistrés, p. ex. 춘성, 원성, 천원, 의창.
- Pour les plaques de moto historiques, la graphie est déduite de la règle actuelle. Certaines anciennes plaques portaient en outre 시/군/구.
- Les plaques antérieures à 1973 ne sont pas analysées.
- L'armée (y compris les forces armées américaines) et les diplomates sont omis.
