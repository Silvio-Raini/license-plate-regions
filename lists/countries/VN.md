# Vietnam (VN)

- Continent: Asia
- Records: 112 (80 active, 32 inactive)
- Data: [`VN.json`](../../data/countries/VN.json)
- Notes: [`VN.md`](../../notes/VN.md)
- Sources: [`VN.md`](../../sources/VN.md)

## Further information

# Vietnam (VN)

## Current system
Registration by the Ministry of Public Security. The first two digits of the identifier are the province or city code (`position: prefix`, `code_type: numbers`). As of July 1, 2025, there are 34 provinces and centrally administered cities; the codes of the merged units remain valid and will be further assigned (Thông tư 51/2025/TT-BCA). First the code of the unit that has retained its name is assigned, then the remaining codes from low to high. Exception: An Giang scores 68 first.

## Dataset
- 80 active geographic codes (11-99 excluding 13, 42, 44, 45, 46, 80, 87, 91, 96).
- 30 historical assignments of the same codes to the provinces before July 1, 2025 (`is_active: false`).
- 13: historically Hà Bắc until 1997, not reassigned after that.
- 33: historically Hà Tây until incorporation into Hà Nội in 2008; the code remains active for Hà Nội.
- 75: The government announcement of July 9, 2025 still mentions Thừa Thiên Huế. The later rendition of Thông tư 51/2025/TT-BCA names TP Huế. In the data set, the active code is Huế; the historical entry remains Thừa Thiên Huế.

## Not recorded
- 80: Central authorities, not geographical.
- Military license plates (letter pairs such as AA, KA), diplomatic and foreigner license plates (NG, QT, NN, CV) as well as the special series LD, DA, HC and KT.
- Reserved, never assigned codes 42, 44, 45, 46, 87, 91, 96.

## Gaps
- French Colonial: three-digit location codes (XXX1111); a complete list could not be found.
- 1978–1984: license plate with numbers and three letters of the city name; a complete list of letter codes was not found.
- Whether 48 already referred to Bình Thuận before the founding of Đắk Nông (2004), and whether 27 belonged to Lai Châu before the founding of Đện Biên, is only indicated in an older collective source and is not taken over.
- The statement that 40 was a code for Hà Tây before 2014 contradicts the official assignment of 33 to Hà Tây and was not adopted.

## Sources

# Sources VN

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

## Codes

