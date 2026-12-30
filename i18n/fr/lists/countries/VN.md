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

- -https://xaydungchinhsach.chinhphu.vn/huong-dan-dang-ky-xe-danh-sach-ky-hieu-bien-so-xe-cac-dia-phuong-sau-sap-xep-hop-nhat-119250709101200051.htm
- -https://en.wikipedia.org/wiki/Vehicle_registration_plates_of_Vietnam
- -https://vi.wikipedia.org/wiki/Danh_s%C3%A1ch_bi%E1%BB%83n_ki%E1%BB%83m_so%C3%A1t_xe_c%C6%A1_gi%E1%BB%9Bi_Vi%E1%BB%87t_Nam
- -https://luatvietnam.vn/hanh-chinh/bang-tra-cuu-bien-so-xe-cac-tinh-570-19547-article.html
- -https://thuvienphapluat.vn/chinh-sach-phap-luat-moi/vn/ho-tro-phap-luat/chinh-sach-moi/76317/thong-tu-79-bang-ky-hieu-bien-so-xe-o-to-xe-may-cua-63-tinh-thanh-tu-01-01-2025
- -https://thuvienphapluat.vn/chinh-sach-phap-luat-moi/vn/ho-tro-phap-luat/chinh-sach-moi/91511/bang-tra-cuu-bien-so-xe-34-tinh-thanh-bien-so-xe-quan-doi-va-bien-so-xe-co-quan-nha-nuoc
- -https://thuvienphapluat.vn/phap-luat-doanh-nghiep/bai-viet/bang-tra-cuu-bien-so-xe-cua-63-tinh-thanh-nam-2025-11240.html
- -https://nhanso.net/bien-so-xe-cac-tinh/
- -https://globallicenseplates.com/en/countries/vietnam/region-codes/
- https://cand.com.vn/Xa-hoi/Nguoi-Ha-Tay-(cu)-cho-bien-kiem-soat-moi-i64904/
- -https://vmstyle.vn/giai-dap-cuoc-song/bien-13-o-dau/
- -https://dulieuphapluat.vn/cong-cu/bien-so-xe/so-48.html
- -https://thuvienphapluat.vn/phap-luat/ho-tro-phap-luat/bien-so-xe-tp-hue-sau-sap-nhap-nam-2025-ra-sao-chinh-thuc-bien-so-xe-tp-hue-tu-ngay-0172025-ky-tu-g-228222.html
- -https://www.csgt.vn/tintuc/dang-ky-xe-nhu-the-nao-sau-ngay-172025.html

## Codes

