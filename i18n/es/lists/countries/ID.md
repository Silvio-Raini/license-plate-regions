# Indonesia (ID)

- Continente: Asia
- Registros: 1377 (1373 activos, 4 inactivos)
- Datos: [`ID.json`](../../data/countries/ID.json)
- Notas: [`ID.md`](../../notes/ID.md)
- Fuentes: [`ID.md`](../../sources/ID.md)

## Información adicional

# Indonesia (ID)

## Sistema actual
El signo tiene el área abreviada (1-2 letras) en el frente, luego el número, luego las letras de la serie. Perpol 7/2021 especifica las abreviaturas del área y su circunferencia; la asignación de las letras de la serie a Kabupaten/Kota “diatur oleh Kapolda” y no está en la regulación. Las letras de la serie se registran según las tablas de los coches indones y Wikipedia, combinados aquí.

En la mayoría de las áreas, la primera carta de serie identifica el círculo (`position: embedded`). En Jawa Tengah (G, H, K, R, AA, AD) y Sulawesi Tenggara (DT) es la última carta serie (`position: suffix`X). Ambas posiciones se presentan en Kepulauan Riau (BP).

## Conjunto de datos
- 61 abreviaturas de área actual, comprobadas contra Perpol 7/2021, la Wikipedia inglesa y para las provincias de Papua contra Korlantas o Polda Papua.
- Cartas de serie regionales y series especiales anunciadas: BM XA–XJ y XK–XZ, Semarang AAG–FAG, Balaraja VAA–VZA, VAB, VBB y XLA–XLK.
- `code` es sólo el carácter de serie, no el prefijo. El prefijo correspondiente está en `notes` porque la misma letra significa círculos diferentes bajo prefijos diferentes.
- Histórico: BR, DF, DS y BP para Belitung (1917).
- No motorizados: SB, YB, YK, KS, BS.

## No registrado
- Placas gubernamentales, militares, diplomáticas y oficiales (RI, CD, RF y similares).
- Letras seriales puras sin referencia circular.
- Ejemplos coloniales CH, SB y SOK; SB es ahora la abreviatura Becak de Surabaya, el antiguo significado no está documentado como una lista completa.

## Lagunas
- No existe una lista oficial completa de cartas de serie. detik (25/04/2024, según Daihatsu y Auto2000) difiere en muchas asignaciones, incluidas Aceh, Tapanuli, las islas Riau, Jawa Timur y las áreas de Papúa antes de 2024. Se adopta la Wikipedia indonesia, no la lista diferente.
- En la propia tabla de Wikipedia son contradictorias y por tanto omitidas: AG K y AG O, DR D, KT J y KT S.
- PG: Mamberamo Tengah y Yalimo sin letras (`-*`). PD: Asmat y Mappi sin letras.
- Las antiguas cartas PA de los distritos que se escindieron en 2024 ya no figuran en la tabla PA actual y no han sido reconstruidas.
- Perpol 7/2021 sitúa a Mojokerto y Jombang en W; Las tablas de escudo y la Wikipedia en inglés se colocan debajo de S. Se han adoptado las tablas de escudo.
- Ibu Kota Nusantara no tiene abreviatura propia en las fuentes verificadas; el área está por debajo de KT.
- No se ha confirmado por separado si Becak y las abreviaturas de transporte se volverán a publicar en 2026.

## Fuentes

# Fuentes ID

- https://id.wikipedia.org/wiki/Tanda_Nomor_Kendaraan_Bermotor_Indonesia
- https://en.wikipedia.org/wiki/Vehicle_registration_plates_of_Indonesia
- https://peraturan.bpk.go.id/Download/219644/Perpol%20No.%207%20th%202021%20ttg%20regident_lampiran.pdf
- https://korlantas.polri.go.id/kode-pelat-nomor-kendaraan-3-provinsi-di-papua-berubah/
- https://tribratanews.papua.polri.go.id/launching-nomor-registrasi-kendaraan-bermotor-di-papua-pegunungan/
- https://rri.co.id/wamena/regional/1070172/pemprov-papua-pegunungan-launching-plat-nomor-kendaraan-pg
- https://oto.detik.com/berita/d-7309433/kode-plat-nomor-belakang-kendaraan-komponen-dan-wilayahnya

## Códigos

