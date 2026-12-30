# Tailandia (TH)

## Sistema actual
Aprobación por el Departamento de Transporte Terrestre. Automóviles: letras de serie y hasta cuatro dígitos, incluido el nombre completo de la provincia en escritura tailandesa; en la moto está en la fila del medio. Las señales de autobuses y camiones también tienen “TAILANDIA” y un código numérico provincial.

## Conjunto de datos
- 77 nombres de provincias (76 provincias y Bangkok) más Betong (distrito de Yala), `position: suffix` (debajo del número; los cuatro valores permitidos no tienen "abajo").
- 77 códigos numéricos para autobús/camión, `position: embedded`. Betong no tiene un código numérico.
- 3 abreviaturas históricas documentadas.
- `parent_region` es "Tailandia" (sin nivel administrativo superior a la provincia); cerca de Betong, la provincia de Yala.

## Casos especiales
- Las letras de serie indican la clase de vehículo, no la región, y no se registran.
- Los códigos numéricos no son idénticos a los códigos ISO 3166-2:TH o del Ministerio del Interior.
- Los signos extranjeros (transliteración latina con "TAILANDIA") muestran el código numérico de la provincia en la parte inferior derecha.

## Lagunas
- Abreviaturas provinciales anteriores a 1975: sólo ก.ท. está documentado; No se encontró una lista completa de las abreviaturas utilizadas en los carteles en ese momento.
- En 1997-1998 se utilizaron nombres provinciales abreviados; Sólo están documentados los ejemplos กทม y ชม.
- Códigos numéricos: la segunda fuente es una observación de 2009 (Fuller). Para Bueng Kan (38 años, desde 2011) sólo hay una fuente de protección; el sistema DLT GPS utiliza un recuento diferente de tres dígitos (hay 309).
