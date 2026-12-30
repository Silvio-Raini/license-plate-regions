# Vietnam (VN)

- Continente: Asia
- Registros: 112 (80 activos, 32 inactivos)
- Datos: [`VN.json`](../../data/countries/VN.json)
- Notas: [`VN.md`](../../notes/VN.md)
- Fuentes: [`VN.md`](../../sources/VN.md)

## Información adicional

# Vietnam (VN)

## Sistema actual
Matriculación del Ministerio de Seguridad Pública. Los dos primeros dígitos del identificador son el código de provincia o ciudad (`position: prefix`, `code_type: numbers`). Al 1 de julio de 2025, hay 34 provincias y ciudades de administración central; los códigos de las unidades fusionadas siguen siendo válidos y se asignarán posteriormente (Thông tư 51/2025/TT-BCA). Primero se asigna el código de la unidad que ha conservado su nombre, luego el resto de códigos de menor a mayor. Excepción: An Giang anota 68 primero.

## Conjunto de datos
- 80 códigos geográficos activos (11-99 excluyendo 13, 42, 44, 45, 46, 80, 87, 91, 96).
- 30 asignaciones históricas de los mismos códigos a las provincias antes del 1 de julio de 2025 (`is_active: false`).
- 13: históricamente Hà Bắc hasta 1997, no reasignado después.
- 33: históricamente Hà Tây hasta su incorporación a Hà Nội en 2008; el código permanece activo para Hà Nội.
- 75: El anuncio del gobierno del 9 de julio de 2025 todavía menciona a Thừa Thiên Huế. La interpretación posterior de Thông tư 51/2025/TT-BCA nombra a TP Huế. En el conjunto de datos, el código activo es Huế; la entrada histórica sigue siendo Thừa Thiên Huế.

## No registrado
- 80: Autoridades centrales, no geográficas.
- Matrículas militares (pares de letras como AA, KA), matrículas diplomáticas y de extranjeros (NG, QT, NN, CV), así como las series especiales LD, DA, HC y KT.
- Códigos reservados, nunca asignados 42, 44, 45, 46, 87, 91, 96.

## Lagunas
- Colonial francés: códigos de ubicación de tres dígitos (XXX1111); no se pudo encontrar una lista completa.
- 1978–1984: matrícula con números y tres letras del nombre de la ciudad; No se encontró una lista completa de códigos de letras.
- Si 48 ya se refería a Bình Thuận antes de la fundación de Đắk Nông (2004), y si 27 pertenecían a Lai Châu antes de la fundación de Đện Biên, sólo se indica en una fuente colectiva más antigua y no se retoma.
- La afirmación de que 40 era un código para Hà Tây antes de 2014 contradice la asignación oficial de 33 a Hà Tây y no fue adoptada.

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

## Códigos

