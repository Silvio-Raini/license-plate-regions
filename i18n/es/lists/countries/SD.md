# Sudán (SD)

- Continente: África
- Registros: 5 (5 activos, 0 inactivos)
- Datos: [`SD.json`](../../data/countries/SD.json)
- Notas: [`SD.md`](../../notes/SD.md)
- Fuentes: [`SD.md`](../../sources/SD.md)

## Información adicional

# Sudán (SD)

## Sistema actual
Placas bilingües desde 2009. A la izquierda figuran un dígito y el código del estado, en árabe arriba y en caracteres latinos debajo; a la derecha, el número de serie. El código del estado no está justo al principio, de ahí `embedded`. Las fuentes no explican el dígito que lo precede.

## Conjunto de datos
5 registros, todos activos:
- `KH` y `خ`: Jartum. Documentado varias veces; Wikipedia menciona expresamente este par.
- `G`: Al Jazirah, en caracteres latinos en las placas de la serie de 2009.
- `RS` y `ب ح`: estado del Mar Rojo.

## No registrado
- Gobierno, policía, ejército, diplomáticos, ONU, `GOV`, `C.D.`
- Los códigos ISO de los estados, como `SD-KH`. No son códigos de placa.

## Lagunas
- No se encontró ninguna lista oficial completa de los códigos de estado de los 18 estados. No incluidos, porque solo hay constancia incierta o contradictoria:
  - `NS`: Global License Plates indica Northern State, un programa de reconocimiento indica River Nile y otro sitio indica lugares contradictorios.
  - `NK`, `WK`, `WN`, `ج`, `ش`, `ش ك`, `غ ك`, `و د`: mencionados solo como observaciones de un programa informático, sin una segunda asignación publicada.
  - `ك` para Kassala: solo un sitio de coleccionista.
- Las letras árabes de provincia más antiguas, anteriores a 2009, se describen como sistema, pero, salvo `خ`, su inscripción no está documentada. Una lista sin letras legibles menciona, entre otras, Bahr al-Ghazal, Blue Nile, Eastern Equatoria, Gezira, Jonglei, Lakes, Upper Nile y Western Equatoria. Las provincias del sur pertenecen a SS desde 2011.
- Plate Atlas menciona códigos de letras para Jartum, Blue Nile y Red Sea a partir de 1958, sin indicar los caracteres en sí.

## Fuentes

# Fuentes SD

- https://en.wikipedia.org/wiki/Vehicle_registration_plates_of_Sudan
- https://plateatlas.org/countries/sd/
- https://globallicenseplates.com/en/countries/sudan/
- https://globallicenseplates.com/en/countries/sudan/region-codes/
- https://globallicenseplates.com/en/codes/sudan/خ/
- https://pub.dev/documentation/license_plate/latest/alphabet_src_countries_sudan_alphabets/SudanAlphabets-class.html
- https://github.com/amolood/sudan-alpr-ai
- https://www.plateshack.com/y2k/Sudan/sudany2k.htm
- http://www.authorandbookinfo.com/kingkong/where/sud.htm
- http://www.worldlicenseplates.com/world/AF_SUDA.html

## Códigos de matrícula

| Código | Posición | Tipo | Región | Región superior | Activo | Notas |
| --- | --- | --- | --- | --- | --- | --- |
| KH | embedded | letters | Khartoum | Sudán | sí | Desde 2009. Código de estado en caracteres latinos en el campo izquierdo, debajo del خ árabe. Lo precede un dígito cuyo significado no explican las fuentes. |
| خ | embedded | letters | Khartoum | Sudán | sí | Desde 2009. Código de estado en árabe en el campo izquierdo, encima del KH en caracteres latinos. En placas más antiguas escritas solo en árabe también figuraba خ para Jartum. |
| G | embedded | letters | Al Jazirah | Sudán | sí | Desde 2009. Código de estado en caracteres latinos para Al Jazirah, documentado por worldlicenseplates y Plate Atlas. Estas fuentes no reproducen la letra árabe correspondiente como inscripción de la placa. |
| RS | embedded | letters | Mar Rojo | Sudán | sí | Desde 2009. Código de estado en caracteres latinos para el estado del Mar Rojo. En una placa fotografiada, encima figura ب ح en árabe. |
| ب ح | embedded | letters | Mar Rojo | Sudán | sí | Desde 2009. Código de estado en árabe encima del RS en caracteres latinos, con un espacio entre las letras en la placa. |