| Code | Position | Type | Region | Parent region | Active | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| 11 | prefix | numbers | Cao Bằng | Vietnam | yes | Province code at the beginning of the identifier. |
| 12 | prefix | numbers | Lạng Sơn | Vietnam | yes | Province code at the beginning of the identifier. |
| 14 | prefix | numbers | Quảng Ninh | Vietnam | yes | Province code at the beginning of the identifier. |
| 15 | prefix | numbers | Hải Phòng | Vietnam | yes | Province code at the beginning of the identifier. Since the merger in 2025 alongside 16 and 34. |
| 16 | prefix | numbers | Hải Phòng | Vietnam | yes | Province code at the beginning of the identifier. Since the merger in 2025 next to 15 and 34. |
| 17 | prefix | numbers | Hưng Yên | Vietnam | yes | Since July 1, 2025, code from Hưng Yên (previously Thái Bình). Assigned after 89. |
| 18 | prefix | numbers | Ninh Bình | Vietnam | yes | Since July 1, 2025, code for Ninh Bình (previously Nam Định). Assigned after 35. |
| 19 | prefix | numbers | Phú Thọ | Vietnam | yes | Province code at the beginning of the identifier. First 19 is assigned, then 28 and 88. |
| 20 | prefix | numbers | Thái Nguyên | Vietnam | yes | Province code at the beginning of the identifier. First 20 is given, then 97. |
| 21 | prefix | numbers | Lào Cai | Vietnam | yes | Since July 1, 2025, code from Lào Cai (previously Yên Bái). Will be assigned after 24. |
| 22 | prefix | numbers | Tuyên Quang | Vietnam | yes | Province code at the beginning of the identifier. First 22 is given, then 23. |
| 23 | prefix | numbers | Tuyên Quang | Vietnam | yes | Since July 1, 2025, code from Tuyên Quang (previously Hà Giang). Will be assigned after 22. |
| 24 | prefix | numbers | Lào Cai | Vietnam | yes | Province code at the beginning of the identifier. First 24 is given, then 21. |
| 25 | prefix | numbers | Lai Châu | Vietnam | yes | Province code at the beginning of the identifier. |
| 26 | prefix | numbers | Sơn La | Vietnam | yes | Province code at the beginning of the identifier. |
| 27 | prefix | numbers | Điện Biên | Vietnam | yes | Province code at the beginning of the identifier. |
| 28 | prefix | numbers | Phú Thọ | Vietnam | yes | Since July 1, 2025, code from Phú Thọ (previously Hòa Bình). Will be assigned after 19. |
| 29 | prefix | numbers | Hà Nội | Vietnam | yes | Province code at the beginning of the identifier. |
| 30 | prefix | numbers | Hà Nội | Vietnam | yes | Province code at the beginning of the identifier. |
| 31 | prefix | numbers | Hà Nội | Vietnam | yes | Province code at the beginning of the identifier. |
| 32 | prefix | numbers | Hà Nội | Vietnam | yes | Province code at the beginning of the identifier. |
| 33 | prefix | numbers | Hà Nội | Vietnam | yes | Since the incorporation of Hà Tây 2008 Code of Hà Nội. |
| 34 | prefix | numbers | Hải Phòng | Vietnam | yes | Since July 1, 2025 code from Hải Phòng (previously Hải Dương). |
| 35 | prefix | numbers | Ninh Bình | Vietnam | yes | Province code at the beginning of the identifier. First 35 is assigned, then 18 and 90. |
| 36 | prefix | numbers | Thanh Hóa | Vietnam | yes | Province code at the beginning of the identifier. |
| 37 | prefix | numbers | Nghệ An | Vietnam | yes | Province code at the beginning of the identifier. |
| 38 | prefix | numbers | Hà Tĩnh | Vietnam | yes | Province code at the beginning of the identifier. |
| 39 | prefix | numbers | Đồng Nai | Vietnam | yes | Province code at the beginning of the identifier. In addition to 60 and since 2025 also 93. |
| 40 | prefix | numbers | Hà Nội | Vietnam | yes | Additional code from Hà Nội. |
| 41 | prefix | numbers | Hồ Chí Minh | Vietnam | yes | Province code at the beginning of the identifier. |
| 43 | prefix | numbers | Đà Nẵng | Vietnam | yes | Province code at the beginning of the identifier. First 43 is given, then 92. |
| 47 | prefix | numbers | Đắk Lắk | Vietnam | yes | Province code at the beginning of the identifier. First 47 is given, then 78. |
| 48 | prefix | numbers | Lâm Đồng | Vietnam | yes | Since July 1, 2025, code from Lâm Đồng (previously Đắk Nông). Assigned after 49. |
| 49 | prefix | numbers | Lâm Đồng | Vietnam | yes | Province code at the beginning of the identifier. First 49 is given, then 48 and 86. |
| 50 | prefix | numbers | Hồ Chí Minh | Vietnam | yes | Province code at the beginning of the identifier. |
| 51 | prefix | numbers | Hồ Chí Minh | Vietnam | yes | Province code at the beginning of the identifier. |
| 52 | prefix | numbers | Hồ Chí Minh | Vietnam | yes | Province code at the beginning of the identifier. |
| 53 | prefix | numbers | Hồ Chí Minh | Vietnam | yes | Province code at the beginning of the identifier. |
| 54 | prefix | numbers | Hồ Chí Minh | Vietnam | yes | Province code at the beginning of the identifier. |
| 55 | prefix | numbers | Hồ Chí Minh | Vietnam | yes | Province code at the beginning of the identifier. |
| 56 | prefix | numbers | Hồ Chí Minh | Vietnam | yes | Province code at the beginning of the identifier. |
| 57 | prefix | numbers | Hồ Chí Minh | Vietnam | yes | Province code at the beginning of the identifier. |
| 58 | prefix | numbers | Hồ Chí Minh | Vietnam | yes | Province code at the beginning of the identifier. |
| 59 | prefix | numbers | Hồ Chí Minh | Vietnam | yes | Province code at the beginning of the identifier. |
| 60 | prefix | numbers | Đồng Nai | Vietnam | yes | Province code at the beginning of the identifier. |
| 61 | prefix | numbers | Hồ Chí Minh | Vietnam | yes | Since July 1, 2025, code from Hồ Chí Minh (previously Bình Dương). |
| 62 | prefix | numbers | Tây Ninh | Vietnam | yes | Since July 1, 2025, code from Tây Ninh (previously Long An). Assigned after 70. |
| 63 | prefix | numbers | Đồng Tháp | Vietnam | yes | Since July 1, 2025, code from Đồng Tháp (previously Tiền Giang). Assigned after 66. |
| 64 | prefix | numbers | Vĩnh Long | Vietnam | yes | Province code at the beginning of the identifier. First 64 is given, then 71 and 84. |
| 65 | prefix | numbers | Cần Thơ | Vietnam | yes | Province code at the beginning of the identifier. First 65 is given, then 83 and 95. |
| 66 | prefix | numbers | Đồng Tháp | Vietnam | yes | Province code at the beginning of the identifier. First 66 is given, then 63. |
| 67 | prefix | numbers | An Giang | Vietnam | yes | Province code at the beginning of the identifier. An Giang first scores 68, then 67. |
| 68 | prefix | numbers | An Giang | Vietnam | yes | Since July 1, 2025 code from An Giang (previously Kiên Giang). An Giang assigns 68 first. |
| 69 | prefix | numbers | Cà Mau | Vietnam | yes | Province code at the beginning of the identifier. First 69 is given, then 94. |
| 70 | prefix | numbers | Tây Ninh | Vietnam | yes | Province code at the beginning of the identifier. First 70 is assigned, then 62. |
| 71 | prefix | numbers | Vĩnh Long | Vietnam | yes | Since July 1, 2025, code from Vĩnh Long (previously Bến Tre). Assigned after 64. |
| 72 | prefix | numbers | Hồ Chí Minh | Vietnam | yes | Since July 1, 2025, code from Hồ Chí Minh (previously Bà Rịa-Vũng Tàu). |
| 73 | prefix | numbers | Quảng Trị | Vietnam | yes | Since July 1, 2025, code from Quảng Trị (previously Quảng Bình). Assigned after 74. |
| 74 | prefix | numbers | Quảng Trị | Vietnam | yes | Province code at the beginning of the identifier. First 74 is given, then 73. |
| 75 | prefix | numbers | Huế | Vietnam | yes | Huế city code. The government announcement of July 9, 2025 still mentions Thừa Thiên Huế; the later reproduction of Thông tư 51/2025/TT-BCA names TP Huế. |
| 76 | prefix | numbers | Quảng Ngãi | Vietnam | yes | Province code at the beginning of the identifier. First 76 is given, then 82. |
| 77 | prefix | numbers | Gia Lai | Vietnam | yes | Since July 1, 2025, code from Gia Lai (previously Bình Định). Assigned after 81. |
| 78 | prefix | numbers | Đắk Lắk | Vietnam | yes | Since July 1, 2025, code from Đắk Lắk (previously Phú Yên). Assigned after 47. |
| 79 | prefix | numbers | Khánh Hòa | Vietnam | yes | Province code at the beginning of the identifier. First 79 is given, then 85. |
| 81 | prefix | numbers | Gia Lai | Vietnam | yes | Province code at the beginning of the identifier. First 81 is given, then 77. |
| 82 | prefix | numbers | Quảng Ngãi | Vietnam | yes | Since July 1, 2025, code from Quảng Ngãi (previously Kon Tum). Assigned after 76. |
| 83 | prefix | numbers | Cần Thơ | Vietnam | yes | Since July 1, 2025, code from Cần Thơ (previously Sóc Trăng). Assigned after 65. |
| 84 | prefix | numbers | Vĩnh Long | Vietnam | yes | Since July 1, 2025, code from Vĩnh Long (previously Trà Vinh). Assigned after 64. |
| 85 | prefix | numbers | Khánh Hòa | Vietnam | yes | Since July 1, 2025, code from Khánh Hòa (previously Ninh Thuận). Assigned after 79. |
| 86 | prefix | numbers | Lâm Đồng | Vietnam | yes | Since July 1, 2025, code from Lâm Đồng (previously Bình Thuận). Assigned after 49. |
| 88 | prefix | numbers | Phú Thọ | Vietnam | yes | Since July 1, 2025, code from Phú Thọ (previously Vĩnh Phúc). Will be assigned after 19. |
| 89 | prefix | numbers | Hưng Yên | Vietnam | yes | Province code at the beginning of the identifier. First 89 is given, then 17. |
| 90 | prefix | numbers | Ninh Bình | Vietnam | yes | Since July 1, 2025, code from Ninh Bình (previously Hà Nam). Assigned after 35. |
| 92 | prefix | numbers | Đà Nẵng | Vietnam | yes | Since July 1, 2025, code from Da Nang (previously Quang Nam). Assigned after 43. |
| 93 | prefix | numbers | Đồng Nai | Vietnam | yes | Since July 1, 2025, code from Đồng Nai (previously Bình Phước). |
| 94 | prefix | numbers | Cà Mau | Vietnam | yes | Since July 1, 2025, code from Cà Mau (previously Bạc Liêu). Assigned after 69. |
| 95 | prefix | numbers | Cần Thơ | Vietnam | yes | Since July 1, 2025, code from Cần Thơ (previously Hậu Giang). Assigned after 65. |
| 97 | prefix | numbers | Thái Nguyên | Vietnam | yes | Since July 1, 2025, code from Thái Nguyên (previously Bắc Kạn). Assigned after 20. |
| 98 | prefix | numbers | Bắc Ninh | Vietnam | yes | Since July 1, 2025, code from Bắc Ninh (previously Bắc Giang). Assigned after 99. |
| 99 | prefix | numbers | Bắc Ninh | Vietnam | yes | Province code at the beginning of the identifier. First 99 is given, then 98. |
| 13 | prefix | numbers | Hà Bắc | Vietnam | no | Historically until 1997: Hà Bắc Province. After the division into Bắc Ninh and Bắc Giang no longer reassigned. |
| 17 | prefix | numbers | Thái Bình | Vietnam | no | Historically until June 30, 2025: Thái Bình Province. Since July 1, 2025 code from Hưng Yên. |
| 18 | prefix | numbers | Nam Định | Vietnam | no | Historically until June 30, 2025: Nam Dinh Province. Since July 1, 2025 code from Ninh Bình. |
| 21 | prefix | numbers | Yên Bái | Vietnam | no | Historical until June 30, 2025: Yên Bái Province. Since July 1, 2025 code from Lào Cai. |
| 23 | prefix | numbers | Hà Giang | Vietnam | no | Historical until June 30, 2025: Hà Giang Province. Since July 1, 2025 code from Tuyên Quang. |
| 28 | prefix | numbers | Hòa Bình | Vietnam | no | Historically until June 30, 2025: Hòa Bình Province. Since July 1, 2025 code from Phú Thọ. |
| 33 | prefix | numbers | Hà Tây | Vietnam | no | Historically until 2008: Hà Tây Province. Since the incorporation Code of Hà Nội. |
| 34 | prefix | numbers | Hải Dương | Vietnam | no | Historical until June 30, 2025: Hải Dương Province. Since July 1, 2025 code from Hải Phòng. |
| 48 | prefix | numbers | Đắk Nông | Vietnam | no | Historically until June 30, 2025: Đắk Nông Province. Since July 1, 2025 code from Lâm Đồng. |
| 61 | prefix | numbers | Bình Dương | Vietnam | no | Historically until June 30, 2025: Bình Dương Province. Since July 1, 2025 code from Hồ Chí Minh. |
| 62 | prefix | numbers | Long An | Vietnam | no | Historical until June 30, 2025: Long An Province. Since July 1, 2025 code from Tây Ninh. |
| 63 | prefix | numbers | Tiền Giang | Vietnam | no | Historical until June 30, 2025: Tiền Giang Province. Since July 1, 2025 code from Đồng Tháp. |
| 68 | prefix | numbers | Kiên Giang | Vietnam | no | Historical until June 30, 2025: Kiên Giang Province. Since July 1, 2025 code from An Giang. |
| 71 | prefix | numbers | Bến Tre | Vietnam | no | Historical until June 30, 2025: Bến Tre Province. Since July 1, 2025 code by Vĩnh Long. |
| 72 | prefix | numbers | Bà Rịa-Vũng Tàu | Vietnam | no | Historically until June 30, 2025: Bà Rịa-Vũng Tàu Province. Since July 1, 2025 code from Hồ Chí Minh. |
| 73 | prefix | numbers | Quảng Bình | Vietnam | no | Historical until June 30, 2025: Quảng Bình Province. Since July 1, 2025 code from Quảng Trị. |
| 75 | prefix | numbers | Thừa Thiên Huế | Vietnam | no | Historically until June 30, 2025: Thừa Thiên Huế Province. Code of the city of Huế since July 1, 2025. |
| 77 | prefix | numbers | Bình Định | Vietnam | no | Historical until June 30, 2025: Bình Định Province. Since July 1, 2025 code by Gia Lai. |
| 78 | prefix | numbers | Phú Yên | Vietnam | no | Historical until June 30, 2025: Phú Yên Province. Since July 1, 2025 code from Đắk Lắk. |
| 82 | prefix | numbers | Kon Tum | Vietnam | no | Historically until June 30, 2025: Kon Tum Province. Since July 1, 2025 code from Quảng Ngãi. |
| 83 | prefix | numbers | Sóc Trăng | Vietnam | no | Historical until June 30, 2025: Sóc Trăng Province. Since July 1, 2025 code from Cần Thơ. |
| 84 | prefix | numbers | Trà Vinh | Vietnam | no | Historically until June 30, 2025: Trà Vinh Province. Since July 1, 2025 code by Vĩnh Long. |
| 85 | prefix | numbers | Ninh Thuận | Vietnam | no | Historically until June 30, 2025: Ninh Thuận Province. Since July 1, 2025 code from Khánh Hòa. |
| 86 | prefix | numbers | Bình Thuận | Vietnam | no | Historically until June 30, 2025: Bình Thuận Province. Since July 1, 2025 code from Lâm Đồng. |
| 88 | prefix | numbers | Vĩnh Phúc | Vietnam | no | Historical until June 30, 2025: Vĩnh Phúc Province. Since July 1, 2025 code from Phú Thọ. |
| 90 | prefix | numbers | Hà Nam | Vietnam | no | Historical until June 30, 2025: Hà Nam Province. Since July 1, 2025 code from Ninh Bình. |
| 92 | prefix | numbers | Quảng Nam | Vietnam | no | Historical until June 30, 2025: Quảng Nam Province. Since July 1, 2025 code from Da Nang. |
| 93 | prefix | numbers | Bình Phước | Vietnam | no | Historically until June 30, 2025: Bình Phước Province. Since July 1, 2025 code from Đồng Nai. |
| 94 | prefix | numbers | Bạc Liêu | Vietnam | no | Historical until June 30, 2025: Bạc Liêu Province. Since July 1, 2025 code from Cà Mau. |
| 95 | prefix | numbers | Hậu Giang | Vietnam | no | Historical until June 30, 2025: Hậu Giang Province. Since July 1, 2025 code from Cần Thơ. |
| 97 | prefix | numbers | Bắc Kạn | Vietnam | no | Historical until June 30, 2025: Bắc Kạn Province. Since July 1, 2025 code by Thái Nguyên. |
| 98 | prefix | numbers | Bắc Giang | Vietnam | no | Historical until June 30, 2025: Bắc Giang Province. Since July 1, 2025 code from Bắc Ninh. |
