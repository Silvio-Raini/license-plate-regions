# Kolumbien (CO)

- Kontinent: Südamerika
- Einträge: 230 (213 aktiv, 17 nicht aktiv)
- Daten: [`CO.json`](../../data/countries/CO.json)
- Hinweise: [`CO.md`](../../notes/CO.md)
- Quellen: [`CO.md`](../../sources/CO.md)

## Weitere Informationen

# Kolumbien (CO)

**Aktuell:** Pkw-Schilder tragen drei Buchstaben und drei Ziffern. Der geografische Hinweis ist der unten eingeprägte Name des Municipios, in dem die Fahrzeugakte geführt wird (Ficha técnica MT-001). Lange Namen kürzt die Dirección General de Transporte ab. Motorradschilder tragen stattdessen COLOMBIA und keinen Ortsnamen. Die Buchstabenserie ist heute nicht zuverlässig geografisch.

Die Ortslegende gilt weiterhin (Stand Dezember 2026). Der Gesetzentwurf „Una placa, un país“ (137/2022C) zur Streichung des Municipio-Namens wurde archiviert. Das Verkehrsministerium verweist im Oktober 2026 auf die Ficha técnica MT-001.

**Datensatz:** 230 Einträge für 217 Municipios (einschließlich Bogotá und San Andrés), davon 213 aktiv und 17 inaktiv. 229 Einträge stammen aus dem Sammlerkatalog, einer von Global License Plates.

- **Herkunft:** Der Schildtext (`code`) stammt bis auf B/BMEJA aus der Spalte PLACA des öffentlichen Sammlerkatalogs der Flickr-Gruppe „placas“. Aufgenommen sind Zeilen mit Schildtext und mindestens einer Foto-URL. Der Text ist unverändert übernommen, nur Leerzeichen am Rand wurden entfernt. Die Katalogeinträge sind überwiegend 2008–2009 datiert, der jüngste 2014.
- **Prüfung:** Die Fotos wurden nicht gesichtet. Dass die Spalte den gedruckten Schildtext wiedergibt, zeigen die vom Ortsnamen abweichenden Abkürzungen (etwa C. BOLIVAR, LA UNION V.) und die getrennten Zeilen für mehrere Schreibweisen desselben Orts. 42 der 43 Aufschriften bei Global License Plates stimmen exakt überein. Die abweichende Form B/BMEJA (Katalog: B/BERMEJA) ist als zusätzliche Variante für Barrancabermeja aufgenommen.
- **Status der Liste:** unvollständig und nicht amtlich. Eine vollständige, amtliche Liste der aufgedruckten Municipio-Legenden und Abkürzungen wurde nicht gefunden.
- **`position: suffix`:** Die Legende steht als eigene Zeile unter der Kombination aus drei Buchstaben und drei Ziffern und gehört nicht zur Kombination selbst. `code_type` ist `letters`, auch wenn der Text Punkte oder Schrägstriche enthält.
- **Namen:** `region_name` ist die Stadt und `parent_region` das Departamento aus dem Katalog, jeweils in der amtlichen Schreibweise der DANE-Gemeindeliste DIVIPOLA. Bogotá ist ein eigener Hauptstadtbezirk (im Katalog unter Cundinamarca) und hat deshalb `parent_region` „Kolumbien“.
- **Bereinigung:** Die beiden Zeilen EL BORDO und PATIA (EL BORDO) mit demselben Text EL BORDO sind zu einem Eintrag für Patía zusammengefasst. Rivera steht im Katalog unter Tolima; laut DANE gibt es ein Municipio dieses Namens nur in Huila, daher ist es dort eingeordnet. BARBOSA kommt in Antioquia und Santander vor und steht deshalb zweimal in der Liste. ARMERO/GUAYABAL ist übernommen, weil Carros y Clásicos bestätigt, dass beide Namen gemeinsam auf dem Schild stehen.

**Regel für `is_active`:**
- Grundlage ist der RUNT-Datensatz der Verkehrsämter (`tipo_actor = 'OT'`, vollständig mit 7019 Monatsmeldungen abgerufen, Stand 14.10.2026). Die RUNT-Daten dienen nur dem Abgleich und liefern keinen Schildtext.
- Ein Municipio gilt als aktiv, wenn dort mindestens ein Verkehrsamt in einem der Monate Januar bis Juli 2026 zertifiziert hat (`certifico = 'SI'`). Juli 2026 ist der letzte vollständige Monat; die lückenhaften Monate August und Dezember 2026 zählen nicht.
- Die 7 Municipios ohne Treffer wurden einzeln nachgeprüft. Namensabweichungen im Abgleich gab es nicht. Maßgeblich war der RUNT-Datensatz zum Fahrzeugbestand (Stand 22.12.2026): Weist er für 2026 Neuzulassungen aus, ist die Legende aktiv.
- Dadurch zusätzlich aktiv (3): MARIQUITA (Tolima, 4312 Zulassungen), TULUA (Valle del Cauca, 4740), TUNJA (Boyacá, 6337).
- Weiterhin inaktiv, weil kein aktuelles Verkehrsamt für Zulassungen belegt ist (4):
  - AQUITANIA (Boyacá): keine Zulassungen im Fahrzeugbestand, kein Standort des Verkehrsinstituts ITBOY.
  - BARAYA (Huila): keine Zulassungen im Fahrzeugbestand; ein privates Verzeichnis nennt die Schließung der Außenstelle 2003.
  - CAMPOALEGRE (Huila): Das Institut ITTC ist gelistet, hat aber von Januar bis Juli 2026 nicht zertifiziert; der Fahrzeugbestand enthält keine Zulassungen.
  - LA UNION (Antioquia): letzte Zulassungen im Fahrzeugbestand 2004.
