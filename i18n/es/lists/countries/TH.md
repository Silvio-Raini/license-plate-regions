# Tailandia (TH)

- Continente: Asia
- Registros: 158 (155 activos, 3 inactivos)
- Datos: [`TH.json`](../../data/countries/TH.json)
- Notas: [`TH.md`](../../notes/TH.md)
- Fuentes: [`TH.md`](../../sources/TH.md)

## Información adicional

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

## Códigos de matrícula

| Código | Posición | Tipo | Región | Región superior | Activo | Notas |
| --- | --- | --- | --- | --- | --- | --- |
| กรุงเทพมหานคร | suffix | letters | Bangkok | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| สมุทรปราการ | suffix | letters | Samut Prakan | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| นนทบุรี | suffix | letters | Nonthaburi | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| ปทุมธานี | suffix | letters | Pathum Thani | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| พระนครศรีอยุธยา | suffix | letters | Phra Nakhon Si Ayutthaya | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| อ่างทอง | suffix | letters | Ang Thong | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| ลพบุรี | suffix | letters | Lop Buri | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| สิงห์บุรี | suffix | letters | Sing Buri | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| ชัยนาท | suffix | letters | Chai Nat | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| สระบุรี | suffix | letters | Saraburi | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| ชลบุรี | suffix | letters | Chon Buri | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| ระยอง | suffix | letters | Rayong | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| จันทบุรี | suffix | letters | Chanthaburi | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| ตราด | suffix | letters | Trat | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| ฉะเชิงเทรา | suffix | letters | Chachoengsao | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| ปราจีนบุรี | suffix | letters | Prachin Buri | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| นครนายก | suffix | letters | Nakhon Nayok | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| สระแก้ว | suffix | letters | Sa Kaeo | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| นครราชสีมา | suffix | letters | Nakhon Ratchasima | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| บุรีรัมย์ | suffix | letters | Buri Ram | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| สุรินทร์ | suffix | letters | Surin | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| ศรีสะเกษ | suffix | letters | Si Sa Ket | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| อุบลราชธานี | suffix | letters | Ubon Ratchathani | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| ยโสธร | suffix | letters | Yasothon | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| ชัยภูมิ | suffix | letters | Chaiyaphum | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| อำนาจเจริญ | suffix | letters | Amnat Charoen | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| บึงกาฬ | suffix | letters | Bueng Kan | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). Provincia desde 2011. |
| หนองบัวลำภู | suffix | letters | Nong Bua Lam Phu | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| ขอนแก่น | suffix | letters | Khon Kaen | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| อุดรธานี | suffix | letters | Udon Thani | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| เลย | suffix | letters | Loei | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| หนองคาย | suffix | letters | Nong Khai | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| มหาสารคาม | suffix | letters | Maha Sarakham | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| ร้อยเอ็ด | suffix | letters | Roi Et | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| กาฬสินธุ์ | suffix | letters | Kalasin | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| สกลนคร | suffix | letters | Sakon Nakhon | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| นครพนม | suffix | letters | Nakhon Phanom | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| มุกดาหาร | suffix | letters | Mukdahan | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| เชียงใหม่ | suffix | letters | Chiang Mai | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| ลำพูน | suffix | letters | Lamphun | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| ลำปาง | suffix | letters | Lampang | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| อุตรดิตถ์ | suffix | letters | Uttaradit | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| แพร่ | suffix | letters | Phrae | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| น่าน | suffix | letters | Nan | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| พะเยา | suffix | letters | Phayao | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| เชียงราย | suffix | letters | Chiang Rai | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| แม่ฮ่องสอน | suffix | letters | Mae Hong Son | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| นครสวรรค์ | suffix | letters | Nakhon Sawan | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| อุทัยธานี | suffix | letters | Uthai Thani | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| กำแพงเพชร | suffix | letters | Kamphaeng Phet | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| ตาก | suffix | letters | Tak | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| สุโขทัย | suffix | letters | Sukhothai | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| พิษณุโลก | suffix | letters | Phitsanulok | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| พิจิตร | suffix | letters | Phichit | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| เพชรบูรณ์ | suffix | letters | Phetchabun | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| ราชบุรี | suffix | letters | Ratchaburi | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| กาญจนบุรี | suffix | letters | Kanchanaburi | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| สุพรรณบุรี | suffix | letters | Suphan Buri | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| นครปฐม | suffix | letters | Nakhon Pathom | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| สมุทรสาคร | suffix | letters | Samut Sakhon | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| สมุทรสงคราม | suffix | letters | Samut Songkhram | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| เพชรบุรี | suffix | letters | Phetchaburi | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| ประจวบคีรีขันธ์ | suffix | letters | Prachuap Khiri Khan | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| นครศรีธรรมราช | suffix | letters | Nakhon Si Thammarat | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| กระบี่ | suffix | letters | Krabi | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| พังงา | suffix | letters | Phangnga | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| ภูเก็ต | suffix | letters | Phuket | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| สุราษฎร์ธานี | suffix | letters | Surat Thani | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| ระนอง | suffix | letters | Ranong | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| ชุมพร | suffix | letters | Chumphon | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| สงขลา | suffix | letters | Songkhla | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| สตูล | suffix | letters | Satun | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| ตรัง | suffix | letters | Trang | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| พัทลุง | suffix | letters | Phatthalung | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| ปัตตานี | suffix | letters | Pattani | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| ยะลา | suffix | letters | Yala | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). El distrito de Betong tiene además su propia placa, เบตง. |
| นราธิวาส | suffix | letters | Narathiwat | Tailandia | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| เบตง | suffix | letters | Betong | Yala | sí | Único distrito con oficina de matriculación propia; transliteración «Betong» en lugar del nombre de la provincia. |
| 01 | embedded | numbers | Bangkok | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 10 | embedded | numbers | Chai Nat | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 11 | embedded | numbers | Sing Buri | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 12 | embedded | numbers | Lop Buri | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 13 | embedded | numbers | Ang Thong | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 14 | embedded | numbers | Saraburi | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 15 | embedded | numbers | Phra Nakhon Si Ayutthaya | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 16 | embedded | numbers | Pathum Thani | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 17 | embedded | numbers | Nonthaburi | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 18 | embedded | numbers | Samut Prakan | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 20 | embedded | numbers | Nakhon Nayok | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 21 | embedded | numbers | Prachin Buri | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 22 | embedded | numbers | Chachoengsao | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 23 | embedded | numbers | Chon Buri | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 24 | embedded | numbers | Rayong | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 25 | embedded | numbers | Chanthaburi | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 26 | embedded | numbers | Trat | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 27 | embedded | numbers | Sa Kaeo | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 30 | embedded | numbers | Chaiyaphum | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 31 | embedded | numbers | Yasothon | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 32 | embedded | numbers | Ubon Ratchathani | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 33 | embedded | numbers | Si Sa Ket | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 34 | embedded | numbers | Buri Ram | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 35 | embedded | numbers | Nakhon Ratchasima | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 36 | embedded | numbers | Surin | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 37 | embedded | numbers | Amnat Charoen | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 38 | embedded | numbers | Bueng Kan | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). Documentado como código de placa solo por matriculasdelmundo. |
| 401 | embedded | numbers | Nong Bua Lam Phu | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). De tres dígitos. |
| 40 | embedded | numbers | Nong Khai | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 41 | embedded | numbers | Loei | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 42 | embedded | numbers | Udon Thani | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 43 | embedded | numbers | Nakhon Phanom | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 44 | embedded | numbers | Sakon Nakhon | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 45 | embedded | numbers | Khon Kaen | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 46 | embedded | numbers | Kalasin | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 47 | embedded | numbers | Maha Sarakham | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 48 | embedded | numbers | Roi Et | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 49 | embedded | numbers | Mukdahan | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 50 | embedded | numbers | Chiang Rai | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 51 | embedded | numbers | Mae Hong Son | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 52 | embedded | numbers | Chiang Mai | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 53 | embedded | numbers | Phayao | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 54 | embedded | numbers | Nan | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 55 | embedded | numbers | Lamphun | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 56 | embedded | numbers | Lampang | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 57 | embedded | numbers | Phrae | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 60 | embedded | numbers | Uttaradit | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 61 | embedded | numbers | Sukhothai | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 62 | embedded | numbers | Tak | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 63 | embedded | numbers | Phitsanulok | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 64 | embedded | numbers | Kamphaeng Phet | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 65 | embedded | numbers | Phichit | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 66 | embedded | numbers | Phetchabun | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 67 | embedded | numbers | Nakhon Sawan | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 68 | embedded | numbers | Uthai Thani | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 70 | embedded | numbers | Suphan Buri | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 71 | embedded | numbers | Kanchanaburi | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 72 | embedded | numbers | Nakhon Pathom | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 73 | embedded | numbers | Ratchaburi | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 74 | embedded | numbers | Samut Sakhon | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 75 | embedded | numbers | Samut Songkhram | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 76 | embedded | numbers | Phetchaburi | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 77 | embedded | numbers | Prachuap Khiri Khan | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 80 | embedded | numbers | Chumphon | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 81 | embedded | numbers | Ranong | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 82 | embedded | numbers | Surat Thani | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 83 | embedded | numbers | Phangnga | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 84 | embedded | numbers | Nakhon Si Thammarat | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 85 | embedded | numbers | Krabi | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 86 | embedded | numbers | Phuket | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 90 | embedded | numbers | Phatthalung | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 91 | embedded | numbers | Trang | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 92 | embedded | numbers | Songkhla | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 93 | embedded | numbers | Satun | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 94 | embedded | numbers | Pattani | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 95 | embedded | numbers | Yala | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 96 | embedded | numbers | Narathiwat | Tailandia | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| ก.ท. | prefix | letters | Bangkok | Tailandia | no | Histórico, hasta 1975: abreviatura provincial dispuesta en vertical a la izquierda (ก.ท. = Krung Thep). |
| กทม | suffix | letters | Bangkok | Tailandia | no | Histórico, de 1997 a 1998: nombre de provincia abreviado en lugar de กรุงเทพมหานคร. |
| ชม | suffix | letters | Chiang Mai | Tailandia | no | Histórico, de 1997 a 1998: nombre de provincia abreviado en lugar de เชียงใหม่. |
