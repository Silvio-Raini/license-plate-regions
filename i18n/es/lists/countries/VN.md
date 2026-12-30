# Vietnam (VN)

- Continente: Asia
- Registros: 112 (80 activos, 32 inactivos)
- Datos: [`VN.json`](../../data/countries/VN.json)
- Notas: [`VN.md`](../../notes/VN.md)
- Fuentes: [`VN.md`](../../sources/VN.md)

## Información adicional

# Vietnam (VN)

## Sistema actual
La matriculación corre a cargo del Ministerio de Seguridad Pública. Los dos primeros dígitos del identificador son el código de la provincia o de la ciudad (`position: prefix`, `code_type: numbers`). Desde el 1 de julio de 2025 hay 34 provincias y ciudades de administración central; los códigos de las unidades fusionadas siguen vigentes y se continúan asignando (Thông tư 51/2025/TT-BCA). Primero se asigna el código de la unidad que ha conservado su nombre y después los demás códigos, de menor a mayor. Excepción: An Giang asigna primero el 68.

## Conjunto de datos
- 80 códigos geográficos activos (11–99 excepto 13, 42, 44, 45, 46, 80, 87, 91, 96).
- 30 correspondencias históricas de los mismos códigos con las provincias anteriores al 1 de julio de 2025 (`is_active: false`).
- 13: históricamente Hà Bắc hasta 1997; desde entonces ya no se asigna.
- 33: históricamente Hà Tây hasta su incorporación a Hà Nội en 2008; el código sigue activo para Hà Nội.
- 75: el comunicado del Gobierno del 9 de julio de 2025 todavía indica Thừa Thiên Huế. La reproducción posterior de Thông tư 51/2025/TT-BCA indica TP Huế. En el conjunto de datos figura Huế para el código activo; el registro histórico sigue siendo Thừa Thiên Huế.

## No registrado
- 80: autoridades centrales, código no geográfico.
- Placas militares (pares de letras como AA, KA), placas diplomáticas y para extranjeros (NG, QT, NN, CV), así como las series especiales LD, DA, HC y KT.
- Códigos reservados y nunca asignados: 42, 44, 45, 46, 87, 91, 96.

## Lagunas
- Época colonial francesa: códigos regionales de una o dos letras; no se encontró ninguna lista completa.
- 1978–1984: placas con dígitos y tres letras del nombre de la ciudad; no se encontró ninguna lista completa de los códigos de letras.
- La posibilidad de que el 48 ya designara a Bình Thuận antes de la creación de Đắk Nông (2004) y de que el 27 perteneciera a Lai Châu antes de la creación de Điện Biên solo se insinúa en una lista de coleccionista más antigua y no se ha recogido.
- La afirmación de que el código 40, asignado a Hà Nội desde 2014, fue anteriormente un código de Hà Tây contradice la asignación oficial del 33 a Hà Tây y no se ha recogido.

## Fuentes

# Fuentes VN