- Für die übrigen Municipios gilt weiter die Grundregel. ARANZAZU (Caldas) ist das einzige davon ohne Neuzulassungen 2026 (zuletzt 2024) und bleibt aktiv.
- Bei mehreren Schreibweisen für dasselbe Municipio ist nur die mit den meisten Foto-URLs im Katalog aktiv (9 Municipios). Die übrigen 11 sind inaktiv: 10 im Katalog seltener belegte Formen und B/BMEJA, das nur bei Global License Plates steht. Das Katalogdatum eignet sich dafür nicht, weil es neben dem Hochladenden steht und kein Ausgabejahr belegt. Welche Form heute ausgegeben wird, ist in allen diesen Fällen unbelegt:
  - Barrancabermeja: aktiv B/BERMEJA; inaktiv B/BMEJA
  - Ciudad Bolívar: aktiv C. BOLIVAR; inaktiv CIUDAD BOLIVAR
  - Floridablanca: aktiv FLORIDABLANCA; inaktiv FDA. BLANCA
  - Puerto Asís: aktiv PTO. ASIS; inaktiv PUERTO ASIS
  - Santa Rosa de Cabal: aktiv S. ROSA CABAL; inaktiv STA. R. CABAL, STA. ROSA CABAL, STA R. DE CABAL
  - Santa Fé de Antioquia: aktiv STAFE DE ANT.; inaktiv STAFE ANT.
  - Socorro: aktiv SOCORRO; inaktiv EL SOCORRO
  - Villa de Leyva: aktiv VILLADELEYVA; inaktiv V. DE LEYVA
  - Villavicencio: aktiv VILLAVICENCIO; inaktiv V/VICENCIO
- Bogotá: BOGOTA D.C. ist aktiv, BOGOTA D.E. und STFE DE BOGOTA sind nach den belegten Zeiträumen historisch. Beide stehen auch im Katalog.

**Weggelassene Katalogzeilen (17 von 247):**
- Schildtext ohne Foto-URL (1): EL GUAMO (Guamo, Tolima).
- Ohne Schildtext und ohne Foto-URL (16): AMBORCO-PALERMO (HUILA), BOLIVAR (CAUCA), CAREPA (ANTIOQUIA), CONVENCION (NORTE DE SANTANDER), EL ALISAL (ARAUCA), LA MACARENA (META), LERIDA (TOLIMA), MAICAO (GUAJIRA), MALAMBO (ATLANTICO), PUERTO INIRIDA (GUAINIA), ROVIRA (TOLIMA), SAN JOSE DEL GUAVIARE (GUAVIARE), SAN VICENTE DEL CAGUAN (CAQUETA), SANTA ROSA DEL SUR (BOLIVAR), SARAVENA (ARAUCA), TARQUI (HUILA).
- Wegen unklaren oder mehrdeutigen Schildtexts wurde keine Zeile weggelassen.

**Historisch, nicht als vollständige Liste erfassbar:**
- Vor 1972 gaben Departamentos und Municipios eigene Schilder aus. 1967–1972: ein Buchstabe bei Departamento-Hauptstädten, zwei bei munizipalen Verkehrsämtern. Keine vollständige Buchstabenliste.
- 1972–1988, schwarze Schilder: zwei übereinanderstehende Buchstaben bezeichneten die Stadt. Mehrfach belegt sind nur AA Bogotá, KA Medellín und H für den Eje Cafetero bzw. das alte Caldas. Für Fahrzeuge des gewerblichen Personen- und Güterverkehrs (servicio público) nennt Carros y Clásicos S Bogotá, T Antioquia, V Valle, W Viejo Caldas, X Santander. Das ist keine vollständige Zuordnung.
- Ab 1988 zunächst stadtnahe Anfangsserien (unter anderem BAA Bogotá, MLA Medellín, CAA Cali). Später aufgegeben.
- Bogotá-Legenden: BOGOTA D.E. bis 1991, STFE DE BOGOTA 1991–2000, BOGOTA D.C. seit 2000.

**Lücken:**
- Für 79 der 292 Municipios, die laut RUNT aktiv sind (zertifizierendes Verkehrsamt oder Neuzulassungen 2026), fehlt eine Legende. Neuere Schreibweisen seit etwa 2010 sind kaum erfasst.
- Ob eine als aktiv markierte Schreibweise heute noch genau so ausgegeben wird, ist nicht amtlich bestätigt.
- Die Sammlerliste bei authorandbookinfo.com ist unvollständig, enthält Leerstellen und Oder-Zuordnungen und wurde nicht übernommen.
- Ein Artikel von El Tiempo (2025) nennt weitere Einzelbuchstaben, kennzeichnet sie aber als nie einheitlich oder vollständig amtlich und wurde mit KI-Unterstützung erstellt. Nicht übernommen.
- Cartagena-Schilder können CARTAGENA über der Serie und COLOMBIA unten tragen; das ist eine Gestaltungsvariante, keine zweite Codeliste.

## Quellen

# Quellen CO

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

