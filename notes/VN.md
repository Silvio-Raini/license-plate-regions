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
