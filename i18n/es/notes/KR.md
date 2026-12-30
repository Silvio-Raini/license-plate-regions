# Corea del Sur (KR)

**Actual:** Los vehículos privados no tienen información regional desde 2004. Sólo las placas amarillas de los vehículos comerciales (excluidos los coches de alquiler) siguen llevando uno de los 17 códigos provinciales y de ciudad (`is_active: true`). Las señales privadas más antiguas con la región todavía están en camino.

**Motocicletas:** Señales de provincia y distrito (por ejemplo, 서울 강남; unidad 시/군/구 omitida). Desde el 20 de marzo de 2026, señales a nivel nacional sin región; el formato antiguo sólo existe en casos excepcionales. Por eso todo `is_active: false`. 세종 no tiene sufijo de distrito y solo está disponible como abreviatura de provincia en JSON. La lista de 229 distritos se compara con Namuwiki y la Wikipedia coreana.

**Casos especiales:**
- Gwangju y Jeolla del Sur formaron Jeonnam-Gwangju desde el 1 de julio de 2026. El anuncio de la matrícula continúa 광주 y 전남; no se ha especificado una nueva abreviatura.
- Para camiones comerciales se está considerando una placa a nivel nacional sin región pero aún no está decidida.
- Los equipos de construcción utilizaron las mismas siglas provinciales hasta el 25 de noviembre de 2022.

**Lagunas:**
- Nombres de distritos históricos: los cambios de nombre de 1984 a 1994 (excepto mediante encuestas de ciudades de 1986 a 1989) no están registrados en su totalidad, p. P.ej. 춘성, 원성, 천원, 의창.
- Para las placas de motocicletas históricas, la ortografía se deriva de la regla actual. Algunos carteles antiguos también tenían 시/군/구.
- No se evalúan señales anteriores a 1973.
- Quedan fuera los militares (incluidas las fuerzas armadas estadounidenses) y los diplomáticos.
