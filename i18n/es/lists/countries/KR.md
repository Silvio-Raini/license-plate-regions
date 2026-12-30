# Corea del Sur (KR)

- Continente: Asia
- Registros: 289 (17 activos, 272 inactivos)
- Datos: [`KR.json`](../../data/countries/KR.json)
- Notas: [`KR.md`](../../notes/KR.md)
- Fuentes: [`KR.md`](../../sources/KR.md)

## Información adicional

# Corea del Sur (KR)

**Actual:** Los vehículos privados no tienen información regional desde 2004. Sólo las placas amarillas de los vehículos comerciales (excluidos los coches de alquiler) siguen llevando uno de los 17 códigos provinciales y de ciudad (`is_active: true`). Las señales privadas más antiguas con la región todavía están en camino.

**Motocicletas:** Señales de provincia y distrito (por ejemplo, 서울 강남; unidad 시/군/구 omitida). Desde el 20 de marzo de 2026, señales a nivel nacional sin región; el formato antiguo sólo existe en casos excepcionales. Por eso todo `is_active: false`. 세종 no tiene sufijo de distrito y solo está disponible como abreviatura de provincia en JSON. La lista de 229 distritos se compara con Namuwiki y la Wikipedia coreana.

**Casos especiales:**
- Gwangju y Jeolla del Sur formaron Jeonnam-Gwangju desde el 1 de julio de 2026. El anuncio de la matrícula continúa 광주 y 전남; no se ha especificado una nueva abreviatura.
- Para camiones comerciales se está considerando una placa a nivel nacional sin región pero aún no está decidida.
- Los equipos de construcción utilizaron las mismas siglas provinciales hasta el 25 de noviembre de 2022.

**Lagunas:**
- Nombres de distritos históricos: los cambios de nombre de 1984 a 1994 (excepto mediante encuestas de ciudades de 1986 a 1989) no están registrados en su totalidad, p. P.ej. 춘성, 원성, 천원, 의창.
- Para las placas de motocicletas históricas, la ortografía se deriva de la regla actual. Algunos carteles antiguos también tenían 시/군/구.
- No se evalúan señales anteriores a 1973.
- Quedan fuera los militares (incluidas las fuerzas armadas estadounidenses) y los diplomáticos.

## Fuentes

# Fuentes KR

- https://www.law.go.kr/LSW/admRulInfoR.do?admRulSeq=2100000268520
- https://www.law.go.kr/LSW/flDownload.do?flSeq=150966159
- https://www.law.go.kr/LSW/lsLinkProc.do?joNo=000600&lsNm=%EC%9E%90%EB%8F%99%EC%B0%A8%EA%B4%80%EB%A6%AC%EB%B2%95+%EC%8B%9C%ED%96%89%EA%B7%9C%EC%B9%99&mode=11
- https://www.gwangjin.go.kr/portal/bbs/B0000001/view.do?menuNo=200190&nttId=6570129
- https://ko.wikipedia.org/wiki/대한민국의_차량_번호판
- https://namu.wiki/w/차량%20번호판/대한민국
- https://ko.wikipedia.org/wiki/대한민국의_기초자치단체_목록
- https://ko.wikipedia.org/wiki/대한민국의_행정_구역
- https://ko.wikipedia.org/wiki/도농복합시
- https://ko.wikipedia.org/wiki/1995년_대한민국_행정구역_개편
- https://namu.wiki/w/1995%EB%85%84%20%EB%8C%80%ED%95%9C%EB%AF%BC%EA%B5%AD%EC%9D%98%20%ED%96%89%EC%A0%95%EA%B5%AC%EC%97%AD%20%EA%B0%9C%ED%8E%B8
- https://vehiclesdb.com/beonhopan
- http://www.cvinfo.com/news/articleView.html?idxno=27204

## Códigos

