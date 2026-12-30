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
