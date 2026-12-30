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
