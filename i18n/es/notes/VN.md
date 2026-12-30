# Vietnam (VN)

## Sistema actual
La matriculación corre a cargo del Ministerio de Seguridad Pública. Los dos primeros dígitos del identificador son el código de la provincia o de la ciudad (`position: prefix`, `code_type: numbers`). Desde el 1 de julio de 2025 hay 34 provincias y ciudades de administración central; los códigos de las unidades fusionadas siguen vigentes y se continúan asignando (Thông tư 51/2025/TT-BCA). Primero se asigna el código de la unidad que ha conservado su nombre y después los demás códigos, de menor a mayor. Excepción: An Giang asigna primero el 68.

## Conjunto de datos
- 80 códigos geográficos activos (11–99 excepto 13, 42, 44, 45, 46, 80, 87, 91, 96).
- 30 correspondencias históricas de los mismos códigos con las provincias anteriores al 1 de julio de 2025 (`is_active: false`).
- 13: históricamente Hà Bắc hasta 1997; desde entonces ya no se asigna.
- 33: históricamente Hà Tây hasta su incorporación a Hà Nội en 2008; el código sigue activo para Hà Nội.
- 75: el comunicado del Gobierno del 9 de julio de 2025 todavía indica Thừa Thiên Huế. La reproducción posterior de Thông tư 51/2025/TT-BCA indica TP Huế. En el conjunto de datos figura Huế para el código activo; el registro histórico sigue siendo Thừa Thiên Huế.

## No registrado
- 80: autoridades centrales, código no geográfico.
- Placas militares (pares de letras como AA, KA), placas diplomáticas y para extranjeros (NG, QT, NN, CV), así como las series especiales LD, DA, HC y KT.
- Códigos reservados y nunca asignados: 42, 44, 45, 46, 87, 91, 96.

## Lagunas
- Época colonial francesa: códigos regionales de una o dos letras; no se encontró ninguna lista completa.
- 1978–1984: placas con dígitos y tres letras del nombre de la ciudad; no se encontró ninguna lista completa de los códigos de letras.
- La posibilidad de que el 48 ya designara a Bình Thuận antes de la creación de Đắk Nông (2004) y de que el 27 perteneciera a Lai Châu antes de la creación de Điện Biên solo se insinúa en una lista de coleccionista más antigua y no se ha recogido.
- La afirmación de que el código 40, asignado a Hà Nội desde 2014, fue anteriormente un código de Hà Tây contradice la asignación oficial del 33 a Hà Tây y no se ha recogido.