- https://xaydungchinhsach.chinhphu.vn/huong-dan-dang-ky-xe-danh-sach-ky-hieu-bien-so-xe-cac-dia-phuong-sau-sap-xep-hop-nhat-119250709101200051.htm
- https://en.wikipedia.org/wiki/Vehicle_registration_plates_of_Vietnam
- https://vi.wikipedia.org/wiki/Danh_s%C3%A1ch_bi%E1%BB%83n_ki%E1%BB%83m_so%C3%A1t_xe_c%C6%A1_gi%E1%BB%9Bi_Vi%E1%BB%87t_Nam
- https://luatvietnam.vn/hanh-chinh/bang-tra-cuu-bien-so-xe-cac-tinh-570-19547-article.html
- https://thuvienphapluat.vn/chinh-sach-phap-luat-moi/vn/ho-tro-phap-luat/chinh-sach-moi/76317/thong-tu-79-bang-ky-hieu-bien-so-xe-o-to-xe-may-cua-63-tinh-thanh-tu-01-01-2025
- https://thuvienphapluat.vn/chinh-sach-phap-luat-moi/vn/ho-tro-phap-luat/chinh-sach-moi/91511/bang-tra-cuu-bien-so-xe-34-tinh-thanh-bien-so-xe-quan-doi-va-bien-so-xe-co-quan-nha-nuoc
- https://thuvienphapluat.vn/phap-luat-doanh-nghiep/bai-viet/bang-tra-cuu-bien-so-xe-cua-63-tinh-thanh-nam-2025-11240.html
- https://nhanso.net/bien-so-xe-cac-tinh/
- https://globallicenseplates.com/en/countries/vietnam/region-codes/
- https://cand.com.vn/Xa-hoi/Nguoi-Ha-Tay-(cu)-cho-bien-kiem-soat-moi-i64904/
- https://vmstyle.vn/giai-dap-cuoc-song/bien-13-o-dau/
- https://dulieuphapluat.vn/cong-cu/bien-so-xe/so-48.html
- https://thuvienphapluat.vn/phap-luat/ho-tro-phap-luat/bien-so-xe-tp-hue-sau-sap-nhap-nam-2025-ra-sao-chinh-thuc-bien-so-xe-tp-hue-tu-ngay-0172025-ky-tu-g-228222.html
- https://www.csgt.vn/tintuc/dang-ky-xe-nhu-the-nao-sau-ngay-172025.html
- https://archives.org.vn/gioi-thieu-tai-lieu-nghiep-vu/o-to-va-viec-luu-thong-o-to-o-dong-duong-dau-the-ky-20.htm
- http://www.worldlicenseplates.com/world/AS_FRIC.html
- https://rendszam.guru/data/f/ecf/if/index.html
- https://vnexpress.net/bien-so-oto-xe-may-ha-noi-them-dau-40-2996673.html

## Códigos de matrícula

