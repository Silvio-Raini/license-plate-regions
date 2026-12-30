# Tailandia (TH)

## Sistema actual
La matriculación corre a cargo del Department of Land Transport. Turismos: letras de serie y hasta cuatro dígitos, con el nombre completo de la provincia en escritura tailandesa debajo; en las motocicletas aparece en la línea central. Las placas de autobuses y camiones llevan además «THAILAND» y un código numérico de la provincia.

## Conjunto de datos
- 77 nombres de provincias (76 provincias y Bangkok) más Betong (distrito situado en Yala), `position: suffix` (debajo del número; los cuatro valores permitidos no contemplan «debajo»).
- 77 códigos numéricos para autobuses/camiones, `position: embedded`. Betong no tiene código numérico.
- 3 abreviaturas históricas documentadas.
- `parent_region` es «Tailandia» (no hay ningún nivel administrativo por encima de la provincia); en el caso de Betong, es la provincia de Yala.

## Casos especiales
- Las letras de serie indican la clase de vehículo, no la región, y no están registradas.
- Los códigos numéricos no coinciden ni con ISO 3166-2:TH ni con los códigos del Ministerio del Interior.
- Las placas para circular en el extranjero (transliteración latina con «THAILAND») muestran el código numérico de la provincia abajo a la derecha.

## Lagunas
- Abreviaturas provinciales anteriores a 1975: solo está documentada ก.ท.; no se encontró ninguna lista completa de las abreviaturas que se usaban entonces en las placas.
- De 1997 a 1998 se usaron nombres de provincias abreviados; solo están documentados los ejemplos กทม y ชม.
- Códigos numéricos: la segunda fuente es una observación de 2009 (Fuller). Para Bueng Kan (38, desde 2011) solo hay una fuente sobre placas; el sistema GPS del DLT utiliza otra numeración, de tres dígitos (allí, 309).