## Sammlerkatalog und Abgleich
- https://docs.google.com/spreadsheets/d/1-1AgfQi1RigLdLw_znwSLvT2YrpxWrYqEx3g_oC_zLY/export?format=csv (Sammlerkatalog, Schildtext)
- https://www.flickr.com/groups/placas/ (Flickr-Gruppe zum Katalog)
- https://www.datos.gov.co/resource/epfm-5fhb.json?$where=tipo_actor='OT'&$limit=50000 (RUNT-Verkehrsämter, nur für `is_active`)
- https://www.datos.gov.co/Transporte/CRECIMIENTO-DEL-PARQUE-AUTOMOTOR-RUNT2-0/u3vn-bdcy (RUNT-Fahrzeugbestand, Neuzulassungen 2026 in Mariquita, Tuluá und Tunja)
- https://simutsas.com/tarifas/ (Tuluá, Gebühren 2026 für Erstzulassung)
- https://transitotunja.com/6-matricula-inicial-vehiculo-servicio-particular/ (Tunja, Erstzulassung)
- https://sansebastiandemariquita-tolima.gov.co/NuestraAlcaldia/Funcionarios/Paginas/Secretar%C3%ADa-de-Transito-y-Movilidad.aspx (Mariquita, Verkehrsamt)
- https://www.itboy.gov.co/index.php?Itemid=778&catid=118&id=1626%3Anoticia4&option=com_content&view=article (ITBOY-Standorte, ohne Aquitania)
- https://tecnoautos.com/actualidad/directorio/secretaria-de-transito-y-transporte-baraya-huila-codigo-dane-41078/ (Baraya, Schließung 2003)
- https://campoalegre-huila.gov.co/NuestraAlcaldia/SaladePrensa/Paginas/MINISTERIO-DE-TRANSPORTE-RECLASIFICO-EL-TRANSITO-DE-CAMPOALEGRE.aspx (Campoalegre, ITTC 2022)
- https://www.datos.gov.co/resource/gdxc-w37w.json?$limit=2000 (DANE DIVIPOLA, amtliche Namen)
- https://www.camara.gov.co/una-placa-un-pais-1750/ (archivierter Gesetzentwurf zur Abschaffung der Ortslegende)
- https://www.arielapp.co/es/biblioteca/documento/mintransporte-concepto-20261341554491-de-2026-ea8a59dc (Mintransporte 2026, Ficha técnica MT-001)

## Belege je Legende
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
- BOGOTA D.C. (Bogotá, D.C., Kolumbien): http://www.flickr.com/photos/pattoncito/2471478157/
- BOGOTA D.E. (Bogotá, D.C., Kolumbien): http://www.flickr.com/photos/pattoncito/5470498248/
- STFE DE BOGOTA (Bogotá, D.C., Kolumbien): http://www.flickr.com/photos/pattoncito/2471461421/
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

## Kennzeichen

