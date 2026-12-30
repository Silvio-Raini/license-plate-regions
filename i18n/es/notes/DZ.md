# Argelia (DZ)

## Sistema actual
Desde 1975 puramente numérico: número de serie, grupo de tres dígitos (clase de vehículo y año), al final la Wilaya de dos dígitos. La wilaya aparece como `suffix`. Se asignan los códigos `01` a `58`. Desde enero de 2022, los códigos `49` a `58` se aplican a las wilayas creadas en 2019.

## Conjunto de datos
104 entradas: 58 activas, 46 no activas.

- `01`–`58`: wilayas actuales.
- `59`–`69`: especificado en el diario oficial del 15 de julio de 2026, asignación a partir del 1 de enero de 2027. Aún no en uso el 30 de diciembre de 2026, por lo tanto `is_active: false`.
- `91`–`94`: códigos departamentales franceses 1951–1957.
- `9A`–`9M`, `9R`, `9T`, `8A`, `8B`: códigos departamentales 1957–1963.
- `A`–`T` sin `I`, `N`, `O`, `P`, `Q`, `U`: Prefijos de letras desde 1963 hasta el cambio en 1975.

## No registrado
- `AL`: Código de país hasta 1951, sin código de región. El número detrás se refería a series, no a los tres departamentos.
- Diplomáticos, Militares, Presidencia, `WW`, Tránsito.
- Clase de vehículo y año de fabricación en el grupo medio.

## Lagunas
- `9N` (Aumale) y `9P` (Bougie): una fuente proporciona los códigos para 1958-1959, la Wikipedia alemana dice que no fueron asignados. No grabado.
- Las fuentes no coinciden en si la serie de cartas terminó en 1975 o sólo en 1976. El registro de datos contiene el decreto del 23 de junio de 1975.
- A finales de 2022 y nuevamente en 2025 se estaba preparando un número unificado anunciado a nivel nacional sin wilaya; Una fecha de introducción no está documentada en las fuentes consultadas.