| Código | Posición | Tipo | Región | Región superior | Activo | Notas |
| --- | --- | --- | --- | --- | --- | --- |
| BL | prefix | letters | Aceh | Indonesien | sí | Abreviatura de provincia según Perpol 7/2021 y las tablas de Wikipedia. |
| BB | prefix | letters | Sumatera Utara bagian Barat | Sumatera Utara | sí | Parte occidental, antigua residencia Tapanuli. |
| BK | prefix | letters | Sumatera Utara bagian Timur | Sumatera Utara | sí | Parte oriental que incluye Medan. |
| BA | prefix | letters | Sumatera Barat | Indonesien | sí | Abreviatura de provincia. |
| BM | prefix | letters | Riau | Indonesien | sí | Abreviatura de provincia. |
| BP | prefix | letters | Kepulauan Riau | Indonesien | sí | Abreviatura de provincia. Históricamente, BP significaba Belitung. |
| BH | prefix | letters | Jambi | Indonesien | sí | Abreviatura de provincia. |
| BG | prefix | letters | Sumatera Selatan | Indonesien | sí | Abreviatura de provincia. |
| BD | prefix | letters | Bengkulu | Indonesien | sí | Abreviatura de provincia. |
| BE | prefix | letters | Lampung | Indonesien | sí | Abreviatura de provincia. |
| BN | prefix | letters | Kepulauan Bangka Belitung | Indonesien | sí | Abreviatura de provincia. |
| A | prefix | letters | Banten | Indonesien | sí | Excluyendo la parte oriental de Kabupaten Tangerang, que pertenece a B. |
| B | prefix | letters | DKI Jakarta und Umland | Indonesien | sí | Yakarta, Kepulauan Seribu, Depok, Bekasi, así como Kota Tangerang, Tangerang Selatan y la parte oriental de Kabupaten Tangerang. |
| D | prefix | letters | Jawa Barat, Priangan Tengah | Jawa Barat | sí | Bandung, Cimahi, Kabupaten Bandung y Bandung Barat. |
| E | prefix | letters | Jawa Barat, Cirebon | Jawa Barat | sí | Cirebon, Indramayu, Majalengka y Kuningan. |
| F | prefix | letters | Jawa Barat, Bogor und Priangan Barat | Jawa Barat | sí | Bogor, Sukabumi y Cianjur. |
| T | prefix | letters | Jawa Barat, Karawang | Jawa Barat | sí | Purwakarta, Karawang y Subang. |
| Z | prefix | letters | Jawa Barat, Priangan Timur | Jawa Barat | sí | Garut, Tasikmalaya, Ciamis, Pangandaran, Banjar y Sumedang. |
| G | prefix | letters | Jawa Tengah, Pekalongan | Jawa Tengah | sí | La letra del círculo está al final de la serie. |
| H | prefix | letters | Jawa Tengah, Semarang | Jawa Tengah | sí | La letra del círculo está al final de la serie. |
| K | prefix | letters | Jawa Tengah, Pati | Jawa Tengah | sí | Pati, Kudus, Jepara, Rembang, Blora y Grobogan. La letra del círculo está al final de la serie. |
| R | prefix | letters | Jawa Tengah, Banyumas | Jawa Tengah | sí | Banyumas, Cilacap, Purbalingga y Banjarnegara. La letra del círculo está al final de la serie. |
| AA | prefix | letters | Jawa Tengah, Kedu | Jawa Tengah | sí | Magelang, Purworejo, Kebumen, Temanggung y Wonosobo. La letra del círculo está al final de la serie. |
| AD | prefix | letters | Jawa Tengah, Surakarta | Jawa Tengah | sí | Surakarta, Sukoharjo, Klaten, Boyolali, Sragen, Karanganyar y Wonogiri. La letra del círculo está al final de la serie. |
| AB | prefix | letters | Daerah Istimewa Yogyakarta | Indonesien | sí | Abreviatura de provincia. |
| L | prefix | letters | Kota Surabaya | Jawa Timur | sí | Sólo la ciudad de Surabaya. |
| M | prefix | letters | Pulau Madura | Jawa Timur | sí | Pamekasan, Bangkalan, Sampang y Sumenep. |
| N | prefix | letters | Jawa Timur, Malang | Jawa Timur | sí | Malang, Probolinggo, Pasuruan, Lumajang y Batu. |
| P | prefix | letters | Jawa Timur, Besuki | Jawa Timur | sí | Bondowoso, Situbondo, Jember y Banyuwangi. |
| S | prefix | letters | Jawa Timur, Bojonegoro | Jawa Timur | sí | Bojonegoro, Tuban, Lamongan, Mojokerto y Jombang. Perpol 7/2021 todavía nombra a Mojokerto y Jombang bajo W. |
| W | prefix | letters | Jawa Timur, Gresik und Sidoarjo | Jawa Timur | sí | Tablas de escudo actuales: Gresik y Sidoarjo. Perpol 7/2021 también incluye Mojokerto y Jombang. |
| AE | prefix | letters | Jawa Timur, Madiun | Jawa Timur | sí | Madiun, Ngawi, Matanz, Ponorogo y Pacitan. |
| AG | prefix | letters | Jawa Timur, Kediri | Jawa Timur | sí | Kediri, Blitar, Tulungagung, Nganjuk y Trenggalek. |
| DK | prefix | letters | Bali | Indonesien | sí | Abreviatura de provincia. |
| DR | prefix | letters | Pulau Lombok | Nusa Tenggara Barat | sí | Lombok incluido Mataram. |
| EA | prefix | letters | Pulau Sumbawa | Nusa Tenggara Barat | sí | Sumbawa, Sumbawa Barat, Dompu y Bima. |
| DH | prefix | letters | Pulau Timor | Nusa Tenggara Timur | sí | Timor, Red, Sabu y Kupang. |
| EB | prefix | letters | Flores, Alor und Lembata | Nusa Tenggara Timur | sí | Flores y las islas circundantes, incluidas Alor y Lembata. |
| ED | prefix | letters | Pulau Sumba | Nusa Tenggara Timur | sí | Los cuatro Kabupats en Sumba. |
| KB | prefix | letters | Kalimantan Barat | Indonesien | sí | Abreviatura provincial, sucesora de BR. |
| KH | prefix | letters | Kalimantan Tengah | Indonesien | sí | Abreviatura de provincia. |
| DA | prefix | letters | Kalimantan Selatan | Indonesien | sí | Abreviatura de provincia. |
| KT | prefix | letters | Kalimantan Timur | Indonesien | sí | Abreviatura de provincia. Ibu Kota Nusantara no tiene abreviatura propia y está ubicado en el área KT. |
| KU | prefix | letters | Kalimantan Utara | Indonesien | sí | Abreviatura de provincia. |
| DB | prefix | letters | Sulawesi Utara, Festland | Sulawesi Utara | sí | Sulawesi Utara continental. |
| DL | prefix | letters | Sulawesi Utara, Inseln | Sulawesi Utara | sí | Sangihe, Talaud y Siau Tagulandang Biaro. Perpol 7/2021 todavía nombra a la división anterior Sangihe Talaud. |
| DN | prefix | letters | Sulawesi Tengah | Indonesien | sí | Abreviatura de provincia. |
| DD | prefix | letters | Sulawesi Selatan bagian selatan | Sulawesi Selatan | sí | Makassar y el sur de la provincia. |
| DW | prefix | letters | Sulawesi Selatan bagian tengah | Sulawesi Selatan | sí | Hueso, Wajo, Soppeng y Sinjai. |
| DP | prefix | letters | Sulawesi Selatan bagian utara | Sulawesi Selatan | sí | Al norte de la provincia incluye Parepare, Palopo y Toraja. |
| DT | prefix | letters | Sulawesi Tenggara | Indonesien | sí | Abreviatura de provincia. La letra del círculo está al final de la serie. |
| DM | prefix | letters | Gorontalo | Indonesien | sí | Abreviatura de provincia. |
| DC | prefix | letters | Sulawesi Barat | Indonesien | sí | Abreviatura de provincia. |
| DE | prefix | letters | Maluku | Indonesien | sí | Abreviatura de provincia. |
| DG | prefix | letters | Maluku Utara | Indonesien | sí | Abreviatura de provincia. |
| PA | prefix | letters | Papua | Indonesien | sí | Desde las separaciones de 2024, sólo queda la provincia restante de Papúa. |
| PB | prefix | letters | Papua Barat | Indonesien | sí | Desde mayo de 2024 sin Papua Barat Daya. |
| PG | prefix | letters | Papua Pegunungan | Indonesien | sí | Desde el 24 de octubre de 2024, anteriormente PA. |
| PS | prefix | letters | Papua Selatan | Indonesien | sí | Desde julio de 2024, anteriormente PA. |
| PT | prefix | letters | Papua Tengah | Indonesien | sí | Desde agosto de 2024, anteriormente PA. |
| PY | prefix | letters | Papua Barat Daya | Indonesien | sí | Desde mayo de 2024, anteriormente PB. |
| A | embedded | letters | Kota Serang | Banten | sí | Símbolo de serie para el prefijo A. Indica el círculo al comienzo de la serie después del número. |
| B | embedded | letters | Kota Serang | Banten | sí | Símbolo de serie para el prefijo A. Indica el círculo al comienzo de la serie después del número. |
| C | embedded | letters | Kota Serang | Banten | sí | Símbolo de serie para el prefijo A. Indica el círculo al comienzo de la serie después del número. |
| D | embedded | letters | Kota Serang | Banten | sí | Símbolo de serie para el prefijo A. Indica el círculo al comienzo de la serie después del número. |
| E | embedded | letters | Kabupaten Serang | Banten | sí | Símbolo de serie para el prefijo A. Indica el círculo al comienzo de la serie después del número. |
| F | embedded | letters | Kabupaten Serang | Banten | sí | Símbolo de serie para el prefijo A. Indica el círculo al comienzo de la serie después del número. |
| G | embedded | letters | Kabupaten Serang | Banten | sí | Símbolo de serie para el prefijo A. Indica el círculo al comienzo de la serie después del número. |
| H | embedded | letters | Kabupaten Serang | Banten | sí | Símbolo de serie para el prefijo A. Indica el círculo al comienzo de la serie después del número. |
| I | embedded | letters | Kabupaten Serang | Banten | sí | Símbolo de serie para el prefijo A. Indica el círculo al comienzo de la serie después del número. Sólo usado para motos de la tabla. |
| J | embedded | letters | Kabupaten Pandeglang | Banten | sí | Símbolo de serie para el prefijo A. Indica el círculo al comienzo de la serie después del número. |
| K | embedded | letters | Kabupaten Pandeglang | Banten | sí | Símbolo de serie para el prefijo A. Indica el círculo al comienzo de la serie después del número. |
| L | embedded | letters | Kabupaten Pandeglang | Banten | sí | Símbolo de serie para el prefijo A. Indica el círculo al comienzo de la serie después del número. |
| M | embedded | letters | Kabupaten Pandeglang | Banten | sí | Símbolo de serie para el prefijo A. Indica el círculo al comienzo de la serie después del número. |
| N | embedded | letters | Kabupaten Lebak | Banten | sí | Símbolo de serie para el prefijo A. Indica el círculo al comienzo de la serie después del número. |
| O | embedded | letters | Kabupaten Lebak | Banten | sí | Símbolo de serie para el prefijo A. Indica el círculo al comienzo de la serie después del número. |
| P | embedded | letters | Kabupaten Lebak | Banten | sí | Símbolo de serie para el prefijo A. Indica el círculo al comienzo de la serie después del número. |
| Q | embedded | letters | Kabupaten Lebak | Banten | sí | Símbolo de serie para el prefijo A. Indica el círculo al comienzo de la serie después del número. |
| R | embedded | letters | Kota Cilegon | Banten | sí | Símbolo de serie para el prefijo A. Indica el círculo al comienzo de la serie después del número. |
| S | embedded | letters | Kota Cilegon | Banten | sí | Símbolo de serie para el prefijo A. Indica el círculo al comienzo de la serie después del número. |
| T | embedded | letters | Kota Cilegon | Banten | sí | Símbolo de serie para el prefijo A. Indica el círculo al comienzo de la serie después del número. |
| U | embedded | letters | Kota Cilegon | Banten | sí | Símbolo de serie para el prefijo A. Indica el círculo al comienzo de la serie después del número. |
| V | embedded | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | sí | Símbolo de serie para el prefijo A. Indica el círculo al comienzo de la serie después del número. Sólo usado para motos de la tabla. Distrito de Samsat según Wikipedia. |
| W | embedded | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | sí | Símbolo de serie para el prefijo A. Indica el círculo al comienzo de la serie después del número. Sólo usado para motos de la tabla. Distrito de Samsat según Wikipedia. |
| X | embedded | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | sí | Símbolo de serie para el prefijo A. Indica el círculo al comienzo de la serie después del número. Sólo usado para motos de la tabla. Distrito de Samsat según Wikipedia. |
| Y | embedded | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | sí | Símbolo de serie para el prefijo A. Indica el círculo al comienzo de la serie después del número. Sólo usado para motos de la tabla. Distrito de Samsat según Wikipedia. |
| Z | embedded | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | sí | Símbolo de serie para el prefijo A. Indica el círculo al comienzo de la serie después del número. Sólo usado para motos de la tabla. Distrito de Samsat según Wikipedia. |
| VAA | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | sí | Símbolo de serie para el prefijo A. Indica el círculo al final de la serie. Sólo usado para coches de la tabla. Distrito de Samsat según Wikipedia. Serie de turismos de Samsat Balaraja. |
| VAB | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | sí | Símbolo de serie para el prefijo A. Indica el círculo al final de la serie. Sólo usado para coches de la tabla. Distrito de Samsat según Wikipedia. El lapso VAB-VBB se lee cuando los dos terminan con la misma primera y última letra. |
| VBA | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | sí | Símbolo de serie para el prefijo A. Indica el círculo al final de la serie. Sólo usado para coches de la tabla. Distrito de Samsat según Wikipedia. Serie de turismos de Samsat Balaraja. |
| VBB | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | sí | Símbolo de serie para el prefijo A. Indica el círculo al final de la serie. Sólo usado para coches de la tabla. Distrito de Samsat según Wikipedia. El lapso VAB-VBB se lee cuando los dos terminan con la misma primera y última letra. |
| VCA | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | sí | Símbolo de serie para el prefijo A. Indica el círculo al final de la serie. Sólo usado para coches de la tabla. Distrito de Samsat según Wikipedia. Serie de turismos de Samsat Balaraja. |
| VDA | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | sí | Símbolo de serie para el prefijo A. Indica el círculo al final de la serie. Sólo usado para coches de la tabla. Distrito de Samsat según Wikipedia. Serie de turismos de Samsat Balaraja. |
| VEA | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | sí | Símbolo de serie para el prefijo A. Indica el círculo al final de la serie. Sólo usado para coches de la tabla. Distrito de Samsat según Wikipedia. Serie de turismos de Samsat Balaraja. |
| VFA | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | sí | Símbolo de serie para el prefijo A. Indica el círculo al final de la serie. Sólo usado para coches de la tabla. Distrito de Samsat según Wikipedia. Serie de turismos de Samsat Balaraja. |
| VGA | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | sí | Símbolo de serie para el prefijo A. Indica el círculo al final de la serie. Sólo usado para coches de la tabla. Distrito de Samsat según Wikipedia. Serie de turismos de Samsat Balaraja. |
| VHA | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | sí | Símbolo de serie para el prefijo A. Indica el círculo al final de la serie. Sólo usado para coches de la tabla. Distrito de Samsat según Wikipedia. Serie de turismos de Samsat Balaraja. |
| VIA | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | sí | Símbolo de serie para el prefijo A. Indica el círculo al final de la serie. Sólo usado para coches de la tabla. Distrito de Samsat según Wikipedia. Serie de turismos de Samsat Balaraja. |
| VJA | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | sí | Símbolo de serie para el prefijo A. Indica el círculo al final de la serie. Sólo usado para coches de la tabla. Distrito de Samsat según Wikipedia. Serie de turismos de Samsat Balaraja. |
| VKA | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | sí | Símbolo de serie para el prefijo A. Indica el círculo al final de la serie. Sólo usado para coches de la tabla. Distrito de Samsat según Wikipedia. Serie de turismos de Samsat Balaraja. |
| VLA | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | sí | Símbolo de serie para el prefijo A. Indica el círculo al final de la serie. Sólo usado para coches de la tabla. Distrito de Samsat según Wikipedia. Serie de turismos de Samsat Balaraja. |
| VMA | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | sí | Símbolo de serie para el prefijo A. Indica el círculo al final de la serie. Sólo usado para coches de la tabla. Distrito de Samsat según Wikipedia. Serie de turismos de Samsat Balaraja. |
| VNA | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | sí | Símbolo de serie para el prefijo A. Indica el círculo al final de la serie. Sólo usado para coches de la tabla. Distrito de Samsat según Wikipedia. Serie de turismos de Samsat Balaraja. |
| VOA | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | sí | Símbolo de serie para el prefijo A. Indica el círculo al final de la serie. Sólo usado para coches de la tabla. Distrito de Samsat según Wikipedia. Serie de turismos de Samsat Balaraja. |
| VPA | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | sí | Símbolo de serie para el prefijo A. Indica el círculo al final de la serie. Sólo usado para coches de la tabla. Distrito de Samsat según Wikipedia. Serie de turismos de Samsat Balaraja. |
| VQA | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | sí | Símbolo de serie para el prefijo A. Indica el círculo al final de la serie. Sólo usado para coches de la tabla. Distrito de Samsat según Wikipedia. Serie de turismos de Samsat Balaraja. |
| VRA | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | sí | Símbolo de serie para el prefijo A. Indica el círculo al final de la serie. Sólo usado para coches de la tabla. Distrito de Samsat según Wikipedia. Serie de turismos de Samsat Balaraja. |
| VSA | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | sí | Símbolo de serie para el prefijo A. Indica el círculo al final de la serie. Sólo usado para coches de la tabla. Distrito de Samsat según Wikipedia. Serie de turismos de Samsat Balaraja. |
| VTA | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | sí | Símbolo de serie para el prefijo A. Indica el círculo al final de la serie. Sólo usado para coches de la tabla. Distrito de Samsat según Wikipedia. Serie de turismos de Samsat Balaraja. |
| VUA | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | sí | Símbolo de serie para el prefijo A. Indica el círculo al final de la serie. Sólo usado para coches de la tabla. Distrito de Samsat según Wikipedia. Serie de turismos de Samsat Balaraja. |
| VVA | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | sí | Símbolo de serie para el prefijo A. Indica el círculo al final de la serie. Sólo usado para coches de la tabla. Distrito de Samsat según Wikipedia. Serie de turismos de Samsat Balaraja. |
| VWA | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | sí | Símbolo de serie para el prefijo A. Indica el círculo al final de la serie. Sólo usado para coches de la tabla. Distrito de Samsat según Wikipedia. Serie de turismos de Samsat Balaraja. |
| VXA | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | sí | Símbolo de serie para el prefijo A. Indica el círculo al final de la serie. Sólo usado para coches de la tabla. Distrito de Samsat según Wikipedia. Serie de turismos de Samsat Balaraja. |
| VYA | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | sí | Símbolo de serie para el prefijo A. Indica el círculo al final de la serie. Sólo usado para coches de la tabla. Distrito de Samsat según Wikipedia. Serie de turismos de Samsat Balaraja. |
| VZA | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | sí | Símbolo de serie para el prefijo A. Indica el círculo al final de la serie. Sólo usado para coches de la tabla. Distrito de Samsat según Wikipedia. Serie de turismos de Samsat Balaraja. |
| XLA | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | sí | Símbolo de serie para el prefijo A. Indica el círculo al final de la serie. Sólo usado para coches de la tabla. Distrito de Samsat según Wikipedia. Serie de turismos de Samsat Balaraja. |
| XLB | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | sí | Símbolo de serie para el prefijo A. Indica el círculo al final de la serie. Sólo usado para coches de la tabla. Distrito de Samsat según Wikipedia. Serie de turismos de Samsat Balaraja. |
| XLC | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | sí | Símbolo de serie para el prefijo A. Indica el círculo al final de la serie. Sólo usado para coches de la tabla. Distrito de Samsat según Wikipedia. Serie de turismos de Samsat Balaraja. |
| XLD | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | sí | Símbolo de serie para el prefijo A. Indica el círculo al final de la serie. Sólo usado para coches de la tabla. Distrito de Samsat según Wikipedia. Serie de turismos de Samsat Balaraja. |
| XLE | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | sí | Símbolo de serie para el prefijo A. Indica el círculo al final de la serie. Sólo usado para coches de la tabla. Distrito de Samsat según Wikipedia. Serie de turismos de Samsat Balaraja. |
| XLF | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | sí | Símbolo de serie para el prefijo A. Indica el círculo al final de la serie. Sólo usado para coches de la tabla. Distrito de Samsat según Wikipedia. Serie de turismos de Samsat Balaraja. |
| XLG | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | sí | Símbolo de serie para el prefijo A. Indica el círculo al final de la serie. Sólo usado para coches de la tabla. Distrito de Samsat según Wikipedia. Serie de turismos de Samsat Balaraja. |
| XLH | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | sí | Símbolo de serie para el prefijo A. Indica el círculo al final de la serie. Sólo usado para coches de la tabla. Distrito de Samsat según Wikipedia. Serie de turismos de Samsat Balaraja. |
| XLI | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | sí | Símbolo de serie para el prefijo A. Indica el círculo al final de la serie. Sólo usado para coches de la tabla. Distrito de Samsat según Wikipedia. Serie de turismos de Samsat Balaraja. |
| XLJ | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | sí | Símbolo de serie para el prefijo A. Indica el círculo al final de la serie. Sólo usado para coches de la tabla. Distrito de Samsat según Wikipedia. Serie de turismos de Samsat Balaraja. |
| XLK | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | sí | Símbolo de serie para el prefijo A. Indica el círculo al final de la serie. Sólo usado para coches de la tabla. Distrito de Samsat según Wikipedia. Serie de turismos de Samsat Balaraja. |
| A | suffix | letters | Kota Magelang | Jawa Tengah | sí | Caracteres seriales para el prefijo AA. Denota el círculo al final de la serie. |
| B | suffix | letters | Kabupaten Magelang | Jawa Tengah | sí | Caracteres seriales para el prefijo AA. Denota el círculo al final de la serie. |
| C | suffix | letters | Purworejo | Jawa Tengah | sí | Caracteres seriales para el prefijo AA. Denota el círculo al final de la serie. |
| D | suffix | letters | Kebumen | Jawa Tengah | sí | Caracteres seriales para el prefijo AA. Denota el círculo al final de la serie. |
| E | suffix | letters | Temanggung | Jawa Tengah | sí | Caracteres seriales para el prefijo AA. Denota el círculo al final de la serie. |
| F | suffix | letters | Wonosobo | Jawa Tengah | sí | Caracteres seriales para el prefijo AA. Denota el círculo al final de la serie. |
| G | suffix | letters | Kabupaten Magelang | Jawa Tengah | sí | Caracteres seriales para el prefijo AA. Denota el círculo al final de la serie. |
| H | suffix | letters | Kota Magelang | Jawa Tengah | sí | Caracteres seriales para el prefijo AA. Denota el círculo al final de la serie. |
| J | suffix | letters | Kebumen | Jawa Tengah | sí | Caracteres seriales para el prefijo AA. Denota el círculo al final de la serie. |
| K | suffix | letters | Kabupaten Magelang | Jawa Tengah | sí | Caracteres seriales para el prefijo AA. Denota el círculo al final de la serie. |
| L | suffix | letters | Purworejo | Jawa Tengah | sí | Caracteres seriales para el prefijo AA. Denota el círculo al final de la serie. |
| M | suffix | letters | Kebumen | Jawa Tengah | sí | Caracteres seriales para el prefijo AA. Denota el círculo al final de la serie. |
| N | suffix | letters | Temanggung | Jawa Tengah | sí | Caracteres seriales para el prefijo AA. Denota el círculo al final de la serie. |
| O | suffix | letters | Kabupaten Magelang | Jawa Tengah | sí | Caracteres seriales para el prefijo AA. Denota el círculo al final de la serie. |
| P | suffix | letters | Wonosobo | Jawa Tengah | sí | Caracteres seriales para el prefijo AA. Denota el círculo al final de la serie. |
| Q | suffix | letters | Purworejo | Jawa Tengah | sí | Caracteres seriales para el prefijo AA. Denota el círculo al final de la serie. |
| S | suffix | letters | Kota Magelang | Jawa Tengah | sí | Caracteres seriales para el prefijo AA. Denota el círculo al final de la serie. |
| T | suffix | letters | Kabupaten Magelang | Jawa Tengah | sí | Caracteres seriales para el prefijo AA. Denota el círculo al final de la serie. Sólo usado para motos de la tabla. |
| U | suffix | letters | Kota Magelang | Jawa Tengah | sí | Caracteres seriales para el prefijo AA. Denota el círculo al final de la serie. |
| V | suffix | letters | Purworejo | Jawa Tengah | sí | Caracteres seriales para el prefijo AA. Denota el círculo al final de la serie. |
| W | suffix | letters | Kebumen | Jawa Tengah | sí | Caracteres seriales para el prefijo AA. Denota el círculo al final de la serie. |
| Y | suffix | letters | Temanggung | Jawa Tengah | sí | Caracteres seriales para el prefijo AA. Denota el círculo al final de la serie. |
| Z | suffix | letters | Wonosobo | Jawa Tengah | sí | Caracteres seriales para el prefijo AA. Denota el círculo al final de la serie. |
| A | embedded | letters | Kota Yogyakarta | Daerah Istimewa Yogyakarta | sí | Caracteres seriales para el prefijo AB. Indica el círculo al comienzo de la serie después del número. |
| B | embedded | letters | Bantul | Daerah Istimewa Yogyakarta | sí | Caracteres seriales para el prefijo AB. Indica el círculo al comienzo de la serie después del número. |
| C | embedded | letters | Kulon Progo | Daerah Istimewa Yogyakarta | sí | Caracteres seriales para el prefijo AB. Indica el círculo al comienzo de la serie después del número. |
| D | embedded | letters | Gunungkidul | Daerah Istimewa Yogyakarta | sí | Caracteres seriales para el prefijo AB. Indica el círculo al comienzo de la serie después del número. |
| E | embedded | letters | Sleman | Daerah Istimewa Yogyakarta | sí | Caracteres seriales para el prefijo AB. Indica el círculo al comienzo de la serie después del número. |
| F | embedded | letters | Kota Yogyakarta | Daerah Istimewa Yogyakarta | sí | Caracteres seriales para el prefijo AB. Indica el círculo al comienzo de la serie después del número. |
| G | embedded | letters | Bantul | Daerah Istimewa Yogyakarta | sí | Caracteres seriales para el prefijo AB. Indica el círculo al comienzo de la serie después del número. |
| H | embedded | letters | Kota Yogyakarta | Daerah Istimewa Yogyakarta | sí | Caracteres seriales para el prefijo AB. Indica el círculo al comienzo de la serie después del número. |
| I | embedded | letters | Kota Yogyakarta | Daerah Istimewa Yogyakarta | sí | Caracteres seriales para el prefijo AB. Indica el círculo al comienzo de la serie después del número. |
| J | embedded | letters | Bantul | Daerah Istimewa Yogyakarta | sí | Caracteres seriales para el prefijo AB. Indica el círculo al comienzo de la serie después del número. |
| K | embedded | letters | Bantul | Daerah Istimewa Yogyakarta | sí | Caracteres seriales para el prefijo AB. Indica el círculo al comienzo de la serie después del número. |
| L | embedded | letters | Kulon Progo | Daerah Istimewa Yogyakarta | sí | Caracteres seriales para el prefijo AB. Indica el círculo al comienzo de la serie después del número. |
| M | embedded | letters | Gunungkidul | Daerah Istimewa Yogyakarta | sí | Caracteres seriales para el prefijo AB. Indica el círculo al comienzo de la serie después del número. |
| N | embedded | letters | Sleman | Daerah Istimewa Yogyakarta | sí | Caracteres seriales para el prefijo AB. Indica el círculo al comienzo de la serie después del número. |
| O | embedded | letters | Kulon Progo | Daerah Istimewa Yogyakarta | sí | Caracteres seriales para el prefijo AB. Indica el círculo al comienzo de la serie después del número. |
| P | embedded | letters | Kulon Progo | Daerah Istimewa Yogyakarta | sí | Caracteres seriales para el prefijo AB. Indica el círculo al comienzo de la serie después del número. |
| Q | embedded | letters | Sleman | Daerah Istimewa Yogyakarta | sí | Caracteres seriales para el prefijo AB. Indica el círculo al comienzo de la serie después del número. |
| R | embedded | letters | Gunungkidul | Daerah Istimewa Yogyakarta | sí | Caracteres seriales para el prefijo AB. Indica el círculo al comienzo de la serie después del número. |
| S | embedded | letters | Kota Yogyakarta | Daerah Istimewa Yogyakarta | sí | Caracteres seriales para el prefijo AB. Indica el círculo al comienzo de la serie después del número. Sólo usado para motos de la tabla. |
| T | embedded | letters | Bantul | Daerah Istimewa Yogyakarta | sí | Caracteres seriales para el prefijo AB. Indica el círculo al comienzo de la serie después del número. Sólo usado para motos de la tabla. |
| U | embedded | letters | Sleman | Daerah Istimewa Yogyakarta | sí | Caracteres seriales para el prefijo AB. Indica el círculo al comienzo de la serie después del número. |
| V | embedded | letters | Kulon Progo | Daerah Istimewa Yogyakarta | sí | Caracteres seriales para el prefijo AB. Indica el círculo al comienzo de la serie después del número. Sólo usado para motos de la tabla. |
| W | embedded | letters | Gunungkidul | Daerah Istimewa Yogyakarta | sí | Caracteres seriales para el prefijo AB. Indica el círculo al comienzo de la serie después del número. |
| X | embedded | letters | Sleman | Daerah Istimewa Yogyakarta | sí | Caracteres seriales para el prefijo AB. Indica el círculo al comienzo de la serie después del número. Sólo usado para motos de la tabla. |
| Y | embedded | letters | Sleman | Daerah Istimewa Yogyakarta | sí | Caracteres seriales para el prefijo AB. Indica el círculo al comienzo de la serie después del número. Sólo usado para motos de la tabla. |
| Z | embedded | letters | Sleman | Daerah Istimewa Yogyakarta | sí | Caracteres seriales para el prefijo AB. Indica el círculo al comienzo de la serie después del número. Sólo usado para motos de la tabla. |
| A | suffix | letters | Kota Surakarta | Jawa Tengah | sí | Caracteres seriales para el prefijo AD. Denota el círculo al final de la serie. |
| B | suffix | letters | Sukoharjo | Jawa Tengah | sí | Caracteres seriales para el prefijo AD. Denota el círculo al final de la serie. |
| C | suffix | letters | Klaten | Jawa Tengah | sí | Caracteres seriales para el prefijo AD. Denota el círculo al final de la serie. |
| D | suffix | letters | Boyolali | Jawa Tengah | sí | Caracteres seriales para el prefijo AD. Denota el círculo al final de la serie. |
| E | suffix | letters | Sragen | Jawa Tengah | sí | Caracteres seriales para el prefijo AD. Denota el círculo al final de la serie. |
| F | suffix | letters | Karanganyar | Jawa Tengah | sí | Caracteres seriales para el prefijo AD. Denota el círculo al final de la serie. |
| G | suffix | letters | Wonogiri | Jawa Tengah | sí | Caracteres seriales para el prefijo AD. Denota el círculo al final de la serie. |
| H | suffix | letters | Kota Surakarta | Jawa Tengah | sí | Caracteres seriales para el prefijo AD. Denota el círculo al final de la serie. |
| I | suffix | letters | Wonogiri | Jawa Tengah | sí | Caracteres seriales para el prefijo AD. Denota el círculo al final de la serie. |
| J | suffix | letters | Klaten | Jawa Tengah | sí | Caracteres seriales para el prefijo AD. Denota el círculo al final de la serie. |
| K | suffix | letters | Sukoharjo | Jawa Tengah | sí | Caracteres seriales para el prefijo AD. Denota el círculo al final de la serie. |
| L | suffix | letters | Klaten | Jawa Tengah | sí | Caracteres seriales para el prefijo AD. Denota el círculo al final de la serie. |
| M | suffix | letters | Boyolali | Jawa Tengah | sí | Caracteres seriales para el prefijo AD. Denota el círculo al final de la serie. |
| N | suffix | letters | Sragen | Jawa Tengah | sí | Caracteres seriales para el prefijo AD. Denota el círculo al final de la serie. |
| O | suffix | letters | Sukoharjo | Jawa Tengah | sí | Caracteres seriales para el prefijo AD. Denota el círculo al final de la serie. |
| P | suffix | letters | Karanganyar | Jawa Tengah | sí | Caracteres seriales para el prefijo AD. Denota el círculo al final de la serie. |
| Q | suffix | letters | Klaten | Jawa Tengah | sí | Caracteres seriales para el prefijo AD. Denota el círculo al final de la serie. |
| R | suffix | letters | Wonogiri | Jawa Tengah | sí | Caracteres seriales para el prefijo AD. Denota el círculo al final de la serie. |
| S | suffix | letters | Kota Surakarta | Jawa Tengah | sí | Caracteres seriales para el prefijo AD. Denota el círculo al final de la serie. |
| T | suffix | letters | Sukoharjo | Jawa Tengah | sí | Caracteres seriales para el prefijo AD. Denota el círculo al final de la serie. |
| U | suffix | letters | Kota Surakarta | Jawa Tengah | sí | Caracteres seriales para el prefijo AD. Denota el círculo al final de la serie. |
| V | suffix | letters | Klaten | Jawa Tengah | sí | Caracteres seriales para el prefijo AD. Denota el círculo al final de la serie. Sólo usado para motos de la tabla. |
| W | suffix | letters | Boyolali | Jawa Tengah | sí | Caracteres seriales para el prefijo AD. Denota el círculo al final de la serie. |
| Y | suffix | letters | Sragen | Jawa Tengah | sí | Caracteres seriales para el prefijo AD. Denota el círculo al final de la serie. |
| Z | suffix | letters | Karanganyar | Jawa Tengah | sí | Caracteres seriales para el prefijo AD. Denota el círculo al final de la serie. |
| A | embedded | letters | Kota Madiun | Jawa Timur | sí | Personajes de serie para el prefijo AE. Denota el círculo al principio de la serie después del número. |
| B | embedded | letters | Kota Madiun | Jawa Timur | sí | Personajes de serie para el prefijo AE. Denota el círculo al principio de la serie después del número. |
| C | embedded | letters | Kota Madiun | Jawa Timur | sí | Personajes de serie para el prefijo AE. Denota el círculo al principio de la serie después del número. |
| D | embedded | letters | Kota Madiun | Jawa Timur | sí | Personajes de serie para el prefijo AE. Denota el círculo al principio de la serie después del número. |
| E | embedded | letters | Kabupaten Madiun | Jawa Timur | sí | Personajes de serie para el prefijo AE. Denota el círculo al principio de la serie después del número. |
| F | embedded | letters | Kabupaten Madiun | Jawa Timur | sí | Personajes de serie para el prefijo AE. Denota el círculo al principio de la serie después del número. |
| G | embedded | letters | Kabupaten Madiun | Jawa Timur | sí | Personajes de serie para el prefijo AE. Denota el círculo al principio de la serie después del número. |
| H | embedded | letters | Kabupaten Madiun | Jawa Timur | sí | Personajes de serie para el prefijo AE. Denota el círculo al principio de la serie después del número. |
| I | embedded | letters | Kabupaten Madiun | Jawa Timur | sí | caracteres de serie para el prefijo AE. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| J | embedded | letters | Ngawi | Jawa Timur | sí | Personajes de serie para el prefijo AE. Denota el círculo al principio de la serie después del número. |
| K | embedded | letters | Ngawi | Jawa Timur | sí | Personajes de serie para el prefijo AE. Denota el círculo al principio de la serie después del número. |
| L | embedded | letters | Ngawi | Jawa Timur | sí | Personajes de serie para el prefijo AE. Denota el círculo al principio de la serie después del número. |
| M | embedded | letters | Ngawi | Jawa Timur | sí | Personajes de serie para el prefijo AE. Denota el círculo al principio de la serie después del número. |
| N | embedded | letters | Magetan | Jawa Timur | sí | Personajes de serie para el prefijo AE. Denota el círculo al principio de la serie después del número. |
| O | embedded | letters | Magetan | Jawa Timur | sí | Personajes de serie para el prefijo AE. Denota el círculo al principio de la serie después del número. |
| P | embedded | letters | Magetan | Jawa Timur | sí | Personajes de serie para el prefijo AE. Denota el círculo al principio de la serie después del número. |
| Q | embedded | letters | Magetan | Jawa Timur | sí | Personajes de serie para el prefijo AE. Denota el círculo al principio de la serie después del número. |
| R | embedded | letters | Magetan | Jawa Timur | sí | caracteres de serie para el prefijo AE. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| S | embedded | letters | Ponorogo | Jawa Timur | sí | Personajes de serie para el prefijo AE. Denota el círculo al principio de la serie después del número. |
| T | embedded | letters | Ponorogo | Jawa Timur | sí | Personajes de serie para el prefijo AE. Denota el círculo al principio de la serie después del número. |
| U | embedded | letters | Ponorogo | Jawa Timur | sí | Personajes de serie para el prefijo AE. Denota el círculo al principio de la serie después del número. |
| V | embedded | letters | Ponorogo | Jawa Timur | sí | Personajes de serie para el prefijo AE. Denota el círculo al principio de la serie después del número. |
| W | embedded | letters | Ponorogo | Jawa Timur | sí | caracteres de serie para el prefijo AE. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| X | embedded | letters | Pacitan | Jawa Timur | sí | Personajes de serie para el prefijo AE. Denota el círculo al principio de la serie después del número. |
| Y | embedded | letters | Pacitan | Jawa Timur | sí | Personajes de serie para el prefijo AE. Denota el círculo al principio de la serie después del número. |
| Z | embedded | letters | Pacitan | Jawa Timur | sí | Personajes de serie para el prefijo AE. Denota el círculo al principio de la serie después del número. |
| A | embedded | letters | Kota Kediri | Jawa Timur | sí | Personajes de serie para el prefijo AG. Denota el círculo al principio de la serie después del número. |
| B | embedded | letters | Kota Kediri | Jawa Timur | sí | Personajes de serie para el prefijo AG. Denota el círculo al principio de la serie después del número. |
| C | embedded | letters | Kota Kediri | Jawa Timur | sí | Personajes de serie para el prefijo AG. Denota el círculo al principio de la serie después del número. |
| D | embedded | letters | Kota Kediri | Jawa Timur | sí | Personajes de serie para el prefijo AG. Denota el círculo al principio de la serie después del número. |
| E | embedded | letters | Kabupaten Kediri | Jawa Timur | sí | Personajes de serie para el prefijo AG. Denota el círculo al principio de la serie después del número. |
| F | embedded | letters | Kabupaten Kediri | Jawa Timur | sí | Personajes de serie para el prefijo AG. Denota el círculo al principio de la serie después del número. |
| G | embedded | letters | Kabupaten Kediri | Jawa Timur | sí | Personajes de serie para el prefijo AG. Denota el círculo al principio de la serie después del número. |
| H | embedded | letters | Kabupaten Kediri | Jawa Timur | sí | Personajes de serie para el prefijo AG. Denota el círculo al principio de la serie después del número. |
| I | embedded | letters | Kabupaten Blitar | Jawa Timur | sí | Personajes de serie para el prefijo AG. Denota el círculo al principio de la serie después del número. |
| J | embedded | letters | Kabupaten Kediri | Jawa Timur | sí | caracteres de serie para el prefijo AG. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| L | embedded | letters | Kabupaten Blitar | Jawa Timur | sí | Personajes de serie para el prefijo AG. Denota el círculo al principio de la serie después del número. |
| M | embedded | letters | Kabupaten Blitar | Jawa Timur | sí | Personajes de serie para el prefijo AG. Denota el círculo al principio de la serie después del número. |
| N | embedded | letters | Kota Blitar | Jawa Timur | sí | Personajes de serie para el prefijo AG. Denota el círculo al principio de la serie después del número. |
| P | embedded | letters | Kabupaten Blitar | Jawa Timur | sí | caracteres de serie para el prefijo AG. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| Q | embedded | letters | Kota Blitar | Jawa Timur | sí | Personajes de serie para el prefijo AG. Denota el círculo al principio de la serie después del número. |
| R | embedded | letters | Tulungagung | Jawa Timur | sí | Personajes de serie para el prefijo AG. Denota el círculo al principio de la serie después del número. |
| S | embedded | letters | Tulungagung | Jawa Timur | sí | Personajes de serie para el prefijo AG. Denota el círculo al principio de la serie después del número. |
| T | embedded | letters | Tulungagung | Jawa Timur | sí | Personajes de serie para el prefijo AG. Denota el círculo al principio de la serie después del número. |
| U | embedded | letters | Nganjuk | Jawa Timur | sí | Personajes de serie para el prefijo AG. Denota el círculo al principio de la serie después del número. |
| V | embedded | letters | Nganjuk | Jawa Timur | sí | Personajes de serie para el prefijo AG. Denota el círculo al principio de la serie después del número. |
| W | embedded | letters | Nganjuk | Jawa Timur | sí | Personajes de serie para el prefijo AG. Denota el círculo al principio de la serie después del número. |
| X | embedded | letters | Nganjuk | Jawa Timur | sí | Personajes de serie para el prefijo AG. Denota el círculo al principio de la serie después del número. |
| Y | embedded | letters | Trenggalek | Jawa Timur | sí | Personajes de serie para el prefijo AG. Denota el círculo al principio de la serie después del número. |
| Z | embedded | letters | Trenggalek | Jawa Timur | sí | Personajes de serie para el prefijo AG. Denota el círculo al principio de la serie después del número. |
| B | embedded | letters | Jakarta Barat | DKI Jakarta | sí | Símbolo de serie para el prefijo B. Indica el círculo al principio de la serie después del número. |
| C | embedded | letters | Kota Tangerang, Samsat Cikokol | Banten | sí | Símbolo de serie para el prefijo B. Indica el círculo al principio de la serie después del número. Distrito de Samsat según Wikipedia. |
| D | embedded | letters | Jakarta Selatan | DKI Jakarta | sí | Símbolo de serie para el prefijo B. Indica el círculo al principio de la serie después del número. Únicamente utilizado para los coches en la tabla. |
| E | embedded | letters | Kota Depok, Samsat Depok I | Jawa Barat | sí | Símbolo de serie para el prefijo B. Indica el círculo al principio de la serie después del número. Distrito de Samsat según Wikipedia. |
| F | embedded | letters | Kabupaten Bekasi | Jawa Barat | sí | Símbolo de serie para el prefijo B. Indica el círculo al principio de la serie después del número. |
| H | embedded | letters | Jakarta Barat | DKI Jakarta | sí | Símbolo de serie para el prefijo B. Indica el círculo al principio de la serie después del número. Únicamente utilizado para los coches en la tabla. |
| J | embedded | letters | Kabupaten Tangerang, Samsat Kelapa Dua | Banten | sí | Símbolo de serie para el prefijo B. Indica el círculo al principio de la serie después del número. Distrito de Samsat según Wikipedia. |
| K | embedded | letters | Kota Bekasi | Jawa Barat | sí | Símbolo de serie para el prefijo B. Indica el círculo al principio de la serie después del número. |
| N | embedded | letters | Kota Tangerang Selatan, Samsat Serpong | Banten | sí | Símbolo de serie para el prefijo B. Indica el círculo al principio de la serie después del número. Distrito de Samsat según Wikipedia. |
| P | embedded | letters | Jakarta Pusat | DKI Jakarta | sí | Símbolo de serie para el prefijo B. Indica el círculo al principio de la serie después del número. |
| R | embedded | letters | Jakarta Timur | DKI Jakarta | sí | Símbolo de serie para el prefijo B. Indica el círculo al principio de la serie después del número. |
| S | embedded | letters | Jakarta Selatan | DKI Jakarta | sí | Símbolo de serie para el prefijo B. Indica el círculo al principio de la serie después del número. |
| T | embedded | letters | Jakarta Timur | DKI Jakarta | sí | Símbolo de serie para el prefijo B. Indica el círculo al principio de la serie después del número. |
| U | embedded | letters | Jakarta Utara | DKI Jakarta | sí | Símbolo de serie para el prefijo B. Indica el círculo al principio de la serie después del número. |
| V | embedded | letters | Kota Tangerang, Samsat Ciledug | Banten | sí | Símbolo de serie para el prefijo B. Indica el círculo al principio de la serie después del número. Distrito de Samsat según Wikipedia. |
| W | embedded | letters | Kota Tangerang Selatan, Samsat Ciputat | Banten | sí | Símbolo de serie para el prefijo B. Indica el círculo al principio de la serie después del número. Distrito de Samsat según Wikipedia. |
| Y | embedded | letters | Kabupaten Bekasi | Jawa Barat | sí | Símbolo de serie para el prefijo B. Indica el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| Z | embedded | letters | Kota Depok, Samsat Depok II | Jawa Barat | sí | Símbolo de serie para el prefijo B. Indica el círculo al principio de la serie después del número. Distrito de Samsat según Wikipedia. |
| A | embedded | letters | Kota Padang | Sumatera Barat | sí | Personajes de serie para el prefijo BA. Denota el círculo al principio de la serie después del número. |
| B | embedded | letters | Kota Padang | Sumatera Barat | sí | caracteres de serie para el prefijo BA. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| C | embedded | letters | Lima Puluh Kota | Sumatera Barat | sí | Personajes de serie para el prefijo BA. Denota el círculo al principio de la serie después del número. |
| D | embedded | letters | Pasaman | Sumatera Barat | sí | Personajes de serie para el prefijo BA. Denota el círculo al principio de la serie después del número. |
| E | embedded | letters | Tanah Datar | Sumatera Barat | sí | Personajes de serie para el prefijo BA. Denota el círculo al principio de la serie después del número. |
| F | embedded | letters | Padang Pariaman | Sumatera Barat | sí | Personajes de serie para el prefijo BA. Denota el círculo al principio de la serie después del número. |
| G | embedded | letters | Pesisir Selatan | Sumatera Barat | sí | Personajes de serie para el prefijo BA. Denota el círculo al principio de la serie después del número. |
| H | embedded | letters | Solok | Sumatera Barat | sí | Personajes de serie para el prefijo BA. Denota el círculo al principio de la serie después del número. |
| I | embedded | letters | Pesisir Selatan | Sumatera Barat | sí | Personajes de serie para el prefijo BA. Denota el círculo al principio de la serie después del número. |
| J | embedded | letters | Kota Sawahlunto | Sumatera Barat | sí | Personajes de serie para el prefijo BA. Denota el círculo al principio de la serie después del número. |
| K | embedded | letters | Sijunjung | Sumatera Barat | sí | Personajes de serie para el prefijo BA. Denota el círculo al principio de la serie después del número. |
| L | embedded | letters | Kota Bukittinggi | Sumatera Barat | sí | Personajes de serie para el prefijo BA. Denota el círculo al principio de la serie después del número. |
| M | embedded | letters | Kota Payakumbuh | Sumatera Barat | sí | Personajes de serie para el prefijo BA. Denota el círculo al principio de la serie después del número. |
| N | embedded | letters | Kota Padang Panjang | Sumatera Barat | sí | Personajes de serie para el prefijo BA. Denota el círculo al principio de la serie después del número. |
| O | embedded | letters | Kota Padang | Sumatera Barat | sí | caracteres de serie para el prefijo BA. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| P | embedded | letters | Kota Solok | Sumatera Barat | sí | Personajes de serie para el prefijo BA. Denota el círculo al principio de la serie después del número. |
| Q | embedded | letters | Kota Padang | Sumatera Barat | sí | caracteres de serie para el prefijo BA. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| S | embedded | letters | Pasaman Barat | Sumatera Barat | sí | Personajes de serie para el prefijo BA. Denota el círculo al principio de la serie después del número. |
| T | embedded | letters | Agam | Sumatera Barat | sí | Personajes de serie para el prefijo BA. Denota el círculo al principio de la serie después del número. |
| U | embedded | letters | Kepulauan Mentawai | Sumatera Barat | sí | Personajes de serie para el prefijo BA. Denota el círculo al principio de la serie después del número. |
| V | embedded | letters | Dharmasraya | Sumatera Barat | sí | Personajes de serie para el prefijo BA. Denota el círculo al principio de la serie después del número. |
| W | embedded | letters | Kota Pariaman | Sumatera Barat | sí | Personajes de serie para el prefijo BA. Denota el círculo al principio de la serie después del número. |
| X | embedded | letters | Lima Puluh Kota | Sumatera Barat | sí | Personajes de serie para el prefijo BA. Denota el círculo al principio de la serie después del número. |
| Y | embedded | letters | Solok Selatan | Sumatera Barat | sí | Personajes de serie para el prefijo BA. Denota el círculo al principio de la serie después del número. |
| Z | embedded | letters | Agam | Sumatera Barat | sí | Personajes de serie para el prefijo BA. Denota el círculo al principio de la serie después del número. |
| A | embedded | letters | Kota Sibolga | Sumatera Utara | sí | caracteres de serie para el prefijo BB. Denota el círculo al principio de la serie después del número. |
| B | embedded | letters | Tapanuli Utara | Sumatera Utara | sí | caracteres de serie para el prefijo BB. Denota el círculo al principio de la serie después del número. |
| C | embedded | letters | Samosir | Sumatera Utara | sí | caracteres de serie para el prefijo BB. Denota el círculo al principio de la serie después del número. |
| D | embedded | letters | Humbang Hasundutan | Sumatera Utara | sí | caracteres de serie para el prefijo BB. Denota el círculo al principio de la serie después del número. |
| E | embedded | letters | Toba | Sumatera Utara | sí | caracteres de serie para el prefijo BB. Denota el círculo al principio de la serie después del número. |
| F | embedded | letters | Kota Padang Sidempuan | Sumatera Utara | sí | caracteres de serie para el prefijo BB. Denota el círculo al principio de la serie después del número. |
| G | embedded | letters | Tapanuli Selatan | Sumatera Utara | sí | caracteres de serie para el prefijo BB. Denota el círculo al principio de la serie después del número. |
| H | embedded | letters | Kota Padang Sidempuan | Sumatera Utara | sí | caracteres de serie para el prefijo BB. Denota el círculo al principio de la serie después del número. |
| J | embedded | letters | Padang Lawas Utara | Sumatera Utara | sí | caracteres de serie para el prefijo BB. Denota el círculo al principio de la serie después del número. |
| K | embedded | letters | Padang Lawas | Sumatera Utara | sí | caracteres de serie para el prefijo BB. Denota el círculo al principio de la serie después del número. |
| L | embedded | letters | Kota Sibolga | Sumatera Utara | sí | caracteres de serie para el prefijo BB. Denota el círculo al principio de la serie después del número. |
| M | embedded | letters | Tapanuli Tengah | Sumatera Utara | sí | caracteres de serie para el prefijo BB. Denota el círculo al principio de la serie después del número. |
| N | embedded | letters | Kota Sibolga | Sumatera Utara | sí | caracteres de serie para el prefijo BB. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| Q | embedded | letters | Nias Utara | Sumatera Utara | sí | caracteres de serie para el prefijo BB. Denota el círculo al principio de la serie después del número. |
| R | embedded | letters | Mandailing Natal | Sumatera Utara | sí | caracteres de serie para el prefijo BB. Denota el círculo al principio de la serie después del número. |
| T | embedded | letters | Kota Gunungsitoli | Sumatera Utara | sí | caracteres de serie para el prefijo BB. Denota el círculo al principio de la serie después del número. |
| U | embedded | letters | Nias Barat | Sumatera Utara | sí | caracteres de serie para el prefijo BB. Denota el círculo al principio de la serie después del número. |
| V | embedded | letters | Nias | Sumatera Utara | sí | caracteres de serie para el prefijo BB. Denota el círculo al principio de la serie después del número. |
| W | embedded | letters | Nias Selatan | Sumatera Utara | sí | caracteres de serie para el prefijo BB. Denota el círculo al principio de la serie después del número. |
| Y | embedded | letters | Dairi | Sumatera Utara | sí | caracteres de serie para el prefijo BB. Denota el círculo al principio de la serie después del número. |
| Z | embedded | letters | Pakpak Bharat | Sumatera Utara | sí | caracteres de serie para el prefijo BB. Denota el círculo al principio de la serie después del número. |
| A | embedded | letters | Kota Bengkulu | Bengkulu | sí | caracteres de serie para el prefijo BD. Denota el círculo al principio de la serie después del número. |
| B | embedded | letters | Bengkulu Selatan | Bengkulu | sí | caracteres de serie para el prefijo BD. Denota el círculo al principio de la serie después del número. |
| C | embedded | letters | Kota Bengkulu | Bengkulu | sí | caracteres de serie para el prefijo BD. Denota el círculo al principio de la serie después del número. |
| D | embedded | letters | Bengkulu Utara | Bengkulu | sí | caracteres de serie para el prefijo BD. Denota el círculo al principio de la serie después del número. |
| E | embedded | letters | Kota Bengkulu | Bengkulu | sí | caracteres de serie para el prefijo BD. Denota el círculo al principio de la serie después del número. |
| F | embedded | letters | Rejang Lebong | Bengkulu | sí | caracteres de serie para el prefijo BD. Denota el círculo al principio de la serie después del número. |
| G | embedded | letters | Kepahiang | Bengkulu | sí | caracteres de serie para el prefijo BD. Denota el círculo al principio de la serie después del número. |
| H | embedded | letters | Lebong | Bengkulu | sí | caracteres de serie para el prefijo BD. Denota el círculo al principio de la serie después del número. |
| I | embedded | letters | Kota Bengkulu | Bengkulu | sí | caracteres de serie para el prefijo BD. Denota el círculo al principio de la serie después del número. |
| K | embedded | letters | Rejang Lebong | Bengkulu | sí | caracteres de serie para el prefijo BD. Denota el círculo al principio de la serie después del número. |
| M | embedded | letters | Bengkulu Selatan | Bengkulu | sí | caracteres de serie para el prefijo BD. Denota el círculo al principio de la serie después del número. |
| N | embedded | letters | Muko Muko | Bengkulu | sí | caracteres de serie para el prefijo BD. Denota el círculo al principio de la serie después del número. |
| P | embedded | letters | Seluma | Bengkulu | sí | caracteres de serie para el prefijo BD. Denota el círculo al principio de la serie después del número. |
| Q | embedded | letters | Bengkulu Utara | Bengkulu | sí | caracteres de serie para el prefijo BD. Denota el círculo al principio de la serie después del número. |
| R | embedded | letters | Seluma | Bengkulu | sí | caracteres de serie para el prefijo BD. Denota el círculo al principio de la serie después del número. |
| S | embedded | letters | Bengkulu Utara | Bengkulu | sí | caracteres de serie para el prefijo BD. Denota el círculo al principio de la serie después del número. |
| T | embedded | letters | Muko Muko | Bengkulu | sí | caracteres de serie para el prefijo BD. Denota el círculo al principio de la serie después del número. |
| U | embedded | letters | Kota Bengkulu | Bengkulu | sí | caracteres de serie para el prefijo BD. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| V | embedded | letters | Kota Bengkulu | Bengkulu | sí | caracteres de serie para el prefijo BD. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| W | embedded | letters | Kaur | Bengkulu | sí | caracteres de serie para el prefijo BD. Denota el círculo al principio de la serie después del número. |
| Y | embedded | letters | Bengkulu Tengah | Bengkulu | sí | caracteres de serie para el prefijo BD. Denota el círculo al principio de la serie después del número. |
| A | embedded | letters | Kota Bandar Lampung | Lampung | sí | caracteres de serie para el prefijo BE. Denota el círculo al principio de la serie después del número. |
| B | embedded | letters | Kota Bandar Lampung | Lampung | sí | caracteres de serie para el prefijo BE. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| C | embedded | letters | Kota Bandar Lampung | Lampung | sí | caracteres de serie para el prefijo BE. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| D | embedded | letters | Lampung Selatan | Lampung | sí | caracteres de serie para el prefijo BE. Denota el círculo al principio de la serie después del número. |
| E | embedded | letters | Lampung Selatan | Lampung | sí | caracteres de serie para el prefijo BE. Denota el círculo al principio de la serie después del número. |
| F | embedded | letters | Kota Metro | Lampung | sí | caracteres de serie para el prefijo BE. Denota el círculo al principio de la serie después del número. |
| G | embedded | letters | Lampung Tengah | Lampung | sí | caracteres de serie para el prefijo BE. Denota el círculo al principio de la serie después del número. |
| H | embedded | letters | Lampung Tengah | Lampung | sí | caracteres de serie para el prefijo BE. Denota el círculo al principio de la serie después del número. |
| I | embedded | letters | Lampung Tengah | Lampung | sí | caracteres de serie para el prefijo BE. Denota el círculo al principio de la serie después del número. |
| J | embedded | letters | Lampung Utara | Lampung | sí | caracteres de serie para el prefijo BE. Denota el círculo al principio de la serie después del número. |
| K | embedded | letters | Lampung Utara | Lampung | sí | caracteres de serie para el prefijo BE. Denota el círculo al principio de la serie después del número. |
| L | embedded | letters | Mesuji | Lampung | sí | caracteres de serie para el prefijo BE. Denota el círculo al principio de la serie después del número. |
| M | embedded | letters | Lampung Barat | Lampung | sí | caracteres de serie para el prefijo BE. Denota el círculo al principio de la serie después del número. |
| N | embedded | letters | Lampung Timur | Lampung | sí | caracteres de serie para el prefijo BE. Denota el círculo al principio de la serie después del número. |
| O | embedded | letters | Lampung Selatan | Lampung | sí | caracteres de serie para el prefijo BE. Denota el círculo al principio de la serie después del número. |
| P | embedded | letters | Lampung Timur | Lampung | sí | caracteres de serie para el prefijo BE. Denota el círculo al principio de la serie después del número. |
| Q | embedded | letters | Tulang Bawang Barat | Lampung | sí | caracteres de serie para el prefijo BE. Denota el círculo al principio de la serie después del número. |
| R | embedded | letters | Pesawaran | Lampung | sí | caracteres de serie para el prefijo BE. Denota el círculo al principio de la serie después del número. |
| S | embedded | letters | Tulang Bawang | Lampung | sí | caracteres de serie para el prefijo BE. Denota el círculo al principio de la serie después del número. |
| T | embedded | letters | Tulang Bawang | Lampung | sí | caracteres de serie para el prefijo BE. Denota el círculo al principio de la serie después del número. |
| U | embedded | letters | Pringsewu | Lampung | sí | caracteres de serie para el prefijo BE. Denota el círculo al principio de la serie después del número. |
| V | embedded | letters | Tanggamus | Lampung | sí | caracteres de serie para el prefijo BE. Denota el círculo al principio de la serie después del número. |
| W | embedded | letters | Way Kanan | Lampung | sí | caracteres de serie para el prefijo BE. Denota el círculo al principio de la serie después del número. |
| X | embedded | letters | Pesisir Barat | Lampung | sí | caracteres de serie para el prefijo BE. Denota el círculo al principio de la serie después del número. |
| Z | embedded | letters | Tanggamus | Lampung | sí | caracteres de serie para el prefijo BE. Denota el círculo al principio de la serie después del número. |
| A | embedded | letters | Kota Palembang | Sumatera Selatan | sí | caracteres de serie para el prefijo BG. Denota el círculo al principio de la serie después del número. |
| B | embedded | letters | Musi Banyuasin | Sumatera Selatan | sí | caracteres de serie para el prefijo BG. Denota el círculo al principio de la serie después del número. |
| C | embedded | letters | Kota Prabumulih | Sumatera Selatan | sí | caracteres de serie para el prefijo BG. Denota el círculo al principio de la serie después del número. |
| D | embedded | letters | Muara Enim | Sumatera Selatan | sí | caracteres de serie para el prefijo BG. Denota el círculo al principio de la serie después del número. |
| E | embedded | letters | Lahat | Sumatera Selatan | sí | caracteres de serie para el prefijo BG. Denota el círculo al principio de la serie después del número. |
| F | embedded | letters | Ogan Komering Ulu | Sumatera Selatan | sí | caracteres de serie para el prefijo BG. Denota el círculo al principio de la serie después del número. |
| G | embedded | letters | Musi Rawas | Sumatera Selatan | sí | caracteres de serie para el prefijo BG. Denota el círculo al principio de la serie después del número. |
| H | embedded | letters | Kota Lubuk Linggau | Sumatera Selatan | sí | caracteres de serie para el prefijo BG. Denota el círculo al principio de la serie después del número. |
| I | embedded | letters | Kota Palembang | Sumatera Selatan | sí | caracteres de serie para el prefijo BG. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| J | embedded | letters | Banyuasin | Sumatera Selatan | sí | caracteres de serie para el prefijo BG. Denota el círculo al principio de la serie después del número. |
| K | embedded | letters | Ogan Komering Ilir | Sumatera Selatan | sí | caracteres de serie para el prefijo BG. Denota el círculo al principio de la serie después del número. |
| M | embedded | letters | Kota Palembang | Sumatera Selatan | sí | caracteres de serie para el prefijo BG. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| N | embedded | letters | Kota Palembang | Sumatera Selatan | sí | caracteres de serie para el prefijo BG. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| O | embedded | letters | Kota Palembang | Sumatera Selatan | sí | caracteres de serie para el prefijo BG. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| P | embedded | letters | Penukal Abab Lematang Ilir | Sumatera Selatan | sí | caracteres de serie para el prefijo BG. Denota el círculo al principio de la serie después del número. |
| Q | embedded | letters | Musi Rawas Utara | Sumatera Selatan | sí | caracteres de serie para el prefijo BG. Denota el círculo al principio de la serie después del número. |
| R | embedded | letters | Kota Palembang | Sumatera Selatan | sí | caracteres de serie para el prefijo BG. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| S | embedded | letters | Empat Lawang | Sumatera Selatan | sí | caracteres de serie para el prefijo BG. Denota el círculo al principio de la serie después del número. |
| T | embedded | letters | Ogan Ilir | Sumatera Selatan | sí | caracteres de serie para el prefijo BG. Denota el círculo al principio de la serie después del número. |
| U | embedded | letters | Kota Palembang | Sumatera Selatan | sí | caracteres de serie para el prefijo BG. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| V | embedded | letters | Ogan Komering Ulu Selatan | Sumatera Selatan | sí | caracteres de serie para el prefijo BG. Denota el círculo al principio de la serie después del número. |
| W | embedded | letters | Kota Pagaralam | Sumatera Selatan | sí | caracteres de serie para el prefijo BG. Denota el círculo al principio de la serie después del número. |
| Y | embedded | letters | Ogan Komering Ulu Timur | Sumatera Selatan | sí | caracteres de serie para el prefijo BG. Denota el círculo al principio de la serie después del número. |
| Z | embedded | letters | Kota Palembang | Sumatera Selatan | sí | caracteres de serie para el prefijo BG. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| A | embedded | letters | Kota Jambi | Jambi | sí | Los caracteres de serie para el prefijo BH. Denota el círculo al principio de la serie después del número. |
| B | embedded | letters | Batanghari | Jambi | sí | Los caracteres de serie para el prefijo BH. Denota el círculo al principio de la serie después del número. |
| C | embedded | letters | Tebo | Jambi | sí | Los caracteres de serie para el prefijo BH. Denota el círculo al principio de la serie después del número. |
| D | embedded | letters | Kerinci | Jambi | sí | Los caracteres de serie para el prefijo BH. Denota el círculo al principio de la serie después del número. |
| E | embedded | letters | Tanjung Jabung Barat | Jambi | sí | Los caracteres de serie para el prefijo BH. Denota el círculo al principio de la serie después del número. |
| F | embedded | letters | Merangin | Jambi | sí | Los caracteres de serie para el prefijo BH. Denota el círculo al principio de la serie después del número. |
| G | embedded | letters | Muaro Jambi | Jambi | sí | Los caracteres de serie para el prefijo BH. Denota el círculo al principio de la serie después del número. |
| H | embedded | letters | Kota Jambi | Jambi | sí | Los caracteres de serie para el prefijo BH. Denota el círculo al principio de la serie después del número. |
| I | embedded | letters | Muaro Jambi | Jambi | sí | Los caracteres de serie para el prefijo BH. Denota el círculo al principio de la serie después del número. |
| J | embedded | letters | Tanjung Jabung Timur | Jambi | sí | Los caracteres de serie para el prefijo BH. Denota el círculo al principio de la serie después del número. |
| K | embedded | letters | Bungo | Jambi | sí | Los caracteres de serie para el prefijo BH. Denota el círculo al principio de la serie después del número. |
| M | embedded | letters | Kota Jambi | Jambi | sí | Los caracteres de serie para el prefijo BH. Denota el círculo al principio de la serie después del número. |
| N | embedded | letters | Kota Jambi | Jambi | sí | Los caracteres de serie para el prefijo BH. Denota el círculo al principio de la serie después del número. |
| O | embedded | letters | Tanjung Jabung Barat | Jambi | sí | Los caracteres de serie para el prefijo BH. Denota el círculo al principio de la serie después del número. |
| P | embedded | letters | Merangin | Jambi | sí | Los caracteres de serie para el prefijo BH. Denota el círculo al principio de la serie después del número. |
| Q | embedded | letters | Sarolangun | Jambi | sí | Los caracteres de serie para el prefijo BH. Denota el círculo al principio de la serie después del número. |
| R | embedded | letters | Kota Sungai Penuh | Jambi | sí | Los caracteres de serie para el prefijo BH. Denota el círculo al principio de la serie después del número. |
| S | embedded | letters | Sarolangun | Jambi | sí | Los caracteres de serie para el prefijo BH. Denota el círculo al principio de la serie después del número. |
| T | embedded | letters | Tanjung Jabung Timur | Jambi | sí | Los caracteres de serie para el prefijo BH. Denota el círculo al principio de la serie después del número. |
| U | embedded | letters | Bungo | Jambi | sí | Los caracteres de serie para el prefijo BH. Denota el círculo al principio de la serie después del número. |
| V | embedded | letters | Batanghari | Jambi | sí | Los caracteres de serie para el prefijo BH. Denota el círculo al principio de la serie después del número. |
| W | embedded | letters | Tebo | Jambi | sí | Los caracteres de serie para el prefijo BH. Denota el círculo al principio de la serie después del número. |
| X | embedded | letters | Merangin | Jambi | sí | Los caracteres de serie para el prefijo BH. Denota el círculo al principio de la serie después del número. |
| Y | embedded | letters | Kota Jambi | Jambi | sí | caracteres de serie para el prefijo BH. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| Z | embedded | letters | Kota Jambi | Jambi | sí | caracteres de serie para el prefijo BH. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| A | embedded | letters | Kota Medan | Sumatera Utara | sí | caracteres de serie para el prefijo BK. Denota el círculo al principio de la serie después del número. |
| B | embedded | letters | Kota Medan | Sumatera Utara | sí | caracteres de serie para el prefijo BK. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| C | embedded | letters | Kota Medan | Sumatera Utara | sí | caracteres de serie para el prefijo BK. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| D | embedded | letters | Kota Medan | Sumatera Utara | sí | caracteres de serie para el prefijo BK. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| E | embedded | letters | Kota Medan | Sumatera Utara | sí | caracteres de serie para el prefijo BK. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| F | embedded | letters | Kota Medan | Sumatera Utara | sí | caracteres de serie para el prefijo BK. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| G | embedded | letters | Kota Medan | Sumatera Utara | sí | caracteres de serie para el prefijo BK. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| H | embedded | letters | Kota Medan | Sumatera Utara | sí | caracteres de serie para el prefijo BK. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| I | embedded | letters | Kota Medan | Sumatera Utara | sí | caracteres de serie para el prefijo BK. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| J | embedded | letters | Labuhanbatu Utara | Sumatera Utara | sí | caracteres de serie para el prefijo BK. Denota el círculo al principio de la serie después del número. |
| K | embedded | letters | Kota Medan | Sumatera Utara | sí | caracteres de serie para el prefijo BK. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| L | embedded | letters | Kota Medan | Sumatera Utara | sí | caracteres de serie para el prefijo BK. Denota el círculo al principio de la serie después del número. |
| M | embedded | letters | Deli Serdang | Sumatera Utara | sí | caracteres de serie para el prefijo BK. Denota el círculo al principio de la serie después del número. |
| N | embedded | letters | Kota Tebing Tinggi | Sumatera Utara | sí | caracteres de serie para el prefijo BK. Denota el círculo al principio de la serie después del número. |
| O | embedded | letters | Batubara | Sumatera Utara | sí | caracteres de serie para el prefijo BK. Denota el círculo al principio de la serie después del número. |
| P | embedded | letters | Langkat | Sumatera Utara | sí | caracteres de serie para el prefijo BK. Denota el círculo al principio de la serie después del número. |
| Q | embedded | letters | Kota Tanjung Balai | Sumatera Utara | sí | caracteres de serie para el prefijo BK. Denota el círculo al principio de la serie después del número. |
| R | embedded | letters | Kota Binjai | Sumatera Utara | sí | caracteres de serie para el prefijo BK. Denota el círculo al principio de la serie después del número. |
| S | embedded | letters | Karo | Sumatera Utara | sí | caracteres de serie para el prefijo BK. Denota el círculo al principio de la serie después del número. |
| T | embedded | letters | Simalungun | Sumatera Utara | sí | caracteres de serie para el prefijo BK. Denota el círculo al principio de la serie después del número. |
| U | embedded | letters | Kota Medan | Sumatera Utara | sí | caracteres de serie para el prefijo BK. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| V | embedded | letters | Asahan | Sumatera Utara | sí | caracteres de serie para el prefijo BK. Denota el círculo al principio de la serie después del número. |
| W | embedded | letters | Kota Pematang Siantar | Sumatera Utara | sí | caracteres de serie para el prefijo BK. Denota el círculo al principio de la serie después del número. |
| X | embedded | letters | Serdang Bedagai | Sumatera Utara | sí | caracteres de serie para el prefijo BK. Denota el círculo al principio de la serie después del número. |
| Y | embedded | letters | Labuhanbatu | Sumatera Utara | sí | caracteres de serie para el prefijo BK. Denota el círculo al principio de la serie después del número. |
| Z | embedded | letters | Labuhanbatu Selatan | Sumatera Utara | sí | caracteres de serie para el prefijo BK. Denota el círculo al principio de la serie después del número. |
| A | embedded | letters | Kota Banda Aceh | Aceh | sí | caracteres de serie para el prefijo BL. Denota el círculo al principio de la serie después del número. |
| B | embedded | letters | Gayo Lues | Aceh | sí | caracteres de serie para el prefijo BL. Denota el círculo al principio de la serie después del número. |
| C | embedded | letters | Aceh Barat Daya | Aceh | sí | caracteres de serie para el prefijo BL. Denota el círculo al principio de la serie después del número. |
| D | embedded | letters | Aceh Timur | Aceh | sí | caracteres de serie para el prefijo BL. Denota el círculo al principio de la serie después del número. |
| E | embedded | letters | Aceh Barat | Aceh | sí | caracteres de serie para el prefijo BL. Denota el círculo al principio de la serie después del número. |
| F | embedded | letters | Kota Langsa | Aceh | sí | caracteres de serie para el prefijo BL. Denota el círculo al principio de la serie después del número. |
| G | embedded | letters | Aceh Tengah | Aceh | sí | caracteres de serie para el prefijo BL. Denota el círculo al principio de la serie después del número. |
| H | embedded | letters | Aceh Tenggara | Aceh | sí | caracteres de serie para el prefijo BL. Denota el círculo al principio de la serie después del número. |
| I | embedded | letters | Kota Subulussalam | Aceh | sí | caracteres de serie para el prefijo BL. Denota el círculo al principio de la serie después del número. |
| J | embedded | letters | Kota Banda Aceh | Aceh | sí | caracteres de serie para el prefijo BL. Denota el círculo al principio de la serie después del número. |
| K | embedded | letters | Aceh Utara | Aceh | sí | caracteres de serie para el prefijo BL. Denota el círculo al principio de la serie después del número. |
| L | embedded | letters | Aceh Besar | Aceh | sí | caracteres de serie para el prefijo BL. Denota el círculo al principio de la serie después del número. |
| M | embedded | letters | Kota Sabang | Aceh | sí | caracteres de serie para el prefijo BL. Denota el círculo al principio de la serie después del número. |
| N | embedded | letters | Kota Lhokseumawe | Aceh | sí | caracteres de serie para el prefijo BL. Denota el círculo al principio de la serie después del número. |
| O | embedded | letters | Pidie Jaya | Aceh | sí | caracteres de serie para el prefijo BL. Denota el círculo al principio de la serie después del número. |
| P | embedded | letters | Pidie | Aceh | sí | caracteres de serie para el prefijo BL. Denota el círculo al principio de la serie después del número. |
| Q | embedded | letters | Aceh Utara | Aceh | sí | caracteres de serie para el prefijo BL. Denota el círculo al principio de la serie después del número. |
| R | embedded | letters | Aceh Singkil | Aceh | sí | caracteres de serie para el prefijo BL. Denota el círculo al principio de la serie después del número. |
| S | embedded | letters | Simeulue | Aceh | sí | caracteres de serie para el prefijo BL. Denota el círculo al principio de la serie después del número. |
| T | embedded | letters | Aceh Selatan | Aceh | sí | caracteres de serie para el prefijo BL. Denota el círculo al principio de la serie después del número. |
| U | embedded | letters | Aceh Tamiang | Aceh | sí | caracteres de serie para el prefijo BL. Denota el círculo al principio de la serie después del número. |
| V | embedded | letters | Nagan Raya | Aceh | sí | caracteres de serie para el prefijo BL. Denota el círculo al principio de la serie después del número. |
| W | embedded | letters | Aceh Jaya | Aceh | sí | caracteres de serie para el prefijo BL. Denota el círculo al principio de la serie después del número. |
| Y | embedded | letters | Bener Meriah | Aceh | sí | caracteres de serie para el prefijo BL. Denota el círculo al principio de la serie después del número. |
| Z | embedded | letters | Bireuen | Aceh | sí | caracteres de serie para el prefijo BL. Denota el círculo al principio de la serie después del número. |
| A | embedded | letters | Kota Pekanbaru | Riau | sí | caracteres de serie para el prefijo BM. Denota el círculo al principio de la serie después del número. |
| B | embedded | letters | Indragiri Hulu | Riau | sí | caracteres de serie para el prefijo BM. Denota el círculo al principio de la serie después del número. |
| C | embedded | letters | Pelalawan | Riau | sí | caracteres de serie para el prefijo BM. Denota el círculo al principio de la serie después del número. |
| D | embedded | letters | Bengkalis | Riau | sí | caracteres de serie para el prefijo BM. Denota el círculo al principio de la serie después del número. |
| E | embedded | letters | Bengkalis | Riau | sí | caracteres de serie para el prefijo BM. Denota el círculo al principio de la serie después del número. |
| F | embedded | letters | Kampar | Riau | sí | caracteres de serie para el prefijo BM. Denota el círculo al principio de la serie después del número. |
| G | embedded | letters | Indragiri Hilir | Riau | sí | caracteres de serie para el prefijo BM. Denota el círculo al principio de la serie después del número. |
| H | embedded | letters | Kota Dumai | Riau | sí | caracteres de serie para el prefijo BM. Denota el círculo al principio de la serie después del número. |
| I | embedded | letters | Pelalawan | Riau | sí | caracteres de serie para el prefijo BM. Denota el círculo al principio de la serie después del número. |
| J | embedded | letters | Kota Pekanbaru | Riau | sí | caracteres de serie para el prefijo BM. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| K | embedded | letters | Kuantan Singingi | Riau | sí | caracteres de serie para el prefijo BM. Denota el círculo al principio de la serie después del número. |
| L | embedded | letters | Kota Pekanbaru | Riau | sí | caracteres de serie para el prefijo BM. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| M | embedded | letters | Rokan Hulu | Riau | sí | caracteres de serie para el prefijo BM. Denota el círculo al principio de la serie después del número. |
| N | embedded | letters | Kota Pekanbaru | Riau | sí | caracteres de serie para el prefijo BM. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| O | embedded | letters | Kota Pekanbaru | Riau | sí | caracteres de serie para el prefijo BM. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| P | embedded | letters | Rokan Hilir | Riau | sí | caracteres de serie para el prefijo BM. Denota el círculo al principio de la serie después del número. |
| Q | embedded | letters | Kota Pekanbaru | Riau | sí | caracteres de serie para el prefijo BM. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| R | embedded | letters | Kota Dumai | Riau | sí | caracteres de serie para el prefijo BM. Denota el círculo al principio de la serie después del número. |
| S | embedded | letters | Siak | Riau | sí | caracteres de serie para el prefijo BM. Denota el círculo al principio de la serie después del número. |
| T | embedded | letters | Kota Pekanbaru | Riau | sí | caracteres de serie para el prefijo BM. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| U | embedded | letters | Rokan Hulu | Riau | sí | caracteres de serie para el prefijo BM. Denota el círculo al principio de la serie después del número. |
| V | embedded | letters | Kota Pekanbaru | Riau | sí | caracteres de serie para el prefijo BM. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| W | embedded | letters | Rokan Hilir | Riau | sí | caracteres de serie para el prefijo BM. Denota el círculo al principio de la serie después del número. |
| XA | embedded | letters | Kepulauan Meranti | Riau | sí | caracteres de serie para el prefijo BM. Denota el círculo al principio de la serie después del número. |
| XB | embedded | letters | Kepulauan Meranti | Riau | sí | caracteres de serie para el prefijo BM. Denota el círculo al principio de la serie después del número. |
| XC | embedded | letters | Kepulauan Meranti | Riau | sí | caracteres de serie para el prefijo BM. Denota el círculo al principio de la serie después del número. |
| XD | embedded | letters | Kepulauan Meranti | Riau | sí | caracteres de serie para el prefijo BM. Denota el círculo al principio de la serie después del número. |
| XE | embedded | letters | Kepulauan Meranti | Riau | sí | caracteres de serie para el prefijo BM. Denota el círculo al principio de la serie después del número. |
| XF | embedded | letters | Kepulauan Meranti | Riau | sí | caracteres de serie para el prefijo BM. Denota el círculo al principio de la serie después del número. |
| XG | embedded | letters | Kepulauan Meranti | Riau | sí | caracteres de serie para el prefijo BM. Denota el círculo al principio de la serie después del número. |
| XH | embedded | letters | Kepulauan Meranti | Riau | sí | caracteres de serie para el prefijo BM. Denota el círculo al principio de la serie después del número. |
| XI | embedded | letters | Kepulauan Meranti | Riau | sí | caracteres de serie para el prefijo BM. Denota el círculo al principio de la serie después del número. |
| XJ | embedded | letters | Kepulauan Meranti | Riau | sí | caracteres de serie para el prefijo BM. Denota el círculo al principio de la serie después del número. |
| XK | embedded | letters | Kuantan Singingi | Riau | sí | caracteres de serie para el prefijo BM. Denota el círculo al principio de la serie después del número. |
| XL | embedded | letters | Kuantan Singingi | Riau | sí | caracteres de serie para el prefijo BM. Denota el círculo al principio de la serie después del número. |
| XM | embedded | letters | Kuantan Singingi | Riau | sí | caracteres de serie para el prefijo BM. Denota el círculo al principio de la serie después del número. |
| XN | embedded | letters | Kuantan Singingi | Riau | sí | caracteres de serie para el prefijo BM. Denota el círculo al principio de la serie después del número. |
| XO | embedded | letters | Kuantan Singingi | Riau | sí | caracteres de serie para el prefijo BM. Denota el círculo al principio de la serie después del número. |
| XP | embedded | letters | Kuantan Singingi | Riau | sí | caracteres de serie para el prefijo BM. Denota el círculo al principio de la serie después del número. |
| XQ | embedded | letters | Kuantan Singingi | Riau | sí | caracteres de serie para el prefijo BM. Denota el círculo al principio de la serie después del número. |
| XR | embedded | letters | Kuantan Singingi | Riau | sí | caracteres de serie para el prefijo BM. Denota el círculo al principio de la serie después del número. |
| XS | embedded | letters | Kuantan Singingi | Riau | sí | caracteres de serie para el prefijo BM. Denota el círculo al principio de la serie después del número. |
| XT | embedded | letters | Kuantan Singingi | Riau | sí | caracteres de serie para el prefijo BM. Denota el círculo al principio de la serie después del número. |
| XU | embedded | letters | Kuantan Singingi | Riau | sí | caracteres de serie para el prefijo BM. Denota el círculo al principio de la serie después del número. |
| XV | embedded | letters | Kuantan Singingi | Riau | sí | caracteres de serie para el prefijo BM. Denota el círculo al principio de la serie después del número. |
| XW | embedded | letters | Kuantan Singingi | Riau | sí | caracteres de serie para el prefijo BM. Denota el círculo al principio de la serie después del número. |
| XX | embedded | letters | Kuantan Singingi | Riau | sí | caracteres de serie para el prefijo BM. Denota el círculo al principio de la serie después del número. |
| XY | embedded | letters | Kuantan Singingi | Riau | sí | caracteres de serie para el prefijo BM. Denota el círculo al principio de la serie después del número. |
| XZ | embedded | letters | Kuantan Singingi | Riau | sí | caracteres de serie para el prefijo BM. Denota el círculo al principio de la serie después del número. |
| Y | embedded | letters | Siak | Riau | sí | caracteres de serie para el prefijo BM. Denota el círculo al principio de la serie después del número. |
| Z | embedded | letters | Kampar | Riau | sí | caracteres de serie para el prefijo BM. Denota el círculo al principio de la serie después del número. |
| A | embedded | letters | Kota Pangkal Pinang | Kepulauan Bangka Belitung | sí | Personajes de serie para el prefijo BN. Denota el círculo al principio de la serie después del número. |
| B | embedded | letters | Bangka | Kepulauan Bangka Belitung | sí | Personajes de serie para el prefijo BN. Denota el círculo al principio de la serie después del número. |
| C | embedded | letters | Bangka Tengah | Kepulauan Bangka Belitung | sí | Personajes de serie para el prefijo BN. Denota el círculo al principio de la serie después del número. |
| D | embedded | letters | Bangka Barat | Kepulauan Bangka Belitung | sí | Personajes de serie para el prefijo BN. Denota el círculo al principio de la serie después del número. |
| E | embedded | letters | Bangka Selatan | Kepulauan Bangka Belitung | sí | Personajes de serie para el prefijo BN. Denota el círculo al principio de la serie después del número. |
| F | embedded | letters | Belitung | Kepulauan Bangka Belitung | sí | Personajes de serie para el prefijo BN. Denota el círculo al principio de la serie después del número. |
| G | embedded | letters | Belitung Timur | Kepulauan Bangka Belitung | sí | Personajes de serie para el prefijo BN. Denota el círculo al principio de la serie después del número. |
| P | embedded | letters | Kota Pangkal Pinang | Kepulauan Bangka Belitung | sí | Personajes de serie para el prefijo BN. Denota el círculo al principio de la serie después del número. |
| Q | embedded | letters | Bangka | Kepulauan Bangka Belitung | sí | Personajes de serie para el prefijo BN. Denota el círculo al principio de la serie después del número. |
| R | embedded | letters | Bangka Barat | Kepulauan Bangka Belitung | sí | Personajes de serie para el prefijo BN. Denota el círculo al principio de la serie después del número. |
| T | embedded | letters | Bangka Tengah | Kepulauan Bangka Belitung | sí | Personajes de serie para el prefijo BN. Denota el círculo al principio de la serie después del número. |
| V | embedded | letters | Bangka Selatan | Kepulauan Bangka Belitung | sí | Personajes de serie para el prefijo BN. Denota el círculo al principio de la serie después del número. |
| W | embedded | letters | Belitung | Kepulauan Bangka Belitung | sí | Personajes de serie para el prefijo BN. Denota el círculo al principio de la serie después del número. |
| X | embedded | letters | Belitung Timur | Kepulauan Bangka Belitung | sí | Personajes de serie para el prefijo BN. Denota el círculo al principio de la serie después del número. |
| A | embedded | letters | Kota Tanjung Pinang | Kepulauan Riau | sí | caracteres de serie para el prefijo BP. Denota el círculo al principio de la serie después del número. |
| B | embedded | letters | Bintan | Kepulauan Riau | sí | caracteres de serie para el prefijo BP. Denota el círculo al principio de la serie después del número. |
| C | embedded | letters | Kota Batam | Kepulauan Riau | sí | caracteres de serie para el prefijo BP. Denota el círculo al principio de la serie después del número. |
| D | embedded | letters | Kota Batam | Kepulauan Riau | sí | caracteres de serie para el prefijo BP. Denota el círculo al principio de la serie después del número. |
| E | embedded | letters | Kota Batam | Kepulauan Riau | sí | caracteres de serie para el prefijo BP. Denota el círculo al principio de la serie después del número. |
| F | embedded | letters | Kota Batam | Kepulauan Riau | sí | caracteres de serie para el prefijo BP. Denota el círculo al principio de la serie después del número. |
| G | embedded | letters | Kota Batam | Kepulauan Riau | sí | caracteres de serie para el prefijo BP. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| H | embedded | letters | Kota Batam | Kepulauan Riau | sí | caracteres de serie para el prefijo BP. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| I | embedded | letters | Kota Batam | Kepulauan Riau | sí | caracteres de serie para el prefijo BP. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| J | embedded | letters | Kota Batam | Kepulauan Riau | sí | caracteres de serie para el prefijo BP. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| K | embedded | letters | Karimun | Kepulauan Riau | sí | caracteres de serie para el prefijo BP. Denota el círculo al principio de la serie después del número. |
| L | embedded | letters | Lingga | Kepulauan Riau | sí | caracteres de serie para el prefijo BP. Denota el círculo al principio de la serie después del número. |
| M | embedded | letters | Kota Batam | Kepulauan Riau | sí | caracteres de serie para el prefijo BP. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| N | embedded | letters | Natuna | Kepulauan Riau | sí | caracteres de serie para el prefijo BP. Denota el círculo al principio de la serie después del número. |
| O | embedded | letters | Kota Batam | Kepulauan Riau | sí | caracteres de serie para el prefijo BP. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| P | embedded | letters | Kota Tanjung Pinang | Kepulauan Riau | sí | caracteres de serie para el prefijo BP. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| Q | embedded | letters | Kota Batam | Kepulauan Riau | sí | caracteres de serie para el prefijo BP. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| R | embedded | letters | Kota Batam | Kepulauan Riau | sí | caracteres de serie para el prefijo BP. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| S | embedded | letters | Kepulauan Anambas | Kepulauan Riau | sí | caracteres de serie para el prefijo BP. Denota el círculo al principio de la serie después del número. |
| T | embedded | letters | Kota Tanjung Pinang | Kepulauan Riau | sí | caracteres de serie para el prefijo BP. Denota el círculo al principio de la serie después del número. |
| U | embedded | letters | Kota Batam | Kepulauan Riau | sí | caracteres de serie para el prefijo BP. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| V | embedded | letters | Kota Batam | Kepulauan Riau | sí | caracteres de serie para el prefijo BP. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| W | embedded | letters | Kota Tanjung Pinang | Kepulauan Riau | sí | caracteres de serie para el prefijo BP. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| X | embedded | letters | Kota Batam | Kepulauan Riau | sí | caracteres de serie para el prefijo BP. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| B | suffix | letters | Bintan | Kepulauan Riau | sí | caracteres de serie para el prefijo BP. Denota el círculo al final de la serie. |
| K | suffix | letters | Karimun | Kepulauan Riau | sí | caracteres de serie para el prefijo BP. Denota el círculo al final de la serie. |
| P | suffix | letters | Kota Tanjung Pinang | Kepulauan Riau | sí | caracteres de serie para el prefijo BP. Denota el círculo al final de la serie. Únicamente utilizado para motocicletas en la mesa. |
| T | suffix | letters | Kota Tanjung Pinang | Kepulauan Riau | sí | caracteres de serie para el prefijo BP. Denota el círculo al final de la serie. Únicamente utilizado para motocicletas en la mesa. |
| W | suffix | letters | Kota Tanjung Pinang | Kepulauan Riau | sí | caracteres de serie para el prefijo BP. Denota el círculo al final de la serie. Únicamente utilizado para motocicletas en la mesa. |
| Z | suffix | letters | Kota Batam | Kepulauan Riau | sí | caracteres de serie para el prefijo BP. Denota el círculo al final de la serie. Únicamente utilizado para motocicletas en la mesa. |
| A | embedded | letters | Kota Bandung | Jawa Barat | sí | Símbolo de serie para el prefijo D. Denota el círculo al principio de la serie después del número. |
| B | embedded | letters | Kota Bandung | Jawa Barat | sí | Símbolo de serie para el prefijo D. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| C | embedded | letters | Kota Bandung | Jawa Barat | sí | Símbolo de serie para el prefijo D. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| D | embedded | letters | Kota Bandung | Jawa Barat | sí | Símbolo de serie para el prefijo D. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| E | embedded | letters | Kota Bandung | Jawa Barat | sí | Símbolo de serie para el prefijo D. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| F | embedded | letters | Kota Bandung | Jawa Barat | sí | Símbolo de serie para el prefijo D. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| G | embedded | letters | Kota Bandung | Jawa Barat | sí | Símbolo de serie para el prefijo D. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| H | embedded | letters | Kota Bandung | Jawa Barat | sí | Símbolo de serie para el prefijo D. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| I | embedded | letters | Kota Bandung | Jawa Barat | sí | Símbolo de serie para el prefijo D. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| J | embedded | letters | Kota Bandung | Jawa Barat | sí | Símbolo de serie para el prefijo D. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| K | embedded | letters | Kota Bandung | Jawa Barat | sí | Símbolo de serie para el prefijo D. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| L | embedded | letters | Kota Bandung | Jawa Barat | sí | Símbolo de serie para el prefijo D. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| M | embedded | letters | Kota Bandung | Jawa Barat | sí | Símbolo de serie para el prefijo D. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| N | embedded | letters | Kota Bandung | Jawa Barat | sí | Símbolo de serie para el prefijo D. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| O | embedded | letters | Kota Bandung | Jawa Barat | sí | Símbolo de serie para el prefijo D. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| P | embedded | letters | Kota Bandung | Jawa Barat | sí | Símbolo de serie para el prefijo D. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| Q | embedded | letters | Kota Bandung | Jawa Barat | sí | Símbolo de serie para el prefijo D. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| R | embedded | letters | Kota Bandung | Jawa Barat | sí | Símbolo de serie para el prefijo D. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| S | embedded | letters | Kota Cimahi | Jawa Barat | sí | Símbolo de serie para el prefijo D. Denota el círculo al principio de la serie después del número. |
| T | embedded | letters | Kota Cimahi | Jawa Barat | sí | Símbolo de serie para el prefijo D. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| U | embedded | letters | Bandung Barat | Jawa Barat | sí | Símbolo de serie para el prefijo D. Denota el círculo al principio de la serie después del número. |
| V | embedded | letters | Kabupaten Bandung | Jawa Barat | sí | Símbolo de serie para el prefijo D. Denota el círculo al principio de la serie después del número. |
| W | embedded | letters | Kabupaten Bandung | Jawa Barat | sí | Símbolo de serie para el prefijo D. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| X | embedded | letters | Bandung Barat | Jawa Barat | sí | Símbolo de serie para el prefijo D. Denota el círculo al principio de la serie después del número. |
| Y | embedded | letters | Kabupaten Bandung | Jawa Barat | sí | Símbolo de serie para el prefijo D. Denota el círculo al principio de la serie después del número. |
| Z | embedded | letters | Kabupaten Bandung | Jawa Barat | sí | Símbolo de serie para el prefijo D. Denota el círculo al principio de la serie después del número. |
| A | embedded | letters | Kota Banjarmasin | Kalimantan Selatan | sí | caracteres de serie para el prefijo DA. Denota el círculo al principio de la serie después del número. |
| B | embedded | letters | Banjar | Kalimantan Selatan | sí | caracteres de serie para el prefijo DA. Denota el círculo al principio de la serie después del número. |
| C | embedded | letters | Kota Banjarmasin | Kalimantan Selatan | sí | caracteres de serie para el prefijo DA. Denota el círculo al principio de la serie después del número. |
| D | embedded | letters | Hulu Sungai Selatan | Kalimantan Selatan | sí | caracteres de serie para el prefijo DA. Denota el círculo al principio de la serie después del número. |
| E | embedded | letters | Hulu Sungai Tengah | Kalimantan Selatan | sí | caracteres de serie para el prefijo DA. Denota el círculo al principio de la serie después del número. |
| F | embedded | letters | Hulu Sungai Utara | Kalimantan Selatan | sí | caracteres de serie para el prefijo DA. Denota el círculo al principio de la serie después del número. |
| G | embedded | letters | Kota Baru | Kalimantan Selatan | sí | caracteres de serie para el prefijo DA. Denota el círculo al principio de la serie después del número. |
| H | embedded | letters | Tabalong | Kalimantan Selatan | sí | caracteres de serie para el prefijo DA. Denota el círculo al principio de la serie después del número. |
| I | embedded | letters | Kota Banjarmasin | Kalimantan Selatan | sí | caracteres de serie para el prefijo DA. Denota el círculo al principio de la serie después del número. |
| J | embedded | letters | Kota Banjarmasin | Kalimantan Selatan | sí | caracteres de serie para el prefijo DA. Denota el círculo al principio de la serie después del número. |
| K | embedded | letters | Tapin | Kalimantan Selatan | sí | caracteres de serie para el prefijo DA. Denota el círculo al principio de la serie después del número. |
| L | embedded | letters | Tanah Laut | Kalimantan Selatan | sí | caracteres de serie para el prefijo DA. Denota el círculo al principio de la serie después del número. |
| M | embedded | letters | Barito Kuala | Kalimantan Selatan | sí | caracteres de serie para el prefijo DA. Denota el círculo al principio de la serie después del número. |
| N | embedded | letters | Kota Banjarmasin | Kalimantan Selatan | sí | caracteres de serie para el prefijo DA. Denota el círculo al principio de la serie después del número. |
| O | embedded | letters | Banjar | Kalimantan Selatan | sí | caracteres de serie para el prefijo DA. Denota el círculo al principio de la serie después del número. |
| P | embedded | letters | Kota Banjarbaru | Kalimantan Selatan | sí | caracteres de serie para el prefijo DA. Denota el círculo al principio de la serie después del número. |
| Q | embedded | letters | Banjar | Kalimantan Selatan | sí | caracteres de serie para el prefijo DA. Denota el círculo al principio de la serie después del número. |
| R | embedded | letters | Kota Banjarbaru | Kalimantan Selatan | sí | caracteres de serie para el prefijo DA. Denota el círculo al principio de la serie después del número. |
| S | embedded | letters | Kota Banjarmasin | Kalimantan Selatan | sí | caracteres de serie para el prefijo DA. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| U | embedded | letters | Tabalong | Kalimantan Selatan | sí | caracteres de serie para el prefijo DA. Denota el círculo al principio de la serie después del número. |
| V | embedded | letters | Kota Banjarmasin | Kalimantan Selatan | sí | caracteres de serie para el prefijo DA. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| W | embedded | letters | Kota Banjarbaru | Kalimantan Selatan | sí | caracteres de serie para el prefijo DA. Denota el círculo al principio de la serie después del número. |
| Y | embedded | letters | Balangan | Kalimantan Selatan | sí | caracteres de serie para el prefijo DA. Denota el círculo al principio de la serie después del número. |
| Z | embedded | letters | Tanah Bumbu | Kalimantan Selatan | sí | caracteres de serie para el prefijo DA. Denota el círculo al principio de la serie después del número. |
| A | embedded | letters | Kota Manado | Sulawesi Utara | sí | Serial characters to prefix DB. Denota el círculo al principio de la serie después del número. |
| B | embedded | letters | Minahasa | Sulawesi Utara | sí | Serial characters to prefix DB. Denota el círculo al principio de la serie después del número. |
| C | embedded | letters | Kota Bitung | Sulawesi Utara | sí | Serial characters to prefix DB. Denota el círculo al principio de la serie después del número. |
| D | embedded | letters | Bolaang Mongondow | Sulawesi Utara | sí | Serial characters to prefix DB. Denota el círculo al principio de la serie después del número. |
| E | embedded | letters | Minahasa Selatan | Sulawesi Utara | sí | Serial characters to prefix DB. Denota el círculo al principio de la serie después del número. |
| F | embedded | letters | Minahasa Utara | Sulawesi Utara | sí | Serial characters to prefix DB. Denota el círculo al principio de la serie después del número. |
| G | embedded | letters | Kota Tomohon | Sulawesi Utara | sí | Serial characters to prefix DB. Denota el círculo al principio de la serie después del número. |
| H | embedded | letters | Bolaang Mongondow Utara | Sulawesi Utara | sí | Serial characters to prefix DB. Denota el círculo al principio de la serie después del número. |
| J | embedded | letters | Minahasa Tenggara | Sulawesi Utara | sí | Serial characters to prefix DB. Denota el círculo al principio de la serie después del número. |
| K | embedded | letters | Kota Kotamobagu | Sulawesi Utara | sí | Serial characters to prefix DB. Denota el círculo al principio de la serie después del número. |
| L | embedded | letters | Kota Manado | Sulawesi Utara | sí | Serial characters to prefix DB. Denota el círculo al principio de la serie después del número. |
| M | embedded | letters | Kota Manado | Sulawesi Utara | sí | Serial characters to prefix DB. Denota el círculo al principio de la serie después del número. |
| N | embedded | letters | Bolaang Mongondow Timur | Sulawesi Utara | sí | Serial characters to prefix DB. Denota el círculo al principio de la serie después del número. |
| O | embedded | letters | Kota Bitung | Sulawesi Utara | sí | Serial characters to prefix DB. Denota el círculo al principio de la serie después del número. |
| P | embedded | letters | Bolaang Mongondow Selatan | Sulawesi Utara | sí | Serial characters to prefix DB. Denota el círculo al principio de la serie después del número. |
| Q | embedded | letters | Minahasa | Sulawesi Utara | sí | Serial characters to prefix DB. Denota el círculo al principio de la serie después del número. |
| R | embedded | letters | Kota Manado | Sulawesi Utara | sí | Serial characters to prefix DB. Denota el círculo al principio de la serie después del número. |
| T | embedded | letters | Kota Manado | Sulawesi Utara | sí | caracteres de serie para prefijo DB. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| V | embedded | letters | Kota Manado | Sulawesi Utara | sí | caracteres de serie para prefijo DB. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| W | embedded | letters | Minahasa Utara | Sulawesi Utara | sí | Serial characters to prefix DB. Denota el círculo al principio de la serie después del número. |
| A | embedded | letters | Mamuju | Sulawesi Barat | sí | Personajes de serie para el prefijo DC. Denota el círculo al principio de la serie después del número. |
| B | embedded | letters | Majene | Sulawesi Barat | sí | Personajes de serie para el prefijo DC. Denota el círculo al principio de la serie después del número. |
| C | embedded | letters | Polewali Mandar | Sulawesi Barat | sí | Personajes de serie para el prefijo DC. Denota el círculo al principio de la serie después del número. |
| D | embedded | letters | Mamasa | Sulawesi Barat | sí | Personajes de serie para el prefijo DC. Denota el círculo al principio de la serie después del número. |
| E | embedded | letters | Pasangkayu | Sulawesi Barat | sí | Personajes de serie para el prefijo DC. Denota el círculo al principio de la serie después del número. |
| F | embedded | letters | Mamuju Tengah | Sulawesi Barat | sí | Personajes de serie para el prefijo DC. Denota el círculo al principio de la serie después del número. |
| G | embedded | letters | Mamuju | Sulawesi Barat | sí | Personajes de serie para el prefijo DC. Denota el círculo al principio de la serie después del número. |
| L | embedded | letters | Mamuju | Sulawesi Barat | sí | Personajes de serie para el prefijo DC. Denota el círculo al principio de la serie después del número. |
| N | embedded | letters | Polewali Mandar | Sulawesi Barat | sí | Personajes de serie para el prefijo DC. Denota el círculo al principio de la serie después del número. |
| P | embedded | letters | Mamuju | Sulawesi Barat | sí | Personajes de serie para el prefijo DC. Denota el círculo al principio de la serie después del número. |
| Q | embedded | letters | Majene | Sulawesi Barat | sí | Personajes de serie para el prefijo DC. Denota el círculo al principio de la serie después del número. |
| X | embedded | letters | Pasangkayu | Sulawesi Barat | sí | Personajes de serie para el prefijo DC. Denota el círculo al principio de la serie después del número. |
| A | embedded | letters | Kota Makassar | Sulawesi Selatan | sí | caracteres de serie para el prefijo DD. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| B | embedded | letters | Gowa | Sulawesi Selatan | sí | Los caracteres de serie para el prefijo DD. Denota el círculo al principio de la serie después del número. |
| C | embedded | letters | Takalar | Sulawesi Selatan | sí | Los caracteres de serie para el prefijo DD. Denota el círculo al principio de la serie después del número. |
| D | embedded | letters | Maros | Sulawesi Selatan | sí | Los caracteres de serie para el prefijo DD. Denota el círculo al principio de la serie después del número. |
| E | embedded | letters | Pangkajene dan Kepulauan | Sulawesi Selatan | sí | Los caracteres de serie para el prefijo DD. Denota el círculo al principio de la serie después del número. |
| F | embedded | letters | Bantaeng | Sulawesi Selatan | sí | Los caracteres de serie para el prefijo DD. Denota el círculo al principio de la serie después del número. |
| G | embedded | letters | Jeneponto | Sulawesi Selatan | sí | Los caracteres de serie para el prefijo DD. Denota el círculo al principio de la serie después del número. |
| H | embedded | letters | Bulukumba | Sulawesi Selatan | sí | Los caracteres de serie para el prefijo DD. Denota el círculo al principio de la serie después del número. |
| I | embedded | letters | Kota Makassar | Sulawesi Selatan | sí | caracteres de serie para el prefijo DD. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| J | embedded | letters | Selayar | Sulawesi Selatan | sí | Los caracteres de serie para el prefijo DD. Denota el círculo al principio de la serie después del número. |
| K | embedded | letters | Kota Makassar | Sulawesi Selatan | sí | caracteres de serie para el prefijo DD. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| L | embedded | letters | Gowa | Sulawesi Selatan | sí | Los caracteres de serie para el prefijo DD. Denota el círculo al principio de la serie después del número. |
| M | embedded | letters | Kota Makassar | Sulawesi Selatan | sí | caracteres de serie para el prefijo DD. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| N | embedded | letters | Gowa | Sulawesi Selatan | sí | Los caracteres de serie para el prefijo DD. Denota el círculo al principio de la serie después del número. |
| O | embedded | letters | Kota Makassar | Sulawesi Selatan | sí | caracteres de serie para el prefijo DD. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| P | embedded | letters | Takalar | Sulawesi Selatan | sí | Los caracteres de serie para el prefijo DD. Denota el círculo al principio de la serie después del número. |
| Q | embedded | letters | Kota Makassar | Sulawesi Selatan | sí | caracteres de serie para el prefijo DD. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| R | embedded | letters | Kota Makassar | Sulawesi Selatan | sí | caracteres de serie para el prefijo DD. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| S | embedded | letters | Kota Makassar | Sulawesi Selatan | sí | caracteres de serie para el prefijo DD. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| T | embedded | letters | Maros | Sulawesi Selatan | sí | Los caracteres de serie para el prefijo DD. Denota el círculo al principio de la serie después del número. |
| U | embedded | letters | Kota Makassar | Sulawesi Selatan | sí | caracteres de serie para el prefijo DD. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| V | embedded | letters | Kota Makassar | Sulawesi Selatan | sí | caracteres de serie para el prefijo DD. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| W | embedded | letters | Pangkajene dan Kepulauan | Sulawesi Selatan | sí | Los caracteres de serie para el prefijo DD. Denota el círculo al principio de la serie después del número. |
| X | embedded | letters | Kota Makassar | Sulawesi Selatan | sí | Los caracteres de serie para el prefijo DD. Denota el círculo al principio de la serie después del número. |
| Y | embedded | letters | Gowa | Sulawesi Selatan | sí | Los caracteres de serie para el prefijo DD. Denota el círculo al principio de la serie después del número. |
| Z | embedded | letters | Bulukumba | Sulawesi Selatan | sí | Los caracteres de serie para el prefijo DD. Denota el círculo al principio de la serie después del número. |
| A | embedded | letters | Kota Ambon | Maluku | sí | Personajes de serie para el prefijo DE. Denota el círculo al principio de la serie después del número. |
| B | embedded | letters | Maluku Tengah | Maluku | sí | Personajes de serie para el prefijo DE. Denota el círculo al principio de la serie después del número. |
| C | embedded | letters | Maluku Tenggara | Maluku | sí | Personajes de serie para el prefijo DE. Denota el círculo al principio de la serie después del número. |
| D | embedded | letters | Buru | Maluku | sí | Personajes de serie para el prefijo DE. Denota el círculo al principio de la serie después del número. |
| E | embedded | letters | Kepulauan Tanimbar | Maluku | sí | Personajes de serie para el prefijo DE. Denota el círculo al principio de la serie después del número. |
| F | embedded | letters | Kepulauan Aru | Maluku | sí | Personajes de serie para el prefijo DE. Denota el círculo al principio de la serie después del número. |
| G | embedded | letters | Seram Bagian Barat | Maluku | sí | Personajes de serie para el prefijo DE. Denota el círculo al principio de la serie después del número. |
| H | embedded | letters | Seram Bagian Timur | Maluku | sí | Personajes de serie para el prefijo DE. Denota el círculo al principio de la serie después del número. |
| I | embedded | letters | Kota Tual | Maluku | sí | Personajes de serie para el prefijo DE. Denota el círculo al principio de la serie después del número. |
| J | embedded | letters | Maluku Barat Daya | Maluku | sí | Personajes de serie para el prefijo DE. Denota el círculo al principio de la serie después del número. |
| K | embedded | letters | Buru Selatan | Maluku | sí | Personajes de serie para el prefijo DE. Denota el círculo al principio de la serie después del número. |
| L | embedded | letters | Kota Ambon | Maluku | sí | Personajes de serie para el prefijo DE. Denota el círculo al principio de la serie después del número. |
| N | embedded | letters | Kota Ambon | Maluku | sí | Personajes de serie para el prefijo DE. Denota el círculo al principio de la serie después del número. |
| O | embedded | letters | Seram Bagian Barat | Maluku | sí | Personajes de serie para el prefijo DE. Denota el círculo al principio de la serie después del número. |
| A | embedded | letters | Kota Ternate | Maluku Utara | sí | caracteres de serie para el prefijo DG. Denota el círculo al principio de la serie después del número. |
| B | embedded | letters | Kota Tidore Kepulauan | Maluku Utara | sí | caracteres de serie para el prefijo DG. Denota el círculo al principio de la serie después del número. |
| H | embedded | letters | Pulau Taliabu | Maluku Utara | sí | caracteres de serie para el prefijo DG. Denota el círculo al principio de la serie después del número. |
| J | embedded | letters | Pulau Morotai | Maluku Utara | sí | caracteres de serie para el prefijo DG. Denota el círculo al principio de la serie después del número. |
| K | embedded | letters | Kota Ternate | Maluku Utara | sí | caracteres de serie para el prefijo DG. Denota el círculo al principio de la serie después del número. |
| L | embedded | letters | Kota Tidore Kepulauan | Maluku Utara | sí | caracteres de serie para el prefijo DG. Denota el círculo al principio de la serie después del número. |
| M | embedded | letters | Halmahera Barat | Maluku Utara | sí | caracteres de serie para el prefijo DG. Denota el círculo al principio de la serie después del número. |
| N | embedded | letters | Halmahera Utara | Maluku Utara | sí | caracteres de serie para el prefijo DG. Denota el círculo al principio de la serie después del número. |
| P | embedded | letters | Halmahera Selatan | Maluku Utara | sí | caracteres de serie para el prefijo DG. Denota el círculo al principio de la serie después del número. |
| Q | embedded | letters | Kota Ternate | Maluku Utara | sí | caracteres de serie para el prefijo DG. Denota el círculo al principio de la serie después del número. |
| R | embedded | letters | Kepulauan Sula | Maluku Utara | sí | caracteres de serie para el prefijo DG. Denota el círculo al principio de la serie después del número. |
| S | embedded | letters | Halmahera Tengah | Maluku Utara | sí | caracteres de serie para el prefijo DG. Denota el círculo al principio de la serie después del número. |
| T | embedded | letters | Halmahera Timur | Maluku Utara | sí | caracteres de serie para el prefijo DG. Denota el círculo al principio de la serie después del número. |
| A | embedded | letters | Kota Kupang | Nusa Tenggara Timur | sí | Personajes de serie para el prefijo DH. Denota el círculo al principio de la serie después del número. |
| B | embedded | letters | Kupang | Nusa Tenggara Timur | sí | Personajes de serie para el prefijo DH. Denota el círculo al principio de la serie después del número. |
| C | embedded | letters | Timor Tengah Selatan | Nusa Tenggara Timur | sí | Personajes de serie para el prefijo DH. Denota el círculo al principio de la serie después del número. |
| D | embedded | letters | Timor Tengah Utara | Nusa Tenggara Timur | sí | Personajes de serie para el prefijo DH. Denota el círculo al principio de la serie después del número. |
| E | embedded | letters | Belu | Nusa Tenggara Timur | sí | Personajes de serie para el prefijo DH. Denota el círculo al principio de la serie después del número. |
| F | embedded | letters | Sabu Raijua | Nusa Tenggara Timur | sí | Personajes de serie para el prefijo DH. Denota el círculo al principio de la serie después del número. |
| G | embedded | letters | Rote Ndao | Nusa Tenggara Timur | sí | Personajes de serie para el prefijo DH. Denota el círculo al principio de la serie después del número. |
| H | embedded | letters | Kota Kupang | Nusa Tenggara Timur | sí | Personajes de serie para el prefijo DH. Denota el círculo al principio de la serie después del número. |
| J | embedded | letters | Malaka | Nusa Tenggara Timur | sí | Personajes de serie para el prefijo DH. Denota el círculo al principio de la serie después del número. |
| K | embedded | letters | Kota Kupang | Nusa Tenggara Timur | sí | Personajes de serie para el prefijo DH. Denota el círculo al principio de la serie después del número. |
| L | embedded | letters | Kupang | Nusa Tenggara Timur | sí | Personajes de serie para el prefijo DH. Denota el círculo al principio de la serie después del número. |
| M | embedded | letters | Timor Tengah Utara | Nusa Tenggara Timur | sí | Personajes de serie para el prefijo DH. Denota el círculo al principio de la serie después del número. |
| N | embedded | letters | Kupang | Nusa Tenggara Timur | sí | Personajes de serie para el prefijo DH. Denota el círculo al principio de la serie después del número. |
| T | embedded | letters | Belu | Nusa Tenggara Timur | sí | Personajes de serie para el prefijo DH. Denota el círculo al principio de la serie después del número. |
| A | embedded | letters | Kota Denpasar | Bali | sí | Personajes de serie para el prefijo DK. Denota el círculo al principio de la serie después del número. |
| B | embedded | letters | Kota Denpasar | Bali | sí | caracteres de serie para el prefijo DK. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| C | embedded | letters | Kota Denpasar | Bali | sí | caracteres de serie para el prefijo DK. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| D | embedded | letters | Kota Denpasar | Bali | sí | caracteres de serie para el prefijo DK. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| E | embedded | letters | Kota Denpasar | Bali | sí | caracteres de serie para el prefijo DK. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| F | embedded | letters | Badung | Bali | sí | Personajes de serie para el prefijo DK. Denota el círculo al principio de la serie después del número. |
| G | embedded | letters | Tabanan | Bali | sí | Personajes de serie para el prefijo DK. Denota el círculo al principio de la serie después del número. |
| H | embedded | letters | Tabanan | Bali | sí | Personajes de serie para el prefijo DK. Denota el círculo al principio de la serie después del número. |
| I | embedded | letters | Kota Denpasar | Bali | sí | caracteres de serie para el prefijo DK. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| J | embedded | letters | Badung | Bali | sí | Personajes de serie para el prefijo DK. Denota el círculo al principio de la serie después del número. |
| K | embedded | letters | Gianyar | Bali | sí | Personajes de serie para el prefijo DK. Denota el círculo al principio de la serie después del número. |
| L | embedded | letters | Gianyar | Bali | sí | caracteres de serie para el prefijo DK. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| M | embedded | letters | Klungkung | Bali | sí | Personajes de serie para el prefijo DK. Denota el círculo al principio de la serie después del número. |
| N | embedded | letters | Klungkung | Bali | sí | Personajes de serie para el prefijo DK. Denota el círculo al principio de la serie después del número. |
| O | embedded | letters | Badung | Bali | sí | caracteres de serie para el prefijo DK. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| P | embedded | letters | Bangli | Bali | sí | Personajes de serie para el prefijo DK. Denota el círculo al principio de la serie después del número. |
| Q | embedded | letters | Badung | Bali | sí | caracteres de serie para el prefijo DK. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| R | embedded | letters | Bangli | Bali | sí | Personajes de serie para el prefijo DK. Denota el círculo al principio de la serie después del número. |
| S | embedded | letters | Karangasem | Bali | sí | Personajes de serie para el prefijo DK. Denota el círculo al principio de la serie después del número. |
| T | embedded | letters | Karangasem | Bali | sí | Personajes de serie para el prefijo DK. Denota el círculo al principio de la serie después del número. |
| U | embedded | letters | Buleleng | Bali | sí | Personajes de serie para el prefijo DK. Denota el círculo al principio de la serie después del número. |
| V | embedded | letters | Buleleng | Bali | sí | Personajes de serie para el prefijo DK. Denota el círculo al principio de la serie después del número. |
| W | embedded | letters | Jembrana | Bali | sí | Personajes de serie para el prefijo DK. Denota el círculo al principio de la serie después del número. |
| X | embedded | letters | Kota Denpasar | Bali | sí | caracteres de serie para el prefijo DK. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| Z | embedded | letters | Jembrana | Bali | sí | Personajes de serie para el prefijo DK. Denota el círculo al principio de la serie después del número. |
| A | embedded | letters | Kepulauan Sangihe | Sulawesi Utara | sí | caracteres de serie para el prefijo DL. Denota el círculo al principio de la serie después del número. |
| B | embedded | letters | Kepulauan Talaud | Sulawesi Utara | sí | caracteres de serie para el prefijo DL. Denota el círculo al principio de la serie después del número. |
| C | embedded | letters | Kepulauan Siau Tagulandang Biaro | Sulawesi Utara | sí | caracteres de serie para el prefijo DL. Denota el círculo al principio de la serie después del número. |
| A | embedded | letters | Kota Gorontalo | Gorontalo | sí | Símbolo de serie para el prefijo DM. Indica el círculo al principio de la serie después del número. |
| B | embedded | letters | Gorontalo | Gorontalo | sí | Símbolo de serie para el prefijo DM. Indica el círculo al principio de la serie después del número. |
| C | embedded | letters | Boalemo | Gorontalo | sí | Símbolo de serie para el prefijo DM. Indica el círculo al principio de la serie después del número. |
| D | embedded | letters | Pohuwato | Gorontalo | sí | Símbolo de serie para el prefijo DM. Indica el círculo al principio de la serie después del número. |
| E | embedded | letters | Bone Bolango | Gorontalo | sí | Símbolo de serie para el prefijo DM. Indica el círculo al principio de la serie después del número. |
| F | embedded | letters | Gorontalo Utara | Gorontalo | sí | Símbolo de serie para el prefijo DM. Indica el círculo al principio de la serie después del número. |
| H | embedded | letters | Gorontalo | Gorontalo | sí | Símbolo de serie para el prefijo DM. Indica el círculo al principio de la serie después del número. |
| J | embedded | letters | Kota Gorontalo | Gorontalo | sí | Símbolo de serie para el prefijo DM. Indica el círculo al principio de la serie después del número. |
| R | embedded | letters | Kota Gorontalo | Gorontalo | sí | Símbolo de serie para el prefijo DM. Indica el círculo al principio de la serie después del número. |
| S | embedded | letters | Kota Gorontalo | Gorontalo | sí | Símbolo de serie para el prefijo DM. Indica el círculo al principio de la serie después del número. |
| X | embedded | letters | Kota Gorontalo | Gorontalo | sí | Símbolo de serie para el prefijo DM. Indica el círculo al principio de la serie después del número. |
| A | embedded | letters | Kota Palu | Sulawesi Tengah | sí | caracteres de serie para el prefijo DN. Denota el círculo al principio de la serie después del número. |
| B | embedded | letters | Donggala | Sulawesi Tengah | sí | caracteres de serie para el prefijo DN. Denota el círculo al principio de la serie después del número. |
| C | embedded | letters | Banggai | Sulawesi Tengah | sí | caracteres de serie para el prefijo DN. Denota el círculo al principio de la serie después del número. |
| D | embedded | letters | Toli-Toli | Sulawesi Tengah | sí | caracteres de serie para el prefijo DN. Denota el círculo al principio de la serie después del número. |
| E | embedded | letters | Poso | Sulawesi Tengah | sí | caracteres de serie para el prefijo DN. Denota el círculo al principio de la serie después del número. |
| F | embedded | letters | Buol | Sulawesi Tengah | sí | caracteres de serie para el prefijo DN. Denota el círculo al principio de la serie después del número. |
| G | embedded | letters | Morowali | Sulawesi Tengah | sí | caracteres de serie para el prefijo DN. Denota el círculo al principio de la serie después del número. |
| H | embedded | letters | Banggai Kepulauan | Sulawesi Tengah | sí | caracteres de serie para el prefijo DN. Denota el círculo al principio de la serie después del número. |
| I | embedded | letters | Kota Palu | Sulawesi Tengah | sí | caracteres de serie para el prefijo DN. Denota el círculo al principio de la serie después del número. |
| J | embedded | letters | Donggala | Sulawesi Tengah | sí | caracteres de serie para el prefijo DN. Denota el círculo al principio de la serie después del número. |
| K | embedded | letters | Parigi Moutong | Sulawesi Tengah | sí | caracteres de serie para el prefijo DN. Denota el círculo al principio de la serie después del número. |
| L | embedded | letters | Tojo Una-Una | Sulawesi Tengah | sí | caracteres de serie para el prefijo DN. Denota el círculo al principio de la serie después del número. |
| M | embedded | letters | Sigi | Sulawesi Tengah | sí | caracteres de serie para el prefijo DN. Denota el círculo al principio de la serie después del número. |
| N | embedded | letters | Kota Palu | Sulawesi Tengah | sí | caracteres de serie para el prefijo DN. Denota el círculo al principio de la serie después del número. |
| P | embedded | letters | Parigi Moutong | Sulawesi Tengah | sí | caracteres de serie para el prefijo DN. Denota el círculo al principio de la serie después del número. |
| Q | embedded | letters | Banggai Laut | Sulawesi Tengah | sí | caracteres de serie para el prefijo DN. Denota el círculo al principio de la serie después del número. |
| R | embedded | letters | Banggai | Sulawesi Tengah | sí | caracteres de serie para el prefijo DN. Denota el círculo al principio de la serie después del número. |
| U | embedded | letters | Morowali Utara | Sulawesi Tengah | sí | caracteres de serie para el prefijo DN. Denota el círculo al principio de la serie después del número. |
| V | embedded | letters | Kota Palu | Sulawesi Tengah | sí | caracteres de serie para el prefijo DN. Denota el círculo al principio de la serie después del número. |
| Y | embedded | letters | Kota Palu | Sulawesi Tengah | sí | caracteres de serie para el prefijo DN. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| A | embedded | letters | Kota Parepare | Sulawesi Selatan | sí | caracteres de serie para el prefijo DP. Denota el círculo al principio de la serie después del número. |
| B | embedded | letters | Barru | Sulawesi Selatan | sí | caracteres de serie para el prefijo DP. Denota el círculo al principio de la serie después del número. |
| C | embedded | letters | Sidenreng Rappang | Sulawesi Selatan | sí | caracteres de serie para el prefijo DP. Denota el círculo al principio de la serie después del número. |
| D | embedded | letters | Pinrang | Sulawesi Selatan | sí | caracteres de serie para el prefijo DP. Denota el círculo al principio de la serie después del número. |
| E | embedded | letters | Kota Palopo | Sulawesi Selatan | sí | caracteres de serie para el prefijo DP. Denota el círculo al principio de la serie después del número. |
| F | embedded | letters | Luwu | Sulawesi Selatan | sí | caracteres de serie para el prefijo DP. Denota el círculo al principio de la serie después del número. |
| G | embedded | letters | Luwu Timur | Sulawesi Selatan | sí | caracteres de serie para el prefijo DP. Denota el círculo al principio de la serie después del número. |
| H | embedded | letters | Luwu Utara | Sulawesi Selatan | sí | caracteres de serie para el prefijo DP. Denota el círculo al principio de la serie después del número. |
| J | embedded | letters | Tana Toraja | Sulawesi Selatan | sí | caracteres de serie para el prefijo DP. Denota el círculo al principio de la serie después del número. |
| K | embedded | letters | Toraja Utara | Sulawesi Selatan | sí | caracteres de serie para el prefijo DP. Denota el círculo al principio de la serie después del número. |
| L | embedded | letters | Kota Parepare | Sulawesi Selatan | sí | caracteres de serie para el prefijo DP. Denota el círculo al principio de la serie después del número. |
| M | embedded | letters | Kota Parepare | Sulawesi Selatan | sí | caracteres de serie para el prefijo DP. Denota el círculo al principio de la serie después del número. |
| N | embedded | letters | Enrekang | Sulawesi Selatan | sí | caracteres de serie para el prefijo DP. Denota el círculo al principio de la serie después del número. |
| O | embedded | letters | Barru | Sulawesi Selatan | sí | caracteres de serie para el prefijo DP. Denota el círculo al principio de la serie después del número. |
| P | embedded | letters | Sidenreng Rappang | Sulawesi Selatan | sí | caracteres de serie para el prefijo DP. Denota el círculo al principio de la serie después del número. |
| Q | embedded | letters | Sidenreng Rappang | Sulawesi Selatan | sí | caracteres de serie para el prefijo DP. Denota el círculo al principio de la serie después del número. |
| R | embedded | letters | Pinrang | Sulawesi Selatan | sí | caracteres de serie para el prefijo DP. Denota el círculo al principio de la serie después del número. |
| S | embedded | letters | Pinrang | Sulawesi Selatan | sí | caracteres de serie para el prefijo DP. Denota el círculo al principio de la serie después del número. |
| T | embedded | letters | Kota Palopo | Sulawesi Selatan | sí | caracteres de serie para el prefijo DP. Denota el círculo al principio de la serie después del número. |
| U | embedded | letters | Luwu | Sulawesi Selatan | sí | caracteres de serie para el prefijo DP. Denota el círculo al principio de la serie después del número. |
| V | embedded | letters | Luwu Timur | Sulawesi Selatan | sí | caracteres de serie para el prefijo DP. Denota el círculo al principio de la serie después del número. |
| W | embedded | letters | Luwu Utara | Sulawesi Selatan | sí | caracteres de serie para el prefijo DP. Denota el círculo al principio de la serie después del número. |
| X | embedded | letters | Enrekang | Sulawesi Selatan | sí | caracteres de serie para el prefijo DP. Denota el círculo al principio de la serie después del número. |
| Y | embedded | letters | Tana Toraja | Sulawesi Selatan | sí | caracteres de serie para el prefijo DP. Denota el círculo al principio de la serie después del número. |
| Z | embedded | letters | Toraja Utara | Sulawesi Selatan | sí | caracteres de serie para el prefijo DP. Denota el círculo al principio de la serie después del número. |
| A | embedded | letters | Kota Mataram | Nusa Tenggara Barat | sí | Personaje de serie al prefijo DR. Indica el círculo al principio de la serie después del número. |
| B | embedded | letters | Kota Mataram | Nusa Tenggara Barat | sí | Personaje de serie al prefijo DR. Indica el círculo al principio de la serie después del número. |
| C | embedded | letters | Kota Mataram | Nusa Tenggara Barat | sí | Personaje de serie al prefijo DR. Indica el círculo al principio de la serie después del número. |
| E | embedded | letters | Kota Mataram | Nusa Tenggara Barat | sí | Personaje de serie al prefijo DR. Indica el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| F | embedded | letters | Kota Mataram | Nusa Tenggara Barat | sí | Personaje de serie al prefijo DR. Indica el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| G | embedded | letters | Lombok Utara | Nusa Tenggara Barat | sí | Personaje de serie al prefijo DR. Indica el círculo al principio de la serie después del número. |
| H | embedded | letters | Lombok Barat | Nusa Tenggara Barat | sí | Personaje de serie al prefijo DR. Indica el círculo al principio de la serie después del número. |
| J | embedded | letters | Lombok Barat | Nusa Tenggara Barat | sí | Personaje de serie al prefijo DR. Indica el círculo al principio de la serie después del número. |
| K | embedded | letters | Lombok Barat | Nusa Tenggara Barat | sí | Personaje de serie al prefijo DR. Indica el círculo al principio de la serie después del número. |
| L | embedded | letters | Lombok Timur | Nusa Tenggara Barat | sí | Personaje de serie al prefijo DR. Indica el círculo al principio de la serie después del número. |
| M | embedded | letters | Lombok Utara | Nusa Tenggara Barat | sí | Personaje de serie al prefijo DR. Indica el círculo al principio de la serie después del número. |
| N | embedded | letters | Kota Mataram | Nusa Tenggara Barat | sí | Personaje de serie al prefijo DR. Indica el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| O | embedded | letters | Kota Mataram | Nusa Tenggara Barat | sí | Personaje de serie al prefijo DR. Indica el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| P | embedded | letters | Kota Mataram | Nusa Tenggara Barat | sí | Personaje de serie al prefijo DR. Indica el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| Q | embedded | letters | Lombok Timur | Nusa Tenggara Barat | sí | Personaje de serie al prefijo DR. Indica el círculo al principio de la serie después del número. |
| R | embedded | letters | Kota Mataram | Nusa Tenggara Barat | sí | Personaje de serie al prefijo DR. Indica el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| S | embedded | letters | Lombok Tengah | Nusa Tenggara Barat | sí | Personaje de serie al prefijo DR. Indica el círculo al principio de la serie después del número. |
| T | embedded | letters | Lombok Barat | Nusa Tenggara Barat | sí | Personaje de serie al prefijo DR. Indica el círculo al principio de la serie después del número. |
| U | embedded | letters | Lombok Tengah | Nusa Tenggara Barat | sí | Personaje de serie al prefijo DR. Indica el círculo al principio de la serie después del número. |
| V | embedded | letters | Lombok Tengah | Nusa Tenggara Barat | sí | Personaje de serie al prefijo DR. Indica el círculo al principio de la serie después del número. |
| W | embedded | letters | Lombok Barat | Nusa Tenggara Barat | sí | Personaje de serie al prefijo DR. Indica el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| X | embedded | letters | Kota Mataram | Nusa Tenggara Barat | sí | Personaje de serie al prefijo DR. Indica el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| Y | embedded | letters | Lombok Timur | Nusa Tenggara Barat | sí | Personaje de serie al prefijo DR. Indica el círculo al principio de la serie después del número. |
| Z | embedded | letters | Lombok Tengah | Nusa Tenggara Barat | sí | Personaje de serie al prefijo DR. Indica el círculo al principio de la serie después del número. |
| A | suffix | letters | Konawe | Sulawesi Tenggara | sí | Los caracteres de serie para el prefijo DT. Denota el círculo al final de la serie. |
| B | suffix | letters | Kolaka | Sulawesi Tenggara | sí | Los caracteres de serie para el prefijo DT. Denota el círculo al final de la serie. |
| C | suffix | letters | Buton | Sulawesi Tenggara | sí | Los caracteres de serie para el prefijo DT. Denota el círculo al final de la serie. |
| D | suffix | letters | Muna | Sulawesi Tenggara | sí | Los caracteres de serie para el prefijo DT. Denota el círculo al final de la serie. |
| E | suffix | letters | Kota Kendari | Sulawesi Tenggara | sí | Los caracteres de serie para el prefijo DT. Denota el círculo al final de la serie. |
| F | suffix | letters | Kota Kendari | Sulawesi Tenggara | sí | Los caracteres de serie para el prefijo DT. Denota el círculo al final de la serie. |
| G | suffix | letters | Kota Baubau | Sulawesi Tenggara | sí | Los caracteres de serie para el prefijo DT. Denota el círculo al final de la serie. |
| H | suffix | letters | Konawe Selatan | Sulawesi Tenggara | sí | Los caracteres de serie para el prefijo DT. Denota el círculo al final de la serie. |
| I | suffix | letters | Kota Kendari | Sulawesi Tenggara | sí | Los caracteres de serie para el prefijo DT. Denota el círculo al final de la serie. |
| J | suffix | letters | Kolaka Utara | Sulawesi Tenggara | sí | Los caracteres de serie para el prefijo DT. Denota el círculo al final de la serie. |
| K | suffix | letters | Bombana | Sulawesi Tenggara | sí | Los caracteres de serie para el prefijo DT. Denota el círculo al final de la serie. |
| L | suffix | letters | Wakatobi | Sulawesi Tenggara | sí | Los caracteres de serie para el prefijo DT. Denota el círculo al final de la serie. |
| M | suffix | letters | Konawe Utara | Sulawesi Tenggara | sí | Los caracteres de serie para el prefijo DT. Denota el círculo al final de la serie. |
| N | suffix | letters | Buton Utara | Sulawesi Tenggara | sí | Los caracteres de serie para el prefijo DT. Denota el círculo al final de la serie. |
| O | suffix | letters | Konawe Kepulauan | Sulawesi Tenggara | sí | Los caracteres de serie para el prefijo DT. Denota el círculo al final de la serie. |
| R | suffix | letters | Muna Barat | Sulawesi Tenggara | sí | Los caracteres de serie para el prefijo DT. Denota el círculo al final de la serie. |
| T | suffix | letters | Kolaka Timur | Sulawesi Tenggara | sí | Los caracteres de serie para el prefijo DT. Denota el círculo al final de la serie. |
| W | suffix | letters | Buton Selatan | Sulawesi Tenggara | sí | Los caracteres de serie para el prefijo DT. Denota el círculo al final de la serie. |
| Y | suffix | letters | Buton Tengah | Sulawesi Tenggara | sí | Los caracteres de serie para el prefijo DT. Denota el círculo al final de la serie. |
| A | embedded | letters | Bone | Sulawesi Selatan | sí | Personajes de serie para el prefijo DW. Denota el círculo al principio de la serie después del número. |
| B | embedded | letters | Wajo | Sulawesi Selatan | sí | Personajes de serie para el prefijo DW. Denota el círculo al principio de la serie después del número. |
| C | embedded | letters | Soppeng | Sulawesi Selatan | sí | Personajes de serie para el prefijo DW. Denota el círculo al principio de la serie después del número. |
| D | embedded | letters | Sinjai | Sulawesi Selatan | sí | Personajes de serie para el prefijo DW. Denota el círculo al principio de la serie después del número. |
| E | embedded | letters | Bone | Sulawesi Selatan | sí | Personajes de serie para el prefijo DW. Denota el círculo al principio de la serie después del número. |
| F | embedded | letters | Bone | Sulawesi Selatan | sí | Personajes de serie para el prefijo DW. Denota el círculo al principio de la serie después del número. |
| G | embedded | letters | Bone | Sulawesi Selatan | sí | Personajes de serie para el prefijo DW. Denota el círculo al principio de la serie después del número. |
| H | embedded | letters | Bone | Sulawesi Selatan | sí | caracteres de serie para el prefijo DW. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| L | embedded | letters | Wajo | Sulawesi Selatan | sí | Personajes de serie para el prefijo DW. Denota el círculo al principio de la serie después del número. |
| M | embedded | letters | Wajo | Sulawesi Selatan | sí | Personajes de serie para el prefijo DW. Denota el círculo al principio de la serie después del número. |
| N | embedded | letters | Wajo | Sulawesi Selatan | sí | Personajes de serie para el prefijo DW. Denota el círculo al principio de la serie después del número. |
| O | embedded | letters | Wajo | Sulawesi Selatan | sí | caracteres de serie para el prefijo DW. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| P | embedded | letters | Wajo | Sulawesi Selatan | sí | caracteres de serie para el prefijo DW. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| Q | embedded | letters | Soppeng | Sulawesi Selatan | sí | Personajes de serie para el prefijo DW. Denota el círculo al principio de la serie después del número. |
| V | embedded | letters | Sinjai | Sulawesi Selatan | sí | Personajes de serie para el prefijo DW. Denota el círculo al principio de la serie después del número. |
| Y | embedded | letters | Soppeng | Sulawesi Selatan | sí | Personajes de serie para el prefijo DW. Denota el círculo al principio de la serie después del número. |
| Z | embedded | letters | Sinjai | Sulawesi Selatan | sí | Personajes de serie para el prefijo DW. Denota el círculo al principio de la serie después del número. |
| A | embedded | letters | Kota Cirebon | Jawa Barat | sí | Símbolo de serie para el prefijo E. Denota el círculo al principio de la serie después del número. |
| B | embedded | letters | Kota Cirebon | Jawa Barat | sí | Símbolo de serie para el prefijo E. Denota el círculo al principio de la serie después del número. |
| C | embedded | letters | Kota Cirebon | Jawa Barat | sí | Símbolo de serie para el prefijo E. Denota el círculo al principio de la serie después del número. |
| D | embedded | letters | Kota Cirebon | Jawa Barat | sí | Símbolo de serie para el prefijo E. Denota el círculo al principio de la serie después del número. |
| E | embedded | letters | Kota Cirebon | Jawa Barat | sí | Símbolo de serie para el prefijo E. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| F | embedded | letters | Kota Cirebon | Jawa Barat | sí | Símbolo de serie para el prefijo E. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| G | embedded | letters | Kota Cirebon | Jawa Barat | sí | Símbolo de serie para el prefijo E. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| H | embedded | letters | Kabupaten Cirebon | Jawa Barat | sí | Símbolo de serie para el prefijo E. Denota el círculo al principio de la serie después del número. |
| I | embedded | letters | Kabupaten Cirebon | Jawa Barat | sí | Símbolo de serie para el prefijo E. Denota el círculo al principio de la serie después del número. |
| J | embedded | letters | Kabupaten Cirebon | Jawa Barat | sí | Símbolo de serie para el prefijo E. Denota el círculo al principio de la serie después del número. |
| K | embedded | letters | Kabupaten Cirebon | Jawa Barat | sí | Símbolo de serie para el prefijo E. Denota el círculo al principio de la serie después del número. |
| L | embedded | letters | Kabupaten Cirebon | Jawa Barat | sí | Símbolo de serie para el prefijo E. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| M | embedded | letters | Kabupaten Cirebon | Jawa Barat | sí | Símbolo de serie para el prefijo E. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| N | embedded | letters | Kabupaten Cirebon | Jawa Barat | sí | Símbolo de serie para el prefijo E. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| O | embedded | letters | Kabupaten Cirebon | Jawa Barat | sí | Símbolo de serie para el prefijo E. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| P | embedded | letters | Indramayu | Jawa Barat | sí | Símbolo de serie para el prefijo E. Denota el círculo al principio de la serie después del número. |
| Q | embedded | letters | Indramayu | Jawa Barat | sí | Símbolo de serie para el prefijo E. Denota el círculo al principio de la serie después del número. |
| R | embedded | letters | Indramayu | Jawa Barat | sí | Símbolo de serie para el prefijo E. Denota el círculo al principio de la serie después del número. |
| S | embedded | letters | Indramayu | Jawa Barat | sí | Símbolo de serie para el prefijo E. Denota el círculo al principio de la serie después del número. |
| T | embedded | letters | Indramayu | Jawa Barat | sí | Símbolo de serie para el prefijo E. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| U | embedded | letters | Majalengka | Jawa Barat | sí | Símbolo de serie para el prefijo E. Denota el círculo al principio de la serie después del número. |
| V | embedded | letters | Majalengka | Jawa Barat | sí | Símbolo de serie para el prefijo E. Denota el círculo al principio de la serie después del número. |
| W | embedded | letters | Majalengka | Jawa Barat | sí | Símbolo de serie para el prefijo E. Denota el círculo al principio de la serie después del número. |
| X | embedded | letters | Majalengka | Jawa Barat | sí | Símbolo de serie para el prefijo E. Denota el círculo al principio de la serie después del número. |
| Y | embedded | letters | Kuningan | Jawa Barat | sí | Símbolo de serie para el prefijo E. Denota el círculo al principio de la serie después del número. |
| Z | embedded | letters | Kuningan | Jawa Barat | sí | Símbolo de serie para el prefijo E. Denota el círculo al principio de la serie después del número. |
| A | embedded | letters | Sumbawa | Nusa Tenggara Barat | sí | Los caracteres de serie para el prefijo EA. Denota el círculo al principio de la serie después del número. |
| C | embedded | letters | Sumbawa | Nusa Tenggara Barat | sí | Los caracteres de serie para el prefijo EA. Denota el círculo al principio de la serie después del número. |
| D | embedded | letters | Sumbawa | Nusa Tenggara Barat | sí | Los caracteres de serie para el prefijo EA. Denota el círculo al principio de la serie después del número. |
| E | embedded | letters | Sumbawa | Nusa Tenggara Barat | sí | Los caracteres de serie para el prefijo EA. Denota el círculo al principio de la serie después del número. |
| F | embedded | letters | Sumbawa | Nusa Tenggara Barat | sí | caracteres de serie para el prefijo EA. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| H | embedded | letters | Sumbawa Barat | Nusa Tenggara Barat | sí | Los caracteres de serie para el prefijo EA. Denota el círculo al principio de la serie después del número. |
| K | embedded | letters | Sumbawa Barat | Nusa Tenggara Barat | sí | Los caracteres de serie para el prefijo EA. Denota el círculo al principio de la serie después del número. |
| L | embedded | letters | Kota Bima | Nusa Tenggara Barat | sí | Los caracteres de serie para el prefijo EA. Denota el círculo al principio de la serie después del número. |
| M | embedded | letters | Dompu | Nusa Tenggara Barat | sí | Los caracteres de serie para el prefijo EA. Denota el círculo al principio de la serie después del número. |
| N | embedded | letters | Dompu | Nusa Tenggara Barat | sí | Los caracteres de serie para el prefijo EA. Denota el círculo al principio de la serie después del número. |
| P | embedded | letters | Sumbawa | Nusa Tenggara Barat | sí | caracteres de serie para el prefijo EA. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| Q | embedded | letters | Dompu | Nusa Tenggara Barat | sí | Los caracteres de serie para el prefijo EA. Denota el círculo al principio de la serie después del número. |
| R | embedded | letters | Dompu | Nusa Tenggara Barat | sí | Los caracteres de serie para el prefijo EA. Denota el círculo al principio de la serie después del número. |
| S | embedded | letters | Kota Bima | Nusa Tenggara Barat | sí | Los caracteres de serie para el prefijo EA. Denota el círculo al principio de la serie después del número. |
| T | embedded | letters | Dompu | Nusa Tenggara Barat | sí | caracteres de serie para el prefijo EA. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| W | embedded | letters | Bima | Nusa Tenggara Barat | sí | Los caracteres de serie para el prefijo EA. Denota el círculo al principio de la serie después del número. |
| X | embedded | letters | Bima | Nusa Tenggara Barat | sí | Los caracteres de serie para el prefijo EA. Denota el círculo al principio de la serie después del número. |
| Y | embedded | letters | Bima | Nusa Tenggara Barat | sí | Los caracteres de serie para el prefijo EA. Denota el círculo al principio de la serie después del número. |
| Z | embedded | letters | Bima | Nusa Tenggara Barat | sí | Los caracteres de serie para el prefijo EA. Denota el círculo al principio de la serie después del número. |
| A | embedded | letters | Ende | Nusa Tenggara Timur | sí | Personajes de serie para el prefijo EB. Denota el círculo al principio de la serie después del número. |
| B | embedded | letters | Sikka | Nusa Tenggara Timur | sí | Personajes de serie para el prefijo EB. Denota el círculo al principio de la serie después del número. |
| C | embedded | letters | Flores Timur | Nusa Tenggara Timur | sí | Personajes de serie para el prefijo EB. Denota el círculo al principio de la serie después del número. |
| D | embedded | letters | Ngada | Nusa Tenggara Timur | sí | Personajes de serie para el prefijo EB. Denota el círculo al principio de la serie después del número. |
| E | embedded | letters | Manggarai | Nusa Tenggara Timur | sí | Personajes de serie para el prefijo EB. Denota el círculo al principio de la serie después del número. |
| F | embedded | letters | Lembata | Nusa Tenggara Timur | sí | Personajes de serie para el prefijo EB. Denota el círculo al principio de la serie después del número. |
| G | embedded | letters | Manggarai Barat | Nusa Tenggara Timur | sí | Personajes de serie para el prefijo EB. Denota el círculo al principio de la serie después del número. |
| H | embedded | letters | Nagekeo | Nusa Tenggara Timur | sí | Personajes de serie para el prefijo EB. Denota el círculo al principio de la serie después del número. |
| J | embedded | letters | Alor | Nusa Tenggara Timur | sí | Personajes de serie para el prefijo EB. Denota el círculo al principio de la serie después del número. |
| K | embedded | letters | Alor | Nusa Tenggara Timur | sí | Personajes de serie para el prefijo EB. Denota el círculo al principio de la serie después del número. |
| P | embedded | letters | Manggarai Timur | Nusa Tenggara Timur | sí | Personajes de serie para el prefijo EB. Denota el círculo al principio de la serie después del número. |
| A | embedded | letters | Sumba Timur | Nusa Tenggara Timur | sí | Los caracteres de serie para el prefijo ED. Denota el círculo al principio de la serie después del número. |
| B | embedded | letters | Sumba Barat | Nusa Tenggara Timur | sí | Los caracteres de serie para el prefijo ED. Denota el círculo al principio de la serie después del número. |
| C | embedded | letters | Sumba Barat Daya | Nusa Tenggara Timur | sí | Los caracteres de serie para el prefijo ED. Denota el círculo al principio de la serie después del número. |
| D | embedded | letters | Sumba Tengah | Nusa Tenggara Timur | sí | Los caracteres de serie para el prefijo ED. Denota el círculo al principio de la serie después del número. |
| A | embedded | letters | Kota Bogor | Jawa Barat | sí | Símbolo de serie para el prefijo F. Denota el círculo al principio de la serie después del número. |
| B | embedded | letters | Kota Bogor | Jawa Barat | sí | Símbolo de serie para el prefijo F. Denota el círculo al principio de la serie después del número. Sólo se utiliza para motocicletas en la tabla. |
| C | embedded | letters | Kota Bogor | Jawa Barat | sí | Símbolo de serie para el prefijo F. Denota el círculo al principio de la serie después del número. Sólo se utiliza para motocicletas en la tabla. |
| D | embedded | letters | Kota Bogor | Jawa Barat | sí | Símbolo de serie para el prefijo F. Denota el círculo al principio de la serie después del número. Sólo se utiliza para motocicletas en la tabla. |
| E | embedded | letters | Kota Bogor | Jawa Barat | sí | Símbolo de serie para el prefijo F. Denota el círculo al principio de la serie después del número. Sólo se utiliza para motocicletas en la tabla. |
| F | embedded | letters | Kabupaten Bogor | Jawa Barat | sí | Símbolo de serie para el prefijo F. Denota el círculo al principio de la serie después del número. |
| G | embedded | letters | Kabupaten Bogor | Jawa Barat | sí | Símbolo de serie para el prefijo F. Denota el círculo al principio de la serie después del número. Sólo se utiliza para motocicletas en la tabla. |
| H | embedded | letters | Kabupaten Bogor | Jawa Barat | sí | Símbolo de serie para el prefijo F. Denota el círculo al principio de la serie después del número. Sólo se utiliza para motocicletas en la tabla. |
| I | embedded | letters | Kabupaten Bogor | Jawa Barat | sí | Símbolo de serie para el prefijo F. Denota el círculo al principio de la serie después del número. Sólo se utiliza para motocicletas en la tabla. |
| J | embedded | letters | Kabupaten Bogor | Jawa Barat | sí | Símbolo de serie para el prefijo F. Denota el círculo al principio de la serie después del número. Sólo se utiliza para motocicletas en la tabla. |
| K | embedded | letters | Kabupaten Bogor | Jawa Barat | sí | Símbolo de serie para el prefijo F. Denota el círculo al principio de la serie después del número. Sólo se utiliza para motocicletas en la tabla. |
| L | embedded | letters | Kabupaten Bogor | Jawa Barat | sí | Símbolo de serie para el prefijo F. Denota el círculo al principio de la serie después del número. Sólo se utiliza para motocicletas en la tabla. |
| M | embedded | letters | Kabupaten Bogor | Jawa Barat | sí | Símbolo de serie para el prefijo F. Denota el círculo al principio de la serie después del número. Sólo se utiliza para motocicletas en la tabla. |
| N | embedded | letters | Kabupaten Bogor | Jawa Barat | sí | Símbolo de serie para el prefijo F. Denota el círculo al principio de la serie después del número. Sólo se utiliza para motocicletas en la tabla. |
| O | embedded | letters | Kota Sukabumi | Jawa Barat | sí | Símbolo de serie para el prefijo F. Denota el círculo al principio de la serie después del número. |
| P | embedded | letters | Kabupaten Bogor | Jawa Barat | sí | Símbolo de serie para el prefijo F. Denota el círculo al principio de la serie después del número. Sólo se utiliza para motocicletas en la tabla. |
| Q | embedded | letters | Kabupaten Sukabumi | Jawa Barat | sí | Símbolo de serie para el prefijo F. Denota el círculo al principio de la serie después del número. |
| R | embedded | letters | Kabupaten Bogor | Jawa Barat | sí | Símbolo de serie para el prefijo F. Denota el círculo al principio de la serie después del número. Sólo se utiliza para motocicletas en la tabla. |
| S | embedded | letters | Kota Sukabumi | Jawa Barat | sí | Símbolo de serie para el prefijo F. Denota el círculo al principio de la serie después del número. |
| T | embedded | letters | Kota Sukabumi | Jawa Barat | sí | Símbolo de serie para el prefijo F. Denota el círculo al principio de la serie después del número. |
| U | embedded | letters | Kabupaten Sukabumi | Jawa Barat | sí | Símbolo de serie para el prefijo F. Denota el círculo al principio de la serie después del número. |
| V | embedded | letters | Kabupaten Sukabumi | Jawa Barat | sí | Símbolo de serie para el prefijo F. Denota el círculo al principio de la serie después del número. |
| W | embedded | letters | Cianjur | Jawa Barat | sí | Símbolo de serie para el prefijo F. Denota el círculo al principio de la serie después del número. |
| X | embedded | letters | Cianjur | Jawa Barat | sí | Símbolo de serie para el prefijo F. Denota el círculo al principio de la serie después del número. |
| Y | embedded | letters | Cianjur | Jawa Barat | sí | Símbolo de serie para el prefijo F. Denota el círculo al principio de la serie después del número. |
| Z | embedded | letters | Cianjur | Jawa Barat | sí | Símbolo de serie para el prefijo F. Denota el círculo al principio de la serie después del número. |
| A | suffix | letters | Kota Pekalongan | Jawa Tengah | sí | Símbolo de serie para el prefijo G. Denota el círculo al final de la serie. |
| B | suffix | letters | Kabupaten Pekalongan | Jawa Tengah | sí | Símbolo de serie para el prefijo G. Denota el círculo al final de la serie. |
| C | suffix | letters | Batang | Jawa Tengah | sí | Símbolo de serie para el prefijo G. Denota el círculo al final de la serie. |
| D | suffix | letters | Pemalang | Jawa Tengah | sí | Símbolo de serie para el prefijo G. Denota el círculo al final de la serie. |
| E | suffix | letters | Kota Tegal | Jawa Tengah | sí | Símbolo de serie para el prefijo G. Denota el círculo al final de la serie. |
| F | suffix | letters | Kabupaten Tegal | Jawa Tengah | sí | Símbolo de serie para el prefijo G. Denota el círculo al final de la serie. |
| G | suffix | letters | Brebes | Jawa Tengah | sí | Símbolo de serie para el prefijo G. Denota el círculo al final de la serie. |
| H | suffix | letters | Kota Pekalongan | Jawa Tengah | sí | Símbolo de serie para el prefijo G. Denota el círculo al final de la serie. |
| I | suffix | letters | Pemalang | Jawa Tengah | sí | Símbolo de serie para el prefijo G. Denota el círculo al final de la serie. |
| J | suffix | letters | Brebes | Jawa Tengah | sí | Símbolo de serie para el prefijo G. Denota el círculo al final de la serie. |
| K | suffix | letters | Kabupaten Pekalongan | Jawa Tengah | sí | Símbolo de serie para el prefijo G. Denota el círculo al final de la serie. |
| L | suffix | letters | Batang | Jawa Tengah | sí | Símbolo de serie para el prefijo G. Denota el círculo al final de la serie. |
| M | suffix | letters | Pemalang | Jawa Tengah | sí | Símbolo de serie para el prefijo G. Denota el círculo al final de la serie. |
| N | suffix | letters | Kota Tegal | Jawa Tengah | sí | Símbolo de serie para el prefijo G. Denota el círculo al final de la serie. |
| O | suffix | letters | Kabupaten Pekalongan | Jawa Tengah | sí | Símbolo de serie para el prefijo G. Denota el círculo al final de la serie. |
| P | suffix | letters | Kabupaten Tegal | Jawa Tengah | sí | Símbolo de serie para el prefijo G. Denota el círculo al final de la serie. |
| Q | suffix | letters | Kabupaten Tegal | Jawa Tengah | sí | Símbolo de serie para el prefijo G. Denota el círculo al final de la serie. |
| R | suffix | letters | Brebes | Jawa Tengah | sí | Símbolo de serie para el prefijo G. Denota el círculo al final de la serie. |
| S | suffix | letters | Kota Pekalongan | Jawa Tengah | sí | Símbolo de serie para el prefijo G. Denota el círculo al final de la serie. |
| T | suffix | letters | Kabupaten Pekalongan | Jawa Tengah | sí | Símbolo de serie para el prefijo G. Denota el círculo al final de la serie. |
| U | suffix | letters | Brebes | Jawa Tengah | sí | Símbolo de serie para el prefijo G. Denota el círculo al final de la serie. |
| V | suffix | letters | Batang | Jawa Tengah | sí | Símbolo de serie para el prefijo G. Denota el círculo al final de la serie. |
| W | suffix | letters | Pemalang | Jawa Tengah | sí | Símbolo de serie para el prefijo G. Denota el círculo al final de la serie. |
| Y | suffix | letters | Kota Tegal | Jawa Tengah | sí | Símbolo de serie para el prefijo G. Denota el círculo al final de la serie. |
| Z | suffix | letters | Kabupaten Tegal | Jawa Tengah | sí | Símbolo de serie para el prefijo G. Denota el círculo al final de la serie. |
| A | suffix | letters | Kota Semarang | Jawa Tengah | sí | Símbolo de serie para el prefijo H. Denota el círculo al final de la serie. |
| AAG | suffix | letters | Kota Semarang | Jawa Tengah | sí | Símbolo de serie para el prefijo H. Denota el círculo al final de la serie. Únicamente utilizado para los coches en la tabla. Serie especial de la ciudad de Semarang; lee como AAG a FAG con AG fijo. |
| B | suffix | letters | Kota Salatiga | Jawa Tengah | sí | Símbolo de serie para el prefijo H. Denota el círculo al final de la serie. |
| BAG | suffix | letters | Kota Semarang | Jawa Tengah | sí | Símbolo de serie para el prefijo H. Denota el círculo al final de la serie. Únicamente utilizado para los coches en la tabla. Serie especial de la ciudad de Semarang; lee como AAG a FAG con AG fijo. |
| C | suffix | letters | Kabupaten Semarang | Jawa Tengah | sí | Símbolo de serie para el prefijo H. Denota el círculo al final de la serie. |
| CAG | suffix | letters | Kota Semarang | Jawa Tengah | sí | Símbolo de serie para el prefijo H. Denota el círculo al final de la serie. Únicamente utilizado para los coches en la tabla. Serie especial de la ciudad de Semarang; lee como AAG a FAG con AG fijo. |
| D | suffix | letters | Kendal | Jawa Tengah | sí | Símbolo de serie para el prefijo H. Denota el círculo al final de la serie. |
| DAG | suffix | letters | Kota Semarang | Jawa Tengah | sí | Símbolo de serie para el prefijo H. Denota el círculo al final de la serie. Únicamente utilizado para los coches en la tabla. Serie especial de la ciudad de Semarang; lee como AAG a FAG con AG fijo. |
| E | suffix | letters | Demak | Jawa Tengah | sí | Símbolo de serie para el prefijo H. Denota el círculo al final de la serie. |
| EAG | suffix | letters | Kota Semarang | Jawa Tengah | sí | Símbolo de serie para el prefijo H. Denota el círculo al final de la serie. Únicamente utilizado para los coches en la tabla. Serie especial de la ciudad de Semarang; lee como AAG a FAG con AG fijo. |
| F | suffix | letters | Kota Semarang | Jawa Tengah | sí | Símbolo de serie para el prefijo H. Denota el círculo al final de la serie. Sólo se utiliza para motocicletas en la mesa. |
| FAG | suffix | letters | Kota Semarang | Jawa Tengah | sí | Símbolo de serie para el prefijo H. Denota el círculo al final de la serie. Únicamente utilizado para los coches en la tabla. Serie especial de la ciudad de Semarang; lee como AAG a FAG con AG fijo. |
| G | suffix | letters | Kota Semarang | Jawa Tengah | sí | Símbolo de serie para el prefijo H. Denota el círculo al final de la serie. Sólo se utiliza para motocicletas en la mesa. |
| H | suffix | letters | Kota Semarang | Jawa Tengah | sí | Símbolo de serie para el prefijo H. Denota el círculo al final de la serie. Sólo se utiliza para motocicletas en la mesa. |
| I | suffix | letters | Kabupaten Semarang | Jawa Tengah | sí | Símbolo de serie para el prefijo H. Denota el círculo al final de la serie. |
| J | suffix | letters | Demak | Jawa Tengah | sí | Símbolo de serie para el prefijo H. Denota el círculo al final de la serie. |
| K | suffix | letters | Kota Salatiga | Jawa Tengah | sí | Símbolo de serie para el prefijo H. Denota el círculo al final de la serie. |
| L | suffix | letters | Kabupaten Semarang | Jawa Tengah | sí | Símbolo de serie para el prefijo H. Denota el círculo al final de la serie. |
| M | suffix | letters | Kendal | Jawa Tengah | sí | Símbolo de serie para el prefijo H. Denota el círculo al final de la serie. |
| N | suffix | letters | Demak | Jawa Tengah | sí | Símbolo de serie para el prefijo H. Denota el círculo al final de la serie. |
| O | suffix | letters | Kota Semarang | Jawa Tengah | sí | Símbolo de serie para el prefijo H. Denota el círculo al final de la serie. |
| P | suffix | letters | Kota Semarang | Jawa Tengah | sí | Símbolo de serie para el prefijo H. Denota el círculo al final de la serie. Sólo se utiliza para motocicletas en la mesa. |
| Q | suffix | letters | Kota Semarang | Jawa Tengah | sí | Símbolo de serie para el prefijo H. Denota el círculo al final de la serie. Sólo se utiliza para motocicletas en la mesa. |
| R | suffix | letters | Kota Semarang | Jawa Tengah | sí | Símbolo de serie para el prefijo H. Denota el círculo al final de la serie. Sólo se utiliza para motocicletas en la mesa. |
| S | suffix | letters | Kota Semarang | Jawa Tengah | sí | Símbolo de serie para el prefijo H. Denota el círculo al final de la serie. Sólo se utiliza para motocicletas en la mesa. |
| T | suffix | letters | Kota Salatiga | Jawa Tengah | sí | Símbolo de serie para el prefijo H. Denota el círculo al final de la serie. |
| U | suffix | letters | Kendal | Jawa Tengah | sí | Símbolo de serie para el prefijo H. Denota el círculo al final de la serie. |
| V | suffix | letters | Kabupaten Semarang | Jawa Tengah | sí | Símbolo de serie para el prefijo H. Denota el círculo al final de la serie. |
| W | suffix | letters | Kota Semarang | Jawa Tengah | sí | Símbolo de serie para el prefijo H. Denota el círculo al final de la serie. Sólo se utiliza para motocicletas en la mesa. |
| X | suffix | letters | Kota Semarang | Jawa Tengah | sí | Símbolo de serie para el prefijo H. Denota el círculo al final de la serie. Sólo se utiliza para los coches en la mesa. |
| Y | suffix | letters | Kota Semarang | Jawa Tengah | sí | Símbolo de serie para el prefijo H. Denota el círculo al final de la serie. Sólo se utiliza para motocicletas en la mesa. |
| Z | suffix | letters | Kota Semarang | Jawa Tengah | sí | Símbolo de serie para el prefijo H. Denota el círculo al final de la serie. Sólo se utiliza para motocicletas en la mesa. |
| A | suffix | letters | Pati | Jawa Tengah | sí | Símbolo de serie para el prefijo K. Denota el círculo al final de la serie. |
| B | suffix | letters | Kudus | Jawa Tengah | sí | Símbolo de serie para el prefijo K. Denota el círculo al final de la serie. |
| C | suffix | letters | Jepara | Jawa Tengah | sí | Símbolo de serie para el prefijo K. Denota el círculo al final de la serie. |
| D | suffix | letters | Rembang | Jawa Tengah | sí | Símbolo de serie para el prefijo K. Denota el círculo al final de la serie. |
| E | suffix | letters | Blora | Jawa Tengah | sí | Símbolo de serie para el prefijo K. Denota el círculo al final de la serie. |
| F | suffix | letters | Grobogan | Jawa Tengah | sí | Símbolo de serie para el prefijo K. Denota el círculo al final de la serie. |
| G | suffix | letters | Pati | Jawa Tengah | sí | Símbolo de serie para el prefijo K. Denota el círculo al final de la serie. |
| H | suffix | letters | Pati | Jawa Tengah | sí | Símbolo de serie para el prefijo K. Denota el círculo al final de la serie. |
| I | suffix | letters | Rembang | Jawa Tengah | sí | Símbolo de serie para el prefijo K. Denota el círculo al final de la serie. Sólo se utiliza para los coches en la mesa. |
| J | suffix | letters | Grobogan | Jawa Tengah | sí | Símbolo de serie para el prefijo K. Denota el círculo al final de la serie. |
| K | suffix | letters | Kudus | Jawa Tengah | sí | Símbolo de serie para el prefijo K. Denota el círculo al final de la serie. |
| L | suffix | letters | Jepara | Jawa Tengah | sí | Símbolo de serie para el prefijo K. Denota el círculo al final de la serie. |
| M | suffix | letters | Rembang | Jawa Tengah | sí | Símbolo de serie para el prefijo K. Denota el círculo al final de la serie. |
| N | suffix | letters | Blora | Jawa Tengah | sí | Símbolo de serie para el prefijo K. Denota el círculo al final de la serie. |
| O | suffix | letters | Kudus | Jawa Tengah | sí | Símbolo de serie para el prefijo K. Denota el círculo al final de la serie. |
| P | suffix | letters | Grobogan | Jawa Tengah | sí | Símbolo de serie para el prefijo K. Denota el círculo al final de la serie. |
| Q | suffix | letters | Jepara | Jawa Tengah | sí | Símbolo de serie para el prefijo K. Denota el círculo al final de la serie. |
| R | suffix | letters | Kudus | Jawa Tengah | sí | Símbolo de serie para el prefijo K. Denota el círculo al final de la serie. |
| S | suffix | letters | Pati | Jawa Tengah | sí | Símbolo de serie para el prefijo K. Denota el círculo al final de la serie. |
| T | suffix | letters | Kudus | Jawa Tengah | sí | Símbolo de serie para el prefijo K. Denota el círculo al final de la serie. Sólo se utiliza para motocicletas en la mesa. |
| U | suffix | letters | Pati | Jawa Tengah | sí | Símbolo de serie para el prefijo K. Denota el círculo al final de la serie. Sólo se utiliza para motocicletas en la mesa. |
| V | suffix | letters | Jepara | Jawa Tengah | sí | Símbolo de serie para el prefijo K. Denota el círculo al final de la serie. |
| W | suffix | letters | Rembang | Jawa Tengah | sí | Símbolo de serie para el prefijo K. Denota el círculo al final de la serie. |
| Y | suffix | letters | Blora | Jawa Tengah | sí | Símbolo de serie para el prefijo K. Denota el círculo al final de la serie. |
| Z | suffix | letters | Grobogan | Jawa Tengah | sí | Símbolo de serie para el prefijo K. Denota el círculo al final de la serie. |
| A | embedded | letters | Kota Pontianak | Kalimantan Barat | sí | caracteres de serie para el prefijo KB. Denota el círculo al principio de la serie después del número. |
| B | embedded | letters | Mempawah | Kalimantan Barat | sí | caracteres de serie para el prefijo KB. Denota el círculo al principio de la serie después del número. |
| C | embedded | letters | Kota Singkawang | Kalimantan Barat | sí | caracteres de serie para el prefijo KB. Denota el círculo al principio de la serie después del número. |
| D | embedded | letters | Sanggau | Kalimantan Barat | sí | caracteres de serie para el prefijo KB. Denota el círculo al principio de la serie después del número. |
| E | embedded | letters | Sintang | Kalimantan Barat | sí | caracteres de serie para el prefijo KB. Denota el círculo al principio de la serie después del número. |
| F | embedded | letters | Kapuas Hulu | Kalimantan Barat | sí | caracteres de serie para el prefijo KB. Denota el círculo al principio de la serie después del número. |
| G | embedded | letters | Ketapang | Kalimantan Barat | sí | caracteres de serie para el prefijo KB. Denota el círculo al principio de la serie después del número. |
| H | embedded | letters | Kota Pontianak | Kalimantan Barat | sí | caracteres de serie para el prefijo KB. Denota el círculo al principio de la serie después del número. |
| J | embedded | letters | Melawi | Kalimantan Barat | sí | caracteres de serie para el prefijo KB. Denota el círculo al principio de la serie después del número. |
| K | embedded | letters | Bengkayang | Kalimantan Barat | sí | caracteres de serie para el prefijo KB. Denota el círculo al principio de la serie después del número. |
| L | embedded | letters | Landak | Kalimantan Barat | sí | caracteres de serie para el prefijo KB. Denota el círculo al principio de la serie después del número. |
| M | embedded | letters | Kubu Raya | Kalimantan Barat | sí | caracteres de serie para el prefijo KB. Denota el círculo al principio de la serie después del número. |
| N | embedded | letters | Kubu Raya | Kalimantan Barat | sí | caracteres de serie para el prefijo KB. Denota el círculo al principio de la serie después del número. |
| O | embedded | letters | Kota Pontianak | Kalimantan Barat | sí | caracteres de serie para el prefijo KB. Denota el círculo al principio de la serie después del número. |
| P | embedded | letters | Sambas | Kalimantan Barat | sí | caracteres de serie para el prefijo KB. Denota el círculo al principio de la serie después del número. |
| Q | embedded | letters | Kota Pontianak | Kalimantan Barat | sí | caracteres de serie para el prefijo KB. Denota el círculo al principio de la serie después del número. |
| S | embedded | letters | Kota Pontianak | Kalimantan Barat | sí | caracteres de serie para el prefijo KB. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| T | embedded | letters | Sambas | Kalimantan Barat | sí | caracteres de serie para el prefijo KB. Denota el círculo al principio de la serie después del número. |
| U | embedded | letters | Sanggau | Kalimantan Barat | sí | caracteres de serie para el prefijo KB. Denota el círculo al principio de la serie después del número. |
| V | embedded | letters | Sekadau | Kalimantan Barat | sí | caracteres de serie para el prefijo KB. Denota el círculo al principio de la serie después del número. |
| W | embedded | letters | Kota Pontianak | Kalimantan Barat | sí | caracteres de serie para el prefijo KB. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| Y | embedded | letters | Kota Singkawang | Kalimantan Barat | sí | caracteres de serie para el prefijo KB. Denota el círculo al principio de la serie después del número. |
| Z | embedded | letters | Kayong Utara | Kalimantan Barat | sí | caracteres de serie para el prefijo KB. Denota el círculo al principio de la serie después del número. |
| A | embedded | letters | Kota Palangkaraya | Kalimantan Tengah | sí | Los caracteres de serie para el prefijo KH. Denota el círculo al principio de la serie después del número. |
| B | embedded | letters | Kapuas | Kalimantan Tengah | sí | Los caracteres de serie para el prefijo KH. Denota el círculo al principio de la serie después del número. |
| C | embedded | letters | Kapuas | Kalimantan Tengah | sí | Los caracteres de serie para el prefijo KH. Denota el círculo al principio de la serie después del número. |
| D | embedded | letters | Barito Selatan | Kalimantan Tengah | sí | Los caracteres de serie para el prefijo KH. Denota el círculo al principio de la serie después del número. |
| E | embedded | letters | Barito Utara | Kalimantan Tengah | sí | Los caracteres de serie para el prefijo KH. Denota el círculo al principio de la serie después del número. |
| F | embedded | letters | Kotawaringin Timur | Kalimantan Tengah | sí | Los caracteres de serie para el prefijo KH. Denota el círculo al principio de la serie después del número. |
| G | embedded | letters | Kotawaringin Barat | Kalimantan Tengah | sí | Los caracteres de serie para el prefijo KH. Denota el círculo al principio de la serie después del número. |
| H | embedded | letters | Gunung Mas | Kalimantan Tengah | sí | Los caracteres de serie para el prefijo KH. Denota el círculo al principio de la serie después del número. |
| J | embedded | letters | Pulang Pisau | Kalimantan Tengah | sí | Los caracteres de serie para el prefijo KH. Denota el círculo al principio de la serie después del número. |
| K | embedded | letters | Barito Timur | Kalimantan Tengah | sí | Los caracteres de serie para el prefijo KH. Denota el círculo al principio de la serie después del número. |
| L | embedded | letters | Kotawaringin Timur | Kalimantan Tengah | sí | Los caracteres de serie para el prefijo KH. Denota el círculo al principio de la serie después del número. |
| M | embedded | letters | Murung Raya | Kalimantan Tengah | sí | Los caracteres de serie para el prefijo KH. Denota el círculo al principio de la serie después del número. |
| N | embedded | letters | Katingan | Kalimantan Tengah | sí | Los caracteres de serie para el prefijo KH. Denota el círculo al principio de la serie después del número. |
| P | embedded | letters | Seruyan | Kalimantan Tengah | sí | Los caracteres de serie para el prefijo KH. Denota el círculo al principio de la serie después del número. |
| Q | embedded | letters | Kota Palangkaraya | Kalimantan Tengah | sí | Los caracteres de serie para el prefijo KH. Denota el círculo al principio de la serie después del número. |
| R | embedded | letters | Lamandau | Kalimantan Tengah | sí | Los caracteres de serie para el prefijo KH. Denota el círculo al principio de la serie después del número. |
| S | embedded | letters | Sukamara | Kalimantan Tengah | sí | Los caracteres de serie para el prefijo KH. Denota el círculo al principio de la serie después del número. |
| T | embedded | letters | Kota Palangkaraya | Kalimantan Tengah | sí | Los caracteres de serie para el prefijo KH. Denota el círculo al principio de la serie después del número. |
| U | embedded | letters | Kapuas | Kalimantan Tengah | sí | Los caracteres de serie para el prefijo KH. Denota el círculo al principio de la serie después del número. |
| V | embedded | letters | Kotawaringin Barat | Kalimantan Tengah | sí | Los caracteres de serie para el prefijo KH. Denota el círculo al principio de la serie después del número. |
| W | embedded | letters | Kotawaringin Timur | Kalimantan Tengah | sí | Los caracteres de serie para el prefijo KH. Denota el círculo al principio de la serie después del número. |
| Y | embedded | letters | Kota Palangkaraya | Kalimantan Tengah | sí | Los caracteres de serie para el prefijo KH. Denota el círculo al principio de la serie después del número. |
| A | embedded | letters | Kota Balikpapan | Kalimantan Timur | sí | Los caracteres de serie para el prefijo KT. Denota el círculo al principio de la serie después del número. |
| B | embedded | letters | Kota Samarinda | Kalimantan Timur | sí | Los caracteres de serie para el prefijo KT. Denota el círculo al principio de la serie después del número. |
| C | embedded | letters | Kutai Kartanegara | Kalimantan Timur | sí | Los caracteres de serie para el prefijo KT. Denota el círculo al principio de la serie después del número. |
| D | embedded | letters | Kota Bontang | Kalimantan Timur | sí | Los caracteres de serie para el prefijo KT. Denota el círculo al principio de la serie después del número. |
| E | embedded | letters | Paser | Kalimantan Timur | sí | Los caracteres de serie para el prefijo KT. Denota el círculo al principio de la serie después del número. |
| F | embedded | letters | Kota Samarinda | Kalimantan Timur | sí | Los caracteres de serie para el prefijo KT. Denota el círculo al principio de la serie después del número. |
| G | embedded | letters | Berau | Kalimantan Timur | sí | Los caracteres de serie para el prefijo KT. Denota el círculo al principio de la serie después del número. |
| H | embedded | letters | Kota Balikpapan | Kalimantan Timur | sí | Los caracteres de serie para el prefijo KT. Denota el círculo al principio de la serie después del número. |
| I | embedded | letters | Kota Samarinda | Kalimantan Timur | sí | Los caracteres de serie para el prefijo KT. Denota el círculo al principio de la serie después del número. |
| K | embedded | letters | Kota Balikpapan | Kalimantan Timur | sí | Los caracteres de serie para el prefijo KT. Denota el círculo al principio de la serie después del número. |
| L | embedded | letters | Kota Balikpapan | Kalimantan Timur | sí | Los caracteres de serie para el prefijo KT. Denota el círculo al principio de la serie después del número. |
| M | embedded | letters | Kota Samarinda | Kalimantan Timur | sí | Los caracteres de serie para el prefijo KT. Denota el círculo al principio de la serie después del número. |
| N | embedded | letters | Kota Samarinda | Kalimantan Timur | sí | caracteres de serie para el prefijo KT. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| O | embedded | letters | Kutai Kartanegara | Kalimantan Timur | sí | Los caracteres de serie para el prefijo KT. Denota el círculo al principio de la serie después del número. |
| P | embedded | letters | Kutai Barat | Kalimantan Timur | sí | Los caracteres de serie para el prefijo KT. Denota el círculo al principio de la serie después del número. |
| Q | embedded | letters | Kota Bontang | Kalimantan Timur | sí | Los caracteres de serie para el prefijo KT. Denota el círculo al principio de la serie después del número. |
| R | embedded | letters | Kutai Timur | Kalimantan Timur | sí | Los caracteres de serie para el prefijo KT. Denota el círculo al principio de la serie después del número. |
| T | embedded | letters | Mahakam Ulu | Kalimantan Timur | sí | Los caracteres de serie para el prefijo KT. Denota el círculo al principio de la serie después del número. |
| U | embedded | letters | Kutai Kartanegara | Kalimantan Timur | sí | caracteres de serie para el prefijo KT. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| V | embedded | letters | Penajam Paser Utara | Kalimantan Timur | sí | Los caracteres de serie para el prefijo KT. Denota el círculo al principio de la serie después del número. |
| W | embedded | letters | Kota Samarinda | Kalimantan Timur | sí | caracteres de serie para el prefijo KT. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| Y | embedded | letters | Kota Balikpapan | Kalimantan Timur | sí | caracteres de serie para el prefijo KT. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| Z | embedded | letters | Kota Balikpapan | Kalimantan Timur | sí | caracteres de serie para el prefijo KT. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| A | embedded | letters | Bulungan | Kalimantan Utara | sí | Los caracteres de serie para el prefijo KU. Denota el círculo al principio de la serie después del número. |
| B | embedded | letters | Bulungan | Kalimantan Utara | sí | Los caracteres de serie para el prefijo KU. Denota el círculo al principio de la serie después del número. |
| G | embedded | letters | Kota Tarakan | Kalimantan Utara | sí | Los caracteres de serie para el prefijo KU. Denota el círculo al principio de la serie después del número. |
| H | embedded | letters | Tana Tidung | Kalimantan Utara | sí | Los caracteres de serie para el prefijo KU. Denota el círculo al principio de la serie después del número. |
| J | embedded | letters | Kota Tarakan | Kalimantan Utara | sí | caracteres de serie para el prefijo KU. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| N | embedded | letters | Nunukan | Kalimantan Utara | sí | Los caracteres de serie para el prefijo KU. Denota el círculo al principio de la serie después del número. |
| P | embedded | letters | Nunukan | Kalimantan Utara | sí | caracteres de serie para el prefijo KU. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| S | embedded | letters | Malinau | Kalimantan Utara | sí | Los caracteres de serie para el prefijo KU. Denota el círculo al principio de la serie después del número. |
| A | embedded | letters | Kota Surabaya | Jawa Timur | sí | Símbolo de serie para el prefijo L. Denota el círculo al principio de la serie después del número. |
| B | embedded | letters | Kota Surabaya | Jawa Timur | sí | Símbolo de serie para el prefijo L. Denota el círculo al principio de la serie después del número. |
| C | embedded | letters | Kota Surabaya | Jawa Timur | sí | Símbolo de serie para el prefijo L. Denota el círculo al principio de la serie después del número. |
| D | embedded | letters | Kota Surabaya | Jawa Timur | sí | Símbolo de serie para el prefijo L. Denota el círculo al principio de la serie después del número. |
| E | embedded | letters | Kota Surabaya | Jawa Timur | sí | Símbolo de serie para el prefijo L. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| F | embedded | letters | Kota Surabaya | Jawa Timur | sí | Símbolo de serie para el prefijo L. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| G | embedded | letters | Kota Surabaya | Jawa Timur | sí | Símbolo de serie para el prefijo L. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| H | embedded | letters | Kota Surabaya | Jawa Timur | sí | Símbolo de serie para el prefijo L. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| I | embedded | letters | Kota Surabaya | Jawa Timur | sí | Símbolo de serie para el prefijo L. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| J | embedded | letters | Kota Surabaya | Jawa Timur | sí | Símbolo de serie para el prefijo L. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| K | embedded | letters | Kota Surabaya | Jawa Timur | sí | Símbolo de serie para el prefijo L. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| L | embedded | letters | Kota Surabaya | Jawa Timur | sí | Símbolo de serie para el prefijo L. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| M | embedded | letters | Kota Surabaya | Jawa Timur | sí | Símbolo de serie para el prefijo L. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| N | embedded | letters | Kota Surabaya | Jawa Timur | sí | Símbolo de serie para el prefijo L. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| O | embedded | letters | Kota Surabaya | Jawa Timur | sí | Símbolo de serie para el prefijo L. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| P | embedded | letters | Kota Surabaya | Jawa Timur | sí | Símbolo de serie para el prefijo L. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| Q | embedded | letters | Kota Surabaya | Jawa Timur | sí | Símbolo de serie para el prefijo L. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| R | embedded | letters | Kota Surabaya | Jawa Timur | sí | Símbolo de serie para el prefijo L. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| S | embedded | letters | Kota Surabaya | Jawa Timur | sí | Símbolo de serie para el prefijo L. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| T | embedded | letters | Kota Surabaya | Jawa Timur | sí | Símbolo de serie para el prefijo L. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| U | embedded | letters | Kota Surabaya | Jawa Timur | sí | Símbolo de serie para el prefijo L. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| V | embedded | letters | Kota Surabaya | Jawa Timur | sí | Símbolo de serie para el prefijo L. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| W | embedded | letters | Kota Surabaya | Jawa Timur | sí | Símbolo de serie para el prefijo L. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| X | embedded | letters | Kota Surabaya | Jawa Timur | sí | Símbolo de serie para el prefijo L. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| Y | embedded | letters | Kota Surabaya | Jawa Timur | sí | Símbolo de serie para el prefijo L. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| Z | embedded | letters | Kota Surabaya | Jawa Timur | sí | Símbolo de serie para el prefijo L. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| A | embedded | letters | Pamekasan | Jawa Timur | sí | Símbolo de serie para el prefijo M. Denota el círculo al principio de la serie después del número. |
| B | embedded | letters | Pamekasan | Jawa Timur | sí | Símbolo de serie para el prefijo M. Denota el círculo al principio de la serie después del número. |
| C | embedded | letters | Pamekasan | Jawa Timur | sí | Símbolo de serie para el prefijo M. Denota el círculo al principio de la serie después del número. |
| D | embedded | letters | Pamekasan | Jawa Timur | sí | Símbolo de serie para el prefijo M. Denota el círculo al principio de la serie después del número. |
| E | embedded | letters | Pamekasan | Jawa Timur | sí | Símbolo de serie para el prefijo M. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| F | embedded | letters | Pamekasan | Jawa Timur | sí | Símbolo de serie para el prefijo M. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| G | embedded | letters | Bangkalan | Jawa Timur | sí | Símbolo de serie para el prefijo M. Denota el círculo al principio de la serie después del número. |
| H | embedded | letters | Bangkalan | Jawa Timur | sí | Símbolo de serie para el prefijo M. Denota el círculo al principio de la serie después del número. |
| I | embedded | letters | Bangkalan | Jawa Timur | sí | Símbolo de serie para el prefijo M. Denota el círculo al principio de la serie después del número. |
| J | embedded | letters | Bangkalan | Jawa Timur | sí | Símbolo de serie para el prefijo M. Denota el círculo al principio de la serie después del número. |
| K | embedded | letters | Bangkalan | Jawa Timur | sí | Símbolo de serie para el prefijo M. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| L | embedded | letters | Bangkalan | Jawa Timur | sí | Símbolo de serie para el prefijo M. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| M | embedded | letters | Bangkalan | Jawa Timur | sí | Símbolo de serie para el prefijo M. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| N | embedded | letters | Sampang | Jawa Timur | sí | Símbolo de serie para el prefijo M. Denota el círculo al principio de la serie después del número. |
| O | embedded | letters | Sampang | Jawa Timur | sí | Símbolo de serie para el prefijo M. Denota el círculo al principio de la serie después del número. |
| P | embedded | letters | Sampang | Jawa Timur | sí | Símbolo de serie para el prefijo M. Denota el círculo al principio de la serie después del número. |
| Q | embedded | letters | Sampang | Jawa Timur | sí | Símbolo de serie para el prefijo M. Denota el círculo al principio de la serie después del número. |
| R | embedded | letters | Sampang | Jawa Timur | sí | Símbolo de serie para el prefijo M. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| S | embedded | letters | Sampang | Jawa Timur | sí | Símbolo de serie para el prefijo M. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| T | embedded | letters | Sumenep | Jawa Timur | sí | Símbolo de serie para el prefijo M. Denota el círculo al principio de la serie después del número. |
| U | embedded | letters | Sumenep | Jawa Timur | sí | Símbolo de serie para el prefijo M. Denota el círculo al principio de la serie después del número. |
| V | embedded | letters | Sumenep | Jawa Timur | sí | Símbolo de serie para el prefijo M. Denota el círculo al principio de la serie después del número. |
| W | embedded | letters | Sumenep | Jawa Timur | sí | Símbolo de serie para el prefijo M. Denota el círculo al principio de la serie después del número. |
| X | embedded | letters | Sumenep | Jawa Timur | sí | Símbolo de serie para el prefijo M. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| Y | embedded | letters | Sumenep | Jawa Timur | sí | Símbolo de serie para el prefijo M. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| Z | embedded | letters | Sumenep | Jawa Timur | sí | Símbolo de serie para el prefijo M. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| A | embedded | letters | Kota Malang | Jawa Timur | sí | Símbolo de serie para el prefijo N. Denota el círculo al principio de la serie después del número. |
| B | embedded | letters | Kota Malang | Jawa Timur | sí | Símbolo de serie para el prefijo N. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| C | embedded | letters | Kota Malang | Jawa Timur | sí | Símbolo de serie para el prefijo N. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| D | embedded | letters | Kota Malang | Jawa Timur | sí | Símbolo de serie para el prefijo N. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| E | embedded | letters | Kabupaten Malang | Jawa Timur | sí | Símbolo de serie para el prefijo N. Denota el círculo al principio de la serie después del número. |
| F | embedded | letters | Kabupaten Malang | Jawa Timur | sí | Símbolo de serie para el prefijo N. Denota el círculo al principio de la serie después del número. |
| G | embedded | letters | Kabupaten Malang | Jawa Timur | sí | Símbolo de serie para el prefijo N. Denota el círculo al principio de la serie después del número. |
| H | embedded | letters | Kabupaten Malang | Jawa Timur | sí | Símbolo de serie para el prefijo N. Denota el círculo al principio de la serie después del número. |
| I | embedded | letters | Kabupaten Malang | Jawa Timur | sí | Símbolo de serie para el prefijo N. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| J | embedded | letters | Kota Batu | Jawa Timur | sí | Símbolo de serie para el prefijo N. Denota el círculo al principio de la serie después del número. |
| K | embedded | letters | Kota Batu | Jawa Timur | sí | Símbolo de serie para el prefijo N. Denota el círculo al principio de la serie después del número. |
| L | embedded | letters | Kota Batu | Jawa Timur | sí | Símbolo de serie para el prefijo N. Denota el círculo al principio de la serie después del número. |
| M | embedded | letters | Kabupaten Probolinggo | Jawa Timur | sí | Símbolo de serie para el prefijo N. Denota el círculo al principio de la serie después del número. |
| N | embedded | letters | Kabupaten Probolinggo | Jawa Timur | sí | Símbolo de serie para el prefijo N. Denota el círculo al principio de la serie después del número. |
| O | embedded | letters | Kabupaten Probolinggo | Jawa Timur | sí | Símbolo de serie para el prefijo N. Denota el círculo al principio de la serie después del número. |
| P | embedded | letters | Kota Probolinggo | Jawa Timur | sí | Símbolo de serie para el prefijo N. Denota el círculo al principio de la serie después del número. |
| Q | embedded | letters | Kota Probolinggo | Jawa Timur | sí | Símbolo de serie para el prefijo N. Denota el círculo al principio de la serie después del número. |
| R | embedded | letters | Kota Probolinggo | Jawa Timur | sí | Símbolo de serie para el prefijo N. Denota el círculo al principio de la serie después del número. |
| T | embedded | letters | Kabupaten Pasuruan | Jawa Timur | sí | Símbolo de serie para el prefijo N. Denota el círculo al principio de la serie después del número. |
| U | embedded | letters | Lumajang | Jawa Timur | sí | Símbolo de serie para el prefijo N. Denota el círculo al principio de la serie después del número. |
| V | embedded | letters | Kota Pasuruan | Jawa Timur | sí | Símbolo de serie para el prefijo N. Denota el círculo al principio de la serie después del número. |
| W | embedded | letters | Kota Pasuruan | Jawa Timur | sí | Símbolo de serie para el prefijo N. Denota el círculo al principio de la serie después del número. |
| X | embedded | letters | Kota Pasuruan | Jawa Timur | sí | Símbolo de serie para el prefijo N. Denota el círculo al principio de la serie después del número. |
| Y | embedded | letters | Lumajang | Jawa Timur | sí | Símbolo de serie para el prefijo N. Denota el círculo al principio de la serie después del número. |
| Z | embedded | letters | Lumajang | Jawa Timur | sí | Símbolo de serie para el prefijo N. Denota el círculo al principio de la serie después del número. |
| A | embedded | letters | Bondowoso | Jawa Timur | sí | Símbolo de serie para el prefijo P. Denota el círculo al principio de la serie después del número. |
| B | embedded | letters | Bondowoso | Jawa Timur | sí | Símbolo de serie para el prefijo P. Denota el círculo al principio de la serie después del número. |
| C | embedded | letters | Bondowoso | Jawa Timur | sí | Símbolo de serie para el prefijo P. Denota el círculo al principio de la serie después del número. |
| D | embedded | letters | Situbondo | Jawa Timur | sí | Símbolo de serie para el prefijo P. Denota el círculo al principio de la serie después del número. |
| E | embedded | letters | Situbondo | Jawa Timur | sí | Símbolo de serie para el prefijo P. Denota el círculo al principio de la serie después del número. |
| F | embedded | letters | Situbondo | Jawa Timur | sí | Símbolo de serie para el prefijo P. Denota el círculo al principio de la serie después del número. |
| G | embedded | letters | Jember | Jawa Timur | sí | Símbolo de serie para el prefijo P. Denota el círculo al principio de la serie después del número. |
| H | embedded | letters | Jember | Jawa Timur | sí | Símbolo de serie para el prefijo P. Denota el círculo al principio de la serie después del número. |
| I | embedded | letters | Jember | Jawa Timur | sí | Símbolo de serie para el prefijo P. Denota el círculo al principio de la serie después del número. |
| J | embedded | letters | Jember | Jawa Timur | sí | Símbolo de serie para el prefijo P. Denota el círculo al principio de la serie después del número. |
| K | embedded | letters | Jember | Jawa Timur | sí | Símbolo de serie para el prefijo P. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| L | embedded | letters | Jember | Jawa Timur | sí | Símbolo de serie para el prefijo P. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| M | embedded | letters | Jember | Jawa Timur | sí | Símbolo de serie para el prefijo P. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| N | embedded | letters | Jember | Jawa Timur | sí | Símbolo de serie para el prefijo P. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| O | embedded | letters | Jember | Jawa Timur | sí | Símbolo de serie para el prefijo P. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| P | embedded | letters | Jember | Jawa Timur | sí | Símbolo de serie para el prefijo P. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| Q | embedded | letters | Banyuwangi | Jawa Timur | sí | Símbolo de serie para el prefijo P. Denota el círculo al principio de la serie después del número. |
| R | embedded | letters | Banyuwangi | Jawa Timur | sí | Símbolo de serie para el prefijo P. Denota el círculo al principio de la serie después del número. |
| S | embedded | letters | Banyuwangi | Jawa Timur | sí | Símbolo de serie para el prefijo P. Denota el círculo al principio de la serie después del número. |
| T | embedded | letters | Banyuwangi | Jawa Timur | sí | Símbolo de serie para el prefijo P. Denota el círculo al principio de la serie después del número. |
| U | embedded | letters | Banyuwangi | Jawa Timur | sí | Símbolo de serie para el prefijo P. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| V | embedded | letters | Banyuwangi | Jawa Timur | sí | Símbolo de serie para el prefijo P. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| W | embedded | letters | Banyuwangi | Jawa Timur | sí | Símbolo de serie para el prefijo P. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| X | embedded | letters | Banyuwangi | Jawa Timur | sí | Símbolo de serie para el prefijo P. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| Y | embedded | letters | Banyuwangi | Jawa Timur | sí | Símbolo de serie para el prefijo P. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| Z | embedded | letters | Banyuwangi | Jawa Timur | sí | Símbolo de serie para el prefijo P. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| A | embedded | letters | Kota Jayapura | Papua | sí | caracteres de serie para el prefijo PA. Denota el círculo al principio de la serie después del número. |
| C | embedded | letters | Biak Numfor | Papua | sí | caracteres de serie para el prefijo PA. Denota el círculo al principio de la serie después del número. |
| F | embedded | letters | Kota Jayapura | Papua | sí | caracteres de serie para el prefijo PA. Denota el círculo al principio de la serie después del número. |
| J | embedded | letters | Jayapura | Papua | sí | caracteres de serie para el prefijo PA. Denota el círculo al principio de la serie después del número. |
| L | embedded | letters | Kepulauan Yapen | Papua | sí | caracteres de serie para el prefijo PA. Denota el círculo al principio de la serie después del número. |
| N | embedded | letters | Waropen | Papua | sí | caracteres de serie para el prefijo PA. Denota el círculo al principio de la serie después del número. |
| Q | embedded | letters | Keerom | Papua | sí | caracteres de serie para el prefijo PA. Denota el círculo al principio de la serie después del número. |
| R | embedded | letters | Kota Jayapura | Papua | sí | caracteres de serie para el prefijo PA. Denota el círculo al principio de la serie después del número. |
| S | embedded | letters | Sarmi | Papua | sí | caracteres de serie para el prefijo PA. Denota el círculo al principio de la serie después del número. |
| U | embedded | letters | Supiori | Papua | sí | caracteres de serie para el prefijo PA. Denota el círculo al principio de la serie después del número. |
| X | embedded | letters | Mamberamo Raya | Papua | sí | caracteres de serie para el prefijo PA. Denota el círculo al principio de la serie después del número. |
| B | embedded | letters | Teluk Bintuni | Papua Barat | sí | caracteres de serie para el prefijo PB. Denota el círculo al principio de la serie después del número. |
| D | embedded | letters | Pegunungan Arfak | Papua Barat | sí | caracteres de serie para el prefijo PB. Denota el círculo al principio de la serie después del número. |
| F | embedded | letters | Fakfak | Papua Barat | sí | caracteres de serie para el prefijo PB. Denota el círculo al principio de la serie después del número. |
| G | embedded | letters | Manokwari | Papua Barat | sí | caracteres de serie para el prefijo PB. Denota el círculo al principio de la serie después del número. |
| H | embedded | letters | Manokwari | Papua Barat | sí | caracteres de serie para el prefijo PB. Denota el círculo al principio de la serie después del número. |
| K | embedded | letters | Kaimana | Papua Barat | sí | caracteres de serie para el prefijo PB. Denota el círculo al principio de la serie después del número. |
| L | embedded | letters | Manokwari Selatan | Papua Barat | sí | caracteres de serie para el prefijo PB. Denota el círculo al principio de la serie después del número. |
| M | embedded | letters | Manokwari | Papua Barat | sí | caracteres de serie para el prefijo PB. Denota el círculo al principio de la serie después del número. |
| W | embedded | letters | Teluk Wondama | Papua Barat | sí | caracteres de serie para el prefijo PB. Denota el círculo al principio de la serie después del número. |
| A | embedded | letters | Jayawijaya | Papua Pegunungan | sí | Serial characters to the prefix PG. Denota el círculo al principio de la serie después del número. |
| F | embedded | letters | Pegunungan Bintang | Papua Pegunungan | sí | Serial characters to the prefix PG. Denota el círculo al principio de la serie después del número. |
| J | embedded | letters | Yahukimo | Papua Pegunungan | sí | Serial characters to the prefix PG. Denota el círculo al principio de la serie después del número. |
| N | embedded | letters | Tolikara | Papua Pegunungan | sí | Serial characters to the prefix PG. Denota el círculo al principio de la serie después del número. |
| W | embedded | letters | Lanny Jaya | Papua Pegunungan | sí | Serial characters to the prefix PG. Denota el círculo al principio de la serie después del número. |
| X | embedded | letters | Nduga | Papua Pegunungan | sí | Serial characters to the prefix PG. Denota el círculo al principio de la serie después del número. |
| A | embedded | letters | Merauke | Papua Selatan | sí | caracteres de serie para el prefijo PS. Denota el círculo al principio de la serie después del número. |
| V | embedded | letters | Boven Digoel | Papua Selatan | sí | caracteres de serie para el prefijo PS. Denota el círculo al principio de la serie después del número. |
| A | embedded | letters | Nabire | Papua Tengah | sí | Los caracteres de serie para el prefijo PT. Denota el círculo al principio de la serie después del número. |
| E | embedded | letters | Dogiyai | Papua Tengah | sí | Los caracteres de serie para el prefijo PT. Denota el círculo al principio de la serie después del número. |
| K | embedded | letters | Deiyai | Papua Tengah | sí | Los caracteres de serie para el prefijo PT. Denota el círculo al principio de la serie después del número. |
| L | embedded | letters | Mimika | Papua Tengah | sí | Los caracteres de serie para el prefijo PT. Denota el círculo al principio de la serie después del número. |
| M | embedded | letters | Mimika | Papua Tengah | sí | Los caracteres de serie para el prefijo PT. Denota el círculo al principio de la serie después del número. |
| N | embedded | letters | Mimika | Papua Tengah | sí | Los caracteres de serie para el prefijo PT. Denota el círculo al principio de la serie después del número. |
| P | embedded | letters | Paniai | Papua Tengah | sí | Los caracteres de serie para el prefijo PT. Denota el círculo al principio de la serie después del número. |
| S | embedded | letters | Puncak Jaya | Papua Tengah | sí | Los caracteres de serie para el prefijo PT. Denota el círculo al principio de la serie después del número. |
| V | embedded | letters | Intan Jaya | Papua Tengah | sí | Los caracteres de serie para el prefijo PT. Denota el círculo al principio de la serie después del número. |
| Y | embedded | letters | Puncak | Papua Tengah | sí | Los caracteres de serie para el prefijo PT. Denota el círculo al principio de la serie después del número. |
| A | embedded | letters | Kota Sorong | Papua Barat Daya | sí | caracteres de serie para el prefijo PY. Denota el círculo al principio de la serie después del número. |
| E | embedded | letters | Sorong | Papua Barat Daya | sí | caracteres de serie para el prefijo PY. Denota el círculo al principio de la serie después del número. |
| K | embedded | letters | Raja Ampat | Papua Barat Daya | sí | caracteres de serie para el prefijo PY. Denota el círculo al principio de la serie después del número. |
| M | embedded | letters | Maybrat | Papua Barat Daya | sí | caracteres de serie para el prefijo PY. Denota el círculo al principio de la serie después del número. |
| Q | embedded | letters | Tambrauw | Papua Barat Daya | sí | caracteres de serie para el prefijo PY. Denota el círculo al principio de la serie después del número. |
| T | embedded | letters | Sorong Selatan | Papua Barat Daya | sí | caracteres de serie para el prefijo PY. Denota el círculo al principio de la serie después del número. |
| A | suffix | letters | Banyumas | Jawa Tengah | sí | Símbolo de serie para el prefijo R. Denota el círculo al final de la serie. |
| B | suffix | letters | Cilacap | Jawa Tengah | sí | Símbolo de serie para el prefijo R. Denota el círculo al final de la serie. |
| C | suffix | letters | Purbalingga | Jawa Tengah | sí | Símbolo de serie para el prefijo R. Denota el círculo al final de la serie. |
| D | suffix | letters | Banjarnegara | Jawa Tengah | sí | Símbolo de serie para el prefijo R. Denota el círculo al final de la serie. |
| E | suffix | letters | Banyumas | Jawa Tengah | sí | Símbolo de serie para el prefijo R. Denota el círculo al final de la serie. |
| F | suffix | letters | Cilacap | Jawa Tengah | sí | Símbolo de serie para el prefijo R. Denota el círculo al final de la serie. |
| G | suffix | letters | Banyumas | Jawa Tengah | sí | Símbolo de serie para el prefijo R. Denota el círculo al final de la serie. |
| H | suffix | letters | Banyumas | Jawa Tengah | sí | Símbolo de serie para el prefijo R. Denota el círculo al final de la serie. |
| I | suffix | letters | Banjarnegara | Jawa Tengah | sí | Símbolo de serie para el prefijo R. Denota el círculo al final de la serie. |
| J | suffix | letters | Banyumas | Jawa Tengah | sí | Símbolo de serie para el prefijo R. Denota el círculo al final de la serie. Sólo se utiliza para motocicletas en la mesa. |
| K | suffix | letters | Cilacap | Jawa Tengah | sí | Símbolo de serie para el prefijo R. Denota el círculo al final de la serie. |
| L | suffix | letters | Purbalingga | Jawa Tengah | sí | Símbolo de serie para el prefijo R. Denota el círculo al final de la serie. |
| M | suffix | letters | Banjarnegara | Jawa Tengah | sí | Símbolo de serie para el prefijo R. Denota el círculo al final de la serie. |
| N | suffix | letters | Cilacap | Jawa Tengah | sí | Símbolo de serie para el prefijo R. Denota el círculo al final de la serie. |
| O | suffix | letters | Banjarnegara | Jawa Tengah | sí | Símbolo de serie para el prefijo R. Denota el círculo al final de la serie. |
| P | suffix | letters | Cilacap | Jawa Tengah | sí | Símbolo de serie para el prefijo R. Denota el círculo al final de la serie. Sólo se utiliza para motocicletas en la mesa. |
| Q | suffix | letters | Purbalingga | Jawa Tengah | sí | Símbolo de serie para el prefijo R. Denota el círculo al final de la serie. |
| R | suffix | letters | Banyumas | Jawa Tengah | sí | Símbolo de serie para el prefijo R. Denota el círculo al final de la serie. Sólo se utiliza para motocicletas en la mesa. |
| S | suffix | letters | Banyumas | Jawa Tengah | sí | Símbolo de serie para el prefijo R. Denota el círculo al final de la serie. Sólo se utiliza para motocicletas en la mesa. |
| T | suffix | letters | Cilacap | Jawa Tengah | sí | Símbolo de serie para el prefijo R. Denota el círculo al final de la serie. Sólo se utiliza para motocicletas en la mesa. |
| U | suffix | letters | Purbalingga | Jawa Tengah | sí | Símbolo de serie para el prefijo R. Denota el círculo al final de la serie. |
| V | suffix | letters | Purbalingga | Jawa Tengah | sí | Símbolo de serie para el prefijo R. Denota el círculo al final de la serie. Sólo se utiliza para motocicletas en la mesa. |
| W | suffix | letters | Banjarnegara | Jawa Tengah | sí | Símbolo de serie para el prefijo R. Denota el círculo al final de la serie. Sólo se utiliza para motocicletas en la mesa. |
| Y | suffix | letters | Banjarnegara | Jawa Tengah | sí | Símbolo de serie para el prefijo R. Denota el círculo al final de la serie. Sólo se utiliza para motocicletas en la mesa. |
| Z | suffix | letters | Purbalingga | Jawa Tengah | sí | Símbolo de serie para el prefijo R. Denota el círculo al final de la serie. Sólo se utiliza para motocicletas en la mesa. |
| A | embedded | letters | Bojonegoro | Jawa Timur | sí | Símbolo de serie para el prefijo S. Indica el círculo al principio de la serie después del número. |
| B | embedded | letters | Bojonegoro | Jawa Timur | sí | Símbolo de serie para el prefijo S. Indica el círculo al principio de la serie después del número. |
| C | embedded | letters | Bojonegoro | Jawa Timur | sí | Símbolo de serie para el prefijo S. Indica el círculo al principio de la serie después del número. |
| D | embedded | letters | Bojonegoro | Jawa Timur | sí | Símbolo de serie para el prefijo S. Indica el círculo al principio de la serie después del número. |
| E | embedded | letters | Tuban | Jawa Timur | sí | Símbolo de serie para el prefijo S. Indica el círculo al principio de la serie después del número. |
| F | embedded | letters | Tuban | Jawa Timur | sí | Símbolo de serie para el prefijo S. Indica el círculo al principio de la serie después del número. |
| G | embedded | letters | Tuban | Jawa Timur | sí | Símbolo de serie para el prefijo S. Indica el círculo al principio de la serie después del número. |
| H | embedded | letters | Tuban | Jawa Timur | sí | Símbolo de serie para el prefijo S. Indica el círculo al principio de la serie después del número. |
| I | embedded | letters | Tuban | Jawa Timur | sí | Símbolo de serie para el prefijo S. Indica el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| J | embedded | letters | Lamongan | Jawa Timur | sí | Símbolo de serie para el prefijo S. Indica el círculo al principio de la serie después del número. |
| K | embedded | letters | Lamongan | Jawa Timur | sí | Símbolo de serie para el prefijo S. Indica el círculo al principio de la serie después del número. |
| L | embedded | letters | Lamongan | Jawa Timur | sí | Símbolo de serie para el prefijo S. Indica el círculo al principio de la serie después del número. |
| M | embedded | letters | Lamongan | Jawa Timur | sí | Símbolo de serie para el prefijo S. Indica el círculo al principio de la serie después del número. |
| N | embedded | letters | Kabupaten Mojokerto | Jawa Timur | sí | Símbolo de serie para el prefijo S. Indica el círculo al principio de la serie después del número. |
| O | embedded | letters | Jombang | Jawa Timur | sí | Símbolo de serie para el prefijo S. Indica el círculo al principio de la serie después del número. |
| P | embedded | letters | Kabupaten Mojokerto | Jawa Timur | sí | Símbolo de serie para el prefijo S. Indica el círculo al principio de la serie después del número. |
| Q | embedded | letters | Kabupaten Mojokerto | Jawa Timur | sí | Símbolo de serie para el prefijo S. Indica el círculo al principio de la serie después del número. |
| R | embedded | letters | Kabupaten Mojokerto | Jawa Timur | sí | Símbolo de serie para el prefijo S. Indica el círculo al principio de la serie después del número. |
| S | embedded | letters | Kota Mojokerto | Jawa Timur | sí | Símbolo de serie para el prefijo S. Indica el círculo al principio de la serie después del número. |
| T | embedded | letters | Kota Mojokerto | Jawa Timur | sí | Símbolo de serie para el prefijo S. Indica el círculo al principio de la serie después del número. |
| U | embedded | letters | Kota Mojokerto | Jawa Timur | sí | Símbolo de serie para el prefijo S. Indica el círculo al principio de la serie después del número. |
| V | embedded | letters | Kota Mojokerto | Jawa Timur | sí | Símbolo de serie para el prefijo S. Indica el círculo al principio de la serie después del número. |
| W | embedded | letters | Jombang | Jawa Timur | sí | Símbolo de serie para el prefijo S. Indica el círculo al principio de la serie después del número. |
| X | embedded | letters | Jombang | Jawa Timur | sí | Símbolo de serie para el prefijo S. Indica el círculo al principio de la serie después del número. |
| Y | embedded | letters | Jombang | Jawa Timur | sí | Símbolo de serie para el prefijo S. Indica el círculo al principio de la serie después del número. |
| Z | embedded | letters | Jombang | Jawa Timur | sí | Símbolo de serie para el prefijo S. Indica el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| A | embedded | letters | Purwakarta | Jawa Barat | sí | Símbolo de serie para el prefijo T. Denota el círculo al principio de la serie después del número. |
| B | embedded | letters | Purwakarta | Jawa Barat | sí | Símbolo de serie para el prefijo T. Denota el círculo al principio de la serie después del número. |
| C | embedded | letters | Purwakarta | Jawa Barat | sí | Símbolo de serie para el prefijo T. Denota el círculo al principio de la serie después del número. |
| D | embedded | letters | Karawang | Jawa Barat | sí | Símbolo de serie para el prefijo T. Denota el círculo al principio de la serie después del número. |
| E | embedded | letters | Karawang | Jawa Barat | sí | Símbolo de serie para el prefijo T. Denota el círculo al principio de la serie después del número. |
| F | embedded | letters | Karawang | Jawa Barat | sí | Símbolo de serie para el prefijo T. Denota el círculo al principio de la serie después del número. |
| G | embedded | letters | Karawang | Jawa Barat | sí | Símbolo de serie para el prefijo T. Denota el círculo al principio de la serie después del número. |
| H | embedded | letters | Karawang | Jawa Barat | sí | Símbolo de serie para el prefijo T. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| I | embedded | letters | Purwakarta | Jawa Barat | sí | Símbolo de serie para el prefijo T. Denota el círculo al principio de la serie después del número. |
| J | embedded | letters | Purwakarta | Jawa Barat | sí | Símbolo de serie para el prefijo T. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| K | embedded | letters | Karawang | Jawa Barat | sí | Símbolo de serie para el prefijo T. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| L | embedded | letters | Karawang | Jawa Barat | sí | Símbolo de serie para el prefijo T. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| M | embedded | letters | Karawang | Jawa Barat | sí | Símbolo de serie para el prefijo T. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| N | embedded | letters | Karawang | Jawa Barat | sí | Símbolo de serie para el prefijo T. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| O | embedded | letters | Karawang | Jawa Barat | sí | Símbolo de serie para el prefijo T. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| P | embedded | letters | Karawang | Jawa Barat | sí | Símbolo de serie para el prefijo T. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| Q | embedded | letters | Karawang | Jawa Barat | sí | Símbolo de serie para el prefijo T. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| R | embedded | letters | Karawang | Jawa Barat | sí | Símbolo de serie para el prefijo T. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| S | embedded | letters | Karawang | Jawa Barat | sí | Símbolo de serie para el prefijo T. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| T | embedded | letters | Subang | Jawa Barat | sí | Símbolo de serie para el prefijo T. Denota el círculo al principio de la serie después del número. |
| U | embedded | letters | Subang | Jawa Barat | sí | Símbolo de serie para el prefijo T. Denota el círculo al principio de la serie después del número. |
| V | embedded | letters | Subang | Jawa Barat | sí | Símbolo de serie para el prefijo T. Denota el círculo al principio de la serie después del número. |
| W | embedded | letters | Subang | Jawa Barat | sí | Símbolo de serie para el prefijo T. Denota el círculo al principio de la serie después del número. |
| X | embedded | letters | Subang | Jawa Barat | sí | Símbolo de serie para el prefijo T. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| Y | embedded | letters | Subang | Jawa Barat | sí | Símbolo de serie para el prefijo T. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| Z | embedded | letters | Subang | Jawa Barat | sí | Símbolo de serie para el prefijo T. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| A | embedded | letters | Gresik | Jawa Timur | sí | Símbolo de serie para el prefijo W. Denota el círculo al principio de la serie después del número. |
| B | embedded | letters | Gresik | Jawa Timur | sí | Símbolo de serie para el prefijo W. Denota el círculo al principio de la serie después del número. |
| C | embedded | letters | Gresik | Jawa Timur | sí | Símbolo de serie para el prefijo W. Denota el círculo al principio de la serie después del número. |
| D | embedded | letters | Gresik | Jawa Timur | sí | Símbolo de serie para el prefijo W. Denota el círculo al principio de la serie después del número. |
| E | embedded | letters | Gresik | Jawa Timur | sí | Símbolo de serie para el prefijo W. Denota el círculo al principio de la serie después del número. Sólo se utiliza para motocicletas en la tabla. |
| F | embedded | letters | Gresik | Jawa Timur | sí | Símbolo de serie para el prefijo W. Denota el círculo al principio de la serie después del número. Sólo se utiliza para motocicletas en la tabla. |
| G | embedded | letters | Gresik | Jawa Timur | sí | Símbolo de serie para el prefijo W. Denota el círculo al principio de la serie después del número. Sólo se utiliza para motocicletas en la tabla. |
| H | embedded | letters | Gresik | Jawa Timur | sí | Símbolo de serie para el prefijo W. Denota el círculo al principio de la serie después del número. Sólo se utiliza para motocicletas en la tabla. |
| I | embedded | letters | Gresik | Jawa Timur | sí | Símbolo de serie para el prefijo W. Denota el círculo al principio de la serie después del número. Sólo se utiliza para motocicletas en la tabla. |
| J | embedded | letters | Gresik | Jawa Timur | sí | Símbolo de serie para el prefijo W. Denota el círculo al principio de la serie después del número. Sólo se utiliza para motocicletas en la tabla. |
| K | embedded | letters | Gresik | Jawa Timur | sí | Símbolo de serie para el prefijo W. Denota el círculo al principio de la serie después del número. Sólo se utiliza para motocicletas en la tabla. |
| L | embedded | letters | Gresik | Jawa Timur | sí | Símbolo de serie para el prefijo W. Denota el círculo al principio de la serie después del número. Sólo se utiliza para motocicletas en la tabla. |
| M | embedded | letters | Gresik | Jawa Timur | sí | Símbolo de serie para el prefijo W. Denota el círculo al principio de la serie después del número. Sólo se utiliza para motocicletas en la tabla. |
| N | embedded | letters | Sidoarjo | Jawa Timur | sí | Símbolo de serie para el prefijo W. Denota el círculo al principio de la serie después del número. |
| O | embedded | letters | Sidoarjo | Jawa Timur | sí | Símbolo de serie para el prefijo W. Denota el círculo al principio de la serie después del número. |
| P | embedded | letters | Sidoarjo | Jawa Timur | sí | Símbolo de serie para el prefijo W. Denota el círculo al principio de la serie después del número. |
| Q | embedded | letters | Sidoarjo | Jawa Timur | sí | Símbolo de serie para el prefijo W. Denota el círculo al principio de la serie después del número. |
| R | embedded | letters | Sidoarjo | Jawa Timur | sí | Símbolo de serie para el prefijo W. Denota el círculo al principio de la serie después del número. Sólo se utiliza para motocicletas en la tabla. |
| S | embedded | letters | Sidoarjo | Jawa Timur | sí | Símbolo de serie para el prefijo W. Denota el círculo al principio de la serie después del número. Sólo se utiliza para motocicletas en la tabla. |
| T | embedded | letters | Sidoarjo | Jawa Timur | sí | Símbolo de serie para el prefijo W. Denota el círculo al principio de la serie después del número. Sólo se utiliza para motocicletas en la tabla. |
| U | embedded | letters | Sidoarjo | Jawa Timur | sí | Símbolo de serie para el prefijo W. Denota el círculo al principio de la serie después del número. Sólo se utiliza para motocicletas en la tabla. |
| V | embedded | letters | Sidoarjo | Jawa Timur | sí | Símbolo de serie para el prefijo W. Denota el círculo al principio de la serie después del número. Sólo se utiliza para motocicletas en la tabla. |
| W | embedded | letters | Sidoarjo | Jawa Timur | sí | Símbolo de serie para el prefijo W. Denota el círculo al principio de la serie después del número. Sólo se utiliza para motocicletas en la tabla. |
| X | embedded | letters | Sidoarjo | Jawa Timur | sí | Símbolo de serie para el prefijo W. Denota el círculo al principio de la serie después del número. Sólo se utiliza para motocicletas en la tabla. |
| Y | embedded | letters | Sidoarjo | Jawa Timur | sí | Símbolo de serie para el prefijo W. Denota el círculo al principio de la serie después del número. Sólo se utiliza para motocicletas en la tabla. |
| Z | embedded | letters | Sidoarjo | Jawa Timur | sí | Símbolo de serie para el prefijo W. Denota el círculo al principio de la serie después del número. Sólo se utiliza para motocicletas en la tabla. |
| A | embedded | letters | Sumedang | Jawa Barat | sí | Símbolo de serie para el prefijo Z. Denota el círculo al principio de la serie después del número. |
| B | embedded | letters | Sumedang | Jawa Barat | sí | Símbolo de serie para el prefijo Z. Denota el círculo al principio de la serie después del número. |
| C | embedded | letters | Sumedang | Jawa Barat | sí | Símbolo de serie para el prefijo Z. Denota el círculo al principio de la serie después del número. |
| D | embedded | letters | Garut | Jawa Barat | sí | Símbolo de serie para el prefijo Z. Denota el círculo al principio de la serie después del número. |
| E | embedded | letters | Garut | Jawa Barat | sí | Símbolo de serie para el prefijo Z. Denota el círculo al principio de la serie después del número. |
| F | embedded | letters | Garut | Jawa Barat | sí | Símbolo de serie para el prefijo Z. Denota el círculo al principio de la serie después del número. |
| G | embedded | letters | Garut | Jawa Barat | sí | Símbolo de serie para el prefijo Z. Denota el círculo al principio de la serie después del número. |
| H | embedded | letters | Kota Tasikmalaya | Jawa Barat | sí | Símbolo de serie para el prefijo Z. Denota el círculo al principio de la serie después del número. |
| I | embedded | letters | Kota Tasikmalaya | Jawa Barat | sí | Símbolo de serie para el prefijo Z. Denota el círculo al principio de la serie después del número. |
| J | embedded | letters | Kota Tasikmalaya | Jawa Barat | sí | Símbolo de serie para el prefijo Z. Denota el círculo al principio de la serie después del número. |
| K | embedded | letters | Kota Tasikmalaya | Jawa Barat | sí | Símbolo de serie para el prefijo Z. Denota el círculo al principio de la serie después del número. |
| L | embedded | letters | Kota Tasikmalaya | Jawa Barat | sí | Símbolo de serie para el prefijo Z. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| M | embedded | letters | Kota Tasikmalaya | Jawa Barat | sí | Símbolo de serie para el prefijo Z. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| N | embedded | letters | Kabupaten Tasikmalaya | Jawa Barat | sí | Símbolo de serie para el prefijo Z. Denota el círculo al principio de la serie después del número. |
| O | embedded | letters | Kabupaten Tasikmalaya | Jawa Barat | sí | Símbolo de serie para el prefijo Z. Denota el círculo al principio de la serie después del número. |
| P | embedded | letters | Kabupaten Tasikmalaya | Jawa Barat | sí | Símbolo de serie para el prefijo Z. Denota el círculo al principio de la serie después del número. |
| Q | embedded | letters | Kabupaten Tasikmalaya | Jawa Barat | sí | Símbolo de serie para el prefijo Z. Denota el círculo al principio de la serie después del número. |
| R | embedded | letters | Kabupaten Tasikmalaya | Jawa Barat | sí | Símbolo de serie para el prefijo Z. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| S | embedded | letters | Kabupaten Tasikmalaya | Jawa Barat | sí | Símbolo de serie para el prefijo Z. Denota el círculo al principio de la serie después del número. Únicamente utilizado para motocicletas en la tabla. |
| T | embedded | letters | Ciamis | Jawa Barat | sí | Símbolo de serie para el prefijo Z. Denota el círculo al principio de la serie después del número. |
| U | embedded | letters | Pangandaran | Jawa Barat | sí | Símbolo de serie para el prefijo Z. Denota el círculo al principio de la serie después del número. |
| V | embedded | letters | Ciamis | Jawa Barat | sí | Símbolo de serie para el prefijo Z. Denota el círculo al principio de la serie después del número. |
| W | embedded | letters | Ciamis | Jawa Barat | sí | Símbolo de serie para el prefijo Z. Denota el círculo al principio de la serie después del número. |
| X | embedded | letters | Kota Banjar | Jawa Barat | sí | Símbolo de serie para el prefijo Z. Denota el círculo al principio de la serie después del número. |
| Y | embedded | letters | Kota Banjar | Jawa Barat | sí | Símbolo de serie para el prefijo Z. Denota el círculo al principio de la serie después del número. |
| Z | embedded | letters | Kota Banjar | Jawa Barat | sí | Símbolo de serie para el prefijo Z. Denota el círculo al principio de la serie después del número. |
| BR | prefix | letters | Kalimantan Barat | Indonesien | no | histórico; sustituido por KB. |
| DF | prefix | letters | Timor Timur | Indonesien | no | Histórico 1976-1999 durante la ocupación indonesia. La anexión no fue reconocida internacionalmente; la zona es ahora Timor-Leste. |
| DS | prefix | letters | Papua und Papua Barat | Indonesien | no | Histórico: Papúa hasta julio 2016 y Papúa Barat hasta mayo 2013. |
| BP | prefix | letters | Belitung | Hindia Belanda | no | Históricamente: en la lista de 1917, BP significa Belitung. Hoy BP es Kepulauan Riau. |
| SB | prefix | letters | Kota Surabaya | Jawa Timur | sí | vehículos no motorizados, Becak. Ejemplo SB 4728 AA. Emitido por la ciudad, no Korlantas. |
| YB | prefix | letters | Daerah Istimewa Yogyakarta | Indonesien | sí | vehículos no motorizados, Becak. Ejemplo YB 0886 KTB. |
| YK | prefix | letters | Daerah Istimewa Yogyakarta | Indonesien | sí | vehículos no motorizados, carruaje de caballo. Ejemplo YK 0255 KTB. |
| KS | prefix | letters | Kota Surakarta | Jawa Tengah | sí | vehículos no motorizados, Becak. Ejemplo KS 001. |
| BS | suffix | letters | Kota Banjarmasin | Kalimantan Selatan | sí | Los vehículos no motorizados, Becak. Sólo al final, ejemplo DA 100 BS. |