| Código | Posición | Tipo | Región | Región superior | Activo | Notas |
| --- | --- | --- | --- | --- | --- | --- |
| 11 | prefix | numbers | Cao Bằng | Vietnam | sí | Código de provincia al inicio del identificador. |
| 12 | prefix | numbers | Lạng Sơn | Vietnam | sí | Código de provincia al inicio del identificador. |
| 14 | prefix | numbers | Quảng Ninh | Vietnam | sí | Código de provincia al inicio del identificador. |
| 15 | prefix | numbers | Hải Phòng | Vietnam | sí | Código de provincia al inicio del identificador. Desde la fusión en 2025 junto a 16 y 34. |
| 16 | prefix | numbers | Hải Phòng | Vietnam | sí | Código de provincia al inicio del identificador. Desde la fusión en 2025 junto a 15 y 34. |
| 17 | prefix | numbers | Hưng Yên | Vietnam | sí | Desde el 1 de julio de 2025, código de Hưng Yên (anteriormente Thái Bình). Otorgado después del 89. |
| 18 | prefix | numbers | Ninh Bình | Vietnam | sí | Desde el 1 de julio de 2025, código para Ninh Bình (anteriormente Nam Định). Otorgado después de los 35. |
| 19 | prefix | numbers | Phú Thọ | Vietnam | sí | Código de provincia al inicio del identificador. Primero se asigna el 19, luego el 28 y el 88. |
| 20 | prefix | numbers | Thái Nguyên | Vietnam | sí | Código de provincia al inicio del identificador. Primero se dan 20, luego 97. |
| 21 | prefix | numbers | Lào Cai | Vietnam | sí | Desde el 1 de julio de 2025, código de Lào Cai (anteriormente Yên Bái). Se otorgará después del 24. |
| 22 | prefix | numbers | Tuyên Quang | Vietnam | sí | Código de provincia al inicio del identificador. Primero se da 22, luego 23. |
| 23 | prefix | numbers | Tuyên Quang | Vietnam | sí | Desde el 1 de julio de 2025, código de Tuyên Quang (anteriormente Hà Giang). Se entregará después de las 22. |
| 24 | prefix | numbers | Lào Cai | Vietnam | sí | Código de provincia al inicio del identificador. Primero se da 24, luego 21. |
| 25 | prefix | numbers | Lai Châu | Vietnam | sí | Código de provincia al inicio del identificador. |
| 26 | prefix | numbers | Sơn La | Vietnam | sí | Código de provincia al inicio del identificador. |
| 27 | prefix | numbers | Điện Biên | Vietnam | sí | Código de provincia al inicio del identificador. |
| 28 | prefix | numbers | Phú Thọ | Vietnam | sí | Desde el 1 de julio de 2025, código de Phú Thọ (anteriormente Hòa Bình). Se entregará después de las 19. |
| 29 | prefix | numbers | Hà Nội | Vietnam | sí | Código de provincia al inicio del identificador. |
| 30 | prefix | numbers | Hà Nội | Vietnam | sí | Código de provincia al inicio del identificador. |
| 31 | prefix | numbers | Hà Nội | Vietnam | sí | Código de provincia al inicio del identificador. |
| 32 | prefix | numbers | Hà Nội | Vietnam | sí | Código de provincia al inicio del identificador. |
| 33 | prefix | numbers | Hà Nội | Vietnam | sí | Desde la incorporación del Código Hà Tây 2008 de Hà Nội. |
| 34 | prefix | numbers | Hải Phòng | Vietnam | sí | Desde el 1 de julio de 2025, código de Hải Phòng (anteriormente Hải Dương). |
| 35 | prefix | numbers | Ninh Bình | Vietnam | sí | Código de provincia al inicio del identificador. Primero se asigna el 35, luego el 18 y el 90. |
| 36 | prefix | numbers | Thanh Hóa | Vietnam | sí | Código de provincia al inicio del identificador. |
| 37 | prefix | numbers | Nghệ An | Vietnam | sí | Código de provincia al inicio del identificador. |
| 38 | prefix | numbers | Hà Tĩnh | Vietnam | sí | Código de provincia al inicio del identificador. |
| 39 | prefix | numbers | Đồng Nai | Vietnam | sí | Código de provincia al inicio del identificador. Además de 60 y desde 2025 también 93. |
| 40 | prefix | numbers | Hà Nội | Vietnam | sí | Código adicional de Hà Nội. |
| 41 | prefix | numbers | Hồ Chí Minh | Vietnam | sí | Código de provincia al inicio del identificador. |
| 43 | prefix | numbers | Đà Nẵng | Vietnam | sí | Código de provincia al inicio del identificador. Primero se da 43, luego 92. |
| 47 | prefix | numbers | Đắk Lắk | Vietnam | sí | Código de provincia al inicio del identificador. Primero se da 47, luego 78. |
| 48 | prefix | numbers | Lâm Đồng | Vietnam | sí | Desde el 1 de julio de 2025, código de Lâm Đồng (anteriormente Đắk Nông). Otorgado después del 49. |
| 49 | prefix | numbers | Lâm Đồng | Vietnam | sí | Código de provincia al inicio del identificador. Primero se da 49, luego 48 y 86. |
| 50 | prefix | numbers | Hồ Chí Minh | Vietnam | sí | Código de provincia al inicio del identificador. |
| 51 | prefix | numbers | Hồ Chí Minh | Vietnam | sí | Código de provincia al inicio del identificador. |
| 52 | prefix | numbers | Hồ Chí Minh | Vietnam | sí | Código de provincia al inicio del identificador. |
| 53 | prefix | numbers | Hồ Chí Minh | Vietnam | sí | Código de provincia al inicio del identificador. |
| 54 | prefix | numbers | Hồ Chí Minh | Vietnam | sí | Código de provincia al inicio del identificador. |
| 55 | prefix | numbers | Hồ Chí Minh | Vietnam | sí | Código de provincia al inicio del identificador. |
| 56 | prefix | numbers | Hồ Chí Minh | Vietnam | sí | Código de provincia al inicio del identificador. |
| 57 | prefix | numbers | Hồ Chí Minh | Vietnam | sí | Código de provincia al inicio del identificador. |
| 58 | prefix | numbers | Hồ Chí Minh | Vietnam | sí | Código de provincia al inicio del identificador. |
| 59 | prefix | numbers | Hồ Chí Minh | Vietnam | sí | Código de provincia al inicio del identificador. |
| 60 | prefix | numbers | Đồng Nai | Vietnam | sí | Código de provincia al inicio del identificador. |
| 61 | prefix | numbers | Hồ Chí Minh | Vietnam | sí | Desde el 1 de julio de 2025, código de Hồ Chí Minh (anteriormente Bình Dương). |
| 62 | prefix | numbers | Tây Ninh | Vietnam | sí | Desde el 1 de julio de 2025, código de Tây Ninh (anteriormente Long An). Otorgado después de los 70. |
| 63 | prefix | numbers | Đồng Tháp | Vietnam | sí | Desde el 1 de julio de 2025, código de Đồng Tháp (anteriormente Tiền Giang). Otorgado después del 66. |
| 64 | prefix | numbers | Vĩnh Long | Vietnam | sí | Código de provincia al inicio del identificador. Primero se da 64, luego 71 y 84. |
| 65 | prefix | numbers | Cần Thơ | Vietnam | sí | Código de provincia al inicio del identificador. Primero se da 65, luego 83 y 95. |
| 66 | prefix | numbers | Đồng Tháp | Vietnam | sí | Código de provincia al inicio del identificador. Primero se da 66, luego 63. |
| 67 | prefix | numbers | An Giang | Vietnam | sí | Código de provincia al inicio del identificador. An Giang primero obtiene 68 y luego 67. |
| 68 | prefix | numbers | An Giang | Vietnam | sí | Desde el 1 de julio de 2025, código de An Giang (anteriormente Kiên Giang). An Giang otorga 68 primeros. |
| 69 | prefix | numbers | Cà Mau | Vietnam | sí | Código de provincia al inicio del identificador. Primero se da 69, luego 94. |
| 70 | prefix | numbers | Tây Ninh | Vietnam | sí | Código de provincia al inicio del identificador. Primero se asignan 70, luego 62. |
| 71 | prefix | numbers | Vĩnh Long | Vietnam | sí | Desde el 1 de julio de 2025, código de Vĩnh Long (anteriormente Bến Tre). Otorgado después del 64. |
| 72 | prefix | numbers | Hồ Chí Minh | Vietnam | sí | Desde el 1 de julio de 2025, código de Hồ Chí Minh (anteriormente Bà Rịa-Vũng Tàu). |
| 73 | prefix | numbers | Quảng Trị | Vietnam | sí | Desde el 1 de julio de 2025, código de Quảng Trị (anteriormente Quảng Bình). Otorgado después del 74. |
| 74 | prefix | numbers | Quảng Trị | Vietnam | sí | Código de provincia al inicio del identificador. Primero se da 74, luego 73. |
| 75 | prefix | numbers | Huế | Vietnam | sí | Código de la ciudad de Huế. El anuncio del gobierno del 9 de julio de 2025 todavía menciona a Thừa Thiên Huế; la reproducción posterior de Thông tư 51/2025/TT-BCA nombra a TP Huế. |
| 76 | prefix | numbers | Quảng Ngãi | Vietnam | sí | Código de provincia al inicio del identificador. Primero se da 76, luego 82. |
| 77 | prefix | numbers | Gia Lai | Vietnam | sí | Desde el 1 de julio de 2025, código de Gia Lai (anteriormente Bình Định). Otorgado después del 81. |
| 78 | prefix | numbers | Đắk Lắk | Vietnam | sí | Desde el 1 de julio de 2025, código de Đắk Lắk (anteriormente Phú Yên). Otorgado después del 47. |
| 79 | prefix | numbers | Khánh Hòa | Vietnam | sí | Código de provincia al inicio del identificador. Primero se da 79, luego 85. |
| 81 | prefix | numbers | Gia Lai | Vietnam | sí | Código de provincia al inicio del identificador. Primero se da 81, luego 77. |
| 82 | prefix | numbers | Quảng Ngãi | Vietnam | sí | Desde el 1 de julio de 2025, código de Quảng Ngãi (anteriormente Kon Tum). Otorgado después del 76. |
| 83 | prefix | numbers | Cần Thơ | Vietnam | sí | Desde el 1 de julio de 2025, código de Cần Thơ (anteriormente Sóc Trăng). Otorgado después de los 65 años. |
| 84 | prefix | numbers | Vĩnh Long | Vietnam | sí | Desde el 1 de julio de 2025, código de Vĩnh Long (anteriormente Trà Vinh). Otorgado después del 64. |
| 85 | prefix | numbers | Khánh Hòa | Vietnam | sí | Desde el 1 de julio de 2025, código de Khánh Hòa (anteriormente Ninh Thuận). Otorgado después del 79. |
| 86 | prefix | numbers | Lâm Đồng | Vietnam | sí | Desde el 1 de julio de 2025, código de Lâm Đồng (anteriormente Bình Thuận). Otorgado después del 49. |
| 88 | prefix | numbers | Phú Thọ | Vietnam | sí | Desde el 1 de julio de 2025, código de Phú Thọ (anteriormente Vĩnh Phúc). Se entregará después de las 19. |
| 89 | prefix | numbers | Hưng Yên | Vietnam | sí | Código de provincia al inicio del identificador. Primero se da 89, luego 17. |
| 90 | prefix | numbers | Ninh Bình | Vietnam | sí | Desde el 1 de julio de 2025, código de Ninh Bình (anteriormente Hà Nam). Otorgado después de los 35. |
| 92 | prefix | numbers | Đà Nẵng | Vietnam | sí | Desde el 1 de julio de 2025, código de Da Nang (anteriormente Quang Nam). Otorgado después del 43. |
| 93 | prefix | numbers | Đồng Nai | Vietnam | sí | Desde el 1 de julio de 2025, código de Đồng Nai (anteriormente Bình Phước). |
| 94 | prefix | numbers | Cà Mau | Vietnam | sí | Desde el 1 de julio de 2025, código de Cà Mau (anteriormente Bạc Liêu). Otorgado después del 69. |
| 95 | prefix | numbers | Cần Thơ | Vietnam | sí | Desde el 1 de julio de 2025, código de Cần Thơ (anteriormente Hậu Giang). Otorgado después de los 65 años. |
| 97 | prefix | numbers | Thái Nguyên | Vietnam | sí | Desde el 1 de julio de 2025, código de Thái Nguyên (anteriormente Bắc Kạn). Otorgado después de los 20. |
| 98 | prefix | numbers | Bắc Ninh | Vietnam | sí | Desde el 1 de julio de 2025, código de Bắc Ninh (anteriormente Bắc Giang). Otorgado después del 99. |
| 99 | prefix | numbers | Bắc Ninh | Vietnam | sí | Código de provincia al inicio del identificador. Primero se da 99, luego 98. |
| 13 | prefix | numbers | Hà Bắc | Vietnam | no | Históricamente hasta 1997: Provincia de Hà Bắc. Después de la división en Bắc Ninh y Bắc Giang ya no fueron reasignados. |
| 17 | prefix | numbers | Thái Bình | Vietnam | no | Históricamente hasta el 30 de junio de 2025: Provincia de Thái Bình. Desde el 1 de julio de 2025, código de Hưng Yên. |
| 18 | prefix | numbers | Nam Định | Vietnam | no | Históricamente hasta el 30 de junio de 2025: Provincia de Nam Dinh. Desde el 1 de julio de 2025 código de Ninh Bình. |
| 21 | prefix | numbers | Yên Bái | Vietnam | no | Histórico hasta el 30 de junio de 2025: Provincia de Yên Bái. Desde el 1 de julio de 2025 código de Lào Cai. |
| 23 | prefix | numbers | Hà Giang | Vietnam | no | Histórico hasta el 30 de junio de 2025: Provincia de Hà Giang. Desde el 1 de julio de 2025 código de Tuyên Quang. |
| 28 | prefix | numbers | Hòa Bình | Vietnam | no | Históricamente hasta el 30 de junio de 2025: Provincia de Hòa Bình. Desde el 1 de julio de 2025 código de Phú Thọ. |
| 33 | prefix | numbers | Hà Tây | Vietnam | no | Históricamente hasta 2008: Provincia de Hà Tây. Desde el Código de constitución de Hà Nội. |
| 34 | prefix | numbers | Hải Dương | Vietnam | no | Histórico hasta el 30 de junio de 2025: Provincia de Hải Dương. Desde el 1 de julio de 2025, código de Hải Phòng. |
| 48 | prefix | numbers | Đắk Nông | Vietnam | no | Históricamente hasta el 30 de junio de 2025: Provincia de Đắk Nông. Desde el 1 de julio de 2025, código de Lâm Đồng. |
| 61 | prefix | numbers | Bình Dương | Vietnam | no | Históricamente hasta el 30 de junio de 2025: Provincia de Bình Dương. Desde el 1 de julio de 2025 código de Hồ Chí Minh. |
| 62 | prefix | numbers | Long An | Vietnam | no | Histórico hasta el 30 de junio de 2025: Provincia de Long An. Desde el 1 de julio de 2025 código de Tây Ninh. |
| 63 | prefix | numbers | Tiền Giang | Vietnam | no | Histórico hasta el 30 de junio de 2025: Provincia de Tiền Giang. Desde el 1 de julio de 2025, código de Đồng Tháp. |
| 68 | prefix | numbers | Kiên Giang | Vietnam | no | Histórico hasta el 30 de junio de 2025: Provincia de Kiên Giang. Desde el 1 de julio de 2025, código de An Giang. |
| 71 | prefix | numbers | Bến Tre | Vietnam | no | Histórico hasta el 30 de junio de 2025: Provincia de Bến Tre. Desde el 1 de julio de 2025, código de Vĩnh Long. |
| 72 | prefix | numbers | Bà Rịa-Vũng Tàu | Vietnam | no | Históricamente hasta el 30 de junio de 2025: Provincia de Bà Rịa-Vũng Tàu. Desde el 1 de julio de 2025 código de Hồ Chí Minh. |
| 73 | prefix | numbers | Quảng Bình | Vietnam | no | Histórico hasta el 30 de junio de 2025: Provincia de Quảng Bình. Desde el 1 de julio de 2025, código de Quảng Trị. |
| 75 | prefix | numbers | Thừa Thiên Huế | Vietnam | no | Históricamente hasta el 30 de junio de 2025: Provincia de Thừa Thiên Huế. Código de la ciudad de Huế desde el 1 de julio de 2025. |
| 77 | prefix | numbers | Bình Định | Vietnam | no | Histórico hasta el 30 de junio de 2025: Provincia de Bình Định. Desde el 1 de julio de 2025 código de Gia Lai. |
| 78 | prefix | numbers | Phú Yên | Vietnam | no | Histórico hasta el 30 de junio de 2025: Provincia de Phú Yên. Desde el 1 de julio de 2025 código de Đắk Lắk. |
| 82 | prefix | numbers | Kon Tum | Vietnam | no | Históricamente hasta el 30 de junio de 2025: Provincia de Kon Tum. Desde el 1 de julio de 2025, código de Quảng Ngãi. |
| 83 | prefix | numbers | Sóc Trăng | Vietnam | no | Histórico hasta el 30 de junio de 2025: Provincia de Sóc Trăng. Desde el 1 de julio de 2025, código de Cần Thơ. |
| 84 | prefix | numbers | Trà Vinh | Vietnam | no | Históricamente hasta el 30 de junio de 2025: Provincia de Trà Vinh. Desde el 1 de julio de 2025, código de Vĩnh Long. |
| 85 | prefix | numbers | Ninh Thuận | Vietnam | no | Históricamente hasta el 30 de junio de 2025: provincia de Ninh Thuận. Desde el 1 de julio de 2025 código de Khánh Hòa. |
| 86 | prefix | numbers | Bình Thuận | Vietnam | no | Históricamente hasta el 30 de junio de 2025: Provincia de Bình Thuận. Desde el 1 de julio de 2025, código de Lâm Đồng. |
| 88 | prefix | numbers | Vĩnh Phúc | Vietnam | no | Histórico hasta el 30 de junio de 2025: Provincia de Vĩnh Phúc. Desde el 1 de julio de 2025 código de Phú Thọ. |
| 90 | prefix | numbers | Hà Nam | Vietnam | no | Histórico hasta el 30 de junio de 2025: Provincia de Hà Nam. Desde el 1 de julio de 2025 código de Ninh Bình. |
| 92 | prefix | numbers | Quảng Nam | Vietnam | no | Histórico hasta el 30 de junio de 2025: Provincia de Quảng Nam. Desde el 1 de julio de 2025, código de Da Nang. |
| 93 | prefix | numbers | Bình Phước | Vietnam | no | Históricamente hasta el 30 de junio de 2025: Provincia de Bình Phước. Desde el 1 de julio de 2025, código de Đồng Nai. |
| 94 | prefix | numbers | Bạc Liêu | Vietnam | no | Histórico hasta el 30 de junio de 2025: Provincia de Bạc Liêu. Desde el 1 de julio de 2025 código de Cà Mau. |
| 95 | prefix | numbers | Hậu Giang | Vietnam | no | Histórico hasta el 30 de junio de 2025: Provincia de Hậu Giang. Desde el 1 de julio de 2025, código de Cần Thơ. |
| 97 | prefix | numbers | Bắc Kạn | Vietnam | no | Histórico hasta el 30 de junio de 2025: Provincia de Bắc Kạn. Desde el 1 de julio de 2025 código de Thái Nguyên. |
| 98 | prefix | numbers | Bắc Giang | Vietnam | no | Histórico hasta el 30 de junio de 2025: Provincia de Bắc Giang. Desde el 1 de julio de 2025, código de Bắc Ninh. |
