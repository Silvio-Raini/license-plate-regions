# Yemen (YE)

- Continente: Asia
- Registros: 33 (27 activos, 6 inactivos)
- Datos: [`YE.json`](../../data/countries/YE.json)
- Notas: [`YE.md`](../../notes/YE.md)
- Fuentes: [`YE.md`](../../sources/YE.md)

## Información adicional

# Yemen (YE)

## Sistema actual
Formato nacional desde 1993, diseño 2018. El código de gobierno 1-22 en el campo pequeño a la izquierda, el número de serie a la derecha. Ambos números están en números orientales y occidentales; La forma oriental está en el conjunto de datos, la forma occidental está en `notes`.

El formato nacional se aplica principalmente en las zonas del norte bajo el Consejo Político Supremo. Varias gobernaciones del sur y del este emiten sus propias placas. Se impugna el control; Las placas pertenecen a la República de Yemen según el derecho internacional.

## Conjunto de datos
- 22 códigos numéricos según Wikipedia, placas de licencia global y OpenVan. Los códigos 3, 4, 5, 15, 16 y 17 son `is_active: false` porque las respectivas gobernaciones prácticamente ya no utilizan el código numérico.
- Identificadores de reemplazo: Aden `عدن`/`Aden`, Taiz `تعز`, Hadramaut `حضرموت`/`H`, Schabwa `شبوة`/`W`, Marib `مأرب`/`M`, al-Mahra `المهرة`/`M`.
- `M` ocurre dos veces, para Marib y para al-Mahra.

## No registrado
- Policía, militares, gobierno, exportación, diplomáticos.
- `HP` en las placas policiales de Hadramaut: abreviatura de autoridad, no hay un segundo código civil.

## Lagunas
- La guía ROADPOL 2023 solo enumera 19 códigos en una asignación diferente (1 Sanaa, 2 Aden, 3 Taiz, etc.). Esta lista anterior contradice Wikipedia, OpenVan y las placas de licencia global y no ha sido adoptada.
- Una placa de 1987 procedente de Sanaa (República Árabe de Yemen) llevaba el nombre de la ciudad. Falta una lista completa de nombres de Yemen del Norte y del Sur antes de 1993.
- La emisión de los códigos 11, 12, 20 y 22 hoy depende del control local y no está confirmado para todas las provincias con un recibo de emisión vigente.

## Fuentes

# Fuentes YE

- https://en.wikipedia.org/wiki/Vehicle_registration_plates_of_Yemen
- https://globallicenseplates.com/en/countries/yemen/
- https://globallicenseplates.com/en/countries/yemen/region-codes/
- https://globallicenseplates.com/en/countries/yemen/special-plates/
- https://openvan.camp/en/license-plates/yemen
- https://www.olavsplates.com/yemen_slow.html
- https://commons.wikimedia.org/wiki/File:Yemen_-_License_Plate_-_Private.png
- https://kapo.tg.ch/public/upload/assets/139204/License%20Plate%20Guide%20Middle%20East%202023%20ENG%20ROADPOL.pdf

## Códigos

