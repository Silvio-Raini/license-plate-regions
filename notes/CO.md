# Colombia (CO)

**Current:** Car plates carry three letters and three digits. The geographic indicator is the name of the municipio where the vehicle file is kept, embossed at the bottom (Ficha técnica MT-001). The Dirección General de Transporte abbreviates long names. Motorcycle plates instead carry COLOMBIA and no place name. Today the letter series is not reliably geographic.

The place legend still applies (as of December 2026). The bill “Una placa, un país” (137/2022C) to remove the municipio name was archived. In October 2026 the Ministry of Transport refers to the Ficha técnica MT-001.

**Dataset:** 230 records for 217 municipios (including Bogotá and San Andrés), of which 213 are active and 17 inactive. 229 records come from the collectors' catalogue, one from Global License Plates.

- **Origin:** Except for B/BMEJA, the plate text (`code`) comes from the PLACA column of the public collectors' catalogue of the Flickr group “placas”. Rows with plate text and at least one photo URL are included. The text is taken over unchanged; only leading and trailing spaces were removed. The catalogue entries are mostly dated 2008–2009, the most recent 2014.
- **Verification:** The photos were not inspected. That the column reproduces the printed plate text is shown by abbreviations that differ from the place name (such as C. BOLIVAR, LA UNION V.) and by separate rows for several spellings of the same place. 42 of the 43 inscriptions on Global License Plates match exactly. The differing form B/BMEJA (catalogue: B/BERMEJA) is included as an additional variant for Barrancabermeja.
- **Status of the list:** incomplete and unofficial. No complete, official list of the printed municipio legends and abbreviations was found.
- **`position: suffix`:** The legend is a separate line below the combination of three letters and three digits and is not part of the combination itself. `code_type` is `letters`, even when the text contains dots or slashes.
- **Names:** `region_name` is the city and `parent_region` the departamento from the catalogue, each in the official spelling of the DANE municipality list DIVIPOLA. Bogotá is a separate capital district (listed under Cundinamarca in the catalogue) and therefore has `parent_region` “Kolumbien”.
- **Cleanup:** The two rows EL BORDO and PATIA (EL BORDO) with the same text EL BORDO are merged into one record for Patía. Rivera is listed under Tolima in the catalogue; according to DANE, a municipio of that name exists only in Huila, so it is assigned there. BARBOSA occurs in Antioquia and Santander and therefore appears twice in the list. ARMERO/GUAYABAL is included because Carros y Clásicos confirms that both names appear together on the plate.

**Rule for `is_active`:**
- The basis is the RUNT dataset of traffic offices (`tipo_actor = 'OT'`, retrieved in full with 7019 monthly reports, as of 14.10.2026). The RUNT data are used only for cross-checking and provide no plate text.
- A municipio counts as active if at least one traffic office there certified in one of the months January to July 2026 (`certifico = 'SI'`). July 2026 is the last complete month; the incomplete months August and December 2026 do not count.
- The 7 municipios without a match were checked individually. There were no name discrepancies in the matching. The deciding source was the RUNT vehicle fleet dataset (as of 22.12.2026): if it shows new registrations for 2026, the legend is active.
- Additionally active as a result (3): MARIQUITA (Tolima, 4312 registrations), TULUA (Valle del Cauca, 4740), TUNJA (Boyacá, 6337).
- Still inactive because no current traffic office for registrations is documented (4):
  - AQUITANIA (Boyacá): no registrations in the vehicle fleet, no ITBOY traffic institute location.
  - BARAYA (Huila): no registrations in the vehicle fleet; a private directory mentions the closure of the branch office in 2003.
  - CAMPOALEGRE (Huila): The ITTC institute is listed but did not certify from January to July 2026; the vehicle fleet contains no registrations.
  - LA UNION (Antioquia): last registrations in the vehicle fleet in 2004.
- The basic rule still applies to the remaining municipios. ARANZAZU (Caldas) is the only one of them without new registrations in 2026 (last in 2024) and remains active.
- Where there are several spellings for the same municipio, only the one with the most photo URLs in the catalogue is active (9 municipios). The remaining 11 are inactive: 10 forms documented less often in the catalogue and B/BMEJA, which appears only on Global License Plates. The catalogue date is unsuitable for this because it stands next to the uploader and does not document a year of issue. Which form is issued today is undocumented in all these cases:
  - Barrancabermeja: active B/BERMEJA; inactive B/BMEJA
  - Ciudad Bolívar: active C. BOLIVAR; inactive CIUDAD BOLIVAR
  - Floridablanca: active FLORIDABLANCA; inactive FDA. BLANCA
  - Puerto Asís: active PTO. ASIS; inactive PUERTO ASIS
  - Santa Rosa de Cabal: active S. ROSA CABAL; inactive STA. R. CABAL, STA. ROSA CABAL, STA R. DE CABAL
  - Santa Fé de Antioquia: active STAFE DE ANT.; inactive STAFE ANT.
  - Socorro: active SOCORRO; inactive EL SOCORRO
  - Villa de Leyva: active VILLADELEYVA; inactive V. DE LEYVA
  - Villavicencio: active VILLAVICENCIO; inactive V/VICENCIO
- Bogotá: BOGOTA D.C. is active; BOGOTA D.E. and STFE DE BOGOTA are historical according to the documented periods. Both also appear in the catalogue.

**Omitted catalogue rows (17 of 247):**
- Plate text without a photo URL (1): EL GUAMO (Guamo, Tolima).
- Without plate text and without a photo URL (16): AMBORCO-PALERMO (HUILA), BOLIVAR (CAUCA), CAREPA (ANTIOQUIA), CONVENCION (NORTE DE SANTANDER), EL ALISAL (ARAUCA), LA MACARENA (META), LERIDA (TOLIMA), MAICAO (GUAJIRA), MALAMBO (ATLANTICO), PUERTO INIRIDA (GUAINIA), ROVIRA (TOLIMA), SAN JOSE DEL GUAVIARE (GUAVIARE), SAN VICENTE DEL CAGUAN (CAQUETA), SANTA ROSA DEL SUR (BOLIVAR), SARAVENA (ARAUCA), TARQUI (HUILA).
- No row was omitted because of unclear or ambiguous plate text.

**Historical, cannot be recorded as a complete list:**
- Before 1972, departamentos and municipios issued their own plates. 1967–1972: one letter for departamento capitals, two for municipal traffic offices. No complete list of letters.
- 1972–1988, black plates: two stacked letters denoted the city. Only AA Bogotá, KA Medellín and H for the Eje Cafetero or old Caldas are documented by several sources. For public service, Carros y Clásicos names S Bogotá, T Antioquia, V Valle, W Viejo Caldas, X Santander. This is not a complete mapping.
- From 1988, initially city-related starting series (including BAA Bogotá, MLA Medellín, CAA Cali). Later abandoned.
- Bogotá legends: BOGOTA D.E. until 1991, STFE DE BOGOTA 1991–2000, BOGOTA D.C. since 2000.

**Gaps:**
- A legend is missing for 79 of the 292 municipios that are active according to RUNT (certifying traffic office or new registrations in 2026). Newer spellings since about 2010 are hardly covered.
- Whether a spelling marked as active is still issued in exactly that form today is not officially confirmed.
- The collectors' list at authorandbookinfo.com is incomplete, contains blanks and alternative mappings, and was not used.
- An El Tiempo article (2025) names further single letters, but marks them as never uniform or fully official, and was produced with AI assistance. Not used.
- Cartagena plates can carry CARTAGENA above the series and COLOMBIA below; this is a design variant, not a second code list.