| Código | Posición | Tipo | Región | Región superior | Activo | Notas |
| --- | --- | --- | --- | --- | --- | --- |
| 11 | prefix | numbers | Cao Bằng | Vietnam | sí | Código provincial al comienzo del identificador. |
| 12 | prefix | numbers | Lạng Sơn | Vietnam | sí | Código provincial al comienzo del identificador. |
| 14 | prefix | numbers | Quảng Ninh | Vietnam | sí | Código provincial al comienzo del identificador. |
| 15 | prefix | numbers | Hải Phòng | Vietnam | sí | Código provincial al comienzo del identificador. Se usa junto con 16 y 34 desde la fusión de 2025. |
| 16 | prefix | numbers | Hải Phòng | Vietnam | sí | Código provincial al comienzo del identificador. Se usa junto con 15 y 34 desde la fusión de 2025. |
| 17 | prefix | numbers | Hưng Yên | Vietnam | sí | Código de Hưng Yên desde el 1 de julio de 2025 (antes Thái Bình). Se asigna después de 89. |
| 18 | prefix | numbers | Ninh Bình | Vietnam | sí | Código de Ninh Bình desde el 1 de julio de 2025 (antes Nam Định). Se asigna después de 35. |
| 19 | prefix | numbers | Phú Thọ | Vietnam | sí | Código provincial al comienzo del identificador. Primero se asigna 19 y después 28 y 88. |
| 20 | prefix | numbers | Thái Nguyên | Vietnam | sí | Código provincial al comienzo del identificador. Primero se asigna 20 y después 97. |
| 21 | prefix | numbers | Lào Cai | Vietnam | sí | Código de Lào Cai desde el 1 de julio de 2025 (antes Yên Bái). Se asigna después de 24. |
| 22 | prefix | numbers | Tuyên Quang | Vietnam | sí | Código provincial al comienzo del identificador. Primero se asigna 22 y después 23. |
| 23 | prefix | numbers | Tuyên Quang | Vietnam | sí | Código de Tuyên Quang desde el 1 de julio de 2025 (antes Hà Giang). Se asigna después de 22. |
| 24 | prefix | numbers | Lào Cai | Vietnam | sí | Código provincial al comienzo del identificador. Primero se asigna 24 y después 21. |
| 25 | prefix | numbers | Lai Châu | Vietnam | sí | Código provincial al comienzo del identificador. |
| 26 | prefix | numbers | Sơn La | Vietnam | sí | Código provincial al comienzo del identificador. |
| 27 | prefix | numbers | Điện Biên | Vietnam | sí | Código provincial al comienzo del identificador. |
| 28 | prefix | numbers | Phú Thọ | Vietnam | sí | Código de Phú Thọ desde el 1 de julio de 2025 (antes Hòa Bình). Se asigna después de 19. |
| 29 | prefix | numbers | Hà Nội | Vietnam | sí | Código provincial al comienzo del identificador. |
| 30 | prefix | numbers | Hà Nội | Vietnam | sí | Código provincial al comienzo del identificador. |
| 31 | prefix | numbers | Hà Nội | Vietnam | sí | Código provincial al comienzo del identificador. |
| 32 | prefix | numbers | Hà Nội | Vietnam | sí | Código provincial al comienzo del identificador. |
| 33 | prefix | numbers | Hà Nội | Vietnam | sí | Código de Hà Nội desde la incorporación de Hà Tây en 2008. |
| 34 | prefix | numbers | Hải Phòng | Vietnam | sí | Código de Hải Phòng desde el 1 de julio de 2025 (antes Hải Dương). |
| 35 | prefix | numbers | Ninh Bình | Vietnam | sí | Código provincial al comienzo del identificador. Primero se asigna 35 y después 18 y 90. |
| 36 | prefix | numbers | Thanh Hóa | Vietnam | sí | Código provincial al comienzo del identificador. |
| 37 | prefix | numbers | Nghệ An | Vietnam | sí | Código provincial al comienzo del identificador. |
| 38 | prefix | numbers | Hà Tĩnh | Vietnam | sí | Código provincial al comienzo del identificador. |
| 39 | prefix | numbers | Đồng Nai | Vietnam | sí | Código provincial al comienzo del identificador. Se usa junto con 60 y, desde 2025, también con 93. |
| 40 | prefix | numbers | Hà Nội | Vietnam | sí | Código adicional de Hà Nội. |
| 41 | prefix | numbers | Hồ Chí Minh | Vietnam | sí | Código provincial al comienzo del identificador. |
| 43 | prefix | numbers | Đà Nẵng | Vietnam | sí | Código provincial al comienzo del identificador. Primero se asigna 43 y después 92. |
| 47 | prefix | numbers | Đắk Lắk | Vietnam | sí | Código provincial al comienzo del identificador. Primero se asigna 47 y después 78. |
| 48 | prefix | numbers | Lâm Đồng | Vietnam | sí | Código de Lâm Đồng desde el 1 de julio de 2025 (antes Đắk Nông). Se asigna después de 49. |
| 49 | prefix | numbers | Lâm Đồng | Vietnam | sí | Código provincial al comienzo del identificador. Primero se asigna 49 y después 48 y 86. |
| 50 | prefix | numbers | Hồ Chí Minh | Vietnam | sí | Código provincial al comienzo del identificador. |
| 51 | prefix | numbers | Hồ Chí Minh | Vietnam | sí | Código provincial al comienzo del identificador. |
| 52 | prefix | numbers | Hồ Chí Minh | Vietnam | sí | Código provincial al comienzo del identificador. |
| 53 | prefix | numbers | Hồ Chí Minh | Vietnam | sí | Código provincial al comienzo del identificador. |
| 54 | prefix | numbers | Hồ Chí Minh | Vietnam | sí | Código provincial al comienzo del identificador. |
| 55 | prefix | numbers | Hồ Chí Minh | Vietnam | sí | Código provincial al comienzo del identificador. |
| 56 | prefix | numbers | Hồ Chí Minh | Vietnam | sí | Código provincial al comienzo del identificador. |
| 57 | prefix | numbers | Hồ Chí Minh | Vietnam | sí | Código provincial al comienzo del identificador. |
| 58 | prefix | numbers | Hồ Chí Minh | Vietnam | sí | Código provincial al comienzo del identificador. |
| 59 | prefix | numbers | Hồ Chí Minh | Vietnam | sí | Código provincial al comienzo del identificador. |
| 60 | prefix | numbers | Đồng Nai | Vietnam | sí | Código provincial al comienzo del identificador. |
| 61 | prefix | numbers | Hồ Chí Minh | Vietnam | sí | Código de Hồ Chí Minh desde el 1 de julio de 2025 (antes Bình Dương). |
| 62 | prefix | numbers | Tây Ninh | Vietnam | sí | Código de Tây Ninh desde el 1 de julio de 2025 (antes Long An). Se asigna después de 70. |
| 63 | prefix | numbers | Đồng Tháp | Vietnam | sí | Código de Đồng Tháp desde el 1 de julio de 2025 (antes Tiền Giang). Se asigna después de 66. |
| 64 | prefix | numbers | Vĩnh Long | Vietnam | sí | Código provincial al comienzo del identificador. Primero se asigna 64 y después 71 y 84. |
| 65 | prefix | numbers | Cần Thơ | Vietnam | sí | Código provincial al comienzo del identificador. Primero se asigna 65 y después 83 y 95. |
| 66 | prefix | numbers | Đồng Tháp | Vietnam | sí | Código provincial al comienzo del identificador. Primero se asigna 66 y después 63. |
| 67 | prefix | numbers | An Giang | Vietnam | sí | Código provincial al comienzo del identificador. An Giang asigna primero el 68 y después el 67. |
| 68 | prefix | numbers | An Giang | Vietnam | sí | Código de An Giang desde el 1 de julio de 2025 (antes Kiên Giang). An Giang asigna primero el 68. |
| 69 | prefix | numbers | Cà Mau | Vietnam | sí | Código provincial al comienzo del identificador. Primero se asigna 69 y después 94. |
| 70 | prefix | numbers | Tây Ninh | Vietnam | sí | Código provincial al comienzo del identificador. Primero se asigna 70 y después 62. |
| 71 | prefix | numbers | Vĩnh Long | Vietnam | sí | Código de Vĩnh Long desde el 1 de julio de 2025 (antes Bến Tre). Se asigna después de 64. |
| 72 | prefix | numbers | Hồ Chí Minh | Vietnam | sí | Código de Hồ Chí Minh desde el 1 de julio de 2025 (antes Bà Rịa-Vũng Tàu). |
| 73 | prefix | numbers | Quảng Trị | Vietnam | sí | Código de Quảng Trị desde el 1 de julio de 2025 (antes Quảng Bình). Se asigna después de 74. |
| 74 | prefix | numbers | Quảng Trị | Vietnam | sí | Código provincial al comienzo del identificador. Primero se asigna 74 y después 73. |
| 75 | prefix | numbers | Huế | Vietnam | sí | Código de la ciudad de Huế. El comunicado del Gobierno del 9 de julio de 2025 todavía indica Thừa Thiên Huế; la reproducción posterior de Thông tư 51/2025/TT-BCA indica TP Huế. |
| 76 | prefix | numbers | Quảng Ngãi | Vietnam | sí | Código provincial al comienzo del identificador. Primero se asigna 76 y después 82. |
| 77 | prefix | numbers | Gia Lai | Vietnam | sí | Código de Gia Lai desde el 1 de julio de 2025 (antes Bình Định). Se asigna después de 81. |
| 78 | prefix | numbers | Đắk Lắk | Vietnam | sí | Código de Đắk Lắk desde el 1 de julio de 2025 (antes Phú Yên). Se asigna después de 47. |
| 79 | prefix | numbers | Khánh Hòa | Vietnam | sí | Código provincial al comienzo del identificador. Primero se asigna 79 y después 85. |
| 81 | prefix | numbers | Gia Lai | Vietnam | sí | Código provincial al comienzo del identificador. Primero se asigna 81 y después 77. |
| 82 | prefix | numbers | Quảng Ngãi | Vietnam | sí | Código de Quảng Ngãi desde el 1 de julio de 2025 (antes Kon Tum). Se asigna después de 76. |
| 83 | prefix | numbers | Cần Thơ | Vietnam | sí | Código de Cần Thơ desde el 1 de julio de 2025 (antes Sóc Trăng). Se asigna después de 65. |
| 84 | prefix | numbers | Vĩnh Long | Vietnam | sí | Código de Vĩnh Long desde el 1 de julio de 2025 (antes Trà Vinh). Se asigna después de 64. |
| 85 | prefix | numbers | Khánh Hòa | Vietnam | sí | Código de Khánh Hòa desde el 1 de julio de 2025 (antes Ninh Thuận). Se asigna después de 79. |
| 86 | prefix | numbers | Lâm Đồng | Vietnam | sí | Código de Lâm Đồng desde el 1 de julio de 2025 (antes Bình Thuận). Se asigna después de 49. |
| 88 | prefix | numbers | Phú Thọ | Vietnam | sí | Código de Phú Thọ desde el 1 de julio de 2025 (antes Vĩnh Phúc). Se asigna después de 19. |
| 89 | prefix | numbers | Hưng Yên | Vietnam | sí | Código provincial al comienzo del identificador. Primero se asigna 89 y después 17. |
| 90 | prefix | numbers | Ninh Bình | Vietnam | sí | Código de Ninh Bình desde el 1 de julio de 2025 (antes Hà Nam). Se asigna después de 35. |
| 92 | prefix | numbers | Đà Nẵng | Vietnam | sí | Código de Đà Nẵng desde el 1 de julio de 2025 (antes Quảng Nam). Se asigna después de 43. |
| 93 | prefix | numbers | Đồng Nai | Vietnam | sí | Código de Đồng Nai desde el 1 de julio de 2025 (antes Bình Phước). |
| 94 | prefix | numbers | Cà Mau | Vietnam | sí | Código de Cà Mau desde el 1 de julio de 2025 (antes Bạc Liêu). Se asigna después de 69. |
| 95 | prefix | numbers | Cần Thơ | Vietnam | sí | Código de Cần Thơ desde el 1 de julio de 2025 (antes Hậu Giang). Se asigna después de 65. |
| 97 | prefix | numbers | Thái Nguyên | Vietnam | sí | Código de Thái Nguyên desde el 1 de julio de 2025 (antes Bắc Kạn). Se asigna después de 20. |
| 98 | prefix | numbers | Bắc Ninh | Vietnam | sí | Código de Bắc Ninh desde el 1 de julio de 2025 (antes Bắc Giang). Se asigna después de 99. |
| 99 | prefix | numbers | Bắc Ninh | Vietnam | sí | Código provincial al comienzo del identificador. Primero se asigna 99 y después 98. |
| 13 | prefix | numbers | Hà Bắc | Vietnam | no | Histórico hasta 1997: provincia de Hà Bắc. Ya no se asigna desde la división en Bắc Ninh y Bắc Giang. |
| 17 | prefix | numbers | Thái Bình | Vietnam | no | Histórico hasta el 30 de junio de 2025: provincia de Thái Bình. Desde el 1 de julio de 2025, código de Hưng Yên. |
| 18 | prefix | numbers | Nam Định | Vietnam | no | Histórico hasta el 30 de junio de 2025: provincia de Nam Định. Desde el 1 de julio de 2025, código de Ninh Bình. |
| 21 | prefix | numbers | Yên Bái | Vietnam | no | Histórico hasta el 30 de junio de 2025: provincia de Yên Bái. Desde el 1 de julio de 2025, código de Lào Cai. |
| 23 | prefix | numbers | Hà Giang | Vietnam | no | Histórico hasta el 30 de junio de 2025: provincia de Hà Giang. Desde el 1 de julio de 2025, código de Tuyên Quang. |
| 28 | prefix | numbers | Hòa Bình | Vietnam | no | Histórico hasta el 30 de junio de 2025: provincia de Hòa Bình. Desde el 1 de julio de 2025, código de Phú Thọ. |
| 33 | prefix | numbers | Hà Tây | Vietnam | no | Histórico hasta 2008: provincia de Hà Tây. Código de Hà Nội desde la incorporación. |
| 34 | prefix | numbers | Hải Dương | Vietnam | no | Histórico hasta el 30 de junio de 2025: provincia de Hải Dương. Desde el 1 de julio de 2025, código de Hải Phòng. |
| 48 | prefix | numbers | Đắk Nông | Vietnam | no | Histórico hasta el 30 de junio de 2025: provincia de Đắk Nông. Desde el 1 de julio de 2025, código de Lâm Đồng. |
| 61 | prefix | numbers | Bình Dương | Vietnam | no | Histórico hasta el 30 de junio de 2025: provincia de Bình Dương. Desde el 1 de julio de 2025, código de Hồ Chí Minh. |
| 62 | prefix | numbers | Long An | Vietnam | no | Histórico hasta el 30 de junio de 2025: provincia de Long An. Desde el 1 de julio de 2025, código de Tây Ninh. |
| 63 | prefix | numbers | Tiền Giang | Vietnam | no | Histórico hasta el 30 de junio de 2025: provincia de Tiền Giang. Desde el 1 de julio de 2025, código de Đồng Tháp. |
| 68 | prefix | numbers | Kiên Giang | Vietnam | no | Histórico hasta el 30 de junio de 2025: provincia de Kiên Giang. Desde el 1 de julio de 2025, código de An Giang. |
| 71 | prefix | numbers | Bến Tre | Vietnam | no | Histórico hasta el 30 de junio de 2025: provincia de Bến Tre. Desde el 1 de julio de 2025, código de Vĩnh Long. |
| 72 | prefix | numbers | Bà Rịa-Vũng Tàu | Vietnam | no | Histórico hasta el 30 de junio de 2025: provincia de Bà Rịa-Vũng Tàu. Desde el 1 de julio de 2025, código de Hồ Chí Minh. |
| 73 | prefix | numbers | Quảng Bình | Vietnam | no | Histórico hasta el 30 de junio de 2025: provincia de Quảng Bình. Desde el 1 de julio de 2025, código de Quảng Trị. |
| 75 | prefix | numbers | Thừa Thiên Huế | Vietnam | no | Histórico hasta el 30 de junio de 2025: provincia de Thừa Thiên Huế. Código de la ciudad de Huế desde el 1 de julio de 2025. |
| 77 | prefix | numbers | Bình Định | Vietnam | no | Histórico hasta el 30 de junio de 2025: provincia de Bình Định. Desde el 1 de julio de 2025, código de Gia Lai. |
| 78 | prefix | numbers | Phú Yên | Vietnam | no | Histórico hasta el 30 de junio de 2025: provincia de Phú Yên. Desde el 1 de julio de 2025, código de Đắk Lắk. |
| 82 | prefix | numbers | Kon Tum | Vietnam | no | Histórico hasta el 30 de junio de 2025: provincia de Kon Tum. Desde el 1 de julio de 2025, código de Quảng Ngãi. |
| 83 | prefix | numbers | Sóc Trăng | Vietnam | no | Histórico hasta el 30 de junio de 2025: provincia de Sóc Trăng. Desde el 1 de julio de 2025, código de Cần Thơ. |
| 84 | prefix | numbers | Trà Vinh | Vietnam | no | Histórico hasta el 30 de junio de 2025: provincia de Trà Vinh. Desde el 1 de julio de 2025, código de Vĩnh Long. |
| 85 | prefix | numbers | Ninh Thuận | Vietnam | no | Histórico hasta el 30 de junio de 2025: provincia de Ninh Thuận. Desde el 1 de julio de 2025, código de Khánh Hòa. |
| 86 | prefix | numbers | Bình Thuận | Vietnam | no | Histórico hasta el 30 de junio de 2025: provincia de Bình Thuận. Desde el 1 de julio de 2025, código de Lâm Đồng. |
| 88 | prefix | numbers | Vĩnh Phúc | Vietnam | no | Histórico hasta el 30 de junio de 2025: provincia de Vĩnh Phúc. Desde el 1 de julio de 2025, código de Phú Thọ. |
| 90 | prefix | numbers | Hà Nam | Vietnam | no | Histórico hasta el 30 de junio de 2025: provincia de Hà Nam. Desde el 1 de julio de 2025, código de Ninh Bình. |
| 92 | prefix | numbers | Quảng Nam | Vietnam | no | Histórico hasta el 30 de junio de 2025: provincia de Quảng Nam. Desde el 1 de julio de 2025, código de Đà Nẵng. |
| 93 | prefix | numbers | Bình Phước | Vietnam | no | Histórico hasta el 30 de junio de 2025: provincia de Bình Phước. Desde el 1 de julio de 2025, código de Đồng Nai. |
| 94 | prefix | numbers | Bạc Liêu | Vietnam | no | Histórico hasta el 30 de junio de 2025: provincia de Bạc Liêu. Desde el 1 de julio de 2025, código de Cà Mau. |
| 95 | prefix | numbers | Hậu Giang | Vietnam | no | Histórico hasta el 30 de junio de 2025: provincia de Hậu Giang. Desde el 1 de julio de 2025, código de Cần Thơ. |
| 97 | prefix | numbers | Bắc Kạn | Vietnam | no | Histórico hasta el 30 de junio de 2025: provincia de Bắc Kạn. Desde el 1 de julio de 2025, código de Thái Nguyên. |
| 98 | prefix | numbers | Bắc Giang | Vietnam | no | Histórico hasta el 30 de junio de 2025: provincia de Bắc Giang. Desde el 1 de julio de 2025, código de Bắc Ninh. |