| Code | Position | Type | Région | Région parente | Actif | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| 11 | prefix | numbers | Cao Bằng | Vietnam | oui | Code de la province au début Republic. |
| 12 | prefix | numbers | Lạng Sơn | Vietnam | oui | Code de la province au début Republic. |
| 14 | prefix | numbers | Quảng Ninh | Vietnam | oui | Code de la province au début Republic. |
| 15 | prefix | numbers | Hải Phòng | Vietnam | oui | Code de province au début de l'identificateur. Depuis la fusion en 2025 aux côtés de 16 et 34. |
| 16 | prefix | numbers | Hải Phòng | Vietnam | oui | Code de province au début de l'identificateur. Depuis la fusion en 2025 près de 15 et 34. |
| 17 | prefix | numbers | Hưng Yên | Vietnam | oui | Depuis le 1er juillet 2025, code de H. Yên (précédemment Thái Bình). |
| 18 | prefix | numbers | Ninh Bình | Vietnam | oui | Depuis le 1er juillet 2025, code pour Ninh Bình (précédemment Nam ш Νnh). |
| 19 | prefix | numbers | Phú Thọ | Vietnam | oui | Le code de la province au début de l'identificateur. 19 premiers sont attribués, puis 28 et 88. |
| 20 | prefix | numbers | Thái Nguyên | Vietnam | oui | Le code de la province au début de l'identificateur. 20 d'abord est donné, puis 97. |
| 21 | prefix | numbers | Lào Cai | Vietnam | oui | Depuis le 1er juillet 2025, code de Lào Cai (anciennement Yên Bái) sera décerné après 24. |
| 22 | prefix | numbers | Tuyên Quang | Vietnam | oui | Le code de la province au organizations de l'identificateur. 22 Tout d'abord est donné, puis 23. |
| 23 | prefix | numbers | Tuyên Quang | Vietnam | oui | Depuis le 1er juillet 2025, code de Tuyên Quang (précédemment Hà Giang). |
| 24 | prefix | numbers | Lào Cai | Vietnam | oui | Le code de la province au organizations de l'identificateur. 24 Tout d'abord est donné, puis 21. |
| 25 | prefix | numbers | Lai Châu | Vietnam | oui | Code de la province au début Republic. |
| 26 | prefix | numbers | Sơn La | Vietnam | oui | Code de la province au début Republic. |
| 27 | prefix | numbers | Điện Biên | Vietnam | oui | Code de la province au début Republic. |
| 28 | prefix | numbers | Phú Thọ | Vietnam | oui | Depuis le 1er juillet 2025, le code de Phú Thy (anciennement Hòa Bình) sera attribué après 19. |
| 29 | prefix | numbers | Hà Nội | Vietnam | oui | Code de la province au début Republic. |
| 30 | prefix | numbers | Hà Nội | Vietnam | oui | Code de la province au début Republic. |
| 31 | prefix | numbers | Hà Nội | Vietnam | oui | Code de la province au début Republic. |
| 32 | prefix | numbers | Hà Nội | Vietnam | oui | Code de la province au début Republic. |
| 33 | prefix | numbers | Hà Nội | Vietnam | oui | Depuis l'incorporation du Code de Hà Tây 2008 de Hà N. |
| 34 | prefix | numbers | Hải Phòng | Vietnam | oui | Depuis le 1er juillet 2025 code de H. Phòng (précédemment H. D. D.) |
| 35 | prefix | numbers | Ninh Bình | Vietnam | oui | Le code de la province au début de l'identificateur. 35 premiers sont décernés, puis 18 et 90. |
| 36 | prefix | numbers | Thanh Hóa | Vietnam | oui | Code de la province au début Republic. |
| 37 | prefix | numbers | Nghệ An | Vietnam | oui | Code de la province au début Republic. |
| 38 | prefix | numbers | Hà Tĩnh | Vietnam | oui | Code de la province au début Republic. |
| 39 | prefix | numbers | Đồng Nai | Vietnam | oui | Code de province au début de l'identifiant. En plus de 60 et depuis 2025 également 93. |
| 40 | prefix | numbers | Hà Nội | Vietnam | oui | Code supplémentaire de Hà N Republici. |
| 41 | prefix | numbers | Hồ Chí Minh | Vietnam | oui | Code de la province au début Republic. |
| 43 | prefix | numbers | Đà Nẵng | Vietnam | oui | Le code de la province au début de l'identificateur. 43 est donné en premier, puis 92. |
| 47 | prefix | numbers | Đắk Lắk | Vietnam | oui | Le code de la province au début de l'identificateur. 47 premiers sont donnés, puis 78. |
| 48 | prefix | numbers | Lâm Đồng | Vietnam | oui | Depuis le 1er juillet 2025, code de Lâm ------------------------------------------------------------------------------------------------------------------------------------------ Connection--------------------------------------------store---------------------------------------------------------- |
| 49 | prefix | numbers | Lâm Đồng | Vietnam | oui | Le code de la province au début de l'identificateur. 49 premiers est donné, puis 48 et 86. |
| 50 | prefix | numbers | Hồ Chí Minh | Vietnam | oui | Code de la province au début Republic. |
| 51 | prefix | numbers | Hồ Chí Minh | Vietnam | oui | Code de la province au début Republic. |
| 52 | prefix | numbers | Hồ Chí Minh | Vietnam | oui | Code de la province au début Republic. |
| 53 | prefix | numbers | Hồ Chí Minh | Vietnam | oui | Code de la province au début Republic. |
| 54 | prefix | numbers | Hồ Chí Minh | Vietnam | oui | Code de la province au début Republic. |
| 55 | prefix | numbers | Hồ Chí Minh | Vietnam | oui | Code de la province au début Republic. |
| 56 | prefix | numbers | Hồ Chí Minh | Vietnam | oui | Code de la province au début Republic. |
| 57 | prefix | numbers | Hồ Chí Minh | Vietnam | oui | Code de la province au début Republic. |
| 58 | prefix | numbers | Hồ Chí Minh | Vietnam | oui | Code de la province au début Republic. |
| 59 | prefix | numbers | Hồ Chí Minh | Vietnam | oui | Code de la province au début Republic. |
| 60 | prefix | numbers | Đồng Nai | Vietnam | oui | Code de la province au début Republic. |
| 61 | prefix | numbers | Hồ Chí Minh | Vietnam | oui | Depuis le 1er juillet 2025, code de H. Chí Minpêche (anciennement Bình D. D.) |
| 62 | prefix | numbers | Tây Ninh | Vietnam | oui | Depuis le 1er juillet 2025, code de Tây Ninh (anciennement Long An). |
| 63 | prefix | numbers | Đồng Tháp | Vietnam | oui | Depuis le 1er juillet 2025, code de .... unsafe (précédemment Ti.... .. Giang). |
| 64 | prefix | numbers | Vĩnh Long | Vietnam | oui | Le code de la province au début de l'identificateur. 64 premiers sont donnés, puis 71 et 84. |
| 65 | prefix | numbers | Cần Thơ | Vietnam | oui | Le code de la province au début de l'identificateur. 65 est donné en premier, puis 83 et 95. |
| 66 | prefix | numbers | Đồng Tháp | Vietnam | oui | Le code de la province au début de l'identificateur. 66 premiers sont donnés, puis 63. |
| 67 | prefix | numbers | An Giang | Vietnam | oui | Un Giang a d'abord obtenu 68, puis 67. |
| 68 | prefix | numbers | An Giang | Vietnam | oui | Depuis le 1er juillet 2025 code d'An Giang (anciennement Kiên Giang). |
| 69 | prefix | numbers | Cà Mau | Vietnam | oui | Le code de la province au début de l'identificateur. 69 premiers est donné, puis 94. |
| 70 | prefix | numbers | Tây Ninh | Vietnam | oui | Le code de la province au début de l'identificateur. 70 premiers est attribué, puis 62. |
| 71 | prefix | numbers | Vĩnh Long | Vietnam | oui | Depuis le 1er juillet 2025, code de V.Nh Long (anciennement B.N. Tre). |
| 72 | prefix | numbers | Hồ Chí Minh | Vietnam | oui | Depuis le 1er juillet 2025, code de H. Chí Min unsafe (auparavant Bà R.R.-V.) |
| 73 | prefix | numbers | Quảng Trị | Vietnam | oui | Depuis le 1er juillet 2025, code de Qu=ng Tr=pêche (précédemment Qu=ng Bình). |
| 74 | prefix | numbers | Quảng Trị | Vietnam | oui | Le code de la province au début de l'identificateur. 74 premiers sont donnés, puis 73. |
| 75 | prefix | numbers | Huế | Vietnam | oui | Code de la ville de Hu. L'annonce du gouvernement du 9 juillet unsafe L'annonce du gouvernement mentionne toujours Th.A. Thiên Hu.; la reproduction ultérieure de Th.A.T. 20/2025/TT-BCA noms TP Hu. |
| 76 | prefix | numbers | Quảng Ngãi | Vietnam | oui | Le code de la province au début de l'identificateur. 76 premiers sont donnés, puis 82. |
| 77 | prefix | numbers | Gia Lai | Vietnam | oui | Depuis le 1er juillet 2025, code de Gia Lai ( unsafe (anciennement Bình ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 78 | prefix | numbers | Đắk Lắk | Vietnam | oui | Depuis le 1er juillet 2025, code de l'ancien Phúpêcher (Phú Yên) décerné après 47. |
| 79 | prefix | numbers | Khánh Hòa | Vietnam | oui | Le code de la province au début de l'identificateur. 79 est donné en premier, puis 85. |
| 81 | prefix | numbers | Gia Lai | Vietnam | oui | Le code de la province au début de l'identificateur. 81 d'abord est donné, puis 77. |
| 82 | prefix | numbers | Quảng Ngãi | Vietnam | oui | Depuis le 1er juillet 2025, code de Qu=ng Ng localities (anciennement Kon Tum). |
| 83 | prefix | numbers | Cần Thơ | Vietnam | oui | Depuis le 1er juillet 2025, code de C.M. Thpêche (précédemment Sóc Trăng). |
| 84 | prefix | numbers | Vĩnh Long | Vietnam | oui | Depuis le 1er juillet 2025, code de V.Nh Longpêche (précédemment Trà Vinh). |
| 85 | prefix | numbers | Khánh Hòa | Vietnam | oui | Depuis le 1er juillet 2025, code de Khánh Hò unsafe (précédemment Ninh Thu. |
| 86 | prefix | numbers | Lâm Đồng | Vietnam | oui | Depuis le 1er juillet 2025, code de Lâm ш unsafe (anciennement Bình Thou.) décerné après 49 ans. |
| 88 | prefix | numbers | Phú Thọ | Vietnam | oui | Depuis le 1er juillet 2025, le code de Phú Th.pêche (précédemment V. Nh Phúc) sera attribué après 19. |
| 89 | prefix | numbers | Hưng Yên | Vietnam | oui | Le code de la province au début de l'identificateur. 89 d'abord est donné, puis 17. |
| 90 | prefix | numbers | Ninh Bình | Vietnam | oui | Depuis le 1er juillet 2025, code de Ninh Bìpêche (précédemment Hà Nam). |
| 92 | prefix | numbers | Đà Nẵng | Vietnam | oui | Depuis le 1er juillet 2025, code de Da Nang (précédemment Quang Nam). |
| 93 | prefix | numbers | Đồng Nai | Vietnam | oui | Depuis le 1er juillet 2025, code du code de la marque localitiesng Nai (anciennement Bình Ph. |
| 94 | prefix | numbers | Cà Mau | Vietnam | oui | Depuis le 1er juillet 2025, code de Cà Mau (pêcheur de la B.C. Liêu) décerné après 69. |
| 95 | prefix | numbers | Cần Thơ | Vietnam | oui | Depuis le 1er juillet 2025, code de C.J. Th. (précédemment H.J. Giang) décerné après 65. |
| 97 | prefix | numbers | Thái Nguyên | Vietnam | oui | Depuis Loading Depuis le 1er juilletssés 2025, code de Thái Nguyên (anciennement B.C.K.). |
| 98 | prefix | numbers | Bắc Ninh | Vietnam | oui | Depuis Loading Depuis le 1er juillet 2025, code de B.C. Ninh (anciennement B.C. Giang). |
| 99 | prefix | numbers | Bắc Ninh | Vietnam | oui | Le code de la province au début de l'identificateur. 99 est donné en premier, puis 98. |
| 13 | prefix | numbers | Hà Bắc | Vietnam | non | Historique Loading Historiquement jusqu'enssés jusqu'en 1997 : Province de Hà B.C. Après la division en B.C. Ninh et B.C. Giang ne sont plus réaffectés. |
| 17 | prefix | numbers | Thái Bình | Vietnam | non | Historique Loading Historiquement jusqu'aussés juin 30, 2025: Province de Thái Bình. Depuis le 1er juillet 2025 code de H. |
| 18 | prefix | numbers | Nam Định | Vietnam | non | Historique Loading Historiquement jusqu'au 30 juin 2025 : Province de Nam Dinh. Depuis le 1er juillet 2025 code de Ninh Bình. |
| 21 | prefix | numbers | Yên Bái | Vietnam | non | Historique jusqu'au 30 juin 2025 : Province de Yên Bái. Depuis le 1er juillet 2025 code de Lào Cai. |
| 23 | prefix | numbers | Hà Giang | Vietnam | non | Historique jusqu'au 30 juin 2025 : Province de Hà Giang. Depuis le 1er juillet 2025 code de Tuyên Quang. |
| 28 | prefix | numbers | Hòa Bình | Vietnam | non | Historique Loading Historiquement jusqu'au 30 juin 2025: Province de Hòa Bình. Depuis le 1er juillet 2025 code de Phú Th. |
| 33 | prefix | numbers | Hà Tây | Vietnam | non | Historiquement jusqu'en 2008: Province de Hà Tây. Depuis le code de constitution de Hà N. |
| 34 | prefix | numbers | Hải Dương | Vietnam | non | Historique Loading Historique jusqu'au 30 juin 2025: Province de H.D.D.. Depuis le 1er juillet 2025 code de H. Phòng. |
| 48 | prefix | numbers | Đắk Nông | Vietnam | non | Historique Loading Historiquement jusqu'aussés juin 30, 2025 : Province de -- Depuis le 1er juillet 2025 code de Lâm ---- |
| 61 | prefix | numbers | Bình Dương | Vietnam | non | Historique Loading Historiquement jusqu'aussés juin 30, 2025: Province de Bình D. Depuis juillet 1, 2025 code de H. Chí Minh. |
| 62 | prefix | numbers | Long An | Vietnam | non | Historique jusqu'au 30 juin 2025: Long An Province. Depuis le 1er juillet 2025 code de Tây Ninh. |
| 63 | prefix | numbers | Tiền Giang | Vietnam | non | Historique Loading Historique jusqu'au 30 juin 2025 : Province de Tien Giang. Depuis le 1er juillet 2025 code de -. |
| 68 | prefix | numbers | Kiên Giang | Vietnam | non | Historique jusqu'au 30 juin 2025 : province de Kiên Giang. Depuis le 1er juillet 2025 code de An Giang. |
| 71 | prefix | numbers | Bến Tre | Vietnam | non | Historique jusqu'au 30 juin 2025 : Province de B.T. Depuis le 1er juillet 2025 code par V.Nh Long. |
| 72 | prefix | numbers | Bà Rịa-Vũng Tàu | Vietnam | non | Historique Loading Historiquement jusqu'aussés juin, 2025 : |
| 73 | prefix | numbers | Quảng Bình | Vietnam | non | Historique jusqu'au 30 juin 2025 : Province Qu'ng Bình. Depuis le 1er juillet 2025 code de Qu'ng Tr. |
| 75 | prefix | numbers | Thừa Thiên Huế | Vietnam | non | Historique Loading Historiquement jusqu'au 30 juin 2025 : Province de Thiên Hu. Code de la ville de Hu. Depuis le 1er juillet 2025. |
| 77 | prefix | numbers | Bình Định | Vietnam | non | Historique Loading Historique jusqu'au 30 juin 2025 : Province de Bình - -. Depuis le 1er juillet 2025 code de Gia Lai. |
| 78 | prefix | numbers | Phú Yên | Vietnam | non | Historique jusqu'au 30 juin 2025: Province de Phú Yên. Depuis le 1er juillet 2025 code de -- |
| 82 | prefix | numbers | Kon Tum | Vietnam | non | Historiquement jusqu'au 30 juin 2025 : Province de Kon Tum. Depuis le 1er juillet 2025 code de Queng Ngãi. |
| 83 | prefix | numbers | Sóc Trăng | Vietnam | non | Historique jusqu'au 30 juin 2025: Province de Sóc Trăng. Depuis le 1er juillet 2025 code de C. |
| 84 | prefix | numbers | Trà Vinh | Vietnam | non | Historiquement jusqu'au 30 juin 2025 : Province de Trà Vinh. Depuis le 1er juillet 2025 code par V.Nh Long. |
| 85 | prefix | numbers | Ninh Thuận | Vietnam | non | Historique Loading Historiquement jusqu'au 30 juin 2025 : Province de Ninh Thu. Depuis le 1er juillet 2025 code de Khánh Hòa. |
| 86 | prefix | numbers | Bình Thuận | Vietnam | non | Historique Loading Historiquement jusqu'aussés juin 30, 2025 : Province de Bình Thu. Depuis le 1er juillet 2025 code de Lâm - - -ng. |
| 88 | prefix | numbers | Vĩnh Phúc | Vietnam | non | Historique jusqu'au 30 juin 2025 : Province de V. Phúc. Depuis le 1er juillet 2025 code de Phú Th. |
| 90 | prefix | numbers | Hà Nam | Vietnam | non | Historique jusqu'au 30 juin 2025: Province de Hà Nam. Depuis le 1er juillet 2025 code de Ninh Bình. |
| 92 | prefix | numbers | Quảng Nam | Vietnam | non | Historique jusqu'au 30 juin 2025: Province de Qu=ng Nam. Depuis le 1er juillet 2025 code de Da Nang. |
| 93 | prefix | numbers | Bình Phước | Vietnam | non | Historique Loading Historiquement jusqu'aussés juin 30, 2025: Bình Ph. |
| 94 | prefix | numbers | Bạc Liêu | Vietnam | non | Historique jusqu'au 30 juin 2025 : Province de B.C. Liêu. Depuis le 1er juillet 2025 code de Cà Mau. |
| 95 | prefix | numbers | Hậu Giang | Vietnam | non | Historique jusqu'au 30 juin 2025: Province de H. Giang. Depuis le 1er juillet 2025 code de C. Th. |
| 97 | prefix | numbers | Bắc Kạn | Vietnam | non | Historique jusqu'au 30 juin 2025 : Province de B.C. K. Depuis le 1er juillet 2025 code par Thái Nguyên. |
| 98 | prefix | numbers | Bắc Giang | Vietnam | non | Historique jusqu'au 30 juin 2025: province de B.C. Giang. Depuis le 1er juillet 2025 code de B.C. Ninh. |
