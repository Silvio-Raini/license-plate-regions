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
- `parent_region` es «Thailand» (no hay ningún nivel administrativo por encima de la provincia); en el caso de Betong, es la provincia de Yala.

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
| กรุงเทพมหานคร | suffix | letters | Bangkok | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| สมุทรปราการ | suffix | letters | Samut Prakan | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| นนทบุรี | suffix | letters | Nonthaburi | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| ปทุมธานี | suffix | letters | Pathum Thani | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| พระนครศรีอยุธยา | suffix | letters | Phra Nakhon Si Ayutthaya | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| อ่างทอง | suffix | letters | Ang Thong | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| ลพบุรี | suffix | letters | Lop Buri | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| สิงห์บุรี | suffix | letters | Sing Buri | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| ชัยนาท | suffix | letters | Chai Nat | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| สระบุรี | suffix | letters | Saraburi | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| ชลบุรี | suffix | letters | Chon Buri | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| ระยอง | suffix | letters | Rayong | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| จันทบุรี | suffix | letters | Chanthaburi | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| ตราด | suffix | letters | Trat | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| ฉะเชิงเทรา | suffix | letters | Chachoengsao | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| ปราจีนบุรี | suffix | letters | Prachin Buri | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| นครนายก | suffix | letters | Nakhon Nayok | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| สระแก้ว | suffix | letters | Sa Kaeo | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| นครราชสีมา | suffix | letters | Nakhon Ratchasima | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| บุรีรัมย์ | suffix | letters | Buri Ram | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| สุรินทร์ | suffix | letters | Surin | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| ศรีสะเกษ | suffix | letters | Si Sa Ket | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| อุบลราชธานี | suffix | letters | Ubon Ratchathani | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| ยโสธร | suffix | letters | Yasothon | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| ชัยภูมิ | suffix | letters | Chaiyaphum | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| อำนาจเจริญ | suffix | letters | Amnat Charoen | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| บึงกาฬ | suffix | letters | Bueng Kan | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). Provincia desde 2011. |
| หนองบัวลำภู | suffix | letters | Nong Bua Lam Phu | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| ขอนแก่น | suffix | letters | Khon Kaen | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| อุดรธานี | suffix | letters | Udon Thani | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| เลย | suffix | letters | Loei | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| หนองคาย | suffix | letters | Nong Khai | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| มหาสารคาม | suffix | letters | Maha Sarakham | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| ร้อยเอ็ด | suffix | letters | Roi Et | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| กาฬสินธุ์ | suffix | letters | Kalasin | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| สกลนคร | suffix | letters | Sakon Nakhon | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| นครพนม | suffix | letters | Nakhon Phanom | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| มุกดาหาร | suffix | letters | Mukdahan | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| เชียงใหม่ | suffix | letters | Chiang Mai | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| ลำพูน | suffix | letters | Lamphun | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| ลำปาง | suffix | letters | Lampang | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| อุตรดิตถ์ | suffix | letters | Uttaradit | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| แพร่ | suffix | letters | Phrae | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| น่าน | suffix | letters | Nan | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| พะเยา | suffix | letters | Phayao | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| เชียงราย | suffix | letters | Chiang Rai | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| แม่ฮ่องสอน | suffix | letters | Mae Hong Son | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| นครสวรรค์ | suffix | letters | Nakhon Sawan | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| อุทัยธานี | suffix | letters | Uthai Thani | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| กำแพงเพชร | suffix | letters | Kamphaeng Phet | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| ตาก | suffix | letters | Tak | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| สุโขทัย | suffix | letters | Sukhothai | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| พิษณุโลก | suffix | letters | Phitsanulok | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| พิจิตร | suffix | letters | Phichit | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| เพชรบูรณ์ | suffix | letters | Phetchabun | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| ราชบุรี | suffix | letters | Ratchaburi | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| กาญจนบุรี | suffix | letters | Kanchanaburi | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| สุพรรณบุรี | suffix | letters | Suphan Buri | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| นครปฐม | suffix | letters | Nakhon Pathom | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| สมุทรสาคร | suffix | letters | Samut Sakhon | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| สมุทรสงคราม | suffix | letters | Samut Songkhram | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| เพชรบุรี | suffix | letters | Phetchaburi | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| ประจวบคีรีขันธ์ | suffix | letters | Prachuap Khiri Khan | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| นครศรีธรรมราช | suffix | letters | Nakhon Si Thammarat | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| กระบี่ | suffix | letters | Krabi | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| พังงา | suffix | letters | Phangnga | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| ภูเก็ต | suffix | letters | Phuket | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| สุราษฎร์ธานี | suffix | letters | Surat Thani | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| ระนอง | suffix | letters | Ranong | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| ชุมพร | suffix | letters | Chumphon | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| สงขลา | suffix | letters | Songkhla | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| สตูล | suffix | letters | Satun | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| ตรัง | suffix | letters | Trang | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| พัทลุง | suffix | letters | Phatthalung | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| ปัตตานี | suffix | letters | Pattani | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| ยะลา | suffix | letters | Yala | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). El distrito de Betong tiene además su propia placa, เบตง. |
| นราธิวาส | suffix | letters | Narathiwat | Thailand | sí | Nombre de la provincia en escritura tailandesa debajo del número de matrícula (en la línea central en las motocicletas). |
| เบตง | suffix | letters | Betong | Yala | sí | Único distrito con oficina de matriculación propia; transliteración «Betong» en lugar del nombre de la provincia. |
| 01 | embedded | numbers | Bangkok | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 10 | embedded | numbers | Chai Nat | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 11 | embedded | numbers | Sing Buri | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 12 | embedded | numbers | Lop Buri | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 13 | embedded | numbers | Ang Thong | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 14 | embedded | numbers | Saraburi | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 15 | embedded | numbers | Phra Nakhon Si Ayutthaya | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 16 | embedded | numbers | Pathum Thani | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 17 | embedded | numbers | Nonthaburi | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 18 | embedded | numbers | Samut Prakan | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 20 | embedded | numbers | Nakhon Nayok | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 21 | embedded | numbers | Prachin Buri | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 22 | embedded | numbers | Chachoengsao | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 23 | embedded | numbers | Chon Buri | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 24 | embedded | numbers | Rayong | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 25 | embedded | numbers | Chanthaburi | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 26 | embedded | numbers | Trat | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 27 | embedded | numbers | Sa Kaeo | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 30 | embedded | numbers | Chaiyaphum | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 31 | embedded | numbers | Yasothon | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 32 | embedded | numbers | Ubon Ratchathani | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 33 | embedded | numbers | Si Sa Ket | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 34 | embedded | numbers | Buri Ram | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 35 | embedded | numbers | Nakhon Ratchasima | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 36 | embedded | numbers | Surin | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 37 | embedded | numbers | Amnat Charoen | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 38 | embedded | numbers | Bueng Kan | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). Documentado como código de placa solo por matriculasdelmundo. |
| 401 | embedded | numbers | Nong Bua Lam Phu | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). De tres dígitos. |
| 40 | embedded | numbers | Nong Khai | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 41 | embedded | numbers | Loei | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 42 | embedded | numbers | Udon Thani | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 43 | embedded | numbers | Nakhon Phanom | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 44 | embedded | numbers | Sakon Nakhon | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 45 | embedded | numbers | Khon Kaen | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 46 | embedded | numbers | Kalasin | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 47 | embedded | numbers | Maha Sarakham | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 48 | embedded | numbers | Roi Et | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 49 | embedded | numbers | Mukdahan | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 50 | embedded | numbers | Chiang Rai | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 51 | embedded | numbers | Mae Hong Son | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 52 | embedded | numbers | Chiang Mai | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 53 | embedded | numbers | Phayao | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 54 | embedded | numbers | Nan | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 55 | embedded | numbers | Lamphun | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 56 | embedded | numbers | Lampang | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 57 | embedded | numbers | Phrae | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 60 | embedded | numbers | Uttaradit | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 61 | embedded | numbers | Sukhothai | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 62 | embedded | numbers | Tak | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 63 | embedded | numbers | Phitsanulok | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 64 | embedded | numbers | Kamphaeng Phet | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 65 | embedded | numbers | Phichit | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 66 | embedded | numbers | Phetchabun | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 67 | embedded | numbers | Nakhon Sawan | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 68 | embedded | numbers | Uthai Thani | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 70 | embedded | numbers | Suphan Buri | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 71 | embedded | numbers | Kanchanaburi | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 72 | embedded | numbers | Nakhon Pathom | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 73 | embedded | numbers | Ratchaburi | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 74 | embedded | numbers | Samut Sakhon | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 75 | embedded | numbers | Samut Songkhram | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 76 | embedded | numbers | Phetchaburi | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 77 | embedded | numbers | Prachuap Khiri Khan | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 80 | embedded | numbers | Chumphon | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 81 | embedded | numbers | Ranong | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 82 | embedded | numbers | Surat Thani | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 83 | embedded | numbers | Phangnga | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 84 | embedded | numbers | Nakhon Si Thammarat | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 85 | embedded | numbers | Krabi | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 86 | embedded | numbers | Phuket | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 90 | embedded | numbers | Phatthalung | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 91 | embedded | numbers | Trang | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 92 | embedded | numbers | Songkhla | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 93 | embedded | numbers | Satun | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 94 | embedded | numbers | Pattani | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 95 | embedded | numbers | Yala | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| 96 | embedded | numbers | Narathiwat | Thailand | sí | Código numérico de la provincia en las placas de autobuses y camiones (arriba a la derecha; en los camiones privados, también abajo a la derecha). |
| ก.ท. | prefix | letters | Bangkok | Thailand | no | Histórico, hasta 1975: abreviatura provincial dispuesta en vertical a la izquierda (ก.ท. = Krung Thep). |
| กทม | suffix | letters | Bangkok | Thailand | no | Histórico, de 1997 a 1998: nombre de provincia abreviado en lugar de กรุงเทพมหานคร. |
| ชม | suffix | letters | Chiang Mai | Thailand | no | Histórico, de 1997 a 1998: nombre de provincia abreviado en lugar de เชียงใหม่. |
