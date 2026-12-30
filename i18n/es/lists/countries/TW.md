# Taiwán (TW)

- Continente: Asia
- Registros: 26 (0 activos, 26 inactivos)
- Datos: [`TW.json`](../../data/countries/TW.json)
- Notas: [`TW.md`](../../notes/TW.md)
- Fuentes: [`TW.md`](../../sources/TW.md)

## Información adicional

# Taiwán (TW)

## Sistema actual
Desde el 1 de enero de 2007, las nuevas matrículas no proporcionan información sobre la zona. El formato es uniforme en todo el país (hoy en día principalmente tres letras y cuatro números). Las oficinas de registro de Taipei, Kaohsiung, la antigua provincia de Taiwán, Kinmen y Lienchiang siguen emitiendo bloques de letras separados, pero no aparecen como topónimos en la placa. Taiwán es administrado por la República de China; la República Popular China reclama la zona.

## Conjunto de datos
Todas las entradas son históricas (`is_active: false`):
- 1921-1946: abreviatura de prefectura del período colonial japonés.
- hacia junio de 1946 a abril de 1947: marca provincial `臺` al final de la matrícula.
- 1949-1975: Códigos provinciales `15` (Taiwán), `14` (Fujian, para Kinmen y Matsu), `70` (Taipei).
- 1975-1978: `省`, `市`, `金`.
- 1984-1995: Jefes de oficina de matriculaciones.
- 1992-2006: Cabeceras `台北市`, `台灣省`, `高雄市`, `金門縣`, `連江縣`.

## No registrado
- La serie 1978-1986 era puramente numérica y no contaba con información de área.
- Los bloques de letras a partir de la serie 1992 en adelante no son códigos de región impresos; Una asignación actual completa de los bloques a las ubicaciones no está disponible como placa.
- Caracteres militares, diplomáticos y especiales (`使`, `外`, `軍`).

## Lagunas
- Los códigos de jurisdicción de dos dígitos para el período de transición 1946-1949 no están documentados.
- Si los encabezados de la serie de 1984 estaban exactamente escritos como 台北市, etc. o simplemente como el nombre de un lugar según la Wikipedia china; Las fotografías de variantes individuales no fueron examinadas individualmente.

## Fuentes

# Fuentes TW

- https://en.wikipedia.org/wiki/Vehicle_registration_plates_of_Taiwan
- https://zh.wikipedia.org/wiki/臺灣車輛牌照
- https://feature.u-car.com.tw/feature/article/43447
- https://celsior.pixnet.net/blog/posts/10035156752
- https://tdr.lib.ntu.edu.tw/retrieve/b261e356-25ce-4c71-a831-d9034f1e419f/ntu-112-2.pdf

## Códigos

