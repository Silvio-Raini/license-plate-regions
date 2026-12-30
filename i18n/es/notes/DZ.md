# Argelia (DZ)

## Sistema actual
Puramente numérico desde 1975: número de serie, grupo de tres dígitos (clase de vehículo y año) y, al final, la wilaya de dos dígitos. La wilaya figura como `suffix`. Se asignan los códigos del `01` al `58`. Desde enero de 2022, los códigos del `49` al `58` se aplican a las wilayas creadas en 2019.

## Conjunto de datos
104 registros: 58 activos, 46 inactivos.

- `01`–`58`: wilayas actuales.
- `59`–`69`: establecidos en el Journal officiel del 15 de julio de 2026; asignación a partir del 1 de enero de 2027. A 30 de diciembre de 2026 aún no estaban en uso, de ahí `is_active: false`.
- `91`–`94`: códigos franceses de département, 1951–1957.
- `9A`–`9M`, `9R`, `9T`, `8A`, `8B`: códigos de département, 1957–1963.
- `A`–`T`, excepto `I`, `N`, `O`, `P`, `Q`, `U`: prefijos alfabéticos desde 1963 hasta el cambio de sistema en 1975.

## No registrado
- `AL`: identificador nacional hasta 1951, no un código regional. El dígito que lo seguía designaba series, no los tres départements.
- Diplomáticos, fuerzas armadas, presidencia, `WW`, tránsito.
- Clase de vehículo y año de fabricación en el grupo central.

## Lagunas
- `9N` (Aumale) y `9P` (Bougie): una fuente indica estos códigos para 1958–1959, mientras que Wikipedia en alemán afirma que no se asignaron. No incluidos.
- Las fuentes no coinciden sobre si la serie alfabética terminó ya en 1975 o solo en 1976. En el conjunto de datos figura el decreto del 23 de junio de 1975.
- A finales de 2022 y de nuevo en 2025 se estaba preparando un número único de ámbito nacional, sin wilaya, que había sido anunciado; en las fuentes consultadas no está documentada ninguna fecha de introducción.