| Code | Position | Art | Region | Übergeordnete Region | Aktiv | Hinweise |
| --- | --- | --- | --- | --- | --- | --- |
| ACACIAS | suffix | letters | Acacías | Meta | ja | Schreibweise aus Sammlerkatalog. |
| AGUACHICA | suffix | letters | Aguachica | Cesar | ja | Schreibweise aus Sammlerkatalog. |
| AGUADAS | suffix | letters | Aguadas | Caldas | ja | Schreibweise aus Sammlerkatalog. |
| AGUAZUL | suffix | letters | Aguazul | Casanare | ja | Schreibweise aus Sammlerkatalog. |
| ALVARADO | suffix | letters | Alvarado | Tolima | ja | Schreibweise aus Sammlerkatalog. |
| ANDALUCIA | suffix | letters | Andalucía | Valle del Cauca | ja | Schreibweise aus Sammlerkatalog. |
| ANDES | suffix | letters | Andes | Antioquia | ja | Schreibweise aus Sammlerkatalog. |
| ANSERMA | suffix | letters | Anserma | Caldas | ja | Schreibweise aus Sammlerkatalog. |
| APARTADO | suffix | letters | Apartadó | Antioquia | ja | Schreibweise aus Sammlerkatalog. |
| AQUITANIA | suffix | letters | Aquitania | Boyacá | nein | Kein aktuelles Verkehrsamt für Zulassungen belegt. Schreibweise aus Sammlerkatalog. |
| ARACATACA | suffix | letters | Aracataca | Magdalena | ja | Schreibweise aus Sammlerkatalog. |
| ARANZAZU | suffix | letters | Aranzazu | Caldas | ja | Schreibweise aus Sammlerkatalog. |
| ARAUCA | suffix | letters | Arauca | Arauca | ja | Schreibweise aus Sammlerkatalog. |
| ARJONA | suffix | letters | Arjona | Bolívar | ja | Schreibweise aus Sammlerkatalog. |
| ARMENIA | suffix | letters | Armenia | Quindío | ja | Schreibweise aus Sammlerkatalog. |
| ARMERO/GUAYABAL | suffix | letters | Armero | Tolima | ja | Schreibweise aus Sammlerkatalog. |
| BARANOA | suffix | letters | Baranoa | Atlántico | ja | Schreibweise aus Sammlerkatalog. |
| BARAYA | suffix | letters | Baraya | Huila | nein | Kein aktuelles Verkehrsamt für Zulassungen belegt. Schreibweise aus Sammlerkatalog. |
| BARBOSA | suffix | letters | Barbosa | Antioquia | ja | Gleicher Text in mehreren Departamentos. Schreibweise aus Sammlerkatalog. |
| BARBOSA | suffix | letters | Barbosa | Santander | ja | Gleicher Text in mehreren Departamentos. Schreibweise aus Sammlerkatalog. |
| B/BERMEJA | suffix | letters | Barrancabermeja | Santander | ja | Im Sammlerkatalog am häufigsten belegte Schreibweise; heute ausgegebene Form unbelegt. |
| B/BMEJA | suffix | letters | Barrancabermeja | Santander | nein | Weitere Schreibweise, belegt bei Global License Plates; heute ausgegebene Form unbelegt. |
| BARRANQUILLA | suffix | letters | Barranquilla | Atlántico | ja | Schreibweise aus Sammlerkatalog. |
| BELEN | suffix | letters | Belén de los Andaquíes | Caquetá | ja | Schreibweise aus Sammlerkatalog. |
| BELLO | suffix | letters | Bello | Antioquia | ja | Schreibweise aus Sammlerkatalog. |
| BOGOTA D.C. | suffix | letters | Bogotá, D.C. | Kolumbien | ja | Schreibweise aus Sammlerkatalog. |
| BOGOTA D.E. | suffix | letters | Bogotá, D.C. | Kolumbien | nein | Historisch bis 1991. Schreibweise aus Sammlerkatalog. |
| STFE DE BOGOTA | suffix | letters | Bogotá, D.C. | Kolumbien | nein | Historisch 1991–2000. Schreibweise aus Sammlerkatalog. |
| BOSCONIA | suffix | letters | Bosconia | Cesar | ja | Schreibweise aus Sammlerkatalog. |
| BUCARAMANGA | suffix | letters | Bucaramanga | Santander | ja | Schreibweise aus Sammlerkatalog. |
| BUENAVENTURA | suffix | letters | Buenaventura | Valle del Cauca | ja | Schreibweise aus Sammlerkatalog. |
| BUESACO | suffix | letters | Buesaco | Nariño | ja | Schreibweise aus Sammlerkatalog. |
| BUGA | suffix | letters | Guadalajara de Buga | Valle del Cauca | ja | Schreibweise aus Sammlerkatalog. |
| CAICEDONIA | suffix | letters | Caicedonia | Valle del Cauca | ja | Schreibweise aus Sammlerkatalog. |
| CALARCA | suffix | letters | Calarcá | Quindío | ja | Schreibweise aus Sammlerkatalog. |
| CALDAS | suffix | letters | Caldas | Antioquia | ja | Schreibweise aus Sammlerkatalog. |
| CALI | suffix | letters | Santiago de Cali | Valle del Cauca | ja | Schreibweise aus Sammlerkatalog. |
| CAMPOALEGRE | suffix | letters | Campoalegre | Huila | nein | Kein aktuelles Verkehrsamt für Zulassungen belegt. Schreibweise aus Sammlerkatalog. |
| CALOTO | suffix | letters | Caloto | Cauca | ja | Schreibweise aus Sammlerkatalog. |
| CANDELARIA | suffix | letters | Candelaria | Valle del Cauca | ja | Schreibweise aus Sammlerkatalog. |
| CAQUEZA | suffix | letters | Cáqueza | Cundinamarca | ja | Schreibweise aus Sammlerkatalog. |
| CARMEN BOL. | suffix | letters | El Carmen de Bolívar | Bolívar | ja | Schreibweise aus Sammlerkatalog. |
| CARTAGENA | suffix | letters | Cartagena de Indias | Bolívar | ja | Schreibweise aus Sammlerkatalog. |
| CARTAGO | suffix | letters | Cartago | Valle del Cauca | ja | Schreibweise aus Sammlerkatalog. |
| CAUCASIA | suffix | letters | Caucasia | Antioquia | ja | Schreibweise aus Sammlerkatalog. |
| CERETE | suffix | letters | Cereté | Córdoba | ja | Schreibweise aus Sammlerkatalog. |
| CHACHAGUI | suffix | letters | Chachagüí | Nariño | ja | Schreibweise aus Sammlerkatalog. |
| CHAPARRAL | suffix | letters | Chaparral | Tolima | ja | Schreibweise aus Sammlerkatalog. |
| CHARALA | suffix | letters | Charalá | Santander | ja | Schreibweise aus Sammlerkatalog. |
| CHIA | suffix | letters | Chía | Cundinamarca | ja | Schreibweise aus Sammlerkatalog. |
| CHINCHINA | suffix | letters | Chinchiná | Caldas | ja | Schreibweise aus Sammlerkatalog. |
| CHINU | suffix | letters | Chinú | Córdoba | ja | Schreibweise aus Sammlerkatalog. |
| CHIQUINQUIRA | suffix | letters | Chiquinquirá | Boyacá | ja | Schreibweise aus Sammlerkatalog. |
| CHOCONTA | suffix | letters | Chocontá | Cundinamarca | ja | Schreibweise aus Sammlerkatalog. |
| CIENAGA | suffix | letters | Ciénaga | Magdalena | ja | Schreibweise aus Sammlerkatalog. |
| CIRCASIA | suffix | letters | Circasia | Quindío | ja | Schreibweise aus Sammlerkatalog. |
| C. BOLIVAR | suffix | letters | Ciudad Bolívar | Antioquia | ja | Im Sammlerkatalog am häufigsten belegte Schreibweise; heute ausgegebene Form unbelegt. |
| CIUDAD BOLIVAR | suffix | letters | Ciudad Bolívar | Antioquia | nein | Im Sammlerkatalog seltener belegte Schreibweise; heute ausgegebene Form unbelegt. |
| CLEMENCIA | suffix | letters | Clemencia | Bolívar | ja | Schreibweise aus Sammlerkatalog. |
| CODAZZI | suffix | letters | Agustín Codazzi | Cesar | ja | Schreibweise aus Sammlerkatalog. |
| COMBITA | suffix | letters | Cómbita | Boyacá | ja | Schreibweise aus Sammlerkatalog. |
| COPACABANA | suffix | letters | Copacabana | Antioquia | ja | Schreibweise aus Sammlerkatalog. |
| COROZAL | suffix | letters | Corozal | Sucre | ja | Schreibweise aus Sammlerkatalog. |
| COTA | suffix | letters | Cota | Cundinamarca | ja | Schreibweise aus Sammlerkatalog. |
| CUCUTA | suffix | letters | San José de Cúcuta | Norte de Santander | ja | Schreibweise aus Sammlerkatalog. |
| DOSQUEBRADAS | suffix | letters | Dosquebradas | Risaralda | ja | Schreibweise aus Sammlerkatalog. |
| DUITAMA | suffix | letters | Duitama | Boyacá | ja | Schreibweise aus Sammlerkatalog. |
| EL BANCO | suffix | letters | El Banco | Magdalena | ja | Schreibweise aus Sammlerkatalog. |
| EL BORDO | suffix | letters | Patía | Cauca | ja | Schreibweise aus Sammlerkatalog. |
| EL CERRITO | suffix | letters | El Cerrito | Valle del Cauca | ja | Schreibweise aus Sammlerkatalog. |
| EL ROSAL | suffix | letters | El Rosal | Cundinamarca | ja | Schreibweise aus Sammlerkatalog. |
| EL TAMBO | suffix | letters | El Tambo | Cauca | ja | Schreibweise aus Sammlerkatalog. |
| EL ZULIA | suffix | letters | El Zulia | Norte de Santander | ja | Schreibweise aus Sammlerkatalog. |
| ENVIGADO | suffix | letters | Envigado | Antioquia | ja | Schreibweise aus Sammlerkatalog. |
| ESPINAL | suffix | letters | Espinal | Tolima | ja | Schreibweise aus Sammlerkatalog. |
| FACATATIVA | suffix | letters | Facatativá | Cundinamarca | ja | Schreibweise aus Sammlerkatalog. |
| FLORENCIA | suffix | letters | Florencia | Caquetá | ja | Schreibweise aus Sammlerkatalog. |
| FLORIDA | suffix | letters | Florida | Valle del Cauca | ja | Schreibweise aus Sammlerkatalog. |
| FDA. BLANCA | suffix | letters | Floridablanca | Santander | nein | Im Sammlerkatalog seltener belegte Schreibweise; heute ausgegebene Form unbelegt. |
| FLORIDABLANCA | suffix | letters | Floridablanca | Santander | ja | Im Sammlerkatalog am häufigsten belegte Schreibweise; heute ausgegebene Form unbelegt. |
| FRESNO | suffix | letters | Fresno | Tolima | ja | Schreibweise aus Sammlerkatalog. |
| FRONTINO | suffix | letters | Frontino | Antioquia | ja | Schreibweise aus Sammlerkatalog. |
| FUNDACION | suffix | letters | Fundación | Magdalena | ja | Schreibweise aus Sammlerkatalog. |
| FUNZA | suffix | letters | Funza | Cundinamarca | ja | Schreibweise aus Sammlerkatalog. |
| FUSAGASUGA | suffix | letters | Fusagasugá | Cundinamarca | ja | Schreibweise aus Sammlerkatalog. |
| GALAPA | suffix | letters | Galapa | Atlántico | ja | Schreibweise aus Sammlerkatalog. |
| GARZON | suffix | letters | Garzón | Huila | ja | Schreibweise aus Sammlerkatalog. |
| GIRARDOT | suffix | letters | Girardot | Cundinamarca | ja | Schreibweise aus Sammlerkatalog. |
| GIRARDOTA | suffix | letters | Girardota | Antioquia | ja | Schreibweise aus Sammlerkatalog. |
| GIRON | suffix | letters | Girón | Santander | ja | Schreibweise aus Sammlerkatalog. |
| GRANADA | suffix | letters | Granada | Meta | ja | Schreibweise aus Sammlerkatalog. |
| GUACARI | suffix | letters | Guacarí | Valle del Cauca | ja | Schreibweise aus Sammlerkatalog. |
| GUACHUCAL | suffix | letters | Guachucal | Nariño | ja | Schreibweise aus Sammlerkatalog. |
| GUADALUPE | suffix | letters | Guadalupe | Huila | ja | Schreibweise aus Sammlerkatalog. |
| GUAMAL | suffix | letters | Guamal | Meta | ja | Schreibweise aus Sammlerkatalog. |
| GUAMO | suffix | letters | Guamo | Tolima | ja | Schreibweise aus Sammlerkatalog. |
| GUARNE | suffix | letters | Guarne | Antioquia | ja | Schreibweise aus Sammlerkatalog. |
| GUATEQUE | suffix | letters | Guateque | Boyacá | ja | Schreibweise aus Sammlerkatalog. |
| HATONUEVO | suffix | letters | Hatonuevo | La Guajira | ja | Schreibweise aus Sammlerkatalog. |
| HONDA | suffix | letters | Honda | Tolima | ja | Schreibweise aus Sammlerkatalog. |
| IBAGUE | suffix | letters | Ibagué | Tolima | ja | Schreibweise aus Sammlerkatalog. |
| IMUES | suffix | letters | Imués | Nariño | ja | Schreibweise aus Sammlerkatalog. |
| IPIALES | suffix | letters | Ipiales | Nariño | ja | Schreibweise aus Sammlerkatalog. |
| ISTMINA | suffix | letters | Istmina | Chocó | ja | Schreibweise aus Sammlerkatalog. |
| ITAGUI | suffix | letters | Itagüí | Antioquia | ja | Schreibweise aus Sammlerkatalog. |
| JAMUNDI | suffix | letters | Jamundí | Valle del Cauca | ja | Schreibweise aus Sammlerkatalog. |
| LA CALERA | suffix | letters | La Calera | Cundinamarca | ja | Schreibweise aus Sammlerkatalog. |
| LA CEJA | suffix | letters | La Ceja | Antioquia | ja | Schreibweise aus Sammlerkatalog. |
| LA DORADA | suffix | letters | La Dorada | Caldas | ja | Schreibweise aus Sammlerkatalog. |
| LA ESTRELLA | suffix | letters | La Estrella | Antioquia | ja | Schreibweise aus Sammlerkatalog. |
| LA PAZ | suffix | letters | La Paz | Cesar | ja | Schreibweise aus Sammlerkatalog. |
| LA PLATA | suffix | letters | La Plata | Huila | ja | Schreibweise aus Sammlerkatalog. |
| LA TEBAIDA | suffix | letters | La Tebaida | Quindío | ja | Schreibweise aus Sammlerkatalog. |
| LA UNION | suffix | letters | La Unión | Antioquia | nein | Kein aktuelles Verkehrsamt für Zulassungen belegt. Schreibweise aus Sammlerkatalog. |
| LA UNION V. | suffix | letters | La Unión | Valle del Cauca | ja | Schreibweise aus Sammlerkatalog. |
| LA VIRGINIA | suffix | letters | La Virginia | Risaralda | ja | Schreibweise aus Sammlerkatalog. |
| LETICIA | suffix | letters | Leticia | Amazonas | ja | Schreibweise aus Sammlerkatalog. |
| LIBANO | suffix | letters | Líbano | Tolima | ja | Schreibweise aus Sammlerkatalog. |
| LORICA | suffix | letters | Lorica | Córdoba | ja | Schreibweise aus Sammlerkatalog. |
| LOS PATIOS | suffix | letters | Los Patios | Norte de Santander | ja | Schreibweise aus Sammlerkatalog. |
| MAGANGUE | suffix | letters | Magangué | Bolívar | ja | Schreibweise aus Sammlerkatalog. |
| MALAGA | suffix | letters | Málaga | Santander | ja | Schreibweise aus Sammlerkatalog. |
| MANIZALES | suffix | letters | Manizales | Caldas | ja | Schreibweise aus Sammlerkatalog. |
| MANZANARES | suffix | letters | Manzanares | Caldas | ja | Schreibweise aus Sammlerkatalog. |
| MARINILLA | suffix | letters | Marinilla | Antioquia | ja | Schreibweise aus Sammlerkatalog. |
| MARIQUITA | suffix | letters | San Sebastián de Mariquita | Tolima | ja | Schreibweise aus Sammlerkatalog. |
| MEDELLIN | suffix | letters | Medellín | Antioquia | ja | Schreibweise aus Sammlerkatalog. |
| MELGAR | suffix | letters | Melgar | Tolima | ja | Schreibweise aus Sammlerkatalog. |
| MIRAFLORES | suffix | letters | Miraflores | Boyacá | ja | Schreibweise aus Sammlerkatalog. |
| MIRANDA | suffix | letters | Miranda | Cauca | ja | Schreibweise aus Sammlerkatalog. |
| MOCOA | suffix | letters | Mocoa | Putumayo | ja | Schreibweise aus Sammlerkatalog. |
| MOMPOS | suffix | letters | Santa Cruz de Mompox | Bolívar | ja | Schreibweise aus Sammlerkatalog. |
| MONIQUIRA | suffix | letters | Moniquirá | Boyacá | ja | Schreibweise aus Sammlerkatalog. |
| MONTERIA | suffix | letters | Montería | Córdoba | ja | Schreibweise aus Sammlerkatalog. |
| MOSQUERA | suffix | letters | Mosquera | Cundinamarca | ja | Schreibweise aus Sammlerkatalog. |
| NARINO N. | suffix | letters | Nariño | Nariño | ja | Schreibweise aus Sammlerkatalog. |
| NEIVA | suffix | letters | Neiva | Huila | ja | Schreibweise aus Sammlerkatalog. |
| NOBSA | suffix | letters | Nobsa | Boyacá | ja | Schreibweise aus Sammlerkatalog. |
| OCAÑA | suffix | letters | Ocaña | Norte de Santander | ja | Schreibweise aus Sammlerkatalog. |
| ORITO | suffix | letters | Orito | Putumayo | ja | Schreibweise aus Sammlerkatalog. |
| PACHO | suffix | letters | Pacho | Cundinamarca | ja | Schreibweise aus Sammlerkatalog. |
| PAIPA | suffix | letters | Paipa | Boyacá | ja | Schreibweise aus Sammlerkatalog. |
| PALERMO | suffix | letters | Palermo | Huila | ja | Schreibweise aus Sammlerkatalog. |
| PALMIRA | suffix | letters | Palmira | Valle del Cauca | ja | Schreibweise aus Sammlerkatalog. |
| PAMPLONA | suffix | letters | Pamplona | Norte de Santander | ja | Schreibweise aus Sammlerkatalog. |
| PASTO | suffix | letters | Pasto | Nariño | ja | Schreibweise aus Sammlerkatalog. |
| PAUJIL | suffix | letters | El Paujíl | Caquetá | ja | Schreibweise aus Sammlerkatalog. |
| PEREIRA | suffix | letters | Pereira | Risaralda | ja | Schreibweise aus Sammlerkatalog. |
| PIEDECUESTA | suffix | letters | Piedecuesta | Santander | ja | Schreibweise aus Sammlerkatalog. |
| PIENDAMO | suffix | letters | Piendamó-Tunía | Cauca | ja | Schreibweise aus Sammlerkatalog. |
| PITALITO | suffix | letters | Pitalito | Huila | ja | Schreibweise aus Sammlerkatalog. |
| PLANETA RICA | suffix | letters | Planeta Rica | Córdoba | ja | Schreibweise aus Sammlerkatalog. |
| PLATO | suffix | letters | Plato | Magdalena | ja | Schreibweise aus Sammlerkatalog. |
| POPAYAN | suffix | letters | Popayán | Cauca | ja | Schreibweise aus Sammlerkatalog. |
| PRADERA | suffix | letters | Pradera | Valle del Cauca | ja | Schreibweise aus Sammlerkatalog. |
| PTO. ASIS | suffix | letters | Puerto Asís | Putumayo | ja | Im Sammlerkatalog am häufigsten belegte Schreibweise; heute ausgegebene Form unbelegt. |
| PUERTO ASIS | suffix | letters | Puerto Asís | Putumayo | nein | Im Sammlerkatalog seltener belegte Schreibweise; heute ausgegebene Form unbelegt. |
| PUERTO BERRIO | suffix | letters | Puerto Berrío | Antioquia | ja | Schreibweise aus Sammlerkatalog. |
| PTO. BOYACA | suffix | letters | Puerto Boyacá | Boyacá | ja | Schreibweise aus Sammlerkatalog. |
| PTO. CARREÑO | suffix | letters | Puerto Carreño | Vichada | ja | Schreibweise aus Sammlerkatalog. |
| PTO. COLOMBIA | suffix | letters | Puerto Colombia | Atlántico | ja | Schreibweise aus Sammlerkatalog. |
| PTO TEJADA | suffix | letters | Puerto Tejada | Cauca | ja | Schreibweise aus Sammlerkatalog. |
| PUPIALES | suffix | letters | Pupiales | Nariño | ja | Schreibweise aus Sammlerkatalog. |
| PURIFICACION | suffix | letters | Purificación | Tolima | ja | Schreibweise aus Sammlerkatalog. |
| QUIBDO | suffix | letters | Quibdó | Chocó | ja | Schreibweise aus Sammlerkatalog. |
| QUIMBAYA | suffix | letters | Quimbaya | Quindío | ja | Schreibweise aus Sammlerkatalog. |
| RAMIRIQUI | suffix | letters | Ramiriquí | Boyacá | ja | Schreibweise aus Sammlerkatalog. |
| RESTREPO | suffix | letters | Restrepo | Meta | ja | Schreibweise aus Sammlerkatalog. |
| RICAURTE | suffix | letters | Ricaurte | Cundinamarca | ja | Schreibweise aus Sammlerkatalog. |
| RIOHACHA | suffix | letters | Riohacha | La Guajira | ja | Schreibweise aus Sammlerkatalog. |
| RIONEGRO | suffix | letters | Rionegro | Antioquia | ja | Schreibweise aus Sammlerkatalog. |
| RIOSUCIO | suffix | letters | Riosucio | Caldas | ja | Schreibweise aus Sammlerkatalog. |
| RIVERA | suffix | letters | Rivera | Huila | ja | Schreibweise aus Sammlerkatalog. |
| ROLDANILLO | suffix | letters | Roldanillo | Valle del Cauca | ja | Schreibweise aus Sammlerkatalog. |
| SABANAGRANDE | suffix | letters | Sabanagrande | Atlántico | ja | Schreibweise aus Sammlerkatalog. |
| SABANETA | suffix | letters | Sabaneta | Antioquia | ja | Schreibweise aus Sammlerkatalog. |
| SABOYA | suffix | letters | Saboyá | Boyacá | ja | Schreibweise aus Sammlerkatalog. |
| SAHAGUN | suffix | letters | Sahagún | Córdoba | ja | Schreibweise aus Sammlerkatalog. |
| SALAMINA | suffix | letters | Salamina | Caldas | ja | Schreibweise aus Sammlerkatalog. |
| SAMANIEGO | suffix | letters | Samaniego | Nariño | ja | Schreibweise aus Sammlerkatalog. |
| SAMPUES | suffix | letters | Sampués | Sucre | ja | Schreibweise aus Sammlerkatalog. |
| EL SANTUARIO | suffix | letters | El Santuario | Antioquia | ja | Schreibweise aus Sammlerkatalog. |
| S. ANDRES ISLA | suffix | letters | San Andrés | Archipiélago de San Andrés, Providencia y Santa Catalina | ja | Schreibweise aus Sammlerkatalog. |
| SAN GIL | suffix | letters | San Gil | Santander | ja | Schreibweise aus Sammlerkatalog. |
| SAN JUAN NEP | suffix | letters | San Juan Nepomuceno | Bolívar | ja | Schreibweise aus Sammlerkatalog. |
| S. V. CHUCURI | suffix | letters | San Vicente de Chucurí | Santander | ja | Schreibweise aus Sammlerkatalog. |
| SANDONA | suffix | letters | Sandoná | Nariño | ja | Schreibweise aus Sammlerkatalog. |
| SANTA MARTA | suffix | letters | Santa Marta | Magdalena | ja | Schreibweise aus Sammlerkatalog. |
| S. ROSA CABAL | suffix | letters | Santa Rosa de Cabal | Risaralda | ja | Im Sammlerkatalog am häufigsten belegte Schreibweise; heute ausgegebene Form unbelegt. |
| STA. R. CABAL | suffix | letters | Santa Rosa de Cabal | Risaralda | nein | Im Sammlerkatalog seltener belegte Schreibweise; heute ausgegebene Form unbelegt. |
| STA. ROSA CABAL | suffix | letters | Santa Rosa de Cabal | Risaralda | nein | Im Sammlerkatalog seltener belegte Schreibweise; heute ausgegebene Form unbelegt. |
| STA R. DE CABAL | suffix | letters | Santa Rosa de Cabal | Risaralda | nein | Im Sammlerkatalog seltener belegte Schreibweise; heute ausgegebene Form unbelegt. |
| STA. ROSA OSOS | suffix | letters | Santa Rosa de Osos | Antioquia | ja | Schreibweise aus Sammlerkatalog. |
| STA ROSA VTBO | suffix | letters | Santa Rosa de Viterbo | Boyacá | ja | Schreibweise aus Sammlerkatalog. |
| STAFE DE ANT. | suffix | letters | Santa Fé de Antioquia | Antioquia | ja | Im Sammlerkatalog am häufigsten belegte Schreibweise; heute ausgegebene Form unbelegt. |
| STAFE ANT. | suffix | letters | Santa Fé de Antioquia | Antioquia | nein | Im Sammlerkatalog seltener belegte Schreibweise; heute ausgegebene Form unbelegt. |
| S. QUILICHAO | suffix | letters | Santander de Quilichao | Cauca | ja | Schreibweise aus Sammlerkatalog. |
| SEVILLA | suffix | letters | Sevilla | Valle del Cauca | ja | Schreibweise aus Sammlerkatalog. |
| SINCELEJO | suffix | letters | Sincelejo | Sucre | ja | Schreibweise aus Sammlerkatalog. |
| SOACHA | suffix | letters | Soacha | Cundinamarca | ja | Schreibweise aus Sammlerkatalog. |
| SOATA | suffix | letters | Soatá | Boyacá | ja | Schreibweise aus Sammlerkatalog. |
| SOCORRO | suffix | letters | Socorro | Santander | ja | Im Sammlerkatalog am häufigsten belegte Schreibweise; heute ausgegebene Form unbelegt. |
| EL SOCORRO | suffix | letters | Socorro | Santander | nein | Im Sammlerkatalog seltener belegte Schreibweise; heute ausgegebene Form unbelegt. |
| SOGAMOSO | suffix | letters | Sogamoso | Boyacá | ja | Schreibweise aus Sammlerkatalog. |
| SOLEDAD | suffix | letters | Soledad | Atlántico | ja | Schreibweise aus Sammlerkatalog. |
| SONSON | suffix | letters | Sonsón | Antioquia | ja | Schreibweise aus Sammlerkatalog. |
| TIMANA | suffix | letters | Timaná | Huila | ja | Schreibweise aus Sammlerkatalog. |
| TIMBIO | suffix | letters | Timbío | Cauca | ja | Schreibweise aus Sammlerkatalog. |
| TULUA | suffix | letters | Tuluá | Valle del Cauca | ja | Schreibweise aus Sammlerkatalog. |
| TUMACO | suffix | letters | San Andrés de Tumaco | Nariño | ja | Schreibweise aus Sammlerkatalog. |
| TUNJA | suffix | letters | Tunja | Boyacá | ja | Schreibweise aus Sammlerkatalog. |
| TUQUERRES | suffix | letters | Túquerres | Nariño | ja | Schreibweise aus Sammlerkatalog. |
| TURBACO | suffix | letters | Turbaco | Bolívar | ja | Schreibweise aus Sammlerkatalog. |
| TURBO | suffix | letters | Turbo | Antioquia | ja | Schreibweise aus Sammlerkatalog. |
| UBATE | suffix | letters | Villa de San Diego de Ubaté | Cundinamarca | ja | Schreibweise aus Sammlerkatalog. |
| URRAO | suffix | letters | Urrao | Antioquia | ja | Schreibweise aus Sammlerkatalog. |
| VALLEDUPAR | suffix | letters | Valledupar | Cesar | ja | Schreibweise aus Sammlerkatalog. |
| VELEZ | suffix | letters | Vélez | Santander | ja | Schreibweise aus Sammlerkatalog. |
| VILLADELEYVA | suffix | letters | Villa de Leyva | Boyacá | ja | Im Sammlerkatalog am häufigsten belegte Schreibweise; heute ausgegebene Form unbelegt. |
| V. DE LEYVA | suffix | letters | Villa de Leyva | Boyacá | nein | Im Sammlerkatalog seltener belegte Schreibweise; heute ausgegebene Form unbelegt. |
| V. DEL ROSARIO | suffix | letters | Villa del Rosario | Norte de Santander | ja | Schreibweise aus Sammlerkatalog. |
| VILLAMARIA | suffix | letters | Villamaría | Caldas | ja | Schreibweise aus Sammlerkatalog. |
| V/VICENCIO | suffix | letters | Villavicencio | Meta | nein | Im Sammlerkatalog seltener belegte Schreibweise; heute ausgegebene Form unbelegt. |
| VILLAVICENCIO | suffix | letters | Villavicencio | Meta | ja | Im Sammlerkatalog am häufigsten belegte Schreibweise; heute ausgegebene Form unbelegt. |
| VILLETA | suffix | letters | Villeta | Cundinamarca | ja | Schreibweise aus Sammlerkatalog. |
| YARUMAL | suffix | letters | Yarumal | Antioquia | ja | Schreibweise aus Sammlerkatalog. |
| YOPAL | suffix | letters | Yopal | Casanare | ja | Schreibweise aus Sammlerkatalog. |
| YUMBO | suffix | letters | Yumbo | Valle del Cauca | ja | Schreibweise aus Sammlerkatalog. |
| ZARZAL | suffix | letters | Zarzal | Valle del Cauca | ja | Schreibweise aus Sammlerkatalog. |
| ZIPAQUIRA | suffix | letters | Zipaquirá | Cundinamarca | ja | Schreibweise aus Sammlerkatalog. |
