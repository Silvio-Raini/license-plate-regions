# Vietnam (VN)

- Continent: Asie
- Entrées: 112 (80 actifs, 32 inactifs)
- Données: [`VN.json`](../../data/countries/VN.json)
- Notes: [`VN.md`](../../notes/VN.md)
- Sources: [`VN.md`](../../sources/VN.md)

## Informations complémentaires

# Vietnam (VN)

## Système actuel
Agrément du Ministère de la Sécurité Publique. Les deux premiers chiffres de l'identifiant sont le code de la province ou de la ville (`position: prefix`, `code_type: numbers`). Au 1er juillet 2025, il existe 34 provinces et villes administrées centralement ; les codes des unités fusionnées restent valables et seront attribués ultérieurement (Thông tư 51/2025/TT-BCA). Le code de l'unité qui a conservé son nom est d'abord attribué, puis les codes restants de bas en haut. Exception : An Giang marque 68 en premier.

## Jeu de données
- 80 codes géographiques actifs (11-99 hors 13, 42, 44, 45, 46, 80, 87, 91, 96).
- 30 attributions historiques des mêmes codes aux provinces avant le 1er juillet 2025 (`is_active: false`).
- 13 : historiquement Hà Bắc jusqu'en 1997, non réaffecté par la suite.
- 33 : historiquement Hà Tây jusqu'à son incorporation à Hà Nội en 2008 ; le code reste actif pour Hà Nội.
- 75 : L'annonce gouvernementale du 9 juillet 2025 mentionne toujours Thừa Thiên Huế. La version ultérieure de Thông tư 51/2025/TT-BCA nomme TP Huế. Dans l'ensemble de données, le code actif est Huế ; l'entrée historique reste Thừa Thiên Huế.

## Non enregistré
- 80 : Autorités centrales, non géographiques.
- Les plaques d'immatriculation militaires (paires de lettres telles que AA, KA), les plaques d'immatriculation diplomatiques et étrangères (NG, QT, NN, CV) ainsi que les séries spéciales LD, DA, HC et KT.
- Codes réservés, jamais attribués 42, 44, 45, 46, 87, 91, 96.

## Lacunes
- Colonial français : codes de localisation à trois chiffres (XXX1111) ; une liste complète n'a pas pu être trouvée.
- 1978-1984 : plaque d'immatriculation avec chiffres et trois lettres du nom de la ville ; une liste complète des codes de lettres n'a pas été trouvée.
- Si 48 faisaient déjà référence à Bình Thuận avant la fondation de Đắk Nông (2004), et si 27 appartenaient à Lai Châu avant la fondation de Đện Biên, n'est indiqué que dans une source collective plus ancienne et n'est pas repris.
- L'affirmation selon laquelle 40 était un code pour Hà Tây avant 2014 contredit l'attribution officielle du 33 à Hà Tây et n'a pas été adoptée.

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