| Código | Posición | Tipo | Región | Región superior | Activo | Notas |
| --- | --- | --- | --- | --- | --- | --- |
| 北 | prefix | letters | Taihoku | Taiwan | no | Histórico 1921-1946, período colonial japonés: prefectura de Taihoku (臺北州). Taiwán está bajo la administración de la República de China; la República Popular China reclama la zona. |
| 新 | prefix | letters | Shinchiku | Taiwan | no | Histórico 1921-1946, período colonial japonés: prefectura de Shinchiku (新竹州). |
| 中 | prefix | letters | Taichu | Taiwan | no | Histórico 1921-1946, período colonial japonés: prefectura de Taichū (臺中州). |
| 南 | prefix | letters | Tainan | Taiwan | no | Histórico 1921-1946, período colonial japonés: Prefectura de Tainan (臺南州). |
| 高 | prefix | letters | Takao | Taiwan | no | Histórico 1921-1946, período colonial japonés: prefectura de Takao (高雄州). |
| 花 | prefix | letters | Karenko | Taiwan | no | Histórico 1921–1946, periodo colonial japonés: distrito administrativo Karenkō (花蓮港廳). |
| 東 | prefix | letters | Taito | Taiwan | no | Histórico 1921–1946, periodo colonial japonés: distrito administrativo Taitō (臺東廳). |
| 澎 | prefix | letters | Hoko | Taiwan | no | Histórico: Condado de Hōko (澎湖廳), establecido en 1926; previamente asignado al área de responsabilidad de Takao. |
| 臺 | suffix | letters | Taiwan | Taiwan | no | Históricamente, entre junio de 1946 y abril de 1947: formato de transición 國…臺 con el carácter provincial 臺 al final (國臺字臨時號牌). A partir de 1947 se omitió el símbolo final. |
| 14 | prefix | numbers | Fujian | Taiwan | no | Histórico 1949-1975: código provincial de la República de China para Fujian, utilizado en Taiwán para Kinmen y Lienchiang (Matsu). Lienchiang continuó emitiendo el código hasta que se creó su propia oficina de registro. |
| 15 | prefix | numbers | Taiwan | Taiwan | no | Histórico 1949-1975: código provincial de la provincia de Taiwán en el sistema de numeración de la República de China. |
| 70 | prefix | numbers | Taipeh | Taiwan | no | Históricamente desde alrededor de 1969/1970 hasta 1975: el código propio de la ciudad de Taipei después de que se convirtió en ciudad municipal en 1967. |
| 省 | prefix | letters | Taiwan | Taiwan | no | Histórico 1975-1978: matrícula de la provincia de Taiwán, con línea de serie 省一 a 省卅二. |
| 市 | prefix | letters | Taipeh | Taiwan | no | Histórico 1975-1978: Matrícula de la ciudad de Taipei, con línea de serie 市一 a 市十一. |
| 金 | prefix | letters | Kinmen | Taiwan | no | Histórico 1975-1978: matrícula del condado de Kinmen. |
| 台北市 | prefix | letters | Taipeh | Taiwan | no | Históricamente, 1984-1995 como cabecera de la Oficina de Registro de la Ciudad de Taipei; 1992-2006 nuevamente como titular de la ciudad de Taipei en la serie de 1992. Desde el 1 de enero de 2007 sin información de ubicación. La ortografía de la placa era 台北市. |
| 高雄市 | prefix | letters | Kaohsiung | Taiwan | no | Históricamente 1984-1995 como jefe de la Oficina de Matriculaciones de Kaohsiung; 1992-2006 como director de la ciudad de Kaohsiung. Desde el 1 de enero de 2007 sin información de ubicación. |
| 台北所 | prefix | letters | Taipeh-Stelle | Taiwan | no | Histórico 1984-1995: Encabezado de la Oficina de Registro de Taipei para el condado de Taipei y Yilan y Hualien. |
| 新竹所 | prefix | letters | Hsinchu-Stelle | Taiwan | no | Histórico 1984-1995: Jefe de la Oficina de Matriculaciones de Hsinchu para Taoyuan, Hsinchu y Miaoli. |
| 台中所 | prefix | letters | Taichung-Stelle | Taiwan | no | Histórico 1984-1995: Jefe de la Oficina de Matriculaciones de Taichung para Taichung, Changhua y Nantou. |
| 嘉義所 | prefix | letters | Chiayi-Stelle | Taiwan | no | Histórico 1984-1995: Jefe de la Oficina de Matriculaciones de Chiayi para Yunlin, Chiayi y Tainan. |
| 高雄所 | prefix | letters | Kaohsiung-Stelle | Taiwan | no | Histórico 1984-1995: Jefe de la Oficina de Registro de Kaohsiung para el condado de Kaohsiung, así como para Pingtung, Taitung y Penghu. |
| 金門所 | prefix | letters | Kinmen | Taiwan | no | Histórico 1984-1995: cabecera de la oficina de matriculaciones de Kinmen. Kinmen se encuentra frente a la costa de Fujian y es administrado por la República de China. |
| 台灣省 | prefix | letters | Taiwan | Taiwan | no | Histórico 1992 al 31 de diciembre de 2006: cabecera de la provincia de Taiwán. Desde el 1 de enero de 2007, nuevas placas ya no indican la zona. Es posible que las placas más antiguas aún muestren la inscripción. |
| 金門縣 | prefix | letters | Kinmen | Taiwan | no | Histórico de 1992 al 31 de diciembre de 2006: encabezado del condado de Kinmen. |
| 連江縣 | prefix | letters | Lienchiang | Taiwan | no | Histórico 1992 al 31 de diciembre de 2006: Cabecera del condado de Lienchiang (Matsu). Las placas de la serie 1984-1995 no tenían cabecera en Lienchiang. |