| Código | Posición | Tipo | Región | Región superior | Activo | Notas |
| --- | --- | --- | --- | --- | --- | --- |
| ١ | prefix | numbers | Sanaa City | Jemen | sí | Números orientales en la placa; equivalente occidental 1. capital. Formato nacional, todavía asignado en zonas con este sistema. |
| ٢ | prefix | numbers | Sanaa Governorate | Jemen | sí | Números orientales en la placa; Equivalente occidental 2. Gobernación de Sanaa. Olav confirma 2 como gobernación de Saná. |
| ٣ | prefix | numbers | Aden | Jemen | no | Números orientales en la placa; equivalente occidental 3. Código numérico. Desde 2021, Aden emite sus propias placas con عدن/Aden; el código numérico prácticamente ya no se utiliza allí. Según el derecho internacional, parte de la República del Yemen; la cuestión la lleva a cabo la administración dominada por el Consejo de Transición del Sur. |
| ٤ | prefix | numbers | Taiz | Jemen | no | Números orientales en la placa; equivalente occidental 4. Código numérico. De hecho, la policía de tránsito de Taiz emite placas de cruce con تعز en lugar del código numérico nacional. |
| ٥ | prefix | numbers | Hadhramaut | Jemen | no | Números orientales en la placa; equivalente occidental 5. Código numérico. Hadramaut emite sus propias placas con حضرموت y la letra H. |
| ٦ | prefix | numbers | Al Hudaydah | Jemen | sí | Números orientales en la placa; equivalente occidental 6. Formato nacional. |
| ٧ | prefix | numbers | Ibb | Jemen | sí | Números orientales en la placa; equivalente occidental 7. Formato nacional. |
| ٨ | prefix | numbers | Hajjah | Jemen | sí | Números orientales en la placa; equivalente occidental 8. Formato nacional. |
| ٩ | prefix | numbers | Dhamar | Jemen | sí | Números orientales en la placa; equivalente occidental 9. Formato nacional. |
| ١٠ | prefix | numbers | Saada | Jemen | sí | Dígitos orientales en la placa; equivalente occidental 10. Formato nacional. |
| ١١ | prefix | numbers | Abyan | Jemen | sí | Números orientales en la placa; Equivalente occidental 11. Formato nacional, si todavía se emite allí. |
| ١٢ | prefix | numbers | Lahij | Jemen | sí | Números orientales en la placa; Equivalente occidental 12. Formato nacional, si todavía se emite allí. |
| ١٣ | prefix | numbers | Al Bayda | Jemen | sí | Dígitos orientales en la placa; equivalente occidental 13. Formato nacional. |
| ١٤ | prefix | numbers | Al Mahwit | Jemen | sí | Dígitos orientales en la placa; equivalente occidental 14. Formato nacional. |
| ١٥ | prefix | numbers | Shabwah | Jemen | no | Números orientales en la placa; equivalente occidental 15. Código numérico. Desde febrero de 2020, nuestros propias placas con شبوة y la letra W. |
| ١٦ | prefix | numbers | Marib | Jemen | no | Números orientales en la placa; equivalente occidental 16. Código numérico. Desde 2019, placas propias con مأرب y la letra M. |
| ١٧ | prefix | numbers | Al Mahrah | Jemen | no | Números orientales en la placa; equivalente occidental 17. Código numérico. Placas propias con المهرة y la letra M. |
| ١٨ | prefix | numbers | Al Jawf | Jemen | sí | Dígitos orientales en la placa; equivalente occidental 18. Formato nacional. |
| ١٩ | prefix | numbers | Amran | Jemen | sí | Dígitos orientales en la placa; equivalente occidental 19. Formato nacional. |
| ٢٠ | prefix | numbers | Dhale | Jemen | sí | Dígitos orientales en la placa; equivalente occidental 20. Formato nacional. |
| ٢١ | prefix | numbers | Raymah | Jemen | sí | Dígitos orientales en la placa; equivalente occidental 21. Formato nacional. |
| ٢٢ | prefix | numbers | Socotra | Jemen | sí | Números orientales en la placa; equivalente occidental 22. Socotra. Formato nacional, en la medida en que todavía se emita allí. |
| عدن | prefix | letters | Aden | Jemen | sí | En las placas de Adén desde 2021, junto con la palabra inglesa Adén. Reemplaza el código numérico de la tercera emisión de la administración de Adén bajo el Consejo de Transición del Sur; según el derecho internacional, la República del Yemen. |
| Aden | prefix | letters | Aden | Jemen | sí | Nombre en inglés en las placas de Aden desde 2021. |
| تعز | embedded | letters | Taiz | Jemen | sí | En las placas de cruce de la policía de tránsito de Taiz, junto a مؤقت. Formato de salida de facto, no una nueva placa nacional. |
| حضرموت | embedded | letters | Hadhramaut | Jemen | sí | Nombre de la gobernación en las propias placas de Hadramaut. |
| H | prefix | letters | Hadhramaut | Jemen | sí | Letra en la franja izquierda de las placas de Hadramaut. El color de la franja indica la clase de vehículo. |
| شبوة | embedded | letters | Shabwah | Jemen | sí | Bajo las propias placas de Schabwa desde febrero de 2020. |
| W | prefix | letters | Shabwah | Jemen | sí | Letra en la franja izquierda de las placas de Schabwa desde febrero de 2020. |
| مأرب | embedded | letters | Marib | Jemen | sí | Sobre las propias placas de Marib desde 2019. |
| M | prefix | letters | Marib | Jemen | sí | Letra en la franja izquierda de las placas de Marib. La misma letra M también aparece en placas de al-Mahra; La distinción se hace utilizando el nombre de la gobernación. |
| المهرة | embedded | letters | Al Mahrah | Jemen | sí | Nombre de la gobernación en las propias placas de al-Mahra. |
| M | prefix | letters | Al Mahrah | Jemen | sí | Letra en la franja izquierda de las placas de Mahra. La misma letra M también aparece en las placas de Marib; La distinción se hace utilizando el nombre de la gobernación. |
