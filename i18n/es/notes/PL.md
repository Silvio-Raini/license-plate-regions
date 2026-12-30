# Polonia (PL)

**Actual:** Los primeros dos o tres caracteres indican Voivodato (primera letra) y Powiat o ciudad independiente. La base jurídica es el Apéndice 13 del Reglamento Dz.U. 2024 pos. 1709 con los cambios 2025 poz. 939 y 2026 pos. 891. Las matrículas reducidas sólo llevan la letra de voivodato, las individuales y temporales llevan la letra más un número (0-9).

**Contenido:** Letras de voivodato, códigos de letras y dígitos, todos los códigos de powiat (380 powiats), STY, NOG, DB (caducados) y los códigos del sistema 1976-2000 (`Polen` como región principal).

**Acerca de la regla para `is_active`:** La letra principal con el primer código de un condado, así como otros códigos para los cuales wptr.pl produce una salida, están activos. Los códigos restantes asignados en el reglamento (especialmente con la segunda letra de voivodato) están en reserva con `false`. Esta es mi propia interpretación. LVB, ICZ, JNT, MGN, MKA y MOS están activos, creados en wptr.pl, pero aún sin placa grabada.

**Casos especiales:**
- Los códigos de diferentes épocas aparecen dos veces (por ejemplo, PL: Płock hasta el año 2000, hoy Leszno).
- Varsovia tiene muchos códigos W; los distritos de la ciudad están en `notes`.
- La Wikipedia en inglés nombra XD, VW, MO, YZ, IK, JR, AE para las ciudades. wptr.pl no muestra ningún resultado (aparentemente relacionado con paneles reducidos), por lo que figura como reserva.

**Lagunas:**
- Faltan sistemas anteriores a 1976 (incluidos los de 1956 a 1976, inválidos desde 1983).
- Faltan códigos temporales de 1976 (letra + número).
- Se omiten las combinaciones que nunca se utilizaron en 1976 (BS, CO, EB, GR, KF, KY, PE, TE, TW, SB, SF, SO, ZC, OR, WM, WV).
- Se excluyen las matrículas de servicio y autoridad (H…) según se especifica.
