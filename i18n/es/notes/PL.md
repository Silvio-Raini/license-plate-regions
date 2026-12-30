# Polonia (PL)

**Actual:** Los dos o tres primeros caracteres indican el voivodato (1.ª letra) y el powiat o la ciudad con estatus de powiat. La base jurídica es el anexo 13 del reglamento Dz.U. 2024 poz. 1709, con las modificaciones 2025 poz. 939 y 2026 poz. 891. Las placas de tamaño reducido llevan solo la letra del voivodato; las placas individuales y temporales, una letra más un dígito (0–9).

**Contenido:** Letras de los voivodatos, códigos de letra y dígito, todos los códigos de powiat (380 powiats), STY, NOG, DB (retirados) y los códigos del sistema 1976–2000 (`Polonia` como región superior).

**Sobre la regla para `is_active`:** Están activos la letra principal con el primer código de un powiat, así como otros códigos para los que wptr.pl indica una asignación. Los demás códigos adjudicados en el reglamento (sobre todo los que llevan la segunda letra del voivodato) figuran como reserva con `false`. Se trata de una interpretación propia. LVB, ICZ, JNT, MGN, MKA y MOS están activos y dados de alta en wptr.pl, pero todavía sin ninguna placa registrada.

**Casos especiales**
- Algunos códigos de distintas épocas aparecen por duplicado (p. ej., PL: Płock hasta 2000, hoy Leszno).
- Varsovia tiene muchos códigos W; los distritos de la ciudad figuran en `notes`.
- La Wikipedia en inglés menciona XD, VW, MO, YZ, IK, JR, AE para ciudades. wptr.pl no muestra ninguna asignación (al parecer, guardan relación con las placas de tamaño reducido), por lo que figuran como reserva.

**Lagunas**
- Faltan los sistemas anteriores a 1976 (entre otros, el de 1956–1976, sin validez desde 1983).
- Faltan los códigos temporales de 1976 (letra + dígito).
- Se han omitido las combinaciones de 1976 que nunca se utilizaron (BS, CO, EB, GR, KF, KY, PE, TE, TW, SB, SF, SO, ZC, OR, WM, WV).
- Las placas de servicio y de las autoridades (H…) quedan excluidas conforme a las directrices.
