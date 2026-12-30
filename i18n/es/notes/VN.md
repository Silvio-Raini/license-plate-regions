# Vietnam (VN)

## Sistema actual
Matriculación del Ministerio de Seguridad Pública. Los dos primeros dígitos del identificador son el código de provincia o ciudad (`position: prefix`, `code_type: numbers`). Al 1 de julio de 2025, hay 34 provincias y ciudades de administración central; los códigos de las unidades fusionadas siguen siendo válidos y se asignarán posteriormente (Thông tư 51/2025/TT-BCA). Primero se asigna el código de la unidad que ha conservado su nombre, luego el resto de códigos de menor a mayor. Excepción: An Giang anota 68 primero.

## Conjunto de datos
- 80 códigos geográficos activos (11-99 excluyendo 13, 42, 44, 45, 46, 80, 87, 91, 96).
- 30 asignaciones históricas de los mismos códigos a las provincias antes del 1 de julio de 2025 (`is_active: false`).
- 13: históricamente Hà Bắc hasta 1997, no reasignado después.
- 33: históricamente Hà Tây hasta su incorporación a Hà Nội en 2008; el código permanece activo para Hà Nội.
- 75: El anuncio del gobierno del 9 de julio de 2025 todavía menciona a Thừa Thiên Huế. La interpretación posterior de Thông tư 51/2025/TT-BCA nombra a TP Huế. En el conjunto de datos, el código activo es Huế; la entrada histórica sigue siendo Thừa Thiên Huế.

## No registrado
- 80: Autoridades centrales, no geográficas.
- Matrículas militares (pares de letras como AA, KA), matrículas diplomáticas y de extranjeros (NG, QT, NN, CV), así como las series especiales LD, DA, HC y KT.
- Códigos reservados, nunca asignados 42, 44, 45, 46, 87, 91, 96.

## Lagunas
- Colonial francés: códigos de ubicación de tres dígitos (XXX1111); no se pudo encontrar una lista completa.
- 1978–1984: matrícula con números y tres letras del nombre de la ciudad; No se encontró una lista completa de códigos de letras.
- Si 48 ya se refería a Bình Thuận antes de la fundación de Đắk Nông (2004), y si 27 pertenecían a Lai Châu antes de la fundación de Đện Biên, sólo se indica en una fuente colectiva más antigua y no se retoma.
- La afirmación de que 40 era un código para Hà Tây antes de 2014 contradice la asignación oficial de 33 a Hà Tây y no fue adoptada.
