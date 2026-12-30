# Sudán (SD)

- Continente: África
- Registros: 5 (5 activos, 0 inactivos)
- Datos: [`SD.json`](../../data/countries/SD.json)
- Notas: [`SD.md`](../../notes/SD.md)
- Fuentes: [`SD.md`](../../sources/SD.md)

## Información adicional

# Sudán (SD)

## Sistema actual
Señales bilingües desde 2009. A la izquierda hay un número y el código del estado, árabe arriba y latín abajo, y el número de secuencia a la derecha. El código de estado no está al principio, por lo tanto `embedded`. El número anterior no se explica en las fuentes.

## Conjunto de datos
5 entradas, todas activas:
- `KH` y `خ`: Jartum. Documentada varias veces, Wikipedia menciona específicamente este par.
- `G`: Al Jazirah, latín en láminas de la serie de 2009.
- `RS` y `ب ح`: Estado del Mar Rojo.

## No registrado
- Gobierno, Policía, Ejército, Diplomáticos, ONU, `GOV`, `C.D.`
- Indique las abreviaturas ISO, como `SD-KH`. Estos no son códigos de escudo.

## Lagunas
- No se encontró una lista oficial completa de códigos estatales para los 18 estados. No incluido porque solo hay evidencia incierta o contradictoria:
- `NS`: Global License Plates nombra el Estado del Norte, un software de reconocimiento nombra el Río Nilo, otro sitio nombra lugares contradictorios.
- `NK`, `WK`, `WN`, `ج`, `ش`, `ش ك`, `غ ك`, `و د`: mencionado sólo como una observación de un software, sin una segunda atribución publicada.
- `ك` para Kassala: solo una página de coleccionista.
- Las letras provinciales árabes más antiguas anteriores a 2009 se describen como un sistema, pero, aparte de `خ`, no están etiquetadas. Una lista sin nombres de letras legibles, entre otros, Bahr al-Ghazal, Nilo Azul, Ecuatoria Oriental, Gezira, Jonglei, Lagos, Alto Nilo y Ecuatoria Occidental. Las provincias del sur forman parte de las SS desde 2011.
- Desde 1958, Plate Atlas proporciona códigos de letras para Jartum, el Nilo Azul y el Mar Rojo, sin los caracteres propiamente dichos.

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

## Códigos

| Código | Posición | Tipo | Región | Región superior | Activo | Notas |
| --- | --- | --- | --- | --- | --- | --- |
| KH | embedded | letters | Khartoum | Sudan | sí | Desde 2009. Código de estado latino en el campo izquierdo, debajo del árabe خ. Delante hay un número cuyo significado las fuentes no explican. |
| خ | embedded | letters | Khartoum | Sudan | sí | Desde 2009. Código de estado árabe en el campo izquierdo, encima del latín KH. Los signos más antiguos puramente árabes también llevaban خ de Jartum. |
| G | embedded | letters | Al Jazirah | Sudan | sí | Desde 2009. Código de estado latino para Al Jazirah, documentado por worldlicenseplates y Plate Atlas. La letra árabe correspondiente no se reproduce como inscripción de signo en estas fuentes. |
| RS | embedded | letters | Red Sea | Sudan | sí | Desde 2009. Código de estado latino para el estado del Mar Rojo. Un cartel fotografiado dice ب ح en árabe encima. |
| ب ح | embedded | letters | Red Sea | Sudan | sí | Desde 2009. Código de estado árabe encima del RS latino, en el letrero con espacio entre las letras. |