| Código | Posición | Tipo | Región | Región superior | Activo | Notas |
| --- | --- | --- | --- | --- | --- | --- |
| 서울 | prefix | letters | Seoul | Südkorea | sí | Señales amarillas de vehículos comerciales; también en vehículos particulares antiguos hasta 2003. |
| 부산 | prefix | letters | Busan | Südkorea | sí | Señales amarillas de vehículos comerciales; también en vehículos particulares antiguos hasta 2003. |
| 대구 | prefix | letters | Daegu | Südkorea | sí | Señales amarillas de vehículos comerciales; también en vehículos particulares antiguos hasta 2003. |
| 인천 | prefix | letters | Incheon | Südkorea | sí | Señales amarillas de vehículos comerciales; también en vehículos particulares antiguos hasta 2003. |
| 광주 | prefix | letters | Gwangju | Südkorea | sí | Señales amarillas de vehículos comerciales; también en vehículos privados antiguos hasta 2003. Parte de Jeonnam-Gwangju desde el 1 de julio de 2026; el anuncio de la matrícula continúa 광주. |
| 대전 | prefix | letters | Daejeon | Südkorea | sí | Señales amarillas de vehículos comerciales; también en vehículos particulares antiguos hasta 2003. |
| 울산 | prefix | letters | Ulsan | Südkorea | sí | Señales amarillas de vehículos comerciales; también en vehículos particulares antiguos hasta 2003. |
| 세종 | prefix | letters | Sejong | Südkorea | sí | Señales amarillas de vehículos comerciales; también en vehículos particulares antiguos hasta 2003. Desde el 1 de julio de 2012. También en señales de motocicletas sin nombres de distritos. |
| 경기 | prefix | letters | Gyeonggi-do | Südkorea | sí | Señales amarillas de vehículos comerciales; también en vehículos particulares antiguos hasta 2003. |
| 강원 | prefix | letters | Gangwon | Südkorea | sí | Señales amarillas de vehículos comerciales; también en vehículos privados antiguos hasta 2003. Provincia autónoma oficialmente especial de Gangwon desde 2023. |
| 충북 | prefix | letters | Chungcheongbuk-do | Südkorea | sí | Señales amarillas de vehículos comerciales; también en vehículos particulares antiguos hasta 2003. |
| 충남 | prefix | letters | Chungcheongnam-do | Südkorea | sí | Señales amarillas de vehículos comerciales; también en vehículos particulares antiguos hasta 2003. |
| 전북 | prefix | letters | Jeonbuk | Südkorea | sí | Señales amarillas de vehículos comerciales; también en vehículos privados antiguos hasta 2003. Oficialmente desde 2024 Provincia Autónoma Especial de Jeonbuk. |
| 전남 | prefix | letters | Jeollanam-do | Südkorea | sí | Señales amarillas de vehículos comerciales; también en vehículos privados antiguos hasta 2003. Parte de Jeonnam-Gwangju desde el 1 de julio de 2026; el anuncio de la matrícula continúa 전남. |
| 경북 | prefix | letters | Gyeongsangbuk-do | Südkorea | sí | Señales amarillas de vehículos comerciales; también en vehículos particulares antiguos hasta 2003. |
| 경남 | prefix | letters | Gyeongsangnam-do | Südkorea | sí | Señales amarillas de vehículos comerciales; también en vehículos particulares antiguos hasta 2003. |
| 제주 | prefix | letters | Jeju | Südkorea | sí | Señales amarillas de vehículos comerciales; también en vehículos particulares antiguos hasta 2003. |
| 서울 강남 | prefix | letters | Gangnam-gu | Seoul | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 서울 강동 | prefix | letters | Gangdong-gu | Seoul | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 서울 강북 | prefix | letters | Gangbuk-gu | Seoul | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 서울 강서 | prefix | letters | Gangseo-gu | Seoul | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 서울 관악 | prefix | letters | Gwanak-gu | Seoul | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 서울 광진 | prefix | letters | Gwangjin-gu | Seoul | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 서울 구로 | prefix | letters | Guro-gu | Seoul | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 서울 금천 | prefix | letters | Geumcheon-gu | Seoul | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 서울 노원 | prefix | letters | Nowon-gu | Seoul | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 서울 도봉 | prefix | letters | Dobong-gu | Seoul | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 서울 동대문 | prefix | letters | Dongdaemun-gu | Seoul | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 서울 동작 | prefix | letters | Dongjak-gu | Seoul | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 서울 마포 | prefix | letters | Mapo-gu | Seoul | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 서울 서대문 | prefix | letters | Seodaemun-gu | Seoul | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 서울 서초 | prefix | letters | Seocho-gu | Seoul | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 서울 성동 | prefix | letters | Seongdong-gu | Seoul | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 서울 성북 | prefix | letters | Seongbuk-gu | Seoul | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 서울 송파 | prefix | letters | Songpa-gu | Seoul | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 서울 양천 | prefix | letters | Yangcheon-gu | Seoul | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 서울 영등포 | prefix | letters | Yeongdeungpo-gu | Seoul | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 서울 용산 | prefix | letters | Yongsan-gu | Seoul | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 서울 은평 | prefix | letters | Eunpyeong-gu | Seoul | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 서울 종로 | prefix | letters | Jongno-gu | Seoul | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 서울 중 | prefix | letters | Jung-gu | Seoul | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 서울 중랑 | prefix | letters | Jungnang-gu | Seoul | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 부산 강서 | prefix | letters | Gangseo-gu | Busan | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 부산 금정 | prefix | letters | Geumjeong-gu | Busan | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 부산 기장 | prefix | letters | Gijang-gun | Busan | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 부산 남 | prefix | letters | Nam-gu | Busan | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 부산 동 | prefix | letters | Dong-gu | Busan | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 부산 동래 | prefix | letters | Dongnae-gu | Busan | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 부산 부산진 | prefix | letters | Busanjin-gu | Busan | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 부산 북 | prefix | letters | Buk-gu | Busan | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 부산 사상 | prefix | letters | Sasang-gu | Busan | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 부산 사하 | prefix | letters | Saha-gu | Busan | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 부산 서 | prefix | letters | Seo-gu | Busan | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 부산 수영 | prefix | letters | Suyeong-gu | Busan | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 부산 연제 | prefix | letters | Yeonje-gu | Busan | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 부산 영도 | prefix | letters | Yeongdo-gu | Busan | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 부산 중 | prefix | letters | Jung-gu | Busan | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 부산 해운대 | prefix | letters | Haeundae-gu | Busan | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 대구 군위 | prefix | letters | Gunwi-gun | Daegu | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. En Daegu desde el 1 de julio de 2023. |
| 대구 남 | prefix | letters | Nam-gu | Daegu | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 대구 달서 | prefix | letters | Dalseo-gu | Daegu | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 대구 달성 | prefix | letters | Dalseong-gun | Daegu | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 대구 동 | prefix | letters | Dong-gu | Daegu | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 대구 북 | prefix | letters | Buk-gu | Daegu | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 대구 서 | prefix | letters | Seo-gu | Daegu | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 대구 수성 | prefix | letters | Suseong-gu | Daegu | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 대구 중 | prefix | letters | Jung-gu | Daegu | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 인천 강화 | prefix | letters | Ganghwa-gun | Incheon | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 인천 검단 | prefix | letters | Geomdan-gu | Incheon | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 인천 계양 | prefix | letters | Gyeyang-gu | Incheon | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 인천 남동 | prefix | letters | Namdong-gu | Incheon | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 인천 미추홀 | prefix | letters | Michuhol-gu | Incheon | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 인천 부평 | prefix | letters | Bupyeong-gu | Incheon | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 인천 서해 | prefix | letters | Seohae-gu | Incheon | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 인천 옹진 | prefix | letters | Ongjin-gun | Incheon | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 인천 연수 | prefix | letters | Yeonsu-gu | Incheon | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 인천 영종 | prefix | letters | Yeongjong-gu | Incheon | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 인천 제물포 | prefix | letters | Jemulpo-gu | Incheon | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 광주 광산 | prefix | letters | Gwangsan-gu | Jeonnam-Gwangju | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 광주 남 | prefix | letters | Nam-gu | Jeonnam-Gwangju | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 광주 동 | prefix | letters | Dong-gu | Jeonnam-Gwangju | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 광주 북 | prefix | letters | Buk-gu | Jeonnam-Gwangju | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 광주 서 | prefix | letters | Seo-gu | Jeonnam-Gwangju | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 대전 대덕 | prefix | letters | Daedeok-gu | Daejeon | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 대전 동 | prefix | letters | Dong-gu | Daejeon | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 대전 서 | prefix | letters | Seo-gu | Daejeon | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 대전 유성 | prefix | letters | Yuseong-gu | Daejeon | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 대전 중 | prefix | letters | Jung-gu | Daejeon | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 울산 남 | prefix | letters | Nam-gu | Ulsan | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 울산 동 | prefix | letters | Dong-gu | Ulsan | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 울산 북 | prefix | letters | Buk-gu | Ulsan | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 울산 울주 | prefix | letters | Ulju-gun | Ulsan | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 울산 중 | prefix | letters | Jung-gu | Ulsan | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경기 수원 | prefix | letters | Suwon-si | Gyeonggi-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경기 고양 | prefix | letters | Goyang-si | Gyeonggi-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경기 용인 | prefix | letters | Yongin-si | Gyeonggi-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경기 화성 | prefix | letters | Hwaseong-si | Gyeonggi-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경기 성남 | prefix | letters | Seongnam-si | Gyeonggi-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경기 의정부 | prefix | letters | Uijeongbu-si | Gyeonggi-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경기 안양 | prefix | letters | Anyang-si | Gyeonggi-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경기 부천 | prefix | letters | Bucheon-si | Gyeonggi-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경기 광명 | prefix | letters | Gwangmyeong-si | Gyeonggi-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경기 평택 | prefix | letters | Pyeongtaek-si | Gyeonggi-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경기 동두천 | prefix | letters | Dongducheon-si | Gyeonggi-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경기 안산 | prefix | letters | Ansan-si | Gyeonggi-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경기 과천 | prefix | letters | Gwacheon-si | Gyeonggi-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경기 구리 | prefix | letters | Guri-si | Gyeonggi-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경기 남양주 | prefix | letters | Namyangju-si | Gyeonggi-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경기 오산 | prefix | letters | Osan-si | Gyeonggi-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경기 시흥 | prefix | letters | Siheung-si | Gyeonggi-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경기 군포 | prefix | letters | Gunpo-si | Gyeonggi-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경기 의왕 | prefix | letters | Uiwang-si | Gyeonggi-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경기 하남 | prefix | letters | Hanam-si | Gyeonggi-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경기 파주 | prefix | letters | Paju-si | Gyeonggi-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경기 이천 | prefix | letters | Icheon-si | Gyeonggi-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경기 안성 | prefix | letters | Anseong-si | Gyeonggi-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경기 김포 | prefix | letters | Gimpo-si | Gyeonggi-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경기 광주 | prefix | letters | Gwangju-si | Gyeonggi-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경기 양주 | prefix | letters | Yangju-si | Gyeonggi-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경기 포천 | prefix | letters | Pocheon-si | Gyeonggi-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경기 여주 | prefix | letters | Yeoju-si | Gyeonggi-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경기 연천 | prefix | letters | Yeoncheon-gun | Gyeonggi-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경기 가평 | prefix | letters | Gapyeong-gun | Gyeonggi-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경기 양평 | prefix | letters | Yangpyeong-gun | Gyeonggi-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 충북 제천 | prefix | letters | Jecheon-si | Chungcheongbuk-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 충북 청주 | prefix | letters | Cheongju-si | Chungcheongbuk-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 충북 충주 | prefix | letters | Chungju-si | Chungcheongbuk-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 충북 괴산 | prefix | letters | Goesan-gun | Chungcheongbuk-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 충북 단양 | prefix | letters | Danyang-gun | Chungcheongbuk-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 충북 보은 | prefix | letters | Boeun-gun | Chungcheongbuk-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 충북 영동 | prefix | letters | Yeongdong-gun | Chungcheongbuk-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 충북 옥천 | prefix | letters | Okcheon-gun | Chungcheongbuk-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 충북 음성 | prefix | letters | Eumseong-gun | Chungcheongbuk-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 충북 증평 | prefix | letters | Jeungpyeong-gun | Chungcheongbuk-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 충북 진천 | prefix | letters | Jincheon-gun | Chungcheongbuk-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 충남 계룡 | prefix | letters | Gyeryong-si | Chungcheongnam-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 충남 공주 | prefix | letters | Gongju-si | Chungcheongnam-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 충남 논산 | prefix | letters | Nonsan-si | Chungcheongnam-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 충남 당진 | prefix | letters | Dangjin-si | Chungcheongnam-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 충남 보령 | prefix | letters | Boryeong-si | Chungcheongnam-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 충남 서산 | prefix | letters | Seosan-si | Chungcheongnam-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 충남 아산 | prefix | letters | Asan-si | Chungcheongnam-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 충남 천안 | prefix | letters | Cheonan-si | Chungcheongnam-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 충남 금산 | prefix | letters | Geumsan-gun | Chungcheongnam-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 충남 부여 | prefix | letters | Buyeo-gun | Chungcheongnam-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 충남 서천 | prefix | letters | Seocheon-gun | Chungcheongnam-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 충남 예산 | prefix | letters | Yesan-gun | Chungcheongnam-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 충남 청양 | prefix | letters | Cheongyang-gun | Chungcheongnam-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 충남 태안 | prefix | letters | Taean-gun | Chungcheongnam-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 충남 홍성 | prefix | letters | Hongseong-gun | Chungcheongnam-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 전북 전주 | prefix | letters | Jeonju-si | Jeonbuk | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 전북 정읍 | prefix | letters | Jeongeup-si | Jeonbuk | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 전북 군산 | prefix | letters | Gunsan-si | Jeonbuk | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 전북 김제 | prefix | letters | Gimje-si | Jeonbuk | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 전북 남원 | prefix | letters | Namwon-si | Jeonbuk | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 전북 익산 | prefix | letters | Iksan-si | Jeonbuk | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 전북 고창 | prefix | letters | Gochang-gun | Jeonbuk | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 전북 무주 | prefix | letters | Muju-gun | Jeonbuk | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 전북 부안 | prefix | letters | Buan-gun | Jeonbuk | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 전북 순창 | prefix | letters | Sunchang-gun | Jeonbuk | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 전북 완주 | prefix | letters | Wanju-gun | Jeonbuk | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 전북 임실 | prefix | letters | Imsil-gun | Jeonbuk | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 전북 장수 | prefix | letters | Jangsu-gun | Jeonbuk | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 전북 진안 | prefix | letters | Jinan-gun | Jeonbuk | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 전남 목포 | prefix | letters | Mokpo-si | Jeonnam-Gwangju | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 전남 여수 | prefix | letters | Yeosu-si | Jeonnam-Gwangju | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 전남 순천 | prefix | letters | Suncheon-si | Jeonnam-Gwangju | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 전남 나주 | prefix | letters | Naju-si | Jeonnam-Gwangju | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 전남 광양 | prefix | letters | Gwangyang-si | Jeonnam-Gwangju | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 전남 담양 | prefix | letters | Damyang-gun | Jeonnam-Gwangju | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 전남 곡성 | prefix | letters | Gokseong-gun | Jeonnam-Gwangju | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 전남 구례 | prefix | letters | Gurye-gun | Jeonnam-Gwangju | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 전남 고흥 | prefix | letters | Goheung-gun | Jeonnam-Gwangju | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 전남 보성 | prefix | letters | Boseong-gun | Jeonnam-Gwangju | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 전남 화순 | prefix | letters | Hwasun-gun | Jeonnam-Gwangju | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 전남 장흥 | prefix | letters | Jangheung-gun | Jeonnam-Gwangju | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 전남 강진 | prefix | letters | Gangjin-gun | Jeonnam-Gwangju | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 전남 해남 | prefix | letters | Haenam-gun | Jeonnam-Gwangju | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 전남 영암 | prefix | letters | Yeongam-gun | Jeonnam-Gwangju | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 전남 무안 | prefix | letters | Muan-gun | Jeonnam-Gwangju | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 전남 함평 | prefix | letters | Hampyeong-gun | Jeonnam-Gwangju | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 전남 영광 | prefix | letters | Yeonggwang-gun | Jeonnam-Gwangju | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 전남 장성 | prefix | letters | Jangseong-gun | Jeonnam-Gwangju | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 전남 완도 | prefix | letters | Wando-gun | Jeonnam-Gwangju | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 전남 진도 | prefix | letters | Jindo-gun | Jeonnam-Gwangju | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 전남 신안 | prefix | letters | Sinan-gun | Jeonnam-Gwangju | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경북 포항 | prefix | letters | Pohang-si | Gyeongsangbuk-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경북 경주 | prefix | letters | Gyeongju-si | Gyeongsangbuk-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경북 김천 | prefix | letters | Gimcheon-si | Gyeongsangbuk-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경북 안동 | prefix | letters | Andong-si | Gyeongsangbuk-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경북 구미 | prefix | letters | Gumi-si | Gyeongsangbuk-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경북 영주 | prefix | letters | Yeongju-si | Gyeongsangbuk-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경북 영천 | prefix | letters | Yeongcheon-si | Gyeongsangbuk-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경북 상주 | prefix | letters | Sangju-si | Gyeongsangbuk-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경북 문경 | prefix | letters | Mungyeong-si | Gyeongsangbuk-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경북 경산 | prefix | letters | Gyeongsan-si | Gyeongsangbuk-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경북 의성 | prefix | letters | Uiseong-gun | Gyeongsangbuk-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경북 청송 | prefix | letters | Cheongsong-gun | Gyeongsangbuk-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경북 영양 | prefix | letters | Yeongyang-gun | Gyeongsangbuk-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경북 영덕 | prefix | letters | Yeongdeok-gun | Gyeongsangbuk-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경북 청도 | prefix | letters | Cheongdo-gun | Gyeongsangbuk-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경북 고령 | prefix | letters | Goryeong-gun | Gyeongsangbuk-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경북 성주 | prefix | letters | Seongju-gun | Gyeongsangbuk-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경북 칠곡 | prefix | letters | Chilgok-gun | Gyeongsangbuk-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경북 예천 | prefix | letters | Yecheon-gun | Gyeongsangbuk-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경북 봉화 | prefix | letters | Bonghwa-gun | Gyeongsangbuk-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경북 울진 | prefix | letters | Uljin-gun | Gyeongsangbuk-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경북 울릉 | prefix | letters | Ulleung-gun | Gyeongsangbuk-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경남 창원 | prefix | letters | Changwon-si | Gyeongsangnam-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경남 거제 | prefix | letters | Geoje-si | Gyeongsangnam-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경남 김해 | prefix | letters | Gimhae-si | Gyeongsangnam-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경남 밀양 | prefix | letters | Miryang-si | Gyeongsangnam-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경남 사천 | prefix | letters | Sacheon-si | Gyeongsangnam-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경남 양산 | prefix | letters | Yangsan-si | Gyeongsangnam-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경남 진주 | prefix | letters | Jinju-si | Gyeongsangnam-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경남 통영 | prefix | letters | Tongyeong-si | Gyeongsangnam-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경남 거창 | prefix | letters | Geochang-gun | Gyeongsangnam-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경남 고성 | prefix | letters | Goseong-gun | Gyeongsangnam-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경남 남해 | prefix | letters | Namhae-gun | Gyeongsangnam-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경남 산청 | prefix | letters | Sancheong-gun | Gyeongsangnam-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경남 의령 | prefix | letters | Uiryeong-gun | Gyeongsangnam-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경남 창녕 | prefix | letters | Changnyeong-gun | Gyeongsangnam-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경남 하동 | prefix | letters | Hadong-gun | Gyeongsangnam-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경남 함안 | prefix | letters | Haman-gun | Gyeongsangnam-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경남 함양 | prefix | letters | Hamyang-gun | Gyeongsangnam-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 경남 합천 | prefix | letters | Hapcheon-gun | Gyeongsangnam-do | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 강원 강릉 | prefix | letters | Gangneung-si | Gangwon | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 강원 동해 | prefix | letters | Donghae-si | Gangwon | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 강원 삼척 | prefix | letters | Samcheok-si | Gangwon | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 강원 속초 | prefix | letters | Sokcho-si | Gangwon | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 강원 원주 | prefix | letters | Wonju-si | Gangwon | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 강원 춘천 | prefix | letters | Chuncheon-si | Gangwon | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 강원 태백 | prefix | letters | Taebaek-si | Gangwon | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 강원 고성 | prefix | letters | Goseong-gun | Gangwon | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 강원 양구 | prefix | letters | Yanggu-gun | Gangwon | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 강원 양양 | prefix | letters | Yangyang-gun | Gangwon | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 강원 영월 | prefix | letters | Yeongwol-gun | Gangwon | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 강원 인제 | prefix | letters | Inje-gun | Gangwon | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 강원 정선 | prefix | letters | Jeongseon-gun | Gangwon | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 강원 철원 | prefix | letters | Cheorwon-gun | Gangwon | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 강원 평창 | prefix | letters | Pyeongchang-gun | Gangwon | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 강원 홍천 | prefix | letters | Hongcheon-gun | Gangwon | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 강원 화천 | prefix | letters | Hwacheon-gun | Gangwon | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 강원 횡성 | prefix | letters | Hoengseong-gun | Gangwon | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 제주 제주 | prefix | letters | Jeju-si | Jeju | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 제주 서귀포 | prefix | letters | Seogwipo-si | Jeju | no | Sólo motocicletas. Caducidad: desde el 20 de marzo de 2026 sólo en casos excepcionales si el nuevo formato no se ajusta. |
| 인천 중 | prefix | letters | Jung-gu | Incheon | no | Signo histórico de motocicleta. Distrito hasta el 30 de junio de 2026. |
| 인천 동 | prefix | letters | Dong-gu | Incheon | no | Signo histórico de motocicleta. Distrito hasta el 30 de junio de 2026. |
| 인천 서 | prefix | letters | Seo-gu | Incheon | no | Signo histórico de motocicleta. Desde el 1 de julio de 2026 se llama Seohae-gu (서해). |
| 인천 남 | prefix | letters | Nam-gu | Incheon | no | Signo histórico de motocicleta. Desde el 1 de julio de 2018 se llama Michuhol-gu (미추홀). |
| 인천 북 | prefix | letters | Buk-gu | Incheon | no | Signo histórico de motocicleta. Dividido en Bupyeong-gu y Gyeyang-gu en 1995. |
| 경북 군위 | prefix | letters | Gunwi-gun | Gyeongsangbuk-do | no | Signo histórico de motocicleta. Con Daegu desde el 1 de julio de 2023. |
| 충북 청원 | prefix | letters | Cheongwon-gun | Chungcheongbuk-do | no | Signo histórico de motocicleta. Inaugurado en Cheongju en 2014. |
| 충남 연기 | prefix | letters | Yeongi-gun | Chungcheongnam-do | no | Signo histórico de motocicleta. Fundada en Sejong en 2012. |
| 경남 마산 | prefix | letters | Masan-si | Gyeongsangnam-do | no | Signo histórico de motocicleta. Establecido en Changwon en 2010. |
| 경남 진해 | prefix | letters | Jinhae-si | Gyeongsangnam-do | no | Signo histórico de motocicleta. Establecido en Changwon en 2010. |
| 제주 북제주 | prefix | letters | Bukjeju-gun | Jeju | no | Signo histórico de motocicleta. Establecida en Jeju-si en 2006. |
| 제주 남제주 | prefix | letters | Namjeju-gun | Jeju | no | Signo histórico de motocicleta. Establecido en Seogwipo-si en 2006. |
| 전남 여천 | prefix | letters | Yeocheon-si / Yeocheon-gun | Jeollanam-do | no | Signo histórico de motocicleta. Fundada en Yeosu en 1998. |
| 경기 미금 | prefix | letters | Migeum-si | Gyeonggi-do | no | Signo histórico de motocicleta. Fundada en Namyangju en 1995. |
| 경기 송탄 | prefix | letters | Songtan-si | Gyeonggi-do | no | Signo histórico de motocicleta. Fundada en Pyeongtaek en 1995. |
| 강원 명주 | prefix | letters | Myeongju-gun | Gangwon | no | Signo histórico de motocicleta. Incorporada a Gangneung en 1995. |
| 충북 중원 | prefix | letters | Jungwon-gun | Chungcheongbuk-do | no | Signo histórico de motocicleta. Establecido en Chungju en 1995. |
| 충남 대천 | prefix | letters | Daecheon-si | Chungcheongnam-do | no | Signo histórico de motocicleta. Fundada en Boryeong en 1995. |
| 충남 온양 | prefix | letters | Onyang-si | Chungcheongnam-do | no | Signo histórico de motocicleta. Fundada en Asan en 1995. |
| 전북 이리 | prefix | letters | Iri-si | Jeollabuk-do | no | Signo histórico de motocicleta. Fundada en Iksan en 1995. |
| 전북 정주 | prefix | letters | Jeongju-si | Jeollabuk-do | no | Signo histórico de motocicleta. Fundada en Jeongeup en 1995. |
| 전북 옥구 | prefix | letters | Okgu-gun | Jeollabuk-do | no | Signo histórico de motocicleta. Fundada en Gunsan en 1995. |
| 전남 승주 | prefix | letters | Seungju-gun | Jeollanam-do | no | Signo histórico de motocicleta. Fundada en Suncheon en 1995. |
| 전남 동광양 | prefix | letters | Donggwangyang-si | Jeollanam-do | no | Signo histórico de motocicleta. Establecida en Gwangyang en 1995. |
| 경북 점촌 | prefix | letters | Jeomchon-si | Gyeongsangbuk-do | no | Signo histórico de motocicleta. Fundada en Mungyeong en 1995. |
| 경북 영일 | prefix | letters | Yeongil-gun | Gyeongsangbuk-do | no | Signo histórico de motocicleta. Fundada en Pohang en 1995. |
| 경북 선산 | prefix | letters | Seonsan-gun | Gyeongsangbuk-do | no | Signo histórico de motocicleta. Se fusionó con Gumi en 1995. |
| 경북 영풍 | prefix | letters | Yeongpung-gun | Gyeongsangbuk-do | no | Signo histórico de motocicleta. Establecida en Yeongju en 1995. |
| 경북 금릉 | prefix | letters | Geumneung-gun | Gyeongsangbuk-do | no | Signo histórico de motocicleta. Fundada en Gimcheon en 1995. |
| 경남 충무 | prefix | letters | Chungmu-si | Gyeongsangnam-do | no | Signo histórico de motocicleta. Fundada en Tongyeong en 1995. |
| 경남 삼천포 | prefix | letters | Samcheonpo-si | Gyeongsangnam-do | no | Signo histórico de motocicleta. Incorporada a Sacheon en 1995. |
| 경남 장승포 | prefix | letters | Jangseungpo-si | Gyeongsangnam-do | no | Signo histórico de motocicleta. Incorporada a Geoje en 1995. |
| 경남 진양 | prefix | letters | Jinyang-gun | Gyeongsangnam-do | no | Signo histórico de motocicleta. Fundada en Jinju en 1995. |
| 경남 울산 | prefix | letters | Ulsan-si | Gyeongsangnam-do | no | Signo histórico de motocicleta. Ciudad metropolitana propia desde 1997. |
| 경남 울주 | prefix | letters | Ulju-gun | Gyeongsangnam-do | no | Signo histórico de motocicleta. Fundada en 1995 en la ciudad de Ulsan. |
| 경북 달성 | prefix | letters | Dalseong-gun | Gyeongsangbuk-do | no | Signo histórico de motocicleta. Con Daegu desde 1995. |
| 경기 강화 | prefix | letters | Ganghwa-gun | Gyeonggi-do | no | Signo histórico de motocicleta. Con Incheon desde 1995. |
| 경기 옹진 | prefix | letters | Ongjin-gun | Gyeonggi-do | no | Signo histórico de motocicleta. Con Incheon desde 1995. |
| 전남 광산 | prefix | letters | Gwangsan-gun | Jeollanam-do | no | Signo histórico de motocicleta. Con Gwangju desde 1988. |
| 전남 송정 | prefix | letters | Songjeong-si | Jeollanam-do | no | Signo histórico de motocicleta. Con Gwangju desde 1988. |
| 충남 대덕 | prefix | letters | Daedeok-gun | Chungcheongnam-do | no | Signo histórico de motocicleta. Con Daejeon desde 1989. |
| 충남 대전 | prefix | letters | Daejeon-si | Chungcheongnam-do | no | Signo histórico de motocicleta. Daejeon es su propia ciudad desde 1989. |
| 전남 광주 | prefix | letters | Gwangju-si | Jeollanam-do | no | Signo histórico de motocicleta. Gwangju es su propia ciudad desde 1986. |
