# Vietnam (VN)

## Current system
Registration is handled by the Ministry of Public Security. The first two digits of the identifier are the province or city code (`position: prefix`, `code_type: numbers`). Since 1 July 2025 there have been 34 provinces and centrally administered cities; the codes of the merged units remain valid and continue to be assigned (Thông tư 51/2025/TT-BCA). The code of the unit that kept its name is assigned first, followed by the remaining codes from lowest to highest. Exception: An Giang assigns 68 first.

## Dataset
- 80 active geographic codes (11–99 excluding 13, 42, 44, 45, 46, 80, 87, 91, 96).
- 30 historical assignments of the same codes to the provinces that existed before 1 July 2025 (`is_active: false`).
- 13: historically Hà Bắc until 1997; no longer issued for new registrations after that.
- 33: historically Hà Tây until its incorporation into Hà Nội in 2008; the code remains active for Hà Nội.
- 75: The government announcement of 9 July 2025 still gives Thừa Thiên Huế. The later reproduction of Thông tư 51/2025/TT-BCA gives TP Huế. The dataset lists Huế for the active code; the historical record remains Thừa Thiên Huế.

## Not recorded
- 80: central authorities, non-geographic.
- Military plates (letter pairs such as AA, KA), diplomatic plates and plates for foreigners (NG, QT, NN, CV), as well as the special series LD, DA, HC and KT.
- Reserved codes that have never been assigned: 42, 44, 45, 46, 87, 91, 96.

## Gaps
- French colonial period: regional codes of one or two letters; no complete list was found.
- 1978–1984: plates with digits and three letters from the city name; no complete list of the letter codes was found.
- The possibility that 48 already denoted Bình Thuận before Đắk Nông was established (2004), and that 27 belonged to Lai Châu before Điện Biên was established, is only hinted at in an older collector's list and has not been adopted.
- The claim that code 40, allocated to Hà Nội since 2014, was previously a code for Hà Tây contradicts the official assignment of 33 to Hà Tây and was not adopted.