| Code | Position | Type | Région | Région parente | Actif | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| 11 | prefix | numbers | Cao Bằng | Vietnam | oui | Code provincial au début de l'identifiant. |
| 12 | prefix | numbers | Lạng Sơn | Vietnam | oui | Code provincial au début de l'identifiant. |
| 14 | prefix | numbers | Quảng Ninh | Vietnam | oui | Code provincial au début de l'identifiant. |
| 15 | prefix | numbers | Hải Phòng | Vietnam | oui | Code provincial au début de l'identifiant. Depuis la fusion de 2025, à côté de 16 et 34. |
| 16 | prefix | numbers | Hải Phòng | Vietnam | oui | Code provincial au début de l'identifiant. Depuis la fusion de 2025, à côté de 15 et 34. |
| 17 | prefix | numbers | Hưng Yên | Vietnam | oui | Depuis le 1.7.2025, code de Hưng Yên (auparavant Thái Bình). Émis après 89. |
| 18 | prefix | numbers | Ninh Bình | Vietnam | oui | Depuis le 1.7.2025, code de Ninh Bình (auparavant Nam Định). Émis après 35. |
| 19 | prefix | numbers | Phú Thọ | Vietnam | oui | Code provincial au début de l'identifiant. 19 est émis en premier, puis 28 et 88. |
| 20 | prefix | numbers | Thái Nguyên | Vietnam | oui | Code provincial au début de l'identifiant. 20 est émis en premier, puis 97. |
| 21 | prefix | numbers | Lào Cai | Vietnam | oui | Depuis le 1.7.2025, code de Lào Cai (auparavant Yên Bái). Émis après 24. |
| 22 | prefix | numbers | Tuyên Quang | Vietnam | oui | Code provincial au début de l'identifiant. 22 est émis en premier, puis 23. |
| 23 | prefix | numbers | Tuyên Quang | Vietnam | oui | Depuis le 1.7.2025, code de Tuyên Quang (auparavant Hà Giang). Émis après 22. |
| 24 | prefix | numbers | Lào Cai | Vietnam | oui | Code provincial au début de l'identifiant. 24 est émis en premier, puis 21. |
| 25 | prefix | numbers | Lai Châu | Vietnam | oui | Code provincial au début de l'identifiant. |
| 26 | prefix | numbers | Sơn La | Vietnam | oui | Code provincial au début de l'identifiant. |
| 27 | prefix | numbers | Điện Biên | Vietnam | oui | Code provincial au début de l'identifiant. |
| 28 | prefix | numbers | Phú Thọ | Vietnam | oui | Depuis le 1.7.2025, code de Phú Thọ (auparavant Hòa Bình). Émis après 19. |
| 29 | prefix | numbers | Hà Nội | Vietnam | oui | Code provincial au début de l'identifiant. |
| 30 | prefix | numbers | Hà Nội | Vietnam | oui | Code provincial au début de l'identifiant. |
| 31 | prefix | numbers | Hà Nội | Vietnam | oui | Code provincial au début de l'identifiant. |
| 32 | prefix | numbers | Hà Nội | Vietnam | oui | Code provincial au début de l'identifiant. |
| 33 | prefix | numbers | Hà Nội | Vietnam | oui | Depuis l'intégration de Hà Tây en 2008, code de Hà Nội. |
| 34 | prefix | numbers | Hải Phòng | Vietnam | oui | Depuis le 1.7.2025, code de Hải Phòng (auparavant Hải Dương). |
| 35 | prefix | numbers | Ninh Bình | Vietnam | oui | Code provincial au début de l'identifiant. 35 est émis en premier, puis 18 et 90. |
| 36 | prefix | numbers | Thanh Hóa | Vietnam | oui | Code provincial au début de l'identifiant. |
| 37 | prefix | numbers | Nghệ An | Vietnam | oui | Code provincial au début de l'identifiant. |
| 38 | prefix | numbers | Hà Tĩnh | Vietnam | oui | Code provincial au début de l'identifiant. |
| 39 | prefix | numbers | Đồng Nai | Vietnam | oui | Code provincial au début de l'identifiant. À côté de 60 et, depuis 2025, aussi de 93. |
| 40 | prefix | numbers | Hà Nội | Vietnam | oui | Code supplémentaire de Hà Nội. |
| 41 | prefix | numbers | Hồ Chí Minh | Vietnam | oui | Code provincial au début de l'identifiant. |
| 43 | prefix | numbers | Đà Nẵng | Vietnam | oui | Code provincial au début de l'identifiant. 43 est émis en premier, puis 92. |
| 47 | prefix | numbers | Đắk Lắk | Vietnam | oui | Code provincial au début de l'identifiant. 47 est émis en premier, puis 78. |
| 48 | prefix | numbers | Lâm Đồng | Vietnam | oui | Depuis le 1.7.2025, code de Lâm Đồng (auparavant Đắk Nông). Émis après 49. |
| 49 | prefix | numbers | Lâm Đồng | Vietnam | oui | Code provincial au début de l'identifiant. 49 est émis en premier, puis 48 et 86. |
| 50 | prefix | numbers | Hồ Chí Minh | Vietnam | oui | Code provincial au début de l'identifiant. |
| 51 | prefix | numbers | Hồ Chí Minh | Vietnam | oui | Code provincial au début de l'identifiant. |
| 52 | prefix | numbers | Hồ Chí Minh | Vietnam | oui | Code provincial au début de l'identifiant. |
| 53 | prefix | numbers | Hồ Chí Minh | Vietnam | oui | Code provincial au début de l'identifiant. |
| 54 | prefix | numbers | Hồ Chí Minh | Vietnam | oui | Code provincial au début de l'identifiant. |
| 55 | prefix | numbers | Hồ Chí Minh | Vietnam | oui | Code provincial au début de l'identifiant. |
| 56 | prefix | numbers | Hồ Chí Minh | Vietnam | oui | Code provincial au début de l'identifiant. |
| 57 | prefix | numbers | Hồ Chí Minh | Vietnam | oui | Code provincial au début de l'identifiant. |
| 58 | prefix | numbers | Hồ Chí Minh | Vietnam | oui | Code provincial au début de l'identifiant. |
| 59 | prefix | numbers | Hồ Chí Minh | Vietnam | oui | Code provincial au début de l'identifiant. |
| 60 | prefix | numbers | Đồng Nai | Vietnam | oui | Code provincial au début de l'identifiant. |
| 61 | prefix | numbers | Hồ Chí Minh | Vietnam | oui | Depuis le 1.7.2025, code de Hồ Chí Minh (auparavant Bình Dương). |
| 62 | prefix | numbers | Tây Ninh | Vietnam | oui | Depuis le 1.7.2025, code de Tây Ninh (auparavant Long An). Émis après 70. |
| 63 | prefix | numbers | Đồng Tháp | Vietnam | oui | Depuis le 1.7.2025, code de Đồng Tháp (auparavant Tiền Giang). Émis après 66. |
| 64 | prefix | numbers | Vĩnh Long | Vietnam | oui | Code provincial au début de l'identifiant. 64 est émis en premier, puis 71 et 84. |
| 65 | prefix | numbers | Cần Thơ | Vietnam | oui | Code provincial au début de l'identifiant. 65 est émis en premier, puis 83 et 95. |
| 66 | prefix | numbers | Đồng Tháp | Vietnam | oui | Code provincial au début de l'identifiant. 66 est émis en premier, puis 63. |
| 67 | prefix | numbers | An Giang | Vietnam | oui | Code provincial au début de l'identifiant. An Giang émet d'abord 68, puis 67. |
| 68 | prefix | numbers | An Giang | Vietnam | oui | Depuis le 1.7.2025, code d'An Giang (auparavant Kiên Giang). An Giang émet 68 en premier. |
| 69 | prefix | numbers | Cà Mau | Vietnam | oui | Code provincial au début de l'identifiant. 69 est émis en premier, puis 94. |
| 70 | prefix | numbers | Tây Ninh | Vietnam | oui | Code provincial au début de l'identifiant. 70 est émis en premier, puis 62. |
| 71 | prefix | numbers | Vĩnh Long | Vietnam | oui | Depuis le 1.7.2025, code de Vĩnh Long (auparavant Bến Tre). Émis après 64. |
| 72 | prefix | numbers | Hồ Chí Minh | Vietnam | oui | Depuis le 1.7.2025, code de Hồ Chí Minh (auparavant Bà Rịa-Vũng Tàu). |
| 73 | prefix | numbers | Quảng Trị | Vietnam | oui | Depuis le 1.7.2025, code de Quảng Trị (auparavant Quảng Bình). Émis après 74. |
| 74 | prefix | numbers | Quảng Trị | Vietnam | oui | Code provincial au début de l'identifiant. 74 est émis en premier, puis 73. |
| 75 | prefix | numbers | Huế | Vietnam | oui | Code de la ville de Huế. Le communiqué gouvernemental du 9.7.2025 mentionne encore Thừa Thiên Huế ; la reproduction ultérieure de Thông tư 51/2025/TT-BCA mentionne TP Huế. |
| 76 | prefix | numbers | Quảng Ngãi | Vietnam | oui | Code provincial au début de l'identifiant. 76 est émis en premier, puis 82. |
| 77 | prefix | numbers | Gia Lai | Vietnam | oui | Depuis le 1.7.2025, code de Gia Lai (auparavant Bình Định). Émis après 81. |
| 78 | prefix | numbers | Đắk Lắk | Vietnam | oui | Depuis le 1.7.2025, code de Đắk Lắk (auparavant Phú Yên). Émis après 47. |
| 79 | prefix | numbers | Khánh Hòa | Vietnam | oui | Code provincial au début de l'identifiant. 79 est émis en premier, puis 85. |
| 81 | prefix | numbers | Gia Lai | Vietnam | oui | Code provincial au début de l'identifiant. 81 est émis en premier, puis 77. |
| 82 | prefix | numbers | Quảng Ngãi | Vietnam | oui | Depuis le 1.7.2025, code de Quảng Ngãi (auparavant Kon Tum). Émis après 76. |
| 83 | prefix | numbers | Cần Thơ | Vietnam | oui | Depuis le 1.7.2025, code de Cần Thơ (auparavant Sóc Trăng). Émis après 65. |
| 84 | prefix | numbers | Vĩnh Long | Vietnam | oui | Depuis le 1.7.2025, code de Vĩnh Long (auparavant Trà Vinh). Émis après 64. |
| 85 | prefix | numbers | Khánh Hòa | Vietnam | oui | Depuis le 1.7.2025, code de Khánh Hòa (auparavant Ninh Thuận). Émis après 79. |
| 86 | prefix | numbers | Lâm Đồng | Vietnam | oui | Depuis le 1.7.2025, code de Lâm Đồng (auparavant Bình Thuận). Émis après 49. |
| 88 | prefix | numbers | Phú Thọ | Vietnam | oui | Depuis le 1.7.2025, code de Phú Thọ (auparavant Vĩnh Phúc). Émis après 19. |
| 89 | prefix | numbers | Hưng Yên | Vietnam | oui | Code provincial au début de l'identifiant. 89 est émis en premier, puis 17. |
| 90 | prefix | numbers | Ninh Bình | Vietnam | oui | Depuis le 1.7.2025, code de Ninh Bình (auparavant Hà Nam). Émis après 35. |
| 92 | prefix | numbers | Đà Nẵng | Vietnam | oui | Depuis le 1.7.2025, code de Đà Nẵng (auparavant Quảng Nam). Émis après 43. |
| 93 | prefix | numbers | Đồng Nai | Vietnam | oui | Depuis le 1.7.2025, code de Đồng Nai (auparavant Bình Phước). |
| 94 | prefix | numbers | Cà Mau | Vietnam | oui | Depuis le 1.7.2025, code de Cà Mau (auparavant Bạc Liêu). Émis après 69. |
| 95 | prefix | numbers | Cần Thơ | Vietnam | oui | Depuis le 1.7.2025, code de Cần Thơ (auparavant Hậu Giang). Émis après 65. |
| 97 | prefix | numbers | Thái Nguyên | Vietnam | oui | Depuis le 1.7.2025, code de Thái Nguyên (auparavant Bắc Kạn). Émis après 20. |
| 98 | prefix | numbers | Bắc Ninh | Vietnam | oui | Depuis le 1.7.2025, code de Bắc Ninh (auparavant Bắc Giang). Émis après 99. |
| 99 | prefix | numbers | Bắc Ninh | Vietnam | oui | Code provincial au début de l'identifiant. 99 est émis en premier, puis 98. |
| 13 | prefix | numbers | Hà Bắc | Vietnam | non | Historique jusqu'en 1997 : province de Hà Bắc. N'a plus été émis pour de nouvelles immatriculations après la scission en Bắc Ninh et Bắc Giang. |
| 17 | prefix | numbers | Thái Bình | Vietnam | non | Historique jusqu'au 30.6.2025 : province de Thái Bình. Depuis le 1.7.2025, code de Hưng Yên. |
| 18 | prefix | numbers | Nam Định | Vietnam | non | Historique jusqu'au 30.6.2025 : province de Nam Định. Depuis le 1.7.2025, code de Ninh Bình. |
| 21 | prefix | numbers | Yên Bái | Vietnam | non | Historique jusqu'au 30.6.2025 : province de Yên Bái. Depuis le 1.7.2025, code de Lào Cai. |
| 23 | prefix | numbers | Hà Giang | Vietnam | non | Historique jusqu'au 30.6.2025 : province de Hà Giang. Depuis le 1.7.2025, code de Tuyên Quang. |
| 28 | prefix | numbers | Hòa Bình | Vietnam | non | Historique jusqu'au 30.6.2025 : province de Hòa Bình. Depuis le 1.7.2025, code de Phú Thọ. |
| 33 | prefix | numbers | Hà Tây | Vietnam | non | Historique jusqu'en 2008 : province de Hà Tây. Depuis l'intégration, code de Hà Nội. |
| 34 | prefix | numbers | Hải Dương | Vietnam | non | Historique jusqu'au 30.6.2025 : province de Hải Dương. Depuis le 1.7.2025, code de Hải Phòng. |
| 48 | prefix | numbers | Đắk Nông | Vietnam | non | Historique jusqu'au 30.6.2025 : province de Đắk Nông. Depuis le 1.7.2025, code de Lâm Đồng. |
| 61 | prefix | numbers | Bình Dương | Vietnam | non | Historique jusqu'au 30.6.2025 : province de Bình Dương. Depuis le 1.7.2025, code de Hồ Chí Minh. |
| 62 | prefix | numbers | Long An | Vietnam | non | Historique jusqu'au 30.6.2025 : province de Long An. Depuis le 1.7.2025, code de Tây Ninh. |
| 63 | prefix | numbers | Tiền Giang | Vietnam | non | Historique jusqu'au 30.6.2025 : province de Tiền Giang. Depuis le 1.7.2025, code de Đồng Tháp. |
| 68 | prefix | numbers | Kiên Giang | Vietnam | non | Historique jusqu'au 30.6.2025 : province de Kiên Giang. Depuis le 1.7.2025, code de An Giang. |
| 71 | prefix | numbers | Bến Tre | Vietnam | non | Historique jusqu'au 30.6.2025 : province de Bến Tre. Depuis le 1.7.2025, code de Vĩnh Long. |
| 72 | prefix | numbers | Bà Rịa-Vũng Tàu | Vietnam | non | Historique jusqu'au 30.6.2025 : province de Bà Rịa-Vũng Tàu. Depuis le 1.7.2025, code de Hồ Chí Minh. |
| 73 | prefix | numbers | Quảng Bình | Vietnam | non | Historique jusqu'au 30.6.2025 : province de Quảng Bình. Depuis le 1.7.2025, code de Quảng Trị. |
| 75 | prefix | numbers | Thừa Thiên Huế | Vietnam | non | Historique jusqu'au 30.6.2025 : province de Thừa Thiên Huế. Depuis le 1.7.2025, code de la ville de Huế. |
| 77 | prefix | numbers | Bình Định | Vietnam | non | Historique jusqu'au 30.6.2025 : province de Bình Định. Depuis le 1.7.2025, code de Gia Lai. |
| 78 | prefix | numbers | Phú Yên | Vietnam | non | Historique jusqu'au 30.6.2025 : province de Phú Yên. Depuis le 1.7.2025, code de Đắk Lắk. |
| 82 | prefix | numbers | Kon Tum | Vietnam | non | Historique jusqu'au 30.6.2025 : province de Kon Tum. Depuis le 1.7.2025, code de Quảng Ngãi. |
| 83 | prefix | numbers | Sóc Trăng | Vietnam | non | Historique jusqu'au 30.6.2025 : province de Sóc Trăng. Depuis le 1.7.2025, code de Cần Thơ. |
| 84 | prefix | numbers | Trà Vinh | Vietnam | non | Historique jusqu'au 30.6.2025 : province de Trà Vinh. Depuis le 1.7.2025, code de Vĩnh Long. |
| 85 | prefix | numbers | Ninh Thuận | Vietnam | non | Historique jusqu'au 30.6.2025 : province de Ninh Thuận. Depuis le 1.7.2025, code de Khánh Hòa. |
| 86 | prefix | numbers | Bình Thuận | Vietnam | non | Historique jusqu'au 30.6.2025 : province de Bình Thuận. Depuis le 1.7.2025, code de Lâm Đồng. |
| 88 | prefix | numbers | Vĩnh Phúc | Vietnam | non | Historique jusqu'au 30.6.2025 : province de Vĩnh Phúc. Depuis le 1.7.2025, code de Phú Thọ. |
| 90 | prefix | numbers | Hà Nam | Vietnam | non | Historique jusqu'au 30.6.2025 : province de Hà Nam. Depuis le 1.7.2025, code de Ninh Bình. |
| 92 | prefix | numbers | Quảng Nam | Vietnam | non | Historique jusqu'au 30.6.2025 : province de Quảng Nam. Depuis le 1.7.2025, code de Đà Nẵng. |
| 93 | prefix | numbers | Bình Phước | Vietnam | non | Historique jusqu'au 30.6.2025 : province de Bình Phước. Depuis le 1.7.2025, code de Đồng Nai. |
| 94 | prefix | numbers | Bạc Liêu | Vietnam | non | Historique jusqu'au 30.6.2025 : province de Bạc Liêu. Depuis le 1.7.2025, code de Cà Mau. |
| 95 | prefix | numbers | Hậu Giang | Vietnam | non | Historique jusqu'au 30.6.2025 : province de Hậu Giang. Depuis le 1.7.2025, code de Cần Thơ. |
| 97 | prefix | numbers | Bắc Kạn | Vietnam | non | Historique jusqu'au 30.6.2025 : province de Bắc Kạn. Depuis le 1.7.2025, code de Thái Nguyên. |
| 98 | prefix | numbers | Bắc Giang | Vietnam | non | Historique jusqu'au 30.6.2025 : province de Bắc Giang. Depuis le 1.7.2025, code de Bắc Ninh. |
