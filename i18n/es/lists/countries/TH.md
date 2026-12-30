# Tailandia (TH)

- Continente: Asia
- Registros: 158 (155 activos, 3 inactivos)
- Datos: [`TH.json`](../../data/countries/TH.json)
- Notas: [`TH.md`](../../notes/TH.md)
- Fuentes: [`TH.md`](../../sources/TH.md)

## Información adicional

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

## Fuentes

# Fuentes TH

- https://en.wikipedia.org/wiki/Vehicle_registration_plates_of_Thailand
- https://th.wikipedia.org/wiki/ป้ายทะเบียนรถของประเทศไทย
- https://matriculasdelmundo.com/en/thailand.html
- https://bkkphotographer.wordpress.com/wp-content/uploads/2009/09/vehicle-registration-plates-of-thailand-v0-2.pdf
- http://tambon.blogspot.com/2010/03/truck-registration-province-codes.html
- http://www.gpstrackingthailand.com/2017/04/blog-post.html
- https://huggingface.co/datasets/kritsangthong/thai-provinces
- https://www.worldlease.co.th/news-2554018.html
- https://www.dlt-inspection.info/dlt/indexn/pdf/2-2022-11-22_15_22.pdf

## Códigos

| Código | Posición | Tipo | Región | Región superior | Activo | Notas |
| --- | --- | --- | --- | --- | --- | --- |
| กรุงเทพมหานคร | suffix | letters | Bangkok | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| สมุทรปราการ | suffix | letters | Samut Prakan | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| นนทบุรี | suffix | letters | Nonthaburi | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| ปทุมธานี | suffix | letters | Pathum Thani | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| พระนครศรีอยุธยา | suffix | letters | Phra Nakhon Si Ayutthaya | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| อ่างทอง | suffix | letters | Ang Thong | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| ลพบุรี | suffix | letters | Lop Buri | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| สิงห์บุรี | suffix | letters | Sing Buri | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| ชัยนาท | suffix | letters | Chai Nat | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| สระบุรี | suffix | letters | Saraburi | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| ชลบุรี | suffix | letters | Chon Buri | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| ระยอง | suffix | letters | Rayong | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| จันทบุรี | suffix | letters | Chanthaburi | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| ตราด | suffix | letters | Trat | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| ฉะเชิงเทรา | suffix | letters | Chachoengsao | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| ปราจีนบุรี | suffix | letters | Prachin Buri | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| นครนายก | suffix | letters | Nakhon Nayok | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| สระแก้ว | suffix | letters | Sa Kaeo | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| นครราชสีมา | suffix | letters | Nakhon Ratchasima | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| บุรีรัมย์ | suffix | letters | Buri Ram | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| สุรินทร์ | suffix | letters | Surin | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| ศรีสะเกษ | suffix | letters | Si Sa Ket | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| อุบลราชธานี | suffix | letters | Ubon Ratchathani | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| ยโสธร | suffix | letters | Yasothon | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| ชัยภูมิ | suffix | letters | Chaiyaphum | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| อำนาจเจริญ | suffix | letters | Amnat Charoen | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| บึงกาฬ | suffix | letters | Bueng Kan | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). Provincia desde 2011. |
| หนองบัวลำภู | suffix | letters | Nong Bua Lam Phu | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| ขอนแก่น | suffix | letters | Khon Kaen | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| อุดรธานี | suffix | letters | Udon Thani | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| เลย | suffix | letters | Loei | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| หนองคาย | suffix | letters | Nong Khai | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| มหาสารคาม | suffix | letters | Maha Sarakham | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| ร้อยเอ็ด | suffix | letters | Roi Et | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| กาฬสินธุ์ | suffix | letters | Kalasin | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| สกลนคร | suffix | letters | Sakon Nakhon | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| นครพนม | suffix | letters | Nakhon Phanom | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| มุกดาหาร | suffix | letters | Mukdahan | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| เชียงใหม่ | suffix | letters | Chiang Mai | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| ลำพูน | suffix | letters | Lamphun | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| ลำปาง | suffix | letters | Lampang | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| อุตรดิตถ์ | suffix | letters | Uttaradit | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| แพร่ | suffix | letters | Phrae | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| น่าน | suffix | letters | Nan | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| พะเยา | suffix | letters | Phayao | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| เชียงราย | suffix | letters | Chiang Rai | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| แม่ฮ่องสอน | suffix | letters | Mae Hong Son | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| นครสวรรค์ | suffix | letters | Nakhon Sawan | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| อุทัยธานี | suffix | letters | Uthai Thani | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| กำแพงเพชร | suffix | letters | Kamphaeng Phet | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| ตาก | suffix | letters | Tak | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| สุโขทัย | suffix | letters | Sukhothai | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| พิษณุโลก | suffix | letters | Phitsanulok | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| พิจิตร | suffix | letters | Phichit | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| เพชรบูรณ์ | suffix | letters | Phetchabun | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| ราชบุรี | suffix | letters | Ratchaburi | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| กาญจนบุรี | suffix | letters | Kanchanaburi | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| สุพรรณบุรี | suffix | letters | Suphan Buri | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| นครปฐม | suffix | letters | Nakhon Pathom | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| สมุทรสาคร | suffix | letters | Samut Sakhon | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| สมุทรสงคราม | suffix | letters | Samut Songkhram | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| เพชรบุรี | suffix | letters | Phetchaburi | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| ประจวบคีรีขันธ์ | suffix | letters | Prachuap Khiri Khan | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| นครศรีธรรมราช | suffix | letters | Nakhon Si Thammarat | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| กระบี่ | suffix | letters | Krabi | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| พังงา | suffix | letters | Phangnga | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| ภูเก็ต | suffix | letters | Phuket | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| สุราษฎร์ธานี | suffix | letters | Surat Thani | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| ระนอง | suffix | letters | Ranong | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| ชุมพร | suffix | letters | Chumphon | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| สงขลา | suffix | letters | Songkhla | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| สตูล | suffix | letters | Satun | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| ตรัง | suffix | letters | Trang | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| พัทลุง | suffix | letters | Phatthalung | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| ปัตตานี | suffix | letters | Pattani | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| ยะลา | suffix | letters | Yala | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). En el distrito de Betong también hay su propio cartel เบตง. |
| นราธิวาส | suffix | letters | Narathiwat | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de identificación (en la motocicleta en la línea media). |
| เบตง | suffix | letters | Betong | Yala | sí | Único distrito con oficina de admisiones propia; Inscripción “Betong” en lugar del nombre de la provincia. |
| 01 | embedded | numbers | Bangkok | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 10 | embedded | numbers | Chai Nat | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 11 | embedded | numbers | Sing Buri | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 12 | embedded | numbers | Lop Buri | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 13 | embedded | numbers | Ang Thong | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 14 | embedded | numbers | Saraburi | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 15 | embedded | numbers | Phra Nakhon Si Ayutthaya | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 16 | embedded | numbers | Pathum Thani | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 17 | embedded | numbers | Nonthaburi | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 18 | embedded | numbers | Samut Prakan | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 20 | embedded | numbers | Nakhon Nayok | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 21 | embedded | numbers | Prachin Buri | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 22 | embedded | numbers | Chachoengsao | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 23 | embedded | numbers | Chon Buri | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 24 | embedded | numbers | Rayong | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 25 | embedded | numbers | Chanthaburi | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 26 | embedded | numbers | Trat | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 27 | embedded | numbers | Sa Kaeo | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 30 | embedded | numbers | Chaiyaphum | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 31 | embedded | numbers | Yasothon | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 32 | embedded | numbers | Ubon Ratchathani | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 33 | embedded | numbers | Si Sa Ket | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 34 | embedded | numbers | Buri Ram | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 35 | embedded | numbers | Nakhon Ratchasima | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 36 | embedded | numbers | Surin | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 37 | embedded | numbers | Amnat Charoen | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 38 | embedded | numbers | Bueng Kan | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). Sólo evidenciado por matriculasdelmundo como código escudo. |
| 401 | embedded | numbers | Nong Bua Lam Phu | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). Tres dígitos. |
| 40 | embedded | numbers | Nong Khai | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 41 | embedded | numbers | Loei | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 42 | embedded | numbers | Udon Thani | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 43 | embedded | numbers | Nakhon Phanom | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 44 | embedded | numbers | Sakon Nakhon | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 45 | embedded | numbers | Khon Kaen | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 46 | embedded | numbers | Kalasin | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 47 | embedded | numbers | Maha Sarakham | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 48 | embedded | numbers | Roi Et | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 49 | embedded | numbers | Mukdahan | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 50 | embedded | numbers | Chiang Rai | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 51 | embedded | numbers | Mae Hong Son | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 52 | embedded | numbers | Chiang Mai | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 53 | embedded | numbers | Phayao | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 54 | embedded | numbers | Nan | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 55 | embedded | numbers | Lamphun | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 56 | embedded | numbers | Lampang | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 57 | embedded | numbers | Phrae | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 60 | embedded | numbers | Uttaradit | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 61 | embedded | numbers | Sukhothai | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 62 | embedded | numbers | Tak | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 63 | embedded | numbers | Phitsanulok | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 64 | embedded | numbers | Kamphaeng Phet | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 65 | embedded | numbers | Phichit | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 66 | embedded | numbers | Phetchabun | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 67 | embedded | numbers | Nakhon Sawan | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 68 | embedded | numbers | Uthai Thani | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 70 | embedded | numbers | Suphan Buri | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 71 | embedded | numbers | Kanchanaburi | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 72 | embedded | numbers | Nakhon Pathom | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 73 | embedded | numbers | Ratchaburi | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 74 | embedded | numbers | Samut Sakhon | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 75 | embedded | numbers | Samut Songkhram | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 76 | embedded | numbers | Phetchaburi | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 77 | embedded | numbers | Prachuap Khiri Khan | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 80 | embedded | numbers | Chumphon | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 81 | embedded | numbers | Ranong | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 82 | embedded | numbers | Surat Thani | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 83 | embedded | numbers | Phangnga | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 84 | embedded | numbers | Nakhon Si Thammarat | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 85 | embedded | numbers | Krabi | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 86 | embedded | numbers | Phuket | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 90 | embedded | numbers | Phatthalung | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 91 | embedded | numbers | Trang | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 92 | embedded | numbers | Songkhla | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 93 | embedded | numbers | Satun | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 94 | embedded | numbers | Pattani | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 95 | embedded | numbers | Yala | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| 96 | embedded | numbers | Narathiwat | Thailand | sí | Código numérico provincial en señales de autobuses y camiones (arriba a la derecha, también abajo a la derecha para camiones privados). |
| ก.ท. | prefix | letters | Bangkok | Thailand | no | Históricamente hasta 1975: abreviatura provincial vertical a la izquierda (ก.ท. = Krung Thep). |
| กทม | suffix | letters | Bangkok | Thailand | no | Históricamente, 1997 a 1998: nombre de provincia abreviado en lugar de กรุงเทพมหานคร. |
| ชม | suffix | letters | Chiang Mai | Thailand | no | Históricamente, 1997 a 1998: nombre de provincia abreviado en lugar de เชียงใหม่. |
